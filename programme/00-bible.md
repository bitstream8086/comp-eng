# Study Bible

**Version:** Corrected consistency edition  
**Status:** Ready for approval audit; Month 1 is not included.  
**Platform:** EndeavourOS Linux  
**Currency:** Sri Lankan rupees (LKR)  
**Resource policy:** Free learning resources and FOSS wherever practical; library copies are permitted when already available at no cost.

---

## Table of Contents

1. [Educational Philosophy and Priorities](#1-educational-philosophy-and-priorities)
2. [Operating Rules and Standing Constraints](#2-operating-rules-and-standing-constraints)
3. [Computer Engineering — Primary Progression](#3-computer-engineering--primary-progression)
4. [Quantum — Supporting Specialisation](#4-quantum--supporting-specialisation)
5. [Mathematics — Just-in-Time Prerequisites and Independent Study](#5-mathematics--just-in-time-prerequisites-and-independent-study)
6. [Competitive Programming — Supporting Activity](#6-competitive-programming--supporting-activity)
7. [Academic Responsibilities and O/L Literature](#7-academic-responsibilities-and-ol-literature)
8. [Languages and Enrichment](#8-languages-and-enrichment)
9. [Projects and Portfolio](#9-projects-and-portfolio)
10. [Learning Methodology — Competency, Retention, and Assessment](#10-learning-methodology--competency-retention-and-assessment)
11. [Operating System — Day Types and Weekly Allocation](#11-operating-system--day-types-and-weekly-allocation)
12. [Evaluation and Monthly Adaptation](#12-evaluation-and-monthly-adaptation)
13. [Hardware Roadmap — Milestone-Driven and LKR-Costed](#13-hardware-roadmap--milestone-driven-and-lkr-costed)
14. [Prerequisite and Source Map](#14-prerequisite-and-source-map)
15. [Collapse Priority, Capacity Modes, and Independent Exploration](#15-collapse-priority-capacity-modes-and-independent-exploration)

---

<a id="1-educational-philosophy-and-priorities"></a>

## 1. Educational Philosophy and Priorities

### 1.1 Intended outcome

The programme develops broad intellectual familiarity alongside serious competence in selected areas. Its centre of gravity is **Computer Engineering**: understanding, designing, implementing, testing, debugging, and integrating computer systems across the hardware/software boundary.

The programme is not a collection of equally weighted curricula. Its hierarchy is:

1. **Computer Engineering — primary progression.** The main sustained technical pursuit, progressing from digital logic and architecture through systems programming, electronics, embedded systems, and digital design/FPGA work.
2. **Quantum — supporting specialisation.** A balanced study of quantum computation and the physics/engineering of real quantum hardware. It grows out of the mathematical and engineering foundations rather than operating as a separate physics degree from the beginning.
3. **Competitive Programming — supporting activity.** Develops algorithmic reasoning and disciplined problem-solving. It does not have an independent NOI/IOI or professional-competition target.
4. **Mathematics — foundations and independent study.** Mathematics required by CE and Quantum is learned just in time. Separate mathematical interests remain available for exploration without creating another compulsory full curriculum.
5. **Academic obligations.** School subjects, examinations, and O/L Literature are protected responsibilities. They are not optional enrichment and must not be displaced by the extracurricular programme.
6. **Languages and broader enrichment.** English proficiency, German, the conditional French trial, literature, reading, and independent exploration enrich the programme. Within the school/language obligation hierarchy, the order is **School > English > German > French**. English proficiency is above German and French, but its extra practice remains scheduled on Holi Days only. Their workloads remain subordinate to school obligations and the primary CE progression.

### 1.2 Relationship between the technical streams

- **CE is the main discipline.** Quantum and CP support or extend it; they do not receive equal standing.
- **Quantum has two connected dimensions:** quantum information/computation and physical implementation. The intended outcome is to understand both what quantum programs do and how real devices implement, control, and measure qubits.
- **CP supports computational reasoning.** It is deliberately bounded so it does not become a second primary specialisation.
- **Mathematics serves two purposes:** provide the tools needed by CE/Quantum and remain an area of independent intellectual interest.
- **Projects integrate knowledge.** Course completion is not the final measure of progress; the ability to explain, implement, debug, and transfer ideas matters more.

### 1.3 Stable direction, adjustable execution

The long-term direction remains stable. The active units, project scope, resources, and capacity mode may change during monthly reviews according to actual progress, school demands, available capacity, and emerging interests. Monthly adjustments refine the programme; they do not casually replace its central direction.

---

<a id="2-operating-rules-and-standing-constraints"></a>

## 2. Operating Rules and Standing Constraints

### 2.1 Standing constraints

- **Platform:** EndeavourOS Linux. Workflows should be Linux-native. No Windows-dependent learning path is required.
- **Cost:** Courses and digital learning resources must be free and FOSS-compatible wherever possible. Existing library copies may be used at `Rs. 0`; no paid course or subscription is required.
- **Hardware budget:** Plan physical hardware contributions within `Rs. 2,000–5,000/month`, costed in LKR. The full current hardware estimate requires approximately `Rs. 3,300/month` on average including the contingency allowance; a lower contribution means delaying or reprioritising purchases.
- **School mornings:** Wake-up on school days is `05:30`. There is **no before-school study slot**.
- **Commute:** No commute study is scheduled.
- **Order over clock:** Tasks are defined by bounded units and outputs, not minute/hour quotas. The only fixed-duration items are the **3-hour O/L Literature paper**, timed school papers sat at their official duration, and **15 minutes of daily reading**.
- **Single daily queue:** Each day has one ordered queue. A task begins when the previous task finishes. No parallel two-slot structure is assumed.
- **No checklists:** No printable checkboxes or imposed task-completion diary.
- **Diary:** Freeform and written only as needed.
- **Self-marking:** The user self-marks all Literature and school papers using their own past, term, provincial papers, and available marking schemes. No AI marking and no AI-generated model papers.
- **Resources:** Learning links and materials are embedded in their relevant stream sections; there is no separate resources appendix.

### 2.2 Day types

There are exactly two day types, determined by **school attendance**, not by the weekday:

- **School Day:** Any day school is in session. Default only: Monday–Thursday.
- **Holi Day:** Any day school is not in session, including weekends, public holidays, and vacations. Default only: Friday–Sunday.

The attendance calendar supplied by the user overrides these defaults. No third day type exists.

**Attendance-flip rule:** When attendance flips a day, that day's technical block rotates to the next available Holi Day; no block is dropped, only re-timed. If no open slot remains in that week without exceeding the two-technical-block daily limit, the displaced block carries to the first available Holi Day of the following week. It remains outstanding until completed.

### 2.3 Operational definition of a block and sitting

- **Technical block:** One bounded learning objective with a clear stopping point. Examples: “Nand2Tetris Project 2 ALU passes all supplied `.tst` tests”; “Beej Chapter 5 pointer exercises compile and run cleanly under the selected checks”; or “the current UART testbench passes its defined cases.” A block is not a fixed number of minutes. It may be split across two calendar days. The output must be complete before moving to the next learning objective; the next scheduled block resumes the unfinished objective if necessary.
- **Short technical sitting / half-block:** A deliberately smaller bounded output, such as two CP problems or one small Quantum simulation/recall task. It is recorded as `0.5` block for allocation accounting.
- **Language sitting:** One grammar/input unit, one associated drill, and one concrete output (for example, written sentences, a paragraph, or a recording). It is not measured by a duration target.
- **Paper:** A clock-bound examination task sat at the paper's official duration. This is the only category of study task, apart from the 3-hour Literature paper and nightly reading, with a fixed duration.
- **Daily reading:** Exactly 15 minutes. The output is the point reached in the current text; no separate page quota is imposed.

### 2.4 Workload rules

- No more than **two technical blocks/sittings in one day** in Standard mode.
- A full block may be continued rather than abandoned simply because its first calendar slot ends.
- A time-bound paper does not count as a technical block.
- The weekly technical allocation is a Standard-mode target, not a reason to rush an unfinished output.
- Minimum and Extended modes are defined in §15.2.

---

<a id="3-computer-engineering--primary-progression"></a>

## 3. Computer Engineering — Primary Progression

**Priority:** Primary technical progression.  
**Standard allocation:** **4 blocks/week** — Monday, Tuesday, Friday, and Sunday.  
**Purpose:** Build serious capability across digital logic, computer architecture, systems programming, electronics, embedded systems, and FPGA/digital design. Subtracks are progressively integrated through projects.

### 3.1 Sub-Track A: Digital Logic and Architecture

**Resources:**

- [Nand2Tetris](https://www.nand2tetris.org/) and its [web IDE](https://nand2tetris.github.io/web-ide/) — free.
- [Logisim Evolution](https://github.com/logisim-evolution/logisim-evolution) — FOSS.
- Icarus Verilog, GTKWave, Yosys, and the open-source Tang Nano 9K toolchain — FOSS/Linux-compatible where supported.

**Unit order:**

| Project | Main work | Bounded output |
|---|---|---|
| Nand2Tetris Project 1 | Boolean logic: `Not`, `And`, `Or`, `Xor`, `Mux`, `DMux`, and wider/multiway variants | All supplied Project 1 tests pass; explain the gate constructions. |
| Project 2 | Half/full adders, incrementer, `Add16`, ALU | 16-bit ALU passes its tests; explain control bits and arithmetic/logic modes. |
| Project 3 | Bit, register, RAM8, RAM64, RAM512, RAM4K, RAM16K, PC | Sequential components and memory hierarchy pass their tests. |
| Project 4 | Hack assembly language | Programs assemble/run in the Hack platform; explain instruction structure. |
| Project 5 | Memory, CPU, Computer | Full Hack computer passes supplied tests and runs the integrated software suite. |
| Project 6 | Hack assembler | Assembler translates Hack assembly to machine code and passes supplied tests. |

Project 6 is included. It was omitted from the earlier version.

After Project 5/6, rebuild the Hack CPU in Logisim Evolution. Then progress to Verilog RTL for an ALU, UART, and a small RISC-style core. Use Icarus Verilog for simulation and GTKWave to inspect waveforms. FPGA synthesis is a later destination, not an immediate requirement.

**Milestone destination:** Combinational/sequential logic, instruction-set concepts, CPU datapaths and control, memory organisation, HDL, simulation, synthesis, and basic timing analysis.

### 3.2 Sub-Track B: Systems C and Debugging

**Resources:**

- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — free.
- Linux `gcc` or `clang`, `gdb`, `make`, `valgrind`, AddressSanitizer, and UndefinedBehaviorSanitizer — FOSS.
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/) — later networking path.

**Source edition checked:** Beej's Guide to C Programming **v1.1.0**, dated **November 24, 2026**, as shown on the linked guide's contents page. The chapter mapping below uses that edition. Check the live table of contents again before beginning a later edition; chapter numbering may change.

**Actual chapter map and intended use:**

| Chapter | Actual title/topic in v1.1.0 | Programme use |
|---:|---|---|
| 1 | Foreword | Read only for orientation; not a technical chapter. |
| 2 | Hello, World! | Compiler, compilation, C versions, first program. |
| 3 | Variables and Statements | Variables, types, operators, expressions, boolean operations, control flow. |
| 4 | Functions | Function calls, parameters, prototypes, return values. |
| 5 | Pointers—Cower In Fear! | Addresses, pointer types, dereferencing, pointer parameters, `NULL`. |
| 6 | Arrays | Array initialisation, bounds, multidimensional arrays, array/pointer relationship. |
| 7 | Strings | C strings, termination, length, copying. |
| 8 | Structs | Struct declaration, initialisation, passing, returning, member access. |
| 9 | File Input/Output | `FILE*`, text/binary file reading and writing, EOF. |
| 10 | `typedef`: Making New Types | Type aliases and struct aliases. |
| 11 | Pointers II: Arithmetic | Pointer arithmetic, array/pointer equivalence, `void*`. |
| 12 | Manual Memory Allocation | `malloc`, `free`, `calloc`, `realloc`, error checking, aligned allocations. |
| 13 | Scope | Block scope, file scope, loop scope, variable hiding. |
| 14 | Types II: Way More Types! | Signed/unsigned integers, character types, integer widths, floating-point types and constants. |
| 15 | Types III: Conversions | String/numeric conversions, integer and floating conversions, implicit/explicit conversions. |
| 16 | Types IV: Qualifiers and Specifiers | `const`, `restrict`, `volatile`, `_Atomic`, storage-class specifiers. |
| 17 | Multifile Projects | Header organisation, include guards, object files, separate compilation. |
| 18 | The Outside Environment | Command-line arguments, exit status, environment variables. |
| 19 | The C Preprocessor | Includes, macros, conditional compilation, built-ins, macro arguments and related directives. |
| 20 | Structs II: More Fun with Structs | Nested/self-referential structs, flexible arrays, padding, bit-fields, unions. |
| 21 | Characters and Strings II | Escape sequences and character/string details. |
| 22 | Enumerated Types | `enum` behaviour, values, scope, style. |
| 23 | Pointers III: Pointers to Pointers and More | Pointer-to-pointer, multibyte values, function pointers and pointer conversions. |
| 24 | Bitwise Operations | Bitwise AND/OR/XOR/NOT and shifts. |
| 25 | Variadic Functions | Variadic function arguments and `va_list`. |
| 26 | Locale and Internationalization | Locale and monetary formatting. |
| 27 | Unicode, Wide Characters, and All That | Unicode, encodings, wide/multibyte characters. |
| 28 | Exiting a Program | Normal exits, `exit`, `assert`, `abort`, and related functions. |
| 29 | Signal Handling | Signals and signal-handler constraints. |
| 30 | Variable-Length Arrays | VLA syntax, use, compatibility and limitations. |
| 31 | `goto` | Labels, cleanup patterns, and control flow. |
| 32 | Types Part V: Compound Literals and Generic Selections | Compound literals and `_Generic`. |
| 33 | Arrays Part II | Array parameter qualifiers and related details. |
| 34 | Long Jumps with `setjmp`, `longjmp` | Non-local jumps and their pitfalls. |
| 35 | Incomplete Types | Incomplete types and self-referential/header-file patterns. |
| 36 | Complex Numbers | C complex types and complex arithmetic. |
| 37 | Fixed Width Integer Types | Exact-width integer types, constants, limits and format specifiers. |
| 38 | Date and Time Functionality | C date/time types and conversions. |
| 39 | Multithreading | Threads, data races, mutexes, condition variables and thread-local storage. |
| 40 | Atomics | Atomic types, memory ordering and synchronisation. |
| 41 | Function Specifiers, Alignment Specifiers/Operators | Inline/noreturn and alignment facilities. |

**Core learning sequence:** Work through the guide in its actual order, beginning with Chapters 2–19. Do not try to complete one or two chapters merely to meet a sitting quota: finish the current chapter's relevant exercises and a small independent program before advancing. Chapters 20–41 are later reference/depth material. Prioritise Chapters 20, 22–24, 27, 35, 37, and 39–40 when the CE projects require them; the remaining advanced chapters are not a Month 1 obligation.

For C work, use a consistent baseline such as:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -g \
  -fsanitize=address,undefined program.c -o program
```

Use `gdb` to inspect execution and `valgrind` where applicable. C17 is the programme's baseline; newer guide material that depends on C23 features (for example, `#embed`) is reference material unless the compiler/toolchain and programme explicitly move to a newer standard.

**Later independent projects:** Beej's Guide to Network Programming and selected Nand2Tetris Part II-inspired tools may be implemented in C after the necessary programming concepts are learned. **Nand2Tetris Part II is an independent implementation project if the user chooses to implement its VM, compiler, or OS components in C; C mastery is not an official prerequisite imposed by the Nand2Tetris course.** Its stated programming prerequisite is introductory programming, not C pointer/struct/manual-memory mastery.

**Milestone destination:** Confident C, pointers and memory, debugging, separate compilation, command-line tools, binary/program structure, system interfaces, networking, and embedded C.

### 3.3 Sub-Track C: Electronics and Embedded Systems

**Resources:**

- [All About Circuits Textbook](https://www.allaboutcircuits.com/textbook/) — free online.
- Raspberry Pi Pico/RP2040 C SDK, `picotool`, OpenOCD, and relevant Linux tooling — FOSS.
- STM32F103C8T6 Blue Pill and ST-Link-compatible debugging flow — subject to board authenticity and toolchain checks.
- Tang Nano 9K FPGA board — later physical FPGA target.

**Sequence:**

| Phase | Topic | Bounded output |
|---|---|---|
| All About Circuits, Vol. I, Chapters 1–5 | Voltage/current, Ohm's law, Kirchhoff's laws, resistor networks and dividers | Low-voltage breadboard circuits checked with a multimeter; written circuit calculations. |
| Vol. I, Chapter 16 | Capacitors and RC transients | Calculate the time constant and compare discrete voltage readings with the expected charging/discharging behaviour. A continuous analogue waveform is not claimed from a digital logic analyser. |
| Vol. III, Chapter 4 | BJT switching and introductory transistor behaviour | Explain and test a low-voltage transistor switching circuit. |
| Vol. IV, Chapters 3 and 10 | Logic circuits and 555 timer | Measure the 555 output-pin square wave with a suitable digital instrument; distinguish it from the timing capacitor's charging/discharging voltage, which requires an oscilloscope/analogue input. |
| RP2040 | GPIO, PWM, UART, timers, ADC, interrupts and SDK workflow | Firmware for GPIO, PWM, UART and a sensor/peripheral; build and flash reproducibly. |
| STM32 | Cortex-M timers, GPIO, SPI, I2C, interrupts and SWD debugging | Small peripheral driver and sensor-integration project with a repeatable debug/build process. |
| FPGA target | Tang Nano 9K, Verilog synthesis and I/O | Synthesised counter/UART/display project with simulation and board-level verification. |

The DSO138/DSO150 is not scheduled until the later oscilloscope milestone in §13. Before a suitable oscilloscope is available, RC response is studied through calculation, simulation, and discrete multimeter observations; no continuous analogue trace is claimed. The USB logic analyser is reserved for digital timing, logic levels, UART, and similar signals.

For the 555 timer, the **output pin** produces the square-wave output. The **timing capacitor node** follows a charging/discharging waveform. These are different measurement points and must not be described as the same waveform.

**Milestone destination:** Low-voltage electronics, measurement, microcontroller firmware, peripheral protocols, interrupts, and hardware/software interfacing.

### 3.4 Sub-Track D: HDL and FPGA

HDL/FPGA is not a separate parallel course. It emerges from Digital Logic and Architecture:

1. Nand2Tetris chip-level logic and CPU model.
2. Logisim Evolution reconstruction of the Hack CPU.
3. Verilog RTL for ALU and UART, followed by a small RISC-style design.
4. Icarus Verilog simulation and GTKWave inspection.
5. Yosys synthesis and an open-source Tang Nano 9K flow, subject to compatibility verification at the point of use.

**Milestone destination:** RTL design, simulation, synthesis, timing awareness, FPGA prototyping, and hardware/software co-verification.

### 3.5 Integrated project sequence

Each school term should culminate in a project combining at least two CE subtracks. These are destinations, not calendar deadlines:

- **Term 1:** Digital logic build such as a calculator or ALU using Nand2Tetris/Logisim, with test evidence.
- **Term 2:** C/RP2040 firmware project using GPIO and UART.
- **Term 3:** RP2040 peripheral project combining PWM, ADC, timers, and interrupts.
- **Term 4:** FPGA/embedded integration combining Verilog logic with a C host or controller.
- **Term 5+:** Capstone selected from a systems/embedded device, an OS-oriented project, a networked embedded system, or an FPGA accelerator.

Project scope is adjusted to actual mastery and school capacity. A project is not rushed to match a term label.

### 3.6 Long-term CE competency map

These are progression destinations, not simultaneous active streams. Each activates only when its entry criteria are met.

| Destination | Starting point and resources | Competencies to develop | Exit criterion |
|---|---|---|---|
| **Computer architecture** | Nand2Tetris Projects 1–6; *The Elements of Computing Systems* as the course reference; selected chapters of Hennessy & Patterson, *Computer Organization and Design* (library copy or legitimately free access); optional [MIT 6.004 Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) | Instruction-set design, datapaths/control, pipelining, cache architecture, memory hierarchies, performance measurement and processor trade-offs | Explain and compare a simple processor pipeline/cache design; implement or simulate a small architectural feature and justify its trade-offs. |
| **Operating systems** | C pointers, structs, memory, file I/O and multifile build work; [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/); optional [MIT 6.1810 Operating System Engineering/xv6](https://pdos.csail.mit.edu/6.S081/2026/) later | Processes, system calls, address spaces, virtual memory, scheduling, concurrency, file systems, interrupts and software/hardware interaction | Explain process and memory behaviour; complete a selected OS simulator/programming exercise; later, modify a small teaching OS component after its prerequisites are satisfied. |
| **Networking** | C functions, pointers, structs, file I/O and command-line arguments; [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/); optional Kurose & Ross, *Computer Networking: A Top-Down Approach* (library copy/legitimate access) | Sockets, client/server design, TCP/IP layering, data framing, error handling and basic protocol reasoning | Independently build and debug a small client/server program and explain its request/response path and failure modes. |
| **Embedded systems** | Systems C plus the RP2040 and STM32 phases in §3.3; optional *Making Embedded Systems* (library copy) | Firmware structure, peripheral protocols, timers, interrupts, memory constraints, debugging, and introductory RTOS concepts | Deliver a documented microcontroller project with multiple peripherals, reliable event handling, repeatable builds, and a clear account of resource constraints. |
| **Digital design and FPGA** | Nand2Tetris, Logisim, Verilog simulation; Icarus Verilog, GTKWave, Yosys, nextpnr/openFPGALoader and Tang Nano 9K where supported | RTL, synthesis, pin/timing constraints, state machines, interface design, timing closure concepts and simulation/board verification | Design, simulate, synthesise and demonstrate a non-trivial FPGA module; explain the difference between RTL simulation and physical timing/implementation. |

None of these destinations is to be scheduled as a separate weekly stream now. Their entry points are activated after the relevant primary CE work has produced the required foundations.

---

<a id="4-quantum--supporting-specialisation"></a>

## 4. Quantum — Supporting Specialisation

**Purpose:** Understand quantum computing as both a computational discipline and an engineered physical technology. Quantum is a supporting specialisation of CE, not a parallel physics degree.

**Standard allocation:** **1.5 blocks/week** — Thursday core block plus Saturday short block.  
**Capacity:** Paused in Minimum mode; progresses in Standard mode; may deepen in Extended mode.

### 4.1 Foundation

**Topics:** Complex arithmetic, vectors, inner products, 2×2 matrices, matrix multiplication, basic probability, and Python/Qiskit simulator setup.

**Readiness check for IBM Quantum Course 1:** The user should be able to manipulate complex numbers, vectors, 2×2 matrices, and inner products at an introductory level. This is a small readiness check, **not a requirement to complete MIT 18.06 Unit I**.

**Resources:**

- [IBM Quantum Learning — Basics of Quantum Information](https://learning.quantum.ibm.com/course/basics-of-quantum-information) — primary learning spine.
- Local Python, Qiskit, and Qiskit Aer for statevector and circuit simulation.
- MIT 18.06SC material when specific linear algebra concepts are needed; see §5 and §14 for its formal prerequisite and the programme's self-study order.

**Output:** Run and explain small statevector/circuit examples locally; record the state, operation, and measurement interpretation in the user's own notes.

### 4.2 Core quantum information and computation

Progress through IBM Quantum Learning's relevant sequence as the mathematical readiness check is met:

- Single systems and qubit statevectors.
- Multiple systems and tensor products.
- Quantum gates and circuits.
- Measurement and probabilities.
- Entanglement, Bell states and the CHSH inequality.
- Introductory quantum algorithms, including Deutsch–Jozsa, Simon, Grover, and a conceptual Shor overview.
- Introductory quantum error-correction concepts, such as bit-flip repetition and stabiliser intuition, when the required probability and linear-algebra concepts are ready.

**Output:** Independently construct and simulate small circuits; interpret measurement results; explain what an algorithm is doing and what its limitations are. Do not equate simulator output with evidence of quantum advantage.

**Qiskit Textbook status:** The [Qiskit Textbook repository](https://github.com/Qiskit/textbook) is archived and states that the material has been superseded by IBM Quantum Learning. It is an **optional historical supplementary resource only**, not the main learning spine. Its examples may require adaptation and should not be treated as maintained documentation.

### 4.3 Progressive physical understanding

Physical concepts are introduced when they explain a computational idea: two-level systems, energy levels, measurement, decoherence, noise, and why error correction is needed. MIT 8.04 is a later formal physics course, not an immediate prerequisite for starting the finite-dimensional computational material.

The initial comparison of hardware platforms may be qualitative, but the programme's long-term destination is deeper physical and engineering understanding as listed in §4.4. The former “qualitative notes only” endpoint is removed.

### 4.4 Future quantum hardware and engineering competencies

These are **future competencies**, not active Month 1 tasks and not additional weekly streams. Each activates only when the appropriate mathematics, physics, and CE foundations are in place.

| Platform/competency | Future knowledge to develop | Resource at activation | Evidence of understanding |
|---|---|---|---|
| **Superconducting qubits** | Josephson-junction physics, transmon energy levels, microwave control, resonators, readout, decoherence and cryogenic systems | MIT 8.04 as physics foundation; selected IBM Quantum hardware courses/documentation; *Quantum Computing: An Applied Approach* by Jack D. Hidary (library copy) | Explain the physical two-level approximation, how microwave control/readout relate to qubit operations, and the engineering role of the cryogenic environment. Compare a documented device's coherence/gate/readout metrics without treating one snapshot as universal. |
| **Trapped-ion qubits** | Ion confinement, internal atomic states, laser manipulation, optical control, gates and measurement | Free IBM/Princeton/ETH lecture notes and selected reputable papers chosen when this destination activates; Princeton's open [Introduction to Quantum Computing](https://www.cs.princeton.edu/courses/archive/fall26/cos396/) may support the wider computational context but is not, by itself, a trapped-ion hardware course | Explain how an ion is trapped and controlled, how information is encoded, and what the principal control/readout challenges are. |
| **Photonic qubits** | Optical modes, polarisation/path encoding, interferometry, photon sources, detection and photonic circuit principles | Free open lecture notes titled *Introduction to Quantum Photonics* selected and checked at activation, plus relevant university lecture materials and review papers | Trace a simple photonic circuit, explain the encoding and measurement, and identify the role of sources, interferometers and detectors. |
| **Quantum control and measurement engineering** | Control electronics, signal generation, microwave/RF chains, measurement, readout, calibration and feedback | CE Electronics/Embedded progression in §3.3 plus IBM's [calibration and benchmarking documentation](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/calibration-jobs) and [QPU information guide](https://qiskit.qotlabs.org/docs/guides/qpu-information) | Explain the signal/control/readout chain at a block-diagram level and connect calibration parameters to measured device performance. |

This path intentionally connects Quantum to CE: control electronics and signal generation connect to electronics/embedded; data acquisition and readout connect to measurement and C; digital control and timing connect to architecture and FPGA work.

### 4.5 Physics course progression and formal gates

Physics depth is introduced only when required. MIT courses are not treated as arbitrary month deadlines:

1. Build the relevant calculus and physics foundation.
2. Complete the appropriate E&M and wave preparation.
3. Study MIT 8.04 after its formal prerequisites — 8.03 and 18.03 — are met.

The exact formal prerequisites and recommended preparation are listed consistently in §14. Early conceptual previews do not count as normal course progression or as a substitute for prerequisites.

---

<a id="5-mathematics--just-in-time-prerequisites-and-independent-study"></a>

## 5. Mathematics — Just-in-Time Prerequisites and Independent Study

**Standard allocation:** **1 block/week**, Wednesday. Mathematics is a foundation for CE and Quantum, while selected independent topics remain available in Extended mode or the monthly exploration slot.

### 5.1 Mathematics required for Computer Engineering

- **Calculus:** MIT 18.01SC review for derivatives, integration, Taylor series and the differential-equation ideas needed for RC behaviour and signals.
- **Multivariable calculus:** MIT 18.02SC as needed for fields, vector calculus and later physics. The programme begins with a diagnostic; mastered material is not automatically repeated.
- **Linear algebra:** MIT 18.06SC for systems of equations, subspaces, projections, eigenvalues/eigenvectors and matrix methods. Its formal MIT prerequisite is 18.02; see §14. Self-study topics may be previewed, but the course is not represented as having a different official prerequisite.
- **Discrete mathematics:** Developed explicitly through the named CP/CE milestones in §6.3 rather than treated as incidental or made into a separate weekly block.

### 5.2 Mathematics required for Quantum

- **Complex numbers, vectors, matrices and inner products:** Readiness concepts for IBM Quantum Course 1.
- **Linear algebra:** Eigenvalues/eigenvectors, unitary transformations, tensor products and later density matrices are introduced when required by the Quantum sequence.
- **Probability:** MIT 18.05 or the relevant 6.041SC material when measurement statistics, noise and QEC need it. Check each course's own prerequisites at activation; they are not interchangeable course codes with automatically identical gates.
- **Differential equations and waves:** MIT 18.03SC and 8.03SC when the physical path reaches driven systems, oscillators and wave behaviour. Their formal prerequisites are in §14.

### 5.3 Mathematics for its own interest

Optional topics may include number theory, geometry, combinatorics, abstract algebra, real analysis, mathematical logic, or proof techniques. These are not compulsory weekly courses. They remain available through Extended mode and the monthly independent-exploration slot in §15.3.

### 5.4 Course sequence and prerequisite corrections

| Course | Programme sequence | Formal prerequisite/corequisite used in this Bible | Programme treatment |
|---|---|---|---|
| MIT 18.01SC Single Variable Calculus | Review by diagnostic and selected problem sets | Precalculus and trigonometry are assumed preparation | Start with the areas needed by CE/physics; do not rewatch mastered lectures without a reason. |
| MIT 18.02SC Multivariable Calculus | Complete missing areas after 18.01 | 18.01 is the prerequisite | Diagnose early units; study the missing vector/multivariable calculus and vector-calculus topics. |
| MIT 18.06SC Linear Algebra | After the 18.02 foundation is established | 18.02 is the formal MIT prerequisite; calculus is not mathematically needed to learn the subject, but MIT lists it for enrolment | Use selected early self-study ideas only as previews; do not label 18.01 alone as the official course prerequisite. |
| MIT 18.03SC Differential Equations | After 18.01; can run alongside 18.02 when its vector/matrix arithmetic is ready | **18.01 prerequisite; 18.02 corequisite** | Do not require 18.06 Units I–II as an official prerequisite. Linear algebra may be useful for systems topics, but it is not the formal gate. |
| MIT 18.05 Probability and Statistics | After the required calculus foundation | 18.02 is the formal MIT prerequisite | Introduce when QEC/noise modelling requires probability. |
| MIT 6.041SC Probabilistic Systems Analysis | Alternative probability course | Check the specific edition's course prerequisites when activated | Do not silently assume its formal prerequisites are identical to 18.05. |

The current MIT prerequisite descriptions are checked in §14.2. A course's formal MIT enrolment prerequisite is distinguished from the lighter mathematical readiness needed for independent study of selected material.

---

<a id="6-competitive-programming--supporting-activity"></a>

## 6. Competitive Programming — Supporting Activity

**Purpose:** Strengthen algorithmic reasoning and implementation discipline in C++17. CP is a supporting activity, not an NOI/IOI-track target.

**Standard allocation:** **1.5 blocks/week**:

- **Friday full sitting — 1 block:** two problems from CPH/CSES or an appropriately timed Codeforces Div. 3/4 round.
- **Sunday short sitting — 0.5 block:** two upsolved/review problems from the current or earlier topic.

**Standard total:** four problems/week. No daily CP.

**Resources:**

- [Competitive Programmer's Handbook](https://cses.fi/book/book.pdf) — free.
- [USACO Guide](https://usaco.guide/) — use the C++ path.
- [CSES Problem Set](https://cses.fi/problemset/).
- [Codeforces](https://codeforces.com/) for optional live rounds when the local time is workable.

**Starting point:** Existing C++17 STL familiarity (`vector`, `sort`, `set`, `map`, strings) and prior small-program experience.

**Progression:**

1. Complexity, sorting, data structures, complete search, and greedy reasoning.
2. Prefix sums, two pointers, binary search, introductory dynamic programming.
3. Graphs, trees, shortest paths and disjoint-set union.
4. Selected Silver/Gold-level topics only when the previous foundations are consistently solved independently.

Compile using a consistent local command such as:

```sh
g++ -std=c++17 -O2 -Wall -Wextra -Wshadow \
  -fsanitize=address,undefined solution.cpp -o solution
```

For difficult problems, use brute-force comparison or a stress-test harness where appropriate. Attempt and trace the problem before opening an editorial; after reading an explanation, close it and reimplement independently.

### 6.1 Discrete mathematics progression integrated into CP and CE

Discrete mathematics is explicit, but it is **not** a new weekly stream.

| Milestone | Concepts | Where they are learned and applied |
|---|---|---|
| Logic and proof | Propositions, implications, quantifiers, proof structure, invariants | CPH introductory reasoning; C boolean/control-flow reasoning; Verilog combinational logic and truth tables. State and justify why a solution is correct. |
| Sets and combinatorics | Sets, counting, permutations/combinations, pigeonhole-style reasoning where relevant | CPH introductory chapters and CP problem analysis; identify the sample space or counting argument before coding. |
| Graphs | Graph representations, paths, connectivity, trees, traversals and graph properties | CPH graph/tree chapters (including the graph-related chapters commonly numbered 11–14 in the selected edition); apply to CSES graph problems. Check the current CPH table of contents if chapter numbering differs by edition. |
| Rigorous abstraction | Layering, invariants, interfaces, composition and correctness arguments | Nand2Tetris abstraction layers, chip specifications, test cases, C program contracts and debugging. Sanitizers provide runtime error detection; they are **not formal verification**. |

**Assessment:** Online judge acceptance is necessary but not sufficient. For selected problems, explain the algorithm, complexity, correctness argument and relevant edge cases.

**Minimum mode:** CP is paused; no CP problems are required.  
**Collapse rule in Standard mode:** If capacity falls, CP is paused before CE is reduced.

---

<a id="7-academic-responsibilities-and-ol-literature"></a>

## 7. Academic Responsibilities and O/L Literature

School responsibilities are protected. The eight school examination subjects are Mathematics, Science, History, Business and Accounting Studies (BAS), Buddhism, ICT, Sinhala, and English. O/L Literature is treated as its own protected Subject 46 preparation stream.

### 7.1 Eight school examination subjects and paper rotation

The previous rule of one paper per subject per month cannot fit four Sundays if only one timed paper is sat each Sunday. This Bible adopts a rotating eight-week cycle: **one school paper each Sunday; all eight subjects receive one paper within each eight-week cycle**, giving approximately six to seven papers per subject per year depending on the calendar.

| Subject | Study cadence | Timed paper target | Notes |
|---|---|---|---|
| Mathematics | Class/syllabus topics | Approximately 6–7/year | Grade 11 school papers; keep school syllabus separate from advanced mathematics. |
| Science | One syllabus chapter per 1–2 weeks, adjusted to class progress | Approximately 6–7/year | Use school texts and past/term/provincial papers. |
| History | One chapter per 1–2 weeks | Approximately 6–7/year | Focus on syllabus content and answer structure. |
| BAS | Class/syllabus study | Approximately 6–7/year | No forced chapter-per-week reading quota. |
| Buddhism | Class/syllabus study | Approximately 6–7/year | No forced chapter-per-week reading quota. |
| ICT | Class/syllabus study | Approximately 6–7/year | Include practical/structured questions from available papers. |
| Sinhala | Parts I–II syllabus study; Part III chapter study as required | Approximately 6–7/year | One combined paper covering Parts I–III. |
| English | School English Language syllabus and exam skills | Approximately 6–7/year | Separate from the English Proficiency stream in §8.3. |

**Eight-week Sunday paper cycle:**

| Cycle week | Paper |
|---:|---|
| 1 | Mathematics |
| 2 | Science |
| 3 | History |
| 4 | BAS |
| 5 | Buddhism |
| 6 | ICT |
| 7 | Sinhala (Parts I–III) |
| 8 | English |

Repeat the cycle. A month with a fifth Sunday does not create an extra compulsory paper; use it for a missed paper only when needed, otherwise retain it as available capacity. A paper is not doubled by default.

All papers are sat at their official duration, handwritten and closed-book where the actual examination format requires it. The user self-marks using their own papers and available marking schemes and records the score and recurring errors. AI marking and AI-generated model papers are excluded.

### 7.2 O/L Literature — Subject 46

**Immediate novel priority:** *The Prince and the Pauper* first. *The Vendor of Sweets* is **deferred indefinitely**. Do not schedule *The Vendor of Sweets* reading or paper questions unless the user explicitly reactivates it.

**Prescribed texts and known status:**

| Genre | Texts | Recorded status and order |
|---|---|---|
| Prose | *The Nightingale and the Rose*; *The Lahore Attack*; *The Lumber Room*; *Wave* | First three previously covered. *Wave* was recorded as unread. If still unread when Month 1 begins, read it during Month 1 Week 1 before attempting questions on it. |
| Drama | *The Bear*; *Twilight of a Crane* | *The Bear* previously covered. *Twilight of a Crane* was recorded as unread. If still unread when Month 1 begins, read it during Month 1 Week 2 before attempting questions on it. |
| Poetry — Nature | *To the Nile*; *A Bird Came Down the Walk*; *The Eagle*; *To the Evening Star* | Previously covered; maintain quotation and theme recall. |
| Poetry — Conflict | *War is Kind*; *The Terrorist, He's Watching*; *Farewell to Barn and Stack and Tree*; *Breakfast* | Previously covered; maintain quotation and theme recall. |
| Poetry — Society | *Once Upon a Time*; *I Know Why the Caged Bird Sings*; *Richard Cory*; *Big Match, 1983* | Previously covered; maintain quotation and theme recall. |
| Poetry — Life | *The Earthen Goblet*; *Father and Son*; *Fear*; *The Clown's Wife* | Previously covered; maintain quotation and theme recall. |
| Poetry — Humour | *The Camel's Hump*; *Upside Down*; *The Huntsman*; *Two's Company* | Previously covered; maintain quotation and theme recall. |
| Novels | *The Prince and the Pauper*; *The Vendor of Sweets* | *The Prince and the Pauper* is first. *The Vendor of Sweets* is deferred indefinitely. *Bringing Tony Home* is not selected in this plan. |

The previous status of *Wave* and *Twilight of a Crane* must be checked at the start of Month 1. If either has already been read, do not repeat the reading task; its paper-question prerequisite is considered satisfied.

#### *The Prince and the Pauper* reading and study progression

The novel has 33 chapters followed by a conclusion. The chapter plan below is a reading guide inside the existing **15-minute nightly reading habit**. It is not a chapter-per-night timer: continue at a natural stopping point, and aim to complete the week's range by the end of that week. If a chapter is longer than one reading sitting, continue it the next night.

| Reading week | Chapter range | Weekly theme/conflict focus |
|---:|---|---|
| 1 | Chapters 1–4 | Identity, birth, and class |
| 2 | Chapters 5–8 | Disguise, exchange, and social position |
| 3 | Chapters 9–12 | Power, vulnerability, and justice |
| 4 | Chapters 13–17 | Recognition, identity, and the midpoint reversal |
| 5 | Chapters 18–21 | Injustice, authority, and the experience of the poor |
| 6 | Chapters 22–25 | Loyalty, survival, and responsibility |
| 7 | Chapters 26–29 | Justice, mercy, and the consequences of mistaken identity |
| 8 | Chapters 30–33 and Conclusion | Restoration, legitimacy, and the meaning of power |

**Midpoint paper gate:** Do not include *The Prince and the Pauper* in a paper until Chapters 16–17 have been read. After Chapter 17 is complete, questions may cover only the chapters actually read; do not ask about later chapters before they are completed.

**Character tracking:** Keep a paper character notebook. Maintain a one-line note per chapter for each relevant appearance/development of:

- Tom Canty
- Edward Tudor
- Miles Hendon
- Hugh Hendon
- John Canty

Add other significant characters when they become important. A note should record what the character did, what changed, and why it matters; it is not a plot-summary quota.

**Quotation collection:** Record **2–3 short, useful quotations per chapter** in the paper notebook, with chapter and page reference from the user's edition. Keep excerpts short and attach a note explaining speaker/context, theme, and possible examination use.

**Weekly study focus:** In addition to nightly reading, use the weekly theme above to connect character decisions, social context, conflict, and narrative development. The Saturday paper may test only texts/chapters whose reading prerequisites have been met.

#### Literature papers and assessment

- **Saturday:** One 3-hour handwritten, closed-book O/L Literature paper.
- Include a range of prescribed texts, respecting reading prerequisites.
- After self-marking, rewrite the weakest Paper II essay before the next Saturday paper.
- Log the score and the two most recurring error patterns in `programme/tracker.csv`.
- Use actual past, provincial, term and school papers. No AI-generated model papers and no AI marking.

**Grade 10 NWP term-test versus GCE O/L preparation:** These are distinct. Immediate Grade 10 NWP term-test preparation is handled according to the actual term-test syllabus and paper format. The 3-hour Saturday paper is O/L Subject 46 practice. Do not treat a Grade 10 term-test as automatically equivalent to the full O/L Literature examination.

### 7.3 School-paper Sunday rule

Exactly **one** timed school paper is scheduled on an ordinary Sunday, following the eight-week cycle in §7.1. No two-paper Sunday is the default. A missed paper may be rescheduled only when the user explicitly chooses to make it up; the make-up is moved to the next available non-conflicting slot and does not cancel the Sunday CE block. If it cannot fit without compromising school obligations or the two-technical-block daily limit, it is carried forward.

---

<a id="8-languages-and-enrichment"></a>

## 8. Languages and Enrichment

### 8.1 German

**Purpose:** Progress from Early A1 through complete A1 and into the A2 bridge in reading, listening, speaking and writing. **No Nicos Weg and no flashcards.**

**Standard mode:** Daily, before French.  
**Minimum mode:** Three German sittings/week; French is paused.

**Resources:**

- [Grimm Grammar](https://coerll.utexas.edu/gg/) and [Deutsch im Blick](https://coerll.utexas.edu/dib/) — free.
- [Schubert Verlag Online-Aufgaben A1/A2](https://aufgaben.schubert-verlag.de/) — free exercises.
- [mein-deutschbuch.de](https://mein-deutschbuch.de/) — free explanations/exercises.
- [Easy German](https://www.youtube.com/@EasyGerman) — free listening/input.
- [dict.cc](https://www.dict.cc/) — dictionary.
- André Klein, *Café in Berlin*, Chapters 1–4 (library copy, `Rs. 0`) as a graded-reading supplement.
- [DW Learn German](https://learngerman.dw.com/) for selected A2-level reading/listening after the bridge; Nicos Weg remains excluded.

**Stage 1 — Early A1 consolidation:** Stem-changing present verbs (`fahren`, `lesen`, `sprechen`, `sehen`); nominative/accusative articles; `nicht` vs. `kein`; W-questions, yes/no inversion and V2 word order. Each sitting: one grammar unit, one Schubert drill, six handwritten sentences, dialogue shadowing, and three spoken Q&A exchanges. Weekly output: an 8–10 sentence paragraph.

**Stage 2 — Late A1 core:** Modal verbs and `Satzklammer`; separable-prefix verbs; imperative; time prepositions (`am`, `um`, `im`). Same bounded sitting structure. Stage output: a 12-sentence paragraph and one unscripted spoken monologue answering five self-written prompts.

**Stage 3 — A1 to A2 bridge:** `Perfekt` (`haben` vs. `sein`) and `Präteritum` of `sein/haben`; dative and common prepositions; possessives; subordinate clauses with `weil`, `dass`, and `wenn`. Weekly output: a 12–15 sentence past-tense narrative. Use a Goethe A1 sample paper as a self-marked checkpoint against its official key when the A1 stage is complete.

### 8.2 French — conditional four-week trial

**Purpose:** From-zero trial in Month 1 only, two sittings/week (Tuesday and Saturday), strictly after German. No flashcards.

**Resources:**

- [Language Transfer — Complete French](https://www.languagetransfer.org/) — free audio course.
- [Français interactif](https://laits.utexas.edu/fi/) — free text/audio/video materials.

**Trial sequence:**

| Sittings | Language Transfer | Français interactif | Output |
|---|---|---|---|
| 1–2 | Tracks 1–6: cognates, `c'est`, `est-ce que`, basic verbs | Chapters 0–1: alphabet, accents, nasal vowels, silent finals, greetings | Spoken synthesis, sound/spelling notes, four written greeting exchanges. |
| 3–4 | Tracks 7–12: `ne…pas`, `avoir`, `être`, questions, `il y a` | Chapters 1–2: numbers, days/months, `être` and `avoir` dialogues | Number/date drill and five `avoir`/negation sentences. |
| 5–6 | Tracks 13–18: object-pronoun introduction, `aller`, near future, `faire` | Chapter 2: regular `-er` verbs, articles, gender patterns and native video | Six `-er` sentences and short comprehension notes. |
| 7–8 | Tracks 19–24: `pouvoir`, `vouloir`, `devoir` and core syntax | Chapter 3: adjective placement/agreement, `de` after negation and synthesis | Five descriptive sentences and a six-sentence spoken self-introduction without notes. |

**End-of-trial verdict:** At the end of Week 4, retain French only if all three are true:

1. German continued without slipping because of French.
2. The user willingly started the French sittings rather than avoiding them.
3. Core patterns from Language Transfer Tracks 1–24 are recallable aloud without cramming.

If fewer than three are true, drop French cleanly. If all three are true, the user may choose to continue at one sitting/week after Month 1; continuation is not automatic.

### 8.3 English Proficiency

English Proficiency is separate from school English examination preparation and O/L Literature. It develops speaking fluency/pronunciation, syntax, writing craft, and contextual vocabulary. Its priority is above German and French, and below school subject obligations.

**Scheduling:** Holi Days only (Friday, Saturday and Sunday, plus vacation days that become Holi Days). No English-proficiency row appears in the School Day queue. School English preparation remains in §7.1. Nightly 15-minute reading remains every day.

| Pillar | Resource | Unit order and bounded output |
|---|---|---|
| Grammar and syntax | *Style: Lessons in Clarity and Grace* (library copy, `Rs. 0`) and [Purdue OWL](https://owl.purdue.edu/) | Work through the relevant *Style* lessons; pair Purdue OWL explanations with errors found in the user's own drafts. Rewrite 150–250 words of prior prose applying the active lesson. |
| Speaking and pronunciation | [BBC Learning English — Tim's Pronunciation Workshop](https://www.bbc.co.uk/learningenglish/), [Oxford Learner's Dictionaries](https://www.oxfordlearnersdictionaries.com/), Linux `arecord` or Audacity | Complete one pronunciation feature unit; record one unscripted Linux/engineering explanation covering three concrete concepts; note two phrasing/pronunciation fixes. |
| Contextual vocabulary | Oxford Learner's Dictionaries and a paper lexicon notebook | Record three contextual entries from current reading: short source fragment/page reference, register/nuance, and two original sentences per entry. No flashcards or isolated word lists. |
| Writing craft | *The Elements of Style* (library/public-domain copy where available) and active *Style* lesson | Alternate technical exposition and analytical prose. Produce one standalone 350–500 word piece and revise it in a second pass. |
| Daily reading | Physical/library novels and high-craft non-fiction | 15 minutes nightly. The immediate novel order is defined in §7.2. |

### 8.4 Daily reading

Read for **15 minutes every night**. This is the only daily fixed-duration study habit besides the time-bound papers. Begin with *The Prince and the Pauper* using the chapter ranges in §7.2. The user may later alternate with other reading, but *The Vendor of Sweets* remains deferred until explicitly reactivated.

---

<a id="9-projects-and-portfolio"></a>

## 9. Projects and Portfolio

The portfolio is a curated Git repository on the user's EndeavourOS system. It contains evidence of capability, not every scratch file.

Expected project artefacts include:

- Nand2Tetris HDL files, tests, chip explanations and assembler work.
- Logisim schematics and Verilog RTL/testbenches.
- C programs, build scripts, debugger notes, sanitizer output and selected `valgrind` summaries.
- RP2040/STM32 firmware, peripheral drivers and build instructions.
- Tang Nano 9K FPGA projects where the board/toolchain milestone is reached.
- Selected CP solutions and stress-test scripts.
- Quantum notebooks/scripts with statevectors, measurement plots and physical interpretations.
- Short write-ups for integration projects: objective, architecture, implementation, tests, debugging, trade-offs and what transferred to a new context.
- Language production samples at meaningful stages, where useful.

No imposed diary format. The portfolio is a selected technical record; the diary remains private and freeform. Avoid uploading credentials, access tokens, private personal data, or other secrets to public repositories.

---

<a id="10-learning-methodology--competency-retention-and-assessment"></a>

## 10. Learning Methodology — Competency, Retention, and Assessment

### 10.1 Progressive competency stages

Competency is progressive, not an all-or-nothing gate. Every significant CE project/course and selected Quantum/CP topic is tracked through five stages:

1. **Introduced** — seen in a lecture, reading, demonstration or worked example.
2. **Practised** — attempted with guidance, examples or partial scaffolding.
3. **Independently implemented** — built, solved or executed without step-by-step guidance. This is the **minimum stage required before progressing to the next topic**.
4. **Demonstrated mastery** — implemented independently, diagnosed an unfamiliar fault, and explained why the system or solution works.
5. **Retained and transferred** — recalled/applied later, after a gap, and used in a different context.

Progression to the next topic requires **Stage 3**. Stages 4 and 5 are revisited through cumulative review and independent challenges; the user is not blocked from all further learning merely because transfer evidence has not yet appeared.

### 10.2 Retention mechanism

- Each week's technical work includes a short cumulative review of one or two ideas from the previous two or three weeks. This review is embedded within the existing CE/CP/Quantum block; it is not an additional weekly block.
- Once per month, the Sunday CE integration block may include an independent challenge combining at least two previously learned concepts.
- If recall or transfer fails, return the relevant concept to the review queue. Do not automatically restart an entire course.
- No fixed time target is imposed; the review ends when the defined check has been attempted and recorded.

### 10.3 Technical and paper assessment

- **CE:** Nand2Tetris tests; independently built circuits/programs; clean and explainable compiler/debugger/sanitizer runs; hardware checks where suitable instruments exist; project write-ups.
- **Quantum:** notebooks execute; statevector/circuit results are interpreted; noise/measurement limitations are explained; physical claims are tied to the actual device model/resource used.
- **CP:** online judge acceptance, explanation of algorithm and complexity, correctness argument for selected problems, and independent reimplementation after consulting an editorial.
- **School/Literature:** papers self-marked by the user using their own materials and available marking schemes; record score and two recurring error patterns.
- No AI marking and no AI-generated model papers.

### 10.4 Tracker CSV

`programme/tracker.csv` is updated on Sunday. Use one row per active stream that week.

```csv
week,dates,stream,output,status,paper_score,error_pattern_1,error_pattern_2,notes
```

| Column | Specification |
|---|---|
| `week` | Integer week number. |
| `dates` | ISO range: `YYYY-MM-DD..YYYY-MM-DD`. |
| `stream` | `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, or `SCHOOL`. |
| `output` | Concrete units completed (for example, `N2T P2 ALU tests pass; Beej Ch 5 pointer exercises`). |
| `status` | `done`, `partial`, `paused`, or `dropped`. |
| `paper_score` | Self-marked score/total, or blank when no paper was sat. |
| `error_pattern_1` | Primary recurring error pattern. |
| `error_pattern_2` | Secondary recurring error pattern. |
| `notes` | Brief observation, current capacity mode, or hardware-fund note. |

---

<a id="11-operating-system--day-types-and-weekly-allocation"></a>

## 11. Operating System — Day Types and Weekly Allocation

### 11.1 Default day types

Day types are determined by actual school attendance (§2.2). The Monday–Thursday School Day / Friday–Sunday Holi Day pattern is only the default.

### 11.2 Standard weekly technical allocation

The Standard-mode total is **8 technical blocks/week**:

| Stream | Standard allocation | Named weekly slot(s) |
|---|---:|---|
| **Computer Engineering** | **4 blocks** | Monday CE Sub-Track A; Tuesday CE Sub-Track B; Friday CE Sub-Track C; Sunday CE integration block. |
| **Competitive Programming** | **1.5 blocks** | Friday full sitting (2 problems, 1 block); Sunday short sitting (2 problems, 0.5 block). |
| **Quantum** | **1.5 blocks** | Thursday core block (1 block); Saturday short block (0.5 block). |
| **Mathematics** | **1 block** | Wednesday mathematics block only. |
| **Total** | **8 blocks** | 4 + 1.5 + 1.5 + 1 = 8. |

No stream appears in more than one weekly slot except where its separate full and short sittings are explicitly identified above. There is no additional Sunday Mathematics block in the Standard grid. The Sunday CE block is the designated fourth CE block and is not optional.

### 11.3 Seven-day Standard-mode grid

| Day | Default type | Fixed school/paper responsibility | Technical slot 1 | Technical slot 2 / short slot | Notes |
|---|---|---|---|---|---|
| **Monday** | School | Homework and scheduled subject study | **CE — Sub-Track A: Digital Logic/Architecture** (1 block) | — | School work precedes CE. |
| **Tuesday** | School | Homework and scheduled subject study | **CE — Sub-Track B: Systems C/Debugging** (1 block) | — | German; French only during the trial, after German. |
| **Wednesday** | School | Homework and scheduled subject study | **Mathematics** (1 block) | — | Just-in-time mathematics. No second weekly Maths block. |
| **Thursday** | School | Homework and scheduled subject study | **Quantum — Foundation/Core** (1 block) | — | Quantum stage depends on readiness. |
| **Friday** | Holi | Literature text refresh when needed | **CP full sitting** (1 block; 2 problems) | **CE — Sub-Track C: Electronics/Embedded or integration continuation** (1 block) | Two technical blocks. No other CE subtrack is scheduled on Friday. |
| **Saturday** | Holi | **O/L Literature paper (3 hours)** and weakest Paper II essay rewrite | **Quantum short sitting** (0.5 block) | — | The Quantum short block is part of the Saturday queue and is not omitted. German; French during trial; English Holi rotation. |
| **Sunday** | Holi | **One timed school paper** from the eight-week cycle; tracker update | **CE integration block** (1 block; designated fourth CE block) | **CP short sitting** (0.5 block; 2 problems) | The paper does not cancel CE. Optional broad exploration is described in §15.3 and is not another required technical block. |

**Allocation check:** CE 4 + CP 1.5 + Quantum 1.5 + Mathematics 1 = **8 blocks**. Friday and Sunday are the only days with two technical activities. Saturday has one short Quantum sitting alongside the time-bound Literature paper.

### 11.4 Ordered daily queues

**School Day queue:**

1. School homework and the scheduled subject chapter/class study.
2. The day's assigned technical block, if any (Monday CE-A; Tuesday CE-B; Wednesday Mathematics; Thursday Quantum).
3. German (daily in Standard mode).
4. French only on Tuesday when its trial is active, after German.
5. 15-minute reading.

English Proficiency extras do **not** appear in the School Day queue. School English examination preparation is part of the academic responsibilities in §7.

**Holi Day queue:**

1. The day's fixed paper/text task when applicable (Saturday Literature; Sunday school paper).
2. Technical block(s) in the order shown in §11.3.
3. German.
4. French only on Saturday during the trial, after German.
5. English Proficiency rotation (Holi Days only).
6. 15-minute reading.

A paper has its official duration and is not converted into a technical block. The 15-minute reading habit remains the final daily item unless an actual school/exam constraint makes that impossible; any missed reading is not turned into a catch-up quota.

### 11.5 Attendance changes and re-timing

When attendance flips a day, that day's technical block rotates to the next available Holi Day; no block is dropped, only re-timed. Preserve the identity and output of each displaced block. Do not duplicate it in the grid. Keep the limit of two technical activities on a day. If the next Holi Day is full, move the block to the following available Holi Day, even if that means carrying it into the next calendar week. School homework and exam obligations always take priority over technical rescheduling.

---

<a id="12-evaluation-and-monthly-adaptation"></a>

## 12. Evaluation and Monthly Adaptation

The monthly review sets the following month's capacity mode based on **actual output achieved during the prior month**, not the number of tasks that were intended or placed on a schedule.

Review these areas:

1. **CE progress:** Which independently implemented outputs (Stage 3) were completed? What remains open? Are projects integrating subtracks?
2. **Quantum readiness:** Is the mathematical readiness for the next computational concept present? Are physical topics being introduced only when they help explain the computational or engineering work?
3. **CP:** Are problems being solved and explained independently, without displacing CE?
4. **Mathematics:** Which prerequisite is actually needed next? Avoid studying a course merely because it appears later in a sequence.
5. **School:** Review paper coverage, scores, recurring errors and upcoming school demands. Follow the eight-week paper cycle in §7.1.
6. **Literature:** Check novel chapter progress, text prerequisites, quotation/character notes, paper score and essay-rewrite quality.
7. **Languages:** Review German consistency and the French trial verdict; reduce language extras when they interfere with school or CE.
8. **Capacity mode:** Select Minimum, Standard or Extended based on the actual prior-month results and known upcoming constraints.
9. **Hardware fund:** Review running balance, current prices, stock, milestone readiness and contingency before any order.
10. **Next month's plan:** Adjust active units and outputs without changing the long-term hierarchy.

If a stream produces partial work for several weeks, inspect whether the objective is too large, the prerequisite is missing, or the weekly allocation is unrealistic. Do not automatically respond by adding more hours or more streams.

---

<a id="13-hardware-roadmap--milestone-driven-and-lkr-costed"></a>

## 13. Hardware Roadmap — Milestone-Driven and LKR-Costed

### 13.1 Budget rule and planning assumptions

- Monthly contribution target for the full listed roadmap: **approximately Rs. 3,300/month**.
- The earlier base estimate is **Rs. 35,215–35,995** over twelve months, or approximately **Rs. 2,935–3,000/month before contingency**.
- Add a **10% contingency allowance** for price drift, stock-outs, shipping and small omitted items: approximately **Rs. 3,522–3,600**.
- Estimated total including contingency: approximately **Rs. 38,737–39,595**. This requires about **Rs. 3,228–3,300/month** averaged across twelve months.
- A contribution of **Rs. 2,000/month is insufficient** for the complete listed roadmap. If the user contributes less than about Rs. 3,300/month, postpone or reprioritise lower-priority purchases rather than assuming the full list still fits.
- The monthly contribution is a fund contribution, not a monthly spending cap. A purchase above Rs. 5,000 is allowed only when the accumulated fund covers it and the contingency remains adequate.
- Supplier prices below are planning snapshots from the earlier Sri Lankan supplier check, not guaranteed current offers. Recheck supplier price, stock, shipping and board/toolchain compatibility before buying.

### 13.2 Milestone-based components and running balance

The milestone order is a reference progression, not a promise to buy in a particular calendar month. Buy only when the prerequisite engineering work requires the item. The running-balance column assumes a **Rs. 3,300 contribution every month** and carries the low/high estimated spend range through the fund.

| Planning month | Milestone / unlock | Itemised component estimates (LKR) | Estimated spend | Approx. running balance after contribution and spend |
|---:|---|---|---:|---:|
| 1 | Simulation and C baseline | Software only: Nand2Tetris, GCC/GDB, Qiskit Aer | Rs. 0 | Rs. 3,300 |
| 2 | Starter DC/logic bench, after ALU milestone | DT700 multimeter (~1,270); two MB-102 breadboards (~520); jumper set (~550); resistors/LEDs/switches (~450); regulated breadboard supply and 9V battery/clip (~400); diodes/capacitors (~200) | ~Rs. 3,390 | ~Rs. 3,210 |
| 3 | Discrete transistors and timing | Soldering station/iron estimate (~1,450); solder/perfboard (~450); BC547 ×15 (~225); NE555N ×5 (~150–350); passives/headers (~300) | ~Rs. 2,575–2,775 | ~Rs. 3,735–3,935 |
| 4 | First bare-metal MCU | Raspberry Pi Pico RP2040 (~2,600); small breadboard (~160); pots, display, buzzer and sensors (~550) | ~Rs. 3,310 | ~Rs. 3,725–3,925 |
| 5 | Digital protocol debugging | 24 MHz 8-channel USB logic analyser (~2,790); FT232 USB-TTL adapter (~460) | ~Rs. 3,250 | ~Rs. 3,775–3,975 |
| 6 | ARM Cortex-M and SWD | STM32F103C8T6 Blue Pill (~650); ST-Link V2 Mini (~650–790); logic probe (~540); breadboard/passives (~500) | ~Rs. 2,340–2,480 | ~Rs. 4,595–4,935 |
| 7 | Wireless MCU and analogue ICs | ESP32 Type-C board (~1,350–1,630); LM358/regulators/MOSFETs/passives (~900) | ~Rs. 2,250–2,530 | ~Rs. 5,365–5,985 |
| 8 | FPGA reserve | Consumables/connectors (~500); retain the remainder in the fund | ~Rs. 500 | ~Rs. 8,165–8,785 |
| 9 | Open-source FPGA synthesis | Tang Nano 9K board (~6,750; verify stock and Linux toolchain compatibility) | ~Rs. 6,750 | ~Rs. 4,715–5,335 |
| 10 | Oscilloscope reserve | Consumables/probes/wires (~500); retain remainder in the fund | ~Rs. 500 | ~Rs. 7,515–8,135 |
| 11 | Analogue waveform measurement | DSO138 kit (~7,150) or DSO150 (~7,310) | ~Rs. 7,150–7,310 | ~Rs. 3,505–4,285 |
| 12 | Integrated systems capstone | DC motors, driver, IMU/ultrasonic sensors and chassis parts (~3,200) | ~Rs. 3,200 | ~Rs. 3,605–4,385 |

The ending reserve is intended to cover the 10% contingency. The high-cost scenario leaves very little unused money after that allowance; any shipping/import costs or price increases should trigger a purchase delay or scope reduction rather than an assumption that the budget will stretch automatically.

### 13.3 Measurement corrections

- **RC circuit:** Before an oscilloscope is available, calculate the time constant and use simulation plus discrete multimeter readings at selected points. A digital logic analyser does not capture a continuous analogue RC charging/discharging curve. Use the DSO138/DSO150 after the oscilloscope milestone for a continuous analogue trace.
- **UART/digital signals:** The USB logic analyser is suitable for digital logic levels and timing analysis, subject to its voltage/input specifications.
- **555 timer:** Measure the square wave at the 555 output pin. The timing capacitor node has a separate charging/discharging waveform; use an oscilloscope/analogue input to observe it.

### 13.4 Safety limits

- Use only low-voltage, current-limited DC circuits at or below **12 V DC** for this learning bench. No mains-voltage (230 V AC) builds.
- Check component ratings and supply polarity; do not connect a powered circuit when its wiring or polarity is uncertain.
- Initial physical bench work and all soldering require **adult supervision**. Use an appropriate ventilated, heat-safe work area and keep hot tools away from people and combustible material. Do not work on powered circuits while soldering or changing wiring.
- Stop and ask the supervising adult to inspect any uncertain circuit, damaged cable, overheating component or unexpected behaviour.

---

<a id="14-prerequisite-and-source-map"></a>

## 14. Prerequisite and Source Map

No course begins its normal progression before the prerequisite/readiness conditions below are met. A limited conceptual preview, if explicitly allowed, is not counted as normal course progression and does not waive a formal prerequisite.

### 14.1 Programme prerequisite map

| Course/track | Entry condition used by this programme | Earliest normal start / activation | Notes |
|---|---|---|---|
| Nand2Tetris Part I | Binary arithmetic and basic algebra | Week 1 of the programme | Follow Projects 1–6 in order. |
| Beej's Guide to C | Linux CLI and basic programming familiarity | Week 1 of the programme | Use the v1.1.0 chapter map in §3.2; check the live edition before a later update. |
| Nand2Tetris Part II-inspired C project | Introductory programming sufficient to implement the chosen tool; C used only if the user chooses that implementation language | After basic C foundations, when selected | It is an independent implementation choice, not an official course requirement to master C pointers first. |
| Electronics bench | Nand2Tetris Projects 1–2/ALU milestone and basic low-voltage circuit safety | After ALU tests pass and the physical-work safety requirements are met | Early RC learning uses calculation/simulation/discrete readings; continuous analogue capture waits for a suitable scope. |
| Competitive Programming | C++17 STL and problem-solving baseline | Week 1 | Progress from introductory topics to graphs/DP and selected advanced topics. |
| MIT 18.01SC | School precalculus/trigonometry foundation | Week 1 diagnostic/review | Review only the gaps relevant to later courses. |
| MIT 18.02SC | 18.01 | After 18.01 readiness | Complete missing vector/multivariable calculus units; do not invent an 18.06 prerequisite. |
| MIT 18.06SC | 18.02 is the formal MIT prerequisite | After 18.02 foundation/diagnostic | Some matrix concepts may be previewed earlier for Quantum readiness, but the formal 18.06 entry condition is not rewritten. |
| MIT 18.03SC | **18.01 prerequisite; 18.02 corequisite** | After 18.01; can be studied alongside 18.02 when its vector/matrix arithmetic is ready | No 18.06 Units I–II prerequisite. |
| MIT 18.05 | 18.02 formal prerequisite | When probability is needed for Quantum/QEC | Do not replace with a different prerequisite set. |
| MIT 6.041SC | Check the selected offering's own prerequisites | When selected as the alternative probability route | Not assumed to have identical formal prerequisites to 18.05. |
| MIT 8.01SC | Calculus and introductory mechanics readiness | Before 8.02/8.03 physics progression | Build mechanics concepts needed for later E&M and waves. |
| MIT 8.02 | Current MIT catalogue lists Calculus I and Physics I/8.01 preparation | After 8.01 and the relevant calculus readiness | E&M is upstream preparation for 8.03 and the physical Quantum path. |
| MIT 8.03SC | **18.02 and 8.02 formal prerequisites**; 8.01 familiarity and some 18.06 mathematics are recommended background | After 18.02 and 8.02; use the recommended background to judge readiness | 18.03SC is not a prerequisite for 8.03SC. |
| MIT 8.04 | **8.03 and 18.03 formal prerequisites** | After both 8.03 and 18.03 | 8.02/18.02 are upstream preparation, not additional formal prerequisites in the course-catalog statement. |
| IBM Quantum Learning — Basics of Quantum Information | Complex arithmetic, vectors, 2×2 matrices and inner products readiness check | Foundation phase; does not require completing all of 18.06 Unit I | Use the course's current sequence and documentation. |
| IBM Quantum later modules / QEC | Core quantum information concepts, relevant linear algebra and probability as each topic requires | After the relevant foundation and readiness checks | Do not impose a blanket course-completion gate unsupported by the module. |
| MIT 6.004 Computation Structures | Digital logic and introductory programming familiarity | After Nand2Tetris foundations, if architecture depth is selected | Optional progression destination, not a new required weekly stream. |
| MIT 6.1810 Operating System Engineering | Its current course information lists 6.1910 as prerequisite | Later, after the relevant systems/architecture preparation | Optional advanced destination; not a Month 1 activity. |

### 14.2 Official course-source checks

The following current official descriptions were used to correct the prerequisite statements:

- [MIT 18.02SC syllabus](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/syllabus/): 18.01 is the prerequisite.
- [MIT 18.06SC syllabus](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/syllabus/): MIT lists 18.02 as the formal prerequisite, while noting that calculus is not required to learn linear algebra itself.
- [MIT 18.03SC syllabus](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/syllabus/syllabus/): 18.01 prerequisite; 18.02 corequisite.
- [MIT 8.02 catalogue description](https://catalog.mit.edu/subjects/8/): Physics I and Calculus I preparation.
- [MIT 8.03SC syllabus](https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/pages/syllabus/): formal prerequisites 18.02 and 8.02; 8.01 concepts and some 18.06 mathematics are expected background.
- [MIT 8.04 course catalogue](https://catalog.mit.edu/subjects/8/): formal prerequisites 8.03 and 18.03 (or 18.032).
- [MIT 6.004 Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) and [MIT 6.1810 course site](https://pdos.csail.mit.edu/6.S081/2026/): optional later CE destinations.

**Consistency rule:** Where a course appears in this section and in §§3–5, the prerequisite statement above governs. “Recommended preparation”, “programme readiness check”, and “formal MIT prerequisite/corequisite” must not be used interchangeably.

---

<a id="15-collapse-priority-capacity-modes-and-independent-exploration"></a>

## 15. Collapse Priority, Capacity Modes, and Independent Exploration

### 15.1 Collapse priority

When capacity becomes constrained, reduce in this order:

1. **French:** pause entirely.
2. **English Proficiency extras:** pause syntax/speaking/lexicon extras; keep school English obligations and the 15-minute reading habit.
3. **German:** reduce from daily Standard mode to three sittings/week in Minimum mode.
4. **Quantum:** pause in Minimum mode; resume when capacity and prerequisite readiness return.
5. **Mathematics:** pause the weekly independent course work in Minimum mode; retain only mathematics genuinely needed to understand the current CE task when feasible.
6. **Competitive Programming:** pause in Minimum mode; do not sacrifice CE time to maintain CP.
7. **Computer Engineering:** reduce to two blocks/week in Minimum mode, preserving the last passing test/build and not advancing to a new chip/test until Standard mode resumes.
8. **School obligations, school papers, O/L Literature responsibilities and daily reading:** protected. If an examination week makes the full plan impossible, the extracurricular work is reduced; school preparation is not displaced.

### 15.2 Three capacity modes

**Minimum mode** — genuine reduced-load mode for examination pressure, illness, family constraints, or sustained low capacity:

- **CE:** 2 blocks/week. Both blocks maintain, explain, debug or consolidate the last passing test/build. Do not advance to a new chip or new test objective during Minimum mode.
- **Quantum:** paused.
- **Mathematics:** paused as a separate block. Use only the immediate prerequisite needed to continue understanding the preserved CE work, without opening a new course unit.
- **CP:** paused.
- **Languages:** German 3 sittings/week; French paused; English Proficiency extras paused.
- **Reading:** 15 minutes retained.
- **School:** school obligations and examination preparation retained.
- **Papers:** school and Literature papers follow the real school/exam calendar. Do not add make-up papers to an already overloaded week.

**Standard mode** — default target:

- CE 4 blocks/week.
- CP 1.5 blocks/week (four problems total: two Friday, two Sunday).
- Quantum 1.5 blocks/week (Thursday full block, Saturday short block).
- Mathematics 1 block/week (Wednesday).
- Total: 8 technical blocks/week.
- Full Standard language sequence and the paper/reading commitments in §§7–8.

**Extended mode** — only when Standard mode is being completed sustainably and school obligations remain secure:

- Additional CE project depth or an integrated project.
- Deeper Quantum study after foundations.
- Independent Mathematics.
- Additional reading, talks, lectures, or other intellectual exploration.
- No extra stream is made compulsory merely because Extended mode is available.

### 15.3 Independent intellectual exploration

Reserve **one optional Holi Day slot per month**, preferably the Sunday open slot after the fixed paper and the two named technical sittings when capacity permits. This is a separate, non-technical exploration slot (not the Sunday CP short sitting, not a third technical block, and not part of the eight-block total). It has **no required output** and does not cancel a required CE/CP/Quantum/Mathematics allocation.

Possible uses:

- Independent reading beyond the fixed curriculum.
- Explore an unfamiliar topic of the user's choosing.
- Watch a talk or lecture, or read a paper, followed by an optional written reflection.
- Follow an unexpected connection between mathematics, engineering, physics, literature, language, technology or another field.

The slot may be skipped without penalty. Its purpose is to ensure breadth and curiosity have a real place in the programme rather than being buried under fixed course requirements.

---

Bible corrected. Ready for approval audit. Do not write Month 1 until approved.
