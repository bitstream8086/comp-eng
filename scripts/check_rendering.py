#!/usr/bin/env python3
"""Build the rendering fixture and verify the generated HTML.

The fixture is staged into the generated documentation directory only. It is
never added to the publication manifest and does not enter the published site.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import prepare_site


ROOT = prepare_site.ROOT
FIXTURE = ROOT / "website" / "validation" / "rendering-fixture.md"
SITE = ROOT / "site"
PAGE = SITE / "rendering-test" / "index.html"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"Rendering validation failed: {message}")


def main() -> int:
    prepare_site.prepare("preview")
    prepare_site.OUTPUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FIXTURE, prepare_site.OUTPUT / "rendering-test.md")

    subprocess.run(
        [sys.executable, "-m", "zensical", "build", "--clean"],
        cwd=ROOT,
        check=True,
    )

    html = PAGE.read_text(encoding="utf-8")
    require("mathjax" in html.lower(), "the MathJax script is not loaded")
    require("arithmatex" in html, "mathematics was not processed by arithmatex")
    require("<table" in html, "the table did not render")
    require("<code" in html, "the code block did not render")
    require("mermaid" in html, "the diagram fence was not preserved")
    require("footnote" in html.lower(), "the footnote did not render")

    print("Rendering validation passed: mathematics, tables, code, diagrams and footnotes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
