# template/

A scaffold for new `ws26-27/<course>/` sites, so every new course starts out
identical to the existing four (HCSD, PMPP, FOMO, Chinese I & II) instead of
each being designed from scratch by a different agent/chat.

## What's here

- `skeleton/` — one course's starting files: `index.html` (with `{{COURSE_TITLE}}`,
  `{{COURSE_LABEL}}`, `{{COURSE_LEDE}}` placeholders), `assets/course.css` +
  `assets/components.css` (the same stylesheet pair HCSD and PMPP use — already
  wired for the site's palette and for the light/dark toggle via `--card` and
  the `:root[data-theme="dark"]` override), `MISSION.md`/`NOTES.md`/`RESOURCES.md`,
  and empty `lessons/`/`reference/` folders.
- `new-course.sh` — copies `skeleton/` into `ws26-27/<slug>/` and fills in the
  placeholders.

## Using it (for an agent setting up a new course)

```
template/new-course.sh <slug> "<Course Title>" "<Badge Label>" ["<one-line lede>"]
```

Run it from the repo root. Then do the two steps it prints:

1. Add `{ slug: "<slug>", label: "<Badge Label>" }` to the `COURSES` array in
   `assets/site-nav.js`, so every course's header can link to the new one.
2. Add a `.card` link to the new course inside `ws26-27/index.html`'s `.grid`
   (the script prints the exact markup to paste).

Do not hand-write a new course's `index.html`/CSS from scratch, and do not
copy an _existing_ course folder (e.g. `ws26-27/hcsd/`) as a starting point —
always start from `template/skeleton/`, so new sites don't inherit one
course's course-specific JS/markup (progress bars, quiz widgets, etc.) by
accident. Lesson/exercise pages themselves are not templated here — each
course's content is still its own; only the shared chrome and palette are.

## Keeping the template in sync

If `assets/site-nav.js`, `assets/site-nav.css`, or `assets/theme.js` change in
a way that affects how a course page should reference them, no update is
needed here — `skeleton/index.html` only links to `/assets/...` by absolute
path, it doesn't vendor a copy. If the _shared course_ stylesheet pair
(`course.css`/`components.css`) gains a new widget that should be available
to every future course, update `skeleton/assets/` to match, not just one
course's copy.
