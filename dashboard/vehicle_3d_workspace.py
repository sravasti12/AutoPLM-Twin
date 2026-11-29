"""Public/protected reusable visual wrapper; no database writes or approval operations."""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from app.demo_scenarios import load_vehicle_baseline
from dashboard.vehicle_scene import build_vehicle_scene

vehicle_3d = components.declare_component(
    "engineering_vehicle_3d", path=str(Path(__file__).with_name("vehicle_component"))
)


def render_public_vehicle(sample_id: str) -> None:
    st.subheader("Interactive 3D Digital Twin Explorer")
    st.caption("Live deterministic checks on packaged synthetic inputs · No database or live AI access")
    try:
        records = load_vehicle_baseline(sample_id)
        variants = sorted(row["id"] for row in records if row["kind"] == "variant")
        variant = st.selectbox("3D vehicle variant", variants, key="public-3d-variant")
        scene = build_vehicle_scene(records, variant, synthetic=True)
    except (OSError, ValueError, KeyError, StopIteration):
        st.warning("The synthetic vehicle inputs are unavailable. Recorded evidence remains below.")
        return
    ids = [node.id for node in scene.nodes]
    key = "public-3d-component"
    if st.session_state.get(key) not in ids:
        st.session_state[key] = next(
            (identifier for identifier in ids if identifier.endswith("-brake")), ids[0]
        )
    canvas, inspector = st.columns([3, 1.2], gap="medium")
    with canvas:
        click = vehicle_3d(scene=scene.model_dump(mode="json"), selected_id=st.session_state[key],
                           key="public-3d-canvas", default=None)
    if (isinstance(click, dict) and click.get("id") in ids
            and click != st.session_state.get("public-3d-last-event")):
        st.session_state[key] = click["id"]
        st.session_state["public-3d-last-event"] = click
        st.rerun()
    with inspector:
        st.markdown("#### Engineering inspector")
        selected = st.selectbox("3D component", ids, key=key)
        node = next(node for node in scene.nodes if node.id == selected)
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
        st.caption("Comparison, interactive what-if and simulation playback are later-phase work.")
    st.caption(scene.label + " Geometry positions are illustrative, not measured coordinates.")
    if not any(node.kind in ("assembly", "mechanical_part") for node in scene.nodes):
        st.caption(
            "No typed mechanical parts/assemblies exist in this sample; "
            "body, chassis and wheels are decorative."
        )
