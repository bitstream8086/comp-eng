# Publication review — 2026-12-05

These are corrected drafts of the two already-published pages that still carry stale publication and operating wording.

They are review copies only. They are not in `website/publication-manifest.yml`, are not built by `scripts/prepare_site.py`, and are not published. The live sources and their approved hashes are unchanged.

## Proposed replacements

| Review draft | Proposed published source | Current approved hash |
|---|---|---|
| `overview.md` | `website/pages/index.md` | `0fc7f240e9eae32d7f149bc78b94c0af07e78ac8fe31434c5cec9d76a3c7bf39` |
| `academic-framework.md` | `website/editions/academic-framework.md` | `b1362e43cd26f06265a2707e16e95b9baf8b52210e54647df3a6f655bb782913` |

## Corrected draft hashes

```text
8bf30a584ae829d70cb0787576225c414c80f41f350346b3bb019301600e4c45  website/reviews/2026-12-05/overview.md
3e830504cc13ad0a6582a36a77adc60bad23065de3e78428f50359aec29eda48  website/reviews/2026-12-05/academic-framework.md
```

## What changed

### Overview

- The “early prototype” status is replaced with an accurate six-page publication description.
- The stale promise that detailed curriculum documents will be added later is removed.
- The revised page records the existing publication status of the six pages and separates the canonical repository record from the website edition.
- No academic framework, course or programme claim is added.

### Academic framework

- The stale statement that production deployment has not been authorised is replaced with a draft-publication status.
- The external language examination labels and CEFR A2 references are generalised to the programme’s approved exit level.
- The optional additional-language trial and daily reading habit are removed from the LANG stream.
- The fixed daily reading period, protected external obligations and ordered daily study queue are removed from the standing constraints.
- The competition pathway is moved from individual eligibility and annual-cycle pacing to a recurring programme objective.
- Age and grade conditions are removed from the eligibility-verification rule.
- Learner-specific readiness gates are described as programme entry requirements.
- The earlier external proficiency checkpoint is removed; Stage 2 now records the programme-level second-language exit only.
- The academic architecture, capabilities, domains, stages, stream ownership and governing principles are preserved.

## Promotion after approval

1. Replace the two live sources with these drafts.
2. In `academic-framework.md`, change the draft status line to the approved date and set the footer to the same approval date.
3. Recompute both SHA-256 hashes after that status-only edit.
4. Update the two existing manifest entries with the new approval date and hashes.
5. Rerun the release checks and inspect both pages.
6. Commit and deploy only after the exact revised hashes are approved.

The current live site remains valid until that promotion is approved and deployed.
