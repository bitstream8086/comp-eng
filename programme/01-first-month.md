# First Month Plan

**Mon 2026-12-07 → Sun 2027-01-03 · 4 weeks · Rules in [`00-bible.md`](00-bible.md)**

All four weeks fall inside the Sri Lankan school year-end vacation (Dec 5, 2026 – Jan 3, 2027), before Grade 11 Term 1 opens on **Mon 2027-01-04**. Holiday Rhythm applies throughout Month 1.

---

## Month Overview

| Week | Dates | Literature (Sat 3h Paper) | CE (Hardware + C) | Math (18.01 Review + 18.06SC) | Quantum (60% Physics / 40% Qiskit) | CP (Fri, 4 Problems) | School Papers (Sun) |
|---|---|---|---|---|---|---|---|
| **1** | Dec 7–13 | *Wave* · Nature poems · *VoS* Ch 6–8 | N2T P1 (basic gates) · Beej Ch 1–2 + `gdb` | **18.01 Review:** Differentiation, Integration & Taylor · 18.06 L1–2 + PS1 start | **Phase 1:** 8.04 L1–2 (2-state superposition) · IBM Lesson 1 + `qiskit-aer` | CPH Ch 1–2 · CSES Intro (4) | History |
| **2** | Dec 14–20 | *Twilight of a Crane* · Conflict poems · *VoS* Ch 9–11 | N2T P1 done + P2 start · Beej Ch 3–4 | **18.01 Review:** Complex exponentials ($e^{i\theta}$) & separable ODEs · 18.06 L3 + PS1 finish | **Phase 1:** 8.04 PSet 1 (finite-state) · IBM Lesson 2 (Bell states in Qiskit) | CPH Ch 3–4 · Sorting/Maps (4) | Mathematics · ICT |
| **3** | Dec 21–27 | Finish *VoS* · *Prince & Pauper* Ch 1–6 · Society poems | N2T P2 (ALU passing) · Beej Ch 5 (pointers) | 18.06 L4–5 ($A=LU$, $R^n$) + PS2 start | **Phase 2** *(unlocked by 18.01 + 18.06)*: 8.04 L3–4 (wavefunctions/Fourier) · IBM Lesson 3 | CPH Ch 5 · Complete Search (4) | Science · Buddhism |
| **4** | Dec 28–Jan 3 | *Prince & Pauper* Ch 7–14 · Life & Humour poems · Full mock | N2T P3 (RAM8–PC) · Beej Ch 6–12 (`malloc`) | 18.06 L6 (column/nullspace) + PS2 finish | **Phase 2:** 8.04 L5–6 (operators/wavepacket script) · IBM Lesson 4 (CHSH/teleport) | CPH Ch 6 · Greedy / weak-topic (4) | BAS · Sinhala (I–III) |

---

## Week 1 · Dec 7–13 · 18.01 Refresh, Unread Prose, and Toolchain

**Literature across the week:** *Wave* (unread prose) · Nature poems (*To the Nile*, *A Bird Came Down the Walk*, *The Eagle*, *To the Evening Star*) · *The Vendor of Sweets* Ch 6–8 in nightly 15-min reading.

**German Early A1 (all week):** Stem-changing present verbs (*fahren, lesen, sprechen, sehen*) and nominative vs. accusative articles (*der/die/das/ein/kein*) via *Grimm Grammar* (`https://coerll.utexas.edu/dib/`), *mein-deutschbuch.de*, Schubert *Online-Aufgaben A1* (`https://aufgaben.schubert-verlag.de/`: *Verben im Präsens*, *Artikel/Akkusativ*), *Deutsch im Blick* Ch 1 dialogues, and *Dino lernt Deutsch: Café in Berlin* Ch 1–2.

**Monday (Dec 7)**
1. **School — History:** 1 chapter + source/end questions.
2. **CE — Digital Hardware:** Verify JDK, `gcc`, `gdb`, Nand2Tetris tools/Web IDE (`https://nand2tetris.github.io/web-ide`), and Logisim Evolution on EndeavourOS; read Nand2Tetris Ch 1; build and pass `.tst` for `Not`, `And`, `Or`, `Xor`, `Mux`, `DMux`.
3. **German:** *Grimm Grammar* stem-changing verbs + Schubert *Verben im Präsens* drill + 6 hand-written sentences + *Deutsch im Blick* Ch 1 audio shadowing & 3 spoken Q&A.
4. **English (Syntax):** *Style: Lessons in Clarity and Grace* Lesson 1 (Actions) + Purdue OWL verb check; rewrite 150 words of past writing.
5. **15-min reading:** *The Vendor of Sweets* Ch 6.

**Tuesday (Dec 8)**
1. **School — Science:** 1 chapter + textbook exercises.
2. **CE — Systems C:** Beej Ch 1–2 (`https://beej.us/guide/bgc/`); compile temperature table + prime sieve with `-std=c17 -Wall -Wextra -Werror -g -fsanitize=address,undefined`; step both in `gdb`.
3. **German:** *mein-deutschbuch.de* nominative articles + Schubert *Artikel* drill + 6 sentences + *Café in Berlin* Ch 1 with audio shadowing.
4. **French (Sitting 1):** Language Transfer Tracks 1–3 (`https://www.languagetransfer.org`) + *Français interactif* (`https://laits.utexas.edu/fi/`) Chapitre 0 alphabet, accents, nasal vowels, and liaison audio.
5. **English (Speaking):** Shadow 1 BBC *Tim's Pronunciation Workshop* clip (`https://www.bbc.co.uk/learningenglish/`) + record a 2-min unscripted summary of today's C/Science work; verify uncertain pronunciation in Oxford Learner's Dictionary.
6. **15-min reading:** *The Vendor of Sweets* Ch 7.

**Wednesday (Dec 9)**
1. **School — BAS:** Syllabus/class topic study (no fixed chapter quota).
2. **Mathematics (18.01 Review + 18.06SC):** Work 18.01SC (`https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/`) review problems on chain rule, integration by substitution/parts, and Taylor expansions; then watch 18.06SC (`https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/`) Lectures 1–2 (*Geometry of Linear Equations*, *Elimination*) and start PS1.
3. **German:** *Grimm Grammar* accusative case (*den/einen*) + Schubert *Akkusativ* drill + 6 sentences + *Deutsch im Blick* Ch 1 dialogue shadowing.
4. **English (Lexicon):** Select 3 phrases from this week's reading, verify nuance in Oxford Learner's Dictionary, enter source sentence + 2 original sentences each in Lexicon Notebook.
5. **15-min reading:** *The Vendor of Sweets* Ch 8.

**Thursday (Dec 10)**
1. **School — Buddhism:** Syllabus/class topic study (no fixed chapter quota).
2. **Quantum (Phase 1 — Finite-State):** MIT 8.04 (`https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2013/`) Lectures 1–2 (Mach-Zehnder / Stern-Gerlach superposition, 2-state complex amplitudes). Set up Python `venv` with `qiskit` + `qiskit-aer`; complete IBM Learning Course 1 Lesson 1 (`https://learning.quantum.ibm.com/course/basics-of-quantum-information`, *Single Systems*) locally.
3. **German:** *Café in Berlin* Ch 2 + audio shadowing + 6 written sentences + 3 spoken Q&A.
4. **English (Speaking):** Shadow 90s clip + record 2-min unscripted explanation of two-state quantum superposition vs. classical coins.
5. **15-min reading:** Non-school literary prose/non-fiction.

**Friday (Dec 11)**
1. **School — ICT:** Syllabus/class topic study (no fixed chapter quota).
2. **Literature re-read:** *Wave* + Nature poems refreshed before Saturday.
3. **Competitive Programming:** CPH (`https://cses.fi/book/book.pdf`) Ch 1–2 + USACO Bronze Intro (`https://usaco.guide/`); solve **4** CSES Introductory Problems (`https://cses.fi/problemset/`) in `cp/intro/`.
4. **German:** Easy German (`https://www.youtube.com/@EasyGerman`) 1 A1 clip (shadowing) + week's sentence review aloud.
5. **15-min reading:** *The Vendor of Sweets*.

**Saturday (Dec 12)**
1. **O/L Literature Paper (3 hours, closed book, handwritten):** Full baseline paper (*Vendor of Sweets* for Fiction; *Wave* & Nature included).
2. **Self-mark & rewrite:** Mark yourself same day; rewrite lowest-scoring Paper II essay.
3. **German:** Review Week 1 grammar tables + Schubert mixed A1 present/accusative drill + 6 sentences.
4. **French (Sitting 2):** Language Transfer Tracks 4–6 + *Français interactif* Chapitre 1 greetings, silent finals, *vous/tu* dialogues + 4 written exchanges.
5. **15-min reading:** Non-school book.

**Sunday (Dec 13)**
1. **School — Sinhala:** Parts I & II syllabus study + Part III 1 chapter.
2. **Timed School Paper:** **History** → self-mark same day and log score + top 2 error patterns.
3. **German weekly paragraph:** Write 8–10 sentences on your daily routine using stem-changing verbs and accusative objects; self-check verb position and endings.
4. **English (Writing Craft):** Write 350–450 words explaining matrix elimination or logic gates clearly without jargon; edit pass with *The Elements of Style*.
5. **Tracker:** Fill Week 1 row in `programme/tracker.csv` (freeform diary notes only if needed).
6. **15-min reading:** Nightly reading.

**Week 1 done means:** *Wave* completed · 6 basic gates passing · 2 C programs verified in `gdb` · 18.01 differentiation/integration/Taylor review done + 18.06 L1–2 & PS1 started · 8.04 L1–2 + IBM Lesson 1 running locally · 4 CSES problems committed · History & Lit papers sat and self-marked · French sittings 1–2 done.

---

## Week 2 · Dec 14–20 · Complex Calculus Warm-Up, ALU Start, and Unread Drama

**Literature across the week:** *Twilight of a Crane* (unread drama) · Conflict poems (*War is Kind*, *The Terrorist, He's Watching*, *Farewell to Barn and Stack and Tree*, *Breakfast*) · *The Vendor of Sweets* Ch 9–11 in nightly 15-min reading.

**German Early A1 (all week):** Negation (*nicht* vs. *kein*), W-questions, yes/no inversion, and V2 word order via *Grimm Grammar*, Schubert *Online-Aufgaben A1* (*Negation*, *Satzbau/Fragen*), *Deutsch im Blick* Ch 2, and *Café in Berlin* Ch 3–4.

**Monday (Dec 14)**
1. **School — History:** Next chapter + questions.
2. **CE — Digital Hardware:** Finish Nand2Tetris Project 1 (`Not16..DMux8Way`) and build Project 2 `HalfAdder`, `FullAdder`.
3. **German:** *Grimm Grammar* negation + Schubert *Negation* drill + 6 sentences + *Deutsch im Blick* Ch 2 dialogue shadowing.
4. **English (Syntax):** *Style* Lesson 2 (Characters) + Purdue OWL clause clarity; rewrite 150 words from History/Lit writing.
5. **15-min reading:** *The Vendor of Sweets* Ch 9.

**Tuesday (Dec 15)**
1. **School — Science:** Next chapter + exercises.
2. **CE — Systems C:** Beej Ch 3–4 (functions, arrays, strings); write `my_strlen`, `my_reverse`, and `stdin` word/line counter compiled with ASan/UBSan; inspect bounds in `gdb`.
3. **German:** *mein-deutschbuch.de* W-questions & V2 inversion + Schubert *Satzbau* drill + 6 sentences + *Café in Berlin* Ch 3 audio shadowing.
4. **French (Sitting 3):** Language Transfer Tracks 7–9 + *Français interactif* Chapitre 1 numbers 0–60, days/months, and *être* listening drills.
5. **English (Speaking):** Shadow BBC *Tim's Pronunciation Workshop* clip + 2-min unscripted summary of *Twilight of a Crane* opening conflict.
6. **15-min reading:** *The Vendor of Sweets* Ch 10.

**Wednesday (Dec 16)**
1. **School — BAS:** Syllabus/class study.
2. **Mathematics (18.01 Review + 18.06SC):** Complete 18.01SC review drills on Euler's formula/complex exponentials ($e^{i\theta}$) and separable first-order ODEs (**unlocks 8.04 wavefunctions next week**); finish 18.06SC PS1, then watch Lecture 3 (*Multiplication & Inverse Matrices*).
3. **German:** *Café in Berlin* Ch 4 + audio shadowing + 6 translation/original sentences + 3 spoken Q&A.
4. **English (Lexicon):** 3 contextual entries from reading + 2 original sentences each in Lexicon Notebook.
5. **15-min reading:** *The Vendor of Sweets* Ch 11.

**Thursday (Dec 17)**
1. **School — Buddhism:** Syllabus/class study.
2. **Quantum (Phase 1 — Finite-State):** Work MIT 8.04 finite-state / superposition problems from PSet 1. Complete IBM Learning Course 1 Lesson 2 (*Multiple Systems* — tensor products, CNOT, Bell states) and build all 4 Bell states + histograms in local `qiskit-aer`.
3. **German:** *Deutsch im Blick* Ch 2 second video/dialogue + Schubert mixed V2 drill + 6 sentences.
4. **English (Speaking):** Shadow 90s clip + 2-min unscripted recording explaining tensor products vs. classical joint states.
5. **15-min reading:** Non-school reading.

**Friday (Dec 18)**
1. **School — ICT:** Syllabus/class study.
2. **Literature re-read:** *Twilight of a Crane* + Conflict poems refreshed.
3. **Competitive Programming:** CPH Ch 3–4 (Sorting, Data Structures); solve **4** CSES Sorting & Searching / USACO Bronze problems (or live Codeforces Div 3/4 contest).
4. **German:** Easy German 1 A1 clip (shadowing) + week's negation/V2 sentences aloud.
5. **15-min reading:** *The Vendor of Sweets*.

**Saturday (Dec 19)**
1. **O/L Literature Paper (3 hours, closed book, handwritten):** Full paper (*Twilight of a Crane*, Conflict poetry, *Vendor of Sweets*).
2. **Self-mark & rewrite:** Mark yourself same day; rewrite lowest-scoring Paper II essay.
3. **German:** Grammar review + 6 sentences contrasting *nicht* vs. *kein* + *Café in Berlin* Ch 3–4 re-listen.
4. **French (Sitting 4):** Language Transfer Tracks 10–12 + *Français interactif* Chapitre 2 *avoir*, *un/une/des*, and 5 written *ne…pas* sentences.
5. **15-min reading:** Non-school reading.

**Sunday (Dec 20)**
1. **School — Sinhala:** Parts I & II syllabus study + Part III 1 chapter.
2. **Timed School Papers:** **Mathematics** (Grade 11 paper) + **ICT** → self-mark both same day (if long, shift ICT marking to Monday before History).
3. **German weekly paragraph:** Write 10 sentences asking/answering preferences using *nicht*/*kein* and V2 inversion; self-check.
4. **English (Writing Craft):** Write 400 words analyzing the central dramatic sacrifice in *Twilight of a Crane*; edit pass for active verbs and sentence rhythm.
5. **Tracker:** Fill Week 2 row in `programme/tracker.csv`.
6. **15-min reading:** Nightly reading.

**Week 2 done means:** *Twilight of a Crane* covered · N2T Project 1 done + adders started · 3 C string/array tools verified in `gdb` · 18.01 complex exponential/ODE review done + 18.06 PS1 & L3 done · Bell states running in Qiskit · 4 CP problems done · Maths, ICT & Lit papers sat and self-marked · French sittings 3–4 done.

---

## Week 3 · Dec 21–27 · ALU, Pointers, and Wave Quantum Mechanics Unlocked

**Literature across the week:** Finish *The Vendor of Sweets* · Start *The Prince and the Pauper* Ch 1–6 in nightly 15-min reading · Society poems (*Once Upon a Time*, *I Know Why the Caged Bird Sings*, *Richard Cory*, *Big Match, 1983*).

**German Early A1 (all week):** Modal verbs (*können, müssen, wollen, dürfen, sollen*) + *Satzklammer* (verb bracket) via *Grimm Grammar*, Schubert *Online-Aufgaben A1* (*Modalverben*), *Deutsch im Blick* Ch 3, and *Café in Berlin* Ch 5–6.

**Monday (Dec 21)**
1. **School — History:** Next chapter + questions.
2. **CE — Digital Hardware:** Complete Nand2Tetris Project 2 (`Add16`, `Inc16`, `ALU`) passing every test case in `ALU.tst`.
3. **German:** *Grimm Grammar* modals + Schubert *Modalverben* drill + 6 sentences + *Deutsch im Blick* Ch 3 dialogue shadowing.
4. **English (Syntax):** *Style* Lesson 3 (Cohesion & Coherence); rewrite 150 words fixing choppy transitions.
5. **15-min reading:** Finish remaining chapters of *The Vendor of Sweets*.

**Tuesday (Dec 22)**
1. **School — Science:** Next chapter + exercises.
2. **CE — Systems C:** Beej Ch 5 (pointers); implement pointer swap, array-pointer traversal, and `sum_array`; inspect addresses and dereferences in `gdb`.
3. **German:** *mein-deutschbuch.de* *Satzklammer* word order + 6 sentences + *Café in Berlin* Ch 5 audio shadowing.
4. **French (Sitting 5):** Language Transfer Tracks 13–15 + *Français interactif* Chapitre 2 regular *-er* verbs + *Tex's French Grammar* drill + 6 written *-er* sentences.
5. **English (Speaking):** Shadow BBC clip + 2-min unscripted recording walking through how the Hack ALU computes `x+y` vs. `x&y` using control bits.
6. **15-min reading:** Start *The Prince and the Pauper* Ch 1–2.

**Wednesday (Dec 23)**
1. **School — BAS:** Syllabus/class study.
2. **Mathematics (18.06SC):** Watch Lectures 4–5 (*Factorization into A = LU*, *Transposes, Permutations, Spaces $R^n$*); start PS2.
3. **German:** *Café in Berlin* Ch 6 + audio shadowing + 6 sentences + 3 spoken Q&A.
4. **English (Lexicon):** 3 contextual entries from reading + 2 original sentences each in Lexicon Notebook.
5. **15-min reading:** *The Prince and the Pauper* Ch 3.

**Thursday (Dec 24)**
1. **School — Buddhism:** Syllabus/class study.
2. **Quantum (Phase 2 — Wavefunctions & Circuits, unlocked by Week 2's 18.01 complex-exponential review + 18.06 matrix multiplication):** Watch MIT 8.04 Lectures 3–4 (wave-particle duality, wavefunctions, Fourier wavepackets) + finish 8.04 PSet 1. Complete IBM Course 1 Lesson 3 (*Quantum Circuits* — X, Y, Z, H, S, T, phase kickback) and verify gate matrix identities in Python/Qiskit.
3. **German:** Schubert *Modalverben* second exercise set + *Deutsch im Blick* Ch 3 audio shadowing + 6 sentences.
4. **English (Speaking):** Shadow 90s clip + 2-min unscripted summary of *The Vendor of Sweets* ending.
5. **15-min reading:** *The Prince and the Pauper* Ch 4.

**Friday (Dec 25)**
1. **School — ICT:** Syllabus/class study.
2. **Literature re-read:** Society poems + *The Vendor of Sweets* ending refreshed.
3. **Competitive Programming:** CPH Ch 5 (Complete Search); solve **4** CSES / USACO Bronze complete-search problems.
4. **German:** Easy German 1 A1 clip (shadowing) + week's modal sentences aloud.
5. **15-min reading:** *The Prince and the Pauper* Ch 5.

**Saturday (Dec 26)**
1. **O/L Literature Paper (3 hours, closed book, handwritten):** Full paper (Society poetry & *Vendor of Sweets* Fiction).
2. **Self-mark & rewrite:** Mark yourself same day; rewrite lowest-scoring Paper II essay.
3. **German:** Modal verb conjugation spot-check + 6 sentences + *Café in Berlin* Ch 5–6 re-listen.
4. **French (Sitting 6):** Language Transfer Tracks 16–18 + *Français interactif* Chapitre 2 definite articles (*le/la/l'/les*), gender agreement, and native video comprehension notes.
5. **15-min reading:** *The Prince and the Pauper* Ch 6.

**Sunday (Dec 27)**
1. **School — Sinhala:** Parts I & II syllabus study + Part III 1 chapter.
2. **Timed School Papers:** **Science** + **Buddhism** → self-mark both same day.
3. **German weekly paragraph:** Write 10 sentences describing weekend plans and obligations using modals + *Satzklammer*; self-check.
4. **English (Writing Craft):** Write 400 words comparing generational conflict in *The Vendor of Sweets* with a Society poem; edit pass.
5. **Tracker:** Fill Week 3 row in `programme/tracker.csv`.
6. **15-min reading:** Nightly reading.

**Week 3 done means:** *Vendor of Sweets* finished + *Prince & Pauper* Ch 1–6 read · Hack ALU passing `ALU.tst` · pointer programs verified in `gdb` · 18.06 L4–5 + PS2 started · 8.04 L3–4 + PSet 1 done + IBM Lesson 3 scripted · 4 complete-search CP problems done · Science, Buddhism & Lit papers sat and self-marked · French sittings 5–6 done.

---

## Week 4 · Dec 28 – Jan 3 · Memory, Dynamic C, Mock Paper, and French Verdict

**Literature across the week:** Life & Humour poems (8 poems) · *The Prince and the Pauper* Ch 7–14 in nightly 15-min reading · quick consolidation of *The Bear*, *Nightingale & Rose*, *The Lumber Room*, *The Lahore Attack*.

**German Early A1 (all week):** Separable-prefix verbs (*aufstehen, anfangen, mitkommen, einkaufen*), imperative, and time prepositions (*am, um, im*) via *Grimm Grammar*, Schubert *Online-Aufgaben A1* (*Trennbare Verben*, *Imperativ*, *Präpositionen*), *Deutsch im Blick* Ch 4, and *Café in Berlin* Ch 7–8.

**Monday (Dec 28)**
1. **School — History:** Next chapter + questions.
2. **CE — Digital Hardware:** Nand2Tetris Project 3 (`Bit`, `Register`, `RAM8`, `RAM64`, `RAM512`, `RAM4K`, `RAM16K`, `PC`) passing every `.tst` script.
3. **German:** *Grimm Grammar* separable verbs + Schubert *Trennbare Verben* drill + 6 sentences + *Deutsch im Blick* Ch 4 dialogue shadowing.
4. **English (Syntax):** *Style* Lesson 4 (Emphasis); surgically edit a technical explanation paragraph.
5. **15-min reading:** *The Prince and the Pauper* Ch 7–8.

**Tuesday (Dec 29)**
1. **School — Science:** Next chapter + exercises.
2. **CE — Systems C:** Beej Ch 6–12 (structs, dynamic memory, file I/O); build a growable dynamic array (`init`, `push`, `pop`, `free`) + CSV reader checked clean with `-fsanitize=address,undefined` and `valgrind`.
3. **German:** Separable verbs inside modal *Satzklammer* + 6 sentences + *Café in Berlin* Ch 7 audio shadowing.
4. **French (Sitting 7):** Language Transfer Tracks 19–21 + *Français interactif* Chapitre 3 adjective placement/agreement, *de* after negation, and 5 written descriptive sentences.
5. **English (Speaking):** Shadow BBC clip + 2-min unscripted recording explaining stack vs. heap allocation and `free`.
6. **15-min reading:** *The Prince and the Pauper* Ch 9–10.

**Wednesday (Dec 30)**
1. **School — BAS:** Syllabus/class study.
2. **Mathematics (18.06SC):** Finish PS2 in full, then watch Lecture 6 (*Column Space and Nullspace*).
3. **German:** *Grimm Grammar* time prepositions (*am/um/im*) + *Café in Berlin* Ch 8 audio shadowing + 6 sentences.
4. **English (Lexicon):** 3 contextual entries from reading + 2 original sentences each in Lexicon Notebook.
5. **15-min reading:** *The Prince and the Pauper* Ch 11–12.

**Thursday (Dec 31)**
1. **School — Buddhism:** Syllabus/class study.
2. **Quantum (Phase 2 — Operators & Entanglement):** Watch MIT 8.04 Lectures 5–6 (momentum, operators, expectation values) + write a Python script plotting Gaussian wavepacket dispersion. Complete IBM Course 1 Lesson 4 (*Entanglement in Action* — CHSH game & teleportation in `qiskit-aer`) to finish Course 1.
3. **German:** *Grimm Grammar* imperative + Schubert *Imperativ* drill + 6 sentences + 3 spoken Q&A.
4. **English (Speaking):** Shadow 90s clip + 2-min unscripted explanation of the CHSH game without equations.
5. **15-min reading:** *The Prince and the Pauper* Ch 13.

**Friday (Jan 1)**
1. **School — ICT:** Syllabus/class study.
2. **Literature re-read:** Life & Humour poems + *Prince and the Pauper* Ch 1–14 key points.
3. **Competitive Programming:** CPH Ch 6 (Greedy); solve **4** problems targeting greedy + Month 1's weakest topic.
4. **German:** Easy German 1 A1 clip (shadowing) + week's separable/imperative sentences aloud.
5. **15-min reading:** *The Prince and the Pauper* Ch 14.

**Saturday (Jan 2)**
1. **O/L Literature Paper (3 hours, closed book, handwritten):** Full O/L mock across Poetry, Prose, Drama, and Fiction (*Vendor of Sweets* or *Prince & Pauper* Ch 1–14).
2. **Self-mark & rewrite:** Mark yourself same day; rewrite lowest-scoring Paper II essay.
3. **German:** Schubert mixed A1 review (*Präpositionen* + *Trennbare Verben*) + *Café in Berlin* Ch 7–8 re-listen.
4. **French (Sitting 8):** Language Transfer Tracks 22–24 + *Français interactif* Chapitre 3 synthesis + **6-sentence spoken self-introduction** without notes.
5. **15-min reading:** Non-school reading.

**Sunday (Jan 3) — Month 1 Close & Grade 11 Transition**
1. **School — Sinhala:** Parts I & II syllabus study + Part III 1 chapter.
2. **Timed School Papers:** **Business & Accounting Studies** + **Sinhala (Parts I–III)** → self-mark both same day.
3. **German monthly check:** Write a 12-sentence paragraph covering routines and plans using modals + separable verbs, then speak 3 minutes aloud without notes.
4. **English (Writing Craft):** Write 450–500 words explaining how Nand2Tetris gates, ALU, and RAM compose into a programmable machine; edit pass.
5. **French Verdict:** Apply the §6.1 three-point verdict (keep into Term 1 vs. drop and reallocate).
6. **Month 2 Hardware Unlock:** Since Nand2Tetris Project 2 (ALU) passed, prepare the Month 2 starter electronics list (~Rs. 2,940–3,670 in `00-bible.md` §7.2).
7. **Transition & Tracker:** Fill Week 4 row in `programme/tracker.csv`. Switch to **School-Term Rhythm** on **Mon 2027-01-04**.
8. **15-min reading:** Nightly reading.

**Week 4 done means:** Project 3 memory chips complete · dynamic array in C verified clean under ASan & `valgrind` · 18.06 L6 + PS2 finished · IBM Course 1 complete + 8.04 L5–6 & wavepacket script working · 16 CP problems across Month 1 · BAS, Sinhala & full Literature mock sat and self-marked · French verdict recorded.
