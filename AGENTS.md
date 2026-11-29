# AGENTS.md

## Global lessons

Before working, read `~/.agents/AGENTS.md` and follow it: it holds the lessons shared by every agent on this machine.
When you make a mistake, record it there, as that file describes, not in this file. This file holds only rules specific to this repo.

## What this repo is

GitHub Pages **user site** for `https://minhh.systems/`: a static HTML/CSS monorepo, no build step, no package manager, no tests.

The WS 26/27 course study sites used to live in separate repositories; they were merged into this repo under `ws26-27/<course>/` on 2026-11-27 via `git subtree add` (per-course history preserved, not squashed — each original commit keeps its authored date). Their old repos (`minhh-nguyen/tuda-fomo`, `tuda_pmpp`, `tuda_hcsd`, `tuda-chinese-I-II`) are retired; do not re-split them back out or re-add them as separate repos.

- `/ws26-27/` — hub page linking to all four course sites for this term.
- `/ws26-27/fomo/` — Foundations of Modern Data Systems
- `/ws26-27/pmpp/` — Programming Massively Parallel Processors
- `/ws26-27/hcsd/` — Human-Centric Synthetic Data
- `/ws26-27/chinese/` — Chinese I & II (its `index.html` is rendered from `src/ws26-27/chinese/index.md`; the renderer adds the theme script, header and footer itself)

Each course keeps its own internal lesson/exercise pages, CSS and JS exactly as in its original repo — the top-level `index.html` was touched to add the cross-site header/footer nav (plain static markup, same pattern as the home page — see Layout below), and every inner page got the theme inline script (see Layout). Do not rewrite lesson/exercise content to "match" the other courses unless asked.

Why every page needs that inline script: course stylesheets key dark mode off `@media (prefers-color-scheme: dark)` scoped to `:root:not([data-theme="light"])`. A page without the script never sets `data-theme`, so a visitor who picked light on one page silently gets the OS dark theme on the next one. That was a real bug (81 pages) — do not add a page without the script.

## One renderer

- Every keyword lesson and cheat sheet is written as Markdown in `src/ws26-27/<course>/` and rendered by
  the `lecture-slides` skill (`scripts/render.py`). Edit the source, not the HTML. This supersedes the
  hand-written course chrome described below for everything under `ws26-27/<course>/`.
- Header and footer of course pages: `template/header.html`, applied with the skill's `scripts/chrome.py`.
- `ws26-27/<course>/assets/{style.css,quiz.js}` are identical copies of the skill's files
  (`chinese/` keeps its copy in `AI-slide/assets/`).
- Course pages use the skill palette (paper `#fffff8`, accent `#8b2e16`).

## Layout

- `index.html` — academic blog-style homepage: intro, courses pointer, writing, about.
- `blog/index.html` — blog index; no posts yet.
- `ws26-27/index.html` — hub page for this term's four course sites.
- `ws26-27/<course>/` — one course's own site, each still carrying its own local stylesheet(s)/scripts.
- `assets/site.css` — the stylesheet for the home page and blog.
- `assets/favicon.ico` — a 1×1 fully transparent icon; every page links it (`<link rel="icon" href="/assets/favicon.ico">`) so tabs stop showing the browser's default globe. Rendered course pages get the link from the `lecture-slides` skill's `scripts/chrome.py`, so re-rendering keeps it.
- The cross-site header (`<header class="site-header">` with `.site-name`/`nav`/the theme-toggle `<button>`) and footer (`<footer class="site-footer">`) are **plain static HTML, hand-written into every page** (home, blog, the hub, and all four courses) — not a shared script. The CSS lives in `assets/site.css` for home/blog/hub and in each course's `assets/style.css`, so the chrome already follows that page's light/dark theme with no separate palette to keep in sync. There used to be a `assets/site-nav.js`/`site-nav.css` that injected this markup at runtime instead — it was removed because the markup never varies per request, so injecting it only cost two extra requests and a visible empty-header flash for no benefit; see `template/AGENTS.md` for what adding a new course now requires instead (a few manual edits, same as adding a link anywhere else on a static site).
- `assets/theme.js` — the theme code for every page's `[data-theme-toggle]` button. It resolves `data-theme` on `<html>` itself (stored `localStorage["theme"]`, else `prefers-color-scheme`) and wires the buttons on `DOMContentLoaded`, so it works both blocking in `<head>` (home/blog/hub) and with `defer` at the end of `<body>` (what `chrome.py` writes for course pages). Do not go back to a button-only version: the `<head>` placement then wires zero buttons and the toggle silently dies. Every page must link it as `/assets/theme.js?v=N`; bump `N` in the same commit whenever the file changes (also in `chrome.py`), because both GitHub Pages and `python -m http.server` will otherwise serve a cached copy that still looks like the old bug.
- `.github/workflows/static.yml` — deploys on push to `main`

## Rule

- Use tailwindcss and reactjs
- Keep the code human-readable and clean code
- Prefer separate into components to reuse

## Design constraints

Keep the visual tone identical to the course sites (Tufte-ish academic paper):

- Palette lives in each stylesheet's CSS variables: paper `#fdfcf8`, ink `#1c1b19`, accent maroon `#7a3b2e`, muted `#6d6862`, rules `#dcd7cd` (home/blog/hub) or paper `#fffff8`, accent `#8b2e16` (all course pages). Do not drift to a new accent.
- Serif body stack (`Iowan Old Style`, Palatino, Georgia). No external fonts, CDNs, or frameworks.
- Reuse existing classes (`.wrap`, `.card`, `.badge`, `.lede`, `.note`, `.entry-list`) before adding new ones.
- Theme follows `prefers-color-scheme` by default, with an explicit override: every page's dark-mode `@media` block is scoped `:root:not([data-theme="light"])`, plus a `:root[data-theme="dark"]` block with the same values, so a visitor's manual choice (the sun/moon button, via `assets/theme.js`) always wins over the OS setting. With JS enabled, each page's inline head script always sets `data-theme` explicitly, so the `@media` block is effectively a noscript-only fallback — it's intentional duplication, not an oversight, so don't "simplify" it away to just the `[data-theme="dark"]` block. When adding a new hardcoded color to any stylesheet, give it a CSS variable with a dark counterpart in both blocks instead of a bare hex value — see `--card` in `assets/site.css` for the pattern.

## Preview and deploy

- Local preview: `python3 -m http.server 8000` then open `http://localhost:8000/`. All course sites now live under `/ws26-27/` and preview locally like any other page.
- Deploy: push to `main`. The workflow uploads the **entire repo root** (`path: '.'`), so anything committed becomes public. Never commit drafts, secrets, `.env`, or large binaries.
- The workflow has a `sleep 10` step for artifact-API eventual consistency. Do not remove it to "speed up" deploys.
- Custom domain `minhh.systems` is configured outside this repo; there is no `CNAME` file. Do not add or change domain/Pages config unless explicitly asked.

## Adding content

- New blog post: create `blog/<slug>.html`, copy the head/header/footer from `blog/index.html`, and add an `<li>` to the `.entry-list` block (template is commented in that file).
- Use absolute paths (`/assets/site.css`, `/blog/`) so pages work at any depth.
- Keep pages self-contained; no JS unless it earns its place.
