# Curriculum Bible

**Status:** **Approved outline — programme-owner approval recorded 2026-12-04.** Approval applies only to this outline, not to the completed normative Curriculum Bible or any other document. The exact approved outline was the revision at commit `fc1581b99957e7dc7846529544a6e0e42281ef5d` (file blob `6ce3d2450e18cfc98e100117f68e91bee615e9ab`). The Prompt 7 catalogue and Prompt 8 prerequisite graph retain their separate approvals dated 2026-12-04.

**Outline revision:** `0.1.0` (approved 2026-12-04).

**Identity:** This is the **Curriculum Bible**: the governing structure of the complete Computer Engineering programme. It is not the **Study Bible**. `programme/00-bible.md` is the learner's personal operating plan — streams, day types, sessions, school obligations and weekly queues. The Curriculum Bible governs the programme as an academic artefact. The two documents have different audiences, different authority and different file paths, and neither may be substituted for the other.

**Purpose:** Establish the governing structure of the programme — what it is, what it must achieve, how it is organised, how competence is evidenced, and which document decides what — before detailed degree planning and course generation proceed. The approved catalogue and prerequisite graph remain approved; reviewing this outline does not reopen either decision or create a new approval condition for them.

**Drafting rule:** The Bible **establishes structure and delegates detail**. It refers to the already-approved academic framework, curriculum architecture, course generation standard, knowledge architecture, stream architecture and canonical templates. It does not restate, re-derive or overwrite them. Where the Bible needs a rule that already exists in an approved document, it cites that document and does not repeat the rule.

**Commissioning instructions:** `programme/prompt-latest.md` and `programme/prompt-recent.md` define the work being commissioned and its order. **Learner-constraint sources (in precedence order):** `sources/clarification.md`, `sources/programme-brief.md`, `sources/prompts-history.md` and `sources/originality-rule.md`. **Academic document authority:** defined by the scoped ownership rules in §11, with the approved academic framework at the top. Outputs under audit are never sources.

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

1.1 **Identity statement.** One authoritative paragraph: the programme is an independent, degree-level Computer Engineering curriculum designed at the scope of a complete four-year undergraduate programme, organised by prerequisite progression rather than eight fixed semesters, presented in an MIT OCW Scholar-inspired independent-learning form, and unaccredited. The four-year description defines the intended breadth and depth of the curriculum; it is not a fixed calendar schedule or a promise that this learner will complete it within four years.

1.2 **Academic scope.** The programme covers all eight domains, develops the thirteen graduate capabilities, reaches advanced Level 400 work, requires practical and design evidence in every stage, and includes a Stage 4 capstone and independent investigation. Scope is defined by capability and knowledge coverage, not by course count or calendar length.

1.3 **Learner and operating context.** The programme is designed for a single independent learner with protected school obligations, constrained weekly capacity, a stated hardware budget in LKR, and free/FOSS-only resources. These facts constrain delivery, not academic standards.

1.4 **Limitations and non-claims.** The Bible must state, without hedging, that the programme: confers no degree or accreditation; awards no transferable credit; makes no claim of equivalence to any institution's programme; guarantees no admission, employment or competition outcome; cannot certify physical measurements that were only simulated; and does not guarantee completion within four calendar years. The four-year scope is the curriculum's design scale, not a deadline, prescribed pace or guarantee of individual completion. The SLQF-derived workload convention is an internal planning reference, not SLQF approval.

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

4.3 **Stage entry and exit.** Each stage must state the prerequisite knowledge and capabilities needed to begin its work, and the integrated evidence that demonstrates its intended capabilities. Derive these conditions from the approved academic framework, knowledge architecture, course catalogue and prerequisite graph. Stage boundaries organise and verify progression; they must not create additional course prerequisites, blanket course-access restrictions, calendar deadlines, prescribed durations, examinations, pass thresholds or sign-off requirements that are absent from those approved sources. Exit evidence is capability evidence, not time served or units viewed.

4.4 **Levels are not stages.** The five course levels describe intellectual demand; the four stages describe progression. A Level 300 course may be reached in Stage 2 or Stage 3 depending on prerequisites. Neither is a calendar year.

4.5 **Integration in every stage.** Every stage contains at least one artefact combining a hardware element, a software element and a written account, with the hardware–software boundary explained.

4.6 **Stage 4 is not a collection of electives.** It must re-evidence the earlier capabilities in one substantial integrated project plus one independent investigation.

4.7 **Progression integrity.** No stage may assume knowledge that has not been taught, declared as a prerequisite, or established through the approved self-study readiness route.

4.8 **No implicit stage gates.** A stage-entry or stage-exit statement is descriptive unless its underlying requirement is already an approved prerequisite or capability requirement. It must not be used to block unrelated study or to introduce a new progression gate by implication. Any proposed additional mandatory gate—including a new assessment, threshold, approval or restriction—requires an explicit programme-owner decision and the appropriate amendment to the document that owns that rule before it can take effect.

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

9.2 **Capstone structure.** `DES-401` is the required Stage 4 capstone. It is one capstone submission package containing two distinct, separately assessable components: (a) an **integrated engineering project**, consisting of a substantial hardware/software artefact and its technical account, including design rationale, implementation, verification and evaluation evidence; and (b) an **independent investigation**, consisting of a distinct research question, evaluated sources, a justified method, findings and limitations, and a separate written research account. The two components may concern the same broad subject, but the investigation must not be reduced to a project report or a retrospective description of the build. Each component must have its own explicit outcomes, evidence requirements and assessment criteria. Neither component substitutes for the other, and completion of the capstone requires satisfactory completion of both.

9.3 **Capability re-evidencing and evidence split.** The **complete DES-401 capstone package** re-evidences GC-01 through GC-12; the integrated engineering artefact alone is not claimed to demonstrate every one of those capabilities. The engineering-project component must provide direct, assessable evidence for the relevant engineering capabilities GC-01 through GC-11, including mathematical and scientific reasoning, software construction, digital design, architecture, embedded and systems work, hardware–software integration, measurement, design and technical communication. The independent-investigation component is the primary evidence for **GC-12**: the learner independently defines the question, evaluates sources, selects and justifies a method, analyses evidence, and produces a defensible answer with stated limitations. It may also evidence technical communication where its own outcome and criteria assess that capability, but this does not remove its separate GC-12 obligation. The full course specification must include a component-to-capability-to-outcome-to-evidence map, with separate assessment criteria for the engineering project and investigation; no capability may be credited merely because it appears in the capstone title or course mapping. The Stage 4 description of one integrated capstone artefact refers to the overall capstone submission package and does not collapse its two components into one assessment. GC-13 remains separately evidenced through LANG and is not replaced by the capstone.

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

**Purpose:** Make authority explicit so that conflicts are resolved by scope and ownership, not by document position, edit date or whoever wrote last.

### 11.1 Two distinct kinds of precedence

The repository has two different kinds of source precedence. They must not be collapsed into one ranking.

**Commissioning instructions — what work is being done.** `programme/prompt-latest.md` and `programme/prompt-recent.md` govern the task, scope, deliverables, order of work and approval gates for the work they commission. They do not, merely by being prompts, amend approved academic policy. A prompt may explicitly commission a policy amendment; that amendment takes effect only when the document that owns the policy is revised and receives the approval required for that document.

**Learner constraints and source records — what the programme must accommodate.** For learner-specific facts and constraints, use `sources/clarification.md`, then `sources/programme-brief.md`, then `sources/prompts-history.md`, then `sources/originality-rule.md`. Use verified primary sources for external factual claims and published external requirements. A later, explicit programme-owner decision resolves an earlier intake ambiguity only for the question that decision addresses. These records constrain programme design; they do not replace the approved academic-governance documents.

### 11.2 Scoped authority of programme documents

The programme documents do not form one simple total ranking. Each approved document owns a defined subject area. A specialised document governs the detail explicitly delegated to it, while remaining within the boundaries set by its higher-level governing documents.

| Document | Authority it owns | Boundary and dependency |
|---|---|---|
| `governance/00-academic-framework.md` | **Highest academic authority.** Programme identity, graduate capabilities, academic domains, four-stage progression and the five governing principles. | No subordinate programme document may contradict or amend these matters. A change to them must be made and approved in this framework first. |
| `governance/01-curriculum-architecture.md` | Course identity and representation, course codes, academic levels, classifications, credit and workload conventions, relationship types, laboratory/project expectations, and course lifecycle and versioning. | Must conform to the academic framework. It governs course-architecture detail within that boundary. |
| `governance/02-course-generation-standard.md` | The course-generation workflow, course and unit specification requirements, Scholar structure, content depth, instruction, assessment, generation rules and quality audits. | Must conform to the academic framework and curriculum architecture. It governs how courses are specified and generated, not what the programme's graduate capabilities are. |
| `programme/02-streams.md` | The ownership, progression, outcomes, evidence and review rules for CE, Q, CP and LANG. | Must conform to the academic framework. Course identity and metadata remain governed by the curriculum architecture. |
| `templates/*` | The required document structures for courses, units, laboratories, projects and assessments. | Implement the approved generation standard and curriculum architecture; a template cannot weaken either. |
| `degree/knowledge-architecture.md` | The programme's knowledge areas, subtopics and knowledge-dependency relationships. | Must cover the academic framework's domains and capabilities. It does not independently change graduate capabilities or course relationships. |
| `degree/course-catalogue.md` | The named courses, their approved scope, course metadata, stream affiliation, capability mapping and course-level relationship declarations. | Must conform to the framework, architecture, generation standard, streams and knowledge architecture. It is authoritative for the actual course records it contains. |
| `degree/prerequisite-graph.md` | The validated graph derived from the catalogue's course relationships, including graph integrity and dependency checks. | It validates and represents the catalogue; it does not independently amend course records. A changed course relationship must be corrected in the catalogue first, then the graph regenerated and revalidated. |
| `governance/00-curriculum-bible.md` (this document) | The programme-wide structural map, delegation of subject ownership, cross-document relationships and revision procedure. | It integrates and explains the governing documents. It does not outrank them or independently change the academic, course-architecture, generation, stream or assessment rules they own. |
| Future degree plans, course specifications and learning materials | Course allocation, detailed course definitions, delivery and learner-facing instruction within their assigned scope. | Must conform to all applicable approved governing documents, templates, catalogue records and prerequisite relationships. They cannot silently change those sources. |
| `programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` | The learner's personal operating plan, schedule and progress record. | Operational outputs only. They do not establish or amend academic policy, course content or prerequisite relationships. |
| `website/publication-policy.md` and the publication manifest | Website eligibility, public-edition review and release controls. | Govern publication only. Publication approval is separate from academic approval and does not change academic authority. |

Where several documents apply, read them together by scope: the higher-level document establishes the governing boundary; the specialised document supplies the detail delegated to it. For example, the framework owns the capability, the course-generation standard specifies how a course must express and assess its outcomes, the template supplies the required structure, and the catalogue identifies the courses assigned to that capability.

### 11.3 Authority and limits of this Bible

Once the programme owner approves an exact revision, this Bible governs its assigned integrative role: the programme's document structure, delegation map, cross-document relationships and revision procedure. It may clarify how documents interact where the approved governing documents leave the process open, provided that clarification does not contradict or weaken an approved rule.

This Bible is **not** a new highest-level academic authority. The approved academic framework remains the top of the academic hierarchy, exactly as its own status statement provides. The curriculum architecture, course-generation standard, stream architecture, knowledge architecture, catalogue and prerequisite graph remain authoritative within their respective scopes.

The Bible may summarise an owner document for orientation, but the owner document controls if the summary differs. The Bible must then be corrected. It may not add, remove or reinterpret a capability, domain, stage, course rule, assessment requirement, stream rule or prerequisite by presenting that change as an umbrella rule.

### 11.4 Conflict-resolution procedure

When two statements appear to conflict:

1. **Identify the subject.** Determine whether the issue concerns the commissioned task, a learner constraint, academic policy, course architecture, course generation, stream management, a knowledge relationship, a course record, a degree-plan allocation, an operational study plan or publication.
2. **Apply the relevant commissioning instruction to the work only.** The current prompt controls what is being requested and in what order. If fulfilling it would require changing approved policy, the owning policy document must be amended through its approval process; the prompt does not silently override that document.
3. **Check the applicable source constraint.** Use the source precedence in §11.1 for learner-specific facts. Verify external factual claims and external course requirements against the relevant primary source.
4. **Apply the document that owns the subject.** The academic framework controls academic identity, capabilities, domains, stages and principles. The other governing documents control only their delegated scopes and must remain consistent with the framework and their stated dependencies.
5. **Prefer neither recency nor file position.** A later edit, a lower-level output or a higher row in a repository listing does not acquire authority merely by being newer or appearing first.
6. **Stop on an unresolved conflict between approved owners.** If two approved documents genuinely conflict after their scopes and dependencies have been applied, do not choose one, blend them or edit around the conflict. Record the conflict and obtain an explicit programme-owner decision. Amend the relevant owner document or documents, then revise affected dependants.
7. **Keep drafts and outputs subordinate.** A draft, generated course, schedule, tracker, archived conversation or unapproved summary never overrides an approved governing document.

External sources establish facts about external offerings, standards or requirements. They do not silently create or amend this programme's internal academic policy.

### 11.5 Sources versus outputs

`programme/00-bible.md`, `programme/01-first-month.md`, `programme/tracker.csv` and everything under `archive/` are outputs or history. They are never cited as authority for an academic or programme-governance decision. They may be inspected to identify defects in an output, but their contents do not become source requirements merely because they appear in an existing draft.

### 11.6 Revision authority and dependency order

A rule must be changed in the document that owns it. Do not use this Bible, a course specification, the catalogue, a schedule or a prompt response as a side channel to change a rule owned elsewhere.

| Subject of proposed change | Amend and approve first | Then review or regenerate |
|---|---|---|
| Programme identity, graduate capabilities, academic domains, stages or governing principles | `governance/00-academic-framework.md` | Every affected governing and dependent document, including the curriculum architecture, generation standard, streams, knowledge architecture, catalogue, prerequisite graph, degree plan, course specifications and this Bible. |
| Course codes, course-record fields, levels, requirement classifications, credit/workload conventions, relationship definitions, lifecycle or versioning | `governance/01-curriculum-architecture.md` | The generation standard and templates where affected; then affected catalogue records, prerequisite graph, degree plan and course specifications. |
| Course-generation workflow, course/unit structure, content-depth rules, teaching requirements, assessment rules or course QA | `governance/02-course-generation-standard.md` | Affected templates and course specifications; repeat any required audits. Revisit catalogue or graph records only if the approved change affects their fields, scope or relationships. |
| Stream ownership, priority, outcomes, progression, evidence or review | `programme/02-streams.md` | Affected catalogue affiliations and mappings, knowledge/capability coverage records and operational plans. |
| Knowledge areas, subtopics or knowledge-dependency relationships | `degree/knowledge-architecture.md` | Affected course mappings in the catalogue and any dependent curriculum analyses; update and revalidate course prerequisites only where the approved knowledge change exposes a genuine course-dependency change. |
| Named course, course scope, course metadata, capability mapping or course prerequisite/corequisite/recommended-preparation declaration | `degree/course-catalogue.md` | Regenerate `degree/prerequisite-graph.md` from the exact revised catalogue; rerun the applicable graph and coverage checks; then revise affected degree-plan and course-specification records. |
| A graph representation or validation defect where the catalogue's course records are already correct | `degree/prerequisite-graph.md` | Regenerate from the exact current catalogue revision and repeat the affected validation checks. Do not change catalogue relationships merely to make a graph rendering pass. |
| This Bible's document map, delegation description or cross-document revision procedure | `governance/00-curriculum-bible.md` | Recheck every cited owner document and dependant affected by the change; obtain programme-owner approval of the exact Bible revision. |
| Personal schedule, daily queue, study rhythm or progress-record presentation | The relevant `programme/` operational output | Review affected schedules and tracker entries. Do not use an operational edit to change academic policy or course requirements. |
| Website eligibility or public release | `website/publication-policy.md` and the publication manifest | Review the exact public edition and release controls separately. This does not alter academic approval. |

For every substantive change, record the owning document, the exact revision being changed, the reason, the affected dependants, the order in which they must be updated, and the required approvals. Preserve earlier approval and revision records. A dependent document must not be described as current or approved against a changed source until it has been reviewed and, where required, regenerated and reapproved under its own governing rules.

If this Bible merely summarises a changed owner document, update the owner document first and then correct the summary. If a proposed rule falls outside the Bible's assigned integrative scope, amend the appropriate owner document instead of adding the rule here. Approval of this Bible does not approve any other document or waive the approval gates of dependent documents.

### 11.7 Current document status register

This register distinguishes approved academic authorities, working drafts, future outputs and the separate publication process. **Approved** means that the programme owner approved the identified document or revision; a file's presence, completeness or successful audit does not imply approval. Operational plans and trackers are not academic authorities.

**Approved governing documents and records**

| Document | Current status |
|---|---|
| `governance/00-academic-framework.md` | **Approved 2026-12-03**, including programme-owner corrections made that date. Highest academic authority. |
| `governance/01-curriculum-architecture.md` | **Approved 2026-12-03**, including the approved lifecycle and versioning amendments. |
| `governance/02-course-generation-standard.md` | **Assembled and approved 2026-12-03**, §§1–13. Its six retained part files are also individually approved records. |
| `programme/02-streams.md` | **Approved 2026-12-03** — four-stream architecture. |
| `degree/knowledge-architecture.md` | **Approved 2026-12-03** — eight-domain knowledge architecture and recorded starting-level baseline. |
| `templates/course-template.md`, `unit-template.md`, `laboratory-template.md`, `project-template.md`, `assessment-template.md` | **All five approved 2026-12-03** — canonical Prompt 5 templates. |
| `degree/course-catalogue.md` | **Approved 2026-12-04 — Prompt 7**; 45 courses, 44 Required and one Optional. |
| `degree/prerequisite-graph.md` | **Approved 2026-12-04 — Prompt 8**; regenerated from the approved catalogue, 66 hard prerequisite edges, no corequisites and 12 recommended-preparation relationships; all six recorded checks pass. |

**Drafts and operational working records**

| Document | Current status |
|---|---|
| `governance/00-curriculum-bible.md` | **Approved outline, revision 0.1.0 — approved 2026-12-04.** The full normative Curriculum Bible has not yet been written and requires separate approval. |
| `programme/00-bible.md` (Study Bible) | **Corrected consistency edition; ready for approval audit, not approved.** Month 1 is not included in this document. |
| `programme/01-first-month.md` | **Superseded draft; not an active schedule and not approved.** It must be rebuilt against the approved Study Bible before use. |
| `programme/tracker.csv` | **Existing blank four-week tracker scaffold.** Progress fields are unfilled; it is an operational record, not an approved schedule or governing document. |

**Not yet created**

| Output | Current status |
|---|---|
| Degree plan, individual course specifications and learning materials | **Not yet created.** Their creation and approval are separate downstream work; this outline does not create or approve them. |

**Separate publication status**

| Document/process | Current status |
|---|---|
| `website/publication-policy.md` and website release process | **Phase 0 implementation draft; no production release authorised.** Academic approval of this outline would not authorise website publication. Any public edition requires separate review and approval under the publication policy. |

Reconcile this register against the current repository whenever an approval, revision or lifecycle decision changes. Do not infer approval from a README entry alone: the relevant owner document and the programme owner's recorded decision control.

**Authoritative references:** `governance/00-academic-framework.md` status and §§1–7; `governance/01-curriculum-architecture.md`; `governance/02-course-generation-standard.md`; `programme/02-streams.md`; `README.md` "Precedence", "Order of work" and "Status"; `website/publication-policy.md`.

**Boundary:** This section defines document authority and revision procedure only. It does not amend the approved framework, architecture, generation standard or any other owner document.

## 12. Approval gate and drafting plan

**Purpose:** Separate approval of this outline from approval of the completed Curriculum Bible and from approval to publish any public edition.

### 12.1 What approval of this outline means

The present decision is whether the **structure and drafting plan** are suitable for developing the full Curriculum Bible. Approval confirms only the outline's section coverage, delegation map, document-authority model, boundaries and drafting requirements.

Approval of this outline does **not**:
- approve the completed Curriculum Bible, which has not yet been written;
- amend or reapprove the academic framework, curriculum architecture, generation standard, stream architecture, templates, knowledge architecture, catalogue or prerequisite graph;
- approve the Study Bible, Month 1 schedule, degree plan, course specifications or learning materials;
- authorise website publication or production deployment.

### 12.2 Checks used for outline approval

The outline review criteria for the programme-owner decision were:

1. all eleven substantive sections cover the required governing questions;
2. every delegated rule points to the correct current owner document;
3. the scoped authority and revision rules in §11 do not contradict approved governing documents;
4. every cited repository path exists and the cited section is relevant;
5. the status register in §11.7 matches the current repository and recorded programme-owner decisions;
6. the outline does not reopen an already-approved decision or create an unapproved policy change.

A missing check is not a pass. Any contradiction or inaccurate status entry must be corrected before approval.

### 12.3 Requirements for approval of the completed Curriculum Bible

After the outline is approved, the full Curriculum Bible may be drafted against it. Its later approval is a separate decision and requires, at minimum:

- explicit coverage of all thirteen graduate capabilities, all eight academic domains, all four stages and all four management streams;
- coherent treatment of assessment, practical evidence, design, research and the capstone;
- accurate delegation to the documents that own the relevant rules, without duplicating tables that can drift out of sync;
- traceable references to existing documents and verified external sources where needed;
- no contradiction with an approved governing document;
- a current and accurate document status register;
- programme-owner approval of the exact completed revision.

The completed Bible must not be treated as approved merely because this outline was approved.

### 12.4 Recorded programme-owner decision

**Decision: APPROVED — 2026-12-04.** The programme owner explicitly approved the exact outline revision at commit `fc1581b99957e7dc7846529544a6e0e42281ef5d`, with file blob `6ce3d2450e18cfc98e100117f68e91bee615e9ab`.

The approval confirms the outline's section coverage, delegation map, scoped document-authority model, boundaries and drafting requirements. It permits drafting the completed Curriculum Bible against this outline. It does not approve the completed Bible, the Study Bible, the curriculum map, degree plan, course specifications, learning materials or website publication.

No further confirmation of the Prompt 7 catalogue or Prompt 8 prerequisite graph is requested; both approvals are already recorded. A decision about website publication is also not part of this academic approval gate.

### 12.5 Separate publication approval

The repository is public, but that does not make a document an approved website edition. If a public edition of the Curriculum Bible is proposed later, it must be prepared and reviewed separately under `website/publication-policy.md`. Academic approval is not publication approval.

### 12.6 Approval statement

This file is an **approved outline only**. The completed normative Curriculum Bible remains a separate, unwritten document and requires its own review and explicit programme-owner approval. The Prompt 7 catalogue and Prompt 8 prerequisite graph retain their separate approvals dated 2026-12-04. Approval of this outline permits drafting the full Curriculum Bible against it; it does not approve that later document or waive any other approval gate.

**Boundary:** This section defines the approval gates for the outline and the later completed Curriculum Bible. It creates no programme content, publication approval or approval of downstream outputs.

---

**Current approval state:** Curriculum Bible outline, revision `0.1.0`, **approved 2026-12-04**. The next gate is review and approval of the completed normative Curriculum Bible. The catalogue and prerequisite graph retain their separate approvals; website publication remains a separate process.
