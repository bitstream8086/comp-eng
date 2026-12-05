# CSC-201 — Unit assessment U01: Data structures and complexity

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-201-U-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Assess data-structure interfaces, operation traces, invariants, implementation reasoning and complexity analysis. Scored unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U01-T01 | LO-01 | U01-LO-01 | Select and justify an abstract data type |
| U01-T02 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Trace and reason about operations/invariants |
| U01-T03 | LO-02 | U01-LO-02 | Analyse time and space complexity |

## 3. Task brief
1. A service processes the most recently submitted unfinished request first. Identify an appropriate abstract data type, define its core operations and trace: insert A, insert B, remove, inspect next. (8)
2. A linked list initially contains 2→5→9. Describe the pointer/reference changes required to insert 7 between 5 and 9, then state the invariant that must remain true. (8)
3. A binary search tree is built by inserting 8, 4, 12, 2, 6, 10, 14 in that order. Draw the tree, give an inorder traversal and state the search path for 10. (8)
4. Compare array-backed and node-linked representations for append, front insertion, indexed access and storage overhead. State assumptions about capacity and tail pointers. (8)
5. Give the worst-case time complexity of linear search, binary search on a sorted array, and a tree search in an unbalanced binary search tree. Explain why balanced-tree assumptions matter. (8)

Retain diagrams, traces, operation tables and complexity justifications.

## 4. Required evidence
EVID-CSC201-U01-01 ADT interface/trace; EVID-CSC201-U01-02 linked insertion/invariant; EVID-CSC201-U01-03 BST/traversals; EVID-CSC201-U01-04 representation comparison; EVID-CSC201-U01-05 complexity analysis.

## 5. Marks and evaluation
| Task | Marks |
|---|---:|
| T01 | 8 |
| T02 | 8 |
| T03 | 8 |
| T04 | 8 |
| T05 | 8 |
| **Total** | **40** |

Complete = correct operation sequence/structure and justified complexity; Partial = valid method with an important trace or condition error; Not demonstrated = absent or invalid. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. Stack (LIFO). Insert A, insert B, remove returns B, next item is A.
2. Set the new node's next reference to node 9; then set node 5's next reference to the new node 7. The chain is 2→5→7→9 and each reachable node appears exactly once.
3. Tree root 8; children 4 and 12; leaves 2,6,10,14. Inorder: 2,4,6,8,10,12,14. Search 10: 8→12→10.
4. Array append is amortised O(1) with dynamic capacity and O(n) on resize; front insertion O(n); indexed access O(1). Linked list append is O(1) with a tail pointer (otherwise O(n)); front insertion O(1); indexed access O(n); each node has link overhead and allocation cost.
5. Linear search O(n); binary search O(log n) only if the array is sorted and supports random access; unbalanced BST search O(n) worst case, while a height-balanced BST gives O(log n).

Self-check pointer update order, BST ordering, traversal, capacity/tail assumptions and worst-case versus balanced complexity.

## 7. Verification and reproducibility
BST construction, traversal and search path were traced manually. Complexity claims state their representation assumptions. Independent review remains outstanding.

## 8. Placement
Formative A-CSC-201-F-U01 occurs during U01; unit A-CSC-201-U-U01 follows U01; cumulative A-CSC-201-CUM-01 follows U02.

## 9. Quality control and record
All U01 outcomes are mapped to evidence. The mark total is 40. Formal Academic, Curriculum, Pedagogical and Assessment review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, operation traces, worked answers and self-check criteria are supplied. AI does not grade.
