"""
Tests that form/explicit credentials propagate through the full stack
and are never silently replaced by env-var defaults.
"""
from unittest.mock import MagicMock, patch

import pytest

from clickup_exporter.clickup.api_client import ClickupAPIClient
from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.commands.export import export
from clickup_exporter.settings.config import Config

FORM_WORKSPACE_ID = "12345678"
FORM_API_TOKEN = "pk_form_token_that_is_at_least_forty_chars_long_xx"
ENV_WORKSPACE_ID = "99999999"
ENV_API_TOKEN = "pk_env_token_that_must_never_be_used_in_web_mode_x"


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

def test_config_uses_explicit_workspace_id():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
    assert config.workspace_id == FORM_WORKSPACE_ID


def test_config_uses_explicit_api_token():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
    assert config.api_token == FORM_API_TOKEN


def test_config_explicit_values_beat_env():
    with patch("clickup_exporter.settings.config.EnvConfig") as mock_env:
        mock_env.clickup_workspace_id = ENV_WORKSPACE_ID
        mock_env.clickup_api_token = ENV_API_TOKEN
        config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)

    assert config.workspace_id == FORM_WORKSPACE_ID
    assert config.api_token == FORM_API_TOKEN


# ---------------------------------------------------------------------------
# ClickupAPIClient
# ---------------------------------------------------------------------------

def test_api_client_uses_provided_config():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
    client = ClickupAPIClient(config=config)
    assert client.config.api_token == FORM_API_TOKEN
    assert client.config.workspace_id == FORM_WORKSPACE_ID


def test_api_client_without_config_falls_back_to_env():
    """No-arg construction keeps existing CLI behaviour — env fallback."""
    with patch("clickup_exporter.settings.config.EnvConfig") as mock_env:
        mock_env.clickup_workspace_id = ENV_WORKSPACE_ID
        mock_env.clickup_api_token = ENV_API_TOKEN
        client = ClickupAPIClient()
    assert client.config.api_token == ENV_API_TOKEN


def test_api_client_provided_config_not_overridden_by_env():
    with patch("clickup_exporter.settings.config.EnvConfig") as mock_env:
        mock_env.clickup_workspace_id = ENV_WORKSPACE_ID
        mock_env.clickup_api_token = ENV_API_TOKEN
        config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
        client = ClickupAPIClient(config=config)

    assert client.config.api_token == FORM_API_TOKEN
    assert client.config.workspace_id == FORM_WORKSPACE_ID


# ---------------------------------------------------------------------------
# ClickupReader
# ---------------------------------------------------------------------------

def test_reader_passes_config_to_api_client():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
    reader = ClickupReader(workspace_id=FORM_WORKSPACE_ID, config=config)
    assert reader.api_client.config.api_token == FORM_API_TOKEN
    assert reader.api_client.config.workspace_id == FORM_WORKSPACE_ID


def test_reader_without_config_api_client_still_initialised():
    """No-config path keeps existing behaviour."""
    reader = ClickupReader(workspace_id=FORM_WORKSPACE_ID)
    assert reader.api_client.config is not None


# ---------------------------------------------------------------------------
# export command
# ---------------------------------------------------------------------------

def test_export_command_passes_config_to_reader():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)

    with patch("clickup_exporter.commands.export.ClickupReader") as MockReader, \
         patch("clickup_exporter.commands.export.LocalWriter") as MockWriter, \
         patch("clickup_exporter.commands.export.shutil.make_archive", return_value="/tmp/fake.zip"):

        mock_reader = MagicMock()
        mock_reader.pages = {}
        MockReader.return_value = mock_reader

        mock_writer = MagicMock()
        mock_writer.root_dir = "/tmp/fake"
        MockWriter.return_value = mock_writer

        export(config=config, page_limit=0)

    MockReader.assert_called_once_with(workspace_id=FORM_WORKSPACE_ID, config=config)


def test_export_command_config_api_token_reaches_reader():
    config = Config(workspace_id=FORM_WORKSPACE_ID, api_token=FORM_API_TOKEN)
    captured = {}

    original_init = ClickupReader.__init__

    def spy_init(self, workspace_id, config=None, *args, **kwargs):
        captured["config"] = config
        # Don't call original — avoid real API calls
        self.workspace_id = workspace_id
        self.pages = {}
        self.api_client = MagicMock()

    with patch.object(ClickupReader, "__init__", spy_init), \
         patch("clickup_exporter.commands.export.LocalWriter") as MockWriter, \
         patch("clickup_exporter.commands.export.shutil.make_archive", return_value="/tmp/fake.zip"):

        mock_writer = MagicMock()
        mock_writer.root_dir = "/tmp/fake"
        MockWriter.return_value = mock_writer

        export(config=config, page_limit=0)

    assert captured["config"] is config
    assert captured["config"].api_token == FORM_API_TOKEN
