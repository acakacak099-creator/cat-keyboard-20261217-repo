#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — one-frame picture entry.

Writes the shipped entry.jpg to /output/entry.png (JPEG bytes are accepted
by the gate: a whole PNG or JPEG, at most 1 MiB, at most 1024x1024).
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Clear only entries inside the output dir, never the dir itself:
    # the grader mounts /output root-owned and empty.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
