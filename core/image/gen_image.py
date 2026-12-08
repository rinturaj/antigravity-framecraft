#!/usr/bin/env python3
"""Validate generated or user-supplied images (size and aspect ratio) for ✦ styles.

In Antigravity, image generation for ✦ styles is performed via the built-in
`image-generator` subagent (`invoke_subagent` with `TypeName: "image-generator"`),
or supplied directly by the user.

Usage:
  gen_image.py --validate <image> [--aspect 16:9]
"""
import argparse
import struct
import sys

MIN_BYTES = 8 * 1024
ASPECT_TOL = 0.05


def parse_aspect(s):
    try:
        w, h = s.split(":")
        v = float(w) / float(h)
        if v > 0:
            return v
    except (ValueError, ZeroDivisionError):
        pass
    print(f"--aspect is width:height, e.g. 16:9, 2.35:1, 1:1; got {s}", file=sys.stderr)
    sys.exit(4)


def image_size(path):
    """Return (width, height) from PNG/JPEG/WebP header, or None."""
    with open(path, "rb") as f:
        head = f.read(64)
        if head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 24:
            return struct.unpack(">II", head[16:24])
        if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            if head[12:16] == b"VP8 " and len(head) >= 30:
                w, h = struct.unpack("<HH", head[26:30])
                return w & 0x3FFF, h & 0x3FFF
            if head[12:16] == b"VP8L" and len(head) >= 25:
                b0, b1, b2, b3 = head[21:25]
                w = 1 + (b0 | ((b1 & 0x3F) << 8))
                h = 1 + ((b1 >> 6) | (b2 << 2) | ((b3 & 0x0F) << 10))
                return w, h
            if head[12:16] == b"VP8X" and len(head) >= 30:
                w = 1 + int.from_bytes(head[24:27], "little")
                h = 1 + int.from_bytes(head[27:30], "little")
                return w, h
        if head[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    break
                while marker[1] == 0xFF:
                    b = f.read(1)
                    if not b:
                        return None
                    marker = bytes([0xFF, b[0]])
                if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3):
                    seg = f.read(7)
                    if len(seg) < 7:
                        return None
                    h, w = struct.unpack(">HH", seg[3:7])
                    return w, h
                if marker[1] in (0xD8, 0xD9, 0x00):
                    continue
                ln = f.read(2)
                if len(ln) < 2:
                    break
                f.seek(struct.unpack(">H", ln)[0] - 2, 1)
    return None


def main():
    p = argparse.ArgumentParser(description="Validate image file size and aspect ratio.")
    p.add_argument("--validate", required=True, help="Path to image file")
    p.add_argument("--aspect", help="Expected width:height ratio (e.g. 16:9)")
    args = p.parse_args()

    import os
    if not os.path.isfile(args.validate):
        print(f"✗ file not found: {args.validate}", file=sys.stderr)
        sys.exit(4)
    size = os.path.getsize(args.validate)
    if size < MIN_BYTES:
        print(f"✗ image too small ({size} bytes < {MIN_BYTES}): {args.validate}", file=sys.stderr)
        sys.exit(2)
    dims = image_size(args.validate)
    if dims is None:
        print(f"✗ unreadable image dimensions: {args.validate}", file=sys.stderr)
        sys.exit(2)
    w, h = dims
    if args.aspect:
        target = parse_aspect(args.aspect)
        actual = w / h
        if abs(actual - target) / target > ASPECT_TOL:
            print(f"✗ aspect mismatch: got {w}x{h} ({actual:.3f}), expected {args.aspect} ({target:.3f})", file=sys.stderr)
            sys.exit(3)
    print(f"✓ {args.validate} ({w}x{h}, {size} bytes)")


if __name__ == "__main__":
    main()
