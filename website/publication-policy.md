# Website publication policy

**Status:** Approved 2026-12-04. This policy governs website publication and release.

**Revision:** 2026-12-05 — current-scope and canonical-record wording corrected; the course-catalogue and knowledge-architecture editions were publication-approved. The publication gates are unchanged.

## 1. Purpose

The website is a curated public edition of the Computer Engineering curriculum project. The Git repository remains the canonical working record. The website is not a mirror of the repository and must never be built by copying whole directories.

This policy controls website publication only. The repository is already public; excluding a file from the website does not make that file private or remove its availability from GitHub.

## 2. Default-deny publication

Publication is denied unless a specific file is named in website/publication-manifest.yml and passes the relevant review.

No wildcard, directory-wide, or automatic publication rule is permitted. A file's presence in the repository, approval as an academic document, or status as a completed task does not by itself authorise website publication.

Only files authored or deliberately prepared under website/pages/ or website/editions/ may be copied into the generated website source directory. Canonical programme documents must not be copied directly. A public edition derived from a canonical document must be separately prepared and reviewed.

## 3. Two independent approvals

Every substantive academic document requires two distinct decisions:

1. **Academic approval:** the document is correct, coherent, and approved for its intended role in the programme.
2. **Publication approval:** the exact public edition is suitable for unrestricted public release.

Publication review must consider personal information, learner-specific diagnostic records, internal planning, unfinished material, third-party copyright, source attribution, accessibility, and whether the page could be misunderstood outside its original context.

Academic approval does not imply publication approval. Publication approval applies only to the reviewed edition and revision, not automatically to later edits.

## 4. Excluded material

The following are not website content by default:

- Intake answers, clarification records, programme briefs, prompt histories, and other source records.
- Archives, exported conversations, working notes, private correspondence, and planning trackers.
- Drafts, superseded schedules, temporary prompts, and documents awaiting academic approval.
- Learner-specific diagnostic information or individual starting-level records. These require a deliberately sanitised public edition; the original record is not eligible for direct publication.
- Course catalogues and course materials until their separate publication reviews are complete. Academic approval does not authorise publication.
- Templates, internal generation standards, and governance documents until their public value, context, and publication rights have been reviewed.
- Secrets, credentials, private contact details, or any information that should not be made permanently public.

The current knowledge architecture and course catalogue are public academic documents. Learner-specific operating detail is maintained in a local, untracked operating record and is not part of those public academic documents. The current course catalogue holds academic approval (2026-12-04), and its public edition holds publication approval (2026-12-05).

## 5. Manifest requirements

The manifest is the only publication allowlist. Every entry must name:

- One exact source file inside an approved website authoring directory.
- One exact destination Markdown path inside the generated documentation directory.
- A decision of preview or publish.
- For publish entries, a recorded publication approval date and SHA-256 hash of the exact approved source content.

Duplicate destinations, path traversal, symbolic-link sources, wildcard entries, and sources outside the approved authoring directories must fail the build.

The production-release switch was enabled only after the website and its contents were reviewed as a whole. A release build must fail closed when this switch is false or when an approved content hash no longer matches.

## 6. Preview and production separation

Preview builds are for local inspection and automated build validation. They do not deploy to GitHub Pages.

A production deployment requires a later, separately reviewed change that:
- Enables production release in the manifest.
- Adds an explicit deployment workflow limited to the approved deployment branch.
- Uses GitHub Pages deployment permissions only in that deployment workflow.
- Does not deploy pull-request builds.
- Records approval of the exact release contents.

The Pages workflow is restricted to `main`, uses the `github-pages` environment with `pages: write` and `id-token: write`, and does not deploy pull-request builds.

## 7. Change control

For every new or changed public page:

1. Review the complete page and all linked material.
2. Check the page against the exclusion rules above.
3. Record the publication decision in the manifest.
4. For a production entry, record the approval date and exact SHA-256 content hash.
5. Build the site and inspect the rendered result before release.

Remove a page from the manifest when its publication approval is withdrawn. A generated site must be rebuilt from a clean output directory so removed pages cannot survive as stale files.

## 8. Current scope

The published site contains six pages: the overview, About, the academic-framework edition, the curriculum-architecture edition, the course-catalogue edition and the knowledge-architecture edition. The first four hold publication approval dated 2026-12-04; the course-catalogue and knowledge-architecture editions hold publication approval dated 2026-12-05. Production deployment is authorised through the Pages workflow, which runs only from `main` and deploys only entries recorded as `publish`.

The course catalogue and knowledge architecture hold academic approval dated 2026-12-04 and 2026-12-03 respectively. Their public editions now also hold publication approval dated 2026-12-05.
