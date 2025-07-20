import os

from mdutils.mdutils import MdUtils

from clickup_exporter.clickup.pages import Page
from clickup_exporter.writer.utils import ensure_path_dirs_exist


class LocalWriter:
    root_dir = None

    def __init__(self, root_dir: str = ".", **_):
        current_dir = os.path.abspath(os.path.curdir)
        self.root_dir = os.path.join(current_dir, root_dir)

        ensure_path_dirs_exist(self.root_dir)

    def _write_page(self, doc: Page, root_dir: str):
        abs_root = os.path.abspath(root_dir)
        abs_path = os.path.join(abs_root, doc.folder_path)

        ensure_path_dirs_exist(abs_path)
        file_path = os.path.join(abs_path, f"{doc.id}-{doc.title_slug}")

        md_page = MdUtils(file_name=file_path, title=doc.title)

        if doc.pages:
            md_page.new_header(level=1, title="Subpages", add_table_of_contents="n")

            subpages = [
                f"[{page['id']}](./{page['id']}/{page['id']}.md)" for page in doc.pages
            ]

            md_page.new_list(items=subpages, marked_with="*")
            md_page.new_line()

        md_page.write(doc.content)

        md_page.create_md_file()

    def write(self, pages: dict):
        for _, page in pages.items():
            self._write_page(page, self.root_dir)
