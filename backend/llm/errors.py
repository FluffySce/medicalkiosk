class LLMError(RuntimeError):
    """Base error for provider and policy failures."""


class LLMPolicyError(LLMError):
    """Raised when a request violates the configured privacy policy."""


class LLMProviderError(LLMError):
    """Raised when a provider cannot complete a request."""
