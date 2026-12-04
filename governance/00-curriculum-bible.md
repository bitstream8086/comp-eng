# Curriculum Bible

**Status:** Approved full-text Curriculum Bible — approved by the programme owner on 2026-12-04. The approval applies to the exact completed text identified below; subsequent metadata recording does not change its approved academic content.

**Approved text revision:** `draft-2` (approved 2026-12-04; pre-approval blob SHA `21696ecd48c5984812bc2fddec725d538d63873a`).

**Approved outline basis:** `governance/00-curriculum-bible.md`, outline revision `0.1.0`, approved at commit `fc1581b99957e7dc7846529544a6e0e42281ef5d`, with file blob `6ce3d2450e18cfc98e100117f68e91bee615e9ab`. Git history preserves that approved outline revision.

**Identity:** This is the **Curriculum Bible**, the governing integrative document for the complete independent Computer Engineering programme. It is not the **Study Bible**. `programme/00-bible.md` is the learner's personal operating plan. The Curriculum Bible governs academic programme structure, evidence, document relationships and revision; the Study Bible governs how the learner organises study and operational work. Neither substitutes for the other.

**Purpose:** State the programme's governing identity, educational commitments, academic structure, competence and completion expectations, and document-authority rules. It integrates approved academic documents without replacing the specialised rules they own.

**Drafting and authority rule:** The approved academic framework remains the highest academic authority. This Bible integrates the framework and delegates subject detail to the approved curriculum architecture, course-generation standard, stream architecture, knowledge architecture, catalogue, prerequisite graph and templates. A summary in this Bible never overrides its source owner.

---

## 1. Programme identity, scope and limitations

### 1.1 Identity and intended scale

This is an independent, degree-level Computer Engineering curriculum designed at the breadth and depth of a complete four-year undergraduate programme. It is organised by prerequisite-driven progression through four academic stages, not by eight fixed semesters. Its learning materials are intended to follow an MIT OCW Scholar-inspired model: a learner should be able to study independently from stated prerequisites, measurable outcomes, sequenced units, identified resources, instruction, practice and self-checkable assessment.

The four-year description defines the intended academic scale and depth. It is not a fixed calendar schedule, a prescribed pace, a deadline or a promise that this learner will complete the programme within four calendar years. Individual progress follows prerequisites, demonstrated readiness, school obligations and actual capacity.

### 1.2 Academic scope

The programme covers all eight approved academic domains — MTH, PHY, CSC, EEE, CPE, SYS, DES and HUM — and develops all thirteen graduate capabilities GC-01 through GC-13. It reaches advanced Level 400 work, requires appropriate practical and design evidence throughout the four stages, and culminates in a substantial integrated engineering project plus a distinct independent investigation.

The programme is defined by its intended capability, knowledge and evidence coverage, not by a course count alone. The approved 45-course catalogue is the present course inventory, not a permanent limit on the programme's size.

### 1.3 Intended learner and operating context

The programme is designed for one independent learner studying without a lecturer, cohort, institutional teaching support or external grader. The current learner's school obligations remain protected. Those obligations, the learner's available capacity, the monthly hardware budget and the stated tool constraints affect sequencing, resource selection and workload planning; they do not lower the academic outcomes or assessment standards.

The programme uses free learning resources and free/open-source software. Hardware expenditure is planned within the stated LKR 2,000–5,000 monthly budget, with actual costs verified when purchases are proposed. A monthly ceiling is a constraint, not a requirement to spend that amount every month.

The separate school arrangement remains separate. School subjects, school examinations, O/L English and O/L Literature are not additional programme streams and are not absorbed into the Computer Engineering course structure.

### 1.4 Limitations and non-claims

The programme:

- confers no degree, diploma, accreditation or institutional award;
- awards no transferable academic credit and makes no claim of equivalence to MIT or another institution's programme;
- does not guarantee university admission, employment, competition qualification, selection or any other external outcome;
- does not certify a physical measurement, hardware performance or device behaviour that was only simulated or inferred from a model;
- does not guarantee completion within four calendar years.

The SLQF-derived workload convention in the curriculum architecture is an internal planning reference only. It is not SLQF approval, accreditation or a claim that the programme meets an external credit-award framework. A future formal university degree, if pursued, is separate from this self-study programme.

### 1.5 Standing operating constraints

All dependent programme work must preserve the approved learner constraints:

- free resources and FOSS tools only; no paid subscriptions, paid courses or Windows-only dependencies;
- practical equipment and purchases must remain within the recorded LKR budget and be justified by learning outcomes;
- physical home practical work is restricted to safe low-voltage activities; mains-voltage work and unsafe home experiments are prohibited;
- assessment is self-marked by the learner using supplied keys, worked solutions, rubrics, criteria or reproducible tests; AI must not assign marks or grade work;
- school obligations are protected and are reduced last;
- tasks are defined by concrete learning units and outputs, not arbitrary clock targets. The stated exceptions are the three-hour O/L Literature paper, timed school papers at their official duration, and the daily 15-minute reading routine;
- there is one ordered daily study queue, not parallel hidden queues, and no imposed before-school or commute study, printable checklist or diary format;
- German has priority over French; French remains a conditional four-week beginner trial and may not displace German or English.

These are delivery and learner-context constraints. They do not create additional academic domains, streams, course prerequisites or graduation examinations.

### 1.6 Programme purpose

The programme exists to develop a learner who can understand an interconnected computing system, analyse how its hardware and software work together, change it to meet a need, build components and systems independently, and explain and evidence the engineering decisions and results. Mathematical and scientific reasoning, design, communication, research and intellectual breadth are integral to that purpose.

**Authority:** `governance/00-academic-framework.md` §1; `sources/programme-brief.md`; `sources/clarification.md`; `README.md` — Standing constraints.

**Boundary:** This section does not name courses, allocate courses to stages or dates, prescribe a weekly schedule, set programme credit totals or claim external accreditation.

---

## 2. Educational philosophy and graduate capabilities

### 2.1 Governing principles

The five principles approved in the academic framework govern every course, assessment, project and programme decision:

1. **GP-01 — Mathematical depth.** Technical capability rests on stated mathematics, applied where the relevant task requires it.
2. **GP-02 — Scientific understanding.** Physical behaviour is explained from principles and predicted quantitatively under stated assumptions; measurement tests the model.
3. **GP-03 — Theory and implementation together.** Knowledge requires an appropriate artefact or checkable result together with an explanation of what was done, why it works and where it is limited.
4. **GP-04 — Hardware–software integration.** The hardware/software boundary is central to the programme and must be explicitly understood and evidenced.
5. **GP-05 — Intellectual breadth.** Design, communication and independent investigation are required, not optional additions.

These are the framework's governing principles, not new or reworded principles created by this Bible. The full authoritative formulations remain in `governance/00-academic-framework.md` §6.

### 2.2 Graduate capability set

The programme has exactly thirteen graduate capabilities. Their authoritative definitions are in the academic framework §2; the identifiers and titles are repeated here only as an index.

| Capability | Approved title |
|---|---|
| GC-01 | Mathematical reasoning |
| GC-02 | Scientific reasoning |
| GC-03 | Programming and software construction |
| GC-04 | Digital systems design |
| GC-05 | Computer architecture |
| GC-06 | Embedded and real-time systems |
| GC-07 | Systems software and networks |
| GC-08 | Hardware–software integration |
| GC-09 | Experimentation and measurement |
| GC-10 | Engineering design |
| GC-11 | Technical communication |
| GC-12 | Independent investigation |
| GC-13 | Multilingual and sustained reading |

This set is closed. A subordinate document may not add, remove, split, merge or quietly reinterpret a capability. A proposed change must be made first in the academic framework through an explicit programme-owner decision, followed by review of every affected document.

### 2.3 Capability and outcome accountability

Every course must identify the capability or capabilities it develops and the learning outcomes through which it does so. Its instruction must teach those outcomes, and its assessment must produce evidence that measures them. A capability mapping is not evidence by itself. Naming a capability in a catalogue entry, course title, project description or assessment heading does not establish that the learner has attained it.

Every capability must be developed by at least one domain and demonstrated by retained evidence somewhere in the programme. The programme-level audit must be able to trace each capability through:

`capability → domain contribution → course outcome → instruction and practice → assessment → retained evidence`

The exact course-level mapping and assessment instruments belong to the course specifications and their approved templates.

### 2.4 Evidence standard

Evidence must be appropriate to the capability. It normally consists of a retained artefact or checkable result together with an account explaining the method, reasoning, validity, interpretation and limitations. For different kinds of work, the artefact may be a proof, derivation, mathematical model, program, test record, circuit, measurement, design package, research account, spoken explanation or language sample.

Where measurement is relevant, the learner must explain what was measured, the method and uncertainty, and how the result compares with a prediction. Where a result is theoretical or computational, the evidence must instead show the reasoning, assumptions, tests or verification appropriate to that claim. The programme does not require every capability to produce a physical build or measurement where that would be academically inappropriate.

### 2.5 Independent-learning model

Courses are designed for independent study. A course must state its prerequisites and readiness route, learning outcomes, scope, unit sequence, instructional resources, practice, assessment and means of self-checking. Its materials must not depend on a lecturer's unstated explanation, an unavailable cohort, an inaccessible paid platform or an external grader.

The Scholar-inspired format is a pedagogical standard, not a claim that the programme is an MIT course or an MIT credential. The approved course-generation standard and templates define the concrete requirements.

### 2.6 Breadth and capability completion

A graduate must demonstrate engineering capability and the broader work that makes engineering accountable: specifying a need, reasoning mathematically and scientifically, testing claims, communicating decisions, evaluating evidence and conducting an independent investigation. No technical specialisation may displace a required capability.

GC-13 is evidenced through LANG and its approved outcomes. It is not replaced by the engineering capstone or by general technical writing.

**Authority:** `governance/00-academic-framework.md` §§2, 6; `programme/02-streams.md`; `governance/02-course-generation-standard.md`; canonical course and assessment templates.

**Boundary:** This Bible does not create additional graduate capabilities or duplicate course-to-capability maps. Course specifications own the detailed outcome and evidence mapping.

---

## 3. Academic domains and management streams

### 3.1 The eight academic domains

A domain is a body of knowledge. The eight approved domains are all mandatory at programme level:

| Domain | Name | Principal programme role |
|---|---|---|
| MTH | Mathematics | Mathematical foundations and methods supporting engineering, computing, quantum work and measurement. |
| PHY | Physics | Scientific models and physical foundations for mechanics, fields, devices, signals and quantum systems. |
| CSC | Computer science | Programming, algorithms, data structures, software construction and relevant theoretical foundations. |
| EEE | Electrical and electronic engineering | Circuits, devices, signals, instrumentation, measurement and control foundations. |
| CPE | Computer engineering | Digital logic, computer organisation and architecture, embedded systems, HDL/FPGA and integration. |
| SYS | Systems | Operating systems, concurrency, networks, performance and the hardware/software interface. |
| DES | Design | Requirements, engineering design, architecture, build, verification, evaluation and trade-off reasoning. |
| HUM | Humanities and communication | Technical communication, argument, research method, source evaluation, ethics, language and sustained reading. |

The detailed domain scope, dependencies and capability relationships are owned by the academic framework and knowledge architecture. No domain may be removed because its courses are distributed across several streams. A required domain need not make every course in that domain compulsory; programme coverage is established by the required course set and its evidence.

### 3.2 The four management streams

A stream is a management and evidence unit, not a domain, course, textbook or calendar term. The programme has exactly four streams:

| Stream | Responsibility | Standing |
|---|---|---|
| **CE — Computer Engineering** | The main engineering progression across digital systems, architecture, systems programming, electronics, embedded systems, HDL/FPGA and integration. | Primary stream and highest programme priority. |
| **Q — Quantum** | Mathematical and computational quantum information plus the physics and engineering of real quantum-computing hardware. | Supporting specialisation; always subordinate to CE in overall priority. |
| **CP — Competitive Programming** | Independent algorithmic problem-solving, correctness, complexity, efficient C++17 implementation and contest performance. | Supporting stream; it complements but does not replace CE. |
| **LANG — Languages** | German, English development, the conditional French trial and sustained reading. | One managed language and reading stream, not separate queues. |

The streams cross academic domains; they do not replace them. A course may support more than one stream while retaining the single management affiliation recorded in the catalogue.

### 3.3 Stream progression and evidence

The approved stream architecture owns the numbered outcomes, detailed progression structures and stream-specific review criteria. Their programme-level progression is:

- **CE:** progresses through the engineering foundations toward system-level understanding and integration. Digital logic, architecture, systems programming, electronics, embedded systems and HDL/FPGA work may form branches when their prerequisites permit. Integration draws on established capabilities; it does not replace them.
- **Q:** follows the required mathematics and physics into quantum states, information, circuits and algorithms, then into the physical implementation and engineering limits of real qubit platforms. The approximate 60/40 hardware/software balance is a design target across Q work, not a course-count quota. Simulation, cloud results, calibration data, documented device characteristics and physical measurements must be identified distinctly. Q does not require home fabrication of advanced quantum processors.
- **CP:** progresses through increasing algorithmic technique and independent problem-solving capability. Technique tiers describe development, not semesters or calendar years. The first suitable annual NOI attempt is a recurring objective when the learner is eligible and prepared; later attempts remain conditional on current eligibility and readiness. IOI is an aspiration through the official selection pathway, not a promised result or graduation condition. No daily problem quota is imposed.
- **LANG:** German progresses from the confirmed early-A1 starting point through completion of A1 toward A2. English develops grammar, precision, writing craft, speaking and contextual vocabulary. French is a conditional four-week beginner trial with an explicit continue-or-stop decision; it has no assumed long-term proficiency target. Sustained reading remains part of LANG without becoming another stream.

The relevant evidence includes engineering artefacts and technical accounts for CE; justified mathematics, reproducible circuit work and source-grounded hardware analysis for Q; independently derived solutions, correctness arguments, testing, contest records and post-contest analysis for CP; and original listening, speaking, reading and writing evidence for LANG. The detailed stream documents define the applicable evidence and review tests.

### 3.4 Mathematics and physics are domains, not streams

MTH and PHY are essential academic domains but are not independent management streams. The approved framework gives four reasons for this distinction:

1. **No independent scheduling.** Mathematics and physics are not separate weekly queues. Their study is scheduled within the CE, Q or CP work that requires the relevant knowledge, and their evidence is recorded in the context of that work.
2. **No independent stream output.** MTH and PHY are bodies of foundational knowledge, not separate management progressions with their own parallel stream deliverables. Their mathematical and scientific learning is still taught, practised and assessed rigorously; it is not treated as optional.
3. **Avoiding additional competing queues.** Making them separate streams would create more concurrent progressions competing for the same limited study capacity and fragment the programme's management structure.
4. **Just-in-time delivery.** The relevant mathematics or physics is taught and assessed when the CE, Q or CP task needs it, connecting the foundation directly to the engineering, computational or scientific problem.

Accordingly, MTH and PHY remain mandatory academic domains, but their knowledge is embedded in the relevant CE, Q or CP progression rather than managed as additional streams.

### 3.5 School-side separation and no stream inflation

School subjects, school examinations, O/L English and O/L Literature remain in the separate school arrangement. They are not additional streams and are not folded into CE, Q, CP or LANG. An internal phase, language branch, course, project or textbook does not become a fifth stream or a separate weekly queue merely because it has its own content.

### 3.6 Priority and capacity safeguards

CE remains primary when study capacity is constrained. Q remains supporting and may deepen as prerequisites permit without becoming an equal second major. CP and LANG retain their approved roles but may not silently displace the CE progression. German remains above French; French is reduced or stopped before German or English is displaced. School obligations remain protected.

**Authority:** `governance/00-academic-framework.md` §§3, 5; `programme/02-streams.md`; `degree/knowledge-architecture.md`; `degree/course-catalogue.md`.

**Boundary:** This Bible does not assign courses to individual stages, create extra stream queues or set weekly allocations. Those operational allocations belong to later planning documents.

---

## 4. Four-stage academic progression

### 4.1 Meaning of a stage

The four stages organise the development of capability and knowledge. They are not semesters, academic years, fixed-duration blocks or separate qualifications. Course levels describe intellectual demand; stages describe the prerequisite-driven progression of the whole programme. A Level 300 course is not automatically a Stage 3 course, and a Level 400 course is not a calendar-year assignment.

### 4.2 Stage definitions

The stage names, broad emphasis and capability progression are fixed by the approved academic framework:

| Stage | Name and emphasis | Active domains and capability development |
|---|---|---|
| **1** | **Scientific and mathematical foundations.** Establish mathematical and physical foundations, first programming, technical writing and reading, and introductory algorithmic practice. | MTH, PHY, CSC and HUM are active. GC-01 and GC-02 are developed; GC-03, GC-11 and GC-13 begin. CP begins at introductory technique tiers. |
| **2** | **Engineering foundations.** Develop circuits and electronics, digital logic, computer organisation, systems programming, design method, documentation and intermediate algorithmic practice. | All eight domains contribute as required by the framework. GC-04, GC-05, GC-07, GC-09 and GC-10 develop substantially. LANG progresses toward its approved German A2 exit; CP develops at intermediate weight. |
| **3** | **Computer engineering systems.** Develop embedded systems, operating systems and networks, HDL/FPGA, hardware/software integration and deeper Q work. | CPE, SYS, EEE, CSC, MTH and PHY are especially active, with other domains retained where required. GC-06 and GC-08 develop; GC-12 begins; CP reaches its full stream weight. |
| **4** | **Advanced engineering.** Consolidate advanced work across the domains through the substantial integrated engineering project, independent investigation and advanced elective study within the domains. The academic framework requires this Stage 4 element; its course set and choice structure remain to be defined through the later curriculum map and degree plan. | All eight domains contribute. GC-12 is completed through independent investigation, and earlier capabilities are re-evidenced through the complete capstone package and other programme evidence. GC-13 remains independently evidenced through LANG. |

These are programme-level emphases, not exclusive lists. Mathematical and scientific work continues through all four stages. The approved stream architecture determines each stream's detailed progression and the knowledge architecture defines the knowledge relationships.

### 4.3 Prerequisite-driven ordering

A learner proceeds when the knowledge and capabilities needed for the next work are present. The approved prerequisite graph governs hard course dependencies. Calendar order, course level, catalogue order or an informal notion of a year must not be used to invent a prerequisite that the catalogue does not declare.

A stage is an organising view over the progression, not a new prerequisite graph. Course relationships retain their approved distinctions: prerequisite, corequisite, recommended preparation and external formal prerequisite. The current approved catalogue and graph contain no corequisite declarations and assert no external institutional prerequisites.

### 4.4 Entry, exit and readiness

Stage descriptions may state the knowledge and capabilities normally expected at entry and the evidence that shows the stage's intended development. Those statements must be derived from the framework, knowledge architecture, catalogue, prerequisite graph and approved stream outcomes.

Stage boundaries must not introduce additional course prerequisites, blanket course-access restrictions, calendar deadlines, prescribed durations, examinations, pass thresholds or sign-off requirements absent from the approved sources. A stage-entry or stage-exit statement is descriptive unless its underlying requirement is already an approved prerequisite or capability requirement.

Where the learner has acquired prerequisite knowledge elsewhere or previously, the curriculum architecture's self-study readiness route may establish that knowledge without requiring unnecessary repetition of a whole prerequisite course. A readiness demonstration is not automatic course-completion credit and does not erase knowledge gaps. The relevant course specification must state any applicable diagnostic and evidence.

No stage may assume knowledge that has neither been taught nor declared as a prerequisite nor established through the approved readiness route. Any proposed additional mandatory stage gate requires an explicit programme-owner decision and amendment of the document that owns the affected rule.

### 4.5 Integration in every stage

Every stage must contain at least one artefact combining a hardware element, a software element and a written account that explains the hardware/software boundary. The form and difficulty of the artefact must be appropriate to the stage's learning outcomes and available safe equipment. It must be genuine evidence, not a decorative activity alongside unrelated theory.

### 4.6 Stage 4 and the capstone

Stage 4 is not a collection of unrelated advanced courses. It includes the required `DES-401` capstone, with a substantial integrated engineering project and a distinct independent investigation. The two components form one capstone submission package but have separate outcomes, deliverables and assessment criteria. The engineering project does not substitute for the investigation, and the investigation does not substitute for the engineering build and verification.

The package re-evidences GC-01 through GC-12 through the appropriate component evidence. GC-13 remains separately evidenced through LANG. The detailed evidence split is specified in §9.

**Authority:** `governance/00-academic-framework.md` §4; `degree/knowledge-architecture.md`; `degree/course-catalogue.md`; `degree/prerequisite-graph.md`; `programme/02-streams.md`.

**Boundary:** This Bible does not assign any of the 45 courses to a stage. That is the next separate curriculum-map deliverable. It does not allocate semesters, calendar years, deadlines, credits or workloads.

---

## 5. Course requirement structure and programme composition

### 5.1 Course identity and classification

Every course has the identity and required metadata defined by the curriculum architecture. Its code identifies its primary academic domain and level, not a stream, semester or calendar year. Its attributes remain distinct:

- **Requirement status:** Required, Elective or Optional.
- **Instructional character:** the kind of learning and performance the course requires.
- **Delivery format:** how the learning is delivered.
- **Lifecycle status:** where the course stands in its specification, review and adoption process.
- **Stream affiliation:** the management owner recorded in the catalogue; it is not the course's requirement status or primary domain.

The catalogue uses `foundation` for the affiliation of shared mathematics and physics courses. This is a catalogue affiliation label, not a fifth management stream.

### 5.2 Required courses

A Required course is compulsory for every learner following the programme, subject to any formally approved programme change. It must be justified because it develops a capability that cannot otherwise be adequately developed, supplies essential foundational knowledge, provides a necessary design/laboratory/integration experience, or secures required domain coverage.

The required set must, collectively, cover all eight academic domains and all thirteen graduate capabilities. Advanced Level 400 work must be reachable without relying on an optional course or an unapproved elective to provide essential coverage. A course is not required merely because another university offers a similar subject or because the topic is interesting.

### 5.3 Elective courses

An Elective is chosen from an approved group to satisfy a defined programme requirement. An elective group must identify the capability or domain it serves, the permitted choices, the prerequisite conditions, the number of choices or credit requirement, and any incompatible combinations. A learner's choice must preserve required domain and capability coverage and a feasible prerequisite path.

The academic framework requires advanced elective study within domains in Stage 4. That requirement is not yet operationalised as an approved elective group: the current catalogue contains no course classified as Elective and explicitly reserves the elective set and required choices for later programme planning. The provisional curriculum map must show how the existing 45-course structure relates to the Stage 4 elective requirement and identify any structural gap. The degree plan must then define the permitted choices and any credit/choice amount; any required catalogue additions or reclassifications must be separately approved. Until that structure is approved, no particular elective choice or substitution is active, and the programme cannot claim that the Stage 4 elective requirement has been fulfilled.

An elective must not be invented merely to fill a category, inflate the course count or imitate another institution. If the later degree plan activates an elective requirement, it must do so from an approved course set and demonstrate that the required coverage remains complete.

### 5.4 Optional courses

An Optional course is supplementary enrichment. It is not needed for programme completion and does not satisfy a required or elective obligation unless a separate explicit approval classifies it as an eligible elective.

The approved catalogue records `HUM-104 — French Beginner Trial` as Optional. It may be activated only after the four-week introductory trial has been reviewed and the programme owner decides whether to continue. The decision considers retention, willingness to study and its effect on German and English. French does not displace German, English or CE and is not a graduation requirement.

### 5.5 Current catalogue composition

The approved Prompt 7 catalogue is the authority for the named course records. Its approved 2026-12-04 snapshot contains:

| Requirement status | Course count |
|---|---:|
| Required | 44 |
| Elective | 0 |
| Optional | 1 |
| **Total** | **45** |

The 45 courses are distributed across the approved course levels as recorded in the catalogue: 11 Level 100, 12 Level 200, 15 Level 300 and 7 Level 400. These are current catalogue facts, not permanent constitutional numbers. Changes must follow the curriculum architecture's revision and approval rules.

### 5.6 Shared foundations and course ownership

A shared course is one course with one course identity and one delivery/specification record. Its contribution to multiple streams does not create duplicate courses, duplicate course completion or separate delivery requirements.

The catalogue identifies:
- a common programme core, including technical communication/research and engineering ethics;
- shared mathematics and physics foundations required by CE and Q, with selected foundational mathematics also supporting CP;
- CE-owned engineering progression and shared engineering/computing preparation;
- Q-owned quantum specialisation courses, supported by shared mathematics, physics, engineering and computing foundations;
- CP-owned algorithmic development alongside shared programming and mathematics foundations;
- required LANG courses and the conditional optional French trial.

The catalogue's stream ownership and shared-requirement tables are authoritative. This Bible does not reproduce the full course list or imply that every course serving a stream is exclusive to it. The course's one catalogue affiliation identifies its management owner; other streams may still rely on it as a shared requirement.

### 5.7 Coverage and change control

Every required course must contribute to approved capability and knowledge coverage. Removing, retitling, narrowing or reclassifying a course may create a coverage gap or dependency change; such changes must be evaluated against the knowledge architecture, catalogue, prerequisite graph and any degree plan before approval.

**Authority:** `governance/01-curriculum-architecture.md` §§2–5, 7, 10; `degree/course-catalogue.md` §§1, 3–6; `degree/prerequisite-graph.md`.

**Boundary:** The Bible does not name every course, set an elective credit total, decide the elective group or assign courses to stages. The provisional curriculum map and later degree plan make those allocations without changing approved catalogue entries by implication.

---

## 6. Academic depth, levels and learning standards

### 6.1 Academic levels

The approved course levels describe intellectual demand:

| Level | Meaning |
|---|---|
| **100 — Foundation** | Introduces and establishes the foundational concepts and methods needed for later study. |
| **200 — Core** | Develops core disciplinary principles, methods and applications. |
| **300 — Intermediate/advanced** | Requires more independent analysis, integration and engineering application. |
| **400 — Advanced** | Requires advanced design, analysis, integration, evaluation or investigation. |
| **500 — Extension** | Optional advanced extension only where explicitly approved. |

A course's level is determined by its highest sustained learning outcomes and assessed intellectual work, not its title, amount of content or use of advanced terminology. A higher-level course may review prerequisite material without being downgraded. No course may rely on undeclared knowledge. Levels do not map automatically to stages or calendar years.

### 6.2 Required depth dimensions

Each course must address the seven depth dimensions appropriate to its outcomes and level:

1. definitions and concepts;
2. underlying principles;
3. derivation or theoretical reasoning;
4. worked applications;
5. limitations and assumptions;
6. cross-disciplinary connections;
7. advanced applications appropriate to the course level.

A dimension that genuinely does not apply must be identified and justified; it must not simply be omitted. The course specification records how the dimensions are taught and assessed. A list of topics or a collection of links is not a substitute for instruction at the declared level.

### 6.3 Mathematical and scientific standards

Mathematical and scientific claims must state assumptions and conditions. Important results must be derived or attributed to an identified source when their derivation is outside scope. Proofs must establish their claims; relevant counterexamples must be used where they expose false generalisations. Exact results must be distinguished from numerical approximations, and equations must be interpreted physically, mathematically or computationally where that meaning is part of the outcome.

Mathematics runs through the programme and is applied where it is needed. Physical explanations must follow from scientific principles and make predictions under stated assumptions. Measurement evaluates the model; an observation without interpretation is not sufficient evidence.

### 6.4 Programming, computational and toolchain standards

Each course requiring programming must define a coherent required language and toolchain, identify relevant compiler/interpreter/runtime and build/test tools, state required versions and provide complete reproducible examples. Underlying computing concepts must be taught rather than hidden behind unexplained frameworks. Testing, debugging, edge cases, correctness and computational cost are explicit learning activities whenever required by the outcomes.

Required examples must be complete and runnable as claimed. Dependencies, setup, inputs, commands and expected outputs must be stated. A framework or tool may assist learning but may not replace the approved outcome.

### 6.5 Workload and credit conventions

The curriculum architecture defines the internal workload convention: 50 notional hours per taught/laboratory credit and at least 100 notional hours per standalone research/training credit. Credit represents total learner effort, not contact or video hours. Workload must be estimated from actual learning activities and stated assumptions, not assigned by course level or copied from another institution.

No total programme credit volume, per-stage credit total, semester load or weekly workload is declared by this Bible. The degree plan must make any later allocation transparently under the approved convention. The use of an internal credit convention creates no transferable credit or accreditation claim.

### 6.6 Prerequisites and readiness

A hard prerequisite is used only where prior knowledge is necessary for normal progression. Every such relationship requires a knowledge rationale. Corequisites are exceptional and require genuine concurrent dependence. Recommended preparation describes useful context but is not a hard gate. External formal prerequisites, if any are ever proposed, must be separately identified and verified; the current catalogue asserts none.

The graph must remain acyclic and free of dangling course references and unjustified redundant edges. The smallest sufficient prerequisite set is preferred. The approved graph currently contains 45 course nodes, 66 hard prerequisite edges, zero corequisites and 12 recommended-preparation relationships; its six recorded validation checks pass. The graph is derived from and validates the catalogue; it does not independently amend course relationships.

For self-study, a documented readiness route may establish that the learner already has prerequisite knowledge. This avoids unnecessary repetition but does not confer automatic course completion. Target courses must teach narrow foundations internally where the approved catalogue and graph rely on that arrangement. The course specifications must preserve the teaching boundaries recorded in the catalogue and Prompt 8 report.

### 6.7 No unapproved scope or outcome changes

A course may not invent prerequisites, omit an approved outcome, change a course's required practical scope or raise its level without following the owning architecture and programme approval process. A course specification implements the approved catalogue; it does not silently redefine it.

**Authority:** `governance/01-curriculum-architecture.md` §§3, 5, 6, 9–11; `governance/02-course-generation-standard.md` §§6–9; `degree/knowledge-architecture.md`; `degree/course-catalogue.md`; `degree/prerequisite-graph.md`.

**Boundary:** This Bible does not write syllabi, unit sequences, derivations, exercises, tool lists, per-course credit values or total programme workload.

---

## 7. Assessment and evidence of competence

### 7.1 Assessment principles

Every approved learning outcome must be assessed at least once. Each assessment task must map to the outcome or outcomes it measures, and the evidence demanded must be sufficient for the performance being claimed. Marks, answer keys, worked solutions, rubrics and self-check criteria must be available before the learner attempts the relevant assessment.

Course assessment samples both individual learning units and the course as a whole. Practical work must be reproducible to the extent claimed. Major projects require defined deliverables and criterion-specific rubrics. The exact assessment architecture is owned by the course-generation standard.

### 7.2 Assessment forms

The programme may use the assessment forms appropriate to the outcome and instructional character: problem sets, programming assignments, written examinations, laboratory work, design projects, technical reports and research assignments. No form is required merely by convention. The task must measure the outcome and produce evidence that can be inspected.

### 7.3 Assessment functions

Four functions remain distinct:

- **Entry assessment** checks readiness or identifies gaps. It is not evidence that a current course outcome has been achieved.
- **Formative assessment** gives diagnostic feedback during learning and helps the learner correct misunderstandings.
- **Unit assessment** checks the outcomes assigned to a learning unit.
- **Cumulative assessment** checks retention and integration across units and the course.

Practice, formative work, scored assessment and programme-completion evidence must be labelled accurately. Attendance, time spent, page count, resource completion or an unverified statement that work was completed never substitutes for evidence.

### 7.4 Self-marking and verification

The learner marks their own work against published answer keys, worked solutions, rubrics, explicit criteria or reproducible tests. AI does not assign marks or grade the learner's work. Feedback may explain concepts, identify inconsistencies or help the learner understand a published criterion, but it must not be represented as an independent official grade.

Answer keys and solutions must explain reasoning sufficiently for self-checking. Code and numerical outputs need a reproducible verification basis. A result that has not been checked must not be presented as verified. The programme owner marks their own school papers; the programme does not mark or grade school work.

### 7.5 Evidence quality

A competence claim must point to retained evidence and explain what that evidence establishes. It must distinguish successful performance from partial work, simulation from physical measurement, calculation from observation, and a correct result from an unsupported assertion. Limitations and unverified outcomes must be recorded rather than hidden.

The form of evidence depends on the outcome. Examples include derivations and proofs for mathematical reasoning; programs, tests and debugging records for software; circuit designs, simulations and safe measurements for electronics; reproducible builds and firmware for embedded systems; design requirements and verification results for engineering design; and original written, spoken or research outputs for communication and investigation.

### 7.6 Programme-level evidence record

At completion, the learner must be able to present an evidence record mapping each graduate capability to the courses, outcomes and retained evidence that demonstrate it. The record should identify the relevant version of the course/assessment, the evidence location, the criterion applied and any limitation. A capability is not complete merely because the catalogue maps a course to it.

### 7.7 Assessment change control

A change to a course's required assessment or completion requirements is a major revision under the approved curriculum architecture's semantic-versioning rules. It requires a curriculum-dependency review before the revised course can proceed to approval. The review must consider the affected outcomes, evidence claims, prerequisite relationships and downstream courses; the course version and its affected dependent records must then be updated and reviewed through their applicable approval gates.

**Authority:** `governance/02-course-generation-standard.md` §§4–5 and 11–13; `templates/assessment-template.md`; `governance/00-academic-framework.md` §2.

**Boundary:** This Bible does not create assessment instruments, mark schemes, course grades or a universal numerical pass threshold. Those are specified under the course-generation standard and course templates.

---

## 8. Laboratory, practical and project requirements

### 8.1 Practical work follows outcomes

Practical work must be proportionate to the learning outcomes and instructional character. Theory courses require conceptual and analytical evidence; analytical courses require independent problem-solving; computational courses require reproducible implementation and interpretation; laboratory courses require procedure, data, analysis and uncertainty where relevant; design/project courses require requirements, alternatives, rationale, build, verification and evaluation; research courses require a question, evaluated sources, method, findings and limitations.

Not every course requires a physical laboratory. Every practical capability that is claimed must, however, be assessed through evidence appropriate to that capability.

### 8.2 Physical and virtual work

Simulation may be used when it genuinely teaches the intended skill or when equipment is unavailable. A simulation result is evidence about the simulated model and its assumptions; it is not a physical measurement. Simulation cannot establish component tolerances, real-device noise or other behaviour it does not model.

Where physical implementation or measurement is a required outcome, simulation may prepare the learner but cannot replace the required physical evidence. If equipment is unavailable, the record must state what has been verified, what has been simulated and what remains unverified. An alternative activity must not be described as satisfying a physical outcome that it cannot test.

### 8.3 Safety

All home practical work is restricted to safe low-voltage activity. Mains-voltage experiments and unsafe home experiments are prohibited. Each laboratory or practical record must identify relevant equipment, software and versions, operating limits, hazards and safety requirements. A procedure that cannot be carried out safely within the learner's environment is not an acceptable required activity.

### 8.4 Equipment, software and budget

Practical work must use free/FOSS tools and equipment supportable within the recorded LKR 2,000–5,000 monthly hardware budget. Purchases should be tied to a learning milestone and its outcomes, not to a recurring assumption that the budget must be spent. Tool and equipment costs must be checked when a purchase is proposed. No course may depend on paid subscriptions, unavailable instructor facilities or Windows-only software.

For Q, real hardware understanding is developed through physics, electronics, documented platform architecture, control/readout analysis, calibration and benchmark data, and available simulation or cloud access. The programme does not require or imply home fabrication of advanced quantum processors.

### 8.5 Project requirements

A major project must have a defined problem, requirements, constraints, alternatives, design rationale, implementation or prototype, verification plan, test evidence, evaluation, trade-off analysis and technical documentation. Its deliverables must map to the outcomes it claims to assess. The project rubric must describe each performance band for each criterion. A build without an account of its behaviour, verification, failures and limitations is incomplete evidence.

### 8.6 Stage integration

Each of the four stages must contain at least one artefact spanning a hardware element and a software element, accompanied by a written technical account that explains the boundary between them. The artefact must be appropriate to the stage and its established prerequisites. Its purpose is to demonstrate integration as a continuing programme principle, not to create a new hidden stage gate.

**Authority:** `governance/01-curriculum-architecture.md` §8; `governance/02-course-generation-standard.md` §9; `templates/laboratory-template.md`; `templates/project-template.md`; `programme/02-streams.md`.

**Boundary:** This Bible does not prescribe component lists, laboratory procedures, project briefs or equipment purchases. Those belong to the relevant course, laboratory and project records.

---

## 9. Research, capstone and graduation expectations

### 9.1 Independent investigation

GC-12 requires the learner to define a question, find and evaluate relevant sources, choose and justify a suitable method, analyse evidence and produce a defensible answer with stated limitations. The method must be independently selected and defended; the learner must not merely execute a method supplied as a recipe.

The investigation may be connected to the broad subject of the engineering project, but it must have a distinct research question, evidence trail and analytical purpose. A project retrospective, a list of sources or a report that only describes the build does not satisfy the independent-investigation requirement.

### 9.2 DES-401 capstone structure

`DES-401` is the required Stage 4 capstone. It is one capstone submission package with two distinct, separately assessable components:

1. **Integrated engineering project.** A substantial hardware/software artefact and its technical account, including requirements, design rationale, implementation, verification, evaluation, relevant measurement or testing, trade-offs and limitations.
2. **Independent investigation.** A distinct research question, evaluated sources, a justified method, analysis, findings, limitations and a separate written research account.

The components may concern the same broad technical subject, but the investigation must not be reduced to the project report or a retrospective description of the build. Each component has its own explicit outcomes, evidence requirements and assessment criteria. Neither component substitutes for the other. Completion of DES-401 requires satisfactory completion of both components under the approved course specification.

### 9.3 Capstone capability evidence split

The **complete DES-401 capstone package** re-evidences GC-01 through GC-12 through the appropriate component evidence. The engineering-project artefact alone is not claimed to demonstrate every capability.

The engineering-project component provides direct, assessable evidence for the relevant engineering capabilities GC-01 through GC-11: mathematical and scientific reasoning; software construction; digital design; architecture; embedded and systems work; hardware/software integration; experimentation and measurement; engineering design; and technical communication. The course specification must identify which project deliverables and criteria demonstrate each claimed capability.

The independent-investigation component is the primary evidence for GC-12. It must independently demonstrate question formulation, source evaluation, method selection and justification, evidence analysis, defensible findings and limitations. It may also provide technical-communication evidence where its own outcomes and criteria assess that capability, but that does not remove its GC-12 obligation.

The full DES-401 course specification must include a component-to-capability-to-outcome-to-evidence map and separate assessment criteria for the engineering project and independent investigation. A capability may not be credited merely because it appears in a course or project title. GC-13 remains separately evidenced through LANG and is not replaced by the capstone.

### 9.4 Programme completion requirements

The programme may be recorded as internally complete only when all of the following are satisfied:

1. **Required course completion:** all courses classified Required in the approved catalogue have been completed under their approved course specifications and assessment criteria. Shared courses are completed once, even where they satisfy more than one stream's requirements.
2. **Domain coverage:** the required course and evidence set covers all eight academic domains to the scope required by the framework and knowledge architecture.
3. **Graduate capabilities:** retained evidence demonstrates all thirteen capabilities GC-01 through GC-13. A catalogue mapping alone is insufficient.
4. **Stage integration:** each of the four stages has its required hardware/software integration artefact and written account, with the boundary explained.
5. **Practical and design evidence:** all required laboratory, practical, design and project outcomes have appropriate evidence; simulated or inferred work is not misrepresented as physical verification.
6. **Capstone:** both the integrated engineering project and independent-investigation components of DES-401 are satisfactorily completed and separately evidenced.
7. **Stage 4 advanced elective study:** the learner completes the approved elective requirement within the domains once the curriculum map and degree plan have defined and approved its course set and choice structure. The current catalogue has no course classified as Elective, so this part of the framework requirement remains unresolved and cannot be treated as satisfied by assumption.
8. **Programme audit:** the completion record demonstrates coverage, traceability, assessment completion, prerequisite integrity, evidence quality and resolution or explicit disclosure of any remaining limitations.

The current catalogue has 44 Required courses, no Elective courses and one Optional course. `HUM-104` is not needed for completion. The absence of an active elective group is a documented planning dependency, not evidence that Stage 4 advanced elective study is unnecessary. Any elective group and related catalogue changes require the appropriate approval before they become operative.

Course-specific satisfactory performance is determined by the published outcomes, assessments, rubrics and completion criteria in the approved course specifications. This Bible introduces no universal GPA, grade average or numerical programme-wide pass threshold. The degree plan may express the final audit and any approved credit structure, but it may not weaken the capability, domain, practical or capstone requirements established here and in the academic framework.

### 9.5 Research integrity

Research sources must be genuine, relevant, evaluated and cited. Claims and methods must be traceable to the sources and evidence on which they depend. Results must be reproducible where the method and available resources permit; otherwise, the limits to reproducibility must be stated. Simulation results must be identified as results from a model and must not be reported as physical measurements. Prior work, data, code, ideas and other contributions must be attributed accurately.

### 9.6 External milestones are not graduation conditions

NOI participation is a recurring objective when the learner is eligible and prepared; IOI remains an aspiration through the official selection pathway. Neither qualification nor selection is guaranteed, and neither is a condition for programme completion. Eligibility, registration rules and event dates must be checked with the responsible organiser for each cycle.

### 9.7 Nature of the completion record

The completion record may describe the programme's scope, the work completed, the capabilities evidenced and the limitations of the evidence. It must not describe the learner as holding an accredited degree, transferable credit or a qualification awarded by another institution. Internal completion is a programme-owner determination about the evidence; it is not an external academic credential.

**Authority:** `governance/00-academic-framework.md` §§2, 4; `degree/course-catalogue.md` §§3, 5 and 6; `degree/prerequisite-graph.md`; `programme/02-streams.md`; `templates/project-template.md` and `templates/assessment-template.md`.

**Boundary:** This Bible does not set DES-401's detailed brief, individual assessment tasks, credit value, semester placement or total graduation credits. Those belong to the course specification and later degree plan within the requirements above.

---

## 10. Quality assurance, governance and revision

### 10.1 Separate academic and publication approval

Academic approval confirms that an exact document revision is acceptable within its academic role. Publication approval confirms that an exact public edition may be released under the website publication policy. They are separate decisions. Academic approval does not authorise website publication or production deployment.

### 10.2 Approval gates

Each substantive programme document has an explicit approval gate. Work downstream of a gate must not be treated as approved before that gate is passed. Correcting, auditing, generating or committing a document does not itself approve it. Only the programme owner's explicit approval of the exact reviewed revision counts.

Approval of a governing document does not automatically approve dependent documents. A changed owner document requires the affected dependants to be reviewed and, where required, regenerated and reapproved. An AI-generated document, completed template, successful build or passing automated check is not programme-owner approval.

### 10.3 Course quality assurance

Every course submitted for approval must complete the five audits defined in the approved course-generation standard:

| Audit | What it examines |
|---|---|
| **Academic** | Contribution to the framework, disciplinary correctness, declared level, depth and validity of academic/engineering claims. |
| **Curriculum** | Capability mapping, prerequisites, continuity, workload, duplication, metadata, version and lifecycle compliance. |
| **Pedagogical** | Whether the course teaches its outcomes and supports independent learning with a coherent sequence, practice, feedback and usable resources. |
| **Assessment** | Whether assessments validly measure outcomes and provide sufficient self-checkable evidence. |
| **Technical** | Source and link verification, tools and versions, reproducibility, practical-work integrity, evidence limits, template use and document consistency. |

Each audit returns exactly one result: **PASS**, **FAIL** or **NEEDS REVIEW**. PASS requires completed checks and sufficient evidence. A missing or incomplete check is NEEDS REVIEW, not PASS. A known defect is FAIL. All five audits must PASS, and the programme owner must approve the exact reviewed course version before it enters the approved lifecycle state. A separate adoption decision is required before a course becomes active.

### 10.4 Course lifecycle and versioning

The approved curriculum architecture defines seven lifecycle states:

`planned → specified → developing → review → approved → active → deprecated`

A course must satisfy the recorded entry conditions for its status. Lifecycle status is distinct from its Requirement status (Required, Elective or Optional). Course versions use the approved semantic-versioning convention MAJOR.MINOR.PATCH. Major revisions require a curriculum-dependency review; the revision history must preserve the prior approved version and record the reason, date, change class and affected dependencies.

The Bible does not add lifecycle states or alter the versioning rules. The curriculum architecture and course-generation standard remain authoritative.

### 10.5 Revision classes and dependency effects

Changes are made in the document that owns the affected rule. A change to programme identity, capabilities, domains, stages or governing principles begins in the academic framework. Course architecture, course generation, stream ownership, knowledge architecture, course records, prerequisite relationships and publication controls each have their own owner documents.

Course revisions must follow the semantic-versioning rules in governance/01-curriculum-architecture.md §2.4:

- **MAJOR** is required when a change makes the previous course version academically non-equivalent for progression or completion. Triggers include a material change to course purpose, level, learning outcomes, prerequisite set, required scope, required assessment or completion requirements, or credit/workload basis. A major revision requires a recorded curriculum-dependency review, including affected prerequisites and downstream-course dependencies.
- **MINOR** is used only for backward-compatible additions or refinements that preserve course identity, level, outcomes, prerequisites, required assessment/completion expectations and credit/workload basis.
- **PATCH** is used only for corrections that do not change academic meaning or required learning, such as typographical, formatting, reference or other non-substantive documentation corrections.
- **A new course code** is required when a course is split into genuinely different courses or replaced by a substantially different course. A retired code is not reassigned to an unrelated course.

Every version change must retain the revision history required by the curriculum architecture, including the prior and new versions, date, change class, summary, rationale and affected dependencies. The course package and its approval record must identify the exact version reviewed; a revised version does not inherit approval from an earlier version.

Before a substantive revision is approved, its record must identify the document and revision being changed, the reason, the owning authority, affected dependent documents, the required update order and the approvals needed. Dependent records must not be described as current against an amended source until the required review or regeneration has occurred.

### 10.6 Decision and revision records

Maintain approval records, audit history, revision history and a decision register. Earlier approvals are preserved and not overwritten. A later decision resolves only the question it explicitly addresses; it does not silently reopen unrelated approved decisions.

### 10.7 Programme review

Review the programme against actual completed work and retained evidence, not intention, time spent or resources collected. When a standard changes, amend the owner document first, then review or regenerate dependants in the correct order. Capacity limits or slippage are recorded honestly; academic standards are not silently lowered to make a schedule appear complete.

### 10.8 Defect handling

A known defect must be recorded and corrected. A course with a failed audit returns to developing under the approved lifecycle rules. NEEDS REVIEW prevents approval until the missing evidence or check is supplied. A partial course package cannot receive PASS merely because its available sections appear correct.

**Authority:** `governance/02-course-generation-standard.md` §§11–13; `governance/01-curriculum-architecture.md` §§2.4 and 10; `website/publication-policy.md`.

**Boundary:** This Bible does not create a sixth audit, invent lifecycle states, modify semantic versioning or approve any course. It binds the programme to the existing approved controls.

---

## 11. Document hierarchy, authority and revision control

### 11.1 Distinct kinds of precedence

The repository separates three kinds of direction. They must not be collapsed into one ranking.

**Commissioning instructions — what work is being requested.** `programme/prompt-latest.md` and `programme/prompt-recent.md` define the commissioned task, scope, deliverables, work order and approval gates for the work they govern. A prompt does not silently amend approved academic policy. If a task requires a policy amendment, the owning document must be revised and receive the approval required for that document.

**Learner constraints — what the programme must accommodate.** For learner-specific facts and constraints, use the source order recorded in the approved outline: `sources/clarification.md`, then `sources/programme-brief.md`, then `sources/prompts-history.md`, then `sources/originality-rule.md`. A later explicit programme-owner decision resolves an earlier intake ambiguity only for the question it addresses. Verify external factual claims and current external requirements against the relevant primary source.

**Academic document authority — what governs programme content.** The scoped owners in §11.2 govern their subject areas. The academic framework is the highest academic authority. Learner constraints inform programme design but do not replace academic-governance documents.

### 11.2 Scoped authority of programme documents

The programme does not use one simple total ranking for every file. Each approved document owns a defined subject area. A specialised document governs the detail delegated to it while remaining within the boundaries set by its governing documents.

| Document | Authority it owns | Boundary and dependency |
|---|---|---|
| `governance/00-academic-framework.md` | **Highest academic authority:** programme identity, graduate capabilities, domains, four-stage progression and governing principles. | No subordinate programme document may contradict or amend these matters. Changes begin here and require approval. |
| `governance/01-curriculum-architecture.md` | Course identity and representation, codes, academic levels, classifications, credit/workload conventions, relationship types, laboratory/project expectations, lifecycle and versioning. | Must conform to the academic framework. |
| `governance/02-course-generation-standard.md` | Course-generation workflow, course and unit specification requirements, Scholar structure, content depth, instruction, assessment, generation rules and course quality audits. | Must conform to the framework and curriculum architecture. It governs how courses are specified, not what the graduate capabilities are. |
| `programme/02-streams.md` | Ownership, progression, outcomes, evidence and review rules for CE, Q, CP and LANG. | Must conform to the academic framework. Course identity and metadata remain governed by the curriculum architecture. |
| `templates/*` | Required structures for course, unit, laboratory, project and assessment documents. | Implement the approved architecture and generation standard; a template cannot weaken either. |
| `degree/knowledge-architecture.md` | Knowledge areas, subtopics and knowledge-dependency relationships. | Must cover the framework's domains and capabilities. It does not independently change capabilities or course relationships. |
| `degree/course-catalogue.md` | Named courses, approved scope and metadata, stream affiliation, capability mapping and course-level relationship declarations. | Must conform to the framework, architecture, generation standard, streams and knowledge architecture. It is authoritative for the course records it contains. |
| `degree/prerequisite-graph.md` | Validated graph derived from catalogue relationships and the associated graph-integrity checks. | Validates and represents the catalogue; it does not independently amend course records. A course relationship is changed in the catalogue first, then the graph is regenerated and revalidated. |
| This Curriculum Bible | Programme-wide integration, document structure, delegation, cross-document relationships, completion expectations and revision procedure within its assigned scope. | It does not outrank the framework or independently change rules owned by specialised documents. |
| Future curriculum map and degree plan | Stage allocation, stream/course progression map, course-role composition and later calendar/credit/workload allocation. | Must conform to the approved framework, Bible, architecture, catalogue and graph. It cannot silently change course records or prerequisites. |
| Future course specifications and learning materials | Detailed course outcomes, units, resources, instruction, assessment and learner-facing materials within approved course scope. | Must conform to all applicable governing documents, templates, catalogue records and prerequisites. |
| `programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` | Personal operating plan, schedule and progress record. | Operational outputs only; they do not establish academic policy or course relationships. |
| `website/publication-policy.md` and publication manifest | Website eligibility, public-edition review and release controls. | Govern publication only. Publication approval is separate from academic approval. |

Where several documents apply, read them together by scope. The governing document establishes the boundary; the specialised document supplies its delegated detail. For example, the framework owns a capability, the generation standard specifies how a course must teach and assess it, the template supplies the required document structure, and the catalogue records which courses contribute to it.

### 11.3 Authority and limits of this Bible

This Bible integrates the programme structure and states how its documents relate. It may clarify cross-document procedures where the approved owners leave the process open, provided the clarification does not contradict or weaken an approved rule.

It is not a new highest-level academic authority. The approved academic framework remains the top of the academic hierarchy. The curriculum architecture, generation standard, stream architecture, knowledge architecture, catalogue and prerequisite graph remain authoritative within their respective scopes.

If a summary in this Bible differs from its owner document, the owner document controls and this Bible must be corrected. This Bible may not add, remove or reinterpret a capability, domain, stage, stream rule, course rule, assessment requirement or prerequisite by presenting the change as an umbrella provision.

### 11.4 Conflict-resolution procedure

When two statements appear to conflict:

1. Identify the subject: commissioning instruction, learner constraint, academic policy, course architecture, course generation, stream management, knowledge relationship, course record, degree-plan allocation, operational study plan or publication.
2. Apply the commissioning instruction to the requested work only. If it would require changing approved policy, revise the owning policy document through its approval process.
3. Check the relevant learner-constraint source and verify external factual or institutional claims against appropriate primary sources.
4. Apply the document that owns the subject. The framework controls programme identity, capabilities, domains, stages and principles; specialised owners control only their delegated scopes.
5. Do not prefer a document merely because it is newer or appears earlier in a list.
6. If two approved owners genuinely conflict after their scopes and dependencies are applied, stop. Record the conflict and obtain an explicit programme-owner decision. Amend the relevant owner document or documents, then revise affected dependants.
7. Keep drafts, generated courses, schedules, trackers, archived conversations and unapproved summaries subordinate to approved authorities.

External sources establish facts about external offerings, standards or requirements. They do not silently create or amend internal programme policy.

### 11.5 Sources versus outputs

`programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` and material under `archive/` are outputs or history, not authority for academic or governance decisions. They may be inspected to find defects in those outputs but do not become source requirements because they already exist.

A draft course, generated study plan, website page or AI response likewise cannot override an approved governing document.

### 11.6 Revision authority and dependency order

A rule must be changed in the document that owns it. Do not use this Bible, a course specification, catalogue, schedule or prompt response as a side channel to change a rule owned elsewhere.

| Subject of proposed change | Amend and approve first | Then review or regenerate |
|---|---|---|
| Programme identity, graduate capabilities, domains, stages or governing principles | `governance/00-academic-framework.md` | All affected governing and dependent documents, including architecture, generation standard, streams, knowledge architecture, catalogue, graph, curriculum map, degree plan, course specifications and this Bible. |
| Course codes, course-record fields, levels, requirement classifications, credit/workload conventions, relationship definitions, lifecycle or versioning | `governance/01-curriculum-architecture.md` | Affected generation rules and templates; then catalogue records, prerequisite graph, curriculum map, degree plan and course specifications. |
| Course-generation workflow, course/unit structure, content-depth, teaching, assessment or course QA | `governance/02-course-generation-standard.md` | Affected templates and course specifications; repeat required audits. Revisit catalogue or graph records only if the approved change affects their fields, scope or relationships. |
| Stream ownership, priority, outcomes, progression, evidence or review | `programme/02-streams.md` | Affected catalogue affiliations and mappings, knowledge/capability coverage records and operational plans. |
| Knowledge areas, subtopics or knowledge dependencies | `degree/knowledge-architecture.md` | Affected catalogue mappings and dependent curriculum analyses; update course prerequisites only if a genuine course-dependency change is established. |
| Named course, course scope, metadata, capability mapping or course prerequisite/corequisite/recommended-preparation declaration | `degree/course-catalogue.md` | Regenerate `degree/prerequisite-graph.md` from the exact revised catalogue; rerun graph and coverage checks; revise affected curriculum-map, degree-plan and course-specification records. |
| Graph representation or validation defect where catalogue relationships are correct | `degree/prerequisite-graph.md` | Regenerate from the exact current catalogue and repeat affected validation checks. Do not change catalogue relationships merely to make a rendering pass. |
| This Bible's integrative rules, document map or cross-document revision procedure | This file | Recheck all cited owners and affected dependants; obtain programme-owner approval of the exact revised Bible. |
| Curriculum-map stage allocation or cross-stream mapping that does not change course records | `degree/curriculum-map.md` once created | Recheck stage logic, stream coverage, capability mapping and downstream degree-plan implications; obtain approval of the exact map revision. |
| Personal schedule, daily queue or progress-record presentation | Relevant `programme/` operational output | Review affected schedules and tracker entries; do not change academic policy. |
| Website eligibility or public release | `website/publication-policy.md` and publication manifest | Review the exact public edition and release controls separately; no academic status changes. |

For every substantive change, record the owning document, exact revision, reason, affected dependants, required update order and approvals. Preserve earlier approval records. A dependent document must not be described as current or approved against a changed source until it has been reviewed and, where required, regenerated and reapproved.

### 11.7 Current document status register

This register records the repository state at the time of this draft. **Approved** means that the programme owner approved the identified document or revision. File presence, completeness, a successful audit or this Bible's draft status does not imply approval.

**Approved governing documents and records**

| Document | Status |
|---|---|
| `governance/00-academic-framework.md` | **Approved 2026-12-03.** Highest academic authority. |
| `governance/01-curriculum-architecture.md` | **Approved 2026-12-03**, including approved lifecycle and versioning amendments. |
| `governance/02-course-generation-standard.md` | **Assembled and approved 2026-12-03**, §§1–13; its six retained part files are individually approved records. |
| `programme/02-streams.md` | **Approved 2026-12-03.** Four-stream architecture. |
| `degree/knowledge-architecture.md` | **Approved 2026-12-03.** Eight-domain knowledge architecture and recorded starting-level baseline. |
| Five canonical files in `templates/` | **All approved 2026-12-03.** Course, unit, laboratory, project and assessment templates. |
| `degree/course-catalogue.md` | **Approved 2026-12-04 — Prompt 7.** 45 courses: 44 Required and one Optional. |
| `degree/prerequisite-graph.md` | **Approved 2026-12-04 — Prompt 8.** 45 nodes, 66 hard prerequisite edges, zero corequisites, 12 recommended-preparation relationships; all six recorded checks PASS. |

**Drafts and operational working records**

| Document | Status |
|---|---|
| This file, `governance/00-curriculum-bible.md` | **Approved full-text Curriculum Bible — approved 2026-12-04.** The approved text is revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`. |
| `degree/curriculum-map.md` | **Approved 2026-12-04 — revision `0.1.1`.** All 45 catalogue courses are allocated once across four stages; all 66 approved prerequisite edges are preserved; approval is recorded against pre-approval blob `21b6fead90b9f1e3e7a3b24aa38baa53fd5a4ccc`. The Stage 4 elective group remains a degree-planning dependency. |
| `programme/00-bible.md` (Study Bible) | Corrected consistency edition; ready for approval audit, not approved. |
| `programme/01-first-month.md` | Superseded draft; not an active schedule and not approved. It must be rebuilt against the approved Study Bible before use. |
| `programme/tracker.csv` | Existing blank four-week tracker scaffold; operational record, not an approved schedule or governing document. |

**Not yet created**

| Output | Status |
|---|---|
| Degree plan | Not yet created; it follows the approved map and sufficiently complete course-definition work. Course and programme credit/workload totals must wait for defensible course workload estimates. |
| Individual course specifications and learning materials | Not yet created; each requires its own nine-stage generation, validation and approval process. |

**Separate publication status**

| Document/process | Status |
|---|---|
| `website/publication-policy.md` and website release process | Phase 0 implementation draft; no production release authorised. Academic approval of this Bible would not authorise website publication. A public edition requires separate review and approval. |

Reconcile this register whenever an approval, revision or lifecycle decision changes. The relevant owner document and programme-owner decision control; a README entry alone does not confer approval.

---

## 12. Approval gate and next work

### 12.1 Status of this document

The approved outline authorised the full Curriculum Bible to be drafted. The programme owner subsequently approved the completed text identified in the header as revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`, on 2026-12-04. This file is the approved normative Curriculum Bible. The earlier approved outline remains identifiable in Git history by its approval commit and file blob recorded in the header.

### 12.2 Approval criteria

Before approving this exact full-text revision, verify that:

1. all thirteen graduate capabilities, eight domains, four stages and four management streams are represented consistently with their approved owner documents;
2. the five governing principles, course requirement rules, learning standards and assessment expectations are not weakened or silently changed;
3. the stage definitions and capstone evidence split respect the approved framework, catalogue and prerequisite graph;
4. all required laboratory, safety, practical, research and completion expectations are clear and do not misrepresent simulated work as physical measurement;
5. the document hierarchy, conflict procedure and revision dependencies respect the approved scoped-authority model;
6. the status register matches the current repository and recorded decisions;
7. no new course prerequisite, elective obligation, stage gate, credit total, semester structure, grading threshold or publication approval has been invented;
8. references point to the correct owner documents and the full text contains no unresolved contradiction with an approved authority.

A missing check is not a pass. Any material contradiction or inaccurate status entry must be corrected before approval.

### 12.3 Meaning of approval

Approval of the exact full-text revision `draft-2` (blob `21696ecd48c5984812bc2fddec725d538d63873a`) confirms that it is accepted as the normative Curriculum Bible within the scope assigned by the academic framework and the approved outline. It does not amend or reapprove the framework, curriculum architecture, generation standard, stream architecture, knowledge architecture, catalogue, prerequisite graph or templates.

Approval does not approve the Study Bible, Month 1 schedule, curriculum map, degree plan, course specifications, learning materials or a public website edition. Those outputs have separate approval gates.

### 12.4 Next deliverable after approval

After the completed Curriculum Bible is explicitly approved, the next programme-planning deliverable is a **provisional four-stage curriculum map** at `degree/curriculum-map.md`. It will allocate the 45 approved courses to the four academic stages and show how CE, Q, CP and LANG progress; distinguish shared foundations from specialisation requirements; clarify required, elective and optional structure; place the two DES-401 capstone components in Stage 4; and map graduation requirements to competency evidence.

That map must preserve the approved catalogue and 66-edge prerequisite graph. It must not prematurely fix semesters, calendar dates, total credit volume or workload. Once reviewed and approved, it can serve as the basis for the later degree plan.

**Completion of this gate:** The programme owner approved `degree/curriculum-map.md` revision `0.1.1` on 2026-12-04, against the exact pre-approval content blob `21b6fead90b9f1e3e7a3b24aa38baa53fd5a4ccc`. The map is now an approved stage-allocation record. The next production work is the individual course specifications and learning materials, each following the approved nine-stage course-generation workflow. The detailed degree plan follows when those course definitions provide sound scope, assessment and workload estimates; it must not invent credit totals, semesters or workload before that evidence exists.

### 12.5 Programme-owner decision

**Decision recorded:** approved by the programme owner on 2026-12-04. The approval applies to full-text revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`.

No further approval of the Prompt 7 catalogue, Prompt 8 prerequisite graph or the Curriculum Bible outline was required; their approvals remain recorded. Website publication is not part of this academic approval gate.

**Boundary:** This section defines the review and approval gate for the completed Curriculum Bible and identifies the next deliverable. It does not itself approve the document or create the curriculum map.

---

## Drafting basis and source snapshot

This draft was prepared against the approved outline and the following repository versions as fetched from `main` on 2026-12-04:

| Source | File blob SHA |
|---|---|
| Approved academic framework | `f7ebfb84eb457a996c74fcd438874bddebc31823` |
| Approved curriculum architecture | `be804b604a0f4f1500da6caa24f6bfc5fb82c258` |
| Approved course-generation standard | `21ffb2707e1baf31aab8c808001222db83c0b6d6` |
| Approved four-stream architecture | `4233c5656b1e714333e52d5d87f58fdbea61ae8f` |
| Approved knowledge architecture | `ee593490ab385a506670ef89c580eac03075841a` |
| Approved course catalogue | `e50e7a7b17fd4275930a415803d69e4691aaa204` |
| Approved prerequisite graph | `67eb033334110fb915fa198964394730aeea95ef` |
| Approved course template | `4aa4442b37b062361071dbc8f44f1dba3d4a5db6` |
| Approved unit template | `81b02ab9a24226532c730e7498a72eaa1db785f5` |
| Approved laboratory template | `c2b4c73eb033b5da3dec043dfb42ec3d5bcfc379` |
| Approved project template | `e93e6ad371974d5abe07d4d9d6b9723ecb303660` |
| Approved assessment template | `af0840911a7ce177f670a6e52b0aa829994a14d5` |

If any source changes before this Bible is approved, recheck the affected sections and update the source snapshot. A source hash records the version consulted; it does not freeze or amend the source document.

**Document status:** Approved full-text Curriculum Bible. Programme-owner approval was recorded on 2026-12-04 for revision `draft-2`, blob `21696ecd48c5984812bc2fddec725d538d63873a`.
