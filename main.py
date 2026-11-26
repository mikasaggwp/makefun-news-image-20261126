#!/usr/bin/env python3
"""MakeFun news-image entry for mikasaggwp — Thursday 26 November 2026.

Copies the approved v8 world-news image (entry.png, 1024x1024 PNG bytes)
into the grader's output directory, verifying size first.
Runs offline; two runs write the same bytes.
"""
import os
import shutil
import sys

MAX_BYTES = 1_048_576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {size} bytes")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    written = os.path.getsize(dst)
    if written != size:
        raise SystemExit("output size mismatch")
    print(f"wrote entry.png ({size} bytes) to {out_dir}")


if __name__ == "__main__":
    sys.exit(main())
