from unittest.mock import patch

import pytest

from app.agents import LLMMapper
from app.investigation import Decision, LLMInvestigator
from app.llm_config import execution_settings
from app.resolution import LLMRepairPlanner


@pytest.mark.parametrize("provider", [LLMMapper, LLMRepairPlanner, LLMInvestigator])
def test_all_providers_use_the_same_bounded_execution_settings(monkeypatch, provider):
    monkeypatch.setenv("AUTOPLM_LLM_MODEL", "mocked-model")
    monkeypatch.setenv("OPENAI_API_KEY", "mocked-secret")
    monkeypatch.setenv("AUTOPLM_LLM_TIMEOUT", "120")
    monkeypatch.setenv("AUTOPLM_LLM_RETRIES", "0")
    monkeypatch.setenv("AUTOPLM_LLM_MAX_TOKENS", "1024")
    with patch("langchain_openai.ChatOpenAI") as factory:
        provider()
    assert factory.call_args.kwargs["timeout"] == 120
    assert factory.call_args.kwargs["max_retries"] == 0
    assert factory.call_args.kwargs["max_tokens"] == 1024


@pytest.mark.parametrize("name,value", [
    ("AUTOPLM_LLM_TIMEOUT", "nan"), ("AUTOPLM_LLM_TIMEOUT", "121"),
    ("AUTOPLM_LLM_RETRIES", "3"), ("AUTOPLM_LLM_RETRIES", "-1"),
    ("AUTOPLM_LLM_MAX_TOKENS", "127"), ("AUTOPLM_LLM_MAX_TOKENS", "8193"),
])
def test_settings_reject_out_of_bounds_values(monkeypatch, name, value):
    monkeypatch.setenv(name, value)
    with pytest.raises(ValueError):
        execution_settings()


def test_bounded_defaults(monkeypatch):
    for key in ("AUTOPLM_LLM_TIMEOUT", "AUTOPLM_LLM_RETRIES", "AUTOPLM_LLM_MAX_TOKENS",
                "AUTOPLM_LLM_TOKEN_PARAMETER"):
        monkeypatch.delenv(key, raising=False)
    assert execution_settings() == {"timeout": 45, "max_retries": 1, "max_tokens": 2048}


@pytest.mark.parametrize("structured", [False, True])
def test_legacy_token_cap_reaches_the_wire_without_network(monkeypatch, structured):
    import json

    import httpx
    from langchain_openai import ChatOpenAI

    monkeypatch.setenv("AUTOPLM_LLM_PROVIDER", "openai_compatible")
    monkeypatch.setenv("AUTOPLM_LLM_TOKEN_PARAMETER", "max_tokens")
    monkeypatch.setenv("AUTOPLM_LLM_MAX_TOKENS", "128")
    payloads = []

    def handle(request):
        payloads.append(json.loads(request.content))
        return httpx.Response(200, json={
            "id": "synthetic", "object": "chat.completion", "created": 0, "model": "mocked-model",
            "choices": [{"index": 0, "message": {"role": "assistant",
                                                  "content": '{"calls":[],"rationale":"Stop"}'},
                         "finish_reason": "stop"}],
        })

    with httpx.Client(transport=httpx.MockTransport(handle)) as transport:
        client = ChatOpenAI(model="mocked-model", api_key="mocked-secret", base_url="http://mock.invalid/v1",
                            http_client=transport, **execution_settings())
        runnable = client.with_structured_output(Decision, method="json_schema") if structured else client
        runnable.invoke("synthetic cap regression")
    assert payloads[0]["max_tokens"] == 128
    assert payloads[0]["max_completion_tokens"] == 128


@pytest.mark.parametrize("parameter,provider", [("unknown", "openai_compatible"), ("max_tokens", "openai")])
def test_unsupported_token_configuration_rejected(monkeypatch, parameter, provider):
    monkeypatch.setenv("AUTOPLM_LLM_TOKEN_PARAMETER", parameter)
    monkeypatch.setenv("AUTOPLM_LLM_PROVIDER", provider)
    with pytest.raises(ValueError):
        execution_settings()
