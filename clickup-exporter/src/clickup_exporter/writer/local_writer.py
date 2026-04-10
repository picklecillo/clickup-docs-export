import os

from mdutils.mdutils import MdUtils

from clickup_exporter.clickup.pages import Page
from clickup_exporter.writer.utils import ensure_path_dirs_exist


class LocalWriter:
    root_dir: str

    def __init__(self, root_dir: str = ".", **_):
        current_dir = os.path.abspath(os.path.curdir)
        self.root_dir = os.path.join(current_dir, root_dir)

        ensure_path_dirs_exist(self.root_dir)

    def write(self, pages: dict):
        for _, page in pages.items():
            self._write_page(page, self.root_dir)

    def _write_page(self, doc: Page, root_dir: str):
        md_page = self._get_md_page(doc=doc, root_dir=root_dir)
        dest_dir = os.path.join(os.path.abspath(root_dir), doc.folder_path)

        if doc.pages:
            self._write_page_index(doc=doc, md_page=md_page)

        self._write_page_content(doc=doc, md_page=md_page, dest_dir=dest_dir)

        md_page.create_md_file()

    def _get_md_page(self, doc: Page, root_dir: str):
        file_path = self._page_file_path(root_dir, doc.folder_path, f"{doc.id}-{doc.title_slug}")

        file = MdUtils(file_name=file_path, title=doc.title)
        return file

    def _page_file_path(self, root_dir: str, doc_folder_path: str, page_filename: str) -> str:
        abs_root = os.path.abspath(root_dir)
        abs_path = os.path.join(abs_root, doc_folder_path)

        ensure_path_dirs_exist(abs_path)
        file_path = os.path.join(abs_path, page_filename)

        return file_path

    def _write_page_index(self, doc, md_page):
        md_page.new_header(level=1, title="Subpages", add_table_of_contents="n")

        subpages = []
        for page in doc.pages:
            page_id = page["id"]
            title = page.get("name") or "Untitled"
            slug = title.lower().replace(" ", "_")
            subpages.append(f"[{title}](./{page_id}/{page_id}-{slug}.md)")

        md_page.new_list(items=subpages, marked_with="*")
        md_page.new_line()

    def _write_page_content(self, doc, md_page, dest_dir: str):
        from clickup_exporter.writer.image_downloader import download_and_localize

        content = download_and_localize(doc.content, dest_dir)
        md_page.write(content)
