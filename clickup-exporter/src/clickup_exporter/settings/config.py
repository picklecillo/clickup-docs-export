import logging

from clickup_exporter.env_config import EnvConfig

logger = logging.getLogger(__name__)


class Config:
    workspace_id = None
    api_token = None
    base_url = None
    export_dir = None

    default_export_dir = "tmp/export/"

    def __init__(self, **kwargs):
        logger.info('init Config with kwargs: %s', kwargs)
        self.workspace_id = kwargs.get(
            "workspace_id", EnvConfig.clickup_workspace_id
        )
        self.api_token = kwargs.get("api_token", EnvConfig.clickup_api_token)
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
