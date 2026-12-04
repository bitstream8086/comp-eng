# Course catalogue

**Public edition.** Derived from the course catalogue approved by the programme owner on 2026-12-04.

**Publication status:** Draft for review — not yet publication-approved. This page is not yet published.

**Canonical document:** [`degree/course-catalogue.md`](https://github.com/bitstream8086/comp-eng/blob/main/degree/course-catalogue.md). The canonical document is authoritative; this edition removes learner-specific operating context and internal cross-references, and generalises or condenses some programme-specific detail. It does not add academic content.

---

**Scope.** The minimum coherent set of named programme courses that covers the approved knowledge architecture and serves the four streams. This is a catalogue, not a set of course specifications or a degree plan.

## 1. Catalogue rules and interpretation

### 1.1 Course identity and levels

All codes use the programme's approved `DOMAIN-LNN` format: the three-letter primary academic domain, one level digit (`1`–`4`), and a two-digit sequence number. These are internal programme codes, not MIT course numbers. A code's prefix identifies the primary academic domain; secondary domains are recorded separately. Course codes are stable identifiers and do not encode semester, calendar year or stream priority.

The level digit follows the approved intellectual-demand definitions: **100 foundation**, **200 core**, **300 intermediate/advanced**, and **400 advanced**. Level is not a calendar year, semester or stage assignment.

### 1.2 Stream affiliation

Each course has exactly one management-stream affiliation: `CE`, `Q`, `CP`, `LANG`, or `foundation`. The affiliation identifies the stream that owns the course's progression and evidence; it does not make the course exclusive to that stream. A shared course may be required by more than one stream. `foundation` is used only for mathematics or physics courses required by both CE and Q. Mathematics and Physics remain academic domains, not additional streams.

CE remains the primary stream. Q remains a supporting specialisation, with its approximate 60/40 hardware/software emphasis maintained as a design target across Q work rather than inferred from course count. CP's C++17 work and competition pathway remain separate from the CE engineering progression. LANG remains one stream; its language components do not become separate queues. Every course entry also records its **Instructional character** and **Delivery format**, using the classifications permitted by curriculum architecture §§4.2–4.3; full course specifications will detail the particular instructional balance.

### 1.3 Requirement classification

`Required` means the course is part of the required programme/stream coverage. `Optional` means it is supplementary and does not satisfy a degree elective requirement. No course is assigned `Elective` status in this catalogue; the Stage 4 elective group is reserved for later degree-plan definition (§6).

### 1.4 Prerequisite notation

Prerequisites, corequisites and recommended preparation below are programme relationships, not external institutional requirements. MTH-202, MTH-301 and PHY-202 are independently designed programme courses; MIT 18.06, 18.03 and 8.04 are comparative references only, not adopted equivalents. No MIT formal prerequisite or corequisite is imported as a programme gate. Prompt 8 checked the specified MIT examples, but this catalogue asserts no MIT course mapping or external formal prerequisite. Where earlier learning has already been acquired, the curriculum architecture's self-study readiness-adaptation route may establish the required knowledge without requiring redundant repetition of a whole course. The final dependency graph and diagnostic evidence are recorded in Prompt 8.

No calendar, semester, week, credit or workload allocation is made here.

### 1.5 Standing constraints

Later course specifications and practical activities must preserve the programme's standing constraints: free resources and FOSS tools only; no paid subscriptions or Windows-only dependencies; safe low-voltage practical work only, with no mains-voltage activities or unsafe home experiments; self-marking by the learner, with no AI grading; and protection of the learner's external obligations. Quantum hardware study is based on documented platforms, safe electronics, simulation and available free access—not claims or requirements to fabricate advanced quantum processors at home. Hardware spending limits and scheduling protections are learner-specific operating constraints and are recorded in the canonical document and the learner's own records, not in this public edition.

## 2. Course catalogue

Courses are grouped by their **primary domain**. Each entry uses the same field names and order. Knowledge-area subtopic identifiers are shown where an area is deliberately split across courses or where a specialisation applies selected parts of an area.

### MTH — Mathematics

#### MTH-101 — Mathematical Foundations: Algebra, Functions and Trigonometry
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** CSC — Computer science.
- **Level:** 100.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01 — Mathematical reasoning.
- **Knowledge areas covered:** MTH-01; MTH-02.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Scope:** Consolidates algebraic manipulation, trigonometric fluency, functions and elementary modelling language for later quantitative work.

#### MTH-102 — Discrete Mathematics and Proof
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** CSC — Computer science; CPE — Computer engineering.
- **Level:** 100.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01, GC-03, GC-04 — Mathematical reasoning; Programming and software construction; Digital systems design.
- **Knowledge areas covered:** MTH-06.
- **Prerequisites:** `MTH-101`.
- **Corequisites:** None.
- **Scope:** Develops logic, sets, relations, proof, counting, graph theory, recurrences and elementary number theory for computing and digital reasoning.

#### MTH-103 — Single-Variable Calculus and Series
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** PHY — Physics; EEE — Electrical and electronic engineering.
- **Level:** 100.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01, GC-02 — Mathematical reasoning; Scientific reasoning.
- **Knowledge areas covered:** MTH-03.
- **Prerequisites:** `MTH-101`.
- **Corequisites:** None.
- **Scope:** Develops limits, differentiation, integration, sequences and series with applications to physical and engineering models.

#### MTH-201 — Multivariable and Vector Calculus
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** PHY — Physics; EEE — Electrical and electronic engineering.
- **Level:** 200.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01, GC-02, GC-09 — Mathematical reasoning; Scientific reasoning; Experimentation and measurement.
- **Knowledge areas covered:** MTH-04.
- **Prerequisites:** `MTH-103`.
- **Corequisites:** None.
- **Scope:** Develops partial differentiation, multiple integration, vector fields and integral theorems for field-based physical and engineering analysis.

#### MTH-202 — Linear Algebra and Complex Methods
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** PHY — Physics; EEE — Electrical and electronic engineering; CSC — Computer science.
- **Level:** 200.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01, GC-05, GC-08 — Mathematical reasoning; Computer architecture; Hardware–software integration.
- **Knowledge areas covered:** MTH-05; MTH-10 (MTH-10.1, MTH-10.5).
- **Prerequisites:** `MTH-103`.
- **Corequisites:** None.
- **Scope:** Develops vector spaces, transformations, eigenstructure, inner products, complex arithmetic and the matrix methods required for signals and quantum information.

#### MTH-203 — Probability and Statistics
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** PHY — Physics; EEE — Electrical and electronic engineering; CSC — Computer science.
- **Level:** 200.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led.
- **Graduate capabilities served:** GC-01, GC-09, GC-12 — Mathematical reasoning; Experimentation and measurement; Independent investigation.
- **Knowledge areas covered:** MTH-07.
- **Prerequisites:** `MTH-102`, `MTH-103`.
- **Corequisites:** None.
- **Scope:** Models uncertainty through probability spaces, distributions, expectation, statistical inference, joint behaviour and stochastic reasoning.

#### MTH-301 — Differential Equations and Dynamical Systems
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** EEE — Electrical and electronic engineering; CPE — Computer engineering.
- **Level:** 300.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-01, GC-02, GC-08 — Mathematical reasoning; Scientific reasoning; Hardware–software integration.
- **Knowledge areas covered:** MTH-08; MTH-10 (MTH-10.4).
- **Prerequisites:** `MTH-103`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-202` — useful for broader linear-algebra and complex-method fluency, but the course teaches the narrower matrix, eigenvalue and complex techniques required for its own state-space and Laplace-transform outcomes before assessing their use.
- **Scope:** Models continuous dynamic behaviour using ordinary differential equations, stability, state-space methods and Laplace-transform techniques. It develops the specific matrix, eigenvalue and complex-number methods needed for these applications within the course; completion of the full linear-algebra course is not assumed.

#### MTH-302 — Numerical Methods and Scientific Computing
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** CSC — Computer science; EEE — Electrical and electronic engineering.
- **Level:** 300.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-01, GC-03, GC-09 — Mathematical reasoning; Programming and software construction; Experimentation and measurement.
- **Knowledge areas covered:** MTH-09.
- **Prerequisites:** `MTH-202`, `CSC-101`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-301` — useful where the course includes numerical treatment of differential equations, but not a concurrent-entry requirement under the current catalogue scope.
- **Scope:** Develops numerical accuracy, conditioning, root finding, numerical linear algebra, approximation, integration and reproducible scientific computation.

#### MTH-303 — Mathematical Modelling and Optimisation
- **Primary domain:** MTH — Mathematics.
- **Secondary domains:** DES — Engineering design; SYS — Systems.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Computational; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Project-based.
- **Graduate capabilities served:** GC-01, GC-10, GC-12 — Mathematical reasoning; Engineering design; Independent investigation.
- **Knowledge areas covered:** MTH-11.
- **Prerequisites:** `MTH-201`, `MTH-203`, `MTH-302`.
- **Corequisites:** None.
- **Scope:** Formulates, optimises and validates quantitative models under constraints, uncertainty, sensitivity and engineering trade-offs.

### PHY — Physics

#### PHY-101 — Mechanics and Thermal Physics
- **Primary domain:** PHY — Physics.
- **Secondary domains:** MTH — Mathematics.
- **Level:** 100.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Laboratory/experimental.
- **Delivery format:** Scholar self-study; Text-led; Physical laboratory.
- **Graduate capabilities served:** GC-02, GC-09 — Scientific reasoning; Experimentation and measurement.
- **Knowledge areas covered:** PHY-01; PHY-04.
- **Prerequisites:** `MTH-101`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-103` — useful for calculus-based extensions to mechanics and thermal modelling, but the required entry knowledge is algebra, functions and trigonometry; any calculus method needed for a required outcome must be taught within this course before its assessed use.
- **Scope:** Explains motion, forces, energy, momentum, rotation, oscillations, heat transfer and thermodynamic behaviour using quantitative models. Required baseline outcomes are achievable from algebraic and trigonometric foundations; calculus-based methods may enrich the treatment but are not assumed at entry.

#### PHY-201 — Electricity, Magnetism, Waves and Optics
- **Primary domain:** PHY — Physics.
- **Secondary domains:** MTH — Mathematics; EEE — Electrical and electronic engineering.
- **Level:** 200.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Laboratory/experimental.
- **Delivery format:** Scholar self-study; Text-led; Physical laboratory.
- **Graduate capabilities served:** GC-02, GC-09 — Scientific reasoning; Experimentation and measurement.
- **Knowledge areas covered:** PHY-02; PHY-03.
- **Prerequisites:** `PHY-101`, `MTH-201`.
- **Corequisites:** None.
- **Scope:** Explains electric and magnetic fields, induction, electromagnetic waves, superposition, interference and optical behaviour at engineering depth.

#### PHY-202 — Modern Physics and Quantum Foundations
- **Primary domain:** PHY — Physics.
- **Secondary domains:** MTH — Mathematics.
- **Level:** 200.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Research/investigation.
- **Graduate capabilities served:** GC-02, GC-09, GC-12 — Scientific reasoning; Experimentation and measurement; Independent investigation.
- **Knowledge areas covered:** PHY-05 (PHY-05.1, PHY-05.2, PHY-05.3, PHY-05.4, PHY-05.5).
- **Prerequisites:** `PHY-201`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-202` and `MTH-203` — useful for broader linear-algebra, complex-method and probability fluency, but neither full course is a progression gate; PHY-202 teaches the narrower quantum-specific mathematical tools it needs before assessing their application.
- **Scope:** Develops modern physical models from quantisation and atomic structure to wave-particle duality, qubits, measurement, decoherence and noise. Before assessing quantum-state and measurement work, the course introduces the focused complex-vector and matrix formalism needed for qubit states and operators, including inner products and the required basic matrix operations, together with elementary event and conditional probability for measurement outcomes and introductory noise analysis. This is a focused application-level bridge, not a substitute for the broader MTH-202 or MTH-203 courses.

#### PHY-301 — Solid-State and Semiconductor Physics
- **Primary domain:** PHY — Physics.
- **Secondary domains:** EEE — Electrical and electronic engineering; CPE — Computer engineering.
- **Level:** 300.
- **Stream affiliation:** `foundation`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Laboratory/experimental.
- **Delivery format:** Scholar self-study; Text-led; Physical laboratory.
- **Graduate capabilities served:** GC-02, GC-04, GC-06 — Scientific reasoning; Digital systems design; Embedded and real-time systems.
- **Knowledge areas covered:** PHY-06.
- **Prerequisites:** `PHY-202`.
- **Corequisites:** None.
- **Scope:** Explains crystal and band structures, charge carriers, doping, junctions, transistor physics and semiconductor memory and device limits.

#### PHY-401 — Quantum Device Platforms and Hardware Engineering
- **Primary domain:** PHY — Physics.
- **Secondary domains:** EEE — Electrical and electronic engineering; CPE — Computer engineering; MTH — Mathematics.
- **Level:** 400.
- **Stream affiliation:** `Q`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Research/investigation.
- **Graduate capabilities served:** GC-02, GC-08, GC-09, GC-12 — Scientific reasoning; Hardware–software integration; Experimentation and measurement; Independent investigation.
- **Knowledge areas covered:** PHY-05 (PHY-05.6); EEE-02 (EEE-02.4); EEE-03 (EEE-03.4, EEE-03.5, EEE-03.6); EEE-04 (EEE-04.3, EEE-04.4, EEE-04.5, EEE-04.6); EEE-05 (EEE-05.5).
- **Prerequisites:** `EEE-302`, `EEE-401`, `CPE-302`.
- **Corequisites:** None.
- **Scope:** Compares real quantum-device platforms and analyses their control, readout, calibration, benchmarking and hardware/software constraints from documented evidence.

### CSC — Computer science

#### CSC-101 — Programming and Computational Thinking (C++17)
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** MTH — Mathematics.
- **Level:** 100.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-03 — Programming and software construction.
- **Knowledge areas covered:** CSC-01; CSC-06 (CSC-06.1, CSC-06.2).
- **Prerequisites:** `MTH-101`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-102` — useful for logic, sets and discrete reasoning, but not assumed for introductory C++ programming; this course teaches the programming logic required by its own outcomes.
- **Scope:** Develops computational thinking and C++17 program construction alongside binary, numeric and text representation, tracing and basic correctness.

#### CSC-201 — Data Structures and Algorithmic Foundations
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** MTH — Mathematics.
- **Level:** 200.
- **Stream affiliation:** `CP`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-01, GC-03 — Mathematical reasoning; Programming and software construction.
- **Knowledge areas covered:** CSC-02; CSC-03 (CSC-03.1, CSC-03.2, CSC-03.3, CSC-03.4, CSC-03.5).
- **Prerequisites:** `CSC-101`, `MTH-102`.
- **Corequisites:** None.
- **Scope:** Develops abstract data types, core data structures, algorithm design, complexity and standard correctness methods for engineering software and contest problems.

#### CSC-202 — Software Construction, Testing and Maintenance
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** SYS — Systems; CPE — Computer engineering.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Computational; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Project-based.
- **Graduate capabilities served:** GC-03, GC-07, GC-08 — Programming and software construction; Systems software and networks; Hardware–software integration.
- **Knowledge areas covered:** CSC-05.
- **Prerequisites:** `CSC-101`.
- **Corequisites:** None.
- **Scope:** Develops modular software construction, build and version-control practice, testing, debugging, documentation and maintenance.

#### CSC-301 — Advanced Algorithms and Competitive Problem Solving
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** MTH — Mathematics.
- **Level:** 300.
- **Stream affiliation:** `CP`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-01, GC-03 — Mathematical reasoning; Programming and software construction.
- **Knowledge areas covered:** CSC-03 (CSC-03.3, CSC-03.4, CSC-03.5, CSC-03.6, CSC-03.7).
- **Prerequisites:** `CSC-201`.
- **Corequisites:** None.
- **Scope:** Extends algorithmic methods to advanced contest problems through dynamic programming, graph and tree techniques, advanced structures, correctness arguments and stress testing.

#### CSC-302 — Formal Languages, Computability and Compiler Translation
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** CPE — Computer engineering.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-03, GC-12 — Programming and software construction; Independent investigation.
- **Knowledge areas covered:** CSC-04; CSC-06 (CSC-06.3, CSC-06.4).
- **Prerequisites:** `CSC-101`, `MTH-102`.
- **Corequisites:** None.
- **Recommended preparation:** `CPE-201` — useful architectural context for machine-code translation, but its specific instruction set and ABI are not assumed.
- **Scope:** Develops automata, grammars, computability limits, compiler stages and source-to-machine translation including assembly, object code and linking. The course introduces a minimal abstract target machine, including registers, addressing modes, instruction formats/encoding and assembly syntax, before the assessed compiler translation work. Its target is not the specific ISA taught in CPE-201, and prior CPE-201 completion is not assumed.

#### CSC-303 — Quantum Information, Algorithms and Simulation
- **Primary domain:** CSC — Computer science.
- **Secondary domains:** MTH — Mathematics; PHY — Physics; EEE — Electrical and electronic engineering.
- **Level:** 300.
- **Stream affiliation:** `Q`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Research/investigation.
- **Graduate capabilities served:** GC-01, GC-03, GC-09, GC-12 — Mathematical reasoning; Programming and software construction; Experimentation and measurement; Independent investigation.
- **Knowledge areas covered:** CSC-03 (CSC-03.1, CSC-03.7 applied to quantum algorithms); MTH-05 (MTH-05.7); MTH-07 (MTH-07.1, MTH-07.3, MTH-07.4, MTH-07.7 applied to measurement and sampling); MTH-10 (MTH-10.5); PHY-05 (PHY-05.4, PHY-05.5).
- **Prerequisites:** `CSC-201`, `PHY-202`.
- **Corequisites:** None.
- **Scope:** Applies quantum-state mathematics to circuits, algorithms, simulator and cloud execution, sampling and noise analysis, and introductory error-correction concepts.

### EEE — Electrical and electronic engineering

#### EEE-201 — Circuit Theory and Analysis
- **Primary domain:** EEE — Electrical and electronic engineering.
- **Secondary domains:** PHY — Physics; MTH — Mathematics.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-02, GC-04, GC-09 — Scientific reasoning; Digital systems design; Experimentation and measurement.
- **Knowledge areas covered:** EEE-01; MTH-10 (MTH-10.2).
- **Prerequisites:** `PHY-201`, `MTH-202`.
- **Corequisites:** None.
- **Recommended preparation:** `MTH-301` — useful for deeper differential-equation treatment of circuit dynamics, but not required for entry or for the baseline transient outcomes in this course.
- **Scope:** Develops quantitative analysis of low-voltage networks, circuit laws, network theorems, first-order transients, phasors, loading and circuit models. The course specification must teach the methods required for its assessed first-order transient work; higher-order differential-equation, Laplace-transform and state-space analysis belongs in later courses whose prerequisites include `MTH-301`.

#### EEE-202 — Electronic Devices and Circuits
- **Primary domain:** EEE — Electrical and electronic engineering.
- **Secondary domains:** PHY — Physics; CPE — Computer engineering.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Laboratory/experimental.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-04, GC-06, GC-08 — Digital systems design; Embedded and real-time systems; Hardware–software integration.
- **Knowledge areas covered:** EEE-02.
- **Prerequisites:** `EEE-201`, `PHY-301`.
- **Corequisites:** None.
- **Recommended preparation:** `CPE-101` — useful context for digital signal conventions, but prior digital-logic design is not required; EEE-202 teaches the electrical logic-interface concepts it assesses.
- **Scope:** Explains and applies diodes, BJTs, MOSFETs, amplifiers and transistor-level logic interfaces in safe low-voltage circuits with device and thermal constraints. The course introduces the digital-signal and basic gate-level context required for electrical interfacing, then teaches voltage levels, switching, pull-ups/pull-downs, compatibility and protection. It does not assume prior CPE-101 completion or require learners to derive or implement Boolean, combinational or sequential logic designs as an assessed task.

#### EEE-301 — Signals and Systems
- **Primary domain:** EEE — Electrical and electronic engineering.
- **Secondary domains:** MTH — Mathematics; PHY — Physics.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-02, GC-07, GC-09 — Scientific reasoning; Systems software and networks; Experimentation and measurement.
- **Knowledge areas covered:** EEE-03; MTH-10 (MTH-10.3).
- **Prerequisites:** `EEE-201`, `MTH-203`, `MTH-301`.
- **Corequisites:** None.
- **Scope:** Analyses continuous and discrete signals, linear systems, convolution, Fourier spectra, sampling, filtering and stochastic noise.

#### EEE-302 — Instrumentation, Measurement and Experimental Analysis
- **Primary domain:** EEE — Electrical and electronic engineering.
- **Secondary domains:** MTH — Mathematics; DES — Engineering design.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Laboratory/experimental.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-09, GC-10 — Experimentation and measurement; Engineering design.
- **Knowledge areas covered:** EEE-04.
- **Prerequisites:** `EEE-301`.
- **Corequisites:** None.
- **Scope:** Develops safe measurement practice using instruments, sensors, data acquisition, calibration, uncertainty and comparison with theoretical predictions.

#### EEE-401 — Control Systems
- **Primary domain:** EEE — Electrical and electronic engineering.
- **Secondary domains:** MTH — Mathematics; CPE — Computer engineering.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-06, GC-08, GC-10 — Embedded and real-time systems; Hardware–software integration; Engineering design.
- **Knowledge areas covered:** EEE-05.
- **Prerequisites:** `EEE-301`.
- **Corequisites:** None.
- **Scope:** Develops dynamic system models, feedback, transfer functions, stability analysis, controller design and digital control-loop limitations.

### CPE — Computer engineering

#### CPE-101 — Digital Logic and Digital Systems
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** CSC — Computer science; MTH — Mathematics.
- **Level:** 100.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-04 — Digital systems design.
- **Knowledge areas covered:** CPE-01.
- **Prerequisites:** `CSC-101`, `MTH-102`.
- **Corequisites:** None.
- **Scope:** Designs combinational and sequential logic from Boolean models through arithmetic circuits, registers, state machines and timing-aware synchronous systems.

#### CPE-201 — Computer Organisation and Architecture
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** CSC — Computer science.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-05, GC-08 — Computer architecture; Hardware–software integration.
- **Knowledge areas covered:** CPE-02.
- **Prerequisites:** `CPE-101`.
- **Corequisites:** None.
- **Scope:** Explains stored-program computers and processor execution through instruction sets, datapaths, control, memory hierarchy, buses and input/output.

#### CPE-301 — Hardware Description, Verification and FPGA Design
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** CSC — Computer science; DES — Engineering design.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Computational; Laboratory/experimental; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-04, GC-08 — Digital systems design; Hardware–software integration.
- **Knowledge areas covered:** CPE-03.
- **Prerequisites:** `CPE-101`, `CSC-202`.
- **Corequisites:** None.
- **Recommended preparation:** `CPE-201` — useful context for architecture-focused examples, but no CPE-201 ISA or processor-component knowledge is required for entry or assessment.
- **Scope:** Uses synthesizable Verilog, testbenches, waveform analysis, synthesis and FPGA implementation to verify digital designs against specifications. Required projects implement general combinational or sequential digital designs; they do not require a processor datapath, control unit or instruction-decode stage.

#### CPE-302 — Embedded Systems
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** EEE — Electrical and electronic engineering; SYS — Systems.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Computational; Laboratory/experimental; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-06, GC-08 — Embedded and real-time systems; Hardware–software integration.
- **Knowledge areas covered:** CPE-04.
- **Prerequisites:** `SYS-201`, `EEE-202`.
- **Corequisites:** None.
- **Scope:** Builds reproducible firmware using microcontroller peripherals, interrupts, timing, communication interfaces and hardware debugging.

#### CPE-401 — Hardware/Software Co-Design and Integration
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** SYS — Systems; EEE — Electrical and electronic engineering; DES — Engineering design.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Computational; Laboratory/experimental; Design/project.
- **Delivery format:** Scholar self-study; Project-based; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-04, GC-05, GC-06, GC-08, GC-10, GC-11, GC-12 — Digital systems design; Computer architecture; Embedded and real-time systems; Hardware–software integration; Engineering design; Technical communication; Independent investigation.
- **Knowledge areas covered:** CPE-05.
- **Prerequisites:** `CPE-301`, `CPE-302`, `SYS-301`, `DES-302`.
- **Corequisites:** None.
- **Scope:** Integrates hardware and software into an evaluated system with documented interfaces, verification evidence, design trade-offs, faults and limitations.

#### CPE-402 — Advanced Computer Architecture
- **Primary domain:** CPE — Computer engineering.
- **Secondary domains:** SYS — Systems; EEE — Electrical and electronic engineering; MTH — Mathematics.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-04, GC-05, GC-08, GC-09, GC-10 — Digital systems design; Computer architecture; Hardware–software integration; Experimentation and measurement; Engineering design.
- **Knowledge areas covered:** CPE-02 (CPE-02.3 through CPE-02.7); CPE-05 (CPE-05.2); SYS-03 (SYS-03.4, SYS-03.5); SYS-05 (SYS-05.1, SYS-05.2, SYS-05.3).
- **Prerequisites:** `CPE-201`.
- **Corequisites:** None.
- **Scope:** Analyses advanced processor microarchitecture, memory hierarchy, parallel execution and architecture-level performance trade-offs using quantitative models and reproducible evaluation. Required practical work is computational/virtual-laboratory modelling, simulation and quantitative performance evaluation. A synthesizable-Verilog submission or FPGA-target demonstration is not currently a required assessment component.


### SYS — Systems

#### SYS-201 — Systems Programming and the Machine Interface
- **Primary domain:** SYS — Systems.
- **Secondary domains:** CSC — Computer science; CPE — Computer engineering.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-03, GC-05, GC-07, GC-08 — Programming and software construction; Computer architecture; Systems software and networks; Hardware–software integration.
- **Knowledge areas covered:** SYS-01.
- **Prerequisites:** `CPE-201`.
- **Corequisites:** None.
- **Recommended preparation:** `CSC-202` — useful for modular software construction, version control, build workflows, testing and maintenance, but not required for entry; this course must teach or specify the minimum development practices needed for its own exercises.
- **Scope:** Uses systems C and low-level interfaces to explain memory, machine representation, compilation, linking and hardware-facing software behaviour. The course specification must provide the minimum build, debugging and verification practices needed for its own assessed work rather than assume prior completion of `CSC-202`.

#### SYS-301 — Operating Systems and Concurrency
- **Primary domain:** SYS — Systems.
- **Secondary domains:** CSC — Computer science; CPE — Computer engineering.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-07, GC-08 — Systems software and networks; Hardware–software integration.
- **Knowledge areas covered:** SYS-02; SYS-03.
- **Prerequisites:** `SYS-201`, `CSC-202`.
- **Corequisites:** None.
- **Scope:** Explains and implements operating-system mechanisms, processes, threads, scheduling, memory, synchronisation and concurrency control.

#### SYS-302 — Computer Networks and Protocols
- **Primary domain:** SYS — Systems.
- **Secondary domains:** CSC — Computer science.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory.
- **Graduate capabilities served:** GC-07, GC-08 — Systems software and networks; Hardware–software integration.
- **Knowledge areas covered:** SYS-04.
- **Prerequisites:** `SYS-201`.
- **Corequisites:** None.
- **Scope:** Explains and implements network-stack layers and protocols through addressing, routing, transport, application behaviour and evidence-based fault diagnosis.

#### SYS-401 — Performance, Reliability and Secure Systems
- **Primary domain:** SYS — Systems.
- **Secondary domains:** CSC — Computer science; EEE — Electrical and electronic engineering; MTH — Mathematics.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Research/investigation.
- **Graduate capabilities served:** GC-07, GC-08, GC-09, GC-12 — Systems software and networks; Hardware–software integration; Experimentation and measurement; Independent investigation.
- **Knowledge areas covered:** SYS-05; SYS-06.
- **Prerequisites:** `SYS-301`, `SYS-302`, `EEE-302`.
- **Corequisites:** None.
- **Scope:** Analyses system performance, resource behaviour, reliability, security and dependability through profiling, measurement, threat and failure analysis.

#### SYS-402 — Distributed Systems and Cloud Architecture
- **Primary domain:** SYS — Systems.
- **Secondary domains:** CSC — Computer science; CPE — Computer engineering; DES — Engineering design.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Computational; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Project-based.
- **Graduate capabilities served:** GC-03, GC-07, GC-08, GC-09, GC-10, GC-12 — Programming and software construction; Systems software and networks; Hardware–software integration; Experimentation and measurement; Engineering design; Independent investigation.
- **Knowledge areas covered:** SYS-02 (SYS-02.6); SYS-03 (SYS-03.1 through SYS-03.5); SYS-04 (SYS-04.2 through SYS-04.6); SYS-05 (SYS-05.1, SYS-05.3, SYS-05.4); SYS-06 (SYS-06.1, SYS-06.2, SYS-06.6).
- **Prerequisites:** `SYS-401`.
- **Corequisites:** None.
- **Scope:** Designs and evaluates distributed services using concurrency, network protocols, coordination, consistency, fault tolerance, security and measurable performance, with reproducible local or free-software environments.


### DES — Engineering design

#### DES-101 — Requirements, Specification and Engineering Design
- **Primary domain:** DES — Engineering design.
- **Secondary domains:** HUM — Humanities and communication.
- **Level:** 100.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Project-based.
- **Graduate capabilities served:** GC-10, GC-11 — Engineering design; Technical communication.
- **Knowledge areas covered:** DES-01; DES-02.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Recommended preparation:** `HUM-101` — useful for technical explanation, evidence-based argument and clear documentation, but not required for entry; this course teaches the requirements-writing and specification conventions needed for its own outcomes.
- **Scope:** Converts a need into a bounded problem, verifiable requirements, system architecture and justified design representations. The course specification must teach and assess its own requirements-writing conventions rather than assume prior completion of `HUM-101`.

#### DES-301 — Build, Test, Verification and Validation
- **Primary domain:** DES — Engineering design.
- **Secondary domains:** EEE — Electrical and electronic engineering; CSC — Computer science; HUM — Humanities and communication.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Laboratory/experimental; Computational; Design/project.
- **Delivery format:** Scholar self-study; Text-led; Computational/virtual laboratory; Physical laboratory; Project-based.
- **Graduate capabilities served:** GC-09, GC-10, GC-12 — Experimentation and measurement; Engineering design; Independent investigation.
- **Knowledge areas covered:** DES-03.
- **Prerequisites:** `DES-101`, `CSC-202`, `EEE-302`.
- **Corequisites:** None.
- **Scope:** Plans and evaluates implementation, tests, verification and validation using reproducible evidence, safe experiments, uncertainty and acceptance criteria.

#### DES-302 — Engineering Trade-offs, Risk, Project Execution and Documentation
- **Primary domain:** DES — Engineering design.
- **Secondary domains:** MTH — Mathematics; HUM — Humanities and communication.
- **Level:** 300.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Design/project; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Project-based; Research/investigation.
- **Graduate capabilities served:** GC-10, GC-11, GC-12 — Engineering design; Technical communication; Independent investigation.
- **Knowledge areas covered:** DES-04; DES-05.
- **Prerequisites:** `DES-301`.
- **Corequisites:** None.
- **Scope:** Evaluates design trade-offs, risk and constraints while planning project execution and producing complete engineering documentation.

#### DES-401 — Engineering Capstone: Integrated Design and Investigation
- **Primary domain:** DES — Engineering design.
- **Secondary domains:** CPE — Computer engineering; SYS — Systems; EEE — Electrical and electronic engineering; CSC — Computer science; MTH — Mathematics; PHY — Physics; HUM — Humanities and communication.
- **Level:** 400.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Analytical/problem-solving; Computational; Laboratory/experimental; Design/project; Research/seminar.
- **Delivery format:** Scholar self-study; Project-based; Research/investigation; Computational/virtual laboratory; Physical laboratory.
- **Graduate capabilities served:** GC-01, GC-02, GC-03, GC-04, GC-05, GC-06, GC-07, GC-08, GC-09, GC-10, GC-11, GC-12 — all technical, scientific, computing, integration, design, communication and investigation capabilities.
- **Knowledge areas covered:** DES-01; DES-02; DES-03; DES-04; DES-05; CPE-05; SYS-05; HUM-01; HUM-03.
- **Prerequisites:** `CPE-401`, `HUM-201`, `SYS-401`.
- **Corequisites:** None.
- **Scope:** Plans, executes and defends a substantial integrated hardware/software project and a distinct independent investigation, using the project artefact and a separate written research account to re-evidence the programme's core technical capabilities.


### HUM — Humanities and communication

#### HUM-101 — Technical Communication, Critical Reasoning and Research
- **Primary domain:** HUM — Humanities and communication.
- **Secondary domains:** DES — Engineering design.
- **Level:** 100.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Research/investigation.
- **Graduate capabilities served:** GC-11, GC-12 — Technical communication; Independent investigation.
- **Knowledge areas covered:** HUM-01; HUM-02; HUM-03.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Scope:** Develops precise technical explanation, evidence-based argument, critical reasoning, research questions and source evaluation for independent engineering work.

#### HUM-102 — English Proficiency and Sustained Reading
- **Primary domain:** HUM — Humanities and communication.
- **Secondary domains:** None.
- **Level:** 100.
- **Stream affiliation:** `LANG`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led; Video-led.
- **Graduate capabilities served:** GC-11, GC-13 — Technical communication; Multilingual and sustained reading.
- **Knowledge areas covered:** HUM-05; HUM-08.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Scope:** Develops English grammar and precision, writing craft, unscripted speaking, contextual vocabulary and sustained reading comprehension.

#### HUM-103 — German Language Development: Early A1 to A2
- **Primary domain:** HUM — Humanities and communication.
- **Secondary domains:** None.
- **Level:** 100.
- **Stream affiliation:** `LANG`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led; Video-led.
- **Graduate capabilities served:** GC-13 — Multilingual and sustained reading.
- **Knowledge areas covered:** HUM-06.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Scope:** Develops German from the recorded early-A1 baseline through complete A1 to practical A2 listening, speaking, reading and writing.

#### HUM-104 — French Beginner Trial
- **Primary domain:** HUM — Humanities and communication.
- **Secondary domains:** None.
- **Level:** 100.
- **Stream affiliation:** `LANG`.
- **Requirement classification:** Optional.
- **Instructional character:** Theory; Analytical/problem-solving.
- **Delivery format:** Scholar self-study; Text-led; Video-led.
- **Graduate capabilities served:** GC-13 — Multilingual and sustained reading.
- **Knowledge areas covered:** HUM-07.
- **Prerequisites:** None.
- **Corequisites:** None.
- **Scope:** Provides a conditional beginner trial and a continuation decision based on retention, willingness and no displacement of German or English priorities.

#### HUM-201 — Engineering Ethics and Professional Responsibility
- **Primary domain:** HUM — Humanities and communication.
- **Secondary domains:** DES — Engineering design.
- **Level:** 200.
- **Stream affiliation:** `CE`.
- **Requirement classification:** Required.
- **Instructional character:** Theory; Analytical/problem-solving; Research/seminar.
- **Delivery format:** Scholar self-study; Text-led; Research/investigation.
- **Graduate capabilities served:** GC-11, GC-12 — Technical communication; Independent investigation.
- **Knowledge areas covered:** HUM-04.
- **Prerequisites:** `HUM-101`.
- **Corequisites:** None.
- **Scope:** Analyses ethical and professional responsibilities in engineering decisions, technology use, evidence, risk and societal impact.

## 3. Courses required by stream

A course listed more than once is one shared course, not duplicate delivery. The stream-affiliation field above identifies its management owner. The common programme core applies to all four streams.

### 3.1 Common programme core — all streams

- `HUM-101` — Technical Communication, Critical Reasoning and Research.
- `HUM-201` — Engineering Ethics and Professional Responsibility.

### 3.2 Computer Engineering (CE) — primary stream

**Shared foundation:** `MTH-101`, `MTH-102`, `MTH-103`, `MTH-201`, `MTH-202`, `MTH-203`, `MTH-301`, `MTH-302`, `PHY-101`, `PHY-201`, `PHY-202`, `PHY-301`.

**CE-owned or shared engineering progression:** `MTH-303`; `CSC-101`, `CSC-201`, `CSC-202`, `CSC-302`; `EEE-201`, `EEE-202`, `EEE-301`, `EEE-302`, `EEE-401`; `CPE-101`, `CPE-201`, `CPE-301`, `CPE-302`, `CPE-401`, `CPE-402`; `SYS-201`, `SYS-301`, `SYS-302`, `SYS-401`, `SYS-402`; `DES-101`, `DES-301`, `DES-302`, `DES-401`.

`CSC-201` is owned by CP but is a shared required foundation for CE. The common programme core in §3.1 also applies.

### 3.3 Quantum (Q) — supporting specialisation

**Shared mathematics and physics foundation:** `MTH-101`, `MTH-102`, `MTH-103`, `MTH-201`, `MTH-202`, `MTH-203`, `MTH-301`, `MTH-302`, `PHY-101`, `PHY-201`, `PHY-202`, `PHY-301`.

**Shared engineering/computing preparation:** `CSC-101`, `CSC-201`, `CSC-202`; `EEE-201`, `EEE-202`, `EEE-301`, `EEE-302`, `EEE-401`; `CPE-101`, `CPE-201`, `CPE-301`, `CPE-302`, `CPE-401`; `SYS-201`, `SYS-301`; `DES-101`, `DES-301`, `DES-302`.

**Q-owned specialisation courses:** `CSC-303` — quantum information, algorithms and simulation; `PHY-401` — quantum device platforms and hardware engineering. The Q course set must preserve the approved supporting status and approximate hardware/software emphasis; it must not displace CE's priority.

### 3.4 Competitive Programming (CP)

Required: `MTH-101`, `MTH-102`, `CSC-101`, `CSC-201`, `CSC-301`. `CSC-101` is CE-owned and `CSC-201` is CP-owned; both are shared programme courses. CP has two CP-owned catalogue courses, with its foundations shared across streams. `CSC-301` carries continuing CP development through Stages 2–4: advanced problem-solving, recurring independent practice, contest simulations, post-contest analysis and readiness review; these are continuing activities within the CP stream, not an additional course or a fixed daily problem quota. NOI attempts remain subject to current official eligibility and readiness; IOI remains an aspiration, not a guaranteed outcome.

### 3.5 Languages (LANG)

Required: `HUM-102` — English proficiency and sustained reading; `HUM-103` — German development from early A1 to A2. The common programme core in §3.1 supplies shared technical communication, research and professional-responsibility coverage.

`HUM-104` is Optional, not a required LANG course or a degree elective. Its use is conditional under §6.

## 4. Shared foundation courses — Mathematics and Physics

The courses below have the affiliation `foundation` because they are required by both CE and Q. They are taught and assessed within the relevant stream work, not as independent MTH or PHY weekly queues. CP also uses `MTH-101` and `MTH-102`; this does not change their CE/Q foundation affiliation.

| Course code | Course title | Primary domain | Shared requirement |
|---|---|---|---|
| `MTH-101` | Mathematical Foundations: Algebra, Functions and Trigonometry | MTH | CE and Q |
| `MTH-102` | Discrete Mathematics and Proof | MTH | CE and Q |
| `MTH-103` | Single-Variable Calculus and Series | MTH | CE and Q |
| `MTH-201` | Multivariable and Vector Calculus | MTH | CE and Q |
| `MTH-202` | Linear Algebra and Complex Methods | MTH | CE and Q |
| `MTH-203` | Probability and Statistics | MTH | CE and Q |
| `MTH-301` | Differential Equations and Dynamical Systems | MTH | CE and Q |
| `MTH-302` | Numerical Methods and Scientific Computing | MTH | CE and Q |
| `PHY-101` | Mechanics and Thermal Physics | PHY | CE and Q |
| `PHY-201` | Electricity, Magnetism, Waves and Optics | PHY | CE and Q |
| `PHY-202` | Modern Physics and Quantum Foundations | PHY | CE and Q |
| `PHY-301` | Solid-State and Semiconductor Physics | PHY | CE and Q |

`MTH-303` is not part of the shared foundation set: it is assigned to CE because the modelling/optimisation scope is required for engineering design but is not a prerequisite of Q's defined core outcomes.

## 5. Electives and optional courses

### 5.1 Elective courses

No individual course is classified as `Elective` or activated as a degree elective in this catalogue. The Academic Framework reserves advanced elective study within domains for Stage 4, but the actual elective set and the number of choices/credits must be defined in the degree plan after the Prompt 8 prerequisite graph and required-course coverage are validated. An elective may activate only when required domain and graduate-capability coverage is secured, its prerequisites are feasible, and its resources and workload can be supported. No elective is invented merely to increase the course count.

### 5.2 Optional course

- **`HUM-104` — French Beginner Trial (`Optional`, LANG):** may activate only after the existing four-week beginner trial is explicitly reviewed and the programme owner decides to continue; the decision must consider retention, willingness and any effect on higher-priority German and English work. French must not displace German, English or CE. It does not satisfy a required or elective course obligation.

## 6. Coverage and consistency audit

### 6.1 Knowledge-area coverage

Every knowledge area in the approved Prompt 6 graph appears in at least one catalogue course. Where an area is divided among courses, the relevant Prompt 6 subtopic identifiers are named in the course entry above.

| Domain | Knowledge areas | Assigned course coverage |
|---|---:|---|
| MTH | 11 | MTH-01 → `MTH-101`; MTH-02 → `MTH-101`; MTH-03 → `MTH-103`; MTH-04 → `MTH-201`; MTH-05 → `MTH-202`, `CSC-303`; MTH-06 → `MTH-102`; MTH-07 → `MTH-203`, `CSC-303`; MTH-08 → `MTH-301`; MTH-09 → `MTH-302`; MTH-10 → `MTH-202`, `MTH-301`, `CSC-303`, `EEE-201`, `EEE-301`; MTH-11 → `MTH-303` |
| PHY | 6 | PHY-01 → `PHY-101`; PHY-02 → `PHY-201`; PHY-03 → `PHY-201`; PHY-04 → `PHY-101`; PHY-05 → `PHY-202`, `PHY-401`, `CSC-303`; PHY-06 → `PHY-301`, `PHY-401` |
| CSC | 6 | CSC-01 → `CSC-101`; CSC-02 → `CSC-201`; CSC-03 → `CSC-201`, `CSC-301`, `CSC-303`; CSC-04 → `CSC-302`; CSC-05 → `CSC-202`; CSC-06 → `CSC-101`, `CSC-302` |
| EEE | 5 | EEE-01 → `EEE-201`; EEE-02 → `PHY-401`, `EEE-202`; EEE-03 → `PHY-401`, `EEE-301`; EEE-04 → `PHY-401`, `EEE-302`; EEE-05 → `PHY-401`, `EEE-401` |
| CPE | 5 | CPE-01 → `CPE-101`; CPE-02 → `CPE-201`; CPE-03 → `CPE-301`; CPE-04 → `CPE-302`; CPE-05 → `CPE-401` |
| SYS | 6 | SYS-01 → `SYS-201`; SYS-02 → `SYS-301`; SYS-03 → `SYS-301`; SYS-04 → `SYS-302`; SYS-05 → `SYS-401`; SYS-06 → `SYS-401` |
| DES | 5 | DES-01 → `DES-101`; DES-02 → `DES-101`; DES-03 → `DES-301`; DES-04 → `DES-302`; DES-05 → `DES-302` |
| HUM | 8 | HUM-01 → `HUM-101`; HUM-02 → `HUM-101`; HUM-03 → `HUM-101`; HUM-04 → `HUM-201`; HUM-05 → `HUM-102`; HUM-06 → `HUM-103`; HUM-07 → `HUM-104`; HUM-08 → `HUM-102` |


**Coverage result:** 52/52 knowledge areas assigned; no unmapped area. All 277 Prompt 6 subtopic nodes are either assigned explicitly or included in a course's full-area coverage. Every course serves at least one of the thirteen approved graduate capabilities.

### 6.2 Course-code and dependency checks

The catalogue contains **45 courses**: the 42 original entries plus the capstone and two advanced Level 400 courses added in this review. Seven courses are Level 400 (15.6% of the catalogue), establishing a more substantial advanced core without relying on later electives to supply required advanced work.

| Classification | Count |
|---|---:|
| Level 100 | 11 |
| Level 200 | 12 |
| Level 300 | 15 |
| Level 400 | 7 |
| **Total** | **45** |

| Stream affiliation | Courses |
|---|---:|
| CE | 26 |
| foundation | 12 |
| Q | 2 |
| CP | 2 |
| LANG | 3 |
| **Total** | **45** |

`DES-401` is the required Stage 4 capstone. Its full specification must make the integrated engineering project and the independent investigation two separately assessable components: the project produces a substantial engineering artefact and technical account; the investigation defines its own question, evaluates sources, uses a justified method, reports findings and limitations, and produces a separate written research account. One component cannot substitute for the other. It re-evidences GC-01 through GC-12 in the integrated engineering work; GC-13 remains separately evidenced through LANG and is not replaced by the capstone.


- All course codes follow the approved `DOMAIN-LNN` structure and are unique.
- Every listed prerequisite and corequisite refers to a course in this catalogue.
- The prerequisite edges form an acyclic graph; no circular course prerequisite was detected.
- Each course has one primary domain, zero or more secondary domains, one stream affiliation, a defined requirement classification, and a one-sentence scope.
- No course is assigned a semester, calendar year, credit value, notional workload or weekly capacity.
- No MIT course number or external formal prerequisite is asserted; Prompt 8 performs the external prerequisite verification.

### 6.3 Baseline and readiness note

The knowledge architecture defines the bodies of knowledge and their dependencies. Starting-level estimates for an individual learner are personal diagnostic information and are not part of this public edition; they are recorded in the canonical document and in the learner's own records. Before study begins, the applicable self-study readiness checks should establish which knowledge is already secure, so that demonstrated prior learning is not repeated unnecessarily while remaining gaps are still covered.

---

**Approval record:** The programme owner explicitly approved the revised Prompt 7 catalogue on 2026-12-04, together with the Prompt 8 prerequisite graph. The approved catalogue is the 45-course version with the 66-edge prerequisite structure documented in `degree/prerequisite-graph.md`. Subsequent changes to course scope, prerequisite relationships or catalogue contents must follow the approved curriculum architecture's change-control and versioning rules.

**Canonical source and revision.** This public edition is derived from the approved course catalogue in the project repository. If this page and the canonical document differ, the canonical document governs. Publication review pending.
