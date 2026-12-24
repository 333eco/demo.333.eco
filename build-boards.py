#!/usr/bin/env python3
"""Generate the 333.eco artboards (the B-Registry, Log in with HeartBank®, Sign with HeartBank®, origin, explorer) and canvas.json.

    python3 build-boards.py && python3 build-index.py && python3 build-wall.py

The spec is private (it carries the threat model); these drawings follow it.
The brand layer, vendored under brand/ and guarded by scripts/check-brand.mjs: the emblem and the neutrals are READ
from it (brand.py), never typed here. This surface's own values are the ONE marked block in CSS below.

Copy rules this file must keep:
  - "Log in" authenticates, "Sign" attests. ⛔ "sign in" never appears, in either language.
  - ⛔ never "notary"; ⛔ no score, grade, badge or "unverified" state; a fact is stated once, never animated.
  - a record shows who SIGNED, never who imagined; the source is IPTC's own label.
The Khmer is OURS and UNREVIEWED; every Khmer board says so in its top band.
"""
import io, json, os, re
from brand import EMBLEM, tok, motion
import registry_boards as R
import developers_boards as DV
import blink_boards as BL
import kept_boards as KP
import give_boards as GV
import marks_boards as MK
import legal_boards as LG
import poh_boards as PH
import bmail_thanks_boards as BT
import minors_boards as Y
import kinship_boards as N
import forest_boards as F
import agreement_boards as AG
import bskill_boards as BS
import vault_boards as VB
import news_boards as NW
import library_boards as LIB
import reader_boards as RD

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 390, 844

CSS = """
:root{
  --bg:@L_BG@; --surface:@L_SURFACE@; --surface-2:@L_SURFACE_2@; --line:@L_LINE@; --line-strong:@L_LINE_STRONG@;
  --ink:@L_INK@; --ink-dim:@L_INK_DIM@; --ink-faint:@L_INK_FAINT@;
  /* ── this surface's own (333.eco's identity screens): the accent 333.eco already wears, the brand layer's sapphire gem ── */
  --accent:@SAPPHIRE@; --accent-ink:#ffffff;
  --wash:color-mix(in oklab,var(--accent) 9%,transparent); --edge:color-mix(in oklab,var(--accent) 30%,transparent);
  /* ─────────────────────────────────────────────────────────────────────────────────────────────────────── */
  --font-text:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif; --font-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  --font-khmer:"Noto Sans Khmer","Khmer Sangam MN",sans-serif; --r:16px; --r-pill:999px;
}
.dark{
  --bg:@D_BG@; --surface:@D_SURFACE@; --surface-2:@D_SURFACE_2@; --line:@D_LINE@; --line-strong:@D_LINE_STRONG@;
  --ink:@D_INK@; --ink-dim:@D_INK_DIM@; --ink-faint:@D_INK_FAINT@;
  --accent:color-mix(in oklab,@SAPPHIRE@ 55%,#ffffff); --accent-ink:@D_BG@;
}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg)}
body{width:390px;min-height:844px;color:var(--ink);font:15px/1.5 var(--font-text);-webkit-font-smoothing:antialiased}
.km body,body.km{font-family:var(--font-khmer),var(--font-text);line-height:1.7}
.band{background:var(--surface-2);color:var(--ink-dim);font-size:11px;padding:6px 20px;text-align:center}
.app{padding:0 20px 28px;min-height:820px;display:flex;flex-direction:column}
header{display:flex;align-items:center;justify-content:space-between;padding:18px 0 10px}
.wordmark{font-weight:600;font-size:1.15rem;white-space:nowrap;letter-spacing:-.01em;
  --emblem-cap:.68em;--emblem-size:calc(var(--emblem-cap)*1.1);--emblem-box:calc(var(--emblem-size)/.7534)}
.wordmark svg{width:var(--emblem-box);height:var(--emblem-box);color:var(--accent);vertical-align:baseline;
  margin-top:calc(var(--emblem-box)*-.09312);margin-bottom:calc(var(--emblem-box)*-.15333);
  margin-left:calc(var(--emblem-box)*-.15343 + 1px);margin-right:calc(var(--emblem-box)*-.09312 - 1px)}
.wordmark sup{font-size:.55em;font-weight:500;vertical-align:.62em;margin-left:.06em;line-height:0}
.seg{display:inline-flex;border:1px solid var(--line-strong);border-radius:var(--r-pill);padding:2px;font-size:12px}
.seg span{padding:3px 10px;border-radius:var(--r-pill);color:var(--ink-dim)}
.seg span.on{background:var(--ink);color:var(--bg)}
.from{display:flex;align-items:center;gap:10px;margin:14px 0 6px;color:var(--ink-dim);font-size:13px}
.from .site{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:var(--r-pill);
  padding:4px 12px 4px 4px;color:var(--ink);font-weight:500}
.from .site i{width:22px;height:22px;border-radius:50%;background:var(--surface-2);display:grid;place-items:center;
  font:600 10px var(--font-mono);font-style:normal;color:var(--ink-dim)}
h1{font-size:26px;line-height:1.2;margin:14px 0 6px;letter-spacing:-.015em}
.lede{color:var(--ink-dim);margin:0 0 18px}
.card{border:1px solid var(--line);border-radius:var(--r);background:var(--surface);padding:16px;margin:0 0 12px}
.card h2{font-size:14px;margin:0 0 6px}
.card p{margin:0;color:var(--ink-dim);font-size:14px}
.spot{display:block;margin:0 0 10px}
.row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.row:first-of-type{border-top:0}
.row .t{font-size:14px}.row .s{font-size:12.5px;color:var(--ink-dim)}
.tog{width:44px;height:26px;border-radius:13px;background:var(--line-strong);position:relative;flex:none}
.tog::after{content:"";position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff}
.tog.on{background:var(--accent)}.tog.on::after{left:21px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.chip{border:1px solid var(--line-strong);border-radius:var(--r-pill);padding:6px 12px;font-size:13px;color:var(--ink-dim)}
.chip.on{border-color:var(--accent);background:var(--wash);color:var(--ink);font-weight:500}
.btn{display:block;width:100%;border:0;border-radius:14px;padding:15px;font:600 16px var(--font-text);text-align:center;
  background:var(--accent);color:var(--accent-ink);margin:8px 0 0}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line-strong)}
.btn svg{vertical-align:-3px;margin-right:6px}
.fine{color:var(--ink-dim);font-size:12.5px;margin:14px 0 0}
.grow{flex:1}
.thumb{display:flex;gap:14px;align-items:center}
.thumb svg{flex:none;border-radius:10px;border:1px solid var(--line)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:13.5px;margin-top:10px}
.kv dt{color:var(--ink-dim)}.kv dd{margin:0}
.mono{font-family:var(--font-mono);font-size:12.5px}
.field{border:1px solid var(--line-strong);border-radius:12px;padding:12px 14px;background:var(--bg);font-size:15px;margin-top:8px}
.field.area{min-height:96px;color:var(--ink-dim);font-size:14px}
.check{display:flex;gap:10px;align-items:flex-start;font-size:14px;margin-top:12px}
.check b{flex:none;width:20px;height:20px;border-radius:6px;border:1.5px solid var(--accent);background:var(--accent);
  color:var(--accent-ink);display:grid;place-items:center;font-size:12px}
.note{border-left:3px solid var(--accent);background:var(--wash);border-radius:0 12px 12px 0;padding:12px 14px;font-size:14px;margin:0 0 12px}
.more{margin:12px 0 0;color:var(--accent);font-weight:600;font-size:14px}
.scrim{position:absolute;inset:0;background:color-mix(in oklab,var(--ink) 38%,transparent)}
.app{position:relative}
.sheet{position:absolute;left:0;right:0;top:96px;padding:10px 20px 28px;background:var(--bg);border-radius:22px 22px 0 0;
  box-shadow:0 -8px 30px rgba(0,0,0,.18)}
.grab{width:40px;height:5px;border-radius:3px;background:var(--line-strong);margin:0 auto 6px}
.sh{font-size:13px;letter-spacing:.02em;color:var(--ink-dim);margin:16px 0 6px;text-transform:uppercase}
.km .sh{text-transform:none;letter-spacing:0}
.ticks,.dots{list-style:none;margin:0;padding:0}
.ticks li,.dots li{display:flex;gap:10px;align-items:flex-start;padding:6px 0;font-size:14px}
.ticks svg{flex:none;margin-top:2px}
.dots i{flex:none;width:6px;height:6px;border-radius:50%;background:var(--ink-faint);margin:9px 6px 0}
.pill{flex:none;font-size:12px;border:1px solid var(--line-strong);border-radius:999px;padding:3px 10px;color:var(--ink-dim)}
.pill.on{border-color:var(--accent);color:var(--accent);font-weight:600}
.hr{display:flex;align-items:center;gap:8px}
.prod{font-size:12px;font-weight:600;color:var(--accent);border:1px solid var(--edge);border-radius:999px;padding:2px 8px;vertical-align:3px;margin-left:4px}
.sharebtn{display:grid;place-items:center;width:32px;height:32px;border:1px solid var(--line-strong);border-radius:50%;color:var(--ink)}
.lim{font-size:12.5px;color:var(--ink-faint);margin-top:4px}
.radio{display:flex;align-items:center;gap:10px;padding:8px 0;font-size:14px;border-top:1px solid var(--line)}
.radio:first-of-type{border-top:0}
.radio i{flex:none;width:18px;height:18px;border-radius:50%;border:2px solid var(--line-strong)}
.radio.on i{border:6px solid var(--accent)}
.tabs{display:flex;gap:4px;overflow:hidden;border-bottom:1px solid var(--line);margin:8px -20px 0;padding:0 20px}
.tabs span{font-size:13px;padding:8px 8px;color:var(--ink-dim);white-space:nowrap}
.tabs span.on{color:var(--ink);font-weight:600;box-shadow:inset 0 -2px 0 var(--accent)}
.big{font-size:30px;font-weight:600;letter-spacing:-.02em;margin:2px 0 4px}
.code{background:var(--surface-2);border:1px solid var(--line);border-radius:12px;padding:12px 14px;font:12.5px/1.55 var(--font-mono);white-space:pre;overflow:hidden;margin:0 0 12px}
.sm{font-size:.55em;vertical-align:.6em;line-height:0;margin-left:.04em}
.chain{position:relative;margin:4px 0 8px}
.chain::before{content:"";position:absolute;left:13px;top:14px;bottom:14px;width:2px;background:var(--line-strong)}
.blk{position:relative;display:flex;gap:12px;padding:8px 0}
.cube{flex:none;width:28px;height:28px;border-radius:7px;background:var(--accent);box-shadow:inset 0 0 0 3px color-mix(in oklab,var(--accent) 55%,#fff);margin-top:2px}
.bt{flex:1;border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:10px 12px}
.bt .chips .pill{font-size:11px;padding:2px 8px}
.desk body{width:1280px;min-height:800px}
.desk .app{padding:0 72px 32px;min-height:780px}
.desk h1{font-size:34px}
.cols{display:grid;grid-template-columns:1.35fr 1fr;gap:28px;align-items:start}
.side{display:grid;grid-template-columns:200px 1fr;gap:36px;margin-top:8px}
.nav a{display:block;padding:9px 12px;border-radius:10px;color:var(--ink-dim);font-size:14px}
.nav a.on{background:var(--wash);color:var(--ink);font-weight:600}
.tbl{width:100%;border-collapse:collapse;font-size:14px}
.tbl th{text-align:left;color:var(--ink-dim);font-weight:500;padding:10px 8px;border-bottom:1px solid var(--line)}
.tbl td{padding:12px 8px;border-bottom:1px solid var(--line)}
.tbl tr:last-child td{border-bottom:0}
footer{display:flex;align-items:center;justify-content:space-between;gap:10px;border-top:1px solid var(--line);
  padding-top:14px;margin-top:20px;color:var(--ink-faint);font-size:11.5px}
"""


def brand_css(css):
    for k in ("bg", "surface", "surface-2", "line", "line-strong", "ink", "ink-dim", "ink-faint"):
        for p in ("l", "d"):
            css = css.replace("@%s_%s@" % (p.upper(), k.upper().replace("-", "_")), tok("%s-%s" % (p, k)))
    css = css.replace("@SAPPHIRE@", tok("color-sapphire"))
    assert not re.search(r"@[A-Z_0-9]+@", css), "unfilled brand placeholder"
    return css


def mark():
    return ('<span class="wordmark">Heart<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="%s"/>'
            '</svg>ank<sup>®</sup></span>' % EMBLEM)


def heart(cx, cy, k=1.0, fill="var(--accent)"):
    """The B-Emblem, centred by its measured bbox (brand.json mark.geometry), at .8 of a stock heart's width."""
    return ('<path transform="translate(%s %s) scale(%s) translate(-12.7237 -11.2776)" d="%s" fill="%s"/>'
            % (cx, cy, round(k * .8, 3), EMBLEM, fill))


def person(cx, cy, top, skin, hair, piece, s=1.0):
    """A DRAWN figure (art, never a real or identifiable person): ground circle, shoulders, head, hair, one piece."""
    g = ['<g transform="translate(%s %s) scale(%s)">' % (cx, cy, s),
         '<circle cx="0" cy="0" r="34" fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/>',
         '<path d="M-23 30 C-23 10 -13 4 0 4 C13 4 23 10 23 30 A34 34 0 0 1 -23 30 Z" fill="%s"/>' % top,
         '<circle cx="0" cy="-8" r="13" fill="%s"/>' % skin]
    if piece == "bun":
        g += ['<path d="M-13 -9 C-13 -24 13 -24 13 -9 C8 -16 -8 -16 -13 -9 Z" fill="%s"/>' % hair, '<circle cx="0" cy="-26" r="6" fill="%s"/>' % hair]
    elif piece == "cap":
        g += ['<path d="M-14 -10 C-14 -26 14 -26 14 -10 Z" fill="%s"/>' % top, '<path d="M2 -12 h18 v4 h-18 Z" fill="%s"/>' % top]
    else:  # pigtails
        g += ['<path d="M-13 -8 C-13 -23 13 -23 13 -8 C8 -15 -8 -15 -13 -8 Z" fill="%s"/>' % hair,
              '<circle cx="-16" cy="-6" r="5" fill="%s"/>' % hair, '<circle cx="16" cy="-6" r="5" fill="%s"/>' % hair]
    g.append('</g>')
    return "".join(g)

# ── spot drawings (flat, from the tokens; one per info card) ──────────────────────────────────────────────────────
def spot(kind):
    s = ['<svg class="spot" width="56" height="40" viewBox="0 0 56 40" aria-hidden="true">']
    if kind == "key":       # a passkey: a phone holding a key
        s += ['<rect x="4" y="2" width="22" height="36" rx="4" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<circle cx="15" cy="17" r="5" fill="none" stroke="var(--accent)" stroke-width="2.5"/>',
              '<path d="M18.5 20.5 L24 26 M22 24 L24.5 21.5" stroke="var(--accent)" stroke-width="2.5" stroke-linecap="round"/>',
              '<path d="M32 14 h18 M32 21 h14 M32 28 h16" stroke="var(--line-strong)" stroke-width="2.5" stroke-linecap="round"/>']
    elif kind == "split":   # a pairwise ID: one person, two different keys
        s += ['<circle cx="28" cy="20" r="7" fill="var(--accent)"/>',
              '<path d="M21 20 L8 10 M35 20 L48 10" stroke="var(--line-strong)" stroke-width="2"/>',
              '<rect x="1" y="4" width="13" height="10" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<rect x="42" y="4" width="13" height="10" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<path d="M4 9 h7 M45 9 h7" stroke="var(--ink-faint)" stroke-width="1.6"/>']
    elif kind == "log":     # the public log: a stack of entries
        s += ['<rect x="8" y="4" width="40" height="9" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<rect x="8" y="16" width="40" height="9" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<rect x="8" y="28" width="40" height="9" rx="3" fill="var(--wash)" stroke="var(--accent)"/>',
              heart(15, 32.5, .38)]
    elif kind == "two":     # two devices
        s += ['<rect x="6" y="6" width="16" height="28" rx="3" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<rect x="28" y="10" width="22" height="16" rx="2" fill="var(--surface-2)" stroke="var(--line-strong)"/>',
              '<path d="M25 30 h28" stroke="var(--line-strong)" stroke-width="2.5" stroke-linecap="round"/>',
              heart(14, 20, .45), heart(39, 18, .45)]
    s.append('</svg>')
    return "".join(s)


def sunflower(px=72):
    """A small pixel-art sunflower: the file being signed (drawn, a stand-in for the person's own work)."""
    grid = ["....YYYY....", "..YYYYYYYY..", ".YYYBBBBYYY.", ".YYBBBBBBYY.", "YYBBBBBBBBYY", "YYBBBBBBBBYY",
            ".YYBBBBBBYY.", ".YYYBBBBYYY.", "..YYYYYYYY..", "....GG.LL...", "...LGG.LLL..", "....GG......"]
    col = {"Y": "#f2b632", "B": "#6b3f1d", "G": "#3f7d3a", "L": "#5fa04e"}
    c = px / 12.0
    r = ['<svg width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true" style="background:#fff6df">' % (px, px, px, px)]
    for y, line in enumerate(grid):
        for x, ch in enumerate(line):
            if ch in col:
                r.append('<rect x="%.1f" y="%.1f" width="%.2f" height="%.2f" fill="%s"/>' % (x * c, y * c, c + .2, c + .2, col[ch]))
    r.append('</svg>')
    return "".join(r)


SHARE = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>')
KEY = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="12" r="5" fill="none" '
       'stroke="currentColor" stroke-width="2.4"/><path d="M13 12h9M19 12v4M16 12v3" stroke="currentColor" '
       'stroke-width="2.4" stroke-linecap="round"/></svg>')

# ── the copy ─────────────────────────────────────────────────────────────────────────────────────────────────────
T = {
 "en": {
  "band": "", "lang": ("EN", "ខ្មែរ"), "theme": ("System", "Light", "Dark"),
  "foot": "sign.333.eco · no passwords · only a passkey can sign",
  "from": "Asked by",
  # L1
  "l1_h": "Log in to 333.eco", "l1_lede": "with your HeartBank® passkey.",
  "l1_c1h": "No password to steal", "l1_c1p": "Your phone holds your passkey and unlocks it with its own screen lock. It never leaves the phone.",
  "l1_c2h": "A private ID for each site", "l1_c2p": "333.eco gets an ID made only for it. Other sites can't use it to follow you.",
  "l1_btn": "Log in with passkey", "l1_new": "New here? Make a passkey",
  # L2
  "l2_h": "Make your passkey", "l2_lede": "It takes one tap. We never ask for your name, email or phone number.",
  "l2_c1h": "What happens", "l2_c1p": "Your phone makes a key that only it holds. We keep only the public half, which can check a signature but never make one.",
  "l2_age": "I am 18 or older.", "l2_btn": "Make my passkey",
  # L3
  "l3_h": "Accounts start at 18, for now", "l3_lede": "HeartBank® accounts are for adults while we work out the right way to include younger people.",
  "l3_c1h": "If you're younger", "l3_c1p": "Show this to a parent or guardian. Nothing about you was saved.",
  "l3_btn": "Back to 333.eco",
  # L4
  "l4_h": "333.eco would like to know", "l4_lede": "Share only what you choose. You can change it any time in your account.",
  "l4_r1t": "That you have a HeartBank® passkey", "l4_r1s": "Yes or no. Nothing else about you.",
  "l4_r2t": "Your @handle", "l4_r2s": "Your public name in the registry.",
  "l4_c1h": "Its own ID for you", "l4_c1p": "333.eco can't link this ID to any other site you log in to.",
  "l4_btn": "Continue", "l4_no": "Not now",
  # L5
  "l5_h": "You're logged in", "l5_lede": "333.eco now knows it's you.",
  "l5_c1h": "Add a second passkey", "l5_c1p": "This is your only passkey. Add one on another device so losing this phone can't cost you your account or your signed works.",
  "l5_btn": "Add another device", "l5_no": "Later",
  # L6
  "l6_h": "Your account", "l6_lede": "Everything we hold about you is on this page.",
  "l6_pk": "Passkeys", "l6_pk1": ("iPhone", "Added 25 Oct 2026"), "l6_pk2": ("MacBook", "Added 25 Oct 2026"),
  "l6_st": "Sites you log in to", "l6_st1": ("333.eco", "Shares: has a passkey"), "l6_change": "Change",
  "l6_wk": "Your signed works", "l6_wk1": ("sunflower.png", "Signed 25 Oct 2026"),
  "l6_q": "Who checked a fact about you", "l6_q1": ("333.eco", "Checked: has a passkey · 25 Oct"),
  # S1
  "s_from": "dpixxi", "s1_h": "Sign this file", "s1_lede": "dpixxi asks you to put your name to it.",
  "s1_kvm": "How it was made", "s1_kvmv": "Digital creation", "s1_kvf": "File", "s1_kvt": "Tool", "s1_kvtv": "dpixxi editor",
  "s1_hint": "dpixxi read this from the editor's own history.",
  "s1_rh": "Share it under", "s1_r": ("CC0", "CC BY 4.0", "All rights reserved"),
  "s1_note": "Signing adds a public record: who signed, when, and how it was made. It shows that you signed it, not that you imagined it.",
  "s1_btn": "Sign with passkey", "s1_fine": "Your file stays on your device. Only its fingerprint is sent.",
  # S2
  "s2_h": "Signed", "s2_lede": "A record of this file is now in the public log.",
  "s2_kv": (("Signed by", "a person with a HeartBank® passkey"), ("On", "25 Oct 2026, 2:14 pm"), ("How", "Digital creation"),
            ("Shared under", "CC BY 4.0"), ("Record", "7f3a 91c2 … c21e")),
  "s2_c1h": "Anyone can check it", "s2_c1p": "At origin.333.eco, or with the free verify package. Checking the signature never needs us online.",
  "s2_btn": "Done", "s2_no": "Show my @handle on it",
  "s2_more": "What this record shows ›",
  "s7_h": "What this record shows", "s7_has": "This record carries",
  "s7_has_i": ("A passkey, unlocked by its owner at the moment of signing",
               "The file's fingerprint, which matches only this picture",
               "The time, stamped by independent timestamp authorities and anchored to Bitcoin",
               "Co-signatures from independent witnesses, so the log can't be quietly changed"),
  "s7_not": "What a record can't show", "s7_not_i": ("Who imagined the work", "That this person holds only one account"),
  "s7_today": "What HeartBank® can prove today",
  "s7_today_i": (("A passkey", "Live"), ("A family tree vouched for by relatives", "Being built"),
                 ("Live breath, from a wearable heart", "Planned"), ("A family tree checked by DNA", "Planned")),
  "s7_fine": "Every layer is optional. None is needed to sign.", "s7_btn": "Close",
  # S3
  "s3_h": "Withdraw this record?", "s3_lede": "sunflower.png · signed 25 Oct 2026",
  "s3_c1h": "Nothing is erased", "s3_c1p": "The record stays in the public log, marked “withdrawn by the signer on 25 Oct 2026”. Your @handle comes off it everywhere.",
  "s3_btn": "Withdraw", "s3_no": "Keep it",
  # S4
  "s4_h": "A device lost or stolen?", "s4_lede": "Remove its passkey, and withdraw what it signed after a time you choose.",
  "s4_dev": "Device", "s4_devv": "iPhone", "s4_after": "Withdraw everything it signed after", "s4_afterv": "24 Oct 2026, 6:00 pm",
  "s4_c1h": "What stays", "s4_c1p": "Records signed before that time stay valid. This adds one entry to the public log.",
  "s4_btn": "Remove passkey and withdraw",
  # S5
  "s5_h": "Bring your works back", "s5_lede": "Lost every passkey? Prove you own your @handle, and the works signed under it follow.",
  "s5_field": "@handle", "s5_fieldv": "@thon",
  "s5_c1h": "Works with no @handle", "s5_c1p": "They stay valid and anyone can still check them, but they can't be moved to a new account.",
  "s5_btn": "Prove it with the registry",
  # S6
  "s6_h": "Dispute this record", "s6_lede": "sunflower.png · signed with a HeartBank® passkey · 25 Oct 2026",
  "s6_c1h": "HeartBank® never decides", "s6_c1p": "Your statement is added to the public log beside the record. Anyone checking the file sees both.",
  "s6_field": "What you say", "s6_fieldv": "I drew this in March 2026. My own record of it is 1b9e … 44d0.",
  "s6_btn": "Sign my statement",
 },
 "km": {
  "band": "ភាសាខ្មែរ៖ សេចក្ដីព្រាងរបស់យើង មិនទាន់ពិនិត្យដោយអ្នកនិយាយភាសាកំណើត · Khmer: our draft, not yet reviewed",
  "lang": ("EN", "ខ្មែរ"), "theme": ("ប្រព័ន្ធ", "ភ្លឺ", "ងងឹត"),
  "foot": "sign.333.eco · គ្មានពាក្យសម្ងាត់ · មានតែ passkey ទេដែលអាចចុះហត្ថលេខា",
  "from": "ស្នើដោយ",
  "l1_h": "ចូលទៅ 333.eco", "l1_lede": "ដោយប្រើ passkey HeartBank® របស់អ្នក។",
  "l1_c1h": "គ្មានពាក្យសម្ងាត់ឱ្យគេលួច", "l1_c1p": "ទូរសព្ទរបស់អ្នករក្សា passkey ហើយបើកវាដោយសោអេក្រង់របស់ទូរសព្ទផ្ទាល់។ វាមិនដែលចេញពីទូរសព្ទឡើយ។",
  "l1_c2h": "លេខសម្គាល់ដាច់ដោយឡែកសម្រាប់គេហទំព័រនីមួយៗ", "l1_c2p": "333.eco ទទួលបានលេខសម្គាល់ដែលបង្កើតសម្រាប់វាតែប៉ុណ្ណោះ។ គេហទំព័រផ្សេងមិនអាចប្រើវាដើម្បីតាមដានអ្នកបានទេ។",
  "l1_btn": "ចូលដោយប្រើ passkey", "l1_new": "ទើបមកដំបូង? បង្កើត passkey",
  "l2_h": "បង្កើត passkey របស់អ្នក", "l2_lede": "ចុចតែម្ដង។ យើងមិនសួររកឈ្មោះ អ៊ីមែល ឬលេខទូរសព្ទរបស់អ្នកឡើយ។",
  "l2_c1h": "អ្វីដែលកើតឡើង", "l2_c1p": "ទូរសព្ទរបស់អ្នកបង្កើតកូនសោដែលមានតែវាប៉ុណ្ណោះកាន់។ យើងរក្សាទុកតែពាក់កណ្ដាលសាធារណៈ ដែលអាចពិនិត្យហត្ថលេខាបាន ប៉ុន្តែមិនអាចបង្កើតហត្ថលេខាបានទេ។",
  "l2_age": "ខ្ញុំមានអាយុ ១៨ ឆ្នាំ ឬលើសពីនេះ។", "l2_btn": "បង្កើត passkey របស់ខ្ញុំ",
  "l3_h": "គណនីចាប់ពីអាយុ ១៨ ឆ្នាំ សម្រាប់ពេលនេះ", "l3_lede": "គណនី HeartBank® សម្រាប់មនុស្សពេញវ័យ ខណៈដែលយើងកំពុងរកវិធីត្រឹមត្រូវដើម្បីទទួលយកអ្នកដែលក្មេងជាងនេះ។",
  "l3_c1h": "ប្រសិនបើអ្នកនៅក្មេង", "l3_c1p": "សូមបង្ហាញទំព័រនេះទៅឪពុកម្ដាយ ឬអាណាព្យាបាល។ គ្មានអ្វីអំពីអ្នកត្រូវបានរក្សាទុកទេ។",
  "l3_btn": "ត្រឡប់ទៅ 333.eco",
  "l4_h": "333.eco ចង់ដឹង", "l4_lede": "ចែករំលែកតែអ្វីដែលអ្នកជ្រើសរើស។ អ្នកអាចប្ដូរវាបានគ្រប់ពេលក្នុងគណនីរបស់អ្នក។",
  "l4_r1t": "ថាអ្នកមាន passkey HeartBank®", "l4_r1s": "បាទ/ចាស ឬទេ។ គ្មានអ្វីផ្សេងអំពីអ្នកឡើយ។",
  "l4_r2t": "@handle របស់អ្នក", "l4_r2s": "ឈ្មោះសាធារណៈរបស់អ្នកក្នុងបញ្ជី។",
  "l4_c1h": "លេខសម្គាល់ផ្ទាល់ខ្លួនសម្រាប់អ្នក", "l4_c1p": "333.eco មិនអាចភ្ជាប់លេខសម្គាល់នេះទៅគេហទំព័រផ្សេងទៀតដែលអ្នកចូលបានទេ។",
  "l4_btn": "បន្ត", "l4_no": "មិនមែនឥឡូវទេ",
  "l5_h": "អ្នកបានចូលហើយ", "l5_lede": "ឥឡូវនេះ 333.eco ដឹងថាជាអ្នក។",
  "l5_c1h": "បន្ថែម passkey ទីពីរ", "l5_c1p": "នេះជា passkey តែមួយគត់របស់អ្នក។ បន្ថែមមួយទៀតនៅលើឧបករណ៍ផ្សេង ដើម្បីកុំឱ្យការបាត់ទូរសព្ទនេះធ្វើឱ្យអ្នកបាត់គណនី ឬស្នាដៃដែលអ្នកបានចុះហត្ថលេខា។",
  "l5_btn": "បន្ថែមឧបករណ៍មួយទៀត", "l5_no": "ពេលក្រោយ",
  "l6_h": "គណនីរបស់អ្នក", "l6_lede": "អ្វីៗទាំងអស់ដែលយើងរក្សាទុកអំពីអ្នក មាននៅលើទំព័រនេះ។",
  "l6_pk": "Passkeys", "l6_pk1": ("iPhone", "បានបន្ថែម ២៥ តុលា ២០២៦"), "l6_pk2": ("MacBook", "បានបន្ថែម ២៥ តុលា ២០២៦"),
  "l6_st": "គេហទំព័រដែលអ្នកចូល", "l6_st1": ("333.eco", "ចែករំលែក៖ មាន passkey"), "l6_change": "ប្ដូរ",
  "l6_wk": "ស្នាដៃដែលអ្នកបានចុះហត្ថលេខា", "l6_wk1": ("sunflower.png", "ចុះហត្ថលេខា ២៥ តុលា ២០២៦"),
  "l6_q": "អ្នកដែលបានពិនិត្យការពិតអំពីអ្នក", "l6_q1": ("333.eco", "បានពិនិត្យ៖ មាន passkey · ២៥ តុលា"),
  "s_from": "dpixxi", "s1_h": "ចុះហត្ថលេខាលើឯកសារនេះ", "s1_lede": "dpixxi សុំឱ្យអ្នកដាក់ឈ្មោះរបស់អ្នកលើវា។",
  "s1_kvm": "របៀបដែលវាត្រូវបានបង្កើត", "s1_kvmv": "ការបង្កើតឌីជីថល (Digital creation)", "s1_kvf": "ឯកសារ", "s1_kvt": "ឧបករណ៍", "s1_kvtv": "កម្មវិធីកែ dpixxi",
  "s1_hint": "dpixxi អានព័ត៌មាននេះពីប្រវត្តិរបស់កម្មវិធីកែផ្ទាល់។",
  "s1_rh": "ចែករំលែកក្រោម", "s1_r": ("CC0", "CC BY 4.0", "រក្សាសិទ្ធិគ្រប់យ៉ាង"),
  "s1_note": "ការចុះហត្ថលេខាបន្ថែមកំណត់ត្រាសាធារណៈ៖ អ្នកណាចុះហត្ថលេខា ពេលណា និងរបៀបដែលវាត្រូវបានបង្កើត។ វាបង្ហាញថាអ្នកបានចុះហត្ថលេខា មិនមែនថាអ្នកជាអ្នកគិតវាឡើងទេ។",
  "s1_btn": "ចុះហត្ថលេខាដោយ passkey", "s1_fine": "ឯកសាររបស់អ្នកនៅលើឧបករណ៍របស់អ្នក។ មានតែស្នាមម្រាមដៃឌីជីថលរបស់វាប៉ុណ្ណោះដែលត្រូវបានផ្ញើ។",
  "s2_h": "បានចុះហត្ថលេខា", "s2_lede": "កំណត់ត្រានៃឯកសារនេះ ឥឡូវមាននៅក្នុងបញ្ជីសាធារណៈ។",
  "s2_kv": (("ចុះហត្ថលេខាដោយ", "មនុស្សដែលមាន passkey HeartBank®"), ("នៅ", "២៥ តុលា ២០២៦ ម៉ោង ២:១៤ រសៀល"), ("របៀប", "ការបង្កើតឌីជីថល"),
            ("ចែករំលែកក្រោម", "CC BY 4.0"), ("កំណត់ត្រា", "7f3a 91c2 … c21e")),
  "s2_c1h": "អ្នកណាក៏អាចពិនិត្យវាបាន", "s2_c1p": "នៅ origin.333.eco ឬដោយកញ្ចប់ verify ឥតគិតថ្លៃ។ ការពិនិត្យហត្ថលេខាមិនត្រូវការយើងនៅលើបណ្ដាញទេ។",
  "s2_btn": "រួចរាល់", "s2_no": "បង្ហាញ @handle របស់ខ្ញុំលើវា",
  "s2_more": "អ្វីដែលកំណត់ត្រានេះបង្ហាញ ›",
  "s7_h": "អ្វីដែលកំណត់ត្រានេះបង្ហាញ", "s7_has": "កំណត់ត្រានេះមាន",
  "s7_has_i": ("passkey ដែលម្ចាស់បានបើកនៅពេលចុះហត្ថលេខា",
               "ស្នាមម្រាមដៃឌីជីថលរបស់ឯកសារ ដែលត្រូវគ្នាតែនឹងរូបភាពនេះប៉ុណ្ណោះ",
               "ពេលវេលា ដែលបានបោះត្រាដោយអាជ្ញាធរបោះត្រាពេលវេលាឯករាជ្យ ហើយភ្ជាប់ទៅ Bitcoin",
               "ហត្ថលេខារួមពីសាក្សីឯករាជ្យ ដើម្បីកុំឱ្យបញ្ជីអាចត្រូវបានប្ដូរដោយស្ងាត់ៗ"),
  "s7_not": "អ្វីដែលកំណត់ត្រាមិនអាចបង្ហាញ", "s7_not_i": ("អ្នកណាជាអ្នកគិតស្នាដៃនេះ", "ថាមនុស្សនេះមានគណនីតែមួយប៉ុណ្ណោះ"),
  "s7_today": "អ្វីដែល HeartBank® អាចបង្ហាញភស្តុតាងបាននៅថ្ងៃនេះ",
  "s7_today_i": (("passkey", "ដំណើរការ"), ("មែកធាងគ្រួសារ ដែលសាច់ញាតិធានា", "កំពុងសាងសង់"),
                 ("ដង្ហើមផ្ទាល់ ពីបេះដូងដែលពាក់ជាប់ខ្លួន", "គ្រោងទុក"), ("មែកធាងគ្រួសារ ដែលពិនិត្យដោយ DNA", "គ្រោងទុក")),
  "s7_fine": "ស្រទាប់នីមួយៗជាជម្រើស។ មិនត្រូវការស្រទាប់ណាមួយដើម្បីចុះហត្ថលេខាទេ។", "s7_btn": "បិទ",
  "s3_h": "ដកកំណត់ត្រានេះវិញ?", "s3_lede": "sunflower.png · ចុះហត្ថលេខា ២៥ តុលា ២០២៦",
  "s3_c1h": "គ្មានអ្វីត្រូវបានលុបទេ", "s3_c1p": "កំណត់ត្រានៅតែមានក្នុងបញ្ជីសាធារណៈ ដោយមានសម្គាល់ថា «បានដកវិញដោយអ្នកចុះហត្ថលេខា នៅ ២៥ តុលា ២០២៦»។ @handle របស់អ្នកត្រូវបានដកចេញពីវានៅគ្រប់កន្លែង។",
  "s3_btn": "ដកវិញ", "s3_no": "រក្សាទុក",
  "s4_h": "ឧបករណ៍បាត់ ឬត្រូវគេលួច?", "s4_lede": "ដក passkey របស់វាចេញ ហើយដកវិញនូវអ្វីដែលវាបានចុះហត្ថលេខា បន្ទាប់ពីពេលដែលអ្នកជ្រើស។",
  "s4_dev": "ឧបករណ៍", "s4_devv": "iPhone", "s4_after": "ដកវិញនូវអ្វីៗដែលវាបានចុះហត្ថលេខាបន្ទាប់ពី", "s4_afterv": "២៤ តុលា ២០២៦ ម៉ោង ៦:០០ ល្ងាច",
  "s4_c1h": "អ្វីដែលនៅដដែល", "s4_c1p": "កំណត់ត្រាដែលបានចុះហត្ថលេខាមុនពេលនោះ នៅតែមានសុពលភាព។ សកម្មភាពនេះបន្ថែមធាតុមួយទៅក្នុងបញ្ជីសាធារណៈ។",
  "s4_btn": "ដក passkey និងដកវិញ",
  "s5_h": "នាំស្នាដៃរបស់អ្នកមកវិញ", "s5_lede": "បាត់ passkey ទាំងអស់? បង្ហាញថាអ្នកជាម្ចាស់ @handle របស់អ្នក ហើយស្នាដៃដែលបានចុះហត្ថលេខាក្រោមវានឹងមកតាម។",
  "s5_field": "@handle", "s5_fieldv": "@thon",
  "s5_c1h": "ស្នាដៃដែលគ្មាន @handle", "s5_c1p": "វានៅតែមានសុពលភាព ហើយអ្នកណាក៏នៅតែអាចពិនិត្យបាន ប៉ុន្តែមិនអាចផ្លាស់ទៅគណនីថ្មីបានទេ។",
  "s5_btn": "បង្ហាញភស្តុតាងតាមរយៈបញ្ជី",
  "s6_h": "ជំទាស់នឹងកំណត់ត្រានេះ", "s6_lede": "sunflower.png · ចុះហត្ថលេខាដោយ passkey HeartBank® · ២៥ តុលា ២០២៦",
  "s6_c1h": "HeartBank® មិនដែលសម្រេចទេ", "s6_c1p": "សេចក្ដីថ្លែងរបស់អ្នកត្រូវបានបន្ថែមទៅក្នុងបញ្ជីសាធារណៈ នៅក្បែរកំណត់ត្រា។ អ្នកណាដែលពិនិត្យឯកសារនឹងឃើញទាំងពីរ។",
  "s6_field": "អ្វីដែលអ្នកនិយាយ", "s6_fieldv": "ខ្ញុំគូរវានៅខែមីនា ២០២៦។ កំណត់ត្រារបស់ខ្ញុំគឺ 1b9e … 44d0។",
  "s6_btn": "ចុះហត្ថលេខាលើសេចក្ដីថ្លែងរបស់ខ្ញុំ",
 },
}

# ── the third-party editor drawn in the Sign screens. ⚠️ A REAL business (Kim's): it stays only with her yes;
#    otherwise set a made-up name here and every board follows. ─────────────────────────────────────────────
EDITOR = "dpixxi"
# The app asking a person to LOG IN in the drawings (founder 2026-10-25: "change 'Asked by' 333.eco to Pixel Wild for fun").
# ⚠️ Also a real app (Cheng's): kept by the founder's call; its owner's yes is owed before the link goes beyond the founder.
APP, APP_MONO = "Pixel Wild", "PW"
_APP_KEYS = ("l1_h", "l1_c2p", "l3_btn", "l4_h", "l4_c1p", "l5_lede", "l6_st1", "l6_q1")
for _lang in T:
    for _k in _APP_KEYS:
        _v = T[_lang][_k]
        T[_lang][_k] = tuple(x.replace("333.eco", APP) for x in _v) if isinstance(_v, tuple) else _v.replace("333.eco", APP)
for _lang in T:
    for _k, _v in list(T[_lang].items()):
        if isinstance(_v, str):
            T[_lang][_k] = _v.replace("dpixxi", EDITOR)

O = {
 "en": {
  "o_prod": "B-Origin℠", "o_share": "Share",
  "e_prod": "Explorer", "e_tabs": ("Origin", "Ledger", "Corpus"), "e_foot": "explorer.333.eco · read-only · every check runs in your browser",
  "e6_h": "Corpus", "e6_lede": "Every paper and essay is timestamped the day its text changes, so anyone can check that today's text is the text that was published.",
  "e6_count": "152 documents · all timestamped",
  "e6_rows": (("Decided by No One", "23 Sep 2026", "10.5281/zenodo.22933319", "55bf 6c33 7813"),
              ("Subject-Released Attestation", "7 Sep 2026", "10.5281/zenodo.22735458", "8ede 0637 fec6"),
              ("The Reciters' Protocol", "7 Sep 2026", "10.5281/zenodo.22931221", "f54e c0dd e1ec"),
              ("The Water Cycle", "6 Sep 2026", "10.5281/zenodo.22929365", "1efb ca93 cdb1")),
  "e6_b": ("✓ Bitcoin", "✓ 3 timestamps", "✓ matches the archive"),
  "e6_th": ("Title", "Published", "Fingerprint", "Bitcoin", "Timestamps", "DOI", "Archive"),
  "e7_h": "Decided by No One", "e7_lede": "Defensive publication · 23 Sep 2026 · CC0",
  "e7_kv": (("Fingerprint (SHA-256)", "55bf 6c33 7813 … c75d"), ("Source", "thonly/publications")),
  "e7_legs": "The four legs",
  "e7_l": (("Bitcoin", "OpenTimestamps proof in the repository"), ("Timestamp authorities", "In the weekly manifest: 3 authorities, one EU-qualified"),
           ("Zenodo", "10.5281/zenodo.22933319 · the archived copy matches today's text"), ("Corpus index", "corpus.333.eco serves the same fingerprint")),
  "e7_c1h": "A change is finished only when all four agree", "e7_c1p": "A timestamp proves when this text existed. It never proves that the text is true.",
  "e_search": "Record ID, file fingerprint, or drop a file",
  "e1_h": "Records", "e1_lede": "A public log of what people chose to sign. It only ever grows, and every entry below was checked in your browser just now.",
  "e1_ok": "3 entries, all checked", "e1_okp": "The log's signature, its tree, and each entry's signature were checked in your browser.",
  "e1_list": "Records, newest first", "e1_cols": ("#", "Signed (UTC)", "How it was made", "File fingerprint"),
  # REAL entries of log.333.eco/origin, read 2026-11-07: a drawing on a page about checkable fingerprints never invents one
  "e1_rows": (("2", "4 Nov 2026", "Combined, partly with AI", "9079 e066 bd78 … 5dc1"), ("1", "4 Nov 2026", "Combined, partly with AI", "e97a d0c9 3e29 … b9e6"),
              ("0", "3 Nov 2026", "Combined, partly with AI", "e97a d0c9 3e29 … b9e6")),
  "e1_clocks": "Sealed by outside clocks", "e1_clocksp": "At these sizes the log's state was also timestamped outside our control. Open a record to check its own.",
  "e1_clock_rows": ("3 entries: timestamp authorities · Bitcoin", "1 entry: timestamp authorities"),
  "e1_how": "How to check this yourself ›",
  "e2_h": "Checkpoint #18,190", "e2_lede": "25 Oct 2026, 11:00 pm · 61,511 records",
  "e2_kv": (("Root", "9f3a 77c1 e0d4 … 2b6a"), ("Previous", "#18,189 · 41c7 … 0e19"), ("Consistent with previous", "✓ checked in your browser")),
  "e2_anch": "Anchors",
  "e2_a": (("Timestamp authority 1", "EU-qualified · 11:00:04 pm"), ("Timestamp authority 2", "11:00:05 pm"), ("Timestamp authority 3", "11:00:05 pm"),
           ("Bitcoin", "Block 972,416 · 1:38 am, 26 Oct")),  # ⛔ no witness row until a witness exists (A515)
  "e2_c1h": "Check it yourself", "e2_c1p": "Download the checkpoint and its proofs, then run the free verify package or any OpenTimestamps and RFC 3161 tool. None of it needs us.",
  "e3_h": "Record 7f3a 91c2 … c21e", "e3_lede": "In checkpoint #18,204",
  "e3_kv": (("Signed with", "a HeartBank® passkey"), ("When", "26 Oct 2026, 1:47 pm"), ("How it was made", "Digital creation"),
            ("Shared under", "CC BY 4.0"), ("File fingerprint", "c8e1 04ab … 9d37")),
  "e3_proof": "Inclusion proof", "e3_proofp": "12 hashes lead from this record to the checkpoint's root.", "e3_ok": "✓ Checked in your browser",
  "e3_c1h": "What a record can't show", "e3_c1p": "Who imagined the work. A record shows only who signed it, and when.",
  "e4_h": "Search", "e4_drop": "sunflower.png · fingerprinted on this device",
  "e4_res": "1 record matches this file", "e4_row": ("Record 7f3a … c21e", "Signed 26 Oct 2026 · Digital creation"),
  "e4_fine": "The file was never uploaded. Only its fingerprint was compared.",
  "e5_h": "Gratitude ledger", "e5_lede": "Thanks are private. This page shows only the proofs that the ledger is whole and has never been rewritten, and every check runs in your browser.",
  "e5_l1h": "Its signature, its tree and every entry, checked", "e5_l1p": "Signed with the ledger's published key, and its root rebuilt here from all 256 entries. The size is padded every day, so it says only that the ledger ran.",
  "e5_l2h": "Public entries close their day", "e5_l2p": "Each sits at the end of its day's entries, so where it falls says nothing about how many thanks came before it.",
  # REAL: season 1 as committed at index 0 of log.333.eco/ledger (2026-11-06)
  "e5_seas": "Seasons", "e5_s1": "Season 1", "e5_s1p": "Opens 26 Nov 2026 · ends 7 Jan 2027", "e5_rule": "Its rule was committed here before anyone thanked under it. The rule's fingerprint:",
  "e5_hash": "YREfhlIakdpKEn1DeLhFO_WjW-RSPJfh00rS93-umN8",
  "e5_clk": "Outside clocks", "e5_clkp": "The ledger's state at 256 entries was timestamped outside our control:",
  "e5_tsa": ("accv-es signed it", "aped-gr signed it", "freetsa-de signed it"), "e5_btc": "Waiting for a block. This takes a few hours.",
  "e5_rc_h": "Check a receipt", "e5_rc_p": "Paste a receipt from your own export. It is checked on this device and never sent anywhere.", "e5_rc_btn": "Check",
  "e5_c1h": "What is never shown here", "e5_c1p": "Who thanked whom, what was given, or how much, or how often anyone thanks. Each entry is sealed before it is counted, and only its sealed fingerprint enters the tree.",
  "l7_link": "Other ways to log in",
  "l7_h": "Other ways to log in", "l7_lede": "For phones that can't hold a passkey.",
  "l7_e": "Email me a code", "l7_ev": "you@example.com", "l7_s": "Text me a code", "l7_sv": "+855 ·· ··· ···",
  "l7_c1h": "These log you in. They can't sign.", "l7_c1p": "To sign a file, add a passkey, or withdraw a record, you need a passkey. A code can be intercepted; a passkey can't.",
  "l7_btn": "Send", "l7_no": "Back to passkey",
  "l8_h": "To sign, use a passkey", "l8_lede": "You logged in with a text message. That's enough to log in, but not to put your name to a file.",
  "l8_c1h": "This phone can't hold a passkey", "l8_c1p": "It's an older phone. You can keep logging in here, and sign from any newer phone or computer that has your passkey.",
  "l8_btn": "Use a passkey on another device", "l8_no": "Not now",
  "l9_h": "Log-ins and devices", "l9_lede": "Only you see this. We keep it for 12 months, with your country but never your address.",
  "l9_now": "This session",
  "l9_rows": (("iPhone · passkey", "Pixel Wild · now · Cambodia"), ("Android phone · text message", "Pixel Wild · 24 Oct · Cambodia"),
              ("MacBook · passkey", "sign.333.eco passkey · 22 Oct · United States")),
  "l9_end": "End", "l9_btn": "Remove a device",
  "l10_h": "Notifications", "l10_lede": "Only about your account's safety and your records. Never news or reminders.",
  "l10_rows": (("A new log-in", "Any app, any method"), ("A passkey added or removed", ""), ("A record withdrawn", ""), ("A dispute added to your record", "")),
  "l10_ios": "On iPhone, add login.333.eco to your Home Screen to receive these.",
  "o9_h": "Notifications", "o9_lede": "Business events only. Each one is sent once.",
  "o9_rows": (("Auto-reload ran", ""), ("A key created or revoked", ""),
              ("Team changes", ""), ("Payment receipts", "")),
  "o10_h": "Docs: B-Trace℠ and B-Signal℠", "o10_lede": "One call returns what a file carries. B-Trace checks cost $0.005 each; checking records alone is free.",
  "o10_code": '{\n  "records": [{\n    "signedWith": "passkey",\n    "at": "2026-10-25T21:14Z",\n    "source": "digitalCreation",\n    "rights": "CC-BY-4.0"\n  }],\n  "c2pa": { "present": true },\n  "iptc": { "source": "digitalCreation" },\n  "signal": 0.03\n}',
  "o10_c1h": "What signal means", "o10_c1p": "B-Signal℠ is the AI markers found in the file, from 0 to 1. A higher number means more markers were found. It never measures how human a work is, and a low number doesn't prove a person made it.",
  "o10_c2h": "One rule for your app", "o10_c2p": "Don't show B-Signal as a grade of someone's work. Show what the file carries instead: the record, its label and its limit. Our terms require it.",
  "o1_h": "Check a file", "o1_lede": "See what a picture carries about where it came from. Free, and we keep nothing.",
  "o1_drop": "sunflower.png · checked just now",
  "o1_has": "B-Trace℠: what this file carries",
  "o1_rec": "A B-Origin record", "o1_recv": "Signed with a HeartBank® passkey · 25 Oct 2026 · Digital creation · CC BY 4.0",
  "o1_recl": "A record shows who signed it, not who imagined it.",
  "o1_c2pa": "Content credentials (C2PA)", "o1_c2pav": "Signed inside the file by HeartBank®: the same record.",
  "o1_c2pal": "It says what the signer declared.",
  "o1_iptc": "The file's own label", "o1_iptcv": "Digital creation", "o1_iptcl": "Anyone can write this field.",
  "o1_more": "What this record shows ›",
  "o1_btn": "Check another file", "o1_no": "Sign your own file",
  "o1_fine": "Files are read in a sealed sandbox and deleted at once.",
  "o2_h": "Sign your own file", "o2_lede": "Put your name to a picture you made. Free, always.",
  "o2_how": "How was it made?",
  "o2_opts": ("Digital creation", "Digital capture sampled from real life", "Human-edited media", "Edited using Generative AI",
              "Composite including generative AI elements", "Created using Generative AI"),
  "o2_says": "Your record will say: the signer says \u201cDigital creation\u201d.",
  "o2_rh": "Share it under", "o2_btn": "Sign with HeartBank®",
  "o2_fine": "Your file never leaves this device. Only its fingerprint is sent.",
  "o3_h": "Pricing", "o3_lede": "Free for people. Pay as you go for businesses that call the API.",
  "o3_free": "Free, forever", "o3_free_i": ("Checking a file at origin.333.eco", "Signing your own file",
              "The verify package: records and signatures, checked offline", "Looking up any record"),
  "o3_paid": "Pay as you go", "o3_paid_i": (("B-Trace℠ check by API", "$0.005 per file"),
              ("Signed records from your app", "$0.01 per record")),
  "o3_cred": "Prepay credits, from $5. They never expire, and unused credits are refunded on request.",
  "o3_never": "No one ever pays to be proven human.", "o3_btn": "Log in with HeartBank® to start",
  "o_dash": "dpixxi", "o_nav": ("Overview", "Keys", "Credits", "Packages", "Team"),
  "o4_h": "Overview", "o4_cred": "Credits", "o4_credv": "$18.40", "o4_credl": "Auto-reload is off.",
  "o4_use": "This month", "o4_use_i": (("Signed records from your app", "1,204"), ("B-Trace checks", "312")),
  "o4_fine": "Your users' names never reach this page. Each person has an ID that only your app can use.",
  "o5_h": "API keys", "o5_new": "Your new key", "o5_key": "b333_live_7Qe…  ●●●●●●●●●●●●  …x2Lk",
  "o5_once": "Copy it now. We keep only a fingerprint of it, so we can't show it again.", "o5_copy": "Copy key",
  "o5_list": "Keys", "o5_k": (("Editor export", "Can: sign records · Last used today"), ("Gallery check", "Can: B-Trace, verify · Last used 23 Oct")),
  "o5_revoke": "Revoke", "o5_btn": "Create a key",
  "o6_h": "Prepay credits", "o6_lede": "Credits pay for B-Trace checks and signed records from your app.",
  "o6_amt": ("$5", "$20", "$100", "Other"), "o6_ah": "Amount",
  "o6_never": "Credits never expire. You can get unused credits back at any time.",
  "o6_auto": "Auto-reload", "o6_autos": "Off. If you turn it on, you also set a monthly most it can add.",
  "o6_zero": "When credits reach zero, paid calls stop with a clear error. Nothing is charged on credit.",
  "o6_btn": "Prepay $20",
  "o7_h": "Packages", "o7_lede": "Two packages on npm, each published with a verified build record.",
  "o7_v": ("@333eco/origin-verify", "Records: free", "npm install @333eco/origin-verify",
           "Reads a file or a hash and returns what it carries. Checking records and signatures is free and works offline. B-Trace checks, including B-Signal℠ (a number from 0 to 1 for the AI markers found), use credits."),
  "o7_a": ("@333eco/origin-attest", "Uses credits", "npm install @333eco/origin-attest",
           "Hashes the file, opens Sign with HeartBank®, and returns the record. Can add content credentials."),
  "o7_docs": "Read the docs: verify, attest, B-Trace and B-Signal℠ ›",
  "o8_h": "Team", "o8_lede": "People who can manage this account. Each logs in with their own HeartBank® passkey.",
  "o8_m": (("You", "Owner"), ("@sora", "Developer: keys and packages"), ("@nita", "Billing: credits only")),
  "o8_inv": "Invite by @handle", "o8_invv": "@", "o8_btn": "Send invite",
 },
 "km": {
  "o_prod": "B-Origin℠", "o_share": "ចែករំលែក",
  "e_prod": "កម្មវិធីរុករក", "e_tabs": ("Origin", "បញ្ជី", "ឯកសារ"), "e_foot": "explorer.333.eco · អានបានតែប៉ុណ្ណោះ · ការពិនិត្យទាំងអស់ដំណើរការក្នុងកម្មវិធីរុករករបស់អ្នក",
  "e6_h": "ឯកសារស្រាវជ្រាវ", "e6_lede": "អត្ថបទ និងអត្ថាធិប្បាយនីមួយៗត្រូវបានបោះត្រាពេលវេលានៅថ្ងៃដែលអត្ថបទរបស់វាផ្លាស់ប្ដូរ ដូច្នេះអ្នកណាក៏អាចពិនិត្យថាអត្ថបទថ្ងៃនេះ គឺជាអត្ថបទដែលបានបោះពុម្ព។",
  "e6_count": "ឯកសារ 152 · ទាំងអស់បានបោះត្រាពេលវេលា",
  "e6_rows": (("Decided by No One", "២៣ កញ្ញា ២០២៦", "10.5281/zenodo.22933319", "55bf 6c33 7813"),
              ("Subject-Released Attestation", "៧ កញ្ញា ២០២៦", "10.5281/zenodo.22735458", "8ede 0637 fec6"),
              ("The Reciters' Protocol", "៧ កញ្ញា ២០២៦", "10.5281/zenodo.22931221", "f54e c0dd e1ec"),
              ("The Water Cycle", "៦ កញ្ញា ២០២៦", "10.5281/zenodo.22929365", "1efb ca93 cdb1")),
  "e6_b": ("✓ Bitcoin", "✓ ត្រាពេលវេលា ៣", "✓ ត្រូវនឹងច្បាប់ដែលបានរក្សាទុក"),
  "e6_th": ("ចំណងជើង", "បោះពុម្ព", "ស្នាមម្រាមដៃ", "Bitcoin", "ត្រាពេលវេលា", "DOI", "ច្បាប់ដែលបានរក្សាទុក"),
  "e7_h": "Decided by No One", "e7_lede": "ការបោះពុម្ពការពារ · ២៣ កញ្ញា ២០២៦ · CC0",
  "e7_kv": (("ស្នាមម្រាមដៃ (SHA-256)", "55bf 6c33 7813 … c75d"), ("ប្រភព", "thonly/publications")),
  "e7_legs": "ជើងទាំងបួន",
  "e7_l": (("Bitcoin", "ភស្តុតាង OpenTimestamps នៅក្នុងឃ្លាំង"), ("អាជ្ញាធរបោះត្រាពេលវេលា", "ក្នុងបញ្ជីប្រចាំសប្ដាហ៍៖ អាជ្ញាធរ ៣ ម្នាក់មានគុណវុឌ្ឍិ EU"),
           ("Zenodo", "10.5281/zenodo.22933319 · ច្បាប់ដែលបានរក្សាទុកត្រូវនឹងអត្ថបទថ្ងៃនេះ"), ("សន្ទស្សន៍ឯកសារ", "corpus.333.eco ផ្ដល់ស្នាមម្រាមដៃដដែល")),
  "e7_c1h": "ការផ្លាស់ប្ដូរមួយបញ្ចប់ លុះត្រាតែជើងទាំងបួនស្របគ្នា", "e7_c1p": "ត្រាពេលវេលាបញ្ជាក់ថាអត្ថបទនេះមាននៅពេលណា។ វាមិនដែលបញ្ជាក់ថាអត្ថបទនោះពិតទេ។",
  "e_search": "លេខកំណត់ត្រា ស្នាមម្រាមដៃឯកសារ ឬទម្លាក់ឯកសារ",
  "e1_h": "កំណត់ត្រា", "e1_lede": "កំណត់ហេតុសាធារណៈនៃអ្វីដែលមនុស្សបានជ្រើសរើសចុះហត្ថលេខា។ វាគ្រាន់តែកើនឡើង ហើយកំណត់ត្រានីមួយៗខាងក្រោមត្រូវបានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នកមុននេះបន្តិច។",
  "e1_ok": "៣ ធាតុ បានពិនិត្យទាំងអស់", "e1_okp": "ហត្ថលេខារបស់កំណត់ហេតុ មែកធាងរបស់វា និងហត្ថលេខារបស់ធាតុនីមួយៗត្រូវបានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នក។",
  "e1_list": "កំណត់ត្រា ថ្មីបំផុតមុន", "e1_cols": ("#", "បានចុះហត្ថលេខា (UTC)", "របៀបបង្កើត", "ស្នាមម្រាមដៃឯកសារ"),
  "e1_rows": (("2", "៤ វិច្ឆិកា ២០២៦", "ផ្សំ ដោយប្រើ AI ខ្លះ", "9079 e066 bd78 … 5dc1"), ("1", "៤ វិច្ឆិកា ២០២៦", "ផ្សំ ដោយប្រើ AI ខ្លះ", "e97a d0c9 3e29 … b9e6"),
              ("0", "៣ វិច្ឆិកា ២០២៦", "ផ្សំ ដោយប្រើ AI ខ្លះ", "e97a d0c9 3e29 … b9e6")),
  "e1_clocks": "បានបិទត្រាដោយនាឡិកាខាងក្រៅ", "e1_clocksp": "នៅទំហំទាំងនេះ ស្ថានភាពកំណត់ហេតុក៏ត្រូវបានបោះត្រាពេលវេលានៅក្រៅការគ្រប់គ្រងរបស់យើង។ បើកកំណត់ត្រាដើម្បីពិនិត្យរបស់វា។",
  "e1_clock_rows": ("៣ ធាតុ៖ អាជ្ញាធរបោះត្រាពេលវេលា · Bitcoin", "១ ធាតុ៖ អាជ្ញាធរបោះត្រាពេលវេលា"),
  "e1_how": "របៀបពិនិត្យដោយខ្លួនឯង ›",
  "e2_h": "ចំណុចត្រួតពិនិត្យ #18,190", "e2_lede": "២៥ តុលា ២០២៦ ម៉ោង ១១:០០ យប់ · កំណត់ត្រា 61,511",
  "e2_kv": (("ឫស", "9f3a 77c1 e0d4 … 2b6a"), ("មុន", "#18,189 · 41c7 … 0e19"), ("ស្របនឹងមុន", "✓ បានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នក")),
  "e2_anch": "ការភ្ជាប់",
  "e2_a": (("អាជ្ញាធរបោះត្រាពេលវេលា ១", "មានគុណវុឌ្ឍិ EU · ១១:០០:០៤ យប់"), ("អាជ្ញាធរបោះត្រាពេលវេលា ២", "១១:០០:០៥ យប់"), ("អាជ្ញាធរបោះត្រាពេលវេលា ៣", "១១:០០:០៥ យប់"),
           ("Bitcoin", "ប្លុក 972,416 · ១:៣៨ ព្រឹក ២៦ តុលា")),
  "e2_c1h": "ពិនិត្យដោយខ្លួនឯង", "e2_c1p": "ទាញយកចំណុចត្រួតពិនិត្យ និងភស្តុតាងរបស់វា រួចដំណើរការកញ្ចប់ verify ឥតគិតថ្លៃ ឬឧបករណ៍ OpenTimestamps និង RFC 3161 ណាមួយ។ គ្មានអ្វីត្រូវការយើងទេ។",
  "e3_h": "កំណត់ត្រា 7f3a 91c2 … c21e", "e3_lede": "ក្នុងចំណុចត្រួតពិនិត្យ #18,204",
  "e3_kv": (("ចុះហត្ថលេខាដោយ", "passkey HeartBank®"), ("ពេលណា", "២៦ តុលា ២០២៦ ម៉ោង ១:៤៧ រសៀល"), ("របៀបដែលវាត្រូវបានបង្កើត", "ការបង្កើតឌីជីថល"),
            ("ចែករំលែកក្រោម", "CC BY 4.0"), ("ស្នាមម្រាមដៃឯកសារ", "c8e1 04ab … 9d37")),
  "e3_proof": "ភស្តុតាងនៃការបញ្ចូល", "e3_proofp": "ស្នាមម្រាមដៃ ១២ នាំពីកំណត់ត្រានេះទៅឫសរបស់ចំណុចត្រួតពិនិត្យ។", "e3_ok": "✓ បានពិនិត្យក្នុងកម្មវិធីរុករករបស់អ្នក",
  "e3_c1h": "អ្វីដែលកំណត់ត្រាមិនអាចបង្ហាញ", "e3_c1p": "អ្នកណាជាអ្នកគិតស្នាដៃនេះ។ កំណត់ត្រាបង្ហាញតែអ្នកណាបានចុះហត្ថលេខា និងពេលណាប៉ុណ្ណោះ។",
  "e4_h": "ស្វែងរក", "e4_drop": "sunflower.png · គណនាស្នាមម្រាមដៃនៅលើឧបករណ៍នេះ",
  "e4_res": "មានកំណត់ត្រា ១ ត្រូវគ្នានឹងឯកសារនេះ", "e4_row": ("កំណត់ត្រា 7f3a … c21e", "ចុះហត្ថលេខា ២៦ តុលា ២០២៦ · ការបង្កើតឌីជីថល"),
  "e4_fine": "ឯកសារមិនដែលត្រូវបានផ្ទុកឡើងទេ។ មានតែស្នាមម្រាមដៃរបស់វាប៉ុណ្ណោះដែលត្រូវបានប្រៀបធៀប។",
  "e5_h": "បញ្ជីការដឹងគុណ", "e5_lede": "ការអរគុណគឺជាឯកជន។ ទំព័រនេះបង្ហាញតែភស្តុតាងថាបញ្ជីនៅពេញលេញ ហើយមិនដែលត្រូវបានសរសេរឡើងវិញ ហើយការពិនិត្យទាំងអស់ដំណើរការក្នុងកម្មវិធីរុករករបស់អ្នក។",
  "e5_l1h": "ហត្ថលេខា ដើមឈើ និងធាតុទាំងអស់របស់វា បានពិនិត្យ", "e5_l1p": "ចុះហត្ថលេខាដោយសោដែលបានបោះពុម្ពរបស់បញ្ជី ហើយឫសរបស់វាត្រូវបានសាងសង់ឡើងវិញនៅទីនេះពីធាតុទាំង ២៥៦។ ទំហំត្រូវបានបំពេញរៀងរាល់ថ្ងៃ ដូច្នេះវាប្រាប់តែថាបញ្ជីបានដំណើរការ។",
  "e5_l2h": "ធាតុសាធារណៈបិទថ្ងៃរបស់វា", "e5_l2p": "ធាតុនីមួយៗនៅចុងធាតុនៃថ្ងៃរបស់វា ដូច្នេះទីតាំងរបស់វាមិនប្រាប់ពីចំនួនការអរគុណមុនវាទេ។",
  "e5_seas": "រដូវ", "e5_s1": "រដូវ 1", "e5_s1p": "បើក ២៦ វិច្ឆិកា ២០២៦ · បញ្ចប់ ៧ មករា ២០២៧", "e5_rule": "ច្បាប់របស់វាត្រូវបានប្តេជ្ញានៅទីនេះ មុនពេលនរណាម្នាក់អរគុណក្រោមវា។ ស្នាមម្រាមដៃរបស់ច្បាប់៖",
  "e5_hash": "YREfhlIakdpKEn1DeLhFO_WjW-RSPJfh00rS93-umN8",
  "e5_clk": "នាឡិកាខាងក្រៅ", "e5_clkp": "ស្ថានភាពនៃបញ្ជីនៅ ២៥៦ ធាតុ ត្រូវបានបោះត្រាពេលវេលានៅក្រៅការគ្រប់គ្រងរបស់យើង៖",
  "e5_tsa": ("accv-es បានចុះហត្ថលេខា", "aped-gr បានចុះហត្ថលេខា", "freetsa-de បានចុះហត្ថលេខា"), "e5_btc": "កំពុងរង់ចាំប្លុក។ វាចំណាយពេលពីរបីម៉ោង។",
  "e5_rc_h": "ពិនិត្យបង្កាន់ដៃ", "e5_rc_p": "បិទភ្ជាប់បង្កាន់ដៃពីការនាំចេញរបស់អ្នក។ វាត្រូវបានពិនិត្យនៅលើឧបករណ៍នេះ ហើយមិនដែលផ្ញើទៅកន្លែងណាទេ។", "e5_rc_btn": "ពិនិត្យ",
  "e5_c1h": "អ្វីដែលមិនដែលបង្ហាញនៅទីនេះ", "e5_c1p": "អ្នកណាអរគុណអ្នកណា អ្វីដែលបានផ្ដល់ ឬចំនួនប៉ុន្មាន ឬញឹកញាប់ប៉ុណ្ណា។ ធាតុនីមួយៗត្រូវបានបិទត្រាមុនពេលរាប់ មានតែស្នាមម្រាមដៃដែលបានបិទត្រាប៉ុណ្ណោះចូលក្នុងដើមឈើ។",
  "l7_link": "វិធីផ្សេងទៀតដើម្បីចូល",
  "l7_h": "វិធីផ្សេងទៀតដើម្បីចូល", "l7_lede": "សម្រាប់ទូរសព្ទដែលមិនអាចរក្សា passkey បាន។",
  "l7_e": "ផ្ញើលេខកូដមកអ៊ីមែលខ្ញុំ", "l7_ev": "you@example.com", "l7_s": "ផ្ញើលេខកូដជាសារមកខ្ញុំ", "l7_sv": "+855 ·· ··· ···",
  "l7_c1h": "វិធីទាំងនេះឱ្យអ្នកចូលបាន។ ពួកវាមិនអាចចុះហត្ថលេខាបានទេ។", "l7_c1p": "ដើម្បីចុះហត្ថលេខាលើឯកសារ បន្ថែម passkey ឬដកកំណត់ត្រាវិញ អ្នកត្រូវការ passkey។ លេខកូដអាចត្រូវគេលួចចាប់បាន ប៉ុន្តែ passkey មិនអាចទេ។",
  "l7_btn": "ផ្ញើ", "l7_no": "ត្រឡប់ទៅ passkey",
  "l8_h": "ដើម្បីចុះហត្ថលេខា សូមប្រើ passkey", "l8_lede": "អ្នកបានចូលដោយសារ។ វាគ្រប់គ្រាន់ដើម្បីចូល ប៉ុន្តែមិនគ្រប់គ្រាន់ដើម្បីដាក់ឈ្មោះរបស់អ្នកលើឯកសារទេ។",
  "l8_c1h": "ទូរសព្ទនេះមិនអាចរក្សា passkey បានទេ", "l8_c1p": "វាជាទូរសព្ទចាស់។ អ្នកអាចបន្តចូលនៅទីនេះ ហើយចុះហត្ថលេខាពីទូរសព្ទ ឬកុំព្យូទ័រថ្មីណាមួយដែលមាន passkey របស់អ្នក។",
  "l8_btn": "ប្រើ passkey នៅលើឧបករណ៍ផ្សេង", "l8_no": "មិនមែនឥឡូវទេ",
  "l9_h": "ការចូល និងឧបករណ៍", "l9_lede": "មានតែអ្នកប៉ុណ្ណោះដែលឃើញទំព័រនេះ។ យើងរក្សាទុកវារយៈពេល ១២ ខែ ជាមួយប្រទេសរបស់អ្នក ប៉ុន្តែមិនដែលរក្សាអាសយដ្ឋានរបស់អ្នកទេ។",
  "l9_now": "វគ្គនេះ",
  "l9_rows": (("iPhone · passkey", "Pixel Wild · ឥឡូវ · កម្ពុជា"), ("ទូរសព្ទ Android · សារ", "Pixel Wild · ២៤ តុលា · កម្ពុជា"),
              ("MacBook · passkey", "passkey sign.333.eco · ២២ តុលា · សហរដ្ឋអាមេរិក")),
  "l9_end": "បញ្ចប់", "l9_btn": "ដកឧបករណ៍ចេញ",
  "l10_h": "ការជូនដំណឹង", "l10_lede": "តែអំពីសុវត្ថិភាពគណនីរបស់អ្នក និងកំណត់ត្រារបស់អ្នកប៉ុណ្ណោះ។ មិនដែលជាព័ត៌មាន ឬការរំលឹកទេ។",
  "l10_rows": (("ការចូលថ្មី", "កម្មវិធីណាក៏ដោយ វិធីណាក៏ដោយ"), ("passkey ត្រូវបានបន្ថែម ឬដកចេញ", ""), ("កំណត់ត្រាត្រូវបានដកវិញ", ""), ("ការជំទាស់ត្រូវបានបន្ថែមលើកំណត់ត្រារបស់អ្នក", "")),
  "l10_ios": "នៅលើ iPhone សូមបន្ថែម login.333.eco ទៅអេក្រង់ដើម ដើម្បីទទួលការជូនដំណឹងទាំងនេះ។",
  "o9_h": "ការជូនដំណឹង", "o9_lede": "តែព្រឹត្តិការណ៍អាជីវកម្មប៉ុណ្ណោះ។ នីមួយៗផ្ញើតែម្ដង។",
  "o9_rows": (("ការបញ្ចូលស្វ័យប្រវត្តិបានដំណើរការ", ""), ("កូនសោត្រូវបានបង្កើត ឬដកសិទ្ធិ", ""),
              ("ការផ្លាស់ប្ដូរក្រុម", ""), ("បង្កាន់ដៃការបង់ប្រាក់", "")),
  "o10_h": "ឯកសារណែនាំ៖ B-Trace℠ និង B-Signal℠", "o10_lede": "ការហៅមួយប្រាប់ពីអ្វីដែលឯកសារមាន។ ការពិនិត្យ B-Trace មួយតម្លៃ $0.005 ការពិនិត្យតែកំណត់ត្រាគឺឥតគិតថ្លៃ។",
  "o10_code": '{\n  "records": [{\n    "signedWith": "passkey",\n    "at": "2026-10-25T21:14Z",\n    "source": "digitalCreation",\n    "rights": "CC-BY-4.0"\n  }],\n  "c2pa": { "present": true },\n  "iptc": { "source": "digitalCreation" },\n  "signal": 0.03\n}',
  "o10_c1h": "អត្ថន័យរបស់ signal", "o10_c1p": "B-Signal℠ គឺជាសញ្ញា AI ដែលរកឃើញក្នុងឯកសារ ពី 0 ដល់ 1។ លេខខ្ពស់មានន័យថារកឃើញសញ្ញាច្រើន។ វាមិនដែលវាស់ថាស្នាដៃមួយជារបស់មនុស្សប៉ុណ្ណាទេ ហើយលេខទាបមិនបញ្ជាក់ថាមនុស្សជាអ្នកបង្កើតវាឡើយ។",
  "o10_c2h": "ច្បាប់មួយសម្រាប់កម្មវិធីរបស់អ្នក", "o10_c2p": "កុំបង្ហាញ B-Signal ជាពិន្ទុនៃស្នាដៃរបស់នរណាម្នាក់។ ជំនួសមកវិញ សូមបង្ហាញអ្វីដែលឯកសារមាន៖ កំណត់ត្រា ស្លាក និងដែនកំណត់របស់វា។ លក្ខខណ្ឌរបស់យើងតម្រូវឱ្យធ្វើដូច្នេះ។",
  "o1_h": "ពិនិត្យឯកសារ", "o1_lede": "មើលថារូបភាពមួយមានព័ត៌មានអ្វីខ្លះអំពីប្រភពរបស់វា។ ឥតគិតថ្លៃ ហើយយើងមិនរក្សាទុកអ្វីទេ។",
  "o1_drop": "sunflower.png · ទើបពិនិត្យរួច",
  "o1_has": "B-Trace℠៖ អ្វីដែលឯកសារនេះមាន",
  "o1_rec": "កំណត់ត្រា B-Origin", "o1_recv": "ចុះហត្ថលេខាដោយ passkey HeartBank® · ២៥ តុលា ២០២៦ · ការបង្កើតឌីជីថល · CC BY 4.0",
  "o1_recl": "កំណត់ត្រាបង្ហាញថាអ្នកណាបានចុះហត្ថលេខា មិនមែនអ្នកណាជាអ្នកគិតវាឡើងទេ។",
  "o1_c2pa": "ព័ត៌មានប្រភពខ្លឹមសារ (C2PA)", "o1_c2pav": "ចុះហត្ថលេខាក្នុងឯកសារដោយ HeartBank®៖ ជាកំណត់ត្រាដដែល។",
  "o1_c2pal": "វានិយាយតាមអ្វីដែលអ្នកចុះហត្ថលេខាបានប្រកាស។",
  "o1_iptc": "ស្លាកផ្ទាល់របស់ឯកសារ", "o1_iptcv": "ការបង្កើតឌីជីថល", "o1_iptcl": "អ្នកណាក៏អាចសរសេរក្នុងវាលនេះបាន។",
  "o1_more": "អ្វីដែលកំណត់ត្រានេះបង្ហាញ ›",
  "o1_btn": "ពិនិត្យឯកសារផ្សេងទៀត", "o1_no": "ចុះហត្ថលេខាលើឯកសាររបស់អ្នក",
  "o1_fine": "ឯកសារត្រូវបានអានក្នុងកន្លែងបិទជិត ហើយលុបចោលភ្លាមៗ។",
  "o2_h": "ចុះហត្ថលេខាលើឯកសាររបស់អ្នក", "o2_lede": "ដាក់ឈ្មោះរបស់អ្នកលើរូបភាពដែលអ្នកបានបង្កើត។ ឥតគិតថ្លៃ ជានិច្ច។",
  "o2_how": "តើវាត្រូវបានបង្កើតដោយរបៀបណា?",
  "o2_opts": ("ការបង្កើតឌីជីថល", "ថតពីជីវិតពិតដោយឌីជីថល", "ប្រព័ន្ធផ្សព្វផ្សាយដែលមនុស្សកែសម្រួល", "កែសម្រួលដោយប្រើ AI បង្កើតខ្លឹមសារ",
              "ការផ្សំដែលមានធាតុពី AI បង្កើតខ្លឹមសារ", "បង្កើតដោយប្រើ AI បង្កើតខ្លឹមសារ"),
  "o2_says": "កំណត់ត្រារបស់អ្នកនឹងសរសេរថា៖ អ្នកចុះហត្ថលេខានិយាយថា «ការបង្កើតឌីជីថល»។",
  "o2_rh": "ចែករំលែកក្រោម", "o2_btn": "ចុះហត្ថលេខាជាមួយ HeartBank®",
  "o2_fine": "ឯកសាររបស់អ្នកមិនដែលចេញពីឧបករណ៍នេះទេ។ មានតែស្នាមម្រាមដៃឌីជីថលរបស់វាប៉ុណ្ណោះដែលត្រូវបានផ្ញើ។",
  "o3_h": "តម្លៃ", "o3_lede": "ឥតគិតថ្លៃសម្រាប់មនុស្ស។ បង់តាមការប្រើប្រាស់សម្រាប់អាជីវកម្មដែលហៅ API។",
  "o3_free": "ឥតគិតថ្លៃ ជារៀងរហូត", "o3_free_i": ("ការពិនិត្យឯកសារនៅ origin.333.eco", "ការចុះហត្ថលេខាលើឯកសាររបស់អ្នក",
              "កញ្ចប់ verify៖ ពិនិត្យកំណត់ត្រា និងហត្ថលេខា ដោយគ្មានអ៊ីនធឺណិត", "ការស្វែងរកកំណត់ត្រាណាមួយ"),
  "o3_paid": "បង់តាមការប្រើប្រាស់", "o3_paid_i": (("ការពិនិត្យ B-Trace℠ តាម API", "$0.005 ក្នុងមួយឯកសារ"),
              ("កំណត់ត្រាដែលបានចុះហត្ថលេខាពីកម្មវិធីរបស់អ្នក", "$0.01 ក្នុងមួយកំណត់ត្រា")),
  "o3_cred": "បង់ទុកជាមុនជាក្រេឌីត ចាប់ពី $5។ ក្រេឌីតមិនផុតកំណត់ទេ ហើយក្រេឌីតដែលមិនបានប្រើនឹងសងវិញនៅពេលអ្នកស្នើ។",
  "o3_never": "គ្មាននរណាម្នាក់ត្រូវបង់ប្រាក់ដើម្បីបង្ហាញថាខ្លួនជាមនុស្សឡើយ។", "o3_btn": "ចូលជាមួយ HeartBank® ដើម្បីចាប់ផ្ដើម",
  "o_dash": "dpixxi", "o_nav": ("ទិដ្ឋភាពទូទៅ", "កូនសោ", "ក្រេឌីត", "កញ្ចប់", "ក្រុម"),
  "o4_h": "ទិដ្ឋភាពទូទៅ", "o4_cred": "ក្រេឌីត", "o4_credv": "$18.40", "o4_credl": "ការបញ្ចូលស្វ័យប្រវត្តិ ត្រូវបានបិទ។",
  "o4_use": "ខែនេះ", "o4_use_i": (("កំណត់ត្រាដែលបានចុះហត្ថលេខាពីកម្មវិធីរបស់អ្នក", "1,204"), ("ការពិនិត្យ B-Trace", "312")),
  "o4_fine": "ឈ្មោះអ្នកប្រើរបស់អ្នកមិនដែលមកដល់ទំព័រនេះទេ។ មនុស្សម្នាក់ៗមានលេខសម្គាល់ដែលមានតែកម្មវិធីរបស់អ្នកប៉ុណ្ណោះអាចប្រើ។",
  "o5_h": "កូនសោ API", "o5_new": "កូនសោថ្មីរបស់អ្នក", "o5_key": "b333_live_7Qe…  ●●●●●●●●●●●●  …x2Lk",
  "o5_once": "ចម្លងវាឥឡូវនេះ។ យើងរក្សាទុកតែស្នាមម្រាមដៃរបស់វា ដូច្នេះយើងមិនអាចបង្ហាញវាម្ដងទៀតបានទេ។", "o5_copy": "ចម្លងកូនសោ",
  "o5_list": "កូនសោ", "o5_k": (("ការនាំចេញពីកម្មវិធីកែ", "អាច៖ ចុះហត្ថលេខាកំណត់ត្រា · ប្រើចុងក្រោយថ្ងៃនេះ"), ("ការពិនិត្យវិចិត្រសាល", "អាច៖ B-Trace, verify · ប្រើចុងក្រោយ ២៣ តុលា")),
  "o5_revoke": "ដកសិទ្ធិ", "o5_btn": "បង្កើតកូនសោ",
  "o6_h": "បង់ក្រេឌីតទុកជាមុន", "o6_lede": "ក្រេឌីតបង់សម្រាប់ការពិនិត្យ B-Trace និងកំណត់ត្រាដែលបានចុះហត្ថលេខាពីកម្មវិធីរបស់អ្នក។",
  "o6_amt": ("$5", "$20", "$100", "ផ្សេងទៀត"), "o6_ah": "ចំនួន",
  "o6_never": "ក្រេឌីតមិនផុតកំណត់ទេ។ អ្នកអាចយកក្រេឌីតដែលមិនបានប្រើមកវិញបានគ្រប់ពេល។",
  "o6_auto": "ការបញ្ចូលស្វ័យប្រវត្តិ", "o6_autos": "បិទ។ ប្រសិនបើអ្នកបើកវា អ្នកក៏កំណត់ចំនួនអតិបរមាក្នុងមួយខែដែលវាអាចបញ្ចូលផងដែរ។",
  "o6_zero": "នៅពេលក្រេឌីតអស់ ការហៅដែលត្រូវបង់ប្រាក់នឹងឈប់ ដោយមានសារច្បាស់លាស់។ គ្មានអ្វីត្រូវបានគិតជាឥណទានទេ។",
  "o6_btn": "បង់ទុកជាមុន $20",
  "o7_h": "កញ្ចប់", "o7_lede": "កញ្ចប់ពីរនៅលើ npm ដែលនីមួយៗបោះពុម្ពជាមួយកំណត់ត្រាការសាងសង់ដែលបានផ្ទៀងផ្ទាត់។",
  "o7_v": ("@333eco/origin-verify", "កំណត់ត្រា៖ ឥតគិតថ្លៃ", "npm install @333eco/origin-verify",
           "អានឯកសារ ឬស្នាមម្រាមដៃ ហើយប្រាប់ពីអ្វីដែលវាមាន។ ការពិនិត្យកំណត់ត្រា និងហត្ថលេខា ឥតគិតថ្លៃ និងដំណើរការដោយគ្មានអ៊ីនធឺណិត។ ការពិនិត្យ B-Trace រួមទាំង B-Signal℠ (លេខពី 0 ដល់ 1 សម្រាប់សញ្ញា AI ដែលរកឃើញ) ប្រើក្រេឌីត។"),
  "o7_a": ("@333eco/origin-attest", "ប្រើក្រេឌីត", "npm install @333eco/origin-attest",
           "គណនាស្នាមម្រាមដៃរបស់ឯកសារ បើក Sign with HeartBank® ហើយប្រគល់កំណត់ត្រាមកវិញ។ អាចបន្ថែមព័ត៌មានប្រភពខ្លឹមសារបាន។"),
  "o7_docs": "អានឯកសារណែនាំ៖ verify, attest, B-Trace និង B-Signal℠ ›",
  "o8_h": "ក្រុម", "o8_lede": "មនុស្សដែលអាចគ្រប់គ្រងគណនីនេះ។ ម្នាក់ៗចូលដោយ passkey HeartBank® ផ្ទាល់ខ្លួន។",
  "o8_m": (("អ្នក", "ម្ចាស់"), ("@sora", "អ្នកអភិវឌ្ឍន៍៖ កូនសោ និងកញ្ចប់"), ("@nita", "វិក្កយបត្រ៖ ក្រេឌីតប៉ុណ្ណោះ")),
  "o8_inv": "អញ្ជើញតាម @handle", "o8_invv": "@", "o8_btn": "ផ្ញើការអញ្ជើញ",
 },
}
for _lang in O:
    T[_lang].update(O[_lang])

# ── screens ──────────────────────────────────────────────────────────────────────────────────────────────────────
def frm(t, site, mono):
    return '<div class="from">%s <span class="site"><i>%s</i>%s</span></div>' % (t["from"], mono, site)


def card(h, p, kind=None):
    return '<div class="card">%s<h2>%s</h2><p>%s</p></div>' % (spot(kind) if kind else "", h, p)


def btns(a, b=None, key=False):
    s = '<button class="btn">%s%s</button>' % (KEY if key else "", a)
    return s + ('<button class="btn ghost">%s</button>' % b if b else "")


def L1(t): return (frm(t, APP, APP_MONO) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l1_h"], t["l1_lede"])
                   + card(t["l1_c1h"], t["l1_c1p"], "key") + card(t["l1_c2h"], t["l1_c2p"], "split")
                   + '<div class="grow"></div>' + btns(t["l1_btn"], t["l1_new"], key=True) + '<p class="more" style="text-align:center">%s</p>' % t["l7_link"])
def L2(t): return (frm(t, APP, APP_MONO) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l2_h"], t["l2_lede"])
                   + card(t["l2_c1h"], t["l2_c1p"], "key")
                   + '<div class="check"><b>✓</b><span>%s</span></div>' % t["l2_age"]
                   + '<div class="grow"></div>' + btns(t["l2_btn"], key=True))
def L3(t): return (frm(t, APP, APP_MONO) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l3_h"], t["l3_lede"])
                   + card(t["l3_c1h"], t["l3_c1p"]) + '<div class="grow"></div>' + btns(t["l3_btn"]))
def L4(t): return (frm(t, APP, APP_MONO) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l4_h"], t["l4_lede"])
                   + '<div class="card"><div class="row"><div><div class="t">%s</div><div class="s">%s</div></div><span class="tog on"></span></div>'
                     '<div class="row"><div><div class="t">%s</div><div class="s">%s</div></div><span class="tog"></span></div></div>'
                     % (t["l4_r1t"], t["l4_r1s"], t["l4_r2t"], t["l4_r2s"])
                   + card(t["l4_c1h"], t["l4_c1p"], "split") + '<div class="grow"></div>' + btns(t["l4_btn"], t["l4_no"]))
def L5(t): return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["l5_h"], t["l5_lede"])
                   + card(t["l5_c1h"], t["l5_c1p"], "two") + '<div class="grow"></div>' + btns(t["l5_btn"], t["l5_no"]))
def L6(t):
    def sec(title, rows, action=None):
        r = "".join('<div class="row"><div><div class="t">%s</div><div class="s">%s</div></div>%s</div>'
                    % (a, b, '<span class="s">%s</span>' % action if action else "") for a, b in rows)
        return '<div class="card"><h2>%s</h2>%s</div>' % (title, r)
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["l6_h"], t["l6_lede"])
            + sec(t["l6_pk"], [t["l6_pk1"], t["l6_pk2"]]) + sec(t["l6_st"], [t["l6_st1"]], t["l6_change"])
            + sec(t["l6_wk"], [t["l6_wk1"]]) + sec(t["l6_q"], [t["l6_q1"]]))
def S1(t):
    chips = "".join('<span class="chip%s">%s</span>' % (" on" if i == 1 else "", c) for i, c in enumerate(t["s1_r"]))
    return (frm(t, t["s_from"], EDITOR[:2]) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["s1_h"], t["s1_lede"])
            + '<div class="card"><div class="thumb">%s<dl class="kv"><dt>%s</dt><dd class="mono">sunflower.png</dd>'
              '<dt>%s</dt><dd><b>%s</b></dd><dt>%s</dt><dd>%s</dd></dl></div><p class="fine">%s</p></div>'
              % (sunflower(), t["s1_kvf"], t["s1_kvm"], t["s1_kvmv"], t["s1_kvt"], t["s1_kvtv"], t["s1_hint"])
            + '<div class="card"><h2>%s</h2><div class="chips">%s</div></div>' % (t["s1_rh"], chips)
            + '<div class="note">%s</div>' % t["s1_note"]
            + '<div class="grow"></div>' + btns(t["s1_btn"], key=True) + '<p class="fine">%s</p>' % t["s1_fine"])
def S2(t):
    kv = "".join("<dt>%s</dt><dd%s>%s</dd>" % (a, ' class="mono"' if i == 4 else "", b) for i, (a, b) in enumerate(t["s2_kv"]))
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["s2_h"], t["s2_lede"])
            + '<div class="card"><div class="thumb">%s<dl class="kv">%s</dl></div><p class="more">%s</p></div>' % (sunflower(64), kv, t["s2_more"])
            + card(t["s2_c1h"], t["s2_c1p"], "log") + '<div class="grow"></div>' + btns(t["s2_btn"], t["s2_no"]))
def S3(t): return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["s3_h"], t["s3_lede"])
                   + card(t["s3_c1h"], t["s3_c1p"], "log") + '<div class="grow"></div>' + btns(t["s3_btn"], t["s3_no"], key=True))
def S4(t): return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["s4_h"], t["s4_lede"])
                   + '<div class="card"><h2>%s</h2><div class="field">%s</div><h2 style="margin-top:14px">%s</h2><div class="field">%s</div></div>'
                     % (t["s4_dev"], t["s4_devv"], t["s4_after"], t["s4_afterv"])
                   + card(t["s4_c1h"], t["s4_c1p"], "log") + '<div class="grow"></div>' + btns(t["s4_btn"], key=True))
def S5(t): return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["s5_h"], t["s5_lede"])
                   + '<div class="card"><h2>%s</h2><div class="field mono">%s</div></div>' % (t["s5_field"], t["s5_fieldv"])
                   + card(t["s5_c1h"], t["s5_c1p"]) + '<div class="grow"></div>' + btns(t["s5_btn"]))
def S6(t): return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["s6_h"], t["s6_lede"])
                   + card(t["s6_c1h"], t["s6_c1p"], "log")
                   + '<div class="card"><h2>%s</h2><div class="field area">%s</div></div>' % (t["s6_field"], t["s6_fieldv"])
                   + '<div class="grow"></div>' + btns(t["s6_btn"], key=True))

def S7(t):
    ok = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    has = "".join('<li>%s<span>%s</span></li>' % (ok, x) for x in t["s7_has_i"])
    nots = "".join('<li><i></i><span>%s</span></li>' % x for x in t["s7_not_i"])
    today = "".join('<div class="row"><div class="t">%s</div><span class="pill%s">%s</span></div>' % (a, " on" if i == 0 else "", b)
                    for i, (a, b) in enumerate(t["s7_today_i"]))
    return (S2(t) + '<div class="scrim"></div><div class="sheet"><div class="grab"></div>'
            + "<h1>%s</h1>" % t["s7_h"]
            + '<h2 class="sh">%s</h2><ul class="ticks">%s</ul>' % (t["s7_has"], has)
            + '<h2 class="sh">%s</h2><ul class="dots">%s</ul>' % (t["s7_not"], nots)
            + '<div class="card"><h2>%s</h2>%s<p class="fine">%s</p></div>' % (t["s7_today"], today, t["s7_fine"])
            + btns(t["s7_btn"]).replace('class="btn"', 'class="btn ghost"') + '</div>')

def _rec_row(t, title, val, limit, more=None):
    return ('<div class="row" style="display:block"><div class="t"><b>%s</b></div><div class="s">%s</div>'
            '<div class="lim">%s</div>%s</div>' % (title, val, limit, '<p class="more">%s</p>' % more if more else ""))
def O1(t):
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["o1_h"], t["o1_lede"])
            + '<div class="card"><div class="thumb">%s<div><div class="t"><b>%s</b></div></div></div></div>' % (sunflower(56), t["o1_drop"])
            + '<h2 class="sh">%s</h2>' % t["o1_has"]
            + '<div class="card">%s%s%s</div>' % (_rec_row(t, t["o1_rec"], t["o1_recv"], t["o1_recl"], t["o1_more"]),
                                                 _rec_row(t, t["o1_c2pa"], t["o1_c2pav"], t["o1_c2pal"]),
                                                 _rec_row(t, t["o1_iptc"], t["o1_iptcv"], t["o1_iptcl"]))
            + '<div class="grow"></div>' + btns(t["o1_btn"], t["o1_no"]) + '<p class="fine">%s</p>' % t["o1_fine"])
def O2(t):
    opts = "".join('<div class="radio%s"><i></i>%s</div>' % (" on" if i == 0 else "", o) for i, o in enumerate(t["o2_opts"]))
    chips = "".join('<span class="chip%s">%s</span>' % (" on" if i == 1 else "", c) for i, c in enumerate(t["s1_r"]))
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["o2_h"], t["o2_lede"])
            + '<div class="card"><div class="thumb">%s<div class="mono">sunflower.png</div></div></div>' % sunflower(48)
            + '<div class="card"><h2>%s</h2>%s<p class="fine">%s</p></div>' % (t["o2_how"], opts, t["o2_says"])
            + '<div class="card"><h2>%s</h2><div class="chips">%s</div></div>' % (t["o2_rh"], chips)
            + '<div class="grow"></div>' + btns(t["o2_btn"], key=True) + '<p class="fine">%s</p>' % t["o2_fine"])
def O3(t):
    ok = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    free = "".join('<li>%s<span>%s</span></li>' % (ok, x) for x in t["o3_free_i"])
    paid = "".join('<div class="row"><div class="t">%s</div><span class="s">%s</span></div>' % (a, b) for a, b in t["o3_paid_i"])
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["o3_h"], t["o3_lede"])
            + '<div class="card"><h2>%s</h2><ul class="ticks">%s</ul></div>' % (t["o3_free"], free)
            + '<div class="card"><h2>%s</h2>%s<p class="fine">%s</p></div>' % (t["o3_paid"], paid, t["o3_cred"])
            + '<div class="note">%s</div>' % t["o3_never"]
            + '<div class="grow"></div>' + btns(t["o3_btn"], key=True))
def _nav(t, on):
    return '<div class="tabs">%s</div>' % "".join('<span%s>%s</span>' % (' class="on"' if i == on else "", x) for i, x in enumerate(t["o_nav"]))
def _acct(t):
    return '<div class="from"><span class="site"><i>%s</i>%s</span></div>' % (EDITOR[:2], t["o_dash"])
def O4(t):
    use = "".join('<div class="row"><div class="t">%s</div><b>%s</b></div>' % (a, b) for a, b in t["o4_use_i"])
    return (_acct(t) + _nav(t, 0) + "<h1>%s</h1>" % t["o4_h"]
            + '<div class="card"><h2>%s</h2><div class="big">%s</div><p>%s</p></div>' % (t["o4_cred"], t["o4_credv"], t["o4_credl"])
            + '<div class="card"><h2>%s</h2>%s</div>' % (t["o4_use"], use)
            + '<div class="note">%s</div>' % t["o4_fine"])
def O5(t):
    keys = "".join('<div class="row"><div><div class="t">%s</div><div class="s">%s</div></div><span class="s">%s</span></div>'
                   % (a, b, t["o5_revoke"]) for a, b in t["o5_k"])
    return (_acct(t) + _nav(t, 1) + "<h1>%s</h1>" % t["o5_h"]
            + '<div class="card" style="border-color:var(--accent)"><h2>%s</h2><div class="field mono">%s</div><p class="fine">%s</p>%s</div>'
              % (t["o5_new"], t["o5_key"], t["o5_once"], '<button class="btn">%s</button>' % t["o5_copy"])
            + '<div class="card"><h2>%s</h2>%s</div>' % (t["o5_list"], keys)
            + '<div class="grow"></div>' + btns(t["o5_btn"]).replace('class="btn"', 'class="btn ghost"'))
def O6(t):
    amt = "".join('<span class="chip%s">%s</span>' % (" on" if i == 1 else "", a) for i, a in enumerate(t["o6_amt"]))
    return (_acct(t) + _nav(t, 2) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["o6_h"], t["o6_lede"])
            + '<div class="card"><h2>%s</h2><div class="chips">%s</div><p class="fine">%s</p></div>' % (t["o6_ah"], amt, t["o6_never"])
            + '<div class="card"><div class="row"><div><div class="t">%s</div><div class="s">%s</div></div><span class="tog"></span></div></div>'
              % (t["o6_auto"], t["o6_autos"])
            + '<div class="note">%s</div>' % t["o6_zero"]
            + '<div class="grow"></div>' + btns(t["o6_btn"]))
def O7(t):
    def pk(x):
        return ('<div class="card"><div class="row" style="border:0;padding-top:0"><b class="mono">%s</b><span class="pill on">%s</span></div>'
                '<div class="field mono">%s</div><p style="margin-top:10px">%s</p></div>' % x)
    return (_acct(t) + _nav(t, 3) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["o7_h"], t["o7_lede"])
            + pk(t["o7_v"]) + pk(t["o7_a"]) + '<p class="more">%s</p>' % t["o7_docs"])
def O8(t):
    ppl = [person(0, 0, "var(--accent)", "#c99a6e", "#2a1d17", "bun", .55), person(0, 0, "#4f7a62", "#b98a63", "#2a1d17", "cap", .55),
           person(0, 0, "#c0603f", "#e0b48a", "#2a1d17", "pigtails", .55)]
    rows = "".join('<div class="row"><div class="thumb"><svg width="40" height="40" viewBox="-20 -20 40 40" aria-hidden="true">%s</svg>'
                   '<div><div class="t">%s</div><div class="s">%s</div></div></div></div>' % (ppl[i], a, b) for i, (a, b) in enumerate(t["o8_m"]))
    return (_acct(t) + _nav(t, 4) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["o8_h"], t["o8_lede"])
            + '<div class="card">%s</div>' % rows
            + '<div class="card"><h2>%s</h2><div class="field mono">%s</div></div>' % (t["o8_inv"], t["o8_invv"])
            + '<div class="grow"></div>' + btns(t["o8_btn"]))

def L7(t):
    return (frm(t, APP, APP_MONO) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l7_h"], t["l7_lede"])
            + '<div class="card"><h2>%s</h2><div class="field">%s</div><h2 style="margin-top:14px">%s</h2><div class="field mono">%s</div></div>'
              % (t["l7_e"], t["l7_ev"], t["l7_s"], t["l7_sv"])
            + card(t["l7_c1h"], t["l7_c1p"], "key") + '<div class="grow"></div>' + btns(t["l7_btn"], t["l7_no"]))
def L8(t):
    return (frm(t, EDITOR, EDITOR[:2]) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["l8_h"], t["l8_lede"])
            + card(t["l8_c1h"], t["l8_c1p"], "two") + '<div class="grow"></div>' + btns(t["l8_btn"], t["l8_no"], key=True))
def L9(t):
    rows = "".join('<div class="row"><div><div class="t">%s%s</div><div class="s">%s</div></div>%s</div>'
                   % (a, ' <span class="pill on">%s</span>' % t["l9_now"] if i == 0 else "", b, "" if i == 0 else '<span class="s">%s</span>' % t["l9_end"])
                   for i, (a, b) in enumerate(t["l9_rows"]))
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["l9_h"], t["l9_lede"]) + '<div class="card">%s</div>' % rows
            + '<div class="grow"></div>' + btns(t["l9_btn"]).replace('class="btn"', 'class="btn ghost"'))
def _toggles(rows):
    return '<div class="card">%s</div>' % "".join(
        '<div class="row"><div><div class="t">%s</div>%s</div><span class="tog on"></span></div>' % (a, '<div class="s">%s</div>' % b if b else "")
        for a, b in rows)
def L10(t):
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["l10_h"], t["l10_lede"]) + _toggles(t["l10_rows"]) + '<p class="fine">%s</p>' % t["l10_ios"])
def O9(t):
    return (_acct(t) + _nav(t, -1) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["o9_h"], t["o9_lede"]) + _toggles(t["o9_rows"]))
def O10(t):
    import html as _h
    return ("<h1>%s</h1><p class='lede'>%s</p>" % (t["o10_h"], t["o10_lede"])
            + '<pre class="code">%s</pre>' % _h.escape(t["o10_code"])
            + card(t["o10_c1h"], t["o10_c1p"]) + card(t["o10_c2h"], t["o10_c2p"]))

def _etabs(t, on):
    return '<div class="tabs">%s</div>' % "".join('<span%s>%s</span>' % (' class="on"' if i == on else "", x) for i, x in enumerate(t["e_tabs"]))
def _esearch(t):
    return '<div class="field" style="display:flex;gap:8px;align-items:center;color:var(--ink-dim)">%s%s</div>' % (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>', t["e_search"])
def _badge(txt, on=True):
    return '<span class="pill%s">%s</span>' % (" on" if on else "", txt)
def _block(num, when, extra, done, t):
    return ('<div class="blk"><div class="cube"></div><div class="bt"><div class="t"><b class="mono">%s</b> · %s</div>'
            '<div class="s">%s</div><div class="chips" style="margin-top:6px">%s%s%s</div></div></div>'
            % (num, when, extra, _badge("✓ " + t["e_tsa"]), _badge("✓ " + t["e_wit"]), _badge("⛓ " + t["e_btc"]) if done else _badge(t["e_pend"], False)))
def _leg(h, p):
    return '<div class="row" style="display:block"><div class="t"><span style="color:var(--accent)">✓</span> %s</div><div class="s">%s</div></div>' % (h, p)
def _recs(t):
    c = t["e1_cols"]
    head = '<div class="row" style="border:0"><span class="s">%s</span><span class="s">%s</span><span class="s">%s</span></div>' % (c[0], c[1], c[2])
    rows = "".join('<div class="row"><div><div class="t"><b class="mono">%s</b> · %s</div><div class="s">%s</div><div class="s mono">%s</div></div><span class="s">›</span></div>' % (a, b, d, e)
                   for a, b, d, e in t["e1_rows"])
    return '<div class="card"><h2>%s</h2>%s</div>' % (t["e1_list"], rows)
def _clocks(t):
    return '<div class="card"><h2>%s</h2><p>%s</p>%s</div>' % (t["e1_clocks"], t["e1_clocksp"], "".join('<p class="s">%s</p>' % x for x in t["e1_clock_rows"]))
def E1(t):
    """B-Origin as built (redrawn 2026-11-07): a checked list of records, not an hourly block chain, and ⛔ no witness until one exists."""
    return (_etabs(t, 0) + _esearch(t) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e1_h"], t["e1_lede"])
            + '<div class="card">%s</div>' % _leg(t["e1_ok"], t["e1_okp"]) + _recs(t) + _clocks(t) + '<p class="more">%s</p>' % t["e1_how"])
def E2(t):
    kv = "".join("<dt>%s</dt><dd%s>%s</dd>" % (a, ' class="mono"' if i < 2 else "", b) for i, (a, b) in enumerate(t["e2_kv"]))
    an = "".join('<div class="row"><div class="t">%s</div><span class="s">✓ %s</span></div>' % (a, b) for a, b in t["e2_a"])
    return (_etabs(t, 0) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e2_h"], t["e2_lede"])
            + '<div class="card"><dl class="kv" style="margin:0">%s</dl></div>' % kv
            + '<div class="card"><h2>%s</h2>%s</div>' % (t["e2_anch"], an) + card(t["e2_c1h"], t["e2_c1p"], "log"))
def E3(t):
    kv = "".join("<dt>%s</dt><dd%s>%s</dd>" % (a, ' class="mono"' if i == 4 else "", b) for i, (a, b) in enumerate(t["e3_kv"]))
    path = '<svg width="100%%" height="46" viewBox="0 0 320 46" aria-hidden="true">%s</svg>' % "".join(
        '<rect x="%d" y="16" width="18" height="14" rx="3" fill="%s" stroke="var(--line-strong)"/>' % (6 + i * 26, "var(--accent)" if i in (0, 11) else "var(--surface-2)") for i in range(12))
    return (_etabs(t, 0) + "<h1 class='mono' style='font-size:20px'>%s</h1><p class='lede'>%s</p>" % (t["e3_h"], t["e3_lede"])
            + '<div class="card"><dl class="kv" style="margin:0">%s</dl></div>' % kv
            + '<div class="card"><h2>%s</h2><p>%s</p>%s<p class="more" style="color:var(--ink)">%s</p></div>' % (t["e3_proof"], t["e3_proofp"], path, t["e3_ok"])
            + card(t["e3_c1h"], t["e3_c1p"]))
def E4(t):
    a, b = t["e4_row"]
    return (_etabs(t, 0) + "<h1>%s</h1>" % t["e4_h"] + _esearch(t)
            + '<div class="card" style="margin-top:12px"><div class="thumb">%s<div class="t"><b>%s</b></div></div></div>' % (sunflower(48), t["e4_drop"])
            + '<h2 class="sh">%s</h2><div class="card"><div class="row" style="border:0;padding:0"><div><div class="t mono">%s</div><div class="s">%s</div></div><span class="s">›</span></div></div>' % (t["e4_res"], a, b)
            + '<p class="fine">%s</p>' % t["e4_fine"])
def E5(t):
    """The ledger as built (redrawn 2026-11-07): proofs only, a daily padded checkpoint, season 1's rule, the receipt box the width of its card."""
    tsa = "".join(_leg(x, "") for x in t["e5_tsa"])
    return (_etabs(t, 1) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e5_h"], t["e5_lede"])
            + '<div class="card">%s%s</div>' % (_leg(t["e5_l1h"], t["e5_l1p"]), _leg(t["e5_l2h"], t["e5_l2p"]))
            + '<div class="card"><h2>%s</h2><div class="t"><b>%s</b></div><p class="s">%s</p><p class="s">%s</p><p class="mono s">%s</p></div>' % (t["e5_seas"], t["e5_s1"], t["e5_s1p"], t["e5_rule"], t["e5_hash"])
            + '<div class="card"><h2>%s</h2><p class="s">%s</p>%s<div class="row" style="display:block"><div class="t">Bitcoin</div><div class="s">%s</div></div></div>' % (t["e5_clk"], t["e5_clkp"], tsa, t["e5_btc"])
            + '<div class="card"><h2>%s</h2><p>%s</p><div class="field mono" style="width:100%%;box-sizing:border-box;min-height:72px;color:var(--ink-dim)">{"index": …, "seal": "…", "origin": "log.333.eco/ledger", "sig": "…"}</div>%s</div>' % (t["e5_rc_h"], t["e5_rc_p"], btns(t["e5_rc_btn"]))
            + card(t["e5_c1h"], t["e5_c1p"], "log"))

def _cbadges(t):
    return "".join(_badge(x) for x in t["e6_b"])
def E6(t):
    rows = "".join('<div class="card"><div class="t"><b>%s</b></div><div class="s">%s · <span class="mono">%s</span></div>'
                   '<div class="chips" style="margin-top:8px">%s</div><div class="s mono" style="margin-top:6px">DOI %s</div></div>'
                   % (a, b, d, _cbadges(t), c) for a, b, c, d in t["e6_rows"])
    return (_etabs(t, 2) + _esearch(t) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e6_h"], t["e6_lede"])
            + '<h2 class="sh">%s</h2>' % t["e6_count"] + rows)
def E7(t):
    kv = "".join("<dt>%s</dt><dd class='mono'>%s</dd>" % (a, b) for a, b in t["e7_kv"])
    legs = "".join('<div class="row"><div><div class="t">✓ %s</div><div class="s">%s</div></div></div>' % (a, b) for a, b in t["e7_l"])
    return (_etabs(t, 2) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e7_h"], t["e7_lede"])
            + '<div class="card"><dl class="kv" style="margin:0">%s</dl></div>' % kv
            + '<div class="card"><h2>%s</h2>%s</div>' % (t["e7_legs"], legs) + card(t["e7_c1h"], t["e7_c1p"], "log"))

# desktop: the same content, laid out for a 1280-wide screen
def _rec_card(t):
    kv = "".join("<dt>%s</dt><dd%s>%s</dd>" % (a, ' class="mono"' if i == 4 else "", b) for i, (a, b) in enumerate(t["e3_kv"]))
    return '<div class="card"><h2>%s</h2><dl class="kv" style="margin:0">%s</dl></div>' % (t["e3_h"], kv)
def E1D(t):
    return (_etabs(t, 0) + '<div style="margin-top:16px">%s</div>' % _esearch(t)
            + '<div class="cols"><div><h1>%s</h1><p class="lede">%s</p><div class="card">%s</div>%s</div>'
              '<div style="padding-top:20px">%s%s</div></div>' % (t["e1_h"], t["e1_lede"], _leg(t["e1_ok"], t["e1_okp"]), _recs(t), _clocks(t), card(t["e2_c1h"], t["e2_c1p"], "log")))
def E2D(t):
    kv = "".join("<dt>%s</dt><dd%s>%s</dd>" % (a, ' class="mono"' if i < 2 else "", b) for i, (a, b) in enumerate(t["e2_kv"]))
    an = "".join('<div class="row"><div class="t">%s</div><span class="s">✓ %s</span></div>' % (a, b) for a, b in t["e2_a"])
    return (_etabs(t, 0) + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e2_h"], t["e2_lede"])
            + '<div class="cols"><div><div class="card"><dl class="kv" style="margin:0">%s</dl></div><div class="card"><h2>%s</h2>%s</div></div>'
              '<div>%s%s</div></div>' % (kv, t["e2_anch"], an, card(t["e2_c1h"], t["e2_c1p"], "log"), card(t["e3_c1h"], t["e3_c1p"])))
def E6D(t):
    th = "".join("<th>%s</th>" % x for x in t["e6_th"])
    tr = "".join('<tr><td><b>%s</b></td><td>%s</td><td class="mono">%s</td><td>✓</td><td>✓ 3</td><td class="mono">%s</td><td>✓</td></tr>' % (a, b, d, c)
                 for a, b, c, d in t["e6_rows"])
    return (_etabs(t, 2) + '<div style="margin-top:16px">%s</div>' % _esearch(t)
            + "<h1>%s</h1><p class='lede'>%s</p>" % (t["e6_h"], t["e6_lede"]) + '<h2 class="sh">%s</h2>' % t["e6_count"]
            + '<div class="card" style="padding:4px 12px"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)
            + card(t["e7_c1h"], t["e7_c1p"], "log"))
def _side(t, on, main):
    items = list(t["o_nav"]) + [t["o9_h"]]
    nav = "".join('<a class="%s">%s</a>' % ("on" if i == on else "", x) for i, x in enumerate(items))
    return _acct(t) + '<div class="side"><nav class="nav">%s</nav><div>%s</div></div>' % (nav, main)
def O4D(t):
    use = "".join('<div class="row"><div class="t">%s</div><b>%s</b></div>' % (a, b) for a, b in t["o4_use_i"])
    keys = "".join('<div class="row"><div><div class="t">%s</div><div class="s">%s</div></div></div>' % (a, b) for a, b in t["o5_k"])
    main = ("<h1>%s</h1>" % t["o4_h"]
            + '<div class="cols" style="grid-template-columns:1fr 1fr"><div class="card"><h2>%s</h2><div class="big">%s</div><p>%s</p></div>'
              '<div class="card"><h2>%s</h2>%s</div></div>' % (t["o4_cred"], t["o4_credv"], t["o4_credl"], t["o4_use"], use)
            + '<div class="card"><h2>%s</h2>%s</div>' % (t["o5_list"], keys) + '<div class="note">%s</div>' % t["o4_fine"])
    return _side(t, 0, main)
def O5D(t):
    tr = "".join('<tr><td><b>%s</b></td><td>%s</td><td style="text-align:right">%s</td></tr>' % (a, b, t["o5_revoke"]) for a, b in t["o5_k"])
    main = ("<h1>%s</h1>" % t["o5_h"]
            + '<div class="card" style="border-color:var(--accent)"><h2>%s</h2><div class="field mono">%s</div><p class="fine">%s</p></div>'
              % (t["o5_new"], t["o5_key"], t["o5_once"])
            + '<div class="card" style="padding:4px 12px"><table class="tbl"><tbody>%s</tbody></table></div>' % tr
            + '<button class="btn" style="width:auto;padding:12px 22px">%s</button>' % t["o5_btn"])
    return _side(t, 1, main)

SCREENS = [  # (id, page, title, render)
    ("L1", "login", "Log in", L1), ("L2", "login", "Make a passkey", L2), ("L3", "login", "Under 18", L3),
    ("L4", "login", "What a site may know", L4), ("L5", "login", "Logged in: add a second passkey", L5),
    ("L6", "login", "Your account", L6), ("L7", "login", "Other ways to log in", L7),
    ("L8", "login", "A text-message session can't sign", L8), ("L9", "login", "Log-ins and devices", L9), ("L10", "login", "Notifications", L10),
    ("S1", "sign", "Sign a file", S1), ("S2", "sign", "Signed", S2), ("S7", "sign", "What this record shows (sheet)", S7), ("S3", "sign", "Withdraw a record", S3),
    ("S4", "sign", "A device lost or stolen", S4), ("S5", "sign", "Bring your works back", S5),
    ("S6", "sign", "Dispute a record", S6),
    ("O1", "origin", "Check a file (B-Trace)", O1), ("O2", "origin", "Sign your own file", O2), ("O3", "origin", "Pricing", O3),
    ("O4", "origin", "Dashboard: overview · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O4), ("O5", "origin", "Dashboard: API keys · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O5),
    ("O6", "origin", "Dashboard: prepay credits · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O6), ("O7", "origin", "Dashboard: packages · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O7), ("O8", "origin", "Dashboard: team · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O8),
    ("O9", "origin", "Dashboard: notifications · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O9), ("O10", "origin", "Docs: B-Trace and B-Signal", O10),
    ("E1", "explorer", "Origin: the checkpoint chain", E1), ("E2", "explorer", "A checkpoint and its anchors", E2),
    ("E3", "explorer", "A record and its proof", E3), ("E4", "explorer", "Search by a dropped file", E4),
    ("E5", "explorer", "Ledger: proofs only", E5), ("E6", "explorer", "Corpus: every paper's timestamps", E6),
    ("E7", "explorer", "A paper and its four legs", E7),
]
PUBLIC = {"O1", "O2", "O3", "O10", "E1", "E2", "E3", "E4", "E5", "E6", "E7"}
DESKTOP = [  # (id, page, title, render) — drawn at 1280, English and Khmer
    ("E1D", "explorer", "Origin, desktop", E1D), ("E2D", "explorer", "A checkpoint, desktop", E2D), ("E6D", "explorer", "Corpus, desktop", E6D),
    ("O4D", "origin", "Dashboard overview, desktop · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O4D), ("O5D", "origin", "API keys, desktop · STALE: the live origin.333.eco/dashboard is the source (balance at billing.thonly.com)", O5D),
]
PUBLIC |= {"E1D", "E2D", "E6D"}  # public portal pages: a share button in the header (Default 8); auth pages get none

# The B-Registry screens live in registry_boards.py. Its language is set per render, and it reuses the one emblem helper.
R.heart, R.person = heart, person
DV.card, DV.btns, DV.spot, DV.heart, DV.person = card, btns, spot, heart, person
R.poh(EMBLEM)
def _in(render, lang):
    R.LANG[0] = lang
    return render()
def _r(render):
    return lambda t: _in(render, "km" if t is T["km"] else "en")
SCREENS = [(i, p, n, _r(f)) for i, p, n, f in R.SCREENS] + SCREENS
DESKTOP = [(i, p, n, _r(f)) for i, p, n, f in R.DESKTOP] + DESKTOP
PUBLIC |= R.PUBLIC
# developers.333.eco (A600): its screens take (t, d), d = its own copy in the board's language
def _dv(f):
    return lambda t: f(t, DV.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _dv(f)) for i, p, n, f in DV.SCREENS]
DESKTOP += [(i, p, n, _dv(f)) for i, p, n, f in DV.DESKTOP]
PUBLIC |= DV.PUBLIC
# B-Link at B.333.eco and the one storage.333.eco page (A493, A639): the same (t, d) shape
BL.card, BL.btns, BL.spot, BL.heart, BL.person = card, btns, spot, heart, person
def _bl(f):
    return lambda t: f(t, BL.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _bl(f)) for i, p, n, f in BL.SCREENS]
PUBLIC |= BL.PUBLIC
# Keep a copy at origin.333.eco (storage M4 = B-Origin M6, sign.333.eco SPEC §10c-bis): the same (t, d) shape
KP.card, KP.btns, KP.spot, KP.heart, KP.person, KP.sunflower = card, btns, spot, heart, person, sunflower
def _kp(f):
    return lambda t: f(t, KP.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _kp(f)) for i, p, n, f in KP.SCREENS]
PUBLIC |= KP.PUBLIC
# Giving a kept file at origin.333.eco (A652, sign.333.eco SPEC §10c-ter): the same (t, d) shape
GV.card, GV.btns, GV.spot, GV.heart, GV.person, GV.sunflower, GV.qr = card, btns, spot, heart, person, sunflower, R._qr
def _gv(f):
    return lambda t: f(t, GV.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _gv(f)) for i, p, n, f in GV.SCREENS]
PUBLIC |= GV.PUBLIC
# Marks that point at origin.333.eco (A701, sign.333.eco SPEC §10f): the same (t, d) shape
MK.card, MK.btns, MK.spot, MK.heart, MK.person, MK.sunflower = card, btns, spot, heart, person, sunflower
def _mk(f):
    return lambda t: f(t, MK.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _mk(f)) for i, p, n, f in MK.SCREENS]
PUBLIC |= MK.PUBLIC
# legal.333.eco and the explorer's Legal tab (A709, legal.333.eco SPEC.md): the same (t, d) shape
LG.card, LG.btns, LG.spot, LG.heart, LG.person = card, btns, spot, heart, person
def _lg(f):
    return lambda t: f(t, LG.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _lg(f)) for i, p, n, f in LG.SCREENS]
PUBLIC |= LG.PUBLIC
LGIDS = {s[0] for s in LG.SCREENS}
DESKTOP += [(i, p, n, _lg(f)) for i, p, n, f in LG.DESKTOP]
LGIDS |= {s[0] for s in LG.DESKTOP}
PH.card, PH.btns, PH.spot, PH.heart, PH.person, PH.EMBLEM = card, btns, spot, heart, person, EMBLEM
def _ph(f):
    return lambda t: f(t, PH.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _ph(f)) for i, p, n, f in PH.SCREENS]
PUBLIC |= PH.PUBLIC
PHIDS = {s[0] for s in PH.SCREENS}  # the B-PoH app: a NATIVE frame of its own (poh_boards.page), never the web header and footer
# B-Mail thanks (A607 phase 3): the same (t, d) shape; each board takes the header and footer of the live host it extends (BT.HOST)
BT.card, BT.btns, BT.spot, BT.heart, BT.person = card, btns, spot, heart, person
def _bt(f):
    return lambda t: f(t, BT.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _bt(f)) for i, p, n, f in BT.SCREENS]
PUBLIC |= BT.PUBLIC
BTIDS = {s[0] for s in BT.SCREENS}
# Parent-paid @names for people under 18 (A757 phase 2): 333.eco's logged-in Settings, a frame of their own (Y.page: share · bell · menu,
# the language in Settings, the live footer); the same (t, d) shape. The registry's own rules (R.check) run on them too.
Y.heart, Y.person, Y.MARK, Y.QR = heart, person, R.brandmark(EMBLEM), R._qr
def _y(f):
    return lambda t: f(t, Y.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _y(f)) for i, p, n, f in Y.SCREENS]
PUBLIC |= Y.PUBLIC
# The kinship layer at login.333.eco (A759 phase 2): login's live frame (N.page: the bell, Log out, EN | ខ្មែរ, the page strip with Family,
# the live footer; sign.333.eco's Confirm frame on the press boards); the same (t, d) shape. Its own rules (N.check) run on every board.
N.heart, N.person, N.MARK = heart, person, mark()
N.selftest()
def _n(f):
    return lambda t: f(t, N.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _n(f)) for i, p, n, f in N.SCREENS]
PUBLIC |= N.PUBLIC
# B-Agreement (A616 phase 2): four surfaces (the composer, Sign's press page, login's age question, explorer's tab), each board in the frame
# of its own host (AG.page); its own stylesheet, agreement.css, so adding it changes no other board. Its rules (AG.check) run on every board.
AG.heart, AG.person, AG.MARK, AG.SHARE, AG.QR, AG.EMBLEM = heart, person, mark(), SHARE, R._qr, EMBLEM
AG.selftest()
AG.coverage()
def _ag(f):
    return lambda t: f(t, AG.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _ag(f)) for i, p, n, f in AG.SCREENS]
DESKTOP += [(i, p, n, _ag(f)) for i, p, n, f in AG.DESKTOP]
# B-Studio's presses on sign.333.eco (A801, drawn before built): sign's own frame (BS.page), its live words copied and cited, only B-Studio's
# lines new; its rules (BS.check, with a self-test that plants every breach first) run on every board. Its stylesheet is agreement.css, unchanged.
BS.MARK = mark()
BS.selftest()
def _bs(f):
    return lambda t: f(t, BS.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _bs(f)) for i, p, n, f in BS.SCREENS]
# B-Vault on sign.333.eco (A796 M1, drawn before built): sign's own frame (VB.page), its live words copied and cited, the rest new;
# its rules (VB.check, with a self-test that plants every breach first) run on every board. Its stylesheet is agreement.css, unchanged.
VB.MARK = mark()
VB.selftest()
def _vb(f):
    return lambda t: f(t, VB.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _vb(f)) for i, p, n, f in VB.SCREENS]
# news.333.eco (SPEC draft 2, founder 2026-12-21 "approve all"): the public What's New, drawn before it is built.
NW.selftest()
def _nw(f):
    return lambda t: f(t, NW.DT["km" if t is T["km"] else "en"])
SCREENS += [(i, p, n, _nw(f)) for i, p, n, f in NW.SCREENS]
DESKTOP += [(i, p, n, _nw(f)) for i, p, n, f in NW.DESKTOP]
PUBLIC |= NW.PUBLIC


def page(sid, render, lang, dark=False, desk=False):
    t = T[lang]
    if sid in PHIDS:
        return PH.page(sid, render(t), t, "km" if lang == "km" else "en", dark)
    if sid in AG.IDS:
        return AG.page(sid, render(t), t, "km" if lang == "km" else "en", dark, desk)
    if sid in BS.IDS:
        return BS.page(sid, render(t), t, "km" if lang == "km" else "en", dark)
    if sid in VB.IDS:
        return VB.page(sid, render(t), t, "km" if lang == "km" else "en", dark)
    if sid in NW.IDS:
        body = render(t).replace("℠", '<span class="sm">℠</span>')
        foot = NW.DT["km" if lang == "km" else "en"]["foot"]
        NW.check(sid, body + "<footer>" + foot + "</footer>")
        assert not re.search(r"\bsign[\s-]?in\b", body, re.I), "%s: 'sign in' is barred (Default 10)" % sid
        themes = "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(t["theme"]))
        langs = "".join('<span%s>%s</span>' % (' class="on"' if (i == 0) == (lang == "en") else "", x) for i, x in enumerate(t["lang"]))
        prod = NW.DT["km" if lang == "km" else "en"]["prod"]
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
</head>
<body>
%s<div class="app">
<header><span class="hl">%s <span class="prod">%s</span></span><span class="hr"><span class="seg">%s</span>%s</span></header>
%s
<footer><span>%s</span><span class="seg">%s</span></footer>
</div>
</body>
</html>
""" % ("km" if lang == "km" else "en", "km" if lang == "km" else "en", " dark" if dark else "", " desk" if desk else "", 1280 if desk else W, sid,
       '<div class="band">%s</div>' % t["band"] if t["band"] else "", mark(), prod,
       langs, ('<span class="sharebtn" aria-label="%s">%s</span>' % (t["o_share"], SHARE)) if sid in PUBLIC else "", body, foot, themes))
    if sid in N.IDS:
        body = render(t)
        assert "notar" not in body.lower(), "%s: 'notary' is barred in public copy" % sid
        return N.page(sid, body, t, "km" if lang == "km" else "en", dark)
    if sid in Y.IDS:
        body = render(t)
        R.check(sid, body)
        assert not re.search(r"\bsign[\s-]?in\b", body, re.I), "%s: 'sign in' is barred (Default 10)" % sid
        return Y.page(sid, body, t, "km" if lang == "km" else "en", dark)
    body = render(t).replace("℠", '<span class="sm">℠</span>')
    # Each screen's footer names its OWN origin (SPEC §0): Log in → login.333.eco · Sign → sign.333.eco · portal → origin.333.eco (⛔ never "B": B.333.eco is B-Link, A601)
    host = {"L": "login.333.eco", "O": "origin.333.eco", "K": "origin.333.eco", "G": "origin.333.eco", "M": "origin.333.eco", "E": "explorer.333.eco", "D": "developers.333.eco"}.get(sid[0], "sign.333.eco")
    foot = t["e_foot"] if sid.startswith("E") else t["foot"].replace("sign.333.eco", host, 1)
    dv = sid[0] == "D" or sid == "L11"
    if dv:
        DV.check(sid, body)
        if sid[0] == "D":
            foot = DV.DT["km" if lang == "km" else "en"]["foot"]
    if sid[0] == "K":
        KP.check(sid, body)
    if sid[0] == "G":
        GV.check(sid, body)
    if sid[0] == "M":
        MK.check(sid, body)
    if sid[0] == "T":
        foot = LG.DT["km" if lang == "km" else "en"]["foot"]
    if sid in LGIDS:
        LG.check(sid, body + "<footer>" + foot + "</footer>")  # the footer is checked too: a planted footer claim once passed
    bl = sid[0] == "B" or sid.startswith("ST")
    if bl:
        BL.check(sid, body)
        foot = BL.DT["km" if lang == "km" else "en"]["sfoot" if sid.startswith("ST") else "foot"]
    if sid in BTIDS:
        foot = BT.foot(sid, "km" if lang == "km" else "en", R.FOOT[1 if lang == "km" else 0])
        BT.check(sid, body + "<footer>" + foot + "</footer>")  # the footer is checked too
    assert not re.search(r"\bsign[\s-]?in\b", body, re.I), "%s: 'sign in' is barred (Default 10)" % sid
    assert "notar" not in body.lower(), "%s: 'notary' is barred in public copy" % sid
    registry = sid[0] == "R"
    if registry:
        R.check(sid, body)
        foot = R.FOOT[1 if lang == "km" else 0]
    themes = "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(t["theme"]))
    langs = "".join('<span%s>%s</span>' % (' class="on"' if (i == 0) == (lang == "en") else "", x) for i, x in enumerate(t["lang"]))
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
</head>
<body>
%s<div class="app">
<header><span class="hl">%s</span><span class="hr"><span class="seg">%s</span>%s</span></header>
%s
<footer><span>%s</span><span class="seg">%s</span></footer>
</div>
</body>
</html>
""" % ("km" if lang == "km" else "en", "km" if lang == "km" else "en", " dark" if dark else "", " desk" if desk else "", 1280 if desk else W, sid,
       '<div class="band">%s</div>' % t["band"] if t["band"] else "", BT.mark(sid, "km" if lang == "km" else "en", R.brandmark(EMBLEM), mark()) if sid in BTIDS else R.brandmark(EMBLEM) if registry else mark() + (' <span class="prod">%s</span>' % t["o_prod"] if sid[0] in ("O", "K", "G") else (' <span class="prod">%s</span>' % t["e_prod"] if sid.startswith("E") else (' <span class="prod">%s</span>' % DV.DT["km" if lang == "km" else "en"]["prod"] if sid[0] == "D" else (' <span class="prod">%s</span>' % BL.DT["km" if lang == "km" else "en"]["prod"] if sid[0] == "B" else (' <span class="prod">%s</span>' % LG.DT["km" if lang == "km" else "en"]["prod"] if sid[0] == "T" else ""))))),
       langs, ('<span class="sharebtn" aria-label="%s">%s</span>' % (t["o_share"], SHARE)) if sid in PUBLIC else "", body, foot, themes))


def main():
    css = brand_css(CSS + R.CSS + DV.CSS + BL.CSS + KP.CSS + GV.CSS + MK.CSS + LG.CSS + PH.CSS + BT.CSS + Y.CSS + N.CSS + NW.CSS) + motion()
    io.open(os.path.join(HERE, "board.css"), "w", encoding="utf-8").write(css)
    AG.write_css(HERE)  # agreement.css, B-Agreement's own (its boards stamp its own hash)
    import hashlib
    cssv = hashlib.sha256(css.encode()).hexdigest()[:8]
    hpath = os.path.join(HERE, "heights.json")  # measured by measure.py; a frame is max(844, its content)
    hts = json.load(io.open(hpath)) if os.path.exists(hpath) else {}
    def hh(f): return max(H, int(hts.get(f, H)))
    tall_en = max([H] + [int(v) for k, v in hts.items() if not k.endswith("Km.html") and not k.startswith(("LIB", "RD"))])  # the library has lanes of its own
    tall_km = max([H] + [int(v) for k, v in hts.items() if k.endswith("Km.html") and not k.startswith(("LIB", "RD"))])
    boards, col = [], {"registry": 0, "login": 0, "sign": 0, "origin": 0, "explorer": 0, "developers": 0, "blink": 0, "legal": 0, "poh": 0, "bmail": 0, "minors": 0, "kinship": 0, "agreement": 0, "bskill": 0, "vault": 0, "news": 0}
    pages = [{"id": "registry", "name": "B-Registry℠"}, {"id": "login", "name": "Log in with HeartBank®"}, {"id": "sign", "name": "Sign with HeartBank®"}, {"id": "origin", "name": "origin.333.eco"}, {"id": "explorer", "name": "explorer.333.eco"}, {"id": "developers", "name": "developers.333.eco"}, {"id": "blink", "name": "B-Link · B.333.eco"}, {"id": "legal", "name": "legal.333.eco"}, {"id": "poh", "name": "B-PoH℠ app (Android)"}, {"id": "bmail", "name": "B-Mail thanks"}, {"id": "minors", "name": "333.eco · @names paid by a parent (A757)"}, {"id": "kinship", "name": "login.333.eco · Family, the kinship layer (A759)"}, {"id": "forest", "name": "humankind.333.eco · Forest of Humankind (A763)"}, {"id": "agreement", "name": "B-Agreement℠ · agreement.333.eco, the press, the age question, the explorer tab (A616)"}, BS.PAGE, VB.PAGE, {"id": "news", "name": "news.333.eco"}, {"id": "library", "name": "corpus.333.eco"}, {"id": "library-reader", "name": "corpus.333.eco, the reader"}]
    rowy = {"en": 0, "km": tall_en + 160}
    for sid, pg, title, render in SCREENS:
        for lang in ("en", "km"):
            f = "%s%s.html" % (sid, "" if lang == "en" else "Km")
            io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(page(sid, render, lang).replace("@CSSV@", cssv))
            boards.append({"file": f, "page": pg, "title": "%s · %s, %s" % (sid, title, "English" if lang == "en" else "Khmer"),
                           "w": W, "h": hh(f), "x": col[pg] * (W + 80), "y": rowy[lang]})
        col[pg] += 1
    dk = {}
    for sid, pg in (("R1", "registry"), ("L1", "login"), ("S1", "sign"), ("E1", "explorer"), ("D1", "developers"), ("B1", "blink"), ("K1", "origin"), ("G7", "origin"), ("M4", "origin"), ("T2", "legal"), ("P6", "poh"), ("CS2", "bmail"), ("Y10", "minors"), ("N13", "kinship"), ("N56", "kinship")) + tuple((x, "agreement") for x in AG.DARK) + tuple((x, "bskill") for x in BS.DARK) + tuple((x, "vault") for x in VB.DARK) + tuple((x, "news") for x in NW.DARK):  # one dark pass per surface (Default 6)
        f = "%sDark.html" % sid
        render = dict((s[0], s[3]) for s in SCREENS)[sid]
        io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(page(sid, render, "en", dark=True).replace("@CSSV@", cssv))
        boards.append({"file": f, "page": pg, "title": "%s · dark pass, English" % sid, "w": W, "h": hh(f),
                       "x": dk.get(pg, 0) * (W + 80), "y": rowy["km"] + tall_km + 160})
        dk[pg] = dk.get(pg, 0) + 1  # a surface with two dark passes (origin: K1 and the gift page G7) sets them side by side
    # below the dark-pass row, by its TALLEST measured board (a dark board taller than H once ran under the desktop row)
    tall_dark = max([H] + [b["h"] for b in boards if b["file"].endswith("Dark.html")])
    ydesk = rowy["km"] + tall_km + 160 + tall_dark + 160
    # the Khmer desktop row sits below the TALLEST English desktop board, never a fixed 1100
    tall_desk_en = max([800] + [int(hts.get("%s.html" % d[0], 800)) for d in DESKTOP])
    dcol = {"registry": 0, "explorer": 0, "origin": 0, "developers": 0, "legal": 0, "agreement": 0, "news": 0}
    for sid, pg, title, render in DESKTOP:
        for lang in ("en", "km"):
            f = "%s%s.html" % (sid, "" if lang == "en" else "Km")
            io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(page(sid, render, lang, desk=True).replace("@CSSV@", cssv))
            boards.append({"file": f, "page": pg, "title": "%s · %s, %s" % (sid, title, "English" if lang == "en" else "Khmer"),
                           "w": 1280, "h": max(800, int(hts.get(f, 800))), "x": dcol[pg] * (1280 + 120), "y": ydesk + (0 if lang == "en" else tall_desk_en + 160)})
        dcol[pg] += 1
    # The Forest of Humankind (A763): drawn by humankind.333.eco's own scene.js and page (forest_boards.py), a frame of its own.
    F.selftest()
    fx = {"en": 0, "km": 0, "dark": 0, "desk": 0}
    tall_f = max([H] + [int(v) for k, v in hts.items() if k.startswith("F") and not k.startswith("F1D") and not k.startswith("F6D")])
    for f, title, html, w in F.boards():
        io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(html)
        lane = "desk" if w == 1280 else "dark" if f.endswith("Dark.html") else "km" if f.endswith("Km.html") else "en"
        y = {"en": 0, "km": tall_f + 160, "dark": 2 * (tall_f + 160), "desk": 3 * (tall_f + 160)}[lane]
        x = fx[lane] * ((1280 + 120) if w == 1280 else (W + 80))
        boards.append({"file": f, "page": "forest", "title": title, "w": w, "h": max(844 if w != 1280 else 800, int(hts.get(f, 844))), "x": x, "y": y})
        fx[lane] += 1
    # corpus.333.eco's library (A858): its own stylesheet, page function and lanes (library_boards.py), so nothing else moves with it.
    LIB.selftest()
    lib = LIB.boards(); lanes = {}
    for f, title, html, w, lane in lib:
        lanes[lane] = max(lanes.get(lane, 800), int(hts.get(f, 844)))
    ly, y = {}, 0
    for lane in ("en", "km", "dark", "desk", "deskkm"):
        ly[lane] = y; y += lanes[lane] + 160
    lx = {}
    for f, title, html, w, lane in lib:
        io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(html)
        boards.append({"file": f, "page": "library", "title": title, "w": w, "h": max(844 if w != 1280 else 800, int(hts.get(f, 844))), "x": lx.get(lane, 0), "y": ly[lane]})
        lx[lane] = lx.get(lane, 0) + w + (120 if w == 1280 else 80)
    # the reader (A858, M3): a frame of its own, laid out as the library is
    RD.selftest()
    rd = RD.boards(); y = 0
    for lane in ("en", "km", "dark", "desk", "deskkm"):
        x, tall = 0, 800
        for f, title, html, w, _ in (b for b in rd if b[4] == lane):
            io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(html)
            h = max(844 if w != 1280 else 800, int(hts.get(f, 844))); tall = max(tall, h)
            boards.append({"file": f, "page": "library-reader", "title": title, "w": w, "h": h, "x": x, "y": y})
            x += w + (120 if w == 1280 else 80)
        y += tall + 160
    canvas = {"pages": pages, "artboards": boards, "annotations": [], "launch": {"page": "registry", "view": "canvas"}}
    io.open(os.path.join(HERE, "canvas.json"), "w", encoding="utf-8").write(json.dumps(canvas, ensure_ascii=False, indent=1))
    print("%d artboards written · board.css v=%s" % (len(boards), cssv))


if __name__ == "__main__":
    main()
