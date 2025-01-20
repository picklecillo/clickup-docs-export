import requests

from settings.config import Config
from settings.endpoints import Endpoints
from writer.local_writer import LocalWriter


class ClickupClient:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def search_docs(self):
        print(f"Getting docs from workspace {Config.workspace_id}")

        url = Endpoints.search_docs

        response = requests.get(url, headers=Config.headers, timeout=10)

        # print(response.text)
        return response.json()

    def get_all_root_docs(self):
        all_docs = []

        results = self.search_docs()
        # TODO: go thru following result pages ("next_cursor" key)

        all_docs.extend(results["docs"])
        return all_docs

    def get_doc_pages(self, doc_id):
        print(f"get doc pages for doc {doc_id}")
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)
        # print(response.text)

        response_data = response.json()

        return response_data

    def get_doc(self, doc_id):
        print(f"Getting doc {doc_id}")
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)

        # print(responise.text)
        return response.json()

    def traverse_pages(self, doc: dict):
        doc_id = doc["id"]

        doc = self.get_doc(doc_id)
        doc_pages = self.get_doc_pages(doc_id)

        return {**doc, "pages": doc_pages}

    def export(self):
        root_docs = self.get_all_root_docs()

        doc_trees = [self.traverse_pages(doc) for doc in root_docs]

        writer = LocalWriter()

        for doc in doc_trees:
            writer.write_docs(doc)
