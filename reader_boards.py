"""corpus.333.eco: the reader, drawn before it is built (MA A858, M3): one paper on a web page, and the same reader inside a chat.
The page around it is the LIVE site's (reader-live.css and its words, frozen 2026-12-24 by freeze-reader.mjs); the papers' words are
the published index's own, rendered by the corpus repo's renderer. Its page on the wall is "library-reader".

Copy rules this file keeps (check(), with planted failures in selftest()): never that a shown text equals its fingerprint, never a
number of papers, never a reading meter or a next paper to read, never "verified". The chat frame is nobody's app.
The Khmer is OURS and UNREVIEWED; the band says so on every Khmer board. A paper's own text stays in English.
"""
import hashlib, html, io, json, os, re
import library_boards as LIB

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(io.open(os.path.join(HERE, "reader-text.json"), encoding="utf-8"))
W, PAPER, CUT, esc, IC = R["words"], R["papers"], R["html"], html.escape, LIB.IC
MENU, CHECK, OUT, WIDE, X, TICK, Q = (IC("M3 5h14M3 10h14M3 15h9"), IC("M4 10.500l4 4 8-9"), LIB.GO, IC("M12 3h5v5M8 17H3v-5M17 3l-6 6M3 17l6-6"), IC("M5 5l10 10M15 5 5 15"), IC("M4 10.500l4 4 8-9", 22), IC("M10 6v5M10 14v.1M10 2.500a7.500 7.500 0 1 0 0 15 7.500 7.500 0 0 0 0-15z", 22))

# Every word here is new and waits for a yes. The rest of the page's words are the live site's.
T = {
"en": {
 "by": "By %s", "and": " and ", "draft": "A draft. It may still change.", "raw": "A draft, waiting for the author's own words.", "living": "Updated as the work goes on.", "en": "",
 "toc": "Contents", "check": "Check this paper", "close": "Close", "wide": "Moves sideways",
 "yes": ("These words are in this paper.", "They are marked below."),
 "no": ("These words are not in this paper, as written.", "They may have been changed, or come from an earlier version."),
 "about": "About this paper",
 "fp": ("Its fingerprint", "A code worked out from the paper's whole file. The file also has a few lines of details that aren't shown here, so the check reads the file, not this page."), "fpb": "Check it in your browser",
 "day": ("Its date", "A stamp in the Bitcoin blockchain shows that the file existed by a certain day."),
 "zen": ("Its archive copy", "Kept at Zenodo, an archive run by CERN."),
 "free": ("Free to use", "You may copy, share and build on its words. You don't need to ask."), "name": ("Free to use", "You may copy, share and build on its words, as long as you name the author, %s."),
 "cite": "To quote it", "copy": "Copy", "own": ("Its own page", "Where it was first published:"),
 "end": "A check shows what the paper said, and by when. It doesn't show that the paper is right.", "rec": "We don't record what you read here.",
 "recc": "When your assistant asks for a paper, we count the request, without knowing who you are. What you tap or search on this screen is not counted.", "more": "Show them all",
 "wait": "Opening the paper", "lost": "There's no paper here", "lostp": "The address may be missing a letter. You can search the library instead.",
 "fail": "The paper didn't load", "failp": "Check your connection, then try again.", "again": "Try again", "other": "Read it on its own page",
 "whole": "Read the whole paper", "grow": "Show it all here", "web": "Open in your browser", "lib": "The library",
 "ask1": "Show me “How to Change the World”.", "ai1": "Here it is.", "ask2": "Which papers mention a stranger? Show me.", "ai2": "These mention it, newest first.", "ask3": "Show me the essays.", "ai3": "Here is the shelf.", "type": "Reply",
 "lede": "A free library of research, essays and letters about gratitude, giving, AI and Buddhist thought. Read it here, or ask your AI assistant to find and quote it. Every piece comes with a way to check exactly what it said, and by when.",
 "show": "In apps that can show a screen, such as Claude and ChatGPT, ask to <i>see</i> a paper and it opens in the chat. Anywhere else, you get a link that opens it here.",
},
"km": {
 "by": "ដោយ %s", "and": " និង ", "draft": "សេចក្ដីព្រាង។ វាអាចនឹងត្រូវកែបន្ត។", "raw": "សេចក្ដីព្រាង កំពុងរង់ចាំពាក្យផ្ទាល់របស់អ្នកនិពន្ធ។", "living": "កែបន្តតាមដំណើរការងារ។", "en": "អត្ថបទនេះជាភាសាអង់គ្លេស។",
 "toc": "មាតិកា", "check": "ផ្ទៀងផ្ទាត់អត្ថបទនេះ", "close": "បិទ", "wide": "អូសទៅចំហៀងបាន",
 "yes": ("ពាក្យទាំងនេះមាននៅក្នុងអត្ថបទនេះ។", "មានសញ្ញាសម្គាល់នៅខាងក្រោម។"),
 "no": ("ពាក្យទាំងនេះ តាមដែលបានសរសេរ មិនមាននៅក្នុងអត្ថបទនេះទេ។", "ពាក្យអាចត្រូវបានកែ ឬមកពីកំណែមុន។"),
 "about": "អំពីអត្ថបទនេះ",
 "fp": ("ស្នាមម្រាមដៃរបស់វា", "លេខកូដដែលគណនាចេញពីឯកសារទាំងមូលរបស់អត្ថបទ។ ឯកសារនោះក៏មានព័ត៌មានពីរបីបន្ទាត់ដែលមិនបង្ហាញនៅទីនេះ ដូច្នេះការផ្ទៀងផ្ទាត់អានឯកសារ មិនមែនទំព័រនេះទេ។"), "fpb": "ផ្ទៀងផ្ទាត់ក្នុងកម្មវិធីអ៊ីនធឺណិតរបស់អ្នក",
 "day": ("កាលបរិច្ឆេទរបស់វា", "ត្រាមួយក្នុង Bitcoin blockchain បង្ហាញថា ឯកសារនេះមានរួចហើយត្រឹមថ្ងៃណាមួយ។"),
 "zen": ("ច្បាប់ចម្លងក្នុងបណ្ណសារ", "រក្សាទុកនៅ Zenodo ជាបណ្ណសារដែលដំណើរការដោយ CERN។"),
 "free": ("ប្រើបានដោយសេរី", "អ្នកអាចចម្លង ចែករំលែក និងយកពាក្យទៅសរសេរបន្តបាន ដោយមិនចាំបាច់សុំ។"), "name": ("ប្រើបានដោយសេរី", "អ្នកអាចចម្លង ចែករំលែក និងយកពាក្យទៅសរសេរបន្តបាន ដរាបណាអ្នកប្រាប់ឈ្មោះអ្នកនិពន្ធ %s។"),
 "cite": "សម្រាប់ដកស្រង់", "copy": "ចម្លង", "own": ("ទំព័រផ្ទាល់របស់វា", "កន្លែងដែលបានផ្សាយដំបូង៖"),
 "end": "ការផ្ទៀងផ្ទាត់បង្ហាញថា អត្ថបទបានសរសេរអ្វី និងមានមកត្រឹមថ្ងៃណា។ វាមិនបង្ហាញថាអត្ថបទនោះត្រឹមត្រូវទេ។", "rec": "យើងមិនកត់ត្រាអ្វីដែលអ្នកអាននៅទីនេះទេ។",
 "recc": "ពេលជំនួយការរបស់អ្នកសុំអត្ថបទមួយ យើងរាប់សំណើនោះ ដោយមិនដឹងថាអ្នកជានរណាទេ។ អ្វីដែលអ្នកចុច ឬស្វែងរកលើអេក្រង់នេះ មិនត្រូវបានរាប់ទេ។", "more": "បង្ហាញទាំងអស់",
 "wait": "កំពុងបើកអត្ថបទ", "lost": "គ្មានអត្ថបទនៅទីនេះទេ", "lostp": "អាសយដ្ឋានអាចខ្វះអក្សរមួយ។ អ្នកអាចស្វែងរកក្នុងបណ្ណាល័យជំនួសវិញ។",
 "fail": "អត្ថបទមិនបានបើកទេ", "failp": "សូមពិនិត្យអ៊ីនធឺណិតរបស់អ្នក រួចសាកម្ដងទៀត។", "again": "សាកម្ដងទៀត", "other": "អាននៅលើទំព័រផ្ទាល់របស់វា",
 "whole": "អានអត្ថបទទាំងមូល", "grow": "បង្ហាញទាំងអស់នៅទីនេះ", "web": "បើកក្នុងកម្មវិធីអ៊ីនធឺណិត", "lib": "បណ្ណាល័យ",
 "ask1": "សូមបង្ហាញអត្ថបទ “How to Change the World”។", "ai1": "នេះជាអត្ថបទនោះ។", "ask2": "តើអត្ថបទណាខ្លះនិយាយអំពីមនុស្សដែលយើងមិនស្គាល់? សូមបង្ហាញ។", "ai2": "អត្ថបទទាំងនេះនិយាយអំពីវា ថ្មីបំផុតនៅមុខគេ។", "ask3": "សូមបង្ហាញអត្ថបទខ្លីៗ។", "ai3": "នេះជាធ្នើនោះ។", "type": "ឆ្លើយតប",
 "lede": "បណ្ណាល័យឥតគិតថ្លៃ មានការស្រាវជ្រាវ អត្ថបទខ្លីៗ និងសំបុត្រ អំពីការដឹងគុណ ការឱ្យ AI និងគំនិតព្រះពុទ្ធសាសនា។ អាននៅទីនេះ ឬសុំឱ្យជំនួយការ AI របស់អ្នកស្វែងរក និងដកស្រង់។ អត្ថបទនីមួយៗមានវិធីផ្ទៀងផ្ទាត់ថា វាបានសរសេរអ្វីឱ្យប្រាកដ និងមានមកត្រឹមថ្ងៃណា។",
 "show": "ក្នុងកម្មវិធីដែលអាចបង្ហាញអេក្រង់ ដូចជា Claude និង ChatGPT សូមសុំ<i>មើល</i>អត្ថបទមួយ វានឹងបើកក្នុងការសន្ទនា។ នៅកន្លែងផ្សេង អ្នកនឹងទទួលបានតំណដែលបើកវានៅទីនេះ។",
}}

ESSAY, RESEARCH, FOUNDER, LETTER = (PAPER[s] for s in ("how-to-change-the-world", "the-called-draw", "the-founder", "first-letter-to-miss-aquarius"))
EN = W["en"]


def day(p, km):
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)$", p["date"]); mo = LIB.T["km" if km else "en"]["mo"]
    if not m:
        d, name, y = p["date"].split(); m = (y, LIB.T["en"]["mo"].index(name) + 1, d)
    else:
        m = m.groups()
    s = "%d %s %s" % (int(m[2]), mo[int(m[1]) - 1], m[0])
    return s.translate(str.maketrans("0123456789", "០១២៣៤៥៦៧៨៩")) if km else s


def who(p, t):
    return p["authors"].replace(" · ", t["and"])


def status(p, t):
    """The index's own status, in plain words; one it has never seen stops the build."""
    return t[{"draft": "draft", "scaffold-awaiting-author-revision": "raw", "living": "living"}[p["status"]]]


def shelf_name(p, w):
    return w["sh"][p["shelf"]][0]


def text(key, mark=None):
    """The paper's own words. A table or a drawing gets a box that moves sideways; an author's bracketed note gets a quiet label."""
    h = CUT[key]["html"]; plain = lambda x: re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", x)); before = plain(h)
    h = re.sub(r"(<pre>.*?</pre>|<table>.*?</table>)", r'<div class="wide" tabindex="0" role="group" aria-label="@WIDE@">\1</div>', h, flags=re.S)
    h = re.sub(r"\[((?:SCAFFOLD|VERBATIM)[^\]]*)\]\s*", r'<span class="mk">[\1]</span>', h)
    if mark:
        assert h.count(mark) == 1, "the marked words are not in the text once"
        h = h.replace(mark, '<mark id="found">%s</mark>' % mark)
    assert plain(h) == before, "%s: a word was lost" % key
    return h


def cover(p, t, w, km, back=True):
    k = "Km" if km else ""
    return ('<section class="cover %s">%s<h1 lang="en">%s</h1>%s<p class="by1">%s</p><p class="m1">%s · %s<br>%s</p></section>'
            % (p["shelf"], '<a class="back" href="LIB1%s.html">← %s</a>' % (k, w["all"]) if back else "", esc(p["title"]), '<p class="sub" lang="en">%s</p>' % esc(p["subtitle"]) if p["subtitle"] and p["shelf"] != "letters" else "",
               t["by"] % who(p, t), shelf_name(p, w), day(p, km), status(p, t)))


def bar(t):
    return '<div class="bar"><button class="btn ghost toc-btn" data-toc>%s%s</button><a class="btn ghost" href="#about">%s%s</a></div>' % (MENU, t["toc"], CHECK, t["check"])


def toc(p, at):
    return '<ul class="toc" lang="en">%s</ul>' % "".join('<li class="l%d"><a href="#"%s>%s</a></li>' % (n, ' aria-current="true"' if h.startswith(at) else "", esc(h)) for n, h in p["heads"])


def here(p, at):
    h = next(h for _, h in p["heads"] if h.startswith(at))
    return '<button class="here" data-toc>%s<span lang="en">%s</span></button>' % (MENU, esc(h))


def book(p, t, inner, at, desk, pill=True):
    side = '<nav class="side" aria-label="%s"><h2>%s</h2>%s</nav>' % (t["toc"], t["toc"], toc(p, at)) if desk else ""
    lang = '<p class="lang">%s</p>' % t["en"] if t["en"] else ""
    return '<div class="book">%s<div>%s%s%s</div></div>' % (side, lang, inner, here(p, at) if pill and not desk else "")


def art(key, mark=None):
    return '<article class="txt" lang="en">%s</article>' % text(key, mark)


def about(p, t, km, chat=False):
    link = "https://doi.org/" + p["doi"] if p["doi"] else p["home"]
    fact = lambda h, s, x="": '<div class="fact"><h3>%s</h3><p>%s</p>%s</div>' % (h, s, x)
    a = '<section class="about" id="about"><h2>%s</h2>' % t["about"]
    a += fact(*t["fp"], x='<code>%s</code><a class="btn" href="https://explorer.333.eco/corpus/%s">%s</a>' % (p["sha256"], p["slug"], t["fpb"])) + fact(*t["day"])
    if p["doi"]:
        a += fact(t["zen"][0], t["zen"][1], '<p><a href="%s">%s</a></p>' % (link, link.replace("https://", "")))
    a += fact(*t["free"]) if p["licence"] == "CC0-1.0" else fact(t["name"][0], t["name"][1] % who(p, t))
    a += '<div class="fact"><h3>%s</h3><p class="cite" lang="en">%s. <i>%s</i>. %s. %s</p><button class="btn ghost" data-copy="%s">%s</button></div>' % (
        t["cite"], who(p, T["en"]), esc(p["title"]), day(p, False), link, esc("%s. %s. %s. %s" % (who(p, T["en"]), p["title"], day(p, False), link), True), t["copy"])
    a += fact(t["own"][0], '%s <a href="%s">%s</a>' % (t["own"][1], p["home"], p["home"].replace("https://", "")))
    return a + '<p class="fine">%s %s</p></section>' % (t["end"], t["recc" if chat else "rec"])


def said(t, k):
    return '<div class="said" role="status">%s<div><p><b>%s</b></p><p>%s</p></div></div>' % (TICK if k == "yes" else Q, *t[k])


def opened(t, w, km, desk):
    return cover(ESSAY, t, w, km) + bar(t) + book(ESSAY, t, art("essay"), "1 ·", desk)


def contents(t, w, km, desk):
    if desk:
        return cover(RESEARCH, t, w, km) + bar(t) + book(RESEARCH, t, art("research"), "Abstract", desk)
    return (cover(RESEARCH, t, w, km) + bar(t) + book(RESEARCH, t, art("research"), "Abstract", desk, False)
            + '<div class="veil"></div><section class="sheet" role="dialog" aria-label="%s"><div class="hd"><h2>%s</h2><button class="ic" aria-label="%s">%s</button></div>%s</section>' % (t["toc"], t["toc"], t["close"], X, toc(RESEARCH, "Abstract")))


def wide(t, w, km, desk):
    return book(RESEARCH, t, art("wide"), "3.3 ·" if desk else "3.2 ·", desk)


def ending(t, w, km, desk):
    return book(ESSAY, t, art("end") + about(ESSAY, t, km), "9 ·", desk, False)


def named(t, w, km, desk):
    return book(FOUNDER, t, art("byline") + about(FOUNDER, t, km), "Read further", desk, False)


def found(t, w, km, desk):
    return cover(ESSAY, t, w, km) + book(ESSAY, t, said(t, "yes") + art("loop", "Entry and restart are different jobs"), "7 ·", desk)


def missing(t, w, km, desk):
    return cover(ESSAY, t, w, km) + book(ESSAY, t, said(t, "no") + art("essay"), "1 ·", desk)


def letter(t, w, km, desk):
    return cover(LETTER, t, w, km) + bar(t) + book(LETTER, t, art("letter"), "Why I want", desk)


def waiting(t, w, km, desk):
    return '<div class="wait" role="status"><div class="dots"><i></i><i></i><i></i></div><p>%s</p></div>' % t["wait"]


def lost(t, w, km, desk):
    return LIB.empty(t["lost"], t["lostp"], w["home"], "LIB1%s.html" % ("Km" if km else ""), "h1")


def failed(t, w, km, desk):
    return ('<div class="empty">%s<h1>%s</h1><p>%s</p><div class="row2"><button class="btn">%s</button><a class="btn ghost" href="%s">%s</a></div></div>'
            % (LIB.A.GAP, t["fail"], t["failp"], t["again"], ESSAY["home"], t["other"]))


def landing(t, w, km, desk):
    lt = dict(LIB.T["km" if km else "en"], lede=t["lede"])
    return LIB.hero(lt, km, desk) + '<section class="ask"><div><ol class="steps" style="counter-reset:s 2"><li><div><b>%s</b> %s<p class="try">%s</p><p style="margin-top:12px">%s</p></div></li></ol></div></section>' % (w["s3"][0], w["s3"][1], w["try"], t["show"])


# ── inside a chat ──
def strip(sid, t, km, menu=False):
    langs = "".join('<a href="%s%s.html" lang="%s"%s>%s</a>' % (sid, "Km" if l == "km" else "", l, ' aria-current="page"' if (l == "km") == km else "", n) for l, n in (("en", "EN"), ("km", "ខ្មែរ")))
    return '<div class="strip"><b>%s The Corpus</b>%s<nav class="lg" aria-label="Language">%s</nav></div>' % (LIB.LOGO, '<button class="ic" aria-label="%s" data-toc>%s</button>' % (t["toc"], MENU) if menu else "", langs)


def host(ask, ai, app, t, km):
    return '<div class="host"><p class="me">%s</p><p class="ai">%s</p><section class="app">%s</section><div class="type">%s</div></div>' % (ask, ai, app, t["type"])


def card(sid, t, w, km, full):
    b = ('<button class="btn">%s%s</button>' % (WIDE, t["whole"]) if full else '<button class="btn">%s</button>' % t["grow"]) + '<a class="btn ghost" href="RD1%s.html">%s</a>' % ("Km" if km else "", t["web"])
    return host(t["ask1"], t["ai1"], strip(sid, t, km) + '<div class="in">%s%s<div class="cut">%s</div><div class="bar">%s</div></div>' % (cover(ESSAY, t, w, km, False), '<p class="lang">%s</p>' % t["en"] if t["en"] else "", art("essay"), b), t, km)


def chat(t, w, km, desk):
    return card("RD13", t, w, km, True)


def chat_plain(t, w, km, desk):
    return card("RD15", t, w, km, False)


def chat_full(t, w, km, desk):
    return '<section class="app fullv">%s<div class="in">%s%s</div></section>' % (strip("RD14", t, km, not desk), cover(ESSAY, t, w, km, False), book(ESSAY, t, art("essay"), "1 ·", desk))


def chat_end(t, w, km, desk):
    return '<section class="app fullv">%s<div class="in">%s</div></section>' % (strip("RD19", t, km, not desk), book(ESSAY, t, art("end") + about(ESSAY, t, km, True), "9 ·", desk, False))


def near(x, q):
    """A few words on each side of the word that was asked for."""
    m = re.search(q, x, re.I); a, b = max(0, m.start() - 62), min(len(x), m.end() + 62)
    return "…" + x[x.find(" ", a) + 1:x.rfind(" ", 0, b)] + "…"


def chat_found(t, w, km, desk):
    s = LIB.D["search"]; by = {p["g"]: p for p in LIB.P}; lt = LIB.T["km" if km else "en"]
    ex = {f["g"]: re.sub(r"(?i)(%s\w*)" % s["q"], r"<mark>\1</mark>", esc(near(f["x"], s["q"]))) for f in s["found"]}
    ps = sorted((by[f["g"]] for f in s["found"]), key=lambda p: p["d"], reverse=True)[:3]
    return host(t["ask2"], t["ai2"], strip("RD16", t, km) + '<div class="in"><p class="q">%s</p>%s</div>' % (w["found"].replace("%s", s["q"]) if "%s" in w["found"] else lt["found"] % s["q"], LIB.rows(ps, lt, km, ex) + '<div class="bar"><button class="btn">%s%s</button></div>' % (WIDE, t["more"])), t, km)


def chat_shelf(t, w, km, desk):
    lt = LIB.T["km" if km else "en"]; keep = LIB.P
    try:
        LIB.P = [p for p in keep if p["s"] == "essays"]; s = LIB.shelf(lt, km, 3, False)
    finally:
        LIB.P = keep
    return host(t["ask3"], t["ai3"], strip("RD17", t, km) + '<div class="in"><div class="scene"><h2>%s</h2><div class="lean">%s</div></div></div>' % (w["sh"]["essays"][0], s), t, km)


def terminal(t, w, km, desk):
    p = ESSAY; te = T["en"]
    return ('<div class="term"><i>&gt;</i> <b>%s</b>\n\n%s\n%s\n\n%s · %s · %s\n%s\n\nRead it in your browser:\n<u>https://corpus.333.eco/read/%s</u>\n\nFree to use, without asking (CC0 1.0).\nFingerprint of the file (SHA-256):\n<i>%s</i>\nArchive copy: <u>https://doi.org/%s</u>\nCheck the file: <u>https://explorer.333.eco/corpus/%s</u></div>'
            % (te["ask1"], p["title"], p["subtitle"], who(p, te), day(p, False), "Essays", status(p, te), p["slug"], p["sha256"], p["doi"], p["slug"]))


S = {"RD1": ("a paper, opened", opened), "RD2": ("the contents", contents), "RD3": ("a table and a drawing wider than the screen", wide), "RD4": ("the end of a paper, and how to check it", ending),
     "RD5": ("a paper that asks you to name its author, with no archive copy", named), "RD6": ("opened at words an assistant quoted", found), "RD7": ("a quote that isn't in the paper", missing),
     "RD8": ("a letter, with its draft marks", letter), "RD9": ("opening", waiting), "RD10": ("an address with no paper", lost), "RD11": ("a paper that didn't load", failed), "RD12": ("the front page, the day the reader opens: its two new sentences", landing),
     "RD13": ("in a chat: the paper as a card", chat), "RD14": ("in a chat: full screen", chat_full), "RD15": ("in a chat that has no full screen", chat_plain), "RD16": ("in a chat: papers that mention a word", chat_found), "RD17": ("in a chat: one shelf", chat_shelf), "RD18": ("in a terminal: words and a link", terminal), "RD19": ("in a chat: the end of a paper, and what is counted", chat_end)}
CHAT = ("RD13", "RD14", "RD15", "RD16", "RD17", "RD18", "RD19")
DESK, DARK = ("RD1", "RD2", "RD4", "RD13", "RD14"), ("RD1", "RD3", "RD13")
BARRED = ((r"(match|same as|equal)\w* (its|the) fingerprint", "0 served texts equal it"), (r"\b\d+ (papers|documents|essays|pieces)\b", "never a number of papers"), (r"\bsign[\s-]?in\b", "Default 10"), (r"\bthe estate\b", "never in public copy"),
          (r"\b(verified|proven|peer-reviewed)\b", "never about a paper"), (r"min(ute)?s? read|continue reading|read next|related papers|\d+% read", "no meter, no next paper"))


def check(sid, page):
    own = re.sub(r'<(article class="txt|a class="b |li>|svg).*?</(article|a|li|svg)>', "", page, flags=re.S)
    for pat, why in BARRED:
        assert not re.search(pat, own, re.I), "%s: %s" % (sid, why)
    for tag in ("div", "section", "article", "nav", "ul"):
        assert len(re.findall("<%s[ >]" % tag, page)) == page.count("</%s>" % tag), "%s: unbalanced %s" % (sid, tag)
    assert not re.search(r'(src|href)="https?://[^"]+\.(js|css|woff2|png)', page), "%s: an outside file" % sid
    assert "@WIDE@" not in page, "%s: an unfilled word" % sid


def selftest():
    assert set(T["en"]) == set(T["km"]), "a word with no Khmer"
    for bad in ("<p>It matches its fingerprint</p>", "<p>155 papers</p>", "<p>4 min read</p>", "<p>A verified paper</p>", "<div>", "<p>Read next</p>"):
        try:
            check("SELFTEST", bad)
        except AssertionError:
            continue
        raise AssertionError("reader check missed: %s" % bad)


def page(sid, lang, dark, desk, stamp):
    t, w, km = T[lang], W[lang], lang == "km"; w = dict(w, all=LIB.T[lang]["all"], home=LIB.T[lang]["home"], found=LIB.T[lang]["found"])
    me = lambda l: sid + ("D" if desk else "") + ("Km" if l == "km" else "") + ".html"
    body = S[sid][1](t, w, km, desk).replace("@WIDE@", t["wide"])
    if sid not in CHAT:
        langs = "".join('<a href="%s" lang="%s"%s>%s</a>' % (me(l), l, ' aria-current="page"' if l == lang else "", n) for l, n in (("en", "EN"), ("km", "ខ្មែរ")))
        themes = "".join('<button data-theme="%s" aria-pressed="%s">%s</button>' % (v, "true" if v == ("dark" if dark else "light") else "false", n) for v, n in zip(("auto", "light", "dark"), w["theme"]))
        foot = '<footer><span>%s</span><nav><a href="https://corpus.333.eco/privacy">%s</a><a href="https://github.com/333eco/corpus.333.eco">%s</a><a href="https://thonly.org/research/mcp">%s</a></nav><p class="by"><span class="nb"><a href="https://thonly.org/">Thon Ly</a> %s</span><i> · </i><span class="nb"><a href="https://missaquarius.org/">Miss Aquarius</a><span class="sm">℠</span> %s</span></p><div class="seg">%s</div></footer>' % (w["f1"], w["fl"]["privacy"], w["fl"]["source"], w["fl"]["agents"], w["f2"][0], w["f2"][1], themes)
        body = '<div class="w"><header><a class="nm" href="LIB1%s.html">%s<span>The Corpus</span></a><nav class="lg" aria-label="Language">%s</nav><button class="ic" aria-label="%s">%s</button></header><main>%s</main>%s</div>' % ("Km" if km else "", LIB.LOGO, langs, w["share"], LIB.SHARE, body, foot)
    band = '<div class="band">%s</div>' % LIB.T["km"]["band"] if km and sid != "RD18" else ""
    h = """<!doctype html>
<html lang="%s" class="js %s%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=%d">
<meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow"><meta name="yandex" content="noindex,nofollow">
<title>The Corpus, a drawing · %s</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="stylesheet" href="reader-live.css?v=%s">
<link rel="stylesheet" href="reader.css?v=%s">
</head>
<body>%s%s<div class="toast" role="status" hidden>%s</div><script type="module" src="library.js?v=%s"></script></body>
</html>
""" % (lang, lang, " dark" if dark else "", 1280 if desk else 390, sid, stamp[0], stamp[1], band, body, w["copied"], stamp[2])
    check(sid, h)
    return h


def boards():
    """(file, title, html, width, lane), as library_boards.boards() gives them."""
    v = tuple(hashlib.sha256(io.open(os.path.join(HERE, f), "rb").read()).hexdigest()[:8] for f in ("reader-live.css", "reader.css", "library.js"))
    L = {"en": "English", "km": "Khmer"}; o = []
    for sid, (title, _) in S.items():
        for l in ("en", "km") if sid != "RD18" else ("en",):
            o.append((sid + ("Km" if l == "km" else "") + ".html", "%s · %s, %s" % (sid, title, L[l]), page(sid, l, False, False, v), 390, l))
    for sid in DARK:
        o.append((sid + "Dark.html", "%s · %s, dark" % (sid, S[sid][0]), page(sid, "en", True, False, v), 390, "dark"))
    for sid in DESK:
        for l in ("en", "km"):
            o.append((sid + "D" + ("Km" if l == "km" else "") + ".html", "%sD · %s, desktop, %s" % (sid, S[sid][0], L[l]), page(sid, l, False, True, v), 1280, "desk" if l == "en" else "deskkm"))
    return o


if __name__ == "__main__":
    selftest()
    for f, _, h, _, _ in boards():
        io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(h)
    print("%d reader boards written" % len(boards()))
