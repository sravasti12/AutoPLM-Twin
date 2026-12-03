"""Auth0-compatible resource-server validation; never trusts a token's key URLs or roles."""

import json
import logging
import os
import threading
import time
from dataclasses import dataclass
from functools import lru_cache
from urllib.parse import urlsplit

import httpx
import jwt
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey

from app.startup_diagnostics import startup_stage

logger = logging.getLogger("autoplm.security")


class _TokenRejected(jwt.InvalidTokenError):
    """Internal, fixed diagnostic code; never contains token or claim values."""

    def __init__(self, reason: str):
        super().__init__()
        self.reason = reason


def _rejection_reason(error: jwt.PyJWTError) -> str:
    if isinstance(error, _TokenRejected):
        return error.reason
    for category, reason in (
        (jwt.InvalidSignatureError, "invalid_signature"),
        (jwt.InvalidIssuerError, "invalid_issuer"),
        (jwt.InvalidAudienceError, "invalid_audience"),
        (jwt.ExpiredSignatureError, "expired_token"),
        (jwt.MissingRequiredClaimError, "missing_required_claim"),
        (jwt.InvalidIssuedAtError, "invalid_iat_type"),
        (jwt.InvalidAlgorithmError, "invalid_header"),
    ):
        if isinstance(error, category):
            return reason
    if isinstance(error, jwt.ImmatureSignatureError):
        return {
            "The token is not yet valid (iat)": "issued_at_in_future",
            "The token is not yet valid (nbf)": "not_before_in_future",
        }.get(str(error), "invalid_timestamps")
    # Pinned PyJWT uses DecodeError for malformed exp/nbf. Match only its fixed messages;
    # never emit exception text. Unknown/new library errors retain the generic fallback.
    if type(error) is jwt.DecodeError:
        return {
            "Expiration Time claim (exp) must be an integer.": "invalid_exp_type",
            "Not Before claim (nbf) must be an integer.": "invalid_nbf_type",
        }.get(str(error), "other_claim_validation")
    return "other_claim_validation"


class IdentityUnavailable(Exception):
    pass


@dataclass(frozen=True)
class OIDCConfig:
    issuer: str
    audience: str
    client_id: str

    @classmethod
    def from_environment(cls):
        return cls.from_values(
            os.environ.get("AUTOPLM_OIDC_ISSUER", ""),
            os.environ.get("AUTOPLM_OIDC_AUDIENCE", ""),
            os.environ.get("AUTOPLM_OIDC_CLIENT_ID", ""),
        )

    @classmethod
    def from_values(cls, issuer: str, audience: str, client_id: str):
        """Apply the same validation to backend environment or protected frontend settings."""
        parsed = urlsplit(issuer)
        if (
            parsed.scheme != "https"
            or not parsed.hostname
            or parsed.username
            or parsed.password
            or parsed.port is not None
            or parsed.path != "/"
            or parsed.query
            or parsed.fragment
            or not audience.startswith("https://")
            or len(audience) > 256
            or not client_id
            or len(client_id) > 120
            or audience == client_id
            or audience == issuer + "userinfo"
        ):
            raise ValueError("Invalid OIDC configuration")
        return cls(issuer, audience, client_id)


def fetch_document(url: str) -> dict:
    """Only called with operator-configured HTTPS URLs; bounded size/time, no redirects."""
    try:
        with httpx.Client(timeout=5, follow_redirects=False, trust_env=False) as client:
            with client.stream("GET", url) as response:
                if response.status_code != 200:
                    raise ValueError("Unavailable")
                body = bytearray()
                for chunk in response.iter_bytes():
                    body.extend(chunk)
                    if len(body) > 65536:
                        raise ValueError("Oversized identity document")
        value = json.loads(body)
        if not isinstance(value, dict):
            raise ValueError("Invalid identity document")
        return value
    except (httpx.HTTPError, ValueError, TypeError):
        raise IdentityUnavailable() from None


class OIDCValidator:
    ttl = 300
    refresh_interval = 30

    def __init__(self, config: OIDCConfig):
        self.config = config
        self.keys: dict[str, RSAPublicKey] = {}
        self.loaded_at = float("-inf")
        self.attempted_at = float("-inf")
        self.lock = threading.Lock()

    def _refresh(self) -> None:
        self.attempted_at = time.monotonic()
        document = fetch_document(self.config.issuer + ".well-known/jwks.json")
        try:
            entries = document["keys"]
            if not isinstance(entries, list) or not 1 <= len(entries) <= 16:
                raise ValueError("Invalid keys")
            keys = {}
            for entry in entries:
                if entry.get("kty") != "RSA" or entry.get("use", "sig") != "sig":
                    continue
                kid = entry.get("kid")
                if (
                    not isinstance(kid, str)
                    or not 1 <= len(kid) <= 128
                    or kid in keys
                    or entry.get("alg", "RS256") != "RS256"
                    or entry.get("key_ops", ["verify"]) != ["verify"]
                    or "d" in entry
                ):
                    raise ValueError("Invalid signing key")
                key = jwt.PyJWK.from_dict({k: entry[k] for k in ("kty", "n", "e")}, algorithm="RS256").key
                if not isinstance(key, RSAPublicKey) or not 2048 <= key.key_size <= 8192:
                    raise ValueError("Invalid signing key size")
                keys[kid] = key
            if not keys:
                raise ValueError("No signing keys")
        except (KeyError, ValueError, TypeError, AttributeError, jwt.PyJWTError):
            raise IdentityUnavailable() from None
        self.keys = keys
        self.loaded_at = time.monotonic()

    def startup(self) -> None:
        with startup_stage("oidc_discovery_jwks_initialization"):
            document = fetch_document(self.config.issuer + ".well-known/openid-configuration")
            if (
                document.get("issuer") != self.config.issuer
                or document.get("jwks_uri") != self.config.issuer + ".well-known/jwks.json"
            ):
                raise IdentityUnavailable()
            with self.lock:
                self._refresh()

    def validate(self, token: str) -> dict:
        try:
            return self._validate(token)
        except jwt.PyJWTError as error:
            logger.warning("security_event=access_token_rejected reason=%s", _rejection_reason(error))
            raise
        except IdentityUnavailable:
            logger.warning(
                "security_event=access_token_validation_unavailable reason=signing_keys_unavailable"
            )
            raise

    def _validate(self, token: str) -> dict:
        if not isinstance(token, str) or len(token) > 16384:
            raise _TokenRejected("invalid_header")
        try:
            header = jwt.get_unverified_header(token)
        except jwt.PyJWTError:
            raise _TokenRejected("invalid_header") from None
        kid = header.get("kid")
        if (
            header.get("alg") != "RS256"
            or header.get("typ") not in ("JWT", "at+jwt")
            or not isinstance(kid, str)
            or not 1 <= len(kid) <= 128
            or any(k in header for k in ("jku", "jwk", "x5u", "crit"))
        ):
            raise _TokenRejected("invalid_header")
        with self.lock:
            now = time.monotonic()
            if kid not in self.keys or now - self.loaded_at >= self.ttl:
                if now - self.attempted_at >= self.refresh_interval:
                    self._refresh()
                elif now - self.loaded_at >= self.ttl:
                    raise IdentityUnavailable()
            key = self.keys.get(kid)
            if key is None:
                raise _TokenRejected("unknown_signing_key")
        claims = jwt.decode(
            token,
            key,
            algorithms=["RS256"],
            issuer=self.config.issuer,
            audience=self.config.audience,
            options={"require": ["iss", "aud", "sub", "iat", "exp", "azp", "scope"]},
            leeway=5,
        )
        if claims.get("azp") != self.config.client_id:
            raise _TokenRejected("incorrect_authorized_party")
        if (
            not isinstance(claims.get("sub"), str)
            or not 1 <= len(claims["sub"]) <= 120
            or claims["sub"] != claims["sub"].strip()
            or claims["sub"].endswith("@clients")
            or claims.get("gty") == "client-credentials"
            or "nonce" in claims
        ):
            raise _TokenRejected("other_claim_validation")
        if "nbf" in claims and type(claims["nbf"]) is not int:
            raise _TokenRejected("invalid_nbf_type")
        if type(claims["iat"]) is not int:
            raise _TokenRejected("invalid_iat_type")
        if type(claims["exp"]) is not int:
            raise _TokenRejected("invalid_exp_type")
        if not 0 < claims["exp"] - claims["iat"] <= 3600:
            raise _TokenRejected("invalid_token_lifetime")
        if (
            not isinstance(claims["scope"], str)
            or len(claims["scope"]) > 4096
        ):
            raise _TokenRejected("other_claim_validation")
        if "autoplm:access" not in claims["scope"].split():
            raise _TokenRejected("missing_required_scope")
        return claims


@lru_cache(maxsize=1)
def get_validator() -> OIDCValidator:
    return OIDCValidator(OIDCConfig.from_environment())
