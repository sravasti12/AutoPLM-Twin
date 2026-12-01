"""Read-only, evidence-bound replay inputs. Simulation runs only in the offline asset builder."""

import copy
import json
from importlib.resources import files
from pathlib import Path
from typing import Literal

import networkx as nx
from pydantic import Field

from app.demo_scenarios import load_vehicle_baseline
from app.public_samples import artifact_hash
from app.scenario_explorer import PublicModel, RuntimeEvent
from app.twin import build_twin
from app.what_if import baseline_digest

TraceId = Literal["normal", "sensor-failure"]
LABEL = "Synthetic behavioral simulation — not validated vehicle physics or live vehicle telemetry."


class TraceData(PublicModel):
    synthetic: Literal[True]
    model: Literal["fictional-speed-brake-v1"]
    events: list[RuntimeEvent] = Field(min_length=1, max_length=64)
    states: dict[str, str]
    behavior_passed: bool
    ticks: Literal[5]
    fault_at: Literal[2] | None


class Recording(PublicModel):
    trace_id: TraceId
    variant_id: Literal["F0000-standard"] = "F0000-standard"
    baseline_digest: str
    trace: TraceData


class PlaybackBundle(PublicModel):
    schema_version: Literal["1.0"] = "1.0"
    version: Literal["1.0.0"] = "1.0.0"
    synthetic: Literal[True] = True
    origin: Literal["app.twin.simulate"] = "app.twin.simulate"
    recordings: list[Recording] = Field(min_length=2, max_length=2)


class PlaybackEvent(RuntimeEvent):
    event_index: int
    evidence_id: str
    record_id: str
    source_pointer: str


class SignalEvidence(PublicModel):
    source_id: str
    target_id: str
    upstream_event_index: int
    event_index: int
    evidence_id: str
    network_path: list[str]
    signal: float | dict
    source_field: Literal["platform.network_topology"] = "platform.network_topology"


class PlaybackFrame(PublicModel):
    time: float
    event_count: int
    states: dict[str, PlaybackEvent]
    signals: list[SignalEvidence]


class VehiclePlayback(PublicModel):
    schema_version: Literal["1.0"] = "1.0"
    synthetic: Literal[True] = True
    trace_id: TraceId
    recording_hash: str
    bundle_sha256: str
    baseline_digest: str
    variant_id: Literal["F0000-standard"]
    duration: float
    events: list[PlaybackEvent]
    frames: list[PlaybackFrame]
    label: str = LABEL
    classification: Literal["Packaged recorded SimPy trace; no public simulation execution"] = (
        "Packaged recorded SimPy trace; no public simulation execution"
    )
    unassessed: list[str]


def build_playback_bundle(destination: Path) -> None:
    """Offline only: preserve existing model output; do not add signal or timing semantics."""
    from app.twin import simulate

    records = load_vehicle_baseline()
    configurations: tuple[tuple[TraceId, int | None], ...] = (("normal", None), ("sensor-failure", 2))
    recordings = [
        Recording(
            trace_id=identifier,
            baseline_digest=baseline_digest(records),
            trace=TraceData.model_validate(
                simulate(build_twin(records, "F0000-standard"), ticks=5, fault_at=fault)
            ),
        )
        for identifier, fault in configurations
    ]
    document = PlaybackBundle(recordings=recordings).model_dump(mode="json")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "playback_bundle_v1.json").write_text(json.dumps(document, indent=2) + "\n", "utf-8")
    (destination / "playback_manifest_v1.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "synthetic": True,
                "artifact_sha256": artifact_hash(document),
            },
            indent=2,
        )
        + "\n",
        "utf-8",
    )


def load_playback(identifier: str) -> tuple[list[dict], VehiclePlayback]:
    if identifier not in ("normal", "sensor-failure"):
        raise ValueError("Unknown recorded behavior")
    folder = files("app").joinpath("public_data")
    document = json.loads(folder.joinpath("playback_bundle_v1.json").read_text("utf-8"))
    manifest = json.loads(folder.joinpath("playback_manifest_v1.json").read_text("utf-8"))
    checksum = artifact_hash(document)
    if (
        manifest != {"schema_version": "1.0", "synthetic": True, "artifact_sha256": checksum}
        or manifest.get("synthetic") is not True
    ):
        raise ValueError("Recorded playback integrity failed")
    bundle = PlaybackBundle.model_validate(document)
    if {r.trace_id for r in bundle.recordings} != {"normal", "sensor-failure"}:
        raise ValueError("Duplicate or missing recording")
    index, recording = next((i, r) for i, r in enumerate(bundle.recordings) if r.trace_id == identifier)
    records = load_vehicle_baseline()
    if recording.baseline_digest != baseline_digest(records):
        raise ValueError("Recorded baseline association failed")
    twin = build_twin(records, recording.variant_id)
    hardware = [node["hardware"] for node in twin["nodes"] if node["hardware"]]
    by_function = {row["function"]: row["id"] for row in hardware}
    if len(by_function) != len(hardware) or set(by_function) != {
        "speed_sensor",
        "gateway",
        "brake",
        "cluster",
    }:
        raise ValueError("Ambiguous or unsupported recording components")
    trace = recording.trace
    times = [event.time for event in trace.events]
    last = {event.component: event.state for event in trace.events}
    if (
        times != sorted(times)
        or times[0] != 0
        or last != trace.states
        or set(last) != set(by_function)
        or trace.behavior_passed != all(s == "ACTIVE" for s in last.values())
        or trace.fault_at != (None if identifier == "normal" else 2)
    ):
        raise ValueError("Inconsistent recorded events")
    events = [
        PlaybackEvent.model_validate(
            {
                **event.model_dump(mode="json"),
                "event_index": i,
                "record_id": by_function[event.component],
                "evidence_id": f"{identifier}:event:{i:03d}",
                "source_pointer": f"/recordings/{index}/trace/events/{i}",
            }
        )
        for i, event in enumerate(trace.events)
    ]
    network = nx.Graph()
    network.add_nodes_from(sorted(by_function.values()))
    network.add_edges_from(
        sorted(tuple(edge) for edge in twin["edges"] if set(edge) <= set(by_function.values()))
    )
    frames = []
    states: dict[str, PlaybackEvent] = {}
    unassessed = {
        "Connection highlights show observed reads and a declared topology route, not transit latency.",
        "No per-hop execution, vehicle dynamics, physical braking or unrecorded signal is inferred.",
        "Only this recorded variant/baseline is supported; configuration verification is separate.",
    }
    # These reads are the explicit contract of fictional-speed-brake-v1, not graph-inferred compatibility.
    upstream = {"gateway": "speed_sensor", "brake": "gateway", "cluster": "gateway"}
    for time in sorted(set(times)):
        signals = []
        for event in (event for event in events if event.time == time):
            producer = states.get(by_function.get(upstream.get(event.component, ""), ""))
            value = event.signal.get("speed_kph") if isinstance(event.signal, dict) else event.signal
            if event.component in upstream and event.state == "ACTIVE" and value is not None:
                if (
                    producer
                    and producer.time == event.time
                    and producer.state == "ACTIVE"
                    and producer.signal == value
                    and nx.has_path(network, producer.record_id, event.record_id)
                ):
                    assert event.signal is not None
                    signals.append(
                        SignalEvidence(
                            source_id=producer.record_id,
                            target_id=event.record_id,
                            upstream_event_index=producer.event_index,
                            event_index=event.event_index,
                            evidence_id=event.evidence_id,
                            signal=copy.deepcopy(event.signal),
                            network_path=nx.shortest_path(network, producer.record_id, event.record_id),
                        )
                    )
                else:
                    unassessed.add(
                        f"{event.evidence_id}: no supported matching upstream read/route; not highlighted."
                    )
            states[event.record_id] = event
        frames.append(
            PlaybackFrame(
                time=time,
                event_count=sum(e.time <= time for e in events),
                states=copy.deepcopy(states),
                signals=signals,
            )
        )
    return records, VehiclePlayback(
        trace_id=recording.trace_id,
        recording_hash=artifact_hash(recording.model_dump(mode="json")),
        bundle_sha256=checksum,
        baseline_digest=recording.baseline_digest,
        variant_id=recording.variant_id,
        duration=times[-1],
        events=events,
        frames=frames,
        unassessed=sorted(unassessed),
    )
