import json
from unittest.mock import patch

import pytest
from pydantic import ValidationError

from app.investigation import Decision
from scripts.diagnose_investigation_planner import diagnose, response_structure, validation_details


def test_diagnostics_record_exact_location_and_synthetic_call_without_untrusted_text():
    with pytest.raises(ValidationError) as failure:
        Decision.model_validate({"calls": [{"tool": "verify", "entity_id": "F0000-brake"}],
                                 "rationale": "private free-form text"})
    details = validation_details(failure.value, {"F0000-brake"})
    assert details == [{"location": ["calls", 0], "type": "value_error",
                        "response_structure": {"tool": "verify", "entity_id": "F0000-brake"}}]
    payload = {"secret-field": "private value", "rationale": "private reasoning", "tool": "invented-secret"}
    sanitized = json.dumps(response_structure(payload, set()))
    assert all(value not in sanitized for value in ("secret-field", "private value", "private reasoning",
                                                    "invented-secret"))
    assert "unrecognized_field_count" in sanitized


def test_unknown_validation_field_names_are_redacted():
    with pytest.raises(ValidationError) as failure:
        Decision.model_validate({"calls": [], "rationale": "Stop", "sensitive-extra-field": "secret"})
    details = validation_details(failure.value, set())
    assert details[0]["location"] == ["<unrecognized-field>"]
    assert "sensitive-extra-field" not in json.dumps(details)


def test_diagnostic_initialization_failure_is_sanitized_without_network():
    with patch("scripts.diagnose_investigation_planner.LLMInvestigator",
               side_effect=ValueError("private configuration value")):
        result = diagnose()
    assert result["stage"] == "provider_initialization" and result["validated"] is False
    assert "private configuration value" not in json.dumps(result)
