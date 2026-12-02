"""Opt-in planner diagnostic using generated synthetic data; never dump raw provider messages."""

import argparse
import json
import time
from pathlib import Path

from pydantic import ValidationError

from app.data import generate
from app.investigation import TOOL_PURPOSES, LLMInvestigator, ToolCall, safe_diagnostic

FIELDS = {"calls", "rationale", "tool", "entity_id", "other_variant", "max_depth", "max_entities"}


def response_structure(value, identifiers: set[str]):
    """Retain only contract keys, known synthetic IDs/tool names, numeric bounds and text lengths."""
    if isinstance(value, dict):
        result = {key: response_structure(item, identifiers) for key, item in value.items() if key in FIELDS}
        unknown = len(set(value) - FIELDS)
        if unknown:
            result["unrecognized_field_count"] = unknown
        return result
    if isinstance(value, list):
        return [response_structure(item, identifiers) for item in value[:10]]
    if isinstance(value, str):
        if value in identifiers or value in TOOL_PURPOSES:
            return value
        return {"type": "string", "length": len(value)}
    return value if value is None or isinstance(value, (bool, int, float)) else {"type": type(value).__name__}


def validation_details(error: ValidationError, identifiers: set[str]) -> list[dict]:
    return [{
        "location": [part if isinstance(part, int) or part in FIELDS else "<unrecognized-field>"
                     for part in item["loc"]],
        "type": item["type"],
        "response_structure": response_structure(item.get("input"), identifiers),
    } for item in error.errors(include_context=False, include_url=False)]


def diagnose() -> dict:
    records = generate(1, seed=42)[1].documents()
    identifiers = {row["id"] for row in records}
    context = {
        "request": "Retrieve F0000-brake and report its recorded hardware revision.",
        "extracted": {"components": ["F0000-brake"], "variants": [],
                      "needs": ["verify", "fingerprint", "impact"]},
        "evidence": [], "kinds": {row["id"]: row["kind"] for row in records},
        "missing": [], "remaining_tool_calls": 6, "tool_contract": ToolCall.model_json_schema(),
        "proposal_available": False, "tool_purposes": TOOL_PURPOSES, "attempted_calls": [],
        "unavailable_entities": [], "unresolved_targets": ["F0000-brake"],
    }
    result: dict = {"synthetic_only": True, "context": "saved first-attempt synthetic planning context"}
    initialized = time.perf_counter()
    try:
        agent = LLMInvestigator()
    except Exception as error:
        result.update(validated=False, stage="provider_initialization", error=safe_diagnostic(error),
                      elapsed_seconds=round(time.perf_counter() - initialized, 3))
        return result
    client = agent.llm

    class Capture:
        def with_structured_output(self, schema, **kwargs):
            runnable = client.with_structured_output(schema, **kwargs)

            class Invocation:
                def invoke(self, messages):
                    raw = runnable.invoke(messages)
                    if isinstance(raw, dict):
                        message = raw.get("raw")
                        try:
                            result["response_structure"] = response_structure(
                                json.loads(getattr(message, "content", "")), identifiers
                            )
                        except (ValueError, TypeError):
                            result["response_structure"] = {"type": "non-JSON content; omitted"}
                        error = raw.get("parsing_error")
                        if isinstance(error, ValidationError):
                            result["validation"] = validation_details(error, identifiers)
                    return raw

            return Invocation()

    agent.llm = Capture()
    started = time.perf_counter()
    try:
        output = agent.decide(context)
        result.update(validated=True, response_structure=response_structure(output.model_dump(), identifiers))
    except Exception as error:
        result.update(validated=False, error=safe_diagnostic(error))
        if isinstance(error, ValidationError):
            result["validation"] = validation_details(error, identifiers)
    result["elapsed_seconds"] = round(time.perf_counter() - started, 3)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-live", action="store_true", help="Consent to one configured provider call")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.run_live:
        parser.error("--run-live is required; no provider call made")
    if args.output.exists():
        parser.error("Output already exists; choose a new path to preserve the previous diagnostic")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(diagnose(), indent=2) + "\n", encoding="utf-8")
