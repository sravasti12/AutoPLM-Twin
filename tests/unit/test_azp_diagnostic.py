from types import SimpleNamespace
from unittest.mock import patch

import jwt
import pytest
from streamlit.runtime.secrets import AttrDict

from dashboard.reviewer_login import _display_unverified_azp, reviewer_credential
from tests.unit.test_reviewer_login import settings

CLIENT = "A" * 32
KEY = "synthetic-test-key-at-least-thirty-two-characters"


def token(**claims):
    return jwt.encode(claims, KEY, algorithm="HS256")


def test_diagnostic_displays_only_unverified_azp_without_validation_or_logging(caplog):
    access = token(azp=CLIENT, email="private@example.invalid", sub="private-subject", exp=1)
    with patch("dashboard.reviewer_login.st.sidebar") as sidebar:
        _display_unverified_azp(access)
    sidebar.code.assert_called_once_with(CLIENT, language=None)
    output = str(sidebar.mock_calls)
    assert "UNVERIFIED AZP DIAGNOSTIC" in output
    assert "not authentication or authorization" in output
    for secret in (access, "private@example.invalid", "private-subject", KEY):
        assert secret not in output and secret not in caplog.text
    assert not caplog.records


@pytest.mark.parametrize("azp", [None, [], {}, 123, "private@example.invalid", "auth0|private", "a.b.c"])
def test_missing_or_unsupported_azp_is_not_displayed(azp, caplog):
    access = token(azp=azp)
    with patch("dashboard.reviewer_login.st.sidebar") as sidebar:
        _display_unverified_azp(access)
    sidebar.code.assert_not_called()
    assert access not in str(sidebar.mock_calls) and not caplog.records


def test_absent_azp_has_safe_message():
    with patch("dashboard.reviewer_login.st.sidebar") as sidebar:
        _display_unverified_azp(token(sub="private-subject"))
    sidebar.caption.assert_any_call("AZP claim is missing.")
    sidebar.code.assert_not_called()


@pytest.mark.parametrize("access", ["not-a-jwt", "", None, "x" * 16385])
def test_invalid_token_has_safe_message(access, caplog):
    with patch("dashboard.reviewer_login.st.sidebar") as sidebar:
        _display_unverified_azp(access)
    sidebar.caption.assert_any_call("AZP unavailable: access token could not be inspected.")
    sidebar.code.assert_not_called()
    assert not caplog.records


def test_decode_error_details_are_not_exposed(caplog):
    with (
        patch("dashboard.reviewer_login.st.sidebar") as sidebar,
        patch("dashboard.reviewer_login.jwt.decode", side_effect=jwt.DecodeError("PRIVATE-ERROR")),
    ):
        _display_unverified_azp("synthetic-token")
    assert "PRIVATE-ERROR" not in str(sidebar.mock_calls) and not caplog.records


def test_login_returns_original_token_and_inspection_does_not_authorize():
    access = token(azp=CLIENT)
    with (
        patch.dict("os.environ", {"AUTOPLM_ENVIRONMENT": "production"}),
        patch("dashboard.reviewer_login.st.secrets", {"auth": AttrDict(settings())}),
        patch("dashboard.reviewer_login.st.user",
              SimpleNamespace(is_logged_in=True, tokens={"access": access})),
        patch("dashboard.reviewer_login.st.session_state", {}),
        patch("dashboard.reviewer_login.st.sidebar") as sidebar,
        patch("dashboard.reviewer_login._display_unverified_azp") as diagnostic,
    ):
        sidebar.button.return_value = False
        assert reviewer_credential("https://api.example") == access
    diagnostic.assert_called_once_with(access)
