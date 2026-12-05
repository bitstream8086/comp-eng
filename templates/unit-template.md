# Learning unit template

**Template status:** Draft — v2.0.0; awaiting programme-owner approval for restructure. v1.0.0 was approved 2026-12-03 — Prompt 5. Not executable until approved.  
**Template revision:** 2.0.0  
**Governing authority:** governance/02-course-generation-standard.md, especially §§3–4; governance/01-curriculum-architecture.md.  
**Use:** One record per learning unit. The unit is a coherent component of one course, not a calendar week, term, course stage or additional course. Replace every bracketed instruction. Use the exact course identifiers and Version and status value from the parent course.

<!-- FRONT MATTER SCHEMA — the filled instance MUST begin with this YAML block:

---
title: <string>
description: <string, 1-2 sentences>
canonical_source: <repository path>
status: <lifecycle status>
version: <MAJOR.MINOR.PATCH>
nav_order: <integer>
layer_visibility:
  learner: [<sections rendered to learner>]
  authoring: [<sections rendered only under /admin>]
---

The block above is required. Instances without it fail validation.
-->

<!-- GLOBAL RULES (apply to every field in this template):
1. FILL ORDER: outcomes -> scope -> assessment -> identity -> resources -> QA. Do not fill section 1 before sections 4 and 10 exist.
2. UNKNOWN FACTS: write [UNKNOWN: what is missing] and stop. Do not invent, do not paraphrase the instruction.
3. NO ADDITIONS: do not add sections not listed. Do not add a summary, conclusion or notes section.
4. PREFER REFERENCES: for session instruction, reference existing resources (videos, textbook chapters, problem sets, standards) by Resource ID. Generate original prose only when no suitable reference exists. Step-by-step guidance pointing to real materials is preferred over generated explanations.
5. N/A CONVENTION: if a field is inapplicable, write N/A — [reason]. Do not leave blank. Where a section specifies its own convention (e.g. "No programme prerequisites"), follow it. Otherwise, use this global convention.
-->

---

<!-- layer: learner -->

## Module overview

[REQUIRED: this is the opening screen of the module. Consolidate outcomes, session list with titles, assessment summary, and a "begin session 1" pointer. (3-6 sentences)]

**Note:** §1 Unit identity is declared in the Authoring appendix (section A.1) below, because it is authoring metadata. This module overview references it by summary.

**What this module is for:** [REQUIRED: 1-2 sentences]  
**Sessions in this module:** [REQUIRED: list session IDs and titles]  
**Assessment:** [REQUIRED: assessment ID and summary, or "No formal assessment in this unit"]  
**Begin here:** [REQUIRED: URL pointer to first session, e.g. /courses/CPE-101/units/U01#session-U01-S01]

---

<!-- layer: learner -->

## 2. Purpose and course-outcome alignment

### 2.1 Unit purpose
[REQUIRED: explain why this unit exists, what coherent body of learning it develops and how it contributes to the course purpose. (2-4 sentences)]

### 2.2 Unit learning outcomes
[REQUIRED: define observable unit-level performances. Assign stable IDs in the form Uxx-LO-01.]

| Unit outcome ID | Measurable learner performance | Course outcome ID(s) supported | Evidence form |
|---|---|---|---|
| U01-LO-01 | [Performance using an assessable verb] (1 sentence) | [LO-IDs from parent course] | [Response, artefact, analysis or other evidence] |
| [Next Uxx-LO-ID] | [Add one row per outcome; do not reuse IDs] | [LO-IDs] | [Evidence] |

### 2.3 Alignment check
[REQUIRED: explain how each unit outcome contributes to one or more parent course outcomes. Do not create a unit outcome that falls outside the approved course scope. (2-4 sentences)]

<!-- Format illustration only: U01-LO-01 → LO-02. This shows the mapping format; it is not a prescribed outcome. -->

---

<!-- layer: learner -->

## 3. Scope, topics and boundaries

### 3.1 Included topics
[REQUIRED: list ordered topics and subtopics taught in this unit. (3-6 bullets)]

### 3.2 Boundaries and exclusions
[REQUIRED: state what this unit does not teach and where deferred material is handled, if known. (2-4 bullets)]

### 3.3 Scope alignment
[REQUIRED: map the topics to the parent course Scope and Syllabus. Each topic must serve a unit/course outcome or be a necessary foundation. (2-4 sentences)]

---

<!-- layer: learner -->

## 4. Entry knowledge and dependencies

### 4.1 Required entry knowledge
[REQUIRED: identify the exact knowledge or skill needed before starting this unit. For the first unit, reference the parent course's programme prerequisites or self-study readiness route. For later units, reference earlier unit/session outcomes.]

| Entry knowledge | Source (course prerequisite or earlier unit/session) | Dependent unit outcome(s) | Readiness evidence |
|---|---|---|---|
| [Knowledge] (1 sentence) | [Course prerequisite / Uxx / Sxx] | [Unit outcome IDs] | [Diagnostic or prior evidence] |

### 4.2 Entry assessment
[REQUIRED: identify the diagnostic assessment ID and what it tests, or state "No separate entry assessment" with the justification required by governance/02-course-generation-standard.md Part 2, §4.1. It checks readiness, not mastery of this unit's new content. (1-3 sentences)]

### 4.3 Recovery route
[REQUIRED: identify the earlier instruction or readiness material used when a gap is found. Do not turn recommended preparation into a hidden prerequisite. (1-3 sentences)]

---

<!-- layer: learner -->

## 5. Ordered learning sessions

List sessions in the order the learner studies them. Session IDs use the form Uxx-Syy and remain stable within the course version. Do not impose session durations.

| Session ID | Session title | Learning objective/outcome IDs | Prerequisite reminder | Instructional content/material reference | Required resources |
|---|---|---|---|---|---|
| U01-S01 | [Title] | [Objective and Uxx-LO IDs] | [Prior knowledge] | [Instruction reference] | [RES-IDs] |

### 5.1 Session content

For each session, write the actual learner-facing content below. This is the content the generator renders on the session page. Do not use location references — write the content inline.

#### Session Uxx-Syy: [title]

**Navigation:**
- **previous_session:** [URL pointer to previous session, e.g. /courses/CPE-101/units/U01#session-U01-S01, or "None — first session" with reason]
- **next_session:** [URL pointer to next session, e.g. /courses/CPE-101/units/U01#session-U01-S03, or "None — last session" with reason]

**In this session you will:** [REQUIRED: 2-3 sentences stating what the learner will learn and be able to do]

**Step-by-step instructions:** [REQUIRED: numbered steps the learner follows. Each step references a real resource by Resource ID (video, textbook chapter/section, problem set, standard, or interactive tool). Format: "1. Watch [RES-XX] §3.2 (video, 12 min). 2. Read [RES-YY] pp. 45-52. 3. Attempt [RES-ZZ] problem set Q1-Q5. 4. Check your answers against [RES-WW]." Generate original prose only when no suitable reference exists — and flag it as [GENERATED: no reference found for this step].]

**Worked examples:** [REQUIRED: at least one annotated example. Prefer a worked example from a referenced textbook or video (cite RES-ID and location). Write inline only if no referenced example exists.]

**Practice exercises:** [REQUIRED: guided and independent practice activities. Prefer referencing an existing problem set (cite RES-ID). Write inline problems only when no suitable reference exists.]

**Feedback/answers:** [REQUIRED: worked solution, explanation, answer key, rubric or reproducible test result. Prefer referencing an existing solution (cite RES-ID). Write inline answers only when no referenced solution exists. Answers in a `!!! note` admonition.]

**You're ready to move on when:** [REQUIRED: readiness gate — what the learner should be able to do or produce. (1-2 sentences)]

### 5.2 Required session-function coverage checklist

Every session must address all ten instructional functions in governance/02-course-generation-standard.md Part 2, §3.4. These are functions, not ten separate media files. One item may fulfil multiple functions only when each function remains identifiable. The checklist below verifies coverage — it does not replace the session content in §5.1.

For each session, complete the following record:

**Session ID and title:** [REQUIRED: Uxx-Syy and title]

1. **Learning objectives:** [Specific measurable objectives mapped to unit/course outcomes.]
2. **Prerequisite reminder:** [Relevant entry knowledge or earlier session/unit reference; distinguish reminder from prerequisite.]
3. **Instructional content:** [Covered in §5.1 instructional prose — confirm or note deviation.]
4. **Lecture or equivalent:** [Video, narrated explanation, text-led lesson, derivation, demonstration or guided walkthrough.]
5. **Notes:** [Written review material; identify when complete text-led instruction also fulfils this function.]
6. **Worked examples:** [Covered in §5.1 worked examples — confirm or note deviation.]
7. **Guided practice:** [Activity with prompts, hints, staged guidance or partially worked path.]
8. **Independent practice:** [Activity attempted without step-by-step guidance and resulting evidence.]
9. **Feedback:** [Covered in §5.1 feedback/answers — confirm or note deviation.]
10. **Further reading:** [Required or supplementary resources, with matching Resource IDs and labels.]

For any function marked Not applicable, state the subject-specific reason and identify an equivalent function or explain why the function is unnecessary for the session objectives. Do not leave a function blank.

---

<!-- layer: learner -->

## 6. Unit resources

List only resources used by this unit. The parent course's Resources section remains authoritative for source identity, access conditions, licence and version verification.

| Resource ID | Title | Required or supplementary | Session(s) using it | Purpose | Parent-course resource reference |
|---|---|---|---|---|---|
| RES-01 | [Exact title] | [Required/Supplementary] | [Session IDs] | [Purpose] (1 sentence) | [§11 entry] |

---

<!-- layer: learner -->

## 7. Unit assessment structure

Identify the applicable assessment instances and maintain the four distinct functions from governance/02-course-generation-standard.md Part 2, §4.

| Function | Assessment ID(s) | When used | Unit outcome ID(s) | Evidence produced | Feedback/self-check | Not applicable reason, if any |
|---|---|---|---|---|---|---|
| Entry assessment | [A-IDs or reasoned N/A] | [Before main learning] | [Readiness dependencies, not new outcome achievement] | [Diagnostic response] | [Answer/criteria/readiness route] | [Required if N/A] |
| Formative assessment | [A-IDs or reasoned N/A] | [During learning] | [Developing unit outcomes] | [Attempt/output] | [Feedback method] | [Required if N/A] |
| Unit assessment | [A-IDs] | [After instruction and practice] | [Unit outcomes assessed] | [Retained response/artefact] | [Self-marking solution/criteria] | [Explain only if genuinely inapplicable] |

The Unit assessment must check the unit's stated outcomes. The learner retains the required response or artefact and checks it against supplied evidence, criteria or solutions. AI must not grade the work or assign marks.

---

<!-- layer: learner -->

## 8. Cumulative assessment integration

### 8.1 Cumulative checkpoint
[REQUIRED: identify each course-level cumulative checkpoint that includes learning from this unit. A cumulative checkpoint for a multi-unit course must follow study of at least two distinct units.]

| Cumulative assessment ID | Checkpoint position | Other unit IDs included | Course outcome IDs sampled | Evidence |
|---|---|---|---|---|
| [A-ID] | [After which unit(s)] | [At least one other U-ID for multi-unit courses] | [LO-IDs] | [Integrated response or artefact] |

### 8.2 Single-unit exception
[For a course with only one justified learning unit, state why cross-unit cumulative assessment is Not applicable. Identify how the final assessment samples the whole unit, including at least one task drawing on the first session's material. Do not label a within-unit test as cumulative.]

### 8.3 Coverage check
[REQUIRED: show that this unit's learning is included in the required cumulative checkpoints, or state the justified single-unit exception. (1-2 sentences)]

---

<!-- layer: learner -->

## 9. Progress evidence and unit completion

### 9.1 Evidence retained
[REQUIRED: list the evidence the learner retains to demonstrate each unit outcome: solutions, code, tests, design records, lab records, reports or other relevant artefacts. (3-6 bullets)]

### 9.2 Self-check
[REQUIRED: identify the solution, feedback, rubric, criteria or reproducible test that allows the learner to determine what is correct and what requires further work. (2-4 sentences)]

### 9.3 Unit completion record
[REQUIRED: state the observable evidence showing that the unit's outcomes have been demonstrated. Do not invent a numeric pass threshold or rely on task attendance. (2-4 sentences)]

### 9.4 Unmet outcomes and recovery
[REQUIRED: identify the relevant session, practice or diagnostic route to revisit when evidence is incomplete. State what evidence is needed before dependent learning proceeds. (2-4 sentences)]

---

<!-- layer: authoring -->

## Authoring appendix

The sections below are authoring and governance metadata. They are not rendered on the learner-facing site unless explicitly included under `/admin`.

**Note:** Unit identity fields (ID, title, version, status, position) are declared in the Shared record above rather than in a separate §1, because they are authoring metadata. The learner-facing Module overview references them by summary.

---

<!-- layer: authoring -->

## Shared record and hierarchy

**Course code:** [REQUIRED: parent course code]  
**Course title:** [REQUIRED: exact parent course title]  
**Version and status:** [REQUIRED: same semantic version and lifecycle status as the parent course]  
**Unit ID:** [REQUIRED: stable identifier, e.g. U01]  
**Unit title:** [REQUIRED: concise title]  
**Position in course:** [REQUIRED: sequence position and relevant predecessor/successor unit IDs]

**Navigation pointers:**  
- **previous_unit:** [URL pointer to previous unit, or "None — first unit" with reason]  
- **next_unit:** [URL pointer to next unit, or "None — last unit" with reason]  
- **start_here:** [URL pointer to first session, e.g. /courses/CPE-101/units/U01#session-U01-S01]  
- **end_of_unit:** [URL pointer to next assessment or unit after this unit completes]

**Session URLs.** All sessions in this unit render as anchors on the unit page. Session pointers use the form `/courses/[course]/units/[unit]#session-[session-id]`. The `next_session` and `previous_session` pointers in §5.1 use the same form. If a future restructure splits sessions into separate pages, the pointer schema must be updated and all existing pointers migrated.

Formal hierarchy: **Course → Learning unit → Learning session**. A laboratory, project or assessment is a practical or assessment component attached to the course or a unit; it is not a fourth learning-hierarchy level.

---

<!-- layer: governance -->

## Unit consistency check

Unit ID and Session IDs must match the parent course's Syllabus, Learning plan, Instruction, Practice and Assessment references. All linked assessments and resources must resolve to the parent course records. The Unit must use the same Version and status value as the parent course package.

---

<!-- Format illustration only: U01-LO-01 → LO-02. This shows the mapping format; it is not a prescribed outcome. -->