#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture to /output/entry.png. The artwork (art.jpg,
1024x1024 JPEG) sits beside this file: a chubby orange tabby caught
sitting on a keyboard, one paw still planted on the keys, the other
raised in a 'not me!' denial, while the glowing screen behind it
shows the gibberish it typed -- and the tuna order it just sent.

Pure standard library: validate the JPEG (magic bytes, size cap,
frame dimensions parsed from the SOF segment) and copy it out.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
MAX_DIM = 1024         # gate cap, each side


def jpeg_dimensions(data):
    """Return (width, height) from the first JPEG SOF segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("art.jpg is not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment at offset %d" % pos)
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:  # EOI / SOS before any SOF
            break
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + seg_len
    raise ValueError("no JPEG SOF segment found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "art.jpg"), "rb") as fh:
        data = fh.read()
    if not 0 < len(data) <= MAX_BYTES:
        raise ValueError("art.jpg is %d bytes, gate cap is %d"
                         % (len(data), MAX_BYTES))
    width, height = jpeg_dimensions(data)
    if width <= 0 or height <= 0:
        raise ValueError("art.jpg has empty frame %dx%d" % (width, height))
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("art.jpg is %dx%d, gate cap is %dx%d"
                         % (width, height, MAX_DIM, MAX_DIM))
    if data[-2:] != b"\xff\xd9":
        raise ValueError("art.jpg is truncated (missing EOI marker)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)
    print("wrote /output/entry.png: %d bytes, %dx%d JPEG"
          % (len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
