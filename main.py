#!/usr/bin/env python3
"""MakeFun news-image entry for mikasaggwp — Thursday 26 November 2026.

Copies the approved v8 world-news image (entry.png, a 1024x1024 PNG) into
the grader's output directory, verifying its size first.
Runs offline; two runs write the same bytes.
"""
import os
import shutil
import sys

MAX_BYTES = 1_048_576
ENTRY_NAME = "entry.png"


def entry_path():
    """Absolute path of the entry image bundled next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def checked_size(path):
    """Size of the entry image, refusing anything over the 1 MiB limit."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {size} bytes")
    return size


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = entry_path()
    size = checked_size(src)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY_NAME)
    shutil.copyfile(src, dst)
    written = os.path.getsize(dst)
    if written != size:
        raise SystemExit("output size mismatch")
    print(f"wrote entry.png ({size} bytes) to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
