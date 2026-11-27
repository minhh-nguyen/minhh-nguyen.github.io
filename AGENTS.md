# AGENTS.md

## What this repo is

GitHub Pages **user site** for `https://minhh.systems/`: a static HTML/CSS monorepo, no build step, no package manager, no tests.

The WS 26/27 course study sites used to live in separate repositories; they were merged into this repo under `ws26-27/<course>/` on 2026-11-27 via `git subtree add` (per-course history preserved, not squashed — each original commit keeps its authored date). Their old repos (`minhh-nguyen/tuda-fomo`, `tuda_pmpp`, `tuda_hcsd`, `tuda-chinese-I-II`) are retired; do not re-split them back out or re-add them as separate repos.

- `/ws26-27/` — hub page linking to all four course sites for this term.
- `/ws26-27/fomo/` — Foundations of Modern Data Systems
- `/ws26-27/pmpp/` — Programming Massively Parallel Processors
- `/ws26-27/hcsd/` — Human-Centric Synthetic Data
- `/ws26-27/chinese/` — Chinese I & II (its `index.html` is generated from `AI-slide/src/index.md` via the `lecture-slides` skill render script — see its own `AGENTS.md`; the shared header/footer markup added below the stylesheet `<link>` is hand-added and will need to be re-added if that file is ever fully re-rendered)

Each course keeps its own internal lesson/exercise pages, CSS and JS exactly as in its original repo — only each course's top-level `index.html` was touched, to wire in the shared header/footer component below. Do not rewrite lesson/exercise content to "match" the other courses unless asked.

## Layout

- `index.html` — academic blog-style homepage: intro, courses pointer, writing, about.
- `blog/index.html` — blog index; no posts yet.
- `ws26-27/index.html` — hub page for this term's four course sites.
- `ws26-27/<course>/` — one course's own site, each still carrying its own local stylesheet(s)/scripts.
- `assets/site.css` — the stylesheet for the home page and blog.
- `assets/site-nav.js` + `assets/site-nav.css` — the shared header/footer component injected into each `ws26-27/<course>/index.html` (via `data-site-header`/`data-site-footer` mount points) so the four course sites don't each carry their own copy of the same cross-site nav markup. Self-contained styling (does not read each course's own `:root` tokens) so it looks identical everywhere it's mounted.
- `assets/theme.js` — shared light/dark toggle behavior for every page that has a `[data-theme-toggle]` button (home/blog/hub buttons are static markup; the four course pages get theirs from `site-nav.js`). Reads/writes `localStorage["theme"]` and sets `data-theme="light"|"dark"` on `<html>`. Each page also carries a tiny inline `<script>` in `<head>` (before any stylesheet/script tag) that applies the stored choice immediately, to avoid a flash of the wrong theme.
- `.github/workflows/static.yml` — deploys on push to `main`

## Rule

- Use tailwindcss and reactjs
- Keep the code human-readable and clean code
- Prefer separate into components to reuse

## Design constraints

Keep the visual tone identical to the course sites (Tufte-ish academic paper):

- Palette lives in each stylesheet's CSS variables: paper `#fdfcf8`, ink `#1c1b19`, accent maroon `#7a3b2e`, muted `#6d6862`, rules `#dcd7cd` (home/blog/hub, HCSD, PMPP) or paper `#fffff8`, accent `#8b2e16` (FOMO, Chinese). Do not drift to a new accent.
- Serif body stack (`Iowan Old Style`, Palatino, Georgia). No external fonts, CDNs, or frameworks.
- Reuse existing classes (`.wrap`, `.card`, `.badge`, `.lede`, `.note`, `.entry-list`) before adding new ones.
- Theme follows `prefers-color-scheme` by default, with an explicit override: every page's dark-mode `@media` block is scoped `:root:not([data-theme="light"])`, plus a `:root[data-theme="dark"]` block with the same values, so a visitor's manual choice (the sun/moon button, via `assets/theme.js`) always wins over the OS setting. When adding a new hardcoded color to any stylesheet, give it a CSS variable with a dark counterpart in both blocks instead of a bare hex value — see `--card` in `assets/site.css` for the pattern.

## Preview and deploy

- Local preview: `python3 -m http.server 8000` then open `http://localhost:8000/`. All course sites now live under `/ws26-27/` and preview locally like any other page.
- Deploy: push to `main`. The workflow uploads the **entire repo root** (`path: '.'`), so anything committed becomes public. Never commit drafts, secrets, `.env`, or large binaries.
- The workflow has a `sleep 10` step for artifact-API eventual consistency. Do not remove it to "speed up" deploys.
- Custom domain `minhh.systems` is configured outside this repo; there is no `CNAME` file. Do not add or change domain/Pages config unless explicitly asked.

## Adding content

- New blog post: create `blog/<slug>.html`, copy the head/header/footer from `blog/index.html`, and add an `<li>` to the `.entry-list` block (template is commented in that file).
- Use absolute paths (`/assets/site.css`, `/blog/`) so pages work at any depth.
- Keep pages self-contained; no JS unless it earns its place.
