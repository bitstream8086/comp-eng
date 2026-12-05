#!/usr/bin/env python3
"""Stage only explicitly allowlisted Markdown pages for a website build."""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import tomllib
from pathlib import Path, PurePosixPath
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "website" / "publication-manifest.yml"
ZENSICAL_CONFIG = ROOT / "zensical.toml"
OUTPUT = ROOT / "website" / "site-docs"
ASSETS = ROOT / "website" / "pages" / "assets"
ALLOWED_SOURCE_ROOTS = {
    ("website", "pages"),
    ("website", "editions"),
}


class PublicationError(ValueError):
    """Raised when the publication manifest fails a safety check."""


def relative_parts(value: Any, field: str) -> tuple[str, ...]:
    if not isinstance(value, str) or not value.strip():
        raise PublicationError(f"{field} must be a non-empty relative path.")
    if "\\" in value:
        raise PublicationError(f"{field} must use forward slashes.")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise PublicationError(f"{field} contains an unsafe path: {value!r}.")
    if any(part.startswith(".") for part in path.parts):
        raise PublicationError(f"{field} may not contain hidden path components.")
    return path.parts


def reject_symlink_components(path: Path, relative: tuple[str, ...]) -> None:
    current = path
    for component in relative:
        current = current / component
        if current.is_symlink():
            raise PublicationError(f"Symbolic links are not allowed in publication paths: {current}.")


def source_file(source: Any) -> tuple[Path, str]:
    parts = relative_parts(source, "source")
    if parts[:2] not in ALLOWED_SOURCE_ROOTS or len(parts) < 3:
        raise PublicationError(
            "Sources must be individual files under website/pages/ or website/editions/."
        )
    if PurePosixPath(*parts).suffix.lower() != ".md":
        raise PublicationError("Only Markdown source files are currently permitted.")

    reject_symlink_components(ROOT, parts)
    candidate = ROOT.joinpath(*parts)
    resolved = candidate.resolve(strict=True)
    if not resolved.is_relative_to(ROOT):
        raise PublicationError("A source file resolves outside the repository.")
    if not resolved.is_file():
        raise PublicationError(f"Publication source is not a regular file: {source!r}.")
    try:
        content = resolved.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise PublicationError(f"Publication source is not valid UTF-8: {source!r}.") from exc
    return resolved, content


def destination_path(destination: Any) -> PurePosixPath:
    parts = relative_parts(destination, "destination")
    path = PurePosixPath(*parts)
    if path.suffix.lower() != ".md":
        raise PublicationError("Only Markdown destination files are currently permitted.")
    return path


def withheld_prefixes(manifest: dict[str, Any]) -> list[tuple[str, ...]]:
    """Return the withheld path prefixes declared by the manifest."""
    withheld = manifest.get("withheld", [])
    if not isinstance(withheld, list):
        raise PublicationError("The withheld field must be a list.")
    prefixes: list[tuple[str, ...]] = []
    for index, item in enumerate(withheld):
        if not isinstance(item, dict):
            raise PublicationError(f"Withheld entry {index} must be a mapping.")
        prefixes.append(relative_parts(item.get("path"), "withheld.path"))
    return prefixes


def reject_withheld(
    source_parts: tuple[str, ...],
    prefixes: list[tuple[str, ...]],
    source: str,
) -> None:
    """Fail when a source path falls under a withheld prefix."""
    for prefix in prefixes:
        if source_parts[: len(prefix)] == prefix:
            raise PublicationError(
                f"Publication source is under a withheld path: {source!r}."
            )


def flatten_navigation(nav: Any) -> list[str]:
    """Collect page paths from Zensical's nested navigation structure."""
    if isinstance(nav, str):
        return [nav]
    if isinstance(nav, list):
        paths: list[str] = []
        for item in nav:
            paths.extend(flatten_navigation(item))
        return paths
    if isinstance(nav, dict):
        paths = []
        for value in nav.values():
            paths.extend(flatten_navigation(value))
        return paths
    return []


def navigation_paths(config_path: Path | None = None) -> set[str]:
    """Read the site navigation from the Zensical configuration."""
    path = config_path or ZENSICAL_CONFIG
    try:
        with path.open("rb") as handle:
            config = tomllib.load(handle)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise PublicationError(f"Could not read site navigation: {exc}") from exc
    project = config.get("project")
    if not isinstance(project, dict):
        raise PublicationError("zensical.toml must contain a [project] table.")
    nav = project.get("nav")
    if not isinstance(nav, list) or not nav:
        raise PublicationError("zensical.toml must define a non-empty project.nav.")
    return {
        item
        for item in flatten_navigation(nav)
        if not item.startswith(("http://", "https://"))
    }


def check_navigation(destinations: set[str], config_path: Path | None = None) -> None:
    """Require navigation and the publishable destinations to agree exactly.

    Preview entries are staged for inspection but need not appear in navigation;
    navigation must never contain a page that a release build cannot stage.
    """
    nav = navigation_paths(config_path)
    missing_pages = sorted(nav - destinations)
    missing_nav = sorted(destinations - nav)
    if missing_pages:
        raise PublicationError(
            "Navigation entries have no publishable page: " + ", ".join(missing_pages)
        )
    if missing_nav:
        raise PublicationError(
            "Publishable pages are absent from navigation: " + ", ".join(missing_nav)
        )


def load_manifest() -> dict[str, Any]:
    try:
        data = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise PublicationError(f"Could not read publication manifest: {exc}") from exc

    if not isinstance(data, dict):
        raise PublicationError("The publication manifest must contain a YAML mapping.")
    if data.get("schema_version") != 1:
        raise PublicationError("Unsupported publication manifest schema_version.")
    if data.get("default_decision") != "deny":
        raise PublicationError("The publication manifest must use default_decision: deny.")
    if not isinstance(data.get("release_enabled"), bool):
        raise PublicationError("release_enabled must be a boolean.")
    if not isinstance(data.get("entries"), list):
        raise PublicationError("The publication manifest entries field must be a list.")
    return data


def verify_release_approval(entry: dict[str, Any], content: str, source: str) -> None:
    review = entry.get("publication_review")
    if not isinstance(review, dict) or review.get("status") != "approved":
        raise PublicationError(f"Production publication approval is missing for {source!r}.")
    if not isinstance(review.get("approved_on"), str) or not review["approved_on"].strip():
        raise PublicationError(f"Publication approval date is missing for {source!r}.")
    expected = review.get("sha256")
    actual = hashlib.sha256(content.encode("utf-8")).hexdigest()
    if not isinstance(expected, str) or expected.lower() != actual:
        raise PublicationError(
            f"The approved SHA-256 hash does not match the current content of {source!r}."
        )


def copy_assets() -> None:
    """Copy reviewed site assets into the generated documentation directory."""
    if not ASSETS.exists():
        return
    if ASSETS.is_symlink():
        raise PublicationError(f"Assets directory may not be a symlink: {ASSETS}")
    for source in sorted(ASSETS.rglob("*")):
        if source.is_symlink():
            raise PublicationError(f"Asset may not be a symlink: {source}")
        if not source.is_file():
            continue
        relative = source.relative_to(ASSETS)
        target = OUTPUT / "assets" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())


def prepare(mode: str) -> int:
    manifest = load_manifest()
    if mode == "release" and manifest["release_enabled"] is not True:
        raise PublicationError(
            "Production release is disabled. Review the site and explicitly enable it first."
        )

    entries = manifest["entries"]
    if not entries:
        raise PublicationError("The publication manifest has no allowlisted entries.")

    prefixes = withheld_prefixes(manifest)
    staged: list[tuple[Path, PurePosixPath, str]] = []
    publish_destinations: set[str] = set()
    seen_destinations: set[str] = set()

    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise PublicationError(f"Manifest entry {index} must be a mapping.")

        decision = entry.get("decision")
        if decision not in {"preview", "publish"}:
            raise PublicationError(
                f"Manifest entry {index} has invalid decision {decision!r}; use preview or publish."
            )

        source = entry.get("source")
        destination = destination_path(entry.get("destination"))
        destination_key = destination.as_posix().casefold()
        if destination_key in seen_destinations:
            raise PublicationError(f"Duplicate destination path: {destination.as_posix()}.")
        seen_destinations.add(destination_key)
        if decision == "publish":
            publish_destinations.add(destination.as_posix())

        reject_withheld(relative_parts(source, "source"), prefixes, str(source))
        source_path, content = source_file(source)

        if mode == "release":
            if decision != "publish":
                continue
            verify_release_approval(entry, content, str(source))
        else:
            # Preview builds may include prototype pages and already-approved pages.
            pass

        staged.append((source_path, destination, content))

    if not staged:
        raise PublicationError(f"No pages were eligible for the {mode} build.")

    check_navigation(publish_destinations)

    if OUTPUT.is_symlink():
        raise PublicationError(f"Generated documentation directory may not be a symlink: {OUTPUT}.")

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True, exist_ok=True)

    for _, destination, content in staged:
        target = OUTPUT.joinpath(*destination.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    copy_assets()

    print(f"Prepared {len(staged)} allowlisted page(s) for {mode} build.")
    print(f"Generated documentation source: {OUTPUT.relative_to(ROOT)}")
    return len(staged)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=("preview", "release"),
        required=True,
        help="Preview is non-deploying; release requires an explicit approval gate.",
    )
    args = parser.parse_args()

    try:
        prepare(args.mode)
    except (PublicationError, OSError) as exc:
        print(f"Publication preparation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
