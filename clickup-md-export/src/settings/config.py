import os

from dotenv import dotenv_values

ENV = os.environ["ENV"]
env_config = dotenv_values(f"../../.env.{ENV}")

class Config:
    workspace_id = None
    api_token = None
    base_url = None
    export_dir = None

    default_export_dir = "tmp/export/"

    def __init__(self, **kwargs):
        self.workspace_id = kwargs.get(
            "workspace_id", env_config.get("CLICKUP_WORKSPACE_ID")
        )
        self.api_token = kwargs.get("api_token", env_config.get("CLICKUP_API_TOKEN"))
        self.base_url = kwargs.get(
            "base_url",
            f"https://api.clickup.com/api/v3/workspaces/{self.workspace_id}/",
        )
        self.export_dir = kwargs.get("export_dir", self.default_export_dir)

    @property
    def headers(self):
        return {
            "accept": "application/json",
            "Authorization": self.api_token,
        }
