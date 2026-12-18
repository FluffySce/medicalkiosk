import os
import unittest
from unittest.mock import patch

from triage.security import SessionAuthorizationError, create_session_token, verify_kiosk_secret, verify_session_token


class SessionSecurityTests(unittest.TestCase):
    def test_session_token_binds_session_and_tenant(self):
        with patch.dict(os.environ, {"SESSION_SECRET": "test-secret"}):
            token = create_session_token("session-1", 7, 3)
            payload = verify_session_token(token, "session-1", 7, 3)

        self.assertEqual(payload["sid"], "session-1")

    def test_session_token_rejects_wrong_kiosk(self):
        with patch.dict(os.environ, {"SESSION_SECRET": "test-secret"}):
            token = create_session_token("session-1", 7, 3)
            with self.assertRaises(SessionAuthorizationError):
                verify_session_token(token, "session-1", 7, 4)

    def test_kiosk_secret_is_required_when_configured(self):
        with patch.dict(os.environ, {"KIOSK_SHARED_SECRET": "kiosk-secret"}):
            verify_kiosk_secret("kiosk-secret")
            with self.assertRaises(SessionAuthorizationError):
                verify_kiosk_secret("wrong-secret")


if __name__ == "__main__":
    unittest.main()
