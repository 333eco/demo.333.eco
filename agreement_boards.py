"""B-Agreement℠ (roadmap A616, /build phase 2, 2026-12-03): every state the build spec names, on the four surfaces a person walks.
The spec is private (agreement.333.eco SPEC.md §22); the public format is b-poh-statements v1.12 §3.4 and §9.6. Imported by
build-boards.py, which injects the shared helpers (the wordmark, the B-Emblem helper, the drawn person, the share icon, the QR stand-in).

Boards (prefix AG), in the order the two parties walk them:
  agreement.333.eco, the composer (UNBUILT: these boards are its design source):
    AG1 the front door · AG2 compose: who's agreeing (person to person) · AG2b a business party (#tag, the person who presses for it)
    · AG3 what each side gives · AG4 the details (open until, language, files by fingerprint) · AG5 the draft link out · AG5b the
    other party opens the draft (types only their own legal name) · AG6 the draft back, with what changed · AG7 ready (the whole text, the match code) · AG8 a side left empty (a thank instead) · AG9 money
    for money (refused, B-Promise) · AG10 two languages (which governs) · AG11 after the first press: the copies and the honest
    limit, once · AG12 the other party opens it · AG13 an edit is a new offer · AG14 accepted · AG15 lapsed · AG16 withdrawn
    before the second press · AG17 one person on both sides · AG18 ending it (both press) · AG19 ended · AG20 a notice · AG21
    "that wasn't me" · AG22 in person, by a live code · AG23 the evidence packet's plain page
  sign.333.eco/agreement, the press, AS BUILT (branch build/a616-m2-agreement-2026-12-03, 70bc60b):
    AG30 the press · AG31 the press with the match code (drawn ahead) · AG32 the age needed (production) · AG33 the sandbox's
    own age question (drawn ahead) · AG34 not 18 or older · AG35 pressed
  login.333.eco/age, AS BUILT (branch build/a616-band-2026-12-03, e62e324): AG40 the question · AG41 logged in without the
    passkey that presses (drawn ahead)
  explorer.333.eco/agreement, the B-Agreement tab beside B-Mail (unbuilt; its frame copied from the live site, 83d6f0d):
    AG50 empty · AG51 both pressed · AG52 every finding of the check · AG53 couldn't be checked just now · desktop AG50D · AG51D
One dark pass per surface: AG1 · AG30 · AG40 · AG51.

Words: COPIED holds words that exist in code, each cited beside it (Default 18); NEW holds ours. `python3 -c "import
agreement_boards as A; A.print_new()"` lists every NEW English line. The report rows of explorer are the public format's §9.6
table, word for word (capitalized at the start of a line). The Khmer of every line is OURS and UNREVIEWED; the shared band says
so on every Khmer board.

Copy rules this file must keep (checked at build time by check(), on the words AND the footer; selftest() plants a breach of each
first, and coverage() fails the build if a word is drawn on no board):
  - never contract, binding, enforceable, valid, verified, certified, registered, notary, blockchain, sign in, signature,
    kept, broken, breach; witness only inside the ruled public line; never a seal, ribbon or certificate;
  - the B-Emblem never in a board's body: the agreement, the press and the packet page carry no mark (only the site chrome does);
  - no count of agreements, no list of a person's agreements, no search; no link to an @name page but the gift door (#thank);
  - open-until is a date and time with its time zone said, never a countdown or a bar; a lapse is a stated fact;
  - every link that carries an agreement lands on agreement.333.eco/draft#, sign.333.eco/agreement# or explorer.333.eco/agreement#;
  - each drawn statement is a real b-agreement/v1 text (its counted blocks and characters checked), and the format's own
    example hashes to §3.4.3's value; the match code is a placeholder until its word list is chosen.
Links are drawn inert (a data-href on a span). The parties are the format's fictional ones (§3.4.3).
"""
import base64
import hashlib
import html
import re
import struct
import unicodedata

# injected by build-boards.py
heart = person = None
MARK = ""        # the HeartBank® wordmark (build-boards.mark)
SHARE = ""       # the share icon (build-boards.SHARE)
QR = None        # registry_boards._qr: a drawn stand-in, never a scannable code
EMBLEM = ""      # the vendored emblem path (brand.EMBLEM), so check() can refuse it in a body

# ── the parties (b-poh-statements §3.4.3's fictional ones) ────────────────────────────────────────────────────────────────────
ANA, BEN, CAFE = "B:7K3M-9XD2-QH4N", "@example", "#examplecafe"
P1 = "B:7K3M-9XD2-QH4N Ana Example"
P2 = "@example Ben Example"                  # person to person (C2C)
P2B = "#examplecafe Example Cafe Co., Ltd."  # a business (B2C, the format's own example)
REC = {"ana": "61,204", "ben": "61,377", "wd": "61,290", "end1": "64,018", "end2": "64,102", "note": "63,512"}

# ── the statements drawn (each checked against the format's rules in selftest) ───────────────────────────────────────────────
STMT_VECTOR = """b-agreement/v1
title: License to print one photograph
party: B:7K3M-9XD2-QH4N Ana Example
party: #examplecafe Example Cafe Co., Ltd.
signer: @example Ben Example
role: owner
open-until: 2027-01-15T12:00Z
language: en
salt: 00112233445566778899aabbccddeeff

party 1 gives, en (2 lines):
A non-exclusive license to print the photograph "Dawn on the river" (its
B-Origin record 48211) on the cafe's menus, for one year from the second press.

party 2 gives, en (1 line):
USD 120, paid by bank transfer within 7 days of the second press.

terms, en (0 lines):
"""
VECTOR_SHA = "40d0d240712672c7333082d061e760bd90051d92e749334648ef07dfa1a48a7d"   # b-poh-statements v1.12 §3.4.3
VECTOR_D = ("3f4972e9359ab0794bef47edc6d0860389cd9382251b21886618279806c779d6",
            "fc40f3c7ded70803ed639b0f376ac452c34a500fc002a24f9e903214b47fc6e3")
PHOTO_SHA = "fa7a8ddb15177a749bfaf6bd6d1dfb9ba4cc7432f63159795ea2f44c39f0d2fb"    # made up (a hash of a sentence, not of a photo)

STMT_C2C = """b-agreement/v1
title: License to print one photograph
party: B:7K3M-9XD2-QH4N Ana Example
party: @example Ben Example
open-until: 2027-01-15T12:00Z
language: en
salt: f2ae34d53dc92c794537a8bbbf13d2df
attachment: %s dawn-on-the-river.jpg

party 1 gives, en (2 lines):
A non-exclusive license to print the photograph "Dawn on the river" on the
menus of Ben's cafe, for one year from the second press.

party 2 gives, en (1 line):
USD 120, paid within 7 days of the second press.

terms, en (0 lines):
""" % PHOTO_SHA

STMT_NEW = STMT_C2C.replace("f2ae34d53dc92c794537a8bbbf13d2df", "6eb729ce995be2008f0b70ee53eca8c4").replace(
    "USD 120, paid within 7 days", "USD 100, paid within 7 days")      # Ben's change: new words, so a new offer

STMT_2L = """b-agreement/v1
title: License to print one photograph
party: B:7K3M-9XD2-QH4N Ana Example
party: @example Ben Example
open-until: 2027-01-15T12:00Z
language: en
language: km
governs: en
salt: b45149736aee80aed1d699695b1d919e

party 1 gives, en (2 lines):
A non-exclusive license to print the photograph "Dawn on the river" on the
menus of Ben's cafe, for one year from the second press.

party 2 gives, en (1 line):
USD 120, paid within 7 days of the second press.

terms, en (0 lines):

party 1 gives, km (2 lines):
អាជ្ញាប័ណ្ណមិនផ្តាច់មុខ ដើម្បីបោះពុម្ពរូបថត «ព្រលឹមលើទន្លេ» លើម៉ឺនុយ
ហាងកាហ្វេរបស់ Ben រយៈពេលមួយឆ្នាំ គិតពីការចុចលើកទីពីរ។

party 2 gives, km (1 line):
១២០ ដុល្លារអាមេរិក បង់ក្នុងរយៈពេល ៧ ថ្ងៃ បន្ទាប់ពីការចុចលើកទីពីរ។

terms, km (0 lines):
"""
KNOWN = {"vector": STMT_VECTOR, "c2c": STMT_C2C, "new": STMT_NEW, "2l": STMT_2L}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def d_i(stmt, i):
    """b-poh-statements v1.12 §3.4.2: sha256("b-agreement/v1/party\\0" || u32(i) || sha256(statement)), 57 bytes hashed."""
    pre = b"b-agreement/v1/party\0" + struct.pack(">I", i) + hashlib.sha256(stmt.encode("utf-8")).digest()
    assert len(pre) == 57
    return hashlib.sha256(pre).hexdigest()


def b64u(s):
    return base64.urlsafe_b64encode(s.encode("utf-8")).decode().rstrip("=")


def short(h, n=4):
    return " ".join(h[i:i + 4] for i in range(0, 4 * n, 4)) + " …"


# Links as each surface writes them (all inert on the boards): Sign's press page and its hand-back (sign 70bc60b public/bagreement.js
# BACK), the composer's draft (ours), the explorer's check (ours, on /b-mail's pattern).
def l_draft(stmt):
    return "https://agreement.333.eco/draft#d=" + b64u(stmt)[:40]


def l_sign(stmt, i):
    return "https://sign.333.eco/agreement#s=%s&i=%d" % (b64u(stmt)[:40], i)


def l_check(stmt):
    return "https://explorer.333.eco/agreement#s=%s&p1=…&p2=…" % b64u(stmt)[:40]


THANK = "https://333.eco/@example#thank"          # the gift door: Thank on the other party's own @name page
PROMISE = "https://promise.heartbank.net/"

# ── the words ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
COPIED = {
"en": {
  # sign.333.eco 70bc60b services/sign/src/sign-text.ts AGREEMENT_TEXT
  "s_title": "Press this agreement", "s_frame": "Written by the parties, not by HeartBank®.",
  "s_as": "You press as party {i}", "s_forTag": "Pressing for it", "s_read": "Read all of it: pressing means you agreed to these words.",
  "s_privacy": "The words stay on this device. Only this party's fingerprint is sent, and we keep no copy of the agreement: keep it, with your proof.",
  "s_public": "This adds a public record: one fingerprint and the minute it was pressed. It never holds the words, and it shows that a passkey pressed, not who held it.",
  "s_go": "Press with your passkey", "s_new": "New here? Make a passkey",
  "s_bandNeeded": "Before your first agreement, say your age at login.333.eco, then come back here.", "s_bandGo": "Go to login.333.eco",
  "s_notAdult": "Agreements are for people 18 or older.",
  "s_done": "Pressed", "s_doneLede": "Your proof is below. It is yours alone: nothing was sent to anyone else.",
  "s_save": "Save your proof", "s_saveNote": "This file shows that your passkey pressed this agreement. Keep it with the agreement's text.",
  "s_back": "Open it at agreement.333.eco", "s_backNote": "The link carries the agreement and your proof after the #, which your browser never sends to a server. Follow it only if you want to.",
  "s_recordNo": "Record number", "s_at": "On", "s_foot": "sign.333.eco · no passwords · only a passkey can press",
  # sign.333.eco services/sign/src/sandbox.ts SANDBOX_NOTICE (every sandbox page says it is a test)
  "s_sandbox": "The sandbox, a test server. A press made here is a test, never a public record, and press records are wiped each week. Passkeys and phone keys made here work only here; a passkey with no phone added is wiped each week too.",
  # sign.333.eco services/sign/src/app.ts footRow (also login's and explorer's footer row)
  "founder": "Thon Ly is the Founder · Miss Aquarius℠ is the CEO", "legal": "Terms · Privacy", "theme": ("Auto", "Light", "Dark"),
  # login.333.eco e62e324 src/family-words.ts (the /age page, src/age.ts ask())
  "age_h": "Are you 18 or older?", "age_once_p": "We ask once. We keep only this answer, never your birthday.",
  "age_yes": "Yes, 18 or older", "age_no": "No, 13 to 17", "cont": "Continue", "age_later": "Later you can change it only to 18 or older.",
  # login.333.eco e62e324 src/ui.ts: bellButton's aria-label, the shell's Log out, FOOT + " · " + VISITS_EN (VISITS_KM in Khmer)
  "l_bell": "Alerts", "l_logout": "Log out",
  "l_foot": "login.333.eco · no passwords · only a passkey can sign · visits are counted with a random browser ID, never linked to your account",
  # explorer.333.eco 83d6f0d client/index.html: the app's name, Share, the menu, the footer
  "x_name": "B-Explorer", "x_share": "Share", "x_nav": ["B-Origin℠", "B-Mail", "Ledger", "Corpus", "Legal"],
  "x_foot": "explorer.333.eco · read-only · every check runs in your browser · visits are counted without cookies",
  # explorer.333.eco 83d6f0d client/bmail-tab.ts EMPTY_WORDS.button · client/app.ts bmailPage (the B-Mail check's fine print, its first two sentences)
  "x_check": "Check",
  "x_fine12": "This check runs in your browser at explorer.333.eco. A page at any other address, however alike it looks, is not this check.",
  # b-poh-statements v1.12 §9.6, the report table, word for word (a line's first letter capitalized)
  "r_both": "Both pressed this exact text: {0} (record {1}) · {2} (record {3})",
  "r_offer": "An offer from {0} (record {1}), not yet pressed by {2}",
  "r_withdrawn": "An offer from {0}, withdrawn (record {1}) before {2} pressed",
  "r_lapsed": "An offer from {0} that lapsed; {1}'s press came after it closed",
  "r_notconf": "Pressed, but not confirmed as {0}: …",
  "r_same": "One passkey or one name pressed both sides: not an agreement between two",
  "r_ended": "Both pressed this agreement, and both later pressed its end (records {0}, {1})",
  "r_notice": "Both pressed this agreement · a notice from {0} (record {1}) · the agreement record stands",
  "r_chain": "The chain, earliest first, each checked as above",
  "r_down": "Couldn't be checked just now",
  "r_parse": "Not an agreement this checker can read",     # §9.6 step 1
  "r_notchecked": "not checked",                          # §9.6 step 5: a business's signer list
  # b-poh-statements v1.12 §9.6, the table's left column (what the checker found), shown as each finding's label on AG52
  "f_both": "both presses, both names confirmed, the acceptance in time, no withdrawal before it", "f_offer": "only one press",
  "f_withdrawn": "the offer withdrawn before the second press", "f_lapsed": "the second press after open-until",
  "f_notconf": "a key not listed for its party", "f_same": "the same key or name on both sides", "f_ended": "both pressed an end",
  "f_notice": "a notice, or a withdrawal after both pressed", "f_chain": "an amendment", "f_down": "the log or the registry unreachable",
  # explorer.333.eco 83d6f0d client/app.ts signerOf (B-Mail's "not confirmed" detail), reused for the key-not-listed finding
  "x_nc_p": "Its proof names a passkey that page doesn't show.",
},
"km": {
  "s_title": "ចុចលើកិច្ចព្រមព្រៀងនេះ", "s_frame": "សរសេរដោយភាគីទាំងពីរ មិនមែនដោយ HeartBank® ទេ។",
  "s_as": "អ្នកចុចជាភាគីទី {i}", "s_forTag": "ចុចជំនួសវា", "s_read": "សូមអានទាំងអស់៖ ការចុចមានន័យថាអ្នកបានយល់ព្រមលើពាក្យទាំងនេះ។",
  "s_privacy": "ពាក្យទាំងនេះនៅលើឧបករណ៍នេះ។ មានតែស្នាមម្រាមដៃរបស់ភាគីនេះទេដែលត្រូវបានផ្ញើ ហើយយើងមិនរក្សាទុកច្បាប់ចម្លងនៃកិច្ចព្រមព្រៀងទេ៖ សូមរក្សាវាទុក ជាមួយភស្តុតាងរបស់អ្នក។",
  "s_public": "ការនេះបន្ថែមកំណត់ត្រាសាធារណៈមួយ៖ ស្នាមម្រាមដៃមួយ និងនាទីដែលវាត្រូវបានចុច។ វាមិនដែលមានពាក្យទាំងនោះទេ ហើយវាបង្ហាញថា passkey មួយបានចុច មិនមែនថាអ្នកណាជាអ្នកកាន់វានោះទេ។",
  "s_go": "ចុចដោយ passkey របស់អ្នក", "s_new": "ថ្មីនៅទីនេះ? បង្កើត passkey",
  "s_bandNeeded": "មុនកិច្ចព្រមព្រៀងដំបូងរបស់អ្នក សូមប្រាប់អាយុរបស់អ្នកនៅ login.333.eco រួចត្រឡប់មកទីនេះវិញ។", "s_bandGo": "ទៅ login.333.eco",
  "s_notAdult": "កិច្ចព្រមព្រៀងគឺសម្រាប់មនុស្សដែលមានអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។",
  "s_done": "បានចុចហើយ", "s_doneLede": "ភស្តុតាងរបស់អ្នកនៅខាងក្រោម។ វាជារបស់អ្នកតែម្នាក់គត់៖ គ្មានអ្វីត្រូវបានផ្ញើទៅអ្នកណាផ្សេងទៀតទេ។",
  "s_save": "រក្សាទុកភស្តុតាងរបស់អ្នក", "s_saveNote": "ឯកសារនេះបង្ហាញថា passkey របស់អ្នកបានចុចលើកិច្ចព្រមព្រៀងនេះ។ សូមរក្សាវាទុកជាមួយអត្ថបទនៃកិច្ចព្រមព្រៀង។",
  "s_back": "បើកវានៅ agreement.333.eco", "s_backNote": "តំណនេះផ្ទុកកិច្ចព្រមព្រៀង និងភស្តុតាងរបស់អ្នកនៅក្រោយសញ្ញា # ដែលកម្មវិធីរុករករបស់អ្នកមិនដែលផ្ញើទៅម៉ាស៊ីនមេទេ។ សូមចុចវាតែនៅពេលអ្នកចង់ប៉ុណ្ណោះ។",
  "s_recordNo": "លេខកំណត់ត្រា", "s_at": "នៅ", "s_foot": "sign.333.eco · គ្មានពាក្យសម្ងាត់ · មានតែ passkey ទេដែលអាចចុចបាន",
  "s_sandbox": "កន្លែងសាកល្បង ជាម៉ាស៊ីនមេសាកល្បង។ ការចុចនៅទីនេះគឺជាការសាកល្បង មិនដែលជាកំណត់ត្រាសាធារណៈទេ ហើយកំណត់ត្រានៃការចុចត្រូវបានលុបរៀងរាល់សប្តាហ៍។ passkey និងសោទូរស័ព្ទដែលបង្កើតនៅទីនេះ ដំណើរការតែនៅទីនេះប៉ុណ្ណោះ។ passkey ដែលមិនទាន់បន្ថែមទូរស័ព្ទ ក៏ត្រូវបានលុបរៀងរាល់សប្តាហ៍ដែរ។",
  "founder": "Thon Ly ជាស្ថាបនិក · Miss Aquarius℠ ជាប្រធានប្រតិបត្តិ", "legal": "លក្ខខណ្ឌ · ឯកជនភាព", "theme": ("ស្វ័យប្រវត្តិ", "ភ្លឺ", "ងងឹត"),
  "age_h": "តើអ្នកមានអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះទេ?", "age_once_p": "យើងសួរតែម្ដង។ យើងរក្សាទុកតែចម្លើយនេះ មិនដែលរក្សាថ្ងៃខែឆ្នាំកំណើតរបស់អ្នកទេ។",
  "age_yes": "បាទ/ចាស ១៨ ឆ្នាំ ឬលើសពីនេះ", "age_no": "ទេ ១៣ ដល់ ១៧ ឆ្នាំ", "cont": "បន្ត", "age_later": "ពេលក្រោយ អ្នកអាចប្ដូរវាបានតែទៅជា ១៨ ឆ្នាំ ឬលើសពីនេះប៉ុណ្ណោះ។",
  "l_bell": "ការជូនដំណឹង", "l_logout": "ចាកចេញ",
  "l_foot": "login.333.eco · no passwords · only a passkey can sign · ការចូលមើលត្រូវបានរាប់ដោយលេខសម្គាល់ចៃដន្យក្នុងកម្មវិធីរុករក មិនដែលភ្ជាប់នឹងគណនីរបស់អ្នកទេ",
  "x_name": "B-Explorer", "x_share": "ចែករំលែក", "x_nav": ["B-Origin℠", "B-Mail", "បញ្ជីការដឹងគុណ", "សារពើភ័ណ្ឌឯកសារ", "ច្បាប់"],
  "x_foot": "explorer.333.eco · អានតែប៉ុណ្ណោះ · ការពិនិត្យទាំងអស់ដំណើរការក្នុងកម្មវិធីរុករករបស់អ្នក · ការចូលមើលត្រូវបានរាប់ដោយគ្មានខូគី",
  "x_check": "ពិនិត្យ",
  "x_fine12": "ការពិនិត្យនេះដំណើរការក្នុងកម្មវិធីរុករករបស់អ្នកនៅ explorer.333.eco។ ទំព័រនៅអាសយដ្ឋានផ្សេង ទោះមើលទៅដូចគ្នាយ៉ាងណាក៏ដោយ មិនមែនជាការពិនិត្យនេះទេ។",
  # the §9.6 rows: OUR Khmer (the format is English)
  "r_both": "ទាំងពីរបានចុចលើអត្ថបទពិតប្រាកដនេះ៖ {0} (កំណត់ត្រា {1}) · {2} (កំណត់ត្រា {3})",
  "r_offer": "ការផ្ដល់ជូនពី {0} (កំណត់ត្រា {1}) មិនទាន់ត្រូវបានចុចដោយ {2}",
  "r_withdrawn": "ការផ្ដល់ជូនពី {0} ត្រូវបានដកវិញ (កំណត់ត្រា {1}) មុនពេល {2} ចុច",
  "r_lapsed": "ការផ្ដល់ជូនពី {0} ដែលបានផុតពេល៖ ការចុចរបស់ {1} បានមកក្រោយពេលវាបិទ",
  "r_notconf": "បានចុច ប៉ុន្តែមិនបានបញ្ជាក់ថាជា {0}៖ …",
  "r_same": "passkey មួយ ឬឈ្មោះមួយបានចុចទាំងសងខាង៖ មិនមែនជាកិច្ចព្រមព្រៀងរវាងពីរនាក់ទេ",
  "r_ended": "ទាំងពីរបានចុចលើកិច្ចព្រមព្រៀងនេះ ហើយទាំងពីរបានចុចការបញ្ចប់របស់វានៅពេលក្រោយ (កំណត់ត្រា {0}, {1})",
  "r_notice": "ទាំងពីរបានចុចលើកិច្ចព្រមព្រៀងនេះ · ការជូនដំណឹងពី {0} (កំណត់ត្រា {1}) · កំណត់ត្រាកិច្ចព្រមព្រៀងនៅដដែល",
  "r_chain": "ខ្សែសង្វាក់ ពីដំបូងបំផុតមុន ដែលនីមួយៗត្រូវបានពិនិត្យដូចខាងលើ",
  "r_down": "មិនអាចពិនិត្យបានឥឡូវនេះទេ",
  "r_parse": "មិនមែនជាកិច្ចព្រមព្រៀងដែលកម្មវិធីពិនិត្យនេះអាចអានបានទេ",
  "r_notchecked": "មិនបានពិនិត្យ",
  # the left column stays the format's English on both boards (as N18's step labels do): a design annotation, not page copy
  "f_both": "both presses, both names confirmed, the acceptance in time, no withdrawal before it", "f_offer": "only one press",
  "f_withdrawn": "the offer withdrawn before the second press", "f_lapsed": "the second press after open-until",
  "f_notconf": "a key not listed for its party", "f_same": "the same key or name on both sides", "f_ended": "both pressed an end",
  "f_notice": "a notice, or a withdrawal after both pressed", "f_chain": "an amendment", "f_down": "the log or the registry unreachable",
  "x_nc_p": "ភស្តុតាងរបស់វាដាក់ឈ្មោះ passkey ដែលទំព័រនោះមិនបង្ហាញ។",
},
}

NEW = {
"en": {
  # ── the composer's frame ──
  "prod": "B-Agreement℠",
  "foot_door": "agreement.333.eco · we keep no copy of any agreement · visits to this page are counted without cookies",
  "foot_draft": "agreement.333.eco · we keep no copy of any agreement · this page counts no visits",
  # ── AG1 the front door ──
  "door_h": "Write down what you both agreed",
  "public": "A signed, timestamped record of what you both agreed — witnessed, not judged.",   # the ruled public line (SPEC §0)
  "c1h": "Write it together",
  "c1p": "You write what each of you gives. The other person adds their own legal name and can suggest changes. The draft travels in a link, and nothing is recorded while you write.",
  "c2h": "Each of you presses it once",
  "c2p": "Each of you presses the same exact words with your own passkey at sign.333.eco. A public log records one fingerprint of each press and its minute, never the words.",
  "c3h": "You hold the copies", "c3p": "The agreement and both proofs stay with the two of you. We keep no copy.",
  "c4h": "What a record can't tell anyone",
  "c4p": "It shows that two passkeys pressed these words. It never shows who held them, or whether the deal is fair, real or lawful.",
  "scope": "For licensing your work, handing over a #tag, terms with a supplier, or a commission. Not for money given for money, wagers, wills, work for an employer, or anyone under 18.",
  "start": "Start an agreement", "haslink": "Got a link from someone? Just open it: the agreement travels in it.",
  # ── AG2 / AG2b who's agreeing ──
  "who_h": "Who's agreeing", "you_sh": "You · party 1", "them_sh": "The other person · party 2",
  "id_you": "Your @name or B:address", "id_them": "Their @name or B:address",
  "ln_you": "Your legal name", "ln_hint": "As it is on your ID. Only you type it.",
  "ln_them": "Their legal name", "ln_locked": "They type it themselves, when they open the draft.",
  "biz_link": "Agreeing with a business? Name its #tag",
  "two_people": "Always two different people: one passkey can't press both sides.", "next": "Continue",
  "biz_sh": "The business · party 2", "tag_l": "Its #tag", "tag_ln": "Its legal name", "presser": "Who presses for it", "role_l": "Their role",
  "biz_note": "A business never presses. A person its #tag page lists as able to press for it does, with their own passkey.",
  # ── AG3 what each side gives ──
  "gives_h": "What each of you gives", "gives_a": "Ana gives", "gives_b": "Ben gives",
  "kinds": ("Money", "Work or a service", "A thing", "A right to use something"),
  "terms_l": "Other terms (optional)",
  "own_words": "Write it in your own words. Nothing here writes legal wording for you.",
  "both_sides": "An agreement needs something given each way.",
  # ── AG4 the details ──
  "det_h": "The details", "open_l": "Open until",
  "open_v": "15 January 2027, 7:00 PM, Cambodia time (UTC+7)",
  "open_date": "15 Jan 2027", "open_time": "7:00 PM", "open_zone": "Cambodia time (UTC+7)",
  "open_hint": "Ben's press counts as an acceptance only until then.",
  "lang_l": "Language", "langs": ("English", "Khmer", "Both"),
  "files_l": "Files (optional)",
  "files_hint": "Each file goes into the text by its fingerprint and stays on your device. Send the files to Ben yourself.",
  "make": "Make the draft",
  # ── AG5 / AG6 the draft out and back ──
  "send_h": "Send the draft to Ben",
  "send_lede": "The draft travels in its link, after the #, the part your browser never sends to a server. Nothing is recorded while you draft.",
  "send_ben": "Ben adds only his own legal name, and can suggest changes. When it comes back, you'll see what he changed.",
  "share_link": "Share the link", "copy_link": "Copy the link", "title_l": "Title", "p1_l": "Party 1", "p2_l": "Party 2",
  "draft_h": "A draft from Ana Example", "draft_note": "A draft: nothing is recorded, and nobody has pressed it.",
  "locked_other": "Only Ana types her own legal name.", "suggest": "Suggest a change",
  "back_h": "Ben sent it back", "back_name": "Ben added his legal name: Ben Example.", "back_changed": "Ben changed what he gives:",
  "reread": "Read it all again before you say it's ready.", "ready_btn": "It's ready", "change_btn": "Change it",
  # ── AG7 ready ──
  "ready_h": "Ready to press",
  "ready_lede": "You both said it's ready. This is the whole text, exactly as each of you will press it.",
  "code_l": "Its four words",
  "code_p": "The page at sign.333.eco shows the same four words, so you can tell it holds the text you read here.",
  "first": "You press first. Your press is the offer; Ben's press, before it closes, is the acceptance.",
  "press_at": "Press it at sign.333.eco",
  # ── AG8 / AG9 refusals of the form ──
  "empty_h": "Ben's side gives nothing",
  "empty_p": "Something given with nothing back is a gift. On HeartBank®, a gift is a thank, and a thank needs no agreement.",
  "thank_instead": "Thank @example instead", "add_side": "Add what Ben gives",
  "cant_press": "With one side empty, there's nothing to press.",
  "mm_h": "Money for money", "mm_p": "Both sides give money. Money given for money isn't something B-Agreement records.",
  "mm_promise": "For a promise about money, there's B-Promise℠.", "mm_change": "Change what's given",
  # ── AG10 two languages ──
  "two_h": "Two languages",
  "two_p": "Write each part in both languages. Both versions are in the agreement, and each of you presses both.",
  "governs_q": "If the two say different things, which one controls?",
  "translation": "A translation shown anywhere else is an explanation, never part of the agreement.",
  "preview_l": "The text, as it will be pressed",
  # ── AG11 after the first press ──
  "saved_h": "Your press is saved",
  "saved_lede": "You pressed this exact text (record 61,204). Now it goes to Ben to press.",
  "copy_h": "Save a copy",
  "copy_p": "Save the agreement with your proof. The link is a full copy too: the text and the proofs travel in it, so a link you save, or send to yourself, is a copy.",
  "limit": "We keep no copy. If both of you lose the text, nothing can recover it.",
  "save_ag": "Save the agreement", "send_ben2": "Send it to Ben",
  "withdraw": "Withdraw my offer", "withdraw_fine": "You can withdraw it until Ben presses.",
  # ── AG12 / AG13 the other party ──
  "from_h": "An agreement from Ana Example",
  "pressed_ok": "B:7K3M-9XD2-QH4N Ana Example pressed this exact text (record 61,204), checked in your browser just now.",
  "read_all": "Read all of it. If you press, you agreed to these words. If you change anything, it becomes a new offer.",
  "new_h": "That's a new offer",
  "new_p": "You changed the words, so this is a new text. Ana's press was for the old words and doesn't carry over: you press first this time, and Ana answers.",
  "new_press": "Press the new offer at sign.333.eco", "undo": "Undo my change",
  # ── AG14–AG17 what happened ──
  "both_h": "You both pressed it", "check_at": "Check it any time at explorer.333.eco",
  "shows_h": "What this record shows, and what it doesn't",
  "shows_p": "It shows that two passkeys pressed these exact words, and when. It doesn't show who held them, or whether the deal is fair, real or lawful.",
  "after_sh": "Later", "end_both": "End it together", "notice_btn": "Send a notice", "notme": "That wasn't me",
  "lapsed_h": "This offer closed",
  "lapsed_was": "It was open until 15 January 2027, 7:00 PM, Cambodia time (UTC+7).",
  "lapsed_p": "A press after that isn't an acceptance. Ana can make a new offer with a new date.", "new_offer": "Make a new offer",
  "wd_h": "Ana withdrew this offer", "wd_p": "There's nothing to press now. Ana can send a new offer.",
  "one_h": "One person pressed both sides", "one_p": "An agreement needs two different people, each with their own passkey.",
  # ── AG18–AG21 afterwards ──
  "end_h": "End this agreement",
  "end_p": "Both of you press the end, each with your own passkey. One press alone is a notice, not an end.",
  "why_l": "Why (optional)", "end_press": "Press the end at sign.333.eco",
  "end_fine": "Ending it erases nothing: the agreement and its end both stay checkable.",
  "ended_h": "You both ended it",
  "notice_h": "Send a notice",
  "notice_p": "A notice says something about this agreement, from you alone. It never undoes it: the check shows it beside the agreement, as a fact.",
  "notice_l": "Your notice", "notice_press": "Press the notice at sign.333.eco",
  "notme_p": "If a press in your name wasn't yours, made with a stolen phone for example, say so with your other passkey. The check shows it beside that record, as a fact. It never decides who's right.",
  "which_l": "The press", "which_v": "Record 61,377 · 12 Jan 2027", "what_l": "What happened (optional)",
  "other_pk": "Press with your other passkey", "remove_first": "If a phone was taken, remove its passkey at sign.333.eco too.",
  "disowns": "It says the press of record {0} wasn't theirs.",
  # ── AG22 in person ──
  "side_h": "Side by side", "side_p": "Show this to Ben. His phone opens the same draft.",
  "side_code": "Both phones show the same four words. Read them to each other before you press.",
  "side_fine": "The code works only while this page is open.",
  # ── AG23 the evidence packet's plain page ──
  "pk_h": "How to check this agreement, without us",
  "pk_lede": "This file holds an agreement two people pressed, and everything needed to check it, offline, years from now.",
  "pk_in_h": "What's in the file",
  "pk_in": ("The text, exactly as both pressed it", "Each press's proof",
            "Which passkeys each party's page listed at the moment of the press",
            "The public log's proof that it holds both presses, and its checkpoint",
            "The timestamps on that checkpoint (OpenTimestamps and RFC 3161)", "Any end or notice either of them pressed later"),
  "pk_how_h": "How to check it",
  "pk_how": ("Install the open checker: npm install @333eco/origin-verify",
             "Run it on this file. It reads the text, checks each press and the log's proof, and needs no connection to us.",
             "It says what it found, in plain words."),
  "pk_shows_h": "What it shows",
  "pk_shows": "That two passkeys pressed these exact words, in this order and at these minutes, and which passkeys each party's page said it listed then.",
  "pk_never_h": "What it never shows",
  "pk_never": "Who held either passkey, or that the parties are the people named. Whether the deal is fair, real or lawful, or whether anything was delivered or paid.",
  "pk_by": "HeartBank® wrote this page. The two parties wrote the agreement.",
  # ── Sign, drawn ahead ──
  "s_code": "These four words come from the text. agreement.333.eco shows the same four.",
  # ── login, drawn ahead ──
  "other_way": "You're logged in another way. To say your age for agreements, log out, then log in with the passkey you press with.",
  # ── explorer's tab ──
  "f_parse": "anything §3.4 cannot parse", "f_signer": "a business party: its signer list",   # two finding labels of ours (§9.6 has no such row)
  "x_tab": "B-Agreement", "x_empty_h": "Check a B-Agreement",
  "x_empty_lede": "An agreement's link carries its text and its proofs. Open the link you were given, or paste it here.",
  "x_field": "The agreement's link", "x_file": "Or choose the agreement file you saved",
  "x_never_h": "What this check never looks at",
  "x_never_p": "Whether the deal is fair, real or lawful, who held either passkey, or whether anything was delivered or paid. It checks which passkeys pressed these exact words, and when.",
  "x_h": "A B-Agreement", "x_lede": "The exact text that was pressed, checked in your browser just now.",
  "x_signer": "Pressed for #examplecafe by @example Ben Example, owner. Whether @example is on #examplecafe's list of people who may press for it: {0}.",
  "x_fp": "Fingerprint (SHA-256)", "x_p1": "Party 1's press", "x_p2": "Party 2's press",
  "x_open_utc": "15 Jan 2027, 12:00 (UTC)",
  "x_fine3": "It shows that passkeys pressed these words, never that a person did.",
  "x_rows_h": "What the check can say",
  "x_rows_p": "Each line is one finding, shown beside the agreement it is about. They are facts, never verdicts.",
  "x_down_p": "The public log or the registry didn't answer, so nothing here says it's fine. Try again in a moment.",
},
"km": {
  "prod": "B-Agreement℠",
  "foot_door": "agreement.333.eco · យើងមិនរក្សាទុកច្បាប់ចម្លងនៃកិច្ចព្រមព្រៀងណាមួយទេ · ការចូលមើលទំព័រនេះត្រូវបានរាប់ដោយគ្មានខូគី",
  "foot_draft": "agreement.333.eco · យើងមិនរក្សាទុកច្បាប់ចម្លងនៃកិច្ចព្រមព្រៀងណាមួយទេ · ទំព័រនេះមិនរាប់ការចូលមើលទេ",
  "door_h": "សរសេរអ្វីដែលអ្នកទាំងពីរបានព្រមព្រៀងគ្នា",
  "public": "កំណត់ត្រាដែលបានចុះហត្ថលេខា និងបោះត្រាពេលវេលា នៃអ្វីដែលអ្នកទាំងពីរបានព្រមព្រៀង — មានសាក្សី មិនមែនការវិនិច្ឆ័យ។",
  "c1h": "សរសេរវាជាមួយគ្នា",
  "c1p": "អ្នកសរសេរអ្វីដែលអ្នកម្នាក់ៗផ្ដល់ឱ្យ។ ម្នាក់ទៀតបញ្ចូលឈ្មោះស្របច្បាប់របស់ខ្លួនផ្ទាល់ ហើយអាចស្នើការផ្លាស់ប្ដូរបាន។ សេចក្ដីព្រាងធ្វើដំណើរក្នុងតំណមួយ ហើយគ្មានអ្វីត្រូវបានកត់ត្រាទេ ពេលអ្នកកំពុងសរសេរ។",
  "c2h": "អ្នកម្នាក់ៗចុចវាម្ដង",
  "c2p": "អ្នកម្នាក់ៗចុចលើពាក្យដដែលពិតប្រាកដ ដោយ passkey ផ្ទាល់ខ្លួននៅ sign.333.eco។ កំណត់ហេតុសាធារណៈកត់ត្រាស្នាមម្រាមដៃមួយនៃការចុចនីមួយៗ និងនាទីរបស់វា មិនដែលកត់ត្រាពាក្យទាំងនោះទេ។",
  "c3h": "អ្នកកាន់ច្បាប់ចម្លង", "c3p": "កិច្ចព្រមព្រៀង និងភស្តុតាងទាំងពីរនៅជាមួយអ្នកទាំងពីរ។ យើងមិនរក្សាទុកច្បាប់ចម្លងទេ។",
  "c4h": "អ្វីដែលកំណត់ត្រាមិនអាចប្រាប់នរណាម្នាក់បាន",
  "c4p": "វាបង្ហាញថា passkey ពីរបានចុចលើពាក្យទាំងនេះ។ វាមិនដែលបង្ហាញថាអ្នកណាជាអ្នកកាន់វា ឬថាការព្រមព្រៀងនោះយុត្តិធម៌ ពិត ឬស្របច្បាប់នោះទេ។",
  "scope": "សម្រាប់ការផ្ដល់អាជ្ញាប័ណ្ណលើស្នាដៃរបស់អ្នក ការប្រគល់ #tag មួយ លក្ខខណ្ឌជាមួយអ្នកផ្គត់ផ្គង់ ឬការបញ្ជាធ្វើការងារ។ មិនមែនសម្រាប់ប្រាក់ដែលផ្ដល់ដើម្បីបានប្រាក់ ការភ្នាល់ ឆន្ទៈ ការងារឱ្យនិយោជក ឬនរណាម្នាក់អាយុក្រោម ១៨ ឆ្នាំទេ។",
  "start": "ចាប់ផ្ដើមកិច្ចព្រមព្រៀង", "haslink": "មានតំណពីនរណាម្នាក់? គ្រាន់តែបើកវា៖ កិច្ចព្រមព្រៀងធ្វើដំណើរនៅក្នុងវា។",
  "who_h": "អ្នកណាខ្លះព្រមព្រៀង", "you_sh": "អ្នក · ភាគីទី ១", "them_sh": "ម្នាក់ទៀត · ភាគីទី ២",
  "id_you": "@name ឬ B:address របស់អ្នក", "id_them": "@name ឬ B:address របស់គេ",
  "ln_you": "ឈ្មោះស្របច្បាប់របស់អ្នក", "ln_hint": "ដូចនៅលើអត្តសញ្ញាណប័ណ្ណរបស់អ្នក។ មានតែអ្នកទេដែលវាយវា។",
  "ln_them": "ឈ្មោះស្របច្បាប់របស់គេ", "ln_locked": "គេវាយវាដោយខ្លួនឯង ពេលគេបើកសេចក្ដីព្រាង។",
  "biz_link": "ព្រមព្រៀងជាមួយអាជីវកម្ម? សូមដាក់ #tag របស់វា",
  "two_people": "តែងតែជាមនុស្សពីរនាក់ខុសគ្នា៖ passkey មួយមិនអាចចុចទាំងសងខាងបានទេ។", "next": "បន្ត",
  "biz_sh": "អាជីវកម្ម · ភាគីទី ២", "tag_l": "#tag របស់វា", "tag_ln": "ឈ្មោះស្របច្បាប់របស់វា", "presser": "អ្នកដែលចុចជំនួសវា", "role_l": "តួនាទីរបស់គេ",
  "biz_note": "អាជីវកម្មមិនដែលចុចទេ។ មនុស្សម្នាក់ដែលទំព័រ #tag របស់វាដាក់ឈ្មោះថាអាចចុចជំនួសវាបាន ជាអ្នកចុច ដោយ passkey ផ្ទាល់ខ្លួន។",
  "gives_h": "អ្វីដែលអ្នកម្នាក់ៗផ្ដល់ឱ្យ", "gives_a": "Ana ផ្ដល់ឱ្យ", "gives_b": "Ben ផ្ដល់ឱ្យ",
  "kinds": ("ប្រាក់", "ការងារ ឬសេវា", "វត្ថុ", "សិទ្ធិប្រើប្រាស់អ្វីមួយ"),
  "terms_l": "លក្ខខណ្ឌផ្សេងទៀត (ស្រេចចិត្ត)",
  "own_words": "សរសេរវាជាពាក្យរបស់អ្នកផ្ទាល់។ គ្មានអ្វីនៅទីនេះសរសេរពាក្យច្បាប់ជំនួសអ្នកទេ។",
  "both_sides": "កិច្ចព្រមព្រៀងត្រូវការអ្វីមួយដែលផ្ដល់ឱ្យទាំងសងខាង។",
  "det_h": "ព័ត៌មានលម្អិត", "open_l": "បើករហូតដល់",
  "open_v": "១៥ មករា ២០២៧ ម៉ោង ៧:០០ យប់ ម៉ោងកម្ពុជា (UTC+7)",
  "open_date": "១៥ មករា ២០២៧", "open_time": "៧:០០ យប់", "open_zone": "ម៉ោងកម្ពុជា (UTC+7)",
  "open_hint": "ការចុចរបស់ Ben រាប់ជាការទទួលយក តែរហូតដល់ពេលនោះប៉ុណ្ណោះ។",
  "lang_l": "ភាសា", "langs": ("អង់គ្លេស", "ខ្មែរ", "ទាំងពីរ"),
  "files_l": "ឯកសារ (ស្រេចចិត្ត)",
  "files_hint": "ឯកសារនីមួយៗចូលក្នុងអត្ថបទតាមស្នាមម្រាមដៃរបស់វា ហើយនៅលើឧបករណ៍របស់អ្នក។ សូមផ្ញើឯកសារទៅ Ben ដោយខ្លួនឯង។",
  "make": "បង្កើតសេចក្ដីព្រាង",
  "send_h": "ផ្ញើសេចក្ដីព្រាងទៅ Ben",
  "send_lede": "សេចក្ដីព្រាងធ្វើដំណើរក្នុងតំណរបស់វា នៅក្រោយសញ្ញា # ដែលជាផ្នែកដែលកម្មវិធីរុករករបស់អ្នកមិនដែលផ្ញើទៅម៉ាស៊ីនមេទេ។ គ្មានអ្វីត្រូវបានកត់ត្រាទេ ពេលអ្នកកំពុងព្រាង។",
  "send_ben": "Ben បញ្ចូលតែឈ្មោះស្របច្បាប់របស់គាត់ផ្ទាល់ ហើយអាចស្នើការផ្លាស់ប្ដូរបាន។ ពេលវាត្រឡប់មកវិញ អ្នកនឹងឃើញអ្វីដែលគាត់បានប្ដូរ។",
  "share_link": "ចែករំលែកតំណ", "copy_link": "ចម្លងតំណ", "title_l": "ចំណងជើង", "p1_l": "ភាគីទី ១", "p2_l": "ភាគីទី ២",
  "draft_h": "សេចក្ដីព្រាងពី Ana Example", "draft_note": "សេចក្ដីព្រាង៖ គ្មានអ្វីត្រូវបានកត់ត្រាទេ ហើយគ្មាននរណាម្នាក់បានចុចវាទេ។",
  "locked_other": "មានតែ Ana ទេដែលវាយឈ្មោះស្របច្បាប់របស់គាត់ផ្ទាល់។", "suggest": "ស្នើការផ្លាស់ប្ដូរ",
  "back_h": "Ben បានផ្ញើវាមកវិញ", "back_name": "Ben បានបញ្ចូលឈ្មោះស្របច្បាប់របស់គាត់៖ Ben Example។", "back_changed": "Ben បានប្ដូរអ្វីដែលគាត់ផ្ដល់ឱ្យ៖",
  "reread": "សូមអានវាទាំងអស់ម្ដងទៀត មុនពេលអ្នកនិយាយថាវារួចរាល់។", "ready_btn": "វារួចរាល់ហើយ", "change_btn": "ប្ដូរវា",
  "ready_h": "រួចរាល់សម្រាប់ចុច",
  "ready_lede": "អ្នកទាំងពីរបាននិយាយថាវារួចរាល់។ នេះគឺជាអត្ថបទទាំងមូល ដូចដែលអ្នកម្នាក់ៗនឹងចុចវាពិតប្រាកដ។",
  "code_l": "ពាក្យបួនរបស់វា",
  "code_p": "ទំព័រនៅ sign.333.eco បង្ហាញពាក្យបួនដដែល ដូច្នេះអ្នកអាចដឹងថាវាមានអត្ថបទដែលអ្នកបានអាននៅទីនេះ។",
  "first": "អ្នកចុចមុន។ ការចុចរបស់អ្នកគឺជាការផ្ដល់ជូន ហើយការចុចរបស់ Ben មុនពេលវាបិទ គឺជាការទទួលយក។",
  "press_at": "ចុចវានៅ sign.333.eco",
  "empty_h": "ខាង Ben មិនផ្ដល់អ្វីទេ",
  "empty_p": "អ្វីដែលផ្ដល់ឱ្យដោយគ្មានអ្វីត្រឡប់មកវិញ គឺជាអំណោយ។ នៅលើ HeartBank® អំណោយគឺជាការអរគុណ ហើយការអរគុណមិនត្រូវការកិច្ចព្រមព្រៀងទេ។",
  "thank_instead": "អរគុណ @example ជំនួសវិញ", "add_side": "បញ្ចូលអ្វីដែល Ben ផ្ដល់ឱ្យ",
  "cant_press": "ពេលខាងម្ខាងទទេ គ្មានអ្វីត្រូវចុចទេ។",
  "mm_h": "ប្រាក់ដើម្បីប្រាក់", "mm_p": "ទាំងសងខាងផ្ដល់ប្រាក់។ ប្រាក់ដែលផ្ដល់ដើម្បីបានប្រាក់ មិនមែនជាអ្វីដែល B-Agreement កត់ត្រាទេ។",
  "mm_promise": "សម្រាប់ការសន្យាអំពីប្រាក់ មាន B-Promise℠។", "mm_change": "ប្ដូរអ្វីដែលផ្ដល់ឱ្យ",
  "two_h": "ពីរភាសា",
  "two_p": "សរសេរផ្នែកនីមួយៗជាពីរភាសា។ កំណែទាំងពីរស្ថិតក្នុងកិច្ចព្រមព្រៀង ហើយអ្នកម្នាក់ៗចុចលើទាំងពីរ។",
  "governs_q": "ប្រសិនបើភាសាទាំងពីរនិយាយខុសគ្នា តើមួយណាជាគោល?",
  "translation": "ការបកប្រែដែលបង្ហាញនៅកន្លែងផ្សេង គឺជាការពន្យល់ មិនដែលជាផ្នែកនៃកិច្ចព្រមព្រៀងទេ។",
  "preview_l": "អត្ថបទ ដូចដែលវានឹងត្រូវបានចុច",
  "saved_h": "ការចុចរបស់អ្នកត្រូវបានរក្សាទុក",
  "saved_lede": "អ្នកបានចុចលើអត្ថបទពិតប្រាកដនេះ (កំណត់ត្រា 61,204)។ ឥឡូវវាទៅ Ben ដើម្បីចុច។",
  "copy_h": "រក្សាទុកច្បាប់ចម្លងមួយ",
  "copy_p": "រក្សាទុកកិច្ចព្រមព្រៀងជាមួយភស្តុតាងរបស់អ្នក។ តំណក៏ជាច្បាប់ចម្លងពេញលេញដែរ៖ អត្ថបទ និងភស្តុតាងធ្វើដំណើរក្នុងវា ដូច្នេះតំណដែលអ្នករក្សាទុក ឬផ្ញើទៅខ្លួនឯង គឺជាច្បាប់ចម្លងមួយ។",
  "limit": "យើងមិនរក្សាទុកច្បាប់ចម្លងទេ។ ប្រសិនបើអ្នកទាំងពីរបាត់អត្ថបទ គ្មានអ្វីអាចយកវាមកវិញបានទេ។",
  "save_ag": "រក្សាទុកកិច្ចព្រមព្រៀង", "send_ben2": "ផ្ញើវាទៅ Ben",
  "withdraw": "ដកការផ្ដល់ជូនរបស់ខ្ញុំវិញ", "withdraw_fine": "អ្នកអាចដកវាវិញបាន រហូតដល់ Ben ចុច។",
  "from_h": "កិច្ចព្រមព្រៀងពី Ana Example",
  "pressed_ok": "B:7K3M-9XD2-QH4N Ana Example បានចុចលើអត្ថបទពិតប្រាកដនេះ (កំណត់ត្រា 61,204) ដែលបានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នកមុននេះ។",
  "read_all": "សូមអានទាំងអស់។ ប្រសិនបើអ្នកចុច អ្នកបានយល់ព្រមលើពាក្យទាំងនេះ។ ប្រសិនបើអ្នកប្ដូរអ្វីមួយ វាក្លាយជាការផ្ដល់ជូនថ្មី។",
  "new_h": "នោះជាការផ្ដល់ជូនថ្មី",
  "new_p": "អ្នកបានប្ដូរពាក្យ ដូច្នេះនេះជាអត្ថបទថ្មី។ ការចុចរបស់ Ana គឺសម្រាប់ពាក្យចាស់ ហើយមិនផ្ទេរមកទេ៖ លើកនេះអ្នកចុចមុន ហើយ Ana ឆ្លើយ។",
  "new_press": "ចុចការផ្ដល់ជូនថ្មីនៅ sign.333.eco", "undo": "បោះបង់ការផ្លាស់ប្ដូររបស់ខ្ញុំ",
  "both_h": "អ្នកទាំងពីរបានចុចវាហើយ", "check_at": "ពិនិត្យវាគ្រប់ពេលនៅ explorer.333.eco",
  "shows_h": "អ្វីដែលកំណត់ត្រានេះបង្ហាញ និងអ្វីដែលវាមិនបង្ហាញ",
  "shows_p": "វាបង្ហាញថា passkey ពីរបានចុចលើពាក្យពិតប្រាកដទាំងនេះ និងពេលណា។ វាមិនបង្ហាញថាអ្នកណាជាអ្នកកាន់វា ឬថាការព្រមព្រៀងនោះយុត្តិធម៌ ពិត ឬស្របច្បាប់នោះទេ។",
  "after_sh": "ពេលក្រោយ", "end_both": "បញ្ចប់វាជាមួយគ្នា", "notice_btn": "ផ្ញើការជូនដំណឹង", "notme": "នោះមិនមែនជាខ្ញុំទេ",
  "lapsed_h": "ការផ្ដល់ជូននេះបានបិទហើយ",
  "lapsed_was": "វាបានបើករហូតដល់ ១៥ មករា ២០២៧ ម៉ោង ៧:០០ យប់ ម៉ោងកម្ពុជា (UTC+7)។",
  "lapsed_p": "ការចុចក្រោយពេលនោះ មិនមែនជាការទទួលយកទេ។ Ana អាចធ្វើការផ្ដល់ជូនថ្មីដោយកាលបរិច្ឆេទថ្មី។", "new_offer": "ធ្វើការផ្ដល់ជូនថ្មី",
  "wd_h": "Ana បានដកការផ្ដល់ជូននេះវិញ", "wd_p": "ឥឡូវគ្មានអ្វីត្រូវចុចទេ។ Ana អាចផ្ញើការផ្ដល់ជូនថ្មី។",
  "one_h": "មនុស្សម្នាក់បានចុចទាំងសងខាង", "one_p": "កិច្ចព្រមព្រៀងត្រូវការមនុស្សពីរនាក់ខុសគ្នា ម្នាក់ៗមាន passkey ផ្ទាល់ខ្លួន។",
  "end_h": "បញ្ចប់កិច្ចព្រមព្រៀងនេះ",
  "end_p": "អ្នកទាំងពីរចុចការបញ្ចប់ ម្នាក់ៗដោយ passkey ផ្ទាល់ខ្លួន។ ការចុចតែម្នាក់ គឺជាការជូនដំណឹង មិនមែនជាការបញ្ចប់ទេ។",
  "why_l": "ហេតុអ្វី (ស្រេចចិត្ត)", "end_press": "ចុចការបញ្ចប់នៅ sign.333.eco",
  "end_fine": "ការបញ្ចប់វាមិនលុបអ្វីទេ៖ កិច្ចព្រមព្រៀង និងការបញ្ចប់របស់វា នៅតែអាចពិនិត្យបាន។",
  "ended_h": "អ្នកទាំងពីរបានបញ្ចប់វាហើយ",
  "notice_h": "ផ្ញើការជូនដំណឹង",
  "notice_p": "ការជូនដំណឹងនិយាយអ្វីមួយអំពីកិច្ចព្រមព្រៀងនេះ ពីអ្នកតែម្នាក់។ វាមិនដែលលុបចោលកិច្ចព្រមព្រៀងទេ៖ ការពិនិត្យបង្ហាញវានៅក្បែរកិច្ចព្រមព្រៀង ជាការពិតមួយ។",
  "notice_l": "ការជូនដំណឹងរបស់អ្នក", "notice_press": "ចុចការជូនដំណឹងនៅ sign.333.eco",
  "notme_p": "ប្រសិនបើការចុចក្នុងនាមអ្នកមិនមែនជារបស់អ្នក ឧទាហរណ៍ធ្វើដោយទូរសព្ទដែលត្រូវគេលួច សូមនិយាយដូច្នេះដោយ passkey មួយទៀតរបស់អ្នក។ ការពិនិត្យបង្ហាញវានៅក្បែរកំណត់ត្រានោះ ជាការពិតមួយ។ វាមិនដែលសម្រេចថាអ្នកណាត្រូវទេ។",
  "which_l": "ការចុច", "which_v": "កំណត់ត្រា 61,377 · ១២ មករា ២០២៧", "what_l": "អ្វីដែលបានកើតឡើង (ស្រេចចិត្ត)",
  "other_pk": "ចុចដោយ passkey មួយទៀតរបស់អ្នក", "remove_first": "ប្រសិនបើទូរសព្ទត្រូវគេយក សូមដក passkey របស់វានៅ sign.333.eco ផងដែរ។",
  "disowns": "វានិយាយថាការចុចនៃកំណត់ត្រា {0} មិនមែនជារបស់ពួកគេទេ។",
  "side_h": "នៅក្បែរគ្នា", "side_p": "បង្ហាញវាទៅ Ben។ ទូរសព្ទរបស់គាត់បើកសេចក្ដីព្រាងដដែល។",
  "side_code": "ទូរសព្ទទាំងពីរបង្ហាញពាក្យបួនដដែល។ សូមអានវាឱ្យគ្នាទៅវិញទៅមក មុនពេលអ្នកចុច។",
  "side_fine": "កូដដំណើរការតែពេលទំព័រនេះបើកប៉ុណ្ណោះ។",
  "pk_h": "របៀបពិនិត្យកិច្ចព្រមព្រៀងនេះ ដោយមិនត្រូវការយើង",
  "pk_lede": "ឯកសារនេះមានកិច្ចព្រមព្រៀងដែលមនុស្សពីរនាក់បានចុច និងអ្វីៗទាំងអស់ដែលត្រូវការដើម្បីពិនិត្យវា ដោយគ្មានអ៊ីនធឺណិត ច្រើនឆ្នាំខាងមុខ។",
  "pk_in_h": "អ្វីដែលមានក្នុងឯកសារ",
  "pk_in": ("អត្ថបទ ដូចដែលអ្នកទាំងពីរបានចុចពិតប្រាកដ", "ភស្តុតាងនៃការចុចនីមួយៗ",
            "passkey ណាខ្លះដែលទំព័ររបស់ភាគីនីមួយៗបានបង្ហាញ នៅពេលចុច",
            "ភស្តុតាងរបស់កំណត់ហេតុសាធារណៈថាវាមានការចុចទាំងពីរ និងចំណុចត្រួតពិនិត្យរបស់វា",
            "ត្រាពេលវេលាលើចំណុចត្រួតពិនិត្យនោះ (OpenTimestamps និង RFC 3161)", "ការបញ្ចប់ ឬការជូនដំណឹងណាមួយ ដែលម្នាក់ក្នុងចំណោមពួកគេបានចុចពេលក្រោយ"),
  "pk_how_h": "របៀបពិនិត្យវា",
  "pk_how": ("ដំឡើងកម្មវិធីពិនិត្យបើកចំហ៖ npm install @333eco/origin-verify",
             "ដំណើរការវាលើឯកសារនេះ។ វាអានអត្ថបទ ពិនិត្យការចុចនីមួយៗ និងភស្តុតាងរបស់កំណត់ហេតុ ហើយមិនត្រូវការភ្ជាប់មកយើងទេ។",
             "វាប្រាប់អ្វីដែលវារកឃើញ ជាពាក្យសាមញ្ញ។"),
  "pk_shows_h": "អ្វីដែលវាបង្ហាញ",
  "pk_shows": "ថា passkey ពីរបានចុចលើពាក្យពិតប្រាកដទាំងនេះ តាមលំដាប់នេះ និងនៅនាទីទាំងនេះ ហើយ passkey ណាខ្លះដែលទំព័ររបស់ភាគីនីមួយៗបាននិយាយថាបានបង្ហាញនៅពេលនោះ។",
  "pk_never_h": "អ្វីដែលវាមិនដែលបង្ហាញ",
  "pk_never": "អ្នកណាជាអ្នកកាន់ passkey ណាមួយ ឬថាភាគីទាំងពីរជាមនុស្សដែលមានឈ្មោះនោះ។ ថាការព្រមព្រៀងនោះយុត្តិធម៌ ពិត ឬស្របច្បាប់ ឬថាមានអ្វីត្រូវបានប្រគល់ ឬបង់ហើយឬនៅ។",
  "pk_by": "HeartBank® បានសរសេរទំព័រនេះ។ ភាគីទាំងពីរបានសរសេរកិច្ចព្រមព្រៀង។",
  "s_code": "ពាក្យបួននេះមកពីអត្ថបទ។ agreement.333.eco បង្ហាញពាក្យបួនដដែល។",
  "other_way": "អ្នកបានចូលតាមវិធីផ្សេង។ ដើម្បីប្រាប់អាយុរបស់អ្នកសម្រាប់កិច្ចព្រមព្រៀង សូមចាកចេញ រួចចូលវិញដោយ passkey ដែលអ្នកប្រើចុច។",
  "f_parse": "anything §3.4 cannot parse", "f_signer": "a business party: its signer list",
  "x_tab": "B-Agreement", "x_empty_h": "ពិនិត្យ B-Agreement មួយ",
  "x_empty_lede": "តំណរបស់កិច្ចព្រមព្រៀងមានអត្ថបទ និងភស្តុតាងរបស់វា។ សូមបើកតំណដែលគេបានផ្ដល់ឱ្យអ្នក ឬបិទភ្ជាប់វានៅទីនេះ។",
  "x_field": "តំណរបស់កិច្ចព្រមព្រៀង", "x_file": "ឬជ្រើសរើសឯកសារកិច្ចព្រមព្រៀងដែលអ្នកបានរក្សាទុក",
  "x_never_h": "អ្វីដែលការពិនិត្យនេះមិនដែលមើល",
  "x_never_p": "ថាការព្រមព្រៀងនោះយុត្តិធម៌ ពិត ឬស្របច្បាប់ អ្នកណាជាអ្នកកាន់ passkey ណាមួយ ឬថាមានអ្វីត្រូវបានប្រគល់ ឬបង់ហើយឬនៅ។ វាពិនិត្យថា passkey ណាខ្លះបានចុចលើពាក្យពិតប្រាកដទាំងនេះ និងពេលណា។",
  "x_h": "B-Agreement មួយ", "x_lede": "អត្ថបទពិតប្រាកដដែលបានចុច ដែលបានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នកមុននេះ។",
  "x_signer": "បានចុចជំនួស #examplecafe ដោយ @example Ben Example ម្ចាស់។ ថាតើ @example មាននៅក្នុងបញ្ជីមនុស្សដែលអាចចុចជំនួស #examplecafe ឬទេ៖ {0}។",
  "x_fp": "ស្នាមម្រាមដៃ (SHA-256)", "x_p1": "ការចុចរបស់ភាគីទី ១", "x_p2": "ការចុចរបស់ភាគីទី ២",
  "x_open_utc": "១៥ មករា ២០២៧ ម៉ោង 12:00 (UTC)",
  "x_fine3": "វាបង្ហាញថា passkey បានចុចលើពាក្យទាំងនេះ មិនមែនថាមនុស្សម្នាក់បានធ្វើទេ។",
  "x_rows_h": "អ្វីដែលការពិនិត្យអាចនិយាយ",
  "x_rows_p": "បន្ទាត់នីមួយៗគឺជាការរកឃើញមួយ ដែលបង្ហាញនៅក្បែរកិច្ចព្រមព្រៀងដែលវានិយាយអំពី។ វាជាការពិត មិនដែលជាសាលក្រមទេ។",
  "x_down_p": "កំណត់ហេតុសាធារណៈ ឬបញ្ជីឈ្មោះមិនបានឆ្លើយ ដូច្នេះគ្មានអ្វីនៅទីនេះនិយាយថាវាល្អទេ។ សូមព្យាយាមម្ដងទៀតបន្តិចក្រោយ។",
},
}
for _l in ("en", "km"):
    assert not set(COPIED[_l]) & set(NEW[_l]), "a key is both copied and new"
assert set(NEW["en"]) == set(NEW["km"]) and set(COPIED["en"]) == set(COPIED["km"]), "the two languages carry different keys"
DT = {l: dict(COPIED[l], **NEW[l]) for l in ("en", "km")}

PLACEHOLDER = "[ PLACEHOLDER: word list owed ]"   # the match code's word list is not chosen (SPEC §17): never a real word drawn

# ── icons and spot drawings (flat, from the tokens; ⛔ no emblem, no seal, no ribbon) ────────────────────────────────────────────
ICONS = {
    "bell": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"></path><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"></path></svg>',
    "key": '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M13 12h9M19 12v4M16 12v3" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
    "lock": '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "file": '<svg width="26" height="32" viewBox="0 0 30 36" aria-hidden="true"><path d="M3 2h16l8 8v24H3z" fill="var(--surface-2)" stroke="var(--line-strong)" stroke-width="1.5" stroke-linejoin="round"/><path d="M19 2v8h8" fill="none" stroke="var(--line-strong)" stroke-width="1.5"/><path d="M8 18h14M8 23h14M8 28h9" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></svg>',
}


def _sheet(x, y, w=26, h=34):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="var(--surface)" stroke="var(--line-strong)" stroke-width="1.5"/>' % (x, y, w, h)
            + "".join('<path d="M%s %s h%s" stroke="var(--line-strong)" stroke-width="2" stroke-linecap="round"/>' % (x + 5, y + 8 + 6 * k, w - 10 - (k % 2) * 5)
                      for k in range(4)))


def _key(cx, cy, s=1.0, col="var(--accent)"):
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="-5" cy="0" r="4.5" fill="none" stroke="%s" stroke-width="2.4"/>'
            '<path d="M-0.5 0h10M6.5 0v3.5M3.5 0v2.8" stroke="%s" stroke-width="2.4" stroke-linecap="round"/></g>' % (cx, cy, s, col, col))


def spot(kind):
    """One small drawing per card (Default 5). ⛔ No B-Emblem anywhere in a body: the mark lives only in the site's chrome."""
    if kind == "hero":     # two drawn people, one sheet between them, a key each
        return ('<svg class="spot ag-hero" width="350" height="120" viewBox="0 0 350 120" aria-hidden="true">'
                + person(70, 62, "var(--accent)", "#c68b59", "#2b2118", "bun", 1.1)
                + person(280, 62, "#6b7a99", "#8d5a3b", "#1d1612", "cap", 1.1)
                + _sheet(156, 30, 38, 54) + _key(122, 104, 1.1) + _key(236, 104, 1.1) + '</svg>')
    s = ['<svg class="spot" width="56" height="40" viewBox="0 0 56 40" aria-hidden="true">']
    if kind == "write":
        s += [_sheet(6, 3), '<path d="M38 30 L50 8 L54 10 L42 32 Z" fill="var(--accent)"/><path d="M38 30 l-1 6 5-4" fill="var(--ink-dim)"/>']
    elif kind == "press":
        s += [_sheet(15, 3), _key(10, 30, .9), _key(48, 30, .9)]
    elif kind == "hold":
        s += [_sheet(3, 5, 22, 30), _sheet(31, 5, 22, 30)]
    elif kind == "limit":
        s += [_sheet(4, 3), '<circle cx="40" cy="22" r="9" fill="none" stroke="var(--ink-dim)" stroke-width="2.4"/>',
              '<path d="M46.5 28.5 L53 35" stroke="var(--ink-dim)" stroke-width="2.8" stroke-linecap="round"/>']
    elif kind == "two":
        s += ['<rect x="4" y="4" width="18" height="32" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<rect x="34" y="4" width="18" height="32" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<path d="M24 20 h8" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="2 3"/>']
    s.append('</svg>')
    return "".join(s)


# ── drawing helpers ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def _(d, k, *a):
    s = d[k]
    return s.format(*a) if a else s


def _a(text, href, cls="link"):
    """A link, drawn inert: the address is kept in data-href, so a tap on a public drawing reaches no live page."""
    return '<span class="%s" data-href="%s">%s</span>' % (cls, html.escape(href, quote=True), text)


def card(inner, kind=None, cls=""):
    return '<div class="card%s">%s%s</div>' % (" " + cls if cls else "", spot(kind) if kind else "", inner)


def btn(text, ghost=False, key=False, off=False):
    return '<button class="btn%s%s"%s>%s%s</button>' % (" ghost" if ghost else "", " ag-off" if off else "", ' disabled' if off else "",
                                                       ICONS["key"] if key else "", text)


def h1(text, lede=""):
    return '<h1 class="ag-h1">%s</h1>%s' % (text, '<p class="lede">%s</p>' % lede if lede else "")


def fine(text):
    return '<p class="fine">%s</p>' % text


def stmt(s):
    """The whole text, exactly as pressed: plain text in one box (Sign's .agreement-text), never markup, never a mark."""
    return '<pre class="ag-text">%s</pre>' % html.escape(s, quote=False)


def field(label, value="", hint="", locked=False, mono=False, area=False):
    v = value or "&nbsp;"
    cls = "ag-in" + (" mono" if mono else "") + (" ag-area" if area else "") + (" ag-locked" if locked else "")
    return ('<div class="ag-f1"><div class="ag-lbl">%s</div><div class="%s">%s%s</div>%s</div>'
            % (label, cls, (ICONS["lock"] + " ") if locked else "", v, '<p class="ag-hint">%s</p>' % hint if hint else ""))


def group(title, rows):
    return '<div class="ag-sh">%s</div><div class="ag-group">%s</div>' % (title, "".join('<div class="ag-r">%s</div>' % r for r in rows))


def chips(labels, on=None):
    return '<div class="chips">%s</div>' % "".join('<span class="chip%s">%s</span>' % (" on" if i == on else "", x) for i, x in enumerate(labels))


def code_words(d):
    """The match code (SPEC §17): four words from the text. Its word list is owed, so four marked blanks, never real words."""
    return ('<div class="ag-code"><div class="ag-lbl">%s</div><div class="ag-words">%s</div><div class="ag-ph">%s</div></div>'
            % (d["code_l"], " · ".join('<span class="ag-w">[ word ]</span>' for _w in range(4)), PLACEHOLDER))


def leg(ok, title, *body):
    cls = "ag-ok" if ok is True else "ag-bad" if ok is False else "ag-q"
    return '<div class="ag-leg"><b class="%s">%s</b>%s</div>' % (cls, title, "".join("<p>%s</p>" % b for b in body if b))


def open_until(d):
    return '<p class="ag-open"><span>%s</span> %s</p>' % (d["open_l"], d["open_v"])


# ── agreement.333.eco: the composer ───────────────────────────────────────────────────────────────────────────────────────────
def AG1(t, d):
    cards = "".join(card('<h2>%s</h2><p>%s</p>' % (d[h], d[p]), k) for h, p, k in
                    (("c1h", "c1p", "write"), ("c2h", "c2p", "press"), ("c3h", "c3p", "hold"), ("c4h", "c4p", "limit")))
    return (spot("hero") + h1(d["door_h"], d["public"]) + btn(d["start"]) + fine(d["haslink"]) + '<div class="ag-gap"></div>' + cards
            + '<p class="ag-scope">%s</p>' % d["scope"])


def _who_you(d):
    return group(d["you_sh"], [field(d["id_you"], ANA, mono=True), field(d["ln_you"], "Ana Example", d["ln_hint"])])


def AG2(t, d):
    them = group(d["them_sh"], [field(d["id_them"], BEN, mono=True), field(d["ln_them"], d["ln_locked"], locked=True)])
    return (h1(d["who_h"]) + _who_you(d) + them + '<p class="ag-more">%s ›</p>' % d["biz_link"] + fine(d["two_people"]) + btn(d["next"]))


def AG2b(t, d):
    biz = group(d["biz_sh"], [field(d["tag_l"], CAFE, mono=True), field(d["tag_ln"], d["ln_locked"], locked=True),
                              field(d["presser"], BEN, mono=True), field(d["ln_them"], d["ln_locked"], locked=True),
                              field(d["role_l"], d["ln_locked"], locked=True)])
    return h1(d["who_h"]) + _who_you(d) + biz + card('<p class="ag-p">%s</p>' % d["biz_note"], "two") + btn(d["next"])


def _side(d, who, kind, text):
    return ('<div class="ag-sh">%s</div><div class="ag-group"><div class="ag-r">%s%s</div></div>'
            % (d[who], chips(d["kinds"], kind), '<div class="ag-in ag-area">%s</div>' % text if text else '<div class="ag-in ag-area">&nbsp;</div>'))


A_GIVES = 'A non-exclusive license to print the photograph "Dawn on the river" on the menus of Ben\'s cafe, for one year from the second press.'
B_GIVES = "USD 120, paid within 7 days of the second press."


def AG3(t, d):
    return (h1(d["gives_h"]) + _side(d, "gives_a", 3, A_GIVES) + _side(d, "gives_b", 0, B_GIVES)
            + group(d["terms_l"], ['<div class="ag-in ag-area">&nbsp;</div>']) + fine(d["own_words"]) + fine(d["both_sides"]) + btn(d["next"]))


def _filerow():
    return ('<div class="ag-file">%s<div><div class="t mono">dawn-on-the-river.jpg</div><div class="s mono">%s</div></div></div>'
            % (ICONS["file"], short(PHOTO_SHA)))


def AG4(t, d):
    when = ('<div class="ag-lbl">%s</div><div class="ag-two"><div class="ag-in">%s</div><div class="ag-in">%s</div></div>'
            '<p class="ag-zone">%s</p><p class="ag-hint">%s</p>' % (d["open_l"], d["open_date"], d["open_time"], d["open_zone"], d["open_hint"]))
    return (h1(d["det_h"]) + group(d["open_l"], [when]) + group(d["lang_l"], [chips(d["langs"], 0)])
            + group(d["files_l"], [_filerow() + '<p class="ag-hint">%s</p>' % d["files_hint"]]) + btn(d["make"]))


def _summary(d, p2=P2):
    return ('<dl class="ag-kv"><dt>%s</dt><dd>License to print one photograph</dd><dt>%s</dt><dd class="mono">%s</dd>'
            '<dt>%s</dt><dd class="mono">%s</dd><dt>%s</dt><dd>%s</dd></dl>' % (d["title_l"], d["p1_l"], P1, d["p2_l"], p2, d["open_l"], d["open_v"]))


def AG5(t, d):
    return (h1(d["send_h"], d["send_lede"]) + card(_summary(d)) + card('<p class="ag-p">%s</p>' % d["send_ben"], "two")
            + '<p class="ag-link mono">%s</p>' % _a(l_draft(STMT_C2C)[8:56] + "…", l_draft(STMT_C2C))
            + btn(d["share_link"]) + btn(d["copy_link"], ghost=True))


def AG5b(t, d):    # Ben opens the draft: he types only his own legal name; Ana's is locked to him
    p1 = group(d["p1_l"], [field(d["id_them"], ANA, mono=True), field(d["ln_them"], "Ana Example", d["locked_other"], locked=True)])
    p2 = group(d["p2_l"], [field(d["id_you"], BEN, mono=True), field(d["ln_you"], "", d["ln_hint"])])
    gives = group(d["gives_h"], ['<div class="ag-lbl">%s</div><p class="ag-p">%s</p>' % (d["gives_a"], A_GIVES),
                                 '<div class="ag-lbl">%s</div><p class="ag-p">USD 150, paid within 7 days of the second press.</p>' % d["gives_b"]])
    return (h1(d["draft_h"], d["draft_note"]) + p1 + p2 + gives + open_until(d) + btn(d["ready_btn"]) + btn(d["suggest"], ghost=True))


def AG6(t, d):
    diff = ('<p class="ag-p">%s</p><div class="ag-diff"><del>USD 150, paid within 7 days of the second press.</del>'
            '<ins>%s</ins></div>' % (d["back_changed"], B_GIVES))
    return (h1(d["back_h"]) + card('<p class="ag-p">%s</p>' % d["back_name"]) + card(diff) + fine(d["reread"])
            + btn(d["ready_btn"]) + btn(d["change_btn"], ghost=True))


def AG7(t, d):
    return (h1(d["ready_h"], d["ready_lede"]) + stmt(STMT_C2C) + code_words(d) + '<p class="ag-hint">%s</p>' % d["code_p"]
            + open_until(d) + card('<p class="ag-p">%s</p>' % d["first"])
            + _a(ICONS["key"] + d["press_at"], l_sign(STMT_C2C, 1), "btn"))


def AG8(t, d):
    form = _side(d, "gives_a", 3, A_GIVES) + _side(d, "gives_b", None, "")
    return (h1(d["empty_h"]) + form + card('<p class="ag-p">%s</p>' % d["empty_p"], cls="ag-note")
            + _a(d["thank_instead"], THANK, "btn ghost") + btn(d["add_side"], ghost=True) + fine(d["cant_press"]))


def AG9(t, d):
    form = _side(d, "gives_a", 0, "USD 1,000 now.") + _side(d, "gives_b", 0, "USD 1,000 on 1 March 2027.")
    return (h1(d["mm_h"]) + form + card('<p class="ag-p">%s</p><p class="ag-p">%s</p>' % (d["mm_p"], _a(d["mm_promise"], PROMISE)), cls="ag-note")
            + btn(d["mm_change"], ghost=True))


def AG10(t, d):
    radios = ('<div class="ag-radio on"><i></i><span>%s</span></div><div class="ag-radio"><i></i><span>%s</span></div>'
              % (d["langs"][0], d["langs"][1]))
    return (h1(d["two_h"], d["two_p"]) + group(d["lang_l"], [chips(d["langs"], 2)]) + group(d["governs_q"], [radios])
            + fine(d["translation"]) + '<div class="ag-sh">%s</div>' % d["preview_l"] + stmt(STMT_2L))


def AG11(t, d):
    return (h1(d["saved_h"], d["saved_lede"]) + open_until(d)
            + card('<h2>%s</h2><p>%s</p>' % (d["copy_h"], d["copy_p"]), "hold") + '<p class="ag-limit">%s</p>' % d["limit"]
            + btn(d["save_ag"]) + _a(d["send_ben2"], l_draft(STMT_C2C), "btn ghost")
            + '<div class="ag-sep"></div><p class="ag-more">%s</p>' % d["withdraw"] + fine(d["withdraw_fine"]))


def AG12(t, d):
    return (h1(d["from_h"]) + card(leg(True, d["pressed_ok"])) + open_until(d) + stmt(STMT_C2C) + code_words(d)
            + '<p class="ag-read">%s</p>' % d["read_all"]
            + _a(ICONS["key"] + d["press_at"], l_sign(STMT_C2C, 2), "btn") + btn(d["change_btn"], ghost=True))


def AG13(t, d):
    diff = ('<div class="ag-diff"><del>%s</del><ins>USD 100, paid within 7 days of the second press.</ins></div>' % B_GIVES)
    return (h1(d["new_h"]) + card('<p class="ag-p">%s</p>' % d["new_p"], cls="ag-note") + card(diff) + stmt(STMT_NEW)
            + _a(ICONS["key"] + d["new_press"], l_sign(STMT_NEW, 2), "btn") + btn(d["undo"], ghost=True))


def _outcome(d, ok, line, *more):
    return card(leg(ok, line, *more))


def AG14(t, d):
    later = ('<div class="ag-sh">%s</div><div class="ag-group"><div class="ag-r ag-lk">%s ›</div><div class="ag-r ag-lk">%s ›</div>'
             '<div class="ag-r ag-lk">%s ›</div></div>' % (d["after_sh"], d["end_both"], d["notice_btn"], d["notme"]))
    return (h1(d["both_h"]) + _outcome(d, True, _(d, "r_both", P1, REC["ana"], P2, REC["ben"])) + btn(d["save_ag"])
            + _a(d["check_at"], l_check(STMT_C2C), "btn ghost") + card('<h2>%s</h2><p>%s</p>' % (d["shows_h"], d["shows_p"]), "limit") + later)


def AG15(t, d):
    return (h1(d["lapsed_h"]) + _outcome(d, None, _(d, "r_lapsed", P1, P2)) + '<p class="ag-p">%s</p><p class="ag-p">%s</p>' % (d["lapsed_was"], d["lapsed_p"])
            + btn(d["new_offer"]))


def AG16(t, d):
    return h1(d["wd_h"]) + _outcome(d, None, _(d, "r_withdrawn", P1, REC["wd"], P2)) + '<p class="ag-p">%s</p>' % d["wd_p"]


def AG17(t, d):
    return h1(d["one_h"]) + _outcome(d, False, d["r_same"]) + '<p class="ag-p">%s</p>' % d["one_p"]


def AG18(t, d):
    return (h1(d["end_h"], d["end_p"]) + group(d["why_l"], ['<div class="ag-in ag-area">The year is over and both sides are done.</div>'])
            + _a(ICONS["key"] + d["end_press"], "https://sign.333.eco/agreement#s=Yi1hZ3JlZW1lbnQtZW5kL3YxCmFncmVlbWVudDog&i=1", "btn")
            + fine(d["end_fine"]))


def AG19(t, d):
    return h1(d["ended_h"]) + _outcome(d, True, _(d, "r_ended", REC["end1"], REC["end2"])) + '<p class="ag-p">%s</p>' % d["end_fine"]


def AG20(t, d):
    return (h1(d["notice_h"], d["notice_p"]) + group(d["notice_l"], ['<div class="ag-in ag-area">The menus were reprinted on 1 March 2027.</div>'])
            + _a(ICONS["key"] + d["notice_press"], "https://sign.333.eco/agreement#s=Yi1hZ3JlZW1lbnQtbm90aWNlL3YxCmFncmVl&i=2", "btn")
            + '<div class="ag-sep"></div>' + _outcome(d, True, _(d, "r_notice", P2, REC["note"])))


def AG21(t, d):
    return (h1(d["notme"], d["notme_p"]) + group(d["which_l"], ['<div class="ag-in">%s</div>' % d["which_v"]])
            + group(d["what_l"], ['<div class="ag-in ag-area">&nbsp;</div>'])
            + _a(ICONS["key"] + d["other_pk"], "https://sign.333.eco/agreement#s=Yi1hZ3JlZW1lbnQtbm90aWNlL3YxCmFncmVl&i=2", "btn")
            + fine(d["remove_first"]) + '<div class="ag-sep"></div>'
            + _outcome(d, True, _(d, "r_notice", P2, REC["note"]), _(d, "disowns", REC["ben"])))


def AG22(t, d):
    return (h1(d["side_h"], d["side_p"]) + '<div class="ag-qr">%s</div>' % QR(200) + code_words(d) + '<p class="ag-hint">%s</p>' % d["side_code"]
            + fine(d["side_fine"]))


def AG23(t, d):
    li = lambda xs, tag="ul": "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % x for x in xs), tag)
    how = list(d["pk_how"])
    how[0] = how[0].replace("npm install @333eco/origin-verify", '<code>npm install @333eco/origin-verify</code>')
    return ('<article class="ag-packet">' + h1(d["pk_h"], d["pk_lede"])
            + '<h2>%s</h2>%s<h2>%s</h2>%s<h2>%s</h2><p>%s</p><h2>%s</h2><p>%s</p><p class="fine">%s</p></article>'
            % (d["pk_in_h"], li(d["pk_in"]), d["pk_how_h"], li(how, "ol"), d["pk_shows_h"], d["pk_shows"], d["pk_never_h"], d["pk_never"], d["pk_by"]))


# ── sign.333.eco/agreement, as built (sign 70bc60b public/agreement.html + agreement.js) ─────────────────────────────────────────
def _press(d, band="", code=False, msg="", go_off=False):
    who = ('<dl class="ag-who"><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s (owner)</dd></dl>'
           % (d["s_as"].replace("{i}", "2"), P2B, d["s_forTag"], "@example Ben Example"))
    match = (code_words(d) + '<p class="ag-hint">%s</p>' % d["s_code"]) if code else ""
    return ('<h1 class="ag-h1">%s</h1><p class="ag-frame">%s</p>%s%s%s<p class="ag-read">%s</p>%s%s%s%s%s%s'
            % (d["s_title"], d["s_frame"], stmt(STMT_VECTOR), match, who, d["s_read"], fine(d["s_privacy"]), fine(d["s_public"]),
               btn(d["s_go"], key=True, off=go_off), btn(d["s_new"], ghost=True), band,
               '<p class="ag-msg" role="status">%s</p>' % msg if msg else ""))


def AG30(t, d):
    return _press(d)


def AG31(t, d):
    return _press(d, code=True)


def AG32(t, d):
    return _press(d, band='<p class="card ag-note ag-band">%s %s</p>' % (d["s_bandNeeded"], _a(d["s_bandGo"], "https://login.333.eco/age?to=https%3A%2F%2Fsign.333.eco%2Fagreement")))


def _age_card(d, form=True):
    radios = '<div class="ag-radio"><i></i><span>%s</span></div><div class="ag-radio"><i></i><span>%s</span></div>' % (d["age_yes"], d["age_no"])
    return card('<p class="ag-p" style="margin-top:0">%s</p>%s%s' % (d["age_once_p"], radios, btn(d["cont"])))


def AG33(t, d):    # the sandbox only: the same question on Sign's own page, in place of the trip to login (none in the sandbox)
    # where production shows the band note (after a press refused for want of an age), the sandbox asks login's own question
    return _press(d, band='<div class="ag-sbq"><h2>%s</h2>%s%s</div>' % (d["age_h"], _age_card(d), fine(d["age_later"])))


def AG34(t, d):
    return _press(d, msg=d["s_notAdult"], go_off=True)


def AG35(t, d):
    kv = ('<dl class="ag-who"><dt>%s</dt><dd class="mono">61377</dd><dt>%s</dt><dd>%s</dd></dl>'
          % (d["s_recordNo"], d["s_at"], "1/12/2027, 3:42:10 PM" if d is DT["en"] else "12/1/2027 15:42:10"))
    back = "https://agreement.333.eco/draft#s=%s&p2=eyJraW5kIjoiYi1vcmlnaW4tcHJvb2Yi" % b64u(STMT_VECTOR)[:40]
    return ('<h1 class="ag-h1">%s</h1><p class="lede">%s</p>%s%s%s%s%s' % (d["s_done"], d["s_doneLede"], btn(d["s_save"]), fine(d["s_saveNote"]),
                                                                       _a(d["s_back"], back, "btn ghost"), fine(d["s_backNote"]), kv))


# ── login.333.eco/age (login e62e324 src/age.ts ask()) ────────────────────────────────────────────────────────────────────────
def AG40(t, d):
    return '<h1 class="ag-h1">%s</h1>%s%s' % (d["age_h"], _age_card(d), fine(d["age_later"]))


def AG41(t, d):
    return '<p class="note ag-oneline" role="status">%s</p>' % d["other_way"]


# ── explorer.333.eco/agreement (the B-Agreement tab) ───────────────────────────────────────────────────────────────────────────
def _x_empty(d):
    form = ('<div class="ag-xform"><div class="ag-in mono ag-ph-in">https://explorer.333.eco/agreement#…</div><span class="btn ag-xbtn">%s</span></div>'
            % d["x_check"])
    return (h1(d["x_empty_h"], d["x_empty_lede"]) + card('<div class="ag-lbl">%s</div>%s<p class="ag-more">%s</p>' % (d["x_field"], form, d["x_file"]))
            + card('<h2>%s</h2><p>%s</p>' % (d["x_never_h"], d["x_never_p"]), "limit"))


def AG50(t, d):
    return _x_empty(d)


def _x_both(d, desk=False):
    found = leg(True, _(d, "r_both", P1, REC["ana"], P2B, REC["ben"]), _(d, "x_signer", d["r_notchecked"]))
    kv = ('<dl class="ag-kv"><dt>%s</dt><dd>License to print one photograph</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>en</dd>'
          '<dt>%s</dt><dd class="mono">%s</dd><dt>%s</dt><dd class="mono">%s</dd><dt>%s</dt><dd class="mono">%s</dd></dl>'
          % (d["title_l"], d["open_l"], d["x_open_utc"], d["lang_l"], d["x_fp"], short(VECTOR_SHA, 8), d["x_p1"], short(VECTOR_D[0], 6),
             d["x_p2"], short(VECTOR_D[1], 6)))
    fine_ = fine(d["x_fine12"] + " " + d["x_fine3"])
    never = card('<h2>%s</h2><p>%s</p>' % (d["x_never_h"], d["x_never_p"]), "limit")
    if desk:
        return (h1(d["x_h"], d["x_lede"]) + card(found) + '<div class="ag-cols"><div>%s</div><div>%s%s%s</div></div>'
                % (stmt(STMT_VECTOR), card(kv), never, fine_))
    return h1(d["x_h"], d["x_lede"]) + card(found) + card(kv) + stmt(STMT_VECTOR) + never + fine_


def AG51(t, d):
    return _x_both(d)


ROWS = [  # (the finding's label, ok, the sentence)
    ("f_both", True, lambda d: _(d, "r_both", P1, REC["ana"], P2, REC["ben"])),
    ("f_offer", None, lambda d: _(d, "r_offer", P1, REC["ana"], P2)),
    ("f_withdrawn", None, lambda d: _(d, "r_withdrawn", P1, REC["wd"], P2)),
    ("f_lapsed", None, lambda d: _(d, "r_lapsed", P1, P2)),
    ("f_notconf", None, lambda d: (_(d, "r_notconf", BEN), d["x_nc_p"])),     # the §9.6 sentence, then explorer's own detail beneath it
    ("f_same", False, lambda d: d["r_same"]),
    ("f_ended", True, lambda d: _(d, "r_ended", REC["end1"], REC["end2"])),
    ("f_notice", True, lambda d: _(d, "r_notice", P2, REC["note"])),
    ("f_chain", True, lambda d: d["r_chain"]),
    ("f_down", None, lambda d: d["r_down"]),
    ("f_parse", False, lambda d: d["r_parse"]),
    ("f_signer", None, lambda d: _(d, "x_signer", d["r_notchecked"])),
]


def AG52(t, d):
    return (h1(d["x_rows_h"], d["x_rows_p"]) + '<div class="ag-rows">%s</div>'
            % "".join('<div class="ag-k">%s</div>%s' % (d[k], card(leg(ok, *((lambda r: r if isinstance(r, tuple) else (r,))(f(d)))))) for k, ok, f in ROWS))


def AG53(t, d):
    return h1(d["x_h"]) + card(leg(None, d["r_down"], d["x_down_p"])) + card('<h2>%s</h2><p>%s</p>' % (d["x_never_h"], d["x_never_p"]), "limit")


def AG50D(t, d):
    return _x_empty(d)


def AG51D(t, d):
    return _x_both(d, desk=True)


SCREENS = [  # (id, page, title, render(t, d)), in the order the two parties walk it
    ("AG1", "agreement", "agreement.333.eco · the front door (what it is, the public line)", AG1),
    ("AG2", "agreement", "Compose · who's agreeing, person to person (each types only their own legal name)", AG2),
    ("AG2b", "agreement", "Compose · a business party: its #tag and the person who presses for it", AG2b),
    ("AG3", "agreement", "Compose · what each of you gives, and other terms", AG3),
    ("AG4", "agreement", "Compose · open until (its time zone said), language, files by fingerprint", AG4),
    ("AG5", "agreement", "The draft link, out to the other party (nothing recorded while drafting)", AG5),
    ("AG5b", "agreement", "The other party opens the draft: types only their own legal name, the other's locked", AG5b),
    ("AG6", "agreement", "The draft back: what the other party changed", AG6),
    ("AG7", "agreement", "Ready: the whole text as pressed, the match code (word list owed)", AG7),
    ("AG8", "agreement", "Refused: a side left empty is a gift (a thank instead)", AG8),
    ("AG9", "agreement", "Refused: money for money (B-Promise instead)", AG9),
    ("AG10", "agreement", "Two languages: both in the text, and which one controls", AG10),
    ("AG11", "agreement", "After the first press: the copies, and the honest limit said once", AG11),
    ("AG12", "agreement", "The other party opens the link: the offer, checked", AG12),
    ("AG13", "agreement", "An edit is a new offer, never an acceptance", AG13),
    ("AG14", "agreement", "Accepted: both pressed", AG14),
    ("AG15", "agreement", "Lapsed: the second press came after open-until (a fact, never a clock)", AG15),
    ("AG16", "agreement", "Withdrawn before the second press", AG16),
    ("AG17", "agreement", "One passkey or one name on both sides: not an agreement between two", AG17),
    ("AG18", "agreement", "Ending it: both press the end (drawn ahead: Sign presses only the agreement today)", AG18),
    ("AG19", "agreement", "Ended: both pressed its end", AG19),
    ("AG20", "agreement", "A notice from one party (drawn ahead), and how the check shows it", AG20),
    ("AG21", "agreement", "That wasn't me: a notice from the other passkey disowning a press (drawn ahead)", AG21),
    ("AG22", "agreement", "In person: a live code opens the draft on the other phone; the match code (word list owed)", AG22),
    ("AG23", "agreement", "The evidence packet's plain page: how to check it without us", AG23),
    ("AG30", "agreement", "sign.333.eco/agreement · the press, as built", AG30),
    ("AG31", "agreement", "sign.333.eco/agreement · the press with the match code (drawn ahead; word list owed)", AG31),
    ("AG32", "agreement", "sign.333.eco/agreement · the age needed: go to login.333.eco (production), as built", AG32),
    ("AG33", "agreement", "sign.333.eco/agreement · the sandbox's own age question (sandbox only, drawn ahead)", AG33),
    ("AG34", "agreement", "sign.333.eco/agreement · under 18: refused in one plain sentence, as built", AG34),
    ("AG35", "agreement", "sign.333.eco/agreement · pressed: the proof to save, the link back to /draft, as built", AG35),
    ("AG40", "agreement", "login.333.eco/age · the question, asked once, as built", AG40),
    ("AG41", "agreement", "login.333.eco/age · logged in without the passkey that presses: one plain line (drawn ahead)", AG41),
    ("AG50", "agreement", "explorer.333.eco/agreement · the tab, empty: how to check (never none found, no list)", AG50),
    ("AG51", "agreement", "explorer.333.eco/agreement · both pressed (the signer list: not checked), and what it never checks", AG51),
    ("AG52", "agreement", "explorer.333.eco/agreement · every finding of the check (b-poh-statements §9.6, word for word)", AG52),
    ("AG53", "agreement", "explorer.333.eco/agreement · couldn't be checked just now (never read as fine)", AG53),
]
DESKTOP = [
    ("AG50D", "agreement", "explorer.333.eco/agreement · the tab, empty, desktop", AG50D),
    ("AG51D", "agreement", "explorer.333.eco/agreement · both pressed, desktop", AG51D),
]
DARK = ("AG1", "AG30", "AG40", "AG51")          # one dark pass per surface (Default 6)
IDS = {s[0] for s in SCREENS} | {s[0] for s in DESKTOP}
PUBLIC = {"AG1"}                                # the front door alone is a public page with a share button (Default 8)
HOST = {sid: "composer" for sid in IDS}
HOST.update({s: "sign" for s in ("AG30", "AG31", "AG32", "AG33", "AG34", "AG35")})
HOST.update({s: "login" for s in ("AG40", "AG41")})
HOST.update({s: "explorer" for s in ("AG50", "AG51", "AG52", "AG53", "AG50D", "AG51D")})
HOST["AG23"] = "packet"                         # a page inside the file: no site chrome at all, so no mark
SANDBOX = {"AG33"}
CODE_ON = {"AG7", "AG12", "AG22", "AG31"}       # the boards that draw the match code, each a marked placeholder
SHOWS_STMT = {"AG7", "AG10", "AG12", "AG13", "AG30", "AG31", "AG32", "AG33", "AG34", "AG51", "AG51D"}

CSS = """
.ag-h1{font-size:28px;line-height:1.2;margin:12px 0 6px;letter-spacing:-.015em}
.ag-hero{display:block;margin:8px auto 4px}
.ag-gap{height:10px}
.ag-scope{font-size:14px;color:var(--ink-dim);margin:14px 0 0}
.ag-p{margin:0;color:var(--ink);font-size:14px}
.ag-p+.ag-p{margin-top:8px}
.ag-sh{font-size:13px;letter-spacing:.02em;color:var(--ink-dim);margin:18px 0 6px;text-transform:uppercase}
.km .ag-sh{text-transform:none;letter-spacing:0}
.ag-group{border:1px solid var(--line);border-radius:14px;background:var(--surface);overflow:clip}
.ag-r{padding:12px 14px;border-top:1px solid var(--line)}
.ag-r:first-child{border-top:0}
.ag-lk{color:var(--ink);font-size:16px}
.ag-f1+.ag-f1{margin-top:12px}
.ag-lbl{font-size:13px;color:var(--ink-dim);margin:0 0 4px}
.ag-in{border:1px solid var(--line-strong);border-radius:12px;padding:11px 13px;background:var(--bg);font-size:16px;color:var(--ink);overflow-wrap:anywhere}
.ag-in.mono{font-family:var(--font-mono);font-size:16px}
.ag-area{min-height:72px;line-height:1.45;margin-top:10px}
.ag-locked{background:var(--surface-2);color:var(--ink-dim);border-style:dashed;font-size:14px}
.ag-locked svg{vertical-align:-2px}
.ag-hint{font-size:13px;color:var(--ink-dim);margin:6px 0 0}
.ag-zone{font-size:14px;margin:8px 0 0;color:var(--ink)}
.ag-two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ag-file{display:flex;align-items:center;gap:12px}
.ag-file .t{font-size:14px}.ag-file .s{font-size:12px;color:var(--ink-dim)}
.ag-kv{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;margin:0;font-size:14px}
.ag-kv dt{color:var(--ink-dim)}.ag-kv dd{margin:0;overflow-wrap:anywhere}
.ag-link{font-size:13px;color:var(--ink-dim);margin:12px 0 0;overflow-wrap:anywhere}
.ag-diff{font-size:14px;margin-top:8px}
.ag-diff del{display:block;color:var(--ink-faint);text-decoration:line-through}
.ag-diff ins{display:block;text-decoration:none;border-left:3px solid var(--accent);padding-left:8px;margin-top:4px}
/* The agreement's text: one plain box, one thin line, no mark, nothing that reads as an official paper (SPEC §12 item 8) */
.ag-text{white-space:pre-wrap;overflow-wrap:anywhere;margin:0 0 12px;padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:var(--bg);
  font:inherit;font-size:16px;line-height:1.6;color:var(--ink)}   /* as Sign's .agreement-text (sign public/agreement.css) */
.ag-frame{margin:0 0 8px;font-size:14px;font-weight:600}
.ag-read{margin:14px 0;font-weight:600;font-size:15px}
.ag-who{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;margin:12px 0;font-size:14px}
.ag-who dt{color:var(--ink-dim)}.ag-who dd{margin:0;overflow-wrap:anywhere}
.ag-code{margin:4px 0 0}
.ag-words{display:flex;flex-wrap:wrap;gap:6px;align-items:center;color:var(--ink-dim)}
.ag-w{font:600 14px var(--font-mono);border:1px dashed var(--line-strong);border-radius:8px;padding:4px 8px;color:var(--ink-dim)}
.ag-ph{display:inline-block;margin-top:6px;font:600 12px var(--font-mono);color:var(--ink);background:var(--surface-2);border:1px dashed var(--ink-dim);border-radius:6px;padding:2px 6px}
.ag-open{font-size:14px;margin:12px 0;color:var(--ink)}
.ag-open span{color:var(--ink-dim)}
.ag-note{border-left:3px solid var(--accent)}
.ag-limit{font-size:14px;margin:4px 0 12px;color:var(--ink)}
.ag-sep{height:1px;background:var(--line);margin:18px 0 6px}
.ag-more{margin:12px 0 0;color:var(--accent);font-weight:600;font-size:15px}
.ag-msg{font-size:14px;margin:12px 0 0;color:var(--ink)}
.btn.ag-off{opacity:.6}
span.btn{box-sizing:border-box}
.btn svg{vertical-align:-3px;margin-right:6px}
.ag-band{font-size:14px;margin:12px 0 0}
.ag-sbq{margin:14px 0}
.ag-sbq h2{font-size:16px;margin:0 0 8px}
.ag-radio{display:flex;align-items:center;gap:10px;padding:10px 0;font-size:16px;border-top:1px solid var(--line)}
.ag-radio:first-of-type{border-top:0}
.ag-radio i{flex:none;width:20px;height:20px;border-radius:50%;border:2px solid var(--line-strong)}
.ag-radio.on i{border:6px solid var(--accent)}
.ag-oneline{margin:22px 0 0}
.ag-qr{display:grid;place-items:center;margin:6px 0 12px}
.ag-qr svg{background:#fff;border-radius:12px;padding:10px}
.ag-leg b{display:block;font-weight:650;font-size:15px;overflow-wrap:anywhere}
.ag-leg p{margin:4px 0 0;font-size:14px;color:var(--ink-dim);overflow-wrap:anywhere}
.ag-ok::before{content:"✓ ";color:var(--accent)}
.ag-bad::before{content:"✕ ";color:var(--ink-dim)}
.ag-q::before{content:"– ";color:var(--ink-dim)}
.ag-k{font:11px var(--font-mono);color:var(--ink-faint);margin:12px 0 4px}
.ag-xform{display:flex;gap:8px;align-items:stretch}
.ag-xform .ag-in{flex:1;min-width:0}
.ag-ph-in{color:var(--ink-faint)}
.ag-xbtn{width:auto;margin:0;padding:0 18px;display:inline-flex;align-items:center}
.ag-cols{display:grid;grid-template-columns:1.2fr 1fr;gap:24px;align-items:start}
/* the packet's page: a plain document, no chrome, no mark, no border that reads as an official paper */
.ag-packet h2{font-size:16px;margin:18px 0 6px}
.ag-packet p,.ag-packet li{font-size:15px;line-height:1.55}
.ag-packet ul,.ag-packet ol{padding-left:20px;margin:0}
.ag-packet code{font:13px var(--font-mono);background:var(--surface-2);padding:1px 4px;border-radius:4px;overflow-wrap:anywhere}
/* frames */
.ag-hd{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:18px 0 8px}
.ag-hd .hr{gap:8px}
.ag-bell{display:grid;place-items:center;width:30px;height:28px;color:var(--ink)}
.ag-out{display:inline-flex;align-items:center;height:28px;padding:0 11px;font-size:12px;border:1px solid var(--line-strong);border-radius:999px;color:var(--ink);white-space:nowrap}
.ag-xh{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:18px 0 8px}
.ag-xh .ag-name{font-weight:650;font-size:15px}
.ag-xshare{font-size:12px;border:1px solid var(--line-strong);border-radius:999px;padding:4px 10px;color:var(--ink)}
.ag-strip{display:flex;gap:2px;margin:2px -20px 10px;padding:0 20px;border-bottom:1px solid var(--line);overflow:hidden;white-space:nowrap;position:relative}
.ag-strip .in{display:flex;gap:2px;transform:translateX(var(--shift,0px))}
.ag-strip .in>span{padding:8px 10px;font-size:14px;font-weight:600;color:var(--ink-dim);border-bottom:2px solid transparent;margin-bottom:-1px}
.ag-strip .in>span.name{color:var(--ink);font-weight:650}
.ag-strip .in>span.on{color:var(--ink);border-bottom-color:var(--accent)}
.ag-strip .more{position:absolute;right:0;top:0;bottom:0;width:44px;display:flex;align-items:center;justify-content:flex-end;padding-right:20px;
  font:600 20px/1 var(--font-text);color:var(--ink-dim);background:linear-gradient(to right,transparent,var(--bg) 55%)}
.ag-desk{display:grid;grid-template-columns:200px minmax(0,1fr);column-gap:40px;max-width:992px;margin:0 auto;width:100%}
.ag-dnav a{display:block;padding:9px 12px;font-size:14px;font-weight:600;color:var(--ink-dim);border-left:2px solid transparent;border-radius:0 10px 10px 0}
.ag-dnav a.name{color:var(--ink)}
.ag-dnav a.on{color:var(--ink);border-left-color:var(--accent);background:var(--wash)}
.desk .ag-xh,.desk footer.ag-ft{max-width:992px;margin-left:auto;margin-right:auto;width:100%}
footer.ag-ft{display:block}
footer.ag-ft p{margin:0 0 8px}
.ag-ft .frow{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.ag-ft .frow p{margin:0}
.ag-ft .ag-lnk{color:var(--ink-dim);text-decoration:underline}
.ag-test{margin:10px 0 0;font-size:12.5px;color:var(--ink);background:var(--surface-2);border-radius:10px;padding:8px 10px}
"""
CSS_V = hashlib.sha256(CSS.encode()).hexdigest()[:8]


def write_css(here):
    import io, os
    io.open(os.path.join(here, "agreement.css"), "w", encoding="utf-8").write(CSS)


# ── the frames ────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _seg(lang):
    return '<span class="seg"><span%s>EN</span><span%s>ខ្មែរ</span></span>' % ((' class="on"', "") if lang == "en" else ("", ' class="on"'))


def _themes(d, dark):
    return '<span class="seg">%s</span>' % "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(d["theme"]))


def _foot(d, first, dark, row=True):
    return ('<footer class="ag-ft"><p>%s</p>%s</footer>'
            % (first, '<div class="frow"><p>%s</p><p class="ag-lnk">%s</p>%s</div>' % (d["founder"], d["legal"], _themes(d, dark)) if row else ""))


def _xnav(d, desk):
    items = [d["x_name"]] + d["x_nav"][:2] + [d["x_tab"]] + d["x_nav"][2:]
    on = 3
    if desk:
        return '<nav class="ag-dnav">%s</nav>' % "".join('<a class="%s">%s</a>' % ("name" if i == 0 else "on" if i == on else "", x) for i, x in enumerate(items))
    return ('<nav class="ag-strip" style="--shift:%dpx"><div class="in">%s</div><span class="more">›</span></nav>'
            % (-40, "".join('<span class="%s">%s</span>' % ("name" if i == 0 else "on" if i == on else "", x) for i, x in enumerate(items))))


def frame(sid, body, d, lang, dark, desk):
    """The header, menu and footer each live host draws (or, for the unbuilt composer, ours)."""
    host = HOST[sid]
    seg = _seg(lang)
    if host == "composer":
        share = '<span class="sharebtn" aria-label="%s">%s</span>' % (d["x_share"], SHARE) if sid in PUBLIC else ""
        head = '<header class="ag-hd"><span class="hl">%s <span class="prod">%s</span></span><span class="hr">%s%s</span></header>' % (MARK, d["prod"], share, seg)
        return head, "", body, _foot(d, d["foot_door"] if sid in PUBLIC else d["foot_draft"], dark)
    if host == "packet":
        return "", "", body, ""
    if host == "sign":
        head = '<header class="ag-hd"><span class="hl">%s</span><span class="hr">%s</span></header>' % (MARK, seg)
        if sid in SANDBOX:   # a test server: its notice on every load, and no footer row (sign src/app.ts testServer)
            return head, '<p class="ag-test" role="note">%s</p>' % d["s_sandbox"], body, _foot(d, d["s_foot"], dark, row=False)
        return head, "", body, _foot(d, d["s_foot"], dark)
    if host == "login":
        head = ('<header class="ag-hd"><span class="hl">%s</span><span class="hr"><span class="ag-bell" aria-label="%s">%s</span>'
                '<span class="ag-out">%s</span>%s</span></header>' % (MARK, d["l_bell"], ICONS["bell"], d["l_logout"], seg))
        return head, "", body, _foot(d, d["l_foot"], dark)
    head = ('<header class="ag-xh"><span class="hl">%s</span><span class="ag-name">%s</span><span class="hr"><span class="ag-xshare">%s</span>%s</span></header>'
            % (MARK, d["x_name"], d["x_share"], seg))
    if desk:
        return head, "", '<div class="ag-desk">%s<main>%s</main></div>' % (_xnav(d, True), body), _foot(d, d["x_foot"], dark)
    return head, _xnav(d, False), body, _foot(d, d["x_foot"], dark)


def page(sid, body, t, lang, dark=False, desk=False):
    d = DT[lang]
    assert lang == "en" or (t["band"] and "our draft" in t["band"]), "%s: every Khmer board says its Khmer is our draft" % sid
    head, nav, main, foot = frame(sid, body, d, lang, dark, desk)
    check(sid, body + foot, lang)
    sm = lambda s: s.replace("℠", '<span class="sm">℠</span>')
    return ("""<!doctype html>
<html lang="%s" class="%s%s%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=%d">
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
%s%s%s
<div class="grow"></div>
%s
</div>
</body>
</html>
""" % (lang, lang, " dark" if dark else "", " desk" if desk else "", 1280 if desk else 390, sid, CSS_V,
       '<div class="band">%s</div>' % t["band"] if t["band"] else "", sm(head), sm(nav), sm(main), sm(foot)))


# ── the rules, checked at build time ──────────────────────────────────────────────────────────────────────────────────────────
BARRED = [  # words these boards must never draw (markup and the parties' own text stripped first; footer included)
    (r"\bcontracts?\b|កិច្ចសន្យា", "an agreement, never a contract (SPEC §0)"),
    (r"\b(legally )?binding\b|\benforce(able|d)?\b|ចងកាតព្វកិច្ច|អនុវត្តតាមច្បាប់", "never binding or enforceable"),
    (r"\b(in)?valid(ity)?\b|សុពលភាព", "never valid: the record shows a press, not validity"),
    (r"(?<!-)\bverif(y|ied|ication)\b|ផ្ទៀងផ្ទាត់", "never verified (the package name origin-verify alone passes)"),
    (r"\bcertif(y|ied|icate)s?\b|វិញ្ញាបនបត្រ|\bofficial\b|\bseals?\b|\bribbons?\b", "nothing that reads as a certificate (SPEC §12 item 8)"),
    (r"\bregistered\b|បានចុះបញ្ជី", "never registered"),
    (r"notar|សារការី", "never notary"),
    (r"blockchain|ប្លុកឆេន", "never on the blockchain"),
    (r"\bsign[\s-]?in\b", "Log in authenticates; 'sign in' is barred (Default 10)"),
    (r"\bsignatures?\b", "we say press, never signature"),
    (r"\bkept\b|\bbroken\b|\bbreach(es|ed)?\b|បំពាន", "never kept, broken or breach (no score of performance)"),
    (r"\b\d[\d,]*\s+agreements?\b|\bagreements? (count|total)\b|\byour agreements\b|\ball (of )?your agreements\b|កិច្ចព្រមព្រៀងទាំងអស់របស់អ្នក",
     "no count or list of a person's agreements"),
    (r"\bsearch\b|\bnone found\b|\bno agreements\b|ស្វែងរក", "the tab checks one item: never a search, list or 'none found'"),
    (r"\bnever sent anywhere\b", "explorer: a check asks the registry, so never 'never sent anywhere' (ruled for B-Mail)"),
    (r"\b\d+\s*(days?|hours?|minutes?|weeks?)\s+(left|remaining|to go)\b|\bcount ?down\b|\bexpires? in\b|\bremaining\b|នៅសល់",
     "open-until is a date, never a countdown (Sig-8)"),
    (r"ធនាគារ|\bbanks?\b|\bdeposits?\b|\binterest\b|\bsavings\b|\byield\b", "no regulated word"),
]
PUBLIC_LINES = (NEW["en"]["public"], NEW["km"]["public"])
ALLOWED_HREF = ("https://agreement.333.eco/draft#", "https://sign.333.eco/agreement#", "https://explorer.333.eco/agreement#")


def _text(h):
    t = re.sub(r"<(style|script|pre)[^>]*>.*?</\1>", " ", h, flags=re.S)   # a <pre> is the parties' own text: checked by hash below
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))


def parse(s):
    """b-poh-statements v1.12 §3.4 for the statements drawn here: headers, then counted blocks; raises on anything else."""
    assert s.endswith("\n") and not s.endswith("\n\n"), "exactly one trailing newline"
    assert unicodedata.normalize("NFC", s) == s, "NFC"
    for ch in s:
        o = ord(ch)
        assert ch == "\n" or (o >= 0x20 and o != 0x7f), "no control character but LF"
        assert ch == " " or not unicodedata.category(ch) == "Zs", "no space but U+0020"
        assert o not in (0x061C, 0x200E, 0x200F, 0x00AD, 0xFEFF, 0x2028, 0x2029) and not 0x202A <= o <= 0x202E and not 0x2066 <= o <= 0x2069, "no direction control"
    lines = s[:-1].split("\n")
    assert lines[0] == "b-agreement/v1"
    i = lines.index("")
    head = lines[1:i]
    for l in lines:
        assert l == l.rstrip(" ​"), "no trailing whitespace"
    keys = [h.split(":", 1)[0] for h in head]
    assert keys.count("party") == 2 and keys[0] == "title", keys
    langs = [h.split(": ", 1)[1] for h in head if h.startswith("language: ")]
    assert len(langs) in (1, 2) and (("governs" in keys) == (len(langs) == 2))
    k = i + 1
    for lg in langs:
        for name in ("party 1 gives", "party 2 gives", "terms"):
            m = re.match(r"^%s, %s \((\d+) lines?\):$" % (name, lg), lines[k])
            assert m, "block head: %r" % lines[k]
            n = int(m.group(1))
            assert ("(1 line)" in lines[k]) == (n == 1)
            body = lines[k + 1:k + 1 + n]
            assert len(body) == n
            if name != "terms":
                assert any(x.strip() for x in body), "a gives block is never empty"
            k += 1 + n
            if k < len(lines):
                assert lines[k] == "", "one empty line between blocks"
                k += 1
    assert k >= len(lines), "nothing after the last block"
    return True


def check(sid, html_, lang=None):
    """Raise if a board breaks a ruling. `html_` is the board's body plus its footer (never the header: the mark lives there)."""
    text = _text(html_)
    for pl in PUBLIC_LINES:
        text = text.replace(pl, " ")
    for pat, why in BARRED:
        m = re.search(pat, text, re.I)
        assert not m, "%s: %r is barred: %s" % (sid, m.group(0), why)
    assert not re.search(r"\bwitness", text, re.I) and "សាក្សី" not in text, "%s: 'witness' only inside the ruled public line" % sid
    assert not (EMBLEM and EMBLEM[:24] in html_) and "-12.7237 -11.2776" not in html_, "%s: the B-Emblem never in a board's body (SPEC §12 item 8)" % sid
    assert "<progress" not in html_ and 'class="progress' not in html_, "%s: no progress bar" % sid
    for pre in re.findall(r'<pre class="ag-text">(.*?)</pre>', html_, re.S):
        s = html.unescape(pre)
        assert s in KNOWN.values(), "%s: a drawn statement is one of the checked texts" % sid
        parse(s)
    assert (sid in SHOWS_STMT) == bool(re.search(r'<pre class="ag-text">', html_)), "%s: the statement is drawn on exactly its boards" % sid
    if re.search(r"\b(open until|open-until)\b|បើករហូតដល់", text, re.I) and sid != "AG52":
        assert "(UTC" in text, "%s: open-until always says its time zone" % sid
    for cls, href in re.findall(r'<span class="([^"]*)" data-href="([^"]*)"', html_):
        href = html.unescape(href)
        if "#" in href and ("agreement" in href or "draft" in href):
            assert href.startswith(ALLOWED_HREF), "%s: a link carrying an agreement lands on /draft, never the front door (%s)" % (sid, href)
        if "333.eco/@" in href:
            assert href.endswith("#thank") and sid == "AG8" and "ghost" in cls.split(), "%s: no link to an @name page but the gift door, offered, never primary" % sid
    words = len(re.findall(r'class="ag-w"', html_))
    assert (sid in CODE_ON) == (words > 0), "%s: the match code is drawn on exactly its boards" % sid
    if words:
        assert words == 4 and PLACEHOLDER in html_, "%s: the match code is four marked placeholders, never real words" % sid
    said = sum(text.count(x) for x in (NEW["en"]["limit"], NEW["km"]["limit"]))
    assert said == (1 if sid == "AG11" else 0), "%s: the honest limit is said once, when the copies are handed over (AG11)" % sid
    return text


def selftest():
    """Every rule must catch a planted breach (a check that has only ever passed is untested)."""
    assert sha(STMT_VECTOR) == VECTOR_SHA and (d_i(STMT_VECTOR, 1), d_i(STMT_VECTOR, 2)) == VECTOR_D, "the format's vectors (§3.4.3)"
    for s in KNOWN.values():
        parse(s)
    for bad in (STMT_C2C.replace("(2 lines)", "(3 lines)"), STMT_C2C.replace("USD 120", "USD 120"),
                STMT_C2C.replace("party 2 gives, en (1 line):\nUSD 120, paid within 7 days of the second press.\n", "party 2 gives, en (0 lines):\n"),
                STMT_2L.replace("governs: en\n", ""), STMT_C2C.replace("the\n", "the \n")):
        try:
            parse(bad)
        except AssertionError:
            continue
        raise AssertionError("parse() let a malformed statement through: %r" % bad[:80])
    plants = ["<p>This contract is legally binding.</p>", "<p>Your agreement is valid.</p>", "<p>verified by HeartBank</p>",
              "<p>a certificate with a seal</p>", "<p>registered on the blockchain</p>", "<p>notarized</p>", "<p>Sign in to press</p>",
              "<p>your signature</p>", "<p>kept or broken</p>", "<p>3 agreements</p>", "<p>search agreements</p>", "<p>2 days left</p>",
              "<p>a trusted witness</p>", "<p>never sent anywhere</p>", "<p>a bank deposit</p>",
              '<span class="btn" data-href="https://agreement.333.eco/#s=abc">x</span>',
              '<span class="btn" data-href="https://333.eco/@example">x</span>',
              '<pre class="ag-text">b-agreement/v1\ntitle: forged</pre>',
              '<svg><path d="%s"/></svg>' % EMBLEM,
              '<p>Open until 15 January 2027, 7:00 PM</p>',
              '<span class="ag-w">[ river ]</span>', '<progress value="3" max="7"></progress>',
              '<p>We keep no copy. If both of you lose the text, nothing can recover it.</p>']
    caught = 0
    for p in plants:
        sid = "AG30" if p.startswith("<pre") else "AG14"   # a forged text on a board that draws a text: only the hash rule can catch it
        try:
            check(sid, p)
        except AssertionError:
            caught += 1
    for sid, p in (("AG8", '<span class="btn" data-href="https://333.eco/@example#thank">Thank</span>'),            # the thank as the primary button
                   ("AG22", '<span class="ag-w">[ word ]</span>' * 3 + PLACEHOLDER)):                              # three words, not four
        plants.append(p)
        try:
            check(sid, p)
        except AssertionError:
            caught += 1
    assert caught == len(plants), "agreement check(): caught %d of %d planted breaches" % (caught, len(plants))
    # our own words never render an absence: no "not yet" or "waiting" in NEW (§9.6's "not yet pressed" is the format's, in COPIED)
    for l in ("en", "km"):
        for k, v in NEW[l].items():
            for item in (v if isinstance(v, (tuple, list)) else (v,)):
                assert not re.search(r"\bnot yet\b|\bwaiting\b|មិនទាន់|កំពុងរង់ចាំ", item, re.I), "NEW %s %s renders an absence: %r" % (l, k, item)
    # and the control: a clean board passes
    check("AG14", AG14(None, DT["en"]))
    return caught


def coverage():
    """Every word in DT is drawn on some board, in both languages (a word no board shows is never checked and never reviewed)."""
    FRAME = {"prod", "foot_door", "foot_draft", "s_foot", "s_sandbox", "founder", "legal", "theme", "l_bell", "l_logout", "l_foot",
             "x_name", "x_share", "x_nav", "x_foot", "x_tab", "f_both", "f_offer", "f_withdrawn", "f_lapsed", "f_notconf", "f_same",
             "f_ended", "f_notice", "f_chain", "f_down", "f_parse", "f_signer"}
    for lang in ("en", "km"):
        d = DT[lang]
        text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", f(None, d))) for _i, _p, _n, f in SCREENS + DESKTOP)
        text = re.sub(r"\s+", " ", text)
        for k, v in d.items():
            if k in FRAME:
                continue
            for item in (v if isinstance(v, (tuple, list)) else (v,)):
                seg = max((x.strip() for x in re.split(r"\{\w*\}|…", item)), key=len)
                assert seg in text, "%s: the %s word %r is on no board" % (k, lang, seg[:50])


def print_new():
    """Every line of NEW English copy (ours, not copied from live code), for the report."""
    for k, v in NEW["en"].items():
        for item in (v if isinstance(v, (tuple, list)) else (v,)):
            print("%-14s %s" % (k, item))
