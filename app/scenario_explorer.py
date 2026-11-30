"""Bounded public synthetic experiments. No HTTP, MongoDB, provider or publication operations."""

import copy
import json
from datetime import datetime, timezone
from importlib.resources import files
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.demo_scenarios import load_vehicle_baseline
from app.models import Dataset, Finding
from app.public_samples import artifact_hash
from app.twin import build_twin, compare_twins, scenario_records
from app.verification import verify
from app.what_if import Assessment, EngineeringProposal, RecordChange, assess, baseline_digest

ScenarioId = Literal[
    "equivalent",
    "compatible-update",
    "incompatible-hardware",
    "missing-ecu",
    "missing-dependency",
    "mechanical-change",
    "impact-propagation",
    "runtime-sensor",
]


class PublicModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)


class ScenarioDefinition(PublicModel):
    version: Literal["1.0.0"] = "1.0.0"
    synthetic: Literal[True] = True
    scenario_id: ScenarioId
    title: str
    description: str
    baseline: Literal["electronic", "mixed"] = "electronic"
    editable_fields: tuple[str, ...] = ()


SCENARIOS = (
    ScenarioDefinition(
        scenario_id="equivalent",
        title="Equivalent source and target",
        description="No configuration changes; record checks are not approval.",
    ),
    ScenarioDefinition(
        scenario_id="compatible-update",
        title="Compatible expected software update",
        description="Update the brake software version and the hypothetical expected release. "
        "The original baseline stays unchanged.",
        editable_fields=("software_version",),
    ),
    ScenarioDefinition(
        scenario_id="incompatible-hardware",
        title="Incompatible ECU hardware revision",
        description="Existing software support and release rules assess the proposed revision.",
        editable_fields=("hardware_revision",),
    ),
    ScenarioDefinition(
        scenario_id="missing-ecu",
        title="Missing brake ECU",
        description="Remove the declared brake record while preserving references for diagnosis.",
    ),
    ScenarioDefinition(
        scenario_id="missing-dependency",
        title="Missing software dependency",
        description="Remove the gateway software required by the brake software.",
    ),
    ScenarioDefinition(
        scenario_id="mechanical-change",
        title="Mechanical revision and BOM change",
        description="Use the existing mount/front/chassis fixture and optionally align BOM revision.",
        baseline="mixed",
        editable_fields=("mechanical_revision", "update_bom"),
    ),
    ScenarioDefinition(
        scenario_id="impact-propagation",
        title="Gateway change and dependency exposure",
        description="A gateway software release change exposes actual reverse-dependency paths.",
        editable_fields=("software_version",),
    ),
    ScenarioDefinition(
        scenario_id="runtime-sensor",
        title="Recorded runtime sensor failure",
        description="Replay evidence from the existing synthetic SimPy model; no simulation runs here.",
    ),
)


class ScenarioOptions(PublicModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)
    software_version: Literal["2.10.1", "2.11.0"] = "2.10.1"
    hardware_revision: Literal["A", "Z"] = "Z"
    mechanical_revision: Literal["R2", "R3"] = "R2"
    update_bom: bool = True


class RuntimeEvent(PublicModel):
    time: float = Field(ge=0, le=10)
    component: Literal["speed_sensor", "gateway", "brake", "cluster"]
    state: Literal["INITIALIZING", "READY", "ACTIVE", "DEGRADED", "FAILED"]
    signal: float | dict | None = None


class RecordedRuntime(PublicModel):
    synthetic: Literal[True]
    model: Literal["fictional-speed-brake-v1"]
    events: list[RuntimeEvent] = Field(max_length=64)
    states: dict[str, str]
    behavior_passed: bool
    ticks: Literal[5]
    fault_at: Literal[2]


class ScenarioBundle(PublicModel):
    schema_version: Literal["1.0"] = "1.0"
    version: Literal["1.0.0"] = "1.0.0"
    synthetic: Literal[True] = True
    mechanical_origin: Literal["tests/unit/test_mechanical.py::mechanical_records"]
    electronic_digest: str
    mechanical_baseline: Dataset
    runtime_origin: Literal["app.twin.simulate(ticks=5, fault_at=2)"]
    runtime_variant: Literal["F0000-standard"]
    runtime_baseline_digest: str
    runtime: RecordedRuntime


class MigrationPreview(PublicModel):
    scope: Literal["synthetic_record_checks_only"] = "synthetic_record_checks_only"
    passed: bool
    expected_source_policy: Literal["original", "hypothetical_updated_release"]
    expected_source_digest: str
    findings: list[Finding]
    twin_differences: dict[str, list[dict]]
    approval: Literal["not_available"] = "not_available"
    unchecked: tuple[str, ...] = (
        "Source-row provenance reconciliation",
        "Staging digest and concurrency lock",
        "Authenticated human approval",
        "Publication verification and audit",
    )


class ScenarioResult(PublicModel):
    schema_version: Literal["1.0"] = "1.0"
    synthetic: Literal[True] = True
    scenario: ScenarioDefinition
    parameters: ScenarioOptions
    restored: bool
    baseline: Dataset
    candidate: Dataset
    baseline_digest: str
    artifact_sha256: str
    assessment: Assessment | None
    migration_preview: MigrationPreview
    runtime: RecordedRuntime | None = None
    runtime_variant: Literal["F0000-standard"] | None = None
    recommendations: list[str]
    computation: Literal["Live deterministic Python on disposable synthetic copies"] = (
        "Live deterministic Python on disposable synthetic copies"
    )
    llm: Literal["Not invoked; verifier remediation is deterministic guidance"] = (
        "Not invoked; verifier remediation is deterministic guidance"
    )


def scenario_definition(identifier: str) -> ScenarioDefinition:
    definition = next((item for item in SCENARIOS if item.scenario_id == identifier), None)
    if definition is None:
        raise ValueError("Unknown public scenario")
    return definition


def build_scenario_bundle(destination: Path) -> None:
    """Offline packaging only. Adapt the established test fixture, not private engineering data."""
    from app.twin import simulate

    source = load_vehicle_baseline()
    mixed = copy.deepcopy(source)
    mixed.extend(
        [
            {
                "kind": "mechanical_part",
                "id": "M-MOUNT",
                "part_number": "SYN-MOUNT",
                "revision": "R1",
                "mass_kg": 0.4,
            },
            {"kind": "assembly", "id": "M-CHASSIS", "part_number": "SYN-CHASSIS", "revision": "R1"},
            {"kind": "assembly", "id": "M-FRONT", "part_number": "SYN-FRONT", "revision": "R1"},
            {
                "kind": "bom",
                "id": "M-BOM",
                "domain": "mechanical",
                "assembly_id": "M-CHASSIS",
                "edges": [
                    {"parent": "M-CHASSIS", "child": "M-FRONT", "quantity": 2, "revision": "R1"},
                    {"parent": "M-FRONT", "child": "M-MOUNT", "quantity": 3, "revision": "R1"},
                ],
                "effective_date": "2025-02-01",
                "expected_leaf_quantity": 6,
            },
        ]
    )
    next(row for row in mixed if row["id"] == "F0000-standard")["mechanical_bom_ids"] = ["M-BOM"]
    bundle = ScenarioBundle(
        mechanical_origin="tests/unit/test_mechanical.py::mechanical_records",
        electronic_digest=baseline_digest(source),
        mechanical_baseline=Dataset.model_validate({"records": mixed}),
        runtime_origin="app.twin.simulate(ticks=5, fault_at=2)",
        runtime_variant="F0000-standard",
        runtime_baseline_digest=baseline_digest(source),
        runtime=RecordedRuntime.model_validate(
            simulate(build_twin(source, "F0000-standard"), ticks=5, fault_at=2)
        ),
    ).model_dump(mode="json")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "scenario_bundle_v1.json").write_text(json.dumps(bundle, indent=2) + "\n", "utf-8")
    (destination / "scenario_manifest_v1.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "synthetic": True,
                "artifact_sha256": artifact_hash(bundle),
            },
            indent=2,
        )
        + "\n",
        "utf-8",
    )


def load_scenario_bundle() -> tuple[ScenarioBundle, str]:
    folder = files("app").joinpath("public_data")
    data = json.loads(folder.joinpath("scenario_bundle_v1.json").read_text("utf-8"))
    manifest = json.loads(folder.joinpath("scenario_manifest_v1.json").read_text("utf-8"))
    checksum = artifact_hash(data)
    if (
        manifest != {"schema_version": "1.0", "synthetic": True, "artifact_sha256": checksum}
        or manifest.get("synthetic") is not True
    ):
        raise ValueError("Public scenario artifact integrity failed")
    bundle = ScenarioBundle.model_validate(data)
    electronic = baseline_digest(load_vehicle_baseline())
    if bundle.electronic_digest != electronic or bundle.runtime_baseline_digest != electronic:
        raise ValueError("Scenario baseline association failed")
    mixed = bundle.mechanical_baseline.documents()
    if len(mixed) > 32 or len({r["id"] for r in mixed}) != len(mixed) or verify(mixed):
        raise ValueError("Synthetic mechanical baseline failed validation")
    final = {event.component: event.state for event in bundle.runtime.events}
    if (
        final != bundle.runtime.states
        or bundle.runtime.behavior_passed != all(s == "ACTIVE" for s in final.values())
        or set(final) != {"speed_sensor", "gateway", "brake", "cluster"}
    ):
        raise ValueError("Recorded runtime evidence is inconsistent")
    return bundle, checksum


def run_scenario(
    identifier: str,
    parameters: dict | None = None,
    *,
    restore: bool = False,
    expected_baseline_digest: str | None = None,
) -> ScenarioResult:
    definition = scenario_definition(identifier)
    supplied = parameters or {}
    if set(supplied) - set(definition.editable_fields):
        raise ValueError("Unsupported scenario controls")
    options = ScenarioOptions.model_validate(supplied)
    bundle, checksum = load_scenario_bundle()
    original = (
        bundle.mechanical_baseline.documents() if definition.baseline == "mixed" else load_vehicle_baseline()
    )
    original_digest = baseline_digest(original)
    if expected_baseline_digest is not None and expected_baseline_digest != original_digest:
        raise ValueError("Synthetic baseline changed; restore the baseline")
    candidate = copy.deepcopy(original)
    by_id = {row["id"]: row for row in candidate}
    if not restore:
        if identifier in ("compatible-update", "impact-propagation"):
            identifier_sw = "F0000-brake-sw" if identifier == "compatible-update" else "F0000-gateway-sw"
            by_id[identifier_sw]["version"] = options.software_version
        elif identifier == "incompatible-hardware":
            candidate = scenario_records(original, "F0000-standard", "incorrect_revision")
            next(r for r in candidate if r["id"] == "F0000-brake")["hardware_revision"] = (
                options.hardware_revision
            )
        elif identifier == "missing-ecu":
            candidate = scenario_records(original, "F0000-standard", "missing_ecu")
        elif identifier == "missing-dependency":
            candidate = [row for row in candidate if row["id"] != "F0000-gateway-sw"]
        elif identifier == "mechanical-change":
            by_id["M-MOUNT"]["revision"] = options.mechanical_revision
            if options.update_bom:
                by_id["M-BOM"]["edges"][1]["revision"] = options.mechanical_revision
    candidate = Dataset.model_validate({"records": candidate}).documents()
    before, after = ({row["id"]: row for row in rows} for rows in (original, candidate))
    changes = tuple(
        RecordChange.model_validate(
            {
                "operation": "remove" if key not in after else "add" if key not in before else "replace",
                "record_id": key,
                "record": after.get(key),
            }
        )
        for key in sorted(set(before) | set(after))
        if before.get(key) != after.get(key)
    )
    assessment = None
    if changes:
        proposal = EngineeringProposal(
            proposal_id=f"public-synthetic-{identifier}",
            baseline_reference=f"packaged:{bundle.version}",
            baseline_digest=original_digest,
            creator="public-synthetic-demo",
            created_at=datetime(2025, 6, 1, tzinfo=timezone.utc),
            changes=changes,
        )
        assessment = assess(proposal, original)
    expected = candidate if identifier == "compatible-update" and not restore else original
    findings = verify(candidate, reference=expected)
    twins = {}
    for row in expected:
        if row["kind"] == "variant":
            twins[row["id"]] = compare_twins(
                build_twin(expected, row["id"]), build_twin(candidate, row["id"])
            )
    preview = MigrationPreview(
        passed=not findings and not any(twins.values()),
        expected_source_policy="hypothetical_updated_release" if expected is candidate else "original",
        expected_source_digest=baseline_digest(expected),
        findings=findings,
        twin_differences=twins,
    )
    return ScenarioResult(
        scenario=definition,
        parameters=options,
        restored=restore,
        baseline=Dataset.model_validate({"records": original}),
        candidate=Dataset.model_validate({"records": candidate}),
        baseline_digest=original_digest,
        artifact_sha256=checksum,
        assessment=assessment,
        migration_preview=preview,
        runtime=bundle.runtime if identifier == "runtime-sensor" and not restore else None,
        runtime_variant=bundle.runtime_variant if identifier == "runtime-sensor" and not restore else None,
        recommendations=sorted({finding.remediation for finding in findings}),
    )


def check_scenario_baseline(result: ScenarioResult) -> None:
    """Reject stale session results before displaying them; no persistent proposal or write exists."""
    bundle, checksum = load_scenario_bundle()
    current = (
        bundle.mechanical_baseline.documents()
        if result.scenario.baseline == "mixed"
        else load_vehicle_baseline()
    )
    if (
        result.artifact_sha256 != checksum
        or result.baseline_digest != baseline_digest(current)
        or baseline_digest(result.baseline.documents()) != result.baseline_digest
    ):
        raise ValueError("Stored synthetic assessment is stale; restore baseline")
