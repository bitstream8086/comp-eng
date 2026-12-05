# MTH-102 — Formative assessment U01: Discrete structures and proof

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** MTH-102 — Discrete Mathematics and Proof  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-MTH-102-F-U01  
**Unit/session:** U01; U01-S01 to U01-S08.

## 1. Purpose and classification
Ungraded formative practice across logic, sets/relations, proof, induction, counting, graphs, number theory, recurrences and growth. No marks or weighting. Use during the unit before the scored whole-course assessment.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Translate statements and use logic/sets |
| F-U01-02 | LO-01 | U01-LO-02 | Classify relations and mappings |
| F-U01-03 | LO-02 | U01-LO-03 | Construct proof and induction steps |
| F-U01-04 | LO-03 | U01-LO-04 | Apply counting and graph reasoning |
| F-U01-05 | LO-04 | U01-LO-05 | Solve modular, recurrence and growth tasks |

## 3. Task brief
1. Write the negation of “Every integer has a greater integer” using quantifiers. State the domain.
2. On A={1,2,3,6}, examine the relation “a divides b”. Test reflexivity, symmetry, antisymmetry and transitivity.
3. Prove that the sum of two odd integers is even. Then outline the induction hypothesis and step for (1+3+cdots+(2n-1)=n^2).
4. From five distinct objects, count the number of ways to select two without order. For the undirected graph with vertices {A,B,C,D} and edges {AB,BC,CD}, identify a path from A to D and state whether the graph is connected.
5. Solve (3x\equiv6\pmod 9). Find the first four terms of (a_0=0, a_n=2a_{n-1}+1); conjecture a closed form and state how induction would verify it. Compare (n\log_2 n) with (n^2) for large n.

Retain working, definitions and explanations. These prompts cover the course scope but are practice, not scored assessment.

## 4. Required evidence
Truth/quantifier translation; relation-property table; proof/induction outline; counting and graph responses; modular/recurrence/growth work.

## 5. Marks and evaluation
Ungraded formative; no course weighting or pass/fail status.

## 6. Answer key and self-check
1. (exists x\in\mathbb Z\;\forall y\in\mathbb Z:(y\leq x)). This is false but is the correct logical negation.
2. Divisibility on this set is reflexive, antisymmetric and transitive, but not symmetric (1 divides 2; 2 does not divide 1). It is a partial order.
3. Let odd integers be (2a+1) and (2b+1); their sum is (2(a+b+1)). For induction, base n=1 gives 1=1²; assume the sum to n is n²; add (2(n+1)-1=2n+1) to obtain ((n+1)^2).
4. (inom52=10). A-B-C-D is a path and the graph is connected.
5. (3x-6) must be divisible by 9, so (x\equiv2\pmod3) (equivalently, x mod 9 is 2, 5 or 8). The recurrence terms are 0,1,3,7; the pattern is (a_n=2^n-1), verifiable by induction. (n\log_2 n) grows more slowly than (n^2), since ((n\log_2 n)/n^2=\log_2 n/n\to0).

Self-check: state domains; test every relation property from its definition; distinguish an example from a proof; identify whether counting order matters; and show congruence reasoning rather than guess residues.

## 7. Verification and reproducibility
The small-set relation, counting, graph, modular congruence and recurrence answers were checked algebraically. The growth comparison uses the standard limit (log n/n\to0). Independent subject review remains outstanding.

## 8. Placement
Entry readiness is embedded before U01-S01. Formative A-MTH-102-F-U01 occurs during U01. Unit/final A-MTH-102-U-U01 follows U01 and samples the entire single-unit course. No separate cross-unit cumulative assessment applies.

## 9. Quality control and record
All five unit outcomes and four course outcomes are represented. This is a formative instrument, not a course audit. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded, outcome-mapped and self-checkable; AI does not grade.
