# DES-101 — Formative assessment U02: Architecture and trade-offs

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** DES-101 — Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-DES-101-F-U02  
**Unit/session:** U02; U02-S01 and U02-S02  
**Related project:** PRJ-01 — Offline study-material catalogue design brief.

## 1. Assessment purpose and classification

This ungraded set checks decomposition, interfaces, alternatives and iteration before the scored U02 assessment. It is formative design analysis, not an implementation task or a major project. No marks or weighting apply.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance measured |
|---|---|---|---|
| F-U02-01 | LO-04 | U02-LO-01 | Decompose a system into components |
| F-U02-02 | LO-04 | U02-LO-01 | Define interface inputs and outputs |
| F-U02-03 | LO-04 | U02-LO-02 | Compare alternatives with common criteria |
| F-U02-04 | LO-04 | U02-LO-03 | State iteration triggers and unresolved assumptions |

## 3. Task brief and learner instructions

Use PRJ-01 as the case.
1. Identify four components in the offline catalogue design and give each a responsibility.
2. Complete an interface table for the query/validation layer and metadata store.
3. Compare a structured text file and a local relational database against the same criteria: simplicity, query flexibility, inspectability and maintenance.
4. Identify two new pieces of evidence that could cause the design to be revised.

Use U02-S01/U02-S02, PRJ-01 and RES-01/RES-02. Retain a component diagram, interface table, alternatives matrix and decision-trigger note. Do not claim that either alternative has been implemented or benchmarked.

## 4. Required evidence

| Evidence ID | Required contents | Task |
|---|---|---|
| EVID-F-U02-01 | Component responsibilities | 1 |
| EVID-F-U02-02 | Labelled interface inputs/outputs | 2 |
| EVID-F-U02-03 | Common-criteria alternatives matrix | 3 |
| EVID-F-U02-04 | Evidence-based decision triggers | 4 |

Unlabelled components or comparisons using different criteria are incomplete. No implementation evidence is required.

## 5. Marks, weighting and evaluation

Ungraded formative work; no marks or weighting. Compare the response with §6 feedback. No subjective grade or pass/fail decision is assigned.

## 6. Answer key and self-check

A suitable decomposition includes an interface, query/validation layer, metadata store and result formatter. The query layer receives a structured query and returns a validated query/result request; the metadata store receives read/write operations and returns records or an error. A text file is more inspectable and simpler for a small catalogue; a database supports structured queries and indexing but introduces setup and schema-management complexity. Either may be justified if context and limitations are stated.

Evidence that could trigger revision includes a need for concurrent writers, a much larger record set, more complex queries or stricter data-integrity constraints. Check that each component has a responsibility, every interface has named inputs/outputs, alternatives share criteria and decision triggers are evidence-based.

## 7. Verification, reproducibility and safety

The example decomposition and trade-off statements were checked for internal consistency with PRJ-01. No runtime benchmark or implementation is claimed. No physical activity is involved.

## 8. Assessment placement and coverage

| Function | Applicable | Position | ID |
|---|---|---|---|
| Entry | Embedded retrieval | Before U02-S01 | None |
| Formative | Yes | During U02 | A-DES-101-F-U02 |
| Unit | Separate scored task | After U02-S02 | A-DES-101-U-U02 |
| Cumulative | Yes | After U02 | A-DES-101-CUM-01 |

## 9. Quality control and record

Task/outcome alignment and the absence of implementation claims were checked. Independent review remains outstanding. Academic, Pedagogical and Assessment audits may inspect this record; no course audit result is assigned. Version 0.1.0 / developing; initial Stage 7 formative record, 2026-12-05.

---

**Assessment acceptance check:** All activities are formative and self-checkable; AI does not grade.
