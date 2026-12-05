# CSC-201 — LAB-02: Algorithm design, correctness and complexity

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** CSC-201 — Data Structures and Algorithmic Foundations  
**Version and status:** 0.1.0 / planned  
**Unit:** U02; **Sessions:** U02-S01–S09  
**Laboratory ID:** LAB-02  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Implement and test bounded searching, sorting, greedy scheduling, dynamic programming and graph algorithms in C++17. Compare theoretical operation counts and preconditions with actual deterministic program outputs. The activity supports CSC-03.1–CSC-03.5 and integrates the data structures introduced in U01.

### 1.2 Activity type

Computational experiment using local C++17 compilation and deterministic tests. No physical experiment, hardware measurement or external dataset is involved. Timings are not required; reported complexity claims must be analytical and must not be inferred from a single runtime.

### 1.3 Parent references

Course outcomes LO-03/LO-04; unit outcomes U02-LO-01/U02-LO-02; sessions U02-S01–S09. Ungraded Stage 6 practice only; no scored Assessment ID is created.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-02-OBJ-01 | Specify and test linear/binary search and sorting postconditions. | LO-03/LO-04; U02-LO-01/U02-LO-02 | C++17 output, test log and comparison counts |
| LAB-02-OBJ-02 | Implement a greedy interval-selection method and a 0/1 dynamic-programming value method. | LO-03/LO-04; U02-LO-01/U02-LO-02 | Selected intervals, DP result and reasoning |
| LAB-02-OBJ-03 | Apply BFS/DFS, connected-components, Dijkstra and Kruskal methods on a bounded weighted graph. | LO-03/LO-04; U02-LO-01/U02-LO-02 | Traversal, distance and spanning-forest records |
| LAB-02-OBJ-04 | Explain correctness conditions, asymptotic bounds and implementation limitations. | LO-03/LO-04; U02-LO-01/U02-LO-02 | Claim/evidence/precondition/limitation table |

**Coverage check:** The program implements representative algorithms within the approved course scope. The tests exercise selected cases and preconditions but do not replace formal correctness arguments or general proofs.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

U01 data structures and representations; C++17 functions, vectors, queues, priority queues and comparators; MTH-102 logic and proof; U02-S01 complexity notation and invariants; relevant U02-S03–S08 methods.

### 3.2 Pre-laboratory preparation

Obtain the course-authored source file:

`degree/learning-materials/CSC-201/code/algorithms.cpp`

Use Linux, a C++17-capable GCC compiler and a terminal. No third-party package or paid service is required.

### 3.3 Entry check

No separate scored entry assessment. Confirm that the learner can compile a C++17 file, trace a loop, state a simple invariant and explain the sorted-input precondition for binary search.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer and terminal | Compile and run algorithms | Existing Linux system | Required | Existing computer |
| EQ-02 | GCC C++ compiler | Compile in ISO C++17 mode | GCC 9.1 or later; another compiler only if C++17 support is verified | Required | Distribution package or official GCC distribution |
| EQ-03 | C++ standard library | Vectors, queues, algorithms, numeric limits and tuples | C++17 standard library | Required | Included with toolchain |
| EQ-04 | algorithms.cpp | Course-authored algorithms and tests | Repository version | Required | Repository path above |

Compile with:

```sh
g++ -std=c++17 -Wall -Wextra -Wpedantic -O0 -g algorithms.cpp -o algorithms
./algorithms --self-test
./algorithms
```

Use the explicit language-standard flag and preserve compiler diagnostics.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Ordinary local software execution | No physical apparatus or external system | Run the supplied local program only | Stop if an exercise is interpreted as connecting to an external device/service | Ordinary self-study |

### 5.2 Programme safety constraints

- Software-only activity; no circuit or hardware construction.
- Use only the supplied source and a trusted local compiler.
- Do not treat runtime output as a physical measurement.
- Preserve input bounds and algorithm preconditions; do not suppress failed checks.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If a program fails or behaves unexpectedly, stop execution, retain the diagnostic and inspect the input, precondition and invariant. No system-level workaround is required.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Place algorithms.cpp in a working directory. Record operating system, compiler version, source revision and build command. Read the precondition comments and use self-test mode before the demonstration. The program includes deterministic input cases; no benchmark harness or timing claim is supplied.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Inspect search/sort, greedy, DP and graph functions; identify input preconditions. | Each algorithm has a declared contract or a limitation recorded in comments. | Algorithm/function map |
| 2 | Compile using the exact command in §4. | Successful C++17 compilation; warnings are preserved and reviewed. | Compiler version and output |
| 3 | Run `./algorithms --self-test`. | Four test groups complete; retain the actual console output. | Test log |
| 4 | Run `./algorithms`. | Sorted sequence, operation counters and shortest-path distances print. | Demonstration output |
| 5 | Trace linear and binary search on present/absent targets; verify binary search receives sorted data. | Correct index or not-found result; comparison counts match the run. | Search trace |
| 6 | Compare insertion sort and merge sort on the same input and verify both postconditions. | Both outputs are sorted permutations; comparison/write counts are recorded separately. | Sorting table |
| 7 | Apply earliest-finish-time interval selection to the supplied set. | Selected intervals do not overlap; the greedy-choice rationale is explained. | Activity schedule |
| 8 | Fill a small 0/1 knapsack table by hand and compare with the program result. | Each item is used at most once; the reported optimum matches the recurrence. | DP table and output |
| 9 | Trace BFS/DFS, Dijkstra and Kruskal on the sample graph, including its isolated vertex. | Traversal reaches the connected component; distances and spanning forest respect graph conditions. | Graph trace |
| 10 | Produce a claim/precondition/evidence/limitation table for one algorithm from each family. | Complexity bounds and correctness assumptions are analytical, not inferred from execution time. | Final interpretation |

### 6.3 Reproducibility limits

Results are deterministic for the supplied code and inputs. Operation counts depend on how the example counts comparisons/writes and do not represent all machine costs. The graph sample is undirected and non-negative weighted; Dijkstra is not applied to negative edges. Kruskal returns a forest when the graph is disconnected.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Compiler and source revision | Compiler/learner record | Version/string | Record exact command and revision | Exact text |
| DATA-02 | Search indices and comparisons | Program | Index/not-found and integer count | Run specified present/absent inputs | Preserve actual output |
| DATA-03 | Sorting output/comparisons/writes | Program | Integer vector/counts | Same input for both methods | Preserve the unsorted input |
| DATA-04 | Greedy and DP result | Program and hand record | Interval list/value | Supplied activity and capacity cases | Include recurrence/choice |
| DATA-05 | Graph traversals/distances/forest | Program | Vertex sequences and weights | Supplied undirected graph | Include isolated vertex |
| DATA-06 | Test results | Program assertions | Passed/failed and log | Self-test mode | Preserve actual output |

### 7.2 Raw record

Retain the source revision, compiler version, exact build/test/run commands, compiler diagnostics, full test output, demonstration output, hand traces and additional test results. Keep original console output separate from interpretation.

### 7.3 Measurement/evidence classification

All values are deterministic program outputs or learner calculations. Comparison counts and write counts are computationally counted operations, not elapsed-time measurements. No physical measurement or simulation is used.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

State analytical worst-case or expected/amortised bounds with their assumptions for the algorithms studied: linear/binary search, insertion/merge sort, BFS/DFS, Dijkstra, Kruskal, greedy interval selection and the 0/1 DP table. Identify the input size, representation and counted operation. Do not extrapolate a timing result from these operation counts.

### 8.2 Analysis procedure

Compare search comparison counts on the same sorted input; inspect sort comparison/write counts; validate the greedy schedule and DP recurrence; compare graph reachability, shortest paths and minimum-spanning-forest output. Distinguish what the implementation demonstrates from what the correctness proof establishes.

### 8.3 Uncertainty and error

Physical measurement uncertainty is not applicable. Computational limitations include finite test coverage, compiler/runtime variation, operation-count conventions and possible implementation defects. No runtime benchmark or statistical estimate is required.

### 8.4 Simulation and numerical limitations

No simulation is used. The program contains finite integer examples and avoids negative edge weights for Dijkstra. The DP routine reports maximum value, not a reconstructed chosen-item set. Kruskal reports selected edges and total weight but does not prove a general optimality theorem by itself.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain search and sorting postconditions; the greedy-choice argument; the DP state/recurrence; BFS/DFS reachability; Dijkstra's non-negative-weight precondition; and Kruskal's component-merging/MST property. Compare algorithm costs analytically and select suitable data structures.

### 9.2 Conclusion limits

This activity supports implementation and testing of bounded algorithms. It does not prove correctness for all inputs, benchmark hardware, provide a general-purpose graph library or cover every algorithmic paradigm. The Dijkstra implementation is not valid for negative-weight edges; the MST routine assumes an undirected graph.

### 9.3 Physical versus simulated evidence

All results are computed by ordinary software or derived by hand. Comparison counts are counted program operations, not physical measurements. No simulator or physical measurement is involved.

### 9.4 Failure and anomaly handling

If the tests fail, retain the entire output and isolate the failing precondition or invariant. Add a regression test after resolving the cause. Do not remove a failing assertion or silently change the expected result. For algorithmic disagreements, compare the hand trace, problem specification and implementation separately.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain algorithm map, problem/input assumptions, source revision, compiler command, warnings, test log, search/sort counts, greedy schedule, DP table, graph trace, distance/forest results, complexity analysis and limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-03/LO-04 and U02-LO-01/U02-LO-02. No marks or formal Assessment ID are assigned. Scored tasks and verified solutions belong to Stage 7.

### 10.3 Self-check material

Verify binary search is only used on sorted input; sorting yields an ordered permutation; greedy intervals do not overlap; DP uses each item at most once; BFS/DFS mark visited vertices; Dijkstra rejects negative weights; and Kruskal accepts only edges joining different components. Check all analytical bounds against assumptions and preserve actual compiler/test output. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain compiled-source identity, commands, compiler diagnostics, test and demonstration outputs, independent traces, complexity arguments and a claim/precondition/evidence/limitation table.

---

**Laboratory acceptance check:** Another learner can compile the C++17 file, run its tests, reproduce the deterministic outputs and explain each algorithm's preconditions, correctness evidence and limits.
