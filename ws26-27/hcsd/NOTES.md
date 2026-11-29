# Notes: learning preferences and workspace decisions

## Preferences (from the learner and `AGENTS.md`)
- Keywords and bullet points over prose. Short sentences. Slide quotes in “…”, cites inline as `L01 p.x`.
- Visualise first (small example or figure), algebra second.
- Format per lesson, copied from the PMPP workspace (`tuda_pmpp/PMPP-AI-study`): keyword strip → keyword cards (term → definition with slide quote → “why it matters” → cite) → click-to-answer MCQs per section (20 per lesson) → keyword recall drill → True/False → What is…? → Calculations → written exam-style questions graded in chat.
- Every question set has 20 questions, 10 easy and 10 hard (raised from 10 on 2026-11-23 because the exam matters a lot; the generator enforces it). Options of similar length, correct position varies.
- No coding exercises written for the learner. `# TODO` cells in notebooks stay theirs.
- Vietnamese or “I'm stuck” means one step at a time, explained in Vietnamese first.
- Lessons go in `AI-study-hcsd/` only. Never write into `slides/` or `exercises/`.

## Workspace decisions
- Pages are generated: `tools/lessongen/lessongen.py` plus one data module per lecture (`l01.py` …). Run from `tools/lessongen/`:
  `PYTHONDONTWRITEBYTECODE=1 python -I lessongen.py l01`
  It writes the lesson to `lessons/` and a cheat sheet to `reference/`. Edit the data module, not the HTML.
- Shared assets in `assets/` (copied from PMPP): `course.css`, `components.css`, `course.js` (progress checkboxes, localStorage key `hcsd-learn-progress-v1`), `bq.js` (click-to-answer).
- Lesson numbers follow lectures for now: 0001 = lecture 1, and so on.
- The HCSD slides are PDFs with page = slide number, so cites like `L01 p.21` match the PDF page.
- Progress checkboxes use localStorage as a convenience only. The learning record in `learning-records/` is the real log.
- The first version of lesson 0001 used a custom Socratic widget and was replaced by this format on the learner's request. The “FOMO project” is the learner's other course workspace, whose style the PMPP workspace copies. Its original folder was not found on disk, so PMPP is the template.
- The `teach` and `socratic-tutor` skills named in `AGENTS.md` were not available. Their conventions are followed by hand: one question at a time in chat, no answer before an attempt, a narrower question after a wrong answer.

## Exercise guides
- `tools/lessongen/exgen.py` + `ex01.py` … `ex06.py` write `exercise-guides/exNN-<slug>.html`. Run from `tools/lessongen/`: `PYTHONDONTWRITEBYTECODE=1 python -I exgen.py ex01 …`.
- A guide explains each TODO (what, idea, self-check, pitfall), has 6 pre-coding questions (3 easy, 3 hard) and 5 written questions. It never contains solution code: the learner writes it.
- Lectures 3–6 were drafted by parallel agents from the slides. Page numbers cite PDF pages; printed footer numbers differ in L03 (part 2: +42), L04 (+1 from p.39), L05 (+2 from p.32).
- Slide readings the agents flagged as unsure: L04 p.45 (loss balancing), L05 p.31 and p.59 (jumbled tables), no WGAN-GP formula on the L05 slides (taught from p.31, p.60–61), ArcFace margin unit (L03). Check against the PDF when they matter.

## To do (extras)
- Not yet built (exist in PMPP): per-lecture hub pages, `slide-checklist`, `skill-map`, `glossary`, `drills.js` numeric drills, `review-deck.js` spaced review. Add when the learner asks.
- “Read the code” questions: lecture 2 has 10 (from slide snippets). Lectures 3, 5 and 6 slides show almost no code, so `code=[]` there.
- Lecture 2 is large (74 slides), so lesson 0002 has 39 keywords and ~60 min. Split it in two if it feels too long.
- Lecture 2 numbers (optimisers by hand, backprop by hand, param counts) were re-computed in Python and match the slides. Lectures 3–6 numbers were re-computed by their agents; “Hypothetical:” marks invented ones.
- Lectures 7–12: add when slides arrive.

## 2026-11-29 — one renderer for the whole site

- This replaces the earlier `lessongen`/`kwgen` generators, `course.css`, `components.css`, `course.js` and `bq.js`, which were removed.
- Sources: `src/ws26-27/hcsd/` (site repo root). Render with `uv run ~/.claude/skills/lecture-slides/scripts/render.py <source>`.
- Header/footer: `template/header.html`; hand-written pages get it from the skill's `scripts/chrome.py`.
- `assets/style.css` and `assets/quiz.js` are copies of the skill's files. Answer options are shuffled on every load.
- Keyword lessons use `bank: 20` (20 per format, 10 easy + 10 hard).

## 2026-11-29 — lecture pages from raw Markdown

- Lecture pages 01–06 already followed the slides; added redrawn diagrams as ```` ```figure ```` blocks (Mermaid): L01 3, L02 5, L03 5, L04 5, L05 5, L06 6. The same blocks are appended to `raw/hcsd/*.md` under "Figures (redrawn from the slides)".
