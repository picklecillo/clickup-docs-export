from unittest.mock import MagicMock

from clickup_exporter.clickup.clickup_reader import ClickupReader


def make_reader(search_docs_return=None, doc_pages_return=None):
    reader = ClickupReader(workspace_id="ws_test")
    reader.api_client = MagicMock()
    if search_docs_return is not None:
        reader.api_client.search_docs.return_value = search_docs_return
    if doc_pages_return is not None:
        reader.api_client.get_doc_pages.return_value = doc_pages_return
    return reader


def test_get_root_docs_returns_docs_list():
    reader = make_reader(search_docs_return={"docs": [{"id": "d1"}, {"id": "d2"}]})
    docs = reader.get_root_docs()
    assert len(docs) == 2
    assert docs[0]["id"] == "d1"


def test_get_root_docs_returns_empty_list_when_key_missing():
    reader = make_reader(search_docs_return={"error": "not found"})
    docs = reader.get_root_docs()
    assert docs == []


def test_get_root_docs_returns_empty_list_on_empty_response():
    reader = make_reader(search_docs_return={})
    docs = reader.get_root_docs()
    assert docs == []


def test_get_nested_pages_adds_page():
    reader = make_reader()
    reader._get_nested_pages({"id": "p1", "name": "Page One"}, root_dir="")
    assert "page_one_p1" in reader.pages


def test_get_nested_pages_recursively_adds_child_pages():
    reader = make_reader()
    reader._get_nested_pages(
        {
            "id": "p1",
            "name": "Parent",
            "pages": [{"id": "p2", "name": "Child"}],
        },
        root_dir="",
    )
    assert "parent_p1" in reader.pages
    assert "child_p2" in reader.pages


def test_get_nested_pages_deep_nesting():
    reader = make_reader()
    reader._get_nested_pages(
        {
            "id": "p1",
            "name": "Root",
            "pages": [
                {
                    "id": "p2",
                    "name": "Child A",
                    "pages": [{"id": "p3", "name": "Grandchild"}],
                },
                {"id": "p4", "name": "Child B"},
            ],
        },
        root_dir="",
    )
    assert len(reader.pages) == 4


def test_read_all_pages_empty_workspace():
    reader = make_reader(search_docs_return={}, doc_pages_return=[])
    reader.read_all_pages()
    assert reader.pages == {}


def test_read_all_pages_calls_api_with_correct_workspace_id():
    reader = make_reader(search_docs_return={"docs": []}, doc_pages_return=[])
    reader.read_all_pages()
    reader.api_client.search_docs.assert_called_once_with(workspace_id="ws_test")
