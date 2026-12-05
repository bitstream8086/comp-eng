# CPE-101 — Formative assessment U01: Digital logic and digital systems

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CPE-101 — Digital Logic and Digital Systems  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CPE-101-F-U01  
**Unit/session:** U01; U01-S01 to U01-S12.

## 1. Purpose and classification
Ungraded practice in number representations, Boolean algebra, truth tables, minimisation, gates, combinational circuits, adders, multiplexers, storage, state machines and timing. No marks or weighting.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Explain binary/Boolean representations |
| F-U01-02 | LO-01 | U01-LO-01 | Analyse gates and truth tables |
| F-U01-03 | LO-02 | U01-LO-02 | Design combinational circuit |
| F-U01-04 | LO-02 | U01-LO-02 | Explain sequential state/timing |

## 3. Task brief
1. Convert 13 decimal to 4-bit binary; state why four bits are sufficient for values 0–15.
2. Write the truth table for A XOR B and express it as a sum of minterms.
3. Give the Boolean expression for a 2-bit equality comparator with inputs A1,A0 and B1,B0.
4. State the output sequence of a 2-bit modulo-4 binary counter starting at 00 and incrementing on each active clock edge.
5. Explain setup time and propagation delay in a synchronous circuit.

Retain tables, expressions and brief explanations.

## 4. Required evidence
Conversion record; truth table/minterm expression; comparator expression; state sequence; timing explanation.

## 5. Marks and evaluation
Ungraded formative; no course weighting.

## 6. Answer key and self-check
13 = 1101₂; four bits represent 2⁴=16 patterns, 0–15. XOR outputs 0,1,1,0 for 00,01,10,11 and minterms are A'B+AB'. Equality is (A1 XNOR B1) AND (A0 XNOR B0). Modulo-4 sequence: 00→01→10→11→00. Setup time is the required stability interval before a clock edge; propagation delay is the time for a change at an input/clock to affect an output, depending on the circuit element/path.

Self-check bit order, truth-table rows, XNOR equality conditions, state wraparound and timing definitions.

## 7. Verification and reproducibility
Boolean expressions and state sequence were checked by truth-table enumeration. No physical measurement is claimed.

## 8. Placement
Entry readiness embedded before U01-S01; formative A-CPE-101-F-U01 during U01; unit/final A-CPE-101-U-U01 after U01. No separate cross-unit cumulative assessment applies because this course has one unit.

## 9. Quality control and record
Both outcomes are sampled. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded and self-checkable; AI does not grade.
