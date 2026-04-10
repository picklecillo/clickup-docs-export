from clickup_exporter.writer.utils import ensure_path_dirs_exist


def test_creates_nested_directories(tmp_path):
    new_dir = tmp_path / "new" / "nested" / "dir"
    assert not new_dir.exists()
    ensure_path_dirs_exist(str(new_dir))
    assert new_dir.exists()


def test_does_not_raise_if_directory_already_exists(tmp_path):
    ensure_path_dirs_exist(str(tmp_path))
