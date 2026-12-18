import os
import unittest
from unittest.mock import patch

from llm.errors import LLMPolicyError, LLMProviderError
from llm.models import LLMRequest, LLMResponse
from llm.policies import validate_request
from llm.router import complete_structured


class LLMGatewayTests(unittest.TestCase):
    def test_local_only_policy_rejects_external_provider(self):
        request = LLMRequest(
            purpose="turn_analysis",
            system_prompt="system",
            user_content="patient message",
            max_output_tokens=100,
        )

        with patch.dict(os.environ, {"LLM_LOCAL_ONLY": "true"}):
            with self.assertRaises(LLMPolicyError):
                validate_request(request, "openai")

    def test_local_only_policy_allows_ollama(self):
        request = LLMRequest(
            purpose="turn_analysis",
            system_prompt="system",
            user_content="patient message",
            max_output_tokens=100,
        )

        with patch.dict(os.environ, {"LLM_LOCAL_ONLY": "true"}):
            validate_request(request, "ollama")

    def test_structured_gateway_rejects_non_object_response(self):
        with patch(
            "llm.router._complete",
            return_value=LLMResponse(text="[]", provider="ollama", model="test"),
        ):
            with self.assertRaises(LLMProviderError):
                complete_structured(
                    purpose="turn_analysis",
                    system_prompt="system",
                    user_content="patient message",
                    response_schema={"type": "OBJECT"},
                    max_output_tokens=100,
                )


if __name__ == "__main__":
    unittest.main()
