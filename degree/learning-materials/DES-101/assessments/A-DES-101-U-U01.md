# DES-101 — Unit assessment U01: Problem framing and requirements

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** DES-101 — Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-DES-101-U-U01  
**Unit/session:** U01; U01-S01 to U01-S03  
**Related project:** None; PRJ-01 belongs to U02.

## 1. Assessment purpose and classification

Assess problem framing, requirement construction, acceptance criteria, traceability, and verification/validation distinctions. This is a scored written design-analysis assessment worth 40 marks and 30% of the course assessment weighting. Complete it after U01-S01–S03 and the formative set. No general time limit applies.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance measured |
|---|---|---|---|
| U01-T01 | LO-01 | U01-LO-01 | Frame stakeholder need and system boundary |
| U01-T02 | LO-02 | U01-LO-02 | Write measurable requirements |
| U01-T03 | LO-02 | U01-LO-02 | Create traceability |
| U01-T04 | LO-03 | U01-LO-03 | Distinguish verification and validation |

## 3. Task brief and learner instructions

Use this case: a learner wants an offline catalogue of study files, searchable by title, topic and course code. It must respect local file permissions.

1. Identify at least two stakeholder roles, the need, operating context, system boundary and three assumptions. (8)
2. Write six requirements: at least three functional, two non-functional and one constraint. Each must be singular, unambiguous and testable. Give an acceptance criterion for each. (16)
3. Create a traceability table linking each requirement to the need it serves and its planned verification method. (8)
4. Give two examples distinguishing verification from validation and explain the evidence each would require. (8)

Use the supplied scenario, U01 materials and RES-01/RES-02. No implementation, prototype or user study is supplied. Retain the problem statement, stakeholder/context table, requirements, traceability matrix and V&V explanation. Do not invent quantitative performance thresholds without a justification and measurement basis.

## 4. Required evidence and deliverables

| Evidence ID | Required evidence | Task |
|---|---|---|
| EVID-DES-U01-01 | Problem statement, stakeholders, context and boundary | 1 |
| EVID-DES-U01-02 | Six requirements and acceptance criteria | 2 |
| EVID-DES-U01-03 | Traceability matrix | 3 |
| EVID-DES-U01-04 | Verification/validation examples | 4 |

Missing acceptance criteria, untraceable requirements or a boundary that silently assumes unauthorised file access makes the affected evidence incomplete.

## 5. Marks, weighting and evaluation criteria

| Task | Maximum marks | Allocation |
|---|---:|---|
| U01-T01 | 8 | Stakeholder/need 2; context/boundary 3; assumptions 3 |
| U01-T02 | 16 | Requirement quality 12; criterion completeness 4 across the set |
| U01-T03 | 8 | Need links 3; verification methods 3; consistency 2 |
| U01-T04 | 8 | Correct distinction 4; appropriate evidence and rationale 4 |
| **Total** | **40** | **30% course weighting** |

For open-ended work, apply these descriptors separately to each criterion: **Complete** — specific, internally consistent, traceable and observable (full criterion marks); **Partial** — relevant but missing a material condition, link or observable check (approximately half); **Not demonstrated** — absent, contradictory or too vague to evaluate (zero). No universal pass threshold is imposed.

## 6. Answer key, solution and self-check

A defensible boundary places catalogue metadata and search functions inside the system; the operating system, storage medium and file permissions remain external. Example requirements include accepting a title/topic/course-code query, displaying the stored title and file reference, and not displaying records for inaccessible references. Each requirement needs a case-based acceptance test. A traceability matrix should link search needs to query input and expected matching records; permission handling to an authorised/inaccessible-path analysis; and offline operation to an architecture inspection showing no required remote service.

Verification checks conformance to written requirements. Validation checks whether the requirements and resulting system address the stakeholder’s actual retrieval problem. Equivalent coherent examples are acceptable.

Self-check each requirement: one obligation, observable compliance evidence, an acceptance criterion and a suitable method. Revisit U01-S01–S03 and redo the traceability chain where needed.

## 7. Verification, reproducibility and safety

Task/mark totals and outcome mapping were checked internally. The model response is illustrative, not a verified production design. No experiment, implementation or user validation is claimed. No physical work is required.

## 8. Assessment placement and coverage

| Function | Applicable | Position | ID |
|---|---|---|---|
| Entry | Embedded readiness only | Before U01-S01 | None |
| Formative | Yes | During U01 | A-DES-101-F-U01 |
| Unit | Yes | After U01-S03 | A-DES-101-U-U01 |
| Cumulative | Yes | After U02 | A-DES-101-CUM-01 |

## 9. Quality control and record

This instrument maps all U01 outcomes and publishes 40 marks. Independent design-method review remains outstanding. Academic, Curriculum, Pedagogical and Assessment audits may inspect it; no course-level audit result is assigned here. Version 0.1.0 / developing; initial Stage 7 unit assessment, 2026-12-05.

---

**Assessment acceptance check:** Outcomes, evidence, marks, criteria and self-check guidance are specified. The learner marks their own work; AI does not grade.
