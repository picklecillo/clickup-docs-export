import pytest

from clickup_exporter.clickup.clickup_reader import ClickupReader
from clickup_exporter.settings.config import Config


@pytest.mark.vcr()
def test_reader_default_params_ok():
    reader = ClickupReader(workspace_id=Config.workspace_id)
    reader.read_all_pages()

    root_doc_pages = 1
    leaf_pages = 6
    intermediate_pages = 6
    assert len(reader.pages) == root_doc_pages + leaf_pages + intermediate_pages
