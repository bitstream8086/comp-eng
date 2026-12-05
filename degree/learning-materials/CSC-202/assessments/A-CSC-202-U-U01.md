# CSC-202 — Unit and final assessment U01: Software construction and testing

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-202 — Software Construction, Testing and Maintenance  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-202-U-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Assess modular software design, interface contracts, implementation quality, reproducible builds, testing and maintenance. This single-unit assessment is also the final course assessment. **Marks:** 100. **Course weighting:** 100%.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Design modules and interfaces |
| T02 | LO-01 | U01-LO-01 | Implement a documented function contract |
| T03 | LO-02 | U01-LO-02 | Build and test a modular project |
| T04 | LO-02 | U01-LO-02 | Debug and maintain software |

## 3. Task brief
Use the provided project structure or construct an equivalent small C++ project that summarises a sequence of integers. It must:
1. Define a clear public interface for computing minimum, maximum and mean; specify behaviour for empty input. (15)
2. Separate interface, implementation and program/test entry points into appropriate source files. (15)
3. Provide a reproducible build configuration and explain the target/dependency structure. (15)
4. Implement tests for empty, single-element, all-equal, mixed-sign and boundary-sized inputs. Include expected results and explain the coverage. (20)
5. Diagnose and correct one supplied or deliberately introduced defect, retaining the failing case, correction rationale and regression result. (15)
6. Produce a concise maintenance note identifying one future requirement change, affected module/interface and compatibility concern. (10)
7. Record the exact compiler/build/test commands and actual outputs, or explicitly label any unavailable execution evidence as not run. (10)

Retain source files, interface documentation, build configuration, test table, correction record and maintenance note. Use the course's C++ toolchain and warning settings. Do not claim a build or test passed without the actual output.

## 4. Required evidence
EVID-CSC202-01 interface/contract; EVID-CSC202-02 source/module layout; EVID-CSC202-03 build configuration; EVID-CSC202-04 test cases/results; EVID-CSC202-05 defect diagnosis and regression; EVID-CSC202-06 maintenance note; EVID-CSC202-07 reproducibility record.

## 5. Marks and evaluation
| Component | Marks |
|---|---:|
| Interface and contract | 15 |
| Modular source organisation | 15 |
| Reproducible build configuration | 15 |
| Test design, expected results and coverage | 20 |
| Defect diagnosis and regression evidence | 15 |
| Maintenance/compatibility analysis | 10 |
| Reproducibility record | 10 |
| **Total** | **100** |

Complete = interface is coherent, build is reproducible, test expectations match the contract and the correction is demonstrated; Partial = workable design with a material gap; Not demonstrated = absent or inconsistent evidence. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
A suitable interface accepts a const reference to the input collection and returns a clearly defined result or status. Empty-input behaviour must be explicit; it must not silently read the first element. The implementation belongs in a source file and its public declaration in a header. The build target must include all required translation units and link the test executable against the implementation. Test cases must verify both typical and boundary behaviour. A defect record identifies the failing input, observed/expected mismatch, root cause, correction and regression result. A maintenance note identifies which interface changes, whether compatibility is preserved and which tests must be extended.

Example expectations for a mean/minimum/maximum summary:
- empty input: defined error/status, no element access;
- {5}: minimum=5, maximum=5, mean=5;
- {4,4,4}: all summary values=4;
- {-3,2,7}: min=-3, max=7, mean=2.

The learner's actual compiler and test output is the evidence for successful execution; this answer key does not claim the generated reference project has been built in the learner's environment.

Self-check contract completeness, translation-unit boundaries, build dependencies, expected values, regression-test preservation and compatibility statements.

## 7. Verification and reproducibility
The expected summary values are internally checked. The assessment requires the learner to retain actual build and test outputs; no execution result is inferred from the existence of source files.

## 8. Placement
Entry readiness is embedded before U01. Formative A-CSC-202-F-U01 occurs during the unit. A-CSC-202-U-U01 follows U01 and samples both course outcomes and the full unit. A separate cumulative assessment is not applicable because this course contains one unit.

## 9. Quality control and record
All course outcomes and the single unit are mapped. Raw marks total 100. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Whole-course coverage, marks, self-check criteria and reproducibility requirements are supplied. AI does not grade.
