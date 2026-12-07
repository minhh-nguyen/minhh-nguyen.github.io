# AGENTS.md

## Global lessons

Before working, read `~/.agents/AGENTS.md` and follow it. Record mistakes there, not here.
This file holds only rules specific to this repo.

## What this repo is

A personal academic website at `https://minhh.systems/`: hand-written static HTML/CSS.
No build step, no package manager, no framework, no tests, no JS beyond the theme toggle, the post sidebar and the post list.

It used to host WS 26/27 course study sites. Those were removed to start a clean,
academic personal site; the last version with them is tagged `ws26-27-archive`.

## Layout

- `index.html` — home: about, research, publications, teaching, writing, contact.
- `blog/index.html` — writing index (one `.post-card` per post).
- `blog/_template.html` — post template; not linked, `noindex`.
- `assets/site.css` — the only stylesheet.
- `assets/theme.js` — theme logic for `[data-theme-toggle]` and `data-theme` on `<html>`.
- `assets/toc.js` — post sidebar: current section, folding on small screens.
- `assets/posts.js` — fills each `.post-card` from the post's `h1`, `.meta` and `.lede`.
- `assets/favicon.ico` — 1×1 transparent icon; every page links it.
- `.github/workflows/static.yml` — deploys the repo root on push to `main`.

Use absolute paths (`/assets/site.css`, `/blog/`) so pages work at any depth.

## Theme (do not regress)

- `theme.js` resolves `data-theme` itself (`localStorage["theme"]`, else `prefers-color-scheme`)
  and wires the toggle on `DOMContentLoaded`. Load it blocking in `<head>` as
  `/assets/theme.js?v=N`; it also works `defer`red at body end.
- Bump `N` in the same commit whenever `theme.js` changes: GitHub Pages and
  `python -m http.server` both cache aggressively.
- Dark colours exist twice in `site.css`: inside
  `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {…} }`
  (noscript fallback) and in `:root[data-theme="dark"] {…}`. Both blocks are needed.
- New colour? Add a variable and its dark counterpart in both blocks — no bare hex values
  inside rules (see `--card`).

Every page must include: charset, viewport, description, `/assets/site.css`,
`/assets/favicon.ico`, `theme.js`, and the shared `.site-header` markup with the toggle
button.

## Design

- Tufte-ish academic paper: paper `#fdfcf8`, ink `#1c1b19`, accent maroon `#7a3b2e`,
  muted `#6d6862`, rules `#dcd7cd`.
- Serif stack (`Iowan Old Style`, Palatino, Georgia). No external fonts or CDNs.
- Reuse existing classes (`.wrap`, `.card`, `.badge`, `.lede`, `.note`, `.meta`,
  `.entry-list`, `.grid`) before adding new ones.
- Text spans the full `.wrap` width by design; do not reintroduce `max-width` on
  `p`, `.lede` or `.card`.

## Adding content

- New post: `cp blog/_template.html blog/<slug>.html`, edit, remove the `robots` meta,
  copy a `.post-card` in `blog/index.html` and change its `href`; put the same card
  under Writing in `index.html` to feature it there. The comment at the top
  of the template explains the sidebar, code blocks and figures. Bump `?v=N` when
  `toc.js` or `posts.js` changes.
- Publications: `.entry-list` entries, newest first, `<span class="date">` holds the year.
- Keep pages self-contained; no JS unless it earns its place.

## Deploy

- Local: `python3 -m http.server 8000`, then `http://localhost:8000/`.
- Push to `main` deploys. The workflow uploads the whole repo root (`path: '.'`),
  so nothing private may be committed.
- The `sleep 10` step in the workflow is for artifact-API consistency; leave it.
- Custom domain `minhh.systems` is configured outside the repo; there is no `CNAME`.
