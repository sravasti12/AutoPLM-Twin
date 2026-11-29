import copy
import hashlib
import json
from importlib.resources import files

import pytest

from app.demo_scenarios import build_vehicle_baselines, load_vehicle_baseline
from app.dependencies import build_dependency_graph
from app.twin import build_twin
from app.verification import verify
from dashboard.vehicle_scene import build_vehicle_scene


@pytest.mark.parametrize("identifier", ["synthetic-equivalent", "synthetic-hardware-revision-drift"])
def test_public_visual_records_are_typed_and_match_packaged_provenance(identifier):
    records = load_vehicle_baseline(identifier)
    assert len(records) == 13 and len({r["id"] for r in records}) == 13
    records[0]["id"] = "local-mutation"
    assert all(r["id"] != "local-mutation" for r in load_vehicle_baseline(identifier))


def test_builder_reproduces_visual_artifacts_without_changing_public_snapshots(tmp_path):
    build_vehicle_baselines(tmp_path)
    for name in ("vehicle_baseline_v1.json", "vehicle_manifest_v1.json"):
        assert (tmp_path / name).read_bytes() == files("app").joinpath("public_data", name).read_bytes()


def test_tampered_visual_inputs_fail_closed(tmp_path, monkeypatch):
    build_vehicle_baselines(tmp_path / "public_data")
    path = tmp_path / "public_data" / "vehicle_baseline_v1.json"
    value = json.loads(path.read_text())
    value["seed"] = 99
    path.write_text(json.dumps(value))
    monkeypatch.setattr("app.demo_scenarios.files", lambda _: tmp_path)
    with pytest.raises(ValueError, match="integrity"):
        load_vehicle_baseline()


def test_unknown_sample_does_not_load_arbitrary_visual_file():
    with pytest.raises(KeyError):
        load_vehicle_baseline("../../private-records")


def test_scene_preserves_records_twin_fingerprint_and_real_graph_edges():
    records = load_vehicle_baseline()
    before = copy.deepcopy(records)
    scene = build_vehicle_scene(records, "F0000-standard", synthetic=True)
    assert records == before
    assert scene.fingerprint == build_twin(records, "F0000-standard")["fingerprint"]
    by_id = {r["id"]: r for r in records}
    assert all(node.record == by_id[node.id] for node in scene.nodes)
    edges = {data["edge"].key for *_, data in build_dependency_graph(records).graph.edges(data=True)}
    assert all(edge["key"] in edges and edge["provenance"] for edge in scene.edges)
    assert not any(node.kind == "mechanical_part" for node in scene.nodes)
    assert "not OEM CAD" in scene.label


def test_failed_status_requires_actual_deterministic_findings():
    records = load_vehicle_baseline("synthetic-hardware-revision-drift")
    scene = build_vehicle_scene(records, "F0000-standard", synthetic=True)
    brake = next(node for node in scene.nodes if node.id == "F0000-brake")
    assert brake.status == "failed" and brake.record["hardware_revision"] == "Z"
    actual = {finding.finding_id for finding in verify(records)}
    assert all(finding["finding_id"] in actual for finding in brake.findings)
    context = next(n for n in scene.nodes if n.id == "F0000-standard")
    assert context.status == "failed" and context.findings


def test_missing_record_is_an_explicit_unavailable_marker():
    records = [r for r in load_vehicle_baseline() if r["id"] != "F0000-brake"]
    scene = build_vehicle_scene(records, "F0000-standard")
    brake = next(node for node in scene.nodes if node.id == "F0000-brake")
    assert brake.record is None and brake.status == "unavailable"


def test_scene_variants_use_actual_twin_membership():
    records = load_vehicle_baseline()
    for variant in (r["id"] for r in records if r["kind"] == "variant"):
        scene = build_vehicle_scene(records, variant)
        assert all(variant in node.applicability for node in scene.nodes)


def test_vendor_files_match_pinned_manifest_and_installed_resources():
    folder = files("dashboard").joinpath("vehicle_component")
    manifest = json.loads(folder.joinpath("vendor", "versions.json").read_text())
    assert manifest["version"] == "0.181.2" and manifest["license"] == "MIT"
    for name, expected in manifest["files_sha256"].items():
        assert hashlib.sha256(folder.joinpath("vendor", name).read_bytes()).hexdigest() == expected
    for name in ("index.html", "vehicle3d.js", "vehicle3d.css", "vehicle_bridge.js"):
        assert folder.joinpath(name).is_file()
    assert "http" not in folder.joinpath("index.html").read_text(encoding="utf-8")
