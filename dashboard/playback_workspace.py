"""Recorded-only public behavior selection. Playback clock and controls remain in the iframe."""

import streamlit as st

from app.playback import LABEL, VehiclePlayback, load_playback


def render_playback_controls() -> tuple[list[dict], VehiclePlayback]:
    identifier = st.selectbox(
        "Recorded behavioral scenario", ["normal", "sensor-failure"], key="public-playback-recording"
    )
    assert identifier is not None
    records, playback = load_playback(identifier)
    st.warning(LABEL)
    st.caption(
        playback.classification + ". Only F0000-standard is recorded. "
        "Play, pause, restart, speed and timeline controls are inside the vehicle panel."
    )
    return records, playback


def render_playback_evidence(playback: VehiclePlayback) -> None:
    with st.expander("Playback provenance and unassessed behavior"):
        st.json(
            {
                "trace_id": playback.trace_id,
                "variant": playback.variant_id,
                "baseline_digest": playback.baseline_digest,
                "bundle_sha256": playback.bundle_sha256,
                "recording_hash": playback.recording_hash,
                "classification": playback.classification,
                "unassessed": playback.unassessed,
            }
        )
        st.json([event.model_dump(mode="json") for event in playback.events])
    st.caption(
        "The inspector shows unchanged configuration records. Current runtime state, signals and "
        "timestamp appear inside the vehicle panel; neither can authorize engineering changes."
    )
