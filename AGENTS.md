# AGENTS.md

## What this repo is

GitHub Pages **user site** for `https://minhh.systems/`. It is the root homepage only: static HTML/CSS, no build step, no package manager, no tests.

The course sites are **separate repositories** deployed as GitHub Pages project sites under the same domain. They are not directories here:

- `/tuda-fomo/` — Foundations of Modern Data Systems
- `/tuda_pmpp/` — Programming Massively Parallel Processors (source: `../tu-darmstadt/tuda_pmpp`, repo `minhh-nguyen/tuda_pmpp`)
- `/tuda_hcsd/` — Human-Centric Synthetic Data
- `/tuda-chinese-I-II/` — Chinese I & II

Do not copy course content into this repo. Edit the course's own repo and link to it with root-relative URLs (`/tuda_pmpp/`, not `tuda_pmpp/`), because this site is served from the domain root.

## Layout

- `index.html` — academic blog-style homepage: intro, course cards, writing, about.
- `blog/index.html` — blog index; no posts yet.
- `assets/site.css` — the only stylesheet; shared by home and blog.
- `.github/workflows/static.yml` — deploys on push to `main`

## Rule

- Use tailwindcss and reactjs
- Keep the code human-readable and clean code
- Prefer separate into components to reuse

## Design constraints

Keep the visual tone identical to the course sites (Tufte-ish academic paper):

- Palette lives in `assets/site.css` CSS variables: paper `#fdfcf8`, ink `#1c1b19`, accent maroon `#7a3b2e`, muted `#6d6862`, rules `#dcd7cd`. Dark mode is handled via `prefers-color-scheme`.
- Serif body stack (`Iowan Old Style`, Palatino, Georgia). No external fonts, CDNs, or frameworks.
- Reuse existing classes (`.wrap`, `.card`, `.badge`, `.lede`, `.note`, `.entry-list`) before adding new ones.
- Course sites use `#fdfcf8`/`#7a3b2e` (PMPP, HCSD) or `#fffff8`/`#8b2e16` (FOMO). Do not drift to a new accent.

## Preview and deploy

- Local preview: `python3 -m http.server 8000` then open `http://localhost:8000/`. Root-relative links to course sites will 404 locally — that is expected; they exist only on the deployed domain.
- Deploy: push to `main`. The workflow uploads the **entire repo root** (`path: '.'`), so anything committed becomes public. Never commit drafts, secrets, `.env`, or large binaries.
- The workflow has a `sleep 10` step for artifact-API eventual consistency. Do not remove it to "speed up" deploys.
- Custom domain `minhh.systems` is configured outside this repo; there is no `CNAME` file. Do not add or change domain/Pages config unless explicitly asked.

## Adding content

- New blog post: create `blog/<slug>.html`, copy the head/header/footer from `blog/index.html`, and add an `<li>` to the `.entry-list` block (template is commented in that file).
- Use absolute paths (`/assets/site.css`, `/blog/`) so pages work at any depth.
- Keep pages self-contained; no JS unless it earns its place.
