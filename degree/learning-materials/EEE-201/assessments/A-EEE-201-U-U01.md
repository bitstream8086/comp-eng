# EEE-201 — Unit assessment U01: DC circuit analysis

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** EEE-201 — Circuit Theory and Analysis  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-EEE-201-U-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Assess DC network analysis, equivalent circuits, systematic use of KCL/KVL and electrical power. Scored unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U01-T01 | LO-01 | U01-LO-01 | Apply circuit laws |
| U01-T02 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Solve multi-branch network |
| U01-T03 | LO-02 | U01-LO-02 | Construct equivalent circuit |

## 3. Task brief
1. A 12 V ideal source feeds a 6 Ω resistor. Find current, power dissipated and the energy dissipated over 5 s. (6)
2. A 24 V source feeds a series combination of 4 Ω and 8 Ω. Find total current, voltage across each resistor and verify KVL. (8)
3. Two resistors 4 Ω and 8 Ω are in parallel across 24 V. Find branch currents, equivalent resistance, source current and verify KCL. (8)
4. At a node, currents of 3 A and 2 A enter and one branch current leaves. Find that outgoing current and state the sign convention. (6)
5. A linear two-terminal network has open-circuit voltage 12 V and short-circuit current 3 A. Determine its Thevenin resistance and equivalent source. State the assumptions. (6)
6. Explain why an ideal source transformation preserves external terminal behaviour but does not preserve every internal quantity. (6)

## 4. Required evidence
Circuit diagrams; current/voltage/power/energy working; KCL/KVL checks; Thevenin equivalent; source-transformation explanation.

## 5. Marks and evaluation
| Task | Marks |
|---|---:|
| T01 | 6 |
| T02 | 8 |
| T03 | 8 |
| T04 | 6 |
| T05 | 6 |
| T06 | 6 |
| **Total** | **40** |

Complete = correct equivalent model and consistent reference directions; Partial = sound setup with material arithmetic/sign error; Not demonstrated = invalid or absent reasoning. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. I=2 A; P=24 W; energy=Pt=120 J.
2. R_total=12 Ω; I=2 A; drops 8 V and 16 V; 8+16=24 V.
3. Branch currents 6 A and 3 A; total 9 A; equivalent resistance 8/3 Ω; branch currents sum to 9 A.
4. KCL gives 5 A leaving.
5. R_th=V_oc/I_sc=4 Ω; Thevenin equivalent is 12 V in series with 4 Ω, assuming a linear network and consistent terminal/reference definitions.
6. The source transformation preserves terminal I–V behaviour for the external load; internal source and branch values can differ.

Self-check units, reference directions, energy versus power, KCL/KVL residuals, and the conditions under which Thevenin/source transformation applies.

## 7. Verification and reproducibility
All numerical results were checked. Thevenin result uses the stated linear-network assumption. No physical measurement is claimed.

## 8. Placement
Formative A-EEE-201-F-U01 during U01; unit A-EEE-201-U-U01 after U01; cumulative A-EEE-201-CUM-01 after U02.

## 9. Quality control and record
All U01 outcomes map to tasks. The 40-mark total was checked. Independent Academic, Pedagogical and Assessment review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, calculations and self-check criteria are supplied. AI does not grade.
