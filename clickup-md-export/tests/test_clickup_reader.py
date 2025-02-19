import pytest

from clickup.clickup_reader import ClickupReader
from settings.config import Config


@pytest.mark.vcr()
def test_reader_default_params_ok():
    reader = ClickupReader(workspace_id=Config.workspace_id)

    reader.read_all_pages()

    leaf_pages = 6
    intermediate_pages = 6
    assert len(reader.pages) == leaf_pages + intermediate_pages
