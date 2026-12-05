# CSC-201 — Unit assessment U02: Algorithmic foundations

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-201-U-U02  
**Unit/session:** U02; all recorded U02 sessions.

## 1. Purpose and classification
Assess algorithm analysis, searching/sorting, recursion and graph/algorithm-design methods within the approved U02 scope. Scored unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U02-T01 | LO-03 | U02-LO-01 | Analyse asymptotic complexity |
| U02-T02 | LO-03 | U02-LO-01 | Trace and justify search/sort algorithms |
| U02-T03 | LO-04 | U02-LO-02 | Apply graph/algorithm-design reasoning |

## 3. Task brief
1. For \(T(n)=2T(n/2)+n\), with T(1)=1 and n a power of two, derive the asymptotic order using a recursion-tree or recurrence argument. (8)
2. Trace binary search for 23 in [2,5,8,12,17,23,31,40,51], showing low/high/mid indices until found. State the time complexity and required input condition. (8)
3. Explain the invariant maintained by insertion sort and determine its worst-case time complexity. (8)
4. Given an unweighted graph with edges AB, AC, BD, CE, DE, perform BFS from A using alphabetical neighbour order; give the visit order and shortest edge distances. (8)
5. Compare BFS and DFS and explain why BFS finds a shortest path by edge count in an unweighted graph. State one limitation of applying the same claim to weighted edges. (8)

Retain recurrence work, search trace, sorting invariant and graph traversal queue/visited table.

## 4. Required evidence
Recurrence derivation; binary-search trace; insertion-sort invariant; BFS trace and distances; graph-algorithm interpretation.

## 5. Marks and evaluation
| Task | Marks |
|---|---:|
| T01 | 8 |
| T02 | 8 |
| T03 | 8 |
| T04 | 8 |
| T05 | 8 |
| **Total** | **40** |

Complete = correct reasoning, trace and stated assumptions; Partial = correct approach with material arithmetic, invariant or traversal error; Not demonstrated = absent or invalid. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. Each recursion level has total work proportional to n and there are log₂n levels; total is Θ(n log n).
2. Midpoints: index 4 value 17, then index 6 value 31, then index 5 value 23. Sorted array and random access are required; time O(log n).
3. Before each outer pass, the prefix before index i is sorted and contains the same elements as the original prefix. Worst case (reverse order) is Θ(n²).
4. Starting A, alphabetically enqueue B,C; visit B then D; visit C then E; D/E already queued or visited. BFS order A,B,C,D,E. Distances: A0; B1; C1; D2; E2.
5. BFS explores vertices in nondecreasing edge distance from A; its first discovery path therefore uses the fewest edges. For weighted edges, minimum number of edges need not minimise total weight; use an appropriate weighted shortest-path algorithm.

Self-check recurrence level cost, binary-search bounds, insertion-sort prefix invariant, neighbour-order rule and weighted/unweighted distinction.

## 7. Verification and reproducibility
The recurrence, search trace, insertion-sort invariant and BFS order/distances were checked manually. Neighbour ordering is fixed as alphabetical in the task. No runtime benchmark is claimed.

## 8. Placement
Formative A-CSC-201-F-U02 during U02; unit A-CSC-201-U-U02 after U02; cumulative A-CSC-201-CUM-01 follows U02 and samples both units.

## 9. Quality control and record
U02 outcomes are mapped to tasks and evidence. Total is 40 marks. Independent Academic, Curriculum, Pedagogical and Assessment review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, worked traces and answer guidance are supplied. AI does not grade.
