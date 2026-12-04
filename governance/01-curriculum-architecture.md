# Curriculum architecture

**Status:** Original architecture approved 2026-12-03 by programme-owner commissioning of Sub-prompt 3.1. Amendments to §§2.4 and 10, adding course lifecycle statuses and semantic versioning, approved by the programme owner on 2026-12-03.  
**Depends on:** `governance/00-academic-framework.md` (approved 2026-12-03; corrected by programme-owner decision on 2026-12-03).  
**Scope:** Course identity, academic levels, classification, credits and workload, prerequisite/corequisite rules, laboratory/project expectations, and course relationships.

This document defines how courses are represented and connected. It does not define an actual course catalogue, list course titles, allocate courses to academic stages, calendar years or semesters, or determine total programme credits.

---

## 1. Architectural vocabulary

The following terms must remain distinct.

| Term | Meaning |
|---|---|
| **Academic domain** | A body of knowledge defined in the academic framework: MTH, PHY, CSC, EEE, CPE, SYS, DES or HUM. |
| **Management stream** | A progression and review unit: CE, Q, CP or LANG. |
| **Course** | A formally specified body of learning with outcomes, scope, workload, relationships and assessment. |
| **Learning unit** | A coherent subdivision of a course, with its own topics and learning outcomes. |
| **Project/laboratory** | A practical learning and assessment component that may belong to a course or integrate several courses. |
| **Course code** | A stable identifier assigned according to §2. |

A domain is not a stream. A stream is not a course. A course may contribute to more than one domain or stream, but it has exactly one primary academic domain and one permanent course code.

The four management streams cross-cut the academic domains. They must not be used as substitutes for the domain codes.

---

## 2. Course code format

### 2.1 Standard format

Use **`DOMAIN-LNN`**.

- `DOMAIN`: the three-letter primary academic-domain identifier.
- `L`: the first digit, identifying the academic level.
- `NN`: a two-digit sequence number within that domain and level.

Examples of the format only: `CPE-201`, `MTH-101`, `SYS-301`. These examples do not name or propose actual courses.

### 2.2 Permitted domain identifiers

Use the eight domains established by the academic framework.

| Code | Domain |
|---|---|
| `MTH` | Mathematics |
| `PHY` | Physics |
| `CSC` | Computer science |
| `EEE` | Electrical and electronic engineering |
| `CPE` | Computer engineering |
| `SYS` | Systems |
| `DES` | Engineering design |
| `HUM` | Humanities and communication |

Do not create new domain prefixes merely to represent a management stream.

A course contributing to Q is assigned to its primary academic domain according to its principal knowledge and assessment. Its metadata can carry `Q` as a stream tag. The same applies to CP and LANG. Language courses normally map to HUM; their management identity remains LANG.

### 2.3 Number assignment

1. The level digit must agree with the course's approved academic level.
2. Sequence numbers run from `01` to `99` within each domain-level combination.
3. Sequence numbers do not encode semester, year, term, stream priority or course order.
4. Numbers need not be consecutive. Gaps are preferable to renumbering established courses.
5. A code is permanent once published. A title correction or minor revision does not change it.
6. If a course is split into genuinely different courses or replaced by a substantially different course, assign new code(s) and record the relationship to the retired course.
7. A retired code must never be reassigned to an unrelated course.
8. Cross-domain courses receive one primary-domain code. Secondary domains are recorded in metadata, not by issuing multiple codes.

### 2.4 Course metadata

Every course record must identify, at minimum:

- Course code and title.
- Primary domain.
- Secondary domains, if any.
- Management-stream tags, if any.
- Academic level.
- Requirement status.
- Instructional character.
- Delivery format.
- Credit value and estimated notional workload.
- Programme prerequisites and corequisites.
- External formal prerequisites, where an external course is being followed.
- Recommended preparation.
- Learning outcomes and assessment references.
- Version and status.

The **Requirement status** above is the classification defined in §4.1 (Required, Elective or Optional). It is not a lifecycle status. The combined **Version and status** record contains two separately identifiable values: a semantic course version and exactly one course lifecycle status. The lifecycle status records the course's position in planning, specification, development, review, approval, use or retirement; it does not replace or alter the Requirement status.

#### Course lifecycle statuses

Use only the following seven lifecycle statuses, in this order:

| Status | Meaning | Entry requirements | What unlocks the next status | Demotion or return to an earlier status |
|---|---|---|---|---|
| `planned` | A course candidate has been accepted for planning, but its specification is not yet complete. | The programme owner records the proposed course, its rationale and the graduate capability or curriculum gap it is intended to address. | The course reaches `specified` when the required outputs of workflow Stages 1–5 are complete: justification, prerequisite validation, outcomes, scope and syllabus. | There is no earlier lifecycle status. If the proposal is abandoned or retired, the programme owner moves it to `deprecated`; it must not be represented as a completed or approved course. |
| `specified` | The course's academic definition is established; complete instructional materials and assessments are not yet ready for formal review. | Workflow Stages 1–5 are complete and the course identity, entry dependencies, outcomes, scope and syllabus are recorded consistently. | The course reaches `developing` when the programme owner or authorised commissioning decision permits development of the full learning and assessment package. | Return to `planned` if the course rationale or intended programme role must be reconsidered. Move to `deprecated` if the proposal is formally abandoned. |
| `developing` | The course specification, instruction, practice, assessments, resources and supporting evidence are being produced or revised. | The course is `specified`, and development has been authorised against the recorded specification. | The course reaches `review` when workflow Stages 1–7 have produced a complete course package, including all required learner materials, assessments, verified resources and available validation evidence, and it is submitted for Stage 8. | Return to `specified` when the purpose, prerequisites, outcomes, level, scope or syllabus requires redefinition. Move to `planned` only when the underlying course rationale or programme role must be reconsidered. A formally abandoned course moves to `deprecated`. |
| `review` | The complete course package is undergoing academic validation and the five required quality-assurance audits. | Workflow Stages 1–7 are complete and the package is submitted for Stage 8 validation. | The course reaches `approved` only when all five audits are `PASS`, all material defects are resolved, and the programme owner explicitly approves the exact reviewed version. | Any audit result of `FAIL` returns the course to `developing`; it must not be treated as approval pending. `NEEDS REVIEW` leaves the course in `review` without approval until missing evidence or decisions are resolved; work requiring substantive correction returns it to `developing`. Redefinition of the course's purpose or academic role may return it to `planned` or `specified`, as applicable. |
| `approved` | The exact identified version has passed the required audits and received explicit programme-owner approval; it has not necessarily been adopted for current use. | All five audits are `PASS`, the academic review is complete, and the programme owner records approval of the exact version. | The course reaches `active` only through a separate, recorded programme-owner decision adopting that approved version for use. | A newly discovered issue requiring revalidation returns it to `review`; a defect requiring changes to the course package creates a new version in `developing`. A course that will not be adopted and is formally retired moves to `deprecated`. |
| `active` | The exact approved version has been formally adopted for use in the programme. | The course is `approved`, and a separate programme-owner activation/adoption decision is recorded for that version. | The course remains `active` while that version is authorised for programme use. It moves to `deprecated` when formally retired or superseded. | If adoption is withdrawn but approval remains valid, return it to `approved`. A concern requiring revalidation returns it to `review`; a confirmed defect requiring revision moves the revised version to `developing`. |
| `deprecated` | The course has been formally retired or superseded and is no longer used for new programme progression. Its records are retained for traceability. | The programme owner records retirement or supersession and, where applicable, identifies the successor course. | `deprecated` is terminal. A retired course is not reactivated under this status; a materially different replacement must receive a new course identity and code under §2.3. | No demotion or reactivation is permitted. The retired record and code remain preserved and must not be reassigned to an unrelated course. |

The permitted forward progression is `planned` → `specified` → `developing` → `review` → `approved` → `active` → `deprecated`. The return paths in the table are controlled demotions, not additional statuses. No other lifecycle status or transition may be invented. The programme owner records each status transition and its date. A status change alone does not change the course version, except that the first transition into `approved` establishes the first released version as `1.0.0` under the initial-release rule below.

#### Course versioning

Use semantic versioning in the numeric form **`MAJOR.MINOR.PATCH`**, for example `1.2.3`. Each component is a non-negative integer without leading zeroes. The version identifies the complete course package under one course code; the course specification, syllabus, units, sessions, practice, assessments and validation record must refer to the same course version. The lifecycle status is recorded separately in the same **Version and status** metadata field.

- **Initial development:** assign `0.1.0` when a course first receives a tracked draft record. While the major component is `0`, the course is pre-approval and must not be represented as approved or active. The first approved version is `1.0.0`.
- **Major revision:** increment MAJOR and reset MINOR and PATCH to zero when a change makes the previous version academically non-equivalent for progression or completion. This includes a material change to the course purpose, level, learning outcomes, prerequisite set, required scope, required assessment/completion requirements, or credit/workload basis. Example: `1.2.3` → `2.0.0` after changing required outcomes and prerequisites. Before the revised version can proceed to approval, complete and record a curriculum-dependency review under the progression principles in academic framework §4, including affected prerequisite and downstream-course dependencies. If the change creates a substantially different course, assign a new course code under §2.3 instead of treating it as a version change.
- **Minor revision:** increment MINOR and reset PATCH to zero for backward-compatible additions or refinements that preserve the course identity, level, outcomes, prerequisites, required assessment/completion expectations and credit/workload basis. Example: `1.2.3` → `1.3.0` after adding optional explanatory material, supplementary examples or non-required practice without changing what the learner must achieve.
- **Patch revision:** increment PATCH for corrections that do not change academic meaning or required learning, such as correcting a typographical error, fixing formatting, repairing a broken reference or correcting a non-substantive documentation defect. Example: `1.2.3` → `1.2.4`.

Increment only the component appropriate to the change: a major increment resets both lower components; a minor increment resets PATCH; a patch increment changes PATCH only. Every version change must have a revision-history entry recording the prior and new version, date, change class, summary, rationale and affected course dependencies. Do not overwrite an earlier version's approval or audit record. Keep the approved or active version identifiable while a revised version is in development or review.

**Revision authority.** The programme owner approves every version change and every lifecycle-status transition, and records the transition date. No other role may approve a version change or a transition into `approved` or `active`. A status change alone does not change the course version.

A course's code identifies its academic home; its metadata describes its full role.

---

## 3. Academic levels

The level indicates the intellectual demand, assumed preparation and independence expected of the learner. It is not a measure of how many topics are included.

| Level | General role | Expected intellectual work |
|---|---|---|
| **100 — Foundation** | Establishes foundational knowledge and methods. | Define and explain core concepts; perform standard calculations; solve familiar problems; follow and adapt worked examples; implement bounded tasks with guidance; interpret basic experimental or computational results. |
| **200 — Core** | Develops reliable command of central disciplinary methods. | Apply foundations to non-routine but bounded problems; combine several concepts; derive standard results; select between familiar methods; implement and test complete small systems; explain assumptions and errors. |
| **300 — Intermediate/advanced** | Develops analytical depth and integration. | Analyse unfamiliar problems; connect multiple areas; compare approaches; justify design choices; debug non-trivial systems; interpret technical literature; work with incomplete specifications and measurable constraints. |
| **400 — Advanced** | Develops independent design, synthesis and investigation. | Formulate problems; design and evaluate complex systems; integrate knowledge across domains; investigate alternatives; defend decisions using evidence; manage substantial projects; assess limitations and uncertainty; communicate results to a technical audience. |
| **500 — Optional extension** | Provides postgraduate-style enrichment beyond the required undergraduate progression. | Engage with specialised theory and current research; critically evaluate primary literature; reproduce or extend advanced results; formulate a researchable question; defend original analysis or design. |

### 3.1 Level assignment rules

1. Assign a course level from its highest sustained learning outcomes, not its opening unit.
2. A course is not Level 300 merely because it uses advanced terminology. The learner must perform Level 300 intellectual work.
3. A higher-level course may review foundational material, but that review does not lower its overall level.
4. A course must not rely on knowledge that has not been taught or explicitly established as prerequisite or readiness knowledge.
5. Level 500 is optional enrichment. It is not required to complete the programme and does not imply admission to, completion of, or accreditation as a postgraduate qualification.
6. Academic levels are not calendar years. A learner may reach a higher-level course when its prerequisites are met; no course is assigned to a particular academic stage or calendar year by this document.

The programme's four academic stages in the academic framework and the five course levels are related but not interchangeable. The stages describe the breadth and progression of the programme as a whole; the levels describe the intellectual demand expected of an individual course. A single stage contains courses at several levels, and a course's level is determined by its highest sustained learning outcomes, not by the stage in which it is studied. Neither the stage nor the level is a calendar position, and neither substitutes for the other.

---

## 4. Course classification

Every course receives three independent classifications. They must not be collapsed into one mutually exclusive course type.

### 4.1 Requirement status

Exactly one status is assigned.

| Status | Definition |
|---|---|
| **Required** | Every learner following the programme must complete the course and satisfy its completion requirements. |
| **Elective** | The learner may choose the course from an approved set to satisfy a defined elective requirement. An elective group must state how many choices or credits are required; those totals are set when the degree plan is constructed. |
| **Optional** | The course is supplementary. It is not necessary for programme completion and does not satisfy a required or elective credit obligation unless explicitly designated as an approved elective. |

A course being important, interesting or recommended does not automatically make it required. Required graduate capabilities and academic domains must all receive adequate coverage. That does not mean every course within a domain must be compulsory.

### 4.2 Instructional character

Assign one or more of the following characteristics.

| Character | Meaning |
|---|---|
| **Theory** | Conceptual foundations, definitions, models, derivations and proofs. |
| **Analytical/problem-solving** | Structured exercises requiring calculation, reasoning, modelling or proof. |
| **Computational** | Programming, numerical work, simulation, algorithm implementation or computational analysis. |
| **Laboratory/experimental** | Practical observation, construction, measurement, experimentation and analysis. |
| **Design/project** | Specification, design decisions, implementation, integration, testing and evaluation of an artefact. |
| **Research/seminar** | Literature investigation, critical analysis, research methods and technical presentation. |

Multiple characteristics may apply. The course specification must indicate which are central and which are supplementary.

### 4.3 Delivery format

The default delivery model is an **MIT OCW Scholar-inspired independent-learning package**. Delivery tags describe how a course is experienced, not its academic requirement status.

Permitted delivery formats include:

- **Scholar self-study:** sequential units with explanations, resources, practice and self-assessment.
- **Video-led:** recorded lectures or demonstrations supported by written notes and exercises.
- **Text-led:** structured explanations and reading with worked examples and practice.
- **Computational/virtual laboratory:** code, simulations, virtual instruments or reproducible software environments.
- **Physical laboratory:** safely conducted experiments and measurements using physical equipment.
- **Project-based:** learning organised around a defined design or implementation brief.
- **Research/investigation:** guided independent inquiry using primary and secondary sources.
- **Synchronous support:** optional live discussion or external assistance where available; the programme must not depend on its availability.

A course may combine formats. The specification must identify the required format and any accepted alternative. A video without sufficient written explanation, practice or assessment is not a complete Scholar-style course.

---

## 5. Prerequisite and corequisite conventions

Prerequisites are knowledge dependencies, not status symbols or conventional barriers.

### 5.1 Programme prerequisite

A **programme prerequisite** is knowledge that must be available before the learner begins the normal progression of a course.

Each prerequisite must identify:

1. The knowledge or skill required.
2. The specific learning outcome(s) that depend on it.
3. Why the dependency is necessary.
4. How the learner can demonstrate readiness.

A prerequisite must not be added merely because another course is usually taken first at a university.

### 5.2 Corequisite

A **corequisite** is knowledge or a learning component that must be developed concurrently with the course because the two are mutually dependent or are intentionally taught as one integrated learning experience.

Use corequisites sparingly. Do not label something a corequisite merely because it is convenient to schedule alongside the course. If the knowledge is needed before the course begins, it is a prerequisite. If it is useful but not essential, it is recommended preparation.

### 5.3 Recommended preparation

Recommended preparation is helpful background that improves the learner's experience but is not essential for achieving the course outcomes. It must never function as an undeclared progression gate.

### 5.4 External formal prerequisites

An **external formal prerequisite** is a requirement explicitly published by an external institution or course provider, such as MIT.

When a course is based on a particular MIT offering:

- Record the exact course offering and official prerequisite statement.
- Link to the official course catalogue or syllabus.
- State when the requirement was checked.
- Preserve the institution's wording and distinguish prerequisites from recommended background.
- Do not silently replace, weaken or reinterpret the formal requirement.

### 5.5 Self-study readiness adaptation

A **self-study readiness adaptation** is an internal diagnostic route for an independent learner who may have acquired the necessary knowledge outside the named prerequisite course.

It must specify:

- The required knowledge.
- A diagnostic or demonstration that tests it.
- The minimum acceptable evidence.
- Any gaps that must be studied before normal progression.

Passing this diagnostic may satisfy the programme's internal readiness condition. It does **not** mean the learner has completed the external institution's course, earned its credit, or satisfied an external enrolment requirement.

A preview or audit of material before readiness is met must be labelled as a preview. It must not count as completion of the normal course or as evidence that the prerequisite has been satisfied.

### 5.6 Minimality and validation rules

1. Every prerequisite must have an explicit knowledge-dependency justification.
2. Use the smallest sufficient prerequisite set.
3. Remove redundant prerequisites already guaranteed by another prerequisite, unless there is a specific reason to retain them.
4. Do not create circular prerequisites.
5. Do not use academic level alone as a prerequisite.
6. Do not use course order as a substitute for knowledge justification.
7. A prerequisite graph must be acyclic.
8. If prior learning can establish readiness, describe the diagnostic route without making claims about external credit or formal admission.
9. Recheck external prerequisites when the course offering or syllabus changes.

---

## 6. Credit and workload model

### 6.1 Internal credit convention

Use the **Sri Lanka Qualifications Framework (SLQF)** notional-workload convention as an internal planning reference:

- **Taught courses, laboratory-study courses and field-study courses:** 1 credit = 50 notional learning hours.
- **A standalone research component or industrial/workplace training component modelled on the SLQF research/training category:** 1 credit = at least 100 notional learning hours.

Coursework credits are expressed as whole numbers, with a minimum of one credit per credit-bearing course. A standalone research/training component must be identified separately and its own applicable workload basis stated; it must not be silently calculated using the taught-course rate.

The official SLQF guidance defines notional workload from the learner's perspective and includes formal learning, independent study, practical work, assignments and assessment. Workload is based on the effort typically needed to achieve the defined learning outcomes, not on the amount of content a course designer wishes to cover.

This is an internal workload convention only. The programme is independent and unaccredited. Using an SLQF-derived calculation does not make the programme SLQF-approved, confer transferable credits or establish accreditation.

Official references:

- [SLQF — UGC official FAQ, especially questions 1.23–1.27](https://eugc.ugc.ac.lk/qac/slqf-faq.html)
- [Sri Lanka Qualifications Framework (updated version, 2015; UGC-hosted PDF), Volume of Learning](https://www.ugc.ac.lk/downloads/publications/SLQF/SLQF_Book_2016.pdf)

Both references were checked against the official University Grants Commission sources on 2026-12-03.

### 6.2 What counts as notional workload

Workload estimates the typical learner effort needed to achieve the stated learning outcomes. It is not calculated from the number of pages, slides or videos alone.

Count all required learning activities:

- Structured instruction and demonstrations.
- Guided tutorials and worked examples.
- Required reading and independent study.
- Problem-solving and practice.
- Computational exercises and simulation.
- Laboratory preparation and execution.
- Project implementation and testing.
- Formal assignments, reports and examinations.
- Preparation specifically required for formal assessment.

Avoid double-counting the same activity in two workload categories.

### 6.3 Workload categories

Every course must estimate three categories.

| Category | Includes |
|---|---|
| **Contact/structured learning** | Live contact where available; recorded lectures; structured instructional videos; guided demonstrations; assigned lesson material; tutorial walkthroughs and directed sessions. In an independent course, these are structured learning hours, not claimed live contact hours. |
| **Independent learning** | Reading, revisiting lessons, solving problems, coding, design work, self-directed laboratory activity, project implementation, practice and consolidation. |
| **Assessment** | Completing formal assessed assignments, tests, examinations, evaluated laboratory reports, project submissions and other summative assessment activities. |

Where laboratory or project work is a substantial component, show its estimated hours within the relevant category as a sub-breakdown. Do not add it again to the total. Assessment preparation must be counted once, either within independent learning or assessment, according to the course's accounting method; the method must be consistent.

### 6.4 Illustrative 150-hour taught course

| Workload category | Hours | Examples |
|---|---:|---|
| Contact/structured learning | 30 | Instructional videos, structured notes, demonstrations and guided examples |
| Independent learning | 90 | Reading, problem sets, programming/practical work, project development and revision |
| Assessment | 30 | Formal assignments, practical evaluation, reports and examinations |
| **Total** | **150** | **3 internal credits** |

This is an illustration, not a mandatory ratio. A theory-heavy course may allocate more time to problem-solving and formal examinations. A laboratory or design course may allocate more time to practical work and evaluated deliverables.

### 6.5 Workload estimation rules

1. Estimate workload from the learning outcomes and the activities needed to achieve them.
2. Estimate for a typical prepared learner, not the fastest possible learner.
3. Include assessment effort; do not count only lecture or video duration.
4. Assign whole-number coursework credits based on approximately 50 notional hours per credit.
5. For a standalone research/training component using the SLQF-derived category, state the 100-hour-per-credit basis separately.
6. If the scope does not justify the next credit increment, reduce or combine the material rather than padding the course.
7. Review estimates against actual learner experience after a course has been studied.
8. Revise credit estimates when the scope or assessment load changes materially.
9. Do not equate a credit with a fixed number of weekly sessions.

Notional hours describe the academic workload of a course. They are not daily time quotas. The programme's standing rule remains that study tasks are scheduled by bounded outputs, not fixed session durations.

### 6.6 Four-stage workload caution

The SLQF describes a full-time academic study year as approximately 1,500 notional learning hours, or 30 credits at the taught-course rate. The learner's current self-study availability is materially below a conventional full-time workload.

Consequently:

- Do not declare a total degree credit volume or promise completion of a four-stage programme within four calendar years at the current stated study capacity.
- The four-stage structure in the academic framework describes the intended breadth and progression of the education, not a fixed timetable or accreditation claim.
- Determine the total programme workload only after the actual curriculum and course specifications exist.
- If the resulting workload exceeds realistic capacity, extend the completion horizon rather than reduce academic standards or invent hours.

---

## 7. Required, elective and optional course rules

### 7.1 Required courses

A required course is compulsory for every learner following the programme.

It must be justified by one or more of:

- A graduate capability that cannot otherwise be adequately developed.
- Essential foundational knowledge for later required courses.
- A necessary design, laboratory or integration experience.
- Required coverage of an academic domain.

A course must not be made required merely because it is common in another university's curriculum.

### 7.2 Elective courses

An elective is chosen by the learner from an approved group to satisfy a defined programme requirement.

An elective group must specify, when the degree plan is created:

- The capability or domain it supports.
- The courses permitted within the group.
- Any prerequisites.
- The required choice or credit amount.
- Any restrictions that prevent incompatible combinations.

An elective is not an optional activity. It is an alternative route through a required part of the programme.

### 7.3 Optional courses

An optional course is additional enrichment. It is not required for the programme and is not needed to satisfy a graduation requirement.

An optional course may contribute to an elective requirement only if it is explicitly approved and classified as an eligible elective. Otherwise, it remains supplementary.

### 7.4 No status inflation

Do not label a course required simply to preserve an interesting resource or topic. The required curriculum must remain focused on the approved graduate capabilities and domain coverage.

---

## 8. Laboratory and project requirements

Laboratory and project expectations depend on instructional character. Not every course requires a physical laboratory, but practical capabilities must be assessed through appropriate evidence.

| Course character | Minimum appropriate requirements |
|---|---|
| **Theory** | Structured explanations, worked derivations or demonstrations where appropriate, independent problem sets, and an assessment of conceptual and analytical mastery. A physical lab is not required unless the outcomes demand one. |
| **Analytical/problem-solving** | Problems progressing from guided examples to independent non-routine work; solutions or marking criteria; reasoning and correctness assessed, not merely final answers. |
| **Computational** | Executable examples, specified tools/language versions, implementation tasks, test cases, reproducible build/run instructions, debugging and interpretation of results. |
| **Laboratory/experimental** | Preparation, objectives, equipment or simulator, safe procedure, data collection, calculations, analysis, uncertainty/error discussion where relevant, report or equivalent record, and assessment criteria. |
| **Design/project** | Problem statement, requirements, constraints, alternatives, design rationale, implementation or prototype, verification plan, test evidence, evaluation, trade-off analysis and technical documentation. |
| **Research/seminar** | Defined question or topic, source-quality assessment, literature synthesis, method or analytical framework, evidence-based conclusions, limitations and a written or oral presentation. |

### 8.1 Mixed-character courses

A course may have several instructional characteristics. Its specification must identify the required practical components and how they contribute to the learning outcomes. A theory-plus-laboratory course must not treat the laboratory as decorative. Laboratory outputs must be assessed against stated practical outcomes.

### 8.2 Physical and virtual laboratory alternatives

1. Use simulation when it genuinely develops the intended foundational skill or when equipment is unavailable.
2. Do not claim that simulation demonstrates physical measurement, component tolerances or real-device behaviour that it does not model.
3. When physical implementation is a required outcome, simulation may prepare the learner but cannot replace all physical evidence.
4. State the equipment, software, versions, measurement limitations and safety requirements.
5. All physical work must follow the programme's standing safety restrictions. Do not introduce mains-voltage activities or unsafe home experiments.
6. Provide an alternative route when a required instrument or component is unavailable, but identify which outcomes remain unverified until suitable equipment is available.

---

## 9. Course relationship types

Use the following relationship vocabulary consistently.

| Relationship | Meaning | Effect on progression |
|---|---|---|
| **Prerequisite** | Prior knowledge or course completion is necessary before normal progression. | Hard gate, unless an explicitly defined self-study readiness adaptation is passed. |
| **Corequisite** | The related course or knowledge must be developed concurrently or already completed. | Concurrent/paired requirement. |
| **Precedes** | One course is recommended earlier because it provides useful context or a more coherent learning order. | Recommended sequence, not a hard gate. |
| **Related** | Courses share concepts, applications or subject matter. | No ordering requirement. |

### 9.1 Relationship conventions

- Use **prerequisite** only for a necessary knowledge dependency.
- Use **corequisite** only for genuine concurrent dependence.
- Use **precedes** for pedagogical ordering that is useful but not essential.
- Use **related** to expose connections without inventing a dependency.
- Do not encode a prerequisite as merely **precedes** to bypass a real readiness requirement.
- Do not encode a preference as a hard prerequisite.
- Record a short justification for every prerequisite and corequisite.
- Every prerequisite relationship must preserve an acyclic progression graph.

### 9.2 Relationship metadata

Every course relationship must record:

- Source course code.
- Target course code.
- Relationship type.
- Knowledge or academic rationale.
- Whether the relation is internal to this programme or copied from an external course's formal requirements.
- Source URL and verification date for external requirements.
- Readiness alternative, if one exists.

---

## 10. Minimum course record

Before a course can enter the approved catalogue, it must have the following metadata:

| Field | Required? | Rule |
|---|---|---|
| Course code | Yes | Follow §2 |
| Title | Yes | Clear and specific |
| Primary domain | Yes | Exactly one domain from the framework |
| Secondary domains | Where relevant | Do not duplicate the primary domain |
| Stream tags | Where relevant | CE, Q, CP or LANG; never used as course-code prefixes |
| Level | Yes | 100, 200, 300, 400 or approved optional 500 |
| Requirement status | Yes | Required, elective or optional |
| Instructional character | Yes | One or more values from §4.2 |
| Delivery format | Yes | One or more values from §4.3 |
| Credits | Yes for credit-bearing course | Internal workload convention under §6 |
| Notional workload | Yes | Hours split under §6.3 |
| Programme prerequisites | Yes | State none or justify each dependency |
| Corequisites | Yes | State none or justify each dependency |
| External formal prerequisites | When applicable | Exact published requirement with source |
| Self-study readiness | When applicable | Diagnostic route and evidence |
| Recommended preparation | Where useful | Clearly non-mandatory |
| Learning outcomes | Yes | Measurable and assessable |
| Assessment references | Yes | Identify how outcomes are demonstrated |
| Version and status | Yes | Record the semantic version and exactly one course lifecycle status defined in §2.4; keep this separate from Requirement status |

---

## 11. Governing rules

1. Course codes identify academic domains and levels, not streams or semesters.
2. A course has one primary domain; secondary domains and stream tags are metadata.
3. Academic levels describe intellectual demand, not calendar position.
4. Requirement status, instructional character and delivery format are independent attributes.
5. Credits represent total notional learner workload, not lecture hours alone.
6. Use the SLQF-derived 50-hour coursework convention and separately identify research/training components using the appropriate 100-hour convention; do not claim accreditation or credit transfer.
7. Formal external prerequisites and self-study readiness adaptations must always be distinguished.
8. Every hard prerequisite must have a documented knowledge dependency.
9. Corequisites are exceptional and must be justified.
10. A course may have recommended preparation that is not a gate.
11. Course relationships must form a coherent, acyclic progression graph.
12. Laboratory and project requirements must follow the actual learning outcomes.
13. Required, elective and optional courses must not be confused.
14. No actual course catalogue or semester allocation is established by this document.

---

## 12. Approval boundary and next step

This document defines the course-level architecture only.

It does not:

- List actual courses.
- Allocate courses to academic stages, calendar years, terms or semesters.
- Set total programme credits.
- Establish elective credit totals.
- Build the prerequisite graph.
- Generate course syllabi or learning materials.

Those decisions belong to later stages and must use this approved architecture.

**Approval boundary.** Approval of this document is approval of the course-level architecture only. It is not approval of the actual degree plan, course catalogue, credit totals, prerequisite graph, elective rules or assessment instruments. Those records require their own programme-owner review and approval when they are constructed, and must conform to this architecture. Architectural approval and degree-plan approval are separate decisions and must not be conflated.

**Approval gate:** This document awaits programme-owner review. Do not proceed to Prompt 3 until it is explicitly approved.
