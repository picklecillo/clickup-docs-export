import pytest

from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.settings.config import Config
from clickup_exporter.writer.local_writer import LocalWriter


@pytest.mark.vcr()
def test_writer_default_params_ok(tmp_path):
    reader = ClickupReader(workspace_id=Config.workspace_id)
    reader.read_all_pages()

    writer = LocalWriter(root_dir=tmp_path)
    writer.write(reader.pages)

    assert len(reader.pages) == 16
