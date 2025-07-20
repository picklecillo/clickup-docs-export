import pytest

from clickup_exporter.clickup.clickup_reader import ClickupReader


@pytest.fixture(scope="module")
def vcr_config():
    return {
        "filter_headers": [("authorization", "your_pk_here")],
    }


@pytest.fixture
def read_all_pages():
    reader = ClickupReader(workspace_id=9011088027)

    reader.read_all_pages()

    return reader.pages
