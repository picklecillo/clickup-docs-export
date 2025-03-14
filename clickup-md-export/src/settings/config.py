from dotenv import dotenv_values

env_config = dotenv_values("../.env")


class Config:
    workspace_id = env_config.get("CLICKUP_WORKSPACE_ID")
    api_token = env_config.get("CLICKUP_API_TOKEN")
    base_url = f"https://api.clickup.com/api/v3/workspaces/{workspace_id}/"
    default_export_dir = "tmp/export/"

    @property
    def headers(self):
        return {
            "accept": "application/json",
            "Authorization": self.api_token,
        }
