# CSC-101 — Formative assessment U01: Programming and computational thinking

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-101 — Programming and Computational Thinking (C++17)  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-101-F-U01  
**Unit/session:** U01; U01-S01 to U01-S05.

## 1. Purpose and classification
Ungraded practice in values/types, expressions, control flow, functions, collections, recursion, I/O, tracing, invariants and testing. No marks or weighting.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Explain types/expressions and compilation |
| F-U01-02 | LO-02 | U01-LO-02 | Trace control and functions |
| F-U01-03 | LO-02 | U01-LO-02 | Use collections/I/O and recursion |
| F-U01-04 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Test/debug and explain program state |

## 3. Task brief
1. For the declaration int x=4; double y=x/3;, state y and explain why. Rewrite the expression to perform floating-point division.
2. Trace a loop that adds integers from 1 through 4; show the accumulator after each iteration.
3. Give the function signature and one-sentence responsibility of a function that returns the largest element in a non-empty vector of integers.
4. Explain why an empty vector must be handled before accessing element zero.
5. State two tests for a function that returns the sum of values in a vector, including an empty-input case if the function contract permits it.

Retain traces, code snippets and test rationale.

## 4. Required evidence
Expression/type explanation; loop trace; function interface; empty-input reasoning; test table.

## 5. Marks and evaluation
Ungraded formative; no weighting or pass/fail result.

## 6. Answer key and self-check
1. Integer division is evaluated first, so the result is 1 converted to double. Cast one operand to double before division to obtain approximately 1.3333.
2. Accumulator sequence: 1, 3, 6, 10.
3. An appropriate interface is int maximum(const std::vector<int>& values). Its contract must state that input is non-empty or define an empty-input result.
4. Element zero does not exist for an empty vector; check emptiness or use a defined optional/error contract first.
5. Test a typical vector such as {2, -1, 4} giving 5; test a single-element vector; test empty only if the specification defines its behaviour.

Self-check type conversions, loop bounds, function contract, preconditions and expected test outputs. Compile under the course C++17 toolchain before claiming execution evidence.

## 7. Verification and reproducibility
Trace answers and examples were checked manually. No code execution is claimed in this formative document.

## 8. Placement
Entry readiness before U01-S01; formative A-CSC-101-F-U01 during U01; unit A-CSC-101-U-U01 after U01; cumulative A-CSC-101-CUM-01 after U02.

## 9. Quality control and record
Both U01 outcomes are sampled. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded and self-checkable; AI does not grade.
