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

    @classmethod
    def search_docs(cls, workspace_id: str):
        print(f"Getting docs from workspace {workspace_id}")

        url = Endpoints.search_docs

        response = requests.get(url, headers=Config.headers, timeout=10)

        # TODO: go thru following result pages ("next_cursor" key)
        # print(response.text)
        return response.json()

    @classmethod
    def get_doc_pages(cls, doc_id: str):
        print(f"get doc pages for doc {doc_id}")
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)
        # print(response.text)

        response_data = response.json()

        return response_data

    @classmethod
    def get_doc(cls, doc_id):
        print(f"Getting doc {doc_id}")
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)

        # print(responise.text)
        return response.json()
