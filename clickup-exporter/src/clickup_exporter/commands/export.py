import shutil

from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.settings.config import Config
from clickup_exporter.writer.local_writer import LocalWriter


def export(config: Config):
    print(f"Running Clickup docs export for workspace {config.workspace_id}")

    clickup_reader = ClickupReader(workspace_id=config.workspace_id)
    clickup_reader.read_all_pages()

    writer = LocalWriter(root_dir=config.export_dir)
    writer.write(clickup_reader.pages)

    zip_path = shutil.make_archive(writer.root_dir.rstrip("/"), "zip", writer.root_dir)
    print(f"Export zipped to {zip_path}")

    return zip_path
