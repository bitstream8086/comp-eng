# comp-eng

A Computer Engineering curriculum, written as a **curriculum-generation system**
rather than as a timetable.

The two files that define the currently commissioned work are
`programme/prompt-latest.md` and `programme/prompt-recent.md`. They govern task
scope, deliverables, sequence and approval gates. They do **not** silently amend
approved academic policy. Approved governance documents retain authority within
their assigned scopes; the academic framework remains the highest academic
authority. The Curriculum Bible's §11 defines the scoped document hierarchy and
revision procedure. Other repository files are approved governing records, source
constraints, or outputs under audit.

---

## The task

**Build the generation system first, then generate from it.**

Concretely:

1. **Academic framework** — what a Computer Engineering graduate must be able to do,
   expressed as knowledge domains with required proficiency, the courses responsible
   for each, and the assessment that proves it.
2. **Curriculum architecture** — the standard identity of a course (code, title,
   domain, level, credits, prerequisites, type, delivery) and the course categories
   (foundation, core, supporting, laboratory, advanced, elective, capstone).
3. **Generation rules** — a mandatory rulebook every course must satisfy: design
   backwards from capability, make every outcome assessable, justify every
   prerequisite, control scope and exclusions, and increase intellectual difficulty
   by level. A course may not invent prerequisites or omit outcomes.
4. **Templates** — one mandatory course template, one learning-unit template, plus
   laboratory, project and assessment templates.
5. **Progression graph** — dependencies before semesters. No circular prerequisites.
6. **Degree plan** — only after the graph: semesters, credits, required versus
   elective, laboratory minimum, project requirement, graduation rules.
7. **Audit** — coverage, progression, workload, overlap, and graduate competencies.
8. **Publish**.

`programme/prompt-latest.md` fixes the three decisions that shape all of this:

- **Programme scope: degree** — a four-year programme, not a loose topic list.
- **Course presentation: OCW Scholar** — structured for independent study.
- **Course depth: full** — course specifications, units, resources, assessments.

`programme/prompt-recent.md` fixes the quality bar and the immediate order:

1. Audit the existing plans against the intake answers.
2. Rebuild `programme/00-bible.md` cleanly against those rules.
3. **Stop for approval.**
4. Only then rebuild `programme/01-first-month.md`, starting
   **Monday 2026-12-07** and running to **Sunday 2027-01-03**.

This is an independent, MIT-inspired curriculum. It does not confer an accredited
degree.

---

## Order of work

| Step | Output | Gate |
|---|---|---|
| 1 | Academic framework | **approved 2026-12-03** |
| 1b | Curriculum architecture + generation standard | **approved 2026-12-03** |
| 2 | Five canonical templates: course, unit, laboratory, project and assessment | **approved 2026-12-03 — Prompt 5** |
| 3 | Knowledge architecture: eight-domain topic dependency graph | **Approved 2026-12-03 — Prompt 6** |
| 4 | Course catalogue: named and coded courses mapped to the knowledge graph | **Approved 2026-12-04 — Prompt 7** |
| 5 | Prerequisite graph: validate course dependencies and external prerequisites | **Approved 2026-12-04 — Prompt 8** |
| 6 | Full Curriculum Bible | **approved 2026-12-04** |
| 7 | Four-stage curriculum map for all 45 courses | **approved 2026-12-04 — revision `0.1.1`** |
| 8 | Course specifications and learning materials | after curriculum-map approval |
| 9 | Degree plan and programme audit | after curriculum map and course-definition work |

Nothing downstream of a gate is treated as approved before that gate is approved. Prompt 7's 45-course catalogue and Prompt 8's regenerated prerequisite graph were both explicitly approved by the programme owner on 2026-12-04. PC-01 through PC-05 are applied: the three mathematics/physics courses remain independently designed; 32 baseline redundant edges were removed, with necessary foundations restored; all former corequisites became recommended preparation; CPE-402 requires CPE-201 only; and the six scope-dependent tests were resolved with in-course teaching boundaries recorded. The final graph has 66 hard prerequisites, zero corequisites, 12 recommended-preparation relationships, no dangling references, no cycles and no redundant edges. The Curriculum Bible outline (revision 0.1.0) was explicitly approved on 2026-12-04. The completed full-text Curriculum Bible was approved by the programme owner on 2026-12-04; its approved text is revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`, with the approval recorded in `governance/00-curriculum-bible.md`. The four-stage curriculum map at `degree/curriculum-map.md` is approved (revision `0.1.1`, 2026-12-04); it allocates all 45 approved courses across four stages and preserves the 66-edge prerequisite graph. Stage 6 instructional packages are complete for MTH-101, DES-101, HUM-101, HUM-102, HUM-103, MTH-102, MTH-103, PHY-101, CSC-101, CPE-101, MTH-201, MTH-202, MTH-203, PHY-201, PHY-202, CSC-201, CSC-202, EEE-201, CPE-201 and SYS-201 under `degree/learning-materials/`; twenty Stage 6 instructional packages are present and all twenty are now `developing` under the programme-owner instruction to generate the course packages. The packages contain thirty-one learning units, two hundred and fifty-one sessions, six simulation-only laboratory records, thirteen additional virtual/computational laboratory records and two bounded design activities. Stage 7 assessment packages are complete for those twenty courses, with 72 assessment instruments recorded. Stage 6 and Stage 7 remain outstanding for the other 25 courses; formal Stage 8 audits and Stage 9 owner approvals remain outstanding. The detailed degree plan follows after course-definition work is sufficiently complete. Month 1 is never written before the Study Bible it derives from.

---

## Precedence

The repository separates three concerns: the task being commissioned, the
learner-specific constraints the work must satisfy, and the academic documents
that govern programme content.

**What work is being commissioned:**

1. `programme/prompt-latest.md` — scope, presentation, depth, generation-system
   requirements and repository layout.
2. `programme/prompt-recent.md` — current quality bar, defect list, approval gate
   and Month 1 start date.

These prompts govern the work requested and its sequence. They do not by themselves
change an approved academic rule.

**What the work must accommodate (learner facts and constraints):**

1. `sources/clarification.md` — latest answers; takes precedence over earlier
   intake statements on the same question.
2. `sources/programme-brief.md` — goals, starting level, budget and equipment.
3. `sources/prompts-history.md` — the owner's recorded corrections.
4. `sources/originality-rule.md` — originality requirements.
5. Verified primary sources — external course requirements, standards and current
   factual information.

**What governs academic content and document authority:**

The approved `governance/00-academic-framework.md` is the highest academic
authority. The approved curriculum architecture, course-generation standard,
stream architecture, templates, knowledge architecture, catalogue and prerequisite
graph govern their respective delegated scopes and must conform to their governing
documents. `governance/00-curriculum-bible.md` integrates this structure but does
not override those owners. See its §11 for the full authority and revision rules.

**Outputs under audit, never sources:**

- `programme/00-bible.md`
- `programme/01-first-month.md`

`archive/` has no authority. The exported roadmap in `archive/chat-exports/` is
excluded as a source by `sources/prompts-history.md`; it is reference reading only.

---

## Status

| Document | State |
|---|---|
| `programme/00-bible.md` | **Corrected consistency edition; ready for approval audit, not approved.** Month 1 is not included. |
| `programme/01-first-month.md` | **Superseded draft; not an active schedule and not approved.** Rebuild against the approved Study Bible before use. |
| `governance/00-curriculum-bible.md` | **Approved full-text Curriculum Bible — approved 2026-12-04.** Approved text revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`. Distinct from `programme/00-bible.md` (the personal Study Bible). |
| `governance/00-academic-framework.md` | **Approved 2026-12-03**, with programme-owner corrections of the same date: thirteen graduate capabilities, eight domains, four-year progression, five principles, Q as a supporting specialisation. |
| `governance/01-curriculum-architecture.md` | **Approved 2026-12-03**, including the §§2.4 and 10 amendment defining seven course lifecycle statuses, transition rules and semantic versioning. |
| `programme/02-streams.md` | **Approved 2026-12-03 — Prompt 4.** Four-stream architecture with CE, Q, CP and LANG capabilities/outcomes, progression, evidence, review criteria and eight-domain mapping. |
| `programme/tracker.csv` | **Blank four-week tracker scaffold.** Progress fields are unfilled; it is an operational record, not an approved schedule or governing document. |
| `templates/course-template.md` | **Approved 2026-12-03 — Prompt 5.** Fourteen-section course specification and derived homepage view. |
| `templates/unit-template.md` | **Approved 2026-12-03 — Prompt 5.** Nine-section learning-unit record with required ten-function session specification. |
| `templates/laboratory-template.md` | **Approved 2026-12-03 — Prompt 5.** Laboratory/experimental activity, safety, procedure, data, uncertainty and self-check. |
| `templates/project-template.md` | **Approved 2026-12-03 — Prompt 5.** Requirements-led design/project brief, verification, deliverables and performance-band rubric. |
| `templates/assessment-template.md` | **Approved 2026-12-03 — Prompt 5.** Outcome-mapped task, marks, answer/self-check, reproducibility and coverage. |
| `degree/knowledge-architecture.md` | **Approved 2026-12-03 — Prompt 6.** Eight-domain knowledge graph: 52 areas, 277 subtopic nodes and 678 direct dependency edges. Learner-specific readiness evidence is maintained separately in a local, untracked operating record. |
| `degree/course-catalogue.md` | **Approved 2026-12-04 — Prompt 7.** 45 courses (44 required, one optional); all 52 knowledge areas and 277 subtopic nodes mapped; seven Level 400 courses. It has 66 prerequisite edges, zero corequisites and 12 recommended-preparation relationships. CPE-402 requires CPE-201 only. PC-05 resolved the scope-dependent gates and restored necessary foundations. No MIT course mapping is adopted. |
| `degree/prerequisite-graph.md` | **Approved 2026-12-04 — Prompt 8.** The exact graph was regenerated from the approved catalogue revision; the edge-by-edge audit and Mermaid diagram match all 66 prerequisite edges. All six checks PASS. There are zero corequisites, 12 recommended-preparation relationships, no dangling references, cycles or redundant edges. PC-01 through PC-05 are resolved. The only 10-edge path ends at DES-401. |
| `governance/02-course-generation-standard.md` | **Assembled and approved 2026-12-03.** Complete course-generation standard, §§1–13, concatenating approved Parts 1–6. | 
| `governance/02-course-generation-standard.md.part1.md` | **Approved 2026-12-03 — Sub-prompt 3.1.** Nine-stage workflow and fourteen-section course specification structure, with Appendix 1A consistency mapping. |
| `governance/02-course-generation-standard.md.part2.md` | **Approved 2026-12-03 — Sub-prompt 3.2.** §3 Scholar course structure and §4 unit assessment structure. |
| `governance/02-course-generation-standard.md.part3.md` | **Approved 2026-12-03 — Sub-prompt 3.3.** §5 course-level assessment rules and §6 academic content-depth requirements. |
| `governance/02-course-generation-standard.md.part4.md` | **Approved 2026-12-03 — Sub-prompt 3.4.** §7 mathematical standards, §8 programming standards and §9 laboratory/practical-work standards. |
| `governance/02-course-generation-standard.md.part5.md` | **Approved 2026-12-03 — Sub-prompt 3.5.** §10 Generator Directive, aligned with the approved lifecycle and versioning architecture. |
| `governance/02-course-generation-standard.md.part6.md` | **Approved 2026-12-03 — Sub-prompt 3.6.** §§11–13 CG rules, five QA audits, course readiness and semantic versioning. |
| `degree/curriculum-map.md` | **Approved 2026-12-04 — revision `0.1.1`.** All 45 catalogue courses are allocated once across four stages; the 66 approved prerequisite edges are preserved. The Stage 4 advanced elective group remains unresolved for the degree plan. |
| Individual course specification baselines | **Generated 2026-12-04:** 45 Stage 1–5 baselines are present; five courses are `developing`, nine (MTH-102, MTH-103, PHY-101, CSC-101, CPE-101, MTH-201, MTH-202, MTH-203 and PHY-201) have Stage 6 packages but remain `planned` pending owner approval of a status transition, and the remaining 31 are `planned`. Stage 7 assessments, formal Stage 8 audits and programme-owner approval remain outstanding. |
| Course learning materials and assessment records | **Stage 6 generated for twenty courses:** thirty-one units, two hundred and fifty-one sessions, six simulation-only laboratory records, thirteen additional virtual/computational laboratory records and two bounded design activities. **Stage 7 complete for these twenty courses:** 72 assessment instruments. Stage 8 formal audits and Stage 9 owner approvals remain outstanding. The remaining 25 courses require Stage 6 and Stage 7 generation using the approved templates. |
| Degree plan | **Not yet created.** The Stage 4 elective group remains unresolved and is reserved for the degree-plan stage. |

The Curriculum Bible outline and full normative text are approved; the full-text approval applies to revision `draft-2` and is recorded in `governance/00-curriculum-bible.md`. Its §11 defines scoped authority and revision dependencies; §12 records the approval gate. The academic framework, curriculum architecture, four-stream architecture and Prompt 6 knowledge architecture are approved. All six parts of the course-generation standard (§§1–13) are approved and assembled in `governance/02-course-generation-standard.md`. All five canonical Prompt 5 templates were approved by the programme owner on 2026-12-03. Prompt 7's 45-course catalogue and Prompt 8's prerequisite graph were explicitly approved by the programme owner on 2026-12-04. The approved catalogue and regenerated graph contain 66 prerequisite edges, zero corequisites and 12 recommended-preparation relationships; all six graph checks pass, and no dangling references, cycles or redundant edges remain. PC-01 through PC-05 are resolved. The four-stage curriculum map was approved on 2026-12-04 as revision `0.1.1`. The 45 course-specific Stage 1–5 baselines are present under degree/course-specifications/. The first 20 courses in prerequisite order now have Stage 6 and Stage 7 packages and lifecycle status developing; 25 remain planned with Stage 6/7 outstanding. Stage 7 assessments, formal Stage 8 audits and programme-owner approval are outstanding. The detailed degree plan follows sufficiently complete course-definition work.


**Separate publication status:** `website/publication-policy.md` was approved on 2026-12-04. Six published pages hold publication approval; production deployment runs only from `main` through the Pages workflow. Academic approval of a curriculum document does not approve a website edition.
---

## Repository map

```
README.md                          this index
governance/                        the academic framework and the rules above courses
  00-curriculum-bible.md           governing programme structure and authority map — approved full text
  00-academic-framework.md         identity, capabilities, domains, progression — approved
  01-curriculum-architecture.md    course identity, levels, credits, prerequisites, lifecycle and versioning — approved
  02-course-generation-standard.md          complete assembled course-generation standard, §§1–13 — approved
  02-course-generation-standard.md.part1.md  workflow and fourteen-section specification — approved
  02-course-generation-standard.md.part2.md  course and unit structure — approved
  02-course-generation-standard.md.part3.md  assessment and content-depth standards — approved
  02-course-generation-standard.md.part4.md  mathematical, programming and laboratory standards — approved
  02-course-generation-standard.md.part5.md  generator directive — approved
  02-course-generation-standard.md.part6.md  CG rules, QA audits and versioning — approved
templates/                         canonical output structures — Prompt 5 approved
  course-template.md               fourteen-section course specification
  unit-template.md                 nine-section learning-unit record
  laboratory-template.md           laboratory/experimental activity record
  project-template.md              design/project brief and rubric
  assessment-template.md           assessment instrument and self-check record
degree/                            knowledge architecture and later degree-level planning records
  knowledge-architecture.md        eight-domain topic dependency graph — Prompt 6 approved
  course-catalogue.md               45-course catalogue — Prompt 7 approved 2026-12-04
  prerequisite-graph.md              45-course DAG and validation report — Prompt 8 approved 2026-12-04
  curriculum-map.md                   four-stage allocation — approved 2026-12-04, revision 0.1.1
  course-specifications/              45 Stage 1–5 course planning baselines — draft, lifecycle planned
    index.md                           generation scope, order, source snapshot and status
    generation-register.csv            one row per course and five audit-readiness states
    COURSE-CODE.md                     individual course specification baseline
programme/                         the operative instructions and current outputs
  prompt-latest.md                 what is being built: degree / Scholar / full
  prompt-recent.md                 quality bar, defect list, approval gate, dates
  00-bible.md                      current rulebook output (under audit)
  01-first-month.md                current four-week plan (superseded)
  02-streams.md                    four-stream architecture — approved
  tracker.csv                      one row per stream per week
sources/                           intake answers the content must satisfy
  clarification.md                 latest answers; highest content priority
  programme-brief.md               goals, starting level, budget, equipment
  prompts-history.md               the owner's corrections and requirements
  originality-rule.md              do not reuse another AI's first draft
archive/chat-exports/              exported conversations, history only
  2026-12-02-computer-engineering-roadmap.md
```

Intended layout once the system documents exist, following `prompt-latest.md`:

```
governance/       academic framework, curriculum rules, generation rules,
                  assessment standards, revision policy
degree/           overview, graduation requirements, curriculum map,
                  prerequisite graph, semester plan
courses/          mathematics, physics, computer science, electrical engineering,
                  computer engineering
templates/        course, unit, laboratory, project, assessment — canonical templates
resources/        textbooks, software, reference courses
quality-assurance/ curriculum audit, course review
```

The course-specifications directory now contains the 45 course planning baselines. Other future directories will be created only when their documents are ready.

---

## Standing constraints

The intake answers decide the content; these may not be traded away.

- **Free and FOSS only.** No Windows, no subscriptions, no paid courses. Library
  copies count as free. Hardware budget `Rs. 2,000–5,000/month`, costed in LKR.
- **No clock arithmetic.** Tasks are defined by concrete units and outputs. The only
  fixed durations are the 3-hour O/L Literature paper, timed school papers at their
  official length, and 15 minutes of daily reading.
- **The owner marks their own papers.** No AI marking, no AI model papers.
- **German outranks French**; French is a four-week trial. No flashcards, no
  *Nicos Weg*.
- **School obligations are protected** and are reduced last.
- **One ordered daily queue.** No two-slot structure, no printable checklists, no
  imposed diary format, no before-school or commute study.

---

## Defects to correct in the regenerated Bible

These are carried from `prompt-recent.md`, still open, and must not be copied
forward:

1. **Which O/L novel is being taught.** `sources/clarification.md` ticks both *The
   Vendor of Sweets* and *The Prince and the Pauper* while asking "which ONE", and
   records five chapters of *Vendor* already read. The plan silently assumes
   *Prince and the Pauper* first. The Bible must either state the assumption or make
   the Literature section conditional.
2. **Sunday is overloaded.** Month 1 gives Sunday three technical sittings — CE
   integration, a Mathematics short block, and a CP short sitting — against the
   two-technical-per-day limit (§2.4) and the Sunday allocation (§11.3), making the
   week 8.5 blocks instead of 8.
3. **Month 1 assumes a full school vacation** for all four weeks, while the default
   day type for Monday–Thursday is School Day. If school is in session, the
   attendance-flip rule re-times blocks.
4. **Month 1 has no dates.** It must start Mon 2026-12-07 and end Sun 2027-01-03,
   with the school-paper rotation Mathematics → Science → History → BAS and the
   *Prince and the Pauper* midpoint gate on Sun 2027-01-03, so no P&P questions
   appear in any Month 1 paper.
5. **Tracker schema.** Fixed: `tracker.csv` now uses the long format the Bible
   specifies (`week,dates,stream,output,status,paper_score,error_pattern_1,
   error_pattern_2,notes`), one row per stream per week.

---

## Maintaining the repository

- Change the standards first, then regenerate the Bible, then Month 1.
- Review monthly against actual output and choose Minimum, Standard or Extended
  capacity for the next month (Bible §§12, 15.2).
- Record one tracker row per active stream per week, including streams paused or
  dropped that week.

---

## Website publication layer

The Zensical-based website is a curated public edition, separate from the canonical curriculum records. It is live at `https://bitstream8086.github.io/comp-eng/`.

- `website/publication-policy.md` defines the default-deny publication rules and the two separate academic/publication approvals.
- `website/migration-plan.md` records the phased path and gates used for the live deployment.
- `website/publication-manifest.yml` is the explicit page allowlist. It currently contains six publication-approved entries: the overview, About page, academic-framework edition and curriculum-architecture edition, approved 2026-12-04; and the course-catalogue and knowledge-architecture editions, approved 2026-12-05. Production release is enabled.
- `website/pages/` contains the authored public pages.
- `scripts/prepare_site.py` stages only allowlisted Markdown pages into the generated documentation directory.
- `zensical.toml` and `requirements-site.txt` configure the pinned Zensical build.
- `.github/workflows/website-build.yml` validates preview builds. `.github/workflows/pages.yml` builds and deploys release output from `main` only.

Publication of canonical curriculum documents and production deployment require separate review and approval. All six published pages are live; the canonical documents remain separate from the website editions.
