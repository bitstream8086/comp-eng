# Academic framework

**Public edition.** Derived from the academic framework approved by the programme owner on 2026-12-03.

**Publication status:** Preview — this edition has not been approved for publication. It is staged for review, not released.

**Canonical document:** [`governance/00-academic-framework.md`](https://github.com/bitstream8086/comp-eng/blob/main/governance/00-academic-framework.md). The canonical document is authoritative; this edition removes learner-specific operating context and internal cross-references, and generalises or condenses some programme-specific detail. It does not add academic content.

---

**Scope.** What the programme is for, what a graduate can do, what knowledge domains carry that, how it progresses across four academic stages, and how those domains relate to the four management streams. It does not contain courses, syllabi, semesters or textbooks.

Every capability and domain statement below uses measurable verbs: derive, implement, analyse, prove, design, evaluate, compare, measure, explain.

---

## 1. Programme identity

- **Four academic stages**, organised by prerequisite progression rather than eight fixed semesters.
- **Degree-level**: the knowledge, depth and assessment standards expected of a full undergraduate engineering degree, not a topic list or a hobby curriculum.
- **Self-directed**: the programme is studied independently. There is no lecturer, no cohort and no timetable imposed from outside.
- **MIT OCW Scholar-inspired presentation**: each subject is a self-contained package — prerequisites stated, outcomes measurable, units sequenced, resources identified, assessment defined — so it can be studied without a lecturer.
- **Not accredited**: this does not confer a bachelor's degree and makes no claim to one. A formal degree is a later, separate step.
- **Project-based and theory-based**: every stage requires both an explanation and an artefact. Neither alone satisfies a capability.

---

## 2. Graduate capabilities

These are the thirteen capabilities the programme exists to produce. Courses, assessments and projects are justified by which of these they develop and evidence.

| ID | Graduate capability — the graduate can |
|---|---|
| **GC-01** Mathematical reasoning | Formulate a problem in mathematical terms, select the methods it needs, derive the result, and justify why the result follows. |
| **GC-02** Scientific reasoning | Explain a specified physical behaviour from principles, and predict it quantitatively within stated assumptions. |
| **GC-03** Programming and software construction | Design, implement, test and debug a program of moderate size from a specification, and account for its correctness and its cost. |
| **GC-04** Digital systems design | Specify, design, simulate and verify a digital system at gate and register level, and explain why the implementation meets the specification. |
| **GC-05** Computer architecture | Explain how a processor executes instructions, and evaluate one architectural choice against a stated performance or cost criterion. |
| **GC-06** Embedded and real-time systems | Build, flash and debug firmware that meets stated timing and resource constraints on real hardware. |
| **GC-07** Systems software and networks | Explain and use the mechanisms of an operating system and a network stack, and diagnose a fault in either from evidence. |
| **GC-08** Hardware–software integration | Integrate hardware and software components into one working system, and account for the boundary between them. |
| **GC-09** Experimentation and measurement | Plan and carry out a measurement, quantify its uncertainty, and compare the result with a prediction. |
| **GC-10** Engineering design | Turn a need into requirements, a design, a build and an evaluation under stated constraints — including cost and available equipment. |
| **GC-11** Technical communication | Explain a technical system in writing and in speech to a stated audience, with evidence, precision and correct terminology. |
| **GC-12** Independent investigation | Define a question, find and evaluate sources, and produce a defensible answer without being given the method. |
| **GC-13** Multilingual and sustained reading | Hold a short unscripted conversation and write a coherent paragraph in a second language at CEFR A2, using present, perfect, modal and subordinate-clause structures and correct case; read an A2 graded reader and summarise it; sustain a regular daily reading period with demonstrated comprehension. Evidence from any additional-language trial is subordinate to this capability under the LANG stream rules. |

**Coverage rule.** Every capability must be developed by at least one domain and evidenced somewhere in the programme. A capability that is named but never assessed is not part of the programme.

---

## 3. The eight academic domains

A domain is a body of knowledge. It is not a course, and it is not a stream.

| Domain | Principal coverage | Capabilities it underwrites | Depends on |
|---|---|---|---|
| **MTH** Mathematics | Algebra and functions; single- and multivariable calculus; sequences and series; linear algebra; complex numbers; discrete mathematics and proof; probability; numerical methods | GC-01, GC-09, and the mathematical part of GC-02, GC-03, GC-05 | — |
| **PHY** Physics | Mechanics; electricity and magnetism; waves and optics; thermodynamics; modern physics and quantum foundations; semiconductor and device physics | GC-02, GC-09, and the physical part of GC-04, GC-05, GC-06 | MTH |
| **CSC** Computer science | Programming and program design; data structures; algorithms and complexity; computability and formal languages at introductory depth; software construction and testing | GC-03, GC-07, GC-12, and the software part of GC-08 | MTH |
| **EEE** Electrical and electronic engineering | Circuit analysis; electronic devices and transistor switching; signals and systems; instrumentation and measurement; control foundations | GC-04, GC-09, and the electronic part of GC-06, GC-08 | MTH, PHY |
| **CPE** Computer engineering | Digital logic; computer organisation and architecture; embedded systems; hardware description and FPGA implementation; systems integration | GC-04, GC-05, GC-06, GC-08 | MTH, PHY, EEE, CSC |
| **SYS** Systems | Operating systems; concurrency and systems programming; networks and protocols; performance and resource behaviour; the hardware–software interface | GC-07, GC-08 | CSC, CPE |
| **DES** Design | Requirements and specification; engineering design method; architecture of artefacts; build, test and verification practice; trade-off analysis; project planning and documentation | GC-10, GC-11, and the design part of GC-12 | MTH, CPE, SYS, HUM |
| **HUM** Humanities and communication | Technical writing and explanation; argument and evidence; research method and source evaluation; ethics and professional responsibility; language for technical work; second-language learning at an everyday level; sustained reading | GC-11, GC-12, GC-13, and the written part of GC-10 | — |

**Notes on the domains.**

- **Advanced study is a level, not a domain.** Advanced study is what Stage 4 does with the eight domains, and engineering practice is how DES and the laboratories are conducted. Making either a domain would duplicate the others and create a ninth knowledge area with no distinct content.
- **Each domain states required knowledge, expected proficiency, its dependencies and its assessment evidence.** The courses that deliver it are generated later; this framework fixes only what the domain must produce.
- **No domain is optional.** A graduate missing a whole domain is not a Computer Engineering graduate. Individual courses may be elective; domains may not.

---

## 4. Four-stage progression

The stages are organisational buckets, not timetables. What orders the programme is the prerequisite chain: a stage starts when its inputs exist, not when a calendar says so.

| Stage | Focus | Domains active | Capabilities consolidated |
|---|---|---|---|
| **Stage 1 — Scientific and mathematical foundations** | Mathematics and physics that everything else rests on; first programming; first technical writing and reading; first algorithmic practice | MTH, PHY, CSC, HUM | GC-01, GC-02, the start of GC-03, GC-11 and GC-13, and the start of competitive programming at introductory weight |
| **Stage 2 — Engineering foundations** | Circuits and electronics; digital logic and computer organisation; systems programming; design method and documentation; algorithmic practice at intermediate weight | MTH, PHY, EEE, CPE, CSC, SYS, DES, HUM | GC-04, GC-05, GC-07, GC-09, GC-10, GC-13 (second-language A2 exit and an earlier checkpoint), and competitive programming at intermediate weight |
| **Stage 3 — Computer engineering systems** | Embedded systems; operating systems and networks; hardware description and FPGA; integration of hardware and software; deeper quantum computation and hardware study within Q's continuing supporting-specialisation role | CPE, SYS, EEE, CSC, MTH, PHY | GC-06, GC-08, the start of GC-12, and competitive programming at full weight |
| **Stage 4 — Advanced engineering** | Advanced work in the domains; a substantial integrated project; independent investigation; advanced electives inside the domains | All eight | GC-12, with every earlier capability re-evidenced in one artefact |

**Progression rules.**

1. A stage does not begin until its prerequisite capabilities exist. Calendar order follows the prerequisite graph, never the reverse.
2. Difficulty rises by level, not by volume: 100 introduction, 200 core principles, 300 intermediate engineering and analysis, 400 advanced design and integration.
3. Mathematical and scientific content runs through all four stages. It is not a Stage 1 subject that ends.
4. Every stage contains at least one integrated artefact that combines a hardware element, a software element and a written account.
5. Stage 4 cannot be a collection of unrelated electives: it must re-evidence the earlier capabilities in one substantial project plus one independent investigation.

---

## 5. Domains and the four management streams

The eight domains say **what knowledge is about**. The four streams — CE, Q, CP, LANG — say **how work is managed, assessed and protected** when capacity is short. They cross-cut; there is no one-to-one mapping.

| Stream | Domains it draws on | What it owns |
|---|---|---|
| **CE** Computer Engineering | CPE (lead), EEE, SYS, CSC, DES, MTH, PHY | The engineering progression: logic → architecture → systems C → electronics → embedded → HDL/FPGA → integration |
| **Q** Quantum | PHY (lead), MTH, EEE, CSC | Quantum computation and the physics and engineering of quantum hardware, with substantial hardware and software components; a supporting specialisation that remains subordinate to CE in overall priority |
| **CP** Competitive Programming | CSC (lead), MTH | Algorithmic reasoning, correctness and contest performance under time |
| **LANG** Languages | HUM (lead) | Produced language at CEFR A2, English at a technical register, an optional additional-language trial, and a sustained daily reading habit |

Stream ownership overlaps the domains; it does not replace them. LANG owns GC-13 and the English register of GC-11. Q owns the quantum part of GC-02 and GC-09, with its hardware weighting. CP owns the algorithmic part of GC-03 and the complexity work in GC-01. CE owns the engineering capabilities GC-04 to GC-08 as they are developed, and supplies the electronics and embedded work that Q depends on.

### 5.1 Why MTH and PHY are not streams

Mathematics and physics are domains without a stream, and this is deliberate.

1. **No independent scheduling.** Nothing in mathematics or physics is scheduled as a parallel weekly queue. The study is scheduled when the CE, Q or CP task requires it, and its assessment evidence is recorded inside that stream, not in a separate Mathematics row.
2. **No independent output.** A stream must produce something. Mathematics and physics produce prerequisites, not artefacts. As streams they would exist to be skipped, which is how a curriculum acquires dead rows.
3. **They would recreate the concurrency fault.** Two more streams means two more weekly queues competing with CE for the same hours. A recurring curriculum-design fault is too many concurrent progressions; adding Mathematics and Physics would make it worse.
4. **They are delivered just in time.** Mathematics appears when the CE or Q task needs it, and physics when the electronics or device work needs it. That is support, not a parallel track.

Mathematics and physics are therefore scheduled **inside** the CE, Q or CP task that needs them, never as their own weekly row: support, not a scheduled stream.

### 5.2 What the streams are not

- A domain is not a stream (CSC is a domain; CP is a stream).
- A subject is not a stream (a language is a branch of LANG).
- A textbook, a course or a project is not a stream.
- External school or examination obligations are outside this system entirely.

---

## 6. Five governing principles

These decide arguments the lower documents are not allowed to reopen.

**GP-01 — Mathematical depth.** Every technical capability rests on stated mathematics, and that mathematics is applied in the task that needs it. Mathematics runs through all four stages. A course that claims a technical outcome without naming the mathematics beneath it is incomplete.

**GP-02 — Scientific understanding.** A claim about physical behaviour must be explained from principles and predicted quantitatively within stated assumptions. Measurement checks the model; assertion is not explanation. An unexplained observation is not a result.

**GP-03 — Theory and implementation together.** Nothing counts as known until it is built or measured, and nothing counts as built until it is explained. Every capability is evidenced by an artefact plus an account of it: what was made, why it works, what was measured, and where it fails.

**GP-04 — Hardware–software integration.** The boundary between hardware and software is the centre of the programme, not its edge. Every stage contains at least one artefact that spans it — a device with firmware, a processor with an architecture, a system with an interface — and explains the boundary explicitly.

**GP-05 — Intellectual breadth.** Design, communication and independent investigation are required parts of the programme, not optional extras. A graduate who can build but cannot specify, explain or investigate is not a Computer Engineering graduate under this framework.

---

## 7. What this framework does not decide

Left to later documents, by design:

| Not decided here | Decided in |
|---|---|
| Courses, course codes and course content | generated under the course generation standard |
| Semester or term structure | not used: progression is by prerequisites and stages |
| Textbooks and resources | the resources records, after the course exists |
| Assessment instruments and grading | the course generation standard and the assessment template |
| Prerequisite graph | the prerequisite graph and validation report |
| Credit totals, elective rules, graduation requirements | the degree planning records |

The framework assumes the programme's standing constraints: free and open-source resources only; no proprietary or subscription-only tooling; study defined by bounded outputs rather than clock targets, except formally timed examinations and a fixed daily reading period; self-marked assessment; protected external obligations; one ordered daily study queue; and a defined hardware budget. Competitive-programming competition entry remains a recurring objective, subject to current eligibility conditions verified with the responsible organiser each cycle.

---

## 8. Resolved decisions and deferrals

### 8.1 Resolved decisions

1. **Quantum's standing:** Q remains a supporting specialisation throughout the programme. Its mathematical, computational and physical depth may increase in Stages 3 and 4 as prerequisites permit, but it does not become equal in overall priority or standing to CE. The balance of its hardware and software emphasis remains an internal design target; it does not create a second major or a separate degree.
2. **Competition pathway:** the competitive-programming stream should make its first suitable contest attempt in the first annual cycle for which the learner is eligible and prepared, and continue in subsequent suitable cycles while eligible. This is a recurring aspiration, not a guaranteed qualification or a fixed Stage 2 milestone.
3. **Eligibility verification:** current eligibility, age or grade conditions, registration and dates must be verified from the responsible official organiser before each cycle. Eligibility must not be assumed from the programme's four academic stages.

### 8.2 Deferred to later architecture

- **Quantum sequence and entry point:** the exact course sequence and the mathematical and physics readiness gates are determined in the later course and prerequisite architecture. Q's supporting status and priority relative to CE are not open questions.
- **CE course order:** the exact ordering of CE courses remains a prerequisite-graph decision. The framework fixes the capabilities, not an arbitrary course sequence.

---

**Canonical source and revision.** This public edition is derived from the approved academic framework in the project repository. If this page and the canonical document differ, the canonical document governs. Publication review of this edition is pending.
