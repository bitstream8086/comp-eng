# Course generation standard — part 2: Scholar structure and unit assessment

**Status:** Draft produced under Sub-prompt 3.2; awaiting programme-owner approval.
**Depends on:** `governance/00-academic-framework.md` (approved 2026-12-03, with
programme-owner corrections of the same date), `governance/01-curriculum-architecture.md`
(approved 2026-12-03), and part 1 of this standard (approved 2026-12-03).
**Scope:** The four levels of a Scholar-style course and the four assessment types
inside each unit.

This is §3 and §4 of the generation standard. It defines how a course is presented
and how each unit is assessed. It does not define the nine-stage workflow or the
fourteen course-record sections (§1–§2), the assessment rules and grading, the
standard's governance sections, or templates (Prompt 5). Those remain separate.

**Reference structure.** The layout below was checked against two live MIT OCW
Scholar courses on 2026-12-03: 18.01SC *Single Variable Calculus* and 18.06SC
*Linear Algebra*. Only the structure is taken. No course content, no textbook, no
topic list and no course title is imported, and no MIT course is adopted as part of
this programme.

---

## 3. Scholar-style course structure

### 3.0 One record, four levels, no new fields

A course has **one record** — the fourteen sections of §2 — and four levels of
presentation:

```
course  →  unit  →  session
```

with two *views* of the same record at course level:

```
course homepage     a view for deciding whether to study the course
course syllabus     a view for planning and auditing the course
```

The homepage and the syllabus are not separate documents that may drift apart. They
are two views of the single course record, and every element on one must agree with
the other. A course specification is not approved if its homepage and syllabus
contradict each other in title, outcomes, prerequisites, structure, workload or
assessment.

**No parallel vocabulary.** This part adds **no new record fields**. Every element
below cites the §2 section that backs it. An element that cannot be backed by one of
the fourteen sections is not an element of this standard: the fix is to define or
correct the §2 section, not to add a field here. The two views may present the
record in a learner-facing order; they may not contain content the record lacks.

The hierarchy is **course → unit → session**. There is no fourth academic level.
Where an external Scholar course groups sessions into "parts", that grouping may be
recorded in this programme only as an ordering label for placement of problem sets
and assessment. A label carries no outcomes, no credit and no assessment of its own,
and it must not be presented to the learner as a level. See §3.6.

### 3.1 Level 1 — Course homepage

The homepage is the view a learner reads **before deciding to study the course**. It
must be usable on its own: a learner must be able to decide whether the course fits
their goal and preparation without opening the syllabus.

Every course homepage must contain the following ten elements.

| # | Element | What it must state | Backing §2 section |
|---|---|---|---|
| 1 | Title and code | The exact course title and its permanent course code | §1 Identity |
| 2 | Description | What the course covers, its level, and where it sits in the programme | §2 Description |
| 3 | Prerequisites | The knowledge required before normal progression; the external formal requirement where one exists; the readiness route; helpful but non-required background, labelled as such | §3 Prerequisites |
| 4 | Learning objectives | What the learner can do after the course, stated as measurable outcomes — not topics, not a contents list | §4 Learning outcomes |
| 5 | Structure overview | The units in order, the sessions in each unit, the total, and the rule that sessions are studied in order | §6 Syllabus; §7 Learning plan |
| 6 | Expected workload | The credits and the notional hours, split by the three workload categories | §1 Identity |
| 7 | Resources | Required software, hardware, library access and reference material, with versions where a version matters; a statement that nothing must be purchased | §11 Resources |
| 8 | Assessment overview | The four assessment types of §4, when each occurs, and what counts as completion | §10 Assessment; §12 Completion |
| 9 | Study instructions | How to use the course: the order, when to begin the unit problem set, how to self-check, what to do when a check fails | §7 Learning plan |
| 10 | Completion requirements | What must be submitted and satisfied for the course to count as complete | §12 Completion |

**Rules for the homepage.**

1. All ten elements are mandatory. A course that requires no software, hardware or
   library access must state that explicitly rather than omit the resources element.
2. The homepage must not be marketing copy. It must not promise a completion date, a
   fixed number of study hours per day, or a guaranteed outcome.
3. Expected workload is a planning figure, not a deadline. The homepage must not
   convert notional hours into a daily or weekly schedule.
4. Prerequisites must be stated in the learner's terms — what knowledge is needed
   and how readiness can be shown — not only as another course's code.
5. Recommended preparation must be labelled as non-mandatory. Required knowledge
   must never be presented as optional or recommended.
6. Every outcome on the homepage must appear in §4 with the same meaning. A
   homepage outcome that §4 does not teach is a defect.
7. The homepage must not introduce a claim — a feature, a promise or a resource —
   that the fourteen sections do not support.

### 3.2 Level 2 — Course syllabus

The syllabus is the view a learner reads **to plan and to audit** the course. It is
the course's contract with the learner: what will be taught, in what order, against
which outcomes, and how it will be assessed.

Every course syllabus must contain the following seven elements.

| # | Element | What it must state | Backing §2 section |
|---|---|---|---|
| 1 | Rationale | Why the course exists: which graduate capabilities and domains it develops, and what it prepares the learner to do next | §2 Description; framework §2–§3 |
| 2 | Learning outcomes | The same outcomes as the homepage, each with the evidence that will demonstrate it | §4 Learning outcomes; §10 Assessment |
| 3 | Detailed topics | The topics in teaching order, each mapped to the session that teaches it and the outcome it serves | §6 Syllabus; §4 Learning outcomes |
| 4 | Unit sequence | The units in order, each unit's outcomes, and the dependency that fixes the order | §6 Syllabus; §7 Learning plan |
| 5 | Readings | Required readings and supplementary readings, each labelled; required readings must be free or available through a library copy | §11 Resources |
| 6 | Assessment structure | The four assessment types of §4, where each occurs, and what each requires to be sufficient | §10 Assessment |
| 7 | Prerequisite knowledge | The programme prerequisites, any external formal prerequisite with its source, and the self-study readiness route | §3 Prerequisites |

**Rules for the syllabus.**

1. Every topic must be taught somewhere in the session sequence. A topic listed in
   the syllabus but taught in no session is a defect, and the course is not approved
   until the topic is removed or a session is added.
2. Every session must serve at least one outcome stated in the syllabus.
3. The unit sequence must be justified by dependency, not by convention. A unit does
   not precede another merely because it is introductory in tone.
4. Required readings must be free or obtainable through a library copy. The course
   must not depend on a purchase, a subscription or a paid platform.
5. The syllabus must not require a commercial textbook. If a reading is useful but
   not necessary, it is supplementary and must be labelled as such.
6. Assessment structure on the syllabus describes the four types and their
   sufficiency conditions. Grade weights, pass marks and marking rules belong to the
   standard's assessment-rules section and must not be fixed here.
7. Where a topic is deliberately excluded, the scope section must record the
   exclusion and why the course remains coherent without it.

### 3.3 Level 3 — Learning units

A course is divided into **units**. A unit is a coherent body of knowledge with its
own outcomes, its own sessions and its own assessment. A unit is not a week, a
month, an academic stage, a semester or a textbook chapter.

The number of units is determined by the subject's complexity and the outcomes the
course must evidence. It is not a fixed target: a course must not split its material
to reach a number of units, and must not merge unrelated material to stay under one.

Every unit must contain or state the following.

| # | Unit element | Rule | Backing §2 section |
|---|---|---|---|
| 1 | Unit outcomes | Measurable outcomes, each mapped to the course outcomes it develops | §4 Learning outcomes |
| 2 | Entry knowledge | The knowledge the unit assumes, and the unit or session that establishes it | §3 Prerequisites; §6 Syllabus |
| 3 | Session sequence | The sessions in order, with the reason for the order | §6 Syllabus; §7 Learning plan |
| 4 | Problem set | A set of problems covering the unit's outcomes, placed so the learner can work toward it while studying the sessions | §9 Practice |
| 5 | Unit assessment | The assessment defined in §4.4, occurring after the sessions | §10 Assessment |
| 6 | Instructional form | The primary instructional form for each session, and its practice and feedback | §8 Instruction; §9 Practice |

**Rules for units.**

1. A course must have at least two units unless it records a justification for
   being a single-unit course. A single-unit course must still satisfy §3.4 for each
   of its sessions.
2. A unit must contain at least two sessions unless it records a justification. A
   one-session unit is normally a session that should be merged into a neighbouring
   unit.
3. A unit must not be sized by calendar. There is no "unit per week" rule, no "unit
   per academic stage" rule and no required unit length.
4. A unit's outcomes must together cover its share of the course outcomes. A unit
   that develops no course outcome is not approved.
5. A unit's entry knowledge must be established by an earlier unit in the same
   course, by a programme prerequisite, or by the unit's own entry assessment under
   §4.2. It must not be assumed without one of those three.
6. A unit's problem set must be placed at the start of the unit, not only at its
   end, so that the learner studies toward it. The external Scholar pattern of
   reviewing a problem set at the beginning of a part is adopted for this reason.
7. A unit boundary is an outcome boundary, not a page or lecture count. Two units
   must not share an outcome without stating which unit assesses it.

### 3.4 Level 4 — Learning sessions

A session is the smallest unit of study. It covers one tightly scoped topic and the
practice for it. A session is not a lecture period, a class hour or a video of a
fixed length.

A session is sized as **an amount a learner can complete in one self-study
sitting**, following the Scholar convention. This is a sizing analogy, not a clock
target: the programme does not time a sitting, does not set a session length and
does not require a session to be completed in one calendar day. A learner may stop
anywhere and resume.

Every session must contain the following ten components.

| # | Component | What it must contain | Backing §2 section |
|---|---|---|---|
| 1 | Learning objectives | What the learner can do at the end of the session, in measurable terms, mapped to a unit outcome | §4 Learning outcomes |
| 2 | Prerequisite reminder | The specific knowledge the session assumes, and where to find it; "none" is stated explicitly when nothing is assumed | §3 Prerequisites |
| 3 | Instructional content | An explanation of the topic from principles, sufficient to attempt the practice without further teaching | §8 Instruction |
| 4 | Lecture or equivalent | One primary instructional form: a recorded lecture with notes, a written explanation, or a worked demonstration for tool- and computation-based content | §8 Instruction |
| 5 | Notes | Written notes that stand alone, carrying the content of the session even when a lecture is the primary form | §8 Instruction |
| 6 | Worked examples | At least one fully worked example or derivation showing the reasoning, not only the result | §8 Instruction |
| 7 | Guided practice | Practice with scaffolding, hints or a partially worked structure, so the learner is not left to invent the method | §9 Practice |
| 8 | Independent practice | At least one problem attempted without scaffolding, including one non-routine problem where the outcomes are analytical or design-based | §9 Practice |
| 9 | Feedback | Solutions with reasoning, or marking criteria, available after the attempt; answers alone are not feedback | §9 Practice; §10 Assessment |
| 10 | Further reading | A named free source where the session's outcomes need more than the session provides; otherwise the session states "none needed" | §11 Resources |

**Rules for sessions.**

1. Components 1–9 are mandatory in every session. Component 10 is mandatory as an
   explicit statement: either a named free source or "none needed".
2. A session must not be a bare reading list, a bare video list or a bare problem
   set. Instruction, worked example, practice and feedback must all be present.
3. A session's primary instructional form must be recorded. Where a recorded lecture
   is primary, its notes must still carry the content independently, so that the
   session survives a broken link or an unavailable video.
4. Feedback must be checkable without a grader, a tutor or an AI marker. The learner
   checks the attempt against the supplied reasoning or criteria. No component may
   depend on another person's availability.
5. A session's practice must be answerable from the session's own instruction and
   its stated prerequisites. A session that requires unstated knowledge is a defect.
6. A session must not be duplicated by another session in the same course. Two
   sessions teaching the same topic with the same practice must be merged.
7. A session's outcomes must map to at least one unit outcome. A session that
   evidences no unit outcome is not approved.

### 3.5 Absent elements and justifications

No element of §3.1, §3.2, §3.3 or §3.4 may be silently absent.

An absent element is handled by the §2 not-applicable rule: the backing section must
remain present, state **Not applicable**, give the specific reason, give the evidence
supporting that decision, and state the consequence for the course. A bare "N/A",
blank heading or unexplained dash is not acceptable. §3.5 adds no second mechanism.

Where the missing element is not a whole section but part of one — for example a
session with no worked example because the subject admits no worked form — the record
must state the same four things against that element: what is missing, why, the
evidence for the decision, and what the learner loses.

A justification added after the course is approved changes the course version. It must
not be inserted silently into an approved record.

### 3.6 Deviations from the reference layout

The programme follows the Scholar layout above, with the following conscious
deviations. Each deviation must be recorded in the course record with its reason and
its effect on the learner, and each must be approved with the course.

| Deviation | External Scholar practice | This programme's rule | Reason |
|---|---|---|---|
| Three academic levels, not four | Units contain parts, and parts contain sessions | Course → unit → session; a part label may group sessions for placement only, and carries no outcomes, credit or assessment | One level with no outcomes invites an empty document and duplicates the unit |
| No live recitation | Recitation videos taught by an instructor | Solved-problem resources, worked examples and feedback replace the recitation | No instructor is available; the learner checks against reasoning and criteria |
| No timed examinations | Exams are taken within a stated time | No assessment sets a time limit; sufficiency is an evidence condition, not a speed condition | The programme's standing rule defines tasks by bounded outputs, not clock targets |
| No required textbook | The external course recommends readings in a commercial textbook | Readings must be free or available through a library copy; a commercial textbook is never required | The programme is free and FOSS only |
| No grader or tutor | An instructor marks work | The learner marks their own work against published reasoning and criteria | The owner marks their own papers; no AI marking is permitted |

---

## 4. Unit assessment structure

This section elaborates §2's Assessment section. It defines the four assessment
types inside a unit and what sufficient evidence means for each. The §2 Assessment
section remains authoritative for the outcome-to-assessment mapping; this part adds no
second mapping, no grade weight and no marking scheme.

### 4.1 Four types, one purpose each

Every unit contains four assessment types. They are not interchangeable, and a unit
that omits one must supply the justification required by §3.5.

| Type | When it occurs | What it measures | What it produces |
|---|---|---|---|
| **Entry assessment** | Before the unit's first session, where readiness is uncertain | Whether the assumed prerequisite knowledge is present | A readiness decision: ready, or study the named gap first |
| **Formative assessment** | During the unit's sessions, at least once per session | Whether the learner is following the instruction, and where misunderstanding begins | A list of misunderstandings, each corrected or scheduled for correction |
| **Unit assessment** | After the unit's sessions, before the next dependent unit | Whether the unit's outcomes as a whole are met | A unit completion decision, outcome by outcome |
| **Cumulative assessment** | At defined points after several units, and at least once before course completion | Whether earlier outcomes are retained and used together | A retention decision, and targeted review where an outcome fails |

**Rules common to all four.**

1. No type sets a time limit. Sufficiency is an evidence condition, not a speed
   condition.
2. No type is marked by a grader, a tutor or an AI system. The learner checks the
   attempt against supplied reasoning, solutions or criteria.
3. No type is satisfied by answers alone. The submitted work must show the reasoning,
   derivation, design decision or evidence the criteria require.
4. Each type must be recorded in the course record with its placement, its criteria
   and its sufficiency condition. An assessment the learner cannot identify in
   advance is not approved.
5. Grade weights, pass marks, marking schemes and their arithmetic belong to the
   standard's assessment-rules section. This part fixes what each type is and what
   sufficient means for it.

### 4.2 Entry assessment

**When it occurs.** Before the first session of a unit, whenever the unit assumes
knowledge that the learner has not recently demonstrated: knowledge from an earlier
unit, from a programme prerequisite, or from outside the programme.

**What it measures.** Readiness for the unit's assumed knowledge. It does not measure
the unit's own outcomes, and it does not grant credit.

**What sufficient looks like.**

- The learner submits an attempt that shows method, not only final answers.
- The attempt is checked against the readiness criteria stated in the course record,
  which name the specific prerequisite outcomes and the standard the learner must
  reach.
- Sufficient means every stated prerequisite outcome is demonstrated at that
  standard. The learner may then begin the unit normally.
- Insufficient means at least one prerequisite outcome is not demonstrated. The named
  gap must be studied before normal progression. A preview of the unit's material
  before the gap is closed must be labelled as a preview and does not count as
  progress.

This is the self-study readiness adaptation of `01-curriculum-architecture.md` §5.5.
Passing it does not mean the learner has completed another institution's course,
earned its credit or satisfied an external enrolment requirement.

**How it differs.** Entry gates the unit. It is not counted toward unit or course
completion, it is not a grade and it is never used to rank learners.

### 4.3 Formative assessment

**When it occurs.** During the unit's sessions, at least once per session, and
immediately after the instruction and worked example it checks.

**What it measures.** Whether the learner is following the instruction, and where a
misunderstanding begins. It measures understanding in progress, not the finished
unit.

**What sufficient looks like.**

- The learner submits or records the attempts, with enough working to show the
  method.
- The attempts are checked against the session's solutions or criteria.
- The learner records each misunderstanding in a short list: what went wrong, which
  instruction or example it contradicts, and what will be done about it.
- Sufficient means every identified misunderstanding is either corrected in the
  session or scheduled into a named session that corrects it. An uncorrected
  misunderstanding that is left unrecorded is not sufficient.
- Feedback must carry reasoning. An answer key with answers only is not formative
  feedback.

**How it differs.** Formative assessment is diagnostic and low-stakes. It is not
counted toward completion, it does not produce a pass or fail, and it does not
substitute for the unit assessment. Its evidence decides what to re-study, not
whether the unit is complete.

### 4.4 Unit assessment

**When it occurs.** After the unit's sessions and after the unit's problem set has
been attempted, and before any later unit that depends on this unit's outcomes.

**What it measures.** Whether the unit's outcomes as a whole are met, including the
integration of its sessions. It does not measure material from later units, and it
does not test material the unit did not teach.

**What sufficient looks like.**

- The learner submits a set of problems or artefacts that covers each unit outcome,
  with the reasoning the criteria require.
- At least one problem must be non-routine: not a repetition of a session example,
  and requiring the learner to choose the method.
- The work is checked against the unit's published criteria, outcome by outcome.
- Sufficient means every unit outcome is evidenced at the standard the criteria
  state. A unit outcome that is not evidenced makes the unit incomplete.
- An incomplete unit returns the learner to the sessions that teach the missing
  outcome, not to a resit of the same paper. The unit is complete only when the
  outcome is evidenced.
- An assessment made only of recall or multiple-choice recognition is not a unit
  assessment unless the unit's outcomes are themselves recall outcomes, and that
  fact must be justified in the course record.

**How it differs.** Unit assessment is the certification of one unit. It is counted
for unit completion, and it is the gate for a later unit that depends on it. It is
not a cumulative assessment: it does not test earlier units, and it must not be
padded with material from them.

### 4.5 Cumulative assessment

**When it occurs.** At defined points after several units, and at least once before
course completion. The number and placement are set by the course's dependency
structure, not by a fixed count and not by a calendar.

**What it measures.** Whether earlier outcomes are retained and used together: the
connection between units, and the learner's ability to choose among methods learned
in different units.

**What sufficient looks like.**

- The learner submits a set of problems or a project that draws on at least two
  units, with the reasoning the criteria require.
- The problems must not announce the unit they come from, so that choosing the
  method is part of the task.
- The work is checked against criteria that name the outcomes being tested and the
  standard required.
- Sufficient means the named outcomes from the earlier units are evidenced together.
  A failed outcome triggers targeted review of the unit that owns it, followed by a
  fresh attempt at that outcome. It does not automatically fail the course, and it
  does not erase an already completed unit.
- A cumulative assessment must not repeat a unit assessment unchanged. Repeating the
  same paper tests memory of the paper, not retention of the outcomes.

**How it differs.** Cumulative assessment is cross-unit and retention-focused. It
cannot replace a unit assessment, because it does not certify a single unit's
outcomes in isolation. It is the only type that tests whether the units hold
together.

### 4.6 Sufficiency, checking and evidence

1. Every assessment type must state its sufficiency condition in the course record
   before the learner begins the unit. A condition invented after the attempt is not
   a condition.
2. Sufficiency is stated as evidence: which outcomes, which artefacts, which
   standard. It is not stated as a mark, a percentage or a rank, which belong to
   the standard's assessment-rules section.
3. Checking is done by the learner against published reasoning, solutions or
   criteria. No part of the check may depend on a grader, a tutor or an AI marker.
4. Feedback must be available to the learner at the point of the attempt, in the same
   free package as the instruction. A course must not require a separate purchase or
   a separate service for feedback.
5. The learner's record of attempts, misunderstandings and corrections is part of the
   unit's evidence. It is not submitted to an institution and it is not used for
   ranking.

### 4.7 How the four differ, at a glance

| Question | Entry | Formative | Unit | Cumulative |
|---|---|---|---|---|
| When? | Before the unit | During sessions | After the unit | After several units |
| What is tested? | Assumed prerequisite knowledge | Understanding in progress | The unit's outcomes | Retention across units |
| What is submitted? | A diagnostic attempt with method | Attempts plus a misunderstanding list | A set of problems covering each outcome | Cross-unit problems or a project |
| What makes it sufficient? | Every prerequisite outcome demonstrated | Every misunderstanding corrected or scheduled | Every unit outcome evidenced at the standard | Named outcomes from earlier units evidenced together |
| Does it count for completion? | No | No | Yes, for the unit | Yes, once before course completion |
| Does it gate anything? | Entry to the unit | The next session's pace | A later dependent unit | Course completion |

### 4.8 What this section does not decide

This section does not define:

- Grade weights, pass marks, marking schemes or their arithmetic (the standard's
  assessment-rules section).
- The number of credits a course or unit carries (§6 of the architecture; §1 Identity
  of the course record).
- The course-level final result or its recording.
- Examination scheduling, resit policy or academic appeals (the standard's governance
  sections).

Those are separate sections and must not be inferred from this part.

---

## Rules for §§3–4

1. A course has one record and four levels: homepage, syllabus, units, sessions. The
   homepage and syllabus are views of the same record and must agree.
2. No element here adds a new record field. Every element is backed by one of the
   fourteen sections of §2; an unbacked element is a defect in §2, not a field here.
3. Every element listed for a level is mandatory, or is handled by the §2
   not-applicable rule with its reason, evidence and consequence.
4. No element may be presented as optional when the framework requires it. Required
   knowledge is never labelled recommended, and supplementary material is never
   presented as required.
5. A session contains instruction, a worked example, guided practice, independent
   practice and feedback. A session missing any of these is not approved.
6. Units and sessions are sized by outcomes and complexity, never by calendar, never
   by a fixed count, and never by a target number of sessions.
7. Every unit contains the four assessment types of §4, or the record states why one
   does not apply, with its evidence and consequence.
8. No assessment sets a time limit, and no assessment depends on a grader, a tutor
   or an AI marker.
9. Sufficiency is stated as evidence before the attempt, not as a mark after it.
10. A course specification that contradicts the academic framework, the curriculum
    architecture or this part is not approved until the contradiction is resolved and
    the course version is changed.
