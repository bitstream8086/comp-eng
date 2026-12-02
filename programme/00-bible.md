# programme/00-bible.md

# Table of Contents

1. [Educational Philosophy and Priorities](#1-educational-philosophy-and-priorities)
2. [Competency Map](#2-competency-map)
3. [Computer Engineering (Primary Progression)](#3-computer-engineering-primary-progression)
4. [Quantum (Supporting Specialisation: Computing + Hardware/Physics)](#4-quantum-supporting-specialisation-computing--hardwarephysics)
5. [Mathematics (Just-in-Time Prerequisites + Independent Study)](#5-mathematics-just-in-time-prerequisites--independent-study)
6. [Competitive Programming (Supporting Activity)](#6-competitive-programming-supporting-activity)
7. [Academic Responsibilities (School Subjects, Examinations, O/L Literature)](#7-academic-responsibilities-school-subjects-examinations-ol-literature)
8. [Languages and Enrichment (English, German, French, Reading)](#8-languages-and-enrichment-english-german-french-reading)
9. [Projects and Portfolio](#9-projects-and-portfolio)
10. [Learning Methodology (Mastery, Retention, Assessment)](#10-learning-methodology-mastery-retention-assessment)
11. [Operating System (Day Types, Weekly Allocation, Workload Limits)](#11-operating-system-day-types-weekly-allocation-workload-limits)
12. [Evaluation and Adaptation (Monthly Reviews)](#12-evaluation-and-adaptation-monthly-reviews)
13. [Hardware Roadmap (Milestone-Driven, LKR Costed)](#13-hardware-roadmap-milestone-driven-lkr-costed)
14. [Prerequisite Map](#14-prerequisite-map)
15. [Collapse and Capacity Priority](#15-collapse-and-capacity-priority)

---

# 1. Educational Philosophy and Priorities

The programme's central organising principle is a hierarchy of educational direction, not equal-priority streams. The centre of gravity is **Computer Engineering** — serious practical competence in hardware and software, from digital logic through complete systems. All other elements orbit this core.

- **Primary path (main dish): Computer Engineering.** The central aim. The user will gain fluency in digital logic, computer architecture, systems programming, electronics, and embedded firmware on Linux, using FOSS tools only. This is not a survey of topics; it is an integrated progression from gates to systems.
- **Supporting specialisation (sauce): Quantum computing with hardware and physics foundations.** A meaningful dimension of the Computer Engineering education, not an independent physics degree competing with it. Quantum grows out of the CE and mathematics progressions; its concepts are introduced when the prerequisites make them meaningful for the engineering work.
- **Supporting activity (side dish): Competitive Programming.** Algorithmic reasoning support. It sharpens the user's ability to think about efficiency, data structures, and problem decomposition — skills that complement systems work but do not rival it as a profession path.
- **Foundations and enrichment:** Mathematics (just-in-time prerequisites + selective independent study), physics, English, German, French, literature, reading, independent exploration. These are not parallel degree tracks; they supply the tools the CE progression needs, when it needs them.
- **Obligations (not enrichment):** School subjects and examinations, including the O/L Literature paper. These are duties the user must accommodate without confusing them with the educational direction.

The hierarchy is explicit and protected in collapse weeks (see §15). No technical stream receives equal weight with Computer Engineering. Quantum and CP support CE; Mathematics serves CE and quantum; languages are enrichment with a fixed order (German before French; English extras after school and technical streams).

**Priority reconciliation (English vs. German):** English is a higher *protection priority* than German — in collapse weeks, German is cut before English extras. However, German is a *daily habit for retention* — it runs every day before French, while English extras run only on Holi Days. This is a deliberate design choice: English is protected longer (priority), but German is practised more frequently (cadence). The two are not contradictory; they answer different questions (what survives a collapse vs. what runs daily).

# 2. Competency Map

What the programme is actually for, by the end of the intended journey:

- **Computer Engineering competence:** Design and build interconnected hardware/software systems. Fluency with digital logic synthesis, computer architecture (instruction set design, pipelining, memory hierarchy), C programming with manual memory management, embedded firmware on microcontrollers, FPGA-based custom computing, and basic OS concepts (process scheduling, memory addressing, file I/O). Able to read and modify existing systems code, debug unfamiliar faults, and transfer concepts across domains.
- **Quantum computing competence:** Understand quantum information principles (qubits, superposition, measurement, entanglement, error correction) and the physical machines that realise them (superconducting, trapped-ion, photonic qubits). Able to write Qiskit programs that run on simulators or cloud backends, and explain the hardware constraints that shape algorithm design.
- **Mathematics fluency for engineering:** Core topics selected just-in-time for CE and quantum: calculus for circuits and signals, linear algebra for computation and graphics, discrete mathematics for algorithms, probability for noise models, and differential equations for oscillator physics. Not an MIT completion project; mathematics is consumed as needed, not studied for its own sake in a weekly curriculum.
- **Competitive Programming competence:** Solve C++17 problems at Bronze/Silver level on CSES/Codeforces. Focus on algorithmic patterns (sorting, search, DP, graphs, greedy) rather than IOI/NOI ambition. Completion of problems builds transferable discipline for debugging and systematic thinking.
- **Languages:** German progressed from Early A1 through A1→A2 bridge, with daily practice, graded reading, and sentence production. French trialled for 4 weeks (Month 1 only) with a three-criterion verdict rule; dropped if the criteria are not met. English proficiency: speaking fluency, writing craft, grammar precision, and contextual vocabulary depth, separated from O/L Literature.
- **Literature competence:** Master the prescribed O/L texts (The Vendor of Sweets first, then The Prince and the Pauper). Analyze characters, themes, and literary elements. Write timed 3-hour closed-book papers. Self-mark and log error patterns.
- **School subject readiness:** Maintain fluency across eight O/L subjects (Mathematics, Science, History, BAS, Buddhism, ICT, Sinhala, English) using school textbooks and past/term/provincial papers. One timed paper per month per subject, self-marked.

# 3. Computer Engineering (Primary Progression)

Allocated **4 blocks/week** under the new architecture (largest single stream; no other stream equals or exceeds it). Integrated progression — projects increasingly combine subtracks. Four subtracks, sequenced so that each builds on the last:

## 3.1 Sub-Track A: Digital Logic & Architecture

**Resources:** Nand2Tetris Part I (https://www.nand2tetris.org/, Free) → Logisim Evolution (https://github.com/logisim-evolution/logisim-evolution, FOSS) → Icarus Verilog + GTKWave (Arch repos, FOSS).

**Unit Order (realistic pacing across Mon & Fri sittings):**

| Project | Sittings | Output |
|---|---|---|
| **Project 1** (Not, And, Or, Xor, Mux, DMux) | 2 sittings | Digital circuits built in both simulator and Logisim; `.tst` test scripts pass |
| **Project 2** (HalfAdder, FullAdder, Add16, ALU) | 4 sittings | 16-bit ALU built and tested; Verilog RTL skeleton for ALU |
| **Project 3** (Bit, Register, RAM8, RAM64; RAM512, RAM4K, RAM16K, PC) | 6 sittings | Memory hierarchy built; Hack computer platform simulated |
| **Project 4** (Hack assembly, 2 sittings) | 2 sittings | Assembly language programming for the Hack platform |
| **Project 5** (Memory, CPU, Computer, 2 sittings) | 2 sittings | Full Hack computer built, running integrated software suite |
| **Project 6** (Assembler) | 2 sittings | *Explicitly included — previously omitted. Assembler translates Hack assembly to machine code.* |

After Project 5, rebuild the Hack CPU in Logisim Evolution, then implement Verilog RTL for ALU, UART, and a simple RISC core. Simulation inspected in GTKWave.

**Milestone destination:** Computer architecture (instruction set design, pipelining concepts), HDL design flow, Verilog RTL development.

## 3.2 Sub-Track B: Systems C & Debugging

**Resources:** Beej's Guide to C Programming (https://beej.us/guide/bgc/, Free) + Linux `gcc`, `gdb`, `valgrind` (FOSS). Beej's Guide to Network Programming later.

**Unit Order (1–2 focused chapters per Tue/Fri sitting, ~8–10 weeks):**

| Chapter | Topic | Output |
|---|---|---|
| Ch 1–2 | Types, control flow, functions, arrays, strings | Small C programs compiled with `-std=c17 -Wall -Wextra -Werror -g -fsanitize=address,undefined` |
| Ch 3–4 | Pointers, structs, file I/O | Programs using `malloc`/`free`, file read/write, `Makefile` projects |
| Ch 5–6 | Dynamic memory, multifile projects | ASan/UBSan-clean builds; `gdb` backtraces; leak detection |
| Ch 7–8 | Preprocessor, bitwise operations | Conditional compilation, bit-twiddling utilities |
| Ch 9–10 | Scope, multifile Makefiles | Multi-file projects with separate compilation |
| Ch 11–12 | Preprocessor details, advanced topics | Prepared for Nand2Tetris Part II and network programming |

Later: Beej's Guide to Network Programming + Nand2Tetris Part II (VM/Compiler/OS) in C, after dynamic memory and file I/O are fluent.

**Milestone destination:** Operating systems (process model, syscalls, memory addressing), computer organisation (compiled binary structure, linking), networking (socket APIs, client/server patterns), embedded systems (C on microcontrollers).

## 3.3 Sub-Track C: Electronics & Embedded

**Resources:** All About Circuits Textbook (https://www.allaboutcircuits.com/textbook/, Free) + RP2040 C SDK / `picotool` / OpenOCD (FOSS) + Tang Nano 9K (FPGA board, FOSS flow) + STM32F103C8T6 Blue Pill (FOSS).

**Unit Order (bench opens in Month 2 after ALU passes; sequenced after digital logic):**

| Phase | Topic | Output |
|---|---|---|
| **Vol I Ch 1–5** | Ohm's Law, Kirchhoff's Laws, resistor/divider networks, RC circuits | Breadboard circuits verified by multimeter; BJT inverter/NAND gate |
| **Vol I Ch 16** | RC transients, time-domain response | Charging/discharging curves captured on USB Logic Analyzer |
| **Vol III Ch 4** | BJT switches, amplifier basics | Common-emitter stage; voltage gain measurement |
| **Vol IV Ch 3 & Ch 10** | Logic gates from transistors, 555 timer astables | Frequency measurement; square/triangle wave output |
| **RP2040 bare-metal** | GPIO, PWM, UART, USB mass-storage SDK | First firmware: LED blink, PWM dimming, UART printf; `picotool` verification |
| **STM32 bare-metal** | Timers, SPI, I2C | Peripheral driver library; sensor integration (e.g., IMU) |
| **Tang Nano 9K** | Verilog synthesis, FPGA I/O | FPGA blinker, UART transmitter, counter with seven-segment display |

**Milestone destination:** Embedded systems (microcontroller firmware), analogue/digital interfacing, FPGA-based custom hardware.

## 3.4 Sub-Track D: HDL/FPGA (emerges from Digital Architecture)

**Not a separate course.** HDL and FPGA work emerge naturally from Sub-Track A (Nand2Tetris → Logisim Evolution → Hack CPU rebuild in Verilog). After completing Nand2Tetris Project 5, the user rebuilds the Hack CPU in Logisim Evolution, then implements Verilog RTL for ALU, UART, and a simple RISC core, simulated with Icarus Verilog + GTKWave. The Tang Nano 9K board provides a physical target in Month 9.

**Milestone destination:** FPGA prototyping, custom digital circuit design, hardware/software co-verification.

## 3.5 Integrated Project Sequence

Each term, a **systems integration project** combines two or more subtracks:

- **Term 1:** Digital logic project — build a calculator or ALU in Nand2Tetris/logisim, verify with test scripts.
- **Term 2:** C programming project — firmware for a simple embedded device (RP2040 GPIO + UART).
- **Term 3:** Electronics project — RP2040 bare-metal with peripherals (PWM + ADC + interrupts).
- **Term 4:** FPGA/embedded integration — Tang Nano 9K project combining custom Verilog logic with C host firmware.
- **Term 5+:** Capstone — choose a direction (operating systems toy, networked embedded device, FPGA accelerator) and build a complete end-to-end system.

**Long-term destinations explicitly identified (not all immediately, but each has a place on the map):** operating systems, computer organisation, networking, embedded systems. Each will be introduced progressively as the subtracks combine.

**Allocated 4 blocks/week:** Mon (School Day — Sub-Track A), Tue (School Day — Sub-Track B), Fri (Holi Day — Sub-Track C or integration), plus additional Wed or Sat block as capacity allows. The 4-block weekly total is non-negotiable as the primary progression; individual block contents rotate by day type.

# 4. Quantum (Supporting Specialisation: Computing + Hardware/Physics)

Allocated **1.5 blocks/week** (smaller than CE, as required). Structured as a progression growing out of CE and mathematics — not a parallel physics degree active from Month 1.

## 4.1 Foundation (Weeks 1–4, concurrent with CE early blocks)

**Topics:** Complex numbers (Algebra of complex numbers, 2×2 matrices, Euler's formula), vectors and matrices (linear algebra basics: dot product, matrix multiplication, inverse), basic probability (axioms, conditional probability, Bayes rule), Python/qiskit-aer setup (installation, basic circuit construction, statevector simulation).

**Prerequisite readiness check:** Vectors, 2×2 matrices, complex arithmetic (IBM Quantum Course 1 readiness check — not completion of 18.06 Unit I). If the user cannot comfortably manipulate 2×2 complex matrices, this foundation is repeated until it holds.

**Resources:** IBM Quantum Learning — Basics of Quantum Information (https://learning.quantum.ibm.com/course/basics-of-quantum-information, Free) + local Python `qiskit` / `qiskit-aer` (FOSS) + MIT 18.06SC Linear Algebra (units on vectors, eigenvalues, inner products, done just-in-time).

## 4.2 Core (Weeks 5–12, after Foundation + 18.06SC Unit II)

**Topics:** Qubits (two-level system, statevector representation), superposition and measurement (collapsed state, probabilistic outcomes), entanglement (Bell states, CHSH inequality), quantum circuits (Hadamard, CNOT, phase gate, measurement), algorithms (Deutsch–Jozsa, Simon, Grover, brief Shor overview), QEC basics (bit-flip code, stabilizer intuition).

**Physical understanding introduced progressively:** Two-level systems, energy levels, decoherence — introduced only after the computational concepts make them meaningful (e.g., decoherence discussed when discussing why real quantum computers need error correction).

**Resources:** IBM Quantum Learning — Courses 1–4 (https://learning.quantum.ibm.com, Free) + Qiskit textbook (https://qiskit.org/textbook/, Free) + MIT 8.02 (Electricity & Magnetism) selected Psets for electrostatics/circuits foundation + MIT 8.03SC (Vibrations & Waves) selected Psets for oscillator physics (both taken as gap-closure, not parallel commitments).

**Milestone destination:** Able to construct and simulate small quantum algorithms; understand the physical principles that constrain real hardware; read introductory quantum hardware literature.

## 4.3 Physical Understanding (Weeks 13–20, after Core foundation)

**Topics:** Superconducting qubits (transmon, Josephson junction, charge/flux bias), trapped-ion qubits (hyperfine states, laser cooling, motional ground state), photonic qubits (polarization encoding, spontaneous emission, cavity QED basics). These are **not** separate parallel courses — they are short qualitative notes matching the IBM Course 1–2 matrices and the MIT OCW 8.04 preview lectures 1–2 (Mach-Zehnder interferometer / Stern-Gerlach two-state intuition). Full 8.04 Lectures 3–24 await the formal prerequisite closure (18.02SC + 8.02SC + 18.03SC + 8.03SC).

**Milestone destination:** Qualitative understanding of three major hardware platforms; able to compare them on key parameters (coherence time, gate fidelity, operation speed).

## 4.4 Engineering Connection (Throughout, explicitly tied back to CE)

**Control electronics, signal generation, measurement, readout, calibration** — these are not separate topics but are discussed in terms of how they interface with the quantum processor. Example: DAC/Aux circuitry for qubit gate pulses connects to the embedded electronics subtrack; cryogenic control signal chains connect to the electronics bench subtrack; USB readout protocols connect to the C programming subtrack.

**Allocated 1.5 blocks/week:** One block on Thu (School Day — Foundation/Core depending on phase), one half-block on Sat Holi Day (short session). Quantum is **paused** in Minimum capacity mode (see §15.2). In Standard mode, the full 1.5 blocks proceed. In Extended mode, additional depth hours are drawn from the Extended capacity pool.

# 5. Mathematics (Just-in-Time Prerequisites + Independent Study)

Allocated **1 block/week** (smallest technical stream; scheduled after CE and Quantum when they compete). Three categories explicitly distinguished:

## 5.1 Mathematics Required for CE Progression

**Calculus for circuits/signals:** MIT 18.01SC review (differentiation, integration, Taylor series, separation of variables for RC circuits). Scheduled just-in-time: when the electronics bench (Vol I Ch 16 RC circuits) demands it, 18.01 review is activated.

**Linear algebra for graphics and computation:** MIT 18.06SC Linear Algebra (Unit I: Ax=b, elimination, LU, four subspaces; Unit II: orthogonality, projections, least squares, determinants, eigenvalues/eigenvectors). After 18.01 review, activated for CE work (e.g., covariance matrices, SVD for data analysis).

**Discrete mathematics for algorithms:** Basic logic, proofs, sets, combinatorics, graphs — covered incidentally through Competitive Programming subtrack and CE electronics bench work. Not a separate weekly block; ideas surface when algorithms need analysis.

## 5.2 Mathematics Required for Quantum Understanding

**Linear algebra** (already listed in §5.1; quantum uses eigenvectors, eigenvalues, unitary diagonalisation, density matrices). 

**Complex numbers** (already listed in §4.1 Foundation; quantum uses i, complex amplitudes, inner products).

**Probability:** MIT 18.05/6.041SC Introduction to Probability (axioms, Bayes, discrete/continuous distributions, expectation/variance, Markov chains) — introduced when IBM Quantum Course 4 (QEC) requires noise models. Scheduled just-in-time after Core phase.

**Differential equations for oscillator physics:** MIT 18.03SC Differential Equations (first-order ODEs, second-order constant-coefficient and driven oscillators, resonance, Fourier series, Laplace transform) — introduced when the quantum physical understanding section discusses harmonic oscillators and two-level systems as driven damped oscillators.

## 5.3 Mathematics Studied for Its Own Interest

Optional, not forced into the weekly curriculum. If the user has capacity (Extended mode, §13), independent study of topics such as number theory, advanced geometry, or formal logic may be pursued, but these do not displace the just-in-time core.

## 5.4 Sequenced Courses (with corrected prerequisites)

| Order | Course | Official prerequisites in this plan | Earliest normal start |
|---|---|---|---|
| 1 | MIT 18.01SC Review | Pre-calc & trig (strong, from school) | Week 1 |
| 2 | MIT 18.06SC Linear Algebra | 18.01 basic | Week 1 (concurrent with CE) |
| 3 | MIT 18.02SC Multivariable Calculus | 18.01SC review + 18.06SC Unit I + diagnostic exam (Units 1–2) | Month 2 (after 18.01 review & 18.06 Unit I) |
| 4 | MIT 18.03SC Differential Equations | 18.01SC review + 18.06SC Unit I–II | Month 3–4 |
| 5 | MIT 18.05 / 6.041SC Probability | 18.01 + basic multivariable integration | Month 4–5 |

**Critical corrections from audit §4:**
- MIT 18.03SC: official prerequisite is 18.01; 18.02 is a co-requisite. The invented prerequisite of "18.06SC Unit I–II" is removed.
- MIT 8.03SC: official prerequisites are 18.02 and 8.02; familiarity with 8.01 concepts and some 18.06 math is expected but not a formal gate. The prerequisite map separates "formal prerequisite" from "recommended preparation."
- MIT 8.04: formal prerequisites are 8.03 and 18.03. 8.02 and 18.02 are treated as upstream preparation, not formal prerequisites. A "Preview / Audit Only" rule limits Lectures 1–2 until all formal prerequisites are complete.
- IBM Quantum Course 1: recommends basic linear algebra, complex numbers, sets, and functions. Does **not** require completion of all 18.06 Unit I. Replaced with a small readiness check (vectors, 2×2 matrices, complex arithmetic).
- Nand2Tetris Part I: contains six projects including Project 6 (Assembler). The previous Bible accounted for five. Project 6 is included explicitly.
- Nand2Tetris Part II: official prerequisite is introductory programming, not mastery of C pointers/structs/manual memory. The invented gate is removed.

**Allocated 1 block/week:** Wed School Day (short session). In Minimum capacity mode, Mathematics is paused. In Standard mode, the block proceeds with the just-in-time sequenced courses. In Extended mode, additional independent study time is drawn from the Extended capacity pool.

# 6. Competitive Programming (Supporting Activity)

Allocated **1.5 blocks/week** under the new architecture. The default weekly load is reduced from the previous 4+2 problems/week (6 problems) to **4 problems/week (2+2)**, justified by CP's supporting role: algorithmic reasoning that sharpens debugging and systematic thinking for CE work, not an IOI/NOI track. Two sittings per week:

- **Friday:** Full sitting — 2 problems (CPH or CSES Intro/Silver level; live Codeforces Div. 3/4 round when available at a workable local hour).
- **Sunday:** Short sitting — 2 problems (upsolved/review problems from earlier in the week).

**Never daily.** The weekly load is justified by its supporting role: algorithmic reasoning that sharpens debugging and systematic thinking for CE work. If the user is in Minimum capacity mode, CP drops to **2 problems/week total** (one Friday sitting of 2, no Sunday sitting). No lower.

**Prerequisites:** C++17 STL (`vector`, `sort`, `set`, `map`, strings) at comfortable baseline (boids repo). All problems compiled with `g++ -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined` inside git-tracked `cp/<topic>/<problem>.cpp`, plus a local brute-force stress-test script for tricky bugs.

**Resources:** Competitive Programmer's Handbook (https://cses.fi/book/book.pdf, Free) + USACO Guide (https://usaco.guide/, Free) + CSES Problem Set (https://cses.fi/problemset/, Free) + Codeforces (https://codeforces.com/, Free).

**Skip rules:** Java/Python tracks on USACO Guide (C++17 only); Platinum topics (suffix automata, FFT, heavy-light) until Gold/Silver fundamentals are solid.

**Allocated 1.5 blocks/week:** Reduced from 6 to 4 problems/week; justified by supporting role. In Minimum capacity mode, 2 problems/week (Fri only). In Standard mode, the full 1.5 blocks (Fri 2 + Sun 2). In Extended mode, additional problems may be attempted but do not displace CE or Quantum.

# 7. Academic Responsibilities (School Subjects, Examinations, O/L Literature)

## 7.1 Eight O/L School Subjects (including English as examination subject)

The full set confirmed: **Mathematics, Science, History, BAS, Buddhism, ICT, Sinhala, English** = 8 subjects. Previously the Bible claimed eight non-Literature subjects but listed only seven; English was omitted as an examination subject. English is now explicitly included as a school examination subject with its own paper cadence, distinct from the English Proficiency stream.

**Subject cadence and monthly paper rotation:**

| Subject | Study cadence | Monthly paper target | Notes |
|---|---|---|---|
| Mathematics | Class/syllabus topics | **1 timed Grade 11 school paper / month** | Skip non-syllabus olympiad problems during school Math slots |
| History | 1 chapter per 1–2 weeks | **1 timed paper / month** | |
| Science | 1 chapter per 1–2 weeks | **1 timed paper / month** | |
| BAS | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** (optional 2nd only after 1st gaps closed) | |
| Buddhism | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** (optional 2nd only after 1st gaps closed) | |
| ICT | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** | |
| Sinhala | Parts I & II syllabus study (as Buddhism); Part III 1 chapter per 1–2 weeks (as History) | **1 combined timed paper (Parts I–III) / month** | |
| Literature | §8 above | **1 timed 3h paper / week (Saturday)** | Protected last alongside School Subjects and 15-min reading |

**Monthly Sunday paper rotation** (one paper per Sunday, replacing technical block 1 or 2):

- **Week 1:** History
- **Week 2:** Mathematics (Grade 11) · ICT
- **Week 3:** Science · Buddhism
- **Week 4:** Business & Accounting Studies · Sinhala (Parts I–III)

If a two-paper Sunday overruns (see §7.3), the second paper shifts to Monday ahead of CE. Any optional second monthly paper in BAS or Buddhism runs only after the first paper is self-marked and its missed gaps are resolved.

## 7.2 O/L Literature (Corrected)

**User directive (audit §14):** Finish *The Prince and the Pauper* first. Study its chapters, characters, themes, literary elements; practise questions from actual examination materials. *The Vendor of Sweets* is deferred — do not schedule it until the user chooses to return.

**Concrete outputs:** Regular weekly reading across active texts; Friday refresh of the week's focus texts; **Saturday: one 3-hour handwritten, closed-book paper** + full rewrite of the lowest-scoring Paper II essay before the next Saturday. Papers only test *The Prince and the Pauper* after its opening half is read.

**Assessment & self-marking:** Self-mark each Saturday paper the same weekend using marking schemes, logging the score and top two recurring error patterns in `tracker.csv`.

**Grade 10 NWP term-test vs GCE O/L preparation (audit §15):** Distinguish immediate term-test preparation from long-term O/L preparation. They are not the same programme and must not be collapsed. The Saturday 3-hour paper structure reflects the O/L Subject 46 (Appreciation of English Literary Texts) examination the user is preparing for. Term-test preparation, if needed, is handled separately and does not displace O/L Literature paper practice.

## 7.3 Sunday Paper Load Rule

**How many papers per Sunday:** Exactly **one** timed school paper per Sunday, following the monthly rotation in §7.1. A two-paper Sunday is **not** the default; it only occurs when the user explicitly requests both the scheduled subject paper and a make-up from the prior week, in which case the second paper shifts to Monday ahead of CE.

**What replaces the technical block(s) that Sunday:** The timed school paper replaces one technical block (rotating by the monthly schedule). If two papers are sat (the scheduled paper + a make-up), the first replaces the technical block as usual; the second moves to Monday ahead of CE.

**What happens when a two-paper Sunday overruns:** The second paper shifts to Monday, scheduled ahead of the Computer Engineering block. The Monday CE block is shifted to the earliest available Holi Day within the same week. No technical block is lost — it is merely re-timed. If the week already has no available Holi Day, the CE block is paused (protected at last passing test) and resumes the following week.

# 8. Languages and Enrichment (English, German, French, Reading)

Fixed order: **German daily; before French.** French is a from-zero trial, 4 weeks, 2 sittings/week, after German, with the three-criterion verdict rule. English proficiency is separate from O/L Literature.

## 8.1 German (Early A1 → A1 completion → A2 bridge)

**No Nicos Weg, no flashcards.** Daily, strictly before French.

**Stage 1: Early A1 Consolidation** (greetings, basic present tense, numbers; stem-changing present verbs, nominative/accusative articles, negation, W-questions) — Daily: 1 grammar rule + 1 Schubert Online-Aufgaben A1 unit + 6 hand-written sentences + shadow dialogue + 3 spoken Q&A. Sunday: 8–10 sentence paragraph.

**Stage 2: Late A1 Core** (modal verbs, Satzklammer, separable-prefix verbs, imperative, time prepositions) — Same daily output. End of Stage 2 Sunday: 12-sentence paragraph + 1 unscripted spoken monologue answering 5 self-written prompts.

**Stage 3: A1 → A2 Bridge** (Perfekt vs. Präteritum, Dative case/prepositions, possessives, subordinate clauses) — Daily output + DW Top-Thema (free, text/audio only) + next graded reader. Sunday: 12–15 sentence past-tense narrative + Goethe A1 sample paper self-marked against official key.

**Allocated:** Daily (before French). In Minimum capacity mode, German is the **only** language retained; French, English extras, and other languages are collapsed. In Standard mode, daily progression continues. In Extended mode, additional input (graded readers, podcasts) may be consumed from the Extended capacity pool.

## 8.2 French (From-zero trial only, Month 1)

**4-week trial**, 2 sittings/week (Tue & Sat), strictly after German. End-of-trial verdict rule (Week 4 Sunday): Keep French past Month 1 **only if all three hold**:
1. German ran unbroken without slipping because of French.
2. You willingly started French sittings rather than avoiding them.
3. Core patterns from Language Transfer Tracks 1–24 are recallable aloud without cramming.
Fewer than three → drop French cleanly and shift Tuesday/Saturday capacity to German and CE.

**Resources:** Language Transfer: Complete French (https://www.languagetransfer.org, Free) + Français interactif (https://laits.utexas.edu/fi/, Free).

**Skip rules:** Flashcards, conjugation posters, isolated word lists, literary past tenses, passive/subjunctive notes, vocabulary lists outside dialogues.

**Allocated:** Tue & Sat sittings, after German. In Month 1 only. After the verdict, French is either dropped (capacity reverts to German/CE) or continued at reduced load (1 sitting/week) if the user chooses.

## 8.3 English Proficiency (Separate from O/L Literature)

**Purpose:** Speaking fluency and pronunciation, writing craft, grammar/syntax precision, and contextual vocabulary depth — without flashcards or O/L English Language exam drilling. Priority rank: above German and French, below School Subjects.

**Pillars (inline resources, no separate appendix):**

| Pillar | Resources | Unit Order | Concrete Output |
|---|---|---|---|
| 1. Grammar & Syntax Precision | *Style: Lessons in Clarity and Grace* (library copy, Rs. 0) + Purdue OWL (Free) | Lessons 1–10 in order (Actions → Characters → Cohesion/Coherence → Emphasis → Concision → Shape → Elegance) paired with OWL mechanics rules matching errors in own drafts | Rewrite 150–250 words of own past technical/historical/prose per sitting applying the active *Style* lesson |
| 2. Speaking Fluency & Pronunciation | BBC Learning English — Tim's Pronunciation Workshop (Free) + Oxford Learner's Dictionary (Free audio) + Linux `arecord`/Audacity (FOSS) | Complete *Tim's Pronunciation Workshop* feature lessons sequentially (connected speech, assimilation, elision, weak forms, linking); verify lexical stress in Oxford Learner's Dictionary | 1 unscripted Linux explanation recording covering 3 concrete concepts from today's study without notes; play back once; note 2 phrasing/pronunciation fixes |
| 3. Contextual Vocabulary Depth | Oxford Learner's Dictionary (Free) + paper Lexicon Notebook | Pull high-precision verbs, collocations, idioms from weekly reading | 3 contextual entries per sitting: source sentence copied verbatim, register/nuance noted, plus 2 original sentences each in engineering or literary contexts |
| 4. Writing Craft | *The Elements of Style* (Strunk & White, public domain/library, Rs. 0) + active *Style* lesson | Alternate weekly between technical exposition (explaining a CE/math/quantum concept without jargon) and analytical prose (arguing a clear thesis outside Lit exam templates) | 1 standalone 350–500 word piece on Sunday, edited in second pass for active verbs, rhythm, and transitions |
| 5. Daily Reading | Physical/library novels and high-craft non-fiction (Rs. 0) | Alternate between O/L Literature novels and non-school prose | **15 minutes of reading every night.** |

**Allocated:** Holi Days (Fri, Sat, Sun, plus any vacation day converted to Holi Day — up to 4–5 sittings/week during vacations) plus nightly 15-min reading every day. English extras (syntax/speaking/lexicon) are cut at #3 in collapse weeks; keep 15-min reading protected last.

## 8.4 Reading (15 minutes daily)

**15 minutes of reading every night,** even if it's not for school. Alternate between O/L Literature novels and non-school prose. No minute targets on any other task; reading is the one exception alongside the 3-hour Literature paper and timed school papers. Defined by output (pages read, not clock time), but the daily habit is protected.

# 9. Projects and Portfolio

**Systems integration project each term** (see §3.5). The portfolio is a git repo on the user's EndeavourOS Linux account containing:

- Nand2Tetris project artefacts (Hardware Description Language files, test scripts, Verilog RTL)
- Beej's C programs (compiled, gdb-stepped, valgrind-checked)
- RP2040/STM32 firmware repos with build scripts
- Tang Nano 9K Verilog projects
- Brief write-ups for each integration project (what was built, what worked, what debugging was required, what was transferred to a different context)
- Competitive Programming problem solutions (selected, with stress-test scripts)
- German language production samples (paragraphs, recordings) at key stages
- French trial materials (if retained past Month 1)

**No imposed diary format.** The diary is freeform, written only as needed. Portfolio entries are distinct from diary entries — the portfolio is a curated selection; the diary is a personal record.

**Hardware build evidence:** Multimeter checks, logic-analyzer captures, `gdb` backtraces, `valgrind` leak summaries — these are the assessment evidence for electronics/embedded work, not checklist completion.

# 10. Learning Methodology (Mastery, Retention, Assessment)

## 10.1 Mastery Definition

For every Computer Engineering project and significant course, **mastery** means producing four kinds of evidence:

1. **Understanding** — explain why the system works (not just that it works). Verbal or written explanation in the user's own words; ability to teach the concept to a peer.
2. **Implementation** — build or implement independently, from scratch, without step-by-step guidance. The build is verified (test scripts pass, program compiles, circuit functions).
3. **Debugging** — identify and resolve unfamiliar faults. Not just "fixing what's broken" but diagnosing a fault not previously encountered, isolating its cause, and applying a fix that holds.
4. **Transfer** — apply the concept in a different context. E.g., the ALU design principle transferred from Nand2Tetris to a C program's bitwise operation; the circuit analysis method transferred from a resistive divider to an RC filter.

If the user cannot produce all four kinds of evidence for a given project/course, mastery is not yet attained and the progression pauses at that point.

## 10.2 Retention Mechanism

**Cumulative review and occasional independent challenge.** Every week's technical block ends with a brief cumulative review: 1–2 problems or a mini-task that revisits concepts from the previous 2–3 weeks. No daily workload; retention is built into the weekly plan.

**Occasional independent challenge** (once per month, scheduled on a Holi Day): a task that combines two or more previously mastered concepts in a new configuration. If the user completes it without review, the concept is marked "retained." If not, the weekly review in the following week re-activates it.

**No minute targets** for retention work. Defined by output (e.g., "implement a 4-bit counter in Verilog using only the concepts from Weeks 1–3").

## 10.3 Assessment

- **Self-marking** by the user for all papers and technical checks. No AI marking, no AI-generated model papers.
- **Technical checks:** Nand2Tetris `.tst` scripts pass; `gdb`/`valgrind` clean runs; multimeter/logic-analyzer bench checks; `g++` ASan/UBSan clean; Qiskit notebook execution clean.
- **Paper self-marking:** Every Saturday Literature paper and Sunday school paper is handwritten, closed book, sat at official exam duration, and self-marked by the user the same weekend. Score and top two error patterns logged in `tracker.csv`.

## 10.4 Tracker CSV Schema

Updated every **Sunday** with one row per active stream that week. Streams: `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, `SCHOOL`.

```csv
week,dates,stream,output,status,paper_score,error_pattern_1,error_pattern_2,notes
```

| Column | Specification |
|---|---|
| `week` | Integer week number (`1`, `2`, …) |
| `dates` | ISO range (`YYYY-MM-DD..YYYY-MM-DD`) |
| `stream` | `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, or `SCHOOL` |
| `output` | Concrete units completed (e.g., `N2T P1; Beej Ch 1-2; 2 gdb runs`) |
| `status` | `done`, `partial`, `paused`, or `dropped` |
| `paper_score` | Self-marked score/total (e.g., `68/100`), or blank if no paper |
| `error_pattern_1` | Primary recurring error pattern from papers/tests |
| `error_pattern_2` | Secondary recurring error pattern |
| `notes` | Brief freeform observation, capacity mode, or hardware spend note |
# 11. Operating System (Day Types, Weekly Allocation, Workload Limits)

## 11.1 Two Day Types (not two rhythms)

Exactly two day types exist, determined by school attendance, **not** by weekday. With no school calendar supplied, default to **Mon–Thu School Day / Fri–Sun Holi Day**; the user's actual attendance overrides the default.

- **School Day:** Any day school is in session. Default Mon–Thu. On School Days, school homework and scheduled subject chapter/study always run **before** technical blocks.
- **Holi Day:** Any day school is not in session (vacation, weekend, holiday). Default Fri–Sun. On Holi Days, technical blocks take priority over school study.

No other day-type switches exist. If a School Day converts to a Holi Day (vacation), that day's scheduled History/Science/Sinhala chapter moves after Technical Block 2 (or onto the afternoon before German) and an English rotation task is added before 15-min reading.

## 11.2 Single Ordered Daily Queue per Day

One ordered sequence per day — no two-slot structure. A task begins when the previous task finishes. The queue order is fixed for each day type (see tables below), but the user may adjust the granularity within a task — e.g., split a 90-minute CE block into 30m logic + 30m C + 30m electronics, as long as the total output for the day is achieved and the order is respected.

## 11.3 Weekly Technical Allocation (8 blocks/week)

Under the new architecture, **CE must dominate**. The actual weekly allocation is:

| Stream | Blocks/week | Minimum mode | Standard mode | Extended mode |
|---|---|---|---|---|
| **Computer Engineering** | **4 blocks** | Full allocation (Mon A, Tue B, Fri C, + 1 rotating) | Full allocation | Full allocation + additional integration depth |
| **Competitive Programming** | **1.5 blocks** | 2 problems/week (Fri only) | Fri 4 + Sun 2 | Fri 4 + Sun 2 + additional problems |
| **Quantum** | **1.5 blocks** | Paused | Thu + Sat short | Thu + Sat + additional depth |
| **Mathematics** | **1 block** | Paused | Wed short | Wed + additional independent study |
| **Total** | **8 blocks** | 4 + 1.5 + 1.5 + 1 = 8 | 4 + 1.5 + 1.5 + 1 = 8 | >8 (additional from Extended pool) |

**CE must be the largest single stream** and no other stream may equal or exceed it. If a collapse week requires reducing technical blocks, CE is the **last** technical stream cut (see §15 collapse priority: French → German → English extras → CP extras → Quantum → Maths → CE → School/Lit/Reading).

## 11.4 Day-by-Day Queue Tables

### School Day (default Mon–Thu)

| Order | Task | Notes |
|---|---|---|
| 1 | School homework + scheduled subject chapter/study (History, Science, BAS, Buddhism, ICT, Sinhala, or Mathematics) | Always runs before technical blocks |
| 2 | **One technical block** — rotating by day: Mon=CE Digital Hardware, Tue=CE Systems C, Wed=Mathematics, Thu=Quantum | One block per sitting; never two CE blocks on one School Day |
| 3 | German (daily) | Before French; daily output as per §8.1 |
| 4 | French (if trial active and not collapsed) | After German; Tue & Sat sittings only |
| 5 | English rotation (syntax / speaking / lexicon / writing craft, rotating) | Holi Days only; on School Days, only nightly 15-min reading |
| 6 | 15-min reading | Protected last on School Days |

### Holi Day (default Fri–Sun)

| Order | Task | Notes |
|---|---|---|
| 1 | **Technical block 1** — from: CP, CE, Quantum, Mathematics | Rotating by week; CE block first if multiple technical streams available |
| 2 | **Technical block 2** — from: CP, CE, Quantum, Mathematics | Second technical block; CE only if block 1 was CE or CP |
| 3 | German | Daily habit; retained in all modes |
| 4 | French (if trial active and not collapsed) | After German; Tue & Sat sittings only |
| 5 | English (syntax / speaking / lexicon / writing craft, rotating) | Holi Day rotations only |
| 6 | 15-min reading | Protected last |

### Saturday only

| Order | Task | Notes |
|---|---|---|
| 1 | **O/L Literature Paper (3h, closed book, handwritten)** + weakest Paper II essay rewrite | Replaces technical block 1 or 2 |
| 2 | German review / grammar drill / spoken practice | Week's grammar tables + Schubert mixed drill |
| 3 | French (if trial active and retained) | Language Transfer + Français interactif sitting |
| 4 | English (Speaking / Writing Craft / Lexicon) | Rotating; no minute targets |
| 5 | 15-min reading | |

### Sunday only

| Order | Task | Notes |
|---|---|---|
| 1 | **Timed School Papers** + `tracker.csv` update | One paper per Sunday, per monthly rotation (§7.3); replaces technical block 1 or 2 |
| 2 | Mathematics (short block) | Just-in-time review or PSet continuation |
| 3 | Competitive Programming (2 problems) | Short sitting; CPH/CSES problems |
| 4 | German paragraph / grammar consolidation | Week's consolidation |
| 5 | English (Writing Craft + Syntax) | Sunday rotation |
| 6 | 15-min reading | Protected last |

## 11.5 Workload Limits

- **Maximum technical blocks per day:** 2 (one in the morning/early afternoon, one in the late afternoon/evening, with a natural break between). No more than 2 technical blocks on a single day without explicit user approval.
- **Maximum language sittings per day:** 1 German + 1 French (if trial active; only on Tue/Sat). English rotations are Holi Day only.
- **No imposed diary format.** No five-answers-for-Sunday requirements. Diary entries are freeform and written only as needed.

# 12. Evaluation and Adaptation (Monthly Reviews)

**Monthly review** (first Sunday of each month, or the last day of the month):

1. **Review `tracker.csv`** for the past month: all streams, outputs, paper scores, error patterns, notes.
2. **Assess capacity mode:** Has the user been in Minimum, Standard, or Extended mode most frequently? Adjust the next month's allocation accordingly.
3. **Check collapse indicators:** If any technical stream has been paused for two consecutive weeks, enter a collapse week (see §15). Reduce to Minimum mode until progress resumes.
4. **Quantum progression check:** Is the user through the Foundation phase? Has the readiness check for Core been met? If not, pause Core and remain in Foundation with cumulative review.
5. **Mathematics just-in-time check:** Are the just-in-time prerequisites for the next CE/Quantum milestone met? If not, activate the needed mathematics block early and defer the milestone until they are.
6. **German/French status:** Has German continued daily? Has the French verdict rule been evaluated? If French is dropped, revert capacity to German/CE.
7. **Hardware fund review:** Is the accumulated reserve sufficient for any planned purchases? If a purchase above Rs. 5,000 is proposed, check the reserve (see §13).
8. **Set next month's allocation:** Based on the above, set the capacity mode (Minimum/Standard/Extended) and adjust the weekly block allocation for the coming month. Monthly adjustments based on actual progress, not checkbox completion.

**No checkpoint completion tracking.** The review is based on actual output and progress, not on whether checklist items were ticked.

# 13. Hardware Roadmap (Milestone-Driven, LKR Costed)

**Budget rule:** `Rs. 2,000–5,000/month` (reference prices checked on Sri Lankan suppliers `tronic.lk` / `duino.lk`; verify current stock before ordering). **Purchase above Rs. 5,000 is legal only if the accumulated reserve covers the excess.** Monthly contribution to a hardware fund vs. purchase expenditure from the fund.

**Milestone-driven, not calendar-driven:** Buy hardware when the next engineering milestone requires it, and only after the prerequisite digital-design/simulation work is complete. The LKR itemised roadmap is a reference library, not a schedule. Listed prices are supplier snapshots and may be out of stock.

**Two-month pooling stays within the monthly budget ceiling for higher-ticket FPGA and scope items.** The fund accumulates underspend from months where the milestone is simulation-only, so that higher-ticket items in later months can be purchased.

**Safe-practice limits:**
- Work strictly at ≤12V DC (USB-regulated 3.3V/5V or 9V battery/bench module). Zero unsupervised mains-voltage (230V AC) builds.
- Inspect polarity and resistance/shorts with a multimeter before powering any microcontroller or FPGA.
- Solder only with cross-ventilation, stand, and heat-safe surface; unplug immediately after use.

| Month | Milestone / Unlock | Itemized Components (Local Reference) | Monthly Spend (LKR) | Pooled Reserve / Avg |
|---|---|---|---|---|
| **Month 1** | Simulation & C baseline | Software only (Nand2Tetris, `gcc`/`gdb`, Qiskit Aer) | **Rs. 0** | Bench closed until ALU passes |
| **Month 2** | Starter DC & Logic Bench *(unlocks after N2T ALU)* | DT700 Digital Multimeter (~1,270), 830-pt MB-102 breadboard ×2 (~520), Jumper wire kit M-M/M-F/F-F (~550), Resistor assortment + 5mm LEDs + tactile switches (~450), MB102 3.3V/5V breadboard power module + 9V battery/clip (~400), 1N4148/1N4007 diodes + ceramic/electrolytic caps (~200) | **~Rs. 3,390** | Inside budget |
| **Month 3** | Discrete Transistors, Timing & Soldering | Goot 60W adjustable soldering iron (~1,450), rosin solder + perfboard (~450), BC547 NPN ×15 (~225), NE555N DIP-8 ×5 (~150–350), extra passives/headers (~300) | **~Rs. 2,575 – 2,775** | Inside budget |
| **Month 4** | First Bare-Metal MCU (RP2040) | Raspberry Pi Pico RP2040 (~2,600), 400-pt breadboard (~160), 10k pots + 7-seg + buzzer + sensors (~550) | **~Rs. 3,310** | Inside budget |
| **Month 5** | Protocol Debugging (`sigrok` / UART) | 24MHz 8-channel USB Logic Analyzer (~2,790, Duinolk), FT232 USB-TTL Serial Converter (~460) | **~Rs. 3,250** | Inside budget |
| **Month 6** | ARM Cortex-M Bare-Metal & SWD | STM32F103C8T6 Blue Pill (~650), ST-Link V2 Mini (~650–790), Logic Probe DTL/TTL (~540), extra 830-pt breadboard + passives (~500) | **~Rs. 2,340 – 2,480** | Inside budget |
| **Month 7** | Dual-Core / Wireless & Analog IC | NodeMCU ESP32 Type-C (~1,350–1,630), LM358 op-amps + LM7805/AMS1117 regulators + N-MOSFETs + passives (~900) | **~Rs. 2,250 – 2,530** | Inside budget |
| **Month 8** | FPGA Reserve Month | Spare passives/connectors only (~500); reserve remaining budget | **~Rs. 500** | `Rs. 3,500` saved toward Month 9 FPGA |
| **Month 9** | Open-Source FPGA Synthesis | **Tang Nano 9K FPGA** (~6,750, Tronic.lk — Yosys/nextpnr/openFPGALoader Linux flow) | **~Rs. 6,750** | 2-month avg ~Rs. 3,625/mo |
| **Month 10** | Oscilloscope Reserve Month | Consumables/probes/wires (~500); reserve remaining budget | **~Rs. 500** | `Rs. 3,500` saved toward Month 11 Scope |
| **Month 11** | Analog / PWM Waveform Bench | **DSO138 Digital Oscilloscope Kit** (~7,150, Tronic.lk) or DSO150 (~7,310) | **~Rs. 7,150 – 7,310** | 2-month avg ~Rs. 3,825 – 3,905/mo |
| **Month 12** | Integrated Systems Capstone | DC gear motors + motor driver + IMU/ultrasonic sensors + chassis hardware (~3,200) | **~Rs. 3,200** | Inside budget |

**12-Month Estimated Total:** `~Rs. 35,215 – 35,995` (average ~Rs. 2,935 – 3,000/month, strictly within `Rs. 2,000–5,000/month`).

**Monthly contribution rule:** The user contributes Rs. 2,000–5,000 each month to the hardware fund. Purchases are made from the accumulated reserve. If a purchase exceeds Rs. 5,000 in a given month, the excess is covered only if the reserve from prior months' underspends covers it. The two-month average is tracked; if the average falls below Rs. 2,000, the user reduces non-essential spend; if it exceeds Rs. 5,000, the excess rolls into the reserve.

# 14. Prerequisite Map

No course begins normal progression before its official prerequisites are met unless explicitly labeled **`Preview / Audit Only`** with a defined gap-closure sequence.

| Course / Track | Required Prerequisites in This Plan | Earliest Normal Start | Preview / Audit Rule & Gap Closure |
|---|---|---|---|
| **O/L Literature Papers (New Texts)** | *Wave* read (prose); *Twilight of a Crane* read (drama); opening half of *Prince and the Pauper* read (fiction) | Upon finishing text / half-novel | Do not answer prompts on unread texts or on *Prince and the Pauper* before its midpoint. |
| **German Early A1** | Existing basic present tense & numbers; precedes French daily | Week 1 | Stage 1 → Stage 2 → Stage 3 grammatical dependency. |
| **French Trial** | Zero French baseline; day's German complete | Week 1 (trial only) | Never runs ahead of German; evaluated Week 4 Sunday. |
| **Nand2Tetris Part I** | Binary & basic algebra | Week 1 | Strict Project 1 → 2 → 3 → 4 → 5 → 6 sequence. Project 6 (Assembler) included. |
| **Beej's Guide to C** | C++ familiarity (`boids` repo); Linux CLI | Week 1 | Strict Ch 1–12 progression; no Nand2Tetris Part II in C until dynamic memory & file I/O complete. |
| **Electronics Bench (All About Circuits)** | **Nand2Tetris P1–P2 (ALU)** + **18.01 calculus review** (for RC) | **Month 2** (after ALU passes) | Bench remains `Rs. 0` software-only until ALU passes all `.tst` cases. |
| **Competitive Programming** | C++17 STL (`vector`, `sort`, `set`, `map`) | Week 1 | CPH Ch 1–6 (Bronze) before Ch 7–14 (Silver/DP/Graphs). |
| **MIT 18.01SC Review** | Pre-calc & trig (strong) | Week 1 | Closes integration, Taylor, and separable-ODE gaps before 18.02SC & 8.02. |
| **MIT 18.06SC Linear Algebra** | 18.01 basic | Week 1 | Unit I unlocks IBM Course 1 & 18.02; Unit II unlocks IBM Courses 2–4 & 18.03 systems. |
| **MIT 18.02SC (Units 3–4)** | **18.01SC review** + **18.06SC Unit I** + Unit 1–2 diagnostic | Month 2 (after 18.01 review & 18.06 Unit I) | Closes Green's/Stokes'/Divergence theorems required by MIT 8.02. |
| **MIT 18.03SC Differential Equations** | **18.01SC review** + **18.06SC Unit I–II** | Month 3–4 | Required official prerequisite before MIT 8.03SC and 8.04. |
| **MIT 18.05 / 6.041SC Probability** | 18.01 + basic multivariable integration | Month 4–5 | Supports IBM Course 4 QEC and noise modeling. |
| **IBM Quantum Course 1** | Complex numbers + **18.06SC Unit I** (concurrent OK) | Week 1 | Finite-dimensional matrix arithmetic only; Courses 2–4 require 18.06SC Unit II. |
| **MIT 8.02 Electricity & Magnetism** | **18.01SC review** + **18.02SC Units 3–4** (co/pre) | Month 2–3 | Required foundational background before 8.03SC & 8.04. |
| **MIT 8.03SC Vibrations & Waves** | **MIT 8.02** + **MIT 18.03SC** | Month 5 | Required official prerequisite before normal MIT 8.04. |
| **MIT 8.04 Quantum Physics I** | **MIT 8.02** + **18.02SC** + **18.03SC** + **MIT 8.03SC** | **Month 7** (normal progression) | **Months 1–2: `PREVIEW / AUDIT ONLY` limited to Lectures 1–2 (Mach-Zehnder / Stern-Gerlach finite-state intuition).** Gap closure runs through 18.01 → 18.02 → 8.02 → 18.03 → 8.03 before Lectures 3–24 and formal PSets begin. |

**Key corrections from audit §4:**
- MIT 18.03SC: prerequisite is 18.01; 18.02 is co-requisite. Invented "18.06SC Unit I–II" removed.
- MIT 8.03SC: prerequisites are 18.02 and 8.02; 8.01 familiarity and some 18.06 math expected but not formal gate. Separated "formal prerequisite" from "recommended preparation."
- MIT 8.04: formal prerequisites are 8.03 and 18.03. 8.02 and 18.02 treated as upstream preparation, not formal prerequisites. "Preview / Audit Only" rule for Lectures 1–2 until gap closure completes.
- IBM Quantum Course 1: readiness check (vectors, 2×2 matrices, complex arithmetic) instead of requiring all 18.06 Unit I.
- Nand2Tetris Part I: Project 6 (Assembler) included explicitly.
- Nand2Tetris Part II: prerequisite is introductory programming, not C pointers/structs/manual memory mastery.

# 15. Collapse and Capacity Priority

In collapse weeks, cut strictly in this order (first dropped to last protected). Monthly adjustments based on actual progress, not checkbox completion.

## 15.1 Collapse Priority Order

1. **French** — pause entirely (Month 1 trial only; if dropped, capacity reverts to German/CE).
2. **German** — cut before technical and school streams. In Minimum mode, German is the **only** language retained; French, English extras, and other languages are collapsed.
3. **English extras** — cut syntax/speaking/lexicon extras; keep 15-min daily reading protected last.
4. **Quantum** — cut first among technical streams. Paused in Minimum mode; resumes in Standard/Extended if foundations are complete.
5. **Mathematics** — pause new lectures; hold active PSet. In Minimum mode, Mathematics is paused entirely.
6. **Competitive Programming** — reduce to **2 problems/week total** (Friday only), no lower. In Minimum mode, 2 problems/week (Fri only).
7. **Computer Engineering** — **protect at all costs among technical streams** (#7/8 in this list). Pause at the last passing test/build; do not restart. CE is the **last** technical stream cut — never second-to-last.
8. **School Subjects, Weekly 3-Hour O/L Literature Paper, and 15-Minute Daily Reading** — protected last; papers shift ≤1 week, never dropped.

## 15.2 Capacity Model — Three Operating Levels per Week

- **Minimum:** Preserve the primary CE progression and essential school obligations. CP drops to 2 problems, Quantum paused, Maths paused, languages reduced to German only, reading retained. This mode is activated when progress stalls or external pressure (exams, illness) increases.
- **Standard:** Follow the intended weekly allocation as defined throughout this Bible (4 CE blocks, 1.5 CP, 1.5 Quantum, 1 Maths, full language sequences per their rules, 8 technical blocks total). This is the default target.
- **Extended:** Additional capacity spent on independent projects, Quantum depth, or Mathematics independent study. May include extra German input, additional CP problems beyond 2/week, extended reading, or independent exploration of topics not in the weekly allocation. Monthly adjustments based on actual progress — if the user consistently has surplus capacity after completing all allocated tasks, upgrade to Extended mode; if capacity consistently falls short, downgrade to Minimum.

**Monthly review** ( §12) determines the capacity mode for the following month. The review is based on actual output and progress, not on whether checklist items were ticked.

---

Bible ready for approval. Do not write Month 1 until approved.