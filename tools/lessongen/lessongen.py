"""Generate FOMO-style keyword lessons + cheat sheets for PMPP-AI-study.

Usage (from this folder):
    PYTHONDONTWRITEBYTECODE=1 python3 -I lessongen.py l01 l02 l03 l04

Each data module lNN.py defines LESSON with:
  num, slug, lec ("01"), topic, subtitle, win, minutes, deck, prev, next, sheet (cheat-sheet file name),
  numbers=[(what, value, page)],
  sections=[dict(h=..., kws=[(id, term, alt, definition, why, short, page)], mcq=[MCQ...], key=html|None)],
  tf=[(level, statement, truth, why)], whatis=[(level, question, answer)],
  calc=[(level, question, solution)], code=[(level, question, answer)] (may be empty),
  exam=[(level, question)], readnext=html

MCQ = (level, question, [3 options], correct_index, why).  level is "easy" or "hard".
Rules enforced: every question format has exactly 20 questions, 10 easy + 10 hard.
Optional lNN_x.py defines MORE = dict(mcq, tf, whatis, calc, code, exam) with the extra questions; they are appended.
Keyword definitions are rendered as bullets (sentences split at '. ').
"""
import html, importlib, os, re, sys

LESSONS = os.path.join(os.path.dirname(__file__), "..", "..", "lessons")
REFS = os.path.join(os.path.dirname(__file__), "..", "..", "reference")


def unquote(h):
    """Drop quotation marks from text; leave tags, code and pre untouched."""
    parts = re.split(r"(<(?:pre|code|script|style)\b.*?</(?:pre|code|script|style)>|<[^>]+>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'[“”"]|&quot;', "", parts[i])
    return "".join(parts)


def mindmap(title, branches):
    """Plain nested-list mind map. branches = [(label, [(text, anchor or None)])]."""
    rows = ""
    for label, leaves in branches:
        items = "".join(f'<li><a href="#{a}">{t}</a></li>' if a else f"<li>{t}</li>" for t, a in leaves)
        rows += f"<li>{label}<ul>{items}</ul></li>"
    return f'<div class="mm"><strong>Mind map</strong><ul><li>{title}<ul>{rows}</ul></li></ul></div>\n\n'


def lv(level):
    return f'<span class="lv {level}">{level}</span>'


def check(name, items):
    levels = [it[0] for it in items]
    assert len(items) == 20, f"{name}: has {len(items)} questions, needs 20"
    assert levels.count("easy") == 10 and levels.count("hard") == 10, f"{name}: needs 10 easy + 10 hard"


def ordered(items):
    return [i for i in items if i[0] == "easy"] + [i for i in items if i[0] == "hard"]


def bullets(d):
    """Split a definition into bullets at sentence ends; a trailing cite stays on the last bullet."""
    d = d.strip()
    m = re.search(r'\s*(<span class="cite">[^<]*</span>)\s*$', d)
    cite = m.group(1) if m else ""
    body = d[:m.start()] if m else d
    parts = [p for p in re.split(r"(?<=[.;])\s+(?=[A-Z0-9<“\"(])|(?<=;)\s+", body) if p]
    if len(parts) < 2:
        return d
    parts[-1] += (" " + cite) if cite else ""
    return '<ul class="kwb">' + "".join(f"<li>{p}</li>" for p in parts) + "</ul>"


def bq(q, opts, ans, why, extra_class=""):
    buttons = "\n".join(f'<button class="opt">{o}</button>' for o in opts)
    return (f'<div class="bq{extra_class}" data-answer="{ans}">\n<p class="q">{q}</p>\n{buttons}\n'
            f'<p class="why">{why}</p>\n</div>')


def render_lesson(L):
    allkw = [k for s in L["sections"] for k in s["kws"]]
    n_kw = len(allkw)
    mcqs = [m for s in L["sections"] for m in s["mcq"]] + L.get("extra_mcq", [])
    check(f'{L["num"]} multiple choice', mcqs)
    for key, label in (("tf", "true/false"), ("whatis", "what is"), ("calc", "calculations"), ("exam", "exam")):
        check(f'{L["num"]} {label}', L[key])
    if L["code"]:
        check(f'{L["num"]} read the code', L["code"])

    strip = "".join(f'<li><a href="#k-{k[0]}">{k[1]}</a></li>' for k in allkw)
    mm = mindmap(html.escape(L["topic"]), [(sc["h"], [(k[1], "k-" + k[0]) for k in sc["kws"]]) for sc in L["sections"]])
    out = []
    sec = 0
    for s in L["sections"]:
        sec += 1
        out.append(f'<h2>{sec} · {s["h"]}</h2>\n<dl class="kw">')
        for kid, term, alt, d, why, _short, _page in s["kws"]:
            alt_html = f' <span class="alt">{alt}</span>' if alt else ""
            out.append(f'<div id="k-{kid}"><dt>{term}{alt_html}</dt>\n<dd>{bullets(d)}\n<span class="so">{why}</span></dd></div>')
        out.append("</dl>")
        if s.get("key"):
            out.append(f'<div class="key">{s["key"]}</div>')
        for level, q, opts, ans, why in s["mcq"]:
            out.append(bq(f"{lv(level)}{q}", opts, ans, why))

    if L.get("extra_mcq"):
        sec += 1
        out.append(f'<h2 id="more-mcq">{sec} · More multiple choice</h2>\n<p>Click an option. Ten extra questions across the whole lecture.</p>\n<div class="qbank">')
        for level, q, opts, ans, why in ordered(L["extra_mcq"]):
            out.append(bq(f"{lv(level)}{q}", opts, ans, why, " item"))
        out.append("</div>")

    sec += 1
    recall = "\n".join(f'<details><summary>{k[1]}</summary><div class="body">{k[5]}</div></details>' for k in allkw)
    out.append(f'<h2 id="recall">{sec} · Keyword recall drill</h2>\n'
               f'<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>\n'
               f'<div class="kw-recall">\n{recall}\n</div>')

    sec += 1
    out.append(f'<h2 id="tf">{sec} · True / False</h2>\n<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>\n<div class="qbank">')
    for level, stmt, truth, why in ordered(L["tf"]):
        out.append(bq(f'<span class="qtype tf">T / F</span>{lv(level)}{stmt}', ["True", "False"], 0 if truth else 1,
                      ("True. " if truth else "False. ") + why, " item"))
    out.append("</div>")

    sec += 1
    out.append(f'<h2 id="whatis">{sec} · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>\n<div class="qbank">')
    for level, q, a in ordered(L["whatis"]):
        out.append(f'<div class="item"><p><span class="qtype">What is</span>{lv(level)}{q}</p>\n'
                   f'<details><summary>Show answer</summary><div class="body"><p>{a}</p></div></details></div>')
    out.append("</div>")

    sec += 1
    out.append(f'<h2 id="calc">{sec} · Calculations</h2>\n<p>Work on paper first, then open the solution.</p>\n<div class="qbank">')
    for level, q, sol in ordered(L["calc"]):
        out.append(f'<div class="item"><p><span class="qtype calc">Compute</span>{lv(level)}{q}</p>\n'
                   f'<details><summary>Show solution</summary><div class="body"><p>{sol}</p></div></details></div>')
    out.append("</div>")

    if L["code"]:
        sec += 1
        out.append(f'<h2 id="code">{sec} · Read the code</h2>\n<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>\n<div class="qbank">')
        for level, q, a in ordered(L["code"]):
            out.append(f'<div class="item"><p><span class="qtype code">Code</span>{lv(level)}{q}</p>\n'
                       f'<details><summary>Show answer</summary><div class="body"><p>{a}</p></div></details></div>')
        out.append("</div>")

    sec += 1
    exam = "\n".join(f"<li>{lv(level)}{q}</li>" for level, q in ordered(L["exam"]))
    out.append(f'<h2 id="exam">{sec} · Exam-style questions (written)</h2>\n<ol class="examq">\n{exam}\n</ol>\n'
               f'<p>The answers are not given here on purpose. Bring yours to the chat and I\'ll grade them the way an examiner would.</p>')

    prev = f' · prev: <a href="{L["prev"][0]}">{L["prev"][1]}</a>' if L.get("prev") else ""
    nxt = f' Next: <a href="{L["next"][0]}">{L["next"][1]}</a>.' if L.get("next") else ""
    title = f'{L["topic"]}, in {n_kw} keywords'
    win = L["win"].replace("{N}", str(n_kw))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{L['num']} · {html.escape(L['topic'])} in keywords</title>
<link rel="stylesheet" href="../assets/course.css">
<link rel="stylesheet" href="../assets/components.css?v=2026-11-23">
<script src="../assets/course.js" defer></script>
</head>
<body>
<main class="wrap">

<nav class="breadcrumb"><a href="../index.html">PMPP</a> · Lecture {L['lec']} · Lesson {L['num']} · <a href="../reference/{L['sheet']}">L{L['lec']} cheat sheet</a> · <a href="{L['deck']}">slides</a>{prev}</nav>

<h1>{title}</h1>
<p class="lede">{L['subtitle']}</p>

<div class="win"><span class="label">Your win today</span>
{win} About {L['minutes']} minutes.</div>

{mm}<ul class="kw-strip">
{strip}
</ul>

{chr(10).join(out)}

<h2>Read next</h2>
<p>{L['readnext']} Then review with the <a href="../reference/{L['sheet']}">L{L['lec']} cheat sheet</a>.</p>


<footer>
	<p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English.{nxt}</p>
</footer>

</main>
<script src="../assets/bq.js"></script>
</body>
</html>
"""


def render_sheet(L):
    nums = "\n".join(f"<tr><td>{w}</td><td>{v}</td><td>{p}</td></tr>" for w, v, p in L["numbers"])
    kws = "\n".join(f"<tr><td>{k[1]}</td><td>{k[5]}</td><td>{k[6]}</td></tr>" for s in L["sections"] for k in s["kws"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>L{L['lec']} cheat sheet</title>
<link rel="stylesheet" href="../assets/course.css">
<link rel="stylesheet" href="../assets/components.css?v=2026-11-23">
</head>
<body>
<main class="wrap">
<nav class="breadcrumb"><a href="../index.html">PMPP</a> · Reference · <a href="../lessons/{L['num']}-{L['slug']}.html">Lesson {L['num']}</a></nav>
<h1>Lecture {L['lec']} · {L['topic']}</h1>
<p class="lede">Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.</p>

<h2>Numbers to memorise</h2>
<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
{nums}
</table></div>

<h2>Keywords</h2>
<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
{kws}
</table></div>
</main>
</body>
</html>
"""


sys.path.insert(0, os.path.dirname(__file__))
for mod in sys.argv[1:]:
    L = importlib.import_module(mod).LESSON
    try:
        MORE = importlib.import_module(mod + "_x").MORE
    except ModuleNotFoundError:
        MORE = {}
    for key in ("tf", "whatis", "calc", "code", "exam"):
        L[key] = list(L[key]) + list(MORE.get(key, []))
    L["extra_mcq"] = list(MORE.get("mcq", []))
    lp = os.path.join(LESSONS, f"{L['num']}-{L['slug']}.html")
    with open(lp, "w") as f:
        f.write(unquote(render_lesson(L)))
    with open(os.path.join(REFS, L["sheet"]), "w") as f:
        f.write(unquote(render_sheet(L)))
    n = sum(len(s["kws"]) for s in L["sections"])
    print(f"{lp}: {n} keywords; sheet {L['sheet']}")
