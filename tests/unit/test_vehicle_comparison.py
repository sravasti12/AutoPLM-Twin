import copy
from pathlib import Path
from unittest.mock import patch

import pytest
from streamlit.testing.v1 import AppTest

from app.demo_scenarios import load_vehicle_pair
from app.twin import build_twin, compare_twins
from dashboard.vehicle_comparison import build_vehicle_comparison
from tests.unit.test_mechanical import mechanical_records as mixed_records

mechanical_records = mixed_records


def component(comparison, identifier):
    return next(item for item in comparison.components if item.record_id == identifier)


def test_equivalent_comparison_is_read_only_and_preserves_authoritative_fingerprints():
    source, target = load_vehicle_pair("synthetic-equivalent")
    before = copy.deepcopy((source, target))
    result = build_vehicle_comparison(source, target, "F0000-standard", synthetic=True)
    assert (source, target) == before
    assert result.differences == []
    assert result.source.fingerprint == result.target.fingerprint == build_twin(source, "F0000-standard")[
        "fingerprint"]
    assert not any(c.change_state in {"modified", "added", "removed"} for c in result.components)
    assert result == build_vehicle_comparison(source, target, "F0000-standard", synthetic=True)


def test_revision_overlay_has_exact_twin_values_and_deterministic_verification_evidence():
    source, target = load_vehicle_pair("synthetic-hardware-revision-drift")
    result = build_vehicle_comparison(source, target, "F0000-standard", synthetic=True)
    assert result.differences == compare_twins(build_twin(source, "F0000-standard"),
                                             build_twin(target, "F0000-standard"))
    brake = component(result, "F0000-brake")
    difference = next(d for d in brake.differences if d["path"] ==
                      "/nodes/F0000-brake/hardware/hardware_revision")
    assert difference["source"] == brake.source_record["hardware_revision"]
    assert difference["target"] == "Z" and brake.change_state == "modified"
    assert not brake.source_findings and brake.target_findings
    assert next(n for n in result.overlay.nodes if n.id == brake.record_id).status == "failed"
    assert result.source.fingerprint != result.target.fingerprint
    assert result.source.view_id != result.target.view_id


@pytest.mark.parametrize("incompatible", [False, True])
def test_software_difference_marks_ecu_but_does_not_invent_compatibility(incompatible):
    source, target = load_vehicle_pair("synthetic-equivalent")
    software = next(r for r in target if r["id"] == "F0000-brake-sw")
    software["version"] = "1.0.1"
    if incompatible:
        software["supported_hardware_revisions"] = ["Z"]
    result = build_vehicle_comparison(source, target, "F0000-standard")
    for identifier in ("F0000-brake", "F0000-brake-sw"):
        delta = component(result, identifier)
        assert delta.change_state == "modified"
        assert any(d["path"] == "/nodes/F0000-brake/software/version" for d in delta.differences)
    software_node = next(n for n in result.overlay.nodes if n.id == software["id"])
    assert software_node.status == ("failed" if incompatible else "verified")
    # Compatible does not imply an exact-source migration would be accepted.
    assert result.differences


@pytest.mark.parametrize("remove_record", [False, True])
def test_removed_ecu_uses_membership_and_retains_selectable_ghost(remove_record):
    source, target = load_vehicle_pair("synthetic-equivalent")
    variant = next(r for r in target if r["id"] == "F0000-standard")
    variant["installed_ecus"].remove("F0000-brake")
    variant["software_configuration"].pop("F0000-brake")
    if remove_record:
        target[:] = [r for r in target if r["id"] != "F0000-brake"]
    result = build_vehicle_comparison(source, target, variant["id"])
    delta = component(result, "F0000-brake")
    assert delta.change_state == "removed" and delta.present_source and not delta.present_target
    marker = next(n for n in result.target.nodes if n.id == delta.record_id)
    assert not marker.present_in_view and marker.record is None and marker.status == "unavailable"
    assert delta.record_id in result.target.fallback_svg
    reverse = build_vehicle_comparison(target, source, variant["id"])
    assert component(reverse, delta.record_id).change_state == "added"


def test_missing_dependency_keeps_findings_and_provenance_without_invented_approval():
    source, target = load_vehicle_pair("synthetic-equivalent")
    target[:] = [r for r in target if r["id"] != "F0000-gateway"]
    result = build_vehicle_comparison(source, target, "F0000-standard")
    missing = next(n for n in result.target.nodes if n.id == "F0000-gateway")
    assert missing.record is None and missing.status == "unavailable"
    assert any(n.findings for n in result.target.nodes)
    paths = [p for c in result.components for p in c.impact_paths]
    assert paths and all(p["configuration"] in ("original", "proposed") for p in paths)
    assert all(edge["provenance"] for path in paths for edge in path["edges"])


def test_mechanical_revision_bom_and_affected_assemblies_reuse_existing_fixture(mechanical_records):
    source = mechanical_records
    target = copy.deepcopy(source)
    next(r for r in target if r["id"] == "M-MOUNT")["revision"] = "R2"
    next(r for r in target if r["id"] == "M-BOM")["edges"][1]["revision"] = "R2"
    result = build_vehicle_comparison(source, target, "F0000-standard")
    part = component(result, "M-MOUNT")
    assert part.change_state == "modified"
    assert any(d["path"] == "/product_structure/components/M-MOUNT/revision" for d in part.differences)
    assert component(result, "M-BOM").differences
    assembly = component(result, "M-FRONT")
    assert assembly.change_state == "potentially affected" and assembly.impact_paths
    assert all(e["provenance"] for p in assembly.impact_paths for e in p["edges"])
    other = build_vehicle_comparison(source, target, "F0000-touring")
    assert other.differences == []
    assert not any(c.record_id.startswith("M-") for c in other.components)


def test_duplicate_and_unknown_identities_fail_closed():
    source, target = load_vehicle_pair("synthetic-equivalent")
    with pytest.raises(ValueError, match="unique"):
        build_vehicle_comparison(source, target + [target[0]], "F0000-standard")
    with pytest.raises(ValueError, match="Unknown"):
        build_vehicle_comparison(source, target, "unknown")
    with pytest.raises(KeyError):
        load_vehicle_pair("private-database-id")


def test_visual_source_must_match_the_existing_public_provenance(monkeypatch):
    from app.public_samples import load_sample

    original = load_sample("synthetic-equivalent")
    sample = original.sample.model_copy(update={"provenance": original.sample.provenance.model_copy(
        update={"source_records_sha256": "0" * 64})})
    monkeypatch.setattr("app.demo_scenarios.load_sample",
                        lambda _: original.model_copy(update={"sample": sample}))
    with pytest.raises(ValueError, match="Visual source"):
        load_vehicle_pair("synthetic-equivalent")


def test_deep_existing_mechanical_relationships_report_impact_truncation(mechanical_records):
    source = copy.deepcopy(mechanical_records)
    bom = next(r for r in source if r["id"] == "M-BOM")
    parent = "M-FRONT"
    bom["edges"].pop()
    for index in range(23):
        identifier = f"M-DEEP-{index:02d}"
        source.append({"kind": "assembly", "id": identifier, "part_number": identifier, "revision": "R1"})
        bom["edges"].append({"parent": parent, "child": identifier, "quantity": 1, "revision": "R1"})
        parent = identifier
    bom["edges"].append({"parent": parent, "child": "M-MOUNT", "quantity": 3, "revision": "R1"})
    target = copy.deepcopy(source)
    next(r for r in target if r["id"] == "M-MOUNT")["revision"] = "R2"
    result = build_vehicle_comparison(source, target, "F0000-standard")
    assert result.traversal_truncated
    assert any("bounds" in text.lower() for text in result.unassessed)
    assert component(result, "M-MOUNT").target_findings


def test_public_comparison_ui_switches_views_and_inspector_without_backend():
    with patch("httpx.request", side_effect=AssertionError("Public comparison called backend")):
        view = AppTest.from_file(Path("dashboard/streamlit_app.py").resolve(), default_timeout=30).run()
        view.selectbox[0].select("synthetic-hardware-revision-drift").run()
        assert not view.exception
        for mode in ("Source", "Migrated target", "Side-by-side", "Difference overlay"):
            next(item for item in view.selectbox if item.label == "3D comparison view").select(mode).run()
            assert not view.exception
        text = " ".join(item.value for item in view.json)
        assert "/nodes/F0000-brake/hardware/hardware_revision" in text
        assert "source_record" in text and "target_record" in text
