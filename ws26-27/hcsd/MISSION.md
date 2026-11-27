# Mission

## Why

- Pass HCSD (Human-Centric Synthetic Data, TU Darmstadt, WS 2026/27) with grade **2.0** (German scale, 1.0 best).
- Reach it by understanding the slides, not by finishing every notebook.
- The learner is an ML beginner, so concepts are built from the ground up.

## Success looks like

- Can explain every keyword of each lecture in one or two plain sentences, with the slide number.
- Can answer definition, derivation and trade-off questions in the style of the exam: ELBO/KL, reparameterisation, margin losses, EER/TAR@FAR, GAN losses, DDPM vs DDIM, classifier-free guidance, FID.
- Can discuss data and privacy framing (GDPR, re-identification, leakage), which is graded content too.
- Gets 14 of 20 on each question set (MCQ, True/False, What is…?, Calculations, written) before moving on.

## Constraints

- Slides in `slides/` are the source of truth. Every claim is cited as `L0N p.x`. Teach from the slides, not from memory.
- Same format as the learner's other course workspaces (PMPP, FOMO): keyword lessons, short sentences, slide quotes in “…”, click-to-answer questions, cheat sheet per lecture.
- Every question set has exactly 20 questions: 10 easy and 10 hard, covering the whole lesson. The generator enforces this.
- No notebook code is written for the learner. `# TODO` cells are their work. Notebook concepts can be taught; answers are not pasted.
- All lessons, slides and reference pages live in `AI-study-hcsd/`. Nothing is written to `slides/` or `exercises/`.
- English content. If the learner writes Vietnamese or says they are stuck, explain step by step in Vietnamese first.

## Plan

| #    | Lesson                       | Lecture       | Status                        |
| ---- | ---------------------------- | ------------- | ----------------------------- |
| 0001 | Why synthetic human data     | 1             | ready, not yet worked through |
| 0002 | Neural network preliminaries | 2             | ready, not yet worked through |
| 0003 | Representation learning      | 3 (parts 1–2) | ready, not yet worked through |
| 0004 | VAEs and ELBO                | 4             | ready, not yet worked through |
| 0005 | GANs and WGAN-GP             | 5             | ready, not yet worked through |
| 0006 | Diffusion I                  | 6             | ready, not yet worked through |

Pick the next lesson from the weakest row in `learning-records/`, not from lecture order.

## Out of scope

- Lectures 7–12 until their slides are on disk.
- Finishing optional or advanced notebook tasks.
- Project work (`projects.pdf`) unless asked.
