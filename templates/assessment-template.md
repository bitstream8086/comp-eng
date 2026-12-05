# Assessment specification template

**Template status:** Draft — v2.0.0; awaiting programme-owner approval for restructure. v1.0.0 was approved 2026-12-03 — Prompt 5. Not executable until approved.  
**Template revision:** 2.0.0  
**Governing authority:** governance/02-course-generation-standard.md §§4–5 and 11–13; governance/01-curriculum-architecture.md.  
**Use:** One record per assessment instrument or clearly separable assessment component. Use the same Assessment ID in the course, unit, laboratory and project records. The learner self-marks using supplied solutions, explanations, criteria or reproducible tests. AI must not grade or assign marks.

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

## §0. How to take this assessment (orientation, unnumbered)

[REQUIRED: Coursera-style UI description. State how the learner approaches this assessment: attempt order, what to prepare, how to submit/retain evidence, and how to self-check. (3-6 sentences)]

**Note:** §9 Assessment quality control is declared in the Authoring appendix (section A.9) below, because it is authoring/governance metadata.

**Sequence position:** [REQUIRED: where this assessment sits in the course sequence, e.g. "After U02, before U03"]  
**Start here:** [REQUIRED: pointer to first task or section]

---

<!-- layer: learner -->

## 1. Assessment purpose and classification

### 1.1 Purpose
[REQUIRED: explain what learner performance this assessment is intended to establish and why this evidence is suitable. (2-4 sentences)]

### 1.2 Assessment form
[REQUIRED: choose the relevant permitted form(s): Problem set, Programming assignment, Written examination, Laboratory work, Design project, Technical report or Research assignment. State any justified combination. (1-2 sentences)]

### 1.3 Assessment function
[REQUIRED: identify its structural function: Entry assessment, Formative assessment, Unit assessment or Cumulative assessment. A course-level summative task must still be positioned consistently with these unit functions. (1 sentence)]

### 1.4 Placement and conditions
[REQUIRED: state when the assessment occurs, what instruction/practice must precede it, and any conditions intrinsic to the outcome. Do not invent general time quotas. (2-4 sentences)]

---

<!-- layer: learner -->

## 2. Outcome mapping

Every scored task and assessment component must map to at least one course Learning outcome. Unit-level mapping must also be shown where applicable.

| Task/component ID | Course outcome ID(s) | Unit outcome ID(s) | Performance being measured | Why the task is suitable evidence |
|---|---|---|---|---|
| A-01-T01 | [LO-IDs] | [Uxx-LO IDs or N/A] | [Observable performance] (1 sentence) | [Validity rationale] (1 sentence) |

For an Entry assessment, separately identify the prerequisite knowledge being tested and the current course outcome(s) that depend on it. Do not claim that an entry diagnostic demonstrates achievement of a new course outcome.

<!-- Format illustration only: A-01-T01 → LO-02 and U01-LO-01. This shows the mapping pattern, not assessment content. -->

---

<!-- layer: learner -->

## 3. Task brief and learner instructions

### 3.1 Task statement
[REQUIRED: state exactly what the learner must do, solve, implement, measure, design, analyse or explain. (2-4 sentences)]

### 3.2 Inputs and permitted resources
[REQUIRED: identify the supplied inputs, assumptions, allowed resources and relevant versions. Required resources must match the parent course Resources section. (2-4 sentences)]

### 3.3 Submission or retained response
[REQUIRED: identify the response, code, calculations, data, report, design record, artefact or other evidence produced. State the required file/record format. (2-4 sentences)]

### 3.4 Conditions, constraints and edge cases
[REQUIRED: state relevant limits, assumptions, boundary cases and any intrinsic performance conditions. Do not add generic time restrictions unless a stated outcome requires them. (2-4 sentences)]

---

<!-- layer: learner -->

## 4. Required evidence and deliverables

### 4.1 Evidence specification
[REQUIRED: define what the learner must retain or submit and how each item demonstrates the mapped outcome.]

| Evidence ID | Evidence/deliverable | Required contents or properties | Outcome/task IDs | Format/location |
|---|---|---|---|---|
| EVID-01 | [Evidence name] | [Observable content] | [IDs] | [Format/location] |

### 4.2 Practical or computational evidence
[Where relevant: identify source code, build/run instructions, environment/tool versions, test cases, raw data, setup, procedure, observations, measurements, logs or simulation records. Distinguish measured, simulated, calculated and inferred results. (2-4 sentences)]

### 4.3 Incomplete or invalid evidence
[REQUIRED: explain what makes evidence missing, invalid, insufficient or not reproducible. Do not treat attendance or unverified completion claims as evidence. (2-4 sentences)]

---

<!-- layer: learner -->

## 5. Marks, weighting and evaluation criteria

### 5.1 Scoring record
Publish scoring values before the learner attempts a scored assessment.

| Task/component ID | Maximum marks or scoring value | Allocation | Course weighting, where applicable | Outcome ID(s) |
|---|---:|---|---|---|
| A-01-T01 | [Marks or "Ungraded"] | [Question/criterion allocation] | [Weight or N/A] | [LO-IDs] |

**Total available marks:** [REQUIRED for scored tasks; calculate and verify the total.]  
**Ungraded status:** [State explicitly where the activity is diagnostic/formative and ungraded.]

### 5.2 Rubric or evaluation criteria
[REQUIRED for open-ended work: define each criterion, its outcome mapping and the evidence that satisfies it. For every performance band, provide an observable descriptor for every criterion. Default: 4 bands (Excellent/Good/Satisfactory/Unsatisfactory). Adjust the number of bands with a stated reason.]

| Criterion ID | Criterion | Outcome ID(s) | Performance band ID | Band label | Observable descriptor for this criterion and band | Marks or range |
|---|---|---|---|---|---|---|
| CRIT-01 | [Criterion] | [LO-IDs] | BAND-01 | [Band label] | [Observable descriptor] | [Marks/range] |
| CRIT-01 | [Same criterion] | [LO-IDs] | BAND-02 | [Band label] | [Observable descriptor] | [Marks/range] |
| [Next criterion] | [Criterion] | [LO-IDs] | BAND-01 | [Band label] | [Observable descriptor] | [Marks/range] |

Add one row for every criterion/performance-band combination. Every criterion must have a descriptor in every band defined for the assessment; no fixed number of bands is imposed. A rubric is required for every major project. Use the Project template for the full project specification and keep the same Assessment ID and scoring definitions here.

### 5.3 Evaluation decision
[REQUIRED: explain how the published marks/criteria determine the evidence record. Do not invent a universal grade scale, pass threshold or resubmission rule. (2-4 sentences)]

---

<!-- layer: learner -->

## 6. Answer key, solution and self-check

!!! note "Answer key — attempt first"
    The answer key below is for self-checking after you have attempted the assessment. Do not read this section before attempting the tasks.

### 6.1 Answer material
[REQUIRED for determinate tasks: supply the correct answers with reasoning, derivations, intermediate steps, units, assumptions or test logic as appropriate. (2-4 sentences per task)]

### 6.2 Open-ended evaluation guide
[Where no single correct answer exists: provide explicit acceptable reasoning, evidence standards, rubric descriptors and limitations. (2-4 sentences)]

### 6.3 Self-check procedure
[REQUIRED: explain how the learner compares their own response or artefact with the answer material, rubric, criteria, expected outputs or reproducible tests. (2-4 sentences)]

### 6.4 Feedback and recovery
[REQUIRED: identify what the learner can learn from errors and which course unit/session/practice material addresses the gap. Feedback must not depend on an instructor or AI grading. (2-4 sentences)]

---

<!-- layer: learner -->

## 7. Verification, reproducibility and safety

<!-- layer: authoring -->
### 7.1 Solution verification record
[REQUIRED: document how the answer key, model solution, numerical result, expected output or rubric was checked. Use independent calculation, derivation, execution, tests, invariants or another suitable method.]

| Item verified | Verification method | Environment/source/version | Result | Unresolved limitation |
|---|---|---|---|---|
| [Solution/output] | [Method actually performed] | [Environment/version] | [Verified/unverified] | [Limitation] |

Do not claim execution, testing or reproduction that did not occur. Mark incomplete checks NEEDS REVIEW.

<!-- layer: learner -->
### 7.2 Reproducibility
[For programming, computational or practical assessments: provide exact run/build/setup instructions, environment and versions, test inputs, expected behaviour and edge cases. (2-4 sentences)]

### 7.3 Laboratory/experimental safety and limits
[For laboratory or experimental assessments: identify equipment, setup, procedure, safety limits and relevant measurement uncertainty. No mains-voltage activities or unsafe home experiments. State what the equipment can and cannot measure. (2-4 sentences)]

### 7.4 Simulation and numerical evidence
[Where simulation is used, state model assumptions and numerical limitations. Simulator output is not physical measurement. Do not describe numerical-method error as physical measurement uncertainty. (2-4 sentences)]

---

<!-- layer: learner -->

## 8. Assessment placement and coverage

### 8.1 Unit-function placement
[REQUIRED: show where this assessment appears within the parent unit structure.]

| Function | Applicable? | Unit/session location | Assessment ID | Reason or evidence |
|---|---|---|---|---|
| Entry assessment | [Yes/No] | [Location] | [A-ID] | [Prerequisite knowledge and N/A reason if no] |
| Formative assessment | [Yes/No] | [Location] | [A-ID] | [During-learning feedback and N/A reason if no] |
| Unit assessment | [Yes/No] | [Location] | [A-ID] | [Unit outcomes and evidence] |
| Cumulative assessment | [Yes/No] | [After at least two units or reasoned single-unit N/A] | [A-ID] | [Units/outcomes integrated] |

### 8.2 Whole-course/final assessment coverage
[If this is or contributes to the final assessment, identify the units and outcomes sampled. For a multi-unit course, show evidence from across the course and at least one task drawing on earlier-unit learning. For a justified single-unit course, show whole-unit coverage and a task drawing on the first session's material. (2-4 sentences)]

### 8.3 Course assessment register reference
[REQUIRED: identify the parent course §10 Assessment register entry and preserve the same Assessment ID, outcome mapping, marks and answer/rubric reference. (1-3 sentences)]

---

<!-- layer: authoring -->

## Authoring appendix

The sections below are authoring and governance metadata. They are not rendered on the learner-facing site unless explicitly included under `/admin`.

**Note:** §9 Assessment quality control is declared here (section A.9) rather than in the learner flow above, because it is authoring/governance metadata.

---

<!-- layer: authoring -->

## Shared record and linkage

**Course code:** [REQUIRED: parent course code]  
**Course title:** [REQUIRED: exact parent course title]  
**Version and status:** [REQUIRED: same course version and lifecycle status as parent course]  
**Assessment ID:** [REQUIRED: stable identifier, e.g. A-01]  
**Assessment title:** [REQUIRED: precise title]  
**Unit ID(s):** [Unit IDs or "Course-level"]  
**Session ID(s):** [Relevant session IDs or "Not applicable" with reason]  
**Related Laboratory ID:** [LAB-ID or "Not applicable"]  
**Related Project ID:** [PRJ-ID or "Not applicable"]  
**Sequence position:** [REQUIRED: where this assessment sits in the course sequence, e.g. "After U02, before U03"]

---

<!-- layer: governance -->

## A.9 Assessment quality control and record

### 9.1 Assessment-specific validation
[REQUIRED: record checks for outcome mapping, task validity, marks, answer correctness, criteria sufficiency, self-markability, resource accessibility and reproducibility where relevant. (2-4 sentences)]

### 9.2 Defects and corrective action
[REQUIRED: list each defect, its evidence, correction and re-check result. Do not conceal unresolved defects. (2-4 sentences)]

### 9.3 Audit references
[REQUIRED: identify which Part 6 audits inspect this assessment and provide the evidence locations. Do not assign the overall course audit result from this template. (1-3 sentences)]

### 9.4 Revision record
[REQUIRED: record the parent course version, date and changes. Assessment records use the same Version and status as the course package; they are not independently approved or versioned. (2-4 sentences)]

---

<!-- layer: governance -->

## Assessment acceptance check

Every task maps to intended outcomes, specifies the evidence required, publishes marks and allocations where scored, supplies reasoning or criteria sufficient for self-checking, and has a recorded verification basis. Laboratory/experimental work is reproducible and safe. The learner marks their own work; AI does not grade or assign marks.