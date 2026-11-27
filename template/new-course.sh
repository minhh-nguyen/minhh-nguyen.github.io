#!/usr/bin/env bash
# new-course.sh — scaffold a new ws26-27/<slug>/ course site from template/skeleton/.
#
# Usage:
#   template/new-course.sh <slug> "<Course Title>" "<Badge Label>" ["<one-line lede>"]
#
# Example:
#   template/new-course.sh robotics "Introduction to Robotics" "ROBOTICS" \
#     "Kinematics, control, and perception, tied to the lab exercises."
#
# Run this from the repo root. It only creates files under ws26-27/<slug>/ —
# it does not touch assets/site-nav.js or ws26-27/index.html. After it runs,
# do the two manual steps it prints at the end.

set -euo pipefail

if [ "$#" -lt 3 ]; then
    echo "Usage: $0 <slug> \"<Course Title>\" \"<Badge Label>\" [\"<one-line lede>\"]" >&2
    exit 1
fi

SLUG="$1"
TITLE="$2"
LABEL="$3"
LEDE="${4:-Keyword lessons, worked exercises, question banks, and cheat sheets.}"

if ! [[ "$SLUG" =~ ^[a-z0-9][a-z0-9-]*$ ]]; then
    echo "error: slug must be lowercase letters, digits, and hyphens only (got: $SLUG)" >&2
    exit 1
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TEMPLATE_DIR="$REPO_ROOT/template/skeleton"
DEST_DIR="$REPO_ROOT/ws26-27/$SLUG"

if [ -e "$DEST_DIR" ]; then
    echo "error: $DEST_DIR already exists" >&2
    exit 1
fi

cp -R "$TEMPLATE_DIR" "$DEST_DIR"

# Placeholder substitution (index.html only — the other files have none).
sed -i '' \
    -e "s/{{COURSE_TITLE}}/$TITLE/g" \
    -e "s/{{COURSE_LABEL}}/$LABEL/g" \
    -e "s/{{COURSE_LEDE}}/$LEDE/g" \
    "$DEST_DIR/index.html"

echo "Created $DEST_DIR"
echo
echo "Two manual steps left:"
echo
echo "1. In assets/site-nav.js, add to the COURSES array:"
echo "     { slug: \"$SLUG\", label: \"$LABEL\" },"
echo
echo "2. In ws26-27/index.html, add a card inside <div class=\"grid\">:"
cat <<EOF

    <a class="card" href="/ws26-27/$SLUG/">
        <span class="badge accent">TU Darmstadt · WS 2026/27</span>
        <h3>$TITLE</h3>
        <p>$LEDE</p>
        <span class="meta">Study site →</span>
    </a>
EOF
