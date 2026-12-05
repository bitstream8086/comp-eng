# CPE-101 — Unit and final assessment U01: Digital logic and digital systems

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CPE-101 — Digital Logic and Digital Systems  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CPE-101-U-U01  
**Unit/session:** U01; U01-S01 to U01-S12.

## 1. Purpose and classification
Assess both course outcomes across all twelve sessions, including representation, Boolean reasoning, circuit design, sequential state and timing. This is the unit assessment and final whole-course assessment under the single-unit exception. **Marks:** 100. **Weighting:** 100%.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Explain representations/Boolean functions |
| T02 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Minimise/design combinational logic |
| T03 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Analyse arithmetic/multiplexer logic |
| T04 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Design sequential circuit |
| T05 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Analyse timing and verification evidence |

## 3. Task brief
1. **Representation and Boolean logic (20 marks).** Convert 23 decimal to 5-bit binary and hexadecimal. Construct the truth table for F=(A AND B) OR (NOT C); give a canonical sum-of-products expression.
2. **Minimisation and combinational design (20 marks).** Simplify F(A,B,C)=Σm(1,3,5,7) and describe a gate-level implementation. State how test vectors should cover all input combinations.
3. **Arithmetic and selection (20 marks).** Give truth tables/equations for a half adder and full adder. Explain how a 2:1 multiplexer selects between D0 and D1 and write its Boolean expression.
4. **Sequential design (20 marks).** Specify a 2-bit synchronous modulo-4 up-counter using two D flip-flops. Give next-state equations, state sequence and reset state.
5. **Timing and verification (20 marks).** Explain propagation delay, setup and hold requirements, and identify why a circuit can pass a functional truth table yet fail a timing requirement. Propose a simulator verification plan for one combinational and one sequential circuit.

Use U01 learning material and simulator laboratory records. Retain all equations, truth tables, circuit files or diagrams, test vectors and expected-versus-observed evidence. Simulation is not a physical measurement.

## 4. Required evidence
EVID-CPE-U01-01 representation/truth table; EVID-CPE-U01-02 minimised expression/gate network; EVID-CPE-U01-03 adder/multiplexer tables; EVID-CPE-U01-04 counter equations/state trace; EVID-CPE-U01-05 timing and verification plan.

## 5. Marks and evaluation

| Task | Marks |
|---|---:|
| T01 representation/Boolean | 20 |
| T02 minimisation/design | 20 |
| T03 arithmetic/selection | 20 |
| T04 sequential design | 20 |
| T05 timing/verification | 20 |
| **Total** | **100** |

Award marks for correct derivations, labelled variables, complete test coverage and explicit assumptions. For simulator evidence, full credit requires the file/model and reproducible expected/observed cases; an unsupported claim that a circuit works is insufficient. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
T01: 23=10111₂=17₁₆. For F=(A·B)+C', enumerate all eight A,B,C rows; canonical minterms are those rows where F=1. T02: Σm(1,3,5,7) is true whenever C=1, so F=C; implement with a direct C signal or equivalent buffer. A complete truth table checks all eight input combinations.
T03: Half adder: S=A XOR B, C=A·B. Full adder: S=A XOR B XOR Cin; Cout=AB+ACin+BCin. A 2:1 mux output is Y=(NOT S AND D0) OR (S AND D1).
T04: For Q1Q0, sequence 00→01→10→11→00. D0=NOT Q0; D1=Q1 XOR Q0. Asynchronous/synchronous reset implementation must match the stated flip-flop model; state the reset-to-00 assumption.
T05: Propagation delay is finite signal travel through a path; setup and hold specify data stability around the sampling edge. Functional truth-table correctness does not establish timing closure. A simulator plan enumerates all input combinations for combinational logic and applies clocked transitions/reset checks for the counter; simulated timing is bounded by model assumptions.

Self-check each minterm index convention, simplify only from the stated ordering, distinguish carry from sum, verify mux selection for S=0/1, step the counter through all four states and identify clock-edge assumptions.

## 7. Verification and reproducibility
Truth-table-derived expressions and counter equations were checked algebraically. The simulator plan is a specification; this document does not claim that the learner's circuit files have been executed or that any physical timing was measured. Independent technical review remains outstanding.

## 8. Placement
Entry readiness embedded before U01-S01; formative A-CPE-101-F-U01 during U01; unit/final A-CPE-101-U-U01 after U01; a separate cross-unit cumulative assessment is not applicable because this course has one unit.

## 9. Quality control and record
Both outcomes and all twelve sessions are sampled. The scoring total is 100. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Whole-course coverage, marks, truth-table/equation answers and simulator evidence criteria are specified. AI does not grade.
