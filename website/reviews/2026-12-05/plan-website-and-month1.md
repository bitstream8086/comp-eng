# Plan: Final Output Website + Month 1 Plan

**Date:** 2026-12-05
**Status:** Draft plan — awaiting approval
**Scope:** Consolidated roadmap from current state (all gates through Prompt 8 approved; templates v2.0.0; 20 Stage-6 course packages; 45 course specs) to final published website + first-month learner plan.

---

## 1. Current State Summary

### Approved gates (through 2026-12-04)

| Gate | Output | Status |
|---|---|---|
| 1 | Academic framework | Approved 2026-12-03 |
| 1b | Curriculum architecture + generation standard | Approved 2026-12-03 |
| 2 | Five canonical templates (v2.0.0) | Approved 2026-12-03; restructured 2026-12-05 (PR #2 merged) |
| 3 | Knowledge architecture (8 domains, 52 areas, 277 nodes, 678 edges) | Approved 2026-12-03 |
| 4 | Course catalogue (45 courses) | Approved 2026-12-04 |
| 5 | Prerequisite graph (66 edges, 0 corequisites, 12 recommended-prep) | Approved 2026-12-04 |
| 6 | Full Curriculum Bible (rev draft-2) | Approved 2026-12-04 |
| 7 | Four-stage curriculum map (rev 0.1.1) | Approved 2026-12-04 |
| 8 | Course specs (45 Stage 1–5 baselines) | Generated; 5 developing, 9 with Stage-6 packages (planned), 31 planned |

### Outstanding work

- 25 courses have no Stage-6 learning materials
- Stage-7 assessments outstanding for all 45 courses
- Stage-8 audits (Academic, Curriculum, Pedagogical, Assessment, Technical) outstanding
- Stage-9 programme-owner approval outstanding
- Degree plan not yet created
- Website publication incomplete (6 pages published; templates withheld)
- Month 1 plan (`programme/01-first-month.md`) superseded and not rebuilt

---

## 2. Work Streams (parallel where possible)

### Stream A: Course Specification Completion (critical path)

**Goal:** All 45 course specifications reach lifecycle status `developing` or higher, with Stage-6 learning materials.

**Sub-tasks:**

1. **Complete Stage-6 packages for remaining 25 courses** (prerequisite order: foundations → intermediate → advanced)
   - Each package: unit records, session content (step-by-step with resource references), laboratory records, project records
   - Use approved templates (course, unit, laboratory, project, assessment)
   - Resource IDs must reference real, verified, FOSS resources
   - No generated prose without `[GENERATED: no reference found]` flag

2. **Stage-7 assessments** for all 45 courses
   - Assessment template with outcome-mapped tasks, marks, answer keys, self-check
   - `!!! note` admonitions for answer keys (attempt first)

3. **Stage-8 audits** (5 per course: Academic, Curriculum, Pedagogical, Assessment, Technical)
   - Record in `degree/course-specifications/generation-register.csv`

4. **Stage-9 approval** — programme-owner sign-off per course

**Estimated effort:** Large (25 course packages × ~8 units each = ~200 unit records)

**Dependencies:** Curriculum map approved (done); prerequisite graph approved (done)

### Stream B: Website Publication

**Goal:** Curated public website with all approved programme documents, navigable and learner-friendly.

**Current state:** 6 pages published (index, about, 4 programme editions). Templates withheld. Course catalogue and knowledge architecture published as sanitised editions.

**Sub-tasks:**

1. **Publish remaining approved documents as editions:**
   - `degree/curriculum-map.md` → `website/editions/curriculum-map.md` (sanitised)
   - `degree/prerequisite-graph.md` → `website/editions/prerequisite-graph.md` (sanitised)
   - `governance/00-curriculum-bible.md` → `website/editions/curriculum-bible.md` (sanitised)

2. **Update publication manifest** (`website/publication-manifest.yml`) with new entries and SHA-256 hashes

3. **Learner-facing navigation improvements:**
   - Course map sidebar (from YAML course map)
   - "Next/Previous session" buttons (anchor-based URLs)
   - Session stepper UI for step-by-step instructions
   - Resource link prominence (RES-ID → clickable link)
   - Admonition rendering (warning/danger/note banners)
   - Layer visibility (learner vs authoring)

4. **Web build validation:**
   - `python scripts/prepare_site.py --mode preview`
   - `zensical build --clean`
   - `python scripts/verify_outputs.py preview`
   - `python scripts/check_site_qa.py`

5. **Templates publication review** — decide whether templates should be published (currently withheld)

**Dependencies:** Course specs must be approved before publishing (Stage 9)

### Stream C: Month 1 Plan (programme/01-first-month.md)

**Goal:** Rebuild the four-week Month 1 plan against the approved Study Bible (`programme/00-bible.md`), starting Monday 2026-12-07.

**Current state:** `programme/01-first-month.md` is superseded and not approved. `programme/00-bible.md` is a corrected consistency edition, ready for approval audit.

**Sub-tasks:**

1. **Resolve Bible approval first** — the Bible must be approved before Month 1 is written (per README: "Month 1 is never written before the Study Bible it derives from")

2. **Month 1 plan structure (four weeks, Mon 2026-12-07 to Sun 2027-01-03):**
   - Holiday rhythm (no school, full-day available)
   - Daily ordered queue per day (no two-slot structure)
   - Concrete unit sizes (no cramming multiple chapters per session)
   - Prerequisite audit: every course's official prerequisites must be met before starting
   - Self-marking protocol for all papers
   - Collapse priority order (French → German → Quantum → Math → CP reduce to 2 problems → CE protected → school/lit/reading last)

3. **Month 1 content (per day):**
   - Morning: CE (Nand2Tetris Project 1–3, Beej's C selected chapters)
   - Afternoon: Math (18.01 review, 18.06 Unit I–II)
   - Evening: German (A1, grammar + drills + graded reader)
   - Night: 15-min reading (English)
   - Friday: CP (4 problems, one sitting)
   - Saturday: 3-hour Literature paper (self-marked)
   - Sunday: Timed school paper (self-marked)

4. **Prerequisite enforcement:**
   - 8.04 (Quantum) must NOT start until 8.02 + 18.02 are complete
   - Month 1 quantum = IBM Quantum + math foundations only (no MIT 8.04)
   - Beej's C chapters must be realistic unit sizes (not Ch6-12 in one session)

5. **Hardware roadmap (12 months, LKR 2,000–5,000/month):**
   - Month 1: breadboard + components (~Rs 1,500)
   - Month 2: multimeter (~Rs 2,500)
   - Month 3: logic analyser (~Rs 3,500)
   - Month 4: FPGA board (~Rs 4,500)
   - Month 5+: sensors, actuators, power supplies (milestone-gated)

**Dependencies:** Bible approval (Stream C.1)

### Stream D: Degree Plan

**Goal:** Final degree plan with credits, workloads, semesters, electives, graduation rules.

**Sub-tasks:**

1. Resolve Stage-4 advanced elective group
2. Assign courses to semesters (after course scope and workload are established)
3. Define credit system and graduation requirements
4. Define laboratory minimum, project requirement

**Dependencies:** Stream A (course specs must be complete with workload data)

### Stream E: Programme-Wide Audit

**Goal:** Validate the complete curriculum (not individual courses).

**Sub-tasks:**

1. Graduate-capability coverage (all 13 capabilities covered by at least one course + assessment)
2. Knowledge coverage (all 52 areas, 277 nodes mapped)
3. Prerequisite integrity (66 edges, no cycles, no dangling)
4. Workload audit (no course exceeds reasonable hours)
5. Overlap audit (no unjustified duplication)
6. Assessment sufficiency (every outcome has an assessment)
7. Practical experience (lab minimum, project requirement)
8. Progression (four-stage coherence)

**Dependencies:** Stream A + Stream D

---

## 3. Execution Order (with gates)

```
Gate 0: Bible approval (programme/00-bible.md)
    ↓
Month 1 plan (programme/01-first-month.md)  ← Stream C
    ↓
Course spec completion (25 remaining)      ← Stream A
    ↓
Stage-7 assessments (45 courses)
    ↓
Stage-8 audits (5 per course)
    ↓
Stage-9 approval (per course)
    ↓
Degree plan (credits, semesters)            ← Stream D
    ↓
Programme-wide audit                        ← Stream E
    ↓
Website publication (full)                  ← Stream B
    ↓
Final release
```

**Parallel opportunities:**
- Stream B (website) can start publishing approved documents while Stream A proceeds
- Stream C (Month 1) can start as soon as Bible is approved
- Stream D (degree plan) can start preliminary work (elective resolution) while Stream A runs

---

## 4. Month 1 Detailed Schedule (draft, pending Bible approval)

### Week 1 (Mon 2026-12-07 – Sun 2026-12-13)

| Day | Morning | Afternoon | Evening | Night |
|---|---|---|---|---|
| Mon | CE: N2T Project 1 (Not, And, Or, Xor, Mux, DMux) | Math: 18.01 review Ch1-3 | German: A1 Unit 1 (grammar + 6 sentences) | 15-min reading |
| Tue | CE: N2T Project 1 (16-bit variants) | Math: 18.01 review Ch4-6 | German: A1 Unit 1 (drill + shadowing) | 15-min reading |
| Wed | Math: 18.06 Unit I (vectors, span) | CE: Beej's C Ch1-2 (intro, variables) | German: A1 Unit 2 (grammar + 6 sentences) | 15-min reading |
| Thu | Quantum: IBM Lesson 1 (qubits, gates) | CE: Beej's C Ch3 (arrays, strings) | German: A1 Unit 2 (drill + shadowing) | 15-min reading |
| Fri | CP: 4 problems (CSES Intro) | CE: Beej's C Ch4 (pointers intro) | German: A1 Unit 3 (grammar + 6 sentences) | 15-min reading |
| Sat | **Literature paper (3h, self-marked)** | CE: Beej's C Ch5 (pointer practice) | German: A1 Unit 3 (drill + shadowing) | 15-min reading |
| Sun | **School paper (timed, self-marked)** | CE: N2T Project 1 (integration + .tst pass) | German: A1 Unit 4 (grammar + 6 sentences) | 15-min reading |

### Week 2 (Mon 2026-12-14 – Sun 2026-12-20)

| Day | Morning | Afternoon | Evening | Night |
|---|---|---|---|---|
| Mon | CE: N2T Project 2 (ALU) | Math: 18.06 Unit I (matrices) | German: A1 Unit 4 (drill + shadowing) | 15-min reading |
| Tue | CE: N2T Project 2 (ALU cont.) | Math: 18.06 Unit I (systems) | German: A1 Unit 5 (grammar + 6 sentences) | 15-min reading |
| Wed | Math: 18.06 Unit II (elimination) | CE: Beej's C Ch6 (structs) | German: A1 Unit 5 (drill + shadowing) | 15-min reading |
| Thu | Quantum: IBM Lesson 2 (superposition) | CE: Beej's C Ch7 (dynamic memory) | German: A1 Unit 6 (grammar + 6 sentences) | 15-min reading |
| Fri | CP: 4 problems (sorting) | CE: Beej's C Ch8 (file I/O) | German: A1 Unit 6 (drill + shadowing) | 15-min reading |
| Sat | **Literature paper (3h, self-marked)** | CE: N2T Project 2 (integration) | German: A1 Unit 7 (grammar + 6 sentences) | 15-min reading |
| Sun | **School paper (timed, self-marked)** | CE: Beej's C Ch9 (pointers advanced) | German: A1 Unit 7 (drill + shadowing) | 15-min reading |

### Week 3 (Mon 2026-12-21 – Sun 2026-12-27)

| Day | Morning | Afternoon | Evening | Night |
|---|---|---|---|---|
| Mon | CE: N2T Project 3 (RAM8..PC) | Math: 18.06 Unit II (spaces) | German: A1 Unit 8 (grammar + 6 sentences) | 15-min reading |
| Tue | CE: N2T Project 3 (cont.) | Math: 18.06 Unit II (basis) | German: A1 Unit 8 (drill + shadowing) | 15-min reading |
| Wed | Math: 18.06 Unit III (orthogonality) | CE: Beej's C Ch10 (linked lists) | German: A1 Unit 9 (grammar + 6 sentences) | 15-min reading |
| Thu | Quantum: IBM Lesson 3 (entanglement) | CE: Beej's C Ch11 (trees) | German: A1 Unit 9 (drill + shadowing) | 15-min reading |
| Fri | CP: 4 problems (complete search) | CE: Beej's C Ch12 (graphs) | German: A1 Unit 10 (grammar + 6 sentences) | 15-min reading |
| Sat | **Literature paper (3h, self-marked)** | CE: N2T Project 3 (integration) | German: A1 Unit 10 (drill + shadowing) | 15-min reading |
| Sun | **School paper (timed, self-marked)** | CE: Beej's C (review week) | German: A1 Unit 11 (grammar + 6 sentences) | 15-min reading |

### Week 4 (Mon 2026-12-28 – Sun 2027-01-03)

| Day | Morning | Afternoon | Evening | Night |
|---|---|---|---|---|
| Mon | CE: N2T Project 3 (final integration) | Math: 18.06 Unit III (projections) | German: A1 Unit 11 (drill + shadowing) | 15-min reading |
| Tue | CE: N2T (review + documentation) | Math: 18.06 Unit III (eigenvalues) | German: A1 Unit 12 (grammar + 6 sentences) | 15-min reading |
| Wed | Math: 18.06 Unit IV (determinants) | CE: Beej's C (review + ASan audit) | German: A1 Unit 12 (drill + shadowing) | 15-min reading |
| Thu | Quantum: IBM Lesson 4 (algorithms) | CE: Beej's C (final review) | German: A1 Unit 13 (grammar + 6 sentences) | 15-min reading |
| Fri | CP: 4 problems (greedy) | CE: N2T (final review) | German: A1 Unit 13 (drill + shadowing) | 15-min reading |
| Sat | **Literature paper (3h, self-marked)** | CE: (light review) | German: A1 Unit 14 (grammar + 6 sentences) | 15-min reading |
| Sun | **School paper (timed, self-marked)** | CE: (light review) | German: A1 Unit 14 (drill + shadowing) | 15-min reading |

### Month 1 Completion Criteria

- [ ] Nand2Tetris Projects 1–3 complete (all .tst pass)
- [ ] Beej's C Ch1–12 read with working programs (ASan-clean)
- [ ] 18.06 Units I–IV complete with problem sets
- [ ] 18.01 review complete (Ch1–12)
- [ ] German A1 Units 1–14 complete with 6-sentence outputs
- [ ] IBM Quantum Lessons 1–4 complete
- [ ] 4 CP sittings × 4 problems = 16 problems solved
- [ ] 4 Literature papers self-marked
- [ ] 4 School papers self-marked
- [ ] 28 nights of 15-min reading completed

---

## 5. Website Final Output Plan

### Phase 1: Publish approved documents (can start now)

| Document | Source | Destination | Status |
|---|---|---|---|
| Curriculum map | `degree/curriculum-map.md` | `website/editions/curriculum-map.md` | Needs sanitisation + review |
| Prerequisite graph | `degree/prerequisite-graph.md` | `website/editions/prerequisite-graph.md` | Needs sanitisation + review |
| Curriculum Bible | `governance/00-curriculum-bible.md` | `website/editions/curriculum-bible.md` | Needs sanitisation + review |

### Phase 2: Learner-facing improvements (after Phase 1)

1. Course map sidebar (from YAML course map in course template)
2. Session stepper UI (numbered steps with resource links)
3. Admonition rendering (warning/danger/note banners)
4. Layer visibility (learner vs authoring)
5. Resource link prominence (RES-ID → clickable)
6. "Next/Previous session" buttons (anchor URLs)

### Phase 3: Full publication (after all course specs approved)

1. Publish all 45 course specifications as editions
2. Publish all learning materials
3. Full Zensical build + validation
4. GitHub Pages deployment

---

## 6. Immediate Next Actions

1. **Approve Bible** (`programme/00-bible.md`) — prerequisite for Month 1
2. **Write Month 1 plan** (`programme/01-first-month.md`) — four weeks, Mon 2026-12-07
3. **Begin course spec completion** — 25 remaining Stage-6 packages
4. **Publish curriculum map + prerequisite graph** as website editions
5. **Update publication manifest** with new entries

---

## 7. Risk Register

| Risk | Mitigation |
|---|---|
| Bible not approved → Month 1 blocked | Prioritise Bible approval; Month 1 is the immediate deliverable after |
| Course specs too many (25 remaining) | Follow prerequisite order; foundations first |
| Website templates withheld | Review templates for public release separately |
| Month 1 too ambitious (Week 4 cramming) | Use realistic unit sizes; collapse priority order |
| Quantum prerequisites not met | Month 1 quantum = IBM + math only; no 8.04 until 8.02+18.02 |
| No time estimates in learner content | Use bounded-output terms (units, sessions, assessments, artefacts) |

---

*This plan is a draft. It requires programme-owner approval before execution.*