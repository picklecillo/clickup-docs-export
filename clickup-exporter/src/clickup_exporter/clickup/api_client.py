from urllib.parse import urljoin

import requests

from clickup_exporter.clickup.endpoints import Endpoints
from clickup_exporter.settings.config import Config


class ClickupAPIClient:
    """
    Clickup API Client

    * make requests
    * handle exceptions
    * return json responses
    * no data classes here
    """

    config = None

    def __init__(self):
        self.config = Config()

    def _url(self, url: str) -> str:
        return urljoin(self.config.base_url, url)

    def _get(self, url: str) -> requests.Response:
        return requests.get(self._url(url), headers=self.config.headers, timeout=10)

    def search_docs(self, workspace_id: str) -> dict:
        print(f"Getting docs from workspace {workspace_id}")

        url = Endpoints.search_docs

        response = self._get(url)

        # TODO: go thru following result pages ("next_cursor" key)

        return response.json()

    def get_doc_pages(self, doc_id: str) -> dict:
        print(f"get doc pages for doc {doc_id}")
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = self._get(url)

        return response.json()

    def get_doc(self, doc_id: str) -> dict:
        print(f"Getting doc {doc_id}")
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = self._get(url)

        return response.json()
