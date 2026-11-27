"""Generate keyword-format lessons for PMPP-AI-study.

Each lesson module defines LESSON = dict(
    num, slug, lecture, deck, title, subtitle, win, minutes,
    sections=[ (heading, [kw, ...], quiz_or_None) ],
    examq=[html, ...], readnext=html, prev=(file,label)|None, next=(file,label)|None)
kw = (id, term, alt, definition_html, why_html, cite, short_answer)
quiz = (question_html, [opt_a, opt_b, opt_c], correct_index, explanation_html)
"""
import html, importlib, sys, os, re

OUT = sys.argv[1]
LETTERS = "abc"


def unquote(h):
    """Drop quotation marks from text; leave tags, code and pre untouched."""
    parts = re.split(r"(<(?:pre|code|script|style)\b.*?</(?:pre|code|script|style)>|<[^>]+>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'[“”"]|&quot;', "", parts[i])
    return "".join(parts)


def bullets(d, c=""):
    """Render a definition as bullets (split at sentence ends); the cite goes on the last bullet."""
    d = d.strip()
    parts = [p for p in re.split(r"(?<=[.;])\s+(?=[A-Z0-9<“\"(])|(?<=;)\s+", d) if p]
    if len(parts) < 2:
        return d + cite(c)
    parts[-1] += cite(c)
    return '<ul class="kwb">' + "".join(f"<li>{p}</li>" for p in parts) + "</ul>"


def mindmap(title, branches):
    """Plain nested-list mind map. branches = [(label, [(text, anchor or None)])]."""
    rows = ""
    for label, leaves in branches:
        items = "".join(f'<li><a href="#{a}">{t}</a></li>' if a else f"<li>{t}</li>" for t, a in leaves)
        rows += f"<li>{label}<ul>{items}</ul></li>"
    return f'<div class="mm"><strong>Mind map</strong><ul><li>{title}<ul>{rows}</ul></li></ul></div>\n\n'


def cite(c):
    return f' <span class="cite">{c}</span>' if c else ""


LEVEL = {"easy": '<span class="badge ok">easy</span>', "hard": '<span class="badge warn">hard</span>'}


def check_bank(name, items):
    levels = [it[0] for it in items]
    assert len(items) == 20, f"{name}: {len(items)} questions, need 20"
    assert levels.count("easy") == 10 and levels.count("hard") == 10, f"{name}: need 10 easy + 10 hard"


def radio(name, q, opts, ans, expl, letters="abcd"):
    labels = "\n".join(
        f'\t\t<label><input type="radio" name="{name}" value="{letters[i]}"> {o}</label>'
        for i, o in enumerate(opts)
    )
    return (f'<div class="quiz" data-quiz data-answer="{letters[ans]}">\n'
            f'\t<p class="q">{q}</p>\n\t<div class="options">\n{labels}\n\t</div>\n'
            f'\t<button type="button" data-check>Check</button>\n\t<p class="feedback"></p>\n'
            f'\t<div class="explain" hidden>{expl}</div>\n</div>')


def render_practice(L, sec):
    P = L["practice"]
    for k in ("mc", "tf", "ex", "open"):
        check_bank(f'{L["num"]} {k}', P[k])
    order = lambda items: [i for i in items if i[0] == "easy"] + [i for i in items if i[0] == "hard"]
    n = L["num"]
    out = [f'<h2 id="practice">{sec} · Practice questions</h2>',
           '<p>Four formats, twenty questions each — ten <span class="badge ok">easy</span> then ten <span class="badge warn">hard</span> — covering every keyword above. Formats A–C check themselves; D has no answers on purpose: write them out and bring them to the chat for grading. The exam is written: half knowledge questions, half applied questions <span class="cite">L02 p.8</span>.</p>',
           '<div class="toc"><span class="label">Formats</span><ol><li><a href="#pq-mc">Multiple choice</a></li><li><a href="#pq-tf">True / false</a></li><li><a href="#pq-ex">Exercises — compute, trace, find the bug</a></li><li><a href="#pq-open">Open-ended (no answers given)</a></li></ol></div>']
    out.append(f'<h3 id="pq-mc">A · Multiple choice</h3>')
    for i, (lv, q, opts, ans, expl) in enumerate(order(P["mc"]), 1):
        out.append(radio(f"p{n}mc{i}", f"{LEVEL[lv]} A{i}. {q}", opts, ans, expl))
    out.append(f'<h3 id="pq-tf">B · True or false — decide, then justify in one sentence</h3>')
    for i, (lv, stmt, truth, expl) in enumerate(order(P["tf"]), 1):
        out.append(radio(f"p{n}tf{i}", f"{LEVEL[lv]} B{i}. {stmt}", ["True", "False"], 0 if truth else 1, expl))
    out.append(f'<h3 id="pq-ex">C · Exercises — work on paper first</h3>')
    for i, item in enumerate(order(P["ex"]), 1):
        lv, q, sol = item[0], item[1], item[2]
        num = item[3] if len(item) > 3 else None
        if num is not None:
            tol = item[4] if len(item) > 4 else 0
            out.append(f'<div class="drill" data-numeric data-answer="{num}" data-tol="{tol}">\n'
                       f'\t<p class="q">{LEVEL[lv]} C{i}. {q}</p>\n'
                       f'\t<input type="text" inputmode="decimal" aria-label="answer C{i}"> '
                       f'<button type="button" data-check>Check</button>\n\t<p class="feedback"></p>\n'
                       f'\t<div class="explain" hidden>{sol}</div>\n</div>')
        else:
            out.append(f'<div class="drill">\n\t<p class="q">{LEVEL[lv]} C{i}. {q}</p>\n'
                       f'\t<details><summary>Show worked solution — only after trying</summary>'
                       f'<div class="body">{sol}</div></details>\n</div>')
    out.append(f'<h3 id="pq-open">D · Open-ended — no answers given</h3>')
    out.append('<p>Answer in full sentences using the keywords. Then paste your answers into the chat: the agent grades them like an examiner and asks follow-up questions.</p>\n<ol class="examq">')
    for lv, q in order(P["open"]):
        out.append(f"<li>{LEVEL[lv]} {q}</li>")
    out.append("</ol>")
    return "\n".join(out)


def render(L):
    n = L["num"]
    allkw = [k for _, kws, _ in L["sections"] for k in kws]
    L["title"] = L["title"].replace("{N}", str(len(allkw)))
    L["win"] = L["win"].replace("{N}", str(len(allkw)))
    strip = "".join(f'<li><a href="#k-{k[0]}">{k[1]}</a></li>' for k in allkw)
    mm = mindmap(L["title_short"], [(h, [(k[1], "k-" + k[0]) for k in kws]) for h, kws, _ in L["sections"]])
    body = []
    qn = 0
    for si, (heading, kws, quiz) in enumerate(L["sections"], 1):
        body.append(f"<h2>{si} · {heading}</h2>\n<dl class=\"kw\">")
        for (kid, term, alt, d, why, c, _short) in kws:
            alt_html = f' <span class="alt">{alt}</span>' if alt else ""
            body.append(
                f'<div id="k-{kid}"><dt>{term}{alt_html}</dt>\n'
                f'<dd>{bullets(d, c)}\n<span class="so">{why}</span></dd></div>'
            )
        body.append("</dl>")
        if quiz:
            qn += 1
            q, opts, ans, expl = quiz
            name = f"k{n}q{qn}"
            labels = "\n".join(
                f'\t\t<label><input type="radio" name="{name}" value="{LETTERS[i]}"> {o}</label>'
                for i, o in enumerate(opts)
            )
            body.append(
                f'<div class="quiz" data-quiz data-answer="{LETTERS[ans]}">\n'
                f'\t<p class="q">Quiz {qn}. {q}</p>\n\t<div class="options">\n{labels}\n\t</div>\n'
                f'\t<button type="button" data-check>Check</button>\n\t<p class="feedback"></p>\n'
                f'\t<div class="explain" hidden>{expl}</div>\n</div>'
            )
    ns = len(L["sections"])
    recall = "\n".join(
        f'<details><summary>{k[1]}</summary><div class="body">{k[6]}</div></details>' for k in allkw
    )
    prev = f' · prev: <a href="{L["prev"][0]}">{L["prev"][1]}</a>' if L.get("prev") else ""
    nxt = f'Next: <a href="{L["next"][0]}">{L["next"][1]}</a>.' if L.get("next") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{n} — {html.escape(L['title_short'])}</title>
<link rel="stylesheet" href="../assets/course.css">
<link rel="stylesheet" href="../assets/components.css">
<script src="../assets/course.js" defer></script>
<script src="../assets/drills.js" defer></script>
</head>
<body>
<main class="wrap">

<nav class="breadcrumb">
	<a href="../index.html">learn</a> / lessons / {n} · <a href="{L['deck']}">slides</a> · <a href="../lectures/{L['hub']}">lecture hub</a>{prev}
</nav>

<h1>{L['title']}</h1>
<p class="lede">{L['subtitle']}</p>

<div class="win">
	<span class="label">Your win today · about {L['minutes']} minutes</span>
	{L['win']}
</div>

<p>Every keyword below follows the same pattern: <strong>term → one-line definition → why it matters → slide</strong>. Read a card, then try to say it back before moving on. Citations like <span class="cite">L03 p.18</span> are the page of the PDF in <code>slides/</code>.</p>

{mm}<ul class="kw-strip">
{strip}
</ul>

{chr(10).join(body)}

<h2>{ns + 1} · Keyword recall drill</h2>
<p>Cover the page. For each keyword, say a one-sentence definition <em>and</em> why it matters, then open it to check. If you miss one, click it in the strip at the top and re-read only that card. Then do the shuffled <a href="0009-interleaved-review.html">review deck</a>, which mixes keywords from all lectures.</p>
<div class="kw-recall">
{recall}
</div>

{render_practice(L, ns + 2)}

<h2>Read next</h2>
<p>{L['readnext']}</p>


<footer>
	<p>Something unclear? Ask in chat — say <em>"I don't get X"</em> and the agent explains it again step by step, starting from what X builds on (in Vietnamese first if you ask, then in English). Say <em>"quiz me on lecture NN"</em> for a Socratic drill. {nxt}</p>
</footer>

</main>
</body>
</html>
"""


sys.path.insert(0, os.path.dirname(__file__))
for mod in sys.argv[2:]:
    L = importlib.import_module(mod).LESSON
    L["practice"] = importlib.import_module(mod + "_q").PRACTICE
    try:
        more = importlib.import_module(mod + "_x").MORE
        for k in L["practice"]:
            L["practice"][k] = list(L["practice"][k]) + list(more.get(k, []))
    except ModuleNotFoundError:
        pass
    path = os.path.join(OUT, f"{L['num']}-{L['slug']}.html")
    with open(path, "w") as f:
        f.write(unquote(render(L)))
    kws = sum(len(k) for _, k, _ in L["sections"])
    print(path, kws, "keywords")
