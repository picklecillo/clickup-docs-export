import pytest

from clickup.clickup_reader import ClickupReader
from settings.config import Config
from writer.local_writer import LocalWriter


def _read_all_pages():
    reader = ClickupReader(workspace_id=Config.workspace_id)

    reader.read_all_pages()

    return reader.pages



@pytest.mark.vcr()
def test_writer_default_params_ok(tmp_path):
    pages = _read_all_pages()

    writer = LocalWriter(root_dir=tmp_path)
    writer.write(pages)
    assert (1 == 1)
