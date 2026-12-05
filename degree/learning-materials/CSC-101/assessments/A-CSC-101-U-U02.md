# CSC-101 — Unit assessment U02: Data representation

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-101 — Programming and Computational Thinking (C++17)  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-101-U-U02  
**Unit/session:** U02; U02-S01 to U02-S04.

## 1. Purpose and classification
Assess binary/hexadecimal conversion, signed/unsigned integer representation, character encoding, floating-point precision and safe numeric-limit inspection. Unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U02-T01 | LO-03 | U02-LO-01 | Convert binary/hex/decimal |
| U02-T02 | LO-03 | U02-LO-01 | Analyse signed and character representations |
| U02-T03 | LO-04 | U02-LO-02 | Explain floating-point precision |
| U02-T04 | LO-04 | U02-LO-02 | Use C++ numeric limits and interpret safe output |

## 3. Task brief
1. Convert decimal 173 to 8-bit binary and hexadecimal; show place values. (8)
2. Represent −37 in 8-bit two's complement. State the unsigned and signed 8-bit ranges and explain which bit patterns differ in interpretation. (10)
3. Unicode code point U+0041 is the Latin capital letter A. State its UTF-8 byte sequence and explain the difference between a code point and an encoded byte sequence. (6)
4. Explain why exact equality is not a reliable general test for floating-point results such as 0.1 + 0.2 and 0.3. State one suitable comparison approach. (8)
5. Write C++17 statements that obtain the minimum and maximum for int using numeric_limits; explain why signed overflow must not be used as a normal wraparound mechanism. (8)

Retain all calculations and code snippets. If running a program, record compiler/environment and exact output; do not claim a runtime test without evidence.

## 4. Required evidence
Conversion table; signed representation and ranges; UTF-8 encoding note; floating-point comparison explanation; C++17 numeric-limit snippet and overflow note.

## 5. Marks and evaluation

| Task | Marks |
|---|---:|
| T01 | 8 |
| T02 | 10 |
| T03 | 6 |
| T04 | 8 |
| T05 | 8 |
| **Total** | **40** |

Complete = correct bit pattern/encoding and technically accurate interpretation; Partial = main idea correct with a material bit/range/explanation error; Not demonstrated = absent or incorrect. No pass threshold is imposed.

## 6. Answer key, solution and self-check
173 = 128+32+8+4+1 = 10101101₂ = AD₁₆. +37 is 00100101; invert to 11011010 and add 1 to obtain 11011011₂ for −37. Unsigned range is 0–255; signed range is −128–127. U+0041 is encoded as UTF-8 byte 0x41; a code point is an abstract Unicode value, while an encoding maps it to bytes. A relative/absolute tolerance comparison is preferable to exact equality when appropriate to the scale and application. Example:

~~~cpp
#include <limits>
auto lo = std::numeric_limits<int>::min();
auto hi = std::numeric_limits<int>::max();
~~~

Signed overflow in C++ is undefined behaviour; do not rely on wraparound. Unsigned arithmetic has defined modulo behaviour, but that does not make it interchangeable with signed arithmetic.

Self-check 8-bit width, two's-complement complement-plus-one, byte/code-point distinction, floating tolerance rationale and signed-overflow rules.

## 7. Verification and reproducibility
Conversion and code-point encoding were checked. The comparison method is conceptual and requires a tolerance chosen from the task's error scale; no universal epsilon is asserted.

## 8. Placement
Entry before U02-S01; formative A-CSC-101-F-U02 during U02; unit A-CSC-101-U-U02 after U02; cumulative A-CSC-101-CUM-01 after U02.

## 9. Quality control and record
Both U02 outcomes map to tasks. Independent Academic, Pedagogical, Assessment and Technical review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, answer material, outcome mapping and self-check criteria are supplied. AI does not grade.
