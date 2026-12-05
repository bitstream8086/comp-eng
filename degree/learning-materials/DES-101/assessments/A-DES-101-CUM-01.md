# DES-101 — Cumulative assessment: Requirements and system design

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** DES-101 — Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-DES-101-CUM-01  
**Units:** U01, U02  
**Related project:** PRJ-01 is practice context only; this assessment uses a separate case.

## 1. Assessment purpose and classification

Assess all four course outcomes through an integrated requirements and architecture case. Cumulative written design assessment; 60 marks and 40% course weighting. Complete after both unit assessments. No general time limit applies.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| CUM-T01 | LO-01 | U01-LO-01 | Frame stakeholder need and boundary |
| CUM-T02 | LO-02 | U01-LO-02 | Produce measurable requirements |
| CUM-T03 | LO-03 | U01-LO-03 | Distinguish validation and verification |
| CUM-T04 | LO-04 | U02-LO-01 | Decompose system and interfaces |
| CUM-T05 | LO-04 | U02-LO-02 | Compare alternatives |
| CUM-T06 | LO-04 | U02-LO-03 | Define iteration and trade-off decisions |

## 3. Task brief and learner instructions

A small school department wants an offline record of shared classroom-equipment loans. The proposal must work on one authorised local computer; this is a design exercise only.
1. Identify stakeholder roles, need, context, system boundary and assumptions. (8)
2. Write five atomic requirements including at least two functional, one quality constraint and one access/permission constraint; provide acceptance criteria. (12)
3. Explain one verification and one validation activity, including the evidence each would produce. (8)
4. Produce a component decomposition and two labelled interfaces. (10)
5. Compare two storage/record approaches using at least four common criteria and justify a provisional choice. (12)
6. State two iteration triggers and how each would change the design or evidence plan. (10)

Use the supplied scenario, course materials and RES-01/RES-02. Retain a problem brief, requirement/traceability matrix, V&V table, architecture view, comparison matrix and iteration plan. Do not assume network access or permission to inspect unrelated folders. Do not claim implementation or tests have occurred.

## 4. Required evidence and deliverables

| Evidence ID | Evidence | Task |
|---|---|---|
| EVID-DES-CUM-01 | Problem/context/boundary | 1 |
| EVID-DES-CUM-02 | Requirements and acceptance criteria | 2 |
| EVID-DES-CUM-03 | V&V evidence plan | 3 |
| EVID-DES-CUM-04 | Component/interface architecture | 4 |
| EVID-DES-CUM-05 | Alternatives and decision rationale | 5 |
| EVID-DES-CUM-06 | Iteration triggers and review actions | 6 |

## 5. Marks and evaluation criteria

| Task | Maximum marks | Allocation |
|---|---:|---|
| CUM-T01 | 8 | Stakeholders/need 2; context/boundary 3; assumptions 3 |
| CUM-T02 | 12 | Requirement quality 5; acceptance criteria 5; traceability 2 |
| CUM-T03 | 8 | Correct distinction 4; suitable evidence 4 |
| CUM-T04 | 10 | Components 5; interfaces 5 |
| CUM-T05 | 12 | Common criteria 4; trade-off analysis 4; justified choice 4 |
| CUM-T06 | 10 | Two triggers 4; evidence/design response 6 |
| **Total** | **60** | **40% course weighting** |

For each design criterion: Complete = observable, coherent and traceable (full marks); Partial = relevant but missing an important condition or relationship (approximately half); Not demonstrated = absent, contradictory or unsupported (zero). No global pass threshold is invented.

## 6. Answer key, solution and self-check

A defensible response sets the equipment-loan record and authorised local user inside scope, with the operating system and storage medium as external dependencies. Requirements should distinguish recording a loan, returning an item, identifying a record and respecting permissions. Acceptance criteria name observable inputs and expected state/result. Verification checks conformance to written criteria; validation tests whether the chosen workflow addresses staff/user needs.

A coherent architecture may include user interface, input validation, record storage and report/output components. Compare alternatives using common criteria such as inspectability, integrity, complexity and query needs. Triggers could include evidence of multiple simultaneous users, audit requirements or a need for network access; each requires revisiting scope and architecture. Equivalent defensible answers are acceptable.

Self-check every requirement against the need and a planned verification method; ensure components/interfaces serve requirements; identify assumptions and open decisions.

## 7. Verification, reproducibility and safety

The mark total is 60 and outcome mapping is internally consistent. This is a design assessment, not an implementation test. No experimental or performance evidence is claimed. Independent review remains outstanding.

## 8. Assessment placement and coverage

| Function | Applicable | Placement | ID |
|---|---|---|---|
| Entry | Embedded readiness | Before U01 | None |
| Formative | Yes | During U01/U02 | A-DES-101-F-U01; A-DES-101-F-U02 |
| Unit | Yes | After each unit | A-DES-101-U-U01; A-DES-101-U-U02 |
| Cumulative | Yes | After U02 | A-DES-101-CUM-01 |

## 9. Quality control and record

All four course outcomes and both units are sampled. Rubric descriptors are supplied for open-ended design criteria. Independent Academic, Curriculum, Pedagogical, Assessment and Technical review remains outstanding. Version 0.1.0 / developing; initial Stage 7 cumulative assessment, 2026-12-05.

---

**Assessment acceptance check:** Cumulative tasks, marks, criteria and self-check route are specified. AI does not grade.
