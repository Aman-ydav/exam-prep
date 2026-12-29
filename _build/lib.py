"""Page-building helpers. Every lesson page is made from the same few blocks."""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

MONGO = [
    ("m1-basics", "1. NoSQL and MongoDB basics", "🧭"),
    ("m2-crud", "2. CRUD: insert, find, update, delete", "✏️"),
    ("m3-schema", "3. Schema design, validation, indexes", "🧩"),
    ("m4-aggregation", "4. Aggregation pipeline", "🏭"),
    ("m5-python-jupyter", "5. Python, PyMongo, Jupyter widgets", "🐍"),
    ("m6-practical", "6. Practical questions (Solved)", "🎯"),
    ("m7-viva", "7. Viva questions", "🗣️"),
]
DJANGO = [
    ("d1-setup", "1. Setup and project structure", "🧭"),
    ("d2-views-urls", "2. Views and URLs", "🛣️"),
    ("d3-templates", "3. Templates, debugging, testing", "🖼️"),
    ("d4-forms", "4. Forms, GET/POST, CSRF", "📝"),
    ("d5-models", "5. Models, migrations, ORM, admin", "🗄️"),
    ("d6-auth", "6. Cookies, sessions, login", "🔐"),
    ("d7-practical", "7. Practical questions (Solved)", "🎯"),
    ("d8-viva", "8. Viva questions", "🗣️"),
    ("d9-practice-set", "9. 10 Practice Problems (Solved)", "🧩"),
    ("d10-boilerplate", "10. Universal Boilerplate Studio", "⚡"),
]
CLUSTER = [
    ("c1-spark-basics", "1. Introduction to Spark", "🧭"),
    ("c2-scala", "2. Scala programming", "🧪"),
    ("c3-rdd", "3. RDDs", "📚"),
    ("c4-graphx", "4. GraphX", "🕸️"),
    ("c5-spark-sql", "5. Spark SQL", "🗃️"),
    ("c6-kafka-streaming", "6. Kafka and Spark Streaming", "🌊"),
    ("c7-spark-ml", "7. Machine learning (PySpark)", "🤖"),
    ("c8-exam-solutions", "8. Practice questions, solved", "🎯"),
    ("c9-viva", "9. Viva questions", "🗣️"),
]
TRACKS = {"mongo": ("mongodb", MONGO, "MongoDB"), "django": ("django", DJANGO, "Django"), "cluster": ("cluster", CLUSTER, "Cluster Computing")}


def e(text):
    return html.escape(text, quote=True)


def src(rel, start=None, end=None):
    """Read tested code from the practice folder (so the page can never drift from the working files)."""
    text = (ROOT / "practice" / rel).read_text(encoding="utf-8")
    if start:
        text = text[text.index(start):]
    if end:
        text = text[: text.index(end)]
    return text.strip("\n")


def code(lang, text, label=None):
    lab = f' data-label="{e(label)}"' if label else ""
    return f'<pre class="code" data-lang="{lang}"{lab}>{e(text.strip(chr(10)))}</pre>'


def out(text):
    return f'<div class="out">{e(text.strip(chr(10)))}</div>'


ICONS = {"simple": "💡", "warn": "⚠️", "bad": "❌", "paper": "📝", "tip": "🎯"}


def call(kind, title, body):
    return f'<div class="callout {kind}"><div class="ic">{ICONS[kind]}</div><div><b class="t">{title}</b>{body}</div></div>'


def block(id_, title, body):
    return f'<section class="block reveal"><h2 id="{id_}">{title}</h2>{body}</section>'


def grid(cards):
    items = "".join(f'<div class="card"><div class="em">{em}</div><h3>{t}</h3><p>{p}</p></div>' for em, t, p in cards)
    return f'<div class="grid">{items}</div>'


def table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="t"><tr>{th}</tr>{tr}</table>'


def stepper(steps, target=None):
    """steps = [(emoji, title, text, level_to_highlight_or_None)]"""
    nodes = "".join(
        f'<div class="st-node" data-hl="{hl or ""}"><span class="em">{em}</span><b>{t}</b><span class="hid">{txt}</span></div>'
        for em, t, txt, hl in steps
    )
    tg = f' data-target="{target}"' if target else ""
    return f'<div class="stepper"{tg}><div class="st-track">{nodes}</div></div>'


def tabs(panes):
    return '<div class="tabs">' + "".join(f'<div class="tab-pane" data-title="{e(t)}">{b}</div>' for t, b in panes) + "</div>"


def quiz(question, options, answer, why):
    opts = "".join(f'<label><input type="radio" name="q{abs(hash(question)) % 10**6}" value="{i}"> {o}</label>' for i, o in enumerate(options))
    return f'<div class="quiz" data-answer="{answer}"><div class="q">🧠 Quick check: {question}</div>{opts}<div class="why"><b>Answer:</b> {why}</div></div>'


def qa(cat, q, a):
    return f'<details class="qa" data-cat="{cat}"><summary>{q}<span class="vtag">{cat}</span></summary><div class="ans">{a}</div></details>'


def reveal(label, body, open_label=None):
    ol = f' data-open-label="{e(open_label)}"' if open_label else ""
    return (
        f'<div class="reveal-box">'
        f'<button type="button" class="reveal-btn" aria-expanded="false" data-label="{e(label)}"{ol}>'
        f'<span class="rv-t">{e(label)}</span><span class="rv-ic">Reveal ▼</span></button>'
        f'<div class="reveal-body">{body}</div></div>'
    )


def vqa(key, cat, q, a, extra=""):
    return (
        f'<details class="qa" data-cat="{cat}"><summary>{q}<span class="vtag">{cat}</span></summary>'
        f'<div class="ans"><p>{a}</p>{extra}'
        f'<div class="qa-foot"><label class="check" style="padding:0"><input type="checkbox" data-viva="{e(key)}"><span>Got it!</span></label>'
        f'<span class="mini">Say it in 2–3 short sentences</span></div></div></details>'
    )


def viva_toolbar():
    return (
        '<div class="viva-toolbar">'
        '<button type="button" class="btn small v-show-all">👁 Reveal all</button>'
        '<button type="button" class="btn small ghost v-hide-all">🙈 Hide all</button>'
        '<button type="button" class="btn small ghost v-rand">🎲 Random Q</button>'
        '<span class="vstat">0 / 0 mastered</span></div>'
    )


def sandbox(chips, title="Try it yourself - a pretend MongoDB with 40 restaurant orders"):
    cs = "".join(f'<button data-q="{e(q)}">{e(n)}</button>' for n, q in chips)
    return (f'<div class="sandbox"><div class="hd">▶ {title}</div><div class="chips">{cs}</div>'
            '<textarea spellcheck="false"></textarea>'
            '<div class="hd sb-ctl"><button class="btn small run">Run (Ctrl+Enter)</button>'
            '<button class="btn small ghost reset">Reset data</button><span class="mini">Type real MongoDB shell commands. Changes live only in this page.</span></div>'
            '<div class="res"></div></div>')


def hero(tag, title, lead):
    return f'<div class="hero reveal"><span class="tag">{tag}</span><h1>{title}</h1><p class="lead">{lead}</p></div>'


def build_page(path, title, kind, body, slug=None):
    """kind: home | plan | mongo | django. path like 'mongodb/m1-basics.html'."""
    depth = path.count("/")
    base = "../" * depth
    nav = [("home", "Home", f"{base}index.html"), ("plan", "Exam plan", f"{base}plan.html"),
           ("mongo", "MongoDB", f"{base}mongodb/m1-basics.html"), ("django", "Django", f"{base}django/d1-setup.html"),
           ("cluster", "Cluster Computing", f"{base}cluster/c1-spark-basics.html")]
    top = "".join(f'<a class="nav {"on" if k == kind else ""}" href="{h}">{t}</a>' for k, t, h in nav)
    side = ""
    pager = ""
    done = ""
    if kind in TRACKS:
        folder, lessons, label = TRACKS[kind]
        links = "".join(
            f'<a class="{"cur" if s == slug else ""}" href="{base}{folder}/{s}.html">{em} {t}</a>' for s, t, em in lessons
        )
        side = f'<aside class="side"><h4>On this page</h4><div class="toc"></div><div class="lessons"><h4>{label} lessons</h4>{links}</div></aside>'
        idx = [s for s, _, _ in lessons].index(slug)
        prev_ = f'<a href="{base}{folder}/{lessons[idx-1][0]}.html"><small>← Previous</small>{lessons[idx-1][1]}</a>' if idx > 0 else "<span></span>"
        next_ = f'<a class="nx" href="{base}{folder}/{lessons[idx+1][0]}.html"><small>Next →</small>{lessons[idx+1][1]}</a>' if idx < len(lessons) - 1 else f'<a class="nx" href="{base}plan.html"><small>Done with {label}?</small>Go to the exam plan →</a>'
        done = f'<section class="block reveal"><label class="check"><input type="checkbox" data-ck="done:{slug}"><span><b>I finished this lesson</b> (your tick is saved in this browser and shows on the home page)</span></label></section>'
        pager = f'<div class="pager">{prev_}{next_}</div>'
    elif kind == "plan":
        side = '<aside class="side"><h4>On this page</h4><div class="toc"></div></aside>'
    else:
        side = '<aside class="side"><h4>On this page</h4><div class="toc"></div></aside>'
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} - Exam Prep</title>
<script>(function(){{try{{var t=localStorage.getItem("ep:theme");if(t!=="dark"&&t!=="light")t=window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";document.documentElement.dataset.theme=t;}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body class="{kind}">
<div class="top"><div class="in"><a class="brand" href="{base}index.html">📘 Exam Prep</a>{top}<button class="theme-toggle" type="button" aria-label="Toggle theme" title="Toggle light/dark theme">🌙 Dark</button></div><div class="progress-top"></div></div>
<div class="wrap">{side}<main>{body}{done}{pager}</main></div>
<footer>Made for your practical exam + viva. Everything runs offline - no internet needed. Code on these pages was run and tested.</footer>
<script src="{base}assets/data.js"></script>
<script src="{base}assets/app.js"></script>
</body></html>"""


def write(path, title, kind, body, slug=None):
    full = ROOT / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(build_page(path, title, kind, body, slug), encoding="utf-8")
    print("wrote", path, f"({len(body)//1024} KB)")
