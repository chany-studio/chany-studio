"""Save the exact public Behance photo returned by discovery for Work's image tool."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from PIL import Image


MAX_BYTES = 8 * 1024 * 1024
MAX_PIXELS = 25_000_000
CDN_HOSTS = {"mir-s3-cdn-cf.behance.net", "mir-s3-cdn-cf.behance.com"}
ASSET_PATH = re.compile(r"/project_modules/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+\.(?:jpg|jpeg|png|webp)", re.I)
FORMATS = {"image/jpeg": ("JPEG", "jpg"), "image/png": ("PNG", "png"), "image/webp": ("WEBP", "webp")}


def fetch_image(url, destination):
    source = urlsplit(url)
    if (source.scheme != "https" or source.netloc not in CDN_HOSTS or source.fragment
            or not ASSET_PATH.fullmatch(source.path)):
        raise ValueError("Expected an observed HTTPS Behance project image URL")

    with TemporaryDirectory(prefix="chany-behance-") as temporary:
        file = Path(temporary) / "response"
        response = subprocess.run(
            ["curl", "--disable", "--globoff", "--fail", "--silent", "--show-error",
             "--proto", "=https", "--connect-timeout", "15", "--max-time", "25",
             "--max-filesize", str(MAX_BYTES), "--header", "Accept: image/jpeg, image/png, image/webp",
             "--output", str(file), "--write-out", "%{http_code} %{content_type}", "--", url],
            capture_output=True, text=True, timeout=27,
        )
        if response.returncode:
            raise ValueError(response.stderr.strip() or f"curl exited with status {response.returncode}")
        status, _, content_type = response.stdout.strip().partition(" ")
        media_type = content_type.split(";", 1)[0].strip().lower()
        if status != "200" or media_type not in FORMATS:
            raise ValueError("Behance did not return a supported image")
        with file.open("rb") as image_file:
            body = image_file.read(MAX_BYTES + 1)
    if not body or len(body) > MAX_BYTES:
        raise ValueError("Behance image is empty or exceeds the supported file size")

    expected_format, extension = FORMATS[media_type]
    with Image.open(io.BytesIO(body), formats=[expected_format]) as photo:
        width, height = photo.size
        if width * height > MAX_PIXELS or getattr(photo, "is_animated", False):
            raise ValueError("Behance image exceeds the supported dimensions or is animated")
        photo.load()

    digest = hashlib.sha256(body).hexdigest()
    destination.mkdir(parents=True, exist_ok=True)
    path = destination.resolve() / f"{digest}.{extension}"
    if path.exists():
        if path.read_bytes() != body:
            raise ValueError("Existing Work file does not match the image")
    else:
        with path.open("xb") as output:
            output.write(body)
    return {"url": url, "path": str(path), "sha256": digest, "width": width, "height": height}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("directory", type=Path, help="Private directory in the current task workspace")
    args = parser.parse_args()
    try:
        result = fetch_image(args.url, args.directory)
    except (ValueError, OSError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"Behance image unavailable: {error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
