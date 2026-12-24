"""The corpus landing page's drawings: an amethyst cluster behind the shelf, letters rising in its light, and small scenes.
Computed, never traced. No person and no heart anywhere."""
import math, random

V = ["#f7ecff", "#dcbcfa", "#b98be6", "#9966cc", "#7440ad", "#4c2488", "#301463"]


def _mix(a, b, k):
    f = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * k) for x, y in zip(f(a), f(b)))


def crystal():
    """Hexagonal points, the way amethyst grows: three visible sides and a three-faced tip, lit from inside."""
    pts = [(-118, 150, 46, -25, .55), (112, 168, 50, 22, .5), (-70, 232, 58, -13, .35), (66, 246, 60, 12, .3), (-158, 92, 34, -38, .7), (156, 100, 36, 35, .65),
           (0, 326, 84, -2, 0), (-34, 128, 44, -9, .1), (40, 142, 48, 9, .05), (96, 84, 34, 20, .2), (-92, 78, 32, -21, .25)]
    o = ['<svg class="crystal" viewBox="0 0 470 560" aria-hidden="true"><defs>',
         '<radialGradient id="cg"><stop offset="0" stop-color="#fff3ff" stop-opacity=".95"/><stop offset=".22" stop-color="#e6c4ff" stop-opacity=".6"/><stop offset=".55" stop-color="#a866e6" stop-opacity=".25"/><stop offset="1" stop-color="#7a3cc0" stop-opacity="0"/></radialGradient><radialGradient id="cr" gradientUnits="userSpaceOnUse" cx="235" cy="260" r="255"><stop offset=".2" stop-color="#f6e2ff" stop-opacity=".34"/><stop offset="1" stop-color="#f6e2ff" stop-opacity="0"/></radialGradient></defs>',
         '<circle cx="235" cy="225" r="232" fill="url(#cg)"/>']
    for i, a in enumerate(range(-78, 79, 12)):  # light, not lines: long thin wedges
        r = math.radians(a); L = 250 if i % 2 else 205
        x, y = 235 + math.sin(r) * L, 260 - math.cos(r) * L; s = .02 + i % 3 * .012
        o.append('<path d="M235 260L%.0f %.0fL%.0f %.0fZ" fill="url(#cr)"/>' % (235 + math.sin(r - s) * L, 260 - math.cos(r - s) * L, 235 + math.sin(r + s) * L, 260 - math.cos(r + s) * L))
    for x, h, w, t, dk in pts:
        c = [_mix(v, "#5a21a8", dk) for v in V]; a, b, m = -w / 2, w / 2, w * .16; tip = h; sh = h - w * .82
        P = lambda *p: " ".join("%.1f,%.1f" % (u, -v) for u, v in p)
        o.append('<g transform="translate(%d 400) rotate(%d)">' % (235 + x, t))
        for poly, col in (((a, -160), (-m, -160), (-m, sh - w * .16), (a, sh)), c[2]), (((-m, -160), (b * .5, -160), (b * .5, sh - w * .2), (-m, sh - w * .16)), c[3]), (((b * .5, -160), (b, -160), (b, sh), (b * .5, sh - w * .2)), c[5]), \
                (((a, sh), (-m, sh - w * .16), (w * .04, tip)), c[0]), (((-m, sh - w * .16), (b * .5, sh - w * .2), (w * .04, tip)), c[1]), (((b * .5, sh - w * .2), (b, sh), (w * .04, tip)), c[4]):
            o.append('<polygon points="%s" fill="%s"/>' % (P(*poly), col))
        o.append('<polygon points="%s" fill="#fff" opacity=".32"/>' % P((a + w * .1, h * .1), (a + w * .17, h * .1), (a + w * .17, sh * .86), (a + w * .1, sh * .92)))
        o.append("</g>")
    return "".join(o) + "</svg>"


def motes(desk):
    """Letters from the scripts the library is written in, rising in the light."""
    r = random.Random(7); L = list("aeghknrsty") + ["ā", "ñ", "ṭ", "ក", "ខ", "ធ", "ម", "ស", "&", "?", "“"]; o = []
    for i in range(30 if desk else 15):
        x = r.uniform(62, 97) if desk else r.uniform(30, 96); y = r.uniform(4, 52) if desk else r.uniform(48, 60)
        o.append('<i style="left:%.1f%%;top:%.1f%%;font-size:%dpx;opacity:%.2f;transform:rotate(%ddeg)">%s</i>' % (x, y, r.choice((12, 14, 16, 20, 28)), r.uniform(.16, .5), r.randint(-24, 24), L[i % len(L)]))
    return '<div class="motes" aria-hidden="true">%s</div>' % "".join(o)


def _s(body, vb="0 0 160 110"):
    return '<svg viewBox="%s" aria-hidden="true">%s</svg>' % (vb, body)


def _lines(x, y, ws, col="#b79bd8", gap=9, h=3):
    return "".join('<rect x="%s" y="%s" width="%s" height="%s" rx="1.5" fill="%s"/>' % (x, y + i * gap, w, h, col) for i, w in enumerate(ws))


SHELF = {
    # an open book whose right page holds a drawing
    "research": _s('<path d="M80 28C64 18 40 16 18 20v66c22-4 46-2 62 8 16-10 40-12 62-8V20c-22-4-46-2-62 8z" fill="#4a2a86"/><path d="M80 24C66 15 44 13 24 17v62c20-4 42-2 56 7z" fill="#fff"/><path d="M80 24c14-9 36-11 56-7v62c-20-4-42-2-56 7z" fill="#f1e6fd"/>' + _lines(33, 32, (36, 32, 36, 26, 34)) + '<circle cx="109" cy="44" r="14" fill="none" stroke="#7a46b4" stroke-width="3"/><path d="M95 66l28-34M109 30v28M95 44h28" stroke="#7a46b4" stroke-width="2"/>'),
    # a pen and the line it just wrote
    "essays": _s('<rect x="30" y="14" width="82" height="86" rx="5" fill="#fff" stroke="#d9c4f0" stroke-width="2"/><path d="M42 36c8-9 12 8 20 0s12 7 20 0 10 5 16 0M42 54c8-9 12 8 20 0s10 5 17 0" fill="none" stroke="#7a46b4" stroke-width="3" stroke-linecap="round"/><g transform="rotate(38 96 66)"><rect x="89" y="4" width="15" height="48" rx="7" fill="#4a2a86"/><rect x="89" y="40" width="15" height="6" fill="#e8c97a"/><path d="M90 52h13l-6.500 22z" fill="#e8c97a"/><path d="M96.500 58v14" stroke="#4a2a86" stroke-width="1.500"/></g>'),
    # a signpost: where we stand
    "positions": _s('<path d="M20 98c20-12 96-14 120 0z" fill="#d3b4ee"/><rect x="76" y="14" width="8" height="82" rx="3" fill="#5d2566"/><path d="M42 22h62l14 11-14 11H42z" fill="#8a3f98"/><path d="M118 50H62L48 60l14 10h56z" fill="#5d2566"/>' + _lines(54, 31, (42,), "#fbe9ff", h=4) + _lines(70, 58, (38,), "#e0a9e6", h=4)),
    # four parts, each holding the next
    "white": _s('<rect x="38" y="13" width="42" height="42" rx="4" fill="#9966cc"/><rect x="80" y="13" width="42" height="42" rx="4" fill="#c9a6ec"/><rect x="38" y="55" width="42" height="42" rx="4" fill="#5d3399"/><rect x="80" y="55" width="42" height="42" rx="4" fill="#7a46b4"/>'
                '<circle cx="86" cy="34" r="8" fill="#9966cc"/><circle cx="101" cy="61" r="8" fill="#c9a6ec"/><circle cx="74" cy="76" r="8" fill="#7a46b4"/><circle cx="59" cy="49" r="8" fill="#5d3399"/>'),
    # a letter, sealed with plain wax
    "letters": _s('<rect x="24" y="24" width="112" height="70" rx="6" fill="#c9a6ec"/><path d="M24 90l44-36h24l44 36" fill="#b78fe0"/><path d="M24 30c0-4 3-6 6-6h100c3 0 6 2 6 6L84 65c-3 2-5 2-8 0z" fill="#ebdffa"/><circle cx="80" cy="62" r="13" fill="#6b2a8c"/><circle cx="80" cy="62" r="8.500" fill="none" stroke="#c98fe0" stroke-width="2"/>'),
    # a prediction written down, beside the test that could break it
    "program": _s('<rect x="22" y="20" width="62" height="78" rx="5" fill="#fff" stroke="#d9c4f0" stroke-width="2"/>' + _lines(33, 34, (40, 34, 40, 24)) + '<rect x="33" y="76" width="12" height="12" rx="3" fill="none" stroke="#7a46b4" stroke-width="2"/><rect x="51" y="76" width="12" height="12" rx="3" fill="none" stroke="#7a46b4" stroke-width="2"/><path d="M104 18h22M109 18v28L92 86c-3 7 1 12 8 12h30c7 0 11-5 8-12l-17-40V18" fill="#f6eeff" stroke="#7440ad" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M99 74h32l6 14c2 4 0 7-5 7H98c-5 0-7-3-5-7z" fill="#9966cc"/><circle cx="110" cy="66" r="3" fill="#c9a6ec"/><circle cx="119" cy="56" r="2.200" fill="#c9a6ec"/>'),
}


def _print(x, y, seed, odd=None):
    r = random.Random(seed); C = ["#4a2a86", "#9966cc", "#c9a6ec", "#ebdffa", "#7a46b4"]; o = []
    for i in range(24):
        o.append('<rect x="%d" y="%d" width="13" height="13" rx="3" fill="%s"/>' % (x + i % 6 * 16, y + i // 6 * 16, r.choice(C)))
    return "".join(o)


CHECK = {
    # one letter changed, a wholly different code
    "print": _s('<rect x="38" y="20" width="104" height="66" rx="8" fill="#fff"/>' + _lines(50, 34, (78, 66)) + '<rect x="50" y="52" width="52" height="3" rx="1.500" fill="#b79bd8"/><rect x="50" y="61" width="70" height="3" rx="1.500" fill="#b79bd8"/>' + _print(43, 100, 3)
                + '<rect x="178" y="20" width="104" height="66" rx="8" fill="#fff"/>' + _lines(190, 34, (78, 66)) + '<rect x="190" y="50" width="12" height="7" rx="2" fill="#d14a9a"/><rect x="206" y="52" width="36" height="3" rx="1.500" fill="#b79bd8"/><rect x="190" y="61" width="70" height="3" rx="1.500" fill="#b79bd8"/>' + _print(183, 100, 11), "0 0 320 180"),
    # a sheet pressed into one block of a chain
    "date": _s("".join('<g transform="translate(%d 104)"><path d="M0 14L26 0l26 14v30L26 58 0 44z" fill="%s"/><path d="M0 14l26 14 26-14L26 0z" fill="%s"/><path d="M26 28v30l26-14V14z" fill="%s"/></g>' % (x, a, b, c) for x, a, b, c in ((22, "#7a46b4", "#c9a6ec", "#4a2a86"), (98, "#7a46b4", "#c9a6ec", "#4a2a86"), (174, "#c08a1e", "#ffe3a0", "#8a5d08"), (250, "#7a46b4", "#c9a6ec", "#4a2a86"))) + "".join('<path d="M%d 134h22" stroke="#9966cc" stroke-width="5" stroke-linecap="round"/>' % x for x in (75, 151, 227))
                + '<rect x="162" y="16" width="76" height="62" rx="7" fill="#fff"/>' + _lines(174, 29, (52, 44, 52)) + '<path d="M200 80v18M192 91l8 9 8-9" fill="none" stroke="#c08a1e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>', "0 0 320 180"),
    # the same paper kept in a second building
    "copy": _s('<rect x="34" y="44" width="78" height="98" rx="8" fill="#fff"/>' + _lines(47, 62, (52, 44, 52, 38, 52, 30)) + '<path d="M126 92h34M150 82l11 10-11 10" fill="none" stroke="#7a46b4" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M180 66l53-36 53 36z" fill="#4a2a86"/><rect x="186" y="70" width="94" height="8" fill="#9966cc"/><rect x="186" y="78" width="94" height="66" fill="#ebdffa"/><rect x="178" y="144" width="110" height="10" rx="3" fill="#4a2a86"/>' + "".join('<rect x="%d" y="78" width="9" height="66" fill="#b78fe0"/>' % x for x in (192, 265)) + '<rect x="212" y="90" width="42" height="54" rx="4" fill="#fff"/>' + _lines(219, 100, (28, 23, 28, 18)), "0 0 320 180"),
}

# a question, and the paper that comes back with its own words
CHAT = _s('<rect x="8" y="8" width="444" height="344" rx="28" fill="#fff"/><rect x="8" y="8" width="444" height="44" rx="22" fill="#e6d6f7"/><circle cx="34" cy="30" r="6" fill="#b78fe0"/><circle cx="54" cy="30" r="6" fill="#c9a6ec"/><circle cx="74" cy="30" r="6" fill="#dcc6f3"/>'
          '<rect x="150" y="72" width="278" height="64" rx="22" fill="#4b1f86"/>' + _lines(174, 92, (228, 160), "#d9bdf6", 16, 6)
          + '<rect x="32" y="160" width="330" height="166" rx="22" fill="#f1e8fb"/>' + _lines(56, 182, (250, 190), "#b79bd8", 16, 6)
          + '<rect x="56" y="222" width="282" height="80" rx="12" fill="#fff"/><rect x="56" y="222" width="7" height="80" rx="3" fill="#9966cc"/>' + _lines(80, 240, (216, 234, 170), "#7a46b4", 15, 5) + '<rect x="80" y="284" width="86" height="6" rx="3" fill="#d6c3ec"/>'
          + '<g transform="rotate(8 398 250)"><rect x="372" y="176" width="52" height="150" rx="5" fill="#7a46b4"/><rect x="372" y="176" width="13" height="150" fill="#5b2f94"/><path d="M372 194h52M372 199h52M372 304h52M372 309h52" stroke="#e8d2ff" stroke-width="2"/></g>', "0 0 460 360")

# a gap on the shelf
GAP = _s('<rect x="18" y="126" width="204" height="10" rx="3" fill="#9966cc"/>' + "".join('<rect x="%d" y="%d" width="%d" height="%d" rx="2" fill="%s"/>' % (x, 126 - h, w, h, c) for x, w, h, c in ((26, 18, 84, "#4a2a86"), (46, 14, 96, "#7a46b4"), (62, 20, 76, "#c9a6ec"), (148, 16, 92, "#5d2566"), (166, 22, 80, "#7a46b4"), (190, 16, 98, "#c9a6ec")))
         + '<rect x="90" y="30" width="44" height="94" rx="3" fill="none" stroke="#b79bd8" stroke-width="2.500" stroke-dasharray="6 6"/>', "0 0 240 150")
