# Plan: Restructure canonical templates for Coursera-style course experience

**Date:** 2026-12-05  
**Source review:** `website/reviews/2026-12-05/templates.md`  
**Scope:** `templates/course-template.md`, `templates/unit-template.md`, `templates/laboratory-template.md`, `templates/project-template.md`, `templates/assessment-template.md`  
**Governance:** All five templates are marked "Approved 2026-12-03 — Prompt 5." Changes require programme-owner approval per Curriculum Bible §11. This plan is a proposal, not an execution.

---

## 0. Governing constraint

**No template content may be changed without programme-owner approval.** This plan describes what *should* change and in what order. It does not authorise execution. Follow the revision procedure: change standards first, then templates, with approval at each step.

---

## 1. Core diagnosis

The templates are academically conformant (every governing requirement is covered) but operationally hostile to three consumers:

1. **AI agents** cannot reliably fill them — no fill order, no unknown-fact convention, no output caps, no instruction/content separation, no prohibition on additions, prose cross-references, 14 sections exceeding reliable-fill range, QA table invites self-certification.

2. **Self-directed learners** cannot traverse them — admin precedes substance, no "what to do first" path, wide tables (5–9 columns), buried recovery routes, acceptance check at the bottom, no scope signal.

3. **Web renderers** cannot publish them — no front matter, monolithic page length, wide tables, inline safety/answer keys, repository-path cross-references, mixed layers.

**Root cause:** The templates were designed as *specification skeletons* (describing a course) rather than as *generation instruments* (producing a course experience). The reframed goal is: **the web page IS the course.** The learner-facing artefact is a navigable course site whose pages are derived from the templates. The templates are the authoring source.

---

## 2. The three-layer separation (foundational)

Every template must visibly separate three layers. This is the prerequisite for all other changes.

| Layer | Content | Rendered to learner? | Tag |
|---|---|---|---|
| **Learner** | Outcomes, syllabus, session instruction, assessment task, lab brief, project brief, welcome, completion, navigation pointers | Yes | `[learner]` |
| **Authoring** | Identity tables, version/status, credit breakdown, prerequisite records, QA audits, revision history, shared record | No (or admin-only) | `[authoring]` |
| **Governance** | `governance/...` references, section numbers, standard citations | No | `[governance]` |

**Step 2.0 — Version bump.** This restructure changes the template structure such that courses built under v1.0.0 templates are not equivalent to courses built under the new templates. Bump `course-template.md`, `unit-template.md`, `laboratory-template.md`, `project-template.md`, and `assessment-template.md` from 1.0.0 to 2.0.0. Courses built before the restructure retain their v1.0.0 label. Courses built after carry v2.0.0. The generation standard is updated to reference v2.0.0 templates only.

### 2.1 Implementation steps

- **Step 2.1** — Add a layer tag to every field in all five templates. Use a consistent prefix: `<!-- layer: learner -->`, `<!-- layer: authoring -->`, `<!-- layer: governance -->` as HTML comments before each field or section.
- **Step 2.2** — Physically move authoring and governance content into a clearly labelled "Authoring appendix" at the bottom of each template. Learner content comes first.
- **Step 2.3** — In the course template, move §1 Identity (17-row table) from the top to the authoring appendix. The learner-facing homepage remains at the top.
- **Step 2.4** — In unit/lab/project/assessment templates, move the "Shared record and linkage" block from the top to the authoring appendix. Purpose/Objectives become §1.
- **Step 2.5** — Verify: a generator rendering only `<!-- layer: learner -->` fields produces a complete learner-facing page with no authoring metadata visible.

### 2.2 Acceptance criteria

- [ ] Every field in all five templates has a layer tag.
- [ ] Learner content appears before authoring content in every template.
- [ ] No authoring metadata (version, status, credit breakdown, QA audits) appears in the first 3 rendered sections of any template.
- [ ] The edition step can mechanically filter by layer tag.

---

## 3. Session content (the most consequential change)

The unit template's §5.1 lists ten instructional functions as *location references* ("[Location and description of the explanation…]"). There is no place where the actual session prose, worked examples, and practice content live. Without this, no session page can exist.

### 3.1 Implementation steps

- **Step 3.1** — Add a `session_content` section to the unit template. This section holds the actual rendered content for each session:
  - Opening statement: "In this session you will…" (2–3 sentences)
  - Instructional prose or video URL
  - Worked examples (at least one)
  - Practice exercises with feedback
  - "You're ready to move on when…" readiness gate
- **Step 3.2** — Convert the ten-function record (§5.1) into a **coverage checklist** that sits *on top of* the session content. It verifies that all ten functions are addressed somewhere in the session content, but it is not a substitute for the content itself.
- **Step 3.3** — Add a "No sections may be added to a session page" rule to the session content section. The generator must render exactly the fields listed; no "Summary," "Notes," or "Conclusion" additions.
- **Step 3.4** — Add `next_session` and `previous_session` pointers to each session record. These are URL pointers, not descriptive text.
- **Step 3.5** — Add `start_here` pointer to the unit template (points to first session) and `end_of_unit` pointer (points to next assessment or unit).

### 3.2 Acceptance criteria

- [ ] Unit template has a `session_content` section with all six sub-fields.
- [ ] The ten-function record is labelled as a coverage checklist, not as content.
- [ ] Every session record has `next_session` and `previous_session` URL pointers.
- [ ] A generator can produce a complete session page from the template without inventing content.

### 3.6 Session storage contract

> **Session storage contract.** A unit record contains exactly one `session_content` block per session, embedded within the unit file under a `### Session Uxx-Syy: [title]` sub-heading. Each `session_content` block uses `### Session Uxx-Syy: [title]` as its heading. Sub-sections within a session (prose, worked examples, practice) use `####` headings. Instructional prose is written inline as Markdown. Video and external resources are referenced by Resource ID (per §11 of the course template) rather than embedded. Worked examples are written inline. Practice exercises and their feedback are written inline, with answers in a `!!! note` admonition. No session content lives outside the unit file.

This is a commitment the rest of the plan depends on. Without it, "session content" is a name, not a contract. The generator cannot make per-course decisions about storage format — the contract must be stated in the template.

---

## 4. Navigation and sequencing declarations

Coursera-style traversal requires explicit navigation data. Currently, sequence info exists as descriptive text ("Previous unit(s)", "Following unit(s)") but not as navigable pointers.

### 4.1 Implementation steps

- **Step 4.1** — **Course template:** Add a `course_map` section (learner layer) that declares the linear learning sequence as a list of pointers:
  ```
  welcome → U01 → U01 sessions (S01–S04) → assessment A-01 → U02 → U02 sessions (S01–S03) → assessment A-02 → … → final assessment → completion
  ```
  This is what the generator uses to build the sidebar and "next" buttons.
- **Step 4.2** — **Course template:** Add `welcome` section (learner layer) — first-person introduction, expected path, and an output-based scope signal (number of units, sessions, assessments, and artefact deliverables the learner will produce). Do not state a time estimate of any form (no "60 hours," "3 weeks," "about a month"). State scope as: "This course is six units, eighteen sessions, four assessments, and two artefacts." The scope signal gives planning information without a clock target, which is both constraint-compliant and more accurate than a time estimate.
- **Step 4.3** — **Course template:** Add `completion` section (learner layer) — summary of what the learner can now do (mapped to course outcomes), evidence they should have produced, next steps (next course, portfolio entry, or congratulations).
- **Step 4.4** — **Unit template:** Add `module_overview` section (learner layer) — outcomes, session list with titles, assessment summary, "begin session 1" button. This is the opening screen of the module.
- **Step 4.5** — **Unit template:** Convert "Previous/Following unit" from descriptive text to navigable URL pointers (`previous_unit`, `next_unit`).
- **Step 4.6** — **Assessment template:** Add `sequence_position` field — concrete pointer ("after U02, before U03").
- **Step 4.7** — **Laboratory template:** Add `sequence_position` field.
- **Step 4.8** — **Project template:** Add `sequence_position` field.
- **Step 4.9** — **Course template:** Place assessments explicitly in the `course_map`:
  ```
  U01: sessions S01–S04
  After U01: assessment A-01 (unit assessment)
  U02: sessions S01–S03
  After U02: assessment A-02
  After U02 + U03: assessment A-03 (cumulative)
  ```
- **Step 4.10** — Add a **cross-course sequence check** to the course template's QA section: verify every session has a `next_session` that exists, every unit's `next_unit` matches the previous unit's `following_unit`, every assessment's `sequence_position` matches the course map, and total session count matches sum of per-unit counts.

- **Step 4.11 — Build-time sequence validation.** The site build must run a validation pass over every rendered course that verifies: (a) every `next_session` pointer resolves to an existing page; (b) every `previous_session` pointer resolves; (c) every `next_unit` matches the previous unit's `following_unit`; (d) the total session count in `course_map` equals the sum of session counts across units; (e) every assessment's `sequence_position` matches the position it holds in the course map. Any failure aborts the build. This is the only way the sequence can be guaranteed — a checklist that says "verify X" is a wish; a build step that fails on broken pointers is a guarantee.

- **Step 4.12 — Template consistency check.** After all templates are updated, verify: (a) the session count declared in course-template's `course_map` example matches the session record format in unit-template; (b) the assessment placement declared in course-template's `course_map` example matches the `sequence_position` schema in assessment-template; (c) the layer tags are applied consistently across all five templates (no field with a different layer in different templates for the same concept).

### 4.2 Acceptance criteria

- [ ] Course template has `course_map`, `welcome`, and `completion` sections.
- [ ] Unit template has `module_overview` section.
- [ ] All navigation pointers are URL-format, not descriptive text.
- [ ] Assessments are placed in the course map sequence.
- [ ] Cross-course sequence check is defined in the QA section.

---

## 5. Agent-generation improvements

These changes make the templates reliably fillable by AI agents.

### 5.1 Implementation steps

- **Step 5.1a — Declare the front-matter schema.** At the top of each template, add an HTML comment block declaring the required YAML fields for filled instances:
  ```html
  <!-- FRONT MATTER SCHEMA (required in every instance):
  title: string (required)
  description: string (1-2 sentences, required)
  canonical_source: repository path (required)
  status: lifecycle status (required)
  version: MAJOR.MINOR.PATCH (required)
  nav_order: integer (required)
  layer_visibility: { learner: [sections], authoring: [sections] } (required)
  -->
  ```
  The template file itself does not have front matter — it has a schema comment.

- **Step 5.1b — Require front matter in every instance.** State that a filled template must begin with a YAML front-matter block conforming to the schema. The generator validates it before rendering.
- **Step 5.2** — **HTML comments for instructions:** Convert all `[REQUIRED: …]` placeholders to HTML comments:
  ```markdown
  <!-- REQUIRED: One sentence naming the course's primary academic purpose. -->
  [content goes here]
  ```
  Leave only the field label and an empty content slot visible.
- **Step 5.3** — **Standardize N/A convention:** State once at the top of every template: "If a field is inapplicable, write `N/A — [reason]`. Do not leave blank." Remove per-section N/A instructions.
- **Step 5.4** — **Add three global rules at the top of every template:**
  1. *Fill order:* outcomes → scope → assessment → identity → resources → QA. Do not fill §1 before §4 and §10 exist.
  2. *Unknown facts:* write `[UNKNOWN: what is missing]` and stop. Do not invent, do not paraphrase the instruction.
  3. *No additions:* do not add sections not listed. Do not add a summary, conclusion, or notes section.
- **Step 5.5** — **Cap output per field:** Add parenthetical caps to open fields: "(1–3 sentences)" or "(under 150 words)" as appropriate.
- **Step 5.6** — **Resolve cross-references:** Replace "Part 2, §3.4" with full file paths: "governance/02-course-generation-standard.md Part 2, §3.4". Do the same for all `governance/...` and `programme/...` references.
- **Step 5.7** — **Fix QA table self-certification:** Change the §14.4 QA audit table from a fillable table (where the agent records PASS/FAIL) to a *reporting* table where the agent records evidence and defers the verdict to the reviewer. Add "Result: DEFERRED — reviewer to assign" as the only permitted agent entry.
- **Step 5.8** — **Specify default rubric bands:** In project and assessment templates, specify "4 bands (Excellent/Good/Satisfactory/Unsatisfactory) by default; adjust with reason" instead of "no fixed number of bands."

### 5.2 Acceptance criteria

- [ ] All five templates declare the front-matter schema in an HTML comment block at the top, and require YAML front matter in every filled instance.
- [ ] All instructions are in HTML comments, not bracketed text.
- [ ] N/A convention is stated once at top of each template.
- [ ] Three global rules appear at top of each template.
- [ ] Open fields have output caps.
- [ ] All cross-references use full file paths.
- [ ] QA audit table does not permit agent self-certification.
- [ ] Rubric band count has a default with override rule.
- [ ] All 'Format illustration only' notes are in HTML comments, not visible content.

---

## 6. Learner-experience rendering

**§6.0 — Target shape.** A course on the site is traversable as a Coursera/MIT-OCW-style sequence: the learner lands on a welcome page, clicks Start, walks through sessions and assessments in declared order, and reaches a completion page. Every page declares where the learner is, what comes next, and what they have completed. All §6 acceptance criteria are measurable against this shape.

These changes make the templates publishable as web pages.

### 6.1 Implementation steps

- **Step 6.1** — **Split course template into sub-pages:** Create an edition that splits the course template into: Overview, Outcomes & Scope, Syllabus & Sessions, Assessment, Resources & QA. Each sub-page gets front matter and its own TOC. The single-file version remains canonical; sub-pages are the edition.
- **Step 6.2** — **Convert wide tables:** Tables with 5+ columns (depth coverage, assessment register, resources, rubric) should either be capped at 4 columns or converted to per-record definition lists. This fixes mobile rendering without losing content.
- **Step 6.3** — **Admonition blocks for safety and answer keys:** Wrap laboratory safety sections in `!!! warning` (Zensical admonition syntax). Wrap assessment answer keys in `!!! note` with collapsible option. Wrap "do not" constraints in `!!! danger`.
- **Step 6.4** — **Add "Quick start" block to learner view:** Three lines at the top of the learner-facing page: "Read §4 outcomes. Do §6 sessions in order. Check §10 assessments against §10.3." This is the one learner-facing addition that materially improves usability without adding a section to the specification.
- **Step 6.5** — **Publish templates only after course content:** Per migration plan §4.4, templates are "Optional authoring-reference; lower priority." Publish only after the first course content is published. Templates are governance artefacts, not curriculum.

### 6.2 Acceptance criteria

- [ ] Course template edition splits into 5 sub-pages.
- [ ] No table exceeds 4 columns (or is converted to definition list).
- [ ] Safety sections use `!!! warning` admonition syntax.
- [ ] Answer keys use `!!! note` admonition syntax.
- [ ] Quick start block appears at top of learner-facing view.
- [ ] Templates are not published before first course content.

---

## 7. Per-template change summary

### 7.1 course-template.md

| Change | Section(s) affected | Layer |
|---|---|---|
| Move §1 Identity to authoring appendix | §1 → appendix | authoring |
| Add `welcome` section | New (before §1) | learner |
| Add `course_map` section | New (after welcome) | learner |
| Add `completion` section | New (end of learner content) | learner |
| Add front-matter schema comment | Top | governance |
| Convert instructions to HTML comments | All | governance |
| Add global rules | Top | governance |
| Add output caps | §2.1, §2.2, §5.3 | governance |
| Resolve cross-references | All | governance |
| Fix QA table | §14.4 | governance |
| Add cross-course sequence check | §14 | governance |
| Quick start block | Top of learner view | learner |

### 7.2 unit-template.md

| Change | Section(s) affected | Layer |
|---|---|---|
| Move shared record to authoring appendix | §1 → appendix | authoring |
| Reorder: Purpose/Objectives first | §2 → §1 | learner |
| Add `module_overview` section | New | learner |
| Add `session_content` section | New (within session record) | learner |
| Convert ten-function record to coverage checklist | §5.1 | governance |
| Add `next_session`/`previous_session` pointers | §5 | learner |
| Add `start_here`/`end_of_unit` pointers | §1 | learner |
| Convert "Previous/Following unit" to URL pointers | §3 | learner |
| Add front-matter schema comment | Top | governance |
| Convert instructions to HTML comments | All | governance |
| Add global rules | Top | governance |
| Add output caps | §2.1, §2.2 | governance |
| Resolve cross-references | All | governance |

### 7.3 laboratory-template.md

| Change | Section(s) affected | Layer |
|---|---|---|
| Move shared record to authoring appendix | §1 → appendix | authoring |
| Add `what_you_will_make_or_measure` section | New | learner |
| Add `sequence_position` field | §1 | learner |
| Convert safety table to admonition | §5 | learner |
| Convert equipment table (6 cols) | §4 | learner |
| Add front-matter schema comment | Top | governance |
| Convert instructions to HTML comments | All | governance |
| Add global rules | Top | governance |
| Add output caps | §2, §3 | governance |
| Resolve cross-references | All | governance |

### 7.4 project-template.md

| Change | Section(s) affected | Layer |
|---|---|---|
| Move shared record to authoring appendix | §1 → appendix | authoring |
| Add `what_you_will_build` section | New | learner |
| Add `sequence_position` field | §1 | learner |
| Specify default rubric bands (4) | §11.2 | governance |
| Convert rubric table (7 cols) | §11.2 | learner |
| Add front-matter schema comment | Top | governance |
| Convert instructions to HTML comments | All | governance |
| Add global rules | Top | governance |
| Add output caps | §2, §3 | governance |
| Resolve cross-references | All | governance |

### 7.5 assessment-template.md

| Change | Section(s) affected | Layer |
|---|---|---|
| Move shared record to authoring appendix | §1 → appendix | authoring |
| Add `how_to_take_this` section | New | learner |
| Add `sequence_position` field | §1 | learner |
| Specify default rubric bands (4) | §5.2 | governance |
| Convert answer key to admonition | §6.1 | learner |
| Convert rubric table (7 cols) | §5.2 | learner |
| Add front-matter schema comment | Top | governance |
| Convert instructions to HTML comments | All | governance |
| Add global rules | Top | governance |
| Add output caps | §3.1, §3.2 | governance |
| Resolve cross-references | All | governance |

---

## 8. Implementation order

Follow this order. Each step depends on the previous.

| Order | Step | Depends on | Effort |
|---|---|---|---|
| 1 | Programme-owner approval to proceed | — | Decision |
| 2 | Implement layer separation (§2) | Approval | Medium |
| 3 | Implement session content (§3) | Layer separation | High |
| 4 | Implement navigation/sequencing (§4) | Layer separation | Medium |
| 5 | Implement agent-generation improvements (§5) | Layer separation | Medium |
| 6 | Implement web-rendering improvements (§6) | Steps 2–5 | Medium |
| 7 | Update course-generation standard to reference new template structure | Steps 2–6 | Low |
| 8 | Regenerate one pilot course using new templates | Step 7 | High |
| 9 | Review pilot against all three lenses | Step 8 | Medium |
| 10 | Approve or iterate | Step 9 | Decision |

### Pilot course specification (Step 8)

- **Course:** `CPE-101` (Digital Logic). Entry-level, no prerequisites, exercises every template type (sessions, assessments, a laboratory, and a project).
- **Pass criteria:** (a) the welcome page renders and loads; (b) the Start button navigates to session 1; (c) every session has a Next button that resolves to the correct next page; (d) the course map and per-unit session counts agree; (e) every assessment has a `sequence_position` that resolves; (f) the completion page appears after the final assessment; (g) no authoring metadata appears on any learner-facing page.

---

## 9. What NOT to change

These are correct and must be preserved:

1. **Outcome-driven structure.** Every section maps to learning outcomes. This is the single most important quality.
2. **Self-marking emphasis.** All templates state "AI must not grade" and provide self-check material.
3. **Reproducibility requirements.** Lab and assessment templates require reproducible procedures and verification records.
4. **Physical vs. simulated distinction.** Lab template clearly distinguishes measured/simulated/calculated/inferred results.
5. **"Format illustration only" notes.** Keep these; move into HTML comments.
6. **"Do not invent" constraints.** Generalize to all templates (sources, marks, equipment, prices).
7. **REQ → TEST → EVID → LO traceability.** Project template's chain is excellent; standardize across all templates.
8. **Safety section.** Lab template's hazard table with operating limits and stop conditions is thorough.
9. **Rubric requirement.** Project and assessment templates require criterion-by-criterion, band-by-band descriptors.
10. **Status distinction.** Course template clearly distinguishes requirement status from lifecycle status.
11. **Four-function assessment table.** Correct content; only rendering needs work.
12. **Seven-dimension depth-coverage table.** Correct content; only rendering needs work.
13. **N/A with reason rule.** Correct; just needs to be stated once instead of scattered.

---

## 10. Estimated effort

| Phase | Templates affected | Plan estimate | Realistic estimate | Why |
|---|---|---|---|---|
| Layer separation | All 5 | 2–3 h | 4–6 h | Every field in 5 templates needs reading, tagging, moving, and re-verifying render |
| Session content | Unit | 2–3 h | 3–4 h | Storage contract (§3.6) addition and testing |
| Navigation/sequencing | All 5 | 2–3 h | 3–4 h | Build-time validation (§4.11) is additional engineering |
| Agent-generation improvements | All 5 | 3–4 h | 4–6 h | HTML comment conversion is mechanical, but global rules need testing against real generation |
| Learner-experience rendering | All 5 | 2–3 h | 3–4 h | Wide-table conversion and admonition wrapping |
| Standard update | Generation standard | 1–2 h | 2–3 h | Standard has ~8 sections that reference templates |
| Pilot course regeneration | 1 course | 4–6 h | 8–10 h | First-time execution always takes longer; includes review cycles |
| **Total** | | **16–24 h** | **27–37 h** | +~50%; include review cycles between each phase |

---

## 11. Risk assessment

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Programme-owner rejects changes | Medium | High | Follow revision procedure; present as proposal first |
| Breaking existing course packages | Low | High | Templates are source; existing packages keep their approved template version |
| Agent still produces filler after changes | Medium | Medium | Add output caps; test with pilot course |
| Web rendering still fails on wide tables | Low | Medium | Convert to definition lists; test on mobile viewport |
| Navigation pointers become stale | Medium | Medium | Add cross-course sequence check to QA audit |
| Session content too long for web | Medium | Low | Cap per-field output; use collapsible sections |

---

## 12. Bottom line

The templates are conformant but structurally wrong for their three consumers. The four highest-leverage fixes — layer separation, session content, navigation declarations, and agent-generation rules — are each 2–4 hours of editing and would resolve roughly 70% of the findings. The remaining 30% (table structure, page splitting, admonitions) is better handled in the edition step than in the templates themselves.

The single most important change is **adding `session_content` to the unit template** — without it, no session page can exist, and without session pages, there is no course to traverse. The second is **layer separation** — without it, the edition step cannot render a learner-facing site without per-course decisions.

Everything else is refinement on top of those two.

---

## 13. Migration strategy for existing course packages

If any courses were approved under v1.0.0 templates (check the repository), state how they are handled.

**Current state as of 2026-12-05:** The check has not been performed. The migration strategy is dormant until a v1.0.0 course package exists.

- **Retained under v1.0.0:** Existing approved packages keep their v1.0.0 label and are not re-authored. They are not re-rendered under the new template structure.
- **New courses use v2.0.0:** All courses commissioned after the restructure use v2.0.0 templates exclusively.
- **No incremental migration:** Packages are not partially migrated. A course is either v1.0.0 or v2.0.0, never a mix.
- **Version label on every package:** Every course package's front matter declares its template version. Reviewers check this before any other field.

The generation standard is updated in Step 7 (per §8 implementation order). v2.0.0 templates are not usable until Step 7 completes. v1.0.0 templates remain in the repository for historical reference but are not used for new generation.

## 14. Rollback procedure

If the restructure produces worse outcomes than expected (e.g., the agent produces worse filler, or the pilot course reveals a design flaw):

1. **Do not delete v2.0.0 templates.** Retain them in the repository.
2. **Revert the generation standard** to reference v1.0.0 templates.
3. **New courses revert to v1.0.0** templates for generation.
4. **Existing v2.0.0 packages** are retained as-is (they are approved documents) but are not re-generated.
5. **Document the rollback reason** in the revision history of each affected template.
6. **Re-evaluate** after identifying the specific flaw that triggered the rollback. Address it in a v2.1.0 revision rather than abandoning the restructure.

This procedure ensures the restructure is reversible without data loss.

## 15. Pilot review — who and how

- **Reviewer:** The programme owner conducts the pilot review. A second reviewer (independent of the generation) verifies the traversal experience (Steps 8 pass criteria (a)–(g)).
- **Review method:** Walk through the pilot course as a learner: land on welcome, click Start, traverse every session and assessment, reach completion. Note every point where the path is unclear, a pointer is broken, or authoring metadata leaks onto a learner page.
- **Review gate:** The pilot passes only when all seven pass criteria (Step 8) are met. A single failure returns the pilot to revision.
- **Review output:** A short review note (1–2 pages) documenting what worked, what failed, and what needs iteration before the next course is generated.

**Pass/fail determination:** The second reviewer's traversal verification (criteria b, c, e, f, g) must be independently recorded. The programme owner's review (criteria a, d) must be recorded. The pilot passes only if both records are complete and both show no failures. Either reviewer's failure returns the pilot to revision.