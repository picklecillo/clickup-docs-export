import json
import os

from writer.utils import setup_dir


class LocalWriter:
    def write_page(self, page_data, path):
        setup_dir(path)

        file_path = os.path.join(path, f"{page_data['id']}.md")
        print(f"on page {page_data.get('name', '')}, path: {file_path}")

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(json.dumps(page_data["content"], indent=4, ensure_ascii=False))

    def write_docs(self, doc: dict, root_folder_path="./export/md/"):
        print(f"write_docs for root folder: {root_folder_path}")
        doc_path = os.path.join(root_folder_path, doc["id"])

        if doc.get("content"):
            print(f"content: {doc['content']}")
            self.write_page(doc, doc_path)

        if "pages" in doc:
            nested_pages_path = os.path.join(doc_path, "pages")

            for page in doc["pages"]:
                self.write_docs(page, root_folder_path=nested_pages_path)
