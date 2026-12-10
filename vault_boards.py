# -*- coding: utf-8 -*-
"""B-Vault on sign.333.eco: files locked with your passkey (MA roadmap A796 M1), drawn before they are built.

The spec is private: sign.333.eco SPEC §10i (§10i.3 the keys, §10i.5 the pages, §10i.9 M1). Founder rulings it draws: Default 30
(anything private kept for a person is locked on their device; the operator holds no key) · F2 "1: keep" (where a device cannot lock,
nothing is kept for it; never a readable fallback) · "2: yes; generalize it so any user can do the same" (the secrets backup, for anyone)
· M0 (2026-12-10): a laptop pressing through a phone's passkey by QR gets no secret, so the check runs per device and per press path.

sign.333.eco is live, so its frame and its words are COPIED from its code: the footer line from `services/sign/src/sign-text.ts`
SIGN_TEXT (as bskill_boards.py cites it), "New here? Make a passkey" the same. Every other line is NEW and ours. Lay words: the screens
say *lock* and *open*, never *encrypt*, *seal*, *PRF* or *key pair*; the price line follows the K-series drawing (kept_boards.py K5).

Checked at build time (`check()`, footer included; `selftest()` plants every breach first): never *sign in*; never *secure*, *safe*,
*unbreakable* or *guaranteed* (an outside cryptographer reviews before launch, and the copy never vouches); no regulated word, never
*free*; never a countdown or a nudge; no storage address; the loss is said ONCE, on V3 only, and V7 must store nothing readable. Every
name, file and code word is made up.
The Khmer is OURS and UNREVIEWED; the shared band says so on every Khmer board.
"""
import html
import re

import agreement_boards as AG

MARK = ""   # the HeartBank® wordmark (build-boards.mark), set by build-boards

COPIED = {  # sign.333.eco as live: services/sign/src/sign-text.ts SIGN_TEXT
    "en": {"new": "New here? Make a passkey", "foot": "sign.333.eco · no passwords · only a passkey can sign"},
    "km": {"new": "ថ្មីនៅទីនេះ? បង្កើត passkey", "foot": "sign.333.eco · គ្មានពាក្យសម្ងាត់ · មានតែ passkey ទេដែលអាចចុះហត្ថលេខាបាន"},
}

CODE = ("river", "mango", "lantern", "seven", "orchid", "harbor", "pepper", "candle", "meadow", "copper", "tiger", "violet")

NEW = {
    "en": {
        "brand": "B-Vault",
        # V1, first visit
        "v1_h": "Lock your files with your passkey",
        "v1_l": "A file you lock here is locked on this device before it leaves it. Only your own passkeys open it. We keep the locked copy and cannot open it.",
        "v1_what": "What it's for", "v1_what_v": "Your own copies: an agreement, a letter, a list of your passwords",
        "v1_who": "Who can open it", "v1_who_v": "You, with any of your passkeys",
        "v1_we": "What we keep", "v1_we_v": "The locked copy, its size and the day. Never what is inside.",
        "v1_go": "Start with your passkey",
        "v1_fine": "Your passkey is pressed twice to check this device can lock a file. Nothing is kept yet.",
        # V2, second passkey
        "v2_h": "Add your other phone too",
        "v2_l": "Any passkey you add here opens every file you lock. A second one, on another phone, means one phone is never the only way in.",
        "v2_ok": "This passkey is ready: iPhone, iCloud Keychain",
        "v2_go": "Add another passkey", "v2_skip": "Not now",
        "v2_fine": "On the other phone, open this page and press there. You can add one later from Your locked files.",
        # V3, recovery code (the loss, said once)
        "v3_h": "A code only you keep",
        "v3_l": "These twelve words open your locked files if you ever have none of your passkeys. Write them down or print them. We never see them, and we can't show them again.",
        "v3_once": "If you have none of your passkeys and not this code, nobody can open your locked files, us included. Keep your own copy of anything you can't do without, too.",
        "v3_print": "Print the code", "v3_done": "I've kept the code", "v3_skip": "Skip the code",
        "v3_fine": "The code is made on this device and stays on it until you close this page.",
        # V4, the list
        "v4_h": "Your locked files",
        "v4_l": "Files you locked with your passkey. Only you can open them.",
        "rows": (("doc", "Agreement · 4 KB", "locked 6 Dec 2026"), ("key", "Your secrets backup · 16 KB", "locked 2 Dec 2026"),
                 ("pic", "Picture · 2.0 MB", "locked 28 Nov 2026")),
        "open": "Open", "rm": "Remove",
        "lock": "Lock a file", "backup": "Back up your secrets",
        "paid_h": "Paid from your balance", "paid_p": "Keeping a locked copy costs $0.003 per GB a day, from your balance at billing.thonly.com.",
        "paid_b": "Your balance", "pk_h": "Passkeys that open these files", "pk_v": "iPhone · Android phone",
        "pk_b": "Add or remove a passkey",
        "v4_size": "Sizes are rounded up before locking, so a size says little about what is inside.",
        # V5, a file locked
        "v5_h": "Locked", "v5_l": "agreement-dara.bagreement is locked and kept. Only your passkeys open it.",
        "v5_kv": (("Kind", "Agreement"), ("Size, rounded up", "4 KB"), ("Fingerprint of the locked copy", "a3f9 c2e1 07bd 5a90")),
        "v5_b": "Your locked files", "v5_fine": "The file on this device is unchanged. Keep it or delete it as you like.",
        # V6, opened
        "v6_h": "Opened on this device",
        "v6_l": "Your passkey opened it here. It was never opened anywhere else, and nothing was sent.",
        "v6_save": "Save to this device", "v6_close": "Close it",
        "v6_fine": "Closing this page clears the opened copy from this page.",
        # V7, cannot lock (F2)
        "v7_h": "This device can't lock a file",
        "v7_l": "Its passkey didn't give what locking needs, so nothing is kept for it. Your files are not stored readable instead.",
        "v7_a": "On an iPhone", "v7_ap": "Locking needs iOS 18 or later. Update in Settings, then try again.",
        "v7_b": "On a computer, with a passkey on your phone", "v7_bp": "A passkey used through your phone's QR code can't lock here. Use a passkey saved on this computer.",
        "v7_c": "In another app's passkey list", "v7_cp": "Some passkey apps can't lock yet. A passkey in iCloud Keychain or Google Password Manager can.",
        "v7_go": "Try another passkey",
        # V8, the secrets backup
        "v8_h": "Back up your secrets",
        "v8_l": "Choose a file of your own secrets, such as an export from your password manager or a list of keys. It is locked here, on this device, and kept.",
        "v8_file": "passwords-export.csv · 14 KB",
        "v8_rule": "It opens only when you press your passkey. Never on a schedule, never by a script, never by an agent.",
        "v8_also": "Keep one copy somewhere else too.",
        "v8_go": "Lock and keep it",
        # V9, restore on a new device
        "v9_h": "Your secrets backup",
        "v9_l": "Press any of your passkeys to open it on this device.",
        "v9_kv": (("Locked", "2 Dec 2026"), ("Size, rounded up", "16 KB")),
        "v9_go": "Open with your passkey",
        "v9_fine": "Opened here, it is saved where you choose. Your password manager's own import does the rest.",
        # V10, the agreement copy handed over by the composer
        "v10_h": "Keep this agreement locked",
        "v10_l": "agreement.333.eco handed this copy to this page. It hasn't left this device.",
        "v10_file": "agreement-dara.bagreement · 3 KB",
        "v10_go": "Lock and keep it", "v10_no": "Don't keep it",
        "v10_fine": "Both of you pressed the same text. Locking your copy keeps it where only you can open it.",
        # V11, remove a passkey
        "v11_h": "Remove this passkey?",
        "v11_l": "Android phone will no longer open your locked files. Your files stay, and your other passkeys still open them.",
        "v11_keep": "Keep it", "v11_rm": "Remove the passkey",
        # V12, the other states
        "v12_h": "Your locked files: two other states",
        "v12_a": "Before your press", "v12_ap": "Press your passkey to see the files you locked. The press is how this page knows it's you.", "v12_ab": "Open with your passkey",
        "v12_b": "No balance connected", "v12_bp": "Keeping a locked copy needs a connected balance at billing.thonly.com.", "v12_bb": "Connect your balance",
    },
    "km": {
        "brand": "B-Vault",
        "v1_h": "ចាក់សោឯកសាររបស់អ្នកដោយ passkey របស់អ្នក",
        "v1_l": "ឯកសារដែលអ្នកចាក់សោនៅទីនេះ ត្រូវបានចាក់សោនៅលើឧបករណ៍នេះ មុនពេលវាចេញពីវា។ មានតែ passkey របស់អ្នកទេដែលបើកវាបាន។ យើងរក្សាច្បាប់ចម្លងដែលបានចាក់សោ ហើយយើងមិនអាចបើកវាបានទេ។",
        "v1_what": "សម្រាប់អ្វី", "v1_what_v": "ច្បាប់ចម្លងផ្ទាល់ខ្លួនរបស់អ្នក៖ កិច្ចព្រមព្រៀង សំបុត្រ បញ្ជីពាក្យសម្ងាត់របស់អ្នក",
        "v1_who": "អ្នកណាអាចបើកវា", "v1_who_v": "អ្នក ដោយ passkey ណាមួយរបស់អ្នក",
        "v1_we": "អ្វីដែលយើងរក្សាទុក", "v1_we_v": "ច្បាប់ចម្លងដែលបានចាក់សោ ទំហំ និងថ្ងៃ។ មិនដែលជាអ្វីដែលនៅខាងក្នុងទេ។",
        "v1_go": "ចាប់ផ្តើមដោយ passkey របស់អ្នក",
        "v1_fine": "passkey របស់អ្នកត្រូវបានចុចពីរដង ដើម្បីពិនិត្យថាឧបករណ៍នេះអាចចាក់សោឯកសារបាន។ គ្មានអ្វីត្រូវបានរក្សាទុកនៅឡើយទេ។",
        "v2_h": "បន្ថែមទូរសព្ទមួយទៀតរបស់អ្នកផងដែរ",
        "v2_l": "passkey ណាដែលអ្នកបន្ថែមនៅទីនេះ បើកគ្រប់ឯកសារដែលអ្នកចាក់សោ។ passkey ទីពីរ នៅលើទូរសព្ទមួយទៀត មានន័យថាទូរសព្ទមួយមិនដែលជាផ្លូវតែមួយគត់ទេ។",
        "v2_ok": "passkey នេះរួចរាល់៖ iPhone, iCloud Keychain",
        "v2_go": "បន្ថែម passkey មួយទៀត", "v2_skip": "មិនមែនពេលនេះ",
        "v2_fine": "នៅលើទូរសព្ទមួយទៀត បើកទំព័រនេះ ហើយចុចនៅទីនោះ។ អ្នកអាចបន្ថែមមួយនៅពេលក្រោយ ពី ឯកសារដែលអ្នកបានចាក់សោ។",
        "v3_h": "លេខកូដដែលមានតែអ្នកទេរក្សាទុក",
        "v3_l": "ពាក្យទាំងដប់ពីរនេះបើកឯកសារដែលអ្នកបានចាក់សោ ប្រសិនបើអ្នកលែងមាន passkey ណាមួយរបស់អ្នក។ សរសេរវាទុក ឬបោះពុម្ពវា។ យើងមិនដែលឃើញវាទេ ហើយយើងមិនអាចបង្ហាញវាម្តងទៀតបានទេ។",
        "v3_once": "ប្រសិនបើអ្នកគ្មាន passkey ណាមួយរបស់អ្នក និងគ្មានលេខកូដនេះ គ្មាននរណាម្នាក់អាចបើកឯកសារដែលអ្នកបានចាក់សោបានទេ រួមទាំងយើងផង។ រក្សាច្បាប់ចម្លងផ្ទាល់ខ្លួនរបស់អ្វីដែលអ្នកមិនអាចខ្វះបានផងដែរ។",
        "v3_print": "បោះពុម្ពលេខកូដ", "v3_done": "ខ្ញុំបានរក្សាលេខកូដហើយ", "v3_skip": "រំលងលេខកូដ",
        "v3_fine": "លេខកូដត្រូវបានបង្កើតនៅលើឧបករណ៍នេះ ហើយនៅលើវា រហូតដល់អ្នកបិទទំព័រនេះ។",
        "v4_h": "ឯកសារដែលអ្នកបានចាក់សោ",
        "v4_l": "ឯកសារដែលអ្នកបានចាក់សោដោយ passkey របស់អ្នក។ មានតែអ្នកទេដែលអាចបើកវាបាន។",
        "rows": (("doc", "កិច្ចព្រមព្រៀង · 4 KB", "ចាក់សោ ៦ ធ្នូ ២០២៦"), ("key", "ការបម្រុងទុកអាថ៌កំបាំងរបស់អ្នក · 16 KB", "ចាក់សោ ២ ធ្នូ ២០២៦"),
                 ("pic", "រូបភាព · 2.0 MB", "ចាក់សោ ២៨ វិច្ឆិកា ២០២៦")),
        "open": "បើក", "rm": "ដកចេញ",
        "lock": "ចាក់សោឯកសារ", "backup": "បម្រុងទុកអាថ៌កំបាំងរបស់អ្នក",
        "paid_h": "បង់ពីសមតុល្យរបស់អ្នក", "paid_p": "ការរក្សាច្បាប់ចម្លងដែលបានចាក់សោមានតម្លៃ $0.003 ក្នុងមួយ GB ក្នុងមួយថ្ងៃ ពីសមតុល្យរបស់អ្នកនៅ billing.thonly.com។",
        "paid_b": "សមតុល្យរបស់អ្នក", "pk_h": "passkey ដែលបើកឯកសារទាំងនេះ", "pk_v": "iPhone · ទូរសព្ទ Android",
        "pk_b": "បន្ថែម ឬដក passkey",
        "v4_size": "ទំហំត្រូវបានបង្គត់ឡើងមុនពេលចាក់សោ ដូច្នេះទំហំប្រាប់តិចតួចអំពីអ្វីដែលនៅខាងក្នុង។",
        "v5_h": "បានចាក់សោ", "v5_l": "agreement-dara.bagreement ត្រូវបានចាក់សោ និងរក្សាទុក។ មានតែ passkey របស់អ្នកទេដែលបើកវាបាន។",
        "v5_kv": (("ប្រភេទ", "កិច្ចព្រមព្រៀង"), ("ទំហំ បង្គត់ឡើង", "4 KB"), ("ស្នាមម្រាមដៃនៃច្បាប់ចម្លងដែលបានចាក់សោ", "a3f9 c2e1 07bd 5a90")),
        "v5_b": "ឯកសារដែលអ្នកបានចាក់សោ", "v5_fine": "ឯកសារនៅលើឧបករណ៍នេះមិនផ្លាស់ប្តូរទេ។ រក្សាទុក ឬលុបវាតាមចិត្ត។",
        "v6_h": "បានបើកនៅលើឧបករណ៍នេះ",
        "v6_l": "passkey របស់អ្នកបានបើកវានៅទីនេះ។ វាមិនដែលត្រូវបានបើកនៅកន្លែងផ្សេងទេ ហើយគ្មានអ្វីត្រូវបានផ្ញើទេ។",
        "v6_save": "រក្សាទុកទៅឧបករណ៍នេះ", "v6_close": "បិទវា",
        "v6_fine": "ការបិទទំព័រនេះ សម្អាតច្បាប់ចម្លងដែលបានបើកចេញពីទំព័រនេះ។",
        "v7_h": "ឧបករណ៍នេះមិនអាចចាក់សោឯកសារបានទេ",
        "v7_l": "passkey របស់វាមិនបានផ្តល់អ្វីដែលការចាក់សោត្រូវការទេ ដូច្នេះគ្មានអ្វីត្រូវបានរក្សាទុកសម្រាប់វាទេ។ ឯកសាររបស់អ្នកមិនត្រូវបានរក្សាទុកជាទម្រង់អាចអានបានជំនួសវិញទេ។",
        "v7_a": "នៅលើ iPhone", "v7_ap": "ការចាក់សោត្រូវការ iOS 18 ឬក្រោយ។ ធ្វើបច្ចុប្បន្នភាពនៅក្នុង ការកំណត់ ហើយសាកល្បងម្តងទៀត។",
        "v7_b": "នៅលើកុំព្យូទ័រ ដោយ passkey នៅលើទូរសព្ទរបស់អ្នក", "v7_bp": "passkey ដែលប្រើតាមរយៈកូដ QR របស់ទូរសព្ទអ្នក មិនអាចចាក់សោនៅទីនេះបានទេ។ សូមប្រើ passkey ដែលរក្សាទុកនៅលើកុំព្យូទ័រនេះ។",
        "v7_c": "នៅក្នុងបញ្ជី passkey របស់កម្មវិធីផ្សេង", "v7_cp": "កម្មវិធី passkey មួយចំនួនមិនទាន់អាចចាក់សោបានទេ។ passkey នៅក្នុង iCloud Keychain ឬ Google Password Manager អាច។",
        "v7_go": "សាកល្បង passkey ផ្សេង",
        "v8_h": "បម្រុងទុកអាថ៌កំបាំងរបស់អ្នក",
        "v8_l": "ជ្រើសរើសឯកសារអាថ៌កំបាំងផ្ទាល់ខ្លួនរបស់អ្នក ដូចជាការនាំចេញពីកម្មវិធីគ្រប់គ្រងពាក្យសម្ងាត់ ឬបញ្ជីសោ។ វាត្រូវបានចាក់សោនៅទីនេះ នៅលើឧបករណ៍នេះ ហើយរក្សាទុក។",
        "v8_file": "passwords-export.csv · 14 KB",
        "v8_rule": "វាបើកតែនៅពេលអ្នកចុច passkey របស់អ្នកប៉ុណ្ណោះ។ មិនដែលតាមកាលវិភាគ មិនដែលដោយស្គ្រីប មិនដែលដោយភ្នាក់ងារ។",
        "v8_also": "រក្សាច្បាប់ចម្លងមួយនៅកន្លែងផ្សេងផងដែរ។",
        "v8_go": "ចាក់សោ ហើយរក្សាទុកវា",
        "v9_h": "ការបម្រុងទុកអាថ៌កំបាំងរបស់អ្នក",
        "v9_l": "ចុច passkey ណាមួយរបស់អ្នក ដើម្បីបើកវានៅលើឧបករណ៍នេះ។",
        "v9_kv": (("ចាក់សោ", "២ ធ្នូ ២០២៦"), ("ទំហំ បង្គត់ឡើង", "16 KB")),
        "v9_go": "បើកដោយ passkey របស់អ្នក",
        "v9_fine": "ពេលបើកនៅទីនេះ វាត្រូវបានរក្សាទុកនៅកន្លែងដែលអ្នកជ្រើសរើស។ ការនាំចូលរបស់កម្មវិធីគ្រប់គ្រងពាក្យសម្ងាត់របស់អ្នកធ្វើនៅសល់។",
        "v10_h": "រក្សាកិច្ចព្រមព្រៀងនេះឱ្យចាក់សោ",
        "v10_l": "agreement.333.eco បានប្រគល់ច្បាប់ចម្លងនេះទៅទំព័រនេះ។ វាមិនទាន់ចេញពីឧបករណ៍នេះទេ។",
        "v10_file": "agreement-dara.bagreement · 3 KB",
        "v10_go": "ចាក់សោ ហើយរក្សាទុកវា", "v10_no": "កុំរក្សាទុកវា",
        "v10_fine": "អ្នកទាំងពីរបានចុចលើអត្ថបទដដែល។ ការចាក់សោច្បាប់ចម្លងរបស់អ្នក រក្សាវានៅកន្លែងដែលមានតែអ្នកទេអាចបើកបាន។",
        "v11_h": "ដក passkey នេះចេញ?",
        "v11_l": "ទូរសព្ទ Android នឹងលែងបើកឯកសារដែលអ្នកបានចាក់សោទៀតហើយ។ ឯកសាររបស់អ្នកនៅដដែល ហើយ passkey ផ្សេងទៀតរបស់អ្នកនៅតែបើកវាបាន។",
        "v11_keep": "ទុកវា", "v11_rm": "ដក passkey ចេញ",
        "v12_h": "ឯកសារដែលអ្នកបានចាក់សោ៖ ស្ថានភាពពីរផ្សេងទៀត",
        "v12_a": "មុនពេលអ្នកចុច", "v12_ap": "ចុច passkey របស់អ្នក ដើម្បីមើលឯកសារដែលអ្នកបានចាក់សោ។ ការចុចគឺជារបៀបដែលទំព័រនេះដឹងថាជាអ្នក។", "v12_ab": "បើកដោយ passkey របស់អ្នក",
        "v12_b": "មិនទាន់ភ្ជាប់សមតុល្យ", "v12_bp": "ការរក្សាច្បាប់ចម្លងដែលបានចាក់សោ ត្រូវការសមតុល្យដែលបានភ្ជាប់នៅ billing.thonly.com។", "v12_bb": "ភ្ជាប់សមតុល្យរបស់អ្នក",
    },
}
DT = {l: dict(COPIED[l], **NEW[l]) for l in ("en", "km")}

LOCK = ('<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><rect x="3" y="3" width="38" height="38" rx="10" fill="var(--wash)"/>'
        '<rect x="12" y="20" width="20" height="15" rx="3" fill="none" stroke="var(--accent)" stroke-width="2.4"/>'
        '<path d="M16 20v-4a6 6 0 0 1 12 0v4" fill="none" stroke="var(--accent)" stroke-width="2.4"/><circle cx="22" cy="27.5" r="2" fill="var(--accent)"/></svg>')
PHONE = ('<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><rect x="13" y="4" width="18" height="36" rx="4" fill="var(--surface-2)" stroke="var(--line-strong)" stroke-width="2"/>'
         '<rect x="17" y="9" width="10" height="22" rx="1.5" fill="var(--wash)"/><circle cx="22" cy="35" r="1.6" fill="var(--ink-faint)"/></svg>')


def _spot(kind):
    s = ['<svg width="40" height="40" viewBox="0 0 44 44" aria-hidden="true" style="flex:none">']
    if kind == "doc":
        s += ['<rect x="10" y="5" width="24" height="34" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<path d="M15 15h14M15 21h14M15 27h9" stroke="var(--ink-faint)" stroke-width="2" stroke-linecap="round"/>']
    elif kind == "key":
        s += ['<rect x="3" y="3" width="38" height="38" rx="8" fill="var(--wash)"/>',
              '<circle cx="16" cy="22" r="6" fill="none" stroke="var(--accent)" stroke-width="2.4"/>',
              '<path d="M22 22h14M32 22v5M36 22v4" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/>']
    else:
        s += ['<rect x="3" y="3" width="38" height="38" rx="8" fill="var(--surface-2)"/>',
              '<circle cx="30" cy="14" r="4" fill="var(--accent)"/><path d="M6 36l11-13 8 9 5-5 8 9z" fill="var(--ink-faint)"/>']
    s.append('</svg>')
    return "".join(s)


def _kv(rows):
    return '<dl class="ag-kv">%s</dl>' % "".join("<dt>%s</dt><dd>%s</dd>" % (k, v) for k, v in rows)


def _head(d, h, lede, art=LOCK):
    return ('<div style="margin:6px 0 4px">%s</div><h1 class="ag-h1">%s</h1><p class="lede">%s</p>' % (art, h, lede))


def _btn(text, ghost=False, key=False):
    return AG.btn(text, ghost=ghost, key=key)


def _file(name):
    return '<div class="card ag-file">%s<div><div class="t mono">%s</div></div></div>' % (_spot("doc"), name)


def V1(t, d):
    return (_head(d, d["v1_h"], d["v1_l"]) + '<div class="card">%s</div>' % _kv([(d["v1_what"], d["v1_what_v"]), (d["v1_who"], d["v1_who_v"]), (d["v1_we"], d["v1_we_v"])])
            + _btn(d["v1_go"], key=True) + _btn(d["new"], ghost=True) + AG.fine(d["v1_fine"]))


def V2(t, d):
    return (_head(d, d["v2_h"], d["v2_l"], PHONE) + '<p class="card ag-ok">%s</p>' % d["v2_ok"]
            + _btn(d["v2_go"], key=True) + _btn(d["v2_skip"], ghost=True) + AG.fine(d["v2_fine"]))


def V3(t, d):
    words = "".join('<span class="mono" style="display:inline-block;min-width:30%%;padding:6px 0">%d. %s</span>' % (i + 1, w) for i, w in enumerate(CODE))
    return (_head(d, d["v3_h"], d["v3_l"]) + '<div class="card" style="display:flex;flex-wrap:wrap;column-gap:4%%">%s</div>' % words
            + '<p class="card ag-note">%s</p>' % d["v3_once"]
            + _btn(d["v3_print"], ghost=True) + _btn(d["v3_done"]) + '<p class="fine"><span class="link">%s</span></p>' % d["v3_skip"] + AG.fine(d["v3_fine"]))


def _list(d):
    rows = "".join('<div class="ag-file" style="padding:10px 0;%s">%s<div style="flex:1;min-width:0"><div class="t">%s</div>'
                   '<div class="s">%s</div></div><div style="display:flex;flex-direction:column;gap:6px">%s%s</div></div>'
                   % ("border-top:1px solid var(--line)" if i else "", _spot(k), a, b, AG.btn(d["open"]).replace('class="btn"', 'class="btn" style="margin:0;padding:6px 14px;font-size:14px"'),
                      AG.btn(d["rm"], ghost=True).replace('class="btn ghost"', 'class="btn ghost" style="margin:0;padding:6px 14px;font-size:14px"'))
                   for i, (k, a, b) in enumerate(d["rows"]))
    return '<div class="card" style="padding:4px 16px">%s</div>' % rows


def V4(t, d):
    return ('<h1 class="ag-h1">%s</h1><p class="lede">%s</p>' % (d["v4_h"], d["v4_l"]) + _list(d) + AG.fine(d["v4_size"])
            + _btn(d["lock"], key=True) + _btn(d["backup"], ghost=True)
            + '<div class="card"><h2 class="ag-h2" style="font-size:16px;margin:0 0 6px">%s</h2><p>%s</p>%s</div>' % (d["pk_h"], d["pk_v"], _btn(d["pk_b"], ghost=True))
            + '<div class="card"><h2 class="ag-h2" style="font-size:16px;margin:0 0 6px">%s</h2><p>%s</p>%s</div>' % (d["paid_h"], d["paid_p"], _btn(d["paid_b"], ghost=True)))


def V5(t, d):
    return (_head(d, d["v5_h"], d["v5_l"]) + '<div class="card">%s</div>' % _kv(d["v5_kv"]) + _btn(d["v5_b"]) + AG.fine(d["v5_fine"]))


def V6(t, d):
    return (_head(d, d["v6_h"], d["v6_l"]) + _file("agreement-dara.bagreement · 3 KB")
            + _btn(d["v6_save"]) + _btn(d["v6_close"], ghost=True) + AG.fine(d["v6_fine"]))


def V7(t, d):
    def state(cap, p):
        return '<div class="card"><b>%s</b><p style="margin:6px 0 0">%s</p></div>' % (cap, p)
    return (_head(d, d["v7_h"], d["v7_l"], PHONE) + state(d["v7_a"], d["v7_ap"]) + state(d["v7_b"], d["v7_bp"]) + state(d["v7_c"], d["v7_cp"])
            + _btn(d["v7_go"], key=True))


def V8(t, d):
    return (_head(d, d["v8_h"], d["v8_l"]) + '<div class="card ag-file">%s<div class="t mono">%s</div></div>' % (_spot("key"), d["v8_file"])
            + '<p class="card ag-note">%s</p>' % d["v8_rule"] + '<p class="lede">%s</p>' % d["v8_also"] + _btn(d["v8_go"], key=True))


def V9(t, d):
    return (_head(d, d["v9_h"], d["v9_l"]) + '<div class="card">%s</div>' % _kv(d["v9_kv"]) + _btn(d["v9_go"], key=True) + AG.fine(d["v9_fine"]))


def V10(t, d):
    return (_head(d, d["v10_h"], d["v10_l"]) + _file(d["v10_file"]) + _btn(d["v10_go"], key=True) + _btn(d["v10_no"], ghost=True) + AG.fine(d["v10_fine"]))


def V11(t, d):
    return ('<div style="opacity:.35;pointer-events:none">' + V4(t, d) + '</div>'
            + '<div class="card" style="position:absolute;left:20px;right:20px;top:240px;box-shadow:0 12px 40px rgba(0,0,0,.18)"><h2 class="ag-h2" style="margin:0 0 6px">%s</h2>'
            '<p>%s</p><div style="display:flex;gap:10px">%s%s</div></div>' % (d["v11_h"], d["v11_l"], _btn(d["v11_keep"], ghost=True), _btn(d["v11_rm"])))


def V12(t, d):
    def state(cap, p, b):
        return ('<div class="kcap" style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint);margin:14px 0 6px">%s</div>'
                '<div class="card"><p style="margin:0 0 8px">%s</p>%s</div>' % (cap, p, _btn(b, ghost=True)))
    return '<h1 class="ag-h1">%s</h1>' % d["v12_h"] + state(d["v12_a"], d["v12_ap"], d["v12_ab"]) + state(d["v12_b"], d["v12_bp"], d["v12_bb"])


SCREENS = [  # (id, page, title, render(t, d))
    ("V1", "vault", "Lock your files with your passkey (first visit, /vault)", V1),
    ("V2", "vault", "Set up: add your other phone too (second passkey)", V2),
    ("V3", "vault", "Set up: a code only you keep (optional, printed)", V3),
    ("V4", "vault", "Your locked files", V4),
    ("V5", "vault", "A file locked", V5),
    ("V6", "vault", "A file opened on this device", V6),
    ("V7", "vault", "This device can't lock a file (F2: nothing kept)", V7),
    ("V8", "vault", "Back up your secrets (/vault/backup, for anyone)", V8),
    ("V9", "vault", "Your secrets backup, opened on a new device", V9),
    ("V10", "vault", "An agreement copy handed over by agreement.333.eco", V10),
    ("V11", "vault", "Remove a passkey", V11),
    ("V12", "vault", "Your locked files: before the press · no balance (founder 2026-12-10: the press is the log-in)", V12),
]
IDS = {s[0] for s in SCREENS}
DARK = ("V4",)
PAGE = {"id": "vault", "name": "B-Vault · files locked with your passkey · sign.333.eco (A796 M1)"}

BARRED = [
    (r"\bsign[\s-]?in\b", "Log in authenticates; 'sign in' is barred (Default 10)"),
    (r"\bsecur(e|ity)\b|\bsafe(ty|ly)?\b|unbreakable|\bguarantee", "the copy never vouches: no secure, safe, unbreakable or guaranteed"),
    (r"ធនាគារ|\bbanks?\b|\bdeposits?\b|\binterest\b|\bsavings\b|\byield\b|\bfree\b|ឥតគិតថ្លៃ", "no regulated word, never 'free'"),
    (r"\bcount ?down\b|\bexpires?\b|\bremaining\b|\bdays? left\b|\bbefore it.s too late\b|don.t risk|\bremind", "never a countdown or a nudge"),
    (r"storage\.333\.eco/", "a storage address is never shown (Default 23)"),
    (r"\bencrypt|\bPRF\b|\bkey pair\b|\bseal(ed|s)?\b|\bcipher", "lay words: lock and open"),
]
LOSS = r"nobody can open your locked files|គ្មាននរណាម្នាក់អាចបើកឯកសារ"


def _text(h):
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


def check(sid, h):
    txt = _text(h)
    for pat, why in BARRED:
        m = re.search(pat, txt, re.I)
        if m:
            raise AssertionError("%s: %s (%r)" % (sid, why, m.group(0)))
    n = len(re.findall(LOSS, txt))
    assert n == (1 if sid == "V3" else 0), "%s: the loss is said ONCE, on V3 only (found %d)" % (sid, n)
    if sid == "V7":
        assert re.search(r"nothing is kept|not stored readable|គ្មានអ្វីត្រូវបានរក្សាទុក", txt), "V7: says plainly that nothing is kept (F2)"
        assert not re.search(r"store it readable|keep it unlocked|without locking", txt, re.I), "V7: never a readable fallback (F2)"
    if sid == "V8":
        assert re.search(r"[Nn]ever by an agent|មិនដែលដោយភ្នាក់ងារ", txt), "V8: the backup never opens for an agent"


def selftest():
    good = V4(None, DT["en"])
    check("V4", good)
    plants = ["Sign in to see your files", "Your files are secure", "Military-grade, unbreakable", "It's free", "Expires in 3 days",
              "Encrypted end to end", "storage.333.eco/f/abc", "Deposit your files"]
    for p in plants:
        try:
            check("VX", good.replace(DT["en"]["v4_l"], p))
        except AssertionError:
            continue
        raise AssertionError("selftest: check() let through %r" % p)
    try:  # the loss said twice
        check("V3", V3(None, DT["en"]) + DT["en"]["v3_once"])
    except AssertionError:
        pass
    else:
        raise AssertionError("selftest: the loss said twice passed")
    try:  # a readable fallback on V7
        check("V7", V7(None, DT["en"]) + "Or store it readable instead.")
    except AssertionError:
        return True
    raise AssertionError("selftest: a readable fallback on V7 passed")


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
%s<div class="app" style="position:relative">
%s%s
<div class="grow"></div>
%s
</div>
</body>
</html>
""" % (lang, lang, " dark" if dark else "", sid, AG.CSS_V, '<div class="band">%s</div>' % t["band"] if t["band"] else "", sm(head), sm(body), sm(foot)))
