"""Generate exercise companion pages (one per Colab notebook) for AI-study-hcsd.

Usage (from this folder):
    PYTHONDONTWRITEBYTECODE=1 python3 -I exgen.py ex01 ex02 ...

Each data module exNN.py defines EXERCISE with:
  num ("01"), slug, title, subtitle, notebook (file name in exercises/), lesson (lesson html file name),
  lec ("01"), minutes, story (one sentence: the work package in Project MIRROR),
  win (html, may contain {N} = number of tasks), runtime (html), reused (html or ""),
  concepts=[(lesson_file, keyword_id, label)]       -> keyword strip linking to lesson cards
  tasks=[dict(id, title, kind, what, idea, check, pitfall(optional), where(optional))]
       kind: "code" | "written" | "code + written"
       RULE: `idea` teaches the concept in words and formulas from the slides. It must never contain
       the solution code of a TODO. Learners write their own code (see AGENTS.md).
  before=[(level, question, [3 options], correct_index, why)]  6 items: 3 easy + 3 hard (click-to-answer)
  written=[(level, question)]                                   5 items: interpretation questions, graded in chat
  pitfalls=[html, ...], prev=(file, label)|None, next=(file, label)|None
"""
import html, importlib, os, pathlib, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "exercise-guides")


def lv(level):
    return f'<span class="lv {level}">{level}</span>'


def bq(q, opts, ans, why):
    buttons = "\n".join(f'<button class="opt">{o}</button>' for o in opts)
    return (f'<div class="bq" data-answer="{ans}">\n<p class="q">{q}</p>\n{buttons}\n'
            f'<p class="why">{why}</p>\n</div>')


def render(E):
    assert len(E["before"]) == 6, f'{E["num"]}: needs 6 click-to-answer questions'
    lv_list = [q[0] for q in E["before"]]
    assert lv_list.count("easy") == 3 and lv_list.count("hard") == 3, f'{E["num"]}: needs 3 easy + 3 hard'
    assert len(E["written"]) == 5, f'{E["num"]}: needs 5 written questions'
    for t in E["tasks"]:
        for key in ("id", "title", "kind", "what", "idea", "check"):
            assert t.get(key), f'{E["num"]} task {t.get("id")}: missing {key}'
    for q in E["before"]:
        assert len(q[2]) == 3 and 0 <= q[3] < 3

    strip = "".join(
        f'<li><a href="../lessons/{f}#k-{k}">{label}</a></li>' for f, k, label in E["concepts"])
    tasks = []
    for t in E["tasks"]:
        where = f' <span class="where">{t["where"]}</span>' if t.get("where") else ""
        items = [f'<li><strong>Idea.</strong> {t["idea"]}</li>',
                 f'<li><strong>Self-check.</strong> {t["check"]}</li>']
        if t.get("pitfall"):
            items.append(f'<li><strong>Watch out.</strong> {t["pitfall"]}</li>')
        tasks.append(f'<div class="exercise"><span class="label">Task {t["id"]} · {t["kind"]}</span>\n'
                     f'<p><strong>{t["title"]}</strong>{where}</p>\n<p>{t["what"]}</p>\n<ul>\n' + "\n".join(items) + '\n</ul></div>')
    before = "\n".join(bq(f"{lv(l)}{q}", o, a, w) for l, q, o, a, w in E["before"])
    written = "\n".join(f"<li>{lv(l)}{q}</li>" for l, q in E["written"])
    pit = "\n".join(f"<li>{p}</li>" for p in E["pitfalls"])
    reused = f'<div class="note"><span class="label">Reused later</span>{E["reused"]}</div>' if E.get("reused") else ""
    prev = f' · prev: <a href="{E["prev"][0]}">{E["prev"][1]}</a>' if E.get("prev") else ""
    nxt = f' Next: <a href="{E["next"][0]}">{E["next"][1]}</a>.' if E.get("next") else ""
    win = E["win"].replace("{N}", str(len(E["tasks"])))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exercise {E['num']} · {html.escape(E['title'])} (guide)</title>
<link rel="stylesheet" href="../assets/style.css">
<script src="../assets/quiz.js" defer></script>
</head>
<body>
<main class="wrap">

<nav class="breadcrumb"><a href="../index.html">HCSD</a> · Exercise {E['num']} guide · <a href="../lessons/{E['lesson']}">Lesson for lecture {E['lec']}</a>{prev}</nav>

<h1>Exercise {E['num']} · {E['title']}</h1>
<p class="lede">{E['subtitle']}</p>

<div class="win"><span class="label">Your win today</span>
{win} About {E['minutes']} minutes of study on top of the notebook run.</div>

<div class="warn"><span class="label">How to use this guide</span>
This page explains <em>what each TODO asks and why</em>. It does not contain the code. You write the code in the Colab notebook <code>{E['notebook']}</code>, run the ✅ checks, then bring your ✍️ answers to the chat.</div>

<h2>1 · Before you open the notebook</h2>
<p><strong>Story.</strong> {E['story']}</p>
<p><strong>Runtime.</strong> {E['runtime']}</p>
<p>Read these keyword cards first (they open the lesson for lecture {E['lec']}):</p>
<ul class="kw-strip">
{strip}
</ul>

<h2>2 · Task map</h2>
<p>One block per task in the notebook, in order. Do the task, then compare with the self-check.</p>
{chr(10).join(tasks)}
{reused}

<h2>3 · Check your understanding before coding</h2>
{before}

<h2>4 · Common pitfalls</h2>
<ul>
{pit}
</ul>

<h2>5 · After the run: interpretation questions (written)</h2>
<ol class="examq">
{written}
</ol>
<p>The answers are not given here on purpose. Your numbers come from your run, so bring them to the chat and I'll grade the reasoning the way an examiner would.</p>

<div class="progress-item">
	<label><input type="checkbox" data-progress="exercise-{E['num']}"> Exercise {E['num']} complete</label>
</div>

<footer>
<p>Stuck on a TODO? Ask me in chat. I'll teach the concept step by step (in Vietnamese if you ask) and let you write the code.{nxt}</p>
</footer>

</main>
</body>
</html>
"""


sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/lecture-slides/scripts"))
import chrome
os.makedirs(OUT, exist_ok=True)
for mod in sys.argv[1:]:
    E = importlib.import_module(mod).EXERCISE
    path = os.path.join(OUT, f"ex{E['num']}-{E['slug']}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(render(E))
    chrome.chrome_file(pathlib.Path(path), mindmap=True)  # shared theme, header, footer and mind map
    print(f"{path}: {len(E['tasks'])} tasks")
