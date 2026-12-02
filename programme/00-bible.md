# Study Bible

## 1. Table of Contents

1. [Table of Contents](#1-table-of-contents)
2. [Operating Rules and Day Types](#2-operating-rules-and-day-types)
3. [Decisions](#3-decisions)
4. [Streams at a Glance](#4-streams-at-a-glance)
5. [O/L Literature](#5-ol-literature)
6. [English Proficiency](#6-english-proficiency)
7. [German](#7-german)
8. [French](#8-french)
9. [Computer Engineering](#9-computer-engineering)
10. [Competitive Programming](#10-competitive-programming)
11. [Quantum](#11-quantum)
12. [Mathematics](#12-mathematics)
13. [School Subjects](#13-school-subjects)
14. [Papers, Self-Marking, Diary, and Tracker](#14-papers-self-marking-diary-and-tracker)
15. [Prerequisite Map](#15-prerequisite-map)
16. [12-Month LKR Hardware Roadmap](#16-12-month-lkr-hardware-roadmap)
17. [Collapse Priority](#17-collapse-priority)

---

## 2. Operating Rules and Day Types

### 2.1 Standing Constraints
- **Platform and cost:** Linux only (EndeavourOS). All courses and books must be free (`Rs. 0`) and FOSS-compatible. No Windows, no subscriptions, no paid courses. Physical hardware operates within `Rs. 2,000–5,000/month`, costed in LKR.
- **School mornings and commute:** Wake-up on school days is `05:30`. There is **no before-school slot** and **no commute study**.
- **Order over clock:** Remove all minute and hour targets except three items: the **3-hour O/L Literature paper**, **timed school past/term papers** (sat at official duration), and **15 minutes of daily reading**. Define every other task strictly by concrete unit and output.
- **Single daily queue:** One ordered sequence per day—no two-slot structure. A task begins when the previous task finishes.
- **Priority hierarchy:** `School > English > German > French`. Core technical streams (CE, CP, Math, Quantum) receive 8 dedicated blocks/week across School Days and Holi Days.
- **No checklists or imposed diary:** No printable checkboxes. Diary entries are freeform and written only as needed.
- **Self-marking:** You mark all Literature and school papers yourself from your own past/term/provincial paper collection. No AI marking and no AI-generated model papers.
- **Inline resources:** All course links and materials live inside each stream section; there is no separate resources appendix.

### 2.2 Day Types

Exactly two day types exist: **School Day** and **Holi Day**. Any School Day becomes a Holi Day if you take a vacation. No other day-type switches exist.

#### School Day
- **Default days:** Monday, Tuesday, Wednesday, Thursday (and any day school is in session).
- **Ordered queue:**
  1. School homework + scheduled subject chapter/study (History, Science, BAS, Buddhism, ICT, Sinhala, or Maths)
  2. One technical block — from: CE Digital Hardware, CE Systems C, Mathematics, Quantum (rotating)
  3. German
  4. French (if trial active and not collapsed)
  5. 15-min reading

#### Holi Day
- **Default days:** Friday, Saturday, Sunday (and any vacation day).
- **Ordered queue:**
  1. Technical block 1 — from: CP, CE, Quantum, Mathematics
  2. Technical block 2 — from: CP, CE, Quantum, Mathematics
  3. German
  4. French (if trial active and not collapsed)
  5. English (syntax / speaking / lexicon / writing craft, rotating)
  6. 15-min reading
  - **Saturday only:** 3-hour Literature paper (replaces technical block 1 or 2) + weakest Paper II essay rewrite
  - **Sunday only:** Timed school papers (replaces technical block 1 or 2) + `tracker.csv` update

### 2.3 Standing Day-Type Map and Weekly Technical Rotation

Weekly minimum technical allocation (**8 blocks/week**): **CE = 3 blocks** (2 School Days + 1 Holi Day), **CP = 1.5 blocks** (Friday full 4-problem sitting + Sunday 2-problem sitting), **Quantum = 2 blocks** (1 School Day + 1 Holi Day), **Mathematics = 2 blocks** (1 School Day + 1 Holi Day). Adjust the Saturday/Sunday split if paper load requires it while preserving weekly minimums.

| Day | Day Type | School / Paper Step | Technical Block(s) | Languages, English & Close |
|---|---|---|---|---|
| **Monday** | School | School homework + History chapter + school Maths check | **CE: Digital Hardware** | German → 15-min reading |
| **Tuesday** | School | School homework + Science chapter | **CE: Systems C** | German → French (trial) → 15-min reading |
| **Wednesday** | School | School homework + BAS study + Buddhism study | **Mathematics** | German → 15-min reading |
| **Thursday** | School | School homework + ICT study + Sinhala (I–II / Part III) | **Quantum** | German → 15-min reading |
| **Friday** | Holi | Lit text review *(when needed before Sat paper)* | **CP (full sitting, 4 problems)** + **CE (continuation)** | German → English (rotating) → 15-min reading |
| **Saturday** | Holi | **O/L Literature Paper (3h)** + weakest essay rewrite | **Quantum (short block)** | German → French (trial) → English (Speaking) → 15-min reading |
| **Sunday** | Holi | **Timed School Papers** + `tracker.csv` | **Mathematics (short block)** + **CP (2 problems)** | German paragraph → English (Syntax + Writing Craft) → 15-min reading |

When a School Day converts to a Holi Day during a vacation, move that day's scheduled History/Science/Sinhala Part III chapter after Technical Block 2 (or onto the afternoon before German) and add an English rotation task before 15-min reading.

---

## 3. Decisions

1. **Novels:** Both *The Vendor of Sweets* and *The Prince and the Pauper* are selected. Finish *The Vendor of Sweets* first (Ch 6 → end), then *The Prince and the Pauper* (Ch 1 → end). Papers only test *The Prince and the Pauper* after its opening half is read.
2. **CP:** Friday, 1 full sitting (4 problems/week; replaced with a live Codeforces Div. 3/4 round when available at a workable local hour) plus Sunday short sitting (2 problems). Never daily.
3. **French:** 4-week trial (Month 1 only), 2 sittings/week (Tue & Sat), strictly after German. End-of-trial verdict rule: keep only if (a) German ran unbroken, (b) you willingly started French sittings, and (c) Language Transfer Tracks 1–24 patterns are recallable aloud without cramming; fewer than three → drop cleanly.
4. **German:** Daily, strictly before French.
5. **English:** Runs on Holi Days (Fri, Sat, Sun, plus any vacation day converted to Holi Day — up to 4–5 sittings/week during vacations) plus nightly 15-min reading every day.
6. **BAS and Buddhism:** 1 paper/month each (optional 2nd only if gaps from the 1st are closed); syllabus study without assigned chapter reading.
7. **ICT:** 1 paper/month; syllabus study without assigned chapter reading.
8. **MIT 8.04:** `Preview / Audit Only` for Lectures 1–2 (discrete two-state intuition) until MIT 8.02, 18.02SC Units 3–4, 18.03SC, and 8.03SC are complete; then normal progression Lectures 1–24.
9. **No Sri Lankan calendar dates:** Do not assume term-end, vacation, or Grade 11 start dates; apply actual dates when supplied.
10. **Self-marking:** You mark all papers yourself. No AI marking and no AI-generated model papers.

---

## 4. Streams at a Glance

| Stream | Scope | Cadence | Rank | Collapse Rule |
|---|---|---|---|---|
| **School Subjects** | Maths, BAS, Buddhism, History, ICT, Sinhala, Science | School Days + Sun papers | Protected (#8) | Shift papers ≤1 week; never drop |
| **O/L Literature** | Subject 46 texts + weekly 3h paper | Weekly reading + Sat 3h | Protected (#8) | Protected last with 15-min reading |
| **English Proficiency** | Syntax, writing craft, speaking, contextual lexicon, 15-min reading | Holi Days + nightly 15-min | 15-min protected (#8); extras (#3) | Cut English extras before tech; keep 15-min reading |
| **Computer Engineering** | Nand2Tetris → Logisim/Verilog; Beej's C; LKR bench | 3 blocks/wk (Mon, Tue, Fri) | Technical protected (#7) | Pause at last passing test; protect among tech |
| **Competitive Programming** | C++17; CPH + USACO Guide + CSES / Codeforces | 1.5 blocks/wk (Fri 4 + Sun 2) | Technical (#6) | Reduce from 4 problems to **2 problems**, no lower |
| **Mathematics** | 18.01 review → 18.06SC → 18.02SC (3–4) → 18.03SC → 18.05/6.041SC | 2 blocks/wk (Wed + Sun short) | Technical (#5) | Pause new lectures; hold active PSet |
| **Quantum** | 60% Physics (8.02 → 8.03SC → 8.04) · 40% Qiskit (IBM Learning) | 2 blocks/wk (Thu + Sat short) | Technical (#4) | Cut first among technical streams |
| **German** | Early A1 → A1 completion → A2 (no Nicos Weg, no flashcards) | Daily (before French) | Language (#2) | Cut after French, before English/tech/school |
| **French** | From zero — 4-week trial only (Language Transfer + *Français interactif*) | Tue & Sat, after German | Lowest (#1) | Pause entirely first |

---

## 5. O/L Literature

**Purpose:** Master all prescribed texts in **G.C.E. O/L Subject 46 (Appreciation of English Literary Texts)** and maintain weekly 3-hour closed-book paper fluency.

**Resources (Free / Already Owned):** School anthology and novel editions (`Rs. 0`); your local collection of O/L past papers, provincial papers, and school term papers.

**Prerequisites:** Finish *Wave* before answering *Wave* prompts; finish *Twilight of a Crane* before answering its prompts; **do not test *The Prince and the Pauper* in any paper until its opening half is read.**

### 5.1 Unit Order and Skip Rules

| Genre | Prescribed Texts | Unit Order & Status | What to Skip & Why |
|---|---|---|---|
| **Prose (4)** | *The Nightingale and the Rose* (Wilde); *The Lahore Attack* (Sangakkara); *The Lumber Room* (Saki); *Wave* (Deraniyagala) | First 3 covered. **Order:** Finish unread ***Wave*** first, then cycle 1 reviewed prose text per week. | None skipped. |
| **Drama (2)** | *The Bear* (Chekhov); *Twilight of a Crane* (Kinoshita) | *The Bear* covered. **Order:** Cover unread ***Twilight of a Crane*** next, then alternate drama review weekly. | None skipped. |
| **Poetry (20)** | **Nature:** *To the Nile*, *A Bird Came Down the Walk*, *The Eagle*, *To the Evening Star* · **Conflict:** *War is Kind*, *The Terrorist, He's Watching*, *Farewell to Barn and Stack and Tree*, *Breakfast* · **Society:** *Once Upon a Time*, *I Know Why the Caged Bird Sings*, *Richard Cory*, *Big Match, 1983* · **Life:** *The Earthen Goblet*, *Father and Son*, *Fear*, *The Clown's Wife* · **Humour:** *The Camel's Hump*, *Upside Down*, *The Huntsman*, *Two's Company* | Grade 10 poems covered. **Order:** Rotate 1 thematic group (4 poems) per week for quotation recall and analysis retention. | None skipped. |
| **Novels (2)** | *The Vendor of Sweets* (Narayan); *The Prince and the Pauper* (Twain) | *Vendor of Sweets* at Ch 5; *Prince and the Pauper* at Ch 0. **Order:** Finish *The Vendor of Sweets* (Ch 6 → end) inside nightly 15-min reading first, then read *The Prince and the Pauper* (Ch 1 → end). | Skip *Bringing Tony Home* (third syllabus option not selected). |

**Concrete Outputs:** Regular weekly reading across active texts + Friday refresh of the week's focus texts + **Saturday: one 3-hour handwritten, closed-book paper** + full rewrite of the lowest-scoring Paper II essay before the next Saturday.

**Assessment & Self-Marking:** You self-mark each Saturday paper the same weekend using your marking schemes, logging the score and top two recurring error patterns in `tracker.csv`.

**Collapse Rule:** Protected last alongside School Subjects and 15-minute daily reading.

---

## 6. English Proficiency

**Purpose:** Separate from O/L Literature. Trains speaking fluency and pronunciation, writing craft, grammar/syntax precision, and contextual vocabulary depth without flashcards or O/L English Language exam drilling. Priority rank: above German and French, below School Subjects.

**Prerequisites:** Fluent school English baseline; active daily reading feed.

### 6.1 Pillars, Embedded Resources, Unit Order, and Outputs

| Pillar | Direct Link & Cost | Unit Order | What to Skip & Why | Problem / Practice Source & Concrete Output |
|---|---|---|---|---|
| **1. Grammar & Syntax Precision** | *Style: Lessons in Clarity and Grace* (Joseph M. Williams, library copy, `Rs. 0`) + **Purdue OWL** (`https://owl.purdue.edu/`, Free) | *Style* Lessons 1–10 in order (Actions → Characters → Cohesion/Coherence → Emphasis → Concision → Shape → Elegance) paired with Purdue OWL mechanics rules matching errors found in your own drafts. | Skip ESL elementary tense drills and O/L English Language Paper 1 templates (not aligned with this stream's purpose). | Rewrite 150–250 words of your own past technical, historical, or analytical prose per sitting applying the active *Style* lesson. |
| **2. Speaking Fluency & Pronunciation** | **BBC Learning English — *Tim's Pronunciation Workshop*** (`https://www.bbc.co.uk/learningenglish/`, Free) + **Oxford Learner's Dictionary** (`https://www.oxfordlearnersdictionaries.com/`, Free audio) + Linux `arecord`/Audacity (FOSS) | Complete *Tim's Pronunciation Workshop* feature lessons sequentially (connected speech, assimilation, elision, weak forms, linking); verify lexical stress in Oxford Learner's Dictionary. | Skip IELTS/TOEFL exam templates; never constrain recordings by minute/second timers. | Complete 1 pronunciation workshop lesson by shadowing its example sentences until smooth + record **1 unscripted Linux explanation** covering 3 concrete concepts from today's study without notes; play back once and note 2 phrasing/pronunciation fixes. |
| **3. Contextual Vocabulary Depth** | **Oxford Learner's Dictionary** (`https://www.oxfordlearnersdictionaries.com/`, Free) + paper Lexicon Notebook | Pull high-precision verbs, collocations, and idioms directly from your weekly reading. | Skip word lists, GRE/SAT decks, and all flashcards. | Write **3 contextual entries** per sitting: source sentence copied verbatim, register/nuance noted, plus **2 original sentences** per entry in engineering or literary contexts. |
| **4. Writing Craft** | *The Elements of Style* (Strunk & White, public domain/library, `Rs. 0`) + active *Style* lesson | Alternate weekly between **technical exposition** (explaining a CE, math, or quantum concept without hiding behind jargon) and **analytical prose** (arguing a clear thesis outside Literature exam templates). | Skip creative-writing fiction prompts. | Write and revise **1 standalone 350–500 word piece** on Sunday, edited in a second pass for active verbs, rhythm, and transitions. |
| **5. Daily Reading** | Physical/library novels and high-craft non-fiction (`Rs. 0`) | Alternate between O/L Literature novels and non-school prose. | Skip condensed summaries in place of full text. | **15 minutes of reading every night.** |

**Assessment & Self-Marking:** Self-edit Sunday prose against the active *Style* lesson; self-audit each unscripted Linux voice recording once for clarity and target sound accuracy.

**Collapse Rule:** Nightly 15-minute reading is protected last (#8); extra English syntax/speaking/lexicon sittings cut at #3 (after French and German, before technical and school streams).

---

## 7. German

**Purpose:** Progress from **Early A1** through complete A1 and across the A2 bridge in reading, listening, speaking, and writing. **No Nicos Weg, no flashcards.** Ranks above French only, below English and School Subjects.

**Prerequisites:** Existing Early A1 knowledge (greetings, basic present tense, numbers); executed daily before French.

### 7.1 Stage Order, Embedded Resources, Skips, and Outputs

| Stage | Unit Order | Direct Links & Cost | What to Skip & Why | Problem / Drill Sources & Outputs |
|---|---|---|---|---|
| **Stage 1: Early A1 Consolidation** | 1. Stem-changing present verbs (*fahren, lesen, sprechen, sehen*) · 2. Nominative & accusative articles (*der/die/das/den/ein/einen*) · 3. Negation (*nicht* vs. *kein*) · 4. W-questions, yes/no inversion & V2 word order | *Grimm Grammar* & *Deutsch im Blick* (`https://coerll.utexas.edu/dib/`, Free) · `https://mein-deutschbuch.de/` (Free) · **Schubert *Online-Aufgaben A1*** (`https://aufgaben.schubert-verlag.de/`, Free) · André Klein *Café in Berlin* Ch 1–4 (library, `Rs. 0`) · **Easy German** (`https://www.youtube.com/@EasyGerman`, Free) · **dict.cc** (`https://www.dict.cc/`, Free) | **Skip** alphabet, numbers 1–20, basic greetings (already known), all *Nicos Weg* courses (excluded), and all flashcards/Anki decks (excluded). | Daily: 1 grammar rule + 1 Schubert *Online-Aufgaben A1* unit (*Verben im Präsens*, *Artikel/Akkusativ*, *Negation*, *Satzbau*) + **6 hand-written sentences** + shadow the unit's *Deutsch im Blick*/*Café in Berlin* dialogue sentences aloud + 3 spoken Q&A.<br>Sunday: **8–10 sentence paragraph** using the week's grammar. |
| **Stage 2: Late A1 Core** | 1. Modal verbs (*können, müssen, wollen, dürfen, sollen*) + *Satzklammer* · 2. Separable-prefix verbs (*aufstehen, anfangen, mitkommen, einkaufen*) · 3. Imperative · 4. Time prepositions (*am, um, im*) | Same resources: *Grimm Grammar* + Schubert *Online-Aufgaben A1* (*Modalverben*, *Trennbare Verben*, *Imperativ*, *Präpositionen*) + *Deutsch im Blick* Ch 3–4 + *Café in Berlin* Ch 5–8 + Easy German. | Skip isolated noun-gender lists without full sentences. | Same daily output.<br>End of Stage 2 Sunday: **12-sentence paragraph** + **1 unscripted spoken monologue** answering 5 self-written prompts without notes. |
| **Stage 3: A1 → A2 Bridge** | 1. *Perfekt* (*haben* vs. *sein*) & *Präteritum* (*sein/haben*) · 2. Dative case & prepositions (*mit, nach, bei, seit, von, zu*) · 3. Possessives · 4. Subordinate clauses (*weil, dass, wenn*) | *Grimm Grammar* + Schubert *Online-Aufgaben A1/A2* (*Perfekt*, *Dativ*, *Nebensätze*) + *Deutsch im Blick* Ch 5–8 + **DW *Top-Thema*** (`https://learngerman.dw.com/`, Free, text/audio only) + next graded reader. | Skip *Nicos Weg* on DW; skip B1/B2 idioms until A2 word order holds. | Same daily output + Sunday **12–15 sentence past-tense narrative** + **Goethe A1 sample paper** (free sample materials) self-marked against official key. |

**Assessment & Self-Marking:** Immediate feedback on Schubert drills; Sunday line-by-line self-check of paragraphs for V2 verb position, *Satzklammer*, gender, and case endings; Goethe A1 checkpoint self-marked against the official key.

**Collapse Rule:** Cut 2nd in collapse weeks (immediately after French, before English extras, technical streams, and school).

---

## 8. French

**Purpose:** From-zero **4-week trial only** (Month 1, Tue & Sat, strictly after German). No flashcards.

**Prerequisites:** Zero prior French required; day's German sitting completed first.

### 8.1 Trial Unit Order, Embedded Resources, Skips, and Outputs

| Sittings | Audio Spine — *Language Transfer: Complete French* (`https://www.languagetransfer.org`, Free) | Text & Phonetics Spine — *Français interactif* (`https://laits.utexas.edu/fi/`, Free) | What to Skip & Why | Concrete Output |
|---|---|---|---|---|
| **1–2** | Tracks 1–6 (cognates, stress, *c'est*, *est-ce que*, basic verbs) | *Chapitre 0–1*: alphabet, accents, nasal vowels, silent finals, greetings (*vous/tu*) | Skip flashcards, conjugation posters, and isolated word lists. | Spoken audio track synthesis aloud + sound-spelling notes + 4 written greeting exchanges |
| **3–4** | Tracks 7–12 (*ne…pas*, *avoir*, *être*, questions, *il y a*) | *Chapitre 1–2*: numbers 0–60, days/months, *être* & *avoir* dialogues | Skip literary past tenses. | Spoken track synthesis + numbers/dates drill + 5 *avoir/ne…pas* sentences |
| **5–6** | Tracks 13–18 (object pronouns intro, *aller*, near future, *faire*) | *Chapitre 2*: regular *-er* verbs, definite/indefinite articles, gender patterns, native video | Skip passive/subjunctive notes. | Spoken track synthesis + 6 *-er* sentences + native video comprehension notes |
| **7–8** | Tracks 19–24 (*pouvoir/vouloir* + infinitive, *devoir*, core syntax) | *Chapitre 3*: adjective placement/agreement, *de* after negation, synthesis | Skip vocabulary lists outside dialogues. | Spoken track synthesis + 5 descriptive sentences + **6-sentence spoken self-introduction** without notes |

**Assessment & End-of-Trial Verdict Rule (Week 4 Sunday):** Keep French past Month 1 **only if all three hold**:
1. German ran unbroken without slipping because of French.
2. You willingly started French sittings rather than avoiding them.
3. Core patterns from Language Transfer Tracks 1–24 are recallable aloud without cramming.
Fewer than three → drop French cleanly and shift Tuesday/Saturday capacity to German and CE.

**Collapse Rule:** **Cut 1st** in any collapse week.

---

## 9. Computer Engineering

**Purpose:** Understand, analyze, modify, and build interconnected hardware and software systems from digital gates through C, memory, OS concepts, embedded firmware, and physical electronics. **Linux + FOSS only.** Allocated **3 blocks/week** (Mon School Day, Tue School Day, Fri Holi Day).

### 9.1 Tracks, Embedded Resources, Unit Order, Skips, and Outputs

| Sub-Track | Direct Link & Cost | Prerequisites | Exact Unit Order (Realistic Pacing) | What to Skip & Why | Problem / Lab Sources & Build Alongside |
|---|---|---|---|---|---|
| **A. Digital Logic & Architecture** | **Nand2Tetris Part I** (`https://www.nand2tetris.org/`, `https://nand2tetris.github.io/web-ide`, Free) → **Logisim Evolution** (`https://github.com/logisim-evolution/logisim-evolution`, FOSS) → **Icarus Verilog + GTKWave** (Arch repos, FOSS) | Binary & basic algebra | Split realistically across Mon & Fri sittings: **Project 1** (sitting 1: `Not..DMux`; sitting 2: 16-bit & multi-way variants) → **Project 2** (sitting 3: `HalfAdder`, `FullAdder`, `Add16`, `Inc16`; sitting 4: `ALU`) → **Project 3** (sitting 5: `Bit`, `Register`, `RAM8`, `RAM64`; sitting 6: `RAM512`, `RAM4K`, `RAM16K`, `PC`) → **Project 4** (Hack assembly, 2 sittings) → **Project 5** (`Memory`, `CPU`, `Computer`, 2 sittings) → **Logisim Evolution** Hack CPU rebuild from spec → **Verilog RTL** ALU/UART/RISC core simulation. | **Skip** Nand2Tetris Part II (VM/Compiler/OS) until Systems C pointers, structs, and file I/O are finished; **skip** proprietary Windows FPGA IDEs (Vivado/Quartus) in favor of Icarus Verilog + Yosys/nextpnr. | Official `.tst`/`.cmp` hardware test scripts; Logisim schematic Hack CPU; Verilog testbenches inspected in GTKWave. |
| **B. Systems C & Debugging** | **Beej's Guide to C Programming** (`https://beej.us/guide/bgc/`, Free) + Linux `gcc`, `gdb`, `valgrind` (FOSS) | C++ familiarity (`boids` repo); Linux CLI | Paced at **1–2 focused chapters per Tue/Fri sitting** (~8–10 weeks): Ch 1–2 (types/control flow) → Ch 3–4 (functions/arrays/strings) → Ch 5 (pointers) → Ch 6 (structs) → Ch 7 (file I/O) → Ch 8 (manual memory `malloc`/`free`) → Ch 9–10 (`const`/scope/multifile `Makefile`) → Ch 11–12 (preprocessor/bitwise). Later: **Beej's Guide to Network Programming** (`https://beej.us/guide/bgnet/`, Free) + Nand2Tetris Part II assembler/VM in C. | **Skip** Windows/MSVC sections, legacy K&R C89 syntax, and Ch 17+ atomics/threads until single-threaded ownership and `gdb`/`valgrind` are fluent. | Every chapter yields 1–2 small C programs compiled with `-std=c17 -Wall -Wextra -Werror -g -fsanitize=address,undefined`, stepped in `gdb` (`bt`, breakpoints, memory views), and leak-checked in `valgrind`. |
| **C. Electronics & Embedded** | **All About Circuits Textbook** (`https://www.allaboutcircuits.com/textbook/`, Free) + **RP2040 C SDK / `picotool` / OpenOCD** (FOSS) + Physical Bench (§16) | **Nand2Tetris P1–P2 (ALU)** + **18.01 calculus review** (RC circuits) | Bench opens in **Month 2** after ALU passes: Vol I Ch 1–5 (Ohm/Kirchhoff/dividers) & Ch 16 (RC) → Vol III Ch 4 (BJT switches) → Vol IV Ch 3 & Ch 10 (logic & 555 timers) → RP2040 bare-metal GPIO/PWM/UART → STM32 bare-metal timers/SPI/I2C → Tang Nano 9K FPGA Verilog synthesis. | **Skip** AC power transformers, vacuum tubes, and high-voltage mains chapters (unsafe and out of scope). | Breadboard circuits verified by multimeter → BJT inverter/NAND → 555 clock analyzed on USB Logic Analyzer → RP2040 C firmware → Tang Nano 9K FPGA blinker/UART. |

**Assessment & Self-Marking:** Pass/fail verification via Nand2Tetris `.tst` scripts, clean ASan/UBSan/`valgrind` runs, and multimeter/logic-analyzer bench checks.

**Collapse Rule:** **Protect at all costs among technical streams** (#7/8 in §17); pause at the last passing chip/C test rather than restarting.

---

## 10. Competitive Programming

**Purpose:** Build algorithmic problem-solving skill and speed in C++17 toward NOI / Codeforces / IOI-track readiness. Allocated **1.5 blocks/week** (Friday full sitting of 4 problems + Sunday short sitting of 2 problems). Never daily.

**Prerequisites:** C++17 STL (`vector`, `sort`, `set`, `map`, strings) at comfortable baseline (`boids` repo).

### 10.1 Embedded Resources, Unit Order, Skips, and Outputs

| Resources & Direct Links (Cost) | Unit Order | What to Skip & Why | Problem Sources & Build Outputs |
|---|---|---|---|
| **Competitive Programmer's Handbook (CPH)** (`https://cses.fi/book/book.pdf`, Free) + **USACO Guide** (`https://usaco.guide/`, Free) + **CSES Problem Set** (`https://cses.fi/problemset/`, Free) + **Codeforces** (`https://codeforces.com/`, Free) | **Phase 1 (Bronze):** CPH Ch 1–6 (Complexity → Sorting → Data Structures → Complete Search → Greedy) matched to USACO Bronze & CSES Intro/Sorting.<br>**Phase 2 (Silver):** Prefix sums, Two Pointers, Binary Search, CPH Ch 7 (DP) & Ch 11–14 (Graphs/Trees) matched to USACO Silver & CSES DP/Graph.<br>**Phase 3 (Gold/NOI):** Shortest paths, DSU, Segment Trees, Tree DP, CF 1400–1700. | **Skip** Java/Python tracks on USACO Guide (C++17 only); **skip** Platinum topics (suffix automata, FFT, heavy-light) until Gold/Silver fundamentals are solid. | **Friday:** 4 solved problems (or live Codeforces Div. 3/4 round at a workable local hour).<br>**Sunday:** 2 upsolved/review problems.<br>All compiled with `g++ -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined` inside git-tracked `cp/<topic>/<problem>.cpp`, plus a local brute-force stress-test script for tricky bugs. |

**Assessment & Self-Marking:** Online judge AC (`CSES` / `Codeforces`). Complete a full paper trace and brute-force check before opening any editorial; if read, close it and implement from memory.

**Collapse Rule:** Drop from **4+2 problems/week to 2 problems/week total, no lower** (#6/8 in §17).

---

## 11. Quantum

**Purpose:** 60% quantum hardware/physics depth (superconducting, trapped-ion, photonic qubits; physics-minor rigor) and 40% quantum information, algorithms, and QEC using Qiskit. Allocated **2 blocks/week** (Thu School Day + Sat Holi Day short block).

**Prerequisites (Strict Gating):**
- **Software (40%):** Course 1 requires complex numbers + 18.06SC Unit I ($2\times 2$ matrices, inner products); Courses 2–4 require 18.06SC Unit II (eigenvalues/eigenvectors, unitary/Hermitian diagonalization) and probability (18.05/6.041SC).
- **Physics (60%):** **MIT 8.04 formally requires MIT 8.03 (Vibrations & Waves) and MIT 18.03 (Differential Equations), plus 8.01, 8.02 (E&M), and 18.02 (Multivariable Calculus).** Normal progression runs through **18.02SC (Units 3–4) → 8.02 → 18.03SC → 8.03SC** first. Any early use of **MIT 8.04 Lectures 1–2 (experimental two-state superposition only) is strictly `Preview / Audit Only`**—do not start 8.04 Lectures 3–24 or continuous PSets until all prerequisites are complete.

### 11.1 Sequenced Tracks, Embedded Resources, Skips, and Outputs

| Track & Phase | Direct Link & Cost | Prerequisites | Exact Unit Order | What to Skip & Why | Problem / Lab Sources & Build Outputs |
|---|---|---|---|---|---|
| **Software (40%) — Phase 1–2** | **IBM Quantum Learning — *Quantum Information & Computation*** (`https://learning.quantum.ibm.com/course/basics-of-quantum-information`, Free) + local Python `qiskit` / `qiskit-aer` (FOSS) | Complex arithmetic; 18.06SC Unit I (Course 1) → Unit II (Courses 2–4) | **Course 1** (*Basics of Quantum Information*: Single Systems → Multiple Systems → Circuits → Entanglement in Action) → **Course 2** (*Fundamentals of Quantum Algorithms*: Deutsch–Jozsa, Simon, Grover, QPE/Shor). | **Skip** IBM enterprise/sales modules and paid cloud tiers. | Replicate every lesson's statevectors, measurement histograms, and CHSH inequality tests in local `qiskit-aer` scripts + 3-sentence physical interpretation per notebook. |
| **Software (40%) — Phase 3** | IBM Course 3 (*General Formulation*) → Course 4 (*Foundations of QEC*) → *Quantum Computing in Practice* (`https://learning.quantum.ibm.com/`, Free) | 18.06SC Unit II–III + 18.05/6.041SC probability | Density matrices & channels → stabilizer codes & surface codes → free-quota IBM Quantum backend comparison runs. | Skip paid runtime plans. | Stabilizer syndrome-extraction simulations in Qiskit Aer + free-tier hardware vs. noisy simulator comparisons. |
| **Physics (60%) — Optional Preview Only** | **MIT OCW 8.04** (`https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2013/`, Free) — **`PREVIEW / AUDIT ONLY`** | Algebra + 18.06SC Unit I | **Lectures 1–2 only** (Mach-Zehnder & Stern-Gerlach discrete two-state intuition). | **Skip Lectures 3–24, wavefunctions, Fourier PDEs, and continuous PSets** until gap closure finishes (official prereqs 8.02, 18.02, 18.03, 8.03 not yet met). | Qualitative two-state notes matching IBM Course 1 Lesson 1–2 matrices. |
| **Physics (60%) — Gap Closure Step 1** | **MIT OCW 8.02: Electricity & Magnetism** (`https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2019/`, Free) | 18.01 review + 18.02SC Units 3–4 (co/pre) | Electrostatics/Gauss → Potential/Capacitance → Circuits → Magnetostatics/Ampère → Faraday/Inductance/RLC → Maxwell's Equations & EM waves. | Skip optional honors derivations beyond standard PSets. | MIT OCW 8.02 PSets & exams (self-marked against OCW keys); supports CE bench RC/RLC physics. |
| **Physics (60%) — Gap Closure Step 2** | **MIT OCW 8.03SC: Vibrations & Waves** (`https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/`, Free) | **8.02 + 18.03SC** | Damped/driven oscillators → coupled oscillators & normal modes → wave equation & standing waves → Fourier decomposition → optics/interference. | Skip relativistic mechanics sections if covered elsewhere. | MIT OCW 8.03SC PSets & exams (self-marked) + Python FFT/normal-mode simulation. |
| **Physics (60%) — Formal 8.04 & Hardware** | **MIT OCW 8.04 Quantum Physics I** (`https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2013/`, Free) → Physical Qubit Modalities | **8.02 + 18.02SC + 18.03SC + 8.03SC complete** | Full 8.04 Lectures 1–24 (wave mechanics → operators → 1D wells → Harmonic Oscillator → Spin-1/2 & two-level Rabi dynamics) → anharmonic LC/Josephson transmon, Paul-trap ions, photonic interferometers. | Skip advanced scattering-matrix tangents outside qubit hardware. | All 8.04 PSets & exams (self-marked) + Python 1D Schrödinger finite-difference solver + anharmonic transmon energy-level script. |

**Assessment & Self-Marking:** Self-mark all MIT OCW PSets and exams against OCW solution keys; verify all Qiskit/Python notebooks execute cleanly top-to-bottom.

**Collapse Rule:** **Cut 1st among technical streams** (#4/8 in §17).

---

## 12. Mathematics

**Purpose:** Provide rigorous mathematical prerequisites for CE circuits, signals, and Quantum Hardware/Physics. Allocated **2 blocks/week** (Wed School Day + Sun Holi Day short block).

**Starting Baseline:** 18.01 videos watched previously (needs problem-level review); 18.02 halfway finished; 18.06 at Lecture 1.

### 12.1 Sequenced Courses, Embedded Resources, Skips, and Outputs

| Order | Direct Link & Cost | Prerequisites | Exact Unit Order | What to Skip & Why | Problem / Exam Sources & Outputs |
|---|---|---|---|---|---|
| **1 (Initial Review)** | **MIT OCW 18.01SC Single-Variable Calculus** (`https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/`, Free) | Pre-calc & trig (strong) | Targeted review via PSets/Exams: Unit 2 (chain/implicit differentiation) → Unit 4 (substitution, parts, trig integration) → Unit 5 (Taylor series, $e^{i\theta}$, separable ODEs). | **Skip** full lecture re-watching unless a problem set fails (videos already watched previously). | Selected PSets + OCW Practice Exams 2, 4, 5 solved on paper and self-marked. |
| **2 (Primary Active)** | **MIT OCW 18.06SC Linear Algebra** (`https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/`, Free) | 18.01 baseline | **Unit I** ($Ax=b$, elimination, LU, four subspaces) → **Unit II** (orthogonality, projections, least squares, determinants, eigenvalues/eigenvectors) → **Unit III** (diagonalization, symmetric/positive-definite, SVD, linear transformations). | Do not skip lectures or recitation problems (active foundation). | 1 lecture + matching PSet start per sitting; handwritten derivations; OCW Unit I–III exams self-marked. |
| **3 (Finish Stopped Half)** | **MIT OCW 18.02SC Multivariable Calculus** (`https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/`, Free) | **18.01 review + 18.06SC Unit I** | Sit Unit 1–2 diagnostic exam first; review missed partial-derivative/Lagrange topics only; then complete **Unit 3** (Double/Line Integrals, Green's Theorem) → **Unit 4** (Triple/Surface Integrals, Divergence & Stokes' Theorems). | **Skip** Unit 1–2 lectures already mastered on diagnostic (halfway finished previously). | OCW PSets 7–12 + Practice Exams 3 & 4 self-marked; **direct prerequisite for MIT 8.02.** |
| **4 (Co/Pre for 8.03/8.04)** | **MIT OCW 18.03SC Differential Equations** (`https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/`, Free) | **18.01 review + 18.06SC Unit I–II** | Unit I (1st-order ODEs, complex exponentials) → Unit II (2nd-order constant-coefficient & driven oscillators, resonance) → Unit III (Fourier series & Laplace) → Unit IV (1st-order systems via eigenvalues). | **Skip** MATLAB-only scripts (use Python if simulating). | OCW PSets & exams self-marked; **official prerequisite for MIT 8.03SC and 8.04.** |
| **5 (Probability Gate)** | **MIT OCW 18.05** (`https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/`, Free) or **6.041SC** (`https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/`, Free) | 18.01 + 18.02 partial | Probability axioms, Bayes, discrete/continuous distributions, expectation/variance, Markov chains & inference. | Skip R-studio labs (use Python if needed). | OCW PSets & exams self-marked; supports QEC noise models and CP combinatorics. |

**Assessment & Self-Marking:** Attempt PSets and OCW exams closed-book before checking solutions; self-mark and resolve gaps before starting the next unit.

**Collapse Rule:** Cut 5th in collapse weeks (pause new lectures; hold active PSet).

---

## 13. School Subjects

**Purpose:** Maintain high O/L readiness across all eight non-Literature school subjects using school textbooks and your own past/term/provincial papers. Highest standing priority (`School > English > German > French`).

**Resources (Free / Owned):** School-issued textbooks and your local collection of past/term/provincial papers (`Rs. 0`).

**Prerequisites:** Grade 10 foundation; on School Days, school homework and scheduled school study always run before technical blocks.

### 13.1 Subject Cadence, Skips, and Monthly Paper Rotation

| Subject | Study Cadence | Monthly Paper Target | What to Skip & Why |
|---|---|---|---|
| **Mathematics** | Class/syllabus topics | **1 timed Grade 11 school paper / month** | Skip non-syllabus olympiad problems during school Math slots |
| **History** | **1 chapter per 1–2 weeks** | **1 timed paper / month** | — |
| **Science** | **1 chapter per 1–2 weeks** | **1 timed paper / month** | — |
| **Business & Accounting Studies (BAS)** | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** (optional 2nd only after 1st gaps closed) | Skip forced chapter-per-week reading quotas |
| **Buddhism** | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** (optional 2nd only after 1st gaps closed) | Skip forced chapter-per-week reading quotas |
| **ICT** | Syllabus/class study (no assigned chapter reading) | **1 timed paper / month** | Skip forced chapter-per-week reading quotas |
| **Sinhala** | **Parts I & II** syllabus study (as Buddhism); **Part III** **1 chapter per 1–2 weeks** (as History) | **1 combined timed paper (Parts I–III) / month** | — |
| **Literature** | §5 above | **1 timed 3h paper / week (Saturday)** | — |

**Monthly Sunday Paper Rotation:**
- **Week 1:** History
- **Week 2:** Mathematics (Grade 11) · ICT
- **Week 3:** Science · Buddhism
- **Week 4:** Business & Accounting Studies · Sinhala (Parts I–III)

If a two-paper Sunday overruns, shift the second paper to Monday ahead of CE. Any optional second monthly paper in BAS or Buddhism runs only after the first paper is self-marked and its missed gaps are resolved.

**Assessment & Self-Marking:** Sat timed at official duration, handwritten, closed book; self-marked by you the same weekend with score and top two error patterns logged in `tracker.csv`.

**Collapse Rule:** Protected last (#8 in §17); papers may shift by at most one week rather than being skipped.

---

## 14. Papers, Self-Marking, Diary, and Tracker

- **Papers & self-marking:** Every Saturday Literature paper and Sunday school paper is handwritten, closed book, sat at official exam duration, and **self-marked by you** the same weekend.
- **Diary:** Freeform, written only as needed in whatever form suits you—no imposed template.
- **CSV Tracker (`programme/tracker.csv`):** Updated every **Sunday** with one row per active stream that week using this exact schema:

```csv
week,dates,stream,output,status,paper_score,error_pattern_1,error_pattern_2,notes
```

| Column | Specification |
|---|---|
| `week` | Integer week number (`1`, `2`, …) |
| `dates` | ISO range (`YYYY-MM-DD..YYYY-MM-DD`) |
| `stream` | `LIT`, `ENG`, `DE`, `FR`, `CE`, `CP`, `Q`, `MATH`, or `SCHOOL` |
| `output` | Concrete units completed (e.g., `N2T P1; Beej Ch 1-2; 2 gdb runs`) |
| `status` | `done`, `partial`, `paused`, or `dropped` |
| `paper_score` | Self-marked score/total (e.g., `68/100`), or blank if no paper |
| `error_pattern_1` | Primary recurring error pattern from papers/tests |
| `error_pattern_2` | Secondary recurring error pattern |
| `notes` | Brief freeform observation or hardware spend note |

---

## 15. Prerequisite Map

No course begins normal progression before its official prerequisites are met unless explicitly labeled **`Preview / Audit Only`** with a defined gap-closure sequence.

| Course / Track | Required Prerequisites in This Plan | Earliest Normal Start | Preview / Audit Rule & Gap Closure |
|---|---|---|---|
| **O/L Literature Papers (New Texts)** | *Wave* read (prose); *Twilight of a Crane* read (drama); opening half of *Prince and the Pauper* read (fiction) | Upon finishing text / half-novel | Do not answer prompts on unread texts or on *Prince and the Pauper* before its midpoint. |
| **German Early A1** | Existing basic present tense & numbers; precedes French daily | Week 1 | Stage 1 → Stage 2 → Stage 3 grammatical dependency. |
| **French Trial** | Zero French baseline; day's German complete | Week 1 (trial only) | Never runs ahead of German; evaluated Week 4 Sunday. |
| **Nand2Tetris Part I** | Binary & basic algebra | Week 1 | Strict Project 1 → 2 → 3 → 4 → 5 sequence. |
| **Beej's Guide to C** | C++ familiarity (`boids` repo); Linux CLI | Week 1 | Strict Ch 1–12 progression; no Nand2Tetris Part II in C until dynamic memory & file I/O complete. |
| **Electronics Bench (All About Circuits)** | **Nand2Tetris P1–P2 (ALU)** + **18.01 calculus review** (for RC) | **Month 2** (after ALU passes) | Bench remains `Rs. 0` software-only until ALU passes all `.tst` cases. |
| **Competitive Programming** | C++17 STL (`vector`, `sort`, `set`, `map`) | Week 1 | CPH Ch 1–6 (Bronze) before Ch 7–14 (Silver/DP/Graphs). |
| **MIT 18.01SC Review** | Pre-calc & trig (strong) | Week 1 | Closes integration, Taylor, and separable-ODE gaps before 18.02SC & 8.02. |
| **MIT 18.06SC Linear Algebra** | 18.01 basic | Week 1 | Unit I unlocks IBM Course 1 & 18.02; Unit II unlocks IBM Courses 2–4 & 18.03 systems. |
| **MIT 18.02SC (Units 3–4)** | **18.01SC review** + **18.06SC Unit I** + Unit 1–2 diagnostic | Month 2 (after 18.01 review & 18.06 Unit I) | Closes Green's/Stokes'/Divergence theorems required by MIT 8.02. |
| **MIT 18.03SC Differential Equations** | **18.01SC review** + **18.06SC Unit I–II** | Month 3–4 | Required official prerequisite before MIT 8.03SC and 8.04. |
| **MIT 18.05 / 6.041SC Probability** | 18.01 + basic multivariable integration | Month 4–5 | Supports IBM Course 4 QEC and noise modeling. |
| **IBM Quantum Course 1** | Complex numbers + **18.06SC Unit I** (concurrent OK) | Week 1 | Finite-dimensional matrix arithmetic only; Courses 2–4 require 18.06SC Unit II. |
| **MIT 8.02 Electricity & Magnetism** | **18.01SC review** + **18.02SC Units 3–4** (co/pre) | Month 2–3 | Required foundational background before 8.03SC & 8.04. |
| **MIT 8.03SC Vibrations & Waves** | **MIT 8.02** + **MIT 18.03SC** | Month 5 | Required official prerequisite before normal MIT 8.04. |
| **MIT 8.04 Quantum Physics I** | **MIT 8.02** + **18.02SC** + **18.03SC** + **MIT 8.03SC** | **Month 7** (normal progression) | **Months 1–2: `PREVIEW / AUDIT ONLY` limited to Lectures 1–2 (Mach-Zehnder / Stern-Gerlach finite-state intuition).** Gap closure runs through 18.01 → 18.02 → 8.02 → 18.03 → 8.03 before Lectures 3–24 and formal PSets begin. |

---

## 16. 12-Month LKR Hardware Roadmap

Budget rule: **`Rs. 2,000–5,000/month`** (reference prices checked on Sri Lankan suppliers `tronic.lk` / `duino.lk`; verify current stock before ordering). Two-month pooling stays within the monthly budget ceiling for higher-ticket FPGA and scope items.

**Safe-Practice Limits:**
- Work strictly at **≤12V DC** (USB-regulated 3.3V/5V or 9V battery/bench module). **Zero unsupervised mains-voltage (230V AC) builds.**
- Inspect polarity and resistance/shorts with a multimeter **before** powering any microcontroller or FPGA.
- Solder only with cross-ventilation, stand, and heat-safe surface; unplug immediately after use.

| Month | Milestone / Unlock | Itemized Components (Local Reference) | Monthly Spend (LKR) | Pooled Reserve / Avg |
|---|---|---|---|---|
| **Month 1** | Simulation & C baseline | Software only (Nand2Tetris, `gcc`/`gdb`, Qiskit Aer) | **Rs. 0** | Bench closed until ALU passes |
| **Month 2** | Starter DC & Logic Bench *(unlocks after N2T ALU)* | DT700 Digital Multimeter (`~1,270`), 830-pt MB-102 breadboard ×2 (`~520`), Jumper wire kit M-M/M-F/F-F (`~550`), Resistor assortment + 5mm LEDs + tactile switches (`~450`), MB102 3.3V/5V breadboard power module + 9V battery/clip (`~400`), 1N4148/1N4007 diodes + ceramic/electrolytic caps (`~200`) | **~Rs. 3,390** | Inside budget |
| **Month 3** | Discrete Transistors, Timing & Soldering | Goot 60W adjustable soldering iron (`~1,450`), rosin solder + perfboard (`~450`), BC547 NPN ×15 (`~225`), NE555N DIP-8 ×5 (`~150–350`), extra passives/headers (`~300`) | **~Rs. 2,575 – 2,775** | Inside budget |
| **Month 4** | First Bare-Metal MCU (RP2040) | Raspberry Pi Pico RP2040 (`~2,600`), 400-pt breadboard (`~160`), 10k pots + 7-seg + buzzer + sensors (`~550`) | **~Rs. 3,310** | Inside budget |
| **Month 5** | Protocol Debugging (`sigrok` / UART) | 24MHz 8-channel USB Logic Analyzer (`~2,790`, Duinolk), FT232 USB-TTL Serial Converter (`~460`) | **~Rs. 3,250** | Inside budget |
| **Month 6** | ARM Cortex-M Bare-Metal & SWD | STM32F103C8T6 Blue Pill (`~650`), ST-Link V2 Mini (`~650–790`), Logic Probe DTL/TTL (`~540`), extra 830-pt breadboard + passives (`~500`) | **~Rs. 2,340 – 2,480** | Inside budget |
| **Month 7** | Dual-Core / Wireless & Analog IC | NodeMCU ESP32 Type-C (`~1,350–1,630`), LM358 op-amps + LM7805/AMS1117 regulators + N-MOSFETs + passives (`~900`) | **~Rs. 2,250 – 2,530** | Inside budget |
| **Month 8** | FPGA Reserve Month | Spare passives/connectors only (`~500`); reserve remaining budget | **~Rs. 500** | `Rs. 3,500` saved toward Month 9 FPGA |
| **Month 9** | Open-Source FPGA Synthesis | **Tang Nano 9K FPGA** (`~6,750`, Tronic.lk — Yosys/nextpnr/openFPGALoader Linux flow) | **~Rs. 6,750** | 2-month avg `~Rs. 3,625/mo` |
| **Month 10** | Oscilloscope Reserve Month | Consumables/probes/wires (`~500`); reserve remaining budget | **~Rs. 500** | `Rs. 3,500` saved toward Month 11 Scope |
| **Month 11** | Analog / PWM Waveform Bench | **DSO138 Digital Oscilloscope Kit** (`~7,150`, Tronic.lk) or DSO150 (`~7,310`) | **~Rs. 7,150 – 7,310** | 2-month avg `~Rs. 3,825 – 3,905/mo` |
| **Month 12** | Integrated Systems Capstone | DC gear motors + motor driver + IMU/ultrasonic sensors + chassis hardware (`~3,200`) | **~Rs. 3,200** | Inside budget |

**12-Month Estimated Total:** `~Rs. 35,215 – 35,995` (average `~Rs. 2,935 – 3,000/month`, strictly within `Rs. 2,000–5,000/month`).

---

## 17. Collapse Priority

In collapse weeks, cut strictly in this order (first dropped to last protected):

1. **French** — pause entirely.
2. **German** — cut before technical and school streams.
3. **English extras** — cut syntax/speaking/lexicon extras; keep 15-min reading.
4. **Quantum** — cut first among technical streams.
5. **Mathematics** — pause new lectures; hold active PSet.
6. **Competitive Programming** — drop from 4 problems to **2 problems**, no lower.
7. **Computer Engineering** — pause at last passing test/build; protect among technical streams.
8. **School Subjects, Weekly 3-Hour O/L Literature Paper, and 15-Minute Daily Reading** — protected last; papers shift ≤1 week, never dropped.
