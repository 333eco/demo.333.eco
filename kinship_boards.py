"""The kinship layer at login.333.eco (roadmap A759, /build phase 2, 2026-11-29): the Family page and the link flow, drawn before
they are built. The spec is private (login.333.eco SPEC.md §10). Imported by build-boards.py, which injects the shared helpers.

Boards (prefix N), in the order the people walk them. Three people, each shown ONLY by their B:address (login holds no names):
A = B:4HNR-7WQ2-KD8M (the parent) · B = B:8TVE-3MXP-6J2W (their child, an adult) · W = B:2JZC-9RKH-5W76 (a relative of A, who confirms).
  the page: N1 Family, before any link (a plain line where links will show) · N1p an account with no passkey yet
  A asks: N2 the age question, asked once at the first step · N3 parent or child · N4 the code to give
  B answers: N5 B enters the code · N6 B sees A's claim and A's B:address · N7 B's press (sign.333.eco's Confirm page, a new kind)
  A completes: N8 the bell's dot, and B's yes on A's page · N8s the bell's sheet · N9 made (nothing drawn as missing)
  W confirms: N10 the code for a relative · N11 W sees the link · N12 W's press · N13 the link confirmed, the one lay sentence, export
  an app asks: N14 the consent screen with the new line (presence only)
  ending and the record: N15 ending a link, its consequence said once · N16 History's new rows
  refusals: N17 a code that does not work (a toast) · N18 every refusal line, each as its toast
  R4 (N20–N35): a payer for a teen and a guardian for a preteen, made on Family from the app that needs it.
  R5 (N36–N73), households (login SPEC §10.30): the app's hand-off to Family and naming it · the keeper's code · joining, both pressing
  (a teen their own, a preteen through their guardian's press) · Family listing households · making another member a keeper and
  their yes · stepping down, and the only keeper who can't · leaving · a keeper ending it · F3, a keeper confirming a kinship link in a
  relative's place · the bell · History · the refusal lines. C = B:GP1X-F3A7-QYFG (made a keeper) · KID2 = B:R6F0-DTHB-RA4C (a preteen B
  looks after) · the household is "Lotus House" (made up).
Dark passes: N13, N56.

Press order (decided here, correctable; SPEC §10.4): B enters the code and presses first, over A's claim and A's B:address; A is then
told (the bell and phone alerts), sees B's B:address, and presses second; the link is written only after A's press.

NOT drawn here, owed to later batches by name: the yes/no answer (R6, §10.8) · relation-finding and its API (R7, R8, §10.8b) · a
kinship link's preteen side pressed by their guardian. R5 left undrawn on purpose (questions, not boards): a keeper taking a member
out, and changing a household's name.

login.333.eco is LIVE, so the frame and every live word are COPIED from its code (/build Default 18): the header (wordmark, the bell,
Log out, EN | ខ្មែរ) and the page strip from src/ui.ts, the footer (FOOT + the visits line + footRow), the consent card from src/app.ts
and src/lang.ts, the bell sheet from public/bell.js, the press page from sign.333.eco's public/confirm.html and CONFIRM_TEXT. Each live
string's source is cited beside it; only the words marked NEW are ours. The Khmer of the new words is OURS and UNREVIEWED; the shared
band says so on every Khmer board.

Copy rules this file must keep (checked at build time by check(), on the words AND the footer):
  - a person is shown only as a B:address, and every B:address drawn passes the check character; never an email, phone, name or @name;
  - a derived relative (sibling, grandparent, cousin...) is never shown, and a parent has no subtype (birth, adoptive, step);
  - never vouch, verified, trusted, real, unique, genuine, "not related", ធានា or ផ្ទៀងផ្ទាត់: relatives CONFIRM, nothing is proven;
  - nothing is drawn missing (no pending badge, no "1 of 2", no "unconfirmed"), and only a code's own life is a stated time;
  - no count of links or relatives, no tree; never "sign in".
"""
import re

# injected by build-boards.py
heart = person = None
MARK = ""     # the HeartBank® wordmark (build-boards.mark)

A, B, W = "B:4HNR-7WQ2-KD8M", "B:8TVE-3MXP-6J2W", "B:2JZC-9RKH-5W76"   # made up; each passes the check (login src/shared/b-address.ts)
CODE, WCODE = "R8KD2XW4QN", "W3NX7KQ2DP"   # 10 characters (SPEC §10.4), made up
APP = "Example App"                         # a made-up outside app

DT = {
"en": {
  # ── the frame: login src/ui.ts ──
  "bell": "Alerts",  # bellButton aria-label
  "logout": "Log out",  # shell
  "nav": ["Proof of Humanity℠", "Passkeys", "Log-in Methods", "Connections", "Family", "History"],  # NAV_ITEMS (+ Family, NEW, before History)
  "foot": "login.333.eco · no passwords · only a passkey can sign · visits are counted with a random browser ID, never linked to your account",  # FOOT · VISITS_EN
  "founder": "Thon Ly is the Founder · Miss Aquarius℠ is the CEO",  # footRow
  "legal": "Terms · Privacy",  # footRow
  "theme": ("Auto", "Light", "Dark"),  # footRow
  "sfoot": "sign.333.eco · no passwords · only a passkey can sign",  # sign.333.eco src/app.ts FOOT
  # ── the bell sheet: public/bell.js ──
  "bell_h": "Alerts", "bell_clear": "Clear all",
  # ── the press page: sign.333.eco public/confirm.html + CONFIRM_TEXT ──
  "c_title": "Confirm it's you", "c_asks": "{0} asks you to confirm:", "c_go": "Confirm with your passkey", "c_no": "Not now",
  # ── the consent card: login src/lang.ts ──
  "consent_title": "Log in to {0}?", "asked_by": "Asked by", "consent_what": "What {0} will get",
  "consent_openid": "A log-in that lets {0} know it's you — and nothing that ties you to any other app.",
  "consent_poh": "Your B-Passkey Verified status (that you have a HeartBank® passkey). You can turn this off later.",
  "consent_no": "No email, phone, name, or handle.", "allow": "Allow", "cancel_c": "Cancel",
  # ── History: src/lang.ts ──
  "hist_h": "Log-ins and devices",  # acctTitle
  "addpk": "Add a passkey",  # link-routes addPasskey
  "yes": "Yes, with my passkey", "no": "No",  # 333.eco addr_yes · addr_no (the same press, said the same way)
  "cancel": "Cancel",
  # ── NEW (A759): the Family page ──
  "fam_h": "Family",
  "fam_lede": "Link your account with your parents and children. Both of you confirm each link with your own passkey, and it is kept privately here.",
  "add_h": "Add a parent or child", "add_p": "You'll get a code to give them.",
  "enter_h": "Enter a code", "enter_p": "A code from a relative, to link with them or to confirm their link.", "cont": "Continue",
  "links_h": "Your links", "links_none": "Links you and your relatives confirm show here.",
  "only": "Only the people in a link can see it. Apps you log in to never see your links.",
  "nopk": "Each link is confirmed with a passkey. Add one first, in Passkeys.",
  # ── NEW: the age question (SPEC §10.9), asked once ──
  "age_h": "Are you 18 or older?",
  "age_p": "We ask once, to know who can confirm other people's links. We keep only this answer, never your birthday.",
  "age_yes": "Yes, 18 or older", "age_no": "No, 13 to 17",
  "age_later": "Later you can change it only to 18 or older.",
  # ── NEW: asking ──
  "i_parent": "I'm their parent", "they_parent": "They're my parent", "get_code": "Get a code",
  "kind_p": "We never ask what kind of parent: a parent is a parent.",
  "partner": "Partners aren't linked here: two parents are linked through their child.",
  "cap_p": "A person can have up to 4 parents linked.",
  "code_h": "Your code", "code_said": "You said: you're their parent.",
  "code_p": "Give it to them in person, or by a way you both trust. They enter it under Family once they've logged in. It works once, within 30 minutes.",
  "code_never": "We never send this code, and we never look anyone up by email or phone.",
  # ── NEW: answering ──
  "claim_h": "Link with {0}?", "claim_parent": "{0} says they're your parent.",
  "claim_true": "Say yes only if it's true. Either of you can end the link at any time.",
  "claim_see": "They'll see your B:address, which opens your page on 333.eco if you show one there. Never your email or phone.",
  "b_wait": "You said yes: {0} is your parent. The link is made once they say yes too.", "take_back": "Take it back",
  "k_parent": "{0} is your parent", "k_child": "you are the parent of {0}", "k_witness": "{0} is the parent of {1}", "k_end": "you are ending your link with {0}",
  "c_lede": "Your passkey shows a person, not a program, is doing this. Nothing is made public: the link is kept privately at login.333.eco, for the people in it.",
  # ── NEW: completing ──
  "said_yes": "{0} entered your code and said yes: you're their parent.", "link_q": "Link with them?",
  "a_asked": "Someone entered your code to link with you.", "a_made": "A family link was made with your account.",
  "a_conf": "Someone confirmed one of your family links.", "a_ended": "A family link with your account was ended.",
  "when1": "Nov 29, 2026, 2:05 PM", "when2": "Nov 29, 2026, 2:09 PM",  # bell.js when(): en-US, month short
  "when_c": "Nov 29, 2026, 2:31 PM", "when_e": "Nov 29, 2026, 3:40 PM",
  "your_child": "Your child", "your_parent": "Your parent", "linked_on": "{0} · linked Nov 29, 2026",
  "can_confirm": "A relative of either of you, or the keeper of a household you share, can confirm this link too.",
  "get_wcode": "Get a code for them", "end": "End this link",
  # ── NEW: confirming ──
  "w_h": "A code to confirm your link", "w_for": "For your link with {0}.",
  "w_p": "Give it to a relative of either of you, or the keeper of a household you share. They enter it under Family once they've logged in. It works once, within 30 minutes.",
  "w_who": "Someone 18 or older, who isn't part of this link.",
  "wq_h": "Confirm this link?", "wq_p": "{0} is the parent of {1}, and both of them said so with their passkeys.",
  "wq_true": "Confirm only if you know it's true.", "wq_kept": "Your B:address is kept with the link, and both of them can see it.",
  "confirmed_by": "Confirmed by {0} too.",
  # ── NEW: the one lay sentence (SPEC §10.6) and the export ──
  "layer_h": "Relatives confirmed your link",
  "layer_p": "Two relatives confirmed they are related, and another relative or their household's keeper confirmed it too.",
  "layer_apps": "An app you log in to can see only that this is true of you, and only if you say yes to that app. Never who they are, and never your links.",
  "dl": "Download your links", "dl_p": "For each link: what it is, the other person's B:address, the day it was made, and who confirmed it.",
  "consent_kin": "That relatives confirmed your family link (two relatives confirmed they are related, and another relative or their household's keeper confirmed it too). Never who they are. You can turn this off later.",
  # ── NEW: ending and the record ──
  "end_h": "End your link with {0}?",
  "end_p": "It's deleted for both of you, with the confirmation that came with it. Each of you keeps a line in History that it ended, and you can link again later.",
  "end_last": "It's your only confirmed link, so apps you allowed will no longer see that relatives confirmed your link.",
  "end_go": "End it, with my passkey",
  "h_made": "Family link made · {0} is your child", "h_conf": "Family link confirmed · by {0}", "h_ended": "Family link ended · {0}",
  "h_login": "iPhone · Passkey", "h_when": "login.333.eco · Nov 29, 2026, {0}",  # History when(): Intl, dateStyle medium
  # ── NEW: refusals, each one plain line ──
  "r_code": "That code doesn't work. A code works once, within 30 minutes of being made. Ask them for a new one.",
  "r_own": "That code came from your own account. A link needs two people.",
  "r_other_way": "You two are already linked the other way round: this would make each of you the other's parent.",
  "r_cap": "You have 4 parents linked, as many as a person can.",
  "r_fit": "This link can't be made: it doesn't fit the links already confirmed. Nothing was saved.",
  "r_teen": "Only someone 18 or older can confirm a link they're not part of.",
  "r_party": "You're part of this link, so someone else confirms it.",
  "r_who": "This code is for a relative of either of them, or the keeper of a household they share.",
  "r_list_h": "The refusal lines", "r_list_p": "Each arrives as one toast, at the step where it applies, to the person it is about.",
},
"km": {
  "bell": "ការជូនដំណឹង", "logout": "ចាកចេញ",
  "nav": ["Proof of Humanity℠", "Passkeys", "វិធីចូល", "ការតភ្ជាប់", "គ្រួសារ", "ប្រវត្តិ"],
  "foot": "login.333.eco · no passwords · only a passkey can sign · ការចូលមើលត្រូវបានរាប់ដោយលេខសម្គាល់ចៃដន្យក្នុងកម្មវិធីរុករក មិនដែលភ្ជាប់នឹងគណនីរបស់អ្នកទេ",
  "founder": "Thon Ly ជាស្ថាបនិក · Miss Aquarius℠ ជាប្រធានប្រតិបត្តិ", "legal": "លក្ខខណ្ឌ · ឯកជនភាព",
  "theme": ("ស្វ័យប្រវត្តិ", "ភ្លឺ", "ងងឹត"),
  "sfoot": "sign.333.eco · no passwords · only a passkey can sign",
  "bell_h": "ការជូនដំណឹង", "bell_clear": "សម្អាតទាំងអស់",
  "c_title": "បញ្ជាក់ថាជាអ្នក", "c_asks": "{0} សុំឱ្យអ្នកបញ្ជាក់៖", "c_go": "បញ្ជាក់ដោយសោសម្ងាត់របស់អ្នក", "c_no": "មិនមែនពេលនេះ",
  "consent_title": "ចូល {0} ឬ?", "asked_by": "ស្នើដោយ", "consent_what": "អ្វីដែល {0} នឹងទទួលបាន",
  "consent_openid": "ការចូលមួយដែលឱ្យ {0} ដឹងថាជាអ្នក — ហើយគ្មានអ្វីភ្ជាប់អ្នកទៅកម្មវិធីផ្សេងទេ។",
  "consent_poh": "ស្ថានភាព B-Passkey បានផ្ទៀងផ្ទាត់របស់អ្នក (ថាអ្នកមាន passkey HeartBank®)។ អ្នកអាចបិទវាពេលក្រោយបាន។",
  "consent_no": "គ្មានអ៊ីមែល លេខទូរសព្ទ ឈ្មោះ ឬ handle ទេ។", "allow": "អនុញ្ញាត", "cancel_c": "បោះបង់",
  "hist_h": "ការចូល និងឧបករណ៍", "addpk": "បន្ថែម passkey",
  "yes": "យល់ព្រម ដោយ passkey របស់ខ្ញុំ", "no": "ទេ", "cancel": "បោះបង់",
  "fam_h": "គ្រួសារ",
  "fam_lede": "ភ្ជាប់គណនីរបស់អ្នកជាមួយឪពុកម្ដាយ និងកូនរបស់អ្នក។ អ្នកទាំងពីរបញ្ជាក់ការភ្ជាប់នីមួយៗដោយ passkey ផ្ទាល់ខ្លួន ហើយវាត្រូវបានរក្សាទុកជាឯកជននៅទីនេះ។",
  "add_h": "បន្ថែមឪពុកម្ដាយ ឬកូន", "add_p": "អ្នកនឹងទទួលបានលេខកូដមួយ ដើម្បីផ្ដល់ឱ្យពួកគេ។",
  "enter_h": "បញ្ចូលលេខកូដ", "enter_p": "លេខកូដពីសាច់ញាតិ ដើម្បីភ្ជាប់ជាមួយពួកគេ ឬដើម្បីបញ្ជាក់ការភ្ជាប់របស់ពួកគេ។", "cont": "បន្ត",
  "links_h": "ការភ្ជាប់របស់អ្នក", "links_none": "ការភ្ជាប់ដែលអ្នក និងសាច់ញាតិរបស់អ្នកបញ្ជាក់ នឹងបង្ហាញនៅទីនេះ។",
  "only": "មានតែមនុស្សនៅក្នុងការភ្ជាប់មួយប៉ុណ្ណោះ ដែលអាចមើលឃើញវា។ កម្មវិធីដែលអ្នកចូល មិនដែលឃើញការភ្ជាប់របស់អ្នកទេ។",
  "nopk": "ការភ្ជាប់នីមួយៗត្រូវបានបញ្ជាក់ដោយ passkey។ សូមបន្ថែមមួយជាមុនសិន នៅក្នុង Passkeys។",
  "age_h": "តើអ្នកមានអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះទេ?",
  "age_p": "យើងសួរតែម្ដង ដើម្បីដឹងថាអ្នកណាអាចបញ្ជាក់ការភ្ជាប់របស់អ្នកដទៃបាន។ យើងរក្សាទុកតែចម្លើយនេះ មិនដែលរក្សាថ្ងៃខែឆ្នាំកំណើតរបស់អ្នកទេ។",
  "age_yes": "បាទ/ចាស ១៨ ឆ្នាំ ឬលើសពីនេះ", "age_no": "ទេ ១៣ ដល់ ១៧ ឆ្នាំ",
  "age_later": "ពេលក្រោយ អ្នកអាចប្ដូរវាបានតែទៅជា ១៨ ឆ្នាំ ឬលើសពីនេះប៉ុណ្ណោះ។",
  "i_parent": "ខ្ញុំជាឪពុកម្ដាយរបស់គេ", "they_parent": "គេជាឪពុកម្ដាយរបស់ខ្ញុំ", "get_code": "យកលេខកូដ",
  "kind_p": "យើងមិនដែលសួរថាជាឪពុកម្ដាយប្រភេទណាទេ៖ ឪពុកម្ដាយ គឺជាឪពុកម្ដាយ។",
  "partner": "ដៃគូមិនត្រូវបានភ្ជាប់នៅទីនេះទេ៖ ឪពុកម្ដាយពីរនាក់ត្រូវបានភ្ជាប់តាមរយៈកូនរបស់ពួកគេ។",
  "cap_p": "មនុស្សម្នាក់អាចភ្ជាប់ឪពុកម្ដាយបានរហូតដល់ ៤ នាក់។",
  "code_h": "លេខកូដរបស់អ្នក", "code_said": "អ្នកបាននិយាយថា៖ អ្នកជាឪពុកម្ដាយរបស់គេ។",
  "code_p": "ផ្ដល់វាឱ្យពួកគេដោយផ្ទាល់ ឬតាមមធ្យោបាយដែលអ្នកទាំងពីរទុកចិត្ត។ ពួកគេបញ្ចូលវានៅក្រោម គ្រួសារ បន្ទាប់ពីពួកគេបានចូល។ វាប្រើបានតែម្ដង ក្នុងរយៈពេល ៣០ នាទី។",
  "code_never": "យើងមិនដែលផ្ញើលេខកូដនេះទេ ហើយយើងមិនដែលរកមនុស្សណាម្នាក់តាមអ៊ីមែល ឬលេខទូរសព្ទទេ។",
  "claim_h": "ភ្ជាប់ជាមួយ {0} ឬ?", "claim_parent": "{0} និយាយថា ពួកគេជាឪពុកម្ដាយរបស់អ្នក។",
  "claim_true": "សូមយល់ព្រម តែបើវាជាការពិត។ អ្នកណាម្នាក់ក្នុងចំណោមអ្នកទាំងពីរ អាចបញ្ចប់ការភ្ជាប់បានគ្រប់ពេល។",
  "claim_see": "ពួកគេនឹងឃើញ B:address របស់អ្នក ដែលបើកទំព័ររបស់អ្នកនៅលើ 333.eco បើអ្នកបង្ហាញទំព័រមួយនៅទីនោះ។ មិនដែលឃើញអ៊ីមែល ឬលេខទូរសព្ទរបស់អ្នកទេ។",
  "b_wait": "អ្នកបានយល់ព្រម៖ {0} ជាឪពុកម្ដាយរបស់អ្នក។ ការភ្ជាប់នឹងត្រូវបានធ្វើ នៅពេលពួកគេយល់ព្រមដែរ។", "take_back": "ដកវាវិញ",
  "k_parent": "{0} ជាឪពុកម្ដាយរបស់អ្នក", "k_child": "អ្នកជាឪពុកម្ដាយរបស់ {0}", "k_witness": "{0} ជាឪពុកម្ដាយរបស់ {1}", "k_end": "អ្នកកំពុងបញ្ចប់ការភ្ជាប់របស់អ្នកជាមួយ {0}",
  "c_lede": "សោសម្ងាត់របស់អ្នកបង្ហាញថាមនុស្សម្នាក់ មិនមែនកម្មវិធីទេ ដែលកំពុងធ្វើរឿងនេះ។ គ្មានអ្វីត្រូវបានផ្សព្វផ្សាយជាសាធារណៈទេ៖ ការភ្ជាប់ត្រូវបានរក្សាទុកជាឯកជននៅ login.333.eco សម្រាប់តែមនុស្សនៅក្នុងវា។",
  "said_yes": "{0} បានបញ្ចូលលេខកូដរបស់អ្នក ហើយបានយល់ព្រម៖ អ្នកជាឪពុកម្ដាយរបស់គេ។", "link_q": "ភ្ជាប់ជាមួយពួកគេឬ?",
  "a_asked": "មាននរណាម្នាក់បានបញ្ចូលលេខកូដរបស់អ្នក ដើម្បីភ្ជាប់ជាមួយអ្នក។", "a_made": "ការភ្ជាប់គ្រួសារមួយត្រូវបានធ្វើជាមួយគណនីរបស់អ្នក។",
  "a_conf": "មាននរណាម្នាក់បានបញ្ជាក់ការភ្ជាប់គ្រួសារមួយរបស់អ្នក។", "a_ended": "ការភ្ជាប់គ្រួសារមួយជាមួយគណនីរបស់អ្នកត្រូវបានបញ្ចប់។",
  "when1": "29 វិច្ឆិកា 2026, 14:05", "when2": "29 វិច្ឆិកា 2026, 14:09",
  "when_c": "29 វិច្ឆិកា 2026, 14:31", "when_e": "29 វិច្ឆិកា 2026, 15:40",
  "your_child": "កូនរបស់អ្នក", "your_parent": "ឪពុកម្ដាយរបស់អ្នក", "linked_on": "{0} · ភ្ជាប់នៅ 29 វិច្ឆិកា 2026",
  "can_confirm": "សាច់ញាតិរបស់អ្នកណាម្នាក់ក្នុងចំណោមអ្នកទាំងពីរ ឬអ្នករក្សាគ្រួសារដែលអ្នកទាំងពីររួមគ្នា ក៏អាចបញ្ជាក់ការភ្ជាប់នេះដែរ។",
  "get_wcode": "យកលេខកូដសម្រាប់ពួកគេ", "end": "បញ្ចប់ការភ្ជាប់នេះ",
  "w_h": "លេខកូដដើម្បីបញ្ជាក់ការភ្ជាប់របស់អ្នក", "w_for": "សម្រាប់ការភ្ជាប់របស់អ្នកជាមួយ {0}។",
  "w_p": "ផ្ដល់វាឱ្យសាច់ញាតិរបស់អ្នកណាម្នាក់ក្នុងចំណោមអ្នកទាំងពីរ ឬអ្នករក្សាគ្រួសារដែលអ្នកទាំងពីររួមគ្នា។ ពួកគេបញ្ចូលវានៅក្រោម គ្រួសារ បន្ទាប់ពីពួកគេបានចូល។ វាប្រើបានតែម្ដង ក្នុងរយៈពេល ៣០ នាទី។",
  "w_who": "មនុស្សអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ ដែលមិនមែនជាផ្នែកនៃការភ្ជាប់នេះ។",
  "wq_h": "បញ្ជាក់ការភ្ជាប់នេះឬ?", "wq_p": "{0} ជាឪពុកម្ដាយរបស់ {1} ហើយពួកគេទាំងពីរបាននិយាយដូច្នេះ ដោយ passkey របស់ពួកគេ។",
  "wq_true": "សូមបញ្ជាក់ តែបើអ្នកដឹងថាវាជាការពិត។", "wq_kept": "B:address របស់អ្នកត្រូវបានរក្សាទុកជាមួយការភ្ជាប់ ហើយពួកគេទាំងពីរអាចមើលឃើញវា។",
  "confirmed_by": "បានបញ្ជាក់ដោយ {0} ផងដែរ។",
  "layer_h": "សាច់ញាតិបានបញ្ជាក់ការភ្ជាប់របស់អ្នក",
  "layer_p": "សាច់ញាតិពីរនាក់បានបញ្ជាក់ថា ពួកគេជាសាច់ញាតិនឹងគ្នា ហើយសាច់ញាតិម្នាក់ទៀត ឬអ្នករក្សាគ្រួសាររបស់ពួកគេ ក៏បានបញ្ជាក់ដែរ។",
  "layer_apps": "កម្មវិធីដែលអ្នកចូល អាចឃើញតែថាការនេះពិតចំពោះអ្នក ហើយតែបើអ្នកយល់ព្រមចំពោះកម្មវិធីនោះប៉ុណ្ណោះ។ មិនដែលឃើញថាពួកគេជានរណា ហើយមិនដែលឃើញការភ្ជាប់របស់អ្នកទេ។",
  "dl": "ទាញយកការភ្ជាប់របស់អ្នក", "dl_p": "សម្រាប់ការភ្ជាប់នីមួយៗ៖ វាជាអ្វី B:address របស់មនុស្សម្នាក់ទៀត ថ្ងៃដែលវាត្រូវបានធ្វើ និងអ្នកដែលបានបញ្ជាក់វា។",
  "consent_kin": "ថាសាច់ញាតិបានបញ្ជាក់ការភ្ជាប់គ្រួសាររបស់អ្នក (សាច់ញាតិពីរនាក់បានបញ្ជាក់ថា ពួកគេជាសាច់ញាតិនឹងគ្នា ហើយសាច់ញាតិម្នាក់ទៀត ឬអ្នករក្សាគ្រួសាររបស់ពួកគេ ក៏បានបញ្ជាក់ដែរ)។ មិនដែលប្រាប់ថាពួកគេជានរណាទេ។ អ្នកអាចបិទវាពេលក្រោយបាន។",
  "end_h": "បញ្ចប់ការភ្ជាប់របស់អ្នកជាមួយ {0} ឬ?",
  "end_p": "វាត្រូវបានលុបសម្រាប់អ្នកទាំងពីរ រួមទាំងការបញ្ជាក់ដែលមកជាមួយវា។ អ្នកម្នាក់ៗរក្សាបន្ទាត់មួយនៅក្នុង ប្រវត្តិ ថាវាបានបញ្ចប់ ហើយអ្នកអាចភ្ជាប់ម្ដងទៀតពេលក្រោយ។",
  "end_last": "វាជាការភ្ជាប់ដែលបានបញ្ជាក់តែមួយគត់របស់អ្នក ដូច្នេះកម្មវិធីដែលអ្នកបានអនុញ្ញាត នឹងលែងឃើញថាសាច់ញាតិបានបញ្ជាក់ការភ្ជាប់របស់អ្នក។",
  "end_go": "បញ្ចប់វា ដោយ passkey របស់ខ្ញុំ",
  "h_made": "ការភ្ជាប់គ្រួសារបានធ្វើ · {0} ជាកូនរបស់អ្នក", "h_conf": "ការភ្ជាប់គ្រួសារបានបញ្ជាក់ · ដោយ {0}", "h_ended": "ការភ្ជាប់គ្រួសារបានបញ្ចប់ · {0}",
  "h_login": "iPhone · Passkey", "h_when": "login.333.eco · 29 វិច្ឆិកា 2026, {0}",
  "r_code": "លេខកូដនោះមិនដំណើរការទេ។ លេខកូដប្រើបានតែម្ដង ក្នុងរយៈពេល ៣០ នាទីបន្ទាប់ពីវាត្រូវបានធ្វើ។ សូមសុំលេខកូដថ្មីពីពួកគេ។",
  "r_own": "លេខកូដនោះមកពីគណនីរបស់អ្នកផ្ទាល់។ ការភ្ជាប់មួយត្រូវការមនុស្សពីរនាក់។",
  "r_other_way": "អ្នកទាំងពីរបានភ្ជាប់រួចហើយក្នុងទិសផ្ទុយ៖ ការនេះនឹងធ្វើឱ្យអ្នកម្នាក់ៗជាឪពុកម្ដាយរបស់ម្នាក់ទៀត។",
  "r_cap": "អ្នកបានភ្ជាប់ឪពុកម្ដាយ ៤ នាក់ហើយ ដែលជាចំនួនច្រើនបំផុតសម្រាប់មនុស្សម្នាក់។",
  "r_fit": "ការភ្ជាប់នេះមិនអាចធ្វើបានទេ៖ វាមិនស៊ីនឹងការភ្ជាប់ដែលបានបញ្ជាក់រួចហើយ។ គ្មានអ្វីត្រូវបានរក្សាទុកទេ។",
  "r_teen": "មានតែមនុស្សអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះទេ ដែលអាចបញ្ជាក់ការភ្ជាប់ដែលពួកគេមិនមែនជាផ្នែក។",
  "r_party": "អ្នកជាផ្នែកនៃការភ្ជាប់នេះ ដូច្នេះមនុស្សម្នាក់ទៀតជាអ្នកបញ្ជាក់វា។",
  "r_who": "លេខកូដនេះសម្រាប់សាច់ញាតិរបស់អ្នកណាម្នាក់ក្នុងចំណោមពួកគេទាំងពីរ ឬអ្នករក្សាគ្រួសារដែលពួកគេរួមគ្នា។",
  "r_list_h": "បន្ទាត់បដិសេធ", "r_list_p": "នីមួយៗមកជាសារខ្លីមួយ នៅជំហានដែលវាពាក់ព័ន្ធ ទៅកាន់មនុស្សដែលវានិយាយអំពី។",
},
}
assert set(DT["en"]) == set(DT["km"]), "the two languages carry different keys: %s" % sorted(set(DT["en"]) ^ set(DT["km"]))

# ── R4 (login SPEC §10.10; drawn 2026-11-30, founder: "go per your recommendation"): a payer for a teen, a guardian for a preteen,
#    made on Family the same way as a kinship link (the minor gets the code, the adult enters it and presses first, the minor second).
#    ⛔ Shown only on the hand-off from the app that needs it (333.eco), never a standing line on Family (A757's one-plain-line rule).
#    The words a preteen is called: "under 13" / "preteen", never "child" or "kid" (the age default). Khmer: our draft.
DT["en"].update({
  "pay_h": "A parent or guardian who pays",
  "pay_p": "They can pay for things for you on HeartBank® apps. Today that means the fee for an @name on 333.eco. Paying gives them no say over your pages, and either of you can end it at any time.",
  "pay_btn": "Get a code for them",
  "pay_said": "You asked: someone who can pay for you.",
  "pay_code_p": "Give it to your parent or guardian, in person or by a way you both trust. They enter it under Family once they've logged in. It works once, within 30 minutes.",
  "payq_h": "Pay for {0}?", "payq_p": "{0} asks you to be the one who can pay for them.",
  "payq_fine": "Paying gives you no say over their pages. Either of you can end it at any time.",
  "k_pay_adult": "you can pay for {0}", "k_pay_minor": "{0} can pay for you",
  "payer_h": "Who can pay for you", "payee_h": "You can pay for",
  "guard_age_h": "How old are you?",
  "guard_age_p": "We ask once. Under 13, a parent or guardian looks after your account; we keep only that they do, never your birthday.",
  "age_u13": "Under 13",
  "guard_h": "A parent or guardian who looks after you",
  "guard_p": "Under 13, a parent or guardian looks after you on HeartBank® apps. Today that means your page on 333.eco: they choose whether it shows and what it shows.",
  "guard_said": "You asked: someone to look after you.",
  "guardq_h": "Look after {0}?", "guardq_p": "{0} says they are under 13 and asks you to look after them.",
  "guardq_fine": "You'll choose whether their page on 333.eco shows and what it shows. They can't end this alone; you can, at any time.",
  "k_guard_adult": "you look after {0}", "k_guard_minor": "{0} looks after you",
  "guarded_h": "Who looks after you", "guardian_h": "You look after",
  "guard_only": "Only they can end this. If it isn't right, tell us at abuse@333.eco.",
  "r_adult_only": "Paying for someone, or looking after them, is for someone 18 or older.",
  "r_has_payer": "You already have someone who can pay for you.",
  "r_has_guardian": "You already have someone who looks after you.",
  "r_pay_cap": "You already pay for as many people as one person can.",
  "r_guard_cap": "You already look after as many people as one person can.",
  "r4_list_h": "Refusal lines: paying and looking after",
})
DT["km"].update({
  "pay_h": "ឪពុកម្ដាយ ឬអាណាព្យាបាលដែលបង់ប្រាក់ឱ្យអ្នក",
  "pay_p": "ពួកគេអាចបង់ប្រាក់សម្រាប់អ្វីៗឱ្យអ្នកនៅលើកម្មវិធី HeartBank®។ ពេលនេះ មានន័យថាថ្លៃ @name នៅលើ 333.eco។ ការបង់ប្រាក់មិនផ្ដល់ឱ្យពួកគេនូវសិទ្ធិលើទំព័ររបស់អ្នកទេ ហើយអ្នកណាម្នាក់ក្នុងចំណោមអ្នកទាំងពីរ អាចបញ្ចប់វាបានគ្រប់ពេល។",
  "pay_btn": "យកលេខកូដសម្រាប់ពួកគេ",
  "pay_said": "អ្នកបានស្នើ៖ មនុស្សម្នាក់ដែលអាចបង់ប្រាក់ឱ្យអ្នក។",
  "pay_code_p": "ផ្ដល់វាឱ្យឪពុកម្ដាយ ឬអាណាព្យាបាលរបស់អ្នក ដោយផ្ទាល់ ឬតាមមធ្យោបាយដែលអ្នកទាំងពីរទុកចិត្ត។ ពួកគេបញ្ចូលវានៅក្រោម គ្រួសារ បន្ទាប់ពីពួកគេបានចូល។ វាប្រើបានតែម្ដង ក្នុងរយៈពេល ៣០ នាទី។",
  "payq_h": "បង់ប្រាក់ឱ្យ {0} ឬ?", "payq_p": "{0} សុំឱ្យអ្នកក្លាយជាមនុស្សដែលអាចបង់ប្រាក់ឱ្យពួកគេ។",
  "payq_fine": "ការបង់ប្រាក់មិនផ្ដល់ឱ្យអ្នកនូវសិទ្ធិលើទំព័ររបស់ពួកគេទេ។ អ្នកណាម្នាក់ក្នុងចំណោមអ្នកទាំងពីរ អាចបញ្ចប់វាបានគ្រប់ពេល។",
  "k_pay_adult": "អ្នកអាចបង់ប្រាក់ឱ្យ {0}", "k_pay_minor": "{0} អាចបង់ប្រាក់ឱ្យអ្នក",
  "payer_h": "អ្នកដែលអាចបង់ប្រាក់ឱ្យអ្នក", "payee_h": "អ្នកអាចបង់ប្រាក់ឱ្យ",
  "guard_age_h": "តើអ្នកមានអាយុប៉ុន្មាន?",
  "guard_age_p": "យើងសួរតែម្ដង។ ក្រោមអាយុ ១៣ ឆ្នាំ ឪពុកម្ដាយ ឬអាណាព្យាបាលមើលថែគណនីរបស់អ្នក។ យើងរក្សាទុកតែការពិតនោះ មិនដែលរក្សាថ្ងៃខែឆ្នាំកំណើតរបស់អ្នកទេ។",
  "age_u13": "ក្រោម ១៣ ឆ្នាំ",
  "guard_h": "ឪពុកម្ដាយ ឬអាណាព្យាបាលដែលមើលថែអ្នក",
  "guard_p": "ក្រោមអាយុ ១៣ ឆ្នាំ ឪពុកម្ដាយ ឬអាណាព្យាបាលមើលថែអ្នកនៅលើកម្មវិធី HeartBank®។ ពេលនេះ មានន័យថាទំព័ររបស់អ្នកនៅលើ 333.eco៖ ពួកគេជ្រើសរើសថាតើវាបង្ហាញឬអត់ និងអ្វីដែលវាបង្ហាញ។",
  "guard_said": "អ្នកបានស្នើ៖ មនុស្សម្នាក់ដើម្បីមើលថែអ្នក។",
  "guardq_h": "មើលថែ {0} ឬ?", "guardq_p": "{0} និយាយថា ពួកគេមានអាយុក្រោម ១៣ ឆ្នាំ ហើយសុំឱ្យអ្នកមើលថែពួកគេ។",
  "guardq_fine": "អ្នកនឹងជ្រើសរើសថាតើទំព័ររបស់ពួកគេនៅលើ 333.eco បង្ហាញឬអត់ និងអ្វីដែលវាបង្ហាញ។ ពួកគេមិនអាចបញ្ចប់ការនេះតែម្នាក់ឯងបានទេ ប៉ុន្តែអ្នកអាចបញ្ចប់បានគ្រប់ពេល។",
  "k_guard_adult": "អ្នកមើលថែ {0}", "k_guard_minor": "{0} មើលថែអ្នក",
  "guarded_h": "អ្នកដែលមើលថែអ្នក", "guardian_h": "អ្នកមើលថែ",
  "guard_only": "មានតែពួកគេទេដែលអាចបញ្ចប់ការនេះ។ បើវាមិនត្រឹមត្រូវ សូមប្រាប់យើងតាម abuse@333.eco។",
  "r_adult_only": "ការបង់ប្រាក់ឱ្យនរណាម្នាក់ ឬការមើលថែពួកគេ គឺសម្រាប់មនុស្សអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។",
  "r_has_payer": "អ្នកមានមនុស្សម្នាក់ដែលអាចបង់ប្រាក់ឱ្យអ្នករួចហើយ។",
  "r_has_guardian": "អ្នកមានមនុស្សម្នាក់ដែលមើលថែអ្នករួចហើយ។",
  "r_pay_cap": "អ្នកបង់ប្រាក់ឱ្យមនុស្សច្រើនបំផុតតាមដែលមនុស្សម្នាក់អាចធ្វើបានរួចហើយ។",
  "r_guard_cap": "អ្នកមើលថែមនុស្សច្រើនបំផុតតាមដែលមនុស្សម្នាក់អាចធ្វើបានរួចហើយ។",
  "r4_list_h": "បន្ទាត់បដិសេធ៖ ការបង់ប្រាក់ និងការមើលថែ",
})
assert set(DT["en"]) == set(DT["km"]), "R4: the two languages carry different keys"
TEEN, KID = "B:5QPH-8TWR-2K6S", "B:9MXD-4FJ7-NB3Q"   # the same made-up teen and preteen as the A757 drawings (minors_boards.py)
CODE_T, CODE_K = "T6QH3WN8KD", "P4ZC7RX2MB"

ICONS = {
    "bell": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"></path><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"></path></svg>',  # src/ui.ts bellButton
    "key": '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M13 12h9M19 12v4M16 12v3" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',  # src/ui.ts KEY_ICON
}

CSS = """
.nh{display:flex;align-items:center;justify-content:space-between;padding:18px 0 8px}
.nh .hr{gap:8px}
.n-bell{position:relative;display:grid;place-items:center;width:30px;height:28px;color:var(--ink)}
.n-bell .dot{position:absolute;top:2px;right:4px;width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 2px var(--bg)}
.n-out{display:inline-flex;align-items:center;height:28px;padding:0 11px;font-size:12px;border:1px solid var(--line-strong);border-radius:999px;color:var(--ink);white-space:nowrap}
.n-strip{position:relative;display:flex;gap:2px;margin:2px -20px 10px;padding:0 20px;border-bottom:1px solid var(--line);overflow:hidden;white-space:nowrap}
.n-strip .in{display:flex;gap:2px;transform:translateX(var(--shift,0px))}
.n-strip span{padding:8px 11px;font-size:14px;font-weight:600;color:var(--ink-dim);border-bottom:2px solid transparent;margin-bottom:-1px}
.n-strip span.name{color:var(--ink);font-weight:650}
.n-strip span.on{color:var(--ink);border-bottom-color:var(--accent)}
.n-strip .more{position:absolute;right:0;top:0;bottom:0;width:48px;display:flex;align-items:center;justify-content:flex-end;padding-right:22px;
  font:600 20px/1 var(--font-text);color:var(--ink-dim);background:linear-gradient(to right,transparent,var(--bg) 55%)}
.n-h1{font-size:28px;line-height:1.2;margin:10px 0 6px;letter-spacing:-.015em}
.n-sh{font-size:13px;letter-spacing:.02em;color:var(--ink-dim);margin:22px 0 6px;text-transform:uppercase}
.km .n-sh{text-transform:none;letter-spacing:0}
.n-t{font-size:15px;font-weight:600;margin:0;color:var(--ink)}
.card .n-t{color:var(--ink)}
.n-s{font-size:12.5px;color:var(--ink-dim);margin:2px 0 0}
.n-s .n-addr{font-weight:500}
.card .n-p{margin:6px 0 0;color:var(--ink);font-size:14px}
.n-addr{font-family:var(--font-mono);font-weight:600;letter-spacing:.02em;white-space:nowrap}
.n-code{font:600 22px var(--font-mono);letter-spacing:.12em;margin:4px 0 0;color:var(--ink)}
.n-inrow{display:flex;gap:8px;align-items:stretch;margin-top:8px}
.n-inrow .field{flex:1;min-width:0;margin:0;font-family:var(--font-mono);font-size:16px;letter-spacing:.08em}
.n-inrow .btn{width:auto;margin:0;padding:0 16px;display:inline-flex;align-items:center}
.n-radio{display:flex;align-items:center;gap:10px;padding:10px 0;font-size:15px;border-top:1px solid var(--line)}
.n-radio:first-of-type{border-top:0}
.n-radio i{flex:none;width:20px;height:20px;border-radius:50%;border:2px solid var(--line-strong)}
.n-toast{position:absolute;left:20px;right:20px;bottom:150px;background:var(--ink);color:var(--bg);border-radius:14px;padding:12px 14px;font-size:14px;box-shadow:0 8px 24px rgba(0,0,0,.2)}
.n-toasts .n-toast{position:static;margin:0 0 10px}
.n-toasts .n-k{font:11px var(--font-mono);color:var(--ink-faint);margin:12px 0 4px}
.n-what{color:var(--ink);font-size:15px}
.n-what strong{font-weight:650}
.n-more{display:block;text-align:center;margin:14px 0 0;color:var(--accent);font-weight:600;font-size:15px}
.n-tag{display:inline-block;font-size:12.5px;border:1px solid var(--line-strong);border-radius:999px;padding:2px 10px;color:var(--ink-dim)}
.n-row{padding:12px 0;border-top:1px solid var(--line)}
.n-row:first-child{border-top:0}
.n-row .t{font-size:14px}.n-row .s{font-size:12.5px;color:var(--ink-dim)}
.n-sheet{position:absolute;left:0;right:0;top:120px;bottom:0;padding:10px 20px 28px;background:var(--bg);border-radius:22px 22px 0 0;box-shadow:0 -8px 30px rgba(0,0,0,.18)}
.n-sheet .top{display:flex;align-items:center;justify-content:space-between;margin:6px 0 8px}
.n-sheet h2{font-size:18px;margin:0}
.n-sheet .clr{font-size:14px;color:var(--accent);font-weight:600}
.n-item{padding:12px 0;border-top:1px solid var(--line)}
.n-item .t{font-size:15px}.n-item .s{font-size:12.5px;color:var(--ink-dim);margin-top:2px}
footer.nf{display:block}
footer.nf p{margin:0 0 8px}
.nf .frow{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.nf .frow p{margin:0}
.nf .lnk{color:var(--ink-dim);text-decoration:underline}
"""


def _(d, k, *a):
    s = d[k]
    return s.format(*a) if a else s


def addr(a):
    return '<span class="n-addr">%s</span>' % a


def sh(text):
    return '<div class="n-sh">%s</div>' % text


def btn(text, ghost=False, key=False):
    return '<button class="btn%s">%s%s</button>' % (" ghost" if ghost else "", ICONS["key"] if key else "", text)


def fine(text):
    return '<p class="fine">%s</p>' % text


def card(inner, top=0):
    return '<div class="card"%s>%s</div>' % (' style="margin-top:%dpx"' % top if top else "", inner)


def radios(*labels):
    """Choices drawn with NONE selected: nothing is pre-filled (the person picks)."""
    return "".join('<div class="n-radio"><i></i><span>%s</span></div>' % l for l in labels)


def family_spot():
    """One spot drawing for the Family page: three drawn figures joined by two lines, no tree and no count."""
    return ('<svg class="spot" width="96" height="44" viewBox="0 0 96 44" aria-hidden="true">'
            '<path d="M24 22 H72" stroke="var(--line-strong)" stroke-width="2"/><path d="M48 22 V12" stroke="var(--line-strong)" stroke-width="2"/>'
            + person(14, 22, "var(--accent)", "#c68b59", "#2b2118", "bun", .32) + person(82, 22, "#6b7a99", "#8d5a3b", "#1d1612", "cap", .32)
            + person(48, 12, "#9c6b98", "#e0ac7e", "#3a2a1f", "pigtails", .26) + '</svg>')


# ── the Family page ───────────────────────────────────────────────────────────────────────────────────────────────────
def _head(d):
    return '<h1 class="n-h1">%s</h1><p class="lede">%s</p>' % (d["fam_h"], d["fam_lede"])


def _add(d):
    return card('<p class="n-t">%s</p><p class="n-p">%s</p>%s' % (d["add_h"], d["add_p"], btn(d["add_h"])))


def _enter(d, value=""):
    return card('<p class="n-t">%s</p><p class="n-p">%s</p><div class="n-inrow"><div class="field">%s</div><span class="btn">%s</span></div>'
                % (d["enter_h"], d["enter_p"], value or "&nbsp;", d["cont"]), 12)


def _link(d, who, label, body):
    return card('<p class="n-t">%s</p><p class="n-s">%s</p>%s' % (label, _(d, "linked_on", addr(who)), body), 12)


def N1(t, d):    # the Family page before any link: a plain line where links will show (never what did not happen)
    return (_head(d) + card(family_spot() + '<p class="n-p" style="margin:0">%s</p>' % d["only"]) + _add(d) + _enter(d) +
            sh(d["links_h"]) + '<p class="n-p">%s</p>' % d["links_none"])


def N1p(t, d):   # an account with no passkey yet: one line and one way on (a session alone never makes a link)
    return _head(d) + card('<p class="n-p" style="margin:0">%s</p>%s' % (d["nopk"], btn(d["addpk"])))


def N2(t, d):    # the first step: the age question, asked once (SPEC §10.9); neither answer pre-selected
    return ('<h1 class="n-h1">%s</h1>' % d["add_h"] +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (d["age_h"], d["age_p"], radios(d["age_yes"], d["age_no"]), btn(d["cont"]))) +
            fine(d["age_later"]))


def N3(t, d):    # parent or child: no subtype is asked
    return ('<h1 class="n-h1">%s</h1>' % d["add_h"] + card(radios(d["i_parent"], d["they_parent"]) + btn(d["get_code"])) +
            fine(d["kind_p"]) + fine(d["partner"]) + fine(d["cap_p"]))


def N4(t, d):    # the code to give them: its life stated once; never sent by us
    return ('<h1 class="n-h1">%s</h1>' % d["code_h"] +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-code">%s</p><p class="n-p">%s</p>%s'
                 % (d["code_said"], CODE, d["code_p"], btn(d["cancel"], True))) + fine(d["code_never"]))


def N5(t, d):    # B, logged in, enters the code on their own Family page
    return _head(d) + _enter(d, CODE) + sh(d["links_h"]) + '<p class="n-p">%s</p>' % d["links_none"]


def N6(t, d):    # B sees A's claim and A's B:address, and answers
    return ('<h1 class="n-h1">%s</h1>' % _(d, "claim_h", addr(A)) +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "claim_parent", addr(A)), d["claim_true"], btn(d["yes"], key=True), btn(d["no"], True))) +
            fine(d["claim_see"]))


def _press(d, line):
    """sign.333.eco's Confirm page (public/confirm.html): the title, who asks and what, the lede, the button, Not now."""
    return ('<h1 class="n-h1">%s</h1><p class="lede n-what"><strong>login.333.eco</strong> %s %s</p><p class="lede">%s</p>%s<span class="n-more">%s</span>'
            % (d["c_title"], _(d, "c_asks", "").strip(), line, d["c_lede"], btn(d["c_go"], key=True), d["c_no"]))


def N7(t, d):    # B's press: a new Confirm kind, with the other party's B:address in a new slot
    return _press(d, _(d, "k_parent", addr(A)))


def N7b(t, d):   # B, after pressing: what IS (B said yes; it is made at A's yes), no clock, and B may take it back
    return (_head(d) + card('<p class="n-p" style="margin:0">%s</p>%s' % (_(d, "b_wait", addr(A)), btn(d["take_back"], True))) +
            _add(d).replace('class="card"', 'class="card" style="margin-top:12px"', 1) + _enter(d))


def N8(t, d):    # A: the bell's dot, and B's yes waiting on A's page (A presses second)
    return (_head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "said_yes", addr(B)), d["link_q"], btn(d["yes"], key=True), btn(d["no"], True))) +
            _add(d).replace('class="card"', 'class="card" style="margin-top:12px"', 1) + _enter(d))


def N8s(t, d):   # A: the bell's sheet (public/bell.js), the alert in its own words, newest first
    return N8(t, d) + _sheet(d, [("a_asked", "when1")])


def N8p(t, d):   # A's press
    return _press(d, _(d, "k_child", addr(B)))


def _sheet(d, items):
    """public/bell.js: Alerts, Clear all, each item its words and its time, newest first."""
    return ('<div class="scrim"></div><div class="n-sheet"><div class="grab"></div><div class="top"><h2>%s</h2><span class="clr">%s</span></div>%s</div>'
            % (d["bell_h"], d["bell_clear"], "".join('<div class="n-item"><div class="t">%s</div><div class="s">%s</div></div>' % (d[k], d[w]) for k, w in items)))


def N9(t, d):    # made: the link on A's page; what can happen next said once, nothing drawn missing
    body = '<p class="n-p">%s</p>%s%s' % (d["can_confirm"], btn(d["get_wcode"], True), btn(d["end"], True))
    return _head(d) + sh(d["links_h"]) + _link(d, B, d["your_child"], body).replace(' style="margin-top:12px"', "", 1) + _add(d).replace('class="card"', 'class="card" style="margin-top:12px"', 1) + _enter(d)


def N9b(t, d):   # made, B's view
    body = '<p class="n-p">%s</p>%s%s' % (d["can_confirm"], btn(d["get_wcode"], True), btn(d["end"], True))
    return _head(d) + sh(d["links_h"]) + _link(d, A, d["your_parent"], body).replace(' style="margin-top:12px"', "", 1) + _add(d).replace('class="card"', 'class="card" style="margin-top:12px"', 1) + _enter(d)


def N10(t, d):   # the code for a relative or a shared household's keeper to confirm the link
    return ('<h1 class="n-h1">%s</h1>' % d["w_h"] +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-code">%s</p><p class="n-p">%s</p>%s'
                 % (_(d, "w_for", addr(B)), WCODE, d["w_p"], btn(d["cancel"], True))) + fine(d["w_who"]))


def N11(t, d):   # W, who entered the code, sees the link; that W's own B:address is kept with it is said before the press
    return ('<h1 class="n-h1">%s</h1>' % d["wq_h"] +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "wq_p", addr(A), addr(B)), d["wq_true"], btn(d["yes"], key=True), btn(d["no"], True))) +
            fine(d["wq_kept"]))


def N12(t, d):   # W's press
    return _press(d, _(d, "k_witness", addr(A), addr(B)))


def N13(t, d):   # confirmed: the link, who confirmed it, the one lay sentence, and the export
    link = _link(d, B, d["your_child"], '<p class="n-p">%s</p>%s' % (_(d, "confirmed_by", addr(W)), btn(d["end"], True))).replace(' style="margin-top:12px"', "", 1)
    layer = card(family_spot() + '<p class="n-t">%s</p><p class="n-p">%s</p><p class="n-p">%s</p>' % (d["layer_h"], d["layer_p"], d["layer_apps"]), 12)
    export = card('%s<p class="fine" style="margin-top:8px">%s</p>' % (btn(d["dl"], True), d["dl_p"]), 12)
    return _head(d) + sh(d["links_h"]) + link + layer + export


def N14(t, d):   # an outside app asks at log-in: the new line beside the live ones (presence only; one offer per app)
    return ('<h1 class="n-h1">%s</h1><p class="lede"><span class="n-tag">%s %s</span></p>' % (_(d, "consent_title", APP), d["asked_by"], APP) +
            card('<h2>%s</h2><p class="n-p">%s</p><p class="n-p">%s</p><p class="n-p">%s</p><p class="fine">%s</p>'
                 % (_(d, "consent_what", APP), _(d, "consent_openid", APP), d["consent_poh"], d["consent_kin"], d["consent_no"])) +
            btn(d["allow"]) + btn(d["cancel_c"], True))


def N15(t, d):   # ending a link: the consequence said once, before the press
    return ('<h1 class="n-h1">%s</h1>' % _(d, "end_h", addr(B)) +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-p">%s</p>%s%s' % (d["end_p"], d["end_last"], btn(d["end_go"], key=True), btn(d["cancel"], True))))


def N15p(t, d):  # the press that ends a link
    return _press(d, _(d, "k_end", addr(B)))


def N16(t, d):   # History: the link's rows beside a log-in (each person's own history keeps a row)
    km = d is DT["km"]   # the times as login's History writes them (Intl, timeStyle short): 12-hour in English, 24-hour in Khmer
    rows = [(_(d, "h_ended", addr(B)), _(d, "h_when", "15:40" if km else "3:40 PM")),
            (_(d, "h_conf", addr(W)), _(d, "h_when", "14:31" if km else "2:31 PM")),
            (_(d, "h_made", addr(B)), _(d, "h_when", "14:09" if km else "2:09 PM")),
            (d["h_login"], _(d, "h_when", "14:03" if km else "2:03 PM"))]
    return ('<h1 class="n-h1">%s</h1>' % d["hist_h"] +
            card("".join('<div class="n-row"><div class="t">%s</div><div class="s">%s</div></div>' % r for r in rows)))


def N16s(t, d):  # B's bell later that day, newest first (opening the sheet is seeing: no dot); B's page holds no link now
    return N1(t, d) + _sheet(d, [("a_ended", "when_e"), ("a_conf", "when_c"), ("a_made", "when2")])


def N17(t, d):   # a code that doesn't work: a toast; the field stays for another try
    return N5(t, d) + '<div class="n-toast" role="status">%s</div>' % d["r_code"]


REFUSALS = ["r_code", "r_own", "r_other_way", "r_cap", "r_fit", "r_teen", "r_party", "r_who"]
WHO_READS = {  # the step each line arrives at, and who reads it: only the person it is about (SPEC §10.3, decided here)
    "r_code": "entering a code", "r_own": "entering a code from your own account", "r_other_way": "entering a code (a direct link you are in)",
    "r_cap": "asking for a parent, or answering one, when you already have 4 (only to you)",
    "r_fit": "a cycle through other links, or an age that cannot fit (names no one, no relation)",
    "r_teen": "a teen entering a code to confirm", "r_party": "a party entering the code for their own link",
    "r_who": "someone with no link to either, and no household they share",
}


def N18(t, d):   # every refusal line, each as its toast
    return ('<h1 class="n-h1">%s</h1><p class="lede">%s</p><div class="n-toasts">' % (d["r_list_h"], d["r_list_p"]) +
            "".join('<div class="n-k">%s</div><div class="n-toast">%s</div>' % (WHO_READS[k], d[k]) for k in REFUSALS) + "</div>")


# ── R4 boards: the payer (a teen) and the guardian (a preteen) ──────────────────────────────────────────────────────────────────
def _held(d, h, who, end=True, extra=""):
    return sh(h) + card('<p class="n-t">%s</p><p class="n-s">%s</p>%s%s' % (addr(who), _(d, "linked_on", "").replace(" · ", "", 1).strip(), extra, btn(d["end"], True) if end else ""))


def N20(t, d):   # the teen arrives from 333.eco's button: the payer card (never a standing line on Family)
    return _head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s' % (d["pay_h"], d["pay_p"], btn(d["pay_btn"])))


def N21(t, d):   # the teen's code for a parent or guardian
    return ('<h1 class="n-h1">%s</h1>' % d["code_h"] +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-code">%s</p><p class="n-p">%s</p>%s' % (d["pay_said"], CODE_T, d["pay_code_p"], btn(d["cancel"], True))) +
            fine(d["code_never"]))


def N22(t, d):   # the adult entered it: the ask, and what paying is not
    return ('<h1 class="n-h1">%s</h1>' % _(d, "payq_h", addr(TEEN)) +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "payq_p", addr(TEEN)), d["payq_fine"], btn(d["yes"], key=True), btn(d["no"], True))) +
            fine(d["claim_see"]))


def N23(t, d):   # the adult's press
    return _press(d, _(d, "k_pay_adult", addr(TEEN)))


def N24(t, d):   # the teen's press
    return _press(d, _(d, "k_pay_minor", addr(A)))


def N25(t, d):   # made: the teen's Family
    return _head(d) + _held(d, d["payer_h"], A)


def N26(t, d):   # made: the adult's Family
    return _head(d) + _held(d, d["payee_h"], TEEN)


def N27(t, d):   # the guardian hand-off asks the age with a third answer; "Under 13" is never kept as a band (§10.9)
    return ('<h1 class="n-h1">%s</h1>' % d["fam_h"] +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (d["guard_age_h"], d["guard_age_p"], radios(d["age_yes"], d["age_no"], d["age_u13"]), btn(d["cont"]))))


def N28(t, d):   # the preteen arrives from 333.eco's button: the guardian card
    return _head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s' % (d["guard_h"], d["guard_p"], btn(d["pay_btn"])))


def N29(t, d):   # the preteen's code
    return ('<h1 class="n-h1">%s</h1>' % d["code_h"] +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-code">%s</p><p class="n-p">%s</p>%s' % (d["guard_said"], CODE_K, d["pay_code_p"], btn(d["cancel"], True))) +
            fine(d["code_never"]))


def N30(t, d):   # the adult entered it: the ask, what looking after means, and that the preteen can't end it alone
    return ('<h1 class="n-h1">%s</h1>' % _(d, "guardq_h", addr(KID)) +
            card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "guardq_p", addr(KID)), d["guardq_fine"], btn(d["yes"], key=True), btn(d["no"], True))) +
            fine(d["claim_see"]))


def N31(t, d):   # the adult's press
    return _press(d, _(d, "k_guard_adult", addr(KID)))


def N32(t, d):   # the preteen's press
    return _press(d, _(d, "k_guard_minor", addr(A)))


def N33(t, d):   # made: the preteen's Family, no End (a preteen never ends it alone), the conduct address said once
    return _head(d) + _held(d, d["guarded_h"], A, end=False, extra='<p class="n-p">%s</p>' % d["guard_only"])


def N34(t, d):   # made: the guardian's Family
    return _head(d) + _held(d, d["guardian_h"], KID)


R4_REFUSALS = ["r_adult_only", "r_has_payer", "r_has_guardian", "r_pay_cap", "r_guard_cap"]
R4_WHO = {"r_adult_only": "a minor entering a code to pay for, or look after, someone", "r_has_payer": "a teen asking for a code (only to them)",
          "r_has_guardian": "a preteen asking for a code (only to them)", "r_pay_cap": "an adult at the cap, entering a code (only to them)",
          "r_guard_cap": "an adult at the cap, entering a code (only to them)"}


def N35(t, d):   # R4's refusal lines, each read only by the person it is about
    return ('<h1 class="n-h1">%s</h1><p class="lede">%s</p><div class="n-toasts">' % (d["r4_list_h"], d["r_list_p"]) +
            "".join('<div class="n-k">%s</div><div class="n-toast">%s</div>' % (R4_WHO[k], d[k]) for k in R4_REFUSALS) + "</div>")


# ── R5 (login SPEC §10.30, ruled 2026-12-03; drawn the same day): HOUSEHOLDS. Made and joined starting from the app that uses it, by a
#    hand-off to Family (/family?for=household); ONE private name, seen only by its members; the maker is the first keeper, a keeper may
#    make another adult member a keeper (they press yes), a keeper may step down but never the last one while others are in it; joining
#    by a keeper's one-time code, both press (a teen their own, a preteen through their guardian's press). And F3: a keeper of a household
#    both people share confirms their kinship link in a relative's place (§10.5). Every word below is NEW (no household screen is live);
#    the frame, the press page and the reused lines are copied as above. The Khmer is OUR draft: household = គ្រួសារ, as the live
#    lines already say (អ្នករក្សាគ្រួសារ), so it collides with the tab's name; a native reader's call.
#    Drawn defaults (each the substrate's, correctable; login SPEC §10.31): the household's NAME is drawn only on a member's own
#    screens (never the press page, an alert, History, or a person not yet in it); people are shown only by B:address (login holds
#    no @name); nothing on the list tells one member another's age or who looks after whom.
DT["en"].update({
  "hh_door_h": "Make a household",
  "hh_door_p": "A household is the people who keep something together on a HeartBank® app, such as a Family Kitty℠. You name it and you're its first keeper. Others join with a code you give them.",
  "hh_enter_h": "Join a household", "hh_enter_p": "Enter the code a keeper of the household gave you.",
  "hh_only": "Only the people in a household see its name and who is in it, and so do the HeartBank® apps that use it. It's never public, and apps outside HeartBank® never see it.",
  "hh_name_h": "Name your household", "hh_name_p": "A name the people in it will know it by, in any language.",
  "hh_name_never": "This name is never public and never a #tag, and apps outside HeartBank® never see it.",
  "hh_first": "You'll be its first keeper: you give codes to join, and you can make another adult in it a keeper too.",
  "hh_make_go": "Make it, with my passkey",
  "c_lede_hh": "Your passkey shows a person, not a program, is doing this. Nothing is made public: the household is kept privately at login.333.eco, for the people in it and the HeartBank® apps that use it.",
  "k_hh_make": "you make a household and keep it", "k_hh_join": "you join a household kept by {0}", "k_hh_add": "{0} joins a household you keep",
  "k_hh_for": "{0} joins a household kept by {1}", "k_hh_keeper": "you become a keeper of a household kept by {0}",
  "k_hh_step": "you step down as a keeper of a household", "k_hh_leave": "you leave a household kept by {0}",
  "k_hh_out": "{0} leaves a household kept by {1}", "k_hh_end": "you end a household you keep",
  "hh_list_h": "Your households", "hh_keeper": "Keeper", "hh_you": "You",
  "hh_get_code": "Get a code to join", "hh_mk": "Make a keeper", "hh_step": "Step down as keeper", "hh_leave": "Leave this household",
  "hh_end": "End the household",
  "hh_code_h": "A code to join {0}",
  "hh_code_p": "Give it to the person joining, in person or by a way you both trust. They enter it once they've logged in. It works once, within 30 minutes.",
  "hh_code_u13": "For someone under 13, give it to their parent or guardian.",
  "hhq_h": "Join a household kept by {0}?", "hhq_p": "They gave you this code. You'll see the household's name once you're in it.",
  "hhq_see": "Everyone in it will see your B:address, and the HeartBank® apps that use it will know you're in it. Never your email or phone.",
  "hhq_leave": "You can leave it at any time.",
  "hh_wait": "You said yes: you join a household kept by {0}. You're in once they say yes too.",
  "hh_said_yes": "{0} entered your code and said yes: they join {1}.", "hh_add_q": "Add them?",
  "hh_said_for": "{0} entered your code and said yes for {1}, who they look after: {1} joins {2}.",
  "r_hh_u13": "Under 13, your parent or guardian adds you to a household, on their own Family page.",
  "hh_who_h": "Who joins?", "hh_who_me": "Me", "hh_who_kid": "{0}, who I look after",
  "hh_u13_card": "Your parent or guardian can take you out of it.",
  "hh_takeout": "Take them out of it", "hh_you_look": "You look after them",
  "hhk_h": "Make {0} a keeper too?",
  "hhk_p": "They're asked on their own Family page, and become a keeper only if they say yes with their passkey. Nothing changes unless they do.",
  "hhk_what": "A keeper gives codes to join, can make another adult in it a keeper, and can end the household.",
  "hhk_go": "Ask them", "hhk_ask": "A keeper of {0} asks you to be a keeper too.",
  "hhs_h": "Step down as a keeper of {0}?", "hhs_p": "You stay in it, and a keeper can make you one again later.",
  "hhs_go": "Step down, with my passkey",
  "r_hh_last": "You're its only keeper while others are in it. Make another adult in it a keeper first.",
  "hhl_h": "Leave {0}?",
  "hhl_p": "You're taken out of it. Its keepers are told, and so are the HeartBank® apps that use it. You can join again with a new code.",
  "hhl_go": "Leave, with my passkey",
  "hhe_h": "End {0}?",
  "hhe_p": "It ends for everyone in it, and each of them is told. The HeartBank® apps that use it are told it ended. Each of you keeps a line in History.",
  "hh_wq_why": "You can confirm it as a keeper of {0}, a household both of them are in.",
  "a_hh_asked": "Someone entered your code to join a household you keep.", "a_hh_joined": "You're now in a household.",
  "a_hh_kask": "A keeper asked you to be a keeper of a household too.", "a_hh_kmade": "Someone in a household you keep became a keeper too.",
  "a_hh_stepped": "A keeper of a household you keep stepped down.", "a_hh_left": "Someone left a household you keep.",
  "a_hh_ended": "A household you were in was ended.",
  "hw1": "Dec 3, 2026, 1:05 PM", "hw2": "Dec 3, 2026, 1:12 PM", "hw3": "Dec 3, 2026, 2:40 PM", "hw4": "Dec 3, 2026, 4:18 PM",
  "h_hh_made": "Household made · you keep it", "h_hh_joined": "Household joined · kept by {0}", "h_hh_keeper": "Became a keeper · a household kept by {0}",
  "h_hh_left": "Household left · kept by {0}", "h_hh_ended": "Household ended · by {0}",
  "h_when_hh": "login.333.eco · Dec 3, 2026, {0}",
  "r_hh_adult": "Only someone 18 or older can make a household.", "r_hh_in": "You're already in this household.",
  "r_hh_cap": "You're in as many households as one person can be.", "r_hh_kadult": "A keeper is someone 18 or older.",
  "r5_list_h": "Refusal lines: households",
})
DT["km"].update({
  "hh_door_h": "បង្កើតគ្រួសារមួយ",
  "hh_door_p": "គ្រួសារមួយ គឺជាមនុស្សដែលរក្សាអ្វីមួយជាមួយគ្នា នៅលើកម្មវិធី HeartBank® ដូចជា Family Kitty℠ ជាដើម។ អ្នកដាក់ឈ្មោះវា ហើយអ្នកជាអ្នករក្សាដំបូងរបស់វា។ អ្នកផ្សេងចូលរួមដោយលេខកូដដែលអ្នកផ្ដល់ឱ្យពួកគេ។",
  "hh_enter_h": "ចូលរួមក្នុងគ្រួសារមួយ", "hh_enter_p": "បញ្ចូលលេខកូដដែលអ្នករក្សាគ្រួសារបានផ្ដល់ឱ្យអ្នក។",
  "hh_only": "មានតែមនុស្សនៅក្នុងគ្រួសារមួយប៉ុណ្ណោះ ដែលឃើញឈ្មោះរបស់វា និងអ្នកដែលនៅក្នុងវា ហើយកម្មវិធី HeartBank® ដែលប្រើវាក៏ឃើញដែរ។ វាមិនដែលជាសាធារណៈទេ ហើយកម្មវិធីក្រៅ HeartBank® មិនដែលឃើញវាទេ។",
  "hh_name_h": "ដាក់ឈ្មោះគ្រួសាររបស់អ្នក", "hh_name_p": "ឈ្មោះដែលមនុស្សនៅក្នុងវានឹងស្គាល់វា ជាភាសាណាក៏បាន។",
  "hh_name_never": "ឈ្មោះនេះមិនដែលជាសាធារណៈ មិនដែលជា #tag ហើយកម្មវិធីក្រៅ HeartBank® មិនដែលឃើញវាទេ។",
  "hh_first": "អ្នកនឹងជាអ្នករក្សាដំបូងរបស់វា៖ អ្នកផ្ដល់លេខកូដដើម្បីចូលរួម ហើយអ្នកអាចធ្វើឱ្យមនុស្សពេញវ័យម្នាក់ទៀតនៅក្នុងវា ក្លាយជាអ្នករក្សាផងដែរ។",
  "hh_make_go": "បង្កើតវា ដោយ passkey របស់ខ្ញុំ",
  "c_lede_hh": "សោសម្ងាត់របស់អ្នកបង្ហាញថាមនុស្សម្នាក់ មិនមែនកម្មវិធីទេ ដែលកំពុងធ្វើរឿងនេះ។ គ្មានអ្វីត្រូវបានផ្សព្វផ្សាយជាសាធារណៈទេ៖ គ្រួសារត្រូវបានរក្សាទុកជាឯកជននៅ login.333.eco សម្រាប់មនុស្សនៅក្នុងវា និងកម្មវិធី HeartBank® ដែលប្រើវា។",
  "k_hh_make": "អ្នកបង្កើតគ្រួសារមួយ ហើយរក្សាវា", "k_hh_join": "អ្នកចូលរួមក្នុងគ្រួសារមួយ ដែលរក្សាដោយ {0}", "k_hh_add": "{0} ចូលរួមក្នុងគ្រួសារមួយដែលអ្នករក្សា",
  "k_hh_for": "{0} ចូលរួមក្នុងគ្រួសារមួយ ដែលរក្សាដោយ {1}", "k_hh_keeper": "អ្នកក្លាយជាអ្នករក្សាគ្រួសារមួយ ដែលរក្សាដោយ {0}",
  "k_hh_step": "អ្នកឈប់ធ្វើជាអ្នករក្សាគ្រួសារមួយ", "k_hh_leave": "អ្នកចេញពីគ្រួសារមួយ ដែលរក្សាដោយ {0}",
  "k_hh_out": "{0} ចេញពីគ្រួសារមួយ ដែលរក្សាដោយ {1}", "k_hh_end": "អ្នកបញ្ចប់គ្រួសារមួយដែលអ្នករក្សា",
  "hh_list_h": "គ្រួសាររបស់អ្នក", "hh_keeper": "អ្នករក្សា", "hh_you": "អ្នក",
  "hh_get_code": "យកលេខកូដដើម្បីចូលរួម", "hh_mk": "ធ្វើជាអ្នករក្សា", "hh_step": "ឈប់ធ្វើជាអ្នករក្សា", "hh_leave": "ចេញពីគ្រួសារនេះ",
  "hh_end": "បញ្ចប់គ្រួសារនេះ",
  "hh_code_h": "លេខកូដដើម្បីចូលរួមក្នុង {0}",
  "hh_code_p": "ផ្ដល់វាឱ្យមនុស្សដែលនឹងចូលរួម ដោយផ្ទាល់ ឬតាមមធ្យោបាយដែលអ្នកទាំងពីរទុកចិត្ត។ ពួកគេបញ្ចូលវា បន្ទាប់ពីពួកគេបានចូល។ វាប្រើបានតែម្ដង ក្នុងរយៈពេល ៣០ នាទី។",
  "hh_code_u13": "សម្រាប់មនុស្សអាយុក្រោម ១៣ ឆ្នាំ សូមផ្ដល់វាឱ្យឪពុកម្ដាយ ឬអាណាព្យាបាលរបស់ពួកគេ។",
  "hhq_h": "ចូលរួមក្នុងគ្រួសារមួយ ដែលរក្សាដោយ {0} ឬ?", "hhq_p": "ពួកគេបានផ្ដល់លេខកូដនេះឱ្យអ្នក។ អ្នកនឹងឃើញឈ្មោះគ្រួសារ នៅពេលអ្នកនៅក្នុងវា។",
  "hhq_see": "អ្នកទាំងអស់នៅក្នុងវានឹងឃើញ B:address របស់អ្នក ហើយកម្មវិធី HeartBank® ដែលប្រើវានឹងដឹងថាអ្នកនៅក្នុងវា។ មិនដែលឃើញអ៊ីមែល ឬលេខទូរសព្ទរបស់អ្នកទេ។",
  "hhq_leave": "អ្នកអាចចេញពីវាបានគ្រប់ពេល។",
  "hh_wait": "អ្នកបានយល់ព្រម៖ អ្នកចូលរួមក្នុងគ្រួសារមួយ ដែលរក្សាដោយ {0}។ អ្នកនឹងនៅក្នុងវា នៅពេលពួកគេយល់ព្រមដែរ។",
  "hh_said_yes": "{0} បានបញ្ចូលលេខកូដរបស់អ្នក ហើយបានយល់ព្រម៖ ពួកគេចូលរួមក្នុង {1}។", "hh_add_q": "បន្ថែមពួកគេឬ?",
  "hh_said_for": "{0} បានបញ្ចូលលេខកូដរបស់អ្នក ហើយបានយល់ព្រមសម្រាប់ {1} ដែលពួកគេមើលថែ៖ {1} ចូលរួមក្នុង {2}។",
  "r_hh_u13": "ក្រោមអាយុ ១៣ ឆ្នាំ ឪពុកម្ដាយ ឬអាណាព្យាបាលរបស់អ្នក បន្ថែមអ្នកទៅក្នុងគ្រួសារមួយ នៅលើទំព័រ គ្រួសារ ផ្ទាល់ខ្លួនរបស់ពួកគេ។",
  "hh_who_h": "អ្នកណាចូលរួម?", "hh_who_me": "ខ្ញុំ", "hh_who_kid": "{0} ដែលខ្ញុំមើលថែ",
  "hh_u13_card": "ឪពុកម្ដាយ ឬអាណាព្យាបាលរបស់អ្នក អាចដកអ្នកចេញពីវាបាន។",
  "hh_takeout": "ដកពួកគេចេញពីវា", "hh_you_look": "អ្នកមើលថែពួកគេ",
  "hhk_h": "ធ្វើឱ្យ {0} ក្លាយជាអ្នករក្សាដែរឬ?",
  "hhk_p": "ពួកគេត្រូវបានសួរនៅលើទំព័រ គ្រួសារ ផ្ទាល់ខ្លួនរបស់ពួកគេ ហើយក្លាយជាអ្នករក្សា តែបើពួកគេយល់ព្រមដោយ passkey របស់ពួកគេប៉ុណ្ណោះ។ គ្មានអ្វីផ្លាស់ប្ដូរទេ លុះត្រាតែពួកគេយល់ព្រម។",
  "hhk_what": "អ្នករក្សាផ្ដល់លេខកូដដើម្បីចូលរួម អាចធ្វើឱ្យមនុស្សពេញវ័យម្នាក់ទៀតនៅក្នុងវា ក្លាយជាអ្នករក្សា និងអាចបញ្ចប់គ្រួសារនេះ។",
  "hhk_go": "សួរពួកគេ", "hhk_ask": "អ្នករក្សា {0} សុំឱ្យអ្នកក្លាយជាអ្នករក្សាដែរ។",
  "hhs_h": "ឈប់ធ្វើជាអ្នករក្សា {0} ឬ?", "hhs_p": "អ្នកនៅតែនៅក្នុងវា ហើយអ្នករក្សាអាចធ្វើឱ្យអ្នកក្លាយជាអ្នករក្សាម្ដងទៀតពេលក្រោយ។",
  "hhs_go": "ឈប់ ដោយ passkey របស់ខ្ញុំ",
  "r_hh_last": "អ្នកជាអ្នករក្សាតែម្នាក់គត់របស់វា ខណៈពេលដែលមានអ្នកផ្សេងនៅក្នុងវា។ សូមធ្វើឱ្យមនុស្សពេញវ័យម្នាក់ទៀតនៅក្នុងវា ក្លាយជាអ្នករក្សាជាមុនសិន។",
  "hhl_h": "ចេញពី {0} ឬ?",
  "hhl_p": "អ្នកត្រូវបានដកចេញពីវា។ អ្នករក្សារបស់វាត្រូវបានប្រាប់ ហើយកម្មវិធី HeartBank® ដែលប្រើវាក៏ត្រូវបានប្រាប់ដែរ។ អ្នកអាចចូលរួមម្ដងទៀតដោយលេខកូដថ្មី។",
  "hhl_go": "ចេញ ដោយ passkey របស់ខ្ញុំ",
  "hhe_h": "បញ្ចប់ {0} ឬ?",
  "hhe_p": "វាបញ្ចប់សម្រាប់អ្នកទាំងអស់នៅក្នុងវា ហើយម្នាក់ៗត្រូវបានប្រាប់។ កម្មវិធី HeartBank® ដែលប្រើវាត្រូវបានប្រាប់ថាវាបានបញ្ចប់។ អ្នកម្នាក់ៗរក្សាបន្ទាត់មួយនៅក្នុង ប្រវត្តិ។",
  "hh_wq_why": "អ្នកអាចបញ្ជាក់វាបាន ក្នុងនាមជាអ្នករក្សា {0} ដែលជាគ្រួសារមួយដែលពួកគេទាំងពីរនៅក្នុង។",
  "a_hh_asked": "មាននរណាម្នាក់បានបញ្ចូលលេខកូដរបស់អ្នក ដើម្បីចូលរួមក្នុងគ្រួសារមួយដែលអ្នករក្សា។", "a_hh_joined": "ឥឡូវនេះ អ្នកនៅក្នុងគ្រួសារមួយ។",
  "a_hh_kask": "អ្នករក្សាម្នាក់បានសុំឱ្យអ្នកក្លាយជាអ្នករក្សាគ្រួសារមួយដែរ។", "a_hh_kmade": "មនុស្សម្នាក់នៅក្នុងគ្រួសារមួយដែលអ្នករក្សា បានក្លាយជាអ្នករក្សាដែរ។",
  "a_hh_stepped": "អ្នករក្សាម្នាក់នៃគ្រួសារមួយដែលអ្នករក្សា បានឈប់ធ្វើជាអ្នករក្សា។", "a_hh_left": "មាននរណាម្នាក់បានចេញពីគ្រួសារមួយដែលអ្នករក្សា។",
  "a_hh_ended": "គ្រួសារមួយដែលអ្នកធ្លាប់នៅក្នុង ត្រូវបានបញ្ចប់។",
  "hw1": "3 ធ្នូ 2026, 13:05", "hw2": "3 ធ្នូ 2026, 13:12", "hw3": "3 ធ្នូ 2026, 14:40", "hw4": "3 ធ្នូ 2026, 16:18",
  "h_hh_made": "គ្រួសារបានបង្កើត · អ្នករក្សាវា", "h_hh_joined": "បានចូលរួមក្នុងគ្រួសារ · រក្សាដោយ {0}", "h_hh_keeper": "បានក្លាយជាអ្នករក្សា · គ្រួសារមួយដែលរក្សាដោយ {0}",
  "h_hh_left": "បានចេញពីគ្រួសារ · រក្សាដោយ {0}", "h_hh_ended": "គ្រួសារបានបញ្ចប់ · ដោយ {0}",
  "h_when_hh": "login.333.eco · 3 ធ្នូ 2026, {0}",
  "r_hh_adult": "មានតែមនុស្សអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះទេ ដែលអាចបង្កើតគ្រួសារមួយ។", "r_hh_in": "អ្នកនៅក្នុងគ្រួសារនេះរួចហើយ។",
  "r_hh_cap": "អ្នកនៅក្នុងគ្រួសារច្រើនបំផុត តាមដែលមនុស្សម្នាក់អាចនៅបានរួចហើយ។", "r_hh_kadult": "អ្នករក្សា គឺជាមនុស្សអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។",
  "r5_list_h": "បន្ទាត់បដិសេធ៖ គ្រួសារ",
})
assert set(DT["en"]) == set(DT["km"]), "R5: the two languages carry different keys: %s" % sorted(set(DT["en"]) ^ set(DT["km"]))
# Made up, each passing the check character: C = an adult in the household who is made a keeper; KID2 = a preteen whom B looks after.
C, KID2 = "B:GP1X-F3A7-QYFG", "B:R6F0-DTHB-RA4C"
HCODE = "H7KQ2MX9DW"                                  # the keeper's code (10 characters, as §10.4), made up
HNAME = {"en": "Lotus House", "km": "ផ្ទះឈូក"}       # the household's name, as its maker typed it (made up)
HNAME2 = {"en": "The Mango Yard", "km": "ចម្ការស្វាយ"}  # a second household A is in, kept by someone else


def _hn(d, n=None):
    return (n or HNAME)["km" if d is DT["km"] else "en"]


def _act(text):
    """A row's one action, drawn in the accent (inline, so board.css and every other board keep their stamp)."""
    return '<span style="color:var(--accent);font-weight:600">%s</span>' % text


def _hh_card(d, name, members, keepers, me, buttons=(), extra="", act=None, top=12, lab=None):
    """A household on Family: its name, then everyone in it by B:address, keepers first, each group in B:address order (a random string:
    no seniority, no rank). Labels are only Keeper and You; nothing says a member's age or who looks after whom (`lab` only on the screen of the
    one who looks after them). `act` = {address: action}."""
    rows = sorted(members, key=lambda a: (a not in keepers, a))
    act, lab = act or {}, lab or {}
    body = "".join('<div class="n-row"><div class="t">%s</div><div class="s">%s</div></div>'
                   % (addr(a), " · ".join([x for x in (d["hh_keeper"] if a in keepers else "", d["hh_you"] if a == me else "", lab.get(a, "")) if x] + ([_act(act[a])] if a in act else [])) or "&nbsp;")
                   for a in rows)
    return card('<p class="n-t">%s</p>%s%s%s' % (name, body, extra, "".join(buttons)), top)


def _hh_press(d, line):
    """The press page for a household kind: sign.333.eco's Confirm frame, the household lede (the kinship lede is not true here: our
    own apps read households). ⛔ Never the household's name (the press page is sign.333.eco's)."""
    return _press(d, line).replace(d["c_lede"], d["c_lede_hh"])


def _hh_enter(d, value=""):
    return card('<p class="n-t">%s</p><p class="n-p">%s</p><div class="n-inrow"><div class="field">%s</div><span class="btn">%s</span></div>'
                % (d["hh_enter_h"], d["hh_enter_p"], value or "&nbsp;", d["cont"]), 12)


LOTUS = [A, B, C, TEEN, KID2]   # everyone in Lotus House once the story is done


def N36(t, d):   # the app's hand-off arrives at /family?for=household: make one, or join one; who sees a household, printed once
    return (_head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s' % (d["hh_door_h"], d["hh_door_p"], btn(d["hh_door_h"]))) +
            _hh_enter(d) + fine(d["hh_only"]))


def N37(t, d):   # naming it: one private name; the refusal printed where it would be broken
    return ('<h1 class="n-h1">%s</h1>' % d["hh_name_h"] +
            card('<p class="n-p" style="margin:0">%s</p><div class="n-inrow"><div class="field" style="font-family:inherit;letter-spacing:0">%s</div></div><p class="n-p">%s</p>%s%s'
                 % (d["hh_name_p"], _hn(d), d["hh_name_never"], btn(d["hh_make_go"], key=True), btn(d["cancel"], True))) + fine(d["hh_first"]))


def N38(t, d):   # the maker's press
    return _hh_press(d, d["k_hh_make"])


def N39(t, d):   # made: the maker's Family, the household with its one member, the keeper's buttons
    return (_head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A], [A], A, (btn(d["hh_get_code"]), btn(d["hh_end"], True)), top=0) + fine(d["hh_only"]))


def N40(t, d):   # the keeper's code: its life stated once; never sent by us
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hh_code_h", _hn(d)) +
            card('<p class="n-code" style="margin-top:0">%s</p><p class="n-p">%s</p><p class="n-p">%s</p>%s' % (HCODE, d["hh_code_p"], d["hh_code_u13"], btn(d["cancel"], True))) +
            fine(d["code_never"]))


def N41(t, d):   # B arrives from the app's hand-off and enters the keeper's code
    return _head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s' % (d["hh_door_h"], d["hh_door_p"], btn(d["hh_door_h"]))) + _hh_enter(d, HCODE) + fine(d["hh_only"])


def N42(t, d):   # B sees who keeps it (by B:address), not its name: the name is for the people in it
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhq_h", addr(A)) +
            card('<p class="n-p" style="margin:0">%s</p><p class="n-p">%s</p>%s%s' % (d["hhq_p"], d["hhq_leave"], btn(d["yes"], key=True), btn(d["no"], True))) + fine(d["hhq_see"]))


def N43(t, d):   # B's press (the one who entered the code presses first, as every link on Family)
    return _hh_press(d, _(d, "k_hh_join", addr(A)))


def N44(t, d):   # B after pressing: what is, no clock; Take it back
    return _head(d) + card('<p class="n-p" style="margin:0">%s</p>%s' % (_(d, "hh_wait", addr(A)), btn(d["take_back"], True)))


def N45(t, d):   # A: the bell's dot, and B's yes on A's page (the keeper presses second)
    return (_head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "hh_said_yes", addr(B), _hn(d)), d["hh_add_q"], btn(d["yes"], key=True), btn(d["no"], True))) +
            sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A], [A], A, (btn(d["hh_get_code"]), btn(d["hh_end"], True)), top=0))


def N46(t, d):   # the keeper's press
    return _hh_press(d, _(d, "k_hh_add", addr(B)))


def N47(t, d):   # joined: B's Family, the name now shown, Leave
    return _head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A, B], [A], B, (btn(d["hh_leave"], True),), top=0) + fine(d["hh_only"])


def N48(t, d):   # a teen joined (they entered the code and pressed their own, as N41–N44): their Family, the same card, Leave
    return _head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A, B, TEEN], [A], TEEN, (btn(d["hh_leave"], True),), top=0) + fine(d["hh_only"])


def N49(t, d):   # a preteen at the door alone: one line (they join through their guardian's press)
    return _head(d) + card('<p class="n-p" style="margin:0">%s</p>' % d["r_hh_u13"])


def N50(t, d):   # B, who looks after KID2, entered the code: who joins (neither pre-selected)
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhq_h", addr(A)) +
            card('<p class="n-t">%s</p>%s%s' % (d["hh_who_h"], radios(d["hh_who_me"], _(d, "hh_who_kid", addr(KID2))), btn(d["cont"]))) + fine(d["hhq_see"]))


def N51(t, d):   # B's press on KID2's side (a preteen's side is pressed by their guardian)
    return _hh_press(d, _(d, "k_hh_for", addr(KID2), addr(A)))


def N52(t, d):   # the keeper sees it: who said yes, and for whom (the keeper's yes is the second press, N46's words with KID2)
    return (_head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "hh_said_for", addr(B), addr(KID2), _hn(d)), d["hh_add_q"], btn(d["yes"], key=True), btn(d["no"], True))))


def N53(t, d):   # KID2's own Family: the household, no Leave; who can take them out, said once
    return (_head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A, B, TEEN, KID2], [A], KID2, extra='<p class="n-p">%s</p>' % d["hh_u13_card"], top=0))


def N54(t, d):   # B's Family: on KID2's row, and only on B's own screen, Take them out (B looks after KID2)
    return (_head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), [A, B, TEEN, KID2], [A], B, (btn(d["hh_leave"], True),),
                                                      act={KID2: d["hh_takeout"]}, lab={KID2: d["hh_you_look"]}, top=0))


def N55(t, d):   # B's press taking KID2 out
    return _hh_press(d, _(d, "k_hh_out", addr(KID2), addr(A)))


def N56(t, d):   # Family lists A's households: one A keeps (Make a keeper on every row that isn't a keeper: no row says an age), one A is in
    keep = _hh_card(d, _hn(d), LOTUS, [A], A, (btn(d["hh_get_code"]), btn(d["hh_step"], True), btn(d["hh_end"], True)),
                    act={x: d["hh_mk"] for x in LOTUS if x != A}, top=0)
    other = _hh_card(d, _hn(d, HNAME2), [A, W], [W], A, (btn(d["hh_leave"], True),))
    return _head(d) + sh(d["hh_list_h"]) + keep + other + fine(d["hh_only"])


def N57(t, d):   # A asks C to be a keeper (no press: asking changes nothing; C's yes is the press)
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhk_h", addr(C)) +
            card('<p class="n-t">%s</p><p class="n-p">%s</p><p class="n-p">%s</p>%s%s' % (_hn(d), d["hhk_p"], d["hhk_what"], btn(d["hhk_go"]), btn(d["cancel"], True))))


def N58(t, d):   # C: the bell's dot, the ask on C's own Family
    return (_head(d) + card('<p class="n-t">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "hhk_ask", _hn(d)), d["hhk_what"], btn(d["yes"], key=True), btn(d["no"], True))) +
            sh(d["hh_list_h"]) + _hh_card(d, _hn(d), LOTUS, [A], C, (btn(d["hh_leave"], True),), top=0))


def N59(t, d):   # C's press
    return _hh_press(d, _(d, "k_hh_keeper", addr(A)))


def N60(t, d):   # two keepers: C's Family
    return (_head(d) + sh(d["hh_list_h"]) + _hh_card(d, _hn(d), LOTUS, [A, C], C, (btn(d["hh_get_code"]), btn(d["hh_step"], True), btn(d["hh_end"], True)),
                                                      act={x: d["hh_mk"] for x in LOTUS if x not in (A, C)}, top=0))


def N61(t, d):   # C steps down: the consequence said once
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhs_h", _hn(d)) +
            card('<p class="n-p" style="margin:0">%s</p>%s%s' % (d["hhs_p"], btn(d["hhs_go"], key=True), btn(d["cancel"], True))))


def N62(t, d):   # the press that steps down
    return _hh_press(d, d["k_hh_step"])


def N63(t, d):   # the only keeper, while others are in it, asks to step down: one line and one way on (printed where it would be broken)
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhs_h", _hn(d)) + card('<p class="n-p" style="margin:0">%s</p>%s' % (d["r_hh_last"], btn(d["hh_mk"]))))


def N64(t, d):   # B leaves: the consequence said once
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhl_h", _hn(d)) +
            card('<p class="n-p" style="margin:0">%s</p>%s%s' % (d["hhl_p"], btn(d["hhl_go"], key=True), btn(d["cancel"], True))))


def N65(t, d):   # the press that leaves
    return _hh_press(d, _(d, "k_hh_leave", addr(A)))


def N66(t, d):   # a keeper ends it: only what login does is said (each member told, the apps told, a History line)
    return ('<h1 class="n-h1">%s</h1>' % _(d, "hhe_h", _hn(d)) +
            card('<p class="n-p" style="margin:0">%s</p>%s%s' % (d["hhe_p"], btn(d["end_go"], key=True), btn(d["cancel"], True))))


def N67(t, d):   # the press that ends it
    return _hh_press(d, d["k_hh_end"])


def N68(t, d):   # F3: C, a keeper of a household both A and B are in, entered A's confirmer code (N10); the press is N12's, word for word
    return ('<h1 class="n-h1">%s</h1>' % d["wq_h"] +
            card('<p class="n-t">%s</p><p class="n-p">%s</p><p class="n-p">%s</p>%s%s' % (_(d, "wq_p", addr(A), addr(B)), _(d, "hh_wq_why", _hn(d)), d["wq_true"], btn(d["yes"], key=True), btn(d["no"], True))) +
            fine(d["wq_kept"]))


def N69(t, d):   # confirmed by the keeper: A's link says the same line as for a relative (nothing ranks one confirmation over another)
    link = _link(d, B, d["your_child"], '<p class="n-p">%s</p>%s' % (_(d, "confirmed_by", addr(C)), btn(d["end"], True))).replace(' style="margin-top:12px"', "", 1)
    return _head(d) + sh(d["links_h"]) + link


def N70(t, d):   # a keeper's bell: facts only, never the household's name (a phone's lock screen is read by others), newest first
    return N56(t, d) + _sheet(d, [("a_hh_left", "hw4"), ("a_hh_stepped", "hw3"), ("a_hh_kmade", "hw2"), ("a_hh_asked", "hw1")])


def N71(t, d):   # a member's bell, over their Family now that the household has ended (no `only` line: it speaks of links alone)
    return _head(d) + _add(d) + _enter(d) + sh(d["links_h"]) + '<p class="n-p">%s</p>' % d["links_none"] + _sheet(d, [("a_hh_ended", "hw4"), ("a_hh_kask", "hw2"), ("a_hh_joined", "hw1")])


def N72(t, d):   # History: a household's rows (by the keeper's B:address, never the name: History outlives being in it)
    km = d is DT["km"]
    rows = [(_(d, "h_hh_ended", addr(A)), _(d, "h_when_hh", "16:18" if km else "4:18 PM")),
            (_(d, "h_hh_left", addr(A)), _(d, "h_when_hh", "14:40" if km else "2:40 PM")),
            (_(d, "h_hh_keeper", addr(A)), _(d, "h_when_hh", "13:12" if km else "1:12 PM")),
            (_(d, "h_hh_joined", addr(A)), _(d, "h_when_hh", "13:05" if km else "1:05 PM")),
            (d["h_hh_made"], _(d, "h_when_hh", "12:58" if km else "12:58 PM"))]
    return ('<h1 class="n-h1">%s</h1>' % d["hist_h"] +
            card("".join('<div class="n-row"><div class="t">%s</div><div class="s">%s</div></div>' % r for r in rows)))


R5_REFUSALS = ["r_hh_adult", "r_hh_in", "r_hh_cap", "r_hh_kadult"]
R5_WHO = {"r_hh_adult": "someone 13 to 17 pressing Make a household (only to them)",
          "r_hh_in": "someone entering a code to a household they are already in",
          "r_hh_cap": "someone at the cap, entering a code (only to them; no number)",
          "r_hh_kadult": "a member under 18 opening an ask to be a keeper (only to them; the keeper who asked is told nothing)"}


def N73(t, d):   # R5's refusal toasts, each read only by the person it is about (N49 and N63 are the two printed on their page)
    return ('<h1 class="n-h1">%s</h1><p class="lede">%s</p><div class="n-toasts">' % (d["r5_list_h"], d["r_list_p"]) +
            "".join('<div class="n-k">%s</div><div class="n-toast">%s</div>' % (R5_WHO[k], d[k]) for k in R5_REFUSALS) + "</div>")


SCREENS = [  # (id, page, title, render(t, d))
    ("N1", "kinship", "Family, before any link (a plain line where links will show)", N1),
    ("N1p", "kinship", "Family, an account with no passkey yet (one line, one way on)", N1p),
    ("N2", "kinship", "A asks: the age question, asked once at the first step (neither answer pre-selected)", N2),
    ("N3", "kinship", "A asks: parent or child (no kind of parent is asked)", N3),
    ("N4", "kinship", "A: the code to give them (works once, within 30 minutes; never sent by us)", N4),
    ("N5", "kinship", "B, logged in, enters the code", N5),
    ("N6", "kinship", "B sees A's claim and A's B:address, and answers", N6),
    ("N7", "kinship", "B's press: sign.333.eco's Confirm page, a new kind with the other's B:address", N7),
    ("N7b", "kinship", "B, after pressing: what is, said once (made at A's yes), no clock; Take it back", N7b),
    ("N8", "kinship", "A: the bell's dot, and B's yes on A's page (A presses second)", N8),
    ("N8s", "kinship", "A: the bell's sheet, the alert in its own words (opening it is seeing: no dot)", N8s),
    ("N8p", "kinship", "A's press", N8p),
    ("N9", "kinship", "Made: the link on A's page, what can happen next said once (nothing drawn missing)", N9),
    ("N9b", "kinship", "Made: the same link on B's page (Your parent)", N9b),
    ("N10", "kinship", "A: the code for a relative, or a shared household's keeper, to confirm the link", N10),
    ("N11", "kinship", "W, a relative, sees the link; that W's B:address is kept with it is said before the press", N11),
    ("N12", "kinship", "W's press", N12),
    ("N13", "kinship", "Confirmed: who confirmed it, the one lay sentence, Download your links", N13),
    ("N14", "kinship", "An app asks at log-in: the new line beside the live ones (presence only)", N14),
    ("N15", "kinship", "Ending a link: the consequence said once, before the press", N15),
    ("N15p", "kinship", "The press that ends a link", N15p),
    ("N16", "kinship", "History: the link's rows beside a log-in", N16),
    ("N16s", "kinship", "B's bell later: made, confirmed, ended, newest first", N16s),
    ("N17", "kinship", "Refused: a code that doesn't work (a toast; the field stays)", N17),
    ("N18", "kinship", "Every refusal line, each as its toast, with the step it arrives at", N18),
    ("N20", "kinship", "R4 · A teen arrives from 333.eco: a parent or guardian who pays (never a standing line on Family)", N20),
    ("N21", "kinship", "R4 · The teen's code for a parent or guardian", N21),
    ("N22", "kinship", "R4 · The adult entered it: pay for them? (no say over their pages)", N22),
    ("N23", "kinship", "R4 · The adult's press: you can pay for them", N23),
    ("N24", "kinship", "R4 · The teen's press: they can pay for you", N24),
    ("N25", "kinship", "R4 · Made: who can pay for you (the teen's Family)", N25),
    ("N26", "kinship", "R4 · Made: you can pay for (the adult's Family)", N26),
    ("N27", "kinship", "R4 · The guardian hand-off asks the age with a third answer, Under 13 (never kept as a band)", N27),
    ("N28", "kinship", "R4 · A preteen arrives from 333.eco: a parent or guardian who looks after you", N28),
    ("N29", "kinship", "R4 · The preteen's code", N29),
    ("N30", "kinship", "R4 · The adult entered it: look after them? (they can't end it alone)", N30),
    ("N31", "kinship", "R4 · The adult's press: you look after them", N31),
    ("N32", "kinship", "R4 · The preteen's press: they look after you", N32),
    ("N33", "kinship", "R4 · Made: who looks after you (the preteen's Family, no End; the conduct address once)", N33),
    ("N34", "kinship", "R4 · Made: you look after (the guardian's Family)", N34),
    ("N35", "kinship", "R4 · Refusal lines for paying and looking after, each read only by the person it is about", N35),
    ("N36", "kinship", "R5 · The app's hand-off arrives at Family (/family?for=household): make a household, or join one", N36),
    ("N37", "kinship", "R5 · Name it: one private name; never public, never a #tag (printed where it would be broken)", N37),
    ("N38", "kinship", "R5 · The maker's press (the press page never carries the name)", N38),
    ("N39", "kinship", "R5 · Made: the maker's Family, the household and its first keeper", N39),
    ("N40", "kinship", "R5 · The keeper's code to join (works once, within 30 minutes; never sent by us)", N40),
    ("N41", "kinship", "R5 · B arrives from the app and enters the keeper's code", N41),
    ("N42", "kinship", "R5 · B sees who keeps it, by B:address (not its name: B isn't in it yet)", N42),
    ("N43", "kinship", "R5 · B's press (the one who entered the code presses first)", N43),
    ("N44", "kinship", "R5 · B after pressing: what is, no clock; Take it back", N44),
    ("N45", "kinship", "R5 · The keeper: the bell's dot, and B's yes (the keeper presses second)", N45),
    ("N46", "kinship", "R5 · The keeper's press", N46),
    ("N47", "kinship", "R5 · Joined: B's Family, the name now shown, Leave", N47),
    ("N48", "kinship", "R5 · A teen joined, pressing their own (as N41 to N44): their Family", N48),
    ("N49", "kinship", "R5 · A preteen at the door alone: one line (they join through their guardian's press)", N49),
    ("N50", "kinship", "R5 · B, who looks after a preteen, entered the code: who joins (neither pre-selected)", N50),
    ("N51", "kinship", "R5 · B's press on the preteen's side", N51),
    ("N52", "kinship", "R5 · The keeper sees who said yes, and for whom (then N46's press)", N52),
    ("N53", "kinship", "R5 · The preteen's own Family: no Leave; who can take them out, said once", N53),
    ("N54", "kinship", "R5 · B's Family: Take them out, on the preteen's row, on B's screen only", N54),
    ("N55", "kinship", "R5 · B's press taking the preteen out", N55),
    ("N56", "kinship", "R5 · Family lists your households: keepers first, by B:address; Make a keeper on every other row (no age shown)", N56),
    ("N57", "kinship", "R5 · A keeper asks another member to be a keeper (asking changes nothing: no press)", N57),
    ("N58", "kinship", "R5 · The member: the bell's dot, the ask on their own Family", N58),
    ("N59", "kinship", "R5 · The member's press: they become a keeper", N59),
    ("N60", "kinship", "R5 · Two keepers: the new keeper's Family", N60),
    ("N61", "kinship", "R5 · Stepping down: the consequence said once", N61),
    ("N62", "kinship", "R5 · The press that steps down", N62),
    ("N63", "kinship", "R5 · The only keeper, while others are in it, can't step down: one line, one way on", N63),
    ("N64", "kinship", "R5 · Leaving: the consequence said once", N64),
    ("N65", "kinship", "R5 · The press that leaves", N65),
    ("N66", "kinship", "R5 · A keeper ends it: only what login does is said", N66),
    ("N67", "kinship", "R5 · The press that ends it", N67),
    ("N68", "kinship", "R5 · F3: a keeper of a household both share confirms a kinship link (the press is N12's)", N68),
    ("N69", "kinship", "R5 · Confirmed by the keeper: the same line as for a relative", N69),
    ("N70", "kinship", "R5 · A keeper's bell: facts only, never the household's name", N70),
    ("N71", "kinship", "R5 · A member's bell: facts only", N71),
    ("N72", "kinship", "R5 · History: a household's rows, by the keeper's B:address, never the name", N72),
    ("N73", "kinship", "R5 · Refusal lines for households, each read only by the person it is about", N73),
]
R4IDS = {"N%d" % i for i in range(20, 36)}
R5IDS = {"N%d" % i for i in range(36, 74)}
PUBLIC = set()   # a logged-in person's own pages: no page share button (Default 8: auth-gated pages get none)
IDS = {s[0] for s in SCREENS}
PRESS = {"N7", "N8p", "N12", "N15p", "N23", "N24", "N31", "N32",       # sign.333.eco's Confirm page: its own frame (no nav, no bell, no Log out)
         "N38", "N43", "N46", "N51", "N55", "N59", "N62", "N65", "N67"}
CONSENT = {"N14"}           # a log-in flow: login's shell with no nav and no bell
DOT = {"N8", "N45", "N52", "N58"}   # an alert just arrived: the bell's DOT, never a number (an open sheet is seen: no dot)
CODE_LIFE = {"N4", "N10", "N17", "N18", "N21", "N29", "N40"}   # the only boards that may state a time: a code's own life, stated once
# R5: the boards a household's NAME may be drawn on: a member's own screens only (§10.30: seen only by its members). Never a press page
# (sign.333.eco's), never a bell item, never History, never a person not yet in it (N42, N50), never a refusal toast.
NAME_OK = {"N37", "N39", "N40", "N45", "N47", "N48", "N52", "N53", "N54", "N56", "N57", "N58", "N60", "N61", "N63", "N64", "N66", "N68", "N70"}
HH_LIST = {"N39", "N45", "N47", "N48", "N53", "N54", "N56", "N58", "N60", "N70"}   # boards that draw who is in a household
NAV_ON = 4                  # Family


# The strip as theme.js leaves it on this page: scrolled so the current tab, Family, shows (measured in headless Chrome 2026-11-29:
# English tabs end at 648px, Khmer at 490px).
SHIFT = {"en": -330, "km": -200}


def _strip(d):
    items = "".join('<span class="%s">%s</span>' % ("name" if i == 0 else "on" if i == NAV_ON else "", x) for i, x in enumerate(d["nav"]))
    return '<nav class="n-strip" style="--shift:%dpx"><div class="in">%s</div><span class="more">›</span></nav>' % (SHIFT["km" if d is DT["km"] else "en"], items)


def page(sid, body, t, lang, dark):
    """A login.333.eco board: the live header (bell, Log out, EN | ខ្មែរ), the page strip with Family, the live footer.
    The press boards wear sign.333.eco's Confirm frame; the consent board, login's in-flow frame (no strip, no bell)."""
    d = DT[lang]
    press, consent = sid in PRESS, sid in CONSENT
    first = d["sfoot"] if press else d["foot"]
    themes = "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(d["theme"]))
    foot = '<p>%s</p><div class="frow"><p>%s</p><p class="lnk">%s</p><span class="seg">%s</span></div>' % (first, d["founder"], d["legal"], themes)
    check(sid, body + "<footer>" + foot + "</footer>")
    body = body.replace("℠", '<span class="sm">℠</span>')
    foot = foot.replace("℠", '<span class="sm">℠</span>')
    seg = '<span class="seg"><span%s>EN</span><span%s>ខ្មែរ</span></span>' % ((' class="on"', "") if lang == "en" else ("", ' class="on"'))
    if press:
        head, strip = "", ""
    elif consent:
        head, strip = seg, ""
    else:
        head = ('<span class="n-bell" aria-label="%s">%s%s</span><span class="n-out">%s</span>%s'
                % (d["bell"], ICONS["bell"], '<span class="dot" aria-hidden="true"></span>' if sid in DOT else "", d["logout"], seg))
        strip = _strip(d).replace("℠", '<span class="sm">℠</span>')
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
</head>
<body>
%s<div class="app">
<header class="nh"><span class="hl">%s</span><span class="hr">%s</span></header>
%s%s
<div class="grow"></div>
<footer class="nf">%s</footer>
</div>
</body>
</html>
""" % (lang, lang, " dark" if dark else "", sid, '<div class="band">%s</div>' % t["band"] if t["band"] else "", MARK, head, strip, body, foot))


# ── the rules, checked at build time ──────────────────────────────────────────────────────────────────────────────────
BARRED = [  # words these boards must never draw (markup stripped first; footer included)
    (r"\bvouch|ធានា", "never vouch: B-Vouch℠ is the paid layer (#61)"),
    (r"\bverif(y|ied|ication)\b(?! status)|\bunverified\b|ផ្ទៀងផ្ទាត់(?!របស់អ្នក)|\btrusted\b|\bgenuine\b|\breal (family|parent|child|relative)|\bunique\b",
     "relatives CONFIRM; nothing is proven (SPEC §10.6)"),
    (r"\bnot related\b|មិនមែនជាសាច់ញាតិ", "never 'not related'"),
    (r"\bsiblings?\b|\bbrothers?\b|\bsisters?\b|\bgrand(parent|mother|father|child|son|daughter)s?\b|\bcousins?\b|\baunts?\b|\buncles?\b|\bnieces?\b|\bnephews?\b|\bhalf-|"
     r"បងប្អូន|ជីដូន|ជីតា|ចៅ|ក្មួយ|មីង|អ៊ំ", "a derived relative is never shown (SPEC §10.3)"),
    (r"\bbirth parent|\badopt|\bstep-?(parent|mother|father|child)|\bbiological|\bfoster|ចិញ្ចឹម|ឪពុកចុង|ម្ដាយចុង", "a parent has no subtype (SPEC §10.3)"),
    (r"\bpending\b|\bunconfirmed\b|\bnot yet\b|\bstill (no|waiting)\b|\b1 of 2\b|\bincomplete\b|\bmissing\b", "nothing drawn missing (Sig-8)"),
    (r"\bfamily tree\b|\byour tree\b|ដើមឈើគ្រួសារ", "no tree: there is no root view (SPEC §10.11)"),
    (r"\b\d+\s+(relatives?|links?|people|family links?|members?|keepers?|households?)\b|[០-៩]+\s*(គ្រួសារ|សមាជិក)", "no count of links, relatives, members or households"),
    (r"(?<![\w&])#(?!tag\b)\w", "the household's NAME is never a #tag, and Family draws no #word (a household's registry #tag, §10.30, is drawn in Treasury's own build; the noun \"#tag\" is allowed)"),
    (r"\bsign[\s-]?in\b", "Log in authenticates; 'sign in' is barred (Default 10)"),
    (r"[\w.+-]+@[\w-]+\.[\w.]+|(?<![\w])@(?!name\b)[a-z0-9]", "a person is shown only as a B:address: never an email or an @name (the product noun \"@name\" is allowed)"),
    (r"ធនាគារ", "the regulated word"),
]
CLOCK = re.compile(r"\b\d+\s*(minutes?|hours?|days?|weeks?)\b|[០-៩0-9]+\s*(នាទី|ម៉ោង|ថ្ងៃ|សប្ដាហ៍)")
ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def _double(x):
    x <<= 1
    return (x ^ 0b100101) & 31 if x & 32 else x & 31


def valid_address(s):
    """login src/shared/b-address.ts isAddress, ported: 12 of Crockford's 32, the Damm fold over GF(32) is 0."""
    s = s.replace("-", "")
    if len(s) != 12 or any(c not in ALPHABET for c in s):
        return False
    r = 0
    for c in s:
        r = _double(r) ^ ALPHABET.index(c)
    return r == 0


def _text(h):
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))


def check(sid, html):
    """Raise if a board breaks a ruling of the spec. `html` is the board's body plus its footer."""
    text = _text(html).replace("abuse@333.eco", "")   # the conduct address, named on N33: the one address a board may show
    if sid in R5IDS:
        check_r5(sid, html, text)
    if sid in R4IDS | R5IDS:
        # child stays allowed as the RELATION (Family's lede: "your parents and children"); barred as an AGE GROUP, and kid always
        m = re.search(r"\bkids?\b|\bchild(ren)?(\'s)?\s+(under|aged|page|account)|\bunder-13 child|កុមារ|កូនក្មេង", text, re.I)
        assert not m, "%s: %r: under 13 is a preteen, never child or kid as an age group (the age default)" % (sid, m.group(0))
        for k in R4_REFUSALS:
            if sid != "N35":
                assert DT["en"][k] not in text and DT["km"][k] not in text, "%s: an R4 refusal line belongs in its toast (%s)" % (sid, k)
    for pat, why in BARRED:
        m = re.search(pat, text, re.I)
        assert not m, "%s: %r is barred: %s" % (sid, m.group(0), why)
    for a in re.findall(r"B:[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}", text):
        assert valid_address(a[2:]), "%s: %s fails the check character (login src/shared/b-address.ts)" % (sid, a)
    if sid not in CODE_LIFE:
        m = CLOCK.search(text)
        assert not m, "%s: only a code's own life is a stated time (%r)" % (sid, m.group(0))
    for k in ("r_" + x for x in ("code", "own", "other_way", "cap", "fit", "teen", "party", "who")):
        if sid not in ("N17", "N18"):
            assert DT["en"][k] not in text and DT["km"][k] not in text, "%s: a refusal line belongs in its toast (%s)" % (sid, k)
    assert ("Download your links" in text or "ទាញយកការភ្ជាប់របស់អ្នក" in text) == (sid == "N13"), "%s: the export is drawn on N13" % sid
    return text


NAMES = [HNAME["en"], HNAME["km"], HNAME2["en"], HNAME2["km"]]
BAND = re.compile(r"\b(teens?|preteens?|minors?|adults?|grown-ups?)\b|13 to 17|under 13|18 or older|ពេញវ័យ|ក្រោម ១៣|១៣ ដល់ ១៧|១៨ ឆ្នាំ", re.I)


def check_r5(sid, html, text):
    """R5's own rules (login SPEC §10.30): the name only on a member's screens and never in an alert or a toast; the household lede on
    its press pages; no line that speaks of links alone; never public; no member's age on a list; each refusal only where it arrives."""
    for n in NAMES:
        if n in text:
            assert sid in NAME_OK, "%s: the household's name %r is drawn where a non-member, a press page or History would show it (§10.30)" % (sid, n)
    for seg in re.findall(r'class="n-(?:item|toast)"[^>]*>(.*?)</div>', html, re.S):
        assert not any(n in seg for n in NAMES), "%s: an alert or a toast names the household (a lock screen is read by others)" % sid
    for lang in ("en", "km"):
        D = DT[lang]
        assert D["only"] not in text, "%s: the 'only' line says apps never see your links; our own apps read households" % sid
        if sid in PRESS:
            assert D["c_lede"] not in text, "%s: a household press needs the household lede, not the kinship one" % sid
        for k in R5_REFUSALS:
            if sid != "N73":
                assert D[k] not in text, "%s: an R5 refusal line belongs in its toast (%s)" % (sid, k)
        if sid != "N63":
            assert D["r_hh_last"] not in text, "%s: the last keeper's line is printed on N63 only" % sid
        if sid != "N49":
            assert D["r_hh_u13"] not in text, "%s: the preteen's door line is printed on N49 only" % sid
    if sid in PRESS:
        assert DT["en"]["c_lede_hh"] in text or DT["km"]["c_lede_hh"] in text, "%s: a household press page carries the household lede" % sid
    m = re.search(r"(?<!never )(?<!made )\bpublic\b|\bpublished\b|\bprofile\b|\bdirectory\b|\bsearch\b", text, re.I)
    assert not m, "%s: %r: nothing about a household is public (§10.30)" % (sid, m.group(0))
    if sid in HH_LIST:
        rest = text
        for lang in ("en", "km"):
            for k in ("hhk_what", "hh_u13_card"):
                rest = rest.replace(DT[lang][k], "")
        m = BAND.search(rest)
        assert not m, "%s: %r: a household list never tells one member another's age" % (sid, m.group(0))


FRAME = {"bell", "logout", "nav", "foot", "founder", "legal", "theme", "sfoot"}   # drawn by page() on every board


def coverage():
    """Every word in DT is drawn on some board, in both languages: a word no board shows is never checked and never reviewed."""
    for lang in ("en", "km"):
        d = DT[lang]
        text = " ".join(_text(f(None, d)) for _i, _p, _n, f in SCREENS)
        for k, v in d.items():
            if k in FRAME:
                continue
            seg = max((x.strip() for x in re.split(r"\{\d\}", v)), key=len)
            assert seg in text, "%s: the %s word %r (%s) is on no board" % (k, lang, seg[:40], k)


def selftest():
    coverage()
    """Every rule must catch a planted breach (a check that has only ever passed is untested)."""
    plants = ["a relative can vouch for you", "your sibling B:4HNR-7WQ2-KD8M", "an adoptive parent", "1 of 2 confirmed", "3 relatives",
              "write to dara@example.com", "B:4HNR-7WQ2-KD8N", "kinship verified", "sign in to link", "your family tree"]
    caught = 0
    for p in plants:
        try:
            check("N9", "<p>%s</p>" % p)
        except AssertionError:
            caught += 1
    try:
        check("N9", "<p>It works for 30 minutes.</p>")
    except AssertionError:
        caught += 1
    assert caught == len(plants) + 1, "kinship check(): caught %d of %d planted breaches" % (caught, len(plants) + 1)
    # R5: each household rule must catch a breach planted on an R5 board, and by ITS OWN message (an older rule firing proves nothing)
    r5 = [("N72", "<p>Household joined · Lotus House</p>", "household's name"),                 # the name in History
          ("N43", "<p>you join Lotus House</p><p>%s</p>" % DT["en"]["c_lede_hh"], "household's name"),  # the name on the press page
          ("N70", '<div class="n-item"><div class="t">Lotus House was ended.</div></div>', "alert or a toast names"),
          ("N56", "<p>#lotushouse</p>", "never a #tag"),
          ("N56", "<p>5 members</p>", "no count"),
          ("N56", "<p>B:8TVE-3MXP-6J2W · Adult</p>", "never tells one member another's age"),
          ("N56", "<p>%s</p>" % DT["en"]["only"], "'only' line"),
          ("N43", "<p>%s</p>" % DT["en"]["c_lede"], "household lede"),
          ("N56", "<p>%s</p>" % DT["en"]["r_hh_cap"], "belongs in its toast"),
          ("N56", "<p>%s</p>" % DT["en"]["r_hh_last"], "N63 only"),
          ("N56", "<p>Lotus House has a public page</p>", "nothing about a household is public"),
          ("N53", "<p>a kid in it</p>", "preteen")]
    for sid, h, want in r5:
        try:
            check(sid, h)
        except AssertionError as e:
            assert want in str(e), "R5 plant on %s fired the wrong rule: %s" % (sid, e)
            caught += 1
            continue
        raise AssertionError("R5 plant on %s was not caught: %r" % (sid, h))
    assert valid_address("4HNR7WQ2KD8M") and not valid_address("4HNR7WQ2KD8N")
    return caught
