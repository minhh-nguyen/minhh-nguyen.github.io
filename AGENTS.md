# AGENTS.md

## What this repo is

Personal **study** workspace for *Foundations of Modern Data Systems (FOMO)*, TU Darmstadt, WS 2026/27
(6 CP; written exam 16.03.2027 covering lectures, tutorials **and** projects — `lectures/Lecture_00_KickoffSlides-26.pdf` p.10).
It contains PDFs plus two pinned agent skills. There is **no code, build, test, or git history** — do not hunt for a test suite
or a package manifest, and do not try to "fix" the missing ones.

## Goal

- Understand everything deeply in the course
- Achieve good grade in the exam

## Layout

- `lectures/` — current term: `00` Kickoff, `01` Storage, `02` MemoryAndCache, `03` Chiplets (NUMA), `04` ExecInsideCPU, `05` Vectorization, `06` ConcurrencyParallelism. More slides will be added later according to the time. 
- `exercises/` — `Exercise_01_onboarding_memory_lab1` (lab 1 + Project 1), `Exercise_03_parallelism_lab2-1` (lab 2 + Project 2). More lab will be added later according to the time.
  `FOMO_Project_1_Benchmarking__1_.pdf`, `Project_2_Description.pdf`.
- `ws25⁄26/` — full previous-year archive: 13 lecture decks (through GPUs, accelerators, networking, cloud, virtualization),
  exercises 01–06/09/11, projects 1–3.
- `.agents/skills/{teach,socratic-tutor}` — pinned in `skills-lock.json`, symlinked into `.claude/skills/`.
- `FOMO-AI-study/` — **everything the agent creates lives here, nothing at the repo root**: `MISSION.md`, `NOTES.md`, `RESOURCES.md`, `assets/` (shared `style.css` with keyword-card styles, `quiz.js`), `lessons/000N-*.html`, `reference/lNN-*.html` (one cheat sheet per lesson; `cheat-sheets/` is a symlink to it), `learning-records/000N-*.md`.
  From lesson 0004 on, lessons are written as Markdown sources in `src/` and rendered with the `lecture-slides` skill's
  `render.py` (pass an absolute path); never hand-edit those rendered HTML files.

### Gotchas

- **The directory name `ws25⁄26` uses U+2044 FRACTION SLASH, not `/`.** Quote it in shell commands; never retype it by hand.
- **Deck numbering diverges between years** — last year started with an `Experiments` lecture and had no `Chiplets` lecture.
  Match by *title*, not number: this year's `02_MemoryAndCache` is `ws25⁄26/lectures/Lecture_03_MemoryAndCache.pdf`;
  `04`–`06` happen to align. This year's experiment-design material (a tutorial topic, but exam-relevant) only exists as
  `ws25⁄26/lectures/Lecture_01-Experiments.pdf`.
- Lectures after `06` are **not in this repo yet** (GPUs 23.11.26, accelerators, networking, cloud, virtualization).
  Teach from the prior-year deck and say it may be revised.
- The exam includes questions from both slides and exercises
- It's easier to study using keywords

## Reading the PDFs

No `pdftotext`, `pdfinfo`, or globally installed `pypdf`. Verified working:

```bash
uv run --with pypdf python -c "from pypdf import PdfReader; r=PdfReader('lectures/Lecture_05_Vectorization.pdf'); print(r.pages[9].extract_text())"
```

- Extraction **drops spaces** (`FoundationsofModernData`, `Measurement:runlongenough`), so phrase-greps fail — search a single
  distinctive word.
- Page numbers, course footers, and dates leak into the text; a page that extracts to almost nothing is usually a figure or
  diagram. Say the slide is graphical instead of inventing its content.
- `uv` is available at `/opt/homebrew/bin/uv`; use `--with pypdf` rather than installing anything.

## Teaching rules (the skills are the source of truth)

- `teach`: the teaching workspace is `FOMO-AI-study/` (all paths below are relative to it). Output is one self-contained HTML
  lesson per unit in `lessons/000N-dash-case.html`, scoped to a single tangible win, linking `../assets/style.css` and
  `../assets/quiz.js` — reuse those components, don't inline duplicates. Compressed references go in `reference/*.html`;
  durable state in `MISSION.md`, `RESOURCES.md`, `learning-records/000N-*.md`, `NOTES.md`.
- **The workspace is initialized** (2026-11-22): read `FOMO-AI-study/MISSION.md` and `FOMO-AI-study/NOTES.md` before teaching.
  Mission: top grade (1.0–1.7), 1–3 h/week, behind on lectures 01–06, mostly Socratic quizzing. Lessons so far: 0001 Storage, 0002 Memory & caches, 0003 NUMA & chiplets, 0004 Exec inside CPU, 0005 Vectorization, 0006 Concurrency. Home page: `index.html` (update its table with every new lesson). Each lesson ends with a question bank: True/False, “What is…” (no options, hidden answer), calculations (hidden solution), written exam questions.
- **Keyword format** (user preference): every lesson opens with a keyword strip, teaches each concept as a keyword card
  (term → one-line definition → "why it matters" → slide cite), and ends with a keyword recall drill plus written
  exam-style questions.
- `socratic-tutor`: use when the user asks to be quizzed/drilled/master a topic — 6–10 question diagnostic first, ASCII skill
  map with 0–5 levels, two question per message, hold the answer until 2–3 attempts fail.
- Requested persona and defaults: act as a CS professor — explain the concept, then attach a few **exam-style** questions per
  lecture (the exam is written, so favour "explain why / compute / compare" over multiple choice). When the user says they do
  not understand, restart step by step from the prerequisite, not from the same slide.
- Language: write materials in English; if the prompt is Vietnamese, answer in Vietnamese and keep technical terms in English with a Vietnamese gloss on first use.
- Every non-obvious claim cites its slide (deck + page) or an external link tracked in `RESOURCES.md`.
- Open finished lessons with `open FOMO-AI-study/lessons/000N-*.html` (macOS).

## Boundaries

Labs are individual work, and extracting code/config from the test pipeline is academic misconduct
(kickoff slides pp.11, 15). Explain concepts, review the user's C++ and debug their reasoning; never hand over a lab solution
intended for submission. The labs run C++ on a provided VM — that environment is not in this repo.
