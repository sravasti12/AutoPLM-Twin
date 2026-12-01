"""Public controls for disposable, bounded synthetic assessments; never a private execution client."""

import streamlit as st

from app.public_samples import artifact_hash
from app.scenario_explorer import (
    SCENARIOS,
    ScenarioResult,
    check_scenario_baseline,
    run_scenario,
    scenario_definition,
)
from dashboard.vehicle_comparison import VehicleComparison


def _restore(identifier: str) -> None:
    for key in list(st.session_state):
        if isinstance(key, str) and (
            key.startswith("public-scenario-param-") or key == "public-3d-component"
        ):
            del st.session_state[key]
    st.session_state["public-scenario-result"] = run_scenario(identifier, restore=True).model_dump(
        mode="json"
    )


def render_scenario_controls() -> ScenarioResult:
    titles: dict[str, str] = {item.scenario_id: item.title for item in SCENARIOS}
    identifier = st.selectbox(
        "Synthetic engineering scenario",
        list(titles),
        format_func=lambda value: titles[value],
        key="public-scenario-id",
    )
    assert identifier is not None
    definition = scenario_definition(identifier)
    st.caption(definition.description)
    parameters: dict[str, str | bool] = {}
    if "software_version" in definition.editable_fields:
        parameters["software_version"] = st.selectbox(
            "Proposed software version",
            ["2.10.1", "2.11.0"],
            key=f"public-scenario-param-{identifier}-software_version",
        )
    if "hardware_revision" in definition.editable_fields:
        parameters["hardware_revision"] = st.selectbox(
            "Proposed brake hardware revision",
            ["Z", "A"],
            key=f"public-scenario-param-{identifier}-hardware_revision",
        )
    if "mechanical_revision" in definition.editable_fields:
        parameters["mechanical_revision"] = st.selectbox(
            "Proposed mount revision",
            ["R2", "R3"],
            key=f"public-scenario-param-{identifier}-mechanical_revision",
        )
        parameters["update_bom"] = st.checkbox(
            "Align the BOM revision reference",
            value=True,
            key=f"public-scenario-param-{identifier}-update_bom",
        )
    actions = st.columns(2)
    compute = actions[0].button("Assess isolated scenario", key="public-scenario-assess")
    actions[1].button(
        "Restore original baseline", key="public-scenario-restore", on_click=_restore, args=(identifier,)
    )
    saved = st.session_state.get("public-scenario-result")
    if compute or not saved or saved["scenario"]["scenario_id"] != identifier:
        expected = (
            saved["baseline_digest"] if saved and saved["scenario"]["scenario_id"] == identifier else None
        )
        with st.spinner("Checking isolated synthetic records…"):
            result = run_scenario(identifier, parameters, expected_baseline_digest=expected)
        st.session_state["public-scenario-result"] = result.model_dump(mode="json")
    else:
        result = ScenarioResult.model_validate(saved)
    check_scenario_baseline(result)
    if result.restored:
        st.info("Original synthetic baseline restored. No hypothetical change or runtime replay is active.")
    elif any(result.parameters.model_dump()[key] != value for key, value in parameters.items()):
        st.warning("Controls have pending edits. Assess the scenario to update results and the vehicle.")
    st.caption(result.computation + " · No database writes, private API or LLM calls")
    preview = result.migration_preview
    if preview.passed:
        st.success("Migration validation preview: record checks pass — not approval or promotion.")
    else:
        st.error("Migration validation preview: blocked by record findings or twin differences.")
    if preview.expected_source_policy == "hypothetical_updated_release":
        st.info(
            "This hypothetical release explicitly updates the expected source. "
            "The original baseline still differs; target-only changes would fail exact-source migration."
        )
    if result.runtime:
        st.warning(
            "Precomputed synthetic behavioral evidence — not live simulation, validated vehicle physics "
            "or telemetry. Configuration checks can pass while recorded runtime behavior fails."
        )
    return result


def apply_recorded_runtime(comparison: VehicleComparison, result: ScenarioResult) -> None:
    """Overlay only explicit hardware-function events; preserve config findings, fingerprints and deltas."""
    if result.runtime is None or comparison.overlay.variant_id != result.runtime_variant:
        return
    for node in comparison.overlay.nodes:
        if node.kind != "hardware" or not node.record:
            continue
        events = [event for event in result.runtime.events if event.component == node.record.get("function")]
        if not events:
            continue
        final = events[-1]
        node.runtime_state = final.state
        node.status = (
            "failed" if final.state == "FAILED" else "review" if final.state == "DEGRADED" else node.status
        )
        node.status_text = f"Recorded runtime {final.state}; configuration verdict is separate"
    comparison.overlay.view_id = artifact_hash(
        comparison.overlay.model_dump(mode="json", exclude={"view_id"}))


def render_scenario_evidence(result: ScenarioResult) -> None:
    with st.expander("Scenario provenance, migration-preview limits and deterministic evidence"):
        st.json(
            {
                "scenario": result.scenario.model_dump(mode="json"),
                "assessed_parameters": result.parameters.model_dump(mode="json"),
                "baseline_digest": result.baseline_digest,
                "artifact_sha256": result.artifact_sha256,
                "migration_preview": result.migration_preview.model_dump(mode="json"),
                "computation": result.computation,
                "guidance_classification": result.llm,
                "deterministic_guidance": result.recommendations,
            }
        )
        if result.assessment:
            st.json(result.assessment.report)
        if result.runtime:
            st.caption(
                "Packaged trace: app.twin.simulate(ticks=5, fault_at=2). "
                "Choose Behavioral playback for time-based replay."
            )
            st.json(result.runtime.model_dump(mode="json"))
