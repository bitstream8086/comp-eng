# Course specification template

**Template status:** Draft — v2.0.0; awaiting programme-owner approval for restructure. v1.0.0 was approved 2026-12-03 — Prompt 5. Not executable until approved.  
**Template revision:** 2.0.0  
**Governing authority:** governance/00-academic-framework.md; governance/01-curriculum-architecture.md; governance/02-course-generation-standard.md.  
**Use:** One file per course. Replace every bracketed instruction with course-specific information. Do not leave an unexplained blank, guessed value or generic "to be completed" note. If a field is genuinely inapplicable, use the standard's explicit Not applicable rule and give the reason and consequence.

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

## Welcome

This is the learner-facing entry page. It merges the former homepage and welcome into a single page.

[REQUIRED: first-person introduction to the course. State what the course covers, how it is organised, and what the learner will be able to do at the end. Include the expected path (which sections to read first), and an explicit "start here" pointer to the first session. State the course's scope in bounded-output terms: number of units, number of sessions, number of assessments, and number of practical/artefact deliverables. Do not state a time estimate of any form (no "60 hours," "3 weeks," "about a month").]

**Course title:** [REQUIRED: exact title from A.1 Identity]  
**Course code and level:** [REQUIRED: code and level from A.1 Identity]  
**Course description:** [REQUIRED: concise summary from §2 Description] (1-3 sentences)  
**Prerequisites:** [REQUIRED: concise summary from A.2 Prerequisites] (1-2 sentences)  
**Learning objectives:** see §4 Learning outcomes  
**Structure overview:** [REQUIRED: ordered units and session route from §6 Syllabus and §7 Learning plan]  
**Resources:** [REQUIRED: link or route to §11 Resources]  
**Assessment overview:** [REQUIRED: Entry, Formative, Unit and Cumulative functions plus course assessments from §10 Assessment]  
**Study instructions:** [REQUIRED: how to use sessions, practice and feedback from §§7-9] (2-4 sentences)  
**Completion requirements:** [REQUIRED: concise statement from §12 Completion] (1-2 sentences)  
**Start here:** [REQUIRED: URL pointer to first session, e.g. /courses/CPE-101/units/U01#session-U01-S01]  
**Scope:** [REQUIRED: e.g. "This course is six units, eighteen sessions, four assessments, and two artefacts."]

---

<!-- layer: learner -->

## Course map

[REQUIRED: declare the linear learning sequence as a structured list of pointers. This is what the generator uses to build the sidebar and "Next" buttons. Place assessments explicitly in the sequence. Sessions render as anchors on the unit page (see Session URLs note below).]

```yaml
course_map:
  - page: welcome
    next: /courses/[course]/units/U01
  - unit: U01
    sessions:
      - /courses/[course]/units/U01#session-U01-S01
      - /courses/[course]/units/U01#session-U01-S02
    next: /courses/[course]/assessments/A-01
  - assessment: A-01
    next: /courses/[course]/units/U02
  - unit: U02
    sessions:
      - /courses/[course]/units/U02#session-U02-S01
    next: /courses/[course]/assessments/A-02
  - assessment: A-02
    next: /courses/[course]/completion
  - page: completion
```

**Session URLs.** All sessions in a unit render as anchors on the unit page. Session pointers use the form `/courses/[course]/units/[unit]#session-[session-id]`. If a future restructure splits sessions into separate pages, the pointer schema must be updated and all existing pointers migrated.

**Note:** §1 Identity and §3 Prerequisites are declared in the Authoring appendix (sections A.1 and A.2) below, because they are authoring metadata. The learner-facing Welcome section references them by summary.

[REQUIRED: replace the template above with the actual course sequence. Every pointer must resolve to an existing page.]

---

<!-- layer: learner -->

## 2. Description

### 2.1 Overview
[REQUIRED: describe the subject and the central learning purpose in a concise paragraph. (2-4 sentences)]

<!-- layer: authoring -->
### 2.2 Programme purpose
[REQUIRED: identify the graduate capability or domain contribution and why this course is needed. Refer to the approved curriculum justification. (2-4 sentences)]

<!-- layer: learner -->
### 2.3 Intended learner
[REQUIRED: describe the learner profile using the validated prerequisites and readiness assumptions. Do not assume unstated knowledge. (2-4 sentences)]

<!-- layer: authoring -->
### 2.4 Role in the programme
[REQUIRED: explain the course's role in the relevant stream(s), domain(s) and prerequisite progression. Do not assign it to a calendar year or stage unless an approved programme record does so. (2-4 sentences)]

---

<!-- layer: learner -->

## 4. Learning outcomes

Every outcome must describe observable learner performance, fit the declared academic level and be taught and assessed. Preserve stable outcome IDs throughout all unit, assessment and validation records.

| Outcome ID | Measurable learning outcome | Conditions or constraints | Graduate capability/domain contribution |
|---|---|---|---|
| LO-01 | [REQUIRED: learner performance using an assessable verb] (1 sentence) | [Relevant conditions, assumptions or limits] | [GC-ID and domain] |
| [Next LO-ID] | [Add one row per outcome; do not reuse IDs] | [Conditions] | [Mapping] |

**Outcome design check:** Each statement must say what the learner can demonstrate. Do not use a topic name, "understand", "know" or "learn" as the entire outcome. Include the relevant method, quality, constraint or evidence where needed.

---

<!-- layer: learner -->

## 5. Scope

### 5.1 Included content
[REQUIRED: list the subject matter needed to achieve the approved outcomes, with intended depth. (3-6 bullets)]

### 5.2 Excluded or deferred content
[REQUIRED: state relevant boundaries so the course is not interpreted as promising broader coverage. (2-4 bullets)]

### 5.3 Assumptions and limits
[REQUIRED: declare mathematical, scientific, technical, environmental or resource assumptions that affect validity. (2-4 bullets)]

### 5.4 Scope-to-outcome check
[REQUIRED: explain how included content supports outcomes and why important exclusions do not prevent their achievement. (2-4 sentences)]

---

<!-- layer: learner -->

## 6. Syllabus

### 6.1 Unit sequence
[REQUIRED: list every learning unit in prerequisite-driven order. Unit IDs must remain stable.]

| Unit ID | Unit title | Purpose and coverage | Course outcome IDs developed | Entry dependencies |
|---|---|---|---|---|
| U01 | [Title] | [Purpose and topics] (1-2 sentences) | [LO-IDs] | [Course prerequisite or earlier unit IDs] |
| [Next Unit ID] | [Repeat as required] | [Purpose and topics] | [LO-IDs] | [Dependencies] |

### 6.2 Detailed topics and subtopics
[REQUIRED: give the ordered topic and subtopic coverage for each unit. Every topic must support a course outcome or be a necessary foundation. (1-3 sentences per unit)]

### 6.3 Unit-to-outcome coverage
[REQUIRED: ensure every course outcome appears in at least one unit and no unit depends on undeclared knowledge. (1-2 sentences)]

### 6.4 Academic depth-coverage record
Complete one row for each of the seven dimensions in governance/02-course-generation-standard.md Part 3, §6. Identify where the depth is taught, the outcome it supports and the assessment evidence that checks it.

| Depth dimension | Unit/session location | Outcome ID(s) | Assessment ID(s) | Applicability and justification |
|---|---|---|---|---|
| Definitions and foundational concepts | [Location] | [LO-IDs] | [A-IDs] | [Applicable / reasoned N/A] |
| Underlying principles | [Location] | [LO-IDs] | [A-IDs] | [Applicability] |
| Mathematical/theoretical derivations where relevant | [Location] | [LO-IDs] | [A-IDs] | [Applicability; if N/A, disciplinary reason and replacement reasoning] |
| Worked applications | [Location] | [LO-IDs] | [A-IDs] | [Applicability] |
| Limitations and assumptions | [Location] | [LO-IDs] | [A-IDs] | [Applicability] |
| Connections to other disciplines | [Location] | [LO-IDs] | [A-IDs] | [Applicability] |
| Advanced applications appropriate to level | [Location] | [LO-IDs] | [A-IDs] | [Applicability] |

A Not applicable decision must give the disciplinary reason, identify the substitute form of reasoning, and explain how the capability is still developed. Do not leave a row blank.

### 6.5 Required and supplementary readings
[REQUIRED: identify readings by Resource ID from §11 and label each Required or Supplementary. Required reading must not be omitted from §11. (1-2 sentences)]

---

<!-- layer: learner -->

## 7. Learning plan

Describe the ordered learner route. Use units, sessions and concrete outputs, not fixed-minute targets or an imposed daily timetable.

| Sequence | Unit/session reference | Required learner action | Expected output/evidence | Next dependency or check |
|---|---|---|---|---|
| [Order] | [Uxx/Sxx] | [Action] (1-2 sentences) | [Output] | [Next step/readiness check] |

### 7.1 Assessment checkpoints
[REQUIRED: place Entry, Formative, Unit and Cumulative assessment instances in the learning sequence. Cumulative checkpoints must follow at least two units, except for the justified single-unit N/A case. (1-3 sentences)]

### 7.2 Progression and recovery
[REQUIRED: state what evidence allows the learner to proceed, what a gap means, and which instruction/practice route addresses it. Do not invent a grade threshold. (2-4 sentences)]

---

<!-- layer: learner -->

## 8. Instruction

### 8.1 Instructional package
[REQUIRED: describe how the approved syllabus is taught through complete independent-study material. Prefer referencing existing resources (videos, textbook chapters, problem sets, standards) by Resource ID. Identify the instructional media and explain how each is used. Generate original prose only when no suitable reference exists. (2-4 sentences)]

### 8.2 Session inventory
[REQUIRED: list all sessions under their parent unit. The detailed session specification belongs in the unit record.]

| Session ID | Parent Unit ID | Session title | Objective/outcome IDs | Instruction format | Required resources |
|---|---|---|---|---|---|
| U01-S01 | U01 | [Title] | [LO-IDs] | [Format] | [RES-IDs] |

### 8.3 Session-function compliance
Every session must address the ten functions in governance/02-course-generation-standard.md Part 2, §3.4: learning objectives, prerequisite reminder, instructional content, lecture or equivalent, notes, worked examples, guided practice, independent practice, feedback and further reading. A function may be combined with another only when both are clearly identifiable. Any Not applicable decision must state a subject-specific reason and an equivalent or justification.

### 8.4 Adequacy of instruction
[REQUIRED: show that the course package itself provides the explanations, definitions, assumptions, reasoning, demonstrations and limitations needed for the outcomes. Where original prose is generated (because no reference exists), it must be flagged [GENERATED]. A resource link alone is not instruction — but a step-by-step guide pointing to real resources with clear "what to do with each" instructions is. (2-4 sentences)]

---

<!-- layer: learner -->

## 9. Practice

### 9.1 Guided practice
[REQUIRED: identify activities with prompts, hints, staged guidance or partially worked paths. (2-4 sentences)]

### 9.2 Independent practice
[REQUIRED: identify activities attempted without step-by-step guidance and the evidence retained. (2-4 sentences)]

### 9.3 Self-check and feedback
[REQUIRED: identify the matching solution, explanation, answer key, rubric, criteria, test cases or reproducible outputs. (2-4 sentences)]

### 9.4 Practice/assessment distinction
[REQUIRED: label practice as ungraded unless explicitly designated as a scored assessment. Cross-reference §10 for formal assessment. (1-2 sentences)]

---

<!-- layer: learner -->

## 10. Assessment

### 10.1 Unit assessment functions
Record the four distinct functions required by governance/02-course-generation-standard.md Part 2, §4.

| Function | Assessment ID(s) | Placement | Knowledge/outcomes checked | Evidence and feedback | Not applicable reason, if any |
|---|---|---|---|---|---|
| Entry assessment | [A-IDs] | [Before unit] | [Readiness knowledge] | [Diagnostic and self-check] | [Reasoned N/A] |
| Formative assessment | [A-IDs] | [During learning] | [Developing understanding] | [Feedback method] | [Reasoned N/A] |
| Unit assessment | [A-IDs] | [After unit learning] | [Unit outcome IDs] | [Evidence/self-check] | [Reasoned N/A] |
| Cumulative assessment | [A-IDs] | [After at least two units] | [Multiple unit/outcome IDs] | [Integrated evidence/self-check] | [Single-unit rationale, if applicable] |

### 10.2 Course-level assessment register
[REQUIRED: create one entry per assessment instrument and retain its Assessment ID across the course, unit, laboratory, project and assessment files.]

| Assessment ID | Title/form | Outcome ID(s) | Unit ID(s) | Evidence/artefact | Maximum marks | Allocation/weighting | Answer key/rubric reference |
|---|---|---|---|---|---|---|---|
| A-01 | [Form and title] | [LO-IDs] | [U-IDs or course-level] | [Evidence] | [Marks or ungraded] | [Allocation] | [Reference] |

### 10.3 Assessment validity and self-marking
[REQUIRED: verify both directions of outcome mapping; specify marks before attempts; provide reasoning in answer keys or explicit criteria; state how the learner checks work without an instructor or AI grader. (2-4 sentences)]

### 10.4 Practical assessment and project references
[REQUIRED where applicable: cite the Laboratory, Project and Assessment IDs and the canonical template records. A laboratory/experimental assessment must be reproducible; every major project must have defined deliverables and a rubric with criterion-specific descriptors in every performance band. (1-3 sentences)]

### 10.5 Final assessment coverage
[REQUIRED: demonstrate whole-course sampling. For a multi-unit course, include material from across the course and at least one task drawing on earlier-unit learning. For a justified single-unit course, state the governance/02-course-generation-standard.md Part 2, §3.3/§4.4 rationale and include a final task drawing on the first session. (2-4 sentences)]

---

<!-- layer: learner -->

## 11. Resources

Every required resource must be real, verified, free to access and fit for its stated use. Required software must be free and open-source. No paid subscription, purchase, Windows-only dependency or unavailable instructor support may be required.

| Resource ID | Title and creator/provider | Type | Required or supplementary | Purpose and linked unit/session/outcome | Exact URL or acquisition route | Access conditions/licence | Version/publication date | Verification date |
|---|---|---|---|---|---|---|---|---|
| RES-01 | [Exact title and creator] | [Book/video/software/dataset/standard/etc.] | [Required/Supplementary] | [Purpose and references] | [Exact route] | [Free-access and licence facts] | [Version/date] | [Date checked] |

### 11.1 Software and tools
[REQUIRED: identify operating-system compatibility, versions and installation/use instructions where relevant. Do not rely on paid or Windows-only tools. (2-4 sentences)]

### 11.2 Equipment and physical resources
[Where applicable: list required equipment, availability, safe operating limits and budget implications. State a valid alternative and which outcomes remain unverified if equipment is unavailable. (2-4 sentences)]

### 11.3 Resource-balance note
[If there is a material deviation from the preferred approximately 60% video / 40% text balance, explain it here and record the deviation in A.4 Quality control. (1-2 sentences)]

---

<!-- layer: learner -->

## 12. Completion

### 12.1 Required evidence
[REQUIRED: list the learning, assessment and practical/project evidence that must exist for completion. (3-6 bullets)]

### 12.2 Outcome completion record
[REQUIRED: state how the learner determines which outcomes have been demonstrated and which remain unmet. Reference outcome IDs and evidence; do not invent a universal grade threshold. (2-4 sentences)]

### 12.3 Remediation
[REQUIRED: state which instruction, practice or reassessment route applies when evidence does not demonstrate an outcome, consistent with the approved assessment rules. (2-4 sentences)]

---

<!-- layer: learner -->

## Completion

[REQUIRED: summary of what the learner can now do (mapped to course outcomes), evidence they should have produced, and next steps (next course, portfolio entry, or congratulations). (3-6 sentences)]

**What you can now do:** [REQUIRED: one bullet per course outcome, restated in learner-facing language]  
**Evidence produced:** [REQUIRED: list of artefacts the learner should have]  
**Next steps:** [REQUIRED: next course code, portfolio entry instruction, or "you have completed the CE foundation sequence"]

---

<!-- layer: authoring -->

## Authoring appendix

**Note:** §1 Identity and §3 Prerequisites are declared here (sections A.1 and A.2) rather than in the learner flow above, because they are authoring metadata. The learner-facing Welcome section references them by summary.

The sections below are authoring and governance metadata. They are not rendered on the learner-facing site unless explicitly included under `/admin`.

---

<!-- layer: authoring -->

## A.1 Identity

Declare the complete course record here. This is the authoritative source for course identity, classification, workload and version/status metadata.

| Field | Required value |
|---|---|
| **Course code** | [REQUIRED: permanent DOMAIN-LNN identifier] |
| **Title** | [REQUIRED: precise course title] |
| **Primary domain** | [REQUIRED: exactly one approved domain code and name] |
| **Secondary domains** | [List approved secondary domains, or "None"] |
| **Stream tags** | [List CE, Q, CP and/or LANG where applicable, or "None"] |
| **Level** | [REQUIRED: 100, 200, 300, 400 or approved optional 500] |
| **Requirement status** | [REQUIRED: exactly one — Required, Elective or Optional] |
| **Instructional character** | [REQUIRED: one or more approved values; identify central and supplementary characters] |
| **Delivery format** | [REQUIRED: one or more approved delivery formats] |
| **Credits** | [Whole-number internal credits, or "Not credit-bearing" with reason] |
| **Notional workload** | [REQUIRED: total hours and structured, independent and assessment breakdown; include practical/project sub-breakdowns without double-counting] |
| **Programme prerequisites** | [REQUIRED: concise declaration; full authoritative details in §3] |
| **Corequisites** | [REQUIRED: concise declaration; full authoritative details in §3] |
| **External formal prerequisites** | [Exact external requirements with provider and verification date, or "None"] |
| **Self-study readiness** | [Readiness route and diagnostic reference, or "None" with reason] |
| **Recommended preparation** | [Clearly non-mandatory preparation, or "None"] |
| **Learning outcomes** | [Outcome ID range or reference to §4] |
| **Assessment references** | [All Assessment IDs declared in §10; mapping is authoritative there] |
| **Version and status** | [REQUIRED: semantic version MAJOR.MINOR.PATCH / exactly one lifecycle status from governance/01-curriculum-architecture.md §2.4] |

**Status distinction:** Requirement status classifies the course as Required, Elective or Optional. The status paired with Version and status is the lifecycle state: planned, specified, developing, review, approved, active or deprecated. Do not substitute one for the other.

<!-- Format illustration only: Version and status = 0.1.0 / developing. This illustrates the field format, not a course record. -->

---

<!-- layer: authoring -->

## A.2 Prerequisites

This is the authoritative section for all entry dependencies and preparation categories. Connections in A.3 must reference this section rather than restate its content.

### 3.1 Programme prerequisites
[REQUIRED: list each hard dependency.]

| Prerequisite course or knowledge | Knowledge required | Outcome(s) that depend on it | Why the dependency is necessary | Readiness evidence |
|---|---|---|---|---|
| [ID/name or "None"] | [Specific knowledge] | [Outcome IDs] | [Knowledge-dependency rationale] | [Diagnostic or prior evidence] |

If none: state "No programme prerequisites" and explain why no prior knowledge is essential to the outcomes.

### 3.2 Corequisites
[REQUIRED: list each genuinely concurrent dependency and explain the mutual or integrated need.]

| Corequisite | Knowledge/component developed concurrently | Dependent outcome(s) | Why concurrent study is necessary |
|---|---|---|---|
| [ID/name or "None"] | [Knowledge/component] | [Outcome IDs] | [Rationale] |

If none: state "No corequisites" and give the reason.

### 3.3 External formal prerequisites
[REQUIRED: quote or accurately summarise the provider's current official requirement; identify exact offering, official URL and verification date. Distinguish formal prerequisites from recommended background.]

### 3.4 Self-study readiness
[REQUIRED: define the internal diagnostic route for prior learning acquired outside a named prerequisite course. State knowledge tested, diagnostic, minimum evidence, gap-remediation route and what passing does not certify. If none, state "None" with reason.]

### 3.5 Recommended preparation
[REQUIRED: list useful but non-mandatory background. State explicitly that it is not a progression gate. If none, state "None".]

<!-- Format illustration only: [Prerequisite knowledge] -> required by [LO-02] -> checked by [diagnostic ID]. This is the expected trace format, not a prescribed prerequisite. -->

---

<!-- layer: authoring -->

## A.3 Connections

This section records relationships and academic connections. It must not duplicate the authoritative prerequisite declarations in §3.

| Related course code | Relationship type | Knowledge or academic rationale | Programme/external | Authoritative reference |
|---|---|---|---|---|
| [Course code or "None"] | [Prerequisite / Corequisite / Precedes / Related] | [Rationale] | [Programme / External] | [Section 3 or verified official source] |

### 13.1 Domain and stream connections
[REQUIRED: reference the Primary domain, Secondary domains and Stream tags declared in §1. Explain relevant contributions without creating a second metadata declaration. (2-4 sentences)]

### 13.2 Downstream and related learning
[Identify known later dependencies or related capabilities from approved programme records. If the graph or curriculum map does not yet exist, state that the dependency is unresolved; do not invent course relationships. (1-3 sentences)]

---

<!-- layer: governance -->

## A.4 Quality control

### 14.1 Specification completeness and consistency
[REQUIRED: confirm all fourteen sections exist, all required fields are present, identifiers are stable and the homepage is derived from the authoritative specification. (1-2 sentences)]

### 14.2 Academic and instructional validation
[REQUIRED: record checks of prerequisite integrity, outcomes, scope, syllabus, depth coverage, unit/session structure and independent learnability. (2-4 sentences)]

### 14.3 Accuracy and reproducibility
[REQUIRED: record mathematical, numerical, code, source, toolchain, laboratory and project checks as applicable. Do not claim tests or executions that were not performed. (2-4 sentences)]

### 14.4 Five programme QA audits
Record each audit separately using the exact names and result vocabulary in governance/02-course-generation-standard.md Part 6, §12.

| Audit | Result (PASS / FAIL / NEEDS REVIEW) | Reviewer/role | Date | Evidence references | Findings and corrective action |
|---|---|---|---|---|---|
| Academic | [Result] | [Role] | [Date] | [Evidence] | [Findings] |
| Curriculum | [Result] | [Role] | [Date] | [Evidence] | [Findings] |
| Pedagogical | [Result] | [Role] | [Date] | [Evidence] | [Findings] |
| Assessment | [Result] | [Role] | [Date] | [Evidence] | [Findings] |
| Technical | [Result] | [Role] | [Date] | [Evidence] | [Findings] |

**QA gate:** The course can enter approved only when all five audits are PASS, material defects are resolved and the programme owner approves the exact reviewed version. A FAIL returns the course to developing. NEEDS REVIEW prevents approval until the missing evidence or decision is resolved.

### 14.5 Revision and approval record
[REQUIRED: record the course version, lifecycle status, change summary and approval decision. Use the semantic versioning and lifecycle rules in governance/01-curriculum-architecture.md §2.4 and the revision-history format in governance/02-course-generation-standard.md Part 6, §13. Do not label the course approved or active without the corresponding owner decision. (2-4 sentences)]

---

<!-- layer: governance -->

### Cross-course sequence check

Verify: (a) every session has a next_session pointer that exists; (b) every unit's next_unit matches the previous unit's following_unit; (c) every assessment's sequence_position matches the course map; (d) total session count in course_map equals sum of session counts across units. Any failure returns the course to developing.

---

<!-- layer: governance -->

### Cross-course sequence check enforcement

The site build must run a validation pass over every rendered course that verifies all four conditions above. Any failure aborts the build. This is the only way the sequence can be guaranteed.