from clickup_exporter.clickup.pages import Page
from clickup_exporter.writer.local_writer import LocalWriter


def make_page(id="p1", name="Test Page", content="", pages=None):
    return Page.from_data(
        {"id": id, "name": name, "content": content, "pages": pages or []},
        parent_dir="",
    )


def test_write_creates_one_file_per_page(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    pages = {
        "page_one_p1": make_page(id="p1", name="Page One"),
        "page_two_p2": make_page(id="p2", name="Page Two"),
    }
    writer.write(pages)
    assert len(list(tmp_path.rglob("*.md"))) == 2


def test_write_page_content_appears_in_file(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(id="p1", name="My Doc", content="Some markdown content")
    writer.write({"my_doc_p1": page})
    md_files = list(tmp_path.rglob("*.md"))
    assert "Some markdown content" in md_files[0].read_text()


def test_write_page_title_appears_in_file(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(id="p1", name="My Doc")
    writer.write({"my_doc_p1": page})
    md_files = list(tmp_path.rglob("*.md"))
    assert "My Doc" in md_files[0].read_text()


def test_write_page_with_subpages_includes_subpages_section(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(
        id="p1",
        name="Parent",
        pages=[{"id": "child1", "name": "Child One"}],
    )
    writer.write({"parent_p1": page})
    content = list(tmp_path.rglob("*.md"))[0].read_text()
    assert "Subpages" in content
    assert "child1" in content


def test_write_page_without_subpages_omits_subpages_section(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(id="p1", name="Leaf Page", pages=[])
    writer.write({"leaf_page_p1": page})
    content = list(tmp_path.rglob("*.md"))[0].read_text()
    assert "Subpages" not in content


def test_subpage_link_points_to_correct_filename(tmp_path):
    # Files are written as {id}-{title_slug}.md, so links must match that format.
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(
        id="p1",
        name="Parent",
        pages=[{"id": "child1", "name": "Child One"}],
    )
    writer.write({"parent_p1": page})
    content = list(tmp_path.rglob("*.md"))[0].read_text()
    assert "child1/child1-child_one.md" in content


def test_subpage_link_uses_page_title_as_link_text(tmp_path):
    writer = LocalWriter(root_dir=tmp_path)
    page = make_page(
        id="p1",
        name="Parent",
        pages=[{"id": "child1", "name": "Child One"}],
    )
    writer.write({"parent_p1": page})
    content = list(tmp_path.rglob("*.md"))[0].read_text()
    assert "[Child One]" in content
