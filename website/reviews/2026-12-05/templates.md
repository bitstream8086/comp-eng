# Template review — 2026-12-05

**Scope:** `templates/course-template.md`, `templates/unit-template.md`, `templates/laboratory-template.md`, `templates/project-template.md`, `templates/assessment-template.md`.

**Review criteria:** (1) Agent generation usability, (2) Learner use, (3) Web migration suitability.

**Canonical authority:** `governance/00-academic-framework.md`, `governance/01-curriculum-architecture.md`, `governance/02-course-generation-standard.md`.

**Research basis:** MIT OCW course-page structure (content-type navigation, "This Course at MIT" fact sheets, OCW Scholar self-contained packages); documentation best practices (topic-based chunking, 5–6 section sweet spot, front-loaded sentences, 20–30% read rate); academic QA standards (Quality Matters rubric, 4 performance bands, course specification breadth for routine updating); Open edX (step-level results, mobile-first design); web migration constraints (Zensical 0.1.5, admonition blocks, responsive tables, YAML front matter).

---

## 1. Executive summary

The five templates are academically rigorous, internally consistent, and correctly enforce the programme's governing rules (outcome-driven design, self-marking, reproducibility, no AI grading, FOSS-only, no invented data). They are well-aligned with the course generation standard's requirements.

However, they suffer from three systemic problems that affect all three review lenses:

1. **Over-length and over-depth.** The course template has 14 sections and ~350 lines. Research on template design shows that beyond 5–6 sections, templates become "busywork" — agents produce filler text to satisfy structure rather than content. The templates should be decomposed into smaller, focused units or at minimum have clear "core vs. extended" section markers.

2. **Mixed audiences.** Each template interleaves learner-facing content (syllabus, resources, self-check) with author/auditor-facing content (quality control, audit records, revision history). Research on documentation design (Home Office, Open edX) consistently recommends separating these audiences. The mixed structure makes templates harder for agents to fill (they must decide which audience each section serves) and harder for learners to navigate (they must skip author-facing sections).

3. **Monolithic structure.** MIT OCW organizes course content by type (syllabus, calendar, readings, lecture notes, exams, projects) — not as a single document. Our templates are single files that a learner must read linearly. For web migration, this creates very long pages that users will not read (20–30% read rate on web pages). The templates should be structured as navigable sections that can become separate pages.

---

## 2. Template-by-template review

### 2.1 course-template.md (14 sections, ~350 lines)

**Governing conformance:** Correctly implements all 14 sections required by the course generation standard Part 1 §2. All required fields from curriculum architecture §10 are present. Assessment functions match Part 2 §4. Depth dimensions match Part 3 §6. QA audits match Part 6 §12.

**Agent-generation analysis:**

| Finding | Detail | Research basis |
|---|---|---|
| Section count exceeds sweet spot | 14 sections vs. recommended 5–6 | Connor Ludwig: "keeping hierarchical depth under three levels and total sections under five or six tends to land in a sweet spot" |
| No filling order | Sections can be filled in any order; dependencies exist (§6.5 references §11, §7 references §10) but are not stated as an order | Glean: "State constraints, defaults, and requirements directly" |
| N/A convention scattered | §6.4 says "Do not leave a row blank"; §10.1 has "Not applicable reason, if any"; §8.3 says "Any Not applicable decision must state..." | Inconsistent wording forces agents to guess |
| Cross-references are section numbers only | "Part 3, §6", "Part 2, §4", "Part 2, §3.4" — agents need the standard loaded to resolve | Vercel/Mintlify: "Put commands, required values, and expected results in the page content" |
| "Format illustration only" notes | Good pattern but could be confused with real content by agents | Ludwig: "Use HTML comments for LLM hints without polluting human-readable surface" |
| Homepage is "not a numbered section" | Listed before §1 but is derived from §1–§12. Agents may treat it as a separate section | Authoritative-source rule (Part 1 §2.2) says declare once, reference elsewhere |
| No YAML front matter | Template has only a markdown header block with status/revision/authority | Vercel: "Every markdown response includes metadata for accurate citations" |

**Learner-use analysis:**

| Finding | Detail | Research basis |
|---|---|---|
| No "getting started" guidance | The homepage section lists 11 fields but doesn't tell the learner what to do first | Open edX: "The learning objective should be apparent from the beginning" |
| Author-facing sections mixed in | §14 Quality control (5 audits, revision record) is for auditors, not learners | Home Office: "Structure content to prioritise key information, then nice to have, then supporting" |
| Learning plan is a table | §7 is a 5-column table; learners must parse columns to find their route | MIT OCW: course home has clear description → topics → resources → menu flow |
| Depth-coverage record (§6.4) | 7 rows of academic metadata; learners don't need this | "Explain what's necessary and nothing more" (Open edX) |
| No navigation between templates | Course template references units, labs, projects, assessments but doesn't link to their templates | MIT OCW: content-type navigation (syllabus, calendar, readings, etc.) |

**Web-migration analysis:**

| Finding | Detail |
|---|---|
| 14 sections as single page | Would be 3,000+ words; users read 20–30% of web page content |
| §1 Identity table (20 rows, 2 cols) | Renders OK but is long; could be a metadata sidebar |
| §6.1 Syllabus table (5 cols) | May overflow on mobile; needs responsive handling |
| §6.4 Depth-coverage table (5 cols) | Academic metadata; could be in a separate "standards" page |
| §10.1 Assessment functions table (6 cols) | Wide; needs responsive handling |
| §14 QA audits table (6 cols) | Author-facing; could be separate audit record |
| Repository-relative references | "governance/02-course-generation-standard.md Part 3, §6" etc. need resolution |
| No YAML front matter | Web rendering needs title, description, canonical_source metadata |

### 2.2 unit-template.md (9 sections, ~200 lines)

**Governing conformance:** Correctly implements unit structure from Part 2 §3. Session functions match §3.4. Assessment functions match §4. Cumulative assessment matches §4.4.

**Agent-generation analysis:**

| Finding | Detail |
|---|---|
| "Following unit(s)" allows vague | "Not yet determined" is permitted; agents may leave this unresolved |
| Cross-unit references in §8 | Requires knowledge of the full parent course unit list |
| "Part 2, §4.1" reference | Agents need the standard loaded to resolve entry assessment rules |
| Session function record (§5.1) | 10 numbered items — excellent structure for agents, but very long |
| Single-unit exception (§8.2) | Course-level decision stated at unit level; agents may not know if the course has one unit |

**Learner-use analysis:**

| Finding | Detail |
|---|---|
| Most learner-relevant template | Session list (§5) and resources (§6) are directly useful |
| §9 Progress evidence | Good for self-study — lists what to retain and how to self-check |
| §7 Assessment structure | Useful for learners to know what's assessed |
| §2.2 Unit outcomes | Good — learners can see what they should be able to do |
| No "what to do first" | Session list is a table; learners must parse it |

**Web-migration analysis:**

| Finding | Detail |
|---|---|
| Session function record (§5.1) | 10 items could be an accordion or checklist on the web |
| 5+ column tables | §5 session table has 6 columns; may overflow on mobile |
| More suitable for web than course template | Closer to learner-facing content |
| Repository-relative references | Need resolution |

### 2.3 laboratory-template.md (10 sections, ~180 lines)

**Governing conformance:** Correctly implements Part 4 §9 (laboratory/practical-work standards). Safety rules match standing constraints. Physical/simulated distinction matches Part 4 §9.

**Agent-generation analysis:**

| Finding | Detail |
|---|---|
| Equipment table requires specs | "Version/specification/range" and "availability/acquisition route" — agents may invent these |
| §8.3 uncertainty judgment | "REQUIRED where measurement uncertainty or experimental error is meaningful" — agents must judge; better to always require with N/A rule |
| §5.1 hazard table | "Use only hazards relevant to the actual activity" — agents may over-list or under-list |
| §6.2 procedure table | 4 columns; agents may produce vague steps |
| "Do not invent supplier, price or availability" | Good constraint but doesn't say what to do if unknown |

**Learner-use analysis:**

| Finding | Detail | Research basis |
|---|---|---|
| Most directly learner-facing template | A learner performing a lab would use this directly | MIT OCW: content-type navigation (lab materials as separate section) |
| Safety section prominent | §5 is appropriately early and detailed | Open edX: "Every step should produce an understandable result" |
| "Laboratory acceptance check" | Good self-assessment tool but buried at the end | Home Office: "Front-load your sentences" |
| Very long for single activity | 10 sections for one lab may overwhelm | Mobile-first: "Keep content short and focused" |
| Equipment table (6 cols) | Wide; hard to scan on mobile | Open edX mobile: "Keep display names concise" |

**Web-migration analysis:**

| Finding | Detail |
|---|---|
| Safety warnings | Should use admonition blocks (warning/caution) on the web |
| Procedure table (§6.2) | Could use step-by-step rendering with checkboxes (UI, not print) |
| Equipment table (6 cols) | Needs responsive handling or splitting |
| Physical/simulated distinction | Could use colour-coded badges on the web |
| Repository-relative references | Need resolution |

### 2.4 project-template.md (11 sections, ~250 lines)

**Governing conformance:** Correctly implements Part 4 §9 and Part 3 §5 (design/project). Requirements/acceptance criteria match. Rubric matches Part 6 §12.

**Agent-generation analysis:**

| Finding | Detail |
|---|---|
| Very long | 11 sections with many tables; major project spec could be 4,000+ words |
| §5 Alternatives | "List plausible design approaches, or explain why meaningful alternatives do not apply" — agents may struggle |
| §7 Implementation plan | Requires ordered stages with inputs/dependencies — agents may produce generic stages |
| §11.2 Rubric | "No fixed number of bands" — agents may produce inconsistent numbers |
| §3.2 Non-functional requirements | "Where relevant" — agents may skip; better to require with N/A rule |
| §4.1 Constraints | "Do not invent prices or availability" — good but no guidance for unknown |

**Learner-use analysis:**

| Finding | Detail | Research basis |
|---|---|---|
| Most learner-facing for design work | A learner would use this as a project brief | QM rubric: "Instructions make clear how to get started" |
| Requirements table (§3) | 6 columns; dense but useful | Open edX: "Be specific about actions and outcomes" |
| Rubric (§11.2) | Excellent for self-assessment | UMPI: "Rubrics guide students in understanding how to achieve competency" |
| "Project acceptance check" | Good summary but buried at the end | Home Office: "Front-load your sentences" |
| No "getting started" section | Learners don't know where to begin | QM: "Learners are introduced to the purpose and structure of the course" |

**Web-migration analysis:**

| Finding | Detail |
|---|---|
| Rubric table (§11.2) | 7 columns; very wide on mobile; needs tabbed/collapsible rendering |
| Requirements table (§3) | 6 columns; needs responsive handling |
| Alternatives table (§5.1) | 5 columns; could be simplified |
| Implementation plan table (§7.1) | 5 columns; could be simplified |
| Deliverables table (§10) | 6 columns; needs responsive handling |

### 2.5 assessment-template.md (9 sections, ~200 lines)

**Governing conformance:** Correctly implements Part 2 §4 (four assessment functions) and Part 3 §5 (course-level assessment). Marks/weighting match. Self-marking matches standing constraints.

**Agent-generation analysis:**

| Finding | Detail |
|---|---|
| §5.2 Rubric | Same issue as project template — "no fixed number of bands" |
| §7.1 Solution verification | Requires "verification method actually performed" — agents may not have verified; should mark NEEDS REVIEW |
| §8.1 Unit-function placement | Requires parent unit structure knowledge — cross-reference dependency |
| §3.4 Conditions | "Do not add generic time restrictions unless a stated outcome requires them" — agents may add anyway |
| §6.1 Answer key | "REQUIRED for determinate tasks" — agents must judge which tasks are determinate |

**Learner-use analysis:**

| Finding | Detail | Research basis |
|---|---|---|
| Most directly learner-facing | A learner would use this to attempt and self-mark | QM: "Rubrics define criteria for evaluation" |
| Answer key (§6.1) | Essential for self-study | Open edX: "Explain what's necessary and nothing more" |
| Self-check procedure (§6.3) | Good — explains how to compare | UMPI: "Guide students in understanding how to achieve competency" |
| Author-facing content mixed in | §9 Quality control is for auditors, not learners | Home Office: "Prioritise key information" |
| No "getting started" | Learners don't know the attempt order | QM: "Instructions make clear how to get started" |

**Web-migration analysis:**

| Finding | Detail |
|---|---|
| Answer key (§6.1) | Should be collapsible to avoid spoilers |
| Marks table (§5.1) | 5 columns; renders OK |
| Rubric table (§5.2) | 7 columns; very wide on mobile |
| Solution verification table (§7.1) | 5 columns; author-facing; could be separate |
| Repository-relative references | Need resolution |

---

## 3. Cross-cutting analysis

### 3.1 Agent generation (deep dive)

**Research finding:** Connor Ludwig's analysis of markdown templates for AI concludes that templates beyond 5–6 sections become "busywork" — agents produce filler text to satisfy structure rather than content. The goal is "comprehension, not completeness theater."

**Current state:** Course template = 14 sections, Project = 11, Lab = 10, Assessment = 9, Unit = 9. All exceed the sweet spot.

**Root cause:** The templates conflate three concerns:
1. **Learner-facing specification** (what to study, how to practice, how to self-check)
2. **Author-facing metadata** (identity, version, status, quality control, audit records)
3. **Academic compliance** (depth-coverage record, QA audits, revision history)

An agent filling a template must produce all three, but only #1 is learner-facing content. #2 and #3 are metadata/audit that agents often produce as filler.

**Recommendation:** Split each template into:
- **Core template** (5–6 sections): learner-facing specification only
- **Metadata header** (YAML front matter): identity, version, status
- **Audit appendix** (separate file or section): quality control, audit records, revision history

This would reduce the course template from 14 sections to ~6 core sections, with metadata and audit in separate structures.

### 3.2 Learner use (deep dive)

**Research finding:** MIT OCW organizes course content by type (syllabus, calendar, readings, lecture notes, exams, projects) — not as monolithic documents. The "This Course at MIT" page provides a standardized fact sheet. Users read only 20–30% of web page content (Home Office). Open edX recommends: "Every step the learner follows should produce an understandable result, however small."

**Current state:** Each filled template is a single monolithic document that a learner must read linearly. The learning path (§7 in course template) is a table, not a narrative. There is no "getting started" guidance. Author-facing sections (quality control, audit) interrupt the learner's flow.

**Key gaps:**
1. **No "getting started" section.** QM rubric standard 1.1: "Instructions make clear how to get started and where to find various course components." None of the templates have this.
2. **No progress tracking.** The programme prohibits "printable checklists" but web UI checkboxes (not print) could help. UMPI: "Rubrics guide students in understanding how to achieve competency."
3. **No navigation between templates.** A learner studying a course needs the course spec, unit spec, lab spec, and assessment spec. These are separate files with no cross-links.
4. **Wide tables.** 5–7 column tables are hard to read on mobile. Open edX: "Keep display names concise. Long display names might wrap on smaller screens."
5. **Mixed audiences.** Author-facing content (audit records, revision history) is interleaved with learner-facing content. Home Office: "Structure content to prioritise key information, then nice to have, then supporting information."

### 3.3 Web migration (deep dive)

**Research finding:** The migration plan (§4.4) lists templates as "Optional authoring-reference section; lower priority." The publication policy requires editions (not copies) with sanitised references. Zensical supports admonition blocks, tabbed content, and responsive tables via CSS.

**Current state:** Templates are not published. If published, they would need:
1. **Splitting into sub-pages** — 14 sections as one page is too long for web consumption.
2. **Reference resolution** — `governance/...`, `§3`, `Part 2, §4` need to become site paths or plain text.
3. **Admonition blocks** — safety warnings (lab §5) and answer keys (assessment §6) should be collapsible.
4. **Responsive tables** — 5+ column tables need CSS or splitting.
5. **YAML front matter** — title, description, canonical_source for web rendering.
6. **Sanitization** — no learner-specific data, but internal references must be resolved.

**Recommendation:** If published, templates should be a "Standards and reference" section with:
- One index page per template (overview + "how to use")
- Sub-pages for major sections (identity, syllabus, assessment, quality control)
- Collapsible admonition blocks for safety and answer keys
- Responsive table CSS for wide tables

---

## 4. Conformance check against governing documents

| Governing requirement | Template coverage | Gap |
|---|---|---|
| 13 graduate capabilities (AF §2) | Course template §2.2 references capabilities; §4 LO table has "Graduate capability/domain contribution" column | None — covered |
| 8 domains (AF §3) | Course template §1 has "Primary domain" and "Secondary domains" | None — covered |
| 4-stage progression (AF §4) | Course template §2.4 says "Do not assign to a calendar year or stage" | Correctly prohibited |
| 5 principles (AF §6) | Referenced implicitly in scope and depth requirements | Could be more explicit |
| Course identity fields (CA §10) | Course template §1 has all 20 required fields | None — covered |
| 7 lifecycle statuses (CA §2.4) | Course template §1 "Version and status" with distinction note | None — covered |
| Semantic versioning (CA §2.4) | Course template §1 "MAJOR.MINOR.PATCH" with format illustration | None — covered |
| Prerequisite justification (CA §5) | Course template §3 has 5 subsections with tables | None — covered |
| Credit/workload model (CA §6) | Course template §1 "Notional workload" with breakdown | None — covered |
| Lab/project requirements (CA §8) | Lab and project templates have all required elements | None — covered |
| Relationship types (CA §9) | Course template §13 uses the 4 relationship types | None — covered |
| 14-section course structure (CGS Part 1 §2) | Course template has exactly 14 sections | None — covered |
| Session 10 functions (CGS Part 2 §3.4) | Unit template §5.1 lists all 10 | None — covered |
| 4 assessment functions (CGS Part 2 §4) | Course §10.1 and Unit §7 list all 4 | None — covered |
| 7 depth dimensions (CGS Part 3 §6) | Course template §6.4 has all 7 | None — covered |
| 5 QA audits (CGS Part 6 §12) | Course template §14.4 has all 5 with PASS/FAIL/NEEDS REVIEW | None — covered |
| Self-marking rule (standing constraints) | All templates state "AI must not grade" | None — covered |
| FOSS-only resources (standing constraints) | Course template §11 states "free and open-source" | None — covered |
| No mains voltage (standing constraints) | Lab template §5.2 states "No mains-voltage activities" | None — covered |
| No clock arithmetic (standing constraints) | Course template §7 says "Use units, sessions and concrete outputs, not fixed-minute targets" | None — covered |

**Conformance verdict:** The templates fully implement all governing requirements. No gaps found. The issues are in usability, agent-friendliness, and web-readiness — not in academic conformance.

---

## 5. Recommendations (revised and prioritized)

### Tier 1: Agent generation (highest impact)

| # | Action | Rationale | Research basis |
|---|---|---|---|
| 1 | Add YAML front matter to all 5 templates | Machine-readable metadata for agents and web rendering | Vercel: "Rich frontmatter for accurate citations" |
| 2 | Standardize N/A convention: `N/A — [reason]` in every field, stated once at top | Reduces agent ambiguity | Glean: "State constraints and defaults directly" |
| 3 | Add "Filling order" section at top: "Fill sections 1→N. Do not skip; use N/A if inapplicable." | Prevents agents from filling out of order | mdkit: "Do not add sections. Do not change heading levels." |
| 4 | Resolve all cross-references to file paths: "governance/02-course-generation-standard.md §4" instead of "Part 2, §4" | Agents can load specific sections | Vercel: "Put required values in page content" |
| 5 | Add "Unknown information" rule: "If a value cannot be determined, write `UNKNOWN — [what is needed]`. Do not invent." | Prevents agents from fabricating data | Lab template already says "Do not invent supplier, price or availability" |
| 6 | Reduce section count by extracting author-facing content to a separate audit appendix | Brings templates closer to 5–6 section sweet spot | Ludwig: "Beyond 5–6 sections, templates become busywork" |
| 7 | Specify default rubric bands (4: Excellent/Good/Satisfactory/Unsatisfactory) with option to adjust | Prevents inconsistent band counts | UMPI: "Exemplary, Proficient, Developing, Emerging" |

### Tier 2: Learner use

| # | Action | Rationale | Research basis |
|---|---|---|---|
| 8 | Add "Getting started" preamble (2–3 sentences) to each template | Tells learners what to read first | QM standard 1.1: "Instructions make clear how to get started" |
| 9 | Separate author-facing from learner-facing sections with clear headings | Improves navigability | Home Office: "Prioritise key information, then nice to have" |
| 10 | Move "acceptance check" to top as summary | Makes success criteria visible immediately | Home Office: "Front-load your sentences" |
| 11 | Add cross-links between related templates | Helps learners navigate between course/unit/lab/assessment | MIT OCW: content-type navigation |
| 12 | Consider web UI checkboxes for progress tracking (not print) | Helps self-directed learners track progress | UMPI: "Rubrics guide students in understanding how to achieve competency" |

### Tier 3: Web migration

| # | Action | Rationale | Research basis |
|---|---|---|---|
| 13 | Split long templates into sub-pages if published | 14 sections as one page is too long | Home Office: "Break information into smaller chunks" |
| 14 | Use admonition blocks for safety warnings and answer keys | Makes them collapsible on the web | Zensical supports `admonition` extension |
| 15 | Add responsive CSS for wide tables (5+ columns) | Prevents horizontal scrolling on mobile | Open edX mobile: "Keep display names concise" |
| 16 | Add YAML front matter with title, description, canonical_source | Web rendering needs metadata | Vercel: "Rich frontmatter for accurate citations" |
| 17 | Publish as "Standards and reference" section only after higher-priority editions | Per migration plan §4.4 | Migration plan: "templates/* | Optional authoring-reference; lower priority" |
| 18 | Add "Public edition" header consistent with existing editions | Consistency with published pages | Existing editions (academic-framework.md, curriculum-architecture.md) use this pattern |

### Tier 4: Structural improvements (longer term)

| # | Action | Rationale |
|---|---|---|
| 19 | Decompose course template into 3 files: core spec (§§1–7), assessment (§§8–10), audit (§§11–14) | Reduces monolithic length; mirrors MIT OCW's content-type organization |
| 20 | Add "core vs. extended" markers to each section | Agents know which sections are essential vs. optional depth |
| 21 | Create a "template usage guide" document explaining how to fill in each template | Helps both agents and human authors |
| 22 | Add example filled-in template (sanitized) as reference | Helps agents understand expected output quality |

---

## 6. What the templates do well (preserve these)

1. **Outcome-driven structure.** Every section maps to learning outcomes. This is the single most important quality and must be preserved.
2. **Self-marking emphasis.** All templates state "AI must not grade" and provide self-check material. This is a core programme principle.
3. **Reproducibility requirements.** Lab and assessment templates require reproducible procedures and verification records. This is excellent.
4. **Physical vs. simulated distinction.** Lab template clearly distinguishes measured/simulated/calculated/inferred results. This prevents a common error.
5. **"Format illustration only" notes.** These prevent agents from copying example content. Good pattern — extend to more sections.
6. **"Do not invent" constraints.** Lab template says "Do not invent supplier, price or availability information." This should be generalized to all templates.
7. **Traceability.** Project template's REQ → TEST → EVID → LO traceability chain is excellent. Should be standardized across all templates.
8. **Safety section.** Lab template's hazard table with operating limits and stop conditions is thorough and appropriate.
9. **Rubric requirement.** Project and assessment templates require criterion-by-criterion, band-by-band descriptors. This is essential for self-marking.
10. **Status distinction.** Course template clearly distinguishes requirement status from lifecycle status. This prevents a common confusion.

---

## 7. Conclusion

The templates are academically sound and fully conform to all governing requirements. Their primary weaknesses are:

1. **Usability:** Too long, mixed audiences, no "getting started" guidance, wide tables.
2. **Agent-friendliness:** No machine-readable structure, scattered N/A rules, prose cross-references, excessive section count.
3. **Web-readiness:** Monolithic, internal references, no front matter, wide tables.

These are all fixable without changing the academic content. The recommended approach is:

1. **Short-term:** Add YAML front matter, standardize N/A convention, add filling order, resolve cross-references. (Tier 1, items 1–5)
2. **Medium-term:** Separate author/learner content, add "getting started" preambles, move acceptance checks to top. (Tier 2, items 8–12)
3. **Long-term:** Decompose into smaller files, publish as "standards reference" section. (Tiers 3–4)

No template content should be changed without programme-owner approval, as all five are marked "Approved 2026-12-03 — Prompt 5." Any changes should follow the revision procedure in the Curriculum Bible §11. The templates should be reviewed against this analysis before the next course-generation cycle begins.