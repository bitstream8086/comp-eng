
# Month 1 — 4-Week Ordered Plan

**Mode:** Standard (§11.3, §15.2). If a week collapses, switch to Minimum per §15.2 and carry displaced blocks forward per §2.2.

**Duration:** 4 weeks (Weeks 1–4). Assume school vacation: **all days are Holi Day defaults** unless attendance changes. If a day's attendance flips to School Day, apply the attendance-flip rule (§2.2) — that day's technical block rotates to the next available Holi Day; no block is dropped, only re-timed. If no open slot remains without exceeding the two-technical-block daily limit, the displaced block carries to the first available Holi Day of the following week and remains outstanding until completed.

**Dates:** Four weeks, approximate. The user supplies the exact start date; treat "Week 1 Day 1" as the first day of Month 1. ISO dates in `programme/tracker.csv` are filled from the actual calendar.

**Literature header notes (read before Week 1):**
- **No *Prince and the Pauper* (P&P) questions on any Saturday paper in Weeks 1–4.** The P&P midpoint gate (Chapters 16–17) is reached only on **Sunday of Week 4**, after that Saturday's paper. Saturday papers therefore test the poetry groups, previously covered prose/drama, and *Wave*/*Twilight of a Crane* once read.
- *Wave* (if still unread) is read in **Week 1**; *Twilight of a Crane* (if still unread) is read in **Week 2**. If either has already been read, skip that reading task; its paper-question prerequisite is satisfied.
- *The Vendor of Sweets* is deferred indefinitely (§7.2).
- Weekly P&P themes: Week 1 identity, Week 2 disguise, Week 3 power, Week 4 recognition.

**Standard weekly technical allocation (§11.3):** CE = 4 blocks (Mon A, Tue B, Fri C, Sun integration); CP = 1.5 (Fri full 2 problems, Sun short 2 problems); Quantum = 1.5 (Thu full, Sat short); Mathematics = 1 (Wed only). Total = 8 blocks. No stream sits in a slot not named in §11.3.

**Self-marking:** All papers are handwritten, closed-book, sat at official duration, and self-marked by the user the same weekend. Scores and the top two error patterns are logged in `programme/tracker.csv`. No AI marking, no AI-generated model papers.

---

## Month overview

| Week | Lit focus | CE-A (Mon) | CE-B (Tue) | CE-C (Fri) | Sun integration | Math (Wed) | Quantum (Thu / Sat) | CP (Fri / Sun) | School paper (Sun) | German |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P&P Ch 1–4; Wave (if unread) | N2T Project 1 (Not, And, Or, Xor) | Beej Ch 2–3 (Hello World, variables, functions) | Logisim rebuild of Project 1 components | Understanding: why Project 1's Mux works, with truth table | 18.01SC differentiation | IBM C1 L1 Single Systems / Sat short review | 2 problems CPH complexity-sorting / 2 upsolved | Mathematics | Stage 1 |
| 2 | P&P Ch 5–8; Twilight (if unread) | N2T Project 1 finish (Mux, DMux, `.tst` pass) | Beej Ch 4–6 (pointers, arrays) | Logisim rebuild continues | Transfer: C program mirroring Project 1 Mux with boolean ops | 18.01SC integration (by parts, substitution) | IBM C1 L2 Multiple Systems / Sat short review | 2 problems sorting-searching / 2 upsolved | Science | Stage 1 |
| 3 | P&P Ch 9–12 | N2T Project 2 start (HalfAdder, FullAdder) | Beej Ch 7–8 (strings, structs) | Logisim rebuild continues | Logisim `Mux16` from Project 1 passed `.tst` | 18.01SC Taylor series | IBM C1 L3 Circuits / Sat short review | 2 problems / 2 upsolved | History | Stage 2 |
| 4 | P&P Ch 13–17 (midpoint gate Sun) | N2T Project 2 continues (Add16; ALU extends to Month 2) | Beej Ch 9–10 (file I/O, typedef) | Logisim rebuild continues | Connecting A & B: reconcile ALU control-bit semantics vs Beej bitwise ops | 18.01SC review/consolidation (18.06SC preview only if CE needs it) | IBM C1 L4 Entanglement in Action / Sat short review | 2 problems (or Codeforces round) / 2 upsolved | BAS | Stage 2 |

---

## Week-by-week day-by-day plan

### Week 1

**Literature:** P&P Ch 1–4 nightly (identity, birth, class). *Wave* read this week if still unread. Character notebook: one-line note per chapter for Tom Canty, Edward Tudor, Miles/John/Hugh Canty/Hendon as they appear; 2–3 quotations per chapter with chapter/page ref. Saturday paper tests Nature poetry group + previously covered prose/drama + *Wave* if read. No P&P questions.

**Week 1 completion criteria:**
- N2T Project 1 gates Not/And/Or/Xor attempted; Mux/DMux started.
- Beej Ch 2–3 programs compile clean with the §3.2 baseline flags and run under `gdb`.
- 18.01SC differentiation rules practised on RC-relevant examples.
- IBM Quantum Course 1 Lesson 1 completed with a local `qiskit-aer` script and 3-sentence interpretation; readiness check attempted.
- German Stage 1 sitting held every day; 8–10 sentence paragraph by Sunday.
- French sittings 1–2 completed.
- English: Style L1 rewrite 150–250 words (Fri); one pronunciation recording (Sat); one 350–500 word Writing Craft piece (Sun); 3 Lexicon entries recorded.
- Saturday Literature paper sat, self-marked, score + top two error patterns logged.
- Sunday Mathematics paper sat, self-marked, logged; tracker.csv updated.

**Mon (Holi Day):**
1. CE-A — Nand2Tetris Project 1: implement `Not`, `And`, `Or`, `Xor` in the HDL; run supplied `.tst` scripts; explain each gate construction in the notebook.
2. German — Stage 1 sitting: one grammar unit (stem-changing verbs or nominative/accusative), one Schubert drill, 6 handwritten sentences, dialogue shadowing, 3 spoken Q&A.
3. 15-min reading — P&P Ch 1–4 (natural stopping point; aim to finish the week's range by Sunday).

**Tue (Holi Day):**
1. CE-B — Beej Ch 2 (Hello World, compilation, C versions) and Ch 3 (variables, types, operators, boolean ops, control flow): write 2–3 small programs, compile with `-std=c17 -Wall -Wextra -Wpedantic -Werror -g -fsanitize=address,undefined`, step in `gdb`.
2. German — Stage 1 sitting (as above).
3. French — sitting 1 (Language Transfer Tracks 1–6; Français interactif Ch 0–1): spoken synthesis, sound/spelling notes, 4 written greeting exchanges.
4. 15-min reading — P&P.

**Wed (Holi Day):**
1. Mathematics — 18.01SC review: differentiation rules, chain rule, implicit differentiation; apply to RC time-constant and divider examples.
2. German — Stage 1 sitting.
3. 15-min reading — P&P.

**Thu (Holi Day):**
1. Quantum — IBM Quantum Course 1 Lesson 1 (Single Systems): local `qiskit-aer` script mirroring the lesson; 3-sentence interpretation of state, operation, measurement.
   - Readiness check: manipulate a 2×2 complex matrix (multiply, inverse, eigenvalue) by hand. If this fails, pause Lessons 2+ and spend Weeks 2–4 on the readiness check (complex arithmetic, vectors, 2×2 matrices, inner products) before resuming Core.
2. German — Stage 1 sitting.
3. 15-min reading — P&P.

**Fri (Holi Day):**
1. CE-C — Logisim Evolution rebuild of Project 1 components (`Not`, `And`, `Or`, `Xor`, `Mux`, `DMux`) as a second-tool verification layer; save schematic to the portfolio repo.
2. CP — Friday full sitting: 2 problems from CPH complexity/sorting topics (CSES Introductory Problems), git-tracked `cp/<topic>/<problem>.cpp`, compiled with the §6 flags. (If a workable Codeforces Div. 3/4 round exists, replace with the contest; keep the 2-problem minimum solved/upsolved.)
3. German — Stage 1 sitting.
4. English — Syntax: *Style* Lesson 1 (Actions), paired with Purdue OWL mechanics rules matching errors in own drafts; rewrite 150–250 words of prior prose applying the lesson.
5. 15-min reading — P&P.

**Sat (Saturday):**
1. O/L Literature paper — 3h, closed book, handwritten: Nature poetry group + previously covered prose/drama + *Wave* if read. After self-marking, rewrite the weakest Paper II essay. No P&P questions.
2. Quantum — Saturday short block: cumulative review of Lesson 1 + one small notebook exercise (one script + 3-sentence interpretation).
3. German — review/grammar drill/spoken practice (Week 1 grammar tables + Schubert mixed drill).
4. French — sitting 2 (Language Transfer Tracks 1–6; Français interactif Ch 0–1): spoken synthesis, sound/spelling notes, 4 written greeting exchanges.
5. English — Speaking: Tim's Pronunciation Workshop (first feature unit on connected speech); record one unscripted Linux/engineering explanation covering 3 concrete concepts; note 2 phrasing/pronunciation fixes.
6. 15-min reading — P&P.

**Sun (Sunday):**
1. Timed school paper — Mathematics (Week 1 of the 8-week cycle), official duration, handwritten, closed-book; self-mark same day; log score + top two error patterns. Update `tracker.csv`.
2. CE integration — Understanding evidence: explain why Project 1's Mux construction works, with a truth table, in the user's own words; file as a portfolio write-up.
3. Mathematics — short block: 18.01SC problem-set continuation/just-in-time review.
4. CP — Sunday short sitting: 2 upsolved/review problems from Friday's set.
5. German — paragraph/grammar consolidation; weekly output: 8–10 sentence paragraph.
6. English — Writing Craft: one standalone 350–500 word piece, second pass for active verbs, rhythm, transitions.
7. 15-min reading — P&P.

---

### Week 2

**Literature:** P&P Ch 5–8 nightly (disguise, exchange, social position). *Twilight of a Crane* read this week if still unread. Character notebook + 2–3 quotations per chapter. Saturday paper tests Conflict poetry group + prose/drama + *Wave*/*Twilight* (once read). No P&P questions.

**Week 2 completion criteria:**
- N2T Project 1 complete: all Project 1 `.tst` scripts pass; Mux/DMux verified.
- Beej Ch 4–6 programs (pointers, arrays) compile clean and run under `gdb`/sanitizers; one leak-free `malloc`/`free` example.
- 18.01SC integration (by parts, substitution) practised on relevant examples.
- IBM Quantum Course 1 Lesson 2 completed with script + 3-sentence interpretation (or readiness-check work if Lesson 1 check failed).
- German Stage 1 daily sittings; 8–10 sentence paragraph.
- French sittings 3–4 completed.
- English: Style L2 rewrite; one pronunciation recording; one 350–500 word piece; 3 Lexicon entries.
- Saturday Literature paper sat, self-marked, logged.
- Sunday Science paper sat, self-marked, logged; tracker.csv updated.

**Mon (Holi Day):**
1. CE-A — Nand2Tetris Project 1 finish: `Mux`, `DMux`, multiway variants; run all supplied Project 1 `.tst` scripts until pass; explain the gate constructions.
2. German — Stage 1 sitting.
3. 15-min reading — P&P Ch 5–8.

**Tue (Holi Day):**
1. CE-B — Beej Ch 4 (functions: calls, parameters, prototypes, return values) and Ch 5 (pointers: addresses, dereferencing, `NULL`, pointer parameters): small programs compiled with the baseline flags, inspected in `gdb`.
2. German — Stage 1 sitting.
3. French — sitting 3 (Language Transfer Tracks 7–12; Français interactif Ch 1–2): number/date drill, 5 `avoir`/negation sentences.
4. 15-min reading — P&P.

**Wed (Holi Day):**
1. Mathematics — 18.01SC: integration by parts and substitution; apply to circuit/energy examples.
2. German — Stage 1 sitting.
3. 15-min reading — P&P.

**Thu (Holi Day):**
1. Quantum — IBM Quantum Course 1 Lesson 2 (Multiple Systems): local `qiskit-aer` script + 3-sentence interpretation; or, if the Week 1 readiness check failed, continue readiness-check work (2×2 complex matrices, vectors, inner products) and defer Lesson 2.
2. German — Stage 1 sitting.
3. 15-min reading — P&P.

**Fri (Holi Day):**
1. CE-C — Logisim Evolution: rebuild Project 1 components (or begin Project 2 component scaffolding) as a second-tool verification layer; save to portfolio repo.
2. CP — Friday full sitting: 2 problems from CPH sorting/searching topics (CSES Sorting and Searching), git-tracked; or Codeforces Div. 3/4 round if workable.
3. German — Stage 1 sitting.
4. English — Syntax: *Style* Lesson 2 (Characters/Actors), Purdue OWL pairing; rewrite 150–250 words.
5. 15-min reading — P&P.

**Sat (Saturday):**
1. O/L Literature paper — 3h, closed book: Conflict poetry group + previously covered prose/drama + *Wave*/*Twilight* if read. Self-mark; rewrite weakest Paper II essay.
2. Quantum — Saturday short block: cumulative review of Lesson 2 + notebook exercise.
3. German — review/grammar drill/spoken practice.
4. French — sitting 4 (Language Transfer Tracks 7–12; Français interactif Ch 1–2): number/date drill, 5 `avoir`/negation sentences.
5. English — Speaking: Tim's Pronunciation Workshop (next feature unit); one recording; note 2 fixes.
6. 15-min reading — P&P.

**Sun (Sunday):**
1. Timed school paper — Science, official duration; self-mark; log score + top two error patterns. Update `tracker.csv`.
2. CE integration — Transfer evidence: write a short C program that mirrors Project 1's Mux using boolean operators; compile clean; explain the connection between the HDL gate and the C expression.
3. Mathematics — short block: 18.01SC problem-set continuation.
4. CP — Sunday short sitting: 2 upsolved/review problems from Friday's set.
5. German — paragraph/grammar consolidation; 8–10 sentence paragraph.
6. English — Writing Craft: one standalone 350–500 word piece, second pass.
7. 15-min reading — P&P.

---

### Week 3

**Literature:** P&P Ch 9–12 nightly (power, vulnerability, justice). Character notebook + 2–3 quotations per chapter. Saturday paper tests Society poetry group + prose/drama + *Wave*/*Twilight*. No P&P questions.

**Week 3 completion criteria:**
- N2T Project 2 started: HalfAdder and FullAdder implemented and passing `.tst`.
- Beej Ch 7–8 programs (strings, structs) compile clean; one struct-based mini-program with file read/write prep.
- 18.01SC Taylor series practised.
- IBM Quantum Course 1 Lesson 3 completed with script + 3-sentence interpretation (or readiness-check work).
- German Stage 2 started: modal verbs + Satzklammer, separable prefixes, imperative, time prepositions; 12-sentence paragraph by Sunday.
- French sittings 5–6 completed.
- English: Style L3 rewrite; one pronunciation recording; one 350–500 word piece; 3 Lexicon entries.
- Saturday Literature paper sat, self-marked, logged.
- Sunday History paper sat, self-marked, logged; tracker.csv updated.

**Mon (Holi Day):**
1. CE-A — Nand2Tetris Project 2 start: `HalfAdder`, `FullAdder`; run supplied `.tst`; explain carry propagation.
2. German — Stage 2 sitting: modal verbs + Satzklammer, separable-prefix verbs, imperative, time prepositions; one grammar unit, one Schubert drill, 6 handwritten sentences, shadowing, 3 spoken Q&A.
3. 15-min reading — P&P Ch 9–12.

**Tue (Holi Day):**
1. CE-B — Beej Ch 7 (strings: termination, length, copying) and Ch 8 (structs: declaration, initialisation, passing, returning): mini-programs compiled with the baseline flags, inspected in `gdb`.
2. German — Stage 2 sitting.
3. French — sitting 5 (Language Transfer Tracks 13–18; Français interactif Ch 2): 6 `-er` sentences, short comprehension notes.
4. 15-min reading — P&P.

**Wed (Holi Day):**
1. Mathematics — 18.01SC: Taylor series (expansion, radius, application to small-signal/RC approximations).
2. German — Stage 2 sitting.
3. 15-min reading — P&P.

**Thu (Holi Day):**
1. Quantum — IBM Quantum Course 1 Lesson 3 (Quantum Circuits): local `qiskit-aer` script + 3-sentence interpretation; or readiness-check work if still needed.
2. German — Stage 2 sitting.
3. 15-min reading — P&P.

**Fri (Holi Day):**
1. CE-C — Logisim Evolution: rebuild Project 1/2 components (or `Add16` scaffolding) as second-tool verification; save to portfolio repo.
2. CP — Friday full sitting: 2 problems (CSES Introductory/Sorting and Searching or CPH Ch 1–2); git-tracked; or Codeforces round if workable.
3. German — Stage 2 sitting.
4. English — Syntax: *Style* Lesson 3 (Cohesion/Coherence), Purdue OWL pairing; rewrite 150–250 words.
5. 15-min reading — P&P.

**Sat (Saturday):**
1. O/L Literature paper — 3h, closed book: Society poetry group + previously covered prose/drama + *Wave*/*Twilight*. Self-mark; rewrite weakest Paper II essay.
2. Quantum — Saturday short block: cumulative review of Lesson 3 + notebook exercise.
3. German — review/grammar drill/spoken practice (Stage 2 grammar tables + Schubert drill).
4. French — sitting 6 (Language Transfer Tracks 13–18; Français interactif Ch 2): 6 `-er` sentences, comprehension notes.
5. English — Speaking: Tim's Pronunciation Workshop (next feature unit); one recording; note 2 fixes.
6. 15-min reading — P&P.

**Sun (Sunday):**
1. Timed school paper — History, official duration; self-mark; log score + top two error patterns. Update `tracker.csv`.
2. CE integration — Logisim implementation: `Mux16` built from Project 1 primitives, supplied `.tst` passing; screenshot/capture filed in portfolio.
3. Mathematics — short block: 18.01SC problem-set continuation.
4. CP — Sunday short sitting: 2 upsolved/review problems from Friday's set.
5. German — paragraph/grammar consolidation; 12-sentence paragraph.
6. English — Writing Craft: one standalone 350–500 word piece, second pass.
7. 15-min reading — P&P.

---

### Week 4

**Literature:** P&P Ch 13–17 nightly (recognition, identity, midpoint reversal). Midpoint gate reached **Sunday** (after Saturday's paper). Character notebook + 2–3 quotations per chapter. Saturday paper tests Life poetry group + prose/drama + *Wave*/*Twilight*. **No P&P questions** — midpoint gate not yet reached at Saturday.

**Week 4 completion criteria:**
- N2T Project 2 advanced: `Add16` implemented; ALU may extend into Month 2 (do not force completion).
- Beej Ch 9–10 programs (file I/O, typedef) compile clean; one multi-file or file-read/write program with `Makefile`.
- 18.01SC review/consolidation complete; 18.06SC preview only if CE work needs it.
- IBM Quantum Course 1 Lesson 4 completed with script + 3-sentence interpretation (or readiness-check work).
- German Stage 2: 12-sentence paragraph + unscripted monologue answering 5 self-written prompts by Sunday.
- French sittings 7–8 completed; end-of-trial verdict recorded Sunday using the three-criterion rule.
- English: Style L4 rewrite; one pronunciation recording; one 350–500 word piece; 3 Lexicon entries.
- Saturday Literature paper sat, self-marked, logged.
- Sunday BAS paper sat, self-marked, logged; tracker.csv updated with French verdict.

**Mon (Holi Day):**
1. CE-A — Nand2Tetris Project 2 continues: `Add16`; run supplied `.tst`; explain ALU control bits. ALU may extend into Month 2 — do not force completion.
2. German — Stage 2 sitting.
3. 15-min reading — P&P Ch 13–17.

**Tue (Holi Day):**
1. CE-B — Beej Ch 9 (file I/O: `FILE*`, text/binary read/write, EOF) and Ch 10 (`typedef`): programs compiled with the baseline flags; one `Makefile` project with separate compilation.
2. German — Stage 2 sitting.
3. French — sitting 7 (Language Transfer Tracks 19–24; Français interactif Ch 3): 5 descriptive sentences, spoken self-introduction prep.
4. 15-min reading — P&P.

**Wed (Holi Day):**
1. Mathematics — 18.01SC review/consolidation (derivatives, integration, Taylor); 18.06SC preview only if CE work needs it (e.g., for the Quantum readiness check). Do not launch 18.02 or 18.03.
2. German — Stage 2 sitting.
3. 15-min reading — P&P.

**Thu (Holi Day):**
1. Quantum — IBM Quantum Course 1 Lesson 4 (Entanglement in Action): local `qiskit-aer` script + 3-sentence interpretation; or readiness-check work if still needed.
2. German — Stage 2 sitting.
3. 15-min reading — P&P.

**Fri (Holi Day):**
1. CE-C — Logisim Evolution: rebuild Project 1/2 components (or `Add16`/ALU scaffolding) as second-tool verification; save to portfolio repo.
2. CP — Friday full sitting: 2 problems (CSES or CPH); or a workable Codeforces Div. 3/4 round (keep 2-problem minimum solved/upsolved).
3. German — Stage 2 sitting.
4. English — Syntax: *Style* Lesson 4 (Emphasis/Concision), Purdue OWL pairing; rewrite 150–250 words.
5. 15-min reading — P&P.

**Sat (Saturday):**
1. O/L Literature paper — 3h, closed book: Life poetry group + previously covered prose/drama + *Wave*/*Twilight*. Self-mark; rewrite weakest Paper II essay. **No P&P questions** (midpoint gate reached Sunday).
2. Quantum — Saturday short block: cumulative review of Lesson 4 + notebook exercise.
3. German — review/grammar drill/spoken practice (Stage 2).
4. French — sitting 8 (Language Transfer Tracks 19–24; Français interactif Ch 3): 5 descriptive sentences + 6-sentence spoken self-introduction without notes.
5. English — Speaking: Tim's Pronunciation Workshop (next feature unit); one recording; note 2 fixes.
6. 15-min reading — P&P.

**Sun (Sunday):**
1. Timed school paper — BAS, official duration; self-mark; log score + top two error patterns. Update `tracker.csv`.
2. CE integration — Connecting A and B: reconcile ALU control-bit semantics between the Nand2Tetris spec and Beej Ch 2–6 bitwise operators; write a short note in the portfolio.
3. Mathematics — short block: 18.01SC problem-set continuation.
4. CP — Sunday short sitting: 2 upsolved/review problems from Friday's set.
5. German — paragraph/grammar consolidation; weekly output: 12-sentence paragraph + unscripted monologue answering 5 self-written prompts.
6. English — Writing Craft: one standalone 350–500 word piece, second pass.
7. French end-of-trial verdict: record in `tracker.csv` using the three-criterion rule (German did not slip; sittings started willingly; Tracks 1–24 recallable aloud). Retain only if all three hold; continuation at one sitting/week after Month 1 is the user's choice, not automatic.
8. 15-min reading — P&P (midpoint gate reached; P&P may now appear in future papers).

---

## Month 1 completion summary

At the end of Month 1 the following should be true:

- **CE-A:** Nand2Tetris Project 1 complete (all `.tst` pass); Project 2 in progress (HalfAdder, FullAdder, Add16 attempted; ALU may extend into Month 2). Logisim rebuild of Project 1/2 components saved to the portfolio repo.
- **CE-B:** Beej Ch 2–10 attempted with concrete programs; at least one program per chapter compiles clean under the §3.2 baseline flags and runs under `gdb`; one `Makefile` multi-file or file I/O project.
- **CE-C/integration:** four Sunday integration outputs filed (Understanding, Transfer, Logisim `Mux16`, ALU control-bit reconciliation).
- **Mathematics:** 18.01SC review (differentiation, integration, Taylor) complete; 18.06SC preview only if CE work required it; 18.02/18.03 not launched.
- **Quantum:** IBM Quantum Course 1 Lessons 1–4 completed with local `qiskit-aer` scripts and 3-sentence interpretations, OR the readiness check completed and Lessons 1–N completed with the remainder carried forward; no MIT 8.04 physics in Month 1.
- **CP:** 8 Friday problems + 8 Sunday upsolved/review problems attempted (16 total) from CPH Ch 1–2 topics, git-tracked; optional Codeforces round substituted where workable.
- **School:** 4 timed papers sat and self-marked (Mathematics, Science, History, BAS) with scores and top two error patterns logged.
- **Literature:** P&P Ch 1–17 read; character notebook and quotation collection maintained; 4 Saturday Literature papers sat and self-marked; Wave/Twilight read if previously unread; midpoint gate reached.
- **German:** Stage 1 (Weeks 1–2) and Stage 2 (Weeks 3–4) completed with daily sittings; weekly paragraphs produced; Stage 2 monologue attempted.
- **French:** 8 trial sittings completed; end-of-trial verdict recorded Sunday Week 4 per the three-criterion rule.
- **English:** 4 Friday Syntax sessions (Style L1–4), 4 Saturday Speaking sessions, 4 Sunday Writing Craft pieces (350–500 words), 12 Lexicon entries recorded.
- **Reading:** 15-min nightly reading maintained across all 28 days.
- **Tracker:** `programme/tracker.csv` updated each Sunday with one row per active stream.

---

## Tracker rows (fill each Sunday)

Streams to be filled in `programme/tracker.csv` each Sunday: `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, `SCHOOL`.

Schema (§10.4):

```csv
week,dates,stream,output,status,paper_score,error_pattern_1,error_pattern_2,notes
```

- `week`: 1–4.
- `dates`: ISO range `YYYY-MM-DD..YYYY-MM-DD` for that week.
- `stream`: one of `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, `SCHOOL`.
- `output`: concrete units completed (e.g., `N2T P1 .tst pass; Beej Ch 2-3; IBM C1 L1 script`).
- `status`: `done`, `partial`, `paused`, or `dropped`.
- `paper_score`: self-marked score/total for that week's paper (Literature on Saturday, school subject on Sunday), or blank if no paper.
- `error_pattern_1` / `error_pattern_2`: primary/secondary recurring error patterns from papers.
- `notes`: brief observation, capacity mode, or hardware-fund note (e.g., `Standard mode; French verdict pending`).

One row per active stream per week. Streams paused or dropped that week are still recorded with `status: paused` or `status: dropped` and a brief note.

---

Month 1 ready for approval audit.
