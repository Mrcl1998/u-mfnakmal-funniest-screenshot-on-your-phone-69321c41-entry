"""Funniest Screenshot On Your Phone — make.fun entry.

The entry is one picture: a phone screenshot of a chat that went wrong.
A message meant for someone else lands in the neighbourhood chief's chat
instead, and the reply is the whole joke. The picture ships beside this
program as ``screenshot.png``; this program copies it byte-for-byte to
``/output/entry.png`` so the judge sees exactly the composed screenshot.

Pure standard library. No network, no randomness, no model calls.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

ASSET_NAME = "screenshot.png"
OUTPUT_NAME = "entry.png"

# Gate from the competition rules: PNG or JPEG, at most 1 MiB and
# 1024 by 1024 pixels. The shipped asset is 485x1024, 297489 bytes.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) of a PNG from its IHDR chunk."""
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("asset is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    asset = here / ASSET_NAME
    if not asset.is_file():
        print(f"missing asset: {asset}", file=sys.stderr)
        return 1

    data = asset.read_bytes()
    width, height = png_dimensions(data)
    if len(data) > MAX_BYTES:
        print(f"asset too big: {len(data)} bytes", file=sys.stderr)
        return 1
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"asset too large: {width}x{height}", file=sys.stderr)
        return 1

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / OUTPUT_NAME
    shutil.copyfile(asset, out_path)
    os.chmod(out_path, 0o644)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {out_path} ({width}x{height}, {len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
