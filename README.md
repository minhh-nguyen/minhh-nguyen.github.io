# My Page

Personal academic site for [minhh.systems](https://minhh.systems/): static HTML, no build step, no dependencies.

## Preview

```sh
python3 -m http.server 8000
# open http://localhost:8000/
```

## Structure

```
index.html        home: about, research, publications, teaching, writing, contact
blog/index.html   writing index
blog/_template.html   copy this to start a new post
assets/site.css   the only stylesheet
assets/theme.js   light/dark toggle (localStorage + prefers-color-scheme)
assets/favicon.ico
```

## Adding a post

1. `cp blog/_template.html blog/my-post.html`
2. Edit title, description, date and body; drop the `robots` meta line.
3. Add an `<li>` to the `.entry-list` in `blog/index.html`.

## Deploy

Push to `main`. `.github/workflows/static.yml` uploads the repo root to GitHub Pages.
