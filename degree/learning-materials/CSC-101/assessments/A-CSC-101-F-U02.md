# CSC-101 — Formative assessment U02: Data representation

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-101 — Programming and Computational Thinking (C++17)  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-101-F-U02  
**Unit/session:** U02; U02-S01 to U02-S04.

## 1. Purpose and classification
Ungraded practice in binary/hexadecimal conversion, signed/unsigned representation, character encodings, floating-point precision and numeric limits. No marks or weighting.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U02-01 | LO-03 | U02-LO-01 | Convert integer representations |
| F-U02-02 | LO-03 | U02-LO-01 | Explain signed representation and encodings |
| F-U02-03 | LO-04 | U02-LO-02 | Interpret floating-point precision |
| F-U02-04 | LO-04 | U02-LO-02 | Inspect type limits safely |

## 3. Task brief
1. Convert 45 decimal to binary and hexadecimal.
2. Express −13 in 8-bit two's-complement form.
3. State the value range of an unsigned 8-bit integer and a signed 8-bit two's-complement integer.
4. Explain why 0.1 + 0.2 may not compare exactly equal to 0.3 in binary floating-point arithmetic.
5. Identify one appropriate C++17 standard-library query for an integer type's minimum and maximum values.

## 4. Required evidence
Conversion working, two's-complement method, range comparison, floating-point explanation and C++ type-limits note.

## 5. Marks and evaluation
Ungraded formative; no weighting.

## 6. Answer key and self-check
45 decimal = 00101101₂ = 2D₁₆. For −13, +13 is 00001101; invert to 11110010 and add 1, giving 11110011. Unsigned 8-bit range is 0–255; signed two's-complement 8-bit range is −128–127. 0.1 and 0.2 do not have finite binary fractions, so stored approximations may not sum to the stored approximation of 0.3. The C++ standard library provides numeric_limits<T>::min() and max() for type limits (for floating point, min() is the smallest positive normal value, so lowest() gives the most negative finite value).

Self-check bit width, sign-extension assumptions, range endpoints and the difference between floating-point approximation and decimal arithmetic.

## 7. Verification and reproducibility
Integer conversions and two's-complement negation were checked. The floating-point example is a representation explanation; no particular platform output is asserted.

## 8. Placement
Entry retrieval before U02-S01; formative A-CSC-101-F-U02 during U02; unit A-CSC-101-U-U02 after U02; cumulative A-CSC-101-CUM-01 after U02.

## 9. Quality control and record
Both U02 outcomes are sampled. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Formative, ungraded and self-checkable; AI does not grade.
