import json

from .errors import LLMProviderError
from .models import LLMRequest, LLMResponse
from .policies import provider_name, validate_request
from .providers.gemini import GeminiProvider
from .providers.ollama import complete as complete_ollama


def _complete(request: LLMRequest) -> LLMResponse:
    provider = provider_name()
    validate_request(request, provider)
    if provider == "ollama":
        return complete_ollama(request)
    if provider == "gemini":
        return GeminiProvider().complete(request)
    raise LLMProviderError(f"Unsupported LLM provider: {provider}")


def complete_text(
    *,
    purpose: str,
    system_prompt: str,
    user_content: str,
    max_output_tokens: int,
) -> str:
    return _complete(
        LLMRequest(
            purpose=purpose,
            system_prompt=system_prompt,
            user_content=user_content,
            max_output_tokens=max_output_tokens,
        )
    ).text


def complete_structured(
    *,
    purpose: str,
    system_prompt: str,
    user_content: str,
    response_schema: dict,
    max_output_tokens: int,
) -> dict:
    text = _complete(
        LLMRequest(
            purpose=purpose,
            system_prompt=system_prompt,
            user_content=user_content,
            max_output_tokens=max_output_tokens,
            response_schema=response_schema,
        )
    ).text
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise LLMProviderError("LLM returned invalid JSON") from exc
    if not isinstance(value, dict):
        raise LLMProviderError("LLM structured response must be an object")
    return value
