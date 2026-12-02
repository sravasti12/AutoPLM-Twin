"""Shared bounded execution settings for existing LLM proposal providers."""

import os


def execution_settings() -> dict:
    timeout = float(os.getenv("AUTOPLM_LLM_TIMEOUT", "45"))
    retries = int(os.getenv("AUTOPLM_LLM_RETRIES", "1"))
    tokens = int(os.getenv("AUTOPLM_LLM_MAX_TOKENS", "2048"))
    if not 1 <= timeout <= 120 or not 0 <= retries <= 2 or not 128 <= tokens <= 8192:
        raise ValueError("LLM configuration exceeds execution bounds")
    parameter = os.getenv("AUTOPLM_LLM_TOKEN_PARAMETER", "max_completion_tokens")
    if parameter not in ("max_tokens", "max_completion_tokens"):
        raise ValueError("Unsupported LLM token parameter")
    settings: dict = {"timeout": timeout, "max_retries": retries, "max_tokens": tokens}
    if parameter == "max_tokens":
        if os.getenv("AUTOPLM_LLM_PROVIDER") != "openai_compatible":
            raise ValueError("Legacy token parameter requires an explicit compatible provider")
        # ChatOpenAI renames its max_tokens field. extra_body is merged by the SDK after that rewrite.
        settings["extra_body"] = {"max_tokens": tokens}
    return settings
