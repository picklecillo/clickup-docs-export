from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.settings.config import Config
from clickup_exporter.writer.local_writer import LocalWriter


def export(config: Config):
    print(f"Running Clickup docs export for workspace {config.workspace_id}")

    clickup_reader = ClickupReader(workspace_id=config.workspace_id)
    clickup_reader.read_all_pages()

    writer = LocalWriter(root_dir=config.export_dir)
    writer.write(clickup_reader.pages)

    return writer.root_dir
