from unittest.mock import MagicMock, patch

import pytest
import requests

from clickup_exporter.writer.image_downloader import (
    _local_filename,
    download_and_localize,
)


def _mock_response(content=b"imgdata", status=200):
    resp = MagicMock()
    resp.content = content
    resp.raise_for_status = MagicMock()
    if status >= 400:
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
    return resp


def test_remote_image_is_downloaded_and_path_rewritten(tmp_path):
    url = "https://t14334697.p.clickup-attachments.com/t14334697/280faec6-3a09-42f3-94e0-ee73b5492dd4/image.png"
    content = f"![alt text]({url})"

    with patch("clickup_exporter.writer.image_downloader.requests.get") as mock_get:
        mock_get.return_value = _mock_response(b"png_bytes")
        result = download_and_localize(content, str(tmp_path))

    expected_filename = "280faec6-3a09-42f3-94e0-ee73b5492dd4_image.png"
    assert f"./{ expected_filename}" in result
    assert (tmp_path / expected_filename).read_bytes() == b"png_bytes"


def test_non_remote_url_is_left_unchanged(tmp_path):
    content = "![logo](./assets/logo.png)"
    result = download_and_localize(content, str(tmp_path))
    assert result == content
    assert list(tmp_path.iterdir()) == []


def test_failed_download_preserves_original_url(tmp_path):
    url = "https://example.com/broken/image.png"
    content = f"![img]({url})"

    with patch("clickup_exporter.writer.image_downloader.requests.get") as mock_get:
        mock_get.side_effect = requests.ConnectionError("network error")
        result = download_and_localize(content, str(tmp_path))

    assert result == content
    assert list(tmp_path.iterdir()) == []


def test_multiple_images_are_all_downloaded(tmp_path):
    url1 = "https://cdn.example.com/uuid-aaa/first.png"
    url2 = "https://cdn.example.com/uuid-bbb/second.png"
    content = f"![a]({url1}) and ![b]({url2})"

    with patch("clickup_exporter.writer.image_downloader.requests.get") as mock_get:
        mock_get.return_value = _mock_response(b"data")
        result = download_and_localize(content, str(tmp_path))

    assert "./uuid-aaa_first.png" in result
    assert "./uuid-bbb_second.png" in result
    assert (tmp_path / "uuid-aaa_first.png").exists()
    assert (tmp_path / "uuid-bbb_second.png").exists()


def test_filename_uses_penultimate_path_segment_for_uniqueness():
    url = "https://t14334697.p.clickup-attachments.com/t14334697/280faec6-3a09-42f3-94e0-ee73b5492dd4/image.png"
    assert _local_filename(url) == "280faec6-3a09-42f3-94e0-ee73b5492dd4_image.png"


def test_filename_single_segment_url():
    assert _local_filename("https://example.com/photo.jpg") == "photo.jpg"
