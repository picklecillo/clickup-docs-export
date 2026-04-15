from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.accounts.credits import grant_credits
from apps.accounts.models import CreditTransaction

User = get_user_model()

FORM_WORKSPACE_ID = "12345678"
FORM_API_TOKEN = "pk_form_token_that_is_at_least_forty_chars_long_xx"
ENV_WORKSPACE_ID = "99999999"
ENV_API_TOKEN = "pk_env_token_that_must_never_be_used_in_web_mode_x"


class ExportWidgetViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="export@test.com", email="export@test.com", password="pass"
        )
        grant_credits(self.user, 10, "signup", tx_type=CreditTransaction.TxType.SIGNUP_BONUS)
        self.client.force_login(self.user)

    def _post(self, workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN):
        return self.client.post(
            "/export/",
            {"workspace_id": workspace_id, "api_token": api_token},
        )

    def _post_with_captured_config(self, workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN):
        captured = {}

        def fake_export(config, page_limit=None):
            captured["workspace_id"] = config.workspace_id
            captured["api_token"] = config.api_token
            return "/tmp/fake.zip", 0, 0

        with patch("apps.export.views.export_command", side_effect=fake_export):
            self._post(workspace_id=workspace_id, api_token=api_token)

        return captured

    def test_form_workspace_id_used_in_config(self):
        captured = self._post_with_captured_config()
        self.assertEqual(captured["workspace_id"], FORM_WORKSPACE_ID)

    def test_form_api_token_used_in_config(self):
        captured = self._post_with_captured_config()
        self.assertEqual(captured["api_token"], FORM_API_TOKEN)

    def test_env_workspace_id_not_used_when_form_submitted(self):
        captured = {}

        def fake_export(config, page_limit=None):
            captured["workspace_id"] = config.workspace_id
            return "/tmp/fake.zip", 0, 0

        env_patch = patch.multiple(
            "clickup_exporter.settings.config.EnvConfig",
            clickup_workspace_id=ENV_WORKSPACE_ID,
            clickup_api_token=ENV_API_TOKEN,
        )
        with env_patch, patch("apps.export.views.export_command", side_effect=fake_export):
            self._post()

        self.assertNotEqual(captured["workspace_id"], ENV_WORKSPACE_ID)
        self.assertEqual(captured["workspace_id"], FORM_WORKSPACE_ID)

    def test_env_api_token_not_used_when_form_submitted(self):
        captured = {}

        def fake_export(config, page_limit=None):
            captured["api_token"] = config.api_token
            return "/tmp/fake.zip", 0, 0

        env_patch = patch.multiple(
            "clickup_exporter.settings.config.EnvConfig",
            clickup_workspace_id=ENV_WORKSPACE_ID,
            clickup_api_token=ENV_API_TOKEN,
        )
        with env_patch, patch("apps.export.views.export_command", side_effect=fake_export):
            self._post()

        self.assertNotEqual(captured["api_token"], ENV_API_TOKEN)
        self.assertEqual(captured["api_token"], FORM_API_TOKEN)

    def test_unauthenticated_user_gets_auth_required(self):
        self.client.logout()
        response = self._post()
        self.assertContains(response, b"authentication required", status_code=200)

    def test_invalid_form_does_not_call_export(self):
        with patch("apps.export.views.export_command") as mock_export:
            self._post(workspace_id="short", api_token="tooshort")
        mock_export.assert_not_called()
