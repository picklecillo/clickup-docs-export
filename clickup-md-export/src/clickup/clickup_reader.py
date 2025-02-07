import requests

from settings.config import Config
from settings.endpoints import Endpoints


class ClickupReader:
    def __init__(self, workspace_id, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.workspace_id = workspace_id
        self.pages = []

    def search_docs(self):
        # TODO: move to clickup api client
        print(f"Getting docs from workspace {self.workspace_id}")

        url = Endpoints.search_docs

        response = requests.get(url, headers=Config.headers, timeout=10)

        # print(response.text)
        return response.json()

    def get_root_docs(self):
        # TODO: move to clickup api client
        all_docs = []

        results = self.search_docs()
        # TODO: go thru following result pages ("next_cursor" key)

        all_docs.extend(results["docs"])
        return all_docs

    def get_doc_pages(self, doc_id):
        # TODO: move to clickup api client

        print(f"get doc pages for doc {doc_id}")
        url = Endpoints.get_doc_pages.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)
        # print(response.text)

        response_data = response.json()

        return response_data

    def get_doc(self, doc_id):
        # TODO: move to clickup api client
        print(f"Getting doc {doc_id}")
        url = Endpoints.get_doc.format(doc_id=doc_id)

        response = requests.get(url, headers=Config.headers, timeout=10)

        # print(responise.text)
        return response.json()

    def get_page_data(self, page: dict, parent_dir: str) -> dict:
        obj = {
            "id": page["id"],
            "path": f"{parent_dir}{page['id']}",
            "title": page["name"],
            "content": page.get("content"),
            "pages": page.get("pages"),
        }

        return obj

    def get_nested_pages(self, doc, root_dir) -> list:
        if 'pages' in doc:
            for page in doc.get('pages', []):
                self.get_nested_pages(page, root_dir=f"{root_dir}{doc['id']}/pages/")
        else:

            # return [self.get_page_data(doc, root_dir)]
            self.pages.append(self.get_page_data(doc, root_dir))
            # nested_pages.append(self.get_page_data(doc, root_dir))
            # return nested_pages

    def read_all_pages(self) -> list:
        root_docs = self.get_root_docs()

        for doc in root_docs:
            root_doc_pages = self.get_doc_pages(doc["id"])

            for root_page in root_doc_pages:
                self.get_nested_pages(root_page, root_dir="./")
