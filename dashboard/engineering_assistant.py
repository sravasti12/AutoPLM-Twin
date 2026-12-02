"""Read-only archived investigation panel. No public LLM or engineering execution."""

import streamlit as st

from app.public_samples import load_sample
from dashboard.vehicle_scene import SceneNode


def finding_links(sample_id: str, nodes: list[SceneNode]) -> dict[str, list[str]]:
    """Only explicit finding associations to actual records visible in the selected scene are linkable."""
    known = {node.id for node in nodes if node.record and node.record.get("id") == node.id
             and node.record.get("kind") == node.kind}
    report = load_sample(sample_id).sample.investigation
    return {finding.finding_id: sorted(known.intersection(finding.affected_records))
            for finding in report.findings}


def _inspect(key: str, allowed: tuple[str, ...]) -> None:
    selected = st.session_state.get(key)
    if selected in allowed:
        st.session_state["public-3d-component"] = selected


def render_engineering_assistant(sample_id: str, nodes: list[SceneNode]) -> None:
    artifact = load_sample(sample_id)
    report = artifact.sample.investigation
    links = finding_links(sample_id, nodes)
    with st.expander("Engineering AI Assistant", expanded=True):
        st.caption("Precomputed offline deterministic investigation example — not a live LLM session.")
        st.write(report.request)
        st.write({"Workflow stage": f"Recorded report: {report.status}",
                  "Sample": sample_id, "Artifact version": artifact.sample.version})
        st.warning("Human engineering review is required. "
                   "This panel cannot approve, promote or publish changes.")
        st.markdown("**Recorded recommendations**")
        for recommendation in report.recommendations:
            st.write(recommendation)
        st.caption("The archived projection has no per-recommendation record links. "
                   "Structured finding links below are explicit; no association is inferred from prose.")
        findings = {finding.finding_id: finding for finding in report.findings}
        if findings:
            finding_id = st.selectbox("Assistant finding", list(findings),
                                      format_func=lambda identifier: findings[identifier].rule_id,
                                      key=f"public-ai-finding-{sample_id}")
            assert finding_id is not None
            identifiers = links[finding_id]
            if identifiers:
                key = f"public-ai-record-{sample_id}-{finding_id}"
                st.selectbox("Inspect finding-linked record", identifiers, index=None, key=key,
                             on_change=_inspect, args=(key, tuple(identifiers)))
            else:
                st.info("This finding has no available record in the selected configuration view.")
        else:
            st.info("No deterministic findings recorded in this example. This is not safety approval.")
        with st.expander("Assistant evidence, findings and unresolved conditions"):
            st.json({"findings": [finding.model_dump(mode="json") for finding in report.findings],
                     "evidence": [evidence.model_dump(mode="json") for evidence in report.evidence],
                     "missing_evidence": report.missing_evidence, "uncertainties": report.uncertainties,
                     "artifact_sha256": artifact.artifact_sha256})
