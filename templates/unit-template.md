# Learning unit template

**Template status:** Approved 2026-12-03 — Prompt 5; programme-owner approval recorded.  
**Template revision:** 1.0.0  
**Governing authority:** governance/02-course-generation-standard.md, especially §§3–4; governance/01-curriculum-architecture.md.  
**Use:** One record per learning unit. The unit is a coherent component of one course, not a calendar week, term, course stage or additional course. Replace every bracketed instruction. Use the exact course identifiers and Version and status value from the parent course.

## Shared record and hierarchy

**Course code:** [REQUIRED: parent course code]  
**Course title:** [REQUIRED: exact parent course title]  
**Version and status:** [REQUIRED: same semantic version and lifecycle status as the parent course]  
**Unit ID:** [REQUIRED: stable identifier, e.g. U01]  
**Unit title:** [REQUIRED: concise title]  
**Position in course:** [REQUIRED: sequence position and relevant predecessor/successor unit IDs]

Formal hierarchy: **Course → Learning unit → Learning session**. A laboratory, project or assessment is a practical or assessment component attached to the course or a unit; it is not a fourth learning-hierarchy level.

## 1. Unit identity and position

| Field | Required value |
|---|---|
| Course code | [Parent course code] |
| Course title | [Parent course title] |
| Version and status | [Same version and lifecycle status as parent course] |
| Unit ID | [Stable unit ID; do not reuse] |
| Unit title | [Exact unit title] |
| Sequence position | [Position in the course's ordered unit sequence] |
| Previous unit(s) | [Unit IDs or “None — first unit” with reason] |
| Following unit(s) | [Known dependent unit IDs or “Not yet determined”] |

## 2. Purpose and course-outcome alignment

### 2.1 Unit purpose
[REQUIRED: explain why this unit exists, what coherent body of learning it develops and how it contributes to the course purpose.]

### 2.2 Unit learning outcomes
[REQUIRED: define observable unit-level performances. Assign stable IDs in the form Uxx-LO-01.]

| Unit outcome ID | Measurable learner performance | Course outcome ID(s) supported | Evidence form |
|---|---|---|---|
| U01-LO-01 | [Performance using an assessable verb] | [LO-IDs from parent course] | [Response, artefact, analysis or other evidence] |

### 2.3 Alignment check
[REQUIRED: explain how each unit outcome contributes to one or more parent course outcomes. Do not create a unit outcome that falls outside the approved course scope.]

**Format illustration only:** U01-LO-01 → LO-02. This shows the mapping format; it is not a prescribed outcome.

## 3. Scope, topics and boundaries

### 3.1 Included topics
[REQUIRED: list ordered topics and subtopics taught in this unit.]

### 3.2 Boundaries and exclusions
[REQUIRED: state what this unit does not teach and where deferred material is handled, if known.]

### 3.3 Scope alignment
[REQUIRED: map the topics to the parent course Scope and Syllabus. Each topic must serve a unit/course outcome or be a necessary foundation.]

## 4. Entry knowledge and dependencies

### 4.1 Required entry knowledge
[REQUIRED: identify the exact knowledge or skill needed before starting this unit. For the first unit, reference the parent course's programme prerequisites or self-study readiness route. For later units, reference earlier unit/session outcomes.]

| Entry knowledge | Source (course prerequisite or earlier unit/session) | Dependent unit outcome(s) | Readiness evidence |
|---|---|---|---|
| [Knowledge] | [Course prerequisite / Uxx / Sxx] | [Unit outcome IDs] | [Diagnostic or prior evidence] |

### 4.2 Entry assessment
[REQUIRED: identify the diagnostic assessment ID and what it tests, or state “No separate entry assessment” with the justification required by Part 2, §4.1. It checks readiness, not mastery of this unit's new content.]

### 4.3 Recovery route
[REQUIRED: identify the earlier instruction or readiness material used when a gap is found. Do not turn recommended preparation into a hidden prerequisite.]

## 5. Ordered learning sessions

List sessions in the order the learner studies them. Session IDs use the form Uxx-Syy and remain stable within the course version. Do not impose session durations.

| Session ID | Session title | Learning objective/outcome IDs | Prerequisite reminder | Instructional content/material reference | Required resources |
|---|---|---|---|---|---|
| U01-S01 | [Title] | [Objective and Uxx-LO IDs] | [Prior knowledge] | [Instruction reference] | [RES-IDs] |

### 5.1 Required session-function record

Every session must address all ten instructional functions in Part 2, §3.4. These are functions, not ten separate media files. One item may fulfil multiple functions only when each function remains identifiable.

For each session, complete the following record:

**Session ID and title:** [REQUIRED: Uxx-Syy and title]

1. **Learning objectives:** [Specific measurable objectives mapped to unit/course outcomes.]
2. **Prerequisite reminder:** [Relevant entry knowledge or earlier session/unit reference; distinguish reminder from prerequisite.]
3. **Instructional content:** [Location and description of the explanation, reasoning, methods or procedures.]
4. **Lecture or equivalent:** [Video, narrated explanation, text-led lesson, derivation, demonstration or guided walkthrough.]
5. **Notes:** [Written review material; identify when complete text-led instruction also fulfils this function.]
6. **Worked examples:** [Annotated examples or subject-appropriate exemplar/demonstration; justify a Not applicable decision.]
7. **Guided practice:** [Activity with prompts, hints, staged guidance or partially worked path.]
8. **Independent practice:** [Activity attempted without step-by-step guidance and resulting evidence.]
9. **Feedback:** [Worked solution, explanation, answer key, rubric, criteria or reproducible test result. It must support independent self-checking.]
10. **Further reading:** [Required or supplementary resources, with matching Resource IDs and labels.]

For any function marked Not applicable, state the subject-specific reason and identify an equivalent function or explain why the function is unnecessary for the session objectives. Do not leave a function blank.

## 6. Unit resources

List only resources used by this unit. The parent course's Resources section remains authoritative for source identity, access conditions, licence and version verification.

| Resource ID | Title | Required or supplementary | Session(s) using it | Purpose | Parent-course resource reference |
|---|---|---|---|---|---|
| RES-01 | [Exact title] | [Required/Supplementary] | [Session IDs] | [Purpose] | [§11 entry] |

## 7. Unit assessment structure

Identify the applicable assessment instances and maintain the four distinct functions from Part 2, §4.

| Function | Assessment ID(s) | When used | Unit outcome ID(s) | Evidence produced | Feedback/self-check | Not applicable reason, if any |
|---|---|---|---|---|---|---|
| Entry assessment | [A-IDs or reasoned N/A] | [Before main learning] | [Readiness dependencies, not new outcome achievement] | [Diagnostic response] | [Answer/criteria/readiness route] | [Required if N/A] |
| Formative assessment | [A-IDs or reasoned N/A] | [During learning] | [Developing unit outcomes] | [Attempt/output] | [Feedback method] | [Required if N/A] |
| Unit assessment | [A-IDs] | [After instruction and practice] | [Unit outcomes assessed] | [Retained response/artefact] | [Self-marking solution/criteria] | [Explain only if genuinely inapplicable] |

The Unit assessment must check the unit's stated outcomes. The learner retains the required response or artefact and checks it against supplied evidence, criteria or solutions. AI must not grade the work or assign marks.

## 8. Cumulative assessment integration

### 8.1 Cumulative checkpoint
[REQUIRED: identify each course-level cumulative checkpoint that includes learning from this unit. A cumulative checkpoint for a multi-unit course must follow study of at least two distinct units.]

| Cumulative assessment ID | Checkpoint position | Other unit IDs included | Course outcome IDs sampled | Evidence |
|---|---|---|---|---|
| [A-ID] | [After which unit(s)] | [At least one other U-ID for multi-unit courses] | [LO-IDs] | [Integrated response or artefact] |

### 8.2 Single-unit exception
[For a course with only one justified learning unit, state why cross-unit cumulative assessment is Not applicable. Identify how the final assessment samples the whole unit, including at least one task drawing on the first session's material. Do not label a within-unit test as cumulative.]

### 8.3 Coverage check
[REQUIRED: show that this unit's learning is included in the required cumulative checkpoints, or state the justified single-unit exception.]

## 9. Progress evidence and unit completion

### 9.1 Evidence retained
[REQUIRED: list the evidence the learner retains to demonstrate each unit outcome: solutions, code, tests, design records, lab records, reports or other relevant artefacts.]

### 9.2 Self-check
[REQUIRED: identify the solution, feedback, rubric, criteria or reproducible test that allows the learner to determine what is correct and what requires further work.]

### 9.3 Unit completion record
[REQUIRED: state the observable evidence showing that the unit's outcomes have been demonstrated. Do not invent a numeric pass threshold or rely on task attendance.]

### 9.4 Unmet outcomes and recovery
[REQUIRED: identify the relevant session, practice or diagnostic route to revisit when evidence is incomplete. State what evidence is needed before dependent learning proceeds.]

---

**Unit consistency check:** Unit ID and Session IDs must match the parent course's Syllabus, Learning plan, Instruction, Practice and Assessment references. All linked assessments and resources must resolve to the parent course records. The Unit must use the same Version and status value as the parent course package.
