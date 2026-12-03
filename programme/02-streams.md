# Four-stream architecture

**Status:** Approved 2026-12-03 by programme-owner review.  
**Authority:** governance/00-academic-framework.md and the approved governance/02-course-generation-standard.md.  
**Scope:** Defines the four management streams, their approved capabilities and outcomes, progression logic, evidence of competence and review criteria. It does not establish courses, a timetable, a weekly schedule or a prerequisite graph.

The programme has exactly four management streams: **Computer Engineering (CE), Quantum (Q), Competitive Programming (CP), and Languages (LANG)**. A stream is a management and evidence unit, not a single subject or a forced linear sequence. Each stream has one graduate capability and its own measurable outcomes. Its internal phases or branches may proceed in parallel when their prerequisites permit, but they must not create additional independently managed weekly queues.

## 1. Computer Engineering (CE)

### Purpose

CE develops the ability to understand and engineer interconnected computing systems across the hardware/software boundary. It is the programme's primary stream and owns the main engineering progression, including digital systems, computer architecture, systems programming, electronics, embedded systems, programmable logic and integration. It combines mathematical and scientific understanding with implementation, measurement, debugging, design and explanation.

### Graduate capability

Understand, analyse, design, implement, debug and integrate computing systems across the hardware/software boundary. Given an unfamiliar system or a specification, investigate how it works, change it to meet a new requirement, build components independently, and justify the engineering decisions.

### Learning outcomes

| Outcome | The student can |
|---|---|
| **CE-01 — Digital logic** | Design and verify combinational and sequential circuits from a written specification, and explain why each implementation satisfies it. |
| **CE-02 — Organisation and architecture** | Explain how a processor executes an instruction — datapath, control, registers, ALU, memory, instruction set — and build a working simple processor and assembler. |
| **CE-03 — Systems programming** | Write reliable systems C — pointers, arrays, structs, dynamic memory, files, separate compilation — and diagnose faults with debugging and testing tools rather than guesswork. |
| **CE-04 — Electronics** | Analyse low-voltage circuits using voltage, current, resistance and capacitance, explain transistor switching and signal behaviour, and measure circuits against the theory's prediction. |
| **CE-05 — Embedded systems** | Build firmware using GPIO, timers, interrupts, PWM, ADC and UART/SPI/I²C, and flash, debug and document reproducible builds. |
| **CE-06 — HDL and FPGA** | Write synthesizable Verilog, build testbenches, interpret waveforms, synthesise designs, run them on an FPGA, and explain the gap between logical simulation and physical implementation. |
| **CE-07 — Systems integration** | Explain how the layers meet — gates, processor, machine code, system software, operating system, application — and integrate several in one project with its architecture, tests, faults, decisions and limits documented. |

The objective is not finishing a named resource, learning one language or buying a board. The objective is understanding and building interconnected systems without help.

### Progression structure

CE progresses by prerequisites and demonstrated readiness, not by a compulsory calendar sequence. The broad dependency pattern is:

- Digital logic, mathematics and relevant physics establish foundations for architecture, electronics and later hardware work.
- Architecture and systems programming develop as the learner has the required logic, programming and computer-organisation knowledge.
- Electronics and circuit analysis support embedded systems, measurement and hardware interfaces.
- Embedded systems and HDL/FPGA work may develop along separate branches where their prerequisites allow; neither branch is forced to wait for an unrelated branch.
- Integration draws together the capabilities already established. It is not a substitute for the underlying knowledge or evidence.

The sequence of specific learning blocks is determined by their prerequisite relationships. Internal CE phases may overlap when their dependencies are satisfied. A stalled phase does not create a new stream or force unrelated phases to stop.

### Evidence of competence

Evidence must demonstrate both implementation and understanding. Appropriate evidence includes working artefacts and their source files; circuit designs and safe low-voltage measurements; processor or assembler implementations; firmware and reproducible build instructions; HDL, testbenches and simulation results; debugging and test records; and technical explanations of architecture, decisions, constraints and limitations. Where physical work is required, evidence must distinguish measurements from calculations and simulation. All practical work must follow the programme's safety limits; mains-voltage activities and unsafe home experiments are prohibited.

A project or build is not sufficient by itself. Its evidence must explain what was made, why it works, how it was tested or measured, what failed, and what limitations remain.

### Review criteria

Review CE against the seven outcomes and the following criteria:

1. **Capability coverage:** progress is evidenced across the hardware/software boundary, not solely through programming or simulation.
2. **Correctness:** designs, code, circuits and explanations are checked against specifications, tests, calculations or suitable measurements.
3. **Reproducibility:** another person can follow the documented build, run, test or measurement procedure within the stated equipment and safety constraints.
4. **Engineering reasoning:** design decisions, trade-offs, assumptions, faults and limitations are explained.
5. **Integration:** the learner can explain how relevant layers interact, rather than presenting disconnected components as a system.
6. **Readiness:** a later phase begins when its prerequisite knowledge and skills are demonstrated, not because a calendar date has arrived.

CE remains the highest-priority stream when work must be reduced. No supporting stream or optional extension may silently displace its required progression.

## 2. Quantum (Q)

### Purpose

Q develops mathematical and computational understanding of quantum information alongside a substantial understanding of the physical engineering behind real quantum computers. Hardware is the emphasis, with an approximate **60% hardware / 40% software** balance as an internal design target. Q is a supporting specialisation to CE throughout the programme; increasing depth in later stages does not make it equal to CE in overall priority or standing.

### Graduate capability

Understand quantum computation mathematically and computationally while building a substantial understanding of the physical engineering behind real quantum computers: construct and analyse circuits, understand their limits, investigate real hardware, and evaluate the engineering constraints of qubit technologies. Hardware is the emphasis, roughly 60/40 against software work (sources/clarification.md G1–G2), and that means analysing real technologies, not claiming to fabricate a superconducting processor at home.

### Learning outcomes

| Outcome | The student can |
|---|---|
| **Q-01 — Mathematical foundations** | Represent states with complex amplitudes and vectors, perform matrix and tensor operations, apply linear operators, and compute measurement probabilities. |
| **Q-02 — Information and circuits** | Explain qubits, superposition, entanglement, gates and measurement; construct circuits and predict their behaviour mathematically and by simulation. |
| **Q-03 — Algorithms** | Implement and analyse introductory algorithms such as Deutsch–Jozsa and Grover, and explain each one's purpose, assumptions and limits. |
| **Q-04 — Experiment and simulation** | Run circuits on a local simulator and an available cloud platform, and analyse how sampling and noise change the observed distribution. |
| **Q-05 — Physical foundations** | Explain how a real qubit is implemented, controlled and measured: energy levels, control, readout, decoherence and noise. |
| **Q-06 — Hardware engineering** | Compare superconducting, trapped-ion and photonic platforms on documented characteristics — coherence, gate fidelity, readout, connectivity, engineering constraints. |
| **Q-07 — Hardware investigation** | Read a real processor's calibration and benchmarking data, and judge how its characteristics affect a specific circuit. |
| **Q-08 — Error correction** | Explain why correction is needed, and analyse introductory codes and stabiliser concepts with their assumptions and limits. |
| **Q-09 — Hardware–software connection** | Describe the control and measurement chain of at least one platform, connecting its physical implementation to the electronics, embedded and signal-processing work in CE. |

### Progression structure

Q follows the mathematical and physical prerequisites needed by each topic. Its broad dependencies are:

- Complex numbers, vectors, matrices, linear algebra and probability support the mathematical representation of quantum states and operations.
- Relevant physics establishes the physical principles behind qubits, energy levels, control, readout and decoherence.
- Quantum information and circuit reasoning support algorithmic implementation and analysis.
- Device physics, electronics, signal-processing and control concepts support comparison and investigation of real hardware platforms.
- Error-correction study follows the mathematical, information and circuit foundations it requires.

These elements may branch and overlap when readiness is established. The hardware and software components remain connected, but no artificial sequence or fixed calendar stage is imposed. Q's depth may increase in Stages 3 and 4 as prerequisites permit. Q remains subordinate to CE in the priority and resource hierarchy.

### Evidence of competence

Evidence includes mathematically justified state and circuit analysis; executable circuit implementations; local simulation and available cloud-platform results; comparison of predicted and observed distributions; written analyses of sampling and noise; platform comparisons grounded in verified technical documentation; interpretation of real processor calibration and benchmarking data; and explanations of a platform's physical control/readout chain and its connection to CE.

Simulator output is evidence about the simulated model under its assumptions, not a physical measurement of a quantum processor. Cloud execution is evidence from the identified backend and run conditions; it must not be generalised beyond what the data supports. Evidence of hardware understanding comes from correct analysis of documented devices and engineering constraints, not a claim to fabricate advanced quantum hardware at home.

### Review criteria

Review Q against the nine outcomes and the following criteria:

1. **Mathematical foundation:** state representations, operations and probabilities are derived and checked, not memorised as unexplained procedures.
2. **Physical understanding:** explanations account for the physical implementation and engineering limits of real qubit technologies.
3. **Hardware emphasis:** work maintains the approximate 60/40 hardware-to-software design target where the available subject matter supports it; the ratio is not a quota that overrides academic quality.
4. **Evidence interpretation:** simulation, cloud results, calibration data, benchmark data, calculation and physical measurement are clearly distinguished.
5. **Source quality:** platform comparisons and device claims are supported by current, verifiable technical sources.
6. **CE connection:** relevant hardware work connects to electronics, embedded systems, signals or other established CE capabilities.
7. **Priority protection:** Q's supporting role is maintained and Q does not displace CE's required progression.

## 3. Competitive Programming (CP)

### Purpose

CP develops independent algorithmic problem-solving, correctness reasoning, efficient implementation and performance under contest conditions. It is a distinct stream because accepted solutions, contest performance and post-contest analysis provide evidence that the other streams do not produce. It supports mathematical reasoning and programming, but it does not replace the engineering progression in CE.

### Graduate capability

Solve unfamiliar algorithmic problems under contest conditions: identify the structure, choose algorithms and data structures, implement efficient and correct C++17, and justify correctness and complexity.

### Learning outcomes

| Outcome | The student can |
|---|---|
| **CP-01 — Complexity** | Determine from the constraints the time and space a viable solution needs before writing it. |
| **CP-02 — Decomposition** | Turn an unfamiliar statement into a computational model: invariants, patterns, constraints, subproblems. |
| **CP-03 — Techniques** | Apply the right technique across the tiers — complete search, sorting and searching; greedy and prefix sums; two pointers and binary search; recursion, backtracking, DP; graphs, trees, shortest paths; DSU and advanced structures; advanced DP and tree techniques. |
| **CP-04 — Implementation** | Choose and implement the data structures in C++17 and the standard library, and explain their behaviour and cost. |
| **CP-05 — Correctness** | Construct a correctness argument — invariants, induction, exchange. |
| **CP-06 — Testing** | Find faulty assumptions and bugs with edge cases, counterexamples, brute-force comparison and stress testing. |
| **CP-07 — Contest performance** | Solve several problems under time pressure, manage time across them, and judge performance against accepted solutions, results and post-contest review. |

CP is algorithmic thinking, not watching explanations and recognising solutions without being able to derive them.

### Competition target

The CP target includes the **NOI/IOI pathway**, with a concrete recurring objective: make an attempt at NOI in the first suitable annual cycle for which the learner is eligible and prepared, and continue attempting in subsequent suitable annual cycles while eligible. IOI participation is a longer-term aspiration through the official selection route, not a promised outcome. Qualification, selection or participation is never guaranteed by this programme. Eligibility, registration rules, dates and event details must be checked against the responsible official organiser for each cycle.

The NOI target is not a fixed Stage 2 milestone and does not imply that the learner will qualify. Competition preparation may increase when a contest cycle requires it, but it must not displace CE's protected priority.

### Progression structure

CP progresses through increasing algorithmic techniques and problem difficulty, broadly organised into technique tiers 1–4. The tiers describe development in problem-solving capability, not fixed calendar terms. Their contents are learned when prerequisite concepts are available.

A problem may require more than one technique, and a technique may be revisited at greater depth. Progression depends on solving problems independently and explaining the method, correctness and complexity. Contest preparation is layered onto this foundation when appropriate; it does not replace independent problem-solving practice. CP does not require a daily problem quota or fixed-minute sessions.

### Evidence of competence

Evidence includes independently derived solutions; accepted judge submissions; test cases and counterexamples; brute-force comparisons and stress-test records; correctness arguments; time and space complexity analyses; contest participation and result records; and post-contest reviews explaining unsolved problems, incorrect approaches and lessons retained.

An accepted verdict alone does not demonstrate full understanding. The learner must be able to explain the algorithm, justify correctness and account for complexity. Editorial reading does not count as independent solution evidence.

### Review criteria

Review CP against the seven outcomes and the following criteria:

1. **Independent solving:** solutions are derived before consulting editorials or external explanations.
2. **Correctness:** the learner can justify the solution and handle edge cases, constraints and counterexamples.
3. **Efficiency:** the chosen algorithm and data structures fit the constraints, with a sound complexity analysis.
4. **Implementation:** C++17 solutions are reliable and supported by systematic testing and debugging.
5. **Contest performance:** timed performance, problem selection and post-contest analysis are reviewed against actual results, not assumed ability.
6. **Technique progression:** movement across tiers is based on demonstrated readiness, not the number of topics watched or problems merely read.
7. **Competition readiness:** NOI attempts are made when the learner is eligible and prepared; official eligibility is rechecked each cycle. IOI remains an aspiration through the recognised selection pathway, not an expected or guaranteed result.

## 4. Languages (LANG)

### Purpose

LANG develops usable multilingual communication, precise English expression and sustained reading. It contains four connected components: German, English, the conditional French trial, and the daily reading habit. They are managed as one stream with one evidence record, not as four separate weekly queues. German has priority over French; French must not displace German or English.

### Graduate capability

Communicate precisely in English and reach independent everyday German at A2, with English speaking, writing, vocabulary and grammar beyond ordinary conversation. French stays a conditional introduction and may not displace German or English.

### Learning outcomes

#### German — A2 target

| Outcome | The student can |
|---|---|
| **LANG-DE-01 — Listening** | Understand the main points and relevant detail of clear German on familiar everyday topics. |
| **LANG-DE-02 — Speaking** | Take part in unscripted everyday conversation: routines, preferences, past events, plans, with correct tense, word order and structures. |
| **LANG-DE-03 — Reading** | Read A2 texts and graded readers, extract information, follow the narrative and summarise. |
| **LANG-DE-04 — Writing** | Write coherent paragraphs and everyday written messages with correct case endings, conjugations, subordinate clauses and sentence structure. |
| **LANG-DE-05 — Verification** | Pass a Goethe A1 sample paper self-marked against the official key, then demonstrate A2 through an A2-level assessment. |

#### English — ongoing

| Outcome | The student can |
|---|---|
| **LANG-EN-01 — Grammar and precision** | Use grammar and syntax accurately, identify weaknesses in own writing, and revise for clarity and precision. |
| **LANG-EN-02 — Writing craft** | Produce coherent technical, analytical and general prose: organise an argument, choose vocabulary, build sentences, revise for flow and emphasis. |
| **LANG-EN-03 — Speaking** | Explain an unfamiliar technical or literary idea aloud without reading a script, with intelligible pronunciation, natural phrasing and a coherent explanation. |
| **LANG-EN-04 — Vocabulary** | Develop contextual vocabulary, distinguish meaning, register, connotation and usage, and use new words naturally in original writing and speech. No flashcards. |

#### French — conditional trial

| Outcome | The student can |
|---|---|
| **LANG-FR-01 — Foundations** | Recognise and produce basic French structures: greetings, questions, negation, common verbs, elementary expressions. |
| **LANG-FR-02 — Introduction** | Give a short introductory conversation and self-introduction without relying on a memorised script. |
| **LANG-FR-03 — Evaluation** | Decide whether French continues, on retention, willingness to study, and its effect on the German and English priorities. |

#### Sustained reading — standing routine

The daily reading habit is part of the LANG bundle and contributes to GC-13. Read for **15 minutes daily**, including when the reading is not for school. This is the only fixed daily duration within the language bundle. The habit is reviewed through demonstrated comprehension, discussion or summaries of selected reading; it does not create another scheduled stream or a compulsory nightly written log.

### Progression structure

LANG has three language branches and one standing routine:

- **German:** early A1 → complete A1 → A2. It is the principal language-acquisition path and takes priority.
- **English:** ongoing development in grammar and precision, writing craft, speaking and vocabulary. It is not limited to a single linear course sequence; the branches can be developed as needed.
- **French:** a four-week beginner trial, followed by an explicit decision to continue or stop. Continuation depends on retention, willingness to study and its effect on German and English. It has no assumed A2 or higher completion target.
- **Reading:** a daily 15-minute routine with periodic evidence of comprehension. It continues alongside the language branches without becoming a separate queue.

Progression is based on demonstrated ability and the prerequisites of the activity. German remains above French in the priority order. French is reduced or stopped before German or English is displaced. German instruction must not use Nicos Weg or flashcards; vocabulary is developed contextually through reading, listening, writing and use.

### Evidence of competence

Evidence includes German listening, speaking, reading and writing samples; self-marked Goethe A1 sample-paper results and an A2-level assessment; English writing drafts and revisions, technical or analytical explanations, recorded unscripted speaking and contextual vocabulary use; French introductory speaking and writing outputs plus the four-week continuation decision; and selected reading summaries or comprehension demonstrations showing sustained reading.

The learner checks formal papers against official answer keys and uses explicit correction guidance. The system does not assign marks through AI. English proficiency development is distinct from O/L English examination preparation. O/L English and English Literature remain in the school arrangement.

### Review criteria

Review LANG against the approved outcomes and the following criteria:

1. **German priority and progression:** evidence moves from the confirmed early-A1 starting point through complete A1 toward A2; formal checkpoints are self-marked against official keys or assessment criteria.
2. **English development:** writing, grammar, precision, contextual vocabulary and unscripted speaking are evaluated as distinct but connected abilities. English work is not reduced to school-exam preparation.
3. **French restraint:** the four-week trial is evaluated on retention, willingness and its effect on higher-priority German and English work. French does not acquire an assumed long-term target without a separate owner decision.
4. **Reading continuity:** the 15-minute daily reading routine is sustained and comprehension is demonstrated; it is not converted into another stream or an imposed diary.
5. **Production over collection:** progress is demonstrated through original speaking and writing, not merely completed lessons or collected resources.
6. **Self-checking:** the learner can use official keys, explanations and correction criteria to evaluate work without AI grading.
7. **Priority protection:** German remains above French, English development remains protected, and the four components remain one managed stream.

---

## 5. Why Mathematics and Physics are not streams

Mathematics and Physics are essential academic domains, but they are not independent management streams. Their knowledge is embedded in CE, Q and CP at the point where the relevant prerequisite is needed.

1. **They are academic foundations, not separate management queues.** MTH and PHY describe bodies of knowledge in the academic framework. The stream system manages progression and evidence; it does not turn every domain into a separate weekly queue.
2. **Their use is prerequisite-driven.** Mathematics is studied when a CE, Q or CP task requires the relevant algebra, calculus, linear algebra, discrete mathematics, probability or numerical method. Physics is studied within the relevant CE and Q work when circuit, device, signal or quantum foundations require it.
3. **Their assessment remains real.** Embedding a foundation does not make it optional or less rigorous. Mathematical and physical knowledge is taught, practised and assessed to the depth required by the relevant outcomes.
4. **This avoids fragmented scheduling.** Separate MTH and PHY streams would create competing queues and duplicate progress tracking. Just-in-time delivery connects the foundation directly to the technical problem that needs it.

MTH supports CE, Q and CP; PHY supports CE and Q. Neither is assigned its own stream row or independent weekly queue.

## 6. Why school subjects and O/L Literature are outside the four-stream system

School subjects and O/L Literature have their own school-side syllabus, papers, deadlines and simple arrangement. They are not part of the four-stream self-study architecture and must not be converted into additional streams or folded into CE, Q, CP or LANG.

The four-stream system does not schedule school chapters, school examinations, O/L Literature reading or Literature papers. Those remain in the existing separate arrangement. School obligations are protected; they are not silently displaced by stream targets. English proficiency development inside LANG is not O/L English exam preparation, and it does not absorb O/L Literature.

## 7. Mapping the four streams to the eight academic domains

The academic domains define **what knowledge is studied**. The streams define **how progression, priorities and evidence are managed**. The mapping is many-to-many; it does not create a separate course list or make every stream responsible for every part of a domain.

| Academic domain | Primary stream relationship | Contribution and boundary |
|---|---|---|
| **MTH — Mathematics** | CE, Q and CP as supporting foundations | Supplies the mathematics required by engineering analysis, quantum states and operations, algorithms, proofs and complexity. It is embedded just in time rather than scheduled as a separate stream. |
| **PHY — Physics** | CE and Q as supporting foundations | Supplies scientific and physical reasoning for electronics, devices, signals and quantum hardware. It is embedded within the relevant technical progression. |
| **CSC — Computer science** | CE, CP and Q | Supports CE systems programming and software layers; CP algorithms, data structures and implementation; and Q's computational models, circuits and algorithms. |
| **EEE — Electrical and electronic engineering** | CE lead; Q supporting | Supplies circuit analysis, electronics, devices, signals, instrumentation and measurement for CE, and the physical-control/readout foundations relevant to Q hardware. |
| **CPE — Computer engineering** | CE lead | Owns digital logic, computer organisation and architecture, embedded systems, HDL/FPGA and hardware/software integration. |
| **SYS — Systems** | CE lead | Supports operating systems, concurrency, systems programming, networks, performance and the hardware/software interface. |
| **DES — Engineering design** | CE lead; applied across streams where relevant | Supports requirements, design rationale, implementation planning, verification, trade-off analysis, project evaluation and technical documentation. |
| **HUM — Humanities and communication** | LANG lead; supports all streams | Owns language development and sustained reading, and supports research, argument, source evaluation and technical communication across the programme. |

The stream-to-domain relationships are not exclusive:

- **CE** draws principally on CPE, EEE and SYS, with CSC, DES, MTH and PHY as essential supporting domains.
- **Q** draws principally on PHY and MTH, with EEE and CSC supporting its physical and computational work.
- **CP** draws principally on CSC and MTH.
- **LANG** draws principally on HUM. Technical communication and independent investigation also support CE, Q and CP.

The framework's eight domains remain mandatory across the programme. This document does not allocate courses to them or decide their exact sequence.

## 8. Cross-stream operating safeguards

| Rule | Requirement |
|---|---|
| **STR-01 — Four streams** | Exactly four top-level streams exist: CE, Q, CP and LANG. |
| **STR-02 — No stream inflation** | A phase, subtrack, textbook, individual course or project does not automatically become a stream. |
| **STR-03 — One capability per stream** | Each stream retains its approved graduate capability. |
| **STR-04 — Measurable outcomes** | Each stream retains its approved, numbered learning outcomes. |
| **STR-05 — Prerequisite-driven progression** | Learning order follows demonstrated prerequisite readiness, not an imposed calendar or forced linear sequence. |
| **STR-06 — Foundations embedded** | Mathematics and Physics support the relevant streams just in time and do not become scheduled streams. |
| **STR-07 — No hidden queues** | Internal phases and language branches do not create additional independently managed weekly queues. |
| **STR-08 — Stream-specific evidence** | Each stream maintains evidence appropriate to its own capability and outcomes. |
| **STR-09 — School-side separation** | School subjects and O/L Literature remain in their separate simple arrangement. |
| **STR-10 — Standing study constraints** | The streams do not override the ordered daily queue, no-clock rule, school protections or other standing constraints. |
| **STR-11 — Priority hierarchy** | CE remains primary; Q remains supporting; CP and LANG maintain their defined roles without silently displacing CE. |
| **STR-12 — Self-marking** | The learner marks their own papers and assessments using supplied keys, explanations or criteria. AI does not grade or assign marks. |

### 8.1 Standing constraints

The streams operate under the approved programme constraints:

- Free resources and free/open-source software only; no paid subscriptions, paid courses, Windows-only dependencies or unavailable instructor support.
- Hardware expenditure remains within the stated LKR 2,000–5,000 monthly budget, with costs verified when purchases are planned.
- No fixed-minute targets for study tasks except the three-hour O/L Literature paper, official timed school papers and the 15-minute daily reading routine.
- No imposed before-school or commute study, two-slot daily structure, printable checklist or diary format.
- School obligations remain protected and are reduced last.
- The learner marks their own papers. AI must not assign marks or grade work.
- French remains a conditional four-week trial; German takes priority.
- CP is not a daily-problem quota. NOI attempts follow the annual eligibility and readiness rule; selection or qualification is not guaranteed.
- Physical practical work follows the safety restrictions in the approved curriculum architecture. Mains-voltage activities and unsafe home experiments are prohibited.

---

**Approval gate:** This four-stream architecture replaces the previous draft but remains awaiting programme-owner approval. Do not proceed to Prompt 5 or create templates from this document until it is approved.
