"""Read-only comparison presentation. Existing assessment/twin engines remain authoritative."""

import copy
from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, Field

from app.models import Dataset
from app.public_samples import artifact_hash
from app.twin import build_twin, compare_twins
from app.what_if import EngineeringProposal, RecordChange, assess, baseline_digest
from dashboard.vehicle import twin_members, vehicle_svg, vehicle_view
from dashboard.vehicle_scene import ChangeState, VehicleScene, build_vehicle_scene


class ComponentComparison(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: str
    source_record: dict | None
    target_record: dict | None
    present_source: bool
    present_target: bool
    change_state: ChangeState
    differences: list[dict]
    source_findings: list[dict]
    target_findings: list[dict]
    impact_paths: list[dict]


class VehicleComparison(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source: VehicleScene
    target: VehicleScene
    overlay: VehicleScene
    differences: list[dict]
    components: list[ComponentComparison]
    traversal_truncated: bool = False
    unassessed: list[str] = Field(default_factory=list)
    label: str = "Read-only configuration comparison; exposure is not incompatibility or authorization."


def _difference_ids(difference: dict, twins: tuple[dict, dict], direct: set[str]) -> set[str]:
    """Associate authoritative paths with record markers, without comparing values in the frontend."""
    parts = difference["path"].split("/")[1:]
    identifiers = {part for part in parts if part in direct}
    if parts and parts[0] == "nodes" and len(parts) > 1:
        identifiers.add(parts[1])
        if len(parts) > 2 and parts[2] == "software":
            for twin in twins:
                node: dict = next((n for n in twin.get("nodes", []) if n["id"] == parts[1]), {})
                if node.get("software"):
                    identifiers.add(node["software"]["id"])
    for twin in twins:
        if parts and parts[0] == "variant" and twin:
            identifiers.add(twin["variant"]["id"])
        if parts and parts[0] == "platform" and twin.get("platform"):
            identifiers.add(twin["platform"]["id"])
        if parts and parts[0] in ("boms", "changes"):
            identifiers.update(row["id"] for row in twin.get(parts[0], []) if row["id"] in direct)
    return identifiers


def build_vehicle_comparison(source: list[dict], target: list[dict], variant_id: str,
                             *, synthetic: bool = False) -> VehicleComparison:
    """Normalize detached records and reuse assess() for direct changes, paths, findings and twins.

    The internal proposal is a deterministic adapter to the existing pure engine, not an authenticated
    engineering request, stored proposal, editable scenario or approval. Nothing is persisted/applied.
    """
    rows = [Dataset.model_validate({"records": copy.deepcopy(items)}).documents()
            for items in (source, target)]
    catalogs = [{row["id"]: row for row in items} for items in rows]
    if any(len(catalog) != len(items) for catalog, items in zip(catalogs, rows)):
        raise ValueError("Comparison identities must be unique")
    if max(map(len, rows)) > 128:
        raise ValueError("Comparison is limited to 128 records per configuration")
    before, after = catalogs
    if not any(catalog.get(variant_id, {}).get("kind") == "variant" for catalog in catalogs):
        raise ValueError("Unknown vehicle variant")
    changes = [RecordChange.model_validate({
        "operation": ("remove" if identifier not in after else
                      "add" if identifier not in before else "replace"),
        "record_id": identifier, "record": after.get(identifier),
    }) for identifier in sorted(set(before) | set(after)) if before.get(identifier) != after.get(identifier)]
    assessment = None
    if changes:
        proposal = EngineeringProposal(
            proposal_id="read-only-twin-comparison", baseline_reference="in-memory-source",
            baseline_digest=baseline_digest(rows[0]), creator="comparison-adapter",
            created_at=datetime(2025, 6, 1, tzinfo=timezone.utc), changes=tuple(changes),
        )
        assessment = assess(proposal, rows[0])
    twins_list = [build_twin(items, variant_id) if catalog.get(variant_id, {}).get("kind") == "variant"
                  else {} for items, catalog in zip(rows, catalogs)]
    twins = (twins_list[0], twins_list[1])
    differences = compare_twins(*twins)
    source_scene = build_vehicle_scene(rows[0], variant_id, synthetic=synthetic)
    target_scene = build_vehicle_scene(rows[1], variant_id, synthetic=synthetic)
    members = [twin_members(twin) for twin in twins]
    direct = {change.record_id for change in changes}
    by_difference = [(difference, _difference_ids(difference, twins, direct)) for difference in differences]
    scenes = (source_scene, target_scene)
    report = assessment.report if assessment else {}
    for label, scene in zip(("original", "proposed"), scenes):
        paths = [path for traversal in report.get("impact", {}).get(label, {}).values()
                 for path in traversal["potentially_affected"]
                 if path["node"][0] == "record" and path["variant_context"] in (None, variant_id)]
        for node in scene.nodes:
            node.impact_paths = [{"configuration": label, **path} for path in paths
                                 if path["node"][1] == node.id]
    node_maps = [{node.id: node for node in scene.nodes} for scene in scenes]
    components = []
    for identifier in sorted(set(node_maps[0]) | set(node_maps[1])):
        pair = [nodes.get(identifier) for nodes in node_maps]
        relevant = [difference for difference, ids in by_difference if identifier in ids]
        paths = [path for node in pair if node for path in node.impact_paths]
        # Membership is authoritative even when a removed ECU still exists globally in the dataset.
        present = [identifier in identifiers for identifiers in members]
        state: ChangeState = ("added" if not present[0] and present[1] else
                 "removed" if present[0] and not present[1] else
                 "modified" if relevant or identifier in direct else
                 "potentially affected" if paths else "unchanged")
        if state == "unchanged" and any(item and item.status == "unavailable" for item in pair):
            state = "unknown/unassessed"
        anchor = next((item for item, exists in zip(pair, present) if item and exists),
                      next(item for item in pair if item is not None))
        for side, scene in enumerate(scenes):
            entry = pair[side]
            if entry is None:
                entry = anchor.model_copy(deep=True)
                entry.findings = []
                entry.impact_paths = []
                scene.nodes.append(entry)
            entry.change_state = state
            entry.present_in_view = present[side] and entry.record is not None
            entry.differences = copy.deepcopy(relevant)
            if not entry.present_in_view:
                entry.record = None
                entry.status = "unavailable"
                entry.status_text = "Not present in this variant configuration"
            entry.position = anchor.position
        components.append(ComponentComparison(
            record_id=identifier, source_record=copy.deepcopy(before.get(identifier)),
            target_record=copy.deepcopy(after.get(identifier)), present_source=present[0],
            present_target=present[1], change_state=state, differences=copy.deepcopy(relevant),
            source_findings=copy.deepcopy(pair[0].findings if pair[0] else []),
            target_findings=copy.deepcopy(pair[1].findings if pair[1] else []), impact_paths=paths,
        ))
    overlay = target_scene.model_copy(deep=True)
    # Removed markers carry their actual source record's geometry/metadata but remain explicit ghosts.
    for node in overlay.nodes:
        if node.change_state == "removed":
            original = node_maps[0].get(node.id)
            if original:
                node.position = original.position
    for scene, proposed in ((source_scene, False), (target_scene, True), (overlay, True)):
        view = vehicle_view(rows[0], variant_id, assessment, proposed)
        states = {node.id: node.change_state for node in scene.nodes}
        for component in view["components"]:
            component["state"] = states.get(component["id"], component["state"])
        scene.fallback_svg = vehicle_svg(view)
        scene.view_id = artifact_hash(scene.model_dump(mode="json"))
    traversals = [traversal for side in report.get("impact", {}).values() for traversal in side.values()]
    return VehicleComparison(
        source=source_scene, target=target_scene, overlay=overlay, differences=differences,
        components=components, traversal_truncated=any(t["truncated"] for t in traversals),
        unassessed=report.get("unassessed", []),
    )
