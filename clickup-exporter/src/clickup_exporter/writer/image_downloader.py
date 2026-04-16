import mimetypes
import os
import re
from urllib.parse import urlparse

import requests

_IMAGE_RE = re.compile(r"(!\[([^\]]*)\]\()([^)]+)(\))")


def _is_remote(url: str) -> bool:
    return url.startswith(("http://", "https://"))


def _local_filename(url: str) -> str:
    """Derive a collision-resistant local filename from a URL.

    For a ClickUp URL like:
      .../t14334697/280faec6-3a09-42f3-94e0-ee73b5492dd4/image.png
    produces:
      280faec6-3a09-42f3-94e0-ee73b5492dd4_image.png
    """
    parts = urlparse(url).path.strip("/").split("/")
    if len(parts) >= 2:
        return f"{parts[-2]}_{parts[-1]}"
    return parts[-1]


def download_and_localize(content: str, dest_dir: str) -> str:
    """Download remote images referenced in *content*, save to *dest_dir*,
    and return the content with references rewritten to relative paths.
    Images that fail to download are left unchanged.
    """

    def replace(match):
        prefix, url, suffix = match.group(1), match.group(3), match.group(4)
        if not _is_remote(url):
            return match.group(0)
        filename = _local_filename(url)
        local_path = os.path.join(dest_dir, filename)
        try:
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            if not os.path.splitext(filename)[1]:
                content_type = resp.headers.get("Content-Type", "").split(";")[0].strip()
                ext = mimetypes.guess_extension(content_type) or ""
                # mimetypes can return .jpe for jpeg — normalise
                ext = {".jpe": ".jpg", ".jpeg": ".jpg"}.get(ext, ext)
                filename = filename + ext
                local_path = os.path.join(dest_dir, filename)
            with open(local_path, "wb") as fh:
                fh.write(resp.content)
            return f"{prefix}./{filename}{suffix}"
        except Exception:
            return match.group(0)

    return _IMAGE_RE.sub(replace, content)
