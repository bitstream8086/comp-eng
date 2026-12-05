#!/usr/bin/env python3
"""Negative and positive tests for the website publication layer."""

from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

import prepare_site as ps


NAV = """\
[project]
site_name = "Test"
nav = [
  { "Home" = "index.md" },
  { "Edition" = "edition.md" },
]
"""


class PublicationLayerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "website" / "pages").mkdir(parents=True)
        (self.root / "website" / "editions").mkdir(parents=True)
        (self.root / "website" / "pages" / "index.md").write_text("# Home\n")
        (self.root / "website" / "editions" / "edition.md").write_text("# Edition\n")
        (self.root / "zensical.toml").write_text(NAV)
        self.manifest_path = self.root / "website" / "publication-manifest.yml"
        self.output = self.root / "website" / "site-docs"
        self.patches = [
            mock.patch.object(ps, "ROOT", self.root),
            mock.patch.object(ps, "MANIFEST", self.manifest_path),
            mock.patch.object(ps, "ZENSICAL_CONFIG", self.root / "zensical.toml"),
            mock.patch.object(ps, "OUTPUT", self.output),
        ]
        for patch in self.patches:
            patch.start()

    def tearDown(self) -> None:
        for patch in reversed(self.patches):
            patch.stop()
        self.temp.cleanup()

    def write_manifest(self, data: dict) -> None:
        self.manifest_path.write_text(yaml.safe_dump(data, sort_keys=False))

    def base_manifest(self, **overrides) -> dict:
        manifest = {
            "schema_version": 1,
            "default_decision": "deny",
            "release_enabled": False,
            "entries": [
                {"source": "website/pages/index.md", "destination": "index.md", "decision": "publish"},
                {
                    "source": "website/editions/edition.md",
                    "destination": "edition.md",
                    "decision": "publish",
                },
            ],
            "withheld": [],
        }
        manifest.update(overrides)
        return manifest

    def publish_entry(self, source: str, destination: str, sha256: str | None = None) -> dict:
        content = (self.root / source).read_text(encoding="utf-8")
        return {
            "source": source,
            "destination": destination,
            "decision": "publish",
            "publication_review": {
                "status": "approved",
                "approved_on": "2026-12-04",
                "sha256": sha256 or hashlib.sha256(content.encode()).hexdigest(),
            },
        }

    def test_preview_stages_every_allowlisted_page(self) -> None:
        self.write_manifest(self.base_manifest())
        ps.prepare("preview")
        self.assertTrue((self.output / "index.md").is_file())
        self.assertTrue((self.output / "edition.md").is_file())

    def test_duplicate_destination_is_rejected(self) -> None:
        manifest = self.base_manifest()
        manifest["entries"].append(
            {"source": "website/pages/index.md", "destination": "index.md", "decision": "preview"}
        )
        self.write_manifest(manifest)
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_withheld_prefix_is_rejected(self) -> None:
        manifest = self.base_manifest(withheld=[{"path": "website/pages"}])
        self.write_manifest(manifest)
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_path_traversal_is_rejected(self) -> None:
        manifest = self.base_manifest()
        manifest["entries"][0]["source"] = "website/pages/../editions/edition.md"
        self.write_manifest(manifest)
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_symlinked_source_is_rejected(self) -> None:
        link = self.root / "website" / "pages" / "linked.md"
        link.symlink_to(self.root / "website" / "editions" / "edition.md")
        manifest = self.base_manifest()
        manifest["entries"][0] = {
            "source": "website/pages/linked.md",
            "destination": "index.md",
            "decision": "preview",
        }
        self.write_manifest(manifest)
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_preview_entry_may_be_staged_without_navigation(self) -> None:
        manifest = self.base_manifest()
        manifest["entries"].append(
            {"source": "website/pages/index.md", "destination": "preview.md", "decision": "preview"}
        )
        self.write_manifest(manifest)
        ps.prepare("preview")
        self.assertTrue((self.output / "preview.md").is_file())

    def test_publish_entry_must_appear_in_navigation(self) -> None:
        manifest = self.base_manifest()
        manifest["entries"].append(
            self.publish_entry("website/editions/edition.md", "extra.md")
        )
        self.write_manifest(manifest)
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_navigation_entry_without_publishable_page_is_rejected(self) -> None:
        (self.root / "zensical.toml").write_text(
            '[project]\nsite_name = "Test"\nnav = [\n'
            '  { "Home" = "index.md" },\n'
            '  { "Edition" = "edition.md" },\n'
            '  { "Missing" = "missing.md" },\n'
            ']\n'
        )
        self.write_manifest(self.base_manifest())
        with self.assertRaises(ps.PublicationError):
            ps.prepare("preview")

    def test_release_is_disabled_by_default(self) -> None:
        self.write_manifest(self.base_manifest())
        with self.assertRaises(ps.PublicationError):
            ps.prepare("release")

    def release_manifest(self, sha256: str | None = None) -> dict:
        manifest = self.base_manifest(release_enabled=True)
        manifest["entries"] = [
            self.publish_entry("website/editions/edition.md", "edition.md", sha256)
        ]
        (self.root / "zensical.toml").write_text(
            '[project]\nsite_name = "Test"\nnav = [{ "Edition" = "edition.md" }]\n'
        )
        return manifest

    def test_release_rejects_wrong_hash(self) -> None:
        self.write_manifest(self.release_manifest(sha256="0" * 64))
        with self.assertRaises(ps.PublicationError):
            ps.prepare("release")

    def test_release_accepts_matching_hash(self) -> None:
        self.write_manifest(self.release_manifest())
        ps.prepare("release")
        self.assertTrue((self.output / "edition.md").is_file())

    def test_release_skips_preview_entries_without_navigation(self) -> None:
        manifest = self.base_manifest(release_enabled=True)
        manifest["entries"] = [
            self.publish_entry("website/pages/index.md", "index.md"),
            {
                "source": "website/editions/edition.md",
                "destination": "edition.md",
                "decision": "preview",
            },
        ]
        (self.root / "zensical.toml").write_text(
            '[project]\nsite_name = "Test"\nnav = [{ "Home" = "index.md" }]\n'
        )
        self.write_manifest(manifest)
        ps.prepare("release")
        self.assertTrue((self.output / "index.md").is_file())
        self.assertFalse((self.output / "edition.md").exists())


if __name__ == "__main__":
    unittest.main()
