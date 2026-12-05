# MTH-102 — Unit and final assessment U01: Discrete structures and proof

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** MTH-102 — Discrete Mathematics and Proof  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-MTH-102-U-U01  
**Unit/session:** U01; U01-S01 to U01-S08.

## 1. Purpose and classification
Assess all four course outcomes and five unit outcomes across the complete single unit. Written mathematical assessment; **100 marks, 100% course weighting**. This unit assessment also serves as the final course assessment under the single-unit exception.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Translate propositions/quantifiers and sets |
| T02 | LO-01 | U01-LO-02 | Test relation properties and mappings |
| T03 | LO-02 | U01-LO-03 | Construct valid proof and induction |
| T04 | LO-03 | U01-LO-04 | Solve counting and graph problems |
| T05 | LO-04 | U01-LO-05 | Apply modular arithmetic, recurrence and growth |

## 3. Task brief
Answer all five tasks and show definitions, assumptions and intermediate reasoning.

**T01 — Logic and structures (20 marks).**
(a) Construct truth tables for (p\to q) and (\neg p\lor q), then state their relationship. (8)
(b) Negate “For every integer n, there exists an integer m such that m>n” using quantifiers. (4)
(c) Let A={1,2,3}. Write the power set and determine the cardinality of A×A. (4)
(d) Give a function from A to {0,1} that is not injective; identify two inputs with the same output. (4)

**T02 — Relations and order (15 marks).**
On A={1,2,3,6}, define aRb iff a divides b. Test reflexivity, symmetry, antisymmetry and transitivity with definitions and a counterexample for every property that fails. State whether R is an equivalence relation or partial order. (15)

**T03 — Proof and induction (25 marks).**
(a) Prove that the square of every odd integer is odd. (8)
(b) Prove by induction that (1+3+\cdots+(2n-1)=n^2) for every positive integer n. (12)
(c) Explain why checking the first six cases is not a proof of the universal statement. (5)

**T04 — Counting and graphs (20 marks).**
(a) A code uses three distinct letters chosen from five, with order significant. Count the codes. (6)
(b) The same three letters are selected without regard to order. Count the selections. (4)
(c) For vertices {A,B,C,D,E} and edges {AB,BC,CD,DE,EA}, state the degree of each vertex and give one cycle. (6)
(d) State whether the graph is connected and justify. (4)

**T05 — Number theory, recurrences and growth (20 marks).**
(a) Use the Euclidean algorithm to find gcd(84,30). (5)
(b) Solve (3x\equiv6\pmod9) and give the residue classes modulo 9. (5)
(c) For (a_0=0, a_n=2a_{n-1}+1), derive the first four terms and prove (a_n=2^n-1). (6)
(d) State which grows faster, (n\log_2 n) or (n^2), and justify using a ratio. (4)

## 4. Required evidence
- EVID-MTH102-01: truth tables, quantifier translation and set/function representations.
- EVID-MTH102-02: relation-property table and classification.
- EVID-MTH102-03: parity and induction proofs.
- EVID-MTH102-04: counting, graph degree and connectivity work.
- EVID-MTH102-05: Euclidean algorithm, congruence solution, recurrence proof and growth comparison.

All working must be retained. A correct final answer without required proof or justification is incomplete.

## 5. Marks and evaluation criteria

| Task | Marks | Course outcome |
|---|---:|---|
| T01 | 20 | LO-01 |
| T02 | 15 | LO-01 |
| T03 | 25 | LO-02 |
| T04 | 20 | LO-03 |
| T05 | 20 | LO-04 |
| **Total** | **100** | **100% course weighting** |

Award method marks only where the required reasoning is shown. For proof tasks: Complete = assumptions, valid inference and conclusion are explicit; Partial = main idea is valid but has a gap; Not demonstrated = invalid or absent proof. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
**T01.** Truth tables for implication and (
eg p\lor q) match in all four cases; the statements are logically equivalent. The negation is (exists n\in\mathbb Z\;\forall m\in\mathbb Z:(m\leq n)). (mathcal P(A)=\{\varnothing,\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\}), cardinality 8. A non-injective function example: f(1)=0, f(2)=0, f(3)=1.
**T02.** Divisibility on A is reflexive, antisymmetric and transitive; not symmetric because 1R2 but not 2R1. It is not an equivalence relation; it is a partial order.
**T03(a).** Let n=2k+1. Then n²=4k²+4k+1=2(2k²+2k)+1, odd. **T03(b).** Base n=1: 1=1². Assume sum through n equals n². Add 2n+1 to obtain n²+2n+1=(n+1)². Conclude by induction. First six checks alone do not prove all positive integers.
**T04.** Ordered codes: 5·4·3=60. Unordered selections: (inom53=10). The graph is a 5-cycle; every vertex has degree 2; one cycle is A-B-C-D-E-A. It is connected because each vertex is reachable from each other along the cycle.
**T05.** 84=2·30+24; 30=1·24+6; 24=4·6, so gcd=6. (3x\equiv6\pmod9) gives (x\equiv2\pmod3); modulo 9 the residues are 2,5,8. Recurrence terms: 0,1,3,7; if (a_{n-1}=2^{n-1}-1), then (a_n=2(2^{n-1}-1)+1=2^n-1), with base (a_0=0). Ratio (n\log_2 n/n^2=\log_2 n/n\to0), so (n^2) grows faster.

Self-check domains, definitions, quantifier negation, relation counterexamples, proof validity, order in counting, graph connectivity, Euclidean remainders, modular residue classes and recurrence indices.

## 7. Verification, reproducibility and safety
The mark totals and worked solutions were checked internally. Graph degrees, Euclidean algorithm, modular residues and recurrence algebra were recalculated. No software or laboratory is needed. Independent subject review remains outstanding.

## 8. Placement and coverage
Entry readiness is embedded before U01-S01. Formative A-MTH-102-F-U01 is used during the unit. A-MTH-102-U-U01 follows the unit and samples all five unit outcomes, all four course outcomes and early-session foundations. The course has one unit; a separate cross-unit cumulative assessment is not applicable.

## 9. Quality control and record
Two-way mapping is present from tasks to outcomes and outcomes to tasks. The 100-mark total and answer key were internally checked. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Whole-course coverage, 100 marks, worked solutions and self-check criteria are supplied. AI does not grade.
