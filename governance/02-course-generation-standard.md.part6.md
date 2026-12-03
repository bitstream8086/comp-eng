# Course-generation standard — Part 6: Governance rules, quality assurance and versioning

**Status:** Draft — awaiting programme-owner approval.  
**Depends on:** Approved academic framework; approved curriculum architecture, including §§2.4 and 10; approved Parts 1–5 of the course-generation standard.  
**Scope:** The mandatory course-generation rules, the five programme quality-assurance audits, and the course lifecycle and version-control requirements. This part makes the earlier standards auditable; it does not replace or restate their detailed requirements.

---

## 11. Mandatory course-generation rules

The sixteen rules below apply to every course. Each rule defines the governing requirement, a compliant outcome, a non-compliant outcome and a reviewer check. Detailed academic, instructional, mathematical, programming, laboratory, assessment, resource and versioning procedures remain governed by the cross-referenced sections. These rules establish the course-level compliance tests and must not be used to weaken those sections.

### CG-001 — Curriculum alignment

**Rule.** Every course must make an explicit, defensible contribution to at least one graduate capability in the approved academic framework. Its purpose, outcomes and assessment evidence must be traceable to that contribution. A course must not be included solely because a source institution offers a similar course or because its subject is interesting.

**Compliant.** The course record identifies the relevant graduate capability or capabilities, explains the knowledge or performance gap addressed, and links its learning outcomes and assessment evidence to that contribution.

**Non-compliant.** The course lists topics or a source-provider description but cannot identify which approved capability it develops, or claims a capability contribution that its outcomes and evidence do not support.

**Reviewer check.** Trace the stated purpose through the course outcomes to the assessment references and the framework. Confirm that each claimed capability has a real learning and evidence contribution; reject unsupported or merely topical claims.

### CG-002 — Prerequisite integrity

**Rule.** Every programme prerequisite and corequisite must have the knowledge-dependency justification required by curriculum architecture §5. The complete programme prerequisite graph must remain acyclic. External formal prerequisites and self-study readiness adaptations must remain distinct.

**Compliant.** Each hard dependency names the necessary knowledge, the outcome that depends on it, the reason it is necessary and the evidence by which readiness is established. The current dependency graph contains no cycle and external requirements are traceable to verified provider information.

**Non-compliant.** A prerequisite is included only because another institution places it earlier, a useful preparation item is made a hard gate, a self-study diagnostic is described as external course completion, or a prerequisite cycle exists.

**Reviewer check.** Inspect each prerequisite and corequisite record against architecture §5, trace every hard dependency to the affected outcome, and run or otherwise demonstrate a complete cycle check on the current prerequisite graph. Check external formal requirements against their cited official sources and verification dates.

### CG-003 — Academic level match

**Rule.** The sustained intellectual demand of the course must match its declared academic level. The course must meet the applicable content-depth requirements in Part 3, §6; a higher-level label must not be used to disguise introductory work.

**Compliant.** The syllabus, instruction, practice and assessment collectively demonstrate the intellectual work expected at the declared level. The required depth-coverage record identifies where each applicable depth dimension is taught and assessed.

**Non-compliant.** A course is labelled Level 300 or 400 but consists mainly of definitions and routine examples, or its assessments require only recall when the declared level requires analysis, synthesis or independent design.

**Reviewer check.** Compare the declared level with the sustained learner performance in the outcomes, syllabus, worked material and assessments. Inspect the depth-coverage record and sample representative tasks from the beginning, middle and end of the course against Part 3, §6.

### CG-004 — Outcome alignment

**Rule.** Every learning outcome must be taught in the course and must have identifiable assessment evidence. The course must maintain traceability across outcomes, syllabus coverage, instructional locations and assessment references. Apply Part 3, §5 to the assessment side of this requirement.

**Compliant.** A reviewer can trace each outcome to the relevant syllabus unit and instructional material and then to one or more assessment references. No assessed requirement depends on unstated learning, and no outcome is left without teaching or assessment evidence.

**Non-compliant.** An outcome appears only in the course description, an assessment tests material absent from the taught course, or an outcome has no linked assessment evidence.

**Reviewer check.** Construct or inspect the outcome-to-instruction-to-assessment traceability record. Check every outcome and every assessment reference rather than sampling only a subset. Record any missing link as a defect.

### CG-005 — Content completeness and continuity

**Rule.** The course must provide a coherent path from entry knowledge to its stated exit capabilities. No unit may depend on an unexplained knowledge or skill jump. A unit's exit skill must be used, extended or assessed later in the course; where it is not needed later, the course must assess it within that unit.

**Compliant.** Unit sequencing identifies the knowledge and skills carried forward. New methods are introduced with the required foundations or an explicit readiness route, and each unit exit skill has a visible downstream use or an assessment reference within the unit.

**Non-compliant.** A later unit assumes a method, concept or tool that earlier instruction has not established and no prerequisite or readiness diagnostic supplies. A unit declares an exit skill that is never used or assessed.

**Reviewer check.** Trace the prerequisite chain between adjacent units. For each unit, inspect its stated exit skills and locate their next use, extension or assessment. Record unexplained transitions and orphaned exit skills.

### CG-006 — Mathematical rigour

**Rule.** Where a course uses mathematics, its mathematical treatment must satisfy Part 4, §7. The mathematical claims and reasoning used to support course outcomes must be correct and appropriately justified; this rule does not create a second set of mathematical drafting instructions.

**Compliant.** The course's relevant mathematical material passes the checks in Part 4, §7, and its derivations, assumptions, proofs or counterexamples, exact/numerical distinctions and equation references are consistent with the role mathematics plays in the outcomes.

**Non-compliant.** A central mathematical result is incorrect, its stated assumptions do not support it, or the course relies on a formula or derivation that fails the applicable requirements in Part 4, §7.

**Reviewer check.** Select the mathematical claims on which important outcomes or technical explanations depend. Independently inspect their reasoning and verify their consistency with the applicable requirements in Part 4, §7. Where mathematics is genuinely not applicable, verify that the course's scope and outcomes support that conclusion rather than treating the check as automatically passed.

### CG-007 — Practical relevance

**Rule.** Where the discipline and approved outcomes demand engineering application, the course must connect its relevant concepts to appropriate engineering contexts, constraints or evidence. The course must not force an irrelevant practical component into a course whose purpose is genuinely theoretical or foundational.

**Compliant.** The course includes an appropriate engineering application, analysis, artefact, model, experiment or design context where the outcomes require one. A course without such a component explains why its approved purpose and outcomes do not demand it.

**Non-compliant.** A course claims to develop engineering judgement or implementation capability but contains no relevant application or evidence, or adds a decorative practical task unrelated to its outcomes.

**Reviewer check.** Compare the course purpose and outcomes with its applications and practical evidence. Confirm that each claimed engineering capability has an appropriate context and that any absence of practical work is justified by the actual course purpose.

### CG-008 — Independent learnability

**Rule.** The complete course must be learnable by an independent learner without a lecturer supplying missing explanations, solving ambiguities or providing unavailable feedback. Apply the Scholar structure and instructional/feedback requirements in Part 2, §§3–4, and the directive in Part 5, §10.

**Compliant.** A learner can identify what to study, understand the required instruction, complete the practice and assessments, check their work using supplied answers or criteria, and interpret their progress without depending on an instructor or external grader.

**Non-compliant.** The course relies on unexplained links, inaccessible instructor notes, verbal directions unavailable to the learner, missing solutions or criteria, or feedback that requires a lecturer or AI grader.

**Reviewer check.** Walk through the course as a learner who has only the stated prerequisites and the course package. Attempt to follow its study sequence and complete representative practice and assessment tasks using only supplied material. Record every point at which unavailable instruction, help or feedback is required.

### CG-009 — Resource integrity

**Rule.** Every required textbook, paper, dataset, software package, documentation item, video and other external resource must be real, accurately identified, accessible under its stated conditions and fit for the cited purpose. Apply Part 5, §10, for source verification, free-access, FOSS and copyright requirements.

**Compliant.** Each required resource has a checked title and creator/provider, a working exact URL or acquisition route, an accurate version or publication record where relevant, access conditions and a stated instructional purpose. Its content supports the claim or activity for which it is cited.

**Non-compliant.** A reference, edition, quotation, URL, tool version or resource is fabricated or misidentified; a required link is inaccessible without disclosure; a resource is described as free or openly licensed without verification; or a cited source does not support the claim attributed to it.

**Reviewer check.** Open each required resource and verify its identity, availability, relevant content, version/date and access/licensing statements. Check citations against the claims they support. Distinguish an inaccessible required resource from a checked resource that is unsuitable.

### CG-010 — Assessment validity

**Rule.** Every assessment task must produce evidence relevant to one or more intended learning outcomes and must be appropriate to the type and level of performance claimed. Apply the assessment requirements in Part 3, §5; this rule is the course-level validity check, not a replacement for those requirements.

**Compliant.** Each task measures the knowledge or performance named in its mapped outcome, elicits the kind of evidence the outcome requires, and does not award apparent achievement for unrelated features or unsupported inference.

**Non-compliant.** A task mapped to a design outcome tests only definitions, a practical outcome is inferred from a written description alone, or marks are allocated to features that do not represent the intended outcome.

**Reviewer check.** For every assessment task, compare the mapped outcome, task instruction, required evidence and evaluation criteria. Confirm that the task can actually demonstrate the claimed performance and that no outcome is credited on irrelevant evidence.

### CG-011 — Solution validity

**Rule.** Every supplied answer, worked solution, numerical result, test expectation and code solution used for learner self-checking must have a recorded verification basis. Apply Part 5, §10, for the detailed mathematical, numerical and execution checks. A plausible or copied answer is not a verified answer.

**Compliant.** The course's validation record identifies how representative and consequential solutions were checked, including an independent calculation, derivation, test, execution, invariant or other suitable verification basis. Any unverified item is clearly labelled and is not treated as authoritative.

**Non-compliant.** An answer key is asserted without verification, expected program output is guessed, code is claimed to have been run when it was not, or a copied solution is treated as proof of correctness.

**Reviewer check.** Select consequential answers and code solutions across the course and inspect the recorded verification evidence. Independently reproduce a suitable sample and confirm that any limitations or unverified items are disclosed in the learner-facing material and validation record.

### CG-012 — Workload realism

**Rule.** The course workload estimate must be supported by its actual outcomes, instruction, reading, practice, practical work, projects and assessment, and must follow curriculum architecture §6. The stated total must not be an arbitrary credit target or an unsubstantiated estimate.

**Compliant.** Each workload category has a reasoned estimate connected to identifiable course activities; the categories sum correctly to the stated total; the applicable internal credit convention is used; and the work required is proportionate to the outcomes and assessment.

**Non-compliant.** Workload excludes substantial independent or assessment effort, counts the same activity twice, assigns credits without a plausible activity basis, or claims that a course fits the credit value while its required work materially exceeds the estimate.

**Reviewer check.** Reconstruct the workload from the required activities and category breakdown. Check arithmetic, double-counting, the applicable architecture §6 convention and whether the estimated effort is credible for the actual scope and assessed evidence.

### CG-013 — Course differentiation

**Rule.** A course must have a distinct, justified role in the approved curriculum. It must not duplicate another course's required outcomes, scope or assessment without an explicit academic reason for the overlap.

**Compliant.** The course is compared with existing and proposed catalogue records or the latest available approved curriculum map. Any overlap is identified, bounded and justified by a different level, purpose, application, progression role or deliberate reinforcement.

**Non-compliant.** A course reproduces another course's required content and outcomes without a distinct role, or the generation record ignores an obvious overlap with an existing course.

**Reviewer check.** Compare the course purpose, outcomes, syllabus, level, prerequisites and assessment references against related courses and the current curriculum map. If these comparison records do not yet exist, record the dependency and mark the affected check NEEDS REVIEW; do not assume that no duplication exists.

### CG-014 — Documentation consistency

**Rule.** All course documents must use the approved templates and maintain consistent identifiers, metadata, headings, order, cross-references and file boundaries. Apply the approved templates produced under Prompt 5; this rule does not author or replace those templates.

**Compliant.** The course package follows the current approved course and unit templates and any applicable laboratory, project and assessment templates. The course code, title, version, status, outcomes, unit identifiers and assessment references agree across all files.

**Non-compliant.** A document omits required template sections, uses an obsolete or unapproved template, changes an identifier between files, or introduces conflicting declarations of an authoritative course fact.

**Reviewer check.** Compare every deliverable against the approved template version and inspect cross-document identifiers and references. If a required template has not yet been approved or supplied, mark this check NEEDS REVIEW; do not substitute an invented template.

### CG-015 — Version control

**Rule.** Each course must maintain the **Version and status** metadata field and revision history required by curriculum architecture §§2.4 and 10. Version increments, lifecycle status and approval records must accurately describe the same identifiable course package.

**Compliant.** The course record contains one semantic version and one permitted lifecycle status; the revision history records every change using the required fields; the approved or active version remains identifiable while a new version is developed or reviewed.

**Non-compliant.** A version is missing or inconsistent across files, a status is invented or advanced without its entry requirements, a previous approval record is overwritten, or a major change proceeds without the curriculum-dependency review required by the architecture and framework §4.

**Reviewer check.** Compare the course record, revision history, approval evidence and current package. Verify the version increment against the documented change, the lifecycle status against its entry conditions and the dependency review for every major revision.

### CG-016 — Quality approval

**Rule.** A course must not enter **approved** unless all five audits in §12 are **PASS** and the programme owner explicitly approves the exact reviewed version. It must not enter **active** without a separate recorded adoption decision. Generating documents or completing an audit form does not itself confer either status.

**Compliant.** All five audit records show PASS with evidence, the reviewed version matches the approval record, the programme owner has recorded approval, and a separate adoption decision exists before the course is marked active.

**Non-compliant.** Any audit is FAIL or NEEDS REVIEW while the course is labelled approved, the course is marked active without the separate adoption decision, or an AI-generated document is treated as owner approval.

**Reviewer check.** Inspect all five audit outcomes and evidence references, compare the exact version reviewed with the version in the approval record, and verify the separate approval and activation decisions against the lifecycle rules in §13 and curriculum architecture §2.4.

---

## 12. Quality assurance audits

Every course submitted for Stage 8 academic validation must complete the five audits below. Each audit is a distinct review of the same course package from a defined perspective. The audits do not replace the detailed rules in §§5–11; they establish whether the complete package has adequate evidence of compliance.

### 12.1 Audit outcomes and decision rules

Each audit must receive exactly one result: **PASS**, **FAIL** or **NEEDS REVIEW**.

- **PASS** means every applicable criterion within that audit has been checked, the required evidence is present and sufficient, and no unmet requirement has been found.
- **FAIL** means the audit has been performed sufficiently to establish at least one material violation, contradiction or unmet requirement. The audit must identify the failed criterion and supporting evidence.
- **NEEDS REVIEW** means the audit is incomplete or cannot yet be decided because evidence is missing, a source or tool is inaccessible, a required programme decision or template is unavailable, or a check has not been performed. It is not a softened pass and must name the missing evidence or action.
- If an audit has both a confirmed failure and other uncompleted checks, record the confirmed **FAIL** as its result and list the outstanding checks separately. A known failure must not be hidden behind an incomplete review.
- The auditor must not use **PASS** merely because no defect has yet been reported. Absence of a check is **NEEDS REVIEW**; verified non-compliance is **FAIL**.

A course passes the QA gate only when **all five audits are PASS**. Any **FAIL** returns the course to **developing** for correction and resubmission; it is not an “approval pending” state. If no audit has failed but one or more results are **NEEDS REVIEW**, the course remains in **review** and cannot be approved until the missing checks are completed. Approval requires all five results to be PASS, all material defects to be resolved and the separate programme-owner decision specified in §13.

Each audit record must include the audit name, result, reviewer or responsible role, date, course code and version examined, concise findings, evidence references, identified defects and required corrective action or the reason for NEEDS REVIEW. Re-audit after a material correction; retain the earlier result and record the new result rather than overwriting the audit history.

### 12.2 Academic audit

**Scope.** Examines the academic substance of the course: its capability contribution, disciplinary correctness, declared level, intellectual depth and the legitimacy of its academic and engineering claims. It verifies the academic requirements represented by CG-001, CG-003, CG-006 and CG-007.

**PASS criteria.** The course has a defensible contribution to the approved framework; its sustained intellectual demand matches its declared level; its applicable depth dimensions are supported by instruction and assessment evidence; mathematical and disciplinary claims are correct to the extent checked; and engineering applications are present where the outcomes demand them. Any genuinely inapplicable mathematical or practical element is justified by the course's purpose and outcomes rather than omitted by default.

**FAIL criteria.** The course lacks a defensible framework contribution; its content or assessment is materially below or inconsistent with its declared level; a central mathematical or disciplinary claim is incorrect; required depth is missing; or an engineering capability is claimed without the application or evidence needed to support it.

**NEEDS REVIEW criteria.** The reviewer cannot verify a consequential academic claim, lacks the approved framework or relevant course materials, or has not completed the checks needed to determine academic correctness or level. A missing verification is not proof of correctness and is not a PASS.

**Outcome.** Record one result with evidence references to the framework mapping, outcomes, syllabus, depth-coverage record and relevant instructional or assessment material. A FAIL requires academic correction and return to **developing**; NEEDS REVIEW prevents approval until the missing check is completed.

### 12.3 Curriculum audit

**Scope.** Examines the course's position in the programme: capability mapping, prerequisites and corequisites, unit-to-unit continuity, workload, duplication, metadata, version history and course lifecycle compliance. It verifies CG-001, CG-002, CG-005, CG-012, CG-013, CG-015 and CG-016.

**PASS criteria.** The course contribution is traceable to the approved framework; all hard dependencies are justified and the available prerequisite graph is acyclic; unit exit skills have a downstream use or assessment; workload is supported by the architecture's convention and a credible activity breakdown; overlap with existing courses is checked and justified; course metadata and revision history are consistent; and lifecycle status and required decisions are supported by records. Where the degree plan or curriculum map does not yet exist, the audit must identify whether the affected curriculum decisions can be validly checked from the current approved records; it must not fabricate missing catalogue or progression data.

**FAIL criteria.** A prerequisite cycle or unjustified hard dependency exists; required course knowledge is absent from the progression path; workload or credits are materially inconsistent with architecture §6; material duplication is established without an academic rationale; course metadata or version history contradicts the current package; or lifecycle status has been advanced contrary to its entry conditions.

**NEEDS REVIEW criteria.** A required current prerequisite graph, course comparison record, programme decision, version history or other material curriculum record is missing or inaccessible, and the affected criterion cannot be completed. If no course catalogue or curriculum map yet exists, a claim that duplication has been ruled out must remain NEEDS REVIEW unless a sufficient approved comparison basis is supplied.

**Outcome.** Record the relevant course and programme records examined, dependency findings, workload reconstruction, overlap analysis, version/status findings and any unresolved dependencies. A FAIL returns the course to **developing**; NEEDS REVIEW prevents approval.

### 12.4 Pedagogical audit

**Scope.** Examines whether the course actually teaches its syllabus and supports independent learning: outcome coverage in instruction, continuity between units, learner-facing explanations, study sequence, practice, feedback and resource usability. It verifies CG-004, CG-005, CG-007, CG-008 and CG-009.

**PASS criteria.** Every outcome has a located instructional path; the unit sequence has no unexplained learning jumps; the learning plan and required session functions form a usable independent-study route; practice and feedback allow the learner to proceed and check work without a lecturer or external grader; required resources are accessible for their assigned purpose; and practical applications are proportionate to the outcomes. The reviewer can follow representative sections as an independent learner using only the supplied course package and stated prerequisites.

**FAIL criteria.** A required outcome is not taught; a material prerequisite or method is assumed without instruction or a readiness route; the course depends on lecturer explanations or unavailable assistance; essential practice or feedback is absent; a required inaccessible resource makes an outcome unlearnable; or instructional material contradicts the approved syllabus.

**NEEDS REVIEW criteria.** The learning materials, resources or learner-facing instructions are incomplete or unavailable for inspection; a required link or tool cannot yet be checked; or the reviewer has not completed an independent learner walk-through. A partial course package cannot receive PASS simply because its available sections are usable.

**Outcome.** Record the learner walk-through, outcome-to-instruction findings, unit-continuity findings, practice/feedback evidence and resource checks. A FAIL returns the course to **developing**; NEEDS REVIEW prevents approval until the missing materials or checks are available.

### 12.5 Assessment audit

**Scope.** Examines whether assessment evidence validly demonstrates the intended learning outcomes, whether the course's assessment plan is complete and coherent, and whether the supplied solutions and criteria support learner self-checking. It verifies CG-004, CG-010, CG-011 and CG-016.

**PASS criteria.** Every outcome has suitable assessment evidence; every task measures the outcome(s) to which it is mapped; the evidence demanded is appropriate to the performance claimed; the course satisfies Part 3, §5; answers, worked solutions, code outputs and evaluation criteria have a recorded verification basis; and the learner can self-check without AI grading. Any applicable cumulative or single-unit exception is used only under the conditions defined in Part 2, §4.

**FAIL criteria.** An outcome is unassessed; a task does not measure its mapped outcome; the task permits achievement to be claimed from irrelevant or insufficient evidence; a material answer or solution is demonstrably wrong; required self-check material is absent; or the assessment violates an applicable rule in Part 3, §5.

**NEEDS REVIEW criteria.** Assessment instruments, answer materials, rubrics, verification evidence or mapping records are incomplete or unavailable; a consequential answer has not yet been checked; or the reviewer has not completed the required outcome/task trace. If a known incorrect solution exists, the result is FAIL rather than NEEDS REVIEW.

**Outcome.** Record the outcome/task trace, sampled task-validity checks, solution verification evidence and self-marking sufficiency. A FAIL returns the course to **developing**; NEEDS REVIEW prevents approval.

### 12.6 Technical audit

**Scope.** Examines technical and documentary integrity: source and link verification, toolchains and versions, executable/reproducible examples, practical procedures and evidence limits, data/results integrity, approved-template use and course-package consistency. It verifies CG-006, CG-009, CG-011, CG-014 and CG-015.

**PASS criteria.** Required references and external resources are verified; relevant tools and versions are declared; executable examples and computational instructions have been checked to the extent claimed; practical procedures and evidence limits are consistent with Part 4, §§8–9; numerical and code outputs have suitable verification evidence; the approved templates are used; and course identifiers, semantic version, lifecycle status and revision-history records agree across the package. Simulation results are not represented as physical measurements.

**FAIL criteria.** A required source is fabricated or materially misrepresented; code or numerical output is demonstrably incorrect; an executable claim is made without the declared verification and is presented as verified; practical instructions are irreproducible or violate programme safety restrictions; the course claims evidence that its equipment or model cannot establish; an unapproved template is used as though approved; or technical documentation and version records materially contradict each other.

**NEEDS REVIEW criteria.** A required tool, resource, execution environment, instrument, template or version record is unavailable for checking; reproducibility has not been attempted; or a relevant technical verification is incomplete. If an actual defect or unsafe instruction is established, the result is FAIL rather than NEEDS REVIEW.

**Outcome.** Record the environment and tools examined, source checks, execution/reproduction evidence, practical-work limitations, template comparison and version consistency findings. A FAIL returns the course to **developing**; NEEDS REVIEW prevents approval.

### 12.7 Audit coverage of mandatory generation rules

Every CG rule must be verified by at least one audit. The following coverage is mandatory; an audit may inspect additional relevant requirements, but no CG rule may be omitted.

| CG rule | Audit(s) that verify it |
|---|---|
| CG-001 Curriculum alignment | Academic; Curriculum |
| CG-002 Prerequisite integrity | Curriculum |
| CG-003 Academic level match | Academic |
| CG-004 Outcome alignment | Pedagogical; Assessment |
| CG-005 Content completeness and continuity | Curriculum; Pedagogical |
| CG-006 Mathematical rigour | Academic; Technical |
| CG-007 Practical relevance | Academic; Pedagogical |
| CG-008 Independent learnability | Pedagogical |
| CG-009 Resource integrity | Pedagogical; Technical |
| CG-010 Assessment validity | Assessment |
| CG-011 Solution validity | Assessment; Technical |
| CG-012 Workload realism | Curriculum |
| CG-013 Course differentiation | Curriculum |
| CG-014 Documentation consistency | Technical |
| CG-015 Version control | Curriculum; Technical |
| CG-016 Quality approval | Curriculum; Assessment |

---

## 13. Course readiness and versioning

This section applies the seven lifecycle statuses and semantic-versioning convention established by the approved curriculum architecture §2.4. The architecture is authoritative for the course record and lifecycle. This section must be read consistently with that authority; it does not introduce additional statuses, transitions or versioning rules.

### 13.1 Required course-record fields

Every course must retain the architecture's exact metadata field **Version and status**. That field records two separate values:

1. **Version:** one semantic version in the numeric form **MAJOR.MINOR.PATCH**.
2. **Status:** exactly one of the seven lifecycle statuses listed below.

The **Requirement status** field remains separate and takes exactly one of **Required**, **Elective** or **Optional**, as defined in architecture §4.1. It must never be replaced by, combined with or inferred from the lifecycle status.

Every version change must have a revision-history entry recording the prior and new version, date, change class, summary, rationale and affected course dependencies. The approval and audit records for earlier versions must be retained.

### 13.2 Lifecycle statuses

Use exactly these seven status strings, in the order and with the permitted transitions defined by curriculum architecture §2.4. Do not use alternative spellings, abbreviations, extra states or informal substitutes.

| Status | Meaning | What must be true to enter | What unlocks leaving it | Permitted demotion or return |
|---|---|---|---|---|
| **planned** | A course candidate has been accepted for planning, but its specification is not yet complete. | The programme owner records the proposed course, its rationale and the graduate capability or curriculum gap it is intended to address. | Completion of workflow Stages 1–5: justification, prerequisite validation, outcomes, scope and syllabus, permits transition to **specified**. | No earlier status exists. If abandoned or retired, the programme owner may move it to **deprecated**; it must not be represented as completed or approved. |
| **specified** | The course's academic definition is established; complete instructional materials and assessments are not yet ready for formal review. | Workflow Stages 1–5 are complete and course identity, entry dependencies, outcomes, scope and syllabus are recorded consistently. | A programme-owner or authorised commissioning decision permitting development of the full learning and assessment package permits transition to **developing**. | Return to **planned** if the course rationale or programme role requires reconsideration. Move to **deprecated** if formally abandoned. |
| **developing** | The course specification, instruction, practice, assessments, resources and supporting evidence are being produced or revised. | The course is **specified** and development has been authorised against the recorded specification. | Completion of workflow Stages 1–7 and submission of the full package for Stage 8 permits transition to **review**. | Return to **specified** when purpose, prerequisites, outcomes, level, scope or syllabus requires redefinition. Return to **planned** only when the underlying rationale or programme role must be reconsidered. A formally abandoned course moves to **deprecated**. |
| **review** | The complete course package is undergoing academic validation and the five required quality-assurance audits. | Workflow Stages 1–7 are complete and the package is submitted for Stage 8 validation. | All five audits are **PASS**, all material defects are resolved, and the programme owner explicitly approves the exact reviewed version; only then may it enter **approved**. | Any audit **FAIL** returns the course to **developing**. **NEEDS REVIEW** leaves it in **review** until missing evidence or decisions are resolved; substantive correction returns it to **developing**. Redefinition may return it to **planned** or **specified**, as applicable. |
| **approved** | The exact identified version has passed the required audits and received explicit programme-owner approval; it has not necessarily been adopted for current use. | All five audits are **PASS**, academic review is complete, and the programme owner records approval of the exact version. | A separate, recorded programme-owner decision adopting that approved version for use permits transition to **active**. | A newly discovered issue requiring revalidation returns it to **review**; a defect requiring changes creates a new version in **developing**. A formally retired course moves to **deprecated**. |
| **active** | The exact approved version has been formally adopted for use in the programme. | The course is **approved** and a separate programme-owner activation/adoption decision is recorded for that version. | It remains **active** while that version is authorised for programme use; formal retirement or supersession moves it to **deprecated**. | If adoption is withdrawn but approval remains valid, return it to **approved**. A concern requiring revalidation returns it to **review**; a confirmed defect requiring revision moves the revised version to **developing**. |
| **deprecated** | The course has been formally retired or superseded and is no longer used for new programme progression. Its records are retained for traceability. | The programme owner records retirement or supersession and, where applicable, identifies the successor course. | This status is terminal. A materially different replacement receives a new course identity and code under architecture §2.3. | No demotion or reactivation is permitted. Preserve the retired record and code; do not reassign the code to an unrelated course. |

The permitted forward progression is **planned → specified → developing → review → approved → active → deprecated**. The table's controlled returns are demotions, not additional statuses. The programme owner must record every transition and its date. A status change alone does not change the course version, except that the first transition into **approved** establishes the first released version as **1.0.0**.

### 13.3 Semantic versioning

Use semantic versioning in the numeric form **MAJOR.MINOR.PATCH**. Each component is a non-negative integer without leading zeroes. The version identifies the complete course package under one course code. The course specification, syllabus, units, sessions, practice, assessments and validation record must refer to the same version.

- **Initial development:** assign **0.1.0** when the course first receives a tracked draft record. While MAJOR is **0**, the course is pre-approval and must not be represented as approved or active. Its first approved release is **1.0.0**.
- **Major revision:** increment MAJOR and reset MINOR and PATCH to zero when a change makes the previous version academically non-equivalent for progression or completion. This includes a material change to course purpose, level, learning outcomes, prerequisite set, required scope, required assessment/completion requirements, or credit/workload basis. Example: **1.2.3 → 2.0.0** after changing required outcomes and prerequisites. Every major revision must trigger a recorded curriculum-dependency review under academic framework §4, including affected prerequisite and downstream-course dependencies. If the change creates a substantially different course, assign a new course code under architecture §2.3 instead of treating it as a version change.
- **Minor revision:** increment MINOR and reset PATCH to zero for backward-compatible additions or refinements that preserve course identity, level, outcomes, prerequisites, required assessment/completion expectations and credit/workload basis. Example: **1.2.3 → 1.3.0** after adding optional explanatory material, supplementary examples or non-required practice without changing what the learner must achieve.
- **Patch revision:** increment PATCH for corrections that do not change academic meaning or required learning, such as correcting a typographical error, fixing formatting, repairing a broken reference or correcting a non-substantive documentation defect. Example: **1.2.3 → 1.2.4**.

A major increment resets both lower components; a minor increment resets PATCH; a patch increment changes PATCH only. Every version change must be recorded using the revision-history fields in §13.1. Do not overwrite an earlier version's approval or audit record. Keep the approved or active version identifiable while a revised version is in development or review.

**Approval gate:** This part-six document remains a draft until the programme owner explicitly approves it. Do not assemble the complete course-generation standard or proceed to Prompt 4 before approval of this part and confirmation that its audit definitions are included in the assembled standard.
