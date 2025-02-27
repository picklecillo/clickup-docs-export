from clickup.clickup_reader import ClickupReader
from settings.config import Config
from writer.local_writer import LocalWriter


def export():
    config = Config()

    print(f"Running Clickup docs export for workspace {config.workspace_id}")

    clickup_reader = ClickupReader(workspace_id=config.workspace_id)
    clickup_reader.read_all_pages()

    root_dir = config.default_export_dir

    writer = LocalWriter(root_dir=root_dir)
    writer.write(clickup_reader.pages)


if __name__ == "__main__":
    export()
