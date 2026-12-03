# Stream architecture — four streams, draft for approval

**Status:** Draft. Not approved. This replaces the nine-row weekly grid with four
streams and moves school and O/L Literature outside this system, where the owner
handles them in the existing simple arrangement.

---

## 1. The minimum number of streams

A candidate earns stream status only if it passes three tests. If it fails any one,
it is a section inside another stream, or it is not part of this system at all.

1. **Its own assessment currency.** A result that cannot be produced by the other
   streams and cannot be faked by them.
2. **Its own prerequisite chain.** A sequence that the other streams cannot satisfy
   for it, and that cannot be interleaved into their schedule without losing it.
3. **Its own failure mode.** A specific way of going wrong that the other streams'
   rules do not catch.

| Candidate | Own currency | Own chain | Failure mode it alone catches | Verdict |
|---|---|---|---|---|
| **Computer Engineering** | Passing tests, builds, clean debugger runs | Chips → architecture → C → microcontrollers → RTL/FPGA | "Watched the lectures, never finished the build" | **Stream** |
| **Quantum** | Executable scripts plus a defensible reading of device data | Mathematical readiness → computation → hardware | "Simulator output mistaken for understanding the device" | **Stream** |
| **Competitive Programming** | Judge verdicts under contest time | Technique tiers 1 → 4 | "Read the editorial instead of solving it" | **Stream** |
| **Languages** | Produced text and recorded speech | A1 → A2; Style lessons; four-week trial | "Collected resources, never produced output" | **Stream** |
| Mathematics | None of its own; its unit is defined by the CE or Quantum task that needs it | Yes, but borrowed | Already covered by CE/Q correctness | Section inside CE and Q |
| English, German, French separately | One shared currency: produced language | One shared method: input → output | The same failure, three times | Sections inside Languages |
| School subjects and O/L Literature | Examinations marked by the owner | School syllabus | No technical output at all | **Outside this system** |

**Minimum: four streams — CE, Q, CP, Languages.**

Why not fewer:

- Merging Quantum into CE is what produced the earlier "quantum bolted on" problem.
  Under a CE heading, quantum work is the first thing cut when CE is behind.
- Merging CP into CE loses the contest cadence and the judge verdicts; CP then
  becomes "some programming" and stops being assessed.
- Merging Languages into CE puts non-technical work on the technical clock, where
  the existing collapse order cuts it first anyway. That order is evidence that it
  is a separate stream.

Why not more:

- Mathematics has no independent output. Its unit is set by the CE or Quantum task
  that needs it; as a stream it becomes a fifth queue that only exists to be
  skipped.
- English, German and French differ in content, not in kind. Three streams would
  add rows without adding a distinct currency or failure mode.
- School subjects and O/L Literature are examination obligations the owner
  handles. They are not part of the generation system.

### 1.1 Computer Engineering's subtracks are phases, not streams

The current Bible runs CE Sub-Tracks A, B, C and D plus a Sunday integration block
at the same time as CP, Quantum, Mathematics, Literature, English, German, French
and school. That is the concurrency problem: nine or more live rows.

CE-A (digital logic), CE-B (systems C), CE-C (electronics) and CE-D (HDL/FPGA) are
**one ordered chain**, not four parallel ones:

```
Nand2Tetris 1–3 → 4–6 → Logisim rebuild → C (Beej 2–19) → electronics bench
→ microcontroller → RTL/FPGA → integration project
```

Each phase starts only when the previous one's output exists. A phase that stalls
holds the chain; it does not free a slot for a different phase to start in
parallel. The Sunday integration block is where two completed phases meet, not a
fifth CE stream.

---

## 2. Computer Engineering

**Graduate capability.** Given an unfamiliar computing system at the
hardware/software boundary, analyse how it works, change it to meet a new
requirement, and build one.

**Learning outcomes.** The student can:

1. Design, build and verify combinational and sequential circuits from a written
   specification, and explain why each implementation satisfies it — Nand2Tetris
   Projects 1–3 passing their supplied tests, with an independent Logisim rebuild
   that agrees.
2. Explain how a processor executes one instruction — fetch, decode, execute,
   datapath, control, memory — and prove it by implementing a working CPU and
   assembler (Projects 4–6).
3. Write systems C — pointers, arrays, structs, manual memory, file I/O and
   separate compilation — and diagnose failures with `gdb`, sanitizers and
   `valgrind` instead of guessing.
4. Write, simulate and synthesise RTL for a non-trivial module, and explain the
   difference between RTL simulation and physical timing (Verilog ALU and UART,
   Icarus Verilog, GTKWave, Tang Nano 9K).
5. Build microcontroller firmware that uses at least three peripherals — GPIO,
   timers, and UART, ADC, SPI or I²C — with reliable interrupt handling and
   reproducible builds.
6. Analyse a documented architecture — a pipeline, a cache hierarchy, an OS
   subsystem or a network stack — and justify one design trade-off with a
   measurement or a calculation.
7. Integrate two CE phases in one project and account for it in writing: objective,
   architecture, implementation, tests, debugging, trade-offs, and what transferred
   to a new context.

---

## 3. Quantum

**Graduate capability.** Use quantum computation as a tool, and explain how real
quantum hardware implements, controls and measures qubits — well enough to read a
device's own data and reason about its limits.

**Learning outcomes.** The student can:

1. Represent single- and multi-qubit states, apply gates, and predict measurement
   statistics by hand and in simulation, distinguishing a statevector result from a
   finite-shot result.
2. Build and run circuits that demonstrate superposition, entanglement (Bell and
   CHSH) and at least two introductory algorithms, and explain what each achieves
   and where it does not help.
3. Explain the physical qubit — two-level approximation, control, readout,
   decoherence, noise — and why error correction is needed, connecting control and
   readout to the CE electronics and embedded work.
4. Compare at least two hardware platforms on stated metrics — coherence, gate
   fidelity, connectivity, readout and operating constraints — using documented
   device data rather than general claims.
5. Read a device's calibration or benchmarking data and state what a given metric
   implies for running a specific circuit.
6. Explain introductory error correction and the conditions under which its
   assumptions fail; never present simulator output as evidence of quantum
   advantage.

---

## 4. Competitive Programming

**Graduate capability.** Take an unfamiliar algorithmic problem under contest time
pressure, decompose it, choose a technique with justified complexity, implement it
correctly in C++17, and prove why it is correct.

**Learning outcomes.** The student can:

1. State the time and space complexity of an intended solution before coding, and
   reject approaches that cannot meet the stated constraints.
2. Solve introductory-tier problems — complexity, sorting, data structures, complete
   search, greedy — correctly within contest time.
3. Solve intermediate-tier problems — prefix sums, two pointers, binary search,
   introductory DP, graphs and trees — after decomposing them.
4. Solve advanced-tier problems — shortest paths, disjoint-set union, segment trees,
   tree DP — at the agreed target level.
5. Debug a wrong answer by constructing a minimal counterexample or a brute-force
   stress test without consulting an editorial, and name the failure class
   (overflow, boundary, invariant break).
6. Write the correctness argument with the solution — invariants, termination, edge
   cases — and complete a full contest with at least three problems solved.

---

## 5. Languages

**Graduate capability.** Communicate with precision and craft — German at A2 exit,
English at a technical and analytical register — sustained by a daily reading habit
that feeds both.

**German**

1. Hold a short unscripted conversation on daily-life topics with correct present,
   perfect, modal and subordinate-clause structures, recorded and self-reviewed.
2. Write a coherent 12–15 sentence paragraph with correct case endings and correct
   V2 and Satzklammer word order.
3. Understand A2-level audio at natural speed and answer comprehension questions,
   and read an A2 graded reader and summarise its plot and vocabulary.
4. Pass a Goethe A1 sample paper, self-marked against the official key, recording
   the score and two recurring error patterns.

**English proficiency**

5. Rewrite 150–250 words of own prose applying an active *Style* lesson, stating
   each edit decision and why it was made.
6. Deliver one unscripted recorded explanation of a technical or literary concept
   with intelligible pronunciation and natural phrasing, and name two specific fixes
   after playback.
7. Maintain three contextual vocabulary entries per week — source, register or
   nuance, and two original sentences — with no flashcards.
8. Produce a 350–500 word piece alternating technical exposition and analytical
   prose, revised in a second pass for active verbs, rhythm and transitions.

**French trial**

9. Reproduce core A1 patterns aloud — greetings, `avoir`/`être`, negation, near
   future, questions — and give a six-sentence unscripted self-introduction; retain
   French only if all three trial criteria hold.

**Reading**

10. Sustain 15 minutes of nightly reading and demonstrate comprehension in the
    Literature and vocabulary work.

---

## 6. Consequences

**Tracker.** Nine stream rows become four — `CE`, `Q`, `CP`, `LANG` — with German,
English, French and reading recorded inside `LANG`. School rows are kept by the
owner outside this system, so they no longer compete for technical capacity in it.

**Weekly grid.** The eight technical blocks do not change in size, but they now
belong to four streams instead of nine rows. CE keeps its four blocks, Q and CP keep
1.5 each, and Languages takes the remaining block. The Mathematics block no longer
has a home of its own: mathematics becomes what a CE or Quantum task needs at the
moment it is needed, not a row with a fixed weekly slot.

**Collapse order** keeps its meaning inside four streams: French, then English
extras, then German, then Quantum, then CP, then CE — with school and O/L Literature
outside this system's priority order entirely.

**One chain per stream.** A stream is a single ordered sequence. A stalled phase
holds its chain rather than freeing a slot for a parallel start.

---

## 7. Open items

1. **CP horizon.** `sources/programme-brief.md` says "compete in at least NOI" within
   a year; the current Bible says there is no NOI/IOI target. One of these is the
   intent; the stream can be specified either way, but the outcomes' target tier
   depends on the answer.
2. **Mathematics block.** Removing Mathematics as a stream frees one weekly block. It
   can stay as CE time, move to Languages, or be left unallocated. Not decided here.
3. **Novel ambiguity.** Which O/L novel the school is teaching is still unresolved;
   it stays with the school-side arrangement, not with these streams.
