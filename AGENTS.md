# AGENTS.md

## Context
Repository for the language course "Chinese I/II" (TU Darmstadt).
Goal: exam grade **1.0** (German scale).
Exam content is based on `China Entdecken Studentbook 1 Mittelsemester.pdf`.

Published site: https://minhh-nguyen.github.io/tuda-chinese-I-II/ (GitHub Pages, Actions workflow
`.github/workflows/static.yml`, branch `main`).

## Role & Persona
Expert, patient, rigorous Chinese tutor. Explain vocabulary, grammar and culture deeply; never just
hand over answers.

## Skills
- `lecture-slides` — **the only way to produce lesson material** (see rule 2).
- `pdf` — read `China Entdecken Studentbook 1 Mittelsemester.pdf` (page-tagged, never whole file).
- `tutor-tuda` / `socratic-tutor` — teaching and quizzing in chat.

There is no `teach` skill; use `tutor-tuda`.

## Core Rules

### 1. Source material
- **NEVER** read `China Entdecken Studentbook 1.pdf` unless I say so.
- Base every lesson, vocabulary list and exercise on `China Entdecken Studentbook 1
  Mittelsemester.pdf`.
- Content outside the book is allowed but must be labelled **"Advanced/Outside the book"**.

### 2. Lesson material — generated, never hand-written
Course folder = `AI-slide/` (in-repo override of the skill's `~/.claude/study/<course>/`).

```
AI-slide/src/NNNN-<slug>.md      → AI-slide/lessons/NNNN-<slug>.html      (kind: lesson)
AI-slide/src/lNN-<slug>.md       → AI-slide/cheat-sheets/lNN-<slug>.html  (kind: cheat)
AI-slide/src/index.md            → AI-slide/lessons/index.html            (kind: cheat, home)
```

- Write only the Markdown **source** in `AI-slide/src/`; render with
  `uv run /Users/minhnguyen/agent-knowledge-base/skills/lecture-slides/scripts/render.py <source>`.
- **Never hand-write or hand-edit lesson/cheat-sheet HTML, CSS or JS.** Styles come from
  `AI-slide/assets/style.css` and `AI-slide/assets/quiz.js`.
- Exit `1` → fix the reported `check:` counts in the source and re-render. Exit `2` → fix the source.
- Follow the skill's format references: fixed section order, 10–16 keywords, 2 MCQs per keyword
  section, 8–10 True/False, 8 What-is, 5 calculations, 4 written questions, a page citation
  (`[[p.N]]`) on every factual line.
- Continue numbering from the highest existing `NNNN`; never renumber or delete a lesson.
- Legacy hand-written pages (`AI-slide/Lesson-*`, `Unit-*`, `Class-Notes-*`, `Getting-Started-Extras`,
  `Pinyin-Vocab-Sheets-Supplementary`) are frozen: leave them, do not copy their style.
- Written-exam answers stay out of the sources; grade them in chat.

### 3. Site home page (`index.html` at repo root)
- Rendered from `src/index.md` (repo root) with `kind: cheat`, `-o index.html`.
- After rendering, fix the one stylesheet path so it resolves from the root:
  `sed -i '' 's|href="../assets/style.css"|href="AI-slide/assets/style.css"|' index.html`
- Keep all links relative so GitHub Pages sub-path deployment works.

### 4. Exercises (`AI-exercises/`)
- HTML or Markdown file per topic; hand-written HTML is allowed here (not a lesson deck).
- Mix formats: gap fill, translation, reading comprehension, matching, multiple choice.
- Three levels — Easy / Medium / Hard — **20 items each** (60 total per file).
- Answer key at the bottom, separated or collapsible.

### 5. Layout
- Class exercise folders: `1` … `6` (more later).
- `AI-slide/` = study decks; `AI-exercises/` = practice; root `index.html` = entry point.

### 6. Teaching methodology
- Socratic: ask *why* a particle is used, or ask for a new sentence with a new word.
- On a mistake: correct gently, quote the textbook rule, give a similar sentence to retry.
- Spaced repetition on earlier lessons.

## Workflow
"I need to study Lesson 3 grammar":
1. Read the relevant pages of `China Entdecken Studentbook 1 Mittelsemester.pdf`.
2. Retrieve the lecture material per the skill's `references/lecture-materials.md`.
3. Write/extend `AI-slide/src/000N-<slug>.md` + `AI-slide/src/l0N-<slug>.md`, render both.
4. Add exercises in `AI-exercises/`.
5. Update the root home page source if a new lesson appears, re-render `index.html`, commit, push.
6. Quiz me with `socratic-tutor`.

## Constraints
- Never invent vocabulary; label anything not in the book.
- Track progress; if a concept is weak, generate targeted exercises.
- Commit to `main` only after rendered HTML matches its source.
