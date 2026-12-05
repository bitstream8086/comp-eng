# Design and project template

**Template status:** Draft — v2.0.0; awaiting programme-owner approval for restructure. v1.0.0 was approved 2026-12-03 — Prompt 5. Not executable until approved.  
**Template revision:** 2.0.0  
**Governing authority:** governance/01-curriculum-architecture.md §8; governance/02-course-generation-standard.md §§3–6 and 11–13.  
**Use:** One record per design or implementation project. Attach it to the parent course and, where applicable, its unit/session. A major project must use a complete deliverable list and a rubric with performance descriptors for every criterion in every performance band.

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

## What you will build

[REQUIRED: the brief. State what the learner will design, implement or build, and what they will have produced at the end. (2-4 sentences)]

**Project classification:** [REQUIRED: Major project / bounded design activity / formative project; justify the classification]  
**Start here:** [REQUIRED: pointer to first step]  
**Sequence position:** [REQUIRED: where this project sits in the course sequence, e.g. "After U03, before A-03"]

---

<!-- layer: learner -->

## 1. Project purpose and outcome mapping

### 1.1 Purpose
[REQUIRED: explain the design or engineering purpose and its position in the course. (2-4 sentences)]

### 1.2 Learning outcomes
[REQUIRED: list the course and unit outcomes the project develops or assesses.]

| Project objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence required |
|---|---|---|---|
| PRJ-01-OBJ-01 | [Observable performance] (1 sentence) | [LO-IDs] | [Artefact or explanation] |

### 1.3 Project success statement
[REQUIRED: state what must be demonstrated for the project to satisfy its purpose. Do not define success only as "works" or "completed". (2-4 sentences)]

---

<!-- layer: learner -->

## 2. Problem statement and context

### 2.1 Problem or need
[REQUIRED: define the need, problem or design brief without prescribing an unsupported solution. (2-4 sentences)]

### 2.2 Intended users or operating context
[Where relevant: identify the intended user, environment, system boundary and use conditions. (2-4 sentences)]

### 2.3 Scope boundary
[REQUIRED: state what the project includes and excludes. Identify any assumed existing components or external systems. (2-4 sentences)]

---

<!-- layer: learner -->

## 3. Requirements and acceptance criteria

Separate required behaviour from optional features. Requirements must be verifiable.

| Requirement ID | Requirement statement | Priority (required/optional) | Verification method | Acceptance criterion | Outcome ID(s) |
|---|---|---|---|---|---|
| REQ-01 | [Testable requirement] (1 sentence) | [Priority] | [Inspection/test/analysis/measurement] | [Observable pass condition] | [LO-IDs] |

### 3.1 Functional requirements
[REQUIRED: state the functions the artefact must perform. (3-6 bullets)]

### 3.2 Non-functional requirements
[Where relevant: state performance, reliability, timing, resource, safety, usability, maintainability or other measurable qualities. (2-4 bullets)]

### 3.3 Acceptance boundary
[REQUIRED: identify what is not required and what evidence is insufficient to claim acceptance. (2-4 sentences)]

---

<!-- layer: learner -->

## 4. Constraints, assumptions and resources

### 4.1 Constraints
[REQUIRED: record relevant budget, equipment, software, time-independent resource, physical, technical, safety and compatibility constraints. Do not invent prices or availability. (3-6 bullets)]

### 4.2 Assumptions
[REQUIRED: state conditions treated as true and explain how conclusions change if they do not hold. (2-4 sentences)]

### 4.3 Required resources
[REQUIRED: list resource, equipment and software IDs from the parent course Resources section or Laboratory template. State versions and free/FOSS requirements. (3-6 bullets)]

### 4.4 Safety
[REQUIRED where physical work is involved: identify hazards, safe operating limits and controls. Mains-voltage activities and unsafe home experiments are prohibited. (2-4 sentences)]

---

<!-- layer: learner -->

## 5. Alternatives, design rationale and trade-offs

### 5.1 Alternatives considered
[REQUIRED: list plausible design approaches considered, or explain why meaningful alternatives do not apply.]

| Alternative ID | Approach | Advantages | Limitations | Why selected or rejected |
|---|---|---|---|---|
| ALT-01 | [Approach] (1 sentence) | [Evidence-based advantages] | [Limitations] | [Decision rationale] |

### 5.2 Selected design rationale
[REQUIRED: explain why the selected approach meets the requirements and constraints. (2-4 sentences)]

### 5.3 Trade-off analysis
[REQUIRED: identify important trade-offs and the evidence or reasoning used to choose between them. (2-4 sentences)]

---

<!-- layer: learner -->

## 6. System design and architecture

### 6.1 Design representation
[REQUIRED: provide the appropriate system/block diagram, schematic, state model, interface description, data flow, architecture diagram or equivalent design representation. (1-3 sentences)]

### 6.2 Component and interface breakdown
[REQUIRED: identify major components, responsibilities, interfaces and dependencies. (3-6 bullets)]

### 6.3 Design decisions and traceability
[REQUIRED: link important design decisions to requirement IDs and identify assumptions or unresolved choices. (2-4 sentences)]

---

<!-- layer: learner -->

## 7. Implementation or prototype

### 7.1 Implementation plan
[REQUIRED: describe the ordered build/implementation stages and the outputs expected at each stage.]

| Stage ID | Implementation activity | Inputs/dependencies | Output/artefact | Relevant requirement IDs |
|---|---|---|---|---|
| IMP-01 | [Activity] (1 sentence) | [Dependencies] | [Output] | [REQ-IDs] |

### 7.2 Build and configuration record
[REQUIRED: identify source files, toolchain, versions, configuration, dependencies and reproducible build/run instructions. (2-4 sentences)]

### 7.3 Simulation or prototype boundary
[Where simulation is used, state model assumptions and what it cannot prove about physical behaviour. Where physical implementation is a required outcome, identify the physical evidence route and do not substitute simulation for that evidence. (2-4 sentences)]

---

<!-- layer: learner -->

## 8. Verification and test plan

### 8.1 Verification strategy
[REQUIRED: state how each requirement will be checked. Distinguish inspection, analysis, simulation, unit/system tests, measurement and external validation.]

| Test ID | Requirement ID(s) | Method and conditions | Input/setup | Expected result or acceptance range | Evidence to retain |
|---|---|---|---|---|---|
| TEST-01 | [REQ-IDs] | [Method] | [Input/setup] | [Expected result] | [Record] |

### 8.2 Edge cases and failure conditions
[REQUIRED: identify relevant boundary conditions, error cases and failure modes. Define safe responses where applicable. (2-4 sentences)]

### 8.3 Reproducibility
[REQUIRED: state what another learner needs to reproduce the build, test and results. Include tool versions and configuration references. (2-4 sentences)]

---

<!-- layer: learner -->

## 9. Test evidence and evaluation

### 9.1 Results
[REQUIRED: record actual test/measurement/simulation results and link each to its test ID. Do not invent results in the project brief; populate this section only after work is performed. (2-4 sentences)]

### 9.2 Requirement evaluation
[REQUIRED: compare evidence with each acceptance criterion. Distinguish passed, failed, not tested and inconclusive requirements. (2-4 sentences)]

### 9.3 Limitations and defects
[REQUIRED: document known faults, constraints, deviations and unresolved issues. (2-4 sentences)]

### 9.4 Overall evaluation
[REQUIRED: explain what the evidence demonstrates, what it does not demonstrate and whether the original project purpose was met. (2-4 sentences)]

---

<!-- layer: learner -->

## 10. Deliverables and technical documentation

Every deliverable must have a defined format, content and verification condition.

| Deliverable ID | Required deliverable | Format/location | Contents | Requirement/outcome IDs | Acceptance check |
|---|---|---|---|---|---|
| DEL-01 | [Named artefact or record] | [Format/location] | [Required contents] | [IDs] | [Check] |

Typical deliverable categories, where relevant: source files; executable/build artefact; hardware or prototype; schematics and diagrams; testbenches; test and measurement records; calibration/configuration files; design rationale; technical report; user/build instructions; limitations and reflection. Include only deliverables justified by the project outcomes.

### 10.1 Technical report or project record
[REQUIRED: define the report structure appropriate to this project, including problem, requirements, design, method, results, evaluation, trade-offs, limitations and sources. (2-4 sentences)]

### 10.2 Portfolio record
[REQUIRED: identify what can be retained as proof of work and how the artefact can be reproduced or inspected. (2-4 sentences)]

---

<!-- layer: learner -->

## 11. Assessment, rubric and self-check

### 11.1 Assessment reference
[REQUIRED if assessed: cite the Assessment ID, mapped outcomes, marks, weighting and evidence. Use the canonical Assessment template for the authoritative assessment record. (1-3 sentences)]

### 11.2 Rubric

For every major project, provide a published rubric. Each criterion must have a performance descriptor for every band. A band label without a criterion-specific description is not sufficient. Default: 4 bands (Excellent/Good/Satisfactory/Unsatisfactory). Adjust the number of bands with a stated reason.

| Criterion ID | Criterion and outcome mapping | Performance band ID | Band label | Observable descriptor for this criterion and band | Marks or range |
|---|---|---|---|---|---|
| RUB-01 | [Criterion and LO-IDs] | BAND-01 | [Band label] | [Observable performance descriptor] | [Marks/range] |
| RUB-01 | [Same criterion and LO-IDs] | BAND-02 | [Band label] | [Observable performance descriptor] | [Marks/range] |
| [Next criterion ID] | [Criterion and LO-IDs] | BAND-01 | [Band label] | [Observable performance descriptor] | [Marks/range] |

Add one row for every criterion/performance-band combination. Every criterion must have a descriptor in every band defined for this project. Each descriptor must describe observable quality for that criterion. Publish mark allocation before the attempt. A traceability illustration is REQ-01 → TEST-01 → EVID-01 → LO-01: requirement, verification test, retained evidence and outcome must refer to the same claimed performance.

### 11.3 Self-check and feedback
[REQUIRED: explain how the learner compares the deliverables and evidence against requirements and rubric descriptors. AI must not assign marks or grade the project. (2-4 sentences)]

### 11.4 Completion evidence
[REQUIRED: identify the artefacts, tests, explanations and evaluation records needed to demonstrate the mapped outcomes. (3-6 bullets)]

---

<!-- layer: authoring -->

## Authoring appendix

The sections below are authoring and governance metadata. They are not rendered on the learner-facing site unless explicitly included under `/admin`.

---

<!-- layer: authoring -->

## Shared record and linkage

**Course code:** [REQUIRED: parent course code]  
**Course title:** [REQUIRED: exact parent course title]  
**Version and status:** [REQUIRED: same course version and lifecycle status as parent course]  
**Unit ID:** [Unit ID or "Not applicable" with reason]  
**Session ID:** [Session ID or "Not applicable" with reason]  
**Project ID:** [REQUIRED: stable identifier, e.g. PRJ-01]  
**Project title:** [REQUIRED: concise title]  
**Assessment ID:** [Assessment ID if formally assessed; otherwise "Ungraded practice/project"]  
**Project classification:** [Major project / bounded design activity / formative project; justify the classification]  
**Sequence position:** [REQUIRED: where this project sits in the course sequence, e.g. "After U03, before A-03"]

---

<!-- layer: governance -->

## Project acceptance check

The project has a clear problem, testable requirements, constraints, reasoned design choices, implementation/prototype, verification plan, test evidence, evaluation, trade-off analysis and technical documentation. A major project also has defined deliverables and a complete criterion-by-criterion, band-by-band rubric. Simulation must not be presented as physical measurement.