# -*- coding: utf-8 -*-
"""B-Studio's presses on sign.333.eco (MA roadmap A801), drawn before they are built.

Two pages. (1) **Sign a B-Skill version**: a maker signs one `b-skill/v1` statement (every file by fingerprint, the deal, the
license, a parent for someone's own version), the format drafted in B-Studio's private build spec and entering
`b-poh-statements` only at the build. (2) **Confirm with HeartBank®, three new kinds**: installing, buying and giving a
B-Skill, each one press for one named action, B-Studio as the app that asks.

sign.333.eco is live, so its frame and every word it already says are COPIED from its code, each cited: the Sign page's words
from `services/sign/src/sign-text.ts` SIGN_TEXT (file signing), Confirm's from `services/sign/src/app.ts` (the `confirm` table,
lines 133-134, sign `7f1efa0`). Only the words in NEW are ours. The footer row and the language toggle are B-Agreement's
frame (agreement_boards), drawn from the same live host.

⚠️ Copied as live and flagged, never fixed here: Confirm's lede says the passkey "shows a person, not a program". MA memory's
B-Mail ruling says a press shows a passkey, never a person. The words are sign.333.eco's; the question is the founder's.

Checked at build time (`check()`, the footer too; `selftest()` plants a breach of every rule first): never *sign in*; never
*verified*, *safe* or *secure* (a scan reports, never vouches); never *fork* (lay copy says *your own version*); never a
catalog or ranking word, a count, a countdown or a regulated word; every Sign board carries its whole statement, which must
parse as `b-skill/v1` with a license from the five identifiers. Every name is made up; every fingerprint is a hash of a
made-up string.
"""
import hashlib
import html
import re

import agreement_boards as AG

MARK = ""   # the HeartBank® wordmark (build-boards.mark), set by build-boards


def _fp(s):
    return hashlib.sha256(s.encode()).hexdigest()


LICENSES = ("use", "use-and-give", "change-and-give", "change-and-sell", "cc0")
FILES = [("SKILL.md", "skill"), ("scripts/shots.py", "shots"), ("scripts/board.py", "board"), ("examples/scene.md", "scene")]


def statement(version=1, parent=None, license_="change-and-give", deal="thank-after"):
    lines = ["b-skill/v1", "name: @you/storyboard", "version: %d" % version, "kind: skill", "deal: %s" % deal, "license: %s" % license_]
    if parent:
        lines.append("forked-from: @dara/storyboard 3 %s" % _fp("dara/storyboard/3"))
    lines.append("salt: %s" % _fp("salt-%d-%s" % (version, parent))[:32])
    lines += ["file: %s %s" % (_fp("file-" + k), p) for p, k in FILES]
    lines.append("sample: %s %s" % (_fp("sample-dusk"), "dusk.mp4"))
    return "\n".join(lines) + "\n"


def parse(s):
    """The b-skill/v1 shape drawn here (thonly.com SPEC §5): raises on anything else."""
    assert s.endswith("\n") and not s.endswith("\n\n")
    L = s[:-1].split("\n")
    assert L[0] == "b-skill/v1"
    keys = [l.split(": ", 1)[0] for l in L[1:]]
    assert keys[:5] == ["name", "version", "kind", "deal", "license"], keys
    assert re.match(r"^(@[a-z0-9-]+|[a-z0-9-]+|B:[0-9A-Z-]+)/[a-z0-9-]{1,64}$", L[1][6:]), L[1]
    assert L[3][6:] in ("prompt", "skill", "agent") and L[4][6:] in ("thank-after", "exchange")
    assert L[5][9:] in LICENSES, "license must be one of the five identifiers"
    for l in L[6:]:
        k, v = l.split(": ", 1)
        assert k in ("previous", "forked-from", "salt", "file", "sample"), k
        if k in ("file", "sample"):
            assert re.match(r"^[0-9a-f]{64} \S", v), v
    return True


COPIED = {  # sign.333.eco, as live (sign 7f1efa0)
    "en": {
        # services/sign/src/sign-text.ts SIGN_TEXT.en
        "go": "Sign with passkey", "new": "New here? Make a passkey", "done": "Signed",
        "doneLede": "Your signature is saved. It joins the public log at the next hourly update, around {time}.",
        "recordNo": "Record number", "at": "On", "keep": "Save your proof",
        "keepNote": "This file lets you prove this record is yours without us. Keep it somewhere safe.",
        "back": "Go back without signing", "expired": "This request timed out. Go back and start again.",
        "cancelled": "Nothing was signed. No passkey yet? Make one below.", "fingerprint": "Fingerprint",
        "foot": "sign.333.eco · no passwords · only a passkey can sign",
        # services/sign/src/app.ts, the confirm table (lines 133-134)
        "cf_title": "Confirm it's you", "cf_asks": "{app} asks you to confirm:",
        "cf_lede": "Your passkey shows a person, not a program, is doing this. Nothing is made public, and the app learns only that you confirmed.",
        "cf_go": "Confirm with your passkey", "cf_no": "Not now", "cf_as": "as {n}",
    },
    "km": {
        "go": "ចុះហត្ថលេខាដោយ passkey", "new": "ថ្មីនៅទីនេះ? បង្កើត passkey", "done": "បានចុះហត្ថលេខា",
        "doneLede": "ហត្ថលេខារបស់អ្នកត្រូវបានរក្សាទុក។ វានឹងចូលទៅក្នុងកំណត់ហេតុសាធារណៈនៅការធ្វើបច្ចុប្បន្នភាពរៀងរាល់ម៉ោងបន្ទាប់ ប្រហែល {time}។",
        "recordNo": "លេខកំណត់ត្រា", "at": "នៅ", "keep": "រក្សាទុកភស្តុតាងរបស់អ្នក",
        "keepNote": "ឯកសារនេះអនុញ្ញាតឱ្យអ្នកបញ្ជាក់ថាកំណត់ត្រានេះជារបស់អ្នក ដោយមិនពឹងលើយើង។ សូមរក្សាទុកឱ្យមានសុវត្ថិភាព។",
        "back": "ត្រឡប់ក្រោយដោយមិនចុះហត្ថលេខា", "expired": "សំណើនេះអស់ពេលហើយ។ សូមត្រឡប់ក្រោយ ហើយចាប់ផ្តើមម្តងទៀត។",
        "cancelled": "មិនបានចុះហត្ថលេខាទេ។ មិនទាន់មាន passkey? សូមបង្កើតមួយខាងក្រោម។", "fingerprint": "ស្នាមម្រាមដៃ",
        "foot": "sign.333.eco · គ្មានពាក្យសម្ងាត់ · មានតែ passkey ទេដែលអាចចុះហត្ថលេខាបាន",
        "cf_title": "បញ្ជាក់ថាជាអ្នក", "cf_asks": "{app} សុំឱ្យអ្នកបញ្ជាក់៖",
        "cf_lede": "សោសម្ងាត់របស់អ្នកបង្ហាញថាមនុស្សម្នាក់ មិនមែនកម្មវិធីទេ ដែលកំពុងធ្វើរឿងនេះ។ គ្មានអ្វីត្រូវបានផ្សព្វផ្សាយជាសាធារណៈទេ ហើយកម្មវិធីដឹងតែថាអ្នកបានបញ្ជាក់ប៉ុណ្ណោះ។",
        "cf_go": "បញ្ជាក់ដោយសោសម្ងាត់របស់អ្នក", "cf_no": "មិនមែនពេលនេះ", "cf_as": "ជា {n}",
    },
}

NEW = {  # ours, for B-Studio (thonly.com SPEC §5, §6.2, §6.4)
    "en": {
        "title": "Sign this B-Skill version",
        "frame": "B-Studio asks you to sign it. Signing puts your name to exactly these files and these terms.",
        "sum_h": "In plain words", "name": "Name", "version": "Version", "kind": "Kind", "kind_v": "skill",
        "deal": "How people get it", "deal_v": "Thank After", "terms": "Others may", "terms_v": "make their own version and give it on; not sell it",
        "files": "Files", "files_v": "4, each by fingerprint", "sample": "Sample", "sample_v": "1 (made with AI)",
        "parent": "Made from", "parent_v": "@dara/storyboard, version 3. Dara's terms come with it.",
        "text_h": "What you sign, word for word", "as": "You sign as @you",
        "privacy": "The text names your files by fingerprint. B-Studio shows this text on the B-Skill's page once you sign.",
        "public": "This adds a public record: one fingerprint and the minute it was signed. It never holds the files, and it shows that a passkey signed it, not who wrote it.",
        "found": "The scan found something: scripts/export.py, line 42, can write outside the project folder. Its report goes with this version.",
        "doneTab": "You can close this tab. Your agent sees the signature and publishes the version.",
        "notName": "That passkey isn't one shown on @you's page. Use one that is, or show this passkey on your page first.",
        "app": "B-Studio",
        "k_install": "you are installing @dara/storyboard, version 3",
        "k_buy": "you are buying @lina/brush-style, version 3, from Lina. You pay on Stripe's own page next.",
        "k_give": "you are giving @you/storyboard, version 1, privately to @vanna",
        "time": "3:00 PM",
    },
    "km": {
        "title": "ចុះហត្ថលេខាលើកំណែ B-Skill នេះ",
        "frame": "B-Studio សុំឱ្យអ្នកចុះហត្ថលេខាលើវា។ ការចុះហត្ថលេខាដាក់ឈ្មោះរបស់អ្នកលើឯកសារ និងលក្ខខណ្ឌទាំងនេះពិតប្រាកដ។",
        "sum_h": "ជាពាក្យសាមញ្ញ", "name": "ឈ្មោះ", "version": "កំណែ", "kind": "ប្រភេទ", "kind_v": "ជំនាញ",
        "deal": "របៀបដែលមនុស្សទទួលបានវា", "deal_v": "អរគុណក្រោយ", "terms": "អ្នកដទៃអាច", "terms_v": "បង្កើតកំណែផ្ទាល់ខ្លួន ហើយផ្តល់បន្ត មិនអាចលក់វាបានទេ",
        "files": "ឯកសារ", "files_v": "៤ នីមួយៗតាមស្នាមម្រាមដៃ", "sample": "គំរូ", "sample_v": "១ (ធ្វើដោយ AI)",
        "parent": "បង្កើតពី", "parent_v": "@dara/storyboard កំណែ ៣។ លក្ខខណ្ឌរបស់ Dara មកជាមួយវា។",
        "text_h": "អ្វីដែលអ្នកចុះហត្ថលេខា ពាក្យនីមួយៗ", "as": "អ្នកចុះហត្ថលេខាជា @you",
        "privacy": "អត្ថបទនេះដាក់ឈ្មោះឯកសាររបស់អ្នកតាមស្នាមម្រាមដៃ។ B-Studio បង្ហាញអត្ថបទនេះនៅលើទំព័ររបស់ B-Skill នៅពេលអ្នកចុះហត្ថលេខា។",
        "public": "ការនេះបន្ថែមកំណត់ត្រាសាធារណៈមួយ៖ ស្នាមម្រាមដៃមួយ និងនាទីដែលវាត្រូវបានចុះហត្ថលេខា។ វាមិនដែលកាន់ឯកសារទេ ហើយវាបង្ហាញថា passkey មួយបានចុះហត្ថលេខា មិនមែនថាអ្នកណាជាអ្នកសរសេរវាទេ។",
        "found": "ការពិនិត្យបានរកឃើញអ្វីមួយ៖ scripts/export.py បន្ទាត់ ៤២ អាចសរសេរនៅក្រៅថតគម្រោង។ របាយការណ៍របស់វាទៅជាមួយកំណែនេះ។",
        "doneTab": "អ្នកអាចបិទផ្ទាំងនេះបាន។ ភ្នាក់ងាររបស់អ្នកឃើញហត្ថលេខា ហើយផ្សព្វផ្សាយកំណែនេះ។",
        "notName": "passkey នោះមិនមែនជាមួយដែលបង្ហាញនៅលើទំព័ររបស់ @you ទេ។ សូមប្រើមួយដែលបង្ហាញ ឬបង្ហាញ passkey នេះនៅលើទំព័ររបស់អ្នកជាមុនសិន។",
        "app": "B-Studio",
        "k_install": "អ្នកកំពុងដំឡើង @dara/storyboard កំណែ ៣",
        "k_buy": "អ្នកកំពុងទិញ @lina/brush-style កំណែ ៣ ពី Lina។ អ្នកបង់នៅលើទំព័រផ្ទាល់របស់ Stripe បន្ទាប់។",
        "k_give": "អ្នកកំពុងផ្តល់ @you/storyboard កំណែ ១ ដោយឯកជនទៅ @vanna",
        "time": "15:00",
    },
}
DT = {l: dict(COPIED[l], **NEW[l]) for l in ("en", "km")}


def _kv(rows):
    return '<dl class="ag-who">%s</dl>' % "".join("<dt>%s</dt><dd>%s</dd>" % (k, v) for k, v in rows)


def _btn(text, ghost=False):
    return AG.btn(text, ghost=ghost, key=not ghost)


def _sign(d, version=1, parent=None, found=False, msg=""):
    s = statement(version, parent)
    rows = [(d["name"], '<span class="mono">@you/storyboard</span>'), (d["version"], str(version)), (d["kind"], d["kind_v"]), (d["deal"], d["deal_v"]),
            (d["terms"], d["terms_v"])] + ([(d["parent"], d["parent_v"])] if parent else []) + [(d["files"], d["files_v"]), (d["sample"], d["sample_v"])]
    return ('<h1 class="ag-h1">%s</h1><p class="ag-frame">%s</p>' % (d["title"], d["frame"])
            + ('<p class="card ag-note">%s</p>' % d["found"] if found else "")
            + '<h2 class="ag-h2" style="font-size:13px;letter-spacing:.02em;text-transform:uppercase;color:var(--ink-dim);margin:18px 0 6px">%s</h2>%s' % (d["sum_h"], _kv(rows))
            + '<h2 class="ag-h2" style="font-size:13px;letter-spacing:.02em;text-transform:uppercase;color:var(--ink-dim);margin:18px 0 6px">%s</h2>%s' % (d["text_h"], AG.stmt(s))
            + '<p class="ag-read">%s</p>%s%s' % (d["as"], AG.fine(d["privacy"]), AG.fine(d["public"]))
            + _btn(d["go"]) + _btn(d["new"], ghost=True)
            + ('<p class="ag-msg" role="status">%s</p>' % msg if msg else "")
            + '<p class="fine"><span class="link">%s</span></p>' % d["back"])


def SK1(t, d):
    return _sign(d)


def SK2(t, d):
    return _sign(d, parent=True)


def SK3(t, d):
    return _sign(d, found=True)


def SK4(t, d):
    return ('<h1 class="ag-h1">%s</h1><p class="lede">%s</p><p class="lede">%s</p>' % (d["done"], d["doneLede"].replace("{time}", d["time"]), d["doneTab"])
            + _kv([(d["recordNo"], '<span class="mono">71,406</span>'), (d["at"], "7/12/2026, 2:41 PM" if d is DT["en"] else "7/12/2026 14:41")])
            + _btn(d["keep"]) + AG.fine(d["keepNote"]))


def SK5(t, d):
    return _sign(d, msg=d["notName"])


def SK6(t, d):
    return _sign(d, msg=d["expired"])


def _confirm(d, kind_line):
    return ('<h1 class="ag-h1">%s</h1><p class="lede"><strong>%s</strong> %s</p><p class="lede">%s</p>%s<p class="fine"><span class="link">%s</span></p>'
            % (d["cf_title"], d["cf_asks"].replace("{app}", d["app"]), kind_line, d["cf_lede"], _btn(d["cf_go"]), d["cf_no"]))


def SK7(t, d):
    return _confirm(d, d["k_install"])


def SK8(t, d):
    return _confirm(d, d["k_buy"])


def SK9(t, d):
    return _confirm(d, d["k_give"])


SCREENS = [  # (id, page, title, render(t, d))
    ("SK1", "bskill", "Sign a B-Skill version (sign.333.eco)", SK1),
    ("SK2", "bskill", "Sign your own version of someone's B-Skill", SK2),
    ("SK3", "bskill", "Sign with a scan finding showing", SK3),
    ("SK4", "bskill", "Signed", SK4),
    ("SK5", "bskill", "That passkey doesn't sign as @you", SK5),
    ("SK6", "bskill", "The request timed out", SK6),
    ("SK7", "bskill", "Confirm: installing a B-Skill", SK7),
    ("SK8", "bskill", "Confirm: buying a B-Skill", SK8),
    ("SK9", "bskill", "Confirm: giving a B-Skill privately", SK9),
]
IDS = {s[0] for s in SCREENS}
DARK = ("SK1",)
SIGN = {"SK1", "SK2", "SK3", "SK5", "SK6"}
PAGE = {"id": "bskill", "name": "B-Studio's presses · sign.333.eco (A801)"}

BARRED = [
    (r"\bsign[\s-]?in\b", "Log in authenticates; 'sign in' is barred (Default 10)"),
    (r"(?<!-)\bverif(y|ied|ication)\b|ផ្ទៀងផ្ទាត់", "never verified"),
    (r"\bsecure\b|\bsafe(ty)?\b(?! place)", "a scan reports; it never says safe or secure"),
    (r"\bfork", "lay copy says 'your own version', never fork"),
    (r"marketplace|\blistings?\b|\btrending\b|\bpopular\b|\bbest-?sellers?\b|\bstars?\b|\breviews?\b", "no catalog or ranking word"),
    (r"\d[\d,.]*\s*(installs|downloads|buyers|thanks|views)\b", "no count of use"),
    (r"\bcount ?down\b|\bexpires? in\b|\bremaining\b|នៅសល់", "never a countdown"),
    (r"ធនាគារ|\bbanks?\b|\bdeposits?\b|\binterest\b|\bsavings\b|\byield\b|\bfree\b|ឥតគិតថ្លៃ", "no regulated word, never 'free'"),
    (r"certif|notar|\bofficial\b", "nothing that reads as a certificate"),
]


def _text(h):
    t = re.sub(r"<(style|script|pre)[^>]*>.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


def check(sid, h):
    txt = _text(h)
    for pat, why in BARRED:
        m = re.search(pat, txt, re.I)
        # sign.333.eco's own live keepNote says "Keep it somewhere safe.": copied, allowed only as that phrase
        if m and not (m.group(0).lower() == "safe" and "somewhere safe" in txt[max(0, m.start() - 12):m.end() + 1]):
            raise AssertionError("%s: %s (%r)" % (sid, why, m.group(0)))
    if sid in SIGN:
        pres = re.findall(r"<pre[^>]*>(.*?)</pre>", h, re.S)
        assert len(pres) == 1, "%s: a Sign board shows its whole statement, once" % sid
        parse(html.unescape(pres[0]))


def selftest():
    good = SK1(None, DT["en"])
    check("SK1", good)
    plants = ["Sign in to sign", "A verified skill", "The scan says it is safe", "Fork it", "Our trending picks", "1,200 installs",
              "Expires in 3 days", "It's free", "A certificate of origin"]
    for p in plants:
        try:
            check("SKX", good.replace(DT["en"]["frame"], p))
        except AssertionError:
            continue
        raise AssertionError("selftest: check() let through %r" % p)
    for bad in (statement().replace("license: change-and-give", "license: fork-and-sell"), statement().replace("b-skill/v1", "b-skill/v2")):
        try:
            parse(bad)
        except AssertionError:
            continue
        raise AssertionError("selftest: parse() let through a bad statement")
    try:
        check("SK1", good.replace("<pre", "<div").replace("</pre>", "</div>"))
    except AssertionError:
        return True
    raise AssertionError("selftest: a Sign board without its statement passed")


def page(sid, body, t, lang, dark=False):
    d = DT[lang]
    assert lang == "en" or (t["band"] and "our draft" in t["band"]), "%s: every Khmer board says its Khmer is our draft" % sid
    head = '<header class="ag-hd"><span class="hl">%s</span><span class="hr">%s</span></header>' % (MARK, AG._seg(lang))
    foot = AG._foot(AG.DT[lang], d["foot"], dark)
    check(sid, body + foot)
    sm = lambda s: s.replace("℠", '<span class="sm">℠</span>')
    return ("""<!doctype html>
<html lang="%s" class="%s%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=390">
<meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow"><meta name="yandex" content="noindex,nofollow">
<title>333.eco drawings · %s</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<style>[hidden]{display:none!important}</style>
<link rel="stylesheet" href="board.css?v=@CSSV@">
<link rel="stylesheet" href="agreement.css?v=%s">
</head>
<body>
%s<div class="app">
%s%s
<div class="grow"></div>
%s
</div>
</body>
</html>
""" % (lang, lang, " dark" if dark else "", sid, AG.CSS_V, '<div class="band">%s</div>' % t["band"] if t["band"] else "", sm(head), sm(body), sm(foot)))
