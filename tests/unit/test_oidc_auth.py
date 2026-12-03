import asyncio
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.api import app, get_service
from app.oidc_auth import IdentityUnavailable, OIDCConfig, OIDCValidator
from app.security_store import POLICY, SecurityStore, identity_key, require_secure_database

ISSUER = "https://unit-tenant.auth0.com/"
AUDIENCE = "https://autoplm.example/api"
CLIENT = "streamlit-test-client"


@pytest.fixture(scope="module")
def signing_keys():
    return [rsa.generate_private_key(public_exponent=65537, key_size=2048) for _ in range(2)]


@pytest.fixture
def oidc(monkeypatch, service, signing_keys):
    for key, value in {
        "AUTOPLM_ENVIRONMENT": "production",
        "AUTOPLM_OIDC_ISSUER": ISSUER,
        "AUTOPLM_OIDC_AUDIENCE": AUDIENCE,
        "AUTOPLM_OIDC_CLIENT_ID": CLIENT,
    }.items():
        monkeypatch.setenv(key, value)
    config = OIDCConfig.from_environment()
    validator = OIDCValidator(config)
    documents = {
        "keys": [
            {
                **json.loads(jwt.algorithms.RSAAlgorithm.to_jwk(signing_keys[0].public_key())),
                "kid": "key-one",
                "alg": "RS256",
                "use": "sig",
            }
        ]
    }
    fetches = []

    def fetch(url):
        fetches.append(url)
        if url.endswith("openid-configuration"):
            return {"issuer": ISSUER, "jwks_uri": ISSUER + ".well-known/jwks.json"}
        assert url == ISSUER + ".well-known/jwks.json"
        return documents

    monkeypatch.setattr("app.oidc_auth.fetch_document", fetch)
    monkeypatch.setattr(service.db, "command", lambda *args, **kwargs: {"ok": 1})

    def options(**kwargs):
        from pymongo import ReadPreference

        assert kwargs["read_preference"] == ReadPreference.PRIMARY
        assert kwargs["write_concern"].document == {"w": "majority"}
        return service.db

    monkeypatch.setattr(service.db, "with_options", options)
    store = SecurityStore(service.repo)
    monkeypatch.setattr(store.db, "command", lambda *args, **kwargs: {"ok": 1})
    store.initialize()
    for module in ("app.api", "app.review_auth", "app.execution_security"):
        monkeypatch.setattr(module + ".get_validator", lambda: validator)
        monkeypatch.setattr(module + ".get_security_store", lambda: store)
    app.dependency_overrides[get_service] = lambda: service

    def mint(_key=0, _kid="key-one", **updates):
        claims = {
            "iss": ISSUER,
            "aud": AUDIENCE,
            "sub": "auth0|reviewer",
            "azp": CLIENT,
            "iat": int(time.time()),
            "exp": int(time.time()) + 300,
            "scope": "openid autoplm:access",
        }
        claims.update(updates)
        return jwt.encode(claims, signing_keys[_key], algorithm="RS256", headers={"kid": _kid})

    try:
        with TestClient(app) as client:
            yield client, store, validator, mint, documents, fetches
    finally:
        app.dependency_overrides.clear()


def bearer(token):
    return {"Authorization": "Bearer " + token}


@pytest.mark.parametrize(
    "mutation",
    [
        {"_key": 1},
        {"iss": "https://wrong.example/"},
        {"aud": "wrong"},
        {"aud": CLIENT},
        {"exp": 1},
        {"iat": int(time.time()) + 7200},
        {"scope": "openid"},
        {"azp": "wrong-client"},
        {"nonce": "id-token"},
        {"exp": True},
        {"exp": int(time.time()) + 7200},
        {"sub": "client@clients"},
    ],
)
def test_invalid_access_tokens_are_401(oidc, mutation):
    client, _, _, mint, _, _ = oidc
    response = client.get("/jobs", headers=bearer(mint(**mutation)))
    assert response.status_code == 401


def test_missing_and_malformed_tokens(oidc):
    client, _, _, _, _, _ = oidc
    assert client.get("/jobs").status_code == 401
    for token in (
        "invalid",
        "x" * 16385,
        jwt.encode({"sub": "spoof"}, "test-key-that-is-at-least-thirty-two-characters", algorithm="HS256"),
    ):
        assert client.get("/jobs", headers=bearer(token)).status_code == 401


def test_claim_roles_email_and_wrong_issuer_grants_do_not_authorize(oidc):
    client, store, _, mint, _, _ = oidc
    token = mint(roles=["engineering_reviewer"], email="approved@example.com")
    store.set_reviewer("https://other.example/", "auth0|reviewer", True, "test-operator", "wrong issuer")
    assert client.get("/jobs", headers=bearer(token)).status_code == 403
    assert client.get("/review/me", headers=bearer(token)).json() == {
        "subject": "auth0|reviewer",
        "roles": ["investigation_reader"],
    }


def test_reviewer_promotion_uses_verified_subject_and_revocation_is_fresh(oidc, service, generated):
    client, store, _, mint, _, _ = oidc
    store.set_reviewer(ISSUER, "auth0|reviewer", True, "test-operator", "approved reviewer")
    token = mint()
    job = service.migrate(generated[0])["_id"]
    response = client.post(
        f"/jobs/{job}/promote", headers=bearer(token), json={"approve": True, "actor": "forged"}
    )
    assert response.status_code == 200, response.text
    assert response.json()["approved_by"] == "auth0|reviewer"
    event = service.db.audit_events.find_one({"job_id": job, "action": "promotion_authorized"})
    assert event["details"]["actor"] == "auth0|reviewer"
    store.set_reviewer(ISSUER, "auth0|reviewer", False, "test-operator", "revoke immediately")
    assert client.get("/jobs", headers=bearer(token)).status_code == 403
    grant = store.db.reviewer_grants.find_one({"_id": identity_key(ISSUER, "auth0|reviewer")})
    assert len(grant["history"]) == 2


def test_unknown_kid_refresh_is_bounded_and_rotation_works(oidc, signing_keys):
    _, _, validator, mint, documents, fetches = oidc
    for _ in range(5):
        with pytest.raises(jwt.InvalidTokenError):
            validator.validate(mint(_kid="new-key", _key=1))
    assert len(fetches) == 2  # startup discovery + JWKS, no per-token fetch
    documents["keys"].append(
        {
            **json.loads(jwt.algorithms.RSAAlgorithm.to_jwk(signing_keys[1].public_key())),
            "kid": "new-key",
            "alg": "RS256",
        }
    )
    validator.attempted_at = float("-inf")
    assert validator.validate(mint(_kid="new-key", _key=1))["sub"] == "auth0|reviewer"
    assert len(fetches) == 3


def test_expired_jwks_cache_does_not_fail_open(oidc, monkeypatch, caplog):
    _, _, validator, mint, _, _ = oidc
    validator.loaded_at = validator.attempted_at = float("-inf")
    monkeypatch.setattr(
        "app.oidc_auth.fetch_document", lambda url: (_ for _ in ()).throw(IdentityUnavailable())
    )
    with pytest.raises(IdentityUnavailable):
        validator.validate(mint())
    assert "access_token_validation_unavailable reason=signing_keys_unavailable" in caplog.text
    caplog.clear()
    assert oidc[0].get("/review/me", headers=bearer(mint())).status_code == 503
    assert "access_token_rejected" not in caplog.text


@pytest.mark.parametrize("keys", [[], [{"kty": "RSA", "kid": "broken"}], [{"kty": "oct", "kid": "x"}]])
def test_malformed_jwks_never_replaces_trusted_cache(oidc, keys):
    _, _, validator, _, document, _ = oidc
    previous = validator.keys.copy()
    document["keys"] = keys
    with pytest.raises(IdentityUnavailable):
        validator._refresh()
    assert validator.keys == previous


def test_incomplete_security_policy_blocks_startup(oidc):
    _, store, _, _, _, _ = oidc
    store.db.security_policy.update_one({"_id": "v1"}, {"$set": {"slots": 999}})
    with pytest.raises(RuntimeError, match="Non-local startup blocked"):
        with TestClient(app):
            pass


def test_security_logs_do_not_include_tokens_claims_or_headers(oidc, caplog):
    client, _, _, _, _, _ = oidc
    secret = "never-log-this-credential"
    assert client.get("/jobs", headers=bearer(secret)).status_code == 401
    assert "invalid_access_token" in caplog.text
    assert secret not in caplog.text and "Authorization" not in caplog.text


@pytest.mark.parametrize(
    "mutation,reason",
    [
        ({"_kid": "unpublished-key"}, "unknown_signing_key"),
        ({"_key": 1}, "invalid_signature"),
        ({"iss": "https://private-wrong-issuer.example/"}, "invalid_issuer"),
        ({"aud": "private-wrong-audience"}, "invalid_audience"),
        ({"exp": 1}, "expired_token"),
        ({"azp": "private-wrong-client"}, "incorrect_authorized_party"),
        ({"scope": "openid"}, "missing_required_scope"),
        ({"scope": 1}, "other_claim_validation"),
        ({"scope": "x" * 4097}, "other_claim_validation"),
        ({"iat": "not-a-time"}, "invalid_iat_type"),
        ({"iat": False}, "invalid_iat_type"),
        ({"iat": int(time.time()) + 7200}, "issued_at_in_future"),
        ({"exp": "not-a-time"}, "invalid_exp_type"),
        ({"nbf": "not-a-time"}, "invalid_nbf_type"),
        ({"nbf": "0"}, "invalid_nbf_type"),
        ({"nbf": int(time.time()) + 7200}, "not_before_in_future"),
        ({"exp": int(time.time()) + 7200}, "invalid_token_lifetime"),
        ({"iat": int(time.time()) - 100, "exp": int(time.time()) + 3501}, "invalid_token_lifetime"),
        ({"sub": "private-machine@clients"}, "other_claim_validation"),
        ({"sub": " private-subject "}, "other_claim_validation"),
        ({"sub": "s" * 121}, "other_claim_validation"),
        ({"sub": 123}, "other_claim_validation"),
        ({"gty": "client-credentials"}, "other_claim_validation"),
        ({"nonce": "private-id-token-marker"}, "other_claim_validation"),
    ],
)
def test_token_rejection_reason_is_safe_and_http_remains_generic(oidc, caplog, mutation, reason):
    client, _, _, mint, _, _ = oidc
    token = mint(**mutation, email="private-email@example.invalid", name="PRIVATE-PERSON")
    response = client.get("/review/me", headers=bearer(token))
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid reviewer credential"}
    assert response.headers["WWW-Authenticate"] == "Bearer"
    records = [r for r in caplog.records if r.name == "autoplm.security"]
    assert [r.getMessage() for r in records] == [
        f"security_event=access_token_rejected reason={reason}",
        "security_event=invalid_access_token",
    ]
    assert all(r.exc_info is None and r.stack_info is None for r in records)
    assert token not in caplog.text and "private-" not in caplog.text and "PRIVATE-PERSON" not in caplog.text


@pytest.mark.parametrize("claim", ["iss", "aud", "sub", "iat", "exp", "azp", "scope"])
def test_missing_required_claim_diagnostic_never_names_or_logs_claim_values(
    oidc, signing_keys, caplog, claim
):
    client, _, _, mint, _, _ = oidc
    claims = jwt.decode(mint(), options={"verify_signature": False})  # Synthetic fixture token only.
    del claims[claim]
    token = jwt.encode(claims, signing_keys[0], algorithm="RS256", headers={"kid": "key-one"})
    assert client.get("/review/me", headers=bearer(token)).status_code == 401
    assert "access_token_rejected reason=missing_required_claim" in caplog.text


@pytest.mark.parametrize(
    "headers",
    [
        {"alg": "HS256"}, {"typ": "private-type"}, {"kid": ""}, {"kid": "x" * 129},
        {"jku": "https://private.example/"}, {"jwk": {}}, {"x5u": "https://private.example/"},
        {"crit": []},
    ],
)
def test_disallowed_jwt_header_diagnostic(oidc, signing_keys, caplog, headers):
    client, _, _, mint, _, fetches = oidc
    claims = jwt.decode(mint(), options={"verify_signature": False})  # Synthetic fixture token only.
    key = "synthetic-test-key-at-least-thirty-two-characters" if "alg" in headers else signing_keys[0]
    algorithm = headers.get("alg", "RS256")
    token = jwt.encode(claims, key, algorithm=algorithm, headers={"kid": "key-one", **headers})
    before = len(fetches)
    assert client.get("/review/me", headers=bearer(token)).status_code == 401
    assert "access_token_rejected reason=invalid_header" in caplog.text
    assert len(fetches) == before
    assert token not in caplog.text and "private" not in caplog.text


@pytest.mark.parametrize("token", ["opaque-access-token", "x" * 16385, None, b"not-a-string"])
def test_malformed_token_diagnostic(oidc, caplog, token):
    with pytest.raises(jwt.InvalidTokenError):
        oidc[2].validate(token)
    assert "access_token_rejected reason=invalid_header" in caplog.text


def test_unrecognized_library_claim_failure_diagnostic_does_not_log_exception(oidc, caplog, monkeypatch):
    token = oidc[3]()

    def fail(*args, **kwargs):
        raise jwt.InvalidTokenError("PRIVATE-PROVIDER-ERROR")

    monkeypatch.setattr("app.oidc_auth.jwt.decode", fail)
    with pytest.raises(jwt.InvalidTokenError):
        oidc[2].validate(token)
    assert "access_token_rejected reason=other_claim_validation" in caplog.text
    assert "PRIVATE-PROVIDER-ERROR" not in caplog.text


def test_valid_access_token_emits_no_rejection_diagnostics(oidc, caplog):
    assert oidc[0].get("/review/me", headers=bearer(oidc[3]())).status_code == 200
    assert "access_token_rejected" not in caplog.text


@pytest.mark.parametrize(
    "updates,reason",
    [
        ({"exp": 99995}, "expired_token"),  # Exactly the existing five-second expiry leeway.
        ({"iat": 100006}, "issued_at_in_future"),
        ({"nbf": 100006}, "not_before_in_future"),
        ({"exp": "bad"}, "invalid_exp_type"),
        ({"iat": "bad"}, "invalid_iat_type"),
        ({"nbf": "bad"}, "invalid_nbf_type"),
        ({"exp": 100300.5}, "invalid_exp_type"),
        ({"iat": 99900.5}, "invalid_iat_type"),
        ({"nbf": 0.5}, "invalid_nbf_type"),
        ({"exp": "100300"}, "invalid_exp_type"),
        ({"iat": "99900"}, "invalid_iat_type"),
        ({"nbf": False}, "invalid_nbf_type"),
        ({"iat": True}, "invalid_iat_type"),
        ({"iat": 100002, "exp": 100002}, "invalid_token_lifetime"),
        ({"iat": 100002, "exp": 100001}, "invalid_token_lifetime"),
        ({"iat": 99900, "exp": 103501}, "invalid_token_lifetime"),
        ({"exp": True}, "expired_token"),  # First failing gate wins; validation order is preserved.
    ],
)
def test_precise_timestamp_reasons_preserve_generic_401(oidc, monkeypatch, caplog, updates, reason):
    class FrozenDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime.fromtimestamp(100000, tz=timezone.utc)

    monkeypatch.setattr("jwt.api_jwt.datetime", FrozenDatetime)
    claims = {"iat": 99900, "exp": 100300, **updates}
    access = oidc[3](**claims)
    response = oidc[0].get("/review/me", headers=bearer(access))
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid reviewer credential"}
    records = [r for r in caplog.records if r.name == "autoplm.security"]
    assert [r.getMessage() for r in records] == [
        f"security_event=access_token_rejected reason={reason}",
        "security_event=invalid_access_token",
    ]
    assert all(r.exc_info is None and r.stack_info is None for r in records)
    assert access not in caplog.text


@pytest.mark.parametrize(
    "updates",
    [{"iat": 100005}, {"nbf": 100005}, {"exp": 99996}, {"exp": 103500}],
)
def test_existing_timestamp_leeway_and_lifetime_boundaries_still_accept(oidc, monkeypatch, caplog, updates):
    class FrozenDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime.fromtimestamp(100000, tz=timezone.utc)

    monkeypatch.setattr("jwt.api_jwt.datetime", FrozenDatetime)
    access = oidc[3](**{"iat": 99900, "exp": 100300, **updates})
    assert oidc[0].get("/review/me", headers=bearer(access)).status_code == 200
    assert "access_token_rejected" not in caplog.text


def test_unrecognized_future_time_error_uses_safe_fallback(oidc, monkeypatch, caplog):
    access = oidc[3]()

    def fail(*args, **kwargs):
        raise jwt.ImmatureSignatureError("PRIVATE-UNRECOGNIZED-TIME-ERROR")

    monkeypatch.setattr("app.oidc_auth.jwt.decode", fail)
    with pytest.raises(jwt.ImmatureSignatureError):
        oidc[2].validate(access)
    assert "access_token_rejected reason=invalid_timestamps" in caplog.text
    assert "PRIVATE-UNRECOGNIZED" not in caplog.text and access not in caplog.text


def test_llm_daily_budget_is_shared_and_crashed_locks_do_not_expire(oidc):
    _, store, _, _, _, _ = oidc
    for _ in range(POLICY["llm_day"]):
        store.quota("reviewer", "llm_day")
    with pytest.raises(HTTPException) as exhausted:
        SecurityStore(store.repo).quota("reviewer", "llm_day")
    assert exhausted.value.status_code == 429
    store.db.security_locks.update_many(
        {"_id": {"$in": ["execution:0", "execution:1"]}},
        {
            "$set": {"owner": "crashed-worker"},
        },
    )
    with pytest.raises(HTTPException):
        with store.lock():
            pass


def test_no_network_locations_from_token_headers(oidc, signing_keys):
    _, _, validator, _, _, fetches = oidc
    token = jwt.encode(
        {"sub": "x"},
        signing_keys[0],
        algorithm="RS256",
        headers={"kid": "key-one", "jku": "https://attacker.example/keys"},
    )
    with pytest.raises(jwt.InvalidTokenError):
        validator.validate(token)
    assert len(fetches) == 2


def test_shared_quota_is_atomic_across_store_instances(oidc):
    _, first, _, _, _, _ = oidc
    other = SecurityStore(first.repo)

    def attempt(index):
        try:
            (first if index % 2 else other).quota("same-reviewer", "llm_minute")
            return 200
        except HTTPException as exc:
            assert exc.headers["Retry-After"]
            return exc.status_code

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(attempt, range(5)))
    assert sorted(results) == [200, 429, 429, 429, 429]


def test_shared_concurrency_and_conflicting_decision_locks(oidc):
    _, store, _, _, _, _ = oidc
    other = SecurityStore(store.repo)
    with store.lock(), other.lock():
        with pytest.raises(HTTPException) as error:
            with other.lock():
                pass
        assert error.value.status_code == 429
    with store.lock("/jobs/job/promote"):
        with pytest.raises(HTTPException):
            with other.lock("/jobs/job/promote"):
                pass
    assert store.db.security_locks.count_documents({"owner": {"$ne": None}}) == 0


def test_execution_limits_and_large_body(oidc):
    client, store, _, mint, _, _ = oidc
    store.set_reviewer(ISSUER, "auth0|reviewer", True, "operator", "test")
    headers = bearer(mint())
    assert client.post("/datasets/generate", headers=headers, json={"fleets": 11}).status_code == 422
    assert client.post("/datasets/generate", headers=headers, json={"fleets": 1}).status_code == 200
    response = client.post(
        "/jobs/unknown/investigations",
        headers=headers,
        json={
            "variant_id": "unknown",
            "request": "Inspect",
            "mode": "llm",
        },
    )
    assert response.status_code == 403
    response = client.post("/datasets/generate", content=b"x" * 2_000_001)
    assert response.status_code == 413
    for _ in range(POLICY["executions"] - 1):
        assert client.post("/datasets/generate", headers=headers, json={"fleets": 1}).status_code == 200
    response = client.post("/datasets/generate", headers=headers, json={"fleets": 1})
    assert response.status_code == 429 and response.headers["Retry-After"]


def test_public_snapshots_do_not_need_grants_or_database(oidc):
    client, _, _, _, _, _ = oidc
    with patch("app.review_auth.get_security_store", side_effect=AssertionError("private DB accessed")):
        assert client.get("/public/samples").status_code == 200
        assert client.get("/public/samples/synthetic-equivalent").status_code == 200


def test_installed_streamlit_builds_api_audience_and_pkce_authorization_url(monkeypatch):
    from streamlit.runtime.secrets import AttrDict
    from streamlit.web.server.starlette import starlette_auth_routes as routes

    config = AttrDict(
        {
            "redirect_uri": "https://demo.streamlit.app/oauth2callback",
            "cookie_secret": "x" * 64,
            "expose_tokens": ["access"],
            "auth0": {
                "client_id": CLIENT,
                "client_secret": "test-only",
                "server_metadata_url": ISSUER + "discovery",
                "authorize_params": {"audience": AUDIENCE},
                "client_kwargs": {
                    "scope": "openid profile email autoplm:access",
                    "code_challenge_method": "S256",
                },
            },
        }
    )
    monkeypatch.setattr(routes, "get_secrets_auth_section", lambda: config)
    client, redirect = routes._create_oauth_client("auth0")

    async def metadata():
        return {"authorization_endpoint": ISSUER + "authorize", "code_challenge_methods_supported": ["S256"]}

    monkeypatch.setattr(client, "load_server_metadata", metadata)
    result = asyncio.run(client.create_authorization_url(redirect, code_verifier="a" * 64))
    params = parse_qs(urlsplit(result["url"]).query)
    assert params["audience"] == [AUDIENCE]
    assert params["response_type"] == ["code"]
    assert params["code_challenge_method"] == ["S256"]
    assert "autoplm:access" in params["scope"][0]
    assert params["state"] and params["nonce"]


@pytest.mark.parametrize(
    "uri",
    [
        "mongodb://user:password@localhost",
        "mongodb+srv://cluster.example/",
        "mongodb+srv://user:password@cluster.example/?ssl=false",
        "mongodb+srv://user:password@cluster.example/?tlsInsecure=TRUE",
        "mongodb+srv://user:password@cluster.example/?tlsAllowInvalidCertificates=true",
        "mongodb+srv://user:password@cluster.example/?w=0",
    ],
)
def test_insecure_database_configuration_is_rejected(monkeypatch, uri):
    monkeypatch.setenv("MONGODB_DATABASE", "security_test")
    with pytest.raises(ValueError):
        require_secure_database(uri)
