"""Opt-in synthetic-only live observations; no credentials, messages or hidden reasoning."""

import json
import os
import time

import pytest
from openai import LengthFinishReasonError
from pydantic import ValidationError

from app.agents import LLMMapper
from app.investigation import LLMInvestigator, StructuredResponseError, safe_diagnostic
from app.resolution import LLMRepairPlanner


@pytest.fixture(autouse=True)
def record_live_outputs(monkeypatch, tmp_path):
    if os.getenv("AUTOPLM_RUN_LIVE_INVESTIGATION") != "1":
        yield []
        return
    observations = []

    def observe(owner, method):
        original = getattr(owner, method)

        def wrapped(self, *args, **kwargs):
            item = {"stage": f"{owner.__name__}.{method}"}
            if owner is LLMInvestigator:
                item["schema"] = args[0].__name__
                item["prompt_characters"] = sum(len(message[1]) for message in args[1])
            client = self.llm
            if owner is not LLMInvestigator:
                class MeasuredInvocation:
                    def invoke(self, messages):
                        item["prompt_characters"] = sum(len(message[1]) for message in messages)
                        return client.invoke(messages)

                self.llm = MeasuredInvocation()
            started = time.perf_counter()
            try:
                result = original(self, *args, **kwargs)
                item.update(schema_valid=True, output=result.model_dump(mode="json"))
                return result
            except Exception as error:
                invalid = isinstance(
                    error, (ValidationError, StructuredResponseError, LengthFinishReasonError)
                )
                item.update(schema_valid=False if invalid else None, error=safe_diagnostic(error))
                if isinstance(error, ValidationError):
                    item["validation"] = [
                        {"location": list(entry["loc"]), "type": entry["type"]}
                        for entry in error.errors(
                            include_input=False, include_context=False, include_url=False
                        )
                    ]
                raise
            finally:
                self.llm = client
                item["elapsed_seconds"] = round(time.perf_counter() - started, 3)
                observations.append(item)

        monkeypatch.setattr(owner, method, wrapped)

    observe(LLMInvestigator, "_structured")
    observe(LLMMapper, "propose")
    observe(LLMRepairPlanner, "propose")
    try:
        yield observations
    finally:
        payload = {"synthetic_only": True, "model": os.getenv("AUTOPLM_LLM_MODEL"),
                   "observations": observations}
        (tmp_path / "live-observations.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
