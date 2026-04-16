import os

from dotenv import dotenv_values

_file_config = dotenv_values(".env")


def _get(key: str, default: str) -> str:
    return os.environ.get(key) or _file_config.get(key, default)


class EnvConfig:
    env = _get("ENV", "DEVELOPMENT")
    clickup_workspace_id = _get("CLICKUP_WORKSPACE_ID", "fake-id")
    clickup_api_token = _get("CLICKUP_API_TOKEN", "asdf")
