# CSC-201 — Formative assessment U02: Algorithmic foundations

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-201-F-U02  
**Unit/session:** U02; all recorded U02 sessions.

## 1. Purpose and classification
Ungraded practice in algorithm analysis, searching/sorting, recursion, graph algorithms and algorithm-design reasoning as covered in U02. No marks or weighting.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U02-01 | LO-03 | U02-LO-01 | Analyse algorithm growth and correctness |
| F-U02-02 | LO-03, LO-04 | U02-LO-01, U02-LO-02 | Trace algorithmic methods |
| F-U02-03 | LO-04 | U02-LO-02 | Select an algorithm from problem constraints |

## 3. Task brief
1. Trace binary search for key 7 in sorted array [1,3,5,7,9,11], recording each examined midpoint.
2. Explain why merge sort has O(n log n) time in the standard comparison model and identify its auxiliary-space cost.
3. For an unweighted graph, explain the distinction between breadth-first and depth-first traversal and which naturally supports shortest paths by edge count.
4. State the role of a greedy-choice argument and an optimal-substructure argument in justifying algorithm design.
5. Give one situation in which a correct asymptotic analysis is not enough to choose between two implementations.

Retain traces, complexity analysis and algorithm-selection rationale.

## 4. Required evidence
Binary-search trace; merge-sort complexity explanation; graph traversal comparison; design-property explanation; implementation trade-off note.

## 5. Marks and evaluation
Ungraded formative; no marks or weighting.

## 6. Answer key and self-check
1. Midpoints: index 2 (value 5), then index 4 (value 9), then index 3 (value 7); key found.
2. Merge sort performs O(n) merge work at each of O(log n) levels and normally uses O(n) auxiliary storage for arrays.
3. BFS explores by increasing distance in edges and finds shortest paths in unweighted graphs. DFS explores deeply before backtracking and does not by itself guarantee shortest paths.
4. Greedy-choice reasoning shows a locally selected choice can be part of an optimum; optimal substructure shows an optimal solution contains optimal solutions to subproblems. A full proof must justify the conditions, not just name them.
5. Constants, cache locality, memory use, data distribution, implementation complexity and input scale can change practical choice.

Self-check binary-search intervals, recurrence/level reasoning, BFS distance property and distinction between a plausible heuristic and a proof.

## 7. Verification and reproducibility
The search trace and standard complexity statements were checked. No claim is made that code or performance benchmarks were executed.

## 8. Placement
Formative A-CSC-201-F-U02 during U02; unit A-CSC-201-U-U02 after U02; cumulative A-CSC-201-CUM-01 follows U02.

## 9. Quality control and record
U02 outcomes are sampled. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded, mapped and self-checkable; AI does not grade.
