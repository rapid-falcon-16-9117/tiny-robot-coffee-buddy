"""Tiny Robot Coffee Buddy Art Jam entry.

Reads entry.png from the repo root, validates it against the
competition gate (whole PNG, 1024x1024, at most 1 MiB), and copies
it to $MAKEFUN_OUTPUT_DIR/entry.png (fallback /output/entry.png).
Python 3.13 standard library only.
"""

import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()

    if data[:8] != PNG_MAGIC:
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1

    # Parse the IHDR chunk: width and height are big-endian uint32
    # at bytes 16..24 of the file.
    if len(data) < 24 or data[12:16] != b"IHDR":
        print("error: entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            f"error: entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
            file=sys.stderr,
        )
        return 1
    print(f"entry.png: {width}x{height}, {len(data)} bytes")

    if len(data) > MAX_BYTES:
        print(
            f"error: entry.png is {len(data)} bytes, over the "
            f"{MAX_BYTES} byte limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
