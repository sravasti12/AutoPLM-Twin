"""Opt-in provider smoke test; never enabled by credentials alone."""

import copy
import os
import time

import pytest

from app.data import generate
from app.investigation import investigate
from app.verification import verify


@pytest.mark.skipif(os.getenv("AUTOPLM_RUN_LIVE_INVESTIGATION") != "1", reason="Live LLM test is opt-in")
def test_configured_live_investigation(record_live_outputs):
    assert os.getenv("AUTOPLM_LLM_MODEL") and os.getenv("OPENAI_API_KEY"), (
        "Configure provider before opting in"
    )
    records = generate(1, seed=42)[1].documents()
    original = copy.deepcopy(records)
    started = time.perf_counter()
    report = investigate(
        "Retrieve F0000-brake and report its recorded hardware revision.",
        records,
        mode="llm",
        max_steps=6,
    )
    findings = verify(records)
    record_live_outputs.append({"workflow": "complete_investigation_path",
                                "report": report.model_dump(mode="json"),
                                "deterministic_check": "Independent test-harness verification",
                                "findings": [item.model_dump(mode="json") for item in findings],
                                "baseline_unchanged": records == original,
                                "elapsed_seconds": round(time.perf_counter() - started, 3)})
    assert not findings and records == original
    assert report.status == "complete", report.missing_evidence
    assert report.evidence and len(report.evidence) <= 6, report.missing_evidence
    assert report.reasoning_status == "validated", report.missing_evidence
    assert all(e.status == "ok" for e in report.evidence)
    assert "F0000-brake" in report.identified_components
    assert report.human_review_status == "required"
