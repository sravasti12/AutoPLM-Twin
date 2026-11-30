import copy
import json
from importlib.resources import files
from pathlib import Path
from unittest.mock import patch

import pytest
from streamlit.testing.v1 import AppTest

from app.public_samples import artifact_hash
from app.scenario_explorer import (
    SCENARIOS,
    build_scenario_bundle,
    check_scenario_baseline,
    load_scenario_bundle,
    run_scenario,
)
from app.twin import build_twin, simulate
from app.verification import verify
from app.what_if import baseline_digest
from dashboard.scenario_workspace import apply_recorded_runtime
from dashboard.vehicle_comparison import build_vehicle_comparison
from tests.unit.test_mechanical import mechanical_records as mixed_records

mechanical_records = mixed_records


@pytest.mark.parametrize("identifier,passed", [
    ("equivalent", True), ("compatible-update", True), ("incompatible-hardware", False),
    ("missing-ecu", False), ("missing-dependency", False), ("mechanical-change", False),
    ("impact-propagation", False), ("runtime-sensor", True),
])
def test_eight_scenarios_are_deterministic_isolated_and_never_approvals(identifier, passed):
    with patch("httpx.request", side_effect=AssertionError("Private HTTP")), \
            patch("app.twin.simulate", side_effect=AssertionError("Public simulation execution")):
        result = run_scenario(identifier)
        assert result == run_scenario(identifier)
        check_scenario_baseline(result)
    assert result.migration_preview.passed is passed
    assert result.migration_preview.approval == "not_available" and result.migration_preview.unchecked
    assert result.baseline_digest == baseline_digest(result.baseline.documents())
    baseline = copy.deepcopy(result.baseline.documents())
    result.candidate.records[0].id = "mutated-result"
    assert result.baseline.documents() == baseline
    assert run_scenario(identifier).baseline.documents() == baseline


def test_packaged_mechanical_baseline_matches_existing_fixture_and_runtime_matches_engine(mechanical_records):
    bundle, checksum = load_scenario_bundle()
    assert bundle.mechanical_baseline.documents() == mechanical_records
    electronic = run_scenario("equivalent").baseline.documents()
    assert bundle.runtime.model_dump(mode="json") == simulate(build_twin(electronic, "F0000-standard"),
                                                             ticks=5, fault_at=2)
    assert checksum and bundle.runtime.behavior_passed is False
    assert bundle.runtime.states["speed_sensor"] == "FAILED"


def test_new_bundle_reproduces_without_rewriting_original_public_artifacts(tmp_path):
    build_scenario_bundle(tmp_path)
    for name in ("scenario_bundle_v1.json", "scenario_manifest_v1.json"):
        assert (tmp_path / name).read_bytes() == files("app").joinpath("public_data", name).read_bytes()


@pytest.mark.parametrize("fault", ["hash", "extra", "synthetic"])
def test_artifact_integrity_and_allowlists_fail_closed(tmp_path, monkeypatch, fault):
    build_scenario_bundle(tmp_path / "public_data")
    path = tmp_path / "public_data" / "scenario_bundle_v1.json"
    manifest_path = tmp_path / "public_data" / "scenario_manifest_v1.json"
    data, manifest = json.loads(path.read_text()), json.loads(manifest_path.read_text())
    if fault == "synthetic":
        manifest["synthetic"] = 1
    else:
        data["private_payload"] = "forbidden"
        path.write_text(json.dumps(data))
        if fault == "extra":
            manifest["artifact_sha256"] = artifact_hash(data)
    manifest_path.write_text(json.dumps(manifest))
    monkeypatch.setattr("app.scenario_explorer.files", lambda _: tmp_path)
    with pytest.raises(ValueError):
        load_scenario_bundle()


@pytest.mark.parametrize("identifier,parameters", [
    ("private-id", {}), ("equivalent", {"software_version": "2.11.0"}),
    ("compatible-update", {"software_version": "arbitrary"}),
    ("incompatible-hardware", {"hardware_revision": "B"}),
    ("mechanical-change", {"update_bom": "yes"}), ("mechanical-change", {"actor": "forged"}),
])
def test_controls_reject_unknown_fields_values_and_identity_overrides(identifier, parameters):
    with pytest.raises(ValueError):
        run_scenario(identifier, parameters)


def test_expected_release_policy_does_not_weaken_exact_original_source_checks():
    result = run_scenario("compatible-update", {"software_version": "2.11.0"})
    before, after = result.baseline.documents(), result.candidate.documents()
    assert result.assessment and result.assessment.report["twins"]["F0000-standard"]["differences"]
    assert verify(after) == [] and verify(after, reference=before)
    assert result.migration_preview.expected_source_policy == "hypothetical_updated_release"
    assert result.migration_preview.expected_source_digest == baseline_digest(after)
    assert result.migration_preview.expected_source_digest != result.baseline_digest
    assert result.migration_preview.passed


def test_mechanical_controls_reuse_rules_and_paths():
    good = run_scenario("mechanical-change", {"mechanical_revision": "R3", "update_bom": True})
    bad = run_scenario("mechanical-change", {"mechanical_revision": "R3", "update_bom": False})
    assert verify(good.candidate.documents()) == []
    assert any(f.rule_id == "MECH_BOM_REVISION" for f in verify(bad.candidate.documents()))
    paths = good.assessment.report["impact"]["original"]["M-MOUNT"]["potentially_affected"]
    assert {"M-FRONT", "M-CHASSIS", "M-BOM"} <= {path["node"][1] for path in paths}
    assert all(edge["provenance"] for path in paths for edge in path["edges"])
    assert not good.migration_preview.passed  # Exact original source is still required in this scenario.


def test_missing_reference_rules_and_gateway_exposure_are_actual_engine_outputs():
    missing = run_scenario("missing-dependency")
    assert any(f.rule_id == "SW_DEPENDENCY" for f in missing.migration_preview.findings)
    changed = run_scenario("impact-propagation")
    paths = changed.assessment.report["impact"]["original"]["F0000-gateway-sw"]["potentially_affected"]
    assert "F0000-brake-sw" in {path["node"][1] for path in paths}


@pytest.mark.parametrize("identifier", [item.scenario_id for item in SCENARIOS])
def test_restore_clears_candidate_changes_and_runtime_evidence(identifier):
    result = run_scenario(identifier, restore=True)
    assert result.restored and result.candidate.documents() == result.baseline.documents()
    assert result.assessment is None and result.runtime is None
    assert result.migration_preview.passed and result.migration_preview.expected_source_policy == "original"


def test_stale_baseline_and_session_artifact_are_rejected():
    with pytest.raises(ValueError, match="baseline changed"):
        run_scenario("compatible-update", expected_baseline_digest="0" * 64)
    result = run_scenario("equivalent")
    with pytest.raises(ValueError, match="stale"):
        check_scenario_baseline(result.model_copy(update={"artifact_sha256": "0" * 64}))


def test_recorded_runtime_overlay_does_not_invent_configuration_changes_or_software_failures():
    result = run_scenario("runtime-sensor")
    comparison = build_vehicle_comparison(result.baseline.documents(), result.candidate.documents(),
                                           "F0000-standard", synthetic=True)
    original = copy.deepcopy(comparison.model_dump())
    apply_recorded_runtime(comparison, result)
    assert comparison.differences == [] and result.migration_preview.passed
    assert comparison.source.model_dump() == original["source"]
    assert comparison.target.model_dump() == original["target"]
    assert comparison.overlay.fingerprint == comparison.target.fingerprint
    presentation_key = comparison.overlay.view_id
    apply_recorded_runtime(comparison, result)
    assert comparison.overlay.view_id == presentation_key
    sensor = next(n for n in comparison.overlay.nodes if n.id == "F0000-speed_sensor")
    assert sensor.status == "failed" and sensor.runtime_state == "FAILED" and not sensor.findings
    assert next(n for n in comparison.overlay.nodes if n.id == "F0000-gateway").runtime_state == "DEGRADED"
    assert all(n.runtime_state is None for n in comparison.overlay.nodes if n.kind == "software")


def test_recorded_behavior_cannot_be_applied_to_another_variant():
    result = run_scenario("runtime-sensor")
    assert result.runtime_variant == "F0000-standard"
    comparison = build_vehicle_comparison(result.baseline.documents(), result.candidate.documents(),
                                           "F0000-touring", synthetic=True)
    before = comparison.model_dump()
    apply_recorded_runtime(comparison, result)
    assert comparison.model_dump() == before


def select(view, label, value):
    return next(item for item in view.selectbox if item.label == label).select(value).run()


def button(view, label):
    return next(item for item in view.button if item.label == label).click().run()


def test_public_scenario_ui_all_cases_edit_pending_reset_and_sessions_are_isolated(monkeypatch):
    monkeypatch.setenv("AUTOPLM_ENVIRONMENT", "production")
    with patch("httpx.request", side_effect=AssertionError("Public scenario contacted backend")), \
            patch("app.twin.simulate", side_effect=AssertionError("Public simulation execution")):
        view = AppTest.from_file(Path("dashboard/streamlit_app.py").resolve(), default_timeout=30).run()
        select(view, "Engineering view", "Isolated what-if scenarios")
        for item in SCENARIOS:
            select(view, "Synthetic engineering scenario", item.scenario_id)
            assert not view.exception
            assert view.session_state["public-scenario-result"]["scenario"]["scenario_id"] == item.scenario_id
        select(view, "Synthetic engineering scenario", "compatible-update")
        select(view, "Proposed software version", "2.11.0")
        assert any("pending edits" in warning.value for warning in view.warning)
        assert view.session_state["public-scenario-result"]["parameters"]["software_version"] == "2.10.1"
        button(view, "Assess isolated scenario")
        assert view.session_state["public-scenario-result"]["parameters"]["software_version"] == "2.11.0"
        button(view, "Restore original baseline")
        assert not view.exception
        saved = view.session_state["public-scenario-result"]
        assert saved["restored"] and saved["baseline"] == saved["candidate"] and saved["runtime"] is None
        other = AppTest.from_file(Path("dashboard/streamlit_app.py").resolve(), default_timeout=30).run()
        assert next(s for s in other.selectbox if s.label == "Engineering view").value == (
            "Recorded migration comparison")
        assert not other.button
