# Website migration plan

**Status:** Approved 2026-12-04 after the five required amendments. Production deployment is authorised and the first deployment is verified live at `https://bitstream8086.github.io/comp-eng/`. This plan approves the approach and its gates; page publication and release remain governed by the manifest and `website/publication-policy.md`.

**Scope:** Migrate the canonical Markdown curriculum from repository-only reading to a curated GitHub Pages documentation site, while keeping the repository as the source of truth and preserving the existing academic and publication approval gates.

**Starting point:** A Zensical prototype already exists. It has a default-deny publication manifest, a staging script, a pinned build and a preview-only CI workflow. The migration is therefore **completion and hardening**, not a greenfield build.

---

## 1. What already exists

| Component | State | Evidence | Gap |
|---|---|---|---|
| Generator | Zensical `0.1.5`, pinned | `requirements-site.txt`, `zensical.toml` | Pinned beta; rendering checked by `scripts/check_rendering.py` |
| Staging | `scripts/prepare_site.py` | Enforces allowlist, safe paths, duplicate destinations, withheld prefixes, navigation consistency and release hashes | Hash helper is manual owner action; it does not approve content |
| Manifest | `website/publication-manifest.yml` | `default_decision: deny`, `release_enabled: true`, six publish entries (overview, About, academic-framework, curriculum-architecture, course-catalogue, knowledge-architecture) | Published entries carry approval dates and hashes; `withheld` is descriptive only |
| Policy | `website/publication-policy.md` | Two approvals, excluded material, change control | Six pages recorded as published; further editions still require separate review |
| Content | Two authored pages and four editions | `website/pages/index.md`, `about.md`, `website/editions/academic-framework.md`, `curriculum-architecture.md`, `course-catalogue.md`, `knowledge-architecture.md` | All four editions completed publication review and are live |
| Build | Preview and release workflows | `.github/workflows/website-build.yml`; `.github/workflows/pages.yml` | Preview checks generated pages; release builds, hashes and deploys from `main` |
| Deployment | GitHub Pages | `.github/workflows/pages.yml`; `https://bitstream8086.github.io/comp-eng/` | Live; rollback uses a previous successful workflow run |
| Site output | Generated, ignored | `.gitignore` covers `site/` and `website/site-docs/` | Correct; do not commit output |

The pasted proposal's technology, allowlist, manifest, preparation script and preview workflow are already implemented. Its statement that the catalogue should be excluded "until Prompt 7 is approved" is now stale: the catalogue and prerequisite graph were approved on 2026-12-04. Academic approval still does not authorise publication.

---

## 2. Target architecture

```
canonical Markdown (governance/, degree/, programme/, templates/)
        |
        |  no automatic copying
        v
website/editions/            reviewed public editions, one per document
website/pages/               newly authored public pages (home, about)
        |
        |  scripts/prepare_site.py reads the manifest
        v
website/site-docs/           generated staging tree (ignored)
        |
        |  zensical build --clean
        v
site/                        generated HTML (ignored)
        |
        |  GitHub Actions artifact + deploy-pages
        v
https://bitstream8086.github.io/comp-eng/
```

Authority chain: canonical document → academic approval (already held for several) → publication review of an exact edition → manifest entry with SHA-256 → release build → deployment.

---

## 3. Decisions

| Decision | Choice |
|---|---|
| Hosting | GitHub Pages project site, free tier |
| Generator | Zensical `0.1.5`, pinned; upgrade only after a reviewed build comparison |
| Source of truth | Canonical Markdown in this repository |
| Public content | Explicit allowlist of reviewed editions, never directory copies |
| Page model | `website/editions/` for derived canonical documents; `website/pages/` for authored pages |
| Deployment | GitHub Actions, `main` only, `github-pages` environment |
| Release gating | `release_enabled: true` after publication review of the first approved pages |
| Custom domain | Deferred; use the GitHub URL |
| Repository layout | Unchanged; no academic file is moved into `website/` |

---

## 4. Publication model

### 4.1 Two approvals

1. **Academic approval** — the document is correct for its programme role. Held for the framework, architecture, generation standard, templates, streams, knowledge architecture, catalogue and prerequisite graph.
2. **Publication approval** — this exact edition is suitable for unrestricted public release. Held for all six published pages, including the course-catalogue and knowledge-architecture editions approved on 2026-12-05.

Publication approval must not be inferred from academic approval, and it applies only to the reviewed content hash.

### 4.2 Editions, not copies

`prepare_site.py` currently copies allowlisted files verbatim. Canonical documents are written for the repository, not the web: they use repository-relative references, internal audit notes and, in some cases, learner-specific context.

Therefore:

- Every canonical document published on the site is first rewritten as a **public edition** under `website/editions/`.
- An edition preserves the academic content, removes or generalises personal and operational material, resolves repository-relative references to site paths or plain text, and adds a canonical-source link.
- The manifest maps an edition to its destination. It never maps a canonical governance or degree file directly.
- The edition states that it is a public edition and links to the canonical document in the repository.

**Public-source limitation.** The repository is public. Excluding a canonical document from the website does not make the canonical file private, and every edition links back to its source. Sanitisation is therefore editorial curation for the public page, not confidentiality protection. Any genuinely private material must be removed from the public repository itself, not merely withheld from the manifest.

### 4.3 Allowlist mechanics

- `default_decision: deny`; only `entries` are staged.
- Every `publish` entry records `publication_review.status`, `approved_on` and the SHA-256 of the exact edition.
- Preview entries may omit the review block; release builds reject them.
- A release build must fail when `release_enabled` is false, a hash does not match, a source lies outside `website/pages/` or `website/editions/`, or a destination duplicates another.
- Add a check that no manifest entry's source resolves under a `withheld` path or its prefix.
- Add a check that every `publish` destination appears in the Zensical navigation, and that every navigation path has a publishable file. Preview entries may be staged without navigation. This prevents silent orphan pages and empty release navigation while keeping unpublished editions reviewable.

### 4.4 Candidate publications, in order

| Canonical document | Academic status | Publication treatment |
|---|---|---|
| `governance/00-academic-framework.md` | Approved | First edition. Generalise the learner-specific operating context and budget details. |
| `governance/01-curriculum-architecture.md` | Approved | Edition; no personal content expected. |
| `programme/02-streams.md` | Approved | Edition; check language and competition targets for personal specificity. |
| `degree/course-catalogue.md` | Approved 2026-12-04 | Edition after review; course scopes are public-safe, but confirm no internal notes remain. |
| `degree/knowledge-architecture.md` | Approved | Edition must remove the recorded starting-level baseline before any publication. |
| `governance/02-course-generation-standard.md` | Approved | Optional governance reference; decide whether the public value justifies it. |
| `templates/*` | Approved | Optional authoring-reference section; lower priority. |
| `governance/00-curriculum-bible.md` | Draft | Exclude until approved and reviewed. |
| `programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` | Draft / personal | Exclude. |
| `sources/`, `archive/`, prompts | Intake / history | Exclude. |

Publishing the catalogue or knowledge architecture does not publish the degree plan, which does not exist yet.

---

## 5. Migration phases and gates

### Phase 0 — Publication policy (complete)

**Objective:** Make the publication boundary explicit and enforceable.

Tasks:
1. Approve the existing publication policy, or record the corrections needed.
2. Record a per-document publication decision for the first edition.
3. Confirm the site's public statement of independence and non-accreditation.

**Gate:** Policy approved and the first candidate edition named. Both conditions were met on 2026-12-04: the policy was approved, and the academic-framework edition plus the overview and About pages were recorded in the manifest.

### Phase 1 — Technology validation (complete)

**Objective:** Prove the generator on the content types the curriculum will actually use.

Tasks:
1. Build the current preview locally and in CI.
2. Add a throwaway test page exercising inline and display mathematics, tables, fenced code, Mermaid diagrams, footnotes, long navigation labels and deep headings.
3. Configure mathematics rendering explicitly: add `pymdownx.arithmatex` to `markdown_extensions` and load a MathJax or KaTeX integration through `extra_javascript`. Zensical does not render mathematics from its defaults alone. Verify both the configuration and the actual rendered output.
4. Test search, mobile layout, dark mode and 404 behaviour.
5. Record the Zensical version and the test result.

**Gate:** The explicit configuration is present and the rendering matrix — including rendered mathematics, not just source — passes; beta risk accepted in writing.

### Phase 2 — Publication layer hardening (complete; preview/navigation rule revised 2026-12-05)

**Objective:** Make accidental publication and stale output impossible.

Tasks:
1. Enforce `withheld` prefixes in `prepare_site.py`.
2. Add publish-manifest-to-navigation consistency checks; preview entries may be staged without navigation.
3. Add `scripts/publication_hash.py` that prints the SHA-256 of an edition. Recording the approval date and hash remains a manual owner action; the script must not mark anything approved.
4. Extend the preview workflow to assert every staged destination produced an output file, instead of three hard-coded paths.
5. Add negative tests: withdrawn entry, path traversal, symlink, duplicate destination, unapproved release entry, hash mismatch, withheld source.
6. Confirm `zensical build --clean` removes stale output.

**Gate:** Negative tests pass and the release build fails closed for every case.

### Phase 3 — First public edition (complete)

**Objective:** Publish one complete, reviewed canonical document.

Tasks:
1. Complete and review the existing `website/editions/academic-framework.md`; do not author a replacement from scratch.
2. Confirm that learner-specific operating context, budget figures and personal study references have been removed or generalised.
3. Replace repository-relative references with public equivalents or plain text.
4. Add a header identifying it as a public edition, its academic approval date, its publication review date and a canonical-source link.
5. Review against the policy exclusion list.
6. Record `publication_review` with date and hash.

**Gate:** Programme owner approves the exact edition for publication.

### Phase 4 — Site construction (complete)

**Objective:** Make the site navigable as a curriculum, not a file tree.

Proposed navigation:

```
Home
Programme
  Academic framework
  Graduate capabilities
  Four streams
Curriculum
  Knowledge architecture
  Course catalogue
  Prerequisite graph
Standards and reference
  Curriculum architecture
  Course generation standard
  Templates            (optional)
About
  Scope and limitations
  Publication and revision
  Repository source
```

Tasks:
1. Update `zensical.toml` navigation and `site_description`.
2. Add section index pages where a section has more than one page.
3. Add a 404 page.
4. Add previous/next and "canonical source" links where the theme supports them.
5. Update `website/pages/index.md` from "prototype" to the real publication state once live.

**Gate:** Navigation reviewed on desktop and mobile; no orphan pages.

### Phase 5 — Quality assurance (complete)

**Objective:** Verify the site rather than assume it.

Checks:
- Every internal link resolves; no link points at an unpublished canonical path.
- Mathematics, code blocks, tables, diagrams and footnotes render.
- Search returns results for known terms.
- Mobile layout, keyboard navigation and colour contrast are acceptable.
- No draft, superseded or personal material appears in `site/`.
- Every page carries its canonical-source link and status.
- The independence and non-accreditation statement is present on the home and about pages.
- Build output is reproducible from a clean staging directory.

**Gate:** A recorded QA result with no critical defects.

### Phase 6 — Deployment (complete)

**Objective:** Publish safely and reversibly.

Tasks:
1. Add `.github/workflows/pages.yml`:
   - triggers: push to `main`, `workflow_dispatch`;
   - permissions: `contents: read`, `pages: write`, `id-token: write`;
   - build job: checkout, pinned Python, install, `prepare_site.py --mode release`, `zensical build --clean`, upload artifact (`actions/upload-pages-artifact@v4`);
   - deploy job: `needs: build`, `environment: github-pages`, `actions/deploy-pages@v4`, output URL;
   - include `actions/configure-pages@v5` in the build job, as in GitHub's documented deployment pattern.
   - no deployment from pull requests.
2. Set the repository's Pages source to **GitHub Actions**.
3. Restrict the `github-pages` environment to the `main` branch.
4. Enable `release_enabled` only after Phases 1, 2, 3 and 5 have passed for the pages being released, and the release build passes locally.
5. Verify the live URL, search, navigation, canonical links and 404.
6. Verify rollback by re-running the previous successful deployment workflow.

**Gate:** Live site passes the acceptance criteria and rollback is demonstrated.

### Phase 7 — Maintenance (ongoing)

- Re-hash and re-approve an edition whenever its content changes.
- Review the manifest when a canonical document is approved, revised or withdrawn.
- Keep the preview workflow on pull requests; deployment stays on `main`.
- Re-evaluate Zensical at the end of its beta period; do not adopt a new major without a build comparison.

---

## 6. First milestone (thin vertical slice)

Do not build the whole site first. The first milestone proves the entire chain with one document, and it may not skip a gate:

1. Approve the publication policy and record the first-edition publication decision.
2. Pass the Phase 1 rendering tests, including explicitly configured and visibly rendered mathematics.
3. Complete and review the existing academic-framework edition.
4. Pass the Phase 2 publication-layer negative tests: withheld paths, navigation consistency, duplicate destinations, path traversal, symlinks and hash mismatch.
5. Complete pre-deployment QA for the pages that will be published: internal links, no personal or draft material, canonical-source links, mobile layout and the independence statement.
6. Submit the exact edition for publication review and obtain programme-owner approval; record the hash.
7. Only after all of the above, enable `release_enabled` and introduce the Pages deployment workflow.
8. Deploy and verify the URL, navigation, source link and 404.
9. Re-run the previous deployment to prove rollback.
10. Only then begin the second edition.

This satisfies the recommendation to prototype with one approved document, while using the publication layer that already exists.

---

## 7. Work items by file

| File | Change |
|---|---|
| `website/editions/*.md` | New reviewed public editions (one per published document) |
| `website/publication-manifest.yml` | Add publish entries, review blocks and hashes; keep `release_enabled: false` until Phase 6 |
| `scripts/prepare_site.py` | Enforce withheld prefixes and nav consistency; keep release verification |
| `scripts/publication_hash.py` | New: print SHA-256 for an edition; never record approval |
| `.github/workflows/website-build.yml` | Assert all staged destinations; run negative tests |
| `.github/workflows/pages.yml` | New: release build and Pages deployment from `main` |
| `zensical.toml` | Navigation, description, math script, 404 |
| `website/README.md` | Update local preview, release and deployment instructions |
| `website/pages/index.md`, `about.md` | Reflect the published state when live |

No canonical academic file is moved, renamed or rewritten for the website.

---

## 8. Acceptance criteria

The migration is complete only when all of the following hold:

1. The site opens at `https://bitstream8086.github.io/comp-eng/` and is readable on desktop and mobile.
2. Mathematics, code, tables and diagrams render correctly.
3. Navigation is hierarchical and search is usable.
4. Every published page identifies its status and links to its canonical repository document.
5. Draft, superseded and withheld material cannot enter `site/`, and a negative test proves it.
6. A failed build or failed hash check does not replace the last successful deployment.
7. Only `main` can deploy, using the minimum GitHub Actions permissions.
8. The site states that the programme is independent, unaccredited and not affiliated with MIT or any university.
9. No paid service, subscription, database or custom backend is introduced.
10. The repository remains the source of truth; the site is replaceable from it.

---

## 9. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Zensical is beta | Pin `0.1.5`; test rendering before each upgrade; keep the last working artifact |
| Approved document mistaken for publication approval | Two-approval policy; editions; explicit review block and hash |
| Personal starting-level data leaks | Sanitised knowledge-architecture edition; exclusion review; negative test on withheld paths; remove genuinely private material from the public repository itself |
| Repository-relative links break on the site | Editions resolve links; QA link check |
| Stale pages survive a removal | `--clean` builds; manifest is the only source; deploy fresh artifact |
| Hash drift on every edit | Publication review is re-run deliberately; hash helper prints, never approves |
| Deployment from an unintended branch | `main`-only trigger and environment branch restriction |
| Site drifts from canonical documents | Canonical-source link, edition date and a manifest review in the maintenance cycle |

---

## 10. Manual actions outside the repository

These cannot be done by a commit and need the programme owner:

1. Repository **Settings → Pages → Source: GitHub Actions**.
2. Confirm the `github-pages` environment exists and restrict deployment branches to `main`.
3. Optionally require a reviewer for the `github-pages` environment.
4. Confirm that the repository's public visibility is acceptable for every file that remains in it. Website exclusion does not make a repository file private.

---

## 11. Non-goals

- No custom domain.
- No CMS, database, accounts, comments or analytics.
- No restructuring of `governance/`, `degree/`, `programme/`, `sources/` or `templates/`.
- No automatic publication of academically approved documents.
- No publication of the personal Study Bible, Month 1 plan, tracker, prompts, intake records or archive.
- No invented course pages before course specifications exist.

---

## 12. Open decisions for the programme owner

1. Approve this plan and its phase gates.
2. Confirm Zensical `0.1.5` as the pinned beta, with the Phase 1 rendering test as the acceptance condition.
3. Approve the first edition: the academic framework is recommended.
4. Decide whether the knowledge architecture is published with a sanitised baseline or withheld entirely.
5. Decide whether the generation standard and templates become a public "standards" section.
6. Decide whether the site carries a licence or attribution statement.

---

**Approval gate:** Satisfied. Production release is enabled and the first deployment is verified live; remaining work is maintenance and further editions.
