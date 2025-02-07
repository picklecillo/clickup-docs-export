import json
import os

from writer.utils import ensure_path_dirs_exist


class LocalWriter:
    root_dir = '.'

    def __init__(self, root_dir, **_):
        current_dir = os.path.abspath(os.path.curdir)
        self.root_dir = os.path.join(current_dir, root_dir)

        ensure_path_dirs_exist(self.root_dir)

    def _write_file(self, path, filename, content):
        ensure_path_dirs_exist(path)

        file_path = os.path.join(path, filename)
        print(f"will write to {file_path}")
        # print(f"on page {content.get('name', '')}, path: {file_path}")

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(json.dumps(content, indent=4, ensure_ascii=False))

    def flattened_write(self, doc: list, root_dir: str):

        abs_root = os.path.abspath(root_dir)
        abs_path = os.path.join(abs_root, doc["path"])

        doc_filename = f'{doc["id"]}.md'

        self._write_file(abs_path, doc_filename, doc["content"])

    def write(self, pages: list):
        for page in pages:
            self.flattened_write(page, self.root_dir)
