# Prerequisite graph and validation report

**Status:** Approved — Prompt 8; programme-owner approval recorded 2026-12-04.  
**Source catalogue:** `degree/course-catalogue.md`, SHA `e50e7a7b17fd4275930a415803d69e4691aaa204` (read from `main`; approved 2026-12-04).  
**Governing architecture:** `governance/01-curriculum-architecture.md`, SHA `be804b604a0f4f1500da6caa24f6bfc5fb82c258`.  
**Scope:** Exact prerequisite-graph regeneration and six-check validation of the revised Prompt 7 catalogue after programme-owner decisions PC-01 through PC-05. Both the catalogue and this graph were explicitly approved by the programme owner on 2026-12-04.

This graph was regenerated directly from the exact Prompt 7 catalogue revision identified above. PC-01 through PC-05 are applied. The programme owner approved both the catalogue and this graph on 2026-12-04; this report records the approved graph revision.

---

## 1. Executive result

| Measure | Result |
|---|---:|
| Course nodes | 45 |
| Current directed programme-prerequisite edges | 66 |
| Current programme corequisite declarations | 0 |
| Unknown prerequisite/corequisite course codes | 0 |
| Directed prerequisite cycles | 0 |
| Courses with no hard prerequisite | 6 |
| Longest prerequisite chain | 10 edges / 11 courses (terminates at DES-401) |
| Current structurally transitive/redundant prerequisite edges | 0 |
| Redundant edges removed by accepted PC-02 | 32 |
| MIT course numbers explicitly cited in the catalogue | 0 |

**Main finding:** the current prerequisite graph is a DAG with no dangling course-code references. PC-01 is resolved: MTH-202, MTH-301 and PHY-202 remain independently designed programme courses, with no MIT offering adopted as an equivalent. PC-02 removed the 32 transitive edges. PC-03 reclassified MTH-301 for MTH-302 and all five other former corequisites as non-mandatory recommended preparation; the live catalogue has 66 prerequisite edges and no corequisites. PC-04 is resolved: CPE-402 requires CPE-201 only; neither CPE-301 nor CPE-401 is required under the current computational modelling and performance-evaluation scope. No transitive prerequisite edges remain. PC-05 is resolved: CPE-301 now depends on CPE-101 and CSC-202; CSC-302 on CSC-101 and MTH-102; EEE-202 no longer requires CPE-101; MTH-301 now requires MTH-103; and PHY-202 now requires PHY-201 only, with its focused quantum mathematics taught internally.

The catalogue itself states that its relationships are programme dependencies, that MIT checks are deferred, and that no MIT course number or external formal prerequisite is asserted. That statement is consistent with the file: a search of all 812 catalogue lines found no MIT course number or named external formal prerequisite. The MIT references below are therefore **benchmark checks and conditional analogies**, not claims that the programme has adopted MIT's course requirements.

---

## 2. Directed prerequisite graph

An arrow points from the prerequisite to the course that depends on it. Only hard programme prerequisites appear in this DAG. The six original corequisite declarations and their dispositions are documented separately in §4; following PC-03, the current catalogue has no corequisites, and none has been converted into a prerequisite edge.

```mermaid
flowchart LR
  subgraph MTH[Mathematics]
    MTH101["MTH-101"]
    MTH102["MTH-102"]
    MTH103["MTH-103"]
    MTH201["MTH-201"]
    MTH202["MTH-202"]
    MTH203["MTH-203"]
    MTH301["MTH-301"]
    MTH302["MTH-302"]
    MTH303["MTH-303"]
  end

  subgraph PHY[Physics]
    PHY101["PHY-101"]
    PHY201["PHY-201"]
    PHY202["PHY-202"]
    PHY301["PHY-301"]
    PHY401["PHY-401"]
  end

  subgraph CSC[Computer science]
    CSC101["CSC-101"]
    CSC201["CSC-201"]
    CSC202["CSC-202"]
    CSC301["CSC-301"]
    CSC302["CSC-302"]
    CSC303["CSC-303"]
  end

  subgraph EEE[Electrical and electronic engineering]
    EEE201["EEE-201"]
    EEE202["EEE-202"]
    EEE301["EEE-301"]
    EEE302["EEE-302"]
    EEE401["EEE-401"]
  end

  subgraph CPE[Computer engineering]
    CPE101["CPE-101"]
    CPE201["CPE-201"]
    CPE301["CPE-301"]
    CPE302["CPE-302"]
    CPE401["CPE-401"]
    CPE402["CPE-402"]
  end

  subgraph SYS[Systems]
    SYS201["SYS-201"]
    SYS301["SYS-301"]
    SYS302["SYS-302"]
    SYS401["SYS-401"]
    SYS402["SYS-402"]
  end

  subgraph DES[Engineering design]
    DES101["DES-101"]
    DES301["DES-301"]
    DES302["DES-302"]
    DES401["DES-401"]
  end

  subgraph HUM[Humanities]
    HUM101["HUM-101"]
    HUM102["HUM-102"]
    HUM103["HUM-103"]
    HUM104["HUM-104"]
    HUM201["HUM-201"]
  end

  MTH101 --> MTH102
  MTH101 --> MTH103
  MTH103 --> MTH201
  MTH103 --> MTH202
  MTH102 --> MTH203
  MTH103 --> MTH203
  MTH103 --> MTH301
  MTH202 --> MTH302
  CSC101 --> MTH302
  MTH201 --> MTH303
  MTH203 --> MTH303
  MTH302 --> MTH303
  MTH101 --> PHY101
  PHY101 --> PHY201
  MTH201 --> PHY201
  PHY201 --> PHY202
  PHY202 --> PHY301
  EEE302 --> PHY401
  EEE401 --> PHY401
  CPE302 --> PHY401
  MTH101 --> CSC101
  CSC101 --> CSC201
  MTH102 --> CSC201
  CSC101 --> CSC202
  CSC201 --> CSC301
  CSC101 --> CSC302
  MTH102 --> CSC302
  CSC201 --> CSC303
  PHY202 --> CSC303
  PHY201 --> EEE201
  MTH202 --> EEE201
  EEE201 --> EEE202
  PHY301 --> EEE202
  EEE201 --> EEE301
  MTH203 --> EEE301
  MTH301 --> EEE301
  EEE301 --> EEE302
  EEE301 --> EEE401
  CSC101 --> CPE101
  MTH102 --> CPE101
  CPE101 --> CPE201
  CPE101 --> CPE301
  CSC202 --> CPE301
  SYS201 --> CPE302
  EEE202 --> CPE302
  CPE301 --> CPE401
  CPE302 --> CPE401
  SYS301 --> CPE401
  DES302 --> CPE401
  CPE201 --> CPE402
  CPE201 --> SYS201
  SYS201 --> SYS301
  CSC202 --> SYS301
  SYS201 --> SYS302
  SYS301 --> SYS401
  SYS302 --> SYS401
  EEE302 --> SYS401
  SYS401 --> SYS402
  DES101 --> DES301
  CSC202 --> DES301
  EEE302 --> DES301
  DES301 --> DES302
  CPE401 --> DES401
  HUM201 --> DES401
  SYS401 --> DES401
  HUM101 --> HUM201
```

### Root courses

The six courses with no hard prerequisite are:

- `MTH-101` — the mathematics foundation.
- `DES-101` — introductory requirements and design.
- `HUM-101` — technical communication and critical reasoning.
- `HUM-102` — English development.
- `HUM-103` — German development.
- `HUM-104` — conditional French trial.

These are not missing graph nodes. They are intended entry points. `PHY-101` and `CSC-101`, for example, do have entry foundations through `MTH-101`.

### Longest paths

The current maximum depth is ten directed prerequisite edges (eleven courses). The only endpoint at that depth is `DES-401`, reached through the capstone preparation route:

`MTH-101 → MTH-103 → MTH-201 → PHY-201 → EEE-201 → EEE-301 → EEE-302 → DES-301 → DES-302 → CPE-401 → DES-401`

The former ten-edge route to CPE-402 no longer exists. CPE-402 now depends directly on CPE-201, removing the unrelated instrumentation, verification, embedded-systems and project-management chain from its entry requirements.


---

## 3. MIT course reference audit

### 3.1 What the catalogue actually cites

The current catalogue explicitly says:

> No MIT course number or external formal prerequisite is asserted; Prompt 8 performs the external prerequisite verification.

That is accurate. It contains zero MIT course numbers. Consequently, there is no adopted MIT offering to which an external formal prerequisite can honestly be attached, and no programme course should be described as satisfying an MIT admission or enrolment condition.

The three examples below were nevertheless checked as reference cases, because the prompt identifies them as known examples. The distinction between an OCW offering and the current MIT Course Catalogue matters: official course requirements can change between offerings and academic years.

### 3.2 Verified MIT statements

| MIT course / source | Official formal prerequisite | Official corequisite | Recommended preparation / background stated by MIT | Programme readiness gate |
|---|---|---|---|---|
| **8.04 Quantum Physics I — MIT Course Catalogue** | `8.03` and either `18.03` or `18.032`. | None stated in the catalogue entry. | No separate recommended-preparation field in the catalogue entry. | Not applicable as a formal external gate: the programme catalogue has no 8.04 mapping. Conditional programme analogue: `PHY-201` plus `MTH-301`; see §3.3. |
| **8.04 — Spring 2013 OCW syllabus** | `8.03` (or `6.013`) and `18.03` (or `18.034`), with a C grade or higher. | None stated. | The syllabus says students should have a good grasp of Newtonian mechanics, electricity and magnetism, and waves at the level of `8.01`, `8.02`, and `8.03`. This is course-readiness guidance, not the formal prerequisite list. | No adopted programme mapping. If aligned to this offering, use the conditional gate in §3.3, not the course numbers as programme prerequisites. |
| **18.03 Differential Equations — Spring 2010 OCW syllabus** | `18.01` Single Variable Calculus. | `18.02` Multivariable Calculus; the syllabus explicitly permits concurrent enrolment. | The Fall 2011 18.03SC syllabus says OCW learners may find `18.01SC` and `18.02SC` useful in preparation. | No adopted programme mapping. Conditional analogue: `MTH-103` before entry and `MTH-201` concurrently. |
| **18.03 — current MIT Course Catalogue** | None stated. | Calculus II (GIR). | No separate recommended-preparation field in the listing. | No adopted programme mapping. The programme may set its own stronger readiness rule, but must not mislabel it as MIT's current formal prerequisite. |
| **18.06 Linear Algebra — Spring 2010 OCW syllabus** | Multivariable Calculus (`18.02`). | None stated. | No separate recommended-preparation field in the syllabus. | No adopted programme mapping. Conditional analogue: `MTH-201` before `MTH-202`. |
| **18.06 — current MIT Course Catalogue** | Calculus II (GIR). | None stated. | No separate recommended-preparation field in the listing. | No adopted programme mapping. If `MTH-202` adopts this offering, `MTH-201` is the corresponding programme-level gate to validate. |

**Interpretation of the supplied examples:**

- **8.04:** the user-supplied distinction is correct for the Spring 2013 OCW syllabus: 8.03 and 18.03 (with the stated alternatives) are formal prerequisites. 8.02 appears in the recommended background statement, not in the formal list. 18.02 is not a direct 8.04 prerequisite; in the 2010 18.03 OCW syllabus it is instead the corequisite of 18.03, which is itself a prerequisite of 8.04.
- **18.03:** the stated `18.01` prerequisite and `18.02` corequisite are correct for the Spring 2010 OCW offering (and consistent with the Fall 2011 OCW-SC syllabus). They are **not the current catalogue's wording**: the current listing gives no formal prerequisite and lists Calculus II (GIR) as its corequisite. Do not copy the older OCW statement into a current-catalogue claim.
- **18.06:** the Spring 2010 OCW syllabus names `18.02` as its prerequisite. The current catalogue expresses the requirement as Calculus II (GIR), rather than naming course 18.02. The supplied example is accurate for that OCW offering.

The current MIT catalogue also lists 8.03 with Calculus II (GIR) and Physics II (GIR) as prerequisites. This makes 8.02-level physics an upstream requirement in the current 8.03 → 8.04 path, but it still does not make 8.02 a **direct** 8.04 prerequisite. This is another reason to preserve the distinction between direct and upstream dependencies.

### 3.3 Possible subject analogues — no assumed programme alignment

The courses below have overlapping subject matter with these MIT offerings. This is a comparison of content and published requirements, **not** an assertion that the programme has adopted MIT course numbers. No MIT offering is a default target, and its formal prerequisite must not be treated as a universal mathematical or engineering necessity.

| Programme course | Possible MIT subject | Official MIT requirement verified | Programme-level implication (only if that exact offering is deliberately selected) |
|---|---|---|---|
| `MTH-202` — Linear Algebra and Complex Methods | `18.06` — Linear Algebra | Current MIT catalogue: prerequisite **Calculus II (GIR)**. Spring 2010 OCW syllabus: prerequisite **18.02 Multivariable Calculus**. | For the current catalogue, a programme equivalent might be `MTH-103` only if its eventual syllabus covers the relevant Calculus II content. For the Spring 2010 OCW offering, `MTH-201` is the closer programme analogue to 18.02. Neither requirement proves that multivariable calculus is intrinsically necessary for the current MTH-202 scope. |
| `MTH-301` — Differential Equations and Dynamical Systems | `18.03` — Differential Equations | Current MIT catalogue: **no formal prerequisite**; corequisite **Calculus II (GIR)**. Spring 2010 OCW syllabus: prerequisite **18.01**; corequisite **18.02**. | The old OCW structure could map to `MTH-103` as prerequisite and `MTH-201` as corequisite. The current listing does not support claiming either as a formal prerequisite. The programme must define its own calculus readiness from the MTH-301 scope. Linear algebra / 18.06 is not a formal prerequisite in either source checked. |
| `PHY-202` — Modern Physics and Quantum Foundations | `8.04` — Quantum Physics I | Current MIT catalogue: prerequisites **8.03 and (18.03 or 18.032)**. Spring 2013 OCW syllabus: **8.03 (or 6.013) and 18.03 (or 18.034)**. | A programme analogue must show that `PHY-201` covers the necessary 8.03-level physics and that `MTH-301` covers the relevant differential-equation preparation. `MTH-202` and `MTH-203` are not direct formal prerequisites in the cited 8.04 offerings. Upstream physics/calculus preparation for MIT 8.03 is not a direct 8.04 prerequisite. |

For 8.04, the Spring 2013 syllabus discusses mechanics, electricity and magnetism, and waves at the level of 8.01, 8.02 and 8.03 as background. That statement is separate from its formal prerequisites. In particular, 8.02 and 18.02 must not be reported as direct 8.04 prerequisites merely because they can be upstream preparation for the required courses.

The report therefore treats the MIT courses as optional comparators. It does not push the programme toward MIT alignment. The programme scope and learning outcomes determine internal readiness; an MIT course's requirement is copied only after the programme owner chooses the exact offering as a reference resource.

---

## 4. Corequisite audit and resolution

Corequisites are not prerequisite arrows. The initial catalogue declared six. The MTH-302/MTH-301 relationship had already been changed to recommended preparation. The five remaining declarations were then tested against the observable criteria in PC-03 and the approved architecture §5.2.

**Decision: none of the five remains a corequisite.** The catalogue scopes do not currently identify the coordinated assessed work, cross-course teaching map or shared deliverable needed to justify a concurrent hard gate. Relevance and usefulness alone are insufficient.

| Former relationship | Decision | Observable basis and resulting specification boundary |
|---|---|---|
| `PHY-101 / MTH-103` | **RECLASSIFY: recommended preparation** | The catalogue scope does not identify an assessed PHY-101 task that requires calculus before the learner could complete MTH-103, nor a coordinated shared exercise. The required PHY-101 entry knowledge remains `MTH-101`. Any calculus method used for a required PHY-101 outcome must be taught within PHY-101 before its assessed use. Calculus-based treatment remains useful enrichment. |
| `CSC-101 / MTH-102` | **RECLASSIFY: recommended preparation** | The catalogue does not identify a CSC-101 outcome and assessment that depend on a discrete-mathematics concept developed concurrently in MTH-102. MTH-102 is useful for logic, sets and discrete reasoning, but CSC-101 must teach the programming logic its own outcomes require. |
| `EEE-201 / MTH-301` | **RECLASSIFY: recommended preparation** | The stated EEE-201 scope includes transients but does not identify an assessed task requiring an ODE method taught concurrently in MTH-301. EEE-201 must teach the methods needed for its assessed first-order transient models. Higher-order ODE, Laplace-transform and state-space analysis belongs in later courses whose prerequisites include MTH-301. |
| `SYS-201 / CSC-202` | **RECLASSIFY: recommended preparation** | The catalogue identifies no assignment jointly mapped to an outcome in each course and no necessary concurrent development of both bodies of knowledge. SYS-201 must teach or specify the minimum build, debugging and verification practices required for its own work. CSC-202 remains useful preparation for broader software construction practices. |
| `DES-101 / HUM-101` | **RECLASSIFY: recommended preparation** | The catalogue identifies no shared assessed deliverable with coordinated instruction and feedback across both courses. DES-101 must teach and assess its own requirements-writing and specification conventions. HUM-101 remains useful preparation for technical explanation and evidence-based argument. |

The MTH-302/MTH-301 reclassification and these five decisions leave **zero corequisites** in the live catalogue. This is not a claim that the subjects are unrelated; it means the current course scopes do not justify a concurrent-entry gate.

A future course specification may propose reinstating a corequisite only if it supplies the original PC-03 evidence: the named learning outcome, the specific assessed task or shared deliverable, the coordinated unit/teaching map, and proof that both bodies of knowledge must be developed concurrently. Reinstatement requires a catalogue decision and a new graph audit; a generator must not infer or silently add it.

---

## 5. Edge-by-edge prerequisite audit — regenerated from the current catalogue

**Source:** `degree/course-catalogue.md`, SHA `7cfaea8ef0f1f28c2bc993af476b870f0f009534`. This audit lists all 66 hard prerequisite edges in that exact catalogue revision. The Mermaid diagram in §2 was regenerated from the same extracted records; diagram and table must match the catalogue exactly.

**Legend:** **KEEP** means the prerequisite supplies knowledge needed by the target's stated scope. It does not mean MIT formally requires it. Recommended-preparation relationships are not hard gates and are not included here. Each rationale describes the knowledge contribution; the course specification must still show where it is taught, diagnosed or assessed.

### Mathematics

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `MTH-102` — Discrete Mathematics and Proof | `MTH-101` | **KEEP** — Algebraic notation, number structure and symbolic reasoning support formal logic, sets, counting and proof. |
| `MTH-103` — Single-Variable Calculus and Series | `MTH-101` | **KEEP** — Algebra, functions and trigonometry are the precalculus foundation for limits, differentiation and integration. |
| `MTH-201` — Multivariable and Vector Calculus | `MTH-103` | **KEEP** — Single-variable differentiation and integration are the direct foundation for multivariable and vector calculus. |
| `MTH-202` — Linear Algebra and Complex Methods | `MTH-103` | **KEEP** — Completes the intended preceding mathematical sequence, including functions and series used in the course's complex and matrix-method context; no multivariable-calculus requirement is asserted. |
| `MTH-203` — Probability and Statistics | `MTH-102` | **KEEP** — Discrete sets, counting and combinatorics support probability spaces and counting-based probability. |
| `MTH-203` — Probability and Statistics | `MTH-103` | **KEEP** — Calculus and continuous-function fluency support continuous random variables and distribution calculations. |
| `MTH-301` — Differential Equations and Dynamical Systems | `MTH-103` | **KEEP** — Differentiation, integration, functions and series are the mathematical foundation for ordinary differential-equation models and solutions. |
| `MTH-302` — Numerical Methods and Scientific Computing | `MTH-202` | **KEEP** — Vector spaces and matrix operations are needed for numerical linear algebra, conditioning and scientific computation. |
| `MTH-302` — Numerical Methods and Scientific Computing | `CSC-101` | **KEEP** — Programming foundations are required to implement, test and reproduce numerical algorithms. |
| `MTH-303` — Mathematical Modelling and Optimisation | `MTH-201` | **KEEP** — Multivariable calculus supports constrained models, gradients and optimisation in several variables. |
| `MTH-303` — Mathematical Modelling and Optimisation | `MTH-203` | **KEEP** — Probability and statistics support uncertainty, sensitivity and statistical model validation. |
| `MTH-303` — Mathematical Modelling and Optimisation | `MTH-302` | **KEEP** — Numerical methods support computational optimisation and quantitative model validation. |

### Physics

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `PHY-101` — Mechanics and Thermal Physics | `MTH-101` | **KEEP** — Algebra, functions and trigonometry support quantitative mechanics and thermal-physics models. |
| `PHY-201` — Electricity, Magnetism, Waves and Optics | `PHY-101` | **KEEP** — Mechanics, oscillations and introductory wave foundations prepare the learner for waves, optics and field-based physics. |
| `PHY-201` — Electricity, Magnetism, Waves and Optics | `MTH-201` | **KEEP** — Vector calculus and multivariable methods support electric/magnetic fields and their integral relationships. |
| `PHY-202` — Modern Physics and Quantum Foundations | `PHY-201` | **KEEP** — Electricity, magnetism, waves and optics provide the physical foundations for modern and quantum models. |
| `PHY-301` — Solid-State and Semiconductor Physics | `PHY-202` | **KEEP** — Quantum and modern-physics foundations support band structure, carriers and semiconductor-device explanations. |
| `PHY-401` — Quantum Device Platforms and Hardware Engineering | `EEE-302` | **KEEP** — Instrumentation, calibration, data acquisition and uncertainty support device readout and benchmarking. |
| `PHY-401` — Quantum Device Platforms and Hardware Engineering | `EEE-401` | **KEEP** — Feedback and control systems support platform control, stabilisation and calibration. |
| `PHY-401` — Quantum Device Platforms and Hardware Engineering | `CPE-302` | **KEEP** — Embedded systems and hardware interfaces support platform control, readout and integration. |

### Computer science

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `CSC-101` — Programming and Computational Thinking (C++17) | `MTH-101` | **KEEP** — Algebra, functions and numerical fluency support computational thinking and program reasoning. |
| `CSC-201` — Data Structures and Algorithmic Foundations | `CSC-101` | **KEEP** — Programming and decomposition are needed to implement and analyse data structures and algorithms. |
| `CSC-201` — Data Structures and Algorithmic Foundations | `MTH-102` | **KEEP** — Discrete mathematics and proof support correctness arguments, counting and complexity reasoning. |
| `CSC-202` — Software Construction, Testing and Maintenance | `CSC-101` | **KEEP** — Programming fundamentals are required for modular construction, testing, debugging and maintenance. |
| `CSC-301` — Advanced Algorithms and Competitive Problem Solving | `CSC-201` | **KEEP** — Advanced algorithms presuppose data structures, algorithm design and basic complexity analysis. |
| `CSC-302` — Formal Languages, Computability and Compiler Translation | `CSC-101` | **KEEP** — Programming foundations support implementation of compiler stages and translation tools. |
| `CSC-302` — Formal Languages, Computability and Compiler Translation | `MTH-102` | **KEEP** — Formal logic, sets, relations and proof support automata, grammars and computability. |
| `CSC-303` — Quantum Information, Algorithms and Simulation | `CSC-201` | **KEEP** — Algorithmic and programming foundations support quantum-algorithm implementation and simulation. |
| `CSC-303` — Quantum Information, Algorithms and Simulation | `PHY-202` | **KEEP** — Quantum physical models, states and measurement foundations are central to quantum information and simulation. |

### Electrical and electronic engineering

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `EEE-201` — Circuit Theory and Analysis | `PHY-201` | **KEEP** — Electric and magnetic fields and electromagnetic foundations support circuit behaviour and network models. |
| `EEE-201` — Circuit Theory and Analysis | `MTH-202` | **KEEP** — Complex arithmetic and matrix methods support phasors and quantitative circuit/network analysis. |
| `EEE-202` — Electronic Devices and Circuits | `EEE-201` | **KEEP** — Circuit laws and network analysis are the foundation for electronic devices and circuit applications. |
| `EEE-202` — Electronic Devices and Circuits | `PHY-301` | **KEEP** — Semiconductor physics supports physical explanations of diodes, BJTs, MOSFETs and device behaviour. |
| `EEE-301` — Signals and Systems | `EEE-201` | **KEEP** — Circuit models and network analysis support continuous/discrete signal and system analysis. |
| `EEE-301` — Signals and Systems | `MTH-203` | **KEEP** — Probability supports stochastic signals, noise and statistical signal interpretation. |
| `EEE-301` — Signals and Systems | `MTH-301` | **KEEP** — Differential equations and dynamical-system methods support continuous-time systems and their response. |
| `EEE-302` — Instrumentation, Measurement and Experimental Analysis | `EEE-301` | **KEEP** — Signal and system concepts support instrumentation, sensing and measured-response analysis. |
| `EEE-401` — Control Systems | `EEE-301` | **KEEP** — Signals, systems and dynamic models are the foundation for feedback and control analysis. |

### Computer engineering

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `CPE-101` — Digital Logic and Digital Systems | `CSC-101` | **KEEP** — Binary/numeric representation and computational representation support digital-system design and verification. |
| `CPE-101` — Digital Logic and Digital Systems | `MTH-102` | **KEEP** — Logic, sets and discrete reasoning support Boolean algebra and formal digital-system reasoning. |
| `CPE-201` — Computer Organisation and Architecture | `CPE-101` | **KEEP** — Combinational/sequential logic, registers and state machines support processor datapath and control architecture. |
| `CPE-301` — Hardware Description, Verification and FPGA Design | `CPE-101` | **KEEP** — Digital logic and sequential-system design are the foundation for synthesizable Verilog and FPGA implementation. |
| `CPE-301` — Hardware Description, Verification and FPGA Design | `CSC-202` | **KEEP** — Software construction, testing and debugging practices support testbenches and reproducible hardware verification. |
| `CPE-302` — Embedded Systems | `SYS-201` | **KEEP** — Systems programming and machine interfaces support microcontroller firmware and hardware-facing software. |
| `CPE-302` — Embedded Systems | `EEE-202` | **KEEP** — Electronic devices, circuits and safe low-voltage interfaces support embedded hardware peripherals. |
| `CPE-401` — Hardware/Software Co-Design and Integration | `CPE-301` | **KEEP** — HDL, synthesis and verification knowledge is needed to integrate custom digital hardware. |
| `CPE-401` — Hardware/Software Co-Design and Integration | `CPE-302` | **KEEP** — Embedded software, peripherals and hardware debugging are needed for hardware/software integration. |
| `CPE-401` — Hardware/Software Co-Design and Integration | `SYS-301` | **KEEP** — Operating systems, concurrency and system behaviour support integrated software/hardware design. |
| `CPE-401` — Hardware/Software Co-Design and Integration | `DES-302` | **KEEP** — Engineering trade-offs, risk and project execution support a substantial integrated design. |
| `CPE-402` — Advanced Computer Architecture | `CPE-201` | **KEEP** — Computer organisation, ISA/datapath, memory hierarchy and processor execution are the foundation for advanced microarchitecture. |

### Systems

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `SYS-201` — Systems Programming and the Machine Interface | `CPE-201` | **KEEP** — Instruction sets, registers, memory and processor execution underpin the machine interface. |
| `SYS-301` — Operating Systems and Concurrency | `SYS-201` | **KEEP** — Systems programming and machine interfaces are needed to study OS mechanisms and resource control. |
| `SYS-301` — Operating Systems and Concurrency | `CSC-202` | **KEEP** — Software construction and testing practices support implementation and verification of OS mechanisms. |
| `SYS-302` — Computer Networks and Protocols | `SYS-201` | **KEEP** — Machine interfaces and systems programming support low-level network software and protocol implementation. |
| `SYS-401` — Performance, Reliability and Secure Systems | `SYS-301` | **KEEP** — Operating-system mechanisms and concurrency support performance, reliability and security analysis. |
| `SYS-401` — Performance, Reliability and Secure Systems | `SYS-302` | **KEEP** — Network protocols and stack behaviour support network-security and distributed reliability analysis. |
| `SYS-401` — Performance, Reliability and Secure Systems | `EEE-302` | **KEEP** — Instrumentation and measurement support performance profiling and evidence-based system evaluation. |
| `SYS-402` — Distributed Systems and Cloud Architecture | `SYS-401` | **KEEP** — Performance, reliability and security foundations support distributed-service architecture and evaluation. |

### Engineering design

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `DES-301` — Build, Test, Verification and Validation | `DES-101` | **KEEP** — Requirements, specification and acceptance criteria are necessary to plan and verify implementation. |
| `DES-301` — Build, Test, Verification and Validation | `CSC-202` | **KEEP** — Software construction and testing practices support repeatable build, test and verification work. |
| `DES-301` — Build, Test, Verification and Validation | `EEE-302` | **KEEP** — Measurement, calibration and uncertainty support experimental verification and validation evidence. |
| `DES-302` — Engineering Trade-offs, Risk, Project Execution and Documentation | `DES-301` | **KEEP** — Trade-off and project execution work builds on requirements-led implementation, test and verification evidence. |
| `DES-401` — Engineering Capstone: Integrated Design and Investigation | `CPE-401` | **KEEP** — Prior hardware/software co-design is needed before a substantial integrated capstone project. |
| `DES-401` — Engineering Capstone: Integrated Design and Investigation | `HUM-201` | **KEEP** — Engineering ethics and professional responsibility inform project choices and the independent investigation. |
| `DES-401` — Engineering Capstone: Integrated Design and Investigation | `SYS-401` | **KEEP** — Systems performance, reliability and security knowledge supports capstone analysis and technical defence. |

### Humanities

| Dependent course | Prerequisite | Scope-based justification |
|---|---|---|
| `HUM-201` — Engineering Ethics and Professional Responsibility | `HUM-101` | **KEEP** — Technical communication, critical reasoning and research support ethical argument and evidence-based professional analysis. |

## 6. Structural checks and diagnosis

**Baseline/current distinction:** §§6.1–6.6 preserve the original Prompt 8 audit findings for the initial catalogue revision. The live state after accepted corrections is reported in §6.7 and the applied decisions in §7; do not read the historical FAIL findings as the current verdict.

### 6.1 Cycles

**PASS.** A topological sort of the regenerated 66-edge prerequisite graph processes all 45 course nodes. No directed prerequisite cycle exists.

Corequisites are not included in that DAG calculation. They describe concurrent relationships and require their own readiness rules; treating them as ordinary prerequisite arrows would misrepresent their meaning.

### 6.2 Missing foundations

**PASS at catalogue-graph level.** Every referenced prerequisite code exists, the recommended-preparation references resolve, and no corequisites remain. There are six legitimate roots, and the graph has a coherent progression from foundational mathematics, programming, design and communication into later technical courses.

This is a structural result, not proof that all eventual course outcomes are taught. Course specifications must preserve the in-course teaching sequences and boundaries recorded in the catalogue. PC-01 through PC-05 are resolved; no MIT course mapping is adopted.

### 6.3 Unjustified or over-strong prerequisites

**FAIL pending correction.** The graph includes 32 prerequisite edges that are transitively implied by other hard prerequisites. In addition, the scope does not yet fully justify several hard gates:

- `MTH-202 → MTH-301`: linear algebra is useful for some differential-equation systems, but the catalogue does not show why the full course must be completed first. It also conflicts with the supplied 18.03 reference distinction.
- `MTH-202 → PHY-202` and `MTH-203 → PHY-202`: neither appears in the formal 8.04 prerequisite list. Retain only if this programme's own quantum outcomes establish the need.
- `CPE-201 → CSC-302`: needed only if the course's machine-specific backend requires prior architecture knowledge.
- `CPE-201 → CPE-301`: not clearly justified by a generic HDL/verification/FPGA scope.
- `CPE-401 → CPE-402`: likely excessive for advanced computer architecture.
- `MTH-103 → MTH-202`: insufficient as the sole calculus-level readiness basis if `MTH-202` is intended to follow the cited MIT 18.06 offering.

These are not all confirmed errors. They are review items where the catalogue's current course scope does not justify a hard gate or where the intended external-course analogue has not been recorded.

### 6.4 Excessive chains

**FAIL pending correction.** The maximum chain is ten edges. A long route into `DES-401` may be justified by its capstone role. The same route into `CPE-402` is not explained by its stated scope and seems to impose integration, measurement and project-management requirements on advanced architecture without a clear knowledge dependency.

The graph is a prerequisite DAG, not a fixed semester plan. A ten-edge path does not itself imply ten sequential semesters. Nonetheless, each edge is a hard gate in the current catalogue and can materially delay self-study progression; it must have a knowledge-based reason.

### 6.5 Unnecessary duplication

**FAIL pending correction.** There are 32 direct edges for which the target already has another prerequisite path containing the same course. Architecture §5.6 explicitly requires these to be removed unless a specific reason justifies retaining them.

The 32 structurally redundant edges removed from the catalogue are:

```text
MTH-101 -> MTH-202
MTH-103 -> MTH-301
MTH-103 -> MTH-302
PHY-101 -> PHY-301
MTH-203 -> PHY-301
PHY-202 -> PHY-401
PHY-301 -> PHY-401
EEE-202 -> PHY-401
EEE-301 -> PHY-401
MTH-102 -> CSC-301
CSC-101 -> CSC-302
MTH-102 -> CSC-302
MTH-202 -> CSC-303
MTH-203 -> CSC-303
MTH-103 -> EEE-201
MTH-202 -> EEE-301
EEE-201 -> EEE-302
MTH-203 -> EEE-302
MTH-301 -> EEE-401
MTH-202 -> EEE-401
CPE-101 -> CPE-301
CPE-201 -> CPE-302
DES-301 -> CPE-401
EEE-302 -> CPE-401
CPE-201 -> CPE-402
CSC-101 -> SYS-201
MTH-102 -> SYS-301
MTH-102 -> SYS-302
MTH-203 -> SYS-401
CSC-202 -> SYS-401
DES-101 -> DES-302
DES-302 -> DES-401
```

The 32-edge baseline count is based on prerequisite reachability, not a claim that the underlying subject matter is unimportant. PC-05 demonstrates why reachability must be recomputed after later edge changes: when a path that guaranteed knowledge is removed, a narrower direct foundation may need to be restored. The final 66-edge graph was tested from scratch and contains no transitively redundant edge.

### 6.6 Six-check validation report

| Check | Result | Evidence / reason |
|---|---|---|
| 1. Graph integrity: every course and dependency code resolves | **PASS** | 45 nodes; 100 prerequisite edges; 6 corequisites; zero unknown course-code references. |
| 2. MIT prerequisite reconciliation | **PASS — no explicit MIT use; benchmark cases verified** | No MIT course number is cited in the catalogue. The supplied 8.04, 18.03 and 18.06 examples were checked against the cited MIT OCW offerings and current catalogue. Conditional analogues are explicitly not treated as adopted mappings. |
| 3. Directed acyclic graph / cycle check | **PASS** | Topological sort includes all 45 nodes; zero directed prerequisite cycles. |
| 4. Foundation coverage / missing-node check | **PASS at graph level** | Six legitimate root courses; all dependency endpoints exist. Detailed outcome-level coverage remains for course specification. |
| 5. Necessity and justification of hard prerequisites | **FAIL** | 32 transitive edges plus several scope-dependent gates require correction or explicit knowledge-dependency evidence. |
| 6. Chain length and unnecessary duplication | **FAIL** | Maximum chain is 10 edges; CPE-402 inherits an unexplained long path through CPE-401; 32 redundant edges are present. |

### 6.7 Final six-check validation of the regenerated catalogue graph

**Validation input:** `degree/course-catalogue.md`, SHA `7cfaea8ef0f1f28c2bc993af476b870f0f009534`. The validator extracted the 45 course records and every declared prerequisite, corequisite and recommended-preparation relationship. It regenerated the Mermaid graph, counted each relationship type, checked every endpoint, computed a topological order, tested transitive reachability for redundant hard edges, and compared the diagram edge set against the catalogue edge set.

| Current-state measure | Result |
|---|---:|
| Course nodes | 45 |
| Hard prerequisite edges | 66 |
| Corequisite edges | 0 |
| Recommended-preparation relationships | 12 |
| Courses with no hard prerequisite | 6 |
| Unknown course codes | 0 |
| Topological-sort nodes processed | 45 |
| Longest prerequisite chain | 10 edges / 11 courses |
| Transitive/redundant prerequisite edges | 0 |
| Mermaid edges | 66 |

**Six-check validation report**

| Check | Result | Evidence |
|---|---|---|
| 1. Graph integrity | **PASS** | 45 course nodes; 66 hard edges; zero corequisites; 12 recommended-preparation relationships; every course code resolves. The regenerated Mermaid graph contains 66 unique edges and matches the catalogue exactly. |
| 2. MIT prerequisite reconciliation | **PASS — no adopted MIT mappings** | No MIT course number or external formal prerequisite is asserted in the catalogue. Current MIT Course Catalogue entries and the named historical OCW offerings are recorded separately in §3; formal prerequisites, corequisites, stated background and programme gates are kept distinct. |
| 3. Directed acyclic graph / cycle check | **PASS** | Topological sort processes all 45 nodes; no directed prerequisite cycle exists. |
| 4. Foundation coverage / missing-node check | **PASS at graph level** | Six intended roots; every non-root course has at least one hard prerequisite; all dependency endpoints exist. The catalogue maps all 52 knowledge areas and 277 subtopic nodes. Outcome-level teaching and diagnostic evidence remains a course-specification task. |
| 5. Necessity and justification of hard prerequisites | **PASS** | All 66 current edges have a scope-based rationale in §5. PC-01 through PC-05 are applied, including foundations restored after transitive paths were removed. Course specifications must preserve the in-course teaching boundaries recorded in the catalogue. |
| 6. Chain length and unnecessary duplication | **PASS** | No hard prerequisite edge is transitively redundant. The longest path has ten edges and terminates at DES-401, the integrated capstone. This is a knowledge-progression path, not a semester sequence. The excessive CPE-402 path has been removed. |

**Exact graph comparison:** catalogue prerequisite edges = 66; regenerated Mermaid edges = 66; missing Mermaid edges = 0; extra Mermaid edges = 0. The diagram and edge audit in this report are pinned to the exact catalogue SHA above.



---

## 7. Remaining decisions and proposed corrections

The programme owner has selected and applied:
- **PC-01:** MTH-202, MTH-301 and PHY-202 remain independently designed programme courses; no MIT offering is adopted as an equivalent or source of programme prerequisites.
- **PC-02:** all 32 transitive prerequisite edges removed from the catalogue.
- **PC-03:** MTH-301 changed from corequisite to recommended preparation for MTH-302; all five remaining former corequisites were also reclassified as recommended preparation under the observable criteria in §4. The live catalogue now has zero corequisites.

The catalogue's PC-01 through PC-05 decisions are applied and the revised catalogue has been approved. The following subsections preserve the decision record; they are not unresolved proposals.

### PC-01 — Keep the three courses independently designed

<badge color="success">Resolved — Option B selected</badge>

The programme owner selected independent programme design for `MTH-202`, `MTH-301` and `PHY-202`. MIT 18.06, 18.03 and 8.04 remain comparative learning-resource references only; none is adopted as an equivalent course, and none of its formal prerequisites or corequisites is imported as a programme gate. The programme's own course scopes and learning outcomes determine its readiness requirements.

The MIT statements in §3 remain factual records of the specific current-catalogue or historical OCW offerings checked. They do not establish adopted programme mappings.

### PC-02 — Remove the 32 transitive edges

<badge color="success">Applied</badge>

All 32 edges enumerated in the historical baseline list in §6.5 were removed under PC-02. PC-05 later restored or substituted direct foundations where a previously redundant path ceased to guarantee the knowledge. The regenerated current graph has 66 hard prerequisite edges and zero remaining transitive/redundant edges. No underlying knowledge was deleted; the live edge-by-edge audit is in §5.

### PC-03 — Reclassify all five remaining corequisites

<badge color="success">Applied</badge>

All five remaining former corequisites have been reclassified as recommended preparation. None met the evidence threshold in the current catalogue scope: no jointly mapped assessment, shared assessed deliverable, or coordinated unit-level teaching plan is specified. See §4 for each decision and its binding course-specification boundary.

The resulting current catalogue has zero corequisites. A future specification may propose reinstatement only by providing the exact observable evidence required by the corresponding PC-03 test; it must then receive programme-owner approval and a new graph audit. Corequisites are not inferred from convenience, subject overlap or a general claim that one course is useful to another.

### PC-04 — Finalise CPE-402 prerequisites from its required practical assessment

<badge color="success">Applied — CPE-201 only</badge>

The CPE-402 catalogue entry specifies:

- Instructional character: theory, analytical/problem-solving, computational and design/project.
- Delivery: Scholar self-study, text-led and computational/virtual laboratory.
- Scope: advanced processor microarchitecture, memory hierarchy, parallel execution and architecture-level performance trade-offs using quantitative models and reproducible evaluation.

No individual CPE-402 course specification or assessment instrument has been generated yet; the catalogue is the current authority for the course's required practical scope. It specifies computational/virtual-laboratory delivery and reproducible quantitative evaluation, but does **not** specify a required submission in which the learner writes synthesizable Verilog and demonstrates it on an FPGA target. The catalogue therefore records the practical direction as modelling, simulation and quantitative performance evaluation, with task-level assessment design deferred to the course specification. No FPGA implementation is asserted.

Therefore the catalogue now records:

- **Prerequisite: `CPE-201` only.** It supplies the foundational computer organisation and architecture knowledge that CPE-402 extends.
- **`CPE-301`: not a prerequisite.** Its HDL/verification/FPGA expertise is not required by the currently specified CPE-402 practical work.
- **`CPE-401`: not a prerequisite.** Hardware/software co-design and embedded-system integration are outside the entry requirements of the stated advanced-architecture scope.

The catalogue scope explicitly records that a synthesizable-Verilog submission or FPGA-target demonstration is not currently a required assessment component. This prevents the generator from quietly assuming an FPGA requirement that would change the prerequisite decision.

If a future CPE-402 specification proposes a required FPGA implementation, that is a material change to the required assessment and scope. It must be reviewed and approved as a course change; CPE-301 may then be reconsidered using the observable criterion, followed by a fresh prerequisite-graph validation. It does not reinstate CPE-401 automatically.

### PC-05 — Resolve the remaining scope-dependent prerequisites using the observable tests

<badge color="success">Applied — all six tests resolved</badge>

The detailed course specifications and assessment instruments have not yet been generated. The PC-05 tests were therefore applied to the current catalogue scopes and approved knowledge architecture, without pretending that an uncreated assessment already exists. A hard prerequisite is retained only where the stated scope and knowledge dependencies establish prior mastery that the target course will not teach itself. Where the specified assessment criterion is absent, the edge is removed; the catalogue now binds the target course to teach the narrow required foundation before assessing its application or restores another justified prerequisite. The course specification must implement these commitments explicitly.

| Conditional relationship | Test result | Final decision |
|---|---|---|
| `CPE-201 → CPE-301` | CPE-301's scope requires synthesizable Verilog, testbenches, synthesis and FPGA implementation, but does not require a processor/datapath/control-unit/instruction-decode project. The approved knowledge architecture identifies CPE-01 digital logic, not CPE-02 architecture, as the direct foundation for CPE-03. | **Remove CPE-201; restore CPE-101** as the prerequisite alongside CSC-202. CPE-101 supplies the combinational/sequential logic that generic HDL implementation needs. CPE-201 remains recommended preparation only for optional architecture context. The catalogue explicitly excludes a required processor-component project. |
| `CPE-201 → CSC-302` | The scope includes compiler translation, assembly, object files and linking, but does not require a compiler project targeting the specific CPE-201 ISA or assess prior mastery of its encoding/addressing/ABI. | **Remove CPE-201; restore CSC-101 and MTH-102** as prerequisites. These supply programming and formal/discrete foundations. CSC-302 introduces an abstract teaching target machine, including registers, addressing modes, instruction formats/encoding and assembly syntax, for its own code-generation work. CPE-201 is recommended preparation only; its specific ISA and ABI are not hard gates. |
| `CPE-101 → EEE-202` | EEE-202 covers transistor-level logic interfaces. Its scope does not require a Boolean, combinational or sequential logic-design task based on prior CPE-101 outcomes; it introduces the basic gate-level and digital-signal context needed for electrical interfaces, then teaches the relevant voltage-level and transistor-interface concepts. | **Remove CPE-101** as a prerequisite. Retain it as recommended preparation only, for familiarity with digital signal conventions. |
| `MTH-202 → MTH-301` | MTH-301 includes state-space methods but does not specify an entry assessment that assumes prior linear-algebra mastery before teaching or refreshing the narrower matrix/eigenvalue methods needed for those units. | **Replace MTH-202 with MTH-103** as the prerequisite. MTH-301 teaches its application-specific matrix, eigenvalue and complex methods before assessing state-space/Laplace applications. MTH-202 becomes recommended preparation. |
| `MTH-202 → PHY-202` | PHY-202's scope includes qubits and measurement, but does not specify an entry assessment that assumes prior vector-space/inner-product/eigenvalue mastery before teaching or refreshing the quantum-specific formalism. | **Remove MTH-202** as a prerequisite. PHY-202 teaches the focused complex-vector and matrix formalism needed for qubit states and operators, including inner products and basic matrix operations, before assessing quantum-state work; MTH-202 becomes recommended preparation. |
| `MTH-203 → PHY-202` | PHY-202 includes measurement, decoherence and noise, but does not specify an entry assessment that assumes prior probability/statistics mastery before teaching the elementary probability required for these topics. | **Remove MTH-203** as a prerequisite. PHY-202 introduces the elementary event and conditional probability needed for measurement outcomes and introductory noise analysis before assessment; MTH-203 becomes recommended preparation. |

#### Restored foundations after removing transitively redundant edges

PC-02 correctly removed direct edges that were redundant in the then-current graph. When PC-05 removes the course that supplied the alternate path, some earlier foundations cease to be guaranteed. The following edges are therefore restored or substituted:

- `CPE-101 → CPE-301`: restores the digital-logic foundation for generic Verilog/FPGA design after `CPE-201 → CPE-301` is removed.
- `CSC-101 → CSC-302` and `MTH-102 → CSC-302`: restore programming and formal/discrete foundations after `CPE-201 → CSC-302` is removed.
- `MTH-103 → MTH-301`: restores the single-variable calculus foundation after `MTH-202 → MTH-301` is removed.

These are not redundant in the final graph. The report's current-state duplicate-edge audit was rerun against the final catalogue.

#### Knowledge-architecture consistency

The knowledge architecture identifies topic-level dependencies inside these areas, including matrix methods for state-space models (`MTH-05` into `MTH-08.3/.4)), complex vector/matrix and probability concepts for quantum states and measurement (`MTH-05.7`, `MTH-07.1/.2` into `PHY-05.4/.5`), digital-logic foundations for HDL (`CPE-01` into `CPE-03`), and instruction-set foundations for source-to-machine translation (`CPE-02.2` into `CSC-06.3`). PC-05 does not delete those knowledge dependencies. It changes how they are met: where the target course now teaches the narrow required material before its application, full completion of the broader source course is not an entry gate. The course specification must preserve that internal sequence and assess the relevant topic-level readiness before progression to the dependent unit.

This decision does not authorise a future course generator to assume that a topic is known merely because it appears in the knowledge architecture. The target specification must either teach the required material before use or declare a justified prerequisite/readiness diagnostic. Any departure requires programme-owner review and a fresh graph audit.

### 7.6 Historical what-if DAG validation notes

The earlier 144-variant exercise tested alternative prerequisite scenarios before PC-01 and PC-05 were finally selected. It remains a historical decision record only. Its Option A MIT-alignment variants were not adopted. The authoritative validation of the selected, exact catalogue graph is the fresh six-check result in §6.7, generated after PC-01 through PC-05 and not inferred from the hypothetical variants.



---

## 8. Official MIT sources checked

All sources below are MIT-owned official pages. The OCW syllabi are identified by their actual offering term; the current Course Catalogue pages are treated separately.

1. [MIT Course Catalogue — Physics (Course 8)](https://catalog.mit.edu/subjects/8/) — current listings for 8.03 and 8.04, including the current 8.04 prerequisite wording.
2. [MIT Course Catalogue — Mathematics (Course 18)](https://catalog.mit.edu/subjects/18/) — current listings for 18.03 and 18.06.
3. [MIT OCW — 8.04 Quantum Physics I, Spring 2013 syllabus](https://www.ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2013/pages/syllabus/) — formal prerequisite list and the separate “Who Should Take 8.04” background statement.
4. [MIT OCW — 18.03 Differential Equations, Spring 2010 syllabus](https://www.ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/syllabus/) — 18.01 prerequisite and 18.02 corequisite.
5. [MIT OCW — 18.03SC Differential Equations, Fall 2011 syllabus](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/syllabus/syllabus/) — confirms the older 18.01 prerequisite / 18.02 corequisite wording and identifies 18.01SC / 18.02SC as useful OCW preparation.
6. [MIT OCW — 18.06 Linear Algebra, Spring 2010 syllabus](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/syllabus/) — Multivariable Calculus (18.02) as the stated prerequisite.

**Verification date:** 2026-12-04 for the current MIT Course Catalogue entries; archived OCW offering pages were checked on 2026-12-03. Recheck the current catalogue and the exact selected OCW offering when course specifications are written; do not assume an archived syllabus and the current catalogue use identical wording.

---

## 9. Approval gate

Prompt 8 was approved by the programme owner on 2026-12-04, together with the revised Prompt 7 catalogue. PC-01 through PC-05 are resolved and applied: the three programme courses remain independently designed; the 32 baseline transitive edges were removed and necessary foundations restored where required; all six former corequisite declarations are recommended preparation, leaving zero corequisites; CPE-402 requires CPE-201 only; and all six scope-dependent cases were settled. The approved graph has 66 prerequisite edges, zero corequisites, 12 recommended-preparation relationships, no dangling references, cycles or redundant edges. The exact source catalogue SHA is recorded at the top of this report.

**Approval record:** Prompt 8 prerequisite graph and validation report approved by the programme owner on 2026-12-04. Prompt 9 is now unblocked, but has not been started by this approval-recording operation.
