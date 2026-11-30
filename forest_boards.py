"""The Forest of Humankind at humankind.333.eco (MA A763, /build phase 2): every state login SPEC §11 names, phone and desktop,
English and Khmer, one dark pass.

⭐ Drawn by the SITE's own code, not a second drawing: each board is humankind.333.eco's `index.html` with its `scene.js` run for a
fixed moment (`node`, the sibling repo), its stylesheets inlined and its scripts removed (no visit counter inside the wall, Default 9).
So until launch the drawing and the page cannot part. After launch these are a dated record (Default 18), like every board here.

The families are IMAGINED: the sample file the site ships (login's own function run on invented links), or for F7 that function's
day-one scenario. ⛔ No board shows a person, a name, a number in the picture, a ranking, a countdown, a share of anything.
"""
import io, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "humankind.333.eco"))
PAGE = "forest"
UNTIL = "2027-01-07T00:00:00Z"
# login.333.eco `node scripts/forest-sample.mjs --scenario dayone --day 2026-11-29` (2026-11-29): fewer than five families past the
# floor, so no tree is drawn. Copied here as its output only; the function and its floors stay in login's private repo.
DAYONE = {"v": 1, "day": "2026-11-29", "sample": True, "trees": [], "undergrowth": 40, "families": 40, "links": 280}

M = lambda key, hour, jan7=False, christmas=False, drizzle=False: {"key": key, "hour": hour, "jan7": jan7, "christmas": christmas, "drizzle": drizzle}
# id: (title, moment, file: "sample" | "dayone", now: before or after 7 January 2027)
STATES = {
    "F1": ("An ordinary day", M("2026-11-29", 11), "sample", "before"),
    "F2": ("Dawn, the sun awakening", M("2026-11-29", 6.8), "sample", "before"),
    "F3": ("Night, Tonsay™ holds the moon", M("2026-11-29", 22), "sample", "before"),
    "F4": ("A drizzle (about one day in five, by the date alone)", M("2026-11-30", 14, drizzle=True), "sample", "before"),
    "F5": ("7 January, the downpour (any year; on the imagined families)", M("2027-01-07", 13, jan7=True, christmas=True), "sample", "before"),
    "F6": ("Christmas night: the same lights on every tree, B-Elves™ on the moon", M("2026-12-24", 21, christmas=True), "sample", "before"),
    "F7": ("Day one: fewer than five families past the floor, all undergrowth", M("2026-11-29", 11), "dayone", "before"),
    "F8": ("A sample left in place after 7 January 2027: refused, the scene only", M("2027-01-08", 10), "sample", "after"),
}
DESK = {"F1D": "F1", "F6D": "F6"}  # drawn at 1280 too
IDS = set(STATES) | set(DESK)
PUBLIC = IDS
DARK = "F3"

BARRED = [r"%", r"billion", r"\bgoal", r"countdown", r"remaining", r"share of", r"\brank", r"largest", r"biggest", r"\bsign[\s-]?in\b",
          r"notar", r"Sapwood Forest", r"Forest of Lights", r"<script"]


def _render(jobs):
    """Run the site's scene.js for each job: [{file, m, W, now}] → [{svg, en, km}]."""
    js = """
import { scene, facts, usable } from %s;
let raw = ""; for await (const c of process.stdin) raw += c;
const out = JSON.parse(raw).map((j) => { const f = usable(j.file, Date.parse(j.now)); return { svg: scene(f, j.m, j.W, { still: true, H: j.H, top: j.top, bottom: j.bottom }), en: facts(f, "en"), km: facts(f, "km"), sample: !!(f && f.sample) }; });
process.stdout.write(JSON.stringify(out));
""" % json.dumps("file://" + os.path.join(SITE, "scene.js"))
    r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(jobs), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def _site():
    assert os.path.exists(os.path.join(SITE, "scene.js")), "forest boards need the sibling repo humankind.333.eco"
    html = io.open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    css = io.open(os.path.join(SITE, "hb.css"), encoding="utf-8").read() + "\n" + io.open(os.path.join(SITE, "forest.css"), encoding="utf-8").read()
    sample = json.load(io.open(os.path.join(SITE, "forest.sample.json"), encoding="utf-8"))
    return html, css, sample


def check(sid, html):
    vis = re.sub(r"<svg[\s\S]*?</svg>|<style[\s\S]*?</style>", "", html)  # the picture is checked by the site's own tests; here, the words and the frame
    for b in BARRED:
        assert not re.search(b, vis, re.I), "%s: barred %r" % (sid, b)
    assert "<text" not in html, "%s: the picture holds no text" % sid
    assert "analytics" not in html, "%s: no visit counter inside the wall (Default 9)" % sid


def boards():
    """Every forest board: (file, title, html, width)."""
    html, css, sample = _site()
    files = {"sample": sample, "dayone": DAYONE}
    plan = []
    for sid, (title, m, which, when) in STATES.items():
        for lang in ("en", "km"):
            plan.append((sid + ("" if lang == "en" else "Km"), "%s · %s, %s" % (sid, title, "English" if lang == "en" else "Khmer"), sid, lang, 390, False))
    plan.append((DARK + "Dark", "%s · dark pass, English" % DARK, DARK, "en", 390, True))
    for did, sid in DESK.items():
        for lang in ("en", "km"):
            plan.append((did + ("" if lang == "en" else "Km"), "%s · %s, desktop, %s" % (did, STATES[sid][0], "English" if lang == "en" else "Khmer"), sid, lang, 1280, False))
    # The page's first screen is the scene (founder 2026-11-29: "possible to make the scene full screen?"): each board is drawn at its
    # frame's height with the bands the words keep, measured on the served page (EN) and set wider for Khmer, whose lines are taller.
    def bands(sid, lang, W):
        note = STATES[sid][3] == "before"  # a refused sample shows no note
        top = {("en", 1280): 172, ("km", 1280): 226, ("en", 390): 175, ("km", 390): 225}[(lang, W)]
        bottom = {("en", 1280): 116, ("km", 1280): 126, ("en", 390): 140, ("km", 390): 160}[(lang, W)] if note else 62
        return {"H": 800 if W == 1280 else 844, "top": top, "bottom": bottom}
    jobs = [dict({"file": files[STATES[sid][2]], "m": STATES[sid][1], "W": W, "now": "2026-11-29T12:00:00Z" if STATES[sid][3] == "before" else UNTIL}, **bands(sid, lang, W)) for _, _, sid, lang, W, _ in plan]
    drawn = _render(jobs)
    out = []
    body0 = re.search(r"<body>([\s\S]*)</body>", html).group(1)
    for (f, title, sid, lang, W, dark), d in zip(plan, drawn):
        body = body0
        body = body.replace('<figure class="scene" id="scene">', '<figure class="scene" id="scene">' + d["svg"], 1)
        hh = re.search(r'height="(\d+)"', d["svg"]).group(1)
        assert body.count('<section class="forest-first" id="first">') == 1, "the site's first-screen section moved"
        body = body.replace('<section class="forest-first" id="first">', '<section class="forest-first" id="first" style="height:%spx">' % hh, 1)
        body = re.sub(r"<noscript>[\s\S]*?</noscript>", "", body)
        body = body.replace('<p class="sr" id="facts"></p>', '<p class="sr" id="facts">%s</p>' % d[lang], 1)
        if d["sample"]:
            body = body.replace('id="sample" role="note" hidden>', 'id="sample" role="note">', 1)
            assert body.count('<div class="card" id="card" hidden>') == 1, "the site's card moved"
            body = body.replace('<div class="card" id="card" hidden>', '<div class="card" id="card">', 1)
        body = body.replace("data-theme-ui hidden>", "data-theme-ui>", 1)
        body = body.replace('data-set-lang="%s"' % lang, 'data-set-lang="%s" aria-pressed="true"' % lang, 1)
        body = body.replace('data-theme-choice="%s"' % ("dark" if dark else "auto"), 'data-theme-choice="%s" aria-pressed="true"' % ("dark" if dark else "auto"), 1)
        page = """<!doctype html>
<html lang="%s" data-lang="%s" data-theme="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=%d">
<meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow"><meta name="yandex" content="noindex,nofollow">
<title>333.eco drawings · %s</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<style>[hidden]{display:none!important}
%s</style>
</head>
<body>%s</body>
</html>
""" % (lang, lang, "dark" if dark else "light", W, f, css, body)
        check(f, page)
        out.append((f + ".html", title, page, W))
    return out


def selftest():
    """The check must see what it is for: a planted barred word and a planted counter each fail."""
    for bad in ("<p>3% of humanity</p>", '<script src="/analytics.js"></script>', "<style>p{width:100%}</style><p>the biggest family</p>"):
        try:
            check("SELFTEST", "<html>%s</html>" % bad)
        except AssertionError:
            continue
        raise AssertionError("forest check missed: %s" % bad)
