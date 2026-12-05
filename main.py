#!/usr/bin/env python3
"""Entry point for the news-image-20261204 bounty.

Copies the pre-rendered poster entry.png to the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and verifies the copy by size
and SHA-256. Standard library only; no network, no randomness.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_copy(dest, expected_size, expected_hash):
    """Check the copied file against the source's size and SHA-256."""
    actual_size = os.path.getsize(dest)
    if actual_size != expected_size:
        raise SystemExit(
            "size mismatch: copied %d bytes, expected %d"
            % (actual_size, expected_size)
        )
    actual_hash = sha256_of(dest)
    if actual_hash != expected_hash:
        raise SystemExit(
            "sha256 mismatch: copied %s, expected %s" % (actual_hash, expected_hash)
        )
    return actual_size, actual_hash


def copy_entry(output_dir):
    """Copy entry.png into output_dir and verify the copy."""
    if not os.path.isfile(SOURCE):
        raise SystemExit("missing source image: %s" % SOURCE)
    os.makedirs(output_dir, exist_ok=True)
    dest = os.path.join(output_dir, "entry.png")
    expected_size = os.path.getsize(SOURCE)
    expected_hash = sha256_of(SOURCE)
    shutil.copyfile(SOURCE, dest)
    actual_size, actual_hash = verify_copy(dest, expected_size, expected_hash)
    print("wrote %s (%d bytes, sha256 %s)" % (dest, actual_size, actual_hash))
    return dest


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    copy_entry(output_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
