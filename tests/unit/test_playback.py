import copy
import json
from importlib.resources import files
from pathlib import Path
from unittest.mock import patch

import pytest
from streamlit.testing.v1 import AppTest

from app.playback import build_playback_bundle, load_playback
from app.public_samples import artifact_hash
from app.scenario_explorer import load_scenario_bundle
from app.twin import build_twin, simulate
from app.what_if import baseline_digest


@pytest.mark.parametrize("identifier,fault", [("normal", None), ("sensor-failure", 2)])
def test_recordings_are_exact_existing_model_output_and_do_not_execute_publicly(identifier, fault):
    with (
        patch("app.twin.simulate", side_effect=AssertionError("Public simulation")),
        patch("httpx.request", side_effect=AssertionError("Public HTTP")),
    ):
        records, payload = load_playback(identifier)
    trace = simulate(build_twin(records, payload.variant_id), ticks=5, fault_at=fault)
    assert [
        event.model_dump(include={"time", "component", "state", "signal"}) for event in payload.events
    ] == (trace["events"])
    assert len(payload.events) == 28 and len(payload.frames) == 7 and payload.duration == 5.1
    assert payload.baseline_digest == baseline_digest(records)
    assert set(payload.frames[-1].states) == {r["id"] for r in records if r["kind"] == "hardware"}
    assert {event.component: event.state for event in payload.frames[-1].states.values()} == trace["states"]


def test_failure_recording_reuses_phase3_evidence_and_build_is_reproducible(tmp_path):
    bundle, _ = load_scenario_bundle()
    records, payload = load_playback("sensor-failure")
    expected = bundle.runtime.model_dump(mode="json")
    assert [
        event.model_dump(include={"time", "component", "state", "signal"}) for event in payload.events
    ] == (expected["events"])
    build_playback_bundle(tmp_path)
    for name in ("playback_bundle_v1.json", "playback_manifest_v1.json"):
        assert (tmp_path / name).read_bytes() == files("app").joinpath("public_data", name).read_bytes()


def test_frames_states_history_and_links_never_use_future_or_invented_events():
    records, payload = load_playback("normal")
    topology = {frozenset(edge) for edge in build_twin(records, payload.variant_id)["edges"]}
    assert [frame.event_count for frame in payload.frames] == [4, 8, 12, 16, 20, 24, 28]
    for frame in payload.frames:
        assert all(state.time <= frame.time for state in frame.states.values())
        for signal in frame.signals:
            upstream, received = (
                payload.events[signal.upstream_event_index],
                payload.events[signal.event_index],
            )
            assert upstream.time == received.time == frame.time
            assert upstream.event_index < received.event_index
            assert (
                signal.network_path[0] == upstream.record_id and signal.network_path[-1] == received.record_id
            )
            assert all(
                frozenset(pair) in topology for pair in zip(signal.network_path, signal.network_path[1:])
            )
            value = received.signal.get("speed_kph") if isinstance(received.signal, dict) else received.signal
            assert upstream.signal == value and received.state == "ACTIVE"
            assert signal.evidence_id == received.evidence_id and received.source_pointer
    assert sum(len(frame.signals) for frame in payload.frames) == 15


def test_failure_has_actual_fault_timing_and_no_fabricated_signal_after_failure():
    _, payload = load_playback("sensor-failure")
    fault = next(frame for frame in payload.frames if frame.states["F0000-speed_sensor"].state == "FAILED")
    assert fault.time == 3.1  # fault_at is a tick index, not a claim of two physical seconds.
    assert all(not frame.signals for frame in payload.frames if frame.time >= fault.time)
    assert fault.states["F0000-gateway"].state == "DEGRADED"
    assert fault.states["F0000-brake"].state == "DEGRADED"
    assert all("-sw" not in key for frame in payload.frames for key in frame.states)
    assert all("latency" in text or "inferred" in text or "separate" in text for text in payload.unassessed)


def test_unknown_identifiers_fail_before_any_artifact_lookup(monkeypatch):
    monkeypatch.setattr("app.playback.files", lambda _: pytest.fail("Unknown ID read an artifact"))
    with pytest.raises(ValueError, match="Unknown"):
        load_playback("../../private")


@pytest.mark.parametrize("fault", ["hash", "extra", "baseline", "order", "duplicate", "variant"])
def test_integrity_schema_identity_and_chronology_fail_closed(tmp_path, monkeypatch, fault):
    build_playback_bundle(tmp_path / "public_data")
    folder = tmp_path / "public_data"
    data = json.loads((folder / "playback_bundle_v1.json").read_text())
    recording = data["recordings"][0]
    if fault in ("hash", "extra"):
        data["private_field"] = "excluded"
    elif fault == "baseline":
        recording["baseline_digest"] = "0" * 64
    elif fault == "order":
        recording["trace"]["events"].reverse()
    elif fault == "duplicate":
        data["recordings"][1] = copy.deepcopy(recording)
    else:
        recording["variant_id"] = "F0000-touring"
    (folder / "playback_bundle_v1.json").write_text(json.dumps(data))
    if fault != "hash":
        (folder / "playback_manifest_v1.json").write_text(
            json.dumps({"schema_version": "1.0", "synthetic": True, "artifact_sha256": artifact_hash(data)})
        )
    monkeypatch.setattr("app.playback.files", lambda _: tmp_path)
    with pytest.raises(ValueError):
        load_playback("normal")


def test_loads_are_detached_and_engineering_fingerprint_is_unchanged():
    records, payload = load_playback("normal")
    fingerprint = build_twin(records, payload.variant_id)["fingerprint"]
    payload.frames[0].states.clear()
    records[0]["id"] = "local-mutation"
    fresh, result = load_playback("normal")
    assert result.frames[0].states and result == load_playback("normal")[1]
    assert build_twin(fresh, result.variant_id)["fingerprint"] == fingerprint


def test_public_playback_selection_has_no_private_http_or_simulation_execution():
    with (
        patch("httpx.request", side_effect=AssertionError("Public backend request")),
        patch("app.twin.simulate", side_effect=AssertionError("Public simulation")),
    ):
        view = AppTest.from_file(Path("dashboard/streamlit_app.py").resolve(), default_timeout=30).run()
        next(s for s in view.selectbox if s.label == "Engineering view").select("Behavioral playback").run()
        for identifier in ("normal", "sensor-failure"):
            next(s for s in view.selectbox if s.label == "Recorded behavioral scenario").select(
                identifier
            ).run()
            assert not view.exception
            assert next(s for s in view.selectbox if s.label == "3D vehicle variant").options == [
                "F0000-standard"
            ]
        assert not view.button  # Play controls live inside the iframe; there is no backend execution button.
        assert any("not validated vehicle physics" in warning.value for warning in view.warning)
