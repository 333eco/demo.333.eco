"""Parent-paid @names for people under 18 (roadmap A757, /build phase 2, 2026-11-28): 333.eco's Settings, drawn before it is built.
The spec is private (333.eco SPEC.md §5b.13, with §5b.6 the guardian link it reuses and §6 the fee). Imported by build-boards.py,
which injects the shared helpers.

Boards (prefix Y), in the order the people walk them:
  the teen (13 to 17), on a PAYER-ONLY link: Y1 the one plain line and its button · Y2 the code to give a parent · Y3 the parent's ask,
  said yes to with the teen's own passkey · Y4 linked: write the @name you want · Y5 the request, held while it waits · Y6 paid: the
  name is theirs · Y7 ending the link
  the parent: Y8 entering the teen's code · Y9 asked · Y9b linked, before any request · Y10 the teen's request, with the switch for 18 · Y11 the fee, by the parent's
  card country · Y12 paid · Y13 Settings afterwards
  the preteen (under 13), through the guardian link: Y14 the preteen writes the name · Y15 the guardian's Settings with the request · Y16 paid: the page
  stays off until the guardian turns it on · Y17 the preteen's Settings afterwards
  refusals: Y18 a minor at the fee step · Y19 a minor opens a pass link · Y20 a request with no linked parent (a toast)
One dark pass: Y10.

333.eco is LIVE, so the frame and every live word are COPIED from its code (/build Default 18): the logged-in header (share, bell,
menu; the language lives in Settings), the footer, and the Settings cards, each string's key in 333.eco's src/i18n.ts cited beside
it. Only the words marked NEW are ours. The Khmer of the new words is OURS and UNREVIEWED; the shared band says so on every Khmer board.

Copy rules this file must keep (checked at build time by check(), on the words AND the footer):
  - the fee is an exchange: never a gift, and no title on anyone (patron, supporter, sponsor); never buy or purchase;
  - the teen's side is not a pitch: the one plain line appears ONCE, on the teen's Settings before any link (Y1), and nowhere else;
  - a minor's boards never draw a card form, a card fee step or a pass box;
  - a request is held while it waits, and a held request never shows a number of minutes, hours or days;
  - the switch for 18 is drawn at its default, Stop paying; renewing is drawn off unless the board is the parent's own choice;
  - nothing counts anyone, nothing is drawn missing; never "sign in", never "verified".
All people are drawn and made up (Sophea, 15, @sophea.keo · Nita, 9, @nita.keo · their parent @dara.keo), with made-up addresses
whose check character is real. The seller is the placeholder [the seller LLC] in these public drawings.
"""
import re

# injected by build-boards.py
heart = person = None
MARK = ""     # 333.eco's own mark (registry_boards.brandmark)
QR = None     # registry_boards._qr, a drawn stand-in, never a scannable code

TEEN, TEEN_AT, TEEN_ADDR = "Sophea", "@sophea.keo", "B:5QPH-8TWR-2K6S"
KID, KID_AT, KID_ADDR = "Nita", "@nita.keo", "B:9MXD-4FJ7-NB3Q"
PARENT = "@dara.keo"
CODE = "K7Q2M9XD4P"

# The words (founder 2026-11-28, "make the screens say preteen too"): under 13 is a preteen, in English and in Khmer (one phrase,
# PRETEEN_KM, our draft), never "child" or "kid", never កូន or កុមារ. Checked on every board and every title.
OLD_UNDER13 = r"\bchild|\bkids?\b|កូន|កុមារ"
PRETEEN_KM = "ក្មេងអាយុក្រោម ១៣ ឆ្នាំ"   # a preteen: a young person (ក្មេង, as in ក្មេងជំទង់, a teen) under 13, as 333.eco's live keys say it

DT = {
"en": {
  # ── the frame: src/components/hb-header.ts (logged in: share · bell · menu), hb-footer.ts ──
  "share": "Share your page",  # sheet_open
  "bell": "Alerts",  # bell_open
  "menu": "Menu",  # nav_menu
  "foot": "333.eco · visits are counted without cookies",  # foot
  "terms": "Terms", "privacy": "Privacy",  # foot_terms · foot_privacy
  "theme": ("System", "Light", "Dark"),  # theme_system · theme_light · theme_dark
  # ── Settings: src/pages/settings.ts + src/pages/address.ts ──
  "settings": "Settings",  # nav_settings
  "lang": "Language", "lang_p": "333.eco, and the emails HeartBank® sends you, in this language.",  # set_lang · set_lang_p
  "addr_h": "Your free B:address",  # addr_h
  "addr_p": "Anyone you give this address can open your page and thank you.",  # addr_p
  "share_btn": "Share", "card_btn": "Save the card to print", "copy": "Copy",  # share · addr_card · addr_copy
  "edit": "Edit your page",  # addr_edit
  "shown": "Show my page at this address",  # addr_shown
  "teen_rules": "While you're a teen, your page never shows ways to receive money and is never shown to search engines.",  # teen_rules, CHANGED: its last clause ("and an @name waits until you're 18", live 2026-11-28) goes
  "code_p": "Give this code to your parent or guardian. They enter it in their own Settings on 333.eco. It works for 30 minutes.",  # addr_code_p
  "code_scan": "Or let them scan this with their phone:",  # kid_scan
  "yes": "Yes, with my passkey", "no": "No",  # addr_yes · addr_no
  "guarded": "{0} looks after your page.",  # addr_guarded
  "own_off": "Your page is off until {0} turns it on. Anything you change turns it off again until they look.",  # kid_own_off
  "name_h": "Your @name",  # nav_name
  "one_name": "One name per person. It can't be sold or passed on.",  # r2_fine, its first two sentences
  "yr_h": "Your year", "yr_through": "{0} is held through {1}.",  # yr_h · yr_through
  "cancel": "Cancel",  # cancel
  "kid_h": "A preteen's page",  # kid_h, CHANGED (founder 2026-11-28: under 13 is a preteen): "A child's page"
  "kid_p": "A preteen (under 13) gets a code on their own phone. Enter it here; they then say yes on theirs.",  # kid_p, CHANGED: "A child under 13 gets"
  "kid_code": "The preteen's code", "scan": "Scan", "ask": "Ask",  # kid_code, CHANGED: "The child's code" · scan · kid_send
  "asked": "Ask them to say yes on their phone.",  # kid_asked
  "kid_rules": "A preteen's page never shows ways to receive money and is never shown to search engines.",  # kid_rules, CHANGED: "A child's page"
  "kid_shown": "Show this page", "kid_edit": "Edit what it shows",  # kid_shown · kid_edit
  "replace": "Replace this address", "kid_end": "Stop looking after this page",  # addr_replace · kid_end
  "death_p": "With no choice here, your family decides.",  # addr_death_p (shown on a teen's card too)
  "yr_turn_on": "Renew each year",  # yr_turn_on: a link to the fee page, where a card is saved (Settings draws no switch)
  "yr_renews": "It renews each year on the card you saved.",  # yr_renews
  # ── the fee step: src/pages/pay.ts ──
  "pay_year": "a year",  # pay_year
  "card_from": "Your card is from {0}. The fee is the same for every card from there.",  # pay_card_from
  "renew": "Renew each year", "renew_p": "Off unless you turn it on. On, your card is kept with Stripe for next year's fee.",  # pay_renew · pay_renew_p
  "seller": "Sold by [the seller LLC].",  # fact_seller, the seller left as the placeholder in public drawings
  "terms_link": "Terms and privacy",  # r20_h
  "receipt": "Through {0}. Your receipt is in your email.",  # pay_held_p
  "hold_h": "Hold {0}",  # pay_h
  # ── NEW (A757): the teen's side ──
  "teen_line": "A parent or guardian can pay for an @name for you.",  # NEW, the spec's own words
  "teen_btn": "Get a code for them",  # NEW
  "pay_ask": "{0} asks to pay for an @name for you.",  # NEW
  "pay_ask_p": "They pay its fee, nothing more: your page stays yours to run.",  # NEW
  "linked_p": "{0} can pay for an @name for you. You choose the name, and it's yours from the first day.",  # NEW
  "linked_s": "{0} can pay for an @name for you.",  # NEW (linked_p's first sentence)
  "want": "The @name you want",  # NEW
  "want_btn": "Ask {0} to pay for it",  # NEW
  "end_btn": "End this link",  # NEW
  "held_wait": "{0} is held for you while {1} looks at it.",  # NEW
  "held_wait_p": "Nobody else can hold it meanwhile.",  # NEW
  "another": "Write another name", "takeback": "Take back the request",  # NEW
  "send": "Send the request",  # NEW (Y20: the button names no one)
  "paid_by": "{0} pays for its year.",  # NEW (private: the holder's own Settings)
  "quiet": "Who pays is never shown on your page.",  # NEW
  "end_h": "End the link with {0}?",  # NEW
  "end_p": "{0} will no longer pay for your @name. The year already paid runs through {1}.",  # NEW
  "end_go": "End it",  # NEW
  # ── NEW (A757): the parent's side ──
  "teen_h": "A teen's @name",  # NEW
  "teen_p": "A teen, 13 to 17, gets a code in their own Settings. Enter it here; they then say yes on theirs. You can then pay for an @name they choose. Their page stays theirs to run.",  # NEW
  "teen_code": "The teen's code",  # NEW
  "req": "{0} asks for {1}.",  # NEW
  "req_none": "When {0} asks for an @name, it shows here.",  # NEW (a plain line, as the bell's "Your alerts show here.": never what did not happen)
  "pay_for": "Pay for {0}",  # NEW
  "say_no": "Say no",  # NEW
  "t18": "When they turn 18",  # NEW
  "t18_stop": "Stop paying", "t18_keep": "Keep paying",  # NEW
  "t18_p": "Stop: the year you paid runs out, and they can renew it with their own card. Keep: it renews on your card until you turn it off, and they can take it over at any time.",  # NEW
  "t18_when": "333.eco keeps no birthday: 18 is when they say they are 18 or older.",  # NEW
  "fee_lede": "{0} holds this name, not you. You pay its fee for one year.",  # NEW
  "pay_btn": "Pay {0}",  # NEW (pay_btn's own words, "Pay {0} and hold it", are the holder's)
  "f_hold": "{0} holds the registration from today. It can't be sold or passed on.",  # NEW (fact_hold, said of the holder)
  "f_quiet": "That you paid is kept with the payment only: never on {0}'s page, the name or anything public.",  # NEW
  "f_terms": "When you pay, you accept the terms as the person paying.",  # NEW
  "paid_h": "{0} is {1}'s to hold",  # NEW (pay_held_h, "{0} is yours to hold", said of the holder)
  # ── NEW (A757): under 13, through the guardian ──
  "kid_off": "{0}'s page, at {1} too, stays off until you turn it on. Anything {0} changes turns it off again.",  # NEW
  "kid_redirect": "Send people who open {0}'s address to {1}",  # NEW (addr_redirect, said by the guardian)
  # ── NEW (A757): refusals ──
  "minor_fee": "Under 18, an @name is paid for by a parent or guardian you link in Settings.",  # NEW
  "pass_h": "A pass is for 18 or older",  # NEW
  "pass_p": "This one isn't used, so it stays good for someone 18 or older. Under 18, an @name is paid for by a parent or guardian you link in Settings.",  # NEW
  "no_link": "A parent or guardian has to be linked before a name can be asked for.",  # NEW (a toast)
  "country": "United States", "date": "28 November 2027",
},
"km": {
  "share": "ចែករំលែកទំព័ររបស់អ្នក", "bell": "ការជូនដំណឹង", "menu": "ម៉ឺនុយ",
  "foot": "333.eco · រាប់ការចូលមើលដោយគ្មាន cookie", "terms": "លក្ខខណ្ឌ", "privacy": "ឯកជនភាព",
  "theme": ("ប្រព័ន្ធ", "ភ្លឺ", "ងងឹត"),
  "settings": "ការកំណត់",
  "lang": "ភាសា", "lang_p": "333.eco និងអ៊ីមែលដែល HeartBank® ផ្ញើមកអ្នក ជាភាសានេះ។",
  "addr_h": "B:address ឥតគិតថ្លៃរបស់អ្នក",
  "addr_p": "អ្នកណាដែលអ្នកឲ្យអាសយដ្ឋាននេះ អាចបើកទំព័ររបស់អ្នក ហើយអរគុណអ្នកបាន។",
  "share_btn": "ចែករំលែក", "card_btn": "រក្សាទុកកាតដើម្បីបោះពុម្ព", "copy": "ចម្លង",
  "edit": "កែទំព័ររបស់អ្នក",
  "shown": "បង្ហាញទំព័ររបស់ខ្ញុំនៅអាសយដ្ឋាននេះ",
  "teen_rules": "ពេលអ្នកនៅជាក្មេងជំទង់ ទំព័ររបស់អ្នកមិនដែលបង្ហាញវិធីទទួលប្រាក់ ហើយមិនដែលបង្ហាញដល់ម៉ាស៊ីនស្វែងរកឡើយ។",
  "code_p": "សូមឲ្យលេខកូដនេះទៅឪពុកម្ដាយ ឬអាណាព្យាបាលរបស់អ្នក។ ពួកគេបញ្ចូលវានៅក្នុងការកំណត់ផ្ទាល់ខ្លួននៅ 333.eco។ វាប្រើបានរយៈពេល ៣០ នាទី។",
  "code_scan": "ឬឲ្យពួកគេស្កេននេះដោយទូរសព្ទរបស់ពួកគេ៖",
  "yes": "យល់ព្រម ដោយ passkey របស់ខ្ញុំ", "no": "ទេ",
  "guarded": "{0} មើលថែទំព័ររបស់អ្នក។",
  "own_off": "ទំព័ររបស់អ្នកបិទ រហូតដល់ {0} បើកវា។ អ្វីដែលអ្នកផ្លាស់ប្តូរ នឹងបិទវាម្តងទៀត រហូតដល់ពួកគេមើល។",
  "name_h": "@name របស់អ្នក",
  "one_name": "ឈ្មោះមួយក្នុងមនុស្សម្នាក់។ មិនអាចលក់ ឬផ្ទេរបានទេ។",
  "yr_h": "ឆ្នាំរបស់អ្នក", "yr_through": "{0} ត្រូវបានកាន់រហូតដល់ {1}។",
  "cancel": "បោះបង់",
  # CHANGED (founder 2026-11-28): under 13 is PRETEEN_KM, one phrase everywhere, our draft (was កូន)
  "kid_h": "ទំព័ររបស់" + PRETEEN_KM,
  "kid_p": PRETEEN_KM + "ទទួលបានលេខកូដនៅលើទូរសព្ទរបស់ខ្លួន។ បញ្ចូលវានៅទីនេះ បន្ទាប់មកពួកគេឆ្លើយយល់ព្រមនៅលើទូរសព្ទរបស់ពួកគេ។",
  "kid_code": "លេខកូដរបស់" + PRETEEN_KM, "scan": "ស្កេន", "ask": "ស្នើសុំ",
  "asked": "សូមឲ្យពួកគេឆ្លើយយល់ព្រមនៅលើទូរសព្ទរបស់ពួកគេ។",
  "kid_rules": "ទំព័ររបស់" + PRETEEN_KM + " មិនដែលបង្ហាញវិធីទទួលប្រាក់ ហើយមិនដែលបង្ហាញដល់ម៉ាស៊ីនស្វែងរកឡើយ។",
  "kid_shown": "បង្ហាញទំព័រនេះ", "kid_edit": "កែអ្វីដែលវាបង្ហាញ",
  "replace": "ជំនួសអាសយដ្ឋាននេះ", "kid_end": "ឈប់មើលថែទំព័រនេះ",
  "death_p": "បើគ្មានជម្រើសនៅទីនេះ គ្រួសាររបស់អ្នកជាអ្នកសម្រេច។",
  "yr_turn_on": "បន្តរៀងរាល់ឆ្នាំ",
  "yr_renews": "វាបន្តរៀងរាល់ឆ្នាំ ដោយប្រើប័ណ្ណដែលអ្នកបានរក្សាទុក។",
  "pay_year": "ក្នុងមួយឆ្នាំ",
  "card_from": "ប័ណ្ណរបស់អ្នកមកពី {0}។ ថ្លៃដូចគ្នាសម្រាប់គ្រប់ប័ណ្ណមកពីទីនោះ។",
  "renew": "បន្តរៀងរាល់ឆ្នាំ", "renew_p": "បិទ លុះត្រាអ្នកបើក។ បើបើក ប័ណ្ណរបស់អ្នកត្រូវបានរក្សាទុកជាមួយ Stripe សម្រាប់ថ្លៃឆ្នាំក្រោយ។",
  "seller": "លក់ដោយ [the seller LLC]។",
  "terms_link": "លក្ខខណ្ឌ និងឯកជនភាព",
  "receipt": "រហូតដល់ {0}។ បង្កាន់ដៃនៅក្នុងអ៊ីមែលរបស់អ្នក។",
  "hold_h": "កាន់ {0}",
  # NEW (A757), our draft
  "teen_line": "ឪពុកម្ដាយ ឬអាណាព្យាបាល អាចបង់ថ្លៃ @name មួយសម្រាប់អ្នកបាន។",
  "teen_btn": "យកលេខកូដសម្រាប់ពួកគេ",
  "pay_ask": "{0} សុំបង់ថ្លៃ @name មួយសម្រាប់អ្នក។",
  "pay_ask_p": "ពួកគេបង់ថ្លៃរបស់វា គ្មានអ្វីលើសពីនេះទេ៖ ទំព័ររបស់អ្នកនៅតែជារបស់អ្នកសម្រាប់គ្រប់គ្រង។",
  "linked_p": "{0} អាចបង់ថ្លៃ @name មួយសម្រាប់អ្នក។ អ្នកជ្រើសឈ្មោះ ហើយវាជារបស់អ្នកតាំងពីថ្ងៃដំបូង។",
  "linked_s": "{0} អាចបង់ថ្លៃ @name មួយសម្រាប់អ្នក។",
  "want": "@name ដែលអ្នកចង់បាន",
  "want_btn": "សុំ {0} បង់ថ្លៃវា",
  "end_btn": "បញ្ចប់ការភ្ជាប់នេះ",
  "held_wait": "{0} ត្រូវបានរក្សាទុកសម្រាប់អ្នក ខណៈដែល {1} ពិនិត្យវា។",
  "held_wait_p": "គ្មាននរណាម្នាក់ផ្សេងអាចកាន់វាបានក្នុងពេលនេះទេ។",
  "another": "សរសេរឈ្មោះផ្សេង", "takeback": "ដកសំណើវិញ",
  "send": "ផ្ញើសំណើ",
  "paid_by": "{0} បង់ថ្លៃឆ្នាំរបស់វា។",
  "quiet": "អ្នកដែលបង់ មិនដែលត្រូវបានបង្ហាញនៅលើទំព័ររបស់អ្នកទេ។",
  "end_h": "បញ្ចប់ការភ្ជាប់ជាមួយ {0}?",
  "end_p": "{0} នឹងលែងបង់ថ្លៃ @name របស់អ្នកទៀតហើយ។ ឆ្នាំដែលបានបង់រួច នៅរហូតដល់ {1}។",
  "end_go": "បញ្ចប់វា",
  "teen_h": "@name របស់ក្មេងជំទង់",
  "teen_p": "ក្មេងជំទង់អាយុពី ១៣ ដល់ ១៧ ឆ្នាំ ទទួលបានលេខកូដនៅក្នុងការកំណត់ផ្ទាល់ខ្លួន។ បញ្ចូលវានៅទីនេះ បន្ទាប់មកពួកគេឆ្លើយយល់ព្រមនៅលើទូរសព្ទរបស់ពួកគេ។ បន្ទាប់មក អ្នកអាចបង់ថ្លៃ @name ដែលពួកគេជ្រើស។ ទំព័ររបស់ពួកគេនៅតែជារបស់ពួកគេសម្រាប់គ្រប់គ្រង។",
  "teen_code": "លេខកូដរបស់ក្មេងជំទង់",
  "req": "{0} ស្នើសុំ {1}។",
  "req_none": "ពេល {0} ស្នើសុំ @name មួយ វានឹងបង្ហាញនៅទីនេះ។",
  "pay_for": "បង់ថ្លៃ {0}",
  "say_no": "ឆ្លើយថាទេ",
  "t18": "ពេលពួកគេមានអាយុ ១៨ ឆ្នាំ",
  "t18_stop": "ឈប់បង់", "t18_keep": "បន្តបង់",
  "t18_p": "ឈប់៖ ឆ្នាំដែលអ្នកបានបង់នឹងដល់ទីបញ្ចប់ ហើយពួកគេអាចបន្តវាដោយប័ណ្ណរបស់ខ្លួន។ បន្ត៖ វាបន្តដោយប័ណ្ណរបស់អ្នក រហូតដល់អ្នកបិទវា ហើយពួកគេអាចទទួលយកការបង់នោះបាននៅពេលណាក៏បាន។",
  "t18_when": "333.eco មិនរក្សាថ្ងៃខួបកំណើតទេ៖ ១៨ គឺជាពេលដែលពួកគេនិយាយថា ពួកគេមានអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។",
  "fee_lede": "{0} កាន់ឈ្មោះនេះ មិនមែនអ្នកទេ។ អ្នកបង់ថ្លៃរបស់វាសម្រាប់មួយឆ្នាំ។",
  "pay_btn": "បង់ {0}",
  "f_hold": "{0} កាន់ការចុះឈ្មោះតាំងពីថ្ងៃនេះ។ មិនអាចលក់ ឬផ្ទេរបានទេ។",
  "f_quiet": "ការដែលអ្នកបានបង់ ត្រូវបានរក្សាទុកតែជាមួយការបង់ប្រាក់ប៉ុណ្ណោះ៖ មិនដែលនៅលើទំព័ររបស់ {0} លើឈ្មោះ ឬកន្លែងសាធារណៈណាមួយឡើយ។",
  "f_terms": "ពេលអ្នកបង់ អ្នកទទួលយកលក្ខខណ្ឌ ក្នុងនាមជាអ្នកបង់។",
  "paid_h": "{0} ជារបស់ {1} សម្រាប់កាន់",
  "kid_off": "ទំព័ររបស់ {0} ទាំងនៅ {1} នៅតែបិទ រហូតដល់អ្នកបើកវា។ អ្វីដែល {0} ផ្លាស់ប្តូរ នឹងបិទវាម្តងទៀត។",
  "kid_redirect": "បញ្ជូនអ្នកដែលបើកអាសយដ្ឋានរបស់ {0} ទៅ {1}",
  "minor_fee": "ក្រោមអាយុ ១៨ ឆ្នាំ @name ត្រូវបានបង់ថ្លៃដោយឪពុកម្ដាយ ឬអាណាព្យាបាលដែលអ្នកភ្ជាប់នៅក្នុងការកំណត់។",
  "pass_h": "សំបុត្រសម្រាប់អ្នកអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ",
  "pass_p": "សំបុត្រនេះមិនទាន់ប្រើទេ ដូច្នេះវានៅតែប្រើបានសម្រាប់អ្នកអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។ ក្រោមអាយុ ១៨ ឆ្នាំ @name ត្រូវបានបង់ថ្លៃដោយឪពុកម្ដាយ ឬអាណាព្យាបាលដែលអ្នកភ្ជាប់នៅក្នុងការកំណត់។",
  "no_link": "ត្រូវភ្ជាប់ឪពុកម្ដាយ ឬអាណាព្យាបាលជាមុនសិន ទើបអាចស្នើសុំឈ្មោះបាន។",
  "country": "សហរដ្ឋអាមេរិក", "date": "២៨ វិច្ឆិកា ២០២៧",
},
}

# Which boards belong to whom (check() reads these): a minor's boards never draw a way to pay.
MINOR = {"Y1", "Y2", "Y3", "Y4", "Y5", "Y6", "Y7", "Y14", "Y17", "Y18", "Y19", "Y20"}
HELD = {"Y5", "Y10", "Y15"}   # a request held while it waits: never a number of minutes, hours or days
LINE_ON = {"Y1"}              # the teen's one plain line: here and nowhere else
RENEW_CHOSEN = set()          # boards that draw renewing turned ON by the parent's own choice (none yet)

ICONS = {
    "share": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>',
    "bell": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>',
    "menu": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "scan": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M7 12h10"/></svg>',
}
DOT = {"Y3", "Y10"}  # an alert just arrived (the ask · the teen's yes): the bell's dot, never a number

CSS = """
.yh .ic{position:relative;display:grid;place-items:center;width:32px;height:32px;border:1px solid var(--line-strong);border-radius:50%;color:var(--ink)}
.yh .ic .dot{position:absolute;top:4px;right:5px;width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 2px var(--bg)}
.yh .hr{gap:8px}
.y-h1{font-size:28px;line-height:1.2;margin:10px 0 6px;letter-spacing:-.015em}
.y-sh{font-size:13px;letter-spacing:.02em;color:var(--ink-dim);margin:24px 0 6px;text-transform:uppercase}
.km .y-sh{text-transform:none;letter-spacing:0}
.y-sh:first-child{margin-top:8px}
.y-t{font-size:15px;font-weight:600;margin:0}.card .y-t{color:var(--ink)}
.y-s{font-size:12.5px;color:var(--ink-dim);margin:2px 0 0}
.card .y-p{margin:6px 0 0;color:var(--ink);font-size:14px}
.y-addr{font-weight:600;letter-spacing:.02em;margin:0;color:var(--ink)}
.y-code{font:600 20px var(--font-mono);letter-spacing:.08em;margin:0;color:var(--ink)}
.y-seg{display:inline-flex;border:1px solid var(--line-strong);border-radius:999px;padding:2px;font-size:13px;margin-top:6px}
.y-seg span{padding:5px 12px;border-radius:999px;color:var(--ink-dim)}
.y-seg span.on{background:var(--ink);color:var(--bg)}
.y-inrow{display:flex;gap:8px;align-items:stretch;margin-top:4px}
.y-inrow .field{flex:1;min-width:0;margin:0}
.y-inrow .btn{width:auto;margin:0;padding:0 16px;display:inline-flex;align-items:center;gap:6px}
.y-at{color:var(--ink-dim)}
.y-qr{display:block;margin:6px auto 0}
.y-toast{position:absolute;left:20px;right:20px;bottom:118px;background:var(--ink);color:var(--bg);border-radius:14px;padding:12px 14px;font-size:14px;box-shadow:0 8px 24px rgba(0,0,0,.2)}
.y-ul{list-style:none;margin:12px 0 0;padding:0}
.y-ul li{display:flex;gap:10px;align-items:flex-start;padding:5px 0;font-size:14px;color:var(--ink-dim)}
.y-ul i{flex:none;width:6px;height:6px;border-radius:50%;background:var(--ink-faint);margin:9px 6px 0}
.y-lnk{color:var(--accent);font-weight:600}
.y-gap{height:6px}
"""


def _(d, k, *a):
    s = d[k]
    return s.format(*a) if a else s


def sh(text):
    return '<div class="y-sh">%s</div>' % text


def row(label, sub="", on=False):
    """A switch row, as address.ts draws one (the live `.tog`)."""
    return ('<div class="row"><div><div class="t">%s</div>%s</div><div class="tog%s" role="switch" aria-checked="%s"></div></div>'
            % (label, '<div class="s">%s</div>' % sub if sub else "", " on" if on else "", "true" if on else "false"))


def btn(text, ghost=False):
    return '<button class="btn%s">%s</button>' % (" ghost" if ghost else "", text)


def fine(text):
    return '<p class="fine">%s</p>' % text


def field(label, value, at=False):
    return ('<div class="lab">%s</div><div class="field">%s%s</div>'
            % (label, '<span class="y-at">@</span>' if at else "", value))


def t18(d):
    """The parent's per-child switch: Stop paying is the default (drawn on), Keep paying the parent's choice."""
    return ('<div class="lab" style="margin-top:14px">%s</div><span class="y-seg" data-t18="1"><span class="on" data-v="stop">%s</span><span data-v="keep">%s</span></span>'
            % (d["t18"], d["t18_stop"], d["t18_keep"]) + fine(d["t18_p"]) + '<p class="fine" style="margin-top:6px">%s</p>' % d["t18_when"])


def facts(rows):
    return '<ul class="y-ul">%s</ul>' % "".join("<li><i></i><span>%s</span></li>" % r for r in rows)


# ── the teen's Settings ───────────────────────────────────────────────────────────────────────────────────────────
def _lang_card(d):
    return (sh(d["lang"]) + '<div class="card"><div class="row"><div><div class="t">%s</div></div><span class="seg"><span class="on">EN</span><span>ខ្មែរ</span></span></div></div>'
            % d["lang_p"])


def _addr_card(d, addr):
    return (sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p><p class="fine" style="margin:6px 0 10px">%s</p>%s%s%s%s</div>'
            % (addr, d["addr_p"], QR(150).replace('class="qr"', 'class="qr y-qr"'), btn(d["share_btn"]), btn(d["card_btn"], True), btn(d["copy"], True)))


def _teen_page_card(d, line=False):
    """The teen's own page card (address.ts, adult || teen). `line`: the one plain line and its button (Y1 only)."""
    # The one plain line: a sentence and a quiet button, styled as every other line here (never a callout, a banner or an accent).
    new = ('<p class="y-p" style="margin:14px 0 0">%s</p>%s' % (d["teen_line"], btn(d["teen_btn"], True))) if line else ""
    # As address.ts draws a teen's card: Edit · Show my page · teen_rules · addr_death_p · Replace this address. The new line sits right
    # after teen_rules, where the clause it replaces ("and an @name waits until you're 18", live 2026-11-28) stood.
    return ('<div class="card" style="margin-top:12px">%s%s<p class="fine" style="margin:10px 0 0">%s</p>%s<p class="fine" style="margin-top:10px">%s</p>%s</div>'
            % (btn(d["edit"], True), row(d["shown"], on=True), d["teen_rules"], new, d["death_p"], btn(d["replace"], True)))


def Y1(t, d):   # the teen's Settings, before any link: the one plain line and its button
    return ('<h1 class="y-h1">%s</h1>' % d["settings"] + _lang_card(d) + _addr_card(d, TEEN_ADDR) + _teen_page_card(d, line=True))


def Y2(t, d):   # the code to give a parent or guardian (address.ts: the child's code, the same shape)
    return (sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % TEEN_ADDR + _teen_page_card(d) +
            '<div class="card" style="margin-top:12px"><p class="y-code">%s</p><p class="fine" style="margin:6px 0 10px">%s</p><p class="fine" style="margin:0 0 6px">%s</p>%s</div>'
            % (CODE, d["code_p"], d["code_scan"], QR(150).replace('class="qr"', 'class="qr y-qr"')))


def Y3(t, d):   # the parent's ask: their @name shown; the teen says yes with their own passkey (the phone's own sheet opens on the tap)
    return (sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % TEEN_ADDR + _teen_page_card(d) +
            '<div class="card" style="margin-top:12px"><p class="y-t">%s</p><p class="fine" style="margin:6px 0 10px">%s</p>%s%s</div>'
            % (_(d, "pay_ask", PARENT), d["pay_ask_p"], btn(d["yes"]), btn(d["no"], True)))


def _want(d, who, value="sophea.keo", end=True):
    return ('<p class="y-p" style="margin:0">%s</p>' % _(d, "linked_p", who) + field(d["want"], value, at=True) + btn(_(d, "want_btn", who)) +
            fine(d["one_name"]) + (btn(d["end_btn"], True) if end else ""))


def Y4(t, d):   # linked: write the @name you want
    return (sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % TEEN_ADDR + _teen_page_card(d) +
            sh(d["name_h"]) + '<div class="card">%s</div>' % _want(d, PARENT))


def Y5(t, d):   # the request, held while it waits: the fact once, never a clock
    return (sh(d["name_h"]) + '<div class="card"><p class="y-t">%s</p><p class="fine" style="margin:6px 0 10px">%s</p>%s%s</div>'
            % (_(d, "held_wait", TEEN_AT, PARENT), d["held_wait_p"], btn(d["another"], True), btn(d["takeback"], True)) +
            '<div class="card" style="margin-top:12px"><p class="y-p" style="margin:0">%s</p>%s</div>' % (_(d, "linked_s", PARENT), btn(d["end_btn"], True)))


def Y6(t, d):   # paid: the name is the teen's own, from the first day
    return (sh(d["yr_h"]) + '<div class="card"><p class="y-p" style="margin:0">%s</p><p class="fine" style="margin:8px 0 0">%s</p><p class="fine" style="margin:4px 0 0">%s</p></div>'
            % (_(d, "yr_through", TEEN_AT, d["date"]), _(d, "paid_by", PARENT), d["quiet"]) +
            sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % TEEN_ADDR + _teen_page_card(d) +
            '<div class="card" style="margin-top:12px">%s</div>' % btn(d["end_btn"], True))


def Y7(t, d):   # ending the link: the consequence said once, before the press
    return (sh(d["yr_h"]) + '<div class="card"><p class="y-p" style="margin:0">%s</p></div>' % _(d, "yr_through", TEEN_AT, d["date"]) +
            '<div class="card" style="margin-top:12px"><p class="y-t">%s</p><p class="y-p">%s</p>%s%s</div>'
            % (_(d, "end_h", PARENT), _(d, "end_p", PARENT, d["date"]), btn(d["end_go"]), btn(d["cancel"], True)))


# ── the parent's Settings ─────────────────────────────────────────────────────────────────────────────────────────
def _teen_code_card(d, value="", asked=False):
    return (sh(d["teen_h"]) + '<div class="card"><p class="y-p" style="margin:0">%s</p><div class="lab">%s</div>'
            '<div class="y-inrow"><div class="field">%s</div><span class="btn ghost">%s%s</span></div>%s%s</div>'
            % (d["teen_p"], d["teen_code"], value or "&nbsp;", ICONS["scan"], d["scan"], btn(d["ask"], True),
               fine(d["asked"]) if asked else ""))


def Y8(t, d):   # entering the teen's code
    return ('<h1 class="y-h1">%s</h1>' % d["settings"] + _lang_card(d) + _teen_code_card(d, CODE))


def Y9(t, d):   # asked: the teen says yes on their own phone
    return ('<h1 class="y-h1">%s</h1>' % d["settings"] + _lang_card(d) + _teen_code_card(d, asked=True))


def _teen_row(d, body):
    return '<div class="card" style="margin-top:12px"><p class="y-t">%s</p>%s</div>' % (TEEN, body)


def Y10(t, d):  # the teen's request, with the switch for 18
    return (_teen_code_card(d) + _teen_row(d, '<p class="y-p">%s</p>%s%s%s%s' % (
        _(d, "req", TEEN, TEEN_AT), btn(_(d, "pay_for", TEEN_AT)), btn(d["say_no"], True), t18(d), btn(d["end_btn"], True))))


def Y11(t, d):  # the fee, by the PARENT's card country (the card step before it is the live one)
    return ('<h1 class="y-h1">%s</h1><p class="lede">%s</p>' % (_(d, "pay_for", TEEN_AT), _(d, "fee_lede", TEEN)) +
            '<div class="card"><p class="price">$12 <small>%s</small></p><p style="margin-top:6px">%s</p></div>' % (d["pay_year"], _(d, "card_from", d["country"])) +
            '<div class="card">%s</div>' % row(d["renew"], d["renew_p"]) +
            btn(_(d, "pay_btn", "$12")) +
            facts([_(d, "f_hold", TEEN), _(d, "f_quiet", TEEN), d["f_terms"], '%s <span class="y-lnk">%s</span>' % (d["seller"], d["terms_link"])]))


def Y12(t, d):  # paid
    return ('<h1 class="y-h1">%s</h1><p class="lede">%s</p>' % (_(d, "paid_h", TEEN_AT, TEEN), _(d, "receipt", d["date"])) + btn(d["settings"]) +
            facts([_(d, "f_hold", TEEN), _(d, "f_quiet", TEEN), '%s <span class="y-lnk">%s</span>' % (d["seller"], d["terms_link"])]))


def _renew_link(d):
    """Renewing, as Settings' year card offers it (renderYear): a link to the fee page, where a card is saved; never a switch here."""
    return '<p style="margin:8px 0 0"><span class="y-lnk">%s</span></p>' % d["yr_turn_on"]


def Y9b(t, d):  # linked, before any request: a plain line where a request will show, never what did not happen
    return (_teen_code_card(d) + _teen_row(d, '<p class="y-p">%s</p>%s%s' % (_(d, "req_none", TEEN), t18(d), btn(d["end_btn"], True))))


def Y13(t, d):  # the parent's Settings afterwards: the year, renewing (a link, off), the switch for 18, ending the link
    return (_teen_code_card(d) + _teen_row(d, '<p class="y-p">%s</p>%s%s%s' % (
        _(d, "yr_through", TEEN_AT, d["date"]), _renew_link(d), t18(d), btn(d["end_btn"], True))))


# ── under 13, through the guardian link ───────────────────────────────────────────────────────────────────────────
def _guarded_card(d):
    return ('<div class="card" style="margin-top:12px"><p class="y-t">%s</p>%s<p class="fine" style="margin:6px 0 0">%s</p></div>'
            % (_(d, "guarded", PARENT), btn(d["edit"], True), _(d, "own_off", PARENT)))


def Y14(t, d):  # the preteen writes the name they want (no End this link: a preteen cannot end the link alone)
    return (sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % KID_ADDR + _guarded_card(d) +
            sh(d["name_h"]) + '<div class="card">%s</div>' % _want(d, PARENT, "nita.keo", end=False))


def _kid_code_card(d):
    return (sh(d["kid_h"]) + '<div class="card"><p class="y-p" style="margin:0">%s</p><div class="lab">%s</div>'
            '<div class="y-inrow"><div class="field">&nbsp;</div><span class="btn ghost">%s%s</span></div>%s%s</div>'
            % (d["kid_p"], d["kid_code"], ICONS["scan"], d["scan"], btn(d["ask"], True), fine(d["kid_rules"])))


def _kid_head(d):
    return '<p class="y-t">%s</p><p class="y-s">333.eco/%s</p>' % (KID, KID_ADDR)


def Y15(t, d):  # the guardian's Settings: the preteen's request; the page stays off
    return (_kid_code_card(d) + '<div class="card" style="margin-top:12px">%s%s%s<p class="y-p">%s</p>%s%s%s%s%s</div>' % (
        _kid_head(d), row(d["kid_shown"]), btn(d["kid_edit"], True), _(d, "req", KID, KID_AT), btn(_(d, "pay_for", KID_AT)), btn(d["say_no"], True),
        t18(d), btn(d["replace"], True), btn(d["kid_end"], True)))


def Y16(t, d):  # paid: the page stays off until the guardian turns it on; the redirect switch is the guardian's
    return (_kid_code_card(d) + '<div class="card" style="margin-top:12px">%s<p class="y-p">%s</p>%s<p class="fine" style="margin:6px 0 0">%s</p>%s%s%s%s%s%s</div>' % (
        _kid_head(d), _(d, "yr_through", KID_AT, d["date"]), row(d["kid_shown"]), _(d, "kid_off", KID, KID_AT), row(_(d, "kid_redirect", KID, KID_AT)),
        btn(d["kid_edit"], True), _renew_link(d), t18(d), btn(d["replace"], True), btn(d["kid_end"], True)))


def Y17(t, d):  # the preteen's Settings afterwards
    return (sh(d["yr_h"]) + '<div class="card"><p class="y-p" style="margin:0">%s</p><p class="fine" style="margin:8px 0 0">%s</p></div>'
            % (_(d, "yr_through", KID_AT, d["date"]), d["quiet"]) +
            sh(d["addr_h"]) + '<div class="card"><p class="y-addr">333.eco/%s</p></div>' % KID_ADDR + _guarded_card(d))


# ── refusals ──────────────────────────────────────────────────────────────────────────────────────────────────────
def Y18(t, d):  # a minor at the fee step: no card form and no pass box drawn, one line and one way on (pay.ts's own refusal shape)
    return '<h1 class="y-h1">%s</h1><p class="lede">%s</p>%s' % (_(d, "hold_h", TEEN_AT), d["minor_fee"], btn(d["settings"]))


def Y19(t, d):  # a minor opens a pass link: the pass is not used
    return '<h1 class="y-h1">%s</h1><p class="lede">%s</p>%s' % (d["pass_h"], d["pass_p"], btn(d["settings"]))


def Y20(t, d):  # a request with no linked parent (a page left open after the link ended): a toast, the form stays
    return (sh(d["name_h"]) + '<div class="card">%s</div>' % (field(d["want"], "sophea.keo", at=True) + btn(d["send"]) + fine(d["one_name"])) +
            '<div class="y-toast" role="status">%s</div>' % d["no_link"])


SCREENS = [  # (id, page, title, render(t, d))
    ("Y1", "minors", "A teen's Settings (13 to 17), before any link: the one plain line and its button", Y1),
    ("Y2", "minors", "The teen: the code to give a parent or guardian", Y2),
    ("Y3", "minors", "The teen: the parent's ask, and Yes, with my passkey (as live: a fresh passkey log-in when one is needed)", Y3),
    ("Y4", "minors", "The teen, linked: write the @name you want", Y4),
    ("Y5", "minors", "The teen: the request, held while it waits (no clock)", Y5),
    ("Y6", "minors", "The teen, paid: the @name is theirs from the first day", Y6),
    ("Y7", "minors", "The teen: ending the link, the consequence said once", Y7),
    ("Y8", "minors", "The parent's Settings: entering the teen's code", Y8),
    ("Y9", "minors", "The parent: asked, the teen says yes on their phone", Y9),
    ("Y9b", "minors", "The parent: linked, before any request (a plain line, nothing drawn missing)", Y9b),
    ("Y10", "minors", "The parent: the teen's request, and the switch for 18 (Stop paying, the default)", Y10),
    ("Y11", "minors", "The parent pays: the fee by the parent's card country, the terms, [the seller LLC]", Y11),
    ("Y12", "minors", "The parent: paid", Y12),
    ("Y13", "minors", "The parent's Settings afterwards: the year, Renew each year (a link, off), the switch for 18", Y13),
    ("Y14", "minors", "The preteen (under 13) writes the @name they want (the guardian link)", Y14),
    ("Y15", "minors", "The preteen (under 13): the guardian's Settings, the request; the page stays off", Y15),
    ("Y16", "minors", "The preteen (under 13), paid: the page off until the guardian turns it on; the redirect switch is theirs", Y16),
    ("Y17", "minors", "The preteen (under 13): their own Settings afterwards", Y17),
    ("Y18", "minors", "Refused: a minor at the fee step (no card, no pass)", Y18),
    ("Y19", "minors", "Refused: a minor opens a pass link (the pass is not used)", Y19),
    ("Y20", "minors", "Refused: a request sent from a page left open after the link ended, so no parent is linked (a toast)", Y20),
]
for _sid, _pg, _title, _f in SCREENS:  # the titles reach canvas.json, the front door and the wall
    assert not re.search(OLD_UNDER13, _title, re.I), "%s: its title says %r: a person under 13 is a preteen" % (_sid, re.search(OLD_UNDER13, _title, re.I).group(0))
PUBLIC = set()  # every board is a logged-in person's own Settings: no page share button (the header's share is the person's own page)
IDS = {s[0] for s in SCREENS}


def page(sid, body, t, lang, dark):
    """A logged-in 333.eco board: its mark, the person's share · bell · menu (the language lives in Settings), the live footer."""
    d = DT[lang]
    foot = '%s · <span class="y-lnk">%s</span> · <span class="y-lnk">%s</span>' % (d["foot"], d["terms"], d["privacy"])
    check(sid, body + "<footer>" + foot + "</footer>")
    body = body.replace("℠", '<span class="sm">℠</span>')
    themes = "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(d["theme"]))
    icons = ('<span class="ic" aria-label="%s">%s</span>' % (d["share"], ICONS["share"]) +
             '<span class="ic" aria-label="%s">%s%s</span>' % (d["bell"], ICONS["bell"], '<span class="dot" aria-hidden="true"></span>' if sid in DOT else "") +
             '<span class="ic" aria-label="%s">%s</span>' % (d["menu"], ICONS["menu"]))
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
<header class="yh"><span class="hl">%s</span><span class="hr">%s</span></header>
%s
<div class="grow"></div>
<footer><span>%s</span><span class="seg">%s</span></footer>
</div>
</body>
</html>
""" % (lang, lang, " dark" if dark else "", sid, '<div class="band">%s</div>' % t["band"] if t["band"] else "", MARK, icons, body, foot, themes))


# ── the rules, checked at build time ──────────────────────────────────────────────────────────────────────────────
BARRED = [  # words these boards must never draw (markup stripped first; footer included)
    (r"\bgift|\bdonat|\btip\b|អំណោយ", "the fee is an exchange, never a gift"),
    (r"\bpatrons?\b|\bsupporters?\b|\bsponsor", "no title conferred on anyone"),
    (r"\bbuy|\bbought\b|\bpurchas", "a name is held, never bought"),
    (r"\bsign[\s-]?in\b", "Log in authenticates; 'sign in' is barred (Default 10)"),
    (r"\bverified\b|\bunverified\b|បានផ្ទៀងផ្ទាត់", "a passkey shows a key, never a proven person"),
    (r"\bdays? left\b|\bhurry\b|\bexpir|\bremaining\b|\bcountdown\b|\bdon.t miss\b|\bbefore it.s gone\b", "state the fact once; never animate the loss"),
    (r"\byou haven.t\b|\bnot yet\b|\bstill no\b|\bno request\b|\bnothing yet\b", "nothing drawn missing (Sig-8)"),
    (r"\bSold by (?!\[the seller LLC\])|លក់ដោយ (?!\[the seller LLC\])", "the seller stays the placeholder [the seller LLC] in public drawings"),
    (r"ធនាគារ", "the regulated word"),
    (OLD_UNDER13, "a person under 13 is a preteen (founder 2026-11-28: Preteen = under 13 · Teen = 13 to 17 · Adult = 18+)"),
]
PAYWAYS = re.compile(r"Card number|Pass code|Have a pass|លេខកូដសំបុត្រ|មានសំបុត្រ|class=\"price\"|\bPay \$|បង់ \$|Renew each year|បន្តរៀងរាល់ឆ្នាំ|"
                     r"Pay for another year|បង់សម្រាប់មួយឆ្នាំទៀត|Pay for its first year|បង់សម្រាប់ឆ្នាំដំបូង|Your passes|សំបុត្ររបស់អ្នក", re.I)
CLOCK = re.compile(r"\b\d+\s*(minutes?|hours?|days?|weeks?)\b|[០-៩]+\s*(នាទី|ម៉ោង|ថ្ងៃ|សប្ដាហ៍)")


def _text(h):
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))


def check(sid, html):
    """Raise if a board breaks a ruling of the spec. `html` is the board's body plus its footer."""
    text = _text(html)
    for pat, why in BARRED:
        m = re.search(pat, text, re.I)
        assert not m, "%s: %r is barred: %s" % (sid, m.group(0), why)
    lines = [DT[l]["teen_line"] for l in DT]
    has_line = any(x in text for x in lines)
    assert has_line == (sid in LINE_ON), "%s: the teen's one plain line belongs on %s alone (no banner, no repeat, no prompt elsewhere)" % (sid, sorted(LINE_ON))
    if sid in MINOR:
        m = PAYWAYS.search(html)
        assert not m, "%s: a minor's board never draws a way to pay (%r): a minor never pays by card or redeems a pass" % (sid, m.group(0))
    if sid in HELD:
        m = CLOCK.search(text)
        assert not m, "%s: a held request never shows a clock (%r)" % (sid, m.group(0))
    for seg in re.findall(r'<span class="y-seg" data-t18="1">(.*?)</span></span>', html):
        assert re.match(r'<span class="on" data-v="stop">', seg), "%s: the switch for 18 is drawn at its default, Stop paying" % sid
    if sid not in RENEW_CHOSEN:
        for lab in (DT["en"]["renew"], DT["km"]["renew"]):
            for m in re.finditer(r'<div class="t">%s</div>(?:<div class="s">[^<]*</div>)?</div><div class="tog on"' % re.escape(lab), html):
                raise AssertionError("%s: renewing is never on by default" % sid)
        for on in (DT["en"]["yr_renews"], DT["km"]["yr_renews"]):
            assert on not in text, "%s: renewing is never on by default (%r)" % (sid, on)
    return text
