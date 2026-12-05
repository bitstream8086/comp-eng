# CSC-202 — Formative assessment U01: Software construction and testing

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-202 — Software Construction, Testing and Maintenance  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-202-F-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Ungraded practice in modular design, interfaces, implementation, compilation, testing, debugging, build structure and maintenance. No marks or weighting.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Define module responsibilities and interfaces |
| F-U01-02 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Trace build/test workflow and diagnose faults |
| F-U01-03 | LO-02 | U01-LO-02 | Design tests and maintenance changes |

## 3. Task brief
1. For a small program that computes minimum, maximum, sum and mean, propose separate responsibilities for interface, implementation and command-line entry point.
2. Explain the difference between a declaration in a header and a definition in a source file. State one reason to avoid defining a non-inline function in a header included by multiple source files.
3. Given a function that returns the mean of a vector, identify tests for empty, one-element, repeated, negative and mixed-sign input.
4. A test fails only when the input is empty. Describe a debugging process that isolates the contract violation without changing unrelated code.
5. Explain the roles of a build configuration, compiler, linker and unit-test executable.

Retain interface sketches, source-file map, test table and debugging record.

## 4. Required evidence
Module/interface sketch; declaration/definition explanation; test matrix; debugging plan; build and test workflow explanation.

## 5. Marks and evaluation
Ungraded formative; no marks or weighting.

## 6. Answer key and self-check
A clean design gives each module one responsibility and exposes a documented function contract. The header declares the interface; the source file defines the function. A non-inline external definition in a multiply included header can violate the one-definition rule at link time. The test matrix should state expected outputs or defined errors for each input class. Debugging should reproduce the failure, reduce it to a minimal case, inspect preconditions and state, fix the cause, then rerun focused and regression tests. Build configuration describes targets/dependencies/options; compiler translates source; linker resolves symbols; test executable runs the test cases.

Self-check interface consistency, linkage, contract boundaries, expected results, reproducibility and regression coverage.

## 7. Verification and reproducibility
The software-construction concepts and sample test categories were checked against standard C++ build/test practice. No execution or benchmark is claimed by this formative record.

## 8. Placement
Entry readiness embedded; formative A-CSC-202-F-U01 during the unit; unit/final A-CSC-202-U-U01 after U01. A separate cumulative assessment is not applicable under the single-unit exception.

## 9. Quality control and record
Both course outcomes are sampled. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded, mapped and self-checkable; AI does not grade.
