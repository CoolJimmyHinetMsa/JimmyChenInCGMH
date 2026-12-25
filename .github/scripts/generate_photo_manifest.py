#!/usr/bin/env python3
import json
from pathlib import Path
from urllib.parse import quote


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
PHOTO_DIRECTORY = REPOSITORY_ROOT / "Photo"
MANIFEST_PATH = PHOTO_DIRECTORY / "photo-manifest.json"


def main():
    photos = sorted(
        (
            quote(path.relative_to(REPOSITORY_ROOT).as_posix(), safe="/")
            for path in PHOTO_DIRECTORY.iterdir()
            if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg"}
        ),
        key=str.casefold,
    )
    MANIFEST_PATH.write_text(
        json.dumps(photos, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
