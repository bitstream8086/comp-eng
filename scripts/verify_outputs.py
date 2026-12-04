#!/usr/bin/env python3
"""Verify that every page staged for the current build produced HTML."""

from __future__ import annotations

import sys

import prepare_site as ps


ROOT = ps.ROOT
SITE = ROOT / "site"


def output_path(destination: str):
    path = ps.destination_path(destination)
    if path.name == "index.md":
        return SITE.joinpath(*path.parent.parts, "index.html")
    return SITE.joinpath(*path.parent.parts, path.stem, "index.html")


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode not in {"preview", "release"}:
        raise SystemExit("Usage: verify_outputs.py [preview|release]")

    manifest = ps.load_manifest()
    checked = 0
    missing: list[str] = []
    for entry in manifest["entries"]:
        if mode == "release" and entry.get("decision") != "publish":
            continue
        destination = entry.get("destination")
        target = output_path(destination)
        checked += 1
        if not target.is_file() or target.stat().st_size == 0:
            missing.append(str(target.relative_to(ROOT)))

    if missing:
        raise SystemExit("Missing generated pages:\n  " + "\n  ".join(missing))
    print(f"Verified {checked} generated page(s) for the {mode} build.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
