# DES-101 — Formative assessment U01: Problem framing and requirements

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** DES-101 — Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-DES-101-F-U01  
**Unit/session:** U01; U01-S01 to U01-S03  
**Related laboratory/project:** Not applicable.

## 1. Assessment purpose and classification

This ungraded formative problem set provides feedback on stakeholder/context analysis, system boundaries, requirement quality, traceability, and the distinction between verification and validation. It is a written design-analysis exercise, used during U01 before the scored unit assessment. No general time limit applies.

## 2. Outcome mapping

| Task | Course outcomes | Unit outcomes | Performance measured |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Separate need, observation, assumption and boundary |
| F-U01-02 | LO-02 | U01-LO-02 | Rewrite vague requirements |
| F-U01-03 | LO-02 | U01-LO-02 | Define an acceptance criterion |
| F-U01-04 | LO-03 | U01-LO-03 | Distinguish verification from validation |
| F-U01-05 | LO-01–LO-03 | U01-LO-01–03 | Trace a need to a requirement and check |

## 3. Task brief and learner instructions

Use the scenario of a learner who wants a local catalogue for study files.
1. Separate the stated need, one observable problem, one assumption and one system-boundary statement.
2. Rewrite “The catalogue should be fast and easy” as two separate, testable requirements.
3. Give one acceptance criterion for a requirement that a search accepts a title query.
4. Classify “The software returns the specified results” and “The selected search fields solve the learner’s actual retrieval problem” as verification or validation, explaining each.
5. Create a short trace chain: stakeholder need → requirement → acceptance criterion → verification method.

Use U01-S01–S03 and RES-01/RES-02. Retain a problem-framing note, rewritten requirements, acceptance criteria and trace chain. No implementation is assumed. Do not invent performance thresholds without a stated need or measurement basis.

## 4. Required evidence and deliverables

| Evidence ID | Required evidence | Task |
|---|---|---|
| EVID-F-U01-01 | Need/context/boundary/assumption distinctions | 1 |
| EVID-F-U01-02 | Two atomic, unambiguous requirements | 2 |
| EVID-F-U01-03 | Observable criterion and verification method | 3, 5 |
| EVID-F-U01-04 | Verification/validation explanation | 4 |

A requirement relabelled from a vague statement without making it testable is insufficient. No practical or computational evidence is required.

## 5. Marks, weighting and evaluation criteria

**Ungraded formative assessment.** No marks or course weighting apply. Identify the concept requiring revision; do not assign a pass/fail result.

## 6. Answer key, solution and self-check

A defensible boundary places catalogue metadata and search inside the system; the operating system and file permissions remain external. An example requirement is “The system shall accept a title query”; its acceptance criterion should specify a supplied title and the expected returned record. Checking software output against a written requirement is verification. Checking whether the chosen fields address the learner’s actual retrieval need is validation.

A trace chain could be: need to locate files by title → accept a title query → supplied matching title returns its record → inspect the result against known sample records. Equivalent coherent answers are acceptable.

Self-check that each requirement expresses one obligation, can be judged from evidence, has an observable criterion and is linked to a suitable verification method. Return to U01-S01 for context/boundary distinctions, U01-S02 for requirement writing and U01-S03 for traceability and V&V.

## 7. Verification, reproducibility and safety

The example answers were checked for internal consistency against the supplied offline-catalogue scenario. This is a drafting check, not an independent design review. The scenario and all required inputs are included above. No physical, electrical or software implementation is required.

## 8. Assessment placement and coverage

| Function | Applicable | Position | ID |
|---|---|---|---|
| Entry | Embedded readiness only | Before U01-S01 | None |
| Formative | Yes | During U01 | A-DES-101-F-U01 |
| Unit | Separate scored instrument | After U01-S03 | A-DES-101-U-U01 |
| Cumulative | Later course checkpoint | After U02 | A-DES-101-CUM-01 |

## 9. Quality control and record

Task/outcome mapping and example traceability were checked internally. Independent design-method review remains outstanding. Academic, Pedagogical and Assessment audits may inspect this record; no course-level audit result is assigned here. Version 0.1.0 / developing; initial Stage 7 formative record, 2026-12-05.

---

**Assessment acceptance check:** Tasks are mapped and self-checkable. The learner checks their own work; AI does not grade.
