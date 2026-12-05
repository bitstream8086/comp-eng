# CSC-101 — Unit assessment U01: Programming and computational thinking

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-101 — Programming and Computational Thinking (C++17)  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-101-U-U01  
**Unit/session:** U01; U01-S01 to U01-S05.

## 1. Purpose and classification
Assess programming concepts and the design, implementation, tracing, testing and debugging of small C++17 programs. Scored unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U01-T01 | LO-01 | U01-LO-01 | Explain type/expression and compilation behaviour |
| U01-T02 | LO-02 | U01-LO-02 | Implement a function-based program |
| U01-T03 | LO-02 | U01-LO-02 | Test, trace and debug behaviour |
| U01-T04 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Explain state/invariant |

## 3. Task brief
1. Explain the result of int a=7; int b=2; double c=a/b; and correct the expression for floating-point division. (6)
2. Write a C++17 function with this interface:
   bool summarise(const std::vector<int>& values, int& minimum, int& maximum, double& mean)
   It returns false for an empty vector; otherwise fills the three outputs and returns true. Use a sufficiently wide accumulator for the sum. (18)
3. Give tests for empty, one-element and mixed positive/negative inputs; calculate expected outputs for {-3, 2, 7}. (8)
4. Explain one invariant maintained by the loop and one reason input validation matters. (8)

Retain source code, build command/output, tests and a short explanation. Use C++17 and the repository's specified warning/sanitizer flags. If execution is unavailable, label code evidence as unexecuted and do not claim tests passed.

## 4. Required evidence
EVID-CSC-U01-01 expression/type explanation; EVID-CSC-U01-02 complete source and function contract; EVID-CSC-U01-03 test cases and outputs; EVID-CSC-U01-04 loop invariant and input-validation note.

## 5. Marks and evaluation criteria

| Component | Marks |
|---|---:|
| T01 type/expression explanation | 6 |
| T02 function contract and empty case | 3 |
| T02 min/max and accumulation logic | 8 |
| T02 mean calculation and output logic | 4 |
| T02 clarity/compilable C++17 structure | 3 |
| T03 test selection and expected results | 8 |
| T04 invariant and validation reasoning | 8 |
| **Total** | **40** |

Open code criteria: Complete = meets contract and behaves correctly on stated cases; Partial = core approach is valid but has a material edge-case or implementation gap; Not demonstrated = fails the contract or is absent. Marks require evidence, not claimed intent.

## 6. Answer key, solution and self-check
T01: integer division produces 3, then conversion gives 3.0; cast one operand to double before division to obtain 3.5.

A reference implementation for T02:

~~~cpp
#include <vector>

bool summarise(const std::vector<int>& values,
               int& minimum, int& maximum, double& mean) {
    if (values.empty()) return false;

    minimum = values.front();
    maximum = values.front();
    long long total = 0;

    for (int value : values) {
        if (value < minimum) minimum = value;
        if (value > maximum) maximum = value;
        total += value;
    }

    mean = static_cast<double>(total) /
           static_cast<double>(values.size());
    return true;
}
~~~

For {-3, 2, 7}, minimum is −3, maximum is 7, total is 6 and mean is 2.0. Empty input returns false without reading an element. A loop invariant is that after processing the first k elements, total is their sum and minimum/maximum are their extrema. Validation prevents invalid input from being treated as valid data; exact handling belongs to the program contract.

Self-check reference values, vector empty handling, conversion order, loop invariant and test coverage. This answer is a reference, not evidence that the learner's own copy was compiled.

## 7. Verification and reproducibility
The reference algorithm was reviewed by manual tracing for empty and mixed values; its output for {-3, 2, 7} is checked. No compiler execution is claimed by this assessment record; retain the learner's actual compiler output separately.

## 8. Placement
Entry readiness before U01-S01; formative A-CSC-101-F-U01 during U01; unit A-CSC-101-U-U01 after U01; cumulative A-CSC-101-CUM-01 after U02.

## 9. Quality control and record
Both U01 outcomes are assessed. The model code and task marks were internally checked. Independent Academic, Pedagogical, Assessment and Technical review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, source reference, expected outputs and self-marking criteria are supplied. AI does not grade.
