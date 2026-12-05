# Course specification planning baselines

**Generation date:** 2026-12-05  
**Status:** Draft course packages under generation; 45 catalogue course baselines exist. Stage 6 is complete for 21 courses; Stage 7 is confirmed complete for ten courses. No course is approved or active.

## 1. Scope and generation boundary

This directory contains one course-specific planning baseline for every course in the approved 45-course catalogue. Each file follows the approved fourteen-section course template and preserves the four-stage allocation and hard-prerequisite graph.

**Drafted:** curriculum justification, prerequisite record, draft measurable outcomes, scope and syllabus units/subtopics (workflow Stages 1–5).

**Stage 6 complete for twenty courses:** MTH-101, DES-101, HUM-101, HUM-102, HUM-103, MTH-102, MTH-103, PHY-101, CSC-101, CPE-101, MTH-201, MTH-202, MTH-203, PHY-201, PHY-202, CSC-201, CSC-202, EEE-201, CPE-201 and SYS-201 have thirty-one unit records and two hundred and fifty-one fully specified sessions. Six simulation-only laboratory records, thirteen additional virtual/computational laboratory records and two bounded design activity records are present. Five courses remain `developing`; MTH-102, MTH-103, PHY-101, CSC-101, CPE-101, MTH-201, MTH-202, MTH-203, PHY-201, PHY-202, CSC-201, CSC-202, EEE-201, CPE-201 and SYS-201 remain `planned` pending explicit owner approval of a lifecycle transition.

**Stage 7 complete for MTH-101, DES-101, HUM-101, HUM-102, HUM-103, MTH-102, MTH-103, CPE-201 and SYS-201:** thirty-two assessment instruments are registered as complete across nine courses. HUM-104 is now the tenth Stage 7-complete course, with three additional instruments; the confirmed total is 35 instruments across ten courses. Stage 7 remains outstanding for 35 courses. No course is approved or active.

Ten courses are `developing`; eleven courses have Stage 6 materials but remain `planned` pending owner approval of a lifecycle transition. The Stage 7-complete courses are MTH-101, DES-101, HUM-101, HUM-102, HUM-103, MTH-102, MTH-103, CPE-201, SYS-201 and HUM-104. The remaining 25 baselines remain planned. No course is approved or active. No internal credits or workload hours are assigned pending activity inventories. Resource verification is recorded in completed packages; remaining resources are not yet verified.

## 2. Source authority snapshot

- Catalogue: degree/course-catalogue.md (e50e7a7b17fd4275930a415803d69e4691aaa204)
- Knowledge architecture: degree/knowledge-architecture.md (ee593490ab385a506670ef89c580eac03075841a)
- Curriculum map: degree/curriculum-map.md (287516b285bda98d0cb6b24af48ad8579e867c20)
- Prerequisite graph: degree/prerequisite-graph.md (67eb033334110fb915fa198964394730aeea95ef)
- Generation standard: governance/02-course-generation-standard.md (21ffb2707e1baf31aab8c808001222db83c0b6d6)
- Course template: templates/course-template.md (4aa4442b37b062361071dbc8f44f1dba3d4a5db6)
- Unit template: templates/unit-template.md (81b02ab9a24226532c730e7498a72eaa1db785f5)
- Laboratory template: templates/laboratory-template.md (c2b4c73eb033b5da3dec043dfb42ec3d5bcfc379)
- Project template: templates/project-template.md (e93e6ad371974d5abe07d4d9d6b9723ecb303660)
- Assessment template: templates/assessment-template.md (af0840911a7ce177f670a6e52b0aa829994a14d5)

The approved catalogue and knowledge architecture govern identity and mapped content; the curriculum map governs four-stage placement; the prerequisite graph governs hard dependencies. The generation standard and canonical templates govern structure and quality. This generation does not amend governing documents.

## 3. Programme inventory checks

| Check | Result |
|---|---:|
| Catalogue courses | 45 |
| Course specification files | 45 |
| Stage 6 instructional packages complete | 20 |
| Learning unit records created | 31 |
| Learning sessions created | 251 |
| Simulation-only laboratory records | 6 |
| Additional virtual/computational laboratory records | 13 |
| Bounded design activity records | 2 |
| Stage 7 assessment instruments completed | 35 (MTH-101, DES-101, HUM-101, HUM-102, HUM-103, MTH-102, MTH-103, CPE-201, SYS-201, HUM-104) |
| Formal Stage 8 audits completed | 0 |
| Courses approved | 0 |
| Courses active | 0 |

The stage-aware topological sort placed every hard prerequisite before its dependent course. All 45 catalogue IDs appear once; catalogue relationships match all 66 edges in the approved graph. The order below is used for generation, not a study timetable.

## 4. Prerequisite-ordered generation record

1. Stage 1 — MTH-101: Mathematical Foundations: Algebra, Functions and Trigonometry; prerequisites: None; recommended: None.
2. Stage 1 — DES-101: Requirements, Specification and Engineering Design; prerequisites: None; recommended: HUM-101.
3. Stage 1 — HUM-101: Technical Communication, Critical Reasoning and Research; prerequisites: None; recommended: None.
4. Stage 1 — HUM-102: English Proficiency and Sustained Reading; prerequisites: None; recommended: None.
5. Stage 1 — HUM-103: German Language Development: Early A1 to A2; prerequisites: None; recommended: None.
6. Stage 1 — HUM-104: French Beginner Trial; prerequisites: None; recommended: None.
7. Stage 1 — MTH-102: Discrete Mathematics and Proof; prerequisites: MTH-101; recommended: None.
8. Stage 1 — MTH-103: Single-Variable Calculus and Series; prerequisites: MTH-101; recommended: None.
9. Stage 1 — PHY-101: Mechanics and Thermal Physics; prerequisites: MTH-101; recommended: MTH-103.
10. Stage 1 — CSC-101: Programming and Computational Thinking (C++17); prerequisites: MTH-101; recommended: MTH-102.
11. Stage 1 — CPE-101: Digital Logic and Digital Systems; prerequisites: CSC-101, MTH-102; recommended: None.
12. Stage 2 — MTH-201: Multivariable and Vector Calculus; prerequisites: MTH-103; recommended: None.
13. Stage 2 — MTH-202: Linear Algebra and Complex Methods; prerequisites: MTH-103; recommended: None.
14. Stage 2 — MTH-203: Probability and Statistics; prerequisites: MTH-102, MTH-103; recommended: None.
15. Stage 2 — PHY-201: Electricity, Magnetism, Waves and Optics; prerequisites: PHY-101, MTH-201; recommended: None.
16. Stage 2 — PHY-202: Modern Physics and Quantum Foundations; prerequisites: PHY-201; recommended: MTH-202, MTH-203.
17. Stage 2 — CSC-201: Data Structures and Algorithmic Foundations; prerequisites: CSC-101, MTH-102; recommended: None.
18. Stage 2 — CSC-202: Software Construction, Testing and Maintenance; prerequisites: CSC-101; recommended: None.
19. Stage 2 — EEE-201: Circuit Theory and Analysis; prerequisites: PHY-201, MTH-202; recommended: MTH-301.
20. Stage 2 — CPE-201: Computer Organisation and Architecture; prerequisites: CPE-101; recommended: None.
21. Stage 2 — SYS-201: Systems Programming and the Machine Interface; prerequisites: CPE-201; recommended: CSC-202.
22. Stage 2 — HUM-201: Engineering Ethics and Professional Responsibility; prerequisites: HUM-101; recommended: None.
23. Stage 3 — MTH-301: Differential Equations and Dynamical Systems; prerequisites: MTH-103; recommended: MTH-202.
24. Stage 3 — MTH-302: Numerical Methods and Scientific Computing; prerequisites: MTH-202, CSC-101; recommended: MTH-301.
25. Stage 3 — PHY-301: Solid-State and Semiconductor Physics; prerequisites: PHY-202; recommended: None.
26. Stage 3 — CSC-301: Advanced Algorithms and Competitive Problem Solving; prerequisites: CSC-201; recommended: None.
27. Stage 3 — CSC-302: Formal Languages, Computability and Compiler Translation; prerequisites: CSC-101, MTH-102; recommended: CPE-201.
28. Stage 3 — CSC-303: Quantum Information, Algorithms and Simulation; prerequisites: CSC-201, PHY-202; recommended: None.
29. Stage 3 — EEE-202: Electronic Devices and Circuits; prerequisites: EEE-201, PHY-301; recommended: CPE-101, EEE-202.
30. Stage 3 — EEE-301: Signals and Systems; prerequisites: EEE-201, MTH-203, MTH-301; recommended: None.
31. Stage 3 — CPE-301: Hardware Description, Verification and FPGA Design; prerequisites: CPE-101, CSC-202; recommended: CPE-201, CPE-201.
32. Stage 3 — SYS-301: Operating Systems and Concurrency; prerequisites: SYS-201, CSC-202; recommended: None.
33. Stage 3 — SYS-302: Computer Networks and Protocols; prerequisites: SYS-201; recommended: None.
34. Stage 3 — EEE-302: Instrumentation, Measurement and Experimental Analysis; prerequisites: EEE-301; recommended: None.
35. Stage 3 — CPE-302: Embedded Systems; prerequisites: SYS-201, EEE-202; recommended: None.
36. Stage 3 — DES-301: Build, Test, Verification and Validation; prerequisites: DES-101, CSC-202, EEE-302; recommended: None.
37. Stage 3 — DES-302: Engineering Trade-offs, Risk, Project Execution and Documentation; prerequisites: DES-301; recommended: None.
38. Stage 3 — MTH-303: Mathematical Modelling and Optimisation; prerequisites: MTH-201, MTH-203, MTH-302; recommended: None.
39. Stage 4 — EEE-401: Control Systems; prerequisites: EEE-301; recommended: None.
40. Stage 4 — SYS-401: Performance, Reliability and Secure Systems; prerequisites: SYS-301, SYS-302, EEE-302; recommended: None.
41. Stage 4 — CPE-401: Hardware/Software Co-Design and Integration; prerequisites: CPE-301, CPE-302, SYS-301, DES-302; recommended: None.
42. Stage 4 — CPE-402: Advanced Computer Architecture; prerequisites: CPE-201; recommended: None.
43. Stage 4 — SYS-402: Distributed Systems and Cloud Architecture; prerequisites: SYS-401; recommended: None.
44. Stage 4 — PHY-401: Quantum Device Platforms and Hardware Engineering; prerequisites: EEE-302, EEE-401, CPE-302; recommended: None.
45. Stage 4 — DES-401: Engineering Capstone: Integrated Design and Investigation; prerequisites: CPE-401, HUM-201, SYS-401; recommended: None.

## 5. QA and approval state

Every course file contains five preliminary audit-readiness entries. Twenty courses have Stage 6 materials; all preliminary audit entries remain NEEDS REVIEW pending Stage 7 and independent validation. These are not completed Stage 8 audits.

| State | Count |
|---|---:|
| Preliminary audit entries — NEEDS REVIEW | 225 |
| Formal Stage 8 audits completed | 0 |
| Courses approved | 0 |
| Courses active | 0 |

## 6. Next production stages

1. Continue Stage 6 for the remaining 25 courses in prerequisite order, using the approved unit, laboratory and project templates where applicable.
2. Continue Stage 6/7 in prerequisite order. Ten courses are confirmed Stage 7-complete (35 instruments). Draft assessment files in other course folders are not counted until course §10, unit §7 and assessment-template records are reconciled. Generate missing Stage 6 packages before attempting Stage 7 for courses without instruction.
3. Reconstruct workload from actual activities; only then decide whether internal whole-number credit is defensible.
4. Submit complete packages for five independent Stage 8 audits, recording evidence, findings, corrections and re-audits.
5. Stage 9 remains a separate programme-owner decision for the exact reviewed version.

## 7. File register

- generation-register.csv — one row per course with allocation, prerequisites, syllabus counts, lifecycle status and five audit-readiness outcomes.
- COURSE-CODE.md — one course-specific planning baseline per approved catalogue course.
