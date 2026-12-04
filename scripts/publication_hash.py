#!/usr/bin/env python3
"""Print the SHA-256 of a publication source file.

This script only reports the hash. Recording publication approval remains a
manual programme-owner action; running it does not approve anything.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Publication source, for example website/editions/page.md")
    args = parser.parse_args()

    path = (ROOT / args.source).resolve()
    if not path.is_relative_to(ROOT):
        parser.error("The source must resolve inside the repository.")
    if not path.is_file():
        parser.error(f"Not a file: {args.source}")
    content = path.read_bytes()
    print(f"source: {path.relative_to(ROOT)}")
    print(f"sha256: {hashlib.sha256(content).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
