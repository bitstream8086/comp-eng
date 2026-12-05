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

---

## 4. Navigation and sequencing declarations

Coursera-style traversal requires explicit navigation data. Currently, sequence info exists as descriptive text ("Previous unit(s)", "Following unit(s)") but not as navigable pointers.

### 4.1 Implementation steps

- **Step 4.1** — **Course template:** Add a `course_map` section (learner layer) that declares the linear learning sequence as a list of pointers:
  ```
  welcome → U01 → U01 sessions (S01–S04) → assessment A-01 → U02 → U02 sessions (S01–S03) → assessment A-02 → … → final assessment → completion
  ```
  This is what the generator uses to build the sidebar and "next" buttons.
- **Step 4.2** — **Course template:** Add `welcome` section (learner layer) — first-person introduction, expected path, expected time (bounded, not per-minute), explicit "start here: U01-S01" pointer.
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

- **Step 5.1** — **YAML front matter:** Add to all five templates:
  ```yaml
  ---
  title: [Template name]
  description: [One-line purpose]
  nav_order: [integer]
  status: [lifecycle status]
  version: [MAJOR.MINOR.PATCH]
  canonical_source: [repository path]
  layer: [learner|authoring|governance]
  ---
  ```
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

- [ ] All five templates have YAML front matter.
- [ ] All instructions are in HTML comments, not bracketed text.
- [ ] N/A convention is stated once at top of each template.
- [ ] Three global rules appear at top of each template.
- [ ] Open fields have output caps.
- [ ] All cross-references use full file paths.
- [ ] QA audit table does not permit agent self-certification.
- [ ] Rubric band count has a default with override rule.

---

## 6. Web-rendering improvements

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
| Add YAML front matter | Top | authoring |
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
| Add YAML front matter | Top | authoring |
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
| Add YAML front matter | Top | authoring |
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
| Add YAML front matter | Top | authoring |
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
| Add YAML front matter | Top | authoring |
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

| Phase | Templates affected | Estimated effort |
|---|---|---|
| Layer separation | All 5 | 2–3 hours |
| Session content | Unit | 2–3 hours |
| Navigation/sequencing | All 5 | 2–3 hours |
| Agent-generation improvements | All 5 | 3–4 hours |
| Web-rendering improvements | All 5 | 2–3 hours |
| Standard update | Generation standard | 1–2 hours |
| Pilot course regeneration | 1 course | 4–6 hours |
| **Total** | | **16–24 hours** |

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