import pytest

from clickup.clickup_reader import ClickupReader
from settings.config import Config


@pytest.fixture(scope="session")
def vcr_config():
    return {
        "filter_headers": [("authorization", "your_pk_here")],
    }


@pytest.fixture
def read_all_pages():
    reader = ClickupReader(workspace_id=Config.workspace_id)

    reader.read_all_pages()

    return reader.pages
