import pytest

from writer.local_writer import LocalWriter


@pytest.mark.vcr()
def test_writer_default_params_ok(tmp_path, read_all_pages):
    pages = read_all_pages

    writer = LocalWriter(root_dir=tmp_path)
    writer.write(pages)

    assert len(pages) == 13
