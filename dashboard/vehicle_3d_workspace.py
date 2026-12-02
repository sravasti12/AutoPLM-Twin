"""Public/protected reusable visual wrapper; no database writes or approval operations."""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from app.demo_scenarios import load_vehicle_pair
from dashboard.engineering_assistant import render_engineering_assistant
from dashboard.playback_workspace import render_playback_controls, render_playback_evidence
from dashboard.scenario_workspace import (
    apply_recorded_runtime,
    render_scenario_controls,
    render_scenario_evidence,
)
from dashboard.vehicle_comparison import build_vehicle_comparison

vehicle_3d = components.declare_component(
    "engineering_vehicle_3d", path=str(Path(__file__).with_name("vehicle_component"))
)


def render_public_vehicle(sample_id: str) -> None:
    st.subheader("Interactive 3D Digital Twin Explorer")
    st.caption("Live deterministic checks on packaged synthetic inputs · No database or live AI access")
    try:
        context = st.selectbox("Engineering view",
                               ["Recorded migration comparison", "Isolated what-if scenarios",
                                "Behavioral playback"],
                               key="public-3d-context")
        playback_pair = render_playback_controls() if context == "Behavioral playback" else None
        playback = playback_pair[1] if playback_pair else None
        result = render_scenario_controls() if context == "Isolated what-if scenarios" else None
        source, target = ((playback_pair[0], playback_pair[0]) if playback_pair else
                          (result.baseline.documents(), result.candidate.documents()) if result
                          else load_vehicle_pair(sample_id))
        variants = ([playback.variant_id] if playback else
                    sorted({row["id"] for row in source + target if row["kind"] == "variant"}))
        if st.session_state.get("public-3d-variant") not in variants:
            st.session_state["public-3d-variant"] = variants[0]
        variant = st.selectbox("3D vehicle variant", variants, key="public-3d-variant")
        comparison = build_vehicle_comparison(source, target, variant, synthetic=True)
        if result:
            apply_recorded_runtime(comparison, result)
            if result.runtime and variant != result.runtime_variant:
                st.warning(f"Recorded behavior exists only for {result.runtime_variant}; "
                           "runtime for this selected variant is unassessed.")
        mode = "Behavioral playback" if playback else st.selectbox(
            "3D comparison view", ["Difference overlay", "Side-by-side", "Source", "Migrated target"],
            key="public-3d-view")
        if result and result.runtime and mode in ("Source", "Migrated target"):
            st.caption("Recorded runtime coloring appears in Difference overlay or Side-by-side. "
                       "Base views retain configuration status.")
        scene = comparison.source if mode == "Source" else comparison.target if mode == "Migrated target" \
            else comparison.overlay
    except (OSError, ValueError, KeyError, StopIteration):
        st.warning("The synthetic vehicle inputs are unavailable. Recorded evidence remains below.")
        return
    ids = [node.id for node in scene.nodes]
    key = "public-3d-component"
    if st.session_state.get(key) not in ids:
        st.session_state[key] = next(
            (identifier for identifier in ids if identifier.endswith("-brake")), ids[0]
        )
    if mode == "Side-by-side":
        canvas, inspector = st.container(), st.container()
    else:
        canvas, inspector = st.columns([3, 1.2], gap="medium")
    with canvas:
        click = vehicle_3d(scene=scene.model_dump(mode="json"), selected_id=st.session_state[key],
                           source_scene=comparison.source.model_dump(mode="json") if mode == "Side-by-side"
                           else None, comparison_mode=mode,
                           playback=playback.model_dump(mode="json") if playback else None,
                           key="public-3d-canvas", default=None)
    if (isinstance(click, dict) and click.get("id") in ids
            and click != st.session_state.get("public-3d-last-event")):
        st.session_state[key] = click["id"]
        st.session_state["public-3d-last-event"] = click
        st.rerun()
    with inspector:
        if context == "Recorded migration comparison":
            render_engineering_assistant(sample_id, scene.nodes)
        st.markdown("#### Engineering inspector")
        selected = st.selectbox("3D component", ids, key=key)
        node = next(node for node in scene.nodes if node.id == selected)
        delta = next(item for item in comparison.components if item.record_id == selected)
        st.write(node.name)
        st.caption(f"{node.kind} · {node.status_text}")
        record = node.record or {}
        st.write({"ID": node.id, "Variant": variant,
                  "Revision": record.get("hardware_revision", record.get("revision", "Unavailable")),
                  "Software version": record.get("version", "Unavailable"),
                  "Supplier": record.get("supplier", "Unavailable"),
                  "Lifecycle": record.get("lifecycle", record.get("release_status", "Unavailable"))})
        with st.expander("Record, relationships and verification evidence"):
            st.json(node.model_dump(mode="json"))
        st.caption(f"Configuration change: {delta.change_state} | "
                   f"Source membership: {delta.present_source} | "
                   f"Target membership: {delta.present_target}")
        st.json({"source_record": delta.source_record, "target_record": delta.target_record,
                 "precise_twin_differences": delta.differences})
        with st.expander("Source/target findings and potential exposure paths"):
            st.json({"source_findings": delta.source_findings, "target_findings": delta.target_findings,
                     "impact_paths": delta.impact_paths})
        st.caption("Configuration findings are separate from recorded runtime behavior. "
                   "Playback is available in the Behavioral playback view.")
    st.write(f"Authoritative twin differences: {len(comparison.differences)}")
    st.caption(comparison.label)
    if not comparison.differences:
        st.info("No twin differences for the selected variant. This is not engineering approval.")
    if comparison.traversal_truncated:
        st.warning("Impact traversal reached an existing bound; exposure paths are incomplete.")
    with st.expander("Comparison fingerprints, all differences and unassessed scope"):
        st.json({"source_fingerprint": comparison.source.fingerprint,
                 "target_fingerprint": comparison.target.fingerprint,
                 "differences": comparison.differences, "unassessed": comparison.unassessed})
    st.caption(scene.label + " Geometry positions are illustrative, not measured coordinates.")
    if result:
        render_scenario_evidence(result)
    if playback:
        render_playback_evidence(playback)
    if not any(node.kind in ("assembly", "mechanical_part") for node in scene.nodes):
        st.caption(
            "No typed mechanical parts/assemblies exist in this sample; "
            "body, chassis and wheels are decorative."
        )
