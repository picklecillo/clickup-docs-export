import os

from clickup.pages import Page
from writer.utils import ensure_path_dirs_exist


class LocalWriter:
    root_dir = None

    def __init__(self, root_dir: str = ".", **_):
        current_dir = os.path.abspath(os.path.curdir)
        self.root_dir = os.path.join(current_dir, root_dir)

        ensure_path_dirs_exist(self.root_dir)

    def _write_file(self, path, filename, content):
        ensure_path_dirs_exist(path)

        file_path = os.path.join(path, filename)
        print(f"will write to {file_path}")

        formatted_content = f"{content.strip()}\n"

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(formatted_content)

    def _write_page(self, doc: Page, root_dir: str):
        abs_root = os.path.abspath(root_dir)
        abs_path = os.path.join(abs_root, doc.path)

        doc_filename = f"{doc.id}.md"

        self._write_file(abs_path, doc_filename, doc.content)

    def write(self, pages: dict):
        for _, page in pages.items():
            self._write_page(page, self.root_dir)
