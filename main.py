#!/usr/bin/env python3
"""Deliver the v8 news image to the MakeFun output directory.

The image itself is produced by a separate build step and ships in this
repository as ``entry.png``. This script is only the delivery step: it
loads the image, checks it against the competition's 1 MiB size cap, and
writes a byte-for-byte copy into ``$MAKEFUN_OUTPUT_DIR`` (``/output`` when
the variable is unset).

Standard library only. No network access. Two runs write identical bytes.
"""

import os
import sys

SIZE_LIMIT = 1024 * 1024  # 1 MiB, the competition cap
IMAGE_NAME = "entry.png"


def script_folder():
    """Folder containing this script, which is also where entry.png lives."""
    return os.path.dirname(os.path.abspath(__file__))


def load_image(path):
    """Read the entry image, rejecting it when it is over the size cap."""
    with open(path, "rb") as source:
        blob = source.read()
    if len(blob) > SIZE_LIMIT:
        raise SystemExit(
            f"{IMAGE_NAME} is {len(blob)} bytes, over the 1 MiB limit"
        )
    return blob


def destination_folder():
    """Output directory from the environment, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def save_copy(blob, target):
    """Write the image bytes to the destination path."""
    with open(target, "wb") as sink:
        sink.write(blob)


def main():
    image_path = os.path.join(script_folder(), IMAGE_NAME)
    blob = load_image(image_path)
    folder = destination_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, IMAGE_NAME)
    save_copy(blob, target)
    print(f"wrote {IMAGE_NAME} ({len(blob)} bytes) to {folder}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
