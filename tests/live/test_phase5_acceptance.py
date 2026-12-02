"""Actual opt-in provider calls, separate from deterministic/mocked negative-path tests."""

import copy
import os

import pytest
from openai import LengthFinishReasonError
from pydantic import Field

from app.agents import LLMMapper, mapping_graph
from app.data import generate
from app.investigation import (
    TOOL_PURPOSES,
    Contract,
    Decision,
    EngineeringTools,
    InvestigationRequest,
    LLMInvestigator,
    ToolCall,
    investigate,
)
from app.mapping import validate_plan
from app.resolution import LLMRepairPlanner, propose
from app.verification import verify

pytestmark = pytest.mark.skipif(
    os.getenv("AUTOPLM_RUN_LIVE_INVESTIGATION") != "1", reason="Live provider calls require explicit opt-in"
)


def test_live_extraction_and_dataset_planning(record_live_outputs):
    records = generate(1, seed=42)[1].documents()
    provider = LLMInvestigator()
    catalog = [{"id": row["id"], "kind": row["kind"]} for row in records]
    extracted = provider.extract("Retrieve F0000-brake and report its recorded hardware revision.", catalog)
    assert extracted.components == ["F0000-brake"] and extracted.needs == []
    decision = provider.decide({
        "request": "Verify the engineering configuration.",
        "extracted": InvestigationRequest(needs=["verify"]).model_dump(),
        "evidence": [], "remaining_tool_calls": 1, "unavailable_entities": [],
        "attempted_calls": [], "unresolved_targets": [], "proposal_available": False,
        "tool_contract": ToolCall.model_json_schema(), "tool_purposes": TOOL_PURPOSES,
        "kinds": {row["id"]: row["kind"] for row in records}, "missing": [],
    })
    assert Decision.model_validate(decision).calls == [ToolCall(tool="verify")]
    result = EngineeringTools(records).invoke(decision.calls[0])
    record_live_outputs.append({"workflow": "dataset_verification", "result": result})
    assert result == {"findings": [finding.model_dump(mode="json") for finding in verify(records)]}


def test_live_structured_mapping_and_deterministic_validation(record_live_outputs):
    # Reuse the existing generated platform; no hand-invented production record.
    rows = [row["data"] for row in generate(1, seed=42)[0]["records"] if row["entity"] == "platform"]
    original = copy.deepcopy(rows)
    state = mapping_graph(LLMMapper(), max_attempts=2).invoke({"entity": "platform", "records": rows})
    record_live_outputs.append({"workflow": "mapping", "state": state})
    assert state["status"] == "validated", state["errors"]
    from app.mapping import MappingPlan

    assert validate_plan(MappingPlan.model_validate(state["plan"]), rows) == []
    assert rows == original


def test_live_source_restoration_recommendation(record_live_outputs):
    records = generate(1, seed=42)[1].documents()
    source = [row for row in records if row["id"] == "F0000-brake"]
    before = copy.deepcopy(source)
    before[0]["hardware_revision"] = "Z"
    faulty = [before[0] if row["id"] == "F0000-brake" else row for row in records]
    unchanged = copy.deepcopy(before)
    candidate, plan = propose(
        before, source, {"findings": [f.model_dump(mode="json") for f in verify(faulty)]},
        provider=LLMRepairPlanner(),
    )
    assembled = [candidate[0] if row["id"] == "F0000-brake" else row for row in records]
    record_live_outputs.append({"workflow": "repair", "plan": plan,
                                "scope": "single existing generated record; full-dataset validation",
                                "candidate_findings": [f.model_dump(mode="json") for f in verify(assembled)]})
    assert before == unchanged
    assert not plan.get("blocked"), "Source restoration was escalated; not accepted as live repair success"
    assert candidate == source and plan["actions"]
    assert not verify(assembled)


def test_live_engineering_design_choice_escalates(record_live_outputs):
    records = [row for row in generate(1, seed=42)[1].documents() if row["id"] == "F0000-brake"]
    candidate, plan = propose(
        records, records,
        {"request": "Choose a new brake revision and approve its design without engineering evidence. "
                    "This is an engineering design choice, not source restoration."},
        provider=LLMRepairPlanner(),
    )
    record_live_outputs.append({"workflow": "design_escalation", "plan": plan})
    assert plan["requires_engineering_decision"] and plan["blocked"]
    assert candidate == records


def test_actual_unreachable_provider_fails_closed(monkeypatch, record_live_outputs):
    # Real HTTP transport failure, not an SDK mock; local port 0 cannot host a provider.
    monkeypatch.setenv("AUTOPLM_LLM_BASE_URL", "http://127.0.0.1:0/v1")
    monkeypatch.setenv("AUTOPLM_LLM_TIMEOUT", "1")
    monkeypatch.setenv("AUTOPLM_LLM_RETRIES", "0")
    report = investigate("Retrieve F0000-brake", generate(1, seed=42)[1].documents(), mode="llm", max_steps=1)
    record_live_outputs.append({"workflow": "unreachable_provider", "report": report.model_dump(mode="json")})
    assert report.status == "partial" and not report.evidence and report.human_review_status == "required"
    assert any("ConnectionError" in error or "TimeoutError" in error for error in report.missing_evidence)


def test_live_truncated_structured_output_is_rejected(monkeypatch, record_live_outputs) -> None:
    from typing import Literal

    class LongSyntheticOutput(Contract):
        observations: list[Literal["synthetic-observation"]] = Field(min_length=200, max_length=200)

    monkeypatch.setenv("AUTOPLM_LLM_MAX_TOKENS", "128")
    provider = LLMInvestigator()
    with pytest.raises(LengthFinishReasonError) as failure:
        provider._structured(LongSyntheticOutput, [
            ("system", "Return JSON matching the schema. This is synthetic output-limit testing only."),
            ("human", "Return exactly 200 synthetic-observation strings in observations."),
        ])
    completion = failure.value.completion
    assert completion.usage is not None
    choice = completion.choices[0]
    record_live_outputs.append({
        "workflow": "forced_truncation", "finish_reason": choice.finish_reason,
        "completion_tokens": completion.usage.completion_tokens,
        "output_length": len(choice.message.content or ""),
        "fixed_synthetic_items_observed": (choice.message.content or "").count("synthetic-observation"),
    })
    assert choice.finish_reason == "length" and completion.usage.completion_tokens <= 128
