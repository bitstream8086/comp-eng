# comp-eng

A self-directed Computer Engineering programme: one standing rulebook, one active
four-week plan, and one progress tracker.

This is a planning repository. It contains no software. It exists so that the
programme's rules, plan, and evidence live in one readable place instead of being
spread across chat exports and questionnaires.

The programme is deliberately lopsided. Computer Engineering is the primary
progression; Quantum is a supporting specialisation; competitive programming and
mathematics support both. School obligations, O/L Literature, and eight school
subjects run alongside and outrank the extracurricular work.

---

## Status

| Document | State |
|---|---|
| `programme/00-bible.md` | Draft. Marked "ready for approval audit". **Not approved.** |
| `programme/01-first-month.md` | Draft. Marked "ready for approval audit". **Not approved, not started.** |
| `programme/tracker.csv` | Empty Month 1 tracker, one row per stream per week. |

Nothing in this repository is approved. The Bible is the single authoritative
programme document and is also a draft: it is the document to audit and approve
before Month 1 is run. Month 1 is derived from the Bible and must never override
it — where they disagree, the Bible wins and Month 1 gets corrected.

---

## How to read this repository

Read in this order:

1. **`programme/00-bible.md`** — standing rules, stream specifications, resources,
   prerequisite map, capacity modes, hardware roadmap. Read it whole, top to bottom.
2. **`programme/01-first-month.md`** — the current four-week ordered plan generated
   from the Bible.
3. **`programme/tracker.csv`** — the long-format record filled in each Sunday.

The `sources/` and `archive/` folders are context, not instructions. A reader who
only wants the programme needs the three files above.

---

## Source precedence

The Bible is derived from the intake sources below. When the Bible and a source
conflict, the source wins and the Bible is corrected — never the reverse.

1. `sources/clarification.md` — the latest answers; overrides everything earlier.
2. `sources/programme-brief.md`
3. `sources/prompts-history.md`
4. `sources/originality-rule.md`
5. `programme/00-bible.md`
6. Verified primary sources (course catalogues, syllabi, current local prices)

`archive/` has no authority at all. It is kept only so the programme's own history
is auditable. The exported ChatGPT roadmap in `archive/chat-exports/` is explicitly
excluded as a source by `sources/prompts-history.md`; it is reference reading.

---

## Repository map

```
README.md                          this index
sources/                           intake answers the programme was built from
  programme-brief.md               the long intake form (goals, current level, budget)
  clarification.md                 later answers; highest priority
  prompts-history.md               the user's own corrections and requirements
  originality-rule.md              one-line rule: do not reuse another AI's first draft
programme/                         the programme itself
  00-bible.md                      standing rules, streams, resources, prerequisites
  01-first-month.md                current four-week ordered plan
  tracker.csv                      one row per stream per week
archive/chat-exports/              exported conversations, kept for history only
  2026-12-02-computer-engineering-roadmap.md
  2026-12-02-bible-revision-request.md
  2026-12-03-mit-course-structure.md
```

---

## Standing constraints (summary)

The Bible is authoritative; this is only a reminder of what may not be traded away.

- **Free and FOSS only.** No Windows, no subscriptions, no paid courses. Library
  copies count as free. Hardware budget `Rs. 2,000–5,000/month`, costed in LKR.
- **No clock arithmetic.** Tasks are defined by concrete units and outputs. The only
  fixed durations are the 3-hour O/L Literature paper, timed school papers sat at
  their official length, and 15 minutes of daily reading.
- **The user marks their own papers.** No AI marking, no AI-generated model papers.
- **German outranks French**, and French is a four-week trial only. No flashcards,
  no *Nicos Weg*.
- **School obligations are protected.** They are reduced last when capacity falls,
  never displaced by technical work.
- **One ordered daily queue.** No two-slot structure, no printable checklists, no
  imposed diary format, no before-school or commute study.

---

## Known open issues

These are unresolved contradictions inside the current drafts. They are listed here
rather than silently patched, because each needs a decision from the programme's
owner.

1. **Which O/L novel is being taught.** `sources/clarification.md` ticks both *The
   Vendor of Sweets* and *The Prince and the Pauper* while asking "which ONE", and
   records five chapters of *Vendor* already read. The Bible and Month 1 both plan
   *The Prince and the Pauper* first and defer *Vendor* indefinitely. That is a
   silent resolution of a real ambiguity.
2. **Sunday is overloaded.** Month 1 gives Sunday three technical sittings — CE
   integration, a Mathematics short block, and a CP short sitting — against the
   Bible's two-technical-per-day limit (§2.4) and its Sunday allocation (§11.3). It
   also makes the week 8.5 blocks instead of the stated 8.
3. **Month 1 assumes a full school vacation** for all four weeks, while the Bible's
   default day type for Monday–Thursday is School Day. If school is in session, the
   attendance-flip rule re-times blocks and the week no longer fits as written.
4. **Month 1 carries no dates.** It is written as relative weeks and defers ISO
   dates to the tracker. The superseded dated draft has been removed from the tree;
   it remains in git history if its calendar is wanted.

---

## Maintaining the programme

- Change the Bible first, then regenerate Month 1. Never patch Month 1 alone.
- Review monthly against actual output, not intended output, and choose Minimum,
  Standard, or Extended capacity for the next month (Bible §§12, 15.2).
- Record one tracker row per active stream per week, including streams that were
  paused or dropped that week.
