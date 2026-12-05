# DES-101 — Unit assessment U02: Architecture and trade-offs

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** DES-101 — Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-DES-101-U-U02  
**Unit/session:** U02; U02-S01 and U02-S02  
**Related project:** PRJ-01 is a bounded, ungraded design activity.

## 1. Assessment purpose and classification

Assess functional decomposition, interfaces, alternative comparison, design rationale and iteration planning. Written design-analysis assessment; 40 marks and 30% course weighting. Complete after U02 instruction and formative work. No general time limit applies.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U02-T01 | LO-04 | U02-LO-01 | Decompose system and define responsibilities |
| U02-T02 | LO-04 | U02-LO-01 | Specify interfaces and interactions |
| U02-T03 | LO-04 | U02-LO-02 | Compare feasible alternatives |
| U02-T04 | LO-04 | U02-LO-03 | Justify an iteration and review plan |

## 3. Task brief and learner instructions

Use the offline study-material catalogue in PRJ-01.
1. Draw or describe a context view and decompose the catalogue into at least four components. State each component’s responsibility. (10)
2. Define two interfaces with named inputs, outputs and failure responses. (10)
3. Compare structured-file and relational-database alternatives using at least four common criteria. Select one for the stated single-user/offline context or explain why the decision remains open. (12)
4. Give a review/iteration plan with at least two decision triggers and the evidence that would activate each trigger. (8)

Use PRJ-01, U02 materials and RES-01/RES-02. Retain the context/component view, interface table, comparison matrix and review plan. Unlabelled components, interfaces without inputs/outputs, incomparable criteria or unmeasured claims presented as benchmark results are insufficient.

## 4. Required evidence

| Evidence ID | Contents | Task |
|---|---|---|
| EVID-DES-U02-01 | Context and component decomposition | 1 |
| EVID-DES-U02-02 | Interface specifications | 2 |
| EVID-DES-U02-03 | Common-criteria comparison and decision | 3 |
| EVID-DES-U02-04 | Iteration/review triggers | 4 |

## 5. Marks and evaluation criteria

| Task | Maximum marks | Allocation |
|---|---:|---|
| U02-T01 | 10 | Context 2; responsibilities 4; decomposition coherence 4 |
| U02-T02 | 10 | Inputs 3; outputs 3; failure behaviour 2; interface consistency 2 |
| U02-T03 | 12 | Common criteria 4; balanced analysis 4; justified decision/open issue 4 |
| U02-T04 | 8 | Two triggers 4; evidence/review action 4 |
| **Total** | **40** | **30% course weighting** |

For each criterion: Complete = clear, traceable and evidence-bounded (full marks); Partial = relevant but materially incomplete (approximately half); Not demonstrated = absent, contradictory or unsupported (zero). Apply separately to the allocations above. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check

There is no single mandatory architecture. A coherent example uses interface, query/validation, metadata store and result formatter. Interface records specify query fields and returned record/error information. Alternative comparison must use common criteria. A defensible choice for a small single-user offline catalogue may favour a structured text file for inspectability and low setup complexity; a database may be justified where query complexity, record volume or integrity needs warrant it. Triggers may include evidence of concurrent updates, large data volume or more complex filtering.

Self-check the requirement-to-component-to-interface chain. Each component needs a responsibility; each interface needs inputs, outputs and failure behaviour; each alternative must be evaluated using the same criteria. The rubric evaluates reasoning and traceability, not a preferred technology.

## 7. Verification, reproducibility and safety

The marks total 40. Task mapping and scenario consistency were checked internally. No software was built, no performance benchmark was run and PRJ-01 remains a design activity only. Independent review remains outstanding.

## 8. Assessment placement and coverage

| Function | Applicable | Position | ID |
|---|---|---|---|
| Entry | Embedded readiness | Before U02-S01 | None |
| Formative | Yes | During U02 | A-DES-101-F-U02 |
| Unit | Yes | After U02-S02 | A-DES-101-U-U02 |
| Cumulative | Yes | After U02 | A-DES-101-CUM-01 |

## 9. Quality control and record

All U02 outcomes are mapped; 40 marks are allocated; rubric bands are present for open-ended criteria. Independent Academic, Curriculum, Pedagogical and Assessment review remains outstanding. Version 0.1.0 / developing; initial Stage 7 unit assessment, 2026-12-05.

---

**Assessment acceptance check:** Evidence, marks, criteria and self-check are specified. AI does not grade.
