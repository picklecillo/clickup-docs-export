from clickup_exporter.settings.config import Config


def test_workspace_id_kwarg_overrides_env():
    config = Config(workspace_id="custom_ws")
    assert config.workspace_id == "custom_ws"


def test_api_token_kwarg_overrides_env():
    config = Config(api_token="pk_mytoken")
    assert config.api_token == "pk_mytoken"


def test_base_url_includes_workspace_id():
    config = Config(workspace_id="ws_abc")
    assert "ws_abc" in config.base_url


def test_base_url_kwarg_overrides_default():
    config = Config(base_url="https://custom.example.com/")
    assert config.base_url == "https://custom.example.com/"


def test_headers_include_api_token():
    config = Config(api_token="pk_mytoken")
    assert config.headers["Authorization"] == "pk_mytoken"


def test_headers_include_accept_json():
    config = Config()
    assert config.headers["accept"] == "application/json"


def test_export_dir_default():
    config = Config()
    assert config.export_dir == "tmp/export/"


def test_export_dir_kwarg_overrides_default():
    config = Config(export_dir="/my/export/dir")
    assert config.export_dir == "/my/export/dir"
