# Pre-deployment validation record

**Date:** 2026-12-04.  
**Scope:** Phase 1 (rendering), Phase 2 (publication layer), Phase 5 (pre-deployment QA) and Phase 6 (deployment) of `website/migration-plan.md`. Production release is enabled and the first deployment is verified live.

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

**Manual checks.** Mobile layout and keyboard navigation were subsequently inspected in headless Firefox; see the audit below. Colour contrast, touch behaviour, screen-reader output and in-browser MathJax typesetting remain unverified.

## Publication review — 2026-12-04

The programme owner reviewed the edition and returned it for one sanitisation pass before any publication decision. The canonical-source link and Preview status were accepted; the manifest was not changed.

Applied revisions:

- GC-13 now names a second language at CEFR A2, a regular daily reading period and an optional additional-language trial, rather than German, a fixed nightly duration and the French trial.
- Stage 2 records a second-language A2 exit and an earlier checkpoint, rather than the named language and certificate.
- The quantum stream and resolved-decision entries describe substantial hardware and software components, rather than the approximate 60/40 target. That target remains in the canonical document.
- The preamble now states that the edition generalises and condenses programme-specific detail as well as removing operating context and internal references.

Revised edition hash:

```
sha256: 8a7594597da55573946a7f63f766be8efaab0140dbbe656560853f332e0e4e2e
```

The programme owner approved this revised edition on 2026-12-04. The manifest entry now records `decision: publish` with `publication_review.status: approved`, the approval date and the content hash.

The reviewed text had hash `8a7594597da55573946a7f63f766be8efaab0140dbbe656560853f332e0e4e2e`. The only later change was the publication status line and matching footer sentence; the recorded hash of the final text is:

```
sha256: b1362e43cd26f06265a2707e16e95b9baf8b52210e54647df3a6f655bb782913
```

At the time of that edition approval, `release_enabled` was still `false`, the overview and About pages were preview-only, and `website/publication-policy.md` was still a Phase 0 implementation draft. Those points were resolved by the decisions recorded below.

## Page publication approvals — 2026-12-04

The programme owner approved the Overview and About pages as written. The manifest now marks all three pages `publish` with an approval date and content hash:

```
website/pages/index.md   0fc7f240e9eae32d7f149bc78b94c0af07e78ac8fe31434c5cec9d76a3c7bf39
website/pages/about.md   5292920f3576f0ae795f7613813df8fae583de5c06c14c57299349f03647828e
```

With all three entries publishable, the manifest and navigation now agree for a release build. `release_enabled` nevertheless remains `false` because site-wide release and deployment are separate decisions.

The Overview page still describes the site as an early prototype. That wording was part of the approved content and was not changed; editing it would create a new revision requiring approval.

## Policy approval and deployment authorisation — 2026-12-04

The programme owner approved `website/publication-policy.md`, whose status is now **Approved 2026-12-04**, and separately authorised production deployment.

Changes made:

- `release_enabled` set to `true`;
- `.github/workflows/pages.yml` added, restricted to pushes on `main` and manual dispatch, with `contents: read`, `pages: write` and `id-token: write`;
- repository test, rendering, release preparation, build, output verification and QA steps run before upload;
- the artifact is uploaded with `upload-pages-artifact` and deployed with `deploy-pages` in the `github-pages` environment.

Local release verification before pushing:

```
publication-layer tests     9 PASS
rendering fixture           PASS
release preparation         3 pages
output verification         PASS (3 pages)
pre-deployment QA           PASS (4 pages)
```

The edition, About page, overview and 404 are present in the release output.

The push triggered the workflow and the site went live at `https://bitstream8086.github.io/comp-eng/`. Observed checks:

```
overview                     200
about                        200
academic framework           200
search.json                  200
sitemap.xml                  200
stylesheet asset             200
unknown path                 404 (custom page)
edition approval marker      present
canonical-source link        present
independence statement       present
```

The deployment is verified for those responses. Mobile layout, colour contrast, keyboard navigation and in-browser typesetting remain manually unverified. Rollback has not been exercised: the `gh` credentials available here are invalid, so re-running a previous workflow run requires the Actions interface.

## Mobile and keyboard audit — 2026-12-04

Environment: Firefox 161 headless with geckodriver 0.37.1, at 500×900 CSS pixels (the minimum headless window width, which still uses the mobile breakpoint) and 1280×900 for desktop. Screenshots were inspected for the closed, drawer-open and search-open states.

Defects found and fixed:

- the drawer, search and table-of-contents toggles were `<label>` elements with no keyboard access;
- closed drawer and TOC links remained in the tab order, so focus moved into off-canvas content;
- Escape did not close the drawer or TOC, and focus was not returned to the toggle;
- the search overlay did not cover the header, so the site title and drawer button showed through it;
- the search dialog's own close button left its full-screen host covering the page.

The fixes are in `website/pages/assets/a11y.js` and `a11y.css`, copied into the generated site by `prepare_site.py` and loaded through `extra_css` and `extra_javascript`. Toggles receive button semantics and names, hidden panels are made inert, Escape closes and restores focus, and the search dialog's `open` state drives the header and overlay.

Observed results:

```
horizontal overflow (all pages)        none (edition table scrolls inside its wrapper)
closed tab order                       nav/TOC links excluded
Navigation toggle                      Enter opens, focus enters nav, Escape closes
Table of contents                      Enter opens, focus enters TOC, Escape closes
Search                                 Enter opens, input focused in shadow root, typing returns results
Search close button                    dialog closes, header restored
Search Escape                          closes, focus returns to toggle
focus ring on toggles                  2px solid accent
heading permalink target               30×37 px
```

The same checks passed against the live deployment of `73ed3e7`: `assets/a11y.js` served, no horizontal overflow at 500 px, drawer focus entered the navigation and returned on Escape, search focused its input, accepted typing and closed via Escape or its own close button with the header restored.

Not verified: a true 390 px device viewport (Firefox clamps headless windows to 500 px), touch gestures, screen-reader announcement, and colour contrast measurement.

## Manual accessibility audit — 2026-12-04 (headless Firefox, 500 px minimum viewport)

Automated checks run against the local preview build (index, academic-framework edition, 404) using axe-core (axe-selenium-python):

- Horizontal overflow: none on any page (document scrollWidth equals viewport width).
- Edition tables scroll inside their `md-typeset__table` wrapper; no page-level scroll.
- Keyboard tab order includes the skip link, navigation/search/table-of-contents toggles (button semantics) and heading permalinks.
- a11y.css is loaded; focus rings and inert-panel handling are active.
- Colour contrast: no body text below 4.5:1 flagged by the crude sampler; brand-blue elements (`rgb(82, 108, 254)`) are false positives on a same-colour background.
- axe-core: fixed a serious `scrollable-region-focusable` violation by making runtime-generated `.md-typeset__scrollwrap` elements keyboard focusable (`tabindex="0"`) in `a11y.js` (with a `MutationObserver` for late-injected wrappers) and adding a focus-visible outline in `a11y.css`. Only a minor, theme-level `aria-allowed-role` violation remains (Material's `<label role="button">` pattern), which is not changed.

## Not covered

- Touch gestures and swipe behaviour (requires a touch device or emulator).
- Screen-reader announcement and reading order (requires NVDA/VoiceOver/JAWS).
- A true 390 px viewport (Firefox clamps headless windows to 500 px).
- In-browser MathJax typesetting on the live site: no published page currently contains mathematics; build-time rendering is verified by `scripts/check_rendering.py`.
- Rollback of a previous successful deployment: **exercised 2026-12-04** (see §Rollback verification below).
- Publication review of any further editions beyond the three approved pages.

## Rollback verification — 2026-12-04

Procedure: re-ran a previous successful `pages.yml` deployment (run `47359033995`, commit `c2d1fd5`, 3 published pages) via `gh run rerun`, then restored the current deployment (run `47359945917`, commit `c17c44e`, 4 published pages) the same way.

Observed:

- Re-run completed successfully (`completed` / `success`).
- Live site reverted to the 3-page state: `programme/curriculum-architecture/` returned `404`; `programme/academic-framework/` and the overview returned `200`.
- Restoration re-run completed successfully.
- Live site returned to the 4-page state: `programme/curriculum-architecture/` returned `200`.

Result: **PASS**. Re-running a prior successful workflow run restores the earlier published site; re-running the latest restores the current one. Rollback via the GitHub Actions interface works as documented.
