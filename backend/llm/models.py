from dataclasses import dataclass


@dataclass(frozen=True)
class LLMRequest:
    purpose: str
    system_prompt: str
    user_content: str
    max_output_tokens: int
    response_schema: dict | None = None
    contains_phi: bool = True


@dataclass(frozen=True)
class LLMResponse:
    text: str
    provider: str
    model: str
