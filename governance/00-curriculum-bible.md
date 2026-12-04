# Curriculum Bible

**Status:** Draft outline — awaiting programme-owner approval. This document is not approved, and its existence does not approve any other document. The Prompt 7 catalogue and Prompt 8 prerequisite graph were separately approved by the programme owner on 2026-12-04; this outline records that approval and does not reopen it.

**Outline revision:** `0.1.0` (pre-approval).

**Identity:** This is the **Curriculum Bible**: the governing structure of the complete Computer Engineering programme. It is not the **Study Bible**. `programme/00-bible.md` is the learner's personal operating plan — streams, day types, sessions, school obligations and weekly queues. The Curriculum Bible governs the programme as an academic artefact. The two documents have different audiences, different authority and different file paths, and neither may be substituted for the other.

**Purpose:** Establish the governing structure of the programme — what it is, what it must achieve, how it is organised, how competence is evidenced, and which document decides what — before detailed degree planning and course generation proceed. The approved catalogue and graph have already unblocked Prompt 9; preparing this outline neither reopens that decision nor retroactively gates work the programme owner has unblocked.

**Drafting rule:** The Bible **establishes structure and delegates detail**. It refers to the already-approved academic framework, curriculum architecture, course generation standard, knowledge architecture, stream architecture and canonical templates. It does not restate, re-derive or overwrite them. Where the Bible needs a rule that already exists in an approved document, it cites that document and does not repeat the rule.

**Governing sources (in order):** `programme/prompt-latest.md` and `programme/prompt-recent.md` (what to build and in what order); `sources/clarification.md`, `sources/programme-brief.md`, `sources/prompts-history.md` and `sources/originality-rule.md` (content constraints). Outputs under audit are never sources.

---

## How to read this outline

Each numbered section below gives four things:

| Element | Meaning |
|---|---|
| **Purpose** | The governing question the section must answer. |
| **Required content** | The subsections the full Bible must contain, each with its normative scope. |
| **Authoritative references** | The approved documents that carry the detail; the Bible cites, it does not copy. |
| **Boundary** | What the section must not decide, and which later document decides it instead. |

The outline is deliberately structural. It fixes the shape and authority of the full Bible; it does not yet write the normative prose for every subsection.

### Document map

| Bible section | Governing question | Detail delegated to |
|---|---|---|
| 1. Programme identity, scope and limitations | What is this programme, and what does it not claim? | `governance/00-academic-framework.md` §1 |
| 2. Educational philosophy and graduate capabilities | What must a graduate be able to do, and by what principles is that taught? | Academic framework §§2, 6 |
| 3. Academic domains and management streams | What bodies of knowledge exist, and how is the work managed? | Academic framework §§3, 5; `programme/02-streams.md` |
| 4. Four-stage academic progression | In what order does capability develop? | Academic framework §4; `degree/prerequisite-graph.md` |
| 5. Required, optional and elective course structure | What must every learner study, and what may they choose? | Curriculum architecture §7; `degree/course-catalogue.md` |
| 6. Academic depth and learning standards | How deep and how rigorous must the work be? | Curriculum architecture §§3, 6; generation standard §§6–9 |
| 7. Assessment and evidence of competence | How is learning proved, and by whom is it marked? | Generation standard §§4–5, 11–13; assessment template |
| 8. Laboratory, practical and project requirements | What must be built, measured or simulated? | Curriculum architecture §8; generation standard §9; laboratory and project templates |
| 9. Research, capstone and graduation expectations | What must exist before the programme is complete? | Academic framework §§2, 4; catalogue §3 |
| 10. Quality assurance, governance and revision | How is quality checked and change controlled? | Generation standard §§11–13 |
| 11. Document hierarchy and authority | Which document wins when two disagree? | This Bible, plus the governing sources |

---

## 1. Programme identity, scope and limitations

**Purpose:** Fix what the programme is, who it serves, what it claims and what it must never claim. This section is the constitutional identity of the programme; everything later must be consistent with it.

**Required content**

1.1 **Identity statement.** One authoritative paragraph: the programme is an independent, degree-level Computer Engineering curriculum, organised by prerequisite progression rather than eight fixed semesters, presented in an MIT OCW Scholar-inspired independent-learning form, and unaccredited.

1.2 **Academic scope.** The programme covers all eight domains, develops the thirteen graduate capabilities, reaches advanced Level 400 work, requires practical and design evidence in every stage, and includes a Stage 4 capstone and independent investigation. Scope is defined by capability and knowledge coverage, not by course count or calendar length.

1.3 **Learner and operating context.** The programme is designed for a single independent learner with protected school obligations, constrained weekly capacity, a stated hardware budget in LKR, and free/FOSS-only resources. These facts constrain delivery, not academic standards.

1.4 **Limitations and non-claims.** The Bible must state, without hedging, that the programme: confers no degree or accreditation; awards no transferable credit; makes no claim of equivalence to any institution's programme; guarantees no admission, employment or competition outcome; cannot certify physical measurements that were only simulated; and does not promise completion within four calendar years. The SLQF-derived workload convention is an internal planning reference, not SLQF approval.

1.5 **Standing constraints.** The programme is free and FOSS only; excludes Windows-only and subscription tooling; keeps hardware spending within the recorded monthly LKR budget; uses safe low-voltage practical work only; requires the learner to mark their own assessments; and defines study by bounded outputs rather than clock targets, except the three permitted timed items.

1.6 **Programme purpose.** The programme exists to produce a graduate who can analyse an interconnected hardware–software system, change it, and build one, and who can explain and evidence what they did. Breadth, design and independent investigation are required parts of that purpose, not extras.

**Authoritative references:** `governance/00-academic-framework.md` §1; `sources/programme-brief.md` A1–A5, E3, E7, F1; `sources/clarification.md` §§5, 6.3, 7.1; `README.md` "Standing constraints".

**Boundary:** This section does not name courses, set credit totals, allocate stages to dates, or restate the capability and domain tables. Course-level identity belongs to the curriculum architecture; the course list belongs to the catalogue; the calendar belongs to the degree plan.

---

## 2. Educational philosophy and graduate capabilities

**Purpose:** State what the programme believes about learning and what a graduate must be able to do, then bind every later document to that closed set of capabilities.

**Required content**

2.1 **The five governing principles.** Record GP-01 mathematical depth, GP-02 scientific understanding, GP-03 theory and implementation together, GP-04 hardware–software integration, and GP-05 intellectual breadth as non-negotiable. Give each one governing sentence and cite the framework for its full statement. Do not rephrase them into different rules.

2.2 **The thirteen graduate capabilities.** Adopt GC-01 through GC-13 as the complete and closed capability set. State that every course, assessment and project must justify itself by the capability it develops or evidences, and that a capability named but never assessed is not part of the programme.

2.3 **Theory and implementation.** Operationalise GP-03: nothing counts as known until it is built or measured; nothing counts as built until it is explained. Every capability is evidenced by an artefact plus an account of what was made, why it works, what was measured and where it fails.

2.4 **Independent learning.** The Scholar model is the delivery philosophy: prerequisites stated, outcomes measurable, units sequenced, resources identified, assessment defined and self-checkable without a lecturer, cohort or external grader.

2.5 **Breadth as a requirement.** Design, technical communication, research method and independent investigation are required capabilities. A graduate who can build but cannot specify, explain or investigate does not meet the framework.

2.6 **Capability coverage rule.** Every capability must be developed by at least one domain and evidenced somewhere in the programme. Coverage is demonstrated by mapping and evidence, not by assertion.

2.7 **Capability change control.** The capability set may be amended only by an approved revision of the academic framework; the Bible may not add, remove or quietly reinterpret a capability.

**Authoritative references:** `governance/00-academic-framework.md` §§2, 6; `programme/02-streams.md` (stream-level outcomes and evidence).

**Boundary:** No new capabilities, principles, outcome statements or course-to-capability maps are created here. Course-level outcome design belongs to the generation standard and the course template.

---

## 3. Academic domains and management streams

**Purpose:** Keep two different classifications distinct: domains say what knowledge is about; streams say how work is managed, assessed and protected.

**Required content**

3.1 **The eight domains.** Adopt MTH, PHY, CSC, EEE, CPE, SYS, DES and HUM as the complete domain set. State that all eight are mandatory, that a graduate missing a whole domain is not a Computer Engineering graduate, and that individual courses may be elective while domains may not be.

3.2 **The four management streams.** Adopt CE, Q, CP and LANG. State what each owns: CE the engineering progression; Q a supporting specialisation in quantum computation and hardware; CP algorithmic reasoning and contest performance; LANG produced language and sustained reading.

3.3 **Domain and stream are not interchangeable.** A domain is not a stream, a stream is not a course, and a subject is not a stream. Course codes identify primary domains, never streams or semesters.

3.4 **Why MTH and PHY are not streams.** Record the four framework reasons — no independent scheduling, no independent output, avoidance of additional concurrent queues, and just-in-time delivery inside the task that needs them — and the rule that they are scheduled inside CE, Q or CP work.

3.5 **Stream standing and protection.** CE is the primary stream. Q is a supporting specialisation and remains subordinate in overall priority; Q's hardware/software emphasis is a design target, not a second major. CP supports algorithmic reasoning and does not replace broader computing and engineering knowledge. LANG owns the language and reading capabilities.

3.6 **Stream evidence and review.** Each stream must state how competence is evidenced and how it is reviewed for retention, slippage and scope creep. The detail belongs to the approved stream architecture.

**Authoritative references:** `governance/00-academic-framework.md` §§3, 5; `programme/02-streams.md` §§1–8; `degree/knowledge-architecture.md` §1.

**Boundary:** No course list, stream-to-course allocation or weekly queue is created here. Course affiliation belongs to the catalogue; scheduling belongs to the Study Bible and the operational plan.

---

## 4. Four-stage academic progression

**Purpose:** Define the programme's progression logic: stages are capability buckets ordered by prerequisites, never timetables.

**Required content**

4.1 **Stage definitions.** Record the four stages — scientific and mathematical foundations; engineering foundations; computer engineering systems; advanced engineering — with their focus, active domains and capabilities consolidated.

4.2 **Prerequisite-driven ordering.** A stage begins when its prerequisite capabilities exist, not when a calendar says so. Calendar order follows the prerequisite graph; the graph never follows the calendar.

4.3 **Stage entry and exit.** Each stage must state what knowledge must already exist to enter, and what integrated evidence must exist to leave. Exit evidence is capability evidence, not time served or units viewed.

4.4 **Levels are not stages.** The five course levels describe intellectual demand; the four stages describe progression. A Level 300 course may be reached in Stage 2 or Stage 3 depending on prerequisites. Neither is a calendar year.

4.5 **Integration in every stage.** Every stage contains at least one artefact combining a hardware element, a software element and a written account, with the hardware–software boundary explained.

4.6 **Stage 4 is not a collection of electives.** It must re-evidence the earlier capabilities in one substantial integrated project plus one independent investigation.

4.7 **Progression integrity.** No stage may assume knowledge that has not been taught, declared as a prerequisite, or established through the approved self-study readiness route.

**Authoritative references:** `governance/00-academic-framework.md` §4; `degree/prerequisite-graph.md`; `governance/01-curriculum-architecture.md` §3.

**Boundary:** No semester, term, week, credit or calendar allocation is made here. The degree plan performs that allocation using the approved catalogue and prerequisite graph.

---

## 5. Required, optional and elective course structure

**Purpose:** Establish how courses are classified and what each classification obliges, without writing the catalogue.

**Required content**

5.1 **One requirement status per course.** Every course is exactly one of Required, Elective or Optional. Requirement status is independent of instructional character, delivery format and lifecycle status.

5.2 **Required courses.** A course may be required only because it develops a capability that cannot otherwise be adequately developed, supplies essential foundational knowledge, provides a necessary design/laboratory/integration experience, or secures required domain coverage. Being common at another university is not a justification.

5.3 **Elective courses.** An elective is an alternative route through a required part of the programme, not an optional activity. An elective group must state its supported capability or domain, permitted courses, prerequisites, required choice or credit amount, and incompatible combinations. Those totals are fixed in the degree plan, not in the catalogue.

5.4 **Optional courses.** Optional courses are enrichment only. They satisfy no required or elective obligation unless explicitly approved as an eligible elective. The current optional course is conditional and may not displace higher-priority work.

5.5 **No status inflation.** A course must not be labelled Required to preserve an interesting resource, topic or textbook, and a course must not be labelled Optional to avoid justifying its place.

5.6 **Composition by reference, not repetition.** The Bible records the governing composition rules and cites the catalogue for the actual course list. The **approved 2026-12-04** catalogue records 45 courses (44 Required, one Optional, no Elective yet); those numbers are a dated snapshot, not a constitutional rule, and the catalogue remains authoritative for course identity.

5.7 **Coverage obligation.** The required set must cover all eight domains and all thirteen capabilities, and must make the advanced Level 400 work reachable without relying on electives to supply required coverage.

**Authoritative references:** `governance/01-curriculum-architecture.md` §§4, 7, 10; `degree/course-catalogue.md` §§1, 3–6 (approved 2026-12-04).

**Boundary:** The Bible does not name courses, assign codes, set the elective set or fix credit totals. Those belong to the catalogue and the degree plan.

---

## 6. Academic depth and learning standards

**Purpose:** Fix the minimum intellectual standard and the rules that keep level, depth and workload honest.

**Required content**

6.1 **The five levels.** Adopt 100 Foundation, 200 Core, 300 Intermediate/advanced, 400 Advanced and optional 500 Extension, defined by expected intellectual work rather than topic volume.

6.2 **Level assignment rules.** Assign level from the highest sustained learning outcomes; do not award a level for terminology; higher-level courses may review foundations without being lowered; no course may rely on undeclared knowledge.

6.3 **The seven depth dimensions.** Require every course to record definitions and concepts, underlying principles, derivation or theoretical reasoning, worked applications, limitations and assumptions, cross-disciplinary connections, and advanced applications appropriate to its level. Dimensions genuinely inapplicable must be declared, explained and replaced by the relevant form of reasoning.

6.4 **Domain standards.** Adopt the mathematical, programming and laboratory standards as mandatory: notation defined before use, assumptions stated, derivations shown, proofs and counterexamples where relevant, exact and numerical results distinguished, reproducible code, declared tool versions, and interpreted rather than merely reported practical results.

6.5 **Workload and credit.** Use the SLQF-derived internal convention: 50 notional hours per taught/laboratory credit and at least 100 hours per standalone research/training credit. Credit represents total learner effort, not contact time. No total programme credit volume is declared until the degree plan exists.

6.6 **Prerequisite minimality.** Use the smallest sufficient prerequisite set; justify every hard dependency by knowledge required; remove redundant edges; keep the graph acyclic; distinguish prerequisite, corequisite, recommended preparation and external formal requirement.

6.7 **No invented prerequisites or omitted outcomes.** A course may not create a prerequisite, drop an approved outcome, or raise its own level to appear more advanced. Such changes follow the architecture's versioning and approval rules.

**Authoritative references:** `governance/01-curriculum-architecture.md` §§3, 5, 6; `governance/02-course-generation-standard.md` §§6–9; `degree/knowledge-architecture.md`.

**Boundary:** The Bible does not draft syllabi, unit sequences, derivations, exercises or tool lists. Course specifications carry that evidence.

---

## 7. Assessment and evidence of competence

**Purpose:** Define what counts as proof of competence and protect the programme's self-marking, evidence-based character.

**Required content**

7.1 **Assessment principles.** Every approved learning outcome is assessed at least once; every assessment maps to an outcome; marks are published before the attempt; answer keys explain reasoning; practical work is reproducible; major projects have deliverables and performance-band rubrics; the final assessment samples the whole course.

7.2 **Permitted assessment forms.** Adopt problem sets, programming assignments, written examinations, laboratory work, design projects, technical reports and research assignments as the permitted forms. Selection must follow instructional character and outcomes, not convention.

7.3 **The four assessment functions.** Entry assessment checks readiness and does not count as evidence of a current outcome; formative assessment gives diagnostic feedback; unit assessment checks unit outcomes; cumulative assessment checks retention and integration across units.

7.4 **Evidence standard.** Competence is evidenced by a retained artefact or checkable result **plus** an account of what was done, why it is valid, what the evidence shows and where it is limited. For theoretical outcomes the artefact may be a derivation, proof, model or worked solution.

7.5 **Self-marking and no AI grading.** The learner marks their work against published keys, rubrics, criteria or reproducible tests. No assessment may require an unavailable grader, AI marks or inferred correctness. The programme owner marks their own school papers; the programme never marks them.

7.6 **Assessment integrity.** Distinguish practice, formative assessment, scored assessment and completion evidence. Attendance, time spent, page count and unverified completion claims are never substitutes for evidence.

7.7 **Assessment change control.** A change to required assessment or completion requirements is a major revision under the architecture and triggers a curriculum-dependency review.

**Authoritative references:** `governance/02-course-generation-standard.md` §§4, 5, 11–13; `templates/assessment-template.md`.

**Boundary:** No assessment instruments, mark schemes or grade scales are created here. The generation standard and the assessment template govern them.

---

## 8. Laboratory, practical and project requirements

**Purpose:** Require practical competence and define how physical and virtual work are distinguished, resourced and assessed.

**Required content**

8.1 **Practical requirement by character.** Theory requires conceptual and analytical evidence; analytical courses require independent problem-solving; computational courses require executable, reproducible implementation; laboratory courses require preparation, procedure, data, analysis, uncertainty and a record; design/project courses require requirements, alternatives, rationale, build, verification, evaluation and documentation; research courses require a question, sources, method, findings and limitations.

8.2 **Physical and virtual laboratories.** Simulation is used where it genuinely develops the intended skill or equipment is unavailable. Simulation is never presented as physical measurement, and it cannot supply evidence of component tolerances or real-device behaviour it does not model. Where physical implementation is a required outcome, simulation may prepare but cannot replace it.

8.3 **Safety and operating limits.** All practical work is low-voltage and safe for a home bench. No mains-voltage activity and no unsafe home experiment is permitted. Procedures must state equipment, versions, limits and safety requirements.

8.4 **Equipment, software and budget.** Practical work uses free/FOSS tools and equipment within the recorded monthly LKR budget. Purchase is milestone-driven, not calendar-driven. Equipment substitution must state which outcomes remain unverified.

8.5 **Project requirements.** Every major project defines deliverables and a rubric with criterion-specific descriptors for every performance band. Deliverables must evidence the mapped outcomes. A project without a complete rubric is not approvable.

8.6 **Hardware–software integration.** Each stage must contain at least one artefact that spans the hardware–software boundary and explains that boundary explicitly. Practical work may not be treated as decorative alongside theory.

8.7 **Practical evidence limits.** Where equipment is unavailable, the record must distinguish what was verified, what was simulated, and what remains unverified.

**Authoritative references:** `governance/01-curriculum-architecture.md` §8; `governance/02-course-generation-standard.md` §9; `templates/laboratory-template.md`; `templates/project-template.md`.

**Boundary:** No laboratory instructions, component lists, procedures or project briefs are written here. Course-level laboratory and project records carry them.

---

## 9. Research, capstone and graduation expectations

**Purpose:** Define the programme's terminal expectations: independent investigation, an integrated capstone, and what "complete" means internally.

**Required content**

9.1 **Independent investigation.** GC-12 requires the learner to define a question, find and evaluate sources, choose and justify a method, and produce a defensible answer with stated limitations, without being given the method.

9.2 **Capstone.** `DES-401` is the required Stage 4 capstone. Its specification must make the integrated engineering project and the independent investigation two separately assessable components: a substantial engineering artefact with technical account, and a separate written research account. Neither substitutes for the other.

9.3 **Capability re-evidencing.** The capstone re-evidences GC-01 through GC-12 in integrated engineering work. GC-13 remains separately evidenced through LANG and is not replaced by the capstone.

9.4 **Completion expectations.** The programme is complete only when all eight domains are covered, all thirteen capabilities are evidenced, the required practical and design work exists, the capstone and investigation are both passed, and the programme's own audit criteria are satisfied. Completion is an internal determination, not a degree, credit award or accreditation.

9.5 **Research integrity.** Sources must be real, evaluated and cited; results must be reproducible or their limits stated; simulation must not be reported as measurement; prior work must be attributed.

9.6 **Post-programme claims.** The record may describe capabilities and evidence. It may not describe the learner as holding an accredited degree or as having completed another institution's programme.

**Authoritative references:** `governance/00-academic-framework.md` §§2, 4; `degree/course-catalogue.md` §3.1 and §6.2 (approved 2026-12-04).

**Boundary:** The Bible does not set the capstone brief, credit value, semester placement or graduation credit totals. The degree plan and the course specification decide those.

---

## 10. Quality assurance, governance and revision procedures

**Purpose:** Establish how quality is checked, how decisions are recorded, and how change is controlled without silently rewriting approved work.

**Required content**

10.1 **Two independent approvals.** Every substantive academic document requires academic approval (correct for its role) and, separately, publication approval for an exact public edition. Academic approval never implies publication approval.

10.2 **Approval gates.** Each stage of work has an explicit gate. Nothing downstream of an unapproved gate is treated as approved. Auditing or correcting a draft does not approve it. The programme owner's explicit approval of an exact version is the only approval that counts.

10.3 **Five quality audits.** Every course submitted for validation completes the academic, curriculum, pedagogical, assessment and technical audits. Each returns exactly PASS, FAIL or NEEDS REVIEW. PASS requires completed checks and sufficient evidence; absence of a check is NEEDS REVIEW, never PASS; a known defect is FAIL.

10.4 **Lifecycle and versioning.** Adopt the seven course lifecycle statuses (`planned` → `specified` → `developing` → `review` → `approved` → `active` → `deprecated`) and semantic versioning (`MAJOR.MINOR.PATCH`). Status transitions require their recorded entry conditions; major revisions require a curriculum-dependency review.

10.5 **Revision triggers and change classes.** State what forces a patch, minor or major revision; what forces a new course code; and what forces re-approval of the catalogue, graph or degree plan. Record prior and new version, date, class, summary, rationale and affected dependencies.

10.6 **Records and decision log.** Maintain the approval record, audit history, revision history and decision register. Do not overwrite earlier approvals. An AI-generated document, completed template or passing local check is never owner approval.

10.7 **Review cycle.** Review the programme against actual output, not intention. Revise standards first, then regenerate dependent documents in order. Record capacity and slippage honestly rather than lowering standards.

10.8 **Defect handling.** A known defect must be recorded and fixed, not hidden behind an incomplete review. A failed audit returns the course to `developing`; it is not "approval pending".

**Authoritative references:** `governance/02-course-generation-standard.md` §§11–13; `governance/01-curriculum-architecture.md` §2.4; `website/publication-policy.md`; `README.md` "Order of work".

**Boundary:** The Bible does not invent new audits, statuses or version rules, and does not approve any document. It binds the programme to the approved ones.

---

## 11. Document hierarchy and authority

**Purpose:** Make authority explicit so that conflicts are resolved by rule rather than by whoever wrote last.

**Required content**

11.1 **Two authority axes.** *What to build and in what order* is governed by `programme/prompt-latest.md` and `programme/prompt-recent.md`. *What the content must satisfy* is governed by `sources/clarification.md`, then `sources/programme-brief.md`, then `sources/prompts-history.md`, then `sources/originality-rule.md`, then verified primary sources. The prompts outrank every other file; intake answers outrank earlier answers.

11.2 **Hierarchy of programme documents.** Record the order below, with each document's scope and status. A document may add to a higher document only where the higher document explicitly delegates, and may never contradict it.

| Rank | Document | Governs | Status |
|---|---|---|---|
| 1 | `programme/prompt-latest.md`, `programme/prompt-recent.md` | Task, scope, order, quality bar | Governing instructions |
| 2 | `sources/*` | Content constraints and recorded facts | Intake records |
| 3 | **`governance/00-curriculum-bible.md`** (this document) | Programme structure, delegation and authority map | **Draft outline** |
| 4 | `governance/00-academic-framework.md` | Academic identity, capabilities, domains, stages, principles | **Approved** |
| 5 | `governance/01-curriculum-architecture.md` | Course identity, levels, credits, classification, lifecycle | **Approved** |
| 6 | `governance/02-course-generation-standard.md` | Mandatory course construction, assessment, depth, QA | **Approved** |
| 7 | `templates/*` | Required output structures | **Approved** |
| 8 | `programme/02-streams.md` | Stream ownership, outcomes, evidence, review | **Approved** |
| 9 | `degree/knowledge-architecture.md` | Knowledge areas, subtopics and dependencies | **Approved** |
| 10 | `degree/course-catalogue.md` | Named courses and coverage | **Approved 2026-12-04** |
| 11 | `degree/prerequisite-graph.md` | Course dependency validation | **Approved 2026-12-04** |
| 12 | Degree plan, course specifications, materials | Allocation, specification, delivery | **Not yet created; Prompt 9 unblocked 2026-12-04** |
| 13 | `programme/00-bible.md`, `programme/01-first-month.md` | Learner's personal operating plan | Drafts under audit; outputs, never sources |

11.3 **Scope split between the Bible and the framework.** The Bible governs **structure, delegation and process** — which document decides what, in what order work proceeds, and what must exist. The approved academic framework governs **academic content** — identity, capabilities, domains, stages and principles. The framework's statement that it is "the top of the document hierarchy" remains true for academic content. Where this Bible summarises framework content, the framework is authoritative and the Bible is corrected to match.

11.4 **Conflict resolution.** Apply the following in order: (a) the prompts decide what is being built; (b) intake records decide content constraints; (c) for academic content, the approved framework and architecture prevail over this Bible and over any draft; (d) for document structure and authority, this Bible prevails; (e) a draft never overrides an approved document; (f) where two approved documents conflict, work stops and the programme owner decides, and the decision is recorded.

11.5 **Sources versus outputs.** `programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` and everything under `archive/` are outputs or history. They are never cited as authority for a programme decision.

11.6 **Amendment of this Bible.** Amendments follow the same gate as any governing document: proposed in writing, checked against the framework and architecture, reviewed for contradiction, and approved by the programme owner. A change that alters academic content must amend the framework first, then this Bible, then dependent documents, in that order.

11.7 **Status register.** The Bible must carry a current, honest status register showing which documents are approved, which are drafts, and which do not yet exist. It may not describe a draft as approved, and it may not imply that the programme is accredited.

**Authoritative references:** `README.md` "Precedence", "Order of work", "Status"; `governance/00-academic-framework.md` header; `governance/01-curriculum-architecture.md` header; `website/publication-policy.md`.

**Boundary:** This section does not amend the approved framework or architecture. It records their authority and resolves document-level conflicts only.

---

## 12. Approval gate and drafting plan

**Purpose:** State what remains before the Bible is complete, and prevent downstream work from treating this outline as approval.

**Required content**

12.1 **What the full Bible adds.** Each section above expands into normative prose: the governing rule stated once, the delegated document cited, the evidence requirement named, and the boundary preserved. The full Bible must remain shorter than the sum of the documents it governs and must contain no copied tables that would drift out of sync.

12.2 **Consistency checks before approval.** The full Bible must pass: capability coverage (all thirteen), domain coverage (all eight), stage coverage (all four), stream coverage (all four), assessment-form coverage, practical-evidence coverage, and a document-authority check in which every citation resolves and no approved document is contradicted.

12.3 **Open items for the programme owner.** Approval of this outline; confirmation of the Bible's rank relative to the approved framework; confirmation that the Prompt 7 catalogue and Prompt 8 graph are recorded as approved on 2026-12-04 and that Prompt 9 proceeds under those approvals; and a decision on whether the Bible is published on the website (publication is separately reviewed and currently withheld by default).

12.4 **Approval statement.** This document is an **outline only**. It is not the approved Curriculum Bible and it approves no document. The catalogue and graph were approved separately on 2026-12-04, and Prompt 9 is unblocked by that approval; this outline neither repeats that approval nor adds a condition to it. Course generation remains governed by the approved generation standard and its own gates.

**Boundary:** This section creates no programme content and no approval. It records the gate.

---

**Approval gate:** This Curriculum Bible outline awaits programme-owner approval. The Prompt 7 catalogue and Prompt 8 prerequisite graph were approved by the programme owner on 2026-12-04; this outline records that approval and does not reopen it. Prompt 9 is unblocked by those approvals. This outline does not approve any document, and it adds no gate to work the programme owner has already authorised.
