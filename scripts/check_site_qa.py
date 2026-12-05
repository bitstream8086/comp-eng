#!/usr/bin/env python3
"""Static pre-deployment QA for the generated site.

Checks internal links, page metadata, the search index, edition canonical and
status markers, publication-safety markers and the required independence
statement. It cannot verify visual layout, contrast or keyboard behaviour; those
remain manual checks.
"""

from __future__ import annotations

import re
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

import prepare_site as ps


ROOT = ps.ROOT
SITE = ROOT / "site"
SENSITIVE = (
    "LKR",
    "Rs.",
    "NOI",
    "Maliyadeva",
    "Vendor of Sweets",
    "Prince and the Pauper",
    "tracker.csv",
    "00-bible",
)
MISLEADING = (
    "not publicly accessible",
    "internal repository",
)
PROMPT = re.compile(r"\bPrompt \d+\b")
CANONICAL_LINK = re.compile(
    r"\((https://github\.com/bitstream8086/comp-eng/blob/main/[^)]+\.md)\)"
)
DRAFT_MARKERS = (
    "Draft for review",
    "Publication review pending",
)
APPROVED_MARKER = "Publication approved"


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.text: list[str] = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "title":
            self._in_title = True
        for attribute in ("href", "src"):
            value = values.get(attribute)
            if value:
                self.links.append(value)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()
        self.text.append(data)


def site_base() -> str:
    with (ROOT / "zensical.toml").open("rb") as handle:
        config = tomllib.load(handle)
    url = config.get("project", {}).get("site_url", "")
    return urlsplit(url).path.rstrip("/") if url else ""


def resolve(page_path: Path, link: str) -> Path | None:
    target = link.split("#", 1)[0].split("?", 1)[0]
    if not target or target.startswith(("http://", "https://", "mailto:", "javascript:", "data:")):
        return None
    if target.startswith("/"):
        prefix = site_base()
        if prefix and (target == prefix or target.startswith(prefix + "/")):
            target = target[len(prefix):] or "/"
        base = SITE
    else:
        base = page_path.parent
    resolved = (base / target.lstrip("/")).resolve()
    if not resolved.is_relative_to(SITE.resolve()):
        return None
    if resolved.is_dir():
        return resolved / "index.html"
    if resolved.suffix:
        return resolved
    if (resolved / "index.html").is_file():
        return resolved / "index.html"
    return resolved.with_suffix(".html")


def output_path(destination: str) -> Path:
    path = ps.destination_path(destination)
    if path.name == "index.md":
        return SITE.joinpath(*path.parent.parts, "index.html")
    return SITE.joinpath(*path.parent.parts, path.stem, "index.html")


def check_edition(
    entry: dict, page_path: Path, page: "Page", failures: list[str]
) -> None:
    """Check publication metadata for a staged edition."""
    source = entry.get("source")
    if not isinstance(source, str) or not source.startswith("website/editions/"):
        return

    text = " ".join(page.text)
    try:
        source_text = (ROOT / source).read_text(encoding="utf-8")
    except OSError:
        failures.append(f"{source} could not be read for edition QA")
        return

    match = CANONICAL_LINK.search(source_text)
    if not match:
        failures.append(f"{source} has no canonical-source link")
        return
    canonical = match.group(1)
    if canonical not in page.links:
        failures.append(f"{page_path.relative_to(SITE)} lacks its canonical-source link")

    for marker in MISLEADING:
        if marker in text.lower():
            failures.append(
                f"{page_path.relative_to(SITE)} contains misleading marker {marker!r}"
            )
    if PROMPT.search(text):
        failures.append(f"{page_path.relative_to(SITE)} contains internal prompt jargon")

    if entry.get("decision") == "publish":
        if APPROVED_MARKER not in text:
            failures.append(
                f"{page_path.relative_to(SITE)} lacks a publication approval marker"
            )
        for marker in DRAFT_MARKERS:
            if marker in text:
                failures.append(
                    f"{page_path.relative_to(SITE)} still contains {marker!r}"
                )


def main() -> int:
    if not (SITE / "index.html").is_file():
        raise SystemExit("Build the site before running QA.")

    failures: list[str] = []
    pages = sorted(SITE.rglob("*.html"))
    parsed: dict[Path, Page] = {}

    for page_path in pages:
        page = Page()
        page.feed(page_path.read_text(encoding="utf-8"))
        parsed[page_path] = page
        if not page.title:
            failures.append(f"{page_path.relative_to(SITE)} has no title")
        for link in page.links:
            target = resolve(page_path, link)
            if target is not None and not target.is_file():
                failures.append(
                    f"{page_path.relative_to(SITE)} links to missing {link!r}"
                )

    for page_path, page in parsed.items():
        text = " ".join(page.text)
        for marker in SENSITIVE:
            if marker in text:
                failures.append(
                    f"{page_path.relative_to(SITE)} contains sensitive marker {marker!r}"
                )

    if not (SITE / "search.json").is_file():
        failures.append("search.json is missing")
    if not (SITE / "404.html").is_file():
        failures.append("404.html is missing")

    try:
        manifest = ps.load_manifest()
    except ps.PublicationError as exc:
        failures.append(f"the publication manifest could not be loaded: {exc}")
    else:
        for entry in manifest["entries"]:
            if not isinstance(entry, dict):
                failures.append("a publication manifest entry is not a mapping")
                continue
            destination = entry.get("destination")
            try:
                page_path = output_path(destination)
            except ps.PublicationError as exc:
                failures.append(f"invalid manifest destination {destination!r}: {exc}")
                continue
            if page_path not in parsed:
                if entry.get("decision") == "publish":
                    failures.append(
                        f"{page_path.relative_to(SITE)} is missing for a publish entry"
                    )
                continue
            check_edition(entry, page_path, parsed[page_path], failures)

    for name in ("index.html", "about/index.html"):
        page = SITE / name
        if not page.is_file():
            failures.append(f"{name} is missing")
            continue
        text = " ".join(parsed[page].text).lower()
        if "not an accredited" not in text and "does not confer a degree" not in text:
            failures.append(f"{name} lacks the independence statement")

    if failures:
        print("Pre-deployment QA failed:")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print(f"Pre-deployment QA passed for {len(pages)} generated page(s).")
    print("Manual checks still required: mobile layout, colour contrast and keyboard use.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
