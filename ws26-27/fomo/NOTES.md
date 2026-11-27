# Notes (teacher's scratchpad)

## Learner preferences (2026-11-22)
- Goal: top grade (1.0–1.7). Time: 1–3 h/week. Behind on most of lectures 01–06.
- Style: both "lesson then questions" and Socratic, **focus on Socratic quizzing**.
- Wants: generated questions + summaries; will ask when something is unclear → restart from the prerequisite.
- **Keywords**: studies best by keywords → keyword strip + keyword cards (definition / why it matters / cite) + recall drill in every lesson.
- All generated material lives in `AI-study/` (repo root holds only course PDFs).
- **Question bank in every lesson** (2026-11-23): ~8–10 True/False (click, explanation), ~8 “What is…” open questions with hidden answer, ~5 calculations with hidden worked solution, then 4 written exam questions (answers withheld → graded in chat).
- **Mid-lesson MCQs** (2026-11-23): ~2 multiple-choice per section, ~9–10 per lesson, 3 options of similar length, vary the correct position.
- Cheat sheets: one per lesson, made alongside it (declined batch-generating all lectures up front, 2026-11-22).
- Vietnamese prompt → answer in Vietnamese, technical terms stay English with a gloss.

## Catch-up plan (≈30–45 min per unit)
Today is 22.11.26; GPUs lecture is 23.11.26. Lectures 01–06 are out.
1. 0001 Storage (L01) — written (keyword version)
2. 0002 Memory & caches (L02) — written
3. 0003 NUMA / chiplets (L03) — written
4. 0004 Execution inside the CPU (L04) — written
5. 0005 Vectorization / SIMD (L05) — written
6. 0006 Concurrency & parallelism (L06) — written
7. Experiments / performance analysis (tutorial; only in `ws25⁄26/lectures/Lecture_01-Experiments.pdf`)
Then keep pace with new lectures; spaced review of earlier units interleaved in quizzes.

## Working notes
- Each deck ends with an "Exam-style questions" slide — use these as the target for each unit.
- Lecture 05 has no exam-style slide; slide numbers printed on slides are PDF page + 1 from slide 26 on (lessons cite printed numbers).

## 2026-11-27
- Produced lessons 0004 (Exec inside CPU, 16 keywords) and 0005 (Vectorization, 16 keywords) with the `lecture-slides` skill:
  sources in `src/`, rendered with `uv run ~/.claude/skills/lecture-slides/scripts/render.py <absolute path>`
  (a relative path makes the renderer misclassify the lesson as a cheat sheet). `cheat-sheets/` is a symlink to `reference/`.
- Each new lesson: 10 MCQs, 10 T/F, 8 What-is, 5 calculations, 4 written questions.
- Calculations that use assumed numbers: none in 0004/0005 (all from slides or derived from them).
- Learner has not yet answered any quiz or diagnostic; next: diagnostic Q1, then grade written answers. Next lesson: 0006 Concurrency (L06).

## 2026-11-27 (later)
- Produced lesson 0006 (Concurrency & parallelism, 16 keywords) + L06 cheat sheet; slide numbers cited as printed (PDF p.11 = slide 17 onward, +6).
- Added `index.html` home page linking all lessons, cheat sheets and state files.
- Next: 0007 GPUs (deck already in lectures/); learner still has no quiz answers recorded.
