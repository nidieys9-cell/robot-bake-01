#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture (a tiny flour-dusted kitchen robot proudly holding up a
hilariously lopsided sourdough loaf) ships in this repository as
entry.png (JPEG-encoded, which the gate accepts: a whole PNG or JPEG,
at most 1 MiB, 1024x1024). This program copies it byte-for-byte, so
every run is deterministic and needs no network.
"""

import os
import struct
import sys


def jpeg_size(data):
    """Return (width, height) parsed from JPEG SOF markers."""
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[i + 5 : i + 7])[0]
            width = struct.unpack(">H", data[i + 7 : i + 9])[0]
            return width, height
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG SOF marker found")


def png_size(data):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    width, height = struct.unpack(">II", data[16:24])
    return width, height


MAX_BYTES = 1_048_576
JPEG_SIGNATURE = b"\xff\xd8\xff"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_signature_and_size(data):
    """Reject oversized or non-JPEG/PNG input before any output is written.

    Returns "jpeg" or "png". Raises SystemExit (via sys.exit) on failure,
    so a bad entry never produces a partial /output/entry.png.
    """
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the {MAX_BYTES}-byte gate")
    if data.startswith(JPEG_SIGNATURE):
        return "jpeg"
    if data.startswith(PNG_SIGNATURE):
        return "png"
    sys.exit("entry.png has neither a JPEG nor a PNG file signature")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()

    image_format = validate_signature_and_size(data)
    if image_format == "jpeg":
        width, height = jpeg_size(data)
    else:
        width, height = png_size(data)
    if (width, height) != (1024, 1024):
        sys.exit(f"entry.png is {width}x{height}, expected 1024x1024")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    print(f"wrote {dst}: {width}x{height}, {len(data)} bytes")


if __name__ == "__main__":
    main()
