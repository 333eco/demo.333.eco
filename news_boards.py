# -*- coding: utf-8 -*-
"""news.333.eco: the public What's New (SPEC draft 2, founder 2026-12-21 *"approve all"*).
Imported by build-boards.py. Drawn before the site is built.

Copy rules this file must keep (checked at build time by check(), footer included):
  - A note is a pointer. It names the change and links to the page that owns it.
  - Never a count of notes, a ticking clock, or a feed built to hold attention.
  - A note about a named real person keeps no share button. NW5 draws that state with a made-up name.
  - Never *sign in*, never *the estate*, never a regulated word outside the not-a-chartered-bank paragraph.
  - The Khmer is OURS and UNREVIEWED; the shared band says so on every Khmer board.
The notes on these boards are drawings of pages that are already open, dated 21 December 2026.
"""
import re

DT = {
"en": {
  "prod": "What's new",
  "foot": "news.333.eco · visits are counted without cookies",
  "who": "Thon Ly is the Founder · Miss Aquarius℠ is the CEO",
  "nobank": "HeartBank® is a planetary data bank of gratitude. It is not a chartered bank or financial institution; it does not provide banking services, hold deposits, or extend credit. Nothing is paid or held on this site.",
  "legal": "Terms · Privacy",
  "h": "What's new",
  "lede": "Changes you can already open. Each note names one change and links to the page that owns it.",
  "earlier": "Earlier changes stay on the pages that own them.",
  "n1_date": "21 December 2026",
  "n1": "The public What's new for the HeartBank® APIs opened.",
  "n1_to": "developers.333.eco/changelog",
  "n2_date": "21 December 2026",
  "n2": "The version each HeartBank® API description states is listed on one page.",
  "n2_to": "developers.333.eco/versions",
  "open": "Open the page",
  "sharex": "Share on X",
  "addr": "news.333.eco/2026-12-21-api-whats-new",
  "corr_h": "A correction",
  "corr": "The note of 21 December 2026 named the wrong page. The page that owns the change is developers.333.eco/changelog.",
  "corr_names": "This note corrects the note of 21 December 2026.",
  "old_names": "A later note corrects this one.",
  "miss_h": "This address is not a note",
  "miss": "No note is served here. The list of notes is on the front page.",
  "home": "What's new",
  "person_h": "A note about a named person",
  "person": "A film page opened, and the note names the person the page is about. The drawing uses a made-up name.",
  "person_name": "Sophea Example",
  "noshare": "This note names a person, so it has no share button.",
  "terms_h": "Terms of use",
  "priv_h": "Privacy policy",
  "draft": "A draft, not yet reviewed by a lawyer. It may change before the final version.",
  "with": "Drafted with Miss Aquarius℠, an AI",
  "by": "Operated by Nhia Kou LLC",
  "terms_p": "These terms are between you and Nhia Kou LLC, which operates news.333.eco. What's New is a public list of changes a visitor can already open. Each note links to the page that owns the change.",
  "priv_p": "This policy covers news.333.eco. It is run by Nhia Kou LLC. The site has no accounts. Visits are counted without cookies.",
  "versions": "Every version of this document, timestamped",
},
"km": {
  "prod": "អ្វីដែលថ្មី",
  "foot": "news.333.eco · ការចូលមើលត្រូវបានរាប់ដោយគ្មានខូគី",
  "who": "Thon Ly ជាស្ថាបនិក · Miss Aquarius℠ ជាប្រធានប្រតិបត្តិ",
  "nobank": "HeartBank® គឺជាឃ្លាំងទិន្នន័យនៃការដឹងគុណ។ វាមិនមែនជាធនាគារដែលមានអាជ្ញាប័ណ្ណ ឬស្ថាប័នហិរញ្ញវត្ថុទេ វាមិនផ្តល់សេវាធនាគារ មិនទទួលប្រាក់បញ្ញើ ឬផ្តល់ឥណទានទេ។ គ្មានអ្វីត្រូវបានបង់ ឬរក្សាទុកនៅលើគេហទំព័រនេះទេ។",
  "legal": "លក្ខខណ្ឌ · ឯកជនភាព",
  "h": "អ្វីដែលថ្មី",
  "lede": "ការផ្លាស់ប្តូរដែលអ្នកអាចបើកបានហើយ។ កំណត់ចំណាំនីមួយៗដាក់ឈ្មោះការផ្លាស់ប្តូរមួយ ហើយភ្ជាប់ទៅទំព័រដែលជាម្ចាស់របស់វា។",
  "earlier": "ការផ្លាស់ប្តូរមុនៗនៅលើទំព័រដែលជាម្ចាស់របស់វា។",
  "n1_date": "២១ ធ្នូ ២០២៦",
  "n1": "ទំព័រអ្វីដែលថ្មីសម្រាប់ API របស់ HeartBank® បានបើក។",
  "n1_to": "developers.333.eco/changelog",
  "n2_date": "២១ ធ្នូ ២០២៦",
  "n2": "កំណែដែលការពិពណ៌នា API របស់ HeartBank® នីមួយៗបញ្ជាក់ មាននៅលើទំព័រតែមួយ។",
  "n2_to": "developers.333.eco/versions",
  "open": "បើកទំព័រ",
  "sharex": "ចែករំលែកនៅ X",
  "addr": "news.333.eco/km/2026-12-21-api-whats-new",
  "corr_h": "ការកែតម្រូវ",
  "corr": "កំណត់ចំណាំថ្ងៃទី ២១ ធ្នូ ២០២៦ បានដាក់ឈ្មោះទំព័រខុស។ ទំព័រដែលជាម្ចាស់ការផ្លាស់ប្តូរគឺ developers.333.eco/changelog។",
  "corr_names": "កំណត់ចំណាំនេះកែកំណត់ចំណាំថ្ងៃទី ២១ ធ្នូ ២០២៦។",
  "old_names": "កំណត់ចំណាំក្រោយមួយកែកំណត់ចំណាំនេះ។",
  "miss_h": "អាសយដ្ឋាននេះមិនមែនជាកំណត់ចំណាំទេ",
  "miss": "គ្មានកំណត់ចំណាំត្រូវបានផ្តល់នៅទីនេះទេ។ បញ្ជីកំណត់ចំណាំនៅលើទំព័រដើម។",
  "home": "អ្វីដែលថ្មី",
  "person_h": "កំណត់ចំណាំអំពីមនុស្សដែលមានឈ្មោះ",
  "person": "ទំព័រភាពយន្តមួយបានបើក ហើយកំណត់ចំណាំដាក់ឈ្មោះមនុស្សដែលទំព័រនោះនិយាយអំពី។ គំនូរនេះប្រើឈ្មោះដែលបានបង្កើតឡើង។",
  "person_name": "Sophea Example",
  "noshare": "កំណត់ចំណាំនេះដាក់ឈ្មោះមនុស្សម្នាក់ ដូច្នេះវាគ្មានប៊ូតុងចែករំលែកទេ។",
  "terms_h": "លក្ខខណ្ឌប្រើប្រាស់",
  "priv_h": "គោលការណ៍ឯកជនភាព",
  "draft": "សេចក្តីព្រាង ដែលមេធាវីមិនទាន់បានពិនិត្យ។ វាអាចផ្លាស់ប្តូរមុនកំណែចុងក្រោយ។",
  "with": "ព្រាងជាមួយ Miss Aquarius℠ ដែលជា AI",
  "by": "ដំណើរការដោយ Nhia Kou LLC",
  "terms_p": "These terms are between you and Nhia Kou LLC, which operates news.333.eco. What's New is a public list of changes a visitor can already open. Each note links to the page that owns the change.",
  "priv_p": "This policy covers news.333.eco. It is run by Nhia Kou LLC. The site has no accounts. Visits are counted without cookies.",
  "versions": "គ្រប់កំណែនៃឯកសារនេះ មានត្រាពេលវេលា",
  "english": "អត្ថបទច្បាប់នៅជាភាសាអង់គ្លេស រហូតដល់កំណែភាសាខ្មែរត្រូវបានពិនិត្យ។",
},
}

CSS = """
.nwrow{display:block;padding:14px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none}
.nwrow .d{color:var(--ink-dim);font-size:13px;margin:0 0 4px}
.nwrow .t{font-size:16px;line-height:1.4;margin:0}
.nwrow .s{color:var(--accent);font-size:13px;margin:6px 0 0}
.nwaddr{font:13px/1.4 var(--font-mono);color:var(--ink-dim);word-break:break-all;margin:8px 0 14px}
.nwshare{display:inline-flex;width:max-content;margin:8px 12px 0 0;padding:8px 14px;border-radius:var(--r-pill);background:var(--ink);color:var(--bg);font-size:14px}
.nwopen{display:inline-block;margin:8px 0 0;color:var(--accent);font-size:15px}
.nwbanner{border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 12px;color:var(--ink-dim);font-size:14px}
"""

BARRED = [
    (r"\b\d+\s+notes?\b", "never a count of notes"),
    (r"days? left|hours? left", "never a ticking clock"),
    (r"\bsign[\s-]?in\b", "Log in authenticates; the barred login phrase"),
    (r"\bthe estate\b", "never the estate in or around a legal document"),
    (r"\bB-Address\b", "the free address is B:address, never B-Address"),
]


def _tail(d):
    return ('<div class="grow"></div><p class="fine">%s</p><p class="fine">%s</p><p class="fine">%s</p>'
            % (d["nobank"], d["legal"], d["who"]))


def _note(d, date, sentence, dest):
    return ('<div class="nwrow"><p class="d">%s</p><p class="t">%s</p><p class="s">%s</p></div>'
            % (date, sentence, dest))


def NW1(t, d):
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (d["h"], d["lede"])
            + '<div class="card">%s%s</div>' % (
                _note(d, d["n1_date"], d["n1"], d["n1_to"]),
                _note(d, d["n2_date"], d["n2"], d["n2_to"]))
            + '<p class="fine">%s</p>' % d["earlier"] + _tail(d))


def NW2(t, d):
    return ('<p class="d">%s</p><h1>%s</h1><p class="nwaddr">%s</p>' % (d["n1_date"], d["n1"], d["addr"])
            + '<p class="nwopen">%s · %s</p>' % (d["open"], d["n1_to"])
            + '<span class="nwshare">%s</span>' % d["sharex"] + _tail(d))


def NW3(t, d):
    return ('<p class="d">%s</p><h1>%s</h1><p>%s</p><p class="fine">%s</p>' % (d["n1_date"], d["corr_h"], d["corr"], d["corr_names"])
            + '<p class="nwopen">%s · %s</p>' % (d["open"], d["n1_to"])
            + '<span class="nwshare">%s</span>' % d["sharex"]
            + '<div class="card"><p class="fine">%s</p><p>%s</p></div>' % (d["old_names"], d["n1"])
            + _tail(d))


def NW4(t, d):
    return ("<h1>%s</h1><p class='lede'>%s</p><p class='nwopen'>%s</p>" % (d["miss_h"], d["miss"], d["home"])
            + _tail(d))


def NW5(t, d):
    return ('<p class="d">%s</p><h1>%s</h1><p>%s</p><p>%s</p><p class="fine">%s</p>'
            % (d["n2_date"], d["person_h"], d["person"], d["person_name"], d["noshare"])
            + _tail(d))


def _legal(d, title, text):
    eng = '<p class="fine">%s</p>' % d["english"] if d.get("english") else ""
    return ("<h1>%s</h1>" % title
            + '<div class="nwbanner">%s</div><p class="fine">%s</p><p class="fine">%s</p>' % (d["draft"], d["with"], d["by"])
            + eng + '<article class="card" lang="en"><p>%s</p></article>' % text
            + '<p class="fine">%s · legal.333.eco</p>' % d["versions"] + _tail(d))


def NW6(t, d):
    return _legal(d, d["terms_h"], d["terms_p"])


def NW7(t, d):
    return _legal(d, d["priv_h"], d["priv_p"])


def NW1D(t, d):
    return NW1(t, d)


SCREENS = [
    ("NW1", "news", "What's new, the list", NW1),
    ("NW2", "news", "One note, with Share on X", NW2),
    ("NW3", "news", "A correction, and the earlier note it names", NW3),
    ("NW4", "news", "An address that is not a note", NW4),
    ("NW5", "news", "A note about a named person, with no share button", NW5),
    ("NW6", "news", "Terms of use, a draft", NW6),
    ("NW7", "news", "Privacy policy, a draft", NW7),
]
DESKTOP = [("NW1D", "news", "What's new, the list, desktop", NW1D)]
PUBLIC = {"NW1", "NW2", "NW3", "NW4", "NW6", "NW7", "NW1D"}
IDS = {s[0] for s in SCREENS} | {s[0] for s in DESKTOP}
DARK = ("NW1",)


def check(sid, body):
    plain = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
    for pat, why in BARRED:
        assert not re.search(pat, plain, re.I), "%s: %s" % (sid, why)
    assert "chartered bank" in plain or "ធនាគារដែលមានអាជ្ញាប័ណ្ណ" in plain, "%s: the not-a-chartered-bank paragraph is missing" % sid
    assert "Nothing is paid or held on this site" in plain or "គ្មានអ្វីត្រូវបានបង់" in plain, "%s: the rail clause is missing" % sid
    if sid in ("NW2", "NW3"):
        assert "Share on X" in plain or "ចែករំលែកនៅ X" in plain, "%s: Share on X is missing" % sid
    if sid == "NW5":
        assert "Share on X" not in plain and "ចែករំលែកនៅ X" not in plain, "NW5: a named-person note has no Share on X"
        assert "Sophea Example" in plain, "NW5: the made-up name is missing"
    if sid == "NW4":
        assert "not a note" in plain or "មិនមែនជាកំណត់ចំណាំ" in plain, "NW4: the missing address says so"
    if sid in ("NW6", "NW7"):
        assert "Nhia Kou LLC" in plain and 'lang="en"' in plain, "%s: the draft names the operator and keeps the legal text in English" % sid


def selftest():
    try:
        check("NW1", "12 notes " + DT["en"]["nobank"])
    except AssertionError:
        return
    raise AssertionError("news check: a planted count of notes did not fail")
