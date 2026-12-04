# Pre-deployment validation record

**Date:** 2026-12-04.  
**Scope:** Phase 1 (rendering) and Phase 2 (publication layer) of `website/migration-plan.md`. This record does not approve any page for publication, does not enable production release, and does not authorise deployment.

## Environment

| Item | Value |
|---|---|
| Generator | Zensical `0.1.5` (pinned in `requirements-site.txt`) |
| Python | 3.14.10 |
| Manifest parser | PyYAML `6.0.4` |
| Preview pages staged | 3 |

## Phase 1 — rendering validation

**Configuration.** `zensical.toml` now declares `markdown_extensions` explicitly. Specifying the key replaces Zensical's defaults, so the pinned default set is reproduced, including:

- `pymdownx.arithmatex` with `generic = true`;
- `pymdownx.superfences` with the Mermaid custom fence;
- footnotes, tables, admonitions, task lists, tabbed blocks and highlighted code.

The `pymdownx.emoji` extension is deliberately omitted because the curriculum does not use it.

Mathematics also requires a renderer. `extra_javascript` loads MathJax 3 (`tex-mml-chtml`) from jsDelivr. This is a free, public CDN; the page requires network access to typeset mathematics.

**Fixture.** `website/validation/rendering-fixture.md` exercises inline and display mathematics, a table containing mathematics, a fenced code block, a Mermaid diagram and a footnote. It is staged into the generated documentation directory by the check script and is not part of the publication manifest.

**Command and result.**

```
python scripts/check_rendering.py
```

Result: build completed with “No issues found”; the generated page contained the MathJax script, arithmatex markup, a rendered table, code markup, a Mermaid fence and a footnote. **PASS.**

## Phase 2 — publication-layer validation

**Command and result.**

```
python scripts/test_prepare_site.py -v
```

Nine positive and negative tests passed:

| Case | Expected result |
|---|---|
| Preview stages every allowlisted page | Pages written |
| Duplicate destination | Rejected |
| Withheld path prefix | Rejected |
| Path traversal in source | Rejected |
| Symlinked source | Rejected |
| Navigation/manifest disagreement | Rejected |
| Release disabled | Rejected |
| Release with wrong hash | Rejected |
| Release with matching hash | Pages written |

**Additional checks.**

- `scripts/publication_hash.py` prints the SHA-256 of a source and records no approval.
- `scripts/verify_outputs.py preview` confirmed all three manifest destinations produced non-empty HTML.
- `prepare_site.py --mode release` still fails closed while `release_enabled` is false.

## Phase 5 — pre-deployment QA

**Command and result.**

```
python scripts/check_site_qa.py
```

Result: **PASS** for the four generated pages (overview, About, edition and 404).

Static checks performed:

- every internal `href` and `src` resolves, including the project base path used by the 404 page;
- every page has a non-empty title;
- `search.json` and `404.html` exist;
- no page contains the recorded sensitive markers (budget, learner-specific institutions, personal reading or tracker references);
- the academic-framework edition carries its canonical-source link;
- the overview and About pages carry the independence and non-accreditation statement.

**Manual checks not performed.** Mobile layout, colour contrast, keyboard navigation and in-browser MathJax typesetting were not inspected: no browser is available in this environment. They remain required before release and are not covered by the PASS above.

## Not covered

- Publication review of `website/editions/academic-framework.md` (programme-owner decision).
- The manual visual and accessibility checks listed above.
- The Pages deployment workflow and rollback; they remain unauthorised.
