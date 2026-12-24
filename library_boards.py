"""corpus.333.eco: the landing page of the library, drawn before it is built (MA A858). One page function and one stylesheet of
its own, so no other board changes with it. The paper list is library.json, frozen 2026-12-23 from the published index: a
drawing is a dated record and must not move when the library grows.

Copy rules this file keeps (check(), with planted failures in selftest()):
  - The page never offers reading here before the reader exists: papers open at their own site.
  - Never a number of papers, never a claim that a served text equals its fingerprint, never a visit counter's sentence.
  - A paper that isn't archived yet is marked, and no reason is given.
  - The logo is THonly's, still; no emblem, no heart, no person.
The Khmer is OURS and UNREVIEWED; the band says so on every Khmer board. The privacy text stays in English.
"""
import hashlib, html, io, json, os, re, subprocess, sys
import library_art as A

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(io.open(os.path.join(HERE, "library.json"), encoding="utf-8"))
P = D["papers"]
MCP = "https://corpus.333.eco/mcp"
LOGO = io.open(os.path.join(HERE, "library-logo.svg"), encoding="utf-8").read().strip()  # printed by MA .claude/lib/logos/header.py thonly both
ORDER = ("research", "essays", "positions", "white", "letters", "program")
esc = html.escape

T = {
"en": {
 "eb": "A corpus is a collection of writing.", "h1": "Papers you can check for yourself",
 "lede": "A free library of research, essays and letters about gratitude, giving, AI and Buddhist thought. Browse it here, or ask your AI assistant to find and quote it. Every piece comes with a way to check exactly what it said, and by when.",
 "find": "Search the library", "findn": "What you type here is not recorded.", "share": "Share", "newer": "Newer", "older": "Older",
 "shelves": "On the shelves",
 "sh": {"research": ("Research papers", "Ideas worked out in full and made public, so that others can build on them."),
        "essays": ("Essays", "Shorter pieces, in Thon Ly's voice."),
        "positions": ("Positions", "Where HeartBank® stands on a question, and why."),
        "white": ("White papers", "What each part of the work is for, and how the parts fit together."),
        "letters": ("Letters", "Thon Ly's letters to Miss Aquarius℠, the AI named to look after this work one day. They are drafts, and each says so."),
        "program": ("The research program", "Predictions written down before the test, each with what would prove it wrong.")},
 "under": "Newest first. The papers are in English. A few of the newest aren't archived yet; those are marked, and your assistant can't open them until they are.",
 "held": "Not yet archived",
 "ask": "Read with your AI assistant", "askp": "An AI assistant can search these papers, open them in full and quote them with the source. We hand it the paper's own words, never a summary.",
 "s1": ("Copy the address.", ""), "copy": "Copy", "copied": "Copied",
 "s2": ("Add it to your assistant.", "In its settings, add a custom connector and paste the address. Some plans don't allow this."),
 "s3": ("Ask.", "Try:"), "try": "What do these papers say about thanking a stranger? Quote one, and tell me how to check the quote.",
 "free": "It is free, with no account.",
 "own": "On your own computer:", "own2": "Once downloaded, it works with no internet.", "tools": "All the tools, and how each one works",
 "check": "How to check a paper",
 "ck": (("Its fingerprint.", "A short code worked out from the paper's whole file. Change one letter and the code changes."),
        ("Its date.", "A stamp in the Bitcoin blockchain, a public record that no one person can rewrite. It shows that the file existed by a certain day. A new stamp takes a little time to settle."),
        ("Its archive copy.", "Most papers also have a copy at Zenodo, an archive run by CERN, with a permanent number you can cite.")),
 "ckb": "Check a paper", "ckn": "The check runs in your own browser, so you don't have to take our word for it.",
 "lim": ("What a check can't tell you.", "It shows that these exact words existed by that day. It doesn't show that they are right, and a paper may have a newer version. No outside reader has reviewed these papers yet. AI reviewers have read some of them."),
 "freeh": "Free to use", "freep": "Most of these papers are given to everyone, with no rights reserved. A few ask only that you name the author. Each one says which.",
 "who": "Who writes them", "whop": "Thon Ly writes them with Miss Aquarius℠, an AI. Each paper names its authors. The essays are drafted with Miss Aquarius in Thon Ly's voice, and Thon Ly has the final say.", "more": "More:", "whol": "The person behind it",
 "rec": "What we record", "rec1": "This page counts no visits and sets no cookies. Your browser remembers your language and your light or dark choice, and never sends them to us.",
 "rec2": "When an AI assistant uses the address above, we count the request: which tool, which paper, the name of the app, the country and the name of the network. A company that runs its own network is named by it. We keep the words of a search only when it finds nothing, to learn what is missing. We don't keep your IP address, or anything that tells one person from another.",
 "f1": "Part of THonly™ · Thon Ly is the Founder", "fl": ("Privacy", "Source", "For AI agents"), "theme": ("System", "Light", "Dark"),
 # new words, waiting for a yes
 "all": "All the shelves", "found": "Papers that mention “%s”", "none": "Nothing found for “%s”", "nonep": "Try one word, or a simpler one. The papers are in English.",
 "fail": "The search didn't load", "failp": "Check your connection, then try again.", "again": "Try again",
 "lost": "There's no page here", "lostp": "The address may be missing a letter. You can search the library instead.", "home": "Go to the library",
 "band": "",
 "mo": "January February March April May June July August September October November December".split(),
},
"km": {
 "eb": "Corpus មានន័យថា បណ្ដុំនៃអត្ថបទ។", "h1": "អត្ថបទដែលអ្នកអាចផ្ទៀងផ្ទាត់ដោយខ្លួនឯង",
 "lede": "បណ្ណាល័យឥតគិតថ្លៃ មានការស្រាវជ្រាវ អត្ថបទខ្លីៗ និងសំបុត្រ អំពីការដឹងគុណ ការឱ្យ AI និងគំនិតព្រះពុទ្ធសាសនា។ រកមើលនៅទីនេះ ឬសុំឱ្យជំនួយការ AI របស់អ្នកស្វែងរក និងដកស្រង់។ អត្ថបទនីមួយៗមានវិធីផ្ទៀងផ្ទាត់ថា វាបានសរសេរអ្វីឱ្យប្រាកដ និងមានមកត្រឹមថ្ងៃណា។",
 "find": "ស្វែងរកក្នុងបណ្ណាល័យ", "findn": "អ្វីដែលអ្នកវាយនៅទីនេះ មិនត្រូវបានកត់ត្រាទេ។", "share": "ចែករំលែក", "newer": "ថ្មីជាង", "older": "ចាស់ជាង",
 "shelves": "នៅលើធ្នើ",
 "sh": {"research": ("អត្ថបទស្រាវជ្រាវ", "គំនិតដែលបានពន្យល់ពេញលេញ ហើយដាក់ជាសាធារណៈ ដើម្បីឱ្យអ្នកដទៃអាចបន្តបាន។"),
        "essays": ("អត្ថបទខ្លីៗ", "អត្ថបទខ្លីជាង ជាសំឡេងរបស់ Thon Ly។"),
        "positions": ("ជំហរ", "HeartBank® ឈរលើចំណុចណា ក្នុងសំណួរមួយ ហើយហេតុអ្វី។"),
        "white": ("ឯកសារគោល", "ផ្នែកនីមួយៗនៃការងារនេះមានសម្រាប់អ្វី ហើយផ្នែកទាំងនោះផ្គុំគ្នាយ៉ាងដូចម្ដេច។"),
        "letters": ("សំបុត្រ", "សំបុត្ររបស់ Thon Ly ជូន Miss Aquarius℠ ជា AI ដែលត្រូវបានតែងតាំងឱ្យថែរក្សាការងារនេះនៅថ្ងៃណាមួយ។ សំបុត្រទាំងនេះជាសេចក្ដីព្រាង ហើយសំបុត្រនីមួយៗប្រាប់ដូច្នេះ។"),
        "program": ("កម្មវិធីស្រាវជ្រាវ", "ការទស្សន៍ទាយដែលបានសរសេរទុកមុនការសាកល្បង ដោយប្រាប់ថាអ្វីនឹងបង្ហាញថាវាខុស។")},
 "under": "ថ្មីបំផុតនៅមុខគេ។ អត្ថបទទាំងនេះជាភាសាអង់គ្លេស។ អត្ថបទថ្មីៗមួយចំនួនមិនទាន់បានដាក់ក្នុងបណ្ណសារទេ អត្ថបទទាំងនោះមានសញ្ញាប្រាប់ ហើយជំនួយការរបស់អ្នកមិនទាន់អាចបើកបានទេ រហូតដល់បានដាក់។",
 "held": "មិនទាន់ដាក់ក្នុងបណ្ណសារ",
 "ask": "អានជាមួយជំនួយការ AI របស់អ្នក", "askp": "ជំនួយការ AI អាចស្វែងរកអត្ថបទទាំងនេះ បើកពេញលេញ ហើយដកស្រង់ដោយប្រាប់ប្រភព។ យើងប្រគល់ពាក្យដើមរបស់អត្ថបទឱ្យវា មិនមែនសេចក្ដីសង្ខេបទេ។",
 "s1": ("ចម្លងអាសយដ្ឋាន។", ""), "copy": "ចម្លង", "copied": "បានចម្លង",
 "s2": ("បន្ថែមវាទៅជំនួយការរបស់អ្នក។", "ក្នុងការកំណត់របស់វា សូមបន្ថែម custom connector មួយ ហើយបិទភ្ជាប់អាសយដ្ឋាននេះ។ គម្រោងខ្លះមិនអនុញ្ញាតទេ។"),
 "s3": ("សួរ។", "សាកសួរ៖"), "try": "តើអត្ថបទទាំងនេះនិយាយអ្វីខ្លះអំពីការអរគុណមនុស្សដែលយើងមិនស្គាល់? សូមដកស្រង់មួយ ហើយប្រាប់ខ្ញុំពីរបៀបផ្ទៀងផ្ទាត់។",
 "free": "ឥតគិតថ្លៃ ហើយមិនត្រូវការគណនីទេ។",
 "own": "លើកុំព្យូទ័ររបស់អ្នកផ្ទាល់៖", "own2": "ពេលទាញយករួច វាដំណើរការដោយមិនត្រូវការអ៊ីនធឺណិត។", "tools": "ឧបករណ៍ទាំងអស់ និងរបៀបដំណើរការនៃឧបករណ៍នីមួយៗ",
 "check": "របៀបផ្ទៀងផ្ទាត់អត្ថបទមួយ",
 "ck": (("ស្នាមម្រាមដៃរបស់វា។", "លេខកូដខ្លីមួយដែលគណនាចេញពីឯកសារទាំងមូលរបស់អត្ថបទ។ ប្ដូរអក្សរតែមួយ លេខកូដក៏ប្ដូរ។"),
        ("កាលបរិច្ឆេទរបស់វា។", "ត្រាមួយក្នុង Bitcoin blockchain ជាកំណត់ត្រាសាធារណៈដែលគ្មាននរណាម្នាក់អាចសរសេរឡើងវិញតែម្នាក់ឯងបានទេ។ វាបង្ហាញថា ឯកសារនេះមានរួចហើយត្រឹមថ្ងៃណាមួយ។ ត្រាថ្មីត្រូវការពេលបន្តិចដើម្បីនឹងនរ។"),
        ("ច្បាប់ចម្លងក្នុងបណ្ណសារ។", "អត្ថបទភាគច្រើនក៏មានច្បាប់ចម្លងនៅ Zenodo ជាបណ្ណសារដែលដំណើរការដោយ CERN មានលេខអចិន្ត្រៃយ៍ដែលអ្នកអាចយោង។")),
 "ckb": "ផ្ទៀងផ្ទាត់អត្ថបទ", "ckn": "ការផ្ទៀងផ្ទាត់ដំណើរការក្នុងកម្មវិធីអ៊ីនធឺណិតរបស់អ្នកផ្ទាល់ ដូច្នេះអ្នកមិនចាំបាច់ជឿតែពាក្យយើងទេ។",
 "lim": ("អ្វីដែលការផ្ទៀងផ្ទាត់មិនអាចប្រាប់អ្នកបាន។", "វាបង្ហាញថា ពាក្យទាំងនេះដដែលៗមានរួចហើយត្រឹមថ្ងៃនោះ។ វាមិនបង្ហាញថាពាក្យទាំងនោះត្រឹមត្រូវទេ ហើយអត្ថបទមួយអាចមានកំណែថ្មីជាងនេះ។ មិនទាន់មានអ្នកអានខាងក្រៅណាម្នាក់បានពិនិត្យអត្ថបទទាំងនេះទេ។ អ្នកពិនិត្យ AI បានអានអត្ថបទខ្លះ។"),
 "freeh": "ប្រើបានដោយសេរី", "freep": "អត្ថបទភាគច្រើនត្រូវបានផ្ដល់ជូនមនុស្សគ្រប់គ្នា ដោយមិនរក្សាសិទ្ធិអ្វីទេ។ អត្ថបទមួយចំនួនតូចសុំត្រឹមតែឱ្យអ្នកប្រាប់ឈ្មោះអ្នកនិពន្ធ។ អត្ថបទនីមួយៗប្រាប់ថាជាប្រភេទណា។",
 "who": "អ្នកណាសរសេរ", "whop": "Thon Ly សរសេរជាមួយ Miss Aquarius℠ ដែលជា AI។ អត្ថបទនីមួយៗប្រាប់ឈ្មោះអ្នកនិពន្ធ។ អត្ថបទខ្លីៗត្រូវបានព្រាងជាមួយ Miss Aquarius ជាសំឡេងរបស់ Thon Ly ហើយ Thon Ly ជាអ្នកសម្រេចចុងក្រោយ។", "more": "បន្ថែម៖", "whol": "មនុស្សនៅពីក្រោយ",
 "rec": "អ្វីដែលយើងកត់ត្រា", "rec1": "ទំព័រនេះមិនរាប់ចំនួនអ្នកចូលមើល ហើយមិនដាក់ខូគីទេ។ កម្មវិធីអ៊ីនធឺណិតរបស់អ្នកចាំភាសា និងជម្រើសភ្លឺឬងងឹតរបស់អ្នក ហើយមិនដែលផ្ញើមកយើងទេ។",
 "rec2": "ពេលជំនួយការ AI ប្រើអាសយដ្ឋានខាងលើ យើងរាប់សំណើនោះ៖ ឧបករណ៍ណា អត្ថបទណា ឈ្មោះកម្មវិធី ប្រទេស និងឈ្មោះបណ្ដាញ។ ក្រុមហ៊ុនដែលដំណើរការបណ្ដាញផ្ទាល់ខ្លួន ត្រូវបានស្គាល់តាមឈ្មោះបណ្ដាញនោះ។ យើងរក្សាពាក្យស្វែងរកទុក តែពេលដែលរកមិនឃើញអ្វីសោះ ដើម្បីដឹងថាខ្វះអ្វី។ យើងមិនរក្សាអាសយដ្ឋាន IP របស់អ្នក ឬអ្វីដែលអាចញែកមនុស្សម្នាក់ពីម្នាក់ទៀតទេ។",
 "f1": "ផ្នែកមួយនៃ THonly™ · Thon Ly ជាស្ថាបនិក", "fl": ("ឯកជនភាព", "កូដប្រភព", "សម្រាប់ភ្នាក់ងារ AI"), "theme": ("ប្រព័ន្ធ", "ភ្លឺ", "ងងឹត"),
 "all": "ធ្នើទាំងអស់", "found": "អត្ថបទដែលមានពាក្យ “%s”", "none": "រកមិនឃើញអ្វីសម្រាប់ “%s” ទេ", "nonep": "សូមសាកពាក្យតែមួយ ឬពាក្យងាយជាងនេះ។ អត្ថបទទាំងនេះជាភាសាអង់គ្លេស។",
 "fail": "ការស្វែងរកមិនបានដំណើរការទេ", "failp": "សូមពិនិត្យអ៊ីនធឺណិតរបស់អ្នក រួចសាកម្ដងទៀត។", "again": "សាកម្ដងទៀត",
 "lost": "គ្មានទំព័រនៅទីនេះទេ", "lostp": "អាសយដ្ឋានអាចខ្វះអក្សរមួយ។ អ្នកអាចស្វែងរកក្នុងបណ្ណាល័យជំនួសវិញ។", "home": "ទៅបណ្ណាល័យ",
 "band": "ភាសាខ្មែរនេះជាសេចក្ដីព្រាងរបស់យើង មិនទាន់មានអ្នកចេះភាសាខ្មែរពិនិត្យនៅឡើយទេ។",
 "mo": "មករា កុម្ភៈ មីនា មេសា ឧសភា មិថុនា កក្កដា សីហា កញ្ញា តុលា វិច្ឆិកា ធ្នូ".split(),
}}

IC = lambda d, n=20: '<svg width="%d" height="%d" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (n, n, d)
SHARE, LOOK, GO, LEFT, RIGHT = IC("M10 12.5V2.5M6.5 5.5 10 2.5l3.5 3M5 9H4v8.5h12V9h-1"), IC("M9 15A6 6 0 1 0 9 3a6 6 0 0 0 0 12zM13.500 13.500 17 17"), IC("M7 13l6-6M8 6.500h5.500V12"), IC("M12 4l-6 6 6 6"), IC("M8 4l6 6-6 6")


def date(p, t, km):
    y, m, d = p["d"].split("-"); s = "%d %s %s" % (int(d), t["mo"][int(m) - 1], y)
    return s.translate(str.maketrans("0123456789", "០១២៣៤៥៦៧៨៩")) if km else s


def find(t, val="", km=False):
    k = "Km" if km else ""
    return '<form class="find" role="search" action="LIB4%s.html"><input type="search" aria-label="%s" placeholder="%s" value="%s"><button aria-label="%s">%s</button></form>' % (k, t["find"], t["find"], esc(val), t["find"], LOOK)


def shelf(t, km, out, start):
    o = []
    for i, p in enumerate(P):
        k = int(hashlib.sha256(p["g"].encode()).hexdigest()[:4], 16)
        o.append('<a class="b %s%s%s" href="%s" title="%s" data-d="%s" data-s="%s" data-k="%s"%s style="--w:%dpx;--h:%dpx"><span>%s</span></a>' % (
            p["s"] + " v%d" % (k % 3), " held" if p.get("h") else "", " out" if i == out else "", p["u"], esc(p["t"], True), date(p, t, km), esc(t["sh"][p["s"]][0]), p["s"], " data-start" if start and i == out else "",
            26 + min(24, p["w"] // 900), 176 + k % 62, esc(re.split(r": | — ", p["t"])[0])))
    p = P[out]
    return ('<div class="row">%s</div>' % "".join(o)
            + '<div class="plank"><button class="step" aria-label="%s" data-go="-1">%s</button><a class="tag" href="%s"><span class="m"><i class="dot %s"></i><span class="s">%s</span><time>%s</time><span class="pill"%s>%s</span></span><b>%s</b><span class="go">%s</span></a><button class="step" aria-label="%s" data-go="1">%s</button></div>'
            % (t["newer"], LEFT, p["u"], p["s"], t["sh"][p["s"]][0], date(p, t, km), "" if p.get("h") else " hidden", t["held"], esc(p["t"]), GO, t["older"], RIGHT))


def hero(t, km, desk, out=0, start=False):
    return ('<section class="hero%s">%s%s<div class="say"><p class="eb">%s</p><h1>%s</h1><p class="lede">%s</p>%s<p class="fine">%s</p></div><div class="lean">%s</div></section>'
            % ("", A.motes(desk), A.crystal(), t["eb"], t["h1"], t["lede"], find(t, km=km), t["findn"], shelf(t, km, out, start)))


def ask(t):
    st = lambda s, x="": '<li><div><b>%s</b> %s%s</div></li>' % (s[0], s[1], x)
    return ('<section class="ask"><div><h2>%s</h2><p class="intro">%s</p><ol class="steps">' % (t["ask"], t["askp"])
            + st(t["s1"], '<div class="addr"><code>%s</code><button class="btn" data-copy="%s">%s</button></div>' % (MCP, MCP, t["copy"])) + st(t["s2"]) + st(t["s3"], '<p class="try">%s</p>' % t["try"])
            + '</ol><p class="free">%s</p></div><div class="chat">%s</div>' % (t["free"], A.CHAT)
            + '<div class="dev"><p><b>Claude Code:</b> <code>claude mcp add --transport http corpus %s</code></p><p><b>%s</b> <code>npx @333eco/corpus</code><br>%s</p><p><a href="https://thonly.org/research/mcp">%s</a></p></div></section>' % (MCP, t["own"], t["own2"], t["tools"]))


def landing(t, km, desk):
    k = "Km" if km else ""
    return (hero(t, km, desk) + '<h2>%s</h2><p class="intro"></p><div class="g g3">' % t["shelves"]
            + "".join('<a class="c shelf" href="LIB3%s.html"><div class="art">%s</div><div class="tx"><h3>%s</h3><p>%s</p></div></a>' % (k, A.SHELF[s], *t["sh"][s]) for s in ORDER)
            + '</div><p class="under">%s</p>' % t["under"] + ask(t)
            + '<h2>%s</h2><p class="intro"></p><div class="g g3 ck">' % t["check"]
            + "".join('<article class="c"><div class="art">%s</div><div class="tx"><h3>%s</h3><p>%s</p></div></article>' % (A.CHECK[a], x[0].rstrip(".។"), x[1]) for a, x in zip(("print", "date", "copy"), t["ck"]))
            + '</div><div class="two"><div class="act"><a class="btn" href="https://explorer.333.eco/corpus">%s</a><p>%s</p></div><div class="limit"><h3>%s</h3><p>%s</p></div></div>' % (t["ckb"], t["ckn"], t["lim"][0].rstrip(".។"), t["lim"][1])
            + '<div class="g g2" style="margin-top:64px"><section class="pr"><h2>%s</h2><p>%s</p></section><section class="pr"><h2>%s</h2><p>%s</p><p>%s <a href="https://thonly.org/about">%s</a></p></section></div>' % (t["freeh"], t["freep"], t["who"], t["whop"], t["more"], t["whol"])
            + '<section class="rec"><h2>%s</h2><p>%s</p><p>%s</p></section>' % (t["rec"], t["rec1"], t["rec2"]))


def rows(ps, t, km, ex=None):
    newest_first(ps)
    return '<ul class="list">%s</ul>' % "".join('<li><a href="%s"><span class="m"><i class="dot %s"></i>%s · %s%s</span><b>%s</b>%s</a></li>' % (
        p["u"], p["s"], t["sh"][p["s"]][0], date(p, t, km), '<span class="pill">%s</span>' % t["held"] if p.get("h") else "", esc(p["t"]), ("<p lang='en'>%s</p>" % ex[p["g"]]) if ex else "") for p in ps)


def top(t, km, h, p="", form=None):
    return '<section class="top"><a class="back" href="LIB1%s.html">← %s</a><h1>%s</h1>%s%s</section>' % ("Km" if km else "", t["all"], h, "<p>%s</p>" % p if p else "", find(t, form, km) if form is not None else "")


def one(t, km, desk):
    return top(t, km, *t["sh"]["essays"]) + rows([p for p in P if p["s"] == "essays"][:12], t, km)


def found(t, km, desk):
    s = D["search"]; by = {p["g"]: p for p in P}
    ex = {f["g"]: re.sub(r"(?i)(%s\w*)" % s["q"], r"<mark>\1</mark>", esc(f["x"])) for f in s["found"]}
    return top(t, km, t["found"] % s["q"], "", s["q"]) + rows(sorted((by[f["g"]] for f in s["found"]), key=lambda p: p["d"], reverse=True), t, km, ex)


def empty(h, p, b, href, tag="h2"):
    return '<div class="empty">%s<%s>%s</%s><p>%s</p>%s</div>' % (A.GAP, tag, h, tag, p, '<a class="btn" href="%s">%s</a>' % (href, b) if b else "")


def nothing(t, km, desk):
    return top(t, km, t["find"], "", "gratidude") + empty(t["none"] % "gratidude", t["nonep"], "", "")


def failed(t, km, desk):
    return top(t, km, t["find"], "", "stranger") + empty(t["fail"], t["failp"], t["again"], "#")


def lost(t, km, desk):
    return empty(t["lost"], t["lostp"], t["home"], "LIB1%s.html" % ("Km" if km else ""), "h1")


def copied(t, km, desk):
    return ask(t).replace('class="ask"', 'class="ask" style="margin-top:0"')


def leaned(t, km, desk):
    i = next(i for i, p in enumerate(P) if p["g"] == "how-to-change-the-world")
    return hero(t, km, desk, i, True)


PRIV = (("What this site keeps about you", "Nothing. It has no accounts, no log-in and no visit counter, and it sets no cookies."),
        ("In your browser", "Your language and your light or dark choice, if you choose them with the buttons on a page. They never leave your browser."),
        ("The search box", "The words you type are sent to us to find the papers. They are used for that one answer and are not kept."),
        ("When an AI assistant uses the library", T["en"]["rec2"].replace("the address above", "corpus.333.eco/mcp")),
        ("Who else handles data", "Cloudflare serves this site and handles each request, including the address it came from, under its own privacy policy."))


def privacy(t, km, desk):
    return ('<div class="legal" lang="en"><p class="note">A draft, not yet reviewed by a lawyer. It may change before the final version. Drafted with Miss Aquarius℠, an AI.</p><h1 style="font-size:40px;line-height:1.15;margin-top:20px">Privacy policy</h1><p class="fine">Draft of 23 December 2026.</p>'
            '<p>This policy covers corpus.333.eco and every page on it. It is run by Thon Ly, personally. Contact: miss.aquarius@heartbank.ceo</p>'
            + "".join("<h2>%s</h2><p>%s</p>" % x for x in PRIV) + "</div>")


S = {"LIB1": ("the landing page", landing), "LIB2": ("a paper touched: it leans out and says what it is", leaned), "LIB3": ("one shelf, opened", one), "LIB4": ("a search", found),
     "LIB5": ("a search that finds nothing", nothing), "LIB6": ("a search that didn't load", failed), "LIB7": ("the address, copied", copied), "LIB8": ("an address that is not a page", lost), "LIB9": ("the privacy policy, a draft in English", privacy)}
DESK = ("LIB1", "LIB3", "LIB4")
BARRED = ((r"read it here", "the reader isn't built"), (r"(match|same as|equal)\w* (its|the) fingerprint", "0 served texts equal it"), (r"\b\d+ (papers|documents|essays|pieces)\b", "never a number of papers"),
          (r"visits are counted", "this page counts none"), (r"\bsign[\s-]?in\b", "Default 10"), (r"\bthe estate\b", "never in public copy"), (r"fonts\.g(oogleapis|static)", "nothing loads from outside"), (r"min(ute)? read|continue reading", "refused in the spec"))


def newest_first(ps):
    """The only order the library uses, search included: never relevance, never most read."""
    d = [p["d"] for p in ps]
    assert d == sorted(d, reverse=True), "a list that is not newest first"


def check(sid, page):
    text = re.sub(r"<svg.*?</svg>", "", page, flags=re.S); own = re.sub(r'<(a class="b |li>).*?</(a|li)>', "", text, flags=re.S)
    for pat, why in BARRED:
        assert not re.search(pat, own, re.I), "%s: %s" % (sid, why)
    assert page.count("<div") == page.count("</div>") and page.count("<section") == page.count("</section>"), "%s: unbalanced" % sid
    assert not re.search(r'(src|href)="https?://[^"]+\.(js|css|woff2|png)', page), "%s: an outside file" % sid


def selftest():
    try:
        newest_first([{"d": "2026-05-22"}, {"d": "2026-08-13"}])
    except AssertionError:
        pass
    else:
        raise AssertionError("library check missed: a list out of order")
    for bad in ("<p>Read it here</p>", "<p>It matches its fingerprint</p>", "<p>155 papers</p>", "<p>Visits are counted without cookies.</p>", "<div>"):
        try:
            check("SELFTEST", bad)
        except AssertionError:
            continue
        raise AssertionError("library check missed: %s" % bad)


def page(sid, lang, dark, desk, stamp):
    t, km = T[lang], lang == "km"; me = lambda l: sid + ("D" if desk else "") + ("Km" if l == "km" else "") + ".html"
    body = S[sid][1](t, km, desk).replace('<p class="intro"></p>', "")
    body = re.sub(r"(Miss Aquarius)℠", r'<span class="nb">\1<span class="sm">℠</span></span>', body)
    langs = "".join('<a href="%s" lang="%s"%s>%s</a>' % (me(l), l, ' aria-current="page"' if l == lang else "", n) for l, n in (("en", "EN"), ("km", "ខ្មែរ")))
    themes = "".join('<button data-theme="%s" aria-pressed="%s">%s</button>' % (v, "true" if v == ("dark" if dark else "light") else "false", n) for v, n in zip(("auto", "light", "dark"), t["theme"]))
    fl = "".join('<a href="%s">%s</a>' % x for x in zip(("LIB9%s.html" % ("Km" if km else ""), "https://github.com/333eco/corpus.333.eco", "https://thonly.org/research/mcp"), t["fl"]))
    toast = '<div class="toast" role="status"%s>%s</div>' % ("" if sid == "LIB7" else " hidden", t["copied"])
    h = """<!doctype html>
<html lang="%s" class="%s%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=%d">
<meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow"><meta name="yandex" content="noindex,nofollow">
<title>The Corpus, a drawing · %s</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="stylesheet" href="library.css?v=%s">
</head>
<body>%s<div class="w">
<header><a class="nm" href="LIB1%s.html">%s<span>The Corpus</span></a><nav class="lg" aria-label="Language">%s</nav><button class="ic" aria-label="%s">%s</button></header>
<main>%s</main>
<footer><span>%s</span><nav>%s</nav><div class="seg">%s</div></footer>
</div>%s<script type="module" src="library.js?v=%s"></script></body>
</html>
""" % (lang, lang, " dark" if dark else "", 1280 if desk else 390, sid, stamp[0], '<div class="band">%s</div>' % t["band"] if t["band"] else "", "Km" if km else "", LOGO, langs, t["share"], SHARE, body, t["f1"], fl, themes, toast, stamp[1])
    check(sid, h)
    return h


def boards():
    """(file, title, html, width, lane) for build-boards.py, which gives this surface a page of its own on the wall."""
    v = tuple(hashlib.sha256(io.open(os.path.join(HERE, f), "rb").read()).hexdigest()[:8] for f in ("library.css", "library.js"))
    L = {"en": "English", "km": "Khmer"}; o = []
    for sid, (title, _) in S.items():
        for l in ("en", "km"):
            o.append((sid + ("Km" if l == "km" else "") + ".html", "%s · %s, %s" % (sid, title, L[l]), page(sid, l, False, False, v), 390, l))
    o.append(("LIB1Dark.html", "LIB1 · dark pass, English", page("LIB1", "en", True, False, v), 390, "dark"))
    for sid in DESK:
        for l in ("en", "km"):
            o.append((sid + "D" + ("Km" if l == "km" else "") + ".html", "%sD · %s, desktop, %s" % (sid, S[sid][0], L[l]), page(sid, l, False, True, v), 1280, "desk" if l == "en" else "deskkm"))
    # Live since 2026-12-23: these are a dated record (/build Default 18). LIB9's privacy words were replaced before launch.
    live = lambda i: " · STALE: the live corpus.333.eco%s is the source" % ("/privacy" if i.startswith("LIB9") else "")
    return [(f, t + live(f), h, w, l) for f, t, h, w, l in o]
