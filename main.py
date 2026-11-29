#!/usr/bin/env python3
"""Publish entry.png for the make.fun bounty.

"Sum up 28 November's world news in one image" — a front page drawn
with PIL by build_image.py (run at build time) and shipped here as a
real binary PNG.

This file is stdlib-only on purpose: it copies entry.png into the
output directory (MAKEFUN_OUTPUT_DIR, or /output by default) and
validates the PNG header, size and dimensions before writing.
No network access, no third-party packages.
"""

import hashlib
import os
import shutil
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data):
    """Parse width/height out of the IHDR chunk of a PNG byte string."""
    if data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic bytes)")
    if len(data) < 33:
        raise ValueError("PNG too short for an IHDR chunk")
    chunk_len, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or chunk_len != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry.png is %d bytes, over the 1 MiB limit" % len(data))
    width, height = read_png_size(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))

    shutil.copyfile(src, dst)
    digest = hashlib.sha256(data).hexdigest()
    # Re-read the copy and confirm it is identical to the source.
    with open(dst, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != digest:
        raise ValueError("copied entry.png does not match the source")
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
