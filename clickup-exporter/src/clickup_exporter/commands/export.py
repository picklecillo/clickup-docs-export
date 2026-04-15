import logging
import shutil

from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.settings.config import Config
from clickup_exporter.writer.local_writer import LocalWriter

logger = logging.getLogger(__name__)


def export(config: Config, page_limit: int | None = None):
    logger.info("Running Clickup docs export for workspace %s", config.workspace_id)

    clickup_reader = ClickupReader(workspace_id=config.workspace_id, config=config)
    clickup_reader.read_all_pages()

    all_pages = clickup_reader.pages
    total_pages = len(all_pages)

    pages = dict(list(all_pages.items())[:page_limit]) if page_limit is not None else all_pages
    pages_exported = len(pages)

    writer = LocalWriter(root_dir=config.export_dir)
    writer.write(pages)

    zip_path = shutil.make_archive(writer.root_dir.rstrip("/"), "zip", writer.root_dir)
    logger.info("Export zipped to %s (%d/%d pages)", zip_path, pages_exported, total_pages)

    return zip_path, pages_exported, total_pages
