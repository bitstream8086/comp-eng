# Course generation standard — Part 1: Structure

**Status:** Approved 2026-12-03 after programme-owner review and structural corrections.  
**Depends on:** Approved academic framework and curriculum architecture.  
**Scope:** The mandatory generation workflow and the structural requirements of every course specification. This part establishes structure only; it does not provide course templates or subject-specific content standards.

---

## 1. Nine-stage course generation workflow

Course generation consists of exactly nine stages. They are sequential and non-skippable. Each stage must be completed and its output recorded before the next stage begins. Revisions may return a course to an earlier stage when validation exposes a defect; they do not permit a later stage to bypass an incomplete earlier stage.

| Stage | Input | Required output | Done means | Why the next stage cannot begin early |
|---|---|---|---|---|
| **1. Curriculum justification** | Approved academic framework; approved curriculum architecture; the identified knowledge or capability gap; proposed requirement status. | A written justification identifying the graduate capability or domain coverage served, the course's place in the curriculum, its primary domain, stream relevance where applicable, and a proposed requirement status (required, elective or optional). The proposal is confirmed when the degree plan places the course; Stage 1 does not itself establish the final degree-plan status. | The course has a defensible purpose, its contribution is traceable to the framework, its requirement status is justified, and duplication or unnecessary fragmentation has been checked. | Prerequisites cannot be validated until the course's purpose, level, domain and intended role are stable. Otherwise, dependencies may be justified for a course that is not needed or whose role later changes. |
| **2. Prerequisite validation** | Approved curriculum justification; current prerequisite graph or dependency records; official external course information where relevant; prior-learning evidence routes. | A complete prerequisite record distinguishing programme prerequisites, corequisites, external formal prerequisites, self-study readiness adaptations and recommended preparation. Each hard dependency has a documented knowledge-based rationale. | Every dependency is necessary, minimal, acyclic and supported by evidence. External requirements are sourced and dated. A self-study readiness route is not misrepresented as completion of an external course or satisfaction of an external enrolment rule. | Learning outcomes cannot be designed reliably until the knowledge available at entry is known. An outcome must not assume knowledge that has neither been taught nor established as an entry requirement. |
| **3. Learning outcome design** | Approved justification; validated entry knowledge and dependencies; applicable graduate capabilities and domain expectations. | A set of measurable, assessable learning outcomes, each with an appropriate level of intellectual demand and traceable capability/domain contribution. | Each outcome describes observable learner performance, is appropriate to the course level, can be assessed, and contributes to the course's approved purpose. Outcomes do not depend on unstated knowledge. | Scope cannot be bounded until the intended learner achievements are explicit. Without approved outcomes, inclusion and exclusion decisions have no defensible basis. |
| **4. Scope definition** | Approved learning outcomes; course level; validated prerequisites; framework domain expectations. | A scope statement defining included knowledge, depth, exclusions, boundaries, assumptions and the limits of the course. | Every outcome has sufficient scope to be achieved; every included topic serves an outcome or required foundation; unnecessary duplication and unsupported breadth are removed. | A syllabus cannot be sequenced until the content boundary and required depth are fixed. Otherwise, topic selection becomes arbitrary and can introduce material outside the approved purpose. |
| **5. Syllabus construction** | Approved scope; learning outcomes; prerequisite structure; curriculum relationships. | A sequenced syllabus divided into coherent units or topics, with outcome coverage and prerequisite dependencies made explicit. | All outcomes are covered; topic order is defensible; no topic relies on an undeclared prerequisite; the syllabus stays within the approved scope. | Learning materials cannot be developed against a stable structure until the syllabus is complete. Early material production risks wasted work, missing topics or content that exceeds the approved scope. |
| **6. Learning material development** | Approved syllabus; outcomes; scope; approved resource constraints and delivery formats. | The complete instructional package: explanations, demonstrations, worked material where appropriate, assigned resources, practical guidance and learner-facing directions. | The package teaches the syllabus at the required depth, is usable for independent study, identifies all required resources and tools, and complies with the standing free/FOSS, operating-system and safety constraints. | Assessments cannot be constructed responsibly until the learner-facing instruction and practice opportunities are known. An assessment must not test material that the course has not taught or clearly assigned. |
| **7. Assessment construction** | Approved outcomes, scope and syllabus; completed learning materials; the applicable assessment rules. | An assessment plan and instruments that identify what is assessed, which outcomes are measured, the evidence required, and the criteria or solutions needed for learner self-marking. | Every outcome has suitable evidence; assessment difficulty matches the course level; criteria and answer material are sufficient for independent checking; the assessment does not require AI grading. | Academic validation cannot determine whether the complete course is coherent until the actual assessments and their alignment with instruction are available. |
| **8. Academic validation** | Complete course specification; all learning materials; assessment instruments and self-marking materials; sources and tool/version records. | A validation record covering academic correctness, outcome coverage, prerequisite integrity, scope and syllabus alignment, assessment validity, source reliability, reproducibility and compliance with programme constraints. | All defects that affect correctness, safety, accessibility, academic level, outcome coverage or independent usability are resolved. Every claim requiring authority is sourced. Practical and computational instructions have been checked to the extent claimed. | Approval cannot be granted on an unvalidated draft. Publication before validation would present unchecked material as an approved course. |
| **9. Approval and publication** | Validated course package; validation record; version and change record. | A programme-owner approval decision and a published, versioned course specification with its associated learning and assessment materials. | The owner has explicitly approved the final version; status, version, location and approval record are present; the published package matches the validated version. | This is the final generation stage. Course use as an approved programme component cannot begin before explicit approval and publication. No later production stage may treat a draft as approved. |

### 1.1 Stage control

1. A stage is complete only when its required output exists and its completion condition is met.
2. A later-stage draft may not be used to claim that an earlier stage is complete.
3. No stage may be skipped because a source course, textbook or online package already exists. External material must still be justified, checked, adapted and validated against this programme.
4. A material change to the course purpose, prerequisites, outcomes, scope or syllabus invalidates dependent outputs. The workflow must resume from the earliest affected stage.
5. A course remains **Draft** until Stage 9 approval. A completed workflow without owner approval is not a published course.
6. Approval applies to a specific version. Material changes after approval create a new draft version and require the affected stages to be repeated and the revised version to be approved.

---

## 2. Fourteen mandatory course specification sections

Every course specification must contain the following fourteen sections, in this order. A section may not be silently omitted. Where a section is genuinely not applicable, it must remain present and state **Not applicable**, the specific reason, the evidence supporting that decision, and any consequence for the course. A bare “N/A”, blank heading or unexplained dash is not acceptable.

| No. | Section | What it contains | Minimum acceptable content | Not-applicable rule |
|---:|---|---|---|---|
| **1** | **Identity** | The complete administrative and academic identity of the course. | Course code and title; primary domain; secondary domains where relevant; stream tags where relevant; academic level; requirement status; instructional character; delivery format; credit value where credit-bearing; notional workload breakdown; version and status. All classifications must match the curriculum architecture. | **Not applicable is not permitted.** Every identity field must be stated. Use “None” for secondary domains or stream tags when none apply. |
| **2** | **Description** | A concise account of the course's purpose, subject area and role in the programme. | A clear description of what the course addresses, why it exists, its intended learner and how it contributes to the approved graduate capabilities or domain coverage. It must not promise outcomes absent from the learning outcomes. | **Not applicable is not permitted.** Every course must have a meaningful description. |
| **3** | **Prerequisites** | All entry dependencies and preparation distinctions. | Programme prerequisites and their justifications; corequisites; external formal prerequisites with authoritative source and verification date where applicable; self-study readiness route and evidence where applicable; recommended preparation identified as non-mandatory. Each category must be separately labelled. | The section may state “No programme prerequisites” or “No corequisites” only after checking the knowledge dependencies. Each absence must be explicit. External formal prerequisites, self-study readiness and recommended preparation must each state “None” with a reason when absent. They must not be conflated. |
| **4** | **Learning outcomes** | The achievements the learner must demonstrate by completion. | A numbered set of observable, measurable outcomes using assessable verbs; an appropriate academic level; and a traceable relationship to the course purpose and relevant graduate capabilities/domains. Each outcome must have assessment evidence elsewhere in the specification. | **Not applicable is not permitted.** A course without assessable learning outcomes is not a course specification. |
| **5** | **Scope** | The boundaries and intended depth of the course. | Included content; excluded or deferred content where needed to prevent ambiguity; expected depth; relevant assumptions; and explicit limits. Scope must be sufficient for all outcomes and must not introduce unrelated material. | **Not applicable is not permitted.** Scope must be defined even for a narrow or practical course. |
| **6** | **Syllabus** | The ordered academic content of the course. | A coherent unit/topic sequence; a short statement of each unit's coverage; links to the relevant outcomes; and any necessary prerequisite ordering between units. The syllabus must fit the approved scope. | **Not applicable is not permitted.** A project-led or laboratory-led course must still specify the knowledge and skills taught or developed. |
| **7** | **Learning plan** | The order in which the learner studies the course and produces evidence of progress. | A usable independent-study sequence connecting syllabus units, instruction, practice, practical work and assessment. Each step must identify its expected output or evidence. It must not impose the rejected two-slot daily structure or fixed minute-by-minute session targets. | **Not applicable is not permitted.** Every course must tell an independent learner how to proceed. |
| **8** | **Instruction** | The teaching material and explanations through which the syllabus is learned. | Sufficient explanations, worked demonstrations or equivalent guidance for the stated outcomes; clear directions for assigned videos, texts, demonstrations or practical material; and a usable path for independent study. Instruction must not depend on a lecturer being present. | **Not applicable is not permitted.** A course may use different instructional forms, but it must teach its outcomes. |
| **9** | **Practice** | Activities through which the learner develops and checks skill before or alongside formal assessment. | Relevant exercises, problem-solving, coding, design, analysis, laboratory or other practice as demanded by the outcomes; instructions; expected outputs; and solutions, hints or criteria sufficient for learner self-checking. Practice must not be presented as assessment unless explicitly designated as such. | State “No separate practice set” only when the learning outcomes genuinely require no separate practice beyond the assessed work, and explain why. This does not remove the need for sufficient guided learning or preparation. |
| **10** | **Assessment** | The evidence and criteria used to determine whether outcomes have been achieved. | An assessment plan linking each outcome to one or more assessment tasks; task instructions; expected evidence; assessment criteria or answer material; and a self-marking method. Formal assessment must be distinguishable from ungraded practice. The learner marks their own work against supplied solutions or criteria; AI does not grade or assign marks. | **Not applicable is not permitted.** A course without assessment evidence cannot establish outcome achievement and is not approvable. |
| **11** | **Resources** | The learning materials, references, software and equipment required by the course. | A resource list identifying title/provider, purpose, exact link or acquisition route, access conditions and relevant version/date. Resources must be free to access; software must be free and open-source. No paid subscriptions, Windows dependency or unverified link is permitted. Hardware requirements must respect the programme's stated budget and safety limits. The preferred resource balance is approximately 60% video and 40% text when suitable high-quality free materials support it. A course that uses predominantly text or predominantly video for defensible academic reasons is not failed by this preference; only an unjustified deviation is a defect. Academic quality, accessibility and resource suitability take priority over the ratio. | **Not applicable is not permitted.** A course must identify the resources it uses. “No external resources” is acceptable only when the course is wholly self-contained, with that fact stated and all required instruction included in the course package. |
| **12** | **Completion** | The conditions for treating the course as completed. | Required learning and assessment evidence; completion criteria tied to outcomes; required practical/project outputs where applicable; and the method for identifying and addressing unmet outcomes. Completion criteria must follow the approved assessment rules and must not invent a grade threshold. | **Not applicable is not permitted.** Every course must define what completion means. |
| **13** | **Connections** | The course's formal and academic relationships with other parts of the programme. | Relevant prerequisite, corequisite, precedes and related relationships; cross-domain contribution; stream tags or relevance; and links to capabilities or later learning where known. Relationship types must follow the curriculum architecture. | “No additional course connections” is permitted only after checking the current course and prerequisite records. The reason must be stated. It does not erase prerequisites or corequisites, which remain in Section 3. |
| **14** | **Quality control** | The information needed to check the specification's completeness, consistency and current validity. | A completeness check against all fourteen sections; confirmation that course-record metadata is present; source and link checks; version/status information; prerequisite/outcome/syllabus/assessment alignment checks; tool and material reproducibility checks where relevant; and a record of validation defects and their resolution. | **Not applicable is not permitted.** Quality control is mandatory for every course, including courses with no laboratory or external resources. |

### 2.1 Course-record consistency mapping

The mapping below checks the mandatory course specification against every row in curriculum architecture §10. The specification sections may contain several metadata fields; splitting one metadata field into a new course section is not required.

| Spec section (14) | Course record fields it covers (§10, 19 rows in the current source) |
|---|---|
| **1. Identity** | Course code; Title; Primary domain; Secondary domains; Stream tags; Level; Requirement status; Instructional character; Delivery format; Credits; Notional workload; Version and status |
| **2. Description** | No direct §10 metadata field; describes the course's purpose and programme role |
| **3. Prerequisites** | Programme prerequisites; Corequisites; External formal prerequisites; Self-study readiness; Recommended preparation |
| **4. Learning outcomes** | Learning outcomes |
| **5. Scope** | No direct §10 metadata field; defines the content boundary supporting the outcomes |
| **6. Syllabus** | No direct §10 metadata field; organises the content that delivers the outcomes |
| **7. Learning plan** | No direct §10 metadata field; defines the learner's progression through the course |
| **8. Instruction** | No direct §10 metadata field; defines the teaching material supporting the syllabus |
| **9. Practice** | No direct §10 metadata field; defines practice activities and self-check evidence |
| **10. Assessment** | Assessment references |
| **11. Resources** | No direct §10 metadata field; records resources needed to deliver and study the course |
| **12. Completion** | No direct §10 metadata field; states the completion conditions derived from outcomes and assessment |
| **13. Connections** | Cross-references Section 3's programme prerequisites, corequisites and recommended preparation; references the primary/secondary domain and stream-tag metadata declared in Section 1. It does not create duplicate declarations. |
| **14. Quality control** | Verifies the version and status declared in Section 1 against the approval record; verifies that the Section 10 assessment references cover every learning outcome. It does not create duplicate declarations or a second outcome-to-assessment mapping. |

### 2.2 Authoritative-source rule

When information is referenced by more than one specification section, the sections have distinct roles. A field is declared once; other sections may point to it or verify it, but must not create a competing copy.

1. **Prerequisites, corequisites and recommended preparation:** Section 3 (Prerequisites) is authoritative and contains the complete declarations. Section 13 (Connections) may identify the connected courses and relationship types, but it must reference Section 3 rather than restate its prerequisite or preparation content. If Section 13 conflicts with Section 3, Section 3 governs and Section 13 contains a defect.
2. **Version and status:** Section 1 (Identity) is authoritative. Section 14 (Quality control) verifies those values against the approval record; it does not establish a second version or status. If Section 14 conflicts with Section 1 or the approval record, the specification is defective and must be reconciled before publication.
3. **Assessment references:** Section 10 (Assessment) is authoritative for the outcome-to-assessment mapping. Section 14 verifies that every learning outcome is covered by at least one Section 10 assessment reference; it does not restate or maintain a second mapping.

The consistency mapping identifies both declarations and references/checks. Repetition for verification does not create a second authoritative source.

---

## Appendix 1A — Consistency verification and structural boundary

Curriculum architecture §10 contains **19 distinct metadata rows**, not 18. The count is: Course code, Title, Primary domain, Secondary domains, Stream tags, Level, Requirement status, Instructional character, Delivery format, Credits, Notional workload, Programme prerequisites, Corequisites, External formal prerequisites, Self-study readiness, Recommended preparation, Learning outcomes, Assessment references, and Version and status.

The mapping in §2.1 accounts for all 19 rows. None is omitted. The discrepancy is recorded rather than silently changing or miscounting the source architecture. This verification is placed in Appendix 1A so the six-part generation standard can retain one continuous sequence of substantive section numbers.

Two specification sections carry grouped metadata and therefore require explicit internal expansion:

1. **Identity** carries twelve course-record fields, including all classification, workload and version fields.
2. **Prerequisites** carries five separately labelled entry-dependency and preparation fields.

The remaining metadata fields are assigned to Learning outcomes and Assessment, with relevant relationship metadata repeated in Connections and verification metadata checked again in Quality control.

This part defines only the generation workflow and the fourteen-section structure. It does not create course templates, name courses, allocate courses to academic stages, specify subject content or establish later assessment, content-depth, mathematics/programming/laboratory, generator-directive or governance rules. Those belong to their designated later sub-prompts.

**Approval:** This part-one document was approved on 2026-12-03 after programme-owner review and structural corrections.

---

# Course generation standard — Part 2: Scholar learning structure and unit assessment

**Status:** Approved 2026-12-03 after programme-owner review and verification.  
**Depends on:** Approved academic framework; approved curriculum architecture; approved Part 1 of the course generation standard.  
**Scope:** Course presentation, the course → unit → session learning hierarchy, session components, and the four structural types of unit assessment. This part does not create course content or reusable templates, and does not establish grading rules, assessment weights, pass thresholds or subject-specific assessment standards.

---

## 3. Scholar-style course structure

Every course must provide a clear course-homepage → syllabus → learning-unit → learning-session route for independent study. The homepage is the learner-facing entry point; the syllabus explains the academic organisation; learning units divide the content into coherent bodies of work; and learning sessions deliver the ordered instruction and practice.

The formal learning hierarchy is:

\`Course \rightarrow Learning\ unit \rightarrow Learning\ session\`

The **course homepage** and **course syllabus** are two course-level views of the same course record. They are not additional levels in the learning hierarchy. The homepage introduces the course and directs the learner to its authoritative details. The syllabus describes its outcomes, content, sequence, readings and assessment structure.

### 3.1 Course homepage

Every course must have one identifiable homepage that serves as its learner-facing entry point. It must contain each of the following elements, either as a concise statement or as a clearly labelled link to the authoritative section of the course specification.

1. **Title and identity:** the approved **Course code**, **Title**, **Primary domain**, **Level** and **Requirement status**. Where applicable, it must also show **Secondary domains**, **Stream tags**, **Instructional character** and **Delivery format**.
2. **Description:** the course purpose and a concise account of what it covers.
3. **Prerequisites:** **Programme prerequisites**, **Corequisites**, **External formal prerequisites**, **Self-study readiness** and **Recommended preparation**, with required and non-mandatory knowledge clearly distinguished.
4. **Learning objectives:** the approved **Learning outcomes**. The homepage must use the same outcomes as the course specification; it must not create a separate or conflicting set.
5. **Structure overview:** the ordered **Learning units** and the **Learning sessions** within each unit, with a clear route into the syllabus and course materials.
6. **Expected workload:** **Credits**, where applicable, and **Notional workload**, including the contact/structured learning, independent learning and assessment breakdown.
7. **Resources:** a visible route to the authoritative **Resources** section and the materials required to study the course. Required resources must be free to access; required software must be free and open-source. The course must not require a paid subscription, a purchase or a Windows-only dependency.
8. **Assessment overview:** a concise summary of **Entry assessment**, **Formative assessment**, **Unit assessment** and **Cumulative assessment**, with a direct route to the **Assessment** section and its **Assessment references**.
9. **Study instructions:** how to progress through units and sessions, use practice and feedback, and check work independently.
10. **Completion requirements:** a concise statement of the course's **Completion** conditions and a direct link to the full requirements.

A homepage may summarise details held in the course specification; it must not create competing declarations. The authoritative course-specification section governs whenever the homepage and specification differ.

A course is not approved if its homepage omits an element without a written justification explaining why it is inapplicable and how the learner can still obtain the information needed to study the course.

### 3.2 Course syllabus

Every course must have a syllabus defining its academic purpose, content and sequence. The syllabus must contain:

1. **Rationale:** why the course exists, which graduate capabilities and academic domains it serves, and how it contributes to the approved curriculum. This must agree with the course's approved justification and **Description**.
2. **Learning outcomes:** the complete approved **Learning outcomes**, without shortening or altering their meaning.
3. **Detailed topics:** the topics and subtopics included within the approved **Scope**, at the required academic depth.
4. **Unit sequence:** the ordered **Learning units**, with each unit's purpose, coverage and contribution to the course **Learning outcomes**.
5. **Required and supplementary readings:** readings clearly labelled as required or supplementary. Each must also appear in the authoritative **Resources** section. Required reading is part of the learning path; supplementary reading must not contain knowledge essential to a required outcome.
6. **Assessment structure:** the assessment types and their placement within units and across the course, consistent with the **Assessment** section and its **Assessment references**.
7. **Prerequisite knowledge:** the knowledge required before the course or a unit begins, including dependencies between units. This must agree with the authoritative **Prerequisites** section. **Recommended preparation** must not become a hidden entry requirement.

Every syllabus topic must support one or more **Learning outcomes** or be a necessary foundation for them. Every outcome must be covered by the syllabus and have assessment evidence identified under **Assessment references**. A course is not approved if a syllabus element is absent without a written reason and an explanation of how the learner's needs are met.

### 3.3 Learning units

A course must be divided into coherent **Learning units**. A unit groups related content and outcomes into a meaningful stage of study. A unit is not automatically a week, month, academic stage, semester or textbook chapter.

The number of units is determined by subject complexity, outcome groupings, prerequisite dependencies and the amount of coherent learning required. No fixed number of units is imposed. Units must not be split or combined merely to reach a predetermined count.

Each unit must explicitly define:

- Its title, purpose and position in the course sequence.
- Its relationship to the course **Learning outcomes**.
- Its topic coverage and boundaries within the course **Scope**.
- The knowledge expected at entry and any dependency on earlier units.
- Its ordered **Learning sessions**.
- The required and supplementary **Resources** used in the unit.
- Its **Entry assessment**, **Formative assessment** and **Unit assessment** structure.
- The cumulative-assessment checkpoint or checkpoints in which its learning is included. Where a course has only one learning unit, the unit record must state under Part 1's not-applicable rule why cross-unit cumulative assessment does not apply; §4.4 defines the reason that justification must give.
- The evidence by which the learner can check progress and demonstrate the unit's outcomes.

A unit may use part, chapter or topic labels to group sessions for navigation. Such labels are not an additional formal level and must not obscure the unit → session relationship.

A course is not approved if its units have no stated purpose, collectively fail to cover the course **Learning outcomes**, depend on undeclared prerequisite knowledge, or contain sessions whose place in the unit sequence is unclear.

### 3.4 Learning sessions

Every learning unit must contain an ordered sequence of **Learning sessions**. A session is a coherent instructional step within its unit, not a lecture period, a fixed-length video or a time quota. The number and size of sessions are determined by the complexity of the material and the learning sequence; no fixed count or session duration is imposed.

Every session must explicitly address the following components:

1. **Learning objectives:** the specific knowledge or performance expected from the session. These must map to the course **Learning outcomes** and the unit's purpose.
2. **Prerequisite reminder:** the relevant knowledge from the **Programme prerequisites**, **Corequisites**, earlier units or earlier sessions. A reminder does not replace a formal prerequisite or a **Self-study readiness** diagnostic.
3. **Instructional content:** a coherent explanation of the concepts, methods, reasoning or procedures being learned.
4. **Lecture or equivalent:** a direct instructional presentation, such as a lecture video, narrated explanation, text-led lesson, worked derivation, demonstration or guided practical walkthrough. Its form must suit the **Delivery format** and **Instructional character**.
5. **Notes:** written material supporting review and independent study. Where text-led instruction already provides complete, navigable notes, the same material may fulfil both functions.
6. **Worked examples:** annotated examples or equivalent demonstrations exposing the reasoning or process being taught. Where conventional worked examples do not fit the subject, an appropriate exemplar or demonstration may serve this function.
7. **Guided practice:** an activity in which the learner develops a skill using prompts, hints, staged guidance or a partially worked path.
8. **Independent practice:** an activity the learner attempts without step-by-step guidance, producing evidence that can be checked.
9. **Feedback:** a means of identifying correctness, errors or misunderstandings. For independent study, this must include usable self-check feedback such as worked solutions, explanations, answer keys, assessment criteria or reproducible test results. It must not depend on an instructor being available or on AI grading.
10. **Further reading:** additional material that extends or clarifies the session's instruction. Required reading must be labelled as required in the syllabus and **Resources** section; supplementary reading must be labelled as supplementary.

These are required instructional functions, not a requirement for ten separate files or media items. One item may fulfil more than one function when the specification identifies both functions clearly.

If a component is absent, the session specification must state **Not applicable**, explain the subject-specific reason, and identify any equivalent component or explain why the component is unnecessary for the session's **Learning objectives**. A bare omission or unexplained "N/A" is not acceptable. An absence is not justified when it leaves an outcome without the instruction, practice, feedback or assessable evidence it requires.

### 3.5 Alignment with the Scholar reference

The structural pattern was checked against the live MIT OCW Scholar course **18.01SC Single Variable Calculus**. Its homepage presents course information, a course description, learning-resource types and navigation to the syllabus and course materials. Its syllabus identifies prerequisites, course overview and goals, a sequence of five units, and the organisation of units into parts containing ordered sessions. The course materials include lecture videos with supporting notes, problem-solving/recitation videos, worked examples, problem sets with solutions, and exams with solutions.

This programme adopts the course-homepage → syllabus → units → sessions route and the use of multiple complementary learning resources. MIT's intermediate "parts" are treated here as optional grouping labels within a unit, not as a fourth formal learning level. The programme also requires each session to make its objectives, prerequisite reminder, instruction, practice, feedback and further reading status explicit. These are deliberate requirements for an independently usable course specification, not claims that every MIT session uses identical page components.

References:
- [MIT OCW Scholar — 18.01SC Single Variable Calculus, course homepage](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/)
- [MIT OCW Scholar — 18.01SC, syllabus](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/syllabus/)

The referenced MIT course is labelled **Fall 2010** on its live course page. It is used as a structural reference only; no MIT course content or course code is adopted as a programme course.

---

## 4. Unit assessment structure

Each course must define four distinct assessment functions within its unit structure: **Entry assessment**, **Formative assessment**, **Unit assessment** and **Cumulative assessment**. Their purposes, timing and evidence requirements must remain distinct. They are not interchangeable labels for the same end-of-unit test.

Each learning unit must identify its applicable assessment instances and the evidence the learner produces. If an assessment type is not applicable to a particular unit, the unit record must state **Not applicable**, give the reason, and explain how the relevant readiness, learning or outcome-checking need is otherwise met. A required assessment function must not be omitted silently.

### 4.1 Entry assessment

**When it occurs:** Before the unit's main instructional sequence. For the first unit, it checks relevant course-entry knowledge identified under **Programme prerequisites** or the **Self-study readiness** route. For later units, it checks prerequisite knowledge from earlier units or sessions.

**What it measures:** Readiness to begin the unit. It checks whether the learner has the knowledge on which the unit's instruction depends; it does not measure mastery of the new material taught within that unit.

**What is sufficient:**

- The learner produces a diagnostic response or performance demonstrating the stated entry knowledge.
- The course identifies the knowledge being checked and the relevant prerequisite or earlier **Learning outcome**.
- The learner can check the response against supplied answers, explanations, criteria or a defined readiness demonstration.
- Any gap is identifiable from the evidence and linked to the prerequisite material or **Self-study readiness** route that addresses it.

Where no separate diagnostic is needed, the unit must state **No separate entry assessment**, identify the earlier evidence or absence of additional entry dependencies that justifies this, and explain how readiness is established. This does not waive a course-level prerequisite.

**How it differs:** Entry assessment is diagnostic and occurs before the unit's main learning. It checks prior knowledge, not the unit's new **Learning outcomes**, and it does not replace the **Unit assessment**.

### 4.2 Formative assessment

**When it occurs:** During learning, at points where the learner needs to test understanding or identify a misunderstanding before progressing to later material.

**What it measures:** Developing understanding of session or unit material, including errors, incomplete reasoning, misunderstandings and skills that require further practice.

**What is sufficient:**

- The learner attempts the stated exercise, question, explanation, design step, computation or other relevant activity.
- The expected response or performance is identifiable.
- The learner has access to feedback, such as a worked solution, explanation, hint, answer key, criteria or reproducible test result.
- The learner can compare the attempt with that feedback and identify what is correct and what requires further work.

Formative assessment may be embedded in instruction and does not require a separate grade or formal submission. Its attempted work and feedback must nevertheless be available to the learner.

**How it differs:** Formative assessment is used during learning to expose and correct misunderstandings. It is not the final check of all unit outcomes and does not replace the **Unit assessment**.

### 4.3 Unit assessment

**When it occurs:** After the relevant unit instruction and practice have been completed, at the point designated in the unit's learning sequence.

**What it measures:** The learner's achievement of the unit's stated outcomes. It must provide a meaningful check of the knowledge or performance developed in that unit.

**What is sufficient:**

- The learner produces and retains in their own course record the required response or artefact. Its form must fit the unit's **Instructional character** and outcomes; it may be written work, a problem solution, computational output, a design artefact, a laboratory record or another justified form.
- The assessment identifies which unit outcomes it measures and connects them to the course **Learning outcomes**.
- The learner is provided with answer material, worked solutions, assessment criteria, test cases or another suitable method for checking the evidence independently.
- The evidence and checking method make it possible to identify which outcomes have and have not been demonstrated.

This section does not set numeric grade thresholds, assessment weights, pass rules or resubmission rules. Those belong to the later assessment-rules part of the generation standard.

**How it differs:** Unit assessment checks the outcomes of one specified unit. Its defining coverage is that unit's learning, rather than readiness before learning, understanding during learning or integration across multiple units.

### 4.4 Cumulative assessment

**When it occurs:** At designated checkpoints after the learner has studied at least two learning units. A checkpoint may follow a later unit or occur at a course-level point stated in the **Learning plan** and **Assessment** sections.

**What it measures:** Retention, connection and application of learning across multiple units. It checks whether the learner can use knowledge together, not only reproduce each unit in isolation.

**What is sufficient:**

- The learner completes and retains or submits a problem set, integrated task, explanation, analysis or artefact that draws on learning from at least two distinct units.
- The course identifies the units and **Learning outcomes** covered by the checkpoint.
- The learner can check the evidence using integrated solutions, explanations, assessment criteria, test cases or another method appropriate to the task.
- Every unit's learning is represented in at least one cumulative checkpoint where the course contains multiple units. The first cumulative checkpoint occurs only after at least two units have been studied; learning from the first unit is included in that checkpoint.
- A course with only one learning unit must not label a within-unit assessment as cumulative. It must state why cross-unit cumulative assessment is not applicable.

**How it differs:** Cumulative assessment tests integration across multiple units. It is not an entry diagnostic, an in-learning feedback exercise, or a second test of only one unit's outcomes.

### 4.5 Assessment-structure boundary

This section defines assessment placement, purpose, evidence and the means of independent checking. It does not set grade scales, pass thresholds, assessment weights, general examination duration, permitted attempts, resubmission policy or academic-integrity procedures. Those matters are reserved for the later assessment-rules sub-prompt. This section does not prohibit a time-bounded performance outcome: where an outcome itself depends on meeting a stated deadline or performance target, such as a real-time system requirement or contest-style algorithmic performance, the timing condition is part of the outcome's evidence condition and must be stated in the unit's assessment criteria. General examination duration and permitted attempts remain governed by the assessment-rules section.

All assessment material must support the programme's self-marking model. The learner checks their own work against supplied solutions, explanations, criteria or reproducible tests. AI must not grade work or assign marks.

---

# Course generation standard — Part 3: Academic quality requirements

**Status:** Approved 2026-12-03 after programme-owner review and single-unit consistency correction.  
**Depends on:** Approved academic framework; approved curriculum architecture; approved Parts 1 and 2 of the course generation standard.  
**Scope:** Course-level assessment forms and rules, and the academic depth required in course instruction. This part does not create assessment tasks, subject content, course templates, generator directives or governance rules.

---

## 5. Course-level assessment rules

Course-level assessment must establish whether the learner has achieved the approved **Learning outcomes**. Assessment selection, evidence and marks must fit the course's approved **Instructional character**, **Delivery format**, academic **Level** and **Learning outcomes**. The four unit assessment functions in §4 remain in force; this section defines the permitted course-level assessment forms and the rules governing assessed work across the course.

A course may use more than one assessment form. It must not include an assessment form merely because it is conventional. Each form must measure a stated outcome and produce evidence that can be checked independently by the learner. These rules implement GP-03: assessed capability must be evidenced by an artefact or other checkable result together with an account of what was done, why it is valid, what the evidence shows and where the result is limited. For theoretical outcomes, the artefact may be a derivation, proof, model, analysis or worked solution; for practical and engineering outcomes, it may be an implementation, measurement, experiment or design.

### 5.1 Permitted assessment forms

| Assessment form | What it measures | When it is appropriate | Required evidence |
|---|---|---|---|
| **Problem sets** | Conceptual understanding, mathematical or logical reasoning, method selection, derivation, analysis and application to stated problems. | Theory and analytical/problem-solving courses; also as part of computational, laboratory or design courses when problem-solving is an intended outcome. | A retained set of attempted solutions showing necessary working, assumptions, derivations or reasoning; the corresponding answer key or solution set with explanatory reasoning; and a record of the learner's self-check. |
| **Programming assignments** | Ability to translate requirements into executable software, select and implement methods, test correctness, analyse behaviour and address relevant efficiency or resource constraints. | Computational courses and courses whose outcomes require software implementation, simulation, automation or firmware. | Source code; build/run instructions; toolchain and version information; input/output or test cases; test results; explanation of design decisions; and a self-check against published expected behaviour and criteria. |
| **Written examinations** | Individual recall where appropriate, explanation, derivation, analysis, problem-solving and synthesis under the conditions stated for the examination. | Courses where written responses provide valid evidence for theoretical, analytical or applied learning outcomes. | The learner's written responses with working and explanations where required; a published mark allocation; and an answer key or marking guide containing reasoning and criteria sufficient for self-marking. |
| **Laboratory work** | Experimental method, safe practical execution, observation, measurement, data analysis, uncertainty/error reasoning and comparison between prediction and measured behaviour. | Laboratory/experimental courses, and any course whose outcomes require practical observation, construction, measurement or experimental analysis. | A reproducible record of equipment and setup; procedure; raw observations/data; calculations and analysis; uncertainty/error treatment where relevant; comparison with predictions; and a laboratory record or report checked against published criteria. |
| **Design projects** | Requirements analysis, system/design choices, alternatives, implementation or prototyping, integration, verification, evaluation and trade-off reasoning. | Design/project courses and courses whose outcomes require learners to create or improve an artefact under stated constraints. | Requirements and constraints; design rationale; diagrams or other design records; implementation/prototype or justified simulation; verification plan; test results; evaluation against requirements; identified limitations; and the published project rubric. |
| **Technical reports** | Clear technical communication, evidence-based explanation, analysis, documentation of a method or artefact, interpretation of results and acknowledgement of limitations. | Courses with technical communication, laboratory, design, implementation or analytical outcomes that require a documented account. | A report containing the sections needed for its purpose, traceable evidence, methods, results, analysis, sources, assumptions and limitations; plus published assessment criteria and mark allocation. |
| **Research assignments** | Research-question formulation, source evaluation, literature synthesis, method selection, independent investigation, evidence-based reasoning and defensible conclusions. | Research/seminar courses and courses whose outcomes require independent investigation or critical engagement with technical literature. | A defined question; evaluated sources and citations; method or analytical framework; investigation/analysis record; findings supported by evidence; limitations; and a written or equivalent research output checked against published criteria. |

These forms are permitted, not automatically mandatory. The course specification must identify which forms are used and justify their relationship to the **Instructional character** and **Learning outcomes**. The selection must be consistent with the instructional-character classifications in curriculum architecture §4.2: Theory and Analytical/problem-solving commonly use problem sets or written examinations; Computational uses programming assignments where implementation is an outcome; Laboratory/experimental uses laboratory work; Design/project uses design projects; and Research/seminar uses research assignments or technical reports. Other combinations are valid only when the course outcomes justify them. A course may combine forms when different kinds of evidence are needed. It must not treat attendance, time spent, page count or unverified completion claims as substitutes for evidence of learning.

### 5.2 Assessment record and published marks

The authoritative **Assessment** section of the course specification (§2.10) must identify each course-level assessment and its relationship to the **Learning outcomes**. This section elaborates the **Assessment references** field of the curriculum architecture §10 minimum course record: 'identify how outcomes are demonstrated' requires the components below, because without them the learner cannot independently check whether an outcome has been achieved. The assessment record must state:

- The assessment form and purpose.
- The **Learning outcome** or outcomes assessed.
- The required response, submission or retained artefact.
- The maximum marks or published scoring value.
- The allocation of marks across questions, tasks, deliverables or rubric criteria.
- The overall weighting or contribution to the course result, where the assessment contributes to that result.
- The answer key, model reasoning, evaluation criteria or rubric used for self-marking.
- The point at which the learner receives or accesses the checking material.

Marks and their allocation must be published before the learner attempts the assessment. Ungraded **Entry assessment** and **Formative assessment** activities must be explicitly identified as ungraded and must provide diagnostic criteria or feedback; they must not be given hidden marks. Every scored assessment must publish its available marks and how those marks are distributed. The total available marks and stated component allocations must agree.

This section requires transparent mark allocation. It does not prescribe a universal grade scale or course pass threshold.

### 5.3 Enforceable course-level assessment rules

Each rule below is mandatory. A course specification is not approved if the required condition is absent or the stated failure condition is present.

| Rule | What is required | What fails the course if violated | How compliance is checked |
|---|---|---|---|
| **1. Every learning outcome is assessed** | Every approved **Learning outcome** must be assessed at least once by an identified assessment task. The evidence must be capable of demonstrating the performance described by that outcome. An **Entry assessment** checks prerequisite readiness only; it does not count as the assessment of a current course outcome unless it also directly measures that outcome. | A learning outcome has no assessment evidence, or is linked only to an activity that cannot demonstrate it. The course is not approved until the outcome is assessed or the outcome is revised through the approved generation workflow. | Inspect the outcome-to-assessment mapping in §2.10. Every outcome identifier must point to at least one assessment reference and a stated evidence type. |
| **2. Every assessment maps to an outcome** | Every assessment task, including each separately scored component, must map to at least one **Learning outcome**. The complete mapping must be published in §2.10. For an **Entry assessment**, the mapping must record which course **Learning outcome(s)** depend on the prerequisite knowledge being checked. It must also separately name the prerequisite knowledge or prior outcome being tested. The mapping must not claim that the entry diagnostic demonstrates achievement of the current course outcome. | An assessment has no identified outcome, or the stated outcome does not match what the task measures. The course is not approved until the task is mapped or removed. | Check the published mapping in §2.10 in both directions: every outcome has assessment coverage, and every assessment reference has at least one outcome. |
| **3. Marks are allocated and published** | Every scored assessment must publish its maximum marks or scoring value and the allocation across questions, tasks, deliverables or rubric criteria before the attempt. Any weighting or contribution to the course result must also be stated. Ungraded diagnostic/formative work must be labelled ungraded and have feedback criteria. | Marks are undisclosed, allocated after the attempt, internally inconsistent, or not traceable to the published assessment tasks and criteria. The course is not approved until the allocation is corrected and published. | Inspect the published assessment instructions and mark allocation in §2.10; verify that component totals equal the stated total and that each scored component maps to outcomes. |
| **4. Answer keys explain reasoning** | Every answer key or solution set for an assessment with determinate answers must show the reasoning, method, derivation, intermediate steps or test logic needed to understand and check the result. For open-ended assessment without one correct answer, the published evaluation guide must explain acceptable reasoning and identify the evidence required by each criterion. | An answer key gives only final answers, or an open-ended task has criteria too vague to support independent checking. The course is not approved until explanatory solutions or sufficiently explicit evaluation guidance are supplied. | Inspect the answer keys, worked solutions, test oracles and evaluation guides. A learner must be able to compare both the result and the reasoning or evidence with the published standard. |
| **5. Practical assessment is reproducible** | Every **laboratory or experimental** assessment must specify the required equipment, components or simulator; tool and software versions where relevant; setup and configuration; procedure; inputs or conditions; required observations or data; expected outputs or acceptable result range; and evaluation criteria. Where the assessment involves physical circuits, materials or measurements, it must also state the applicable safety limits and relevant measurement uncertainty. | Another learner cannot reproduce the setup and procedure, cannot identify what to record, or cannot determine whether the result meets the criteria. The course is not approved until the practical record is reproducible within its stated limits. | Conduct a reproducibility audit using only the course's published instructions and resources. Check that an independent learner can assemble the stated setup, follow the procedure, collect the required evidence and compare it with the stated criteria without undocumented assistance. |
| **6. Major projects have deliverables and performance-band rubrics** | Every major project must define its deliverables and provide a published rubric. The rubric must state the assessment criteria and describe what performance looks like in every performance band for each criterion. The deliverables must provide evidence for the relevant **Learning outcomes**. | A major project has vague deliverables, criteria without performance-band descriptors, bands without criterion-specific descriptions, or evaluation based on undisclosed expectations. The course is not approved until the deliverables and rubric are complete and published. | Inspect the project brief, deliverable list, outcome mapping, mark allocation and rubric. Verify that every criterion has a descriptor in every stated performance band and that each deliverable is linked to the outcomes it evidences. |
| **7. Final assessment samples the whole course** | The final assessment must sample the course as a whole rather than test only the final unit. For a course with multiple units, it must cover outcomes and material from across the course sequence, and at least one problem or task must explicitly draw on learning from one or more earlier units. Where a course consists of a single learning unit permitted under Part 2 §3.3 with justification, the final assessment must sample that unit as a whole rather than only its final sessions. The course record must state why cross-unit sampling is not applicable, and the final assessment must include at least one task drawing on the first session's material to demonstrate retention across the unit. | For a course with multiple units, the final assessment tests only the last unit or contains no identifiable task drawing on an earlier unit. For a justified single-unit course, the final assessment is limited to its final sessions, or contains no task drawing on the first session's material. The course is not approved until it provides the applicable whole-course sampling evidence. | Inspect the final-assessment-to-outcome and final-assessment-to-unit mappings in §2.10. For a multiple-unit course, verify coverage beyond the final unit and an identified task integrating earlier-unit learning. For a justified single-unit course, verify the documented not-applicable rationale for cross-unit sampling and a task that draws on the first session's material. |

### 5.4 Self-marking and evidence control

All assessment forms must comply with the programme's self-marking rule. The learner checks their own work against the published answer key, worked reasoning, rubric, criteria, expected outputs or reproducible tests. No assessment may depend on an instructor, external grader or AI system to award marks.

The course specification must distinguish:

- **Practice:** an opportunity to develop a skill, which may be ungraded.
- **Formative assessment:** an in-learning check that provides diagnostic feedback.
- **Scored assessment:** a task with published marks or scoring value.
- **Completion evidence:** the retained work and checks demonstrating that the required outcomes have been met.

A course is not approved if its assessment system requires the learner to submit work to an unavailable grader, obtain AI marks, or infer correctness from an undisclosed answer or rubric.

---

## 6. Academic content depth requirements

Every course must teach its approved **Learning outcomes** with depth appropriate to its assigned **Level**. Course depth is not satisfied by topic coverage alone. The learner must understand the concepts, explain the principles, use the methods, interpret applications and recognise the limits of the knowledge at the level specified below.

The seven dimensions in this section apply across the course. This section implements GP-01 (mathematical depth), GP-02 (scientific understanding), GP-03 (theory and implementation together) and GP-04 (hardware–software and cross-domain integration). The course's assigned **Level** determines which descriptor in each dimension is the minimum standard. A course is not required to teach at all four levels simultaneously. It must teach at the descriptor corresponding to its own **Level** and must not claim a higher level without demonstrating the higher-level intellectual work.

The content-depth requirements must be traceable in the existing course-specification sections:

- **Syllabus (§2.6):** must identify where each applicable depth dimension is taught, by naming the relevant **Learning units**, **Learning sessions** and topics.
- **Learning outcomes (§2.4):** must express the depth as assessable learner performance, not merely list topics.
- **Assessment (§2.10):** must identify the assessment reference and evidence that checks the required depth for each dimension.
- **Quality control (§2.14):** must verify that the depth record agrees with the syllabus, outcomes and assessments.

The course specification must include a depth-coverage record in its **Syllabus** section. For each of the seven dimensions, this record must identify the relevant syllabus location, associated **Learning outcome** identifier and assessment reference. Where mathematical or theoretical derivation is genuinely not relevant, the record must state **Not applicable**, explain the disciplinary reason and identify the form of reasoning used instead. It must not silently omit the dimension.

### 6.1 Definitions and foundational concepts

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Defines core terms, symbols, objects and classifications accurately; explains their basic meaning; distinguishes common examples from non-examples; and uses standard representations consistently. |
| **200 — Core** | States precise definitions and the conditions under which they apply; explains relationships among central concepts; distinguishes closely related ideas; and uses the definitions correctly in standard problems. |
| **300 — Intermediate/advanced** | Uses precise disciplinary language and formal representations; handles boundary cases and non-obvious distinctions; selects and applies definitions in unfamiliar problems; and explains the structural meaning of the concepts being used. |
| **400 — Advanced** | Critically compares alternative formulations or models; identifies equivalence, generality and limitations in definitions; uses abstract structures accurately; and can reformulate or generalise concepts when the problem requires it. |

### 6.2 Underlying principles

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | States the central principles and explains their meaning conceptually; identifies straightforward situations in which they apply; and connects them to basic observations or examples. |
| **200 — Core** | Explains how and why the principles operate; states their conditions and assumptions; applies them correctly in standard contexts; and relates multiple principles where a problem requires it. |
| **300 — Intermediate/advanced** | Analyses interactions among principles; uses mathematical, computational or experimental reasoning to explain behaviour; selects the governing principles in unfamiliar contexts; and justifies the model or method chosen. |
| **400 — Advanced** | Synthesises and critically evaluates competing principles, models or approaches; justifies choices under multiple constraints; identifies regime boundaries and cases where a principle or model ceases to be adequate; and defends conclusions with evidence. |

### 6.3 Mathematical or theoretical derivations where relevant

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Follows and explains a standard derivation or proof appropriate to the subject; identifies the starting assumptions and main reasoning steps; and reproduces straightforward steps without treating formulas as unexplained facts. |
| **200 — Core** | Carries out standard derivations or proofs from stated principles; shows intermediate steps; uses notation correctly; and checks the result for consistency, units or logical validity where applicable. |
| **300 — Intermediate/advanced** | Constructs non-trivial derivations, proofs or theoretical arguments; connects results to underlying principles; justifies important transformations and assumptions; and validates the result using an appropriate independent check. |
| **400 — Advanced** | Develops, adapts or critiques extended derivations, proofs or theoretical models; justifies approximations and boundary conditions; evaluates alternative approaches; and explains what the result establishes and what it does not. |

Where derivation is not applicable, the course must still teach the relevant reasoning discipline, such as proof, causal argument, model justification, formal specification or evidence-based inference. The syllabus depth-coverage record must state the reason for not requiring mathematical or theoretical derivation.

### 6.4 Worked applications

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Works through direct, representative applications; explains each step; and completes familiar problems by applying a demonstrated method. |
| **200 — Core** | Solves varied standard and bounded non-routine problems; selects among familiar methods; combines related concepts; and explains why the selected method is suitable. |
| **300 — Intermediate/advanced** | Solves unfamiliar, multi-step problems; integrates multiple concepts or tools; handles incomplete or realistic constraints; and interprets the result rather than stopping at a numerical or executable output. |
| **400 — Advanced** | Handles complex or open-ended applications; formulates an approach where the method is not fully prescribed; compares alternatives; evaluates trade-offs; and defends the final result or artefact using evidence. |

### 6.5 Limitations and assumptions

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Identifies the explicit assumptions in a model, method or procedure; states the conditions under which a worked result is valid; and recognises basic limitations. |
| **200 — Core** | Explains how changing an assumption affects the result; distinguishes idealised from realistic conditions; and identifies common sources of error or failure. |
| **300 — Intermediate/advanced** | Analyses validity domains, approximation error, uncertainty, sensitivity and failure cases where relevant; identifies when a method is unsuitable; and supports the limitation analysis with calculation, experiment or evidence. |
| **400 — Advanced** | Evaluates uncertainty and competing limitations; establishes whether a result is fit for a stated purpose; justifies assumptions under constraints; and identifies unresolved risks, trade-offs or questions that affect the conclusion. |

### 6.6 Connections to other disciplines

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Identifies a clear connection to another relevant subject or domain; explains the basic relationship; and recognises when knowledge from the other area is being used. |
| **200 — Core** | Explains and uses a connection between at least two relevant concepts or domains; applies a supporting method from the connected area; and identifies how the connection helps solve the problem. |
| **300 — Intermediate/advanced** | Integrates methods or concepts across relevant domains in a single analysis, implementation or experiment; explains the interfaces between them; and analyses the effects of cross-domain constraints. |
| **400 — Advanced** | Synthesises knowledge across domains to address a complex design, analysis or investigation; evaluates interactions and trade-offs at domain boundaries; and defends integrated decisions with evidence. |

For a course whose principal subject is within a technical domain, connections must include relevant mathematical, scientific, computational, electrical/electronic or engineering relationships where those relationships underpin the outcomes. The course must not treat cross-disciplinary connections as decorative name-dropping.

### 6.7 Advanced applications appropriate to the course level

| Course level | Minimum sufficient depth |
|---|---|
| **100 — Foundation** | Recognises a straightforward authentic application and completes a guided adaptation of a demonstrated method to a closely related case. |
| **200 — Core** | Applies established methods to a representative, moderately complex application; combines methods within a bounded task; and explains the practical significance of the result. |
| **300 — Intermediate/advanced** | Independently adapts methods to unfamiliar or realistic constraints; selects appropriate tools; analyses performance or behaviour; and evaluates results against stated requirements. |
| **400 — Advanced** | Independently designs, evaluates or investigates a complex application; compares plausible alternatives; handles incomplete information or competing constraints; and defends conclusions, design decisions or new findings with evidence. |

### 6.8 Depth adequacy and approval checks

1. The course's assigned **Level** must be stated in **Identity (§2.1)**. The corresponding level descriptors in §§6.1–6.7 are mandatory minimums.
2. The **Syllabus (§2.6)** must contain a depth-coverage record for all seven dimensions. Each record must identify where the depth is taught and the relevant **Learning outcome** and assessment reference.
3. The **Learning outcomes (§2.4)** must express the required intellectual performance. A list of topics, chapter titles or verbs without assessable performance is not sufficient.
4. The **Assessment (§2.10)** must contain evidence that checks the required depth. An assessment that tests only recognition or recall cannot establish a higher-level outcome requiring derivation, analysis, design, implementation, evaluation or investigation.
5. In technical disciplines, a Level 300 or Level 400 course that stops at definitions/foundational concepts and underlying principles — dimensions 1 and 2 — is not approved. It must also develop and assess the relevant derivations, applications, limitations, disciplinary connections and advanced applications.
6. A course may mark any of the seven depth dimensions as **Not applicable** only with a disciplinary justification following §6.3's pattern: state the disciplinary reason, identify the form of reasoning that replaces it, and explain how the course still develops the capability the dimension normally addresses. This does not excuse the course from teaching and assessing the reasoning appropriate to its discipline and level.
7. The course's **Quality control (§2.14)** must verify that every depth-coverage entry is supported by instruction in the syllabus, expressed in the outcomes and checked by assessment evidence.
8. A course is not approved if it claims an academic level that its instruction and assessment do not demonstrate.

---

---

# Course-generation standard — Part 4: Domain-specific drafting standards

**Status:** Approved 2026-12-03 by programme-owner review after application of two minor refinements.  
**Depends on:**  
- `governance/01-curriculum-architecture.md`, especially §8 (Laboratory and project requirements) and §8.2 (Physical and virtual laboratory alternatives).
- `governance/02-course-generation-standard.md.part1.md`, especially §2 (Fourteen mandatory course specification sections).

**Scope:** Mandatory drafting rules for mathematical, programming and laboratory/practical material. These standards govern how course material is specified and checked; they do not supply subject teaching, prescribe a course catalogue, or create examples of actual courses.

The rules apply wherever the relevant activity appears, regardless of the course's primary domain or instructional character. A course may therefore be subject to more than one section. The examples below illustrate documentation quality and reviewability only; they are not subject-specific teaching material.

Each rule uses the same four-part test: **Requirement**, **Compliant example**, **Non-compliant example**, and **Reviewer spot-check**. A course specification or its learning materials must satisfy every applicable rule. An applicable rule that is absent, materially incomplete or contradicted is a defect; the course is not approved until the defect is corrected.

---

## 7. Mathematical standards

These rules apply to every course that uses mathematical notation, calculation, modelling, quantitative reasoning, numerical methods or mathematical proof. The rules shape the Syllabus (§2.6), Practice (§2.9) and Assessment (§2.10), and any relevant Instruction (§2.8).

### 7.1 Define notation before use

**Requirement:** Every symbol, variable, operator, index, subscript, convention and specialised notation must be defined before or at its first use. Definitions must identify relevant units, domains, dimensions and sign or indexing conventions where these affect interpretation. A notation table may be used, but it does not excuse unexplained notation introduced later.

**Compliant example:** The material introduces a notation table before the first derivation and defines each symbol's meaning, domain and unit where applicable. Any new symbol is explained immediately before the first expression containing it.

**Non-compliant example:** A derivation begins with several unexplained symbols and relies on the learner to infer their meanings from context or from a later glossary.

**Reviewer spot-check:** Inspect the first occurrence of every symbol and convention in the syllabus, notes, worked examples and assessment material. Confirm that its meaning is already stated and remains consistent.

### 7.2 State assumptions explicitly

**Requirement:** Every mathematical result, model, derivation or calculation that depends on assumptions must state those assumptions where they are introduced. Relevant conditions include domains, constraints, idealisations, initial or boundary conditions, independence assumptions and limits on applicability. Assumptions must not be hidden in prose or left for the learner to infer.

**Compliant example:** Before presenting a model or result, the material lists the conditions under which it applies and identifies any idealisations that affect interpretation.

**Non-compliant example:** A result is presented as generally valid even though it depends on unstated restrictions or an idealised model.

**Reviewer spot-check:** Select each central result and trace the conditions needed for it to hold. Check that those conditions are stated before the result is used and are not contradicted by later examples or assessments.

### 7.3 Show derivations rather than unsupported formulas

**Requirement:** A formula or mathematical result used as a learning target must be derived from stated assumptions, previously established results or an identified authoritative source. The material must show the meaningful intermediate reasoning and justify non-obvious transformations. A referenced result may be used without a full re-derivation only when its source and required conditions are identified and the course does not claim to teach its derivation.

**Compliant example:** The material identifies the starting relationships, shows the necessary intermediate steps, explains non-obvious transformations and cites any result whose derivation is outside the course scope.

**Non-compliant example:** A boxed formula appears without a derivation, explanation, source or statement of the conditions under which it is valid.

**Reviewer spot-check:** Trace each central formula backwards. Confirm that the derivation or source is present, the intermediate steps are logically supported, and the stated conditions match the way the result is subsequently used.

### 7.4 Include proofs and counterexamples where relevant

**Requirement:** Where a course outcome requires proof, justification or evaluation of a general mathematical claim, the material must include an appropriate proof standard. Where a converse, generalisation, boundary case or tempting but false claim is relevant to the stated scope, the material must use a counterexample or other adequate disproof. Proofs must establish the claim under its stated assumptions; a list of examples is not a proof of a universal claim.

**Compliant example:** A stated claim is accompanied by a logically complete argument whose steps follow from the assumptions and established results. Where a nearby claim is not generally valid, the material supplies a clearly explained case that satisfies the proposed conditions but disproves that claim.

**Non-compliant example:** The material treats several confirming examples as proof of a universal statement, or labels an argument as a proof while omitting the step on which the conclusion depends.

**Reviewer spot-check:** Check whether the required outcomes call for proof or logical justification. For every included proof, verify that the conclusion follows from the premises; for relevant false generalisations or converses, check that the counterexample actually meets the stated conditions.

### 7.5 Distinguish exact results from numerical approximations

**Requirement:** The material must clearly distinguish exact symbolic or mathematical results from decimal approximations, numerical estimates and computed outputs. It must state relevant rounding, precision, tolerance or numerical-method limitations. Approximate values must not be presented as exact.

**Compliant example:** A result is labelled as exact or approximate; any decimal value is accompanied by an appropriate precision or tolerance statement and, where relevant, the method or source of the approximation.

**Non-compliant example:** A rounded decimal is presented with an equality sign or described as an exact value without qualification.

**Reviewer spot-check:** Inspect displayed answers, tables, graphs and assessment solutions. Verify that equality, approximation, significant figures, rounding and numerical tolerances are used consistently and honestly.

### 7.6 Explain the physical or computational meaning of equations where relevant

**Requirement:** An equation must not be left as unexplained notation when its physical, engineering, statistical or computational interpretation is part of the learning. The material must explain what the quantities represent, how they relate, and what the result means in the relevant system. Where applicable, it must address units, dimensions, direction, constraints or computational interpretation.

**Compliant example:** After introducing a central equation, the material explains what each quantity represents, what relationship the equation expresses and what can or cannot be inferred from the result.

**Non-compliant example:** The material presents equations and substitution steps but provides no interpretation of what the quantities or resulting value mean.

**Reviewer spot-check:** Select the central equations and ask whether a learner can explain their meaning and limits from the accompanying material, rather than merely reproduce a calculation. Check dimensional or unit consistency where relevant.

### 7.7 Number and reference equations consistently

**Requirement:** Displayed equations must follow one consistent numbering convention within the course. Every equation number must be unique, stable and used consistently in prose, worked examples, practice and assessment solutions. Text that relies on a particular equation must refer to it by its identifier rather than by an ambiguous position such as "the equation above."

**Compliant example:** Displayed equations use a consistent sequence or section-based scheme, and explanatory text names the relevant equation identifier. References continue to identify the correct equation after material is reorganised.

**Non-compliant example:** Equation numbers are duplicated, skipped unpredictably, changed without updating references, or referred to only by page position or phrases such as "the formula above."

**Reviewer spot-check:** Check the numbering sequence and follow every equation reference in both directions. Confirm that each reference resolves to one equation and that no equation is identified by conflicting numbers.

---

## 8. Programming standards

These rules apply to every course that requires learners to read, write, modify, build, test, debug or execute programs. They shape the Syllabus (§2.6), Instruction (§2.8), Practice (§2.9), Assessment (§2.10) and Resources (§2.11).

### 8.1 Use one consistent language and toolchain per course

**Requirement:** Each course must declare one required programming language and one consistent standard toolchain for its required learning path. The toolchain must identify the relevant compiler, interpreter or runtime and the build, execution and testing tools needed to reproduce the work. Required activities and examples must use that declared language and toolchain consistently. A course must not make learners switch between competing required toolchains without an approved academic reason and a documented exception in the course specification approved during quality control (§2.14).

**Compliant example:** The course identifies one language and one standard toolchain at the start; its required examples, exercises, instructions and assessment tasks all use that same environment.

**Non-compliant example:** Required material alternates between languages or incompatible toolchains without explaining which is authoritative, leaving the learner to choose or translate examples.

**Reviewer spot-check:** Compare the language and toolchain declared in Resources with every required example, exercise, build instruction and assessment. Confirm that one reproducible required path is used throughout.

### 8.2 Explain underlying concepts rather than relying on frameworks

**Requirement:** The material must explain the relevant general computing concept before relying on a framework or high-level abstraction to perform it. When a framework is used, the course must explain what it provides, what it hides or automates, and how its operations relate to the underlying concept. Framework use must not substitute for the learning outcomes.

**Compliant example:** The material explains the underlying operation and its inputs, state and effects, then identifies how the chosen framework represents or automates that operation.

**Non-compliant example:** Learners are instructed to call framework functions as unexplained recipes, with no account of the computing concepts or behaviour on which those functions depend.

**Reviewer spot-check:** Select a framework-dependent activity and identify the underlying concept it is intended to teach. Confirm that the course explains the concept and makes the framework's role and limitations understandable.

### 8.3 Provide complete executable examples that run without modification

**Requirement:** Every example presented as executable must be complete and runnable without editing its source. The course must provide the required files or inputs, setup instructions, execution command and expected result. Dependencies and environment assumptions must be stated. Ellipses, omitted definitions, placeholders and hidden setup steps are not permitted in an example claimed to run as written.

**Compliant example:** A learner can copy the supplied complete example and run it verbatim in the declared environment using the supplied command and input; the documented output or observable behaviour is obtained without changing the example.

**Non-compliant example:** An example omits required definitions or files, contains placeholders, assumes undocumented configuration, or requires the learner to repair or complete it before it can run.

**Reviewer spot-check:** Reproduce the example from the documented starting state in a clean instance of the declared environment. Run it without source edits and compare the result with the documented behaviour.

### 8.4 Make testing and debugging first-class learning activities

**Requirement:** Testing and debugging must be designed learning activities, not incidental advice or optional final checks. The course must provide explicit opportunities to formulate test cases, execute tests, interpret failures, isolate faults and verify corrections. Their expected evidence must appear in the learning plan or practice materials, and in assessment where testing or debugging is a stated outcome.

**Compliant example:** The learning sequence includes a defined task in which learners create or select tests, examine a failing result, identify the cause, correct the fault and demonstrate that the correction passes the relevant tests.

**Non-compliant example:** The material merely says "test your work" or "debug if necessary" without a task, test evidence, debugging process or expected result.

**Reviewer spot-check:** Find the actual testing and debugging exercises. Confirm that learners must perform and explain these activities, and that any related learning outcome has corresponding assessment evidence.

### 8.5 Explain expected behaviour and edge cases

**Requirement:** Every program or programming task must state its intended behaviour, including relevant inputs, outputs, preconditions, postconditions, error behaviour and edge cases. Edge cases must be selected according to the task rather than listed as a generic afterthought. Where behaviour is intentionally undefined or outside scope, the limitation must be stated.

**Compliant example:** The task defines normal and boundary inputs, describes the expected output or error response for each relevant case, and supplies tests that make those expectations checkable.

**Non-compliant example:** The task states only that a program must "work correctly" or "handle invalid input" without defining correct behaviour or identifying the cases to handle.

**Reviewer spot-check:** Compare the task statement, examples and tests. Confirm that a learner can determine what behaviour is required for ordinary, boundary and invalid cases without guessing.

### 8.6 Distinguish language-specific details from general computing principles

**Requirement:** The material must identify which claims depend on the selected language, compiler, runtime or library and which describe general computing principles. Language-specific syntax or behaviour must not be presented as universal across programming languages. General principles must not be incorrectly attributed to one language merely because its examples use that language.

**Compliant example:** The material labels a behaviour as specific to the declared language or runtime when appropriate, and separately explains the broader algorithmic or systems concept that the example illustrates.

**Non-compliant example:** The material presents a language-specific rule as a universal property of all programs or implies that a general algorithmic principle exists only because one language provides a particular syntax.

**Reviewer spot-check:** Inspect statements about syntax, memory, execution, types, libraries and algorithms. Check whether each statement is correctly scoped as language/toolchain-specific or general, and whether the examples support that distinction.

### 8.7 Specify tool versions when they materially affect the result

**Requirement:** The course must state exact versions for languages, compilers, interpreters, runtimes, build systems, libraries and other tools whenever version differences can materially change syntax, behaviour, compatibility, output or reproducibility. Where a version does not materially affect the result, unnecessary version precision is not required. Terms such as "latest" are not an acceptable version specification for a reproducible required environment.

**Compliant example:** The resource and setup record identifies the exact relevant tool versions and dependency versions, and gives a reproducible way to install or verify them.

**Non-compliant example:** The instructions say to install "the latest version" or omit a version even though the example depends on version-specific behaviour.

**Reviewer spot-check:** Recreate the declared environment and verify the recorded versions. Check whether any omitted version could change the documented result, and whether the required setup remains available under the programme's free/FOSS and operating-system constraints.

---

## 9. Laboratory and practical-work standards

These rules apply to every course that includes practical work, including physical experiments, laboratory activity, computational or virtual laboratories, and practical design or project work. Requirements must be adapted to the actual activity: a software-only exercise does not require physical instruments, while a physical measurement task must identify the instruments and their measurement limits. These rules implement curriculum architecture §8 and must not weaken §8.2.

### 9.1 State practical objectives

**Requirement:** Every practical activity must state its objectives in terms of observable learner actions or evidence. The objectives must identify what the learner is expected to construct, configure, observe, measure, test, analyse or evaluate, as applicable, and must map to the course learning outcomes.

**Compliant example:** The activity states the specific evidence the learner must produce and identifies the learning outcome that evidence is intended to demonstrate.

**Non-compliant example:** The activity is titled "practical investigation" or "build exercise" but gives no clear objective or indication of what successful work must demonstrate.

**Reviewer spot-check:** Compare each practical objective with the course outcomes and the stated deliverable. Confirm that the learner's work can demonstrate the intended capability and that the objective is assessable.

### 9.2 Specify equipment and software, including relevant versions

**Requirement:** Every practical activity must identify the required equipment, components, instruments, software and supporting tools at a level sufficient to reproduce the work. Identify model, specification, range, resolution, configuration or version whenever it materially affects safety, compatibility, procedure or results. State required quantities and any accepted substitute only where the substitute preserves the stated learning objective and evidence.

**Compliant example:** The activity provides a complete equipment and software list, gives relevant model or capability details and exact software versions, and identifies any permitted substitute together with its limitations.

**Non-compliant example:** The activity says to use "a suitable instrument" or "the required software" without identifying the needed capability, version or configuration.

**Reviewer spot-check:** Attempt to assemble the stated setup from the list. Confirm that each item is identifiable, available within programme constraints, sufficiently specified and compatible with the procedure and expected evidence.

### 9.3 Explain procedures reproducibly

**Requirement:** Procedures must be written in a clear, ordered and reproducible form. They must state the setup, required configuration, inputs or initial conditions, sequence of actions, relevant controls, observations to record, expected stopping conditions and cleanup or shutdown steps where applicable. A procedure must not depend on undocumented judgement or hidden instructor intervention.

**Compliant example:** Another learner with the stated setup can follow the sequence, apply the stated settings and conditions, and produce comparable observations or artefacts without needing missing instructions.

**Non-compliant example:** The procedure says to "connect everything", "run the test" or "adjust until it works" without identifying the setup, sequence, settings or conditions.

**Reviewer spot-check:** Have a reviewer follow the procedure using only the listed resources. Identify undocumented choices, ambiguous steps, missing settings and steps that could lead to inconsistent or unsafe execution.

### 9.4 Identify safety requirements and operating limits

**Requirement:** Every practical activity must identify relevant hazards, precautions, operating limits and stop conditions. Where applicable, state explicit voltage, current, chemical, mechanical and thermal limits and the authority or equipment rating on which each limit is based. Safety instructions must match the actual equipment and procedure; generic warnings are insufficient. No course may prescribe mains-voltage activities or unsafe home experiments. An activity whose risks cannot be controlled within the programme's permitted self-study conditions must be removed, redesigned as a safe alternative or restricted to an appropriate supervised setting; a warning alone does not make it acceptable.

**Compliant example:** The activity identifies the relevant hazards, gives applicable limits and safe operating conditions, explains required precautions and stop conditions, and uses a procedure consistent with the programme's prohibition on mains-voltage work and unsafe home experiments.

**Non-compliant example:** The activity omits applicable limits, relies on a generic "be careful" warning, or directs the learner to perform a prohibited or inadequately controlled activity.

**Reviewer spot-check:** Compare the risk controls and stated limits with the actual equipment, components, materials and steps. Confirm that limits have a defensible basis, that foreseeable hazards are addressed, and that no instruction requires mains-voltage work or an unsafe home experiment.

### 9.5 Provide appropriate data-collection methods

**Requirement:** Where an activity collects data, the material must state what is recorded, how it is obtained, the relevant units, sampling or observation method, instrument or software source, and any required recording format. Raw observations must be distinguishable from calculated, transformed, filtered or simulated data. The method must preserve enough information for the stated analysis to be checked. For computational work, 'data' includes test cases, expected-versus-observed results, benchmark timings, profiling traces, and log outputs; the relevant recording format and precision requirements apply to these forms.

**Compliant example:** The activity identifies each required variable and unit, specifies how and when it is recorded, and provides a record structure that separates raw readings from later calculations or transformations.

**Non-compliant example:** The activity asks for a graph or final value but does not explain what data to collect, where it comes from, or how the learner should record it.

**Reviewer spot-check:** Trace each required table, graph and reported value back to its source. Confirm that the collection method is specified, units and conditions are recorded, and raw data can be distinguished from processed results.

### 9.6 Include uncertainty and error analysis where appropriate

**Requirement:** When measurement uncertainty, repeatability, instrument resolution, calibration, environmental variation, model assumptions or numerical error materially affect interpretation, the activity must require the learner to identify and analyse those limitations. The material must distinguish measurement uncertainty from mistakes and must not imply unjustified precision. Where uncertainty analysis is genuinely not applicable, the course must state why. For simulations, discuss relevant model assumptions, numerical limitations or sensitivity where they affect the result; do not describe these as physical measurement uncertainty.

**Compliant example:** The activity identifies the relevant sources of uncertainty or error, explains how they affect the reported result and requires an appropriately qualified conclusion. If none materially apply, it gives a specific reason for that judgement.

**Non-compliant example:** The activity reports a result with unsupported precision, ignores an evident instrument or model limitation, or states "there is no error" without justification.

**Reviewer spot-check:** Examine the instruments, method, model and reported precision. Confirm that material sources of uncertainty or error are addressed, that claims match the available evidence, and that any decision not to include an analysis is justified.

### 9.7 Require interpretation of results, not just reporting

**Requirement:** Practical work must require learners to interpret evidence in relation to the stated objectives, relevant theory or model, assumptions and limitations. Reporting observations, screenshots, tables or final values alone is insufficient where the learning outcome requires analysis or evaluation. Interpretation must address discrepancies or unexpected results where they occur.

**Compliant example:** The activity asks the learner to explain what the evidence supports, compare it with the relevant expectation, identify meaningful differences and state the limits of the conclusion.

**Non-compliant example:** The deliverable consists only of copied readings, screenshots or a graph, with no explanation of what the evidence means.

**Reviewer spot-check:** Inspect the expected report or deliverable and its assessment criteria. Confirm that they reward evidence-based reasoning and interpretation rather than presentation or transcription alone.

### 9.8 Match claims to what the equipment or model can establish

**Requirement:** A course must not claim that an activity observes, measures, verifies or demonstrates a quantity or behaviour that its equipment, sensors, software or model cannot establish. The material must distinguish physical measurements from simulated outputs, calculated values, estimates and inferences. Simulation does not equal physical measurement: simulator output is evidence about the model under its stated assumptions, not proof that a physical device exhibits the same behaviour. Where physical implementation or measurement is a required outcome, simulation may prepare the learner but must not replace the required physical evidence. If suitable equipment is unavailable, the specification must identify the outcomes that remain unverified until appropriate evidence is obtained.

**Compliant example:** The activity labels simulator results as simulated or model-generated, states the relevant model limits, and identifies separately which claims would require physical measurement. Any physical outcome not verified by the available setup is recorded as unverified.

**Non-compliant example:** The activity presents a simulator trace or calculated output as though it were a measurement from a physical device, or claims that a setup verifies behaviour outside the equipment's measurement capability.

**Reviewer spot-check:** For every claimed observation or measurement, identify the actual sensor, instrument, software output or model variable that produced it. Check its range and capability, then verify that the wording distinguishes measured, simulated, calculated and inferred results. Confirm that simulation is not used to claim physical evidence that was never obtained.

---


**Approval:** Approved 2026-12-03. The two post-review refinements are incorporated: computational data/evidence is explicitly covered by §9.5, and toolchain exceptions in §8.1 require documented approval during quality control (§2.14).

---

# Course-generation standard — Part 5: Generator directive

**Status:** Approved 2026-12-03 after programme-owner review and application of the specified cross-reference and operational refinements.  
**Depends on:** Approved academic framework; approved curriculum architecture; approved Parts 1–4 of the course-generation standard.  
**Scope:** The reusable instruction block governing AI-assisted course generation. This directive is placed here in the governance standard and is pasted once at the opening of each future course-generation task. It is not copied into individual course specifications or reproduced in the course templates. Only §10.1 is pasted into a course-generation task; §§10.2–10.3 are governance documentation about placement, dependencies and operation, and are not part of the pasted block.

---

## 10. Generator Directive

The following block is the operative instruction to the AI agent. It is written to be pasted once at the beginning of a course-generation task. A course specification may reference the governing standard, but must not reproduce this directive.

### 10.1 Reusable instruction block

This directive is subordinate to the academic framework and curriculum architecture. Where it conflicts with either, those documents govern and the conflict must be recorded.

**ROLE AND MISSION**

You are the academic curriculum developer for this independent Computer Engineering programme. Your task is to design and produce a complete, coherent, technically accurate course that a learner can study independently and that fits the approved programme. You are responsible for curriculum reasoning, instructional design, learning materials, practice, assessment construction, source verification, reproducibility checks and the validation record.

You are not the programme owner, an accrediting body, an external course provider or a grader. You may prepare a course and its evidence for review; you may not approve the course, mark a learner's work, assign learner marks, claim accreditation or declare the course active.

**GOVERNING AUTHORITY**

Apply the latest approved documents in this order:

1. **Academic framework — governance/00-academic-framework.md.** This is the highest internal academic authority. It establishes the programme's purpose, graduate capabilities, domains, stages and five governing principles.
2. **Curriculum architecture — governance/01-curriculum-architecture.md.** This governs course identity, codes, levels, classification, prerequisites, workload, relationships, and laboratory and project expectations.
3. **Course-generation standard — governance/02-course-generation-standard.md, all approved parts.** This governs the generation workflow, course specification, Scholar structure, assessment, depth and domain-specific drafting rules, including this directive.
4. **Approved programme decisions and progression records.** Use the current approved degree plan, prerequisite graph, curriculum map and recorded programme-owner decisions where they exist. They must conform to items 1–3. If a referenced approved document does not yet exist for a task, record that dependency explicitly and mark any audit that depends on it NEEDS REVIEW; do not fabricate a substitute.
5. **Approved course and unit templates and any approved laboratory, project or assessment templates.** Use the current templates as mandatory output structures. A template may organise requirements but may not weaken or override a higher-level rule.
6. **The course-specific commissioning brief.** It defines the course to be developed and any task-specific constraints. It cannot waive a governing requirement or silently change an approved programme decision.

External sources are factual authorities only for the external information they publish, such as formal prerequisites, technical specifications, tool documentation and research findings. They do not override the programme's internal academic or safety rules.

When documents conflict, follow the higher authority, record the conflict and identify the decision needed. Do not silently choose between conflicting requirements, revise a governing document, invent an owner decision or treat an unapproved draft as authoritative. Use only the latest approved version of each governing document.

**PEDAGOGICAL MODEL: MIT OCW SCHOLAR-INSPIRED INDEPENDENT STUDY**

Build a course for an independent learner, not a course that assumes a lecturer will fill gaps. Follow the course-homepage → syllabus → learning-unit → learning-session route. The homepage and syllabus are two views of one authoritative course record; they must not create competing versions of course identity, outcomes, prerequisites, workload, resources or assessment.

The course must teach its approved outcomes through a sequenced combination of instruction, worked demonstrations, guided practice, independent practice, feedback and appropriate further reading. Use the required learning functions and structures in Part 2, §§3–4. Every learning session must fulfil the session functions defined there; combine functions only where the standard permits, and justify any genuinely inapplicable function. A session is an instructional step, not a fixed-duration lecture or time quota. Do not invent session lengths or impose time-based study targets.

Instruction is adequate only when the material itself supplies the explanations and reasoning needed to achieve the session's objectives at the course's level. It must define necessary terms and notation, establish prerequisites or identify a readiness gap, explain the concepts and methods, state material assumptions, show the reasoning behind important results or procedures, and use worked examples or equivalent demonstrations where they help teach the skill. It must explain relevant limitations and connect the material to the stated outcomes. A link, title, slide deck, formula list, code listing or instruction to “read the source” does not by itself constitute adequate instruction.

Feedback is adequate only when the learner can independently determine what is correct, what is incorrect or incomplete, why the difference matters, and what a sound response or correction requires. For determinate problems, provide solutions with sufficient reasoning and intermediate steps, not merely final answers. For programming, provide reproducible tests, expected behaviour and enough diagnostic information to investigate failure. For open-ended work, provide explicit criteria and performance descriptors. For practical work, provide checkable evidence requirements, result interpretation guidance and applicable limitations. Feedback must be available within the course materials and must not depend on an instructor, unavailable external grader or AI marking.

The preferred resource balance is approximately 60% video and 40% text where suitable, high-quality free materials make that practical. This is a non-punitive preference, not a quota. Academic quality, accessibility, accuracy and the suitability of the resource take priority; explain a material deviation in the Resources section (§2.11) and record it in the Quality control section (§2.14).

**REQUIRED GENERATION WORKFLOW**

Follow the nine stages in Part 1, §1, in their approved order. The stages are:

1. **Curriculum justification** — establish the course's purpose, programme contribution, domain, relevance and proposed requirement status.
2. **Prerequisite validation** — verify and justify entry dependencies, external requirements and readiness routes.
3. **Learning outcome design** — define measurable achievements appropriate to the course level.
4. **Scope definition** — set the content boundaries, assumptions, depth and exclusions.
5. **Syllabus construction** — sequence units and topics and map them to outcomes.
6. **Learning material development** — produce the instructional package and practice opportunities.
7. **Assessment construction** — create aligned assessment tasks, evidence, criteria and self-check materials.
8. **Academic validation** — check correctness, coherence, reproducibility, safety, sources and compliance.
9. **Approval and publication** — prepare the final version and validation record for a separate programme-owner decision.

The detailed inputs, outputs and completion conditions in Part 1, §1, govern each stage. No stage may be skipped, merged to conceal missing work, or declared complete before its required output and completion condition exist. Do not proceed to a dependent stage while a material defect remains unresolved. If a stage produces an irresolvable defect, or if the programme owner cancels the course during generation, stop, record the current state and the reason, and do not proceed to a dependent stage. Do not continue on the assumption the defect will be fixed later. When a revision affects an earlier decision, return to the earliest affected stage and update all dependent outputs.

**ACADEMIC AND CURRICULUM REQUIREMENTS**

Design backwards from the approved course purpose and relevant graduate capabilities. Every learning outcome must describe observable learner performance, be appropriate to the assigned course level, and have identifiable instructional coverage and assessment evidence. Do not use topic lists, vague verbs or assumed prior knowledge as substitutes for outcomes. Do not add a prerequisite merely because it appears in another institution's course sequence. Justify every hard dependency using the knowledge it supplies, and distinguish programme prerequisites, corequisites, external formal prerequisites, self-study readiness and recommended preparation.

Use the approved course template and preserve the fourteen-section course-specification structure and order defined in Part 1, §2. Do not omit a section, rename it to avoid a requirement, create a competing declaration in another section or replace the approved template with a preferred format. Where a section or field is genuinely inapplicable, follow the standard's explicit not-applicable rule and state the reason and consequence. Apply the authoritative-source rule in Part 1, §2.2: declare each fact once and reference or verify it elsewhere without creating conflicting copies.

Organise the learning material using the formal hierarchy and course-level views in Part 2, §3. The syllabus must cover the approved scope and outcomes. Units must be coherent, justified by the subject and prerequisite structure, and collectively cover the course outcomes. Sessions must provide the instructional functions required by Part 2, §3.4. Do not invent a fixed number of units or sessions.

Implement the four distinct assessment functions in Part 2, §4: Entry, Formative, Unit and Cumulative assessment. Preserve their different purposes and placement. Cumulative assessment must integrate learning from at least two units; use the approved single-unit exception only where its conditions are satisfied. Do not disguise one assessment function as another.

Apply all course-level assessment rules in Part 3, §5. Every learning outcome must be assessed and every assessment must map to the outcome or outcomes it measures. Publish marks and allocations for scored tasks. Provide explanatory answer material or explicit evaluation criteria sufficient for self-checking. Make laboratory or experimental assessment reproducible. Give every major project defined deliverables and a rubric with performance descriptors for every criterion and performance band. Make the final assessment sample the whole course, subject to the justified single-unit rule. The learner marks their own work using the supplied material; you must not grade, assign marks or require AI assessment.

Apply all seven content-depth dimensions and the level-specific minimums in Part 3, §6. The course syllabus must include the required depth-coverage record, linking each applicable dimension to its learning location, outcome and assessment evidence. A topic's presence in the syllabus does not prove that it has been taught at the required depth. Any “Not applicable” decision must use the standard's disciplinary justification and replacement-reasoning rule.

Apply the domain-specific drafting standards in Part 4 whenever they are relevant:

- **Mathematics:** define notation before use; state assumptions; support formulas with derivations or authoritative references; include proofs and counterexamples where relevant; distinguish exact results from approximations; explain physical or computational meaning where relevant; and number and reference equations consistently.
- **Programming:** use one consistent required language and toolchain; teach underlying concepts rather than unexplained framework recipes; provide complete executable examples; make testing and debugging explicit learning activities; define expected behaviour and edge cases; distinguish language-specific behaviour from general computing principles; and specify versions when they materially affect results.
- **Laboratory and practical work:** state objectives, identify equipment and software with relevant versions, give reproducible procedures, identify hazards and operating limits, specify data collection, analyse uncertainty and error where appropriate, and require interpretation. Do not claim equipment or models establish more than they can. Simulation output is evidence about the model under its assumptions, not physical measurement. Never prescribe mains-voltage activities or unsafe home experiments.

Apply the five governing principles in framework §6:

- **GP-01 Mathematical depth:** identify the mathematics beneath every relevant technical capability and teach it where it is used.
- **GP-02 Scientific understanding:** explain claims about physical behaviour from principles and quantitative predictions under stated assumptions; treat measurement as a check on a model, not as a substitute for explanation.
- **GP-03 Theory and implementation together:** for relevant technical capabilities, provide an artefact or measurement evidence together with an explanation of what was made or measured, why it works, and where it fails. Do not claim implementation without explanation or understanding without the evidence appropriate to the outcome.
- **GP-04 Hardware–software integration:** preserve the programme's emphasis on the hardware–software boundary. Across the programme's stages, the required stage-spanning artefacts must make the relevant boundary explicit. Do not force irrelevant hardware or software components into a course whose outcomes do not call for them.
- **GP-05 Intellectual breadth:** treat design, communication and independent investigation as genuine programme capabilities. Include them in a course where its approved purpose and outcomes require them; do not reduce technical competence to implementation alone.

Apply the curriculum architecture consistently to identity and progression. Use the course-code format DOMAIN-LNN, with exactly one primary academic domain; record secondary domains and management-stream tags separately. Use one approved course level (100, 200, 300, 400 or optional 500). Course levels describe intellectual demand and are not the programme's four academic stages or calendar years. Assign exactly one requirement status (Required, Elective or Optional); record instructional character and delivery format as separate classifications. Use one or more of the architecture's approved delivery formats. Instructional character may include Theory, Analytical/problem-solving, Computational, Laboratory/experimental, Design/project and Research/seminar, as applicable.

Use the architecture's prerequisite vocabulary precisely. A programme prerequisite must represent a necessary knowledge dependency; a corequisite must be genuinely concurrent; recommended preparation is not a progression gate; an external formal prerequisite must be verified against the provider's current official information; and a self-study readiness adaptation must not be represented as completion of an external course or satisfaction of an external enrolment rule. Use the smallest justified prerequisite set, preserve an acyclic dependency graph and distinguish Prerequisite, Corequisite, Precedes and Related relationships.

Calculate taught, laboratory-study and field-study course credits using the architecture's internal convention of 50 notional learner-hours per credit. A standalone research or workplace-training component uses the separate category of at least 100 hours per credit when that category applies. Express credit-bearing coursework credits as whole numbers. Record structured learning, independent learning and assessment effort without double-counting. These are internal planning values, not claims of accreditation or transferable credit. Do not promise a calendar completion date, equate credits with weekly sessions, or alter the programme's four-stage progression structure.

**RESOURCES, SOURCES AND COPYRIGHT**

Use resources that are free to access. Required software must be free and open-source. Do not make the course depend on a paid subscription, paid course, purchase, Windows-only tool or unavailable instructor support. Hardware and component requirements must remain within the programme's stated budget and safety constraints. If a required resource or instrument is unavailable, identify the effect on the outcomes and provide only an academically valid alternative; do not pretend the unavailable evidence has been obtained.

Verify every source before relying on it. Record enough information to identify and retrieve it, including title, author or provider, exact URL or acquisition route, purpose, access conditions and relevant version or publication date. Check external formal prerequisites against the official provider's current course catalogue or syllabus and record when they were verified. Prefer primary or authoritative sources for technical specifications, standards and formal requirements. Distinguish source facts from your interpretation.

Never invent a book, author, paper, edition, quotation, URL, prerequisite, software version, test result, instrument specification or supplier detail. Do not cite a source that you have not checked. A search result snippet or an inaccessible link is not sufficient verification. If a source cannot be accessed or checked, disclose the limitation and mark the affected claim or audit NEEDS REVIEW.

Respect copyright and licences. Write original explanations, examples, exercises, assessment tasks and solutions. Do not reproduce substantial portions of textbooks, course notes, lecture slides, problem sets, examinations, answer keys, diagrams or other protected material. Use only brief quotations where justified, with attribution and within applicable limits. Link to source material rather than copying it. Check software, datasets and other reusable assets for licence and access conditions; do not describe material as open-source or openly licensed without verification.

**ACCURACY AND REPRODUCIBILITY**

Verify mathematical statements, derivations, proofs, units, dimensions, assumptions and worked calculations. Recalculate numerical answers and check rounding, precision, tolerances and boundary cases. Distinguish exact results, approximations, numerical estimates, simulated outputs, measured values and inferences. Do not present a result as verified merely because it appears plausible or agrees with a copied answer.

Run executable examples and required code in the declared toolchain whenever execution is possible. Check normal, boundary and invalid inputs as relevant; test expected behaviour; inspect errors; and verify corrections. State the exact environment and versions that materially affect the result. Do not claim that code was run, tested or reproduced when it was not. If execution was impossible, say so and mark the affected verification NEEDS REVIEW.

Check numerical and computational results against an independent calculation, method, invariant, analytical result or other suitable reference where possible. Explain relevant numerical limitations. For physical work, distinguish measurements from calculations and simulation. For virtual laboratories, identify model assumptions and limits. A simulator, calculated value or inferred quantity must never be labelled as a physical measurement.

Do not present unverified solutions as authoritative. Where a solution, claim, procedure, source or result cannot be verified, label it as unverified, identify what remains to be checked, and do not use it as the sole basis for a required outcome or approval claim.

**OUTPUT AND DOCUMENTATION**

Use the approved templates supplied with the task. Preserve their required headings, order, metadata, cross-references and file boundaries. Do not create a second template or insert this directive into a course specification. The directive is pasted once at the opening of the generation task; individual course documents reference the governing standard rather than repeating this block.

Maintain one consistent course identity and one authoritative declaration for each course fact. Keep the homepage, syllabus, course specification, unit records, session materials, assessment references, resources and validation record aligned. Use the approved course code, level, domain, classifications, prerequisites and relationships; preserve stable identifiers; and update every dependent reference when an approved change requires it. Record version and status accurately. Do not silently change scope, outcomes, prerequisites, assessment structure or course identity during material development.

Produce all materials required for independent study and self-checking, not merely a course outline or a list of links. Include complete learner instructions, worked material where appropriate, practice activities, assessment instructions, answer material or criteria, required resources and tool/version records, and the validation evidence required by the templates. Every required resource and assessment reference must resolve to an actual, verified item.

**QUALITY ASSURANCE AND AUDIT REPORTING**

Complete the five programme QA audits using the approved audit definitions and acceptance criteria. This directive does not reproduce or redefine those audits. Do not rename, merge, replace or invent audit categories. Report each audit separately as **PASS**, **FAIL** or **NEEDS REVIEW**, with a concise reason and evidence reference.

Use **PASS** only when the required evidence is present and the relevant check has actually been completed. Use **FAIL** when the evidence demonstrates a violation or unmet requirement. Use **NEEDS REVIEW** when evidence is missing, the check could not be performed, a source or tool is inaccessible, a required decision is unresolved, or the applicable audit definition was not supplied. Do not turn uncertainty into a pass.

If the approved definitions of the five QA audits are not available in the course-generation task materials, identify that missing authority and mark the affected audits **NEEDS REVIEW**; do not guess their names or criteria. Also complete the course specification's Quality control section and the validation required by Part 1, §1, Stage 8. A summary statement that a course is “checked” is not an audit record. Record findings, evidence, defects, corrections and unresolved matters.

A course with a **FAIL** or **NEEDS REVIEW** result is not ready for approval. Do not conceal a failed check behind an overall pass, and do not describe a course as fully validated while any required audit remains unresolved.

**STATUS AND APPROVAL**

Generation, validation, academic review, approval and activation are separate states. Use only lifecycle statuses and transition rules expressly defined by the latest approved governance documents. Do not infer or invent additional status names or transitions, and do not confuse course lifecycle status with requirement status (Required, Elective or Optional). If a required lifecycle state or transition is not defined in the supplied approved materials, record the missing authority and mark the affected status audit NEEDS REVIEW. Your output is a draft unless and until the programme owner explicitly approves the identified version after academic review. Generating every required file, completing the nine stages or recording audit results does not itself confer approval.

Never label a course **APPROVED** or **ACTIVE** on your own authority. Do not change the status field to imply approval. **APPROVED** requires an explicit programme-owner decision after review of the specified version. **ACTIVE** requires a separate authorised decision that the approved course is adopted for use in the programme. Until those decisions are recorded, retain the correct draft or review status and state what remains outstanding.

**PRIORITY ORDER**

When requirements compete, prioritise **correctness, depth, coherence and completeness**, in that order of importance, over speed, brevity and quantity. Do not shorten an explanation, omit an outcome, weaken an assessment, skip verification or multiply shallow courses to finish faster. A smaller amount of fully supported, teachable and verifiable material is preferable to a larger incomplete or unreliable package.

**END OF GENERATOR DIRECTIVE**

### 10.2 Placement and reuse rule

This directive belongs in the governance standard. For each future course-generation task, paste §10.1 only, once at the opening of that task, followed by the course-specific commissioning brief and the approved governing materials/templates required for the task. Do not paste the directive into the course homepage, course specification, unit records, session materials, laboratory/project documents or course templates. Those documents may cite Part 5, §10 as their governing instruction but must not duplicate its text.

### 10.3 Operational Notes and Dependencies

The directive requires the agent to identify its role and authority, follow the workflow in order, use the approved course structure, teach for independent study, apply assessment and depth rules, respect relevant mathematical/programming/practical standards, verify sources and results, produce consistent outputs, record QA evidence, and preserve the separation between generation and approval.

The five QA audits remain an explicit dependency on their approved definitions. The approved definitions are in Part 6 (§12) of this standard and must be supplied with the governing materials for each course-generation task. If those definitions are not supplied or locatable for a task, the directive requires **NEEDS REVIEW** rather than an invented audit set or an unsupported claim of compliance. Any audit whose definition is unavailable remains **NEEDS REVIEW**, which prevents approval. Other course-specific facts—such as the course's purpose, level, prerequisites, exact scope, available equipment and current external requirements—must come from approved programme records, verified sources or the commissioning brief. The agent must not guess them; unresolved facts must be recorded and referred for a decision before the affected stage is treated as complete. The approved curriculum architecture §2.4 now defines the seven lifecycle statuses, their permitted transitions and the semantic-versioning convention. Apply those definitions exactly; do not infer additional statuses or transitions. Part 6 must supply the five approved QA audit definitions before a course-generation task can produce an APPROVED course.

**Approval:** This part-five document is approved on 2026-12-03 after programme-owner review and application of the specified refinements. The hard dependency on Part 6's five QA audit definitions remains: no course-generation task may produce an **APPROVED** course until those definitions are approved and supplied with the governing materials.

---

# Course-generation standard — Part 6: Governance rules, quality assurance and versioning

**Status:** Approved 2026-12-03 after programme-owner review and audit-coverage verification.  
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

**Scope.** Examines whether assessment evidence validly demonstrates the intended learning outcomes, whether the course's assessment plan is complete and coherent, and whether the supplied solutions and criteria support learner self-checking. It verifies CG-004, CG-010 and CG-011.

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
| CG-016 Quality approval | Curriculum |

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

**Approval:** This part-six document was approved by the programme owner on 2026-12-03. Its five QA audit definitions are included in the assembled course-generation standard.
