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