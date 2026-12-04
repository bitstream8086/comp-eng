# Four-Stage Curriculum Map

**Status:** Approved — programme-owner approval recorded 2026-12-04. This is the approved four-stage curriculum map, not a detailed degree plan.

**Revision:** `0.1.1` (approved).

**Authority:** Prepared under the approved Curriculum Bible. The academic framework remains the highest academic authority; the curriculum architecture, stream architecture, catalogue and prerequisite graph retain authority within their respective scopes.

**Purpose:** Allocate all 45 courses in the approved catalogue across the four academic stages, show their stream roles and shared foundations, preserve the approved prerequisite structure, and connect course progression to the programme's graduation evidence.

**Change note:** Review revision `0.1.1` corrects the recommended-preparation table structure and aligns all eleven entries with the approved catalogue. Course allocations, requirement classifications, hard prerequisites, capability mappings and deferred degree-plan decisions are unchanged.

**Approval basis:** The full-text Curriculum Bible was approved by the programme owner on 2026-12-04. Its approved text revision is `draft-2`, pre-approval blob `21696ecd48c5984812bc2fddec725d538d63873a`; the approval record is in `governance/00-curriculum-bible.md`.

---

## 1. How to read this map

### 1.1 Stage is not course level

The four stages organise prerequisite-driven progression. Course levels 100, 200, 300 and 400 describe intellectual demand; they do not assign calendar years or semesters. A course may therefore sit in a stage different from the stage a reader might guess from its level. The map uses the approved hard prerequisites first, then the broad stage emphases in the academic framework.

The placement of **EEE-202 (Level 200) in Stage 3** is deliberate: its approved hard prerequisites include **PHY-301 (Level 300)**. Moving EEE-202 to Stage 2 would contradict the approved catalogue and graph. Its course level remains 200.

### 1.2 Catalogue affiliation and course role

Each course retains exactly the catalogue's one stream affiliation:

- **CE:** primary engineering progression and overall programme priority.
- **Q:** supporting quantum specialisation, subordinate to CE.
- **CP:** competitive-programming progression.
- **LANG:** required language and reading progression.
- **foundation:** a catalogue affiliation for shared mathematics and physics courses required by CE and Q. It is not a fifth management stream.

A course can serve another stream without changing its one catalogue affiliation. The common programme core, HUM-101 and HUM-201, applies to all streams even though the catalogue affiliation is CE. CSC-201 is CP-owned but is also a shared required foundation for CE and Q.

### 1.3 Requirement labels and dependencies

**Required**, **Elective** and **Optional** are requirement classifications, not course levels or lifecycle statuses. The hard-prerequisite column reproduces the approved catalogue relationship for each course. A recommended-preparation relationship is not a hard prerequisite and must not be used as a hidden entry gate.

No course is duplicated when it serves more than one stream. No hard prerequisite, corequisite, external institutional prerequisite, course scope or course code is created or changed by this map.

### 1.4 What this map does not decide

This provisional map does not allocate semesters, calendar dates, credits, notional hours, weekly workload, course-specific assessment weights or a timetable. It does not make stage labels additional mandatory gates. It does not create course specifications or teaching materials. Those decisions remain for the later degree plan and course-generation work, under their separate approval gates.

---

## 2. Programme allocation at a glance

### 2.1 Stage distribution

| Stage | Academic emphasis | Courses | Requirement composition | Level distribution |
|---|---|---:|---|---|
| **1 — Scientific and mathematical foundations** | Mathematical and physical foundations, first programming and digital reasoning, introductory design, technical communication, English/German and introductory algorithmic preparation. | 11 | 10 Required; 1 Optional | 11 Level 100 |
| **2 — Engineering foundations** | Multivariable mathematics, linear algebra, probability, fields and modern physics, core programming/software, circuits, architecture, machine-interface systems work and engineering ethics. | 11 | 11 Required | 11 Level 200 |
| **3 — Computer engineering systems** | Advanced mathematical foundations, semiconductors, algorithms, quantum information, electronic devices, signals and measurement, FPGA/embedded systems, operating systems/networks and engineering verification/design. | 16 | 16 Required | 15 Level 300; 1 Level 200 (`EEE-202`) |
| **4 — Advanced engineering** | Advanced control, integration, architecture, systems performance and distribution, quantum-device engineering, and the two-component capstone. | 7 | 7 Required | 7 Level 400 |
| **Total** | Four-stage progression; no semester allocation. | **45** | **44 Required; 0 Elective; 1 Optional** | 11 Level 100; 12 Level 200; 15 Level 300; 7 Level 400 |

Stage 1's optional course is `HUM-104`; it is not needed for graduation. All 44 Required courses appear once in the four-stage allocation.

### 2.2 Domain coverage

All eight academic domains are represented in the allocated course set. The counts below group courses by their primary-domain code; secondary-domain contributions remain recorded in the catalogue and knowledge architecture.

| Domain | Primary-domain courses | Count |
|---|---|---:|
| MTH — Mathematics | `MTH-101`, `MTH-102`, `MTH-103`, `MTH-201`, `MTH-202`, `MTH-203`, `MTH-301`, `MTH-302`, `MTH-303` | 9 |
| PHY — Physics | `PHY-101`, `PHY-201`, `PHY-202`, `PHY-301`, `PHY-401` | 5 |
| CSC — Computer science | `CSC-101`, `CSC-201`, `CSC-202`, `CSC-301`, `CSC-302`, `CSC-303` | 6 |
| EEE — Electrical and electronic engineering | `EEE-201`, `EEE-202`, `EEE-301`, `EEE-302`, `EEE-401` | 5 |
| CPE — Computer engineering | `CPE-101`, `CPE-201`, `CPE-301`, `CPE-302`, `CPE-401`, `CPE-402` | 6 |
| SYS — Systems | `SYS-201`, `SYS-301`, `SYS-302`, `SYS-401`, `SYS-402` | 5 |
| DES — Engineering design | `DES-101`, `DES-301`, `DES-302`, `DES-401` | 4 |
| HUM — Humanities and communication | `HUM-101`, `HUM-102`, `HUM-103`, `HUM-104`, `HUM-201` | 5 |
| **Total** | **All catalogue courses** | **45** |

### 2.3 Stream-owner distribution

| Catalogue affiliation | Course count | Map interpretation |
|---|---:|---|
| CE | 26 | Primary CE ownership, including the common programme core |
| foundation | 12 | Shared CE–Q MTH/PHY foundations; not a separate stream |
| Q | 2 | Q-owned supporting specialisation |
| CP | 2 | CP-owned algorithmic progression |
| LANG | 3 | LANG-owned language courses, including one optional course |
| **Total** | **45** | Each course has one catalogue affiliation. |

---

## 3. Stage 1 — Scientific and mathematical foundations

**Allocation:** 11 courses (10 Required, 1 Optional).

Stage 1 establishes the entry mathematics and physics, introductory programming and digital logic, first engineering design and research communication, and the required start of LANG. It also supplies the shared foundations on which later CE, Q and CP work depends.

| Course | Domain · level | Catalogue affiliation and programme role | Requirement | Hard prerequisite(s) | Catalogue capability links |
|---|---|---|---|---|---|
| `MTH-101` — Mathematical Foundations: Algebra, Functions and Trigonometry | MTH · 100 | Shared CE–Q foundation; also supports CP | **Required** | None | GC-01 |
| `DES-101` — Requirements, Specification and Engineering Design | DES · 100 | CE-owned core; also shared Q preparation | **Required** | None | GC-10, GC-11 |
| `HUM-101` — Technical Communication, Critical Reasoning and Research | HUM · 100 | Common programme core for all streams; catalogue owner CE | **Required** | None | GC-11, GC-12 |
| `HUM-102` — English Proficiency and Sustained Reading | HUM · 100 | LANG required language course | **Required** | None | GC-11, GC-13 |
| `HUM-103` — German Language Development: Early A1 to A2 | HUM · 100 | LANG required language course | **Required** | None | GC-13 |
| `HUM-104` — French Beginner Trial | HUM · 100 | LANG optional beginner trial | **Optional** | None | GC-13 |
| `MTH-102` — Discrete Mathematics and Proof | MTH · 100 | Shared CE–Q foundation; also supports CP | **Required** | `MTH-101` | GC-01, GC-03, GC-04 |
| `MTH-103` — Single-Variable Calculus and Series | MTH · 100 | Shared CE–Q foundation | **Required** | `MTH-101` | GC-01, GC-02 |
| `PHY-101` — Mechanics and Thermal Physics | PHY · 100 | Shared CE–Q foundation | **Required** | `MTH-101` | GC-02, GC-09 |
| `CSC-101` — Programming and Computational Thinking (C++17) | CSC · 100 | CE-owned core; also shared Q preparation | **Required** | `MTH-101` | GC-03 |
| `CPE-101` — Digital Logic and Digital Systems | CPE · 100 | CE-owned core; also shared Q preparation | **Required** | `CSC-101`, `MTH-102` | GC-04 |

**Stage 1 evidence anchor:** `CSC-101`, `CPE-101` and `DES-101` provide a suitable home for the first integrated artefact: an appropriately simple software element and digital/hardware element accompanied by a written explanation of their interface. Simulation or a safe low-voltage implementation may be used according to the actual outcome being assessed. The course specifications must define the precise artefact and evidence; this map does not create a new course or extra assessment.

---

## 4. Stage 2 — Engineering foundations

**Allocation:** 11 courses (all Required).

Stage 2 develops the mathematical and scientific tools needed for engineering analysis, core data structures and software construction, circuit theory, computer architecture, systems programming and professional responsibility. It supports CE's engineering progression while continuing the common foundations used by Q and CP.

| Course | Domain · level | Catalogue affiliation and programme role | Requirement | Hard prerequisite(s) | Catalogue capability links |
|---|---|---|---|---|---|
| `MTH-201` — Multivariable and Vector Calculus | MTH · 200 | Shared CE–Q foundation | **Required** | `MTH-103` | GC-01, GC-02, GC-09 |
| `MTH-202` — Linear Algebra and Complex Methods | MTH · 200 | Shared CE–Q foundation | **Required** | `MTH-103` | GC-01, GC-05, GC-08 |
| `MTH-203` — Probability and Statistics | MTH · 200 | Shared CE–Q foundation | **Required** | `MTH-102`, `MTH-103` | GC-01, GC-09, GC-12 |
| `PHY-201` — Electricity, Magnetism, Waves and Optics | PHY · 200 | Shared CE–Q foundation | **Required** | `PHY-101`, `MTH-201` | GC-02, GC-09 |
| `PHY-202` — Modern Physics and Quantum Foundations | PHY · 200 | Shared CE–Q foundation | **Required** | `PHY-201` | GC-02, GC-09, GC-12 |
| `CSC-201` — Data Structures and Algorithmic Foundations | CSC · 200 | CP-owned; shared required foundation for CE and Q | **Required** | `CSC-101`, `MTH-102` | GC-01, GC-03 |
| `CSC-202` — Software Construction, Testing and Maintenance | CSC · 200 | CE-owned core; also shared Q preparation | **Required** | `CSC-101` | GC-03, GC-07, GC-08 |
| `EEE-201` — Circuit Theory and Analysis | EEE · 200 | CE-owned core; also shared Q preparation | **Required** | `PHY-201`, `MTH-202` | GC-02, GC-04, GC-09 |
| `CPE-201` — Computer Organisation and Architecture | CPE · 200 | CE-owned core; also shared Q preparation | **Required** | `CPE-101` | GC-05, GC-08 |
| `SYS-201` — Systems Programming and the Machine Interface | SYS · 200 | CE-owned core; also shared Q preparation | **Required** | `CPE-201` | GC-03, GC-05, GC-07, GC-08 |
| `HUM-201` — Engineering Ethics and Professional Responsibility | HUM · 200 | Common programme core for all streams; catalogue owner CE | **Required** | `HUM-101` | GC-11, GC-12 |

**Stage 2 evidence anchor:** `CPE-201`, `SYS-201`, `EEE-201` and `CSC-202` are the natural course context for an artefact combining a computer/architectural or electronic element with software at the machine interface, plus a technical account of the boundary. The precise task and whether it is physical, computational or mixed must follow the relevant course outcomes and safe-equipment constraints.

---

## 5. Stage 3 — Computer engineering systems

**Allocation:** 16 courses (all Required): fifteen Level 300 courses and the prerequisite-displaced Level 200 course `EEE-202`.

Stage 3 moves into system behaviour, embedded and digital implementation, operating systems and networks, signals and measurement, engineering verification, mathematical modelling, and the first Q-owned specialist course. It is the densest stage by course count because the approved prerequisite graph places several branches and their convergence work here; this is not a weekly workload allocation.

| Course | Domain · level | Catalogue affiliation and programme role | Requirement | Hard prerequisite(s) | Catalogue capability links |
|---|---|---|---|---|---|
| `MTH-301` — Differential Equations and Dynamical Systems | MTH · 300 | Shared CE–Q foundation | **Required** | `MTH-103` | GC-01, GC-02, GC-08 |
| `MTH-302` — Numerical Methods and Scientific Computing | MTH · 300 | Shared CE–Q foundation | **Required** | `MTH-202`, `CSC-101` | GC-01, GC-03, GC-09 |
| `PHY-301` — Solid-State and Semiconductor Physics | PHY · 300 | Shared CE–Q foundation | **Required** | `PHY-202` | GC-02, GC-04, GC-06 |
| `CSC-301` — Advanced Algorithms and Competitive Problem Solving | CSC · 300 | CP-owned advanced problem-solving course | **Required** | `CSC-201` | GC-01, GC-03 |
| `CSC-302` — Formal Languages, Computability and Compiler Translation | CSC · 300 | CE-owned core | **Required** | `CSC-101`, `MTH-102` | GC-03, GC-12 |
| `CSC-303` — Quantum Information, Algorithms and Simulation | CSC · 300 | Q-owned supporting specialisation | **Required** | `CSC-201`, `PHY-202` | GC-01, GC-03, GC-09, GC-12 |
| `EEE-202` — Electronic Devices and Circuits | EEE · 200 | CE-owned core; also shared Q preparation | **Required** | `EEE-201`, `PHY-301` | GC-04, GC-06, GC-08 |
| `EEE-301` — Signals and Systems | EEE · 300 | CE-owned core; also shared Q preparation | **Required** | `EEE-201`, `MTH-203`, `MTH-301` | GC-02, GC-07, GC-09 |
| `CPE-301` — Hardware Description, Verification and FPGA Design | CPE · 300 | CE-owned core; also shared Q preparation | **Required** | `CPE-101`, `CSC-202` | GC-04, GC-08 |
| `SYS-301` — Operating Systems and Concurrency | SYS · 300 | CE-owned core; also shared Q preparation | **Required** | `SYS-201`, `CSC-202` | GC-07, GC-08 |
| `SYS-302` — Computer Networks and Protocols | SYS · 300 | CE-owned core | **Required** | `SYS-201` | GC-07, GC-08 |
| `EEE-302` — Instrumentation, Measurement and Experimental Analysis | EEE · 300 | CE-owned core; also shared Q preparation | **Required** | `EEE-301` | GC-09, GC-10 |
| `CPE-302` — Embedded Systems | CPE · 300 | CE-owned core; also shared Q preparation | **Required** | `SYS-201`, `EEE-202` | GC-06, GC-08 |
| `DES-301` — Build, Test, Verification and Validation | DES · 300 | CE-owned core; also shared Q preparation | **Required** | `DES-101`, `CSC-202`, `EEE-302` | GC-09, GC-10, GC-12 |
| `DES-302` — Engineering Trade-offs, Risk, Project Execution and Documentation | DES · 300 | CE-owned core; also shared Q preparation | **Required** | `DES-301` | GC-10, GC-11, GC-12 |
| `MTH-303` — Mathematical Modelling and Optimisation | MTH · 300 | CE-owned core | **Required** | `MTH-201`, `MTH-203`, `MTH-302` | GC-01, GC-10, GC-12 |

**Stage 3 evidence anchor:** `CPE-302`, `EEE-302`, `SYS-301` and `DES-301` provide the appropriate home for an integrated hardware/firmware/system artefact, with measured or otherwise verified behaviour, a written account of the interface, and explicit limitations. Physical work must remain within the approved low-voltage safety boundary.

---

## 6. Stage 4 — Advanced engineering

**Allocation:** 7 courses (all Required, all Level 400).

Stage 4 consolidates advanced work across the domains. The advanced courses include control, hardware/software co-design, advanced architecture, system dependability and distribution, and quantum-device platforms. The required `DES-401` capstone is the culminating integrated submission package.

| Course | Domain · level | Catalogue affiliation and programme role | Requirement | Hard prerequisite(s) | Catalogue capability links |
|---|---|---|---|---|---|
| `EEE-401` — Control Systems | EEE · 400 | CE-owned core; also shared Q preparation | **Required** | `EEE-301` | GC-06, GC-08, GC-10 |
| `SYS-401` — Performance, Reliability and Secure Systems | SYS · 400 | CE-owned core | **Required** | `SYS-301`, `SYS-302`, `EEE-302` | GC-07, GC-08, GC-09, GC-12 |
| `CPE-401` — Hardware/Software Co-Design and Integration | CPE · 400 | CE-owned core; also shared Q preparation | **Required** | `CPE-301`, `CPE-302`, `SYS-301`, `DES-302` | GC-04, GC-05, GC-06, GC-08, GC-10, GC-11, GC-12 |
| `CPE-402` — Advanced Computer Architecture | CPE · 400 | CE-owned core | **Required** | `CPE-201` | GC-04, GC-05, GC-08, GC-09, GC-10 |
| `SYS-402` — Distributed Systems and Cloud Architecture | SYS · 400 | CE-owned core | **Required** | `SYS-401` | GC-03, GC-07, GC-08, GC-09, GC-10, GC-12 |
| `PHY-401` — Quantum Device Platforms and Hardware Engineering | PHY · 400 | Q-owned supporting specialisation | **Required** | `EEE-302`, `EEE-401`, `CPE-302` | GC-02, GC-08, GC-09, GC-12 |
| `DES-401` — Engineering Capstone: Integrated Design and Investigation | DES · 400 | CE-owned core | **Required** | `CPE-401`, `HUM-201`, `SYS-401` | GC-01, GC-02, GC-03, GC-04, GC-05, GC-06, GC-07, GC-08, GC-09, GC-10, GC-11, GC-12 |

**Stage 4 evidence anchor:** `DES-401` is the programme's culminating integration evidence. Its engineering-project component must provide the substantial hardware/software artefact and technical account; its independent-investigation component must remain a separate, independently assessable research work. The two components may share a broad technical subject, but one cannot substitute for the other.

---

## 7. Stream progression across the stages

### 7.1 Computer Engineering (CE) — primary stream

| Stage | CE progression and shared foundations |
|---|---|
| **1** | Introductory programming (`CSC-101`), digital logic (`CPE-101`), design requirements (`DES-101`) and common research/communication foundation (`HUM-101`), supported by the Stage 1 shared MTH/PHY courses. |
| **2** | Software construction (`CSC-202`), circuit analysis (`EEE-201`), computer organisation (`CPE-201`), systems programming (`SYS-201`) and common engineering ethics (`HUM-201`), with shared mathematics/physics foundations. |
| **3** | Mathematical modelling, compiler translation, devices, signals, instrumentation, HDL/FPGA, embedded systems, operating systems, networks, verification and engineering trade-offs. |
| **4** | Control, co-design/integration, advanced architecture, performance/reliability/security, distributed systems and the capstone. |

CE remains the primary stream. No Q, CP or LANG activity creates a second CE-like engineering progression or displaces its required work.

### 7.2 Quantum (Q) — supporting specialisation

| Stage | Q progression |
|---|---|
| **1** | Shared mathematical and physical foundations begin; no Q-owned specialist course is assigned yet. |
| **2** | Shared linear algebra, probability and physics foundations deepen. `CSC-201`, `CSC-202` and the catalogue's shared engineering/computing courses prepare later Q work. |
| **3** | `CSC-303` develops quantum information, algorithms and simulation; shared mathematics, semiconductor/device physics, electronics, signals and measurement support the work. |
| **4** | `PHY-401` provides the Q-owned advanced quantum-device/platform and hardware-engineering specialisation, using established CE foundations including embedded, measurement and control work. |

Q remains a supporting specialisation. Its catalogue-owned courses are `CSC-303` and `PHY-401`; its wider preparation is delivered through the explicitly shared courses. The approximate 60/40 hardware/software balance remains a design target across Q work, not a course-count quota.

### 7.3 Competitive Programming (CP)

| Stage | CP progression |
|---|---|
| **1** | Shared foundations: `MTH-101`, `MTH-102` and `CSC-101`. No CP-owned course is assigned yet. |
| **2** | `CSC-201` is the CP-owned data-structures and algorithmic-foundations course; it is also a shared required course for CE and Q. |
| **3** | `CSC-301` develops advanced algorithms and independent competitive problem-solving. |
| **4** | CP continues through the activities defined in the stream architecture and catalogue: independent practice, contest simulations, post-contest analysis and readiness review. This is continuing CP work, not a second assignment of `CSC-301` or an additional course. |

NOI participation remains conditional on current official eligibility and readiness. IOI remains an aspiration through the official pathway, not a graduation condition or promised outcome.

### 7.4 Languages (LANG)

| Stage | LANG progression |
|---|---|
| **1** | Required `HUM-102` (English and sustained reading) and `HUM-103` (German early A1 to A2). `HUM-104` may be taken only as the conditional optional French trial. |
| **2** | Continue the required English, German and reading progression through original listening, speaking, reading and writing evidence; no additional LANG course is listed in the catalogue. |
| **3** | Continue and review LANG evidence; German remains the priority over French, and English development remains protected. |
| **4** | Maintain and present independent GC-13 evidence through LANG. The capstone does not replace language or sustained-reading evidence. |

### 7.5 Common programme core

`HUM-101` (Stage 1) and `HUM-201` (Stage 2) are common programme-core requirements applying to all four streams. They appear once in the course allocation, not once per stream. Their catalogue affiliation remains CE.

---

## 8. Shared foundations and specialisation requirements

### 8.1 Shared mathematics and physics foundation

The following twelve courses carry the catalogue affiliation `foundation` and are required by both CE and Q:

`MTH-101`, `MTH-102`, `MTH-103`, `MTH-201`, `MTH-202`, `MTH-203`, `MTH-301`, `MTH-302`, `PHY-101`, `PHY-201`, `PHY-202`, `PHY-301`.

They are one course each. They are not duplicate courses and do not form a separate MTH or PHY stream. `MTH-101` and `MTH-102` also support CP's required foundations.

`MTH-303` is CE-affiliated, not a shared foundation course; its modelling and optimisation scope supports engineering design rather than Q's defined core requirement.

### 8.2 Shared engineering and computing preparation

The catalogue also names the following CE-owned courses as shared Q preparation: `CSC-101`, `CSC-202`, `EEE-201`, `EEE-202`, `EEE-301`, `EEE-302`, `EEE-401`, `CPE-101`, `CPE-201`, `CPE-301`, `CPE-302`, `CPE-401`, `SYS-201`, `SYS-301`, `DES-101`, `DES-301` and `DES-302`. `CSC-201` is separately CP-owned but also required shared preparation for CE and Q.

The Q shared-preparation list is not a declaration that Q has equal priority to CE. It identifies necessary shared knowledge and engineering context.

### 8.3 Specialisation ownership

| Specialisation | Owned required course(s) | Supporting/shared course(s) |
|---|---|---|
| **CE** | CE-affiliated courses in the catalogue, including its design, electronics, computer-engineering and systems progression. | Twelve shared MTH/PHY foundations; `CSC-201` as a CP-owned shared course. |
| **Q** | `CSC-303`, `PHY-401`. | Twelve shared MTH/PHY foundations and the engineering/computing preparation listed in §8.2. |
| **CP** | `CSC-201`, `CSC-301`. | `MTH-101`, `MTH-102` and `CSC-101`; `CSC-201` is shared with CE and Q. |
| **LANG** | `HUM-102`, `HUM-103`. | Common core `HUM-101`, `HUM-201`; `HUM-104` is optional. |

The one catalogue affiliation per course remains authoritative. This table explains cross-stream use; it does not create extra course instances.

---

## 9. Prerequisite integrity and recommended preparation

### 9.1 Hard prerequisites

The hard-prerequisite column in each stage table reproduces the catalogue's declared programme prerequisites. The stage allocation was checked against every course prerequisite parsed from the approved catalogue:

- all **45** catalogue courses are assigned exactly once;
- all **66** hard prerequisite edges are preserved;
- no course is assigned to a stage earlier than one of its hard prerequisites;
- no corequisite or external institutional prerequisite has been introduced;
- the current approved graph remains the authority for all hard dependency relationships.

### 9.2 Important recommended-preparation relationships

These are recommended preparation, not hard prerequisites. Each course must teach any narrower knowledge needed for its own assessed outcomes; none of these recommendations may become a hidden entry gate.

| Target course | Recommended preparation | Why it is useful; why it is not a gate |
|---|---|---|
| `MTH-301` | `MTH-202` | Broader linear-algebra and complex-method fluency; MTH-301 teaches the specific matrix, eigenvalue and complex methods required for its own outcomes. |
| `MTH-302` | `MTH-301` | Helpful for numerical treatment of differential equations; it is not a concurrent-entry requirement. |
| `PHY-101` | `MTH-103` | Useful for calculus-based extensions; the required mechanics and thermal-physics baseline is achievable from algebra and trigonometry. |
| `PHY-202` | `MTH-202`, `MTH-203` | Broader linear-algebra, complex-method and probability fluency; PHY-202 teaches the focused quantum mathematics needed for its own outcomes. |
| `CSC-101` | `MTH-102` | Supports logic and discrete reasoning; prior completion is not assumed for introductory C++ programming. |
| `CSC-302` | `CPE-201` | Provides processor and instruction-set context; CSC-302 teaches a minimal abstract target machine and does not require the specific CPE-201 ISA. |
| `EEE-201` | `MTH-301` | Useful for higher-order differential-equation, Laplace and state-space analysis; the required first-order circuit outcomes are taught within EEE-201. |
| `EEE-202` | `CPE-101` | Provides digital-signal context; EEE-202 teaches the electrical logic-interface concepts it assesses and does not assume prior digital-logic design. |
| `CPE-301` | `CPE-201` | Provides architecture context for examples; the required FPGA work uses general combinational and sequential designs, not a processor implementation. |
| `SYS-201` | `CSC-202` | Provides software-construction workflow context; SYS-201 teaches the minimum development and verification practices needed for its own exercises. |
| `DES-101` | `HUM-101` | Provides technical-communication and argument context; DES-101 teaches and assesses the requirements-writing conventions needed for its own outcomes. |

The full relationship rationale remains in the approved catalogue. This map does not promote any recommendation into a hard prerequisite.

### 9.3 Placement notes

- **EEE-202:** remains Level 200 but is placed in Stage 3 because `PHY-301` is a hard prerequisite. This is a stage-allocation consequence, not a course-level change.
- **CPE-402:** is a Level 400 Stage 4 course with only `CPE-201` as its hard prerequisite. This map does not add `CPE-401` or another Level 400 course as an entry gate.
- **PHY-401:** follows `EEE-302`, `EEE-401` and `CPE-302` as declared in the catalogue.
- **DES-401:** follows `CPE-401`, `HUM-201` and `SYS-401` as declared in the catalogue. Its two capstone components remain separate in assessment.

---

## 10. Stage integration and capstone evidence

### 10.1 Required integration in every stage

The Curriculum Bible requires at least one artefact in each stage that combines a hardware element, a software element and a written explanation of the hardware/software boundary. The following are provisional course contexts for that evidence; they do not add courses, prerequisites or independent stage gates:

| Stage | Candidate course context | Required evidence character |
|---|---|---|
| **1** | `CSC-101`, `CPE-101`, `DES-101` | A small, stage-appropriate software/digital-system artefact and a written explanation of its interface; simulation or safe low-voltage implementation according to the outcomes. |
| **2** | `CPE-201`, `SYS-201`, `EEE-201`, `CSC-202` | An architecture, machine-interface or electronic-system artefact connected to software, with a written boundary explanation and appropriate verification. |
| **3** | `CPE-302`, `EEE-302`, `SYS-301`, `DES-301` | An embedded or integrated system with firmware, appropriate hardware/measurement evidence, verification and a written account of interfaces and limitations. |
| **4** | `DES-401` | The integrated engineering-project component supplies the substantial cross-domain artefact and account; the investigation remains separate. |

The relevant course specifications and assessment records must identify the precise artefact, outcomes, method, verification and evidence repository. A simulation must be labelled as simulation and cannot be claimed as a physical measurement.

### 10.2 DES-401 capstone structure

`DES-401` is one required Stage 4 capstone package containing two independently assessable components:

1. **Integrated engineering project:** a substantial hardware/software artefact and technical account, including requirements, design rationale, implementation, verification, evaluation, relevant measurement/testing, trade-offs and limitations.
2. **Independent investigation:** a distinct research question, evaluated sources, a justified method, evidence analysis, findings, limitations and a separate written research account.

The components may share a broad technical subject, but the investigation is not a project retrospective. Completion requires satisfactory performance in both components under the approved `DES-401` course specification.

### 10.3 Capability evidence split

The complete capstone package re-evidences GC-01 through GC-12 through the appropriate component evidence. The engineering artefact alone is not claimed to demonstrate every capability. The integrated engineering project provides direct, assessable evidence for the relevant engineering capabilities GC-01 through GC-11. The independent investigation is the **primary evidence for GC-12**. It may additionally assess technical communication where its own outcomes and criteria require it. GC-13 remains separately evidenced through LANG.

---

## 11. Graduate capability and completion-evidence map

The course-code lists below reflect the approved catalogue's capability mappings. They identify where programme evidence is expected to develop; they do not certify attainment. Each course specification must define measurable outcomes and assessment evidence. Graduation requires retained evidence, not a catalogue mapping alone.

| Capability | Principal mapped courses | Graduation evidence expectation |
|---|---|---|
| **GC-01 — Mathematical reasoning** | `MTH-101`, `MTH-102`, `MTH-103`, `CSC-201`, `MTH-201`, `MTH-202`, `MTH-203`, `CSC-301`, `CSC-303`, `MTH-301`, `MTH-302`, `MTH-303`, `DES-401` | Mathematical reasoning is developed through the MTH sequence and applied in algorithms, modelling and engineering analysis. Retain derivations, proofs, quantitative models and justified computational results. |
| **GC-02 — Scientific reasoning** | `MTH-103`, `PHY-101`, `EEE-201`, `MTH-201`, `PHY-201`, `PHY-202`, `EEE-301`, `MTH-301`, `PHY-301`, `DES-401`, `PHY-401` | Physics and engineering-science work develops explanatory models and quantitative predictions. Retain assumptions, derivations, predictions, comparison with measurement where relevant, and limitations. |
| **GC-03 — Programming and software construction** | `CSC-101`, `MTH-102`, `CSC-201`, `CSC-202`, `SYS-201`, `CSC-301`, `CSC-302`, `CSC-303`, `MTH-302`, `DES-401`, `SYS-402` | Programming courses and systems work require original implementations, tests, debugging records, correctness explanations and reproducible builds. |
| **GC-04 — Digital systems design** | `CPE-101`, `MTH-102`, `EEE-201`, `CPE-301`, `EEE-202`, `PHY-301`, `CPE-401`, `CPE-402`, `DES-401` | Digital-design work requires specifications, logic designs, simulation or implementation records, test evidence and verification against stated behaviour. |
| **GC-05 — Computer architecture** | `CPE-201`, `MTH-202`, `SYS-201`, `CPE-401`, `CPE-402`, `DES-401` | Architecture work requires explanations and evaluations of instruction execution, datapaths, memory hierarchy and architectural trade-offs, supported by models or experiments. |
| **GC-06 — Embedded and real-time systems** | `CPE-302`, `EEE-202`, `PHY-301`, `CPE-401`, `DES-401`, `EEE-401` | Embedded and control work requires firmware or control implementations on appropriate real hardware, with timing/resource constraints, debugging and system-behaviour evidence. |
| **GC-07 — Systems software and networks** | `CSC-202`, `SYS-201`, `EEE-301`, `SYS-301`, `SYS-302`, `DES-401`, `SYS-401`, `SYS-402` | Systems and networking work requires executable exercises, protocol/system explanations, fault diagnosis and evidence-based analysis of operating-system and network behaviour. |
| **GC-08 — Hardware–software integration** | `CPE-201`, `CSC-202`, `MTH-202`, `SYS-201`, `CPE-301`, `CPE-302`, `EEE-202`, `MTH-301`, `SYS-301`, `SYS-302`, `CPE-401`, `CPE-402`, `DES-401`, `EEE-401`, `PHY-401`, `SYS-401`, `SYS-402` | Integration work requires one working or appropriately verified hardware/software system, explicit interface evidence, tests, and an account of the hardware/software boundary. |
| **GC-09 — Experimentation and measurement** | `PHY-101`, `EEE-201`, `MTH-201`, `MTH-203`, `PHY-201`, `PHY-202`, `CSC-303`, `DES-301`, `EEE-301`, `EEE-302`, `MTH-302`, `CPE-402`, `DES-401`, `PHY-401`, `SYS-401`, `SYS-402` | Laboratory and measurement work requires method, calibrated or characterised instruments where applicable, raw data, uncertainty analysis, comparison with predictions and limits. |
| **GC-10 — Engineering design** | `DES-101`, `DES-301`, `DES-302`, `EEE-302`, `MTH-303`, `CPE-401`, `CPE-402`, `DES-401`, `EEE-401`, `SYS-402` | Design work requires needs, requirements, alternatives, rationale, constraints, verification, evaluation and trade-off evidence. |
| **GC-11 — Technical communication** | `DES-101`, `HUM-101`, `HUM-102`, `HUM-201`, `DES-302`, `CPE-401`, `DES-401` | Retain technical writing and speaking, requirements documents, design reports, ethical analysis and other original communication assessed against audience, precision and evidence criteria. |
| **GC-12 — Independent investigation** | `HUM-101`, `HUM-201`, `MTH-203`, `PHY-202`, `CSC-302`, `CSC-303`, `DES-301`, `DES-302`, `MTH-303`, `CPE-401`, `DES-401`, `PHY-401`, `SYS-401`, `SYS-402` | The DES-401 independent-investigation component is the primary capstone evidence: independently framed question, evaluated sources, justified method, analysis, defensible findings and limitations. Earlier courses develop supporting research skills. |
| **GC-13 — Multilingual and sustained reading** | `HUM-102`, `HUM-103`, `HUM-104` | HUM-102 and HUM-103 provide required English, German and sustained-reading evidence. HUM-104 is optional and cannot replace either required course. |

### 11.1 Domain coverage

The required course set covers all eight domains. Primary-domain coverage is listed in §2.2; secondary-domain contributions and knowledge-area subtopics remain governed by the catalogue and knowledge architecture. Completion requires evidence that the required domain scope has actually been taught and assessed, not merely that a course carries a domain label.

### 11.2 Internal graduation checklist

The programme may be recorded internally complete only when all conditions in the approved Curriculum Bible are met:

1. **Required courses:** all 44 Required courses are completed under their approved specifications and completion criteria. A shared course is completed once, even if several streams use it.
2. **Eight-domain coverage:** all eight domains are covered to the scope required by the framework and knowledge architecture.
3. **Thirteen capabilities:** retained evidence demonstrates GC-01 through GC-13; catalogue mappings alone are insufficient.
4. **Four stage-integration artefacts:** each stage has its required hardware/software artefact and written boundary explanation.
5. **Practical and design evidence:** required laboratory, practical, design and project outcomes have suitable evidence; simulation and physical measurement are distinguished.
6. **DES-401:** both capstone components are satisfactorily completed and separately evidenced.
7. **Stage 4 advanced elective study:** the framework-required advanced elective study within domains must be completed once an approved elective group and choice structure exist. The present catalogue contains no Elective-classified course; this remains an explicit unresolved planning dependency, not a waived requirement.
8. **Programme audit:** a final evidence record confirms coverage, traceability, assessments, prerequisite integrity, evidence quality and disclosure of remaining limitations.

`HUM-104` is Optional and is not required for internal completion. No competition qualification, university admission, employment outcome or external credential is a graduation condition. Internal completion is not an accredited degree or transferable credit.

---

## 12. Decisions reserved for the degree plan

The later degree plan may allocate semesters, calendars, credits and workload only after this map is approved and the course-definition work is sufficiently complete. It must not contradict the prerequisite graph or silently change catalogue records.

The following remain deliberately unresolved:

1. **Stage 4 elective group:** define the permitted within-domain advanced choices, their capability/domain purpose, prerequisite conditions, number of choices or credit requirement, and any incompatible combinations. Any course additions or reclassifications require separate catalogue approval.
2. **Programme credit total and per-course credit values:** apply the approved workload convention after course specifications and workload estimates exist. This map does not invent totals.
3. **Semester/calendar layout and workload pacing:** derive these from the approved stage map, prerequisite order, actual course workload and the learner's constraints; do not assume four fixed annual stages or eight semesters.
4. **Final course specifications and materials:** each course proceeds through the approved generation, validation, audit, approval and adoption gates.

No course is treated as Elective until the catalogue and degree plan have been approved to say so. The reserved elective requirement cannot be considered fulfilled while it remains undefined.

---

## 13. Approval record and authority boundary

**Programme-owner decision:** Approved on **2026-12-04**.

**Approved revision:** `0.1.1` — the exact review-corrected content identified by pre-approval blob SHA
`21b6fead90b9f1e3e7a3b24aa38baa53fd5a4ccc`.

This approval establishes the four-stage course allocation, stream-role presentation, requirement and prerequisite transcription, stage-integration evidence anchors, capstone structure and graduation-evidence mapping contained in that exact revision.

Approval of this map does not:
- amend or reapprove the academic framework, Curriculum Bible, curriculum architecture, stream architecture, knowledge architecture, catalogue or prerequisite graph;
- add or remove a course, change a course's primary domain, level, requirement status or stream affiliation;
- change any of the 66 hard prerequisite relationships;
- resolve the Stage 4 elective group or set programme/course credit values;
- approve individual course specifications, learning materials, detailed workload estimates, a semester plan or public website edition.

**Next planning boundary:** The approved map is now the controlling stage-allocation basis. Detailed degree planning must follow the approved course-definition work and use verified course workload estimates. The Stage 4 advanced elective requirement remains unresolved until its choice group and amount are formally defined and approved.

## Source snapshot

This map was prepared against the following approved repository revisions:

| Source | File | Blob SHA |
|---|---|---|
| Approved Curriculum Bible | `governance/00-curriculum-bible.md` | `9cdcf03aeb7aad73c9a7ccf49aa22075898ddcf5` |
| Academic framework | `governance/00-academic-framework.md` | `f7ebfb84eb457a996c74fcd438874bddebc31823` |
| Curriculum architecture | `governance/01-curriculum-architecture.md` | `be804b604a0f4f1500da6caa24f6bfc5fb82c258` |
| Four-stream architecture | `programme/02-streams.md` | `4233c5656b1e714333e52d5d87f58fdbea61ae8f` |
| Knowledge architecture | `degree/knowledge-architecture.md` | `ee593490ab385a506670ef89c580eac03075841a` |
| Course catalogue | `degree/course-catalogue.md` | `e50e7a7b17fd4275930a415803d69e4691aaa204` |
| Prerequisite graph | `degree/prerequisite-graph.md` | `67eb033334110fb915fa198964394730aeea95ef` |

A source SHA identifies the exact file consulted. If an owner document changes before map approval, the affected allocations and claims must be rechecked. This map is subordinate to every listed owner within that owner's assigned scope.

**Document status:** Approved four-stage curriculum map revision `0.1.1`; detailed degree plan not yet created.
