# CSC-201 — LAB-01: Data structures and representation

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S01–S09  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use a small C++17 program to investigate sequence interfaces, linked ownership, tree ordering, hash collisions and standard-container adaptors. The activity supports understanding of ADTs, representation invariants and implementation evidence across CSC-02.1–CSC-02.4.

### 1.2 Activity type

Computational experiment using local C++17 compilation and deterministic tests. No physical apparatus or measurement is involved. The provided linked-list, BST and hash-set implementations are deliberately bounded teaching examples; they are not production container replacements and omit features stated below.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S01–S09. Ungraded Stage 6 practice only; no scored Assessment ID is created.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Compare a sequence ADT with vector-backed and linked representations and trace boundary operations. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Operation trace, output and invariant checks |
| LAB-01-OBJ-02 | Preserve and test BST ordering, linked-list ownership and hash-table collision invariants. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Source review, deterministic tests and console output |
| LAB-01-OBJ-03 | Use C++ standard adaptors to distinguish stack, queue and priority-queue behaviour. | LO-01; U01-LO-01 | Short code observations and result table |
| LAB-01-OBJ-04 | Explain what the teaching implementations omit and why passing tests is not a complete proof. | LO-02; U01-LO-02 | Limitations and evidence statement |

**Coverage check:** The program exercises the data structures and contracts taught in U01. Tests provide repeatable observations for chosen cases; they do not replace proofs of invariants or complexity analysis.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

CSC-101 C++17 functions, classes, containers, pointers/references and object lifetime; MTH-102 sets, relations and elementary proof. Review U01 sessions as indicated by the test case.

### 3.2 Pre-laboratory preparation

Obtain the course-authored source file:

`degree/learning-materials/CSC-201/code/data_structures.cpp`

Use Linux, a C++17-capable GCC compiler and a terminal. No third-party library, network access, cloud service or paid tool is required.

### 3.3 Entry check

No separate scored entry assessment. Confirm that a small C++17 program can be compiled and that a class, a reference, a vector and an assertion can be interpreted.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer and terminal | Compile and run examples | Existing Linux system | Required | Existing computer |
| EQ-02 | GCC C++ compiler | Compile in ISO C++17 mode | GCC 9.1 or later; another compiler only if C++17 support is verified | Required | Distribution package or official GCC distribution |
| EQ-03 | C++ standard library | Containers, adaptors, memory utilities and optional values | Compiler's C++17 library | Required | Included with toolchain |
| EQ-04 | data_structures.cpp | Course-authored code and tests | Repository version | Required | Repository path above |

Compile with:

```sh
g++ -std=c++17 -Wall -Wextra -Wpedantic -O0 -g data_structures.cpp -o data_structures
./data_structures --self-test
./data_structures
```

The explicit standard flag is required even when a compiler uses a newer default language mode.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Ordinary local software execution | No physical apparatus or electrical construction | Compile only the supplied source; do not connect to external devices | Stop if the exercise is misread as a hardware build | Ordinary self-study |

### 5.2 Programme safety constraints

- Software-only activity; no circuit, mains supply or physical experiment.
- Use only a trusted local compiler/toolchain.
- Do not run unknown binaries or replace source with unreviewed downloads.
- Record errors rather than hiding or suppressing compiler diagnostics.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If compilation or execution behaves unexpectedly, stop the program, preserve the compiler/runtime output and inspect the relevant input and invariant. Do not attempt system-level changes as a workaround.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Place data_structures.cpp in a working directory. Record operating system, compiler version, source revision and exact build command. Use the provided deterministic self-test mode before examining the demonstration output. Keep compiler warnings visible.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Inspect the source and identify the linked-list, BST, linear-probing set and standard-adaptor examples. | Each implementation has a stated interface and boundary policy. | Structure/function map |
| 2 | Compile with the exact C++17 command in §4. | Compiler exits successfully; any warning is recorded and reviewed. | Compiler version, command and output |
| 3 | Run `./data_structures --self-test`. | The four test groups report completion; preserve the actual output. | Test log |
| 4 | Run `./data_structures`. | Linked-list order, BST in-order traversal and hash membership are displayed. | Demonstration output |
| 5 | Trace linked-list push/pop operations for empty, singleton and multiple-node states. | Head and size invariants are preserved; removing from an empty list returns no value. | State trace |
| 6 | Insert the BST demonstration keys and check search/in-order results. | In-order traversal produces increasing keys for the unique inserted values. | Tree trace and invariant check |
| 7 | Insert colliding keys into the linear-probing set. | A collision is resolved by probing; duplicate insertion is rejected. | Hash slot/probe explanation |
| 8 | Compare stack, queue and min-priority-queue output order in the tests. | LIFO, FIFO and priority ordering are visibly distinct. | ADT comparison table |
| 9 | Identify an omitted feature in each custom structure. | The report notes linked-list copy policy, BST balancing/deletion and hash-table deletion/resizing are not supplied. | Limitations table |
| 10 | Create one additional boundary test without weakening or deleting an existing test. | New evidence is reproducible and linked to an explicit invariant. | Additional test and actual output |

### 6.3 Reproducibility limits

The test set is finite and deterministic. The hash indices depend on the standard-library hash function, so the report must explain collision behaviour rather than claim a fixed cross-platform bucket layout. The BST's shape depends on insertion order. No timing benchmark is required or implied.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Compiler and source revision | Compiler/learner record | Version/string | Record exact version and command | Exact text |
| DATA-02 | Test results | Program assertions | Passed/failed and log | Run self-test mode | Preserve actual output |
| DATA-03 | Linked-list/BST/hash outputs | Program | Integer sequence/boolean | Default demonstration | Exact printed result |
| DATA-04 | Invariant trace | Learner reasoning | State table | Trace required operations | Include all boundary states |
| DATA-05 | Additional test result | Learner-authored test | Code and console output | Run a distinct case | Preserve actual result |

### 7.2 Raw record

Retain source file revision, compiler version, complete command, warnings, test log, normal demonstration output and any added test. Keep the original output separate from explanatory notes.

### 7.3 Measurement/evidence classification

All output is computationally produced by a deterministic program. Invariant explanations and complexity expectations are learner reasoning. There is no physical measurement, simulator output or externally sourced experimental result.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

No physical measurement calculation is required. Trace the number of elements, links, comparisons or probes for selected operations. Formal asymptotic classification is developed in U02; here, state only observed operation counts and structural reasoning without claiming measured runtime complexity.

### 8.2 Analysis procedure

Compare the interface and representation for each structure. Identify what the operation requires, which invariant is preserved, what state is changed and which tests support the claim. Explain why a vector, linked list, BST, heap, hash table and graph representation serve different operation patterns.

### 8.3 Uncertainty and error

Physical measurement uncertainty is not applicable. Software evidence can contain programming defects and incomplete test coverage. Record compiler warnings and test failures; do not describe a passing finite test set as proof of all possible executions.

### 8.4 Simulation and numerical limitations

No simulation is used. The custom structures are simplified instructional models; the hash table has no erase/tombstone or resize operation, the BST is not self-balancing and the linked list is deliberately non-copyable. Standard-library container internals are not inferred from this source code.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain what each example demonstrates about ADT operations and representation. Identify the collision, BST ordering and list-ownership invariants. Compare the adaptors' retrieval order and state which behaviours are guaranteed by the interface.

### 9.2 Conclusion limits

The activity supports understanding of bounded implementations and their tests. It does not prove industrial correctness, establish a universal performance ranking or benchmark hardware performance. The code is not a replacement for standard containers in general applications.

### 9.3 Physical versus simulated evidence

All records are code execution outputs or learner calculations/inferences. None is a physical measurement or simulator result.

### 9.4 Failure and anomaly handling

If compilation fails, preserve the full diagnostic and confirm the compiler mode and source path. If a test fails, identify the violated contract/invariant and add a regression case after fixing the underlying defect. Do not delete an assertion merely to obtain a passing result.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain structure map, source revision, compiler version, build command, warning output, actual test log, actual demonstration output, invariant traces, one added test and a limitations table.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or scored Assessment ID are created. Formal assessment belongs to Stage 7.

### 10.3 Self-check material

Check that list size matches the number of nodes after every operation; empty removal is handled; BST in-order traversal is ordered; duplicate policy is consistent; hash lookup follows the same probe order as insertion; stack, queue and priority queue have distinct retrieval rules; and all reported outputs come from an actual run. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain the compiled program's actual output, deterministic test record, new boundary test, explanation of invariants and explicit omissions.

---

**Laboratory acceptance check:** Another learner can compile the supplied C++17 file, run its deterministic tests, trace each representation and distinguish tested behaviour from a general correctness or performance guarantee.
