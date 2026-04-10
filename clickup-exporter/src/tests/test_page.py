from clickup_exporter.clickup.pages import Page


def make_page_data(**kwargs):
    defaults = {"id": "abc123", "name": "Test Page", "content": "Hello", "pages": []}
    return {**defaults, **kwargs}


def test_from_data_sets_id():
    page = Page.from_data(make_page_data(id="xyz"), parent_dir="")
    assert page.id == "xyz"


def test_from_data_sets_title():
    page = Page.from_data(make_page_data(name="My Page"), parent_dir="")
    assert page.title == "My Page"


def test_from_data_none_name_defaults_to_untitled():
    page = Page.from_data(make_page_data(name=None), parent_dir="")
    assert page.title == "Untitled"


def test_from_data_title_slug_lowercases_and_replaces_spaces():
    page = Page.from_data(make_page_data(name="Hello World"), parent_dir="")
    assert page.title_slug == "hello_world"


def test_from_data_key_is_slug_and_id():
    page = Page.from_data(make_page_data(id="p1", name="My Doc"), parent_dir="")
    assert page.key == "my_doc_p1"


def test_from_data_sets_content():
    page = Page.from_data(make_page_data(content="Some content"), parent_dir="")
    assert page.content == "Some content"


def test_from_data_missing_content_defaults_to_empty_string():
    page = Page.from_data({"id": "p1", "name": "Page"}, parent_dir="")
    assert page.content == ""


def test_from_data_missing_pages_defaults_to_empty_list():
    page = Page.from_data({"id": "p1", "name": "Page"}, parent_dir="")
    assert page.pages == []


def test_from_data_folder_path():
    page = Page.from_data(make_page_data(id="p1"), parent_dir="root/dir/")
    assert page.folder_path == "root/dir/p1"


def test_from_data_file_path():
    page = Page.from_data(make_page_data(id="p1"), parent_dir="root/")
    assert page.file_path == "root/p1/p1"


def test_from_data_pages_list_is_preserved():
    subpages = [{"id": "child1", "name": "Child"}]
    page = Page.from_data(make_page_data(pages=subpages), parent_dir="")
    assert page.pages == subpages
