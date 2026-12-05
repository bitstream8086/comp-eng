# CSC-201 — Formative assessment U01: Data structures and complexity

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-CSC-201-F-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Ungraded practice in abstract data types, sequential collections, linked structures, stacks, queues, trees, hashing and asymptotic analysis as covered by U01. No marks or weighting.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| F-U01-01 | LO-01 | U01-LO-01 | Select a data structure from an interface and operation set |
| F-U01-02 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Trace structure operations and invariants |
| F-U01-03 | LO-02 | U01-LO-02 | Compare time/space costs and justify a choice |

## 3. Task brief
1. Describe the abstract data type for a stack and give the observable result of push(4), push(7), pop(), top().
2. A queue receives 3, 5, 8 and then serves two items. State the remaining queue contents and explain FIFO order.
3. State one invariant for a singly linked list and one invariant for a binary search tree.
4. Compare an array-backed sequence and a linked list for indexed access, insertion at the front and memory locality.
5. Explain the difference between O(n), O(n log n) and O(n²) growth using a simple input-size comparison. State why asymptotic notation does not predict exact runtime for small inputs.

Retain operation traces, invariant statements and comparison tables.

## 4. Required evidence
Stack and queue traces; list/tree invariant statements; operation-cost comparison; asymptotic-growth interpretation.

## 5. Marks and evaluation
Ungraded formative; no weighting or pass/fail result.

## 6. Answer key and self-check
1. Stack is LIFO. After push(4), push(7), pop() returns 7 and top() is 4.
2. After serving 3 and 5, the queue contains 8; FIFO serves the earliest enqueued item.
3. List: every non-null next link points to the next node in the sequence; the final node points to null. BST: keys in the left subtree are smaller than the node key and keys in the right subtree are greater, subject to the duplicate-key policy.
4. Array-backed indexed access is O(1); front insertion is O(n) due to shifts. A linked list has O(n) indexed access; insertion at the head is O(1) once the list object is available, but uses per-node links and has poorer locality.
5. For large n, n log n grows slower than n²; asymptotic notation describes growth class, not constant factors, memory hierarchy or implementation overhead.

Self-check operation order, empty-structure preconditions, invariant preservation, worst-case versus average-case claims and data-structure trade-offs.

## 7. Verification and reproducibility
Operation traces and complexity statements were checked against standard data-structure definitions. No claim is made that a learner implementation was executed.

## 8. Placement
Entry readiness is embedded before U01-S01; formative A-CSC-201-F-U01 occurs during U01; unit A-CSC-201-U-U01 follows U01; cumulative A-CSC-201-CUM-01 follows U02.

## 9. Quality control and record
U01 formative tasks cover structure selection, operation traces, invariants and complexity. Independent subject review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Ungraded, mapped and self-checkable; AI does not grade.
