# Prerequisite graph and validation report

**Status:** Draft — Prompt 8; awaiting programme-owner approval.  
**Source catalogue:** `degree/course-catalogue.md`, SHA `7cfaea8ef0f1f28c2bc993af476b870f0f009534` (read from `main`).  
**Governing architecture:** `governance/01-curriculum-architecture.md`, SHA `be804b604a0f4f1500da6caa24f6bfc5fb82c258`.  
**Scope:** Audit of the Prompt 7 draft, followed by the programme-owner decisions applied so far: PC-01 (keep MTH-202, MTH-301 and PHY-202 independently designed, without adopting MIT course mappings); PC-02 (remove 32 transitive edges); PC-03 (reclassify MTH-302's relationship and all five remaining corequisite declarations); and PC-04 (replace the CPE-402 integration-course gate with its foundational architecture prerequisite); and PC-05 (resolve six scope-dependent prerequisite declarations and restore the minimal foundations no longer guaranteed by removed paths). All five correction groups are now applied.

This graph is derived from the current **Prompt 7 draft**. The accepted edits do not approve that catalogue. This document remains provisional until the remaining programme decisions are resolved and the catalogue and graph have both passed their approval gates.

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

## 5. Edge-by-edge prerequisite audit

**Audit snapshot:** The following tables preserve the edge-by-edge assessment of the original 100-edge catalogue revision (source SHA `8383a0d66777a7966dd34253819d7ff28f134b7a`). The 32 edges marked REMOVE — REDUNDANT were subsequently removed from the catalogue under accepted PC-02. This baseline record is retained so the reason for each deletion remains auditable. The live 68-edge graph is shown in §2.

**Legend**

- **KEEP** — the declared prerequisite supplies relevant knowledge needed by the target course's stated scope.
- **REMOVE — REDUNDANT** — another prerequisite path already guarantees completion of this course. This follows architecture §5.6's instruction to remove redundant prerequisites.
- **REVIEW** — the catalogue scope does not establish that this must be a hard gate, or a likely external-course analogue suggests a different readiness structure. A review is not permission to alter the catalogue.

The audit is against the programme course scopes actually recorded in the catalogue. There are no MIT course numbers in those entries, so “KEEP” does not mean MIT formally requires that prerequisite.

### MTH — Mathematics

| Target | Edge-by-edge result |
|---|---|
| `MTH-102` | `MTH-101 → MTH-102` — **KEEP**: establishes the algebraic and symbolic fluency expected in a first discrete-mathematics course. |
| `MTH-103` | `MTH-101 → MTH-103` — **KEEP**: algebra, functions and trigonometry are the necessary precalculus foundation. |
| `MTH-201` | `MTH-103 → MTH-201` — **KEEP**: single-variable calculus is the foundation for multivariable and vector calculus. |
| `MTH-202` | `MTH-101 → MTH-202` — **REMOVE — REDUNDANT**: `MTH-103` already requires `MTH-101`; this edge was removed under PC-02. `MTH-103 → MTH-202` — **KEEP**: the present programme scope of linear algebra and complex methods does not require multivariable calculus. If the programme later chooses a particular MIT 18.06 offering as its reference, map that offering's exact formal preparation separately; the current catalogue and Spring 2010 OCW offering do not state the same requirement. |
| `MTH-203` | `MTH-102 → MTH-203` — **KEEP**: sets, counting and logical reasoning support probability spaces and discrete probability. `MTH-103 → MTH-203` — **KEEP**: calculus supports continuous distributions and calculus-based probability/statistics. |
| `MTH-301` | `MTH-103 → MTH-301` — **KEEP AS THE BASELINE KNOWLEDGE DEPENDENCY**: single-variable calculus is the mathematical basis for ordinary differential equations. This direct edge was removed as transitive under PC-02 because the baseline catalogue also required `MTH-202`; restore it if the MTH-202 gate is removed. `MTH-202 → MTH-301` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if an MTH-301 entry-unit assessment requires the learner to use MTH-202 vector-space, matrix or eigenstructure outcomes before MTH-301 teaches or refreshes them. Otherwise remove this gate, restore `MTH-103` as the prerequisite, and teach the narrower matrix methods needed for state-space analysis within MTH-301. MIT 18.03 does not make 18.06 a formal prerequisite. |
| `MTH-302` | `MTH-103 → MTH-302` — **REMOVE — REDUNDANT**: `MTH-202` already requires `MTH-103`. `MTH-202 → MTH-302` — **KEEP**: linear algebra and complex/matrix methods are central to numerical linear algebra and scientific computing. `CSC-101 → MTH-302` — **KEEP**: the course explicitly requires reproducible computational work. |
| `MTH-303` | `MTH-201 → MTH-303` — **KEEP**: calculus-based modelling and optimisation. `MTH-203 → MTH-303` — **KEEP**: uncertainty and statistical reasoning. `MTH-302 → MTH-303` — **KEEP**: numerical methods support computational optimisation and model validation. |

### PHY — Physics

| Target | Edge-by-edge result |
|---|---|
| `PHY-101` | `MTH-101 → PHY-101` — **KEEP**: algebraic, functional and trigonometric fluency is necessary for introductory quantitative physics. |
| `PHY-201` | `PHY-101 → PHY-201` — **KEEP**: prior mechanics and thermal-physics foundations. `MTH-201 → PHY-201` — **KEEP**: multivariable/vector calculus supports fields and integral theorems. |
| `PHY-202` | `PHY-201 → PHY-202` — **KEEP**: E&M and wave foundations are relevant to modern and quantum physics. `MTH-202 → PHY-202` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if a required PHY-202 entry assessment uses vector-space, inner-product or eigenvalue methods from MTH-202 before PHY-202 teaches or refreshes them; otherwise teach the necessary quantum-state linear algebra within PHY-202. `MTH-203 → PHY-202` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if a required PHY-202 entry assessment depends on probability/statistical methods at MTH-203 level before PHY-202 teaches or refreshes them; otherwise make it recommended preparation or teach the necessary probability within PHY-202. Neither edge is implied by MIT 8.04's direct formal prerequisites. |
| `PHY-301` | `PHY-101 → PHY-301` — **REMOVE — REDUNDANT**: `PHY-202` already requires `PHY-201`, which requires `PHY-101`. `PHY-202 → PHY-301` — **KEEP**: quantum and modern-physics foundations support band and semiconductor physics. `MTH-203 → PHY-301` — **REMOVE — REDUNDANT**: `PHY-202` already requires `MTH-203`. |
| `PHY-401` | `PHY-202 → PHY-401` — **REMOVE — REDUNDANT**: `PHY-301` already requires `PHY-202`. `PHY-301 → PHY-401` — **REMOVE — REDUNDANT**: the direct `CPE-302` path already includes `EEE-202`, which requires `PHY-301`. `EEE-202 → PHY-401` — **REMOVE — REDUNDANT**: `CPE-302` already requires `EEE-202`. `EEE-301 → PHY-401` — **REMOVE — REDUNDANT**: both `EEE-302` and `EEE-401` already require `EEE-301`. `EEE-302 → PHY-401` — **KEEP**: instrumentation and measurement are directly relevant to calibration, readout and benchmarking. `EEE-401 → PHY-401` — **KEEP**: control systems are relevant to device control and calibration. `CPE-302 → PHY-401` — **KEEP**: embedded control and hardware/software interfaces support the platform-engineering scope. |

### CSC — Computer science

| Target | Edge-by-edge result |
|---|---|
| `CSC-101` | `MTH-101 → CSC-101` — **KEEP**: algebra and functions support numerical representation and program reasoning. |
| `CSC-201` | `CSC-101 → CSC-201` — **KEEP**: programming competence is required to implement data structures and algorithms. `MTH-102 → CSC-201` — **KEEP**: discrete structures and proof support complexity and correctness reasoning. |
| `CSC-202` | `CSC-101 → CSC-202` — **KEEP**: software construction and testing build on programming fundamentals. |
| `CSC-301` | `CSC-201 → CSC-301` — **KEEP**: advanced algorithms build on data structures and algorithmic foundations. `MTH-102 → CSC-301` — **REMOVE — REDUNDANT**: `CSC-201` already requires `MTH-102`. |
| `CSC-302` | `CSC-101 → CSC-302` — **REMOVE — REDUNDANT**: `CPE-201` has a prerequisite path through `CPE-101` and `CSC-101`. `MTH-102 → CSC-302` — **REMOVE — REDUNDANT**: the `CPE-201` path includes `CPE-101`, which requires `MTH-102`. `CPE-201 → CSC-302` — **REVIEW**: processor and ISA knowledge is useful for a machine-code backend, but formal languages, automata and computability do not inherently require a prior architecture course. Keep it as a hard gate only if machine-specific translation is a substantial assessed part of the course; otherwise teach an abstract target machine or make architecture recommended preparation. |
| `CSC-303` | `CSC-201 → CSC-303` — **KEEP**: data structures, algorithms and programming support quantum algorithm implementation and simulation. `MTH-202 → CSC-303` — **REMOVE — REDUNDANT**: `PHY-202` already requires `MTH-202`. `MTH-203 → CSC-303` — **REMOVE — REDUNDANT**: `PHY-202` already requires `MTH-203`. `PHY-202 → CSC-303` — **KEEP**: quantum physical and mathematical foundations are central to quantum information and simulation. |

### EEE — Electrical and electronic engineering

| Target | Edge-by-edge result |
|---|---|
| `EEE-201` | `PHY-201 → EEE-201` — **KEEP**: electric and magnetic fields provide physical context for circuit theory. `MTH-103 → EEE-201` — **REMOVE — REDUNDANT**: `PHY-201` already requires `MTH-201`, which requires `MTH-103`. `MTH-202 → EEE-201` — **KEEP**: complex arithmetic and matrix methods support circuit analysis. |
| `EEE-202` | `EEE-201 → EEE-202` — **KEEP**: electronic circuits build on circuit laws and network analysis. `PHY-301 → EEE-202` — **KEEP**: semiconductor physics supports device-level explanation of diodes and transistors. `CPE-101 → EEE-202` — **KEEP, SUBJECT TO SCOPE**: digital logic is useful for the stated logic-interface content; the course specification should identify the interface outcomes that require it. |
| `EEE-301` | `EEE-201 → EEE-301` — **KEEP**: signals and systems build on circuit and system models. `MTH-202 → EEE-301` — **REMOVE — REDUNDANT**: `EEE-201` already requires `MTH-202`. `MTH-203 → EEE-301` — **KEEP**: probability supports stochastic signals and noise. `MTH-301 → EEE-301` — **KEEP**: differential equations support continuous-time systems, dynamics and transform methods. |
| `EEE-302` | `EEE-201 → EEE-302` — **REMOVE — REDUNDANT**: `EEE-301` already requires `EEE-201`. `EEE-301 → EEE-302` — **KEEP**: measurement and instrumentation build on signal and system concepts. `MTH-203 → EEE-302` — **REMOVE — REDUNDANT**: `EEE-301` already requires `MTH-203`. |
| `EEE-401` | `EEE-301 → EEE-401` — **KEEP**: control systems build on signals and systems. `MTH-301 → EEE-401` — **REMOVE — REDUNDANT**: `EEE-301` already requires `MTH-301`. `MTH-202 → EEE-401` — **REMOVE — REDUNDANT**: `EEE-301` already requires `MTH-202`. |

### CPE — Computer engineering

| Target | Edge-by-edge result |
|---|---|
| `CPE-101` | `CSC-101 → CPE-101` — **KEEP**: programming and number representation support digital design and verification. `MTH-102 → CPE-101` — **KEEP**: Boolean logic and discrete reasoning support digital systems. |
| `CPE-201` | `CPE-101 → CPE-201` — **KEEP**: computer organisation builds on digital logic and sequential systems. |
| `CPE-301` | `CPE-101 → CPE-301` — **REMOVE — REDUNDANT**: `CPE-201` already requires `CPE-101`. `CPE-201 → CPE-301` — **REVIEW**: the declared scope is HDL, verification and FPGA implementation; it does not explicitly say that computer-architecture knowledge is required. Retain this edge only if the assessed FPGA work includes processor/datapath implementation. `CSC-202 → CPE-301` — **KEEP**: software construction and testing practice support testbenches and reproducible design verification. |
| `CPE-302` | `CPE-201 → CPE-302` — **REMOVE — REDUNDANT**: `SYS-201` already requires `CPE-201`. `SYS-201 → CPE-302` — **KEEP**: systems programming and machine interfaces support firmware and hardware-facing software. `EEE-202 → CPE-302` — **KEEP**: electronic-device and circuit knowledge supports peripheral interfaces and low-voltage hardware. |
| `CPE-401` | `CPE-301 → CPE-401` — **KEEP**: hardware-description and verification knowledge is needed for co-design. `CPE-302 → CPE-401` — **KEEP**: embedded-system knowledge is needed for hardware/software integration. `SYS-301 → CPE-401` — **KEEP**: operating systems and concurrency support system-level integration. `DES-301 → CPE-401` — **REMOVE — REDUNDANT**: `DES-302` already requires `DES-301`. `DES-302 → CPE-401` — **KEEP**: trade-offs, risk and project execution support integrated engineering design. `EEE-302 → CPE-401` — **REMOVE — REDUNDANT**: `DES-302` requires `DES-301`, which already requires `EEE-302`. |
| `CPE-402` | `CPE-201 → CPE-402` — **REMOVE — REDUNDANT**: `CPE-401` inherits `CPE-201` through its `CPE-301` / `CPE-302` dependency paths. `CPE-401 → CPE-402` — **REVIEW / PROPOSE REMOVE**: advanced architecture does not obviously require a prior hardware/software co-design integration course. The current scope emphasises microarchitecture, memory hierarchy, parallel execution and performance modelling. `CPE-201` is the clear foundation; `CPE-301` may be useful or required only if the course includes an RTL/FPGA implementation component. |

### SYS — Systems

| Target | Edge-by-edge result |
|---|---|
| `SYS-201` | `CSC-101 → SYS-201` — **REMOVE — REDUNDANT**: `CPE-201` inherits `CSC-101` through `CPE-101`. `CPE-201 → SYS-201` — **KEEP**: machine organisation and architecture are central to the machine interface. |
| `SYS-301` | `SYS-201 → SYS-301` — **KEEP**: operating systems build on machine-interface and systems-programming concepts. `CSC-202 → SYS-301` — **KEEP**: software construction, testing and maintenance support systems implementation. `MTH-102 → SYS-301` — **REMOVE — REDUNDANT**: `SYS-201` inherits `MTH-102` through `CPE-201` and `CPE-101`. |
| `SYS-302` | `SYS-201 → SYS-302` — **KEEP**: network software and protocol implementation build on systems programming. `MTH-102 → SYS-302` — **REMOVE — REDUNDANT**: the `SYS-201` prerequisite path already includes `MTH-102`. |
| `SYS-401` | `SYS-301 → SYS-401` — **KEEP**: performance and secure-system analysis require operating-system knowledge. `SYS-302 → SYS-401` — **KEEP**: network and protocol knowledge is required for system-level security and reliability analysis. `EEE-302 → SYS-401` — **KEEP**: measurement and instrumentation support profiling and performance evidence. `MTH-203 → SYS-401` — **REMOVE — REDUNDANT**: `EEE-302` inherits `MTH-203` through `EEE-301`. `CSC-202 → SYS-401` — **REMOVE — REDUNDANT**: `SYS-301` already requires `CSC-202`. |
| `SYS-402` | `SYS-401 → SYS-402` — **KEEP**: distributed architecture builds on systems performance, reliability and security. |

### DES and HUM — Design and humanities

| Target | Edge-by-edge result |
|---|---|
| `DES-301` | `DES-101 → DES-301` — **KEEP**: build/test/verification work needs requirements and specification. `CSC-202 → DES-301` — **KEEP**: software construction supports reproducible testing. `EEE-302 → DES-301` — **KEEP**: measurement and experimental analysis support verification evidence. |
| `DES-302` | `DES-101 → DES-302` — **REMOVE — REDUNDANT**: `DES-301` already requires `DES-101`. `DES-301 → DES-302` — **KEEP**: trade-off and project execution work builds on requirements-led implementation and verification. |
| `DES-401` | `CPE-401 → DES-401` — **KEEP**: the capstone requires prior hardware/software integration experience. `DES-302 → DES-401` — **REMOVE — REDUNDANT**: `CPE-401` already requires `DES-302`. `HUM-201 → DES-401` — **KEEP**: engineering ethics and professional responsibility are relevant to project decisions and defence. `SYS-401 → DES-401` — **KEEP**: systems performance, reliability and security support an integrated engineering capstone. |
| `HUM-201` | `HUM-101 → HUM-201` — **KEEP**: ethical/professional analysis benefits from technical communication, evidence evaluation and critical reasoning. |

There are no hard prerequisite edges for `DES-101`, `HUM-101`, `HUM-102`, `HUM-103`, or `HUM-104`; their entry-point status is intentional. `MTH-101` is the mathematical root.

---

## 6. Structural checks and diagnosis

**Baseline/current distinction:** §§6.1–6.6 preserve the original Prompt 8 audit findings for the initial catalogue revision. The live state after accepted corrections is reported in §6.7 and the applied decisions in §7; do not read the historical FAIL findings as the current verdict.

### 6.1 Cycles

**PASS.** A topological sort processes all 45 course nodes. No directed cycle exists among the 100 hard prerequisite edges.

Corequisites are not included in that DAG calculation. They describe concurrent relationships and require their own readiness rules; treating them as ordinary prerequisite arrows would misrepresent their meaning.

### 6.2 Missing foundations

**PASS at catalogue-graph level.** Every referenced prerequisite code exists, the recommended-preparation references resolve, and no corequisites remain. There are six legitimate roots, and the graph has a coherent progression from foundational mathematics, programming, design and communication into later technical courses.

This is a structural result, not proof that all eventual course outcomes are taught. Course specifications must still identify each required knowledge item and its readiness evidence. PC-05 is resolved in §7. The remaining work is to preserve these internal teaching sequences and scope boundaries when the detailed course specifications are produced; PC-01 is resolved and no MIT course mapping is adopted.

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

The 32-edge count is based on prerequisite reachability, not a claim that the underlying subject matter is unimportant. It means that the stated course-completion gate is already guaranteed by another required course path. If distinct knowledge not covered by that path is intended, the course scope or readiness diagnostic must say so.

### 6.6 Six-check validation report

| Check | Result | Evidence / reason |
|---|---|---|
| 1. Graph integrity: every course and dependency code resolves | **PASS** | 45 nodes; 100 prerequisite edges; 6 corequisites; zero unknown course-code references. |
| 2. MIT prerequisite reconciliation | **PASS — no explicit MIT use; benchmark cases verified** | No MIT course number is cited in the catalogue. The supplied 8.04, 18.03 and 18.06 examples were checked against the cited MIT OCW offerings and current catalogue. Conditional analogues are explicitly not treated as adopted mappings. |
| 3. Directed acyclic graph / cycle check | **PASS** | Topological sort includes all 45 nodes; zero directed prerequisite cycles. |
| 4. Foundation coverage / missing-node check | **PASS at graph level** | Six legitimate root courses; all dependency endpoints exist. Detailed outcome-level coverage remains for course specification. |
| 5. Necessity and justification of hard prerequisites | **FAIL** | 32 transitive edges plus several scope-dependent gates require correction or explicit knowledge-dependency evidence. |
| 6. Chain length and unnecessary duplication | **FAIL** | Maximum chain is 10 edges; CPE-402 inherits an unexplained long path through CPE-401; 32 redundant edges are present. |

### 6.7 Current graph revalidation after accepted corrections

The table in §6.6 is the accepted **baseline audit verdict** for the original Prompt 8 input. The catalogue was then changed only in the ways accepted by the programme owner: PC-01 through PC-05 were applied as documented in §7. PC-05 restores the relevant foundations that were previously redundant only because they were guaranteed through prerequisite paths now removed.

| Current-state measure | Result |
|---|---|
| Course nodes | 45 |
| Prerequisite edges | 66 (down from 100) |
| Corequisites | 0 (down from 6) |
| Recommended-preparation relationships from six former corequisites (PC-03) | 6 |
| Additional recommended-preparation relationships added by PC-05 | 6 |
| Total recommended-preparation relationships | 12 |
| Unknown prerequisite/corequisite codes | 0 |
| Topological sort | All 45 nodes processed |
| Cycles | 0 |
| Remaining transitive/redundant edges | 0 |
| Longest prerequisite path | 10 edges / 11 courses, ending at DES-401 |

**Current-state six-check result after PC-01 through PC-05 decisions:**

| Check | Result | Evidence / reason |
|---|---|---|
| 1. Graph integrity | **PASS** | 45 nodes; 66 current prerequisite edges; no corequisites; all prerequisite and recommended-preparation references resolve. |
| 2. MIT prerequisite reconciliation | **PASS — no adopted MIT mappings** | No MIT course number or external formal prerequisite is claimed. The three reference cases remain accurately distinguished by offering. |
| 3. Directed acyclic graph / cycle check | **PASS** | Topological sort processes all 45 nodes; no directed prerequisite cycles. |
| 4. Foundation coverage / missing-node check | **PASS at graph level** | Six intended roots; no dangling dependencies. Detailed course-outcome evidence remains a later specification task. |
| 5. Necessity and justification of hard prerequisites | **PASS** | PC-01 through PC-05 are resolved. Every retained hard gate has a scope-based knowledge justification; no PC-05 conditional edge remains unresolved. Course specifications must preserve the in-course teaching boundaries recorded in the catalogue. |
| 6. Chain length and duplication | **PASS** | No redundant edges remain. A ten-edge chain is not inherently defective in a self-paced DAG; the only ten-edge path terminates at the capstone, DES-401. CPE-402's unrelated long path has been removed by PC-04; the shorter/adjusted dependencies introduced by PC-05 remain acyclic. |



---

## 7. Remaining decisions and proposed corrections

The programme owner has selected and applied:
- **PC-01:** MTH-202, MTH-301 and PHY-202 remain independently designed programme courses; no MIT offering is adopted as an equivalent or source of programme prerequisites.
- **PC-02:** all 32 transitive prerequisite edges removed from the catalogue.
- **PC-03:** MTH-301 changed from corequisite to recommended preparation for MTH-302; all five remaining former corequisites were also reclassified as recommended preparation under the observable criteria in §4. The live catalogue now has zero corequisites.

The catalogue remains a draft. The following items remain unresolved and are not applied.

### PC-01 — Keep the three courses independently designed

<badge color="success">Resolved — Option B selected</badge>

The programme owner selected independent programme design for `MTH-202`, `MTH-301` and `PHY-202`. MIT 18.06, 18.03 and 8.04 remain comparative learning-resource references only; none is adopted as an equivalent course, and none of its formal prerequisites or corequisites is imported as a programme gate. The programme's own course scopes and learning outcomes determine its readiness requirements.

The MIT statements in §3 remain factual records of the specific current-catalogue or historical OCW offerings checked. They do not establish adopted programme mappings.

### PC-02 — Remove the 32 transitive edges

<badge color="success">Applied</badge>

All 32 edges enumerated in §6.5 have been removed from `degree/course-catalogue.md`. The current graph has 68 prerequisite edges and zero remaining transitive/redundant edges. No underlying knowledge was deleted; only duplicate course-completion declarations were removed. The edge-by-edge baseline audit remains in §5 for traceability.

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

### 7.6 What-if DAG validation of the proposed correction set

A final cycle check was run on the **current 66-edge graph** after PC-01 through PC-05. PC-04 replaced `CPE-401 → CPE-402` with `CPE-201 → CPE-402`. PC-05 replaced or removed the six conditional gates and restored the direct foundations required after those path changes. The exact 45-node final draft graph was topologically sorted after updating the catalogue. The historical Option A what-if scenario remains only as an audit record and is not an adopted programme design.

- **Option A (illustrative historical-OCW alignment bundle):** the tested graph models the candidate changes `MTH-202 ← MTH-201`, `MTH-301 ← MTH-103` with `MTH-201` corequisite, and `PHY-202 ← PHY-201, MTH-301`. This is one possible programme mapping based on the historical OCW requirements, not a model of every possible current-catalogue alignment. If the programme owner selects the current MIT catalogue rather than those archived offerings, rerun the exact graph test after mapping the current Calculus II / Physics II requirements to programme outcomes.
- **Option B (independent courses):** adopted. The PC-05 tests were applied as recorded in §7; MTH-301 and PHY-202 teach their application-specific mathematical methods internally before the dependent units.
- The remaining PC-05 edges were either retained on explicit scope-based grounds or replaced with narrower foundational prerequisites where the approved knowledge architecture justified those foundations.
- The selected PC-04 branch has `CPE-201 → CPE-402` only; CPE-301 is not required because no FPGA-target assessment is specified. The alternate FPGA branch remains a hypothetical change scenario, not the current course design.
- PC-02 remains applied in all branches.

**Historical what-if results for the stated OCW candidate bundle and the pre-PC-05 independent-course branch:**

| Scenario family | Conditional edges varied | Variants tested | Prerequisite-edge count across variants | Cycles |
|---|---:|---:|---:|---:|
| Option A — MIT alignment | 3 | 16 | 64–68 | 0 |
| Option B — independent courses | 6 | 128 | 62–69 | 0 |
| **Total** | — | **144** | **62–69** | **0** |

All 144 variants processed all 45 course nodes in a topological sort. **Every tested correction combination remains a DAG.** Therefore the proposed changes do not introduce a prerequisite cycle under either PC-01 option or any combination of the checkable PC-04/PC-05 conditions.

This is a structural validation result, not programme approval. PC-01 through PC-05 have been resolved and applied to the Prompt 7 draft. The current graph is validated against the exact catalogue revision recorded at the top of this report. The catalogue and report remain drafts awaiting explicit programme-owner approval; do not proceed to Prompt 9 before both are approved.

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

Prompt 8 has produced the revised draft catalogue graph and validation report. PC-01 through PC-05 have been resolved and applied: the three programme courses remain independently designed; the 32 transitive edges have been removed; all six former corequisite declarations have been reclassified as recommended preparation, leaving zero corequisites; CPE-402 requires CPE-201 only; and the six scope-dependent PC-05 cases have been settled with their foundations restored where necessary. The final draft graph has 66 prerequisite edges, zero corequisites, 12 recommended-preparation relationships, no cycles and no redundant edges. The catalogue remains **Draft — awaiting programme-owner approval**. This report also remains **Draft — awaiting programme-owner approval**.

Prompt 8 is ready for programme-owner review. Do not proceed to Prompt 9, degree-plan construction or course specification generation until both the catalogue and this graph have been explicitly approved.
