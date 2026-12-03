# Knowledge architecture

**Status:** Approved 2026-12-03 by explicit programme-owner approval.  
**Authority:** `governance/00-academic-framework.md` (approved); `governance/01-curriculum-architecture.md` (approved); `programme/02-streams.md` (approved).  
**Starting-level source:** `sources/clarification.md` (SHA checked 2026-12-03).  
**Scope:** The dependency-aware knowledge architecture for the Computer Engineering programme. It identifies the bodies of knowledge and their prerequisite relationships. It does not name courses, assign course codes, set semesters, allocate weeks or establish a timetable.

---

## 1. Purpose and boundaries

This document answers **what knowledge must exist, what it depends on, and what the learner's recorded starting position is**. It is the subject-matter map from which later curriculum design can derive teachable structures. It is not a list of courses.

The architecture covers all eight mandatory academic domains:

- **MTH** — Mathematics
- **PHY** — Physics
- **CSC** — Computer science
- **EEE** — Electrical and electronic engineering
- **CPE** — Computer engineering
- **SYS** — Systems
- **DES** — Engineering design
- **HUM** — Humanities and communication

All eight domains remain mandatory under the Academic Framework. Their contents may be integrated across the four management streams; a domain is not a stream, and a stream is not a domain.

The knowledge graph includes:
- the mathematical and scientific foundations needed by engineering work;
- the computing, electronic and systems knowledge needed to design, implement and explain computer systems;
- the engineering-design, investigation and communication capabilities required by the framework;
- the supporting quantum and competitive-programming knowledge represented by Q and CP; and
- the language and reading outcomes represented by LANG.

The programme's quantum work remains a **supporting specialisation** under Q, not a second equal-standing specialisation. Its target hardware/software emphasis remains approximately 60/40. Competitive programming supports algorithmic reasoning but does not replace the broader computing and engineering knowledge. These distinctions affect depth and priority, not whether their knowledge dependencies are represented.

## 2. Graph notation and baseline rules

### 2.1 Node identifiers

Each knowledge area has a stable area identifier, such as `MTH-03`. Each subtopic has a child identifier, such as `MTH-03.2`.

- An **area node** groups related knowledge that can later be taught and assessed together or separately.
- A **subtopic node** names a specific body of knowledge within that area.
- A **dependency edge** is written `A → B`: knowledge A must be available before B can be studied to its intended depth.
- In the tables below, `Requires` lists the direct prerequisite node IDs for that subtopic. An empty requirement means no prerequisite within this graph beyond general literacy and basic mathematical reasoning.

A dependency is a knowledge requirement, not an assumed course order or calendar sequence. It must be justified by the concepts used. If a relationship is useful but not essential, it is not a prerequisite edge.

### 2.2 Current-level labels

Each area receives exactly one starting-level label:

| Label | Meaning in this document |
|---|---|
| **mastered** | The learner reports strong, secure command of the area. This is a planning baseline, not an externally verified certification; a later diagnostic may still reveal gaps. |
| **familiar** | The learner reports comfort or basic prior exposure, but full command of the area is not established. |
| **partial** | The learner has begun the area but has not completed its main foundations or coverage. |
| **not studied** | No prior study at the programme's intended degree-level depth is recorded in the available baseline. This does not mean the learner has never encountered the topic at school or informally. |

**Area-level caution:** A label applies to the area as a whole. It does not claim that every listed subtopic has exactly the same depth. The subtopic list and its prerequisites define what remains to be verified.

### 2.3 Baseline evidence and conservative classification

The mathematical baseline is taken from `sources/clarification.md` §7.1:

- Strong algebra and trigonometry.
- Comfortable with the single-variable calculus material identified in the clarification.
- Approximately halfway through the multivariable calculus material identified in the clarification.
- Beginning the introductory linear algebra material identified in the clarification.
- Basic discrete mathematics.
- No probability study reported.
- No differential-equations study reported.

The resulting MTH labels are:

| Area | Current level | Basis |
|---|---|---|
| MTH-01 Algebra and trigonometry | **mastered** | Strong algebra/trigonometry reported. This remains self-reported and should be checked when used as a prerequisite. |
| MTH-02 Functions and mathematical modelling | **familiar** | Basic functional fluency is implicit in the reported calculus background; full coverage is not established. |
| MTH-03 Single-variable calculus | **familiar** | Learner reports comfort with the single-variable calculus material described in the clarification. |
| MTH-04 Multivariable calculus | **partial** | Learner reports being about halfway through the multivariable calculus material. |
| MTH-05 Linear algebra | **partial** | Learner reports being at the beginning of introductory linear algebra. |
| MTH-06 Discrete mathematics and proof | **familiar** | Basic discrete mathematics reported; depth beyond foundations is not established. |
| MTH-07 Probability and statistics | **not studied** | No probability study reported. |
| MTH-08 Differential equations | **not studied** | No differential-equations study reported. |
| MTH-09 Numerical methods and scientific computing | **not studied** | No prior study reported in the clarification. |
| MTH-10 Complex numbers and transform methods | **not studied** | No programme-level baseline reported; prerequisites are made explicit below. |
| MTH-11 Mathematical modelling and optimisation | **not studied** | No prior study reported at the required level. |

For PHY, CSC, EEE, CPE, SYS and DES, the clarification does not provide a systematic degree-level baseline. Their areas are therefore marked **not studied** for programme-planning purposes. This is not a claim that the learner has had no school science, computer use, coding exposure or informal experience. Those experiences must be established against the specific knowledge nodes before any prerequisite is waived.

For HUM, the file establishes an early-A1 German starting point, English development needs, a conditional French trial from beginner level, and an existing reading/literature context. The labels reflect those statements; no formal language proficiency is inferred without evidence.

## 3. Cross-domain dependency overview

The graph is a directed acyclic knowledge structure. Its main dependency pattern is:

1. Mathematical foundations support physics, algorithms, electronics, signals, control, quantum information and engineering analysis.
2. Physics supports circuit theory, electronic devices, measurement and the physical understanding of computing hardware.
3. Computer science foundations support digital-computing work, systems programming, embedded software and system software.
4. Circuit and device knowledge support computer hardware, embedded interfaces, measurement and the control/readout chain relevant to quantum hardware.
5. Digital logic supports processor organisation, hardware description, FPGA work and hardware/software integration.
6. Computer organisation and systems programming support operating systems, low-level interfaces, drivers, concurrency and systems integration.
7. Requirements, design, implementation, verification and trade-off reasoning form the engineering-design chain. Technical communication, argument and research underpin its documentation and evidence.
8. HUM supports every domain through technical explanation, source evaluation, ethical reasoning and communication. Language outcomes remain a distinct LANG branch rather than a prerequisite for mathematical or electronic knowledge.

The detailed edges below specify the direct dependencies. A later graph rendering may visualise these edges, but it must preserve the identifiers and direction used here.

---

## 4. MTH — Mathematics

Mathematics is a mandatory academic domain, not a separate management stream. Its knowledge is studied and assessed within the technical work that needs it, consistent with the approved framework and STR-06.

### MTH-01 — Algebra and trigonometry
**Current level: mastered**  
**Programme role:** Foundation for mathematical reasoning, physical models, circuits, digital systems and algorithm analysis.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-01.1 | Algebraic expressions; equations and inequalities; polynomial manipulation; factorisation; ratios; powers and roots | None within this graph |
| MTH-01.2 | Exponents and logarithms; exponential and logarithmic laws; algebraic manipulation of expressions involving these functions | MTH-01.1 |
| MTH-01.3 | Trigonometric functions; radians; identities; inverse trigonometric functions; periodicity and graphs | MTH-01.1 |
| MTH-01.4 | Coordinate systems; equations of lines and conics; geometric interpretation of equations | MTH-01.1, MTH-01.3 |
| MTH-01.5 | Algebraic manipulation of vectors and scalar quantities at an introductory level | MTH-01.1, MTH-01.3 |

### MTH-02 — Functions and mathematical modelling
**Current level: familiar**  
**Programme role:** Describing input-output relationships, models, rates and transformations.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-02.1 | Function notation; domain, codomain and range; graphs; piecewise functions; inverse and composite functions | MTH-01.1, MTH-01.4 |
| MTH-02.2 | Polynomial, rational, exponential, logarithmic and trigonometric function families; transformations and parameter effects | MTH-02.1, MTH-01.2, MTH-01.3 |
| MTH-02.3 | Parametric and polar descriptions; coordinate transformations; geometric interpretation | MTH-02.1, MTH-01.3, MTH-01.4 |
| MTH-02.4 | Translating a verbal or physical situation into variables, equations, functions, constraints and assumptions | MTH-02.1, MTH-02.2 |

### MTH-03 — Single-variable calculus
**Current level: familiar**  
**Programme role:** Continuous change, accumulation, approximation, physical modelling and later mathematical methods.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-03.1 | Limits; continuity; limiting behaviour; interpretation of a limiting process | MTH-02.1, MTH-02.2 |
| MTH-03.2 | Derivatives; differentiation rules; implicit and parametric differentiation; rates of change; local linear approximation | MTH-03.1, MTH-02.2 |
| MTH-03.3 | Applications of differentiation; extrema; optimisation in one variable; curve behaviour; related rates | MTH-03.2, MTH-02.4 |
| MTH-03.4 | Definite and indefinite integrals; antiderivatives; substitution; integration by parts; numerical meaning of accumulation | MTH-03.1, MTH-03.2 |
| MTH-03.5 | Applications of integration; area, volume, work, average values and accumulation models | MTH-03.4, MTH-02.4 |
| MTH-03.6 | Sequences and infinite series; convergence; standard convergence tests; power series and Taylor approximations | MTH-03.1, MTH-03.2 |
| MTH-03.7 | Improper integrals; convergence and approximation of unbounded or infinite-domain integrals | MTH-03.4, MTH-03.6 |

### MTH-04 — Multivariable calculus and vector calculus
**Current level: partial**  
**Programme role:** Multivariable physical models, fields, electromagnetism, optimisation and continuous systems.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-04.1 | Geometry of two- and three-dimensional space; vector-valued functions; surfaces and coordinate systems | MTH-01.5, MTH-02.3, MTH-05.1 |
| MTH-04.2 | Partial derivatives; total differentials; gradients; directional derivatives; multivariable chain rule | MTH-04.1, MTH-03.2 |
| MTH-04.3 | Local extrema and constrained optimisation; Hessian ideas; Lagrange multipliers | MTH-04.2, MTH-03.3, MTH-05.2 |
| MTH-04.4 | Double and triple integrals; changing order; coordinate changes and Jacobians | MTH-04.1, MTH-04.2, MTH-03.4 |
| MTH-04.5 | Vector fields; line and surface integrals; divergence and curl; Green, Stokes and divergence theorems | MTH-04.2, MTH-04.4, MTH-05.1 |

### MTH-05 — Linear algebra
**Current level: partial**  
**Programme role:** Vectors, transformations, systems, numerical computation, computer graphics, signals and quantum information.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-05.1 | Vectors; matrices; matrix operations; systems of linear equations; Gaussian elimination | MTH-01.1, MTH-01.5 |
| MTH-05.2 | Rank; linear independence; span; subspaces; basis and dimension | MTH-05.1, MTH-06.1 |
| MTH-05.3 | Linear transformations; matrix representations; composition; kernel and image | MTH-05.1, MTH-05.2 |
| MTH-05.4 | Determinants; invertibility; eigenvalues and eigenvectors; characteristic polynomials | MTH-05.1, MTH-05.2 |
| MTH-05.5 | Inner products; orthogonality; projections; least squares; orthogonal bases | MTH-05.1, MTH-05.2 |
| MTH-05.6 | Diagonalisation; change of basis; matrix powers; linear dynamical systems | MTH-05.3, MTH-05.4 |
| MTH-05.7 | Complex vector spaces and matrices; Hermitian and unitary matrices; tensor products at the level needed for quantum information | MTH-05.1, MTH-05.3, MTH-10.1 |

### MTH-06 — Discrete mathematics, logic and proof
**Current level: familiar**  
**Programme role:** Mathematical foundations for algorithms, formal reasoning, digital logic and computation.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-06.1 | Propositional logic; predicates and quantifiers; truth tables; logical equivalence; Boolean reasoning | MTH-01.1 |
| MTH-06.2 | Sets; relations; functions; equivalence relations; partial orders; mappings and cardinality | MTH-06.1 |
| MTH-06.3 | Direct proof; contradiction; contrapositive; mathematical induction; invariants and counterexamples | MTH-06.1, MTH-06.2 |
| MTH-06.4 | Counting principles; permutations and combinations; binomial coefficients; recurrence relations | MTH-06.2, MTH-06.3 |
| MTH-06.5 | Graphs; trees; paths; connectivity; cycles; directed graphs; trees and spanning structures | MTH-06.2, MTH-06.3, MTH-06.4 |
| MTH-06.6 | Modular arithmetic; divisibility; greatest common divisors; elementary number theory | MTH-01.1, MTH-06.3 |
| MTH-06.7 | Recurrences and recursive definitions; asymptotic growth comparisons; elementary combinatorial arguments | MTH-06.3, MTH-06.4 |

### MTH-07 — Probability and statistics
**Current level: not studied**  
**Programme role:** Random processes, data interpretation, uncertainty, algorithm analysis, reliability, noise and quantum measurement.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-07.1 | Probability spaces; events; axioms; counting-based probability | MTH-06.2, MTH-06.4 |
| MTH-07.2 | Conditional probability; independence; Bayes' theorem; law of total probability | MTH-07.1 |
| MTH-07.3 | Discrete and continuous random variables; probability distributions; cumulative distribution functions | MTH-07.1, MTH-03.1 |
| MTH-07.4 | Expectation; variance; covariance; moments; common discrete and continuous distributions | MTH-07.3, MTH-03.4 |
| MTH-07.5 | Joint distributions; conditional distributions; sums of random variables; independence in multivariable settings | MTH-07.2, MTH-07.3, MTH-07.4 |
| MTH-07.6 | Sampling; descriptive statistics; estimation; confidence intervals; hypothesis testing; regression | MTH-07.4, MTH-07.5, MTH-05.5 |
| MTH-07.7 | Limit theorems; probabilistic modelling; uncertainty and noise interpretation | MTH-07.4, MTH-07.5, MTH-07.6 |

### MTH-08 — Differential equations and dynamical systems
**Current level: not studied**  
**Programme role:** Modelling changing physical and engineered systems, circuits, signals and control.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-08.1 | First-order ordinary differential equations; separable and linear equations; initial-value problems | MTH-03.2, MTH-03.4 |
| MTH-08.2 | Higher-order linear differential equations; characteristic equations; forced and natural response | MTH-08.1, MTH-03.2 |
| MTH-08.3 | Coupled systems of differential equations; matrix formulation; state-space representation | MTH-08.2, MTH-05.1, MTH-05.3 |
| MTH-08.4 | Equilibria; qualitative behaviour; stability; phase-plane reasoning | MTH-08.1, MTH-08.3, MTH-05.4 |
| MTH-08.5 | Laplace transforms and their use in solving linear differential equations and analysing systems | MTH-03.6, MTH-08.1, MTH-10.1 |
| MTH-08.6 | Numerical solution of ordinary differential equations; step size and stability considerations | MTH-08.1, MTH-09.1, MTH-09.5 |

### MTH-09 — Numerical methods and scientific computing
**Current level: not studied**  
**Programme role:** Reliable computational solutions when exact analytical methods are unavailable or impractical.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-09.1 | Floating-point representation; rounding; truncation; numerical error; stability and conditioning | MTH-01.1, MTH-05.1 |
| MTH-09.2 | Root-finding methods; bracketing; Newton-type methods; convergence and stopping criteria | MTH-03.2, MTH-09.1 |
| MTH-09.3 | Numerical linear algebra; direct and iterative solution of linear systems; conditioning and residuals | MTH-05.1, MTH-05.4, MTH-09.1 |
| MTH-09.4 | Interpolation; approximation; numerical differentiation and integration; error estimation | MTH-03.2, MTH-03.4, MTH-09.1 |
| MTH-09.5 | Numerical methods for differential equations; stability, convergence and error control | MTH-08.1, MTH-09.1 |
| MTH-09.6 | Scientific computation; algorithm selection; verification of numerical results; reproducible computational experiments | MTH-09.1, MTH-09.2, MTH-09.3, MTH-09.4, MTH-09.5, CSC-01.2 |

### MTH-10 — Complex numbers and transform methods
**Current level: not studied**  
**Programme role:** AC circuit analysis, signals, systems and quantum mathematics.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-10.1 | Complex arithmetic; Cartesian and polar forms; modulus and argument; complex conjugates; Euler's formula | MTH-01.2, MTH-01.3 |
| MTH-10.2 | Complex exponentials; phasors; frequency-domain representation | MTH-10.1, MTH-03.2 |
| MTH-10.3 | Fourier series and Fourier transform concepts; frequency representation and interpretation | MTH-03.6, MTH-10.1 |
| MTH-10.4 | Laplace-transform properties and inverse transforms; transfer-function algebra | MTH-10.1, MTH-08.5 |
| MTH-10.5 | Complex vector and matrix operations used in signal and quantum models | MTH-05.7, MTH-10.1 |

### MTH-11 — Mathematical modelling and optimisation
**Current level: not studied**  
**Programme role:** Selecting, analysing and validating mathematical models and making justified design choices.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| MTH-11.1 | Model formulation; variables, parameters, constraints, assumptions, units and dimensional consistency | MTH-02.4, MTH-03.2 |
| MTH-11.2 | Unconstrained and constrained optimisation; objective functions; feasible regions; local/global optima | MTH-03.3, MTH-04.3, MTH-05.5 |
| MTH-11.3 | Discrete and combinatorial optimisation; objective/constraint formulations; trade-offs | MTH-06.4, MTH-06.5, MTH-11.1 |
| MTH-11.4 | Sensitivity analysis; model validation; uncertainty and limitations | MTH-07.4, MTH-09.1, MTH-11.1 |

---

## 5. PHY — Physics

Physics supplies the causal models used to explain and quantitatively predict physical behaviour. It is a mandatory domain and a foundation for electronics, measurement, embedded hardware and the physical side of Q.

### PHY-01 — Mechanics
**Current level: not studied**  
**Programme role:** Motion, forces, energy, momentum, rotation, oscillation and physical modelling.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-01.1 | Units and dimensions; vectors; position, displacement, velocity and acceleration; one- and multi-dimensional kinematics | MTH-01.1, MTH-01.3, MTH-02.1 |
| PHY-01.2 | Newton's laws; free-body diagrams; forces; friction; equilibrium and constrained motion | PHY-01.1, MTH-01.5 |
| PHY-01.3 | Work; kinetic and potential energy; power; conservation laws | PHY-01.2, MTH-03.4 |
| PHY-01.4 | Linear momentum; impulse; collisions; conservation of momentum | PHY-01.2, PHY-01.3 |
| PHY-01.5 | Rotational kinematics and dynamics; torque; angular momentum; moment of inertia | PHY-01.1, PHY-01.2, MTH-01.5 |
| PHY-01.6 | Oscillations; simple harmonic motion; damping and resonance foundations | PHY-01.2, PHY-01.3, MTH-08.1 |

### PHY-02 — Electricity and magnetism
**Current level: not studied**  
**Programme role:** Electric and magnetic fields, charge, potential, current, induction and field-based physical explanations.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-02.1 | Electric charge; Coulomb interaction; electric field; field superposition | MTH-01.5, PHY-01.1 |
| PHY-02.2 | Electric potential and potential energy; voltage; capacitance; conductors and dielectrics | PHY-02.1, MTH-03.4 |
| PHY-02.3 | Current; resistance; simple DC circuits; conservation of charge and energy in circuits | PHY-02.2, MTH-01.1 |
| PHY-02.4 | Magnetic fields; magnetic force; field sources; motion of charges in magnetic fields | PHY-02.1, PHY-01.2, MTH-01.5 |
| PHY-02.5 | Electromagnetic induction; Faraday and Lenz laws; inductance; energy storage in fields | PHY-02.2, PHY-02.4, MTH-03.2 |
| PHY-02.6 | Maxwell-equation concepts; electromagnetic waves; field relationships and boundary ideas at introductory engineering depth | PHY-02.1, PHY-02.2, PHY-02.3, PHY-02.4, PHY-02.5, MTH-04.5 |

### PHY-03 — Waves and optics
**Current level: not studied**  
**Programme role:** Oscillatory behaviour, wave propagation, optics, interference and the physical basis of signal phenomena.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-03.1 | Wave descriptions; amplitude, wavelength, frequency, phase and propagation | PHY-01.6, MTH-01.3 |
| PHY-03.2 | Superposition; interference; standing waves; resonance | PHY-03.1 |
| PHY-03.3 | Reflection and refraction; geometrical optics; lenses and imaging | PHY-03.1, MTH-01.3 |
| PHY-03.4 | Diffraction; polarisation; wave optics; limits of geometrical optics | PHY-03.2, PHY-03.3 |
| PHY-03.5 | Electromagnetic spectrum; propagation and energy of electromagnetic radiation | PHY-02.6, PHY-03.1 |

### PHY-04 — Thermal physics and thermodynamics
**Current level: not studied**  
**Programme role:** Thermal behaviour, energy transfer, thermodynamic limits and physical foundations relevant to devices.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-04.1 | Temperature; heat; internal energy; heat capacity; thermal expansion | PHY-01.3 |
| PHY-04.2 | Conduction, convection and radiation; thermal resistance and heat transfer | PHY-04.1, PHY-03.5 |
| PHY-04.3 | First and second laws; entropy; thermodynamic processes and energy limits | PHY-04.1, MTH-03.4 |
| PHY-04.4 | Kinetic theory; microscopic interpretation of temperature and pressure; statistical foundations | PHY-04.1, MTH-07.1, MTH-07.4 |

### PHY-05 — Modern physics and quantum foundations
**Current level: not studied**  
**Programme role:** Physical foundations for quantum information, semiconductor behaviour and the limits of classical models. This area supports Q; it does not imply fabrication of advanced quantum processors.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-05.1 | Failure of classical models; photons; quantised energy; photoelectric effect | PHY-03.4, PHY-03.5, MTH-03.2 |
| PHY-05.2 | Atomic structure; energy levels; spectra; transitions and emission/absorption | PHY-05.1, PHY-02.1 |
| PHY-05.3 | Wave-particle duality; matter waves; uncertainty concepts; introductory quantum postulates | PHY-05.1, PHY-05.2, MTH-05.1 |
| PHY-05.4 | Qubits as physical two-state systems; state preparation; coherent control; measurement and probabilities | PHY-05.3, MTH-05.7, MTH-07.1 |
| PHY-05.5 | Decoherence; noise; relaxation and dephasing; measurement disturbance and practical limitations | PHY-05.4, MTH-07.2, MTH-07.7 |
| PHY-05.6 | Quantum information hardware principles; physical implementation constraints and documented platform characteristics | PHY-05.4, PHY-05.5, EEE-02.4, EEE-03.4 |

### PHY-06 — Solid-state and semiconductor physics
**Current level: not studied**  
**Programme role:** Physical explanation of semiconductor devices, transistors, memory and electronic switching.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| PHY-06.1 | Crystal structure; bonding; energy bands; conductors, insulators and semiconductors | PHY-05.2, PHY-04.4 |
| PHY-06.2 | Charge carriers; electrons and holes; doping; carrier concentration and transport | PHY-06.1, PHY-02.1 |
| PHY-06.3 | PN junctions; depletion regions; diode behaviour; rectification and switching principles | PHY-06.2, PHY-02.2 |
| PHY-06.4 | BJT and MOSFET operation; field effect; transistor regions; switching and amplification principles | PHY-06.2, PHY-06.3, PHY-02.4 |
| PHY-06.5 | Semiconductor memory and integrated-device foundations; process and physical limits at conceptual level | PHY-06.1, PHY-06.2, PHY-06.3, PHY-06.4 |

---

## 6. CSC — Computer science

Computer science supplies computation, programming, data structures, algorithms, theoretical limits and software construction. It supports CE, CP, systems programming and the computational side of Q.

### CSC-01 — Programming and computational thinking
**Current level: not studied**  
**Programme role:** Expressing precise procedures as correct, testable programs.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-01.1 | Computational models; values, types, variables, expressions, operators and evaluation | MTH-01.1, MTH-06.1 |
| CSC-01.2 | Control flow; functions; decomposition; parameter passing; scope; abstraction and modularity | CSC-01.1 |
| CSC-01.3 | Collections and structured data; iteration; recursion; input/output; error handling | CSC-01.2, MTH-06.3 |
| CSC-01.4 | Program behaviour; state; invariants; tracing; termination and basic correctness reasoning | CSC-01.2, MTH-06.3 |
| CSC-01.5 | Programming-language paradigms and semantics at introductory level; compilation and interpretation concepts | CSC-01.1, CSC-01.2 |

### CSC-02 — Data structures and representation
**Current level: not studied**  
**Programme role:** Choosing and implementing representations that support correct and efficient computation.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-02.1 | Abstract data types; arrays; linked structures; stacks; queues; deques | CSC-01.2, CSC-01.3 |
| CSC-02.2 | Trees; binary search trees; balanced-tree concepts; heaps and priority queues | CSC-02.1, MTH-06.5 |
| CSC-02.3 | Hash tables; hashing; collision handling; sets and maps | CSC-02.1, MTH-06.4 |
| CSC-02.4 | Graph representations; graph traversal; directed and weighted graph structures | CSC-02.1, MTH-06.5 |
| CSC-02.5 | Data representation trade-offs; time and space costs; choosing a structure for a workload | CSC-02.1, CSC-02.2, CSC-02.3, CSC-02.4, CSC-03.1 |

### CSC-03 — Algorithms, correctness and complexity
**Current level: not studied**  
**Programme role:** Designing algorithms, proving correctness and analysing computational cost.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-03.1 | Algorithm specification; asymptotic notation; time and space complexity; worst, average and best cases | CSC-01.4, MTH-06.3, MTH-06.7 |
| CSC-03.2 | Searching and sorting; comparison models; correctness and complexity analysis | CSC-02.1, CSC-03.1 |
| CSC-03.3 | Divide and conquer; recursion analysis; greedy methods; proof of choice and correctness | CSC-01.3, CSC-03.1, MTH-06.3 |
| CSC-03.4 | Dynamic programming; recurrence construction; memoisation and tabulation; state design | CSC-03.1, CSC-03.3, MTH-06.4 |
| CSC-03.5 | Graph algorithms; traversal; shortest paths; spanning trees; connectivity and components | CSC-02.4, CSC-03.1, MTH-06.5 |
| CSC-03.6 | Number-theoretic and combinatorial algorithms; modular arithmetic; counting; elementary primality concepts | MTH-06.4, MTH-06.6, CSC-03.1 |
| CSC-03.7 | Complexity classes and intractability; reductions and limits of efficient computation at introductory depth | CSC-03.1, CSC-04.4 |

### CSC-04 — Computation theory and formal languages
**Current level: not studied**  
**Programme role:** Understanding formal models of computation, language recognition and fundamental limits.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-04.1 | Formal alphabets, strings, languages, grammars and language operations | MTH-06.1, MTH-06.2 |
| CSC-04.2 | Finite-state machines; deterministic and nondeterministic automata; regular expressions and regular languages | CSC-04.1, MTH-06.3 |
| CSC-04.3 | Context-free grammars; parse trees; pushdown automata; basic parsing | CSC-04.2, CSC-01.2 |
| CSC-04.4 | Turing-machine model; decidability; recognisability; computability limits | CSC-04.1, CSC-04.2, MTH-06.3 |
| CSC-04.5 | Relationship between formal language classes and computational models; introductory complexity consequences | CSC-04.2, CSC-04.3, CSC-04.4, CSC-03.7 |

### CSC-05 — Software construction, testing and maintenance
**Current level: not studied**  
**Programme role:** Building software that can be understood, tested, reproduced, debugged and maintained.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-05.1 | Modular design; interfaces; abstraction boundaries; maintainable code organisation | CSC-01.2 |
| CSC-05.2 | Version control; build systems; compilation units; linking; dependency management and reproducible builds | CSC-05.1, CSC-01.5 |
| CSC-05.3 | Test design; unit, integration and system tests; assertions; test data and coverage limitations | CSC-01.4, CSC-05.1 |
| CSC-05.4 | Debugging; fault isolation; tracing; instrumentation; static and dynamic analysis | CSC-05.2, CSC-05.3 |
| CSC-05.5 | Software documentation; API contracts; review; maintenance and technical debt | CSC-05.1, CSC-05.2, CSC-05.3, CSC-05.4 |

### CSC-06 — Data representation and translation
**Current level: not studied**  
**Programme role:** Understanding how programs and data are represented and transformed into executable machine behaviour.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CSC-06.1 | Binary and hexadecimal representation; signed and unsigned integers; character and data encodings | MTH-01.1, MTH-06.6 |
| CSC-06.2 | Floating-point representation; precision; overflow and representation limits | CSC-06.1, MTH-09.1 |
| CSC-06.3 | Source-to-machine translation; assembly; object files; linking and loading concepts | CSC-01.5, CSC-06.1, CPE-02.2 |
| CSC-06.4 | Compiler stages; lexical and syntax analysis; intermediate representations; code generation concepts | CSC-04.2, CSC-04.3, CSC-06.3 |

---

## 7. EEE — Electrical and electronic engineering

EEE supplies the circuit, device, signal, measurement and control knowledge needed to understand and engineer real electronic systems. It also supports Q's hardware emphasis through electronics, control and readout chains.

### EEE-01 — Circuit theory and analysis
**Current level: not studied**  
**Programme role:** Quantitative analysis of low-voltage electrical networks and dynamic circuit behaviour.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| EEE-01.1 | Voltage, current, charge, resistance, capacitance, inductance, power and energy; units and conventions | PHY-02.2, PHY-02.3, MTH-01.1 |
| EEE-01.2 | Ohm's law; Kirchhoff's current and voltage laws; series/parallel networks; node and mesh methods | EEE-01.1, MTH-01.1 |
| EEE-01.3 | Network theorems; source transformations; Thévenin and Norton equivalents; superposition | EEE-01.2 |
| EEE-01.4 | Capacitor and inductor behaviour; RC, RL and RLC transient response; time constants | EEE-01.1, EEE-01.2, MTH-08.1 |
| EEE-01.5 | Sinusoidal steady state; impedance; phasors; AC power; frequency response foundations | EEE-01.2, MTH-10.1, MTH-10.2 |
| EEE-01.6 | Circuit modelling; assumptions; loading; tolerances; interpretation of circuit behaviour | EEE-01.1, EEE-01.2, EEE-01.3, EEE-01.4, EEE-01.5, MTH-11.1 |

### EEE-02 — Electronic devices and circuits
**Current level: not studied**  
**Programme role:** Understanding and using semiconductor devices in analogue and switching circuits.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| EEE-02.1 | Diodes; rectifiers; clamping and protection; non-ideal device behaviour | PHY-06.3, EEE-01.2 |
| EEE-02.2 | BJT operation; biasing; switching and small-signal concepts | PHY-06.4, EEE-01.2 |
| EEE-02.3 | MOSFET operation; regions; switching; gate drive and loading | PHY-06.4, EEE-01.2 |
| EEE-02.4 | Amplifiers; gain; operating point; feedback concepts; frequency response and limitations | EEE-02.2, EEE-02.3, EEE-01.5 |
| EEE-02.5 | Logic-level interfacing; transistor switching; pull-ups/pull-downs; level compatibility and protection | EEE-02.3, CPE-01.3 |
| EEE-02.6 | Power, thermal limits and device selection at low-voltage educational scale | PHY-04.2, PHY-06.4, EEE-01.1 |

### EEE-03 — Signals and systems
**Current level: not studied**  
**Programme role:** Analysing continuous and discrete signals, system response, filtering and signal behaviour.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| EEE-03.1 | Signal descriptions; continuous/discrete time; amplitude, phase, frequency and energy/power signals | MTH-03.2, PHY-03.1 |
| EEE-03.2 | Linear time-invariant systems; impulse response; convolution; superposition | EEE-03.1, MTH-03.4 |
| EEE-03.3 | Differential-equation models; natural and forced response; stability concepts | EEE-03.2, MTH-08.1, MTH-08.2 |
| EEE-03.4 | Fourier analysis; frequency spectrum; filtering; bandwidth and frequency response | EEE-03.1, EEE-03.2, MTH-10.3 |
| EEE-03.5 | Sampling; aliasing; quantisation; reconstruction; analogue-to-digital and digital-to-analogue concepts | EEE-03.4, MTH-07.1, MTH-09.1 |
| EEE-03.6 | Noise and stochastic signals; signal-to-noise ratio; noise effects in measurement and communication | EEE-03.4, MTH-07.4, MTH-07.7 |

### EEE-04 — Instrumentation and measurement
**Current level: not studied**  
**Programme role:** Planning, conducting and interpreting safe measurements, with uncertainty and limitations.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| EEE-04.1 | Measurement principles; instrument ranges; resolution; accuracy; precision; calibration | EEE-01.1, MTH-01.1 |
| EEE-04.2 | Multimeter, oscilloscope, probes and function generator principles; loading and bandwidth limitations | EEE-01.2, EEE-03.1 |
| EEE-04.3 | Sensor principles; transducers; signal conditioning; analogue front ends | EEE-02.4, EEE-03.1 |
| EEE-04.4 | Data acquisition; sampling; digitisation; logging and measurement records | EEE-03.5, EEE-04.1 |
| EEE-04.5 | Measurement uncertainty; random and systematic error; significant figures; uncertainty propagation | MTH-07.4, MTH-07.6, EEE-04.1 |
| EEE-04.6 | Experimental method; repeatability; comparison of measurement with prediction; evidence limits | PHY-01.1, PHY-02.1, EEE-04.1, EEE-04.2, EEE-04.3, EEE-04.4, EEE-04.5, DES-03.1 |

### EEE-05 — Control systems foundations
**Current level: not studied**  
**Programme role:** Understanding feedback, stability, dynamic response and control of physical systems.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| EEE-05.1 | System models; feedback; open- and closed-loop behaviour; block diagrams | EEE-03.2, MTH-08.1 |
| EEE-05.2 | Transfer functions; poles and zeros; transient and steady-state response | EEE-05.1, MTH-08.5, MTH-10.4 |
| EEE-05.3 | Stability concepts; root locations; frequency-response and gain/phase margin foundations | EEE-05.2, MTH-05.4 |
| EEE-05.4 | Basic controller design; proportional, integral and derivative actions; controller limitations | EEE-05.2, EEE-05.3 |
| EEE-05.5 | Sensors, actuators and digital control loops; sampling and implementation effects | EEE-04.3, EEE-03.5, CPE-04.3 |

---

## 8. CPE — Computer engineering

CPE is the central engineering domain for digital logic, computer organisation, embedded systems, programmable logic and integration across hardware/software boundaries.

### CPE-01 — Digital logic and digital systems
**Current level: not studied**  
**Programme role:** Designing and verifying combinational and sequential digital systems.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CPE-01.1 | Binary and hexadecimal numbers; signed representation; Boolean variables and logic operations | CSC-06.1, MTH-06.1 |
| CPE-01.2 | Boolean algebra; canonical forms; truth tables; minimisation and logic equivalence | CPE-01.1, MTH-06.1 |
| CPE-01.3 | Logic gates; combinational circuits; arithmetic circuits; decoders, multiplexers and comparators | CPE-01.2 |
| CPE-01.4 | Latches and flip-flops; registers; counters; sequential circuit design | CPE-01.3 |
| CPE-01.5 | Finite-state machines; state encoding; control logic; timing and state transition reasoning | CPE-01.4, MTH-06.3 |
| CPE-01.6 | Propagation delay; setup and hold; clocking; hazards; synchronous design constraints | CPE-01.3, CPE-01.4 |

### CPE-02 — Computer organisation and architecture
**Current level: not studied**  
**Programme role:** Explaining and building a processor and its instruction-execution and memory systems.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CPE-02.1 | Computer abstraction layers; stored-program concept; data and instruction representation | CSC-06.1, CPE-01.1 |
| CPE-02.2 | Instruction sets; assembly language; registers; addressing modes; instruction formats | CPE-02.1, CSC-01.2 |
| CPE-02.3 | Datapath; ALU; register file; control unit; instruction cycle and execution | CPE-01.3, CPE-01.4, CPE-02.2 |
| CPE-02.4 | Processor implementation; single/multi-cycle control; microarchitecture; exceptions and interrupts | CPE-02.3, CPE-01.5 |
| CPE-02.5 | Memory organisation; SRAM/DRAM principles; memory hierarchy; cache concepts and locality | CPE-02.1, CPE-02.3, PHY-06.5 |
| CPE-02.6 | Buses; input/output organisation; memory-mapped I/O; peripheral communication | CPE-02.3, CPE-02.4, EEE-01.2 |
| CPE-02.7 | Pipelining; hazards; performance measures; architectural trade-offs | CPE-02.3, CPE-02.4, CSC-03.1 |

### CPE-03 — Hardware description, verification and FPGA
**Current level: not studied**  
**Programme role:** Describing, simulating, verifying and implementing digital hardware.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CPE-03.1 | Hardware description concepts; synthesizable combinational and sequential Verilog | CPE-01.3, CPE-01.4, CPE-01.5 |
| CPE-03.2 | Testbench design; test vectors; assertions; waveform interpretation; simulation semantics | CPE-03.1, CSC-05.3 |
| CPE-03.3 | Synthesis; logic mapping; constraints; timing analysis; resource use | CPE-03.1, CPE-03.2, CPE-01.6 |
| CPE-03.4 | FPGA architecture; programmable logic; pins and I/O; clocking and configuration | CPE-03.3, CPE-01.6 |
| CPE-03.5 | Physical implementation validation; comparison of simulation, synthesis and hardware behaviour | CPE-03.2, CPE-03.3, CPE-03.4, EEE-04.2 |

### CPE-04 — Embedded systems
**Current level: not studied**  
**Programme role:** Building firmware that interacts with real hardware under timing, memory, power and interface constraints.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CPE-04.1 | Microcontroller architecture; CPU, memory, clock, reset and peripheral organisation | CPE-02.3, CPE-02.5 |
| CPE-04.2 | C for embedded work; memory-mapped registers; pointers; bit operations; build and flash workflow | CSC-01.2, CSC-06.1, SYS-01.1, CPE-04.1 |
| CPE-04.3 | GPIO; timers; counters; interrupts; polling; latency and timing behaviour | CPE-04.1, CPE-04.2, CPE-01.6 |
| CPE-04.4 | PWM; ADC and DAC; sensors; actuator interfaces; signal conditioning | CPE-04.3, EEE-02.5, EEE-04.3 |
| CPE-04.5 | UART, SPI and I²C; serial protocols; bus timing; interface debugging | CPE-02.6, CPE-04.3, EEE-01.2 |
| CPE-04.6 | Firmware architecture; state machines; resource limits; real-time constraints; watchdogs and fault handling | CPE-04.2, CPE-04.3, CPE-04.4, CPE-04.5, MTH-08.4 |
| CPE-04.7 | Reproducible firmware build, flashing, debugging and hardware validation | CPE-04.1, CPE-04.2, CPE-04.3, CPE-04.4, CPE-04.5, CPE-04.6, EEE-04.2, CSC-05.4 |

### CPE-05 — Hardware/software integration
**Current level: not studied**  
**Programme role:** Connecting digital hardware, processor architecture, embedded firmware and system software into a coherent working system.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| CPE-05.1 | Interface contracts; registers; buses; interrupts; data movement and hardware/software boundaries | CPE-02.6, CPE-04.3, SYS-01.3 |
| CPE-05.2 | Co-design; allocation of behaviour to hardware or software; resource and performance trade-offs | CPE-02.7, CPE-03.3, CPE-04.6, MTH-11.2 |
| CPE-05.3 | End-to-end integration; system testing; fault isolation across layers | CPE-05.1, CPE-05.2, SYS-06.1, DES-03.2 |
| CPE-05.4 | Architecture documentation; reproducible builds; evidence of correctness and measured behaviour | CPE-05.3, DES-05.2, HUM-01.1 |

---

## 9. SYS — Systems

SYS concerns the software and operational systems surrounding processors: low-level software, operating systems, concurrency, networks, performance, security and the hardware/software interface.

### SYS-01 — Systems programming and machine interface
**Current level: not studied**  
**Programme role:** Writing software that directly interacts with memory, machine representation, operating-system services and processes.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-01.1 | C language for systems work; pointers; arrays; structures; dynamic allocation; object lifetime | CSC-01.2, CSC-06.1 |
| SYS-01.2 | Memory layout; stack and heap; address spaces; alignment; representation and undefined behaviour concepts | SYS-01.1, CPE-02.1 |
| SYS-01.3 | Compilation, assembly, linking and loading; ABI concepts; calling conventions | CSC-06.3, CPE-02.2, SYS-01.2 |
| SYS-01.4 | Processes; files; file descriptors; system calls; command-line interfaces and process environment | SYS-01.3, CPE-02.6 |
| SYS-01.5 | Debugging and memory diagnostics; sanitizers; tracing; fault isolation in low-level programs | SYS-01.1, SYS-01.2, SYS-01.3, SYS-01.4, CSC-05.4 |

### SYS-02 — Operating systems
**Current level: not studied**  
**Programme role:** Explaining how operating systems manage execution, memory, storage, devices and protection.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-02.1 | OS structure; kernel/user mode; system calls; interrupts and exceptions | SYS-01.3, SYS-01.4, CPE-02.4 |
| SYS-02.2 | Processes and threads; context switching; scheduling and process states | SYS-02.1, CPE-02.3 |
| SYS-02.3 | Virtual memory; address translation; paging; allocation and memory protection | SYS-02.1, SYS-01.2, CPE-02.5 |
| SYS-02.4 | File systems; storage abstractions; metadata; permissions and persistence | SYS-02.1, SYS-01.4 |
| SYS-02.5 | Device drivers; I/O subsystems; buffering; DMA; peripheral abstractions | SYS-02.1, CPE-02.6, CPE-04.5 |
| SYS-02.6 | OS design trade-offs; isolation; reliability; resource management and system behaviour | SYS-02.2, SYS-02.3, SYS-02.4, SYS-02.5, DES-04.1 |

### SYS-03 — Concurrency and parallel systems
**Current level: not studied**  
**Programme role:** Reasoning about concurrent execution, synchronisation and parallel hardware/software behaviour.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-03.1 | Concurrent processes and threads; interleavings; shared state and race conditions | SYS-02.2, MTH-06.3 |
| SYS-03.2 | Mutual exclusion; locks; semaphores; condition variables; atomic operations | SYS-03.1, CPE-02.3 |
| SYS-03.3 | Deadlock; starvation; livelock; resource ordering and recovery | SYS-03.1, SYS-03.2 |
| SYS-03.4 | Memory consistency; cache coherence concepts; ordering and visibility | SYS-03.2, CPE-02.5, CPE-02.7 |
| SYS-03.5 | Parallel execution models; speedup; scalability; performance limits and contention | SYS-03.1, SYS-03.4, MTH-07.4 |

### SYS-04 — Computer networks and protocols
**Current level: not studied**  
**Programme role:** Understanding layered communication, protocols, network programming and system-level network behaviour.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-04.1 | Communication fundamentals; framing; addressing; error detection; link-layer concepts | CSC-06.1, MTH-06.1 |
| SYS-04.2 | Internet protocol; addressing; subnetting; routing; packet forwarding | SYS-04.1, MTH-06.2 |
| SYS-04.3 | Transport protocols; ports; reliability; flow and congestion control; TCP and UDP concepts | SYS-04.2, CSC-03.1 |
| SYS-04.4 | Application protocols; DNS; HTTP; client/server architecture; protocol semantics | SYS-04.3, SYS-01.4 |
| SYS-04.5 | Sockets; network programming; debugging and packet-level observation | SYS-04.3, SYS-04.4, SYS-01.1 |
| SYS-04.6 | Wireless and local networking principles; network performance, loss, latency and reliability | SYS-04.1, SYS-04.2, SYS-04.3, MTH-07.4 |

### SYS-05 — Performance, reliability and resource behaviour
**Current level: not studied**  
**Programme role:** Analysing how computing systems use time, memory, storage, energy and communication resources.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-05.1 | Performance metrics; latency, throughput, utilisation and bottlenecks | CSC-03.1, CPE-02.7 |
| SYS-05.2 | Cache and memory behaviour; locality; bandwidth; storage and I/O performance | CPE-02.5, SYS-02.3 |
| SYS-05.3 | Benchmarking; profiling; measurement design; experimental confounders | SYS-05.1, EEE-04.1, MTH-07.6 |
| SYS-05.4 | Reliability; fault models; availability; redundancy; error detection and recovery | SYS-02.6, MTH-07.1, MTH-07.4 |
| SYS-05.5 | Energy and power behaviour; resource constraints; performance/power trade-offs | EEE-01.1, EEE-02.6, CPE-04.6, SYS-05.1 |

### SYS-06 — Secure and dependable computing systems
**Current level: not studied**  
**Programme role:** Understanding foundational security and trust requirements in software, processors, embedded systems and networks. This is foundational engineering literacy, not a claim of specialist security expertise.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| SYS-06.1 | Threats, assets, attack surfaces; trust boundaries; basic threat modelling | SYS-01.4, SYS-02.1, SYS-04.1 |
| SYS-06.2 | Authentication; authorisation; access control; privilege separation | SYS-02.1, SYS-02.4, SYS-06.1 |
| SYS-06.3 | Memory safety; input validation; common software failure and vulnerability classes | SYS-01.1, SYS-01.2, CSC-05.3 |
| SYS-06.4 | Cryptographic purpose and primitives; hashing, signatures and encryption concepts; correct use of established libraries | MTH-06.6, SYS-06.1 |
| SYS-06.5 | Secure boot and firmware update concepts; device identity; update integrity and recovery | CPE-04.1, CPE-05.1, SYS-06.2, SYS-06.4 |
| SYS-06.6 | Network and system defence principles; secure configuration; monitoring; incident and recovery concepts | SYS-04.5, SYS-06.2, SYS-06.3 |

---

## 10. DES — Engineering design

DES develops the ability to convert a need into a defensible, testable and evaluated engineering result. It is not a separate artefact-only activity: it connects requirements, knowledge, implementation, evidence and communication.

### DES-01 — Requirements and specification
**Current level: not studied**  
**Programme role:** Translating a problem or need into verifiable engineering requirements.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| DES-01.1 | Problem framing; stakeholder and user needs; operating context; system boundary | HUM-02.1, HUM-03.1 |
| DES-01.2 | Functional and non-functional requirements; measurable acceptance criteria; constraints | DES-01.1, HUM-02.2 |
| DES-01.3 | Requirements traceability; assumptions; priorities; change and scope control | DES-01.2, HUM-01.2 |
| DES-01.4 | Verification versus validation; requirement completeness and testability | DES-01.2, CSC-05.3 |

### DES-02 — Engineering design method and system architecture
**Current level: not studied**  
**Programme role:** Decomposing a design problem and choosing a coherent system structure.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| DES-02.1 | Functional decomposition; interfaces; abstraction; system boundaries and architecture views | DES-01.2, MTH-02.4 |
| DES-02.2 | Alternative generation; concept selection; design rationale and constraints | DES-02.1, MTH-11.1 |
| DES-02.3 | Component selection; interface compatibility; integration architecture | DES-02.1, DES-02.2; add the applicable technical knowledge node IDs for the design's subject matter when this area is instantiated |
| DES-02.4 | Design iteration; prototype strategy; design review and revision based on evidence | DES-02.2, DES-03.1 |

### DES-03 — Build, test, verification and validation
**Current level: not studied**  
**Programme role:** Establishing that an artefact meets its specification and is suitable for its intended context.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| DES-03.1 | Verification planning; test cases; expected results; acceptance criteria and traceability | DES-01.4, CSC-05.3 |
| DES-03.2 | Unit, integration, system and acceptance testing; hardware/software test strategies | DES-03.1, DES-02.3 |
| DES-03.3 | Measurement-based validation; experimental comparison; uncertainty and limitations | DES-03.1, EEE-04.5 |
| DES-03.4 | Fault analysis; root-cause reasoning; test coverage limits; regression testing | DES-03.2, CSC-05.4 |
| DES-03.5 | Evidence records; reproducibility; technical review and acceptance decision | DES-03.2, DES-03.3, DES-03.4, HUM-01.1 |

### DES-04 — Engineering trade-offs, risk and constraints
**Current level: not studied**  
**Programme role:** Justifying design choices under technical, cost, safety, resource and reliability constraints.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| DES-04.1 | Performance, cost, power, size, reliability, maintainability and complexity trade-offs | DES-01.2, DES-02.2, MTH-11.1 |
| DES-04.2 | Risk identification; failure modes; safety and hazard reasoning; risk controls | DES-01.1, HUM-04.1, DES-03.1 |
| DES-04.3 | Quantitative comparison; sensitivity; uncertainty; evidence-weighted decisions | MTH-07.4, MTH-11.4, DES-04.1 |
| DES-04.4 | Lifecycle, sustainability, repairability, resource and environmental considerations | DES-04.1, HUM-04.4 |
| DES-04.5 | Documented engineering judgement; limitations; justified rejection of alternatives | DES-02.2, DES-04.1, DES-04.2, DES-04.3, DES-04.4, HUM-02.2 |

### DES-05 — Project execution and engineering documentation
**Current level: not studied**  
**Programme role:** Organising and documenting technical work so it can be reviewed, reproduced and maintained.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| DES-05.1 | Project scope; deliverables; dependencies; milestones as project structure; resource planning | DES-01.2, DES-02.1 |
| DES-05.2 | Versioned artefacts; repository organisation; build and test instructions; reproducibility | CSC-05.2, DES-03.5 |
| DES-05.3 | Technical reports; design documents; diagrams; decision records; limitations and evidence | HUM-01.1, HUM-02.2, DES-03.5 |
| DES-05.4 | Review, change tracking, handover and maintenance documentation | DES-05.1, DES-05.2, DES-05.3 |

---

## 11. HUM — Humanities and communication

HUM develops the ability to communicate accurately, reason from evidence, investigate independently, read critically, and act responsibly. LANG is its main management stream, but technical communication and independent investigation support every other stream.

### HUM-01 — Technical communication
**Current level: familiar**  
**Programme role:** Explaining technical work precisely in writing, speech and visual form.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-01.1 | Technical writing; clear structure; definitions; terminology; explanation of methods, results and limitations | HUM-05.1, HUM-02.2 |
| HUM-01.2 | Diagrams, tables, equations and visual explanations; captions and traceable references | HUM-01.1, HUM-02.1 |
| HUM-01.3 | Oral technical explanation; presentation structure; audience awareness; spoken clarity | HUM-01.1, HUM-05.3 |
| HUM-01.4 | Editing and revision; precision; concision; coherence; evidence-led technical style | HUM-01.1, HUM-02.2 |

### HUM-02 — Argument, evidence and critical reasoning
**Current level: familiar**  
**Programme role:** Evaluating claims and constructing defensible explanations and decisions.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-02.1 | Claims, reasons, evidence and conclusions; validity; soundness; logical structure | MTH-06.1 |
| HUM-02.2 | Evaluating evidence; assumptions; counterexamples; uncertainty; correlation and causation | HUM-02.1, MTH-07.1 |
| HUM-02.3 | Detecting ambiguity, unsupported claims, misleading comparisons and common reasoning errors | HUM-02.1, HUM-02.2 |
| HUM-02.4 | Constructing a defensible argument; considering alternatives; responding to objections | HUM-02.1, HUM-02.2, HUM-02.3 |

### HUM-03 — Research methods and source evaluation
**Current level: not studied**  
**Programme role:** Defining questions, locating sources and producing independently supported conclusions.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-03.1 | Research questions; search strategy; scope; terminology; source discovery | HUM-02.1 |
| HUM-03.2 | Primary and secondary sources; authority; relevance; methods; publication context and provenance | HUM-03.1, HUM-02.2 |
| HUM-03.3 | Literature synthesis; comparison of claims; citation and attribution; research gaps | HUM-03.2, HUM-02.4, HUM-01.1 |
| HUM-03.4 | Investigation design; evidence collection; reproducibility; limitations and defensible conclusions | HUM-03.3, DES-03.1 |
| HUM-03.5 | Technical literature reading; standards and specification interpretation; source currency checks | HUM-03.2, HUM-01.1 |

### HUM-04 — Ethics and professional responsibility
**Current level: not studied**  
**Programme role:** Exercising safe, honest and responsible engineering judgement.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-04.1 | Professional responsibility; duty of care; competence boundaries; safety and risk obligations | HUM-02.2 |
| HUM-04.2 | Privacy; data protection; consent; responsible handling of user and system data | HUM-04.1, SYS-06.1 |
| HUM-04.3 | Intellectual property; copyright; open-source licences; attribution and reuse obligations | HUM-03.2, HUM-04.1 |
| HUM-04.4 | Social and environmental impact; sustainability; accessibility; responsible deployment | HUM-04.1 |
| HUM-04.5 | Security, reliability and misuse implications; responsible disclosure and limitation statements | SYS-06.1, HUM-04.1, HUM-04.2 |

### HUM-05 — English proficiency and technical register
**Current level: familiar**  
**Programme role:** Improve speaking fluency, pronunciation, natural phrasing, writing craft, grammar, syntax, precision and contextual vocabulary. This is proficiency development, not O/L English Language examination preparation.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-05.1 | Grammar and syntax; sentence structure; tense, agreement, clauses and punctuation; precision of expression | None within this graph; foundational English literacy is assumed at entry |
| HUM-05.2 | Vocabulary depth; register; connotation; contextual and technical terminology; precise word choice | HUM-05.1, HUM-08.1 |
| HUM-05.3 | Speaking fluency; pronunciation; natural phrasing; listening and unscripted explanation | HUM-05.1, HUM-05.2 |
| HUM-05.4 | Writing craft; paragraph and argument structure; cohesion; emphasis; concision; revision and style | HUM-05.1, HUM-05.2, HUM-02.4 |
| HUM-05.5 | Technical and analytical prose; accurate explanation of systems, evidence, methods and limitations | HUM-05.4, HUM-01.1, relevant technical domain knowledge |

### HUM-06 — German language
**Current level: partial**  
**Programme role:** Progress from the reported early-A1 starting point toward independent everyday communication at A2. German has priority over French.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-06.1 | Core A1 grammar and vocabulary; present tense; articles; basic cases; word order; everyday phrases | Existing early-A1 knowledge; verify through diagnostic |
| HUM-06.2 | A1 completion; accusative and dative use; modal and separable verbs; questions and negation; everyday past reference | HUM-06.1 |
| HUM-06.3 | A2 sentence structure; subordinate clauses; conjunctions; Perfekt and other required everyday tense use | HUM-06.2 |
| HUM-06.4 | A2 listening and speaking; everyday conversation; response to familiar questions and situations | HUM-06.2, HUM-06.3 |
| HUM-06.5 | A2 reading and writing; coherent paragraphs, messages and summaries; correction of recurring grammar errors | HUM-06.2, HUM-06.3, HUM-08.1 |
| HUM-06.6 | Self-checking against official CEFR-aligned sample material and demonstrating A2-level ability | HUM-06.4, HUM-06.5 |

The approved LANG constraints remain in force: no Nicos Weg and no flashcards. Learning evidence comes from comprehension, contextual vocabulary, listening, speaking, writing and self-checking.

### HUM-07 — French language
**Current level: not studied**  
**Programme role:** Conditional beginner trial only. It must not displace German or English, and no long-term proficiency target is implied.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-07.1 | Introductory sound/spelling correspondences; greetings; introductions; basic classroom and everyday expressions | None within this graph |
| HUM-07.2 | Foundational A1 patterns; common verbs; articles; questions; negation; simple present-tense statements | HUM-07.1 |
| HUM-07.3 | Short introductory listening, speaking and writing; simple unscripted exchange | HUM-07.1, HUM-07.2 |
| HUM-07.4 | Trial evaluation: retention, willingness to continue and effect on German and English priorities | HUM-07.1, HUM-07.2, HUM-07.3, LANG priority rules |

### HUM-08 — Sustained and critical reading
**Current level: familiar**  
**Programme role:** Maintain the approved daily reading habit and develop comprehension of literary, argumentative and technical material.

| Subtopic node | Knowledge required | Direct prerequisites |
|---|---|---|
| HUM-08.1 | Reading comprehension; vocabulary in context; extracting main ideas and relevant details | Foundational literacy |
| HUM-08.2 | Narrative, character, structure, theme and inference in literary texts | HUM-08.1, HUM-02.1 |
| HUM-08.3 | Argumentative and expository reading; identifying claims, reasoning, evidence and assumptions | HUM-08.1, HUM-02.1 |
| HUM-08.4 | Technical reading; definitions, diagrams, equations, methods, results and limitations | HUM-08.1, HUM-01.2, HUM-03.5 |
| HUM-08.5 | Summarising, synthesising and discussing what has been read, with evidence from the text | HUM-08.2, HUM-08.3, HUM-08.4, HUM-01.1 |

The daily reading routine remains 15 minutes. The graph defines comprehension and synthesis knowledge; it does not create a diary, checklist or additional stream.

---

## 12. Cross-domain synthesis paths

These paths show how knowledge from several domains combines into the capabilities in the Academic Framework. They are dependency summaries, not course sequences.

| Integrated capability | Knowledge path and dependency chain |
|---|---|
| Mathematical and scientific analysis | MTH-01 → MTH-02 → MTH-03; MTH-04/MTH-05/MTH-07/MTH-08/MTH-09 as required → PHY-01 through PHY-06 → EEE analysis and measurement |
| Algorithm design and correctness | MTH-06 → CSC-01 → CSC-02 → CSC-03; CSC-04 adds formal limits; MTH-07 supports probabilistic reasoning |
| Digital systems | MTH-06.1 → CPE-01 → CPE-02 → CPE-03; EEE-02 supplies device-level explanation |
| Processor and system software | CSC-01/CSC-06 + CPE-01/CPE-02 → SYS-01 → SYS-02/SYS-03/SYS-04/SYS-05/SYS-06 |
| Electronics and embedded systems | PHY-02/PHY-06 → EEE-01/EEE-02/EEE-04 → CPE-04 → CPE-05; EEE-03/EEE-05 extend signal and control understanding |
| HDL/FPGA engineering | MTH-06 + CPE-01 → CPE-03 → CPE-05; verification and documentation also require CSC-05 and DES-03 |
| Hardware/software integration | CPE-02 + CSC-01/CSC-06 → SYS-01/SYS-02 → CPE-04/CPE-05 → DES-03/DES-05 and HUM-01 |
| Quantum information and hardware understanding | MTH-05 + MTH-07 + MTH-10 + PHY-05 → quantum states, operations, circuits, probabilities and algorithms; PHY-06 + EEE-02 + EEE-03 + EEE-04 → physical platform, control, readout, noise and measurement analysis |
| Competitive-programming capability | MTH-06 + CSC-01 + CSC-02 + CSC-03 → correctness, complexity, data structures and algorithmic techniques; the CP stream adds independent contest performance without replacing CE |
| Engineering design and investigation | HUM-02/HUM-03 + DES-01 → DES-02 → implementation across relevant technical domains → DES-03/DES-04/DES-05 → HUM-01/HUM-04 |
| Graduate communication and investigation | HUM-01/HUM-02/HUM-03/HUM-04/HUM-05/HUM-08, integrated with technical evidence from the other seven domains |

## 13. Completeness and consistency rules

1. **All eight domains are represented.** No domain may be omitted because it is not a top-level stream.
2. **The required mathematical areas remain explicit.** Calculus, multivariable calculus, linear algebra, discrete mathematics, probability, differential equations and numerical methods all appear as separate knowledge areas.
3. **Physics remains foundational.** Mechanics, electricity and magnetism, waves and optics, thermodynamics, modern/quantum foundations and semiconductor/device physics are represented.
4. **The stream/domain distinction remains intact.** MTH and PHY are embedded domains, not independent streams. Q and CP draw on domain knowledge without replacing it.
5. **Prerequisites are knowledge-based.** Each direct dependency identifies the specific prior concepts. No edge exists solely because a topic is conventionally taught earlier.
6. **The graph must remain acyclic.** A future edit must not create a circular dependency. When a topic is mutually informative with another, identify the actual minimum prerequisite and treat the other connection as a related or reinforcing relationship rather than a circular gate.
7. **Recommended exposure is not a prerequisite.** A useful prior topic must not become a hard gate unless the later topic cannot be learned to the required depth without it.
8. **Self-study readiness may establish prior knowledge.** The approved curriculum architecture's readiness-adaptation rule applies; a diagnostic can establish internal readiness but does not claim external course credit.
9. **No unapproved baseline is assumed.** The status labels are planning estimates. Later readiness checks must verify topic-level knowledge before a dependent progression is treated as satisfied.
10. **Depth follows the Academic Framework.** Knowledge must support the thirteen graduate capabilities and the five governing principles. A topic is not complete merely because its name appears in this graph.
11. **Theory and implementation remain connected.** Technical knowledge must eventually be evidenced through an appropriate explanation and artefact, measurement, proof, analysis or other checkable output.
12. **No course or semester decisions are made here.** Course identities, course groupings, academic stages and degree planning remain downstream decisions.

## 14. Deferred decisions

The following are intentionally not established in this document:

- Course titles, codes, specifications or syllabi.
- Course boundaries, credit values or workload estimates.
- Course prerequisites and corequisites as distinct from the underlying knowledge dependencies in this graph.
- Academic-stage, calendar-year, semester or weekly allocation.
- The final degree workload, elective structure or graduation rules.
- Exact assessment instruments and resource selections.

These decisions must use this knowledge architecture without treating its area identifiers as course codes.

---

**Approval record:** Prompt 6 was approved by the programme owner on 2026-12-03. This approved knowledge architecture is the authoritative coverage basis for Prompt 7's course catalogue. Its approval does not assign courses, semesters or a degree plan.
