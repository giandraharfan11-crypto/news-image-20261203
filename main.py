#!/usr/bin/env python3
"""The Meridian Gazette - 3 December 2026 (make.fun news-image-20261203).

Writes the newspaper front page bundled in this repository to
/output/entry.png. Standard library only; no network; deterministic:
every run writes the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
