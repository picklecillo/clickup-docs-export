from clickup_exporter.clickup.api_client import ClickupAPIClient
from clickup_exporter.clickup.pages import Page


class ClickupReader:
    def __init__(self, workspace_id, config=None, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.workspace_id = workspace_id
        self.pages = {}
        self.api_client = ClickupAPIClient(config=config)

    def get_root_docs(self) -> list:
        all_docs = []

        results = self.api_client.search_docs(workspace_id=self.workspace_id)

        try:
            all_docs.extend(results["docs"])
        except KeyError:
            return []
        return all_docs

    def _get_doc_pages(self, doc_id):
        return self.api_client.get_doc_pages(doc_id)

    def _get_nested_pages(self, doc, root_dir):
        doc_path = f"{root_dir}{doc['id']}"

        if "pages" in doc:
            for page in doc.get("pages", []):
                self._get_nested_pages(page, root_dir=f"{doc_path}/")

        page = Page.from_data(page_data=doc, parent_dir=root_dir)
        self.pages[page.key] = page

    def read_all_pages(self):
        root_docs = self.get_root_docs()

        for doc in root_docs:
            root_doc_pages = self.api_client.get_doc_pages(doc["id"])

            for root_page in root_doc_pages:
                self._get_nested_pages(root_page, root_dir="")

            page = Page.from_data(page_data=doc, parent_dir="")
            self.pages[page.key] = page
