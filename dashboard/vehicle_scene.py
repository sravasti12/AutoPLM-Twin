"""Typed presentation adapter. Compatibility and relationships come from Python domain results."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.dependencies import build_dependency_graph
from app.verification import verify
from dashboard.vehicle import vehicle_svg, vehicle_view

Status = Literal["verified", "failed", "review", "unavailable"]
ChangeState = Literal["unchanged", "modified", "added", "removed", "potentially affected",
                      "unknown/unassessed"]


class SceneNode(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    name: str
    kind: str
    function: str | None
    position: tuple[float, float, float]
    status: Status
    status_text: str
    record: dict | None
    relationships: list[dict]
    findings: list[dict]
    applicability: list[str]
    electronic_configuration: list[dict]
    change_state: ChangeState = "unchanged"
    present_in_view: bool = True
    differences: list[dict] = Field(default_factory=list)
    impact_paths: list[dict] = Field(default_factory=list)
    runtime_state: str | None = None


class VehicleScene(BaseModel):
    model_config = ConfigDict(extra="forbid")
    schema_version: Literal["1.0"] = "1.0"
    synthetic: bool
    variant_id: str
    fingerprint: str
    nodes: list[SceneNode] = Field(max_length=256)
    edges: list[dict]
    diagnostics: list[dict]
    fallback_svg: str
    view_id: str = ""
    label: str = "Illustrative configuration twin; not OEM CAD, vehicle physics or engineering approval."


def build_vehicle_scene(records: list[dict], variant_id: str, *, synthetic: bool = False) -> VehicleScene:
    view = vehicle_view(records, variant_id)
    findings = [finding.model_dump(mode="json") for finding in verify(records)]
    graph = build_dependency_graph(records)
    by_id = {row["id"]: row for row in records}
    slots = {"speed_sensor": (-1.7, .5, -1.05), "brake": (1.55, .5, -1.05),
             "gateway": (0, .65, 0), "cluster": (1.15, 1.15, .15)}
    nodes = []
    for index, component in enumerate(view["components"]):
        record = component["record"]
        function = (record or {}).get("function")
        if component["type"] == "software":
            hardware = next((row for row in records if row["kind"] == "hardware" and any(
                node["id"] == row["id"] for node in component["electronic_configuration"]
            )), None)
            function = (hardware or {}).get("function")
        position = slots.get(function or "", (-2.15 + (index % 5) * 1.05, 1.8 + .35 * (index // 5), 1.2))
        if component["type"] == "software":
            position = (position[0], position[1] + .35, position[2] + .25)
        relevant = [finding for finding in findings if component["id"] in finding["affected_records"]]
        unresolved = any(edge["resolution"] != "resolved" for edge in component["relationships"])
        status: Status = "verified"
        text = "Passed modeled engineering checks; not approval"
        if not record or unresolved or any(f["verification_status"] == "unknown" for f in relevant):
            status, text = "unavailable", "Missing record or unassessed relationship"
        elif relevant:
            status, text = "failed", "Failed deterministic engineering verification"
        elif component["type"] not in ("hardware", "software", "mechanical_part", "assembly"):
            status, text = "unavailable", "Context record; no physical component compatibility verdict"
        nodes.append(SceneNode(
            id=component["id"], name=component["name"], kind=component["type"], function=function,
            position=position, status=status, status_text=text, record=record,
            relationships=component["relationships"], findings=relevant,
            applicability=component["applicability"]["original"],
            electronic_configuration=component["electronic_configuration"],
            change_state=component["state"], impact_paths=component["paths"],
        ))
    identifiers = {node.id for node in nodes}
    edges = [data["edge"].model_dump(mode="json") for *_, data in graph.graph.edges(data=True)
             if data["edge"].source == ("record", data["edge"].source[-1])
             and data["edge"].target == ("record", data["edge"].target[-1])
             and data["edge"].source[-1] in identifiers and data["edge"].target[-1] in identifiers]
    assert all(node.record is None or by_id[node.id] == node.record for node in nodes)
    return VehicleScene(
        synthetic=synthetic, variant_id=variant_id,
        fingerprint=view["snapshot"].get("fingerprint", "unavailable"),
        nodes=nodes, edges=edges, diagnostics=[issue.model_dump(mode="json") for issue in graph.issues],
        fallback_svg=vehicle_svg(view),
    )
