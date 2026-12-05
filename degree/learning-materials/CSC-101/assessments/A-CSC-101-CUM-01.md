# CSC-101 — Cumulative assessment: Programming and data representation

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-101 — Programming and Computational Thinking (C++17)  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-101-CUM-01  
**Units:** U01 Programming and Computational Thinking; U02 Data Representation and Translation.

## 1. Purpose and classification
Assess all four course outcomes through a small C++17 program and a representation-analysis record. Cumulative assessment; **60 marks, 40% course weighting**. It integrates both units.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome(s) | Performance |
|---|---|---|---|
| CUM-T01 | LO-01 | U01-LO-01 | Explain program model and conversion |
| CUM-T02 | LO-02 | U01-LO-02 | Implement and test a program |
| CUM-T03 | LO-03 | U02-LO-01 | Convert and interpret integer representation |
| CUM-T04 | LO-04 | U02-LO-02 | Analyse numeric precision and limits |

## 3. Task brief
Create a C++17 command-line utility that:
1. Reads a non-negative integer in decimal and prints its binary and hexadecimal representation for values in the range 0–255. (18)
2. Uses named functions and a loop; rejects malformed/out-of-range input without performing unsafe arithmetic. (8)
3. Provides tests for 0, 1, 45, 173, 255, −1 and 256, with expected acceptance/rejection and representation outputs. (10)
4. Explains the relationship between the decimal value, bit pattern and output string, and identifies how fixed-width signed interpretation differs for selected bit patterns. (10)
5. Provides a short note explaining why a floating-point mean or calculation should be interpreted with finite precision and how a tolerance should be selected. (8)
6. Retains compile/run evidence or clearly labels any code as unexecuted; includes one limitation of the utility. (6)

Use C++17, standard-library facilities and the course toolchain. Retain source, test table, output and explanation. Do not claim compiler/sanitizer success without actual output.

## 4. Required evidence
Source code; function/loop design note; test cases/outputs; representation explanation; numeric-precision note; reproducibility record.

## 5. Marks and evaluation

| Component | Marks |
|---|---:|
| Correct conversion algorithm and outputs | 18 |
| Decomposition, input validation and safe bounds | 8 |
| Test design and expected cases | 10 |
| Representation analysis | 10 |
| Floating-point precision/tolerance explanation | 8 |
| Reproducibility record and limitation | 6 |
| **Total** | **60** |

Complete = all valid inputs handled and invalid inputs rejected, with tests and explanations; Partial = mostly correct but one material representation, validation or test gap; Not demonstrated = absent or materially unsafe/incorrect. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
For 0–255, a robust conversion repeatedly records n modulo 2 and divides by 2, then reverses the collected bits; hexadecimal can use the corresponding base-16 digits or stream formatting. For zero, handle the empty digit sequence explicitly and output "0". Expected representations:
- 0 → 0 / 0
- 1 → 1 / 1
- 45 → 101101 / 2D
- 173 → 10101101 / AD
- 255 → 11111111 / FF

−1 and 256 are rejected by the stated range. A bit pattern has a value only under a specified representation; for example 11111111 is 255 unsigned but −1 in 8-bit two's complement. Floating-point output is an approximation; tolerance must reflect the problem scale and required accuracy. A limitation is the fixed 0–255 domain.

Self-check every input boundary, zero case, output width, hexadecimal letter case, function contract and exact recorded environment.

## 7. Verification and reproducibility
Expected representations were checked by place-value expansion. No program execution is claimed by this answer key; the learner records their own actual compiler/runtime result. Independent technical review remains outstanding.

## 8. Placement
Entry embedded; formative A-CSC-101-F-U01/U02 during units; unit A-CSC-101-U-U01/U02 after each; cumulative A-CSC-101-CUM-01 follows U02 and samples both units and all four outcomes.

## 9. Quality control and record
All four outcomes and both units are mapped. Independent Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Cumulative task, 60 marks, solutions, test cases and self-check criteria are supplied. AI does not grade.
