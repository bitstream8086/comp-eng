# Prerequisite graph and validation report

**Status:** Draft — Prompt 8; awaiting programme-owner approval.  
**Source catalogue:** \`degree/course-catalogue.md\`, SHA \`e44198447b02773ca844a15ab644db03a32d1deb\` (read from \`main\`).  
**Governing architecture:** \`governance/01-curriculum-architecture.md\`, SHA \`be804b604a0f4f1500da6caa24f6bfc5fb82c258\`.  
**Scope:** Audit only. The catalogue has not been edited, and no proposed correction below has been applied.

This graph is derived from the current **Prompt 7 draft**. It does not approve that catalogue. Consequently, this document remains provisional until the catalogue and this report have both passed their approval gates.

---

## 1. Executive result

| Measure | Result |
|---|---:|
| Course nodes | 45 |
| Current directed programme-prerequisite edges | 68 |
| Current programme corequisite declarations | 5 |
| Unknown prerequisite/corequisite course codes | 0 |
| Directed prerequisite cycles | 0 |
| Courses with no hard prerequisite | 6 |
| Longest prerequisite chain | 10 edges / 11 courses |
| Current structurally transitive/redundant prerequisite edges | 0 |
| Redundant edges removed by accepted PC-02 | 32 |
| MIT course numbers explicitly cited in the catalogue | 0 |

**Main finding:** the current graph is a DAG with no dangling course-code references. The programme owner accepted PC-02 and the MTH-302 part of PC-03 after reviewing the initial audit: the 32 transitive edges have been removed, and MTH-301 is now recommended preparation rather than a MTH-302 corequisite. The current graph therefore has 68 edges, five corequisites and no remaining transitive prerequisite edges. The unresolved issues are programme-only readiness decisions, the CPE-402 integration gate, five remaining corequisite declarations, and whether any of three possible MIT offerings are deliberately adopted as reference resources.

The catalogue itself states that its relationships are programme dependencies, that MIT checks are deferred, and that no MIT course number or external formal prerequisite is asserted. That statement is consistent with the file: a search of all 812 catalogue lines found no MIT course number or named external formal prerequisite. The MIT references below are therefore **benchmark checks and conditional analogies**, not claims that the programme has adopted MIT's course requirements.

---

## 2. Directed prerequisite graph

An arrow points from the prerequisite to the course that depends on it. Only hard programme prerequisites appear in this DAG. The six corequisites are listed separately in §4; they are not silently converted into directed prerequisite edges.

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
  MTH202 --> MTH301
  MTH202 --> MTH302
  CSC101 --> MTH302
  MTH201 --> MTH303
  MTH203 --> MTH303
  MTH302 --> MTH303
  MTH101 --> PHY101
  PHY101 --> PHY201
  MTH201 --> PHY201
  PHY201 --> PHY202
  MTH202 --> PHY202
  MTH203 --> PHY202
  PHY202 --> PHY301
  EEE302 --> PHY401
  EEE401 --> PHY401
  CPE302 --> PHY401
  MTH101 --> CSC101
  CSC101 --> CSC201
  MTH102 --> CSC201
  CSC101 --> CSC202
  CSC201 --> CSC301
  CPE201 --> CSC302
  CSC201 --> CSC303
  PHY202 --> CSC303
  PHY201 --> EEE201
  MTH202 --> EEE201
  EEE201 --> EEE202
  PHY301 --> EEE202
  CPE101 --> EEE202
  EEE201 --> EEE301
  MTH203 --> EEE301
  MTH301 --> EEE301
  EEE301 --> EEE302
  EEE301 --> EEE401
  CSC101 --> CPE101
  MTH102 --> CPE101
  CPE101 --> CPE201
  CPE201 --> CPE301
  CSC202 --> CPE301
  SYS201 --> CPE302
  EEE202 --> CPE302
  CPE301 --> CPE401
  CPE302 --> CPE401
  SYS301 --> CPE401
  DES302 --> CPE401
  CPE401 --> CPE402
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

- \`MTH-101\` — the mathematics foundation.
- \`DES-101\` — introductory requirements and design.
- \`HUM-101\` — technical communication and critical reasoning.
- \`HUM-102\` — English development.
- \`HUM-103\` — German development.
- \`HUM-104\` — conditional French trial.

These are not missing graph nodes. They are intended entry points. \`PHY-101\` and \`CSC-101\`, for example, do have entry foundations through \`MTH-101\`.

### Longest paths

The current maximum depth is ten directed prerequisite edges (eleven courses). Two endpoints tie:

1. \`MTH-101 → MTH-103 → MTH-201 → PHY-201 → EEE-201 → EEE-301 → EEE-302 → DES-301 → DES-302 → CPE-401 → CPE-402\`
2. The same path through \`CPE-401\), ending instead at \`DES-401\`.

The second path leads to the capstone and may be academically intentional. The first is problematic: an advanced architecture course inherits a long instrumentation, verification, and project-management route because it requires \`CPE-401\`. That dependency needs a specific academic justification; the present \`CPE-402\` scope does not supply one.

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
| **8.04 Quantum Physics I — MIT Course Catalogue** | \`8.03\` and either \`18.03\` or \`18.032\`. | None stated in the catalogue entry. | No separate recommended-preparation field in the catalogue entry. | Not applicable as a formal external gate: the programme catalogue has no 8.04 mapping. Conditional programme analogue: \`PHY-201\` plus \`MTH-301\`; see §3.3. |
| **8.04 — Spring 2013 OCW syllabus** | \`8.03\` (or \`6.013\`) and \`18.03\` (or \`18.034\`), with a C grade or higher. | None stated. | The syllabus says students should have a good grasp of Newtonian mechanics, electricity and magnetism, and waves at the level of \`8.01\`, \`8.02\`, and \`8.03\`. This is course-readiness guidance, not the formal prerequisite list. | No adopted programme mapping. If aligned to this offering, use the conditional gate in §3.3, not the course numbers as programme prerequisites. |
| **18.03 Differential Equations — Spring 2010 OCW syllabus** | \`18.01\` Single Variable Calculus. | \`18.02\` Multivariable Calculus; the syllabus explicitly permits concurrent enrolment. | The Fall 2011 18.03SC syllabus says OCW learners may find \`18.01SC\` and \`18.02SC\` useful in preparation. | No adopted programme mapping. Conditional analogue: \`MTH-103\` before entry and \`MTH-201\` concurrently. |
| **18.03 — current MIT Course Catalogue** | None stated. | Calculus II (GIR). | No separate recommended-preparation field in the listing. | No adopted programme mapping. The programme may set its own stronger readiness rule, but must not mislabel it as MIT's current formal prerequisite. |
| **18.06 Linear Algebra — Spring 2010 OCW syllabus** | Multivariable Calculus (\`18.02\`). | None stated. | No separate recommended-preparation field in the syllabus. | No adopted programme mapping. Conditional analogue: \`MTH-201\` before \`MTH-202\`. |
| **18.06 — current MIT Course Catalogue** | Calculus II (GIR). | None stated. | No separate recommended-preparation field in the listing. | No adopted programme mapping. If \`MTH-202\` adopts this offering, \`MTH-201\` is the corresponding programme-level gate to validate. |

**Interpretation of the supplied examples:**

- **8.04:** the user-supplied distinction is correct for the Spring 2013 OCW syllabus: 8.03 and 18.03 (with the stated alternatives) are formal prerequisites. 8.02 appears in the recommended background statement, not in the formal list. 18.02 is not a direct 8.04 prerequisite; in the 2010 18.03 OCW syllabus it is instead the corequisite of 18.03, which is itself a prerequisite of 8.04.
- **18.03:** the stated \`18.01\` prerequisite and \`18.02\` corequisite are correct for the Spring 2010 OCW offering (and consistent with the Fall 2011 OCW-SC syllabus). They are **not the current catalogue's wording**: the current listing gives no formal prerequisite and lists Calculus II (GIR) as its corequisite. Do not copy the older OCW statement into a current-catalogue claim.
- **18.06:** the Spring 2010 OCW syllabus names \`18.02\` as its prerequisite. The current catalogue expresses the requirement as Calculus II (GIR), rather than naming course 18.02. The supplied example is accurate for that OCW offering.

The current MIT catalogue also lists 8.03 with Calculus II (GIR) and Physics II (GIR) as prerequisites. This makes 8.02-level physics an upstream requirement in the current 8.03 → 8.04 path, but it still does not make 8.02 a **direct** 8.04 prerequisite. This is another reason to preserve the distinction between direct and upstream dependencies.

### 3.3 Possible subject analogues — no assumed programme alignment

The courses below have overlapping subject matter with these MIT offerings. This is a comparison of content and published requirements, **not** an assertion that the programme has adopted MIT course numbers. No MIT offering is a default target, and its formal prerequisite must not be treated as a universal mathematical or engineering necessity.

| Programme course | Possible MIT subject | Official MIT requirement verified | Programme-level implication (only if that exact offering is deliberately selected) |
|---|---|---|---|
| \`MTH-202\` — Linear Algebra and Complex Methods | \`18.06\` — Linear Algebra | Current MIT catalogue: prerequisite **Calculus II (GIR)**. Spring 2010 OCW syllabus: prerequisite **18.02 Multivariable Calculus**. | For the current catalogue, a programme equivalent might be \`MTH-103\` only if its eventual syllabus covers the relevant Calculus II content. For the Spring 2010 OCW offering, \`MTH-201\` is the closer programme analogue to 18.02. Neither requirement proves that multivariable calculus is intrinsically necessary for the current MTH-202 scope. |
| \`MTH-301\` — Differential Equations and Dynamical Systems | \`18.03\` — Differential Equations | Current MIT catalogue: **no formal prerequisite**; corequisite **Calculus II (GIR)**. Spring 2010 OCW syllabus: prerequisite **18.01**; corequisite **18.02**. | The old OCW structure could map to \`MTH-103\` as prerequisite and \`MTH-201\` as corequisite. The current listing does not support claiming either as a formal prerequisite. The programme must define its own calculus readiness from the MTH-301 scope. Linear algebra / 18.06 is not a formal prerequisite in either source checked. |
| \`PHY-202\` — Modern Physics and Quantum Foundations | \`8.04\` — Quantum Physics I | Current MIT catalogue: prerequisites **8.03 and (18.03 or 18.032)**. Spring 2013 OCW syllabus: **8.03 (or 6.013) and 18.03 (or 18.034)**. | A programme analogue must show that \`PHY-201\` covers the necessary 8.03-level physics and that \`MTH-301\` covers the relevant differential-equation preparation. \`MTH-202\` and \`MTH-203\` are not direct formal prerequisites in the cited 8.04 offerings. Upstream physics/calculus preparation for MIT 8.03 is not a direct 8.04 prerequisite. |

For 8.04, the Spring 2013 syllabus discusses mechanics, electricity and magnetism, and waves at the level of 8.01, 8.02 and 8.03 as background. That statement is separate from its formal prerequisites. In particular, 8.02 and 18.02 must not be reported as direct 8.04 prerequisites merely because they can be upstream preparation for the required courses.

The report therefore treats the MIT courses as optional comparators. It does not push the programme toward MIT alignment. The programme scope and learning outcomes determine internal readiness; an MIT course's requirement is copied only after the programme owner chooses the exact offering as a reference resource.

---

## 4. Corequisite audit

Corequisites are not prerequisite arrows. The initial catalogue declared six. After the accepted PC-03 decision, MTH-302 no longer declares MTH-301 as a corequisite; MTH-301 is now non-mandatory recommended preparation. The current catalogue declares five corequisites:

| Course | Declared corequisite | Audit | Finding |
|---|---|---|---|
| \`PHY-101\` | \`MTH-103\` | **RETAIN** | Calculus is appropriately developed alongside mechanics and thermal modelling. The catalogue should specify which calculus outcomes are needed during which physics units. |
| \`CSC-101\` | \`MTH-102\` | **REVIEW / RECLASSIFY** | Introductory C++ programming and computational thinking do not inherently depend on a simultaneous discrete-mathematics course. Logic and discrete structures are useful, but unless the two courses are intentionally integrated, make \`MTH-102\` recommended preparation or leave it as a later prerequisite for courses that need it. |
| \`EEE-201\` | \`MTH-301\` | **RETAIN, WITH EVIDENCE** | Circuit transients and dynamic circuit models can use differential equations. Concurrent study is defensible if the course explicitly teaches those topics in coordination with \`MTH-301\`. |
| \`SYS-201\` | \`CSC-202\` | **REVIEW** | Software construction, build, testing and maintenance support systems programming. The catalogue does not establish that they must be studied concurrently. Keep only if both courses share integrated work; otherwise decide whether \`CSC-202\` is prerequisite or recommended preparation. |
| \`DES-101\` | \`HUM-101\` | **REVIEW** | Technical communication supports requirements and specification. A corequisite is defensible if the two courses deliberately co-develop requirements writing and technical explanation; otherwise it is recommended preparation. |

The architecture requires every corequisite to have a genuine concurrent-dependence or integrated-learning rationale. The remaining five declarations need the observable evidence specified under PC-03 before course specifications are finalised. The MTH-302 decision is already applied: its current scope does not establish a concurrent dependency on differential equations, so MTH-301 is recommended preparation only.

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
| \`MTH-102\` | \`MTH-101 → MTH-102\` — **KEEP**: establishes the algebraic and symbolic fluency expected in a first discrete-mathematics course. |
| \`MTH-103\` | \`MTH-101 → MTH-103\` — **KEEP**: algebra, functions and trigonometry are the necessary precalculus foundation. |
| \`MTH-201\` | \`MTH-103 → MTH-201\` — **KEEP**: single-variable calculus is the foundation for multivariable and vector calculus. |
| \`MTH-202\` | \`MTH-101 → MTH-202\` — **REMOVE — REDUNDANT**: \`MTH-103\` already requires \`MTH-101\`; this edge was removed under PC-02. \`MTH-103 → MTH-202\` — **KEEP**: the present programme scope of linear algebra and complex methods does not require multivariable calculus. If the programme later chooses a particular MIT 18.06 offering as its reference, map that offering's exact formal preparation separately; the current catalogue and Spring 2010 OCW offering do not state the same requirement. |
| \`MTH-203\` | \`MTH-102 → MTH-203\` — **KEEP**: sets, counting and logical reasoning support probability spaces and discrete probability. \`MTH-103 → MTH-203\` — **KEEP**: calculus supports continuous distributions and calculus-based probability/statistics. |
| \`MTH-301\` | \`MTH-103 → MTH-301\` — **KEEP AS THE BASELINE KNOWLEDGE DEPENDENCY**: single-variable calculus is the mathematical basis for ordinary differential equations. This direct edge was removed as transitive under PC-02 because the baseline catalogue also required \`MTH-202\`; restore it if the MTH-202 gate is removed. \`MTH-202 → MTH-301\` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if an MTH-301 entry-unit assessment requires the learner to use MTH-202 vector-space, matrix or eigenstructure outcomes before MTH-301 teaches or refreshes them. Otherwise remove this gate, restore \`MTH-103\` as the prerequisite, and teach the narrower matrix methods needed for state-space analysis within MTH-301. MIT 18.03 does not make 18.06 a formal prerequisite. |
| \`MTH-302\` | \`MTH-103 → MTH-302\` — **REMOVE — REDUNDANT**: \`MTH-202\` already requires \`MTH-103\`. \`MTH-202 → MTH-302\` — **KEEP**: linear algebra and complex/matrix methods are central to numerical linear algebra and scientific computing. \`CSC-101 → MTH-302\` — **KEEP**: the course explicitly requires reproducible computational work. |
| \`MTH-303\` | \`MTH-201 → MTH-303\` — **KEEP**: calculus-based modelling and optimisation. \`MTH-203 → MTH-303\` — **KEEP**: uncertainty and statistical reasoning. \`MTH-302 → MTH-303\` — **KEEP**: numerical methods support computational optimisation and model validation. |

### PHY — Physics

| Target | Edge-by-edge result |
|---|---|
| \`PHY-101\` | \`MTH-101 → PHY-101\` — **KEEP**: algebraic, functional and trigonometric fluency is necessary for introductory quantitative physics. |
| \`PHY-201\` | \`PHY-101 → PHY-201\` — **KEEP**: prior mechanics and thermal-physics foundations. \`MTH-201 → PHY-201\` — **KEEP**: multivariable/vector calculus supports fields and integral theorems. |
| \`PHY-202\` | \`PHY-201 → PHY-202\` — **KEEP**: E&M and wave foundations are relevant to modern and quantum physics. \`MTH-202 → PHY-202\` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if a required PHY-202 entry assessment uses vector-space, inner-product or eigenvalue methods from MTH-202 before PHY-202 teaches or refreshes them; otherwise teach the necessary quantum-state linear algebra within PHY-202. \`MTH-203 → PHY-202\` — **REVIEW AS A PROGRAMME-ONLY GATE**: retain only if a required PHY-202 entry assessment depends on probability/statistical methods at MTH-203 level before PHY-202 teaches or refreshes them; otherwise make it recommended preparation or teach the necessary probability within PHY-202. Neither edge is implied by MIT 8.04's direct formal prerequisites. |
| \`PHY-301\` | \`PHY-101 → PHY-301\` — **REMOVE — REDUNDANT**: \`PHY-202\` already requires \`PHY-201\`, which requires \`PHY-101\`. \`PHY-202 → PHY-301\` — **KEEP**: quantum and modern-physics foundations support band and semiconductor physics. \`MTH-203 → PHY-301\` — **REMOVE — REDUNDANT**: \`PHY-202\` already requires \`MTH-203\`. |
| \`PHY-401\` | \`PHY-202 → PHY-401\` — **REMOVE — REDUNDANT**: \`PHY-301\` already requires \`PHY-202\`. \`PHY-301 → PHY-401\` — **REMOVE — REDUNDANT**: the direct \`CPE-302\` path already includes \`EEE-202\`, which requires \`PHY-301\`. \`EEE-202 → PHY-401\` — **REMOVE — REDUNDANT**: \`CPE-302\` already requires \`EEE-202\`. \`EEE-301 → PHY-401\` — **REMOVE — REDUNDANT**: both \`EEE-302\` and \`EEE-401\` already require \`EEE-301\`. \`EEE-302 → PHY-401\` — **KEEP**: instrumentation and measurement are directly relevant to calibration, readout and benchmarking. \`EEE-401 → PHY-401\` — **KEEP**: control systems are relevant to device control and calibration. \`CPE-302 → PHY-401\` — **KEEP**: embedded control and hardware/software interfaces support the platform-engineering scope. |

### CSC — Computer science

| Target | Edge-by-edge result |
|---|---|
| \`CSC-101\` | \`MTH-101 → CSC-101\` — **KEEP**: algebra and functions support numerical representation and program reasoning. |
| \`CSC-201\` | \`CSC-101 → CSC-201\` — **KEEP**: programming competence is required to implement data structures and algorithms. \`MTH-102 → CSC-201\` — **KEEP**: discrete structures and proof support complexity and correctness reasoning. |
| \`CSC-202\` | \`CSC-101 → CSC-202\` — **KEEP**: software construction and testing build on programming fundamentals. |
| \`CSC-301\` | \`CSC-201 → CSC-301\` — **KEEP**: advanced algorithms build on data structures and algorithmic foundations. \`MTH-102 → CSC-301\` — **REMOVE — REDUNDANT**: \`CSC-201\` already requires \`MTH-102\`. |
| \`CSC-302\` | \`CSC-101 → CSC-302\` — **REMOVE — REDUNDANT**: \`CPE-201\` has a prerequisite path through \`CPE-101\` and \`CSC-101\`. \`MTH-102 → CSC-302\` — **REMOVE — REDUNDANT**: the \`CPE-201\` path includes \`CPE-101\`, which requires \`MTH-102\`. \`CPE-201 → CSC-302\` — **REVIEW**: processor and ISA knowledge is useful for a machine-code backend, but formal languages, automata and computability do not inherently require a prior architecture course. Keep it as a hard gate only if machine-specific translation is a substantial assessed part of the course; otherwise teach an abstract target machine or make architecture recommended preparation. |
| \`CSC-303\` | \`CSC-201 → CSC-303\` — **KEEP**: data structures, algorithms and programming support quantum algorithm implementation and simulation. \`MTH-202 → CSC-303\` — **REMOVE — REDUNDANT**: \`PHY-202\` already requires \`MTH-202\`. \`MTH-203 → CSC-303\` — **REMOVE — REDUNDANT**: \`PHY-202\` already requires \`MTH-203\`. \`PHY-202 → CSC-303\` — **KEEP**: quantum physical and mathematical foundations are central to quantum information and simulation. |

### EEE — Electrical and electronic engineering

| Target | Edge-by-edge result |
|---|---|
| \`EEE-201\` | \`PHY-201 → EEE-201\` — **KEEP**: electric and magnetic fields provide physical context for circuit theory. \`MTH-103 → EEE-201\` — **REMOVE — REDUNDANT**: \`PHY-201\` already requires \`MTH-201\`, which requires \`MTH-103\`. \`MTH-202 → EEE-201\` — **KEEP**: complex arithmetic and matrix methods support circuit analysis. |
| \`EEE-202\` | \`EEE-201 → EEE-202\` — **KEEP**: electronic circuits build on circuit laws and network analysis. \`PHY-301 → EEE-202\` — **KEEP**: semiconductor physics supports device-level explanation of diodes and transistors. \`CPE-101 → EEE-202\` — **KEEP, SUBJECT TO SCOPE**: digital logic is useful for the stated logic-interface content; the course specification should identify the interface outcomes that require it. |
| \`EEE-301\` | \`EEE-201 → EEE-301\` — **KEEP**: signals and systems build on circuit and system models. \`MTH-202 → EEE-301\` — **REMOVE — REDUNDANT**: \`EEE-201\` already requires \`MTH-202\`. \`MTH-203 → EEE-301\` — **KEEP**: probability supports stochastic signals and noise. \`MTH-301 → EEE-301\` — **KEEP**: differential equations support continuous-time systems, dynamics and transform methods. |
| \`EEE-302\` | \`EEE-201 → EEE-302\` — **REMOVE — REDUNDANT**: \`EEE-301\` already requires \`EEE-201\`. \`EEE-301 → EEE-302\` — **KEEP**: measurement and instrumentation build on signal and system concepts. \`MTH-203 → EEE-302\` — **REMOVE — REDUNDANT**: \`EEE-301\` already requires \`MTH-203\`. |
| \`EEE-401\` | \`EEE-301 → EEE-401\` — **KEEP**: control systems build on signals and systems. \`MTH-301 → EEE-401\` — **REMOVE — REDUNDANT**: \`EEE-301\` already requires \`MTH-301\`. \`MTH-202 → EEE-401\` — **REMOVE — REDUNDANT**: \`EEE-301\` already requires \`MTH-202\`. |

### CPE — Computer engineering

| Target | Edge-by-edge result |
|---|---|
| \`CPE-101\` | \`CSC-101 → CPE-101\` — **KEEP**: programming and number representation support digital design and verification. \`MTH-102 → CPE-101\` — **KEEP**: Boolean logic and discrete reasoning support digital systems. |
| \`CPE-201\` | \`CPE-101 → CPE-201\` — **KEEP**: computer organisation builds on digital logic and sequential systems. |
| \`CPE-301\` | \`CPE-101 → CPE-301\` — **REMOVE — REDUNDANT**: \`CPE-201\` already requires \`CPE-101\`. \`CPE-201 → CPE-301\` — **REVIEW**: the declared scope is HDL, verification and FPGA implementation; it does not explicitly say that computer-architecture knowledge is required. Retain this edge only if the assessed FPGA work includes processor/datapath implementation. \`CSC-202 → CPE-301\` — **KEEP**: software construction and testing practice support testbenches and reproducible design verification. |
| \`CPE-302\` | \`CPE-201 → CPE-302\` — **REMOVE — REDUNDANT**: \`SYS-201\` already requires \`CPE-201\`. \`SYS-201 → CPE-302\` — **KEEP**: systems programming and machine interfaces support firmware and hardware-facing software. \`EEE-202 → CPE-302\` — **KEEP**: electronic-device and circuit knowledge supports peripheral interfaces and low-voltage hardware. |
| \`CPE-401\` | \`CPE-301 → CPE-401\` — **KEEP**: hardware-description and verification knowledge is needed for co-design. \`CPE-302 → CPE-401\` — **KEEP**: embedded-system knowledge is needed for hardware/software integration. \`SYS-301 → CPE-401\` — **KEEP**: operating systems and concurrency support system-level integration. \`DES-301 → CPE-401\` — **REMOVE — REDUNDANT**: \`DES-302\` already requires \`DES-301\`. \`DES-302 → CPE-401\` — **KEEP**: trade-offs, risk and project execution support integrated engineering design. \`EEE-302 → CPE-401\` — **REMOVE — REDUNDANT**: \`DES-302\` requires \`DES-301\`, which already requires \`EEE-302\`. |
| \`CPE-402\` | \`CPE-201 → CPE-402\` — **REMOVE — REDUNDANT**: \`CPE-401\` inherits \`CPE-201\` through its \`CPE-301\` / \`CPE-302\` dependency paths. \`CPE-401 → CPE-402\` — **REVIEW / PROPOSE REMOVE**: advanced architecture does not obviously require a prior hardware/software co-design integration course. The current scope emphasises microarchitecture, memory hierarchy, parallel execution and performance modelling. \`CPE-201\` is the clear foundation; \`CPE-301\` may be useful or required only if the course includes an RTL/FPGA implementation component. |

### SYS — Systems

| Target | Edge-by-edge result |
|---|---|
| \`SYS-201\` | \`CSC-101 → SYS-201\` — **REMOVE — REDUNDANT**: \`CPE-201\` inherits \`CSC-101\` through \`CPE-101\`. \`CPE-201 → SYS-201\` — **KEEP**: machine organisation and architecture are central to the machine interface. |
| \`SYS-301\` | \`SYS-201 → SYS-301\` — **KEEP**: operating systems build on machine-interface and systems-programming concepts. \`CSC-202 → SYS-301\` — **KEEP**: software construction, testing and maintenance support systems implementation. \`MTH-102 → SYS-301\` — **REMOVE — REDUNDANT**: \`SYS-201\` inherits \`MTH-102\` through \`CPE-201\` and \`CPE-101\`. |
| \`SYS-302\` | \`SYS-201 → SYS-302\` — **KEEP**: network software and protocol implementation build on systems programming. \`MTH-102 → SYS-302\` — **REMOVE — REDUNDANT**: the \`SYS-201\` prerequisite path already includes \`MTH-102\`. |
| \`SYS-401\` | \`SYS-301 → SYS-401\` — **KEEP**: performance and secure-system analysis require operating-system knowledge. \`SYS-302 → SYS-401\` — **KEEP**: network and protocol knowledge is required for system-level security and reliability analysis. \`EEE-302 → SYS-401\` — **KEEP**: measurement and instrumentation support profiling and performance evidence. \`MTH-203 → SYS-401\` — **REMOVE — REDUNDANT**: \`EEE-302\` inherits \`MTH-203\` through \`EEE-301\`. \`CSC-202 → SYS-401\` — **REMOVE — REDUNDANT**: \`SYS-301\` already requires \`CSC-202\`. |
| \`SYS-402\` | \`SYS-401 → SYS-402\` — **KEEP**: distributed architecture builds on systems performance, reliability and security. |

### DES and HUM — Design and humanities

| Target | Edge-by-edge result |
|---|---|
| \`DES-301\` | \`DES-101 → DES-301\` — **KEEP**: build/test/verification work needs requirements and specification. \`CSC-202 → DES-301\` — **KEEP**: software construction supports reproducible testing. \`EEE-302 → DES-301\` — **KEEP**: measurement and experimental analysis support verification evidence. |
| \`DES-302\` | \`DES-101 → DES-302\` — **REMOVE — REDUNDANT**: \`DES-301\` already requires \`DES-101\`. \`DES-301 → DES-302\` — **KEEP**: trade-off and project execution work builds on requirements-led implementation and verification. |
| \`DES-401\` | \`CPE-401 → DES-401\` — **KEEP**: the capstone requires prior hardware/software integration experience. \`DES-302 → DES-401\` — **REMOVE — REDUNDANT**: \`CPE-401\` already requires \`DES-302\`. \`HUM-201 → DES-401\` — **KEEP**: engineering ethics and professional responsibility are relevant to project decisions and defence. \`SYS-401 → DES-401\` — **KEEP**: systems performance, reliability and security support an integrated engineering capstone. |
| \`HUM-201\` | \`HUM-101 → HUM-201\` — **KEEP**: ethical/professional analysis benefits from technical communication, evidence evaluation and critical reasoning. |

There are no hard prerequisite edges for \`DES-101\`, \`HUM-101\`, \`HUM-102\`, \`HUM-103\`, or \`HUM-104\`; their entry-point status is intentional. \`MTH-101\` is the mathematical root.

---

## 6. Structural checks and diagnosis

### 6.1 Cycles

**PASS.** A topological sort processes all 45 course nodes. No directed cycle exists among the 100 hard prerequisite edges.

Corequisites are not included in that DAG calculation. They describe concurrent relationships and require their own readiness rules; treating them as ordinary prerequisite arrows would misrepresent their meaning.

### 6.2 Missing foundations

**PASS at catalogue-graph level.** Every referenced prerequisite and corequisite code exists. There are six legitimate roots, and the graph has a coherent progression from foundational mathematics, programming, design and communication into later technical courses.

This is a structural result, not proof that all eventual course outcomes are taught. Course specifications must still identify each required knowledge item and its readiness evidence. The conditional MIT analogue review identifies three relationships that should be resolved before detailed course specifications are generated.

### 6.3 Unjustified or over-strong prerequisites

**FAIL pending correction.** The graph includes 32 prerequisite edges that are transitively implied by other hard prerequisites. In addition, the scope does not yet fully justify several hard gates:

- \`MTH-202 → MTH-301\`: linear algebra is useful for some differential-equation systems, but the catalogue does not show why the full course must be completed first. It also conflicts with the supplied 18.03 reference distinction.
- \`MTH-202 → PHY-202\` and \`MTH-203 → PHY-202\`: neither appears in the formal 8.04 prerequisite list. Retain only if this programme's own quantum outcomes establish the need.
- \`CPE-201 → CSC-302\`: needed only if the course's machine-specific backend requires prior architecture knowledge.
- \`CPE-201 → CPE-301\`: not clearly justified by a generic HDL/verification/FPGA scope.
- \`CPE-401 → CPE-402\`: likely excessive for advanced computer architecture.
- \`MTH-103 → MTH-202\`: insufficient as the sole calculus-level readiness basis if \`MTH-202\` is intended to follow the cited MIT 18.06 offering.

These are not all confirmed errors. They are review items where the catalogue's current course scope does not justify a hard gate or where the intended external-course analogue has not been recorded.

### 6.4 Excessive chains

**FAIL pending correction.** The maximum chain is ten edges. A long route into \`DES-401\` may be justified by its capstone role. The same route into \`CPE-402\` is not explained by its stated scope and seems to impose integration, measurement and project-management requirements on advanced architecture without a clear knowledge dependency.

The graph is a prerequisite DAG, not a fixed semester plan. A ten-edge path does not itself imply ten sequential semesters. Nonetheless, each edge is a hard gate in the current catalogue and can materially delay self-study progression; it must have a knowledge-based reason.

### 6.5 Unnecessary duplication

**FAIL pending correction.** There are 32 direct edges for which the target already has another prerequisite path containing the same course. Architecture §5.6 explicitly requires these to be removed unless a specific reason justifies retaining them.

The 32 structurally redundant edges removed from the catalogue are:

\`\`\`text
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
\`\`\`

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

The table in §6.6 is the accepted **baseline audit verdict** for the original Prompt 8 input. The catalogue was then changed only in the ways accepted by the programme owner: PC-02 was applied, and the MTH-302/MTH-301 corequisite was reclassified.

| Current-state measure | Result |
|---|---|
| Course nodes | 45 |
| Prerequisite edges | 68 (down from 100) |
| Corequisites | 5 (down from 6) |
| Unknown prerequisite/corequisite codes | 0 |
| Topological sort | All 45 nodes processed |
| Cycles | 0 |
| Remaining transitive/redundant edges | 0 |
| Longest prerequisite path | 10 edges / 11 courses |

**Current-state six-check result:**

| Check | Result | Evidence / reason |
|---|---|---|
| 1. Graph integrity | **PASS** | 45 nodes; 68 current prerequisite edges; five corequisites; all endpoints resolve. |
| 2. MIT prerequisite reconciliation | **PASS — no adopted MIT mappings** | No MIT course number or external formal prerequisite is claimed. The three reference cases remain accurately distinguished by offering. |
| 3. Directed acyclic graph / cycle check | **PASS** | Topological sort processes all 45 nodes; no directed prerequisite cycles. |
| 4. Foundation coverage / missing-node check | **PASS at graph level** | Six intended roots; no dangling dependencies. Detailed course-outcome evidence remains a later specification task. |
| 5. Necessity and justification of hard prerequisites | **NEEDS REVIEW** | The 32 transitive edges are resolved. Remaining programme-only questions are isolated in PC-01, PC-04 and PC-05 and must be resolved against explicit learning and assessment criteria. |
| 6. Chain length and duplication | **PASS, with one pending course-specific decision** | No redundant edges remain. A ten-edge chain is not inherently defective in a self-paced DAG. The route into CPE-402 still requires the PC-04 decision; path length alone is not grounds for deleting a prerequisite. |



---

## 7. Remaining decisions and proposed corrections

The programme owner has already accepted and applied:
- **PC-02:** all 32 transitive prerequisite edges removed from the catalogue.
- **PC-03 (MTH-302 only):** \`MTH-301\` changed from corequisite to recommended preparation for \`MTH-302\`.

The catalogue remains a draft. The following items remain unresolved and are not applied.

### PC-01 — Decide whether to adopt three MIT offerings as explicit reference resources

The catalogue currently does **not** adopt MIT course numbers. The programme's courses are independently designed unless the programme owner explicitly decides otherwise. An MIT prerequisite is a property of a selected MIT offering, not proof of a universal mathematical or engineering requirement.

For the current MTH-202 scope, \`MTH-103 → MTH-202\` is **KEEP**. Vector spaces, transformations, eigenstructure, inner products and complex methods do not inherently require multivariable calculus. The course may use MIT material as a resource without copying the associated formal prerequisite as a programme gate.

There are two choices:

**Option A — Explicit MIT resource alignment**

If the programme owner elects to use MIT 18.06, 18.03 and 8.04 as explicit reference offerings, first identify the exact offering/version for each course. The official requirements differ between current catalogue entries and archived OCW terms:

1. **MTH-202 / MIT 18.06:** the current MIT catalogue states Calculus II (GIR); Spring 2010 OCW states 18.02 Multivariable Calculus. If using the current catalogue offering, \`MTH-103\` may be the programme equivalent only after its course specification verifies the full Calculus II preparation. If using Spring 2010 OCW, \`MTH-201\` is the closer analogue to 18.02. Do not select \`MTH-201\` by default or imply it is a universal linear-algebra prerequisite.
2. **MTH-301 / MIT 18.03:** the current catalogue has no formal prerequisite and lists Calculus II (GIR) as a corequisite. Spring 2010 OCW states 18.01 prerequisite and 18.02 corequisite. For that historical offering, the programme analogues could be \`MTH-103\` prerequisite and \`MTH-201\` corequisite. If using the current catalogue, map its Calculus II corequisite only after confirming what preparation MTH-301 actually needs. Do not require \`MTH-202\` because MIT 18.06 is not a formal prerequisite for 18.03.
3. **PHY-202 / MIT 8.04:** the current catalogue states 8.03 and either 18.03 or 18.032; Spring 2013 OCW states 8.03 (or 6.013) and 18.03 (or 18.034). \`PHY-201\` may be the programme analogue to the required physics course only if its specified learning outcomes cover the relevant 8.03-level foundations. \`MTH-301\` may be an analogue to 18.03 only if its specified syllabus matches the required differential-equation preparation. The exact programme gate must be justified from those mappings; neither \`MTH-202\` nor \`MTH-203\` should be imposed as a supposed 8.04 formal prerequisite.

The 18.06 / 18.03 / 8.04 course mappings and their programme equivalents must be recorded explicitly. A selected MIT offering's formal prerequisite, corequisite and recommended preparation must remain separate fields. Any stricter internal readiness gate must be labelled as a programme decision.

**Option B — Keep all three as independently designed programme courses**

Do not assign MIT course numbers as adopted mappings. Keep \`MTH-103\` as the MTH-202 prerequisite. Resolve the MTH-301 and PHY-202 gates using the observable programme-only conditions in PC-05. MIT requirements remain comparative reference information only.

Neither option is assumed or preferred by this report.

### PC-02 — Remove the 32 transitive edges

<badge color="success">Applied</badge>

All 32 edges enumerated in §6.5 have been removed from \`degree/course-catalogue.md\`. The current graph has 68 prerequisite edges and zero remaining transitive/redundant edges. No underlying knowledge was deleted; only duplicate course-completion declarations were removed. The edge-by-edge baseline audit remains in §5 for traceability.

### PC-03 — Resolve the five remaining corequisites with observable criteria

The MTH-302/MTH-301 relationship has already been reclassified as recommended preparation. Resolve the remaining five as follows:

| Current relationship | Keep as a corequisite only if the course specification contains this observable evidence | Otherwise |
|---|---|---|
| \`PHY-101 / MTH-103\` | At least one assessed PHY-101 unit uses a calculus method (for example, differentiation or integration) before a learner could reasonably complete MTH-103, and the two courses explicitly coordinate instruction and a shared or cross-referenced exercise using that method. | If calculus is needed before the relevant PHY-101 unit begins, make it a prerequisite; if useful but not necessary, make it recommended preparation. |
| \`CSC-101 / MTH-102\` | A CSC-101 outcome and at least one CSC-101 assessment explicitly assess a discrete-mathematics concept taught in a coordinated MTH-102 unit, with the same concept developed across both courses. | Make MTH-102 recommended preparation; CSC-101 must teach any logic or discrete concept it needs at entry. |
| \`EEE-201 / MTH-301\` | An EEE-201 assessed transient-analysis task requires differential-equation methods, and the matching method is taught in MTH-301 concurrently before that EEE-201 task is attempted. | If the method is needed from the beginning, make MTH-301 a prerequisite; if the circuit course teaches the required method itself or does not need it, make MTH-301 recommended preparation or remove the relation. |
| \`SYS-201 / CSC-202\` | At least one identified assignment is jointly mapped to an outcome in each course, and the learner must develop the two bodies of knowledge concurrently to complete that assignment. | If CSC-202 skills are required at SYS-201 entry, make CSC-202 a prerequisite; otherwise make it recommended preparation. |
| \`DES-101 / HUM-101\` | A shared assessed deliverable requires the learner to apply HUM-101 technical communication/research outcomes while producing DES-101 requirements or specifications, with both courses explicitly coordinating feedback and instruction. | Make HUM-101 recommended preparation. |

A timetable preference or convenient same-stage placement is not enough to justify a corequisite.

### PC-04 — Replace the CPE-402 integration gate with a testable implementation criterion

The current CPE-402 prerequisite \`CPE-401\` is not justified by the catalogue's architecture/performance scope. Replace it with \`CPE-201\` as the foundational architecture prerequisite.

Retain \`CPE-301\` as an additional hard prerequisite **if and only if** the CPE-402 assessment contains at least one required submission in which the learner writes synthesizable Verilog and demonstrates its operation on an FPGA target. If every practical task is simulation-only, analytical, or performance-model-based, CPE-301 is not a prerequisite; CPE-201 is the sole architecture prerequisite.

Do not retain CPE-401 as a prerequisite under either branch unless the CPE-402 outcomes are materially expanded to require prior integrated hardware/software co-design and the assessment explicitly tests that prior capability.

### PC-05 — Apply observable criteria to the remaining scope-dependent prerequisites

| Current edge | Retain as a hard prerequisite only if the course specification contains this observable criterion | If the criterion is absent |
|---|---|---|
| \`CPE-201 → CPE-301\` | At least one required CPE-301 project implements a processor component — a datapath, control unit, or instruction-decode stage — in HDL, and the assessment assumes the corresponding CPE-201 architecture knowledge rather than teaching it within CPE-301. | Remove CPE-201 as a prerequisite for CPE-301. CPE-101 and CSC-202 remain the relevant foundations for generic HDL/verification/FPGA work. |
| \`CPE-201 → CSC-302\` | A required CSC-302 compiler project generates code for the specific ISA taught in CPE-201, and the assessment requires ISA-specific instruction encoding, addressing or ABI knowledge that CSC-302 does not teach. | Remove CPE-201 as a hard gate; teach an abstract target machine or the minimum required ISA concepts in CSC-302. |
| \`CPE-101 → EEE-202\` | At least one assessed EEE-202 circuit/interface task requires the learner to derive or implement a Boolean, combinational or sequential digital interface using prior CPE-101 outcomes that EEE-202 does not teach. | Remove CPE-101 as a hard gate; teach the required interface concepts within EEE-202. |
| \`MTH-202 → MTH-301\` (Option B only) | Before teaching the relevant method, MTH-301 has an entry-unit assessment that requires the learner to use linear-algebra outcomes from MTH-202 (for example, eigenstructure or matrix representations) without teaching or reviewing those methods in MTH-301. | Remove MTH-202 as a prerequisite and restore \`MTH-103\` as the prerequisite; teach the narrower matrix methods needed for state-space work inside MTH-301. |
| \`MTH-202 → PHY-202\` (Option B only) | A required PHY-202 entry assessment uses vector-space, inner-product or eigenvalue methods from MTH-202 before PHY-202 teaches or refreshes those methods. | Remove MTH-202 as a prerequisite; teach the required quantum-state linear algebra inside PHY-202. |
| \`MTH-203 → PHY-202\` (Option B only) | A required PHY-202 entry assessment uses probability/statistical methods at the level of MTH-203 before PHY-202 teaches or refreshes them. | Remove MTH-203 as a prerequisite; place it as recommended preparation if it still improves study. |

A topic's appearance in a course is not, by itself, sufficient for a hard prerequisite. The target course must depend on prior mastery before it teaches the topic, and that dependence must be visible in an entry outcome or assessment.

### 7.6 What-if DAG validation of the proposed correction set

A what-if cycle check was run on the **current 68-edge graph** after the applied PC-02 and MTH-302 changes. The test exhaustively enumerated the alternative branches below. Corequisites are recorded separately and are not treated as prerequisite arrows.

- **Option A (illustrative historical-OCW alignment bundle):** the tested graph models the candidate changes `MTH-202 ← MTH-201`, `MTH-301 ← MTH-103` with `MTH-201` corequisite, and `PHY-202 ← PHY-201, MTH-301`. This is one possible programme mapping based on the historical OCW requirements, not a model of every possible current-catalogue alignment. If the programme owner selects the current MIT catalogue rather than those archived offerings, rerun the exact graph test after mapping the current Calculus II / Physics II requirements to programme outcomes.
- **Option B (independent courses):** the existing MTH-202, MTH-301 and PHY-202 relationships remain subject to the three observable tests in PC-05.
- Each relevant conditional PC-05 edge is enumerated as either retained (criterion met) or removed (criterion not met).
- CPE-402 is tested both without CPE-301 and with CPE-301 as an additional prerequisite under the FPGA assessment condition.
- PC-02 remains applied in all branches.

**Results for the stated historical-OCW candidate bundle and independent-course alternative:**

| Scenario family | Conditional edges varied | Variants tested | Prerequisite-edge count across variants | Cycles |
|---|---:|---:|---:|---:|
| Option A — MIT alignment | 3 | 16 | 64–68 | 0 |
| Option B — independent courses | 6 | 128 | 62–69 | 0 |
| **Total** | — | **144** | **62–69** | **0** |

All 144 variants processed all 45 course nodes in a topological sort. **Every tested correction combination remains a DAG.** Therefore the proposed changes do not introduce a prerequisite cycle under either PC-01 option or any combination of the checkable PC-04/PC-05 conditions.

This is a structural what-if result, not approval of any conditional edge. After the programme owner resolves PC-01 and the course specifications establish which observable criteria are met, regenerate and revalidate the exact final graph before Prompt 9.

---

## 8. Official MIT sources checked

All sources below are MIT-owned official pages. The OCW syllabi are identified by their actual offering term; the current Course Catalogue pages are treated separately.

1. [MIT Course Catalogue — Physics (Course 8)](https://catalog.mit.edu/subjects/8/) — current listings for 8.03 and 8.04, including the current 8.04 prerequisite wording.
2. [MIT Course Catalogue — Mathematics (Course 18)](https://catalog.mit.edu/subjects/18/) — current listings for 18.03 and 18.06.
3. [MIT OCW — 8.04 Quantum Physics I, Spring 2013 syllabus](https://www.ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2013/pages/syllabus/) — formal prerequisite list and the separate “Who Should Take 8.04” background statement.
4. [MIT OCW — 18.03 Differential Equations, Spring 2010 syllabus](https://www.ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/syllabus/) — 18.01 prerequisite and 18.02 corequisite.
5. [MIT OCW — 18.03SC Differential Equations, Fall 2011 syllabus](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/syllabus/syllabus/) — confirms the older 18.01 prerequisite / 18.02 corequisite wording and identifies 18.01SC / 18.02SC as useful OCW preparation.
6. [MIT OCW — 18.06 Linear Algebra, Spring 2010 syllabus](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/syllabus/) — Multivariable Calculus (18.02) as the stated prerequisite.

**Verification date:** 2026-12-03. Recheck MIT's current catalogue and the exact selected OCW offering when course specifications are written; do not assume an archived syllabus and the current catalogue use identical wording.

---

## 9. Approval gate

Prompt 8 has produced this revised draft graph and validation report. PC-02 and the MTH-302 part of PC-03 have been applied to the Prompt 7 draft; no other conditional change has been applied. The catalogue remains **Draft — awaiting programme-owner approval**. This report also remains **Draft — awaiting programme-owner approval**.

The immediate unresolved programme-owner decision is whether MTH-202, MTH-301 and PHY-202 should explicitly adopt MIT 18.06, 18.03 and 8.04 as reference offerings (PC-01 Option A), or remain independently designed programme courses (Option B). The exact current MIT offering must be specified if Option A is selected.

After that decision, resolve the observable PC-03, PC-04 and PC-05 criteria, apply only the accepted catalogue changes, and re-run the graph validation against the resulting exact catalogue revision. Do not proceed to Prompt 9, degree-plan construction or course specification generation until the catalogue and this graph have both been explicitly approved.
