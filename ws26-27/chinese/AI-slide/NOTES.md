# Notes (teacher's scratchpad)

## Learner preferences (2026-11-27)
- Goal: 1.0 in the midterm; exam soon.
- Time: not stated.
- Style: both (lesson then questions; Socratic in chat).
- Language: English prose in all generated material (learner override 2026-11-27), Chinese with pinyin; chat replies may stay Vietnamese.
- Wants: full coverage of Units 1–4; simple HTML.
- practice: yes — exercises only, no theory questions (learner request 2026-11-29). "Exercises" bank = gap fill, word order, translation, ask about the underlined part.

## Lesson format defaults
- Keyword strip + keyword cards (definition / why it matters / citation) + recall drill.
- Mid-lesson MCQs: 4 per section, usage only (what do you say, which sentence is correct), 3 options of similar length, vary the correct position.
- Question bank: 40 exercises, 8 writing tasks; no True/False, no What-is (doubled and made exercise-only 2026-11-29).
- Cheat sheet: one per lesson, made alongside it.
- Written exam answers withheld; graded in chat.

## Course plan (≈30 min per unit)
0. Getting Started (pinyin, tones, characters, strokes, classroom) — written 2026-11-27
1. Unit 1 你好 (greetings, names, 叫/姓/是, 呢) — written 2026-11-27
2. Unit 2 (nationality, 吗, 哪里/哪, 不) — written 2026-11-27
3. Unit 3 (family, jobs, 也/都, word order II, 的) — written 2026-11-27
4. Unit 4 (describing people, 谁, numbers, 多大, 真/很) — written 2026-11-27

## Working notes
- Citations use the printed book page numbers (p.10–60), not PDF indices. PDF index = printed page − 9 (e.g. p.22 → PDF page 13).
- The PDF text layer is garbled (rotated scans); facts were checked from page images on 2026-11-24.
- Earlier errors to avoid: Wang Yu = 王玉 (not 王宇); Steve = 史蒂夫; book uses 哪里 (not 哪儿); 几岁 is not taught, only 多大 + 岁; hard sounds are q, x, r, ü.
- Learner struggled to name tones (mā level vs mǎ dip) in the first diagnostic; Q2 on tone confusion still unanswered.
- Class handouts (folders 1–6) add A-不-A questions, 定语 + 的, family terms, extra countries: see project AI-slide/Class-Notes-Folders-1-6.html.

## 2026-11-27
- Produced lessons 0001–0005 and cheat sheets l00–l04 covering Getting Started + Units 1–4.
- Review next: tones, 不/也/都 order, 的 omission rule, 谁 position, numbers 11–99.
- Location override (learner, 2026-11-27): course workspace lives in the project folder `AI-slide/` (src/, lessons/, cheat-sheets/, assets/ copied from the skill), not in ~/.claude/study. Render with an absolute source path: `uv run ~/.claude/skills/lecture-slides/scripts/render.py "<abs>/AI-slide/src/<file>.md"` (a relative path makes render.py treat a lesson as a cheat sheet).
- All 5 lessons and 5 cheat sheets rendered with exit 0. Lesson 0005 also links Review 1 (pp.57–60) in its cheat sheet.
- Not covered by these lessons: class-only handout content (A-不-A questions, 定语 + 的, extended family terms, extra countries) — see AI-slide/Class-Notes-Folders-1-6.html.
- Workspace moved by the learner to `AI-Chinese-study/AI-slide/` (git repo). Home page: `lessons/index.html`, rendered from `src/index.md` with `-o lessons/index.html` (kind: cheat, so ../assets paths resolve).
- Language override (2026-11-27): all lessons, cheat sheets and the index rewritten in English; all re-rendered with exit 0; index links checked.

## 2026-11-29 — one renderer for the whole site

- Sources: `src/ws26-27/chinese/AI-slide/` (site repo root). Render with `uv run ~/.claude/skills/lecture-slides/scripts/render.py <source>`.
- Header/footer: `template/header.html`; hand-written pages get it from the skill's `scripts/chrome.py`.
- `assets/style.css` and `assets/quiz.js` are copies of the skill's files. Answer options are shuffled on every load.
