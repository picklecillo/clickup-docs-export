from dotenv import dotenv_values

env_config = dotenv_values(".env")


class EnvConfig:
    env = env_config.get("ENV", "DEVELOPMENT")
    clickup_workspace_id = env_config.get("CLICKUP_WORKSPACE_ID", "fake-id")
    clickup_api_token = env_config.get("CLICKUP_API_TOKEN", "asdf")
