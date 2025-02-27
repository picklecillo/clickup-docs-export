import requests

from settings.config import Config
from settings.endpoints import Endpoints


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

    def _get(self, url: str) -> requests.Response:
        return requests.get(url, headers=self.config.headers, timeout=10)

    def search_docs(self, workspace_id: str) -> dict:
        print(f"Getting docs from workspace {workspace_id}")

        url = Endpoints.search_docs

        response = self._get(url)

        # TODO: go thru following result pages ("next_cursor" key)
        # print(response.text)
        return response.json()

    def get_doc_pages(self, doc_id: str) -> dict:
        print(f"get doc pages for doc {doc_id}")
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = self._get(url)
        # print(response.text)

        response_data = response.json()

        return response_data

    def get_doc(self, doc_id: str) -> dict:
        print(f"Getting doc {doc_id}")
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = self._get(url)

        # print(responise.text)
        return response.json()
