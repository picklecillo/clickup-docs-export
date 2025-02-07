from clickup.clickup_reader import ClickupReader
from settings.config import Config
from writer.local_writer import LocalWriter


def export():
    print("Hello from clickup_export!")

    clickup_reader = ClickupReader(workspace_id=Config.workspace_id)

    clickup_reader.read_all_pages()

    pages = clickup_reader.pages

    # TODO: move to export param
    root_dir = "tmp/export/"

    writer = LocalWriter(root_dir=root_dir)
    writer.write(pages)


if __name__ == "__main__":
    export()
