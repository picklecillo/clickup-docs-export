import pytest

from clickup.clickup_reader import ClickupReader
from settings.config import Config


@pytest.mark.vcr()
def test_reader_default_params_ok():
    reader = ClickupReader(workspace_id=Config.workspace_id)

    reader.read_all_pages()

    assert len(reader.pages) == 6
