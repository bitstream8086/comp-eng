# Stream architecture — four streams (draft for approval)

**Status:** Draft, not approved. Supersedes the nine-row weekly grid. School
subjects and O/L Literature leave this system and stay with the existing simple
arrangement.

---

## 1. The minimum is four

A candidate gains stream status only if it passes three tests. Fail one and it is a
branch of another stream, or it is not part of this system.

1. **Its own assessment currency** — a result the other streams cannot produce and
   cannot fake.
2. **Its own progression** — a sequence the others cannot satisfy for it, and that
   cannot be interleaved into their schedule without being lost.
3. **Its own failure mode** — a specific way of going wrong their rules do not catch.

| Candidate | Currency | Progression | Failure it alone catches | Verdict |
|---|---|---|---|---|
| **CE** | passing tests, builds, clean debugger runs | chips → architecture → C → electronics → MCU → RTL/FPGA | "watched the lectures, never finished the build" | **stream** |
| **Q** | executable scripts plus a defensible reading of device data | mathematics → computation → hardware | "simulator output mistaken for understanding the device" | **stream** |
| **CP** | judge verdicts under contest time | technique tiers 1 → 4 | "read the editorial instead of solving it" | **stream** |
| **LANG** | produced text and recorded speech | A1 → A2; *Style* lessons; four-week French trial | "collected resources, never produced output" | **stream** |
| Mathematics | none of its own; the CE or Q task defines the unit | borrowed | already covered by CE/Q correctness | branch inside CE and Q |
| Physics | foundations of the same | borrowed | already covered by CE and Q | branch inside CE and Q |
| English, German, French as three streams | one shared currency | one shared method, input → output | the same failure three times | branches inside LANG |
| School subjects, O/L Literature | papers you mark yourself | school syllabus | no technical output at all | **your system, outside this** |

So: **four streams — CE, Q, CP, LANG.**

Fewer than four loses a currency. Merge Q into CE and quantum is the first thing
cut when CE is behind — the "bolted on" problem. Merge CP into CE and the contest
cadence and judge verdicts disappear. Merge LANG into CE and non-technical work
sits on the technical clock, where the existing collapse order cuts it first
anyway. That order is itself evidence LANG is separate.

More than four adds rows without adding a currency. Mathematics has no output of its
own; English, German and French share one; school work is not part of this system.

### 1.1 A stream is a management unit, not a subject

Four streams do not mean four subjects. A stream can hold several courses, phases
and internal branches. What it may not do is create several independently managed
weekly queues.

**Correction to an earlier draft.** This file previously said every stream has one
strictly ordered chain. That is too rigid. Languages genuinely has three branches —
German, English and the French trial — and CE's phases can overlap where the
prerequisites allow it. The rule is:

- a stream has **one defined graduate capability and one assessment system**;
- internal phases may branch and may overlap where prerequisites permit;
- a phase that stalls holds its own branch; it must not spawn a new weekly queue.

---

## 2. What changes from the current Bible

| Existing arrangement | New arrangement |
|---|---|
| CE Sub-Tracks A, B, C, D plus Sunday integration | **phases inside the CE progression** |
| Quantum | **Q** |
| Competitive Programming | **CP** |
| Mathematics as a scheduled stream | **just-in-time support inside CE, Q and CP** |
| German, French, English proficiency as separate tracking rows | **branches inside LANG** |
| School subjects | your existing school system, unchanged |
| O/L Literature | your existing Literature arrangement, unchanged |

The current fault is not the number of subjects. It is that subtracks and
supporting subjects are being managed as if they were independent streams.

---

## 3. Computer Engineering (CE)

**Graduate capability.** Understand, analyse, design, implement, debug and
integrate computing systems across the hardware/software boundary. Given an
unfamiliar system or a specification, investigate how it works, change it to meet a
new requirement, build components independently, and justify the engineering
decisions.

| Outcome | The student can |
|---|---|
| **CE-01** Digital logic | Design and verify combinational and sequential circuits from a written specification, and explain why each implementation satisfies it. |
| **CE-02** Organisation and architecture | Explain how a processor executes an instruction — datapath, control, registers, ALU, memory, instruction set — and build a working simple processor and assembler. |
| **CE-03** Systems programming | Write reliable systems C — pointers, arrays, structs, dynamic memory, files, separate compilation — and diagnose faults with debugging and testing tools rather than guesswork. |
| **CE-04** Electronics | Analyse low-voltage circuits using voltage, current, resistance and capacitance, explain transistor switching and signal behaviour, and measure circuits against the theory's prediction. |
| **CE-05** Embedded systems | Build firmware using GPIO, timers, interrupts, PWM, ADC and UART/SPI/I²C, and flash, debug and document reproducible builds. |
| **CE-06** HDL and FPGA | Write synthesizable Verilog, build testbenches, interpret waveforms, synthesise designs, run them on an FPGA, and explain the gap between logical simulation and physical implementation. |
| **CE-07** Systems integration | Explain how the layers meet — gates, processor, machine code, system software, operating system, application — and integrate several in one project with its architecture, tests, faults, decisions and limits documented. |

The objective is not finishing Nand2Tetris, learning C or buying a board. Those are
resources and milestones. The objective is understanding and building
interconnected systems without help.

---

## 4. Quantum (Q)

**Graduate capability.** Understand quantum computation mathematically and
computationally while building a substantial understanding of the physical
engineering behind real quantum computers: construct and analyse circuits, understand
their limits, investigate real hardware, and evaluate the engineering constraints of
qubit technologies. Hardware is the emphasis, roughly 60/40 against software work
(`sources/clarification.md` G1–G2), and that means analysing real technologies,
not claiming to fabricate a superconducting processor at home.

| Outcome | The student can |
|---|---|
| **Q-01** Mathematical foundations | Represent states with complex amplitudes and vectors, perform matrix and tensor operations, apply linear operators, and compute measurement probabilities. |
| **Q-02** Information and circuits | Explain qubits, superposition, entanglement, gates and measurement; construct circuits and predict their behaviour mathematically and by simulation. |
| **Q-03** Algorithms | Implement and analyse introductory algorithms such as Deutsch–Jozsa and Grover, and explain each one's purpose, assumptions and limits. |
| **Q-04** Experiment and simulation | Run circuits on a local simulator and an available cloud platform, and analyse how sampling and noise change the observed distribution. |
| **Q-05** Physical foundations | Explain how a real qubit is implemented, controlled and measured: energy levels, control, readout, decoherence and noise. |
| **Q-06** Hardware engineering | Compare superconducting, trapped-ion and photonic platforms on documented characteristics — coherence, gate fidelity, readout, connectivity, engineering constraints. |
| **Q-07** Hardware investigation | Read a real processor's calibration and benchmarking data, and judge how its characteristics affect a specific circuit. |
| **Q-08** Error correction | Explain why correction is needed, and analyse introductory codes and stabiliser concepts with their assumptions and limits. |
| **Q-09** Hardware–software connection | Describe the control and measurement chain of at least one platform, connecting its physical implementation to the electronics, embedded and signal-processing work in CE. |

---

## 5. Competitive Programming (CP)

**Graduate capability.** Solve unfamiliar algorithmic problems under contest
conditions: identify the structure, choose algorithms and data structures,
implement efficient and correct C++17, and justify correctness and complexity.

CP has a stated competition target. `sources/programme-brief.md` says "1 year:
compete in at least NOI", and the owner's own correction confirms it —
"Noi/ioi is a real target". It remains subordinate to CE: four problems a week is
a sustainable baseline, not a ceiling, and CE is not displaced. The earlier claim
that CP had no competition target was wrong and is withdrawn.

| Outcome | The student can |
|---|---|
| **CP-01** Complexity | Determine from the constraints the time and space a viable solution needs before writing it. |
| **CP-02** Decomposition | Turn an unfamiliar statement into a computational model: invariants, patterns, constraints, subproblems. |
| **CP-03** Techniques | Apply the right technique across the tiers — complete search, sorting and searching; greedy and prefix sums; two pointers and binary search; recursion, backtracking, DP; graphs, trees, shortest paths; DSU and advanced structures; advanced DP and tree techniques. |
| **CP-04** Implementation | Choose and implement the data structures in C++17 and the standard library, and explain their behaviour and cost. |
| **CP-05** Correctness | Construct a correctness argument — invariants, induction, exchange. |
| **CP-06** Testing | Find faulty assumptions and bugs with edge cases, counterexamples, brute-force comparison and stress testing. |
| **CP-07** Contest performance | Solve several problems under time pressure, manage time across them, and judge performance against accepted solutions, results and post-contest review. |

CP is algorithmic thinking, not watching explanations and recognising solutions
without being able to derive them. The competition target scales the load — in
Extended mode or before a contest season — without taking CE's allocation away.

---

## 6. Languages (LANG)

**Graduate capability.** Communicate precisely in English and reach independent
everyday German at A2, with English speaking, writing, vocabulary and grammar
beyond ordinary conversation. French stays a conditional introduction and may not
displace German or English.

### German — A2 target

| Outcome | The student can |
|---|---|
| **LANG-DE-01** Listening | Understand the main points and relevant detail of clear German on familiar everyday topics. |
| **LANG-DE-02** Speaking | Take part in unscripted everyday conversation: routines, preferences, past events, plans, with correct tense, word order and structures. |
| **LANG-DE-03** Reading | Read A2 texts and graded readers, extract information, follow the narrative and summarise. |
| **LANG-DE-04** Writing | Write coherent paragraphs and everyday written messages with correct case endings, conjugations, subordinate clauses and sentence structure. |
| **LANG-DE-05** Verification | Pass a Goethe A1 sample paper self-marked against the official key, then demonstrate A2 through an A2-level assessment. |

### English — ongoing

| Outcome | The student can |
|---|---|
| **LANG-EN-01** Grammar and precision | Use grammar and syntax accurately, identify weaknesses in own writing, and revise for clarity and precision. |
| **LANG-EN-02** Writing craft | Produce coherent technical, analytical and general prose: organise an argument, choose vocabulary, build sentences, revise for flow and emphasis. |
| **LANG-EN-03** Speaking | Explain an unfamiliar technical or literary idea aloud without reading a script, with intelligible pronunciation, natural phrasing and a coherent explanation. |
| **LANG-EN-04** Vocabulary | Develop contextual vocabulary, distinguish meaning, register, connotation and usage, and use new words naturally in original writing and speech. No flashcards. |

### French — conditional trial

| Outcome | The student can |
|---|---|
| **LANG-FR-01** Foundations | Recognise and produce basic French structures: greetings, questions, negation, common verbs, elementary expressions. |
| **LANG-FR-02** Introduction | Give a short introductory conversation and self-introduction without relying on a memorised script. |
| **LANG-FR-03** Evaluation | Decide whether French continues, on retention, willingness to study, and its effect on the German and English priorities. |

French has no assumed A2 or higher graduation target. Continuation follows the
existing four-week trial rules.

### What is a branch and what is a routine

- **German** — the main acquisition path: early A1 → complete A1 → A2.
- **English** — ongoing development: grammar → writing craft → speaking →
  vocabulary.
- **French** — the conditional trial: foundations → evaluation → continue or stop.

These are three branches of one stream, not three managed streams.

English proficiency is not O/L English examination preparation. O/L English and
English Literature stay with your school arrangement. The 15-minute daily reading is a
standing routine, not a language course and not a stream.

---

## 7. What must not become a stream

This is the safeguard against the old problem returning.

| Subject | Treatment |
|---|---|
| Mathematics | just-in-time foundations for the CE, Q or CP task that needs them |
| Physics | inside the relevant CE and Q work |
| Discrete mathematics | used by CP and CE as needed |
| Probability | introduced when Q, CP or another task needs it |
| Independent mathematical exploration | optional, only when capacity allows |
| School mathematics and science | your existing school arrangement |
| O/L Literature | your existing Literature arrangement |
| Other school subjects | your existing school arrangement |

There is no separate weekly Mathematics queue. When Quantum needs complex
arithmetic and linear algebra, you study that mathematics. When CE needs circuit
analysis, you study that. When CP needs combinatorics, you learn it inside the
algorithmic problems.

That Mathematics is not a stream does not make it unimportant. It supports the
others instead of competing with them as another mandatory queue. The same holds
for physics.

---

## 8. Safeguards

Rules for the revised Bible, so the old problem cannot return.

| Rule | Requirement |
|---|---|
| STR-01 | Exactly four top-level streams: CE, Q, CP, LANG. |
| STR-02 | A subtrack, textbook or individual course does not automatically become a stream. |
| STR-03 | Each stream has one defined graduate capability. |
| STR-04 | Each stream has its own measurable outcomes. |
| STR-05 | Prerequisites decide learning order, not a calendar slot. |
| STR-06 | Mathematics and physics support; they are not scheduled streams. |
| STR-07 | Internal phases must not create additional weekly queues. |
| STR-08 | Each stream keeps its own evidence of progress. |
| STR-09 | School subjects and O/L Literature stay under the existing school arrangement. |
| STR-10 | The two day types, the ordered daily queue and the no-clock rule stay unchanged. |

---

## 9. Consequences for the tracker and the weekly grid

**Tracker.** Four stream rows — `CE`, `Q`, `CP`, `LANG` — instead of nine. The
schema keeps its paper columns, because the Goethe A1 sample paper and the *Style*
lesson edits are self-marked inside LANG. School papers stay in your separate
arrangement. German, English and French record inside `LANG`.

**Weekly grid.** The eight technical blocks do not change size; they now belong to
four streams instead of nine rows. Mathematics loses its own weekly block because it
becomes what the CE or Q task needs at the moment it needs it. Where that freed
block goes — back into CE, into LANG, or left unallocated — is the owner's call and
is not decided here.

**Collapse order** keeps its meaning inside four streams: French, then English
extras, then German, then Quantum, then CP, then CE. School and O/L Literature are
outside this system's priority order entirely.

---

## 10. Open items

1. **Mathematics block.** Removing it as a stream frees one weekly block. It can
   return to CE, move to LANG, or stay unallocated. Not decided here.
2. **Novel ambiguity.** Which O/L novel the school is teaching is still unresolved,
   and it stays with the school-side arrangement rather than these streams.
3. **Tracker schema.** If school papers move fully outside, the paper-score and
   error-pattern columns may eventually be trimmed. Left as they are until then.
