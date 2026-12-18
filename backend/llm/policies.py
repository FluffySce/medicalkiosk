import os

from .errors import LLMPolicyError
from .models import LLMRequest


def local_only() -> bool:
    return os.getenv("LLM_LOCAL_ONLY", "true").strip().lower() in {"1", "true", "yes", "on"}


def provider_name() -> str:
    return os.getenv("LLM_PROVIDER", "ollama").strip().lower()


def validate_request(request: LLMRequest, provider: str) -> None:
    if not request.user_content.strip():
        raise LLMPolicyError("LLM request content cannot be empty")
    if request.max_output_tokens < 1 or request.max_output_tokens > 4096:
        raise LLMPolicyError("LLM output token limit is outside the allowed range")
    if local_only() and provider not in {"ollama", "llama.cpp", "vllm", "local"}:
        raise LLMPolicyError(f"External provider '{provider}' is disabled in local-only mode")
