"""Pencil-style SVG drawing helpers and characters for the Sithara strip."""
import math

INK = "#2a2a2a"
SOFT = "#5c5c5c"
PAPER = "#fbf8f1"
FILL = "#fffdf8"      # skin / clothes fill (paper-white)
HAIR = "#4a4a4a"
LIGHT = "#cfcac0"     # light graphite tone
MID = "#9a958c"


def P(d, w=3.0, fill="none", stroke=INK, op=None, extra=""):
    o = f' opacity="{op}"' if op is not None else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" '
            f'vector-effect="non-scaling-stroke"{o}{extra}></path>')


def SK(d, w=3.0, fill="none", stroke=INK, ghost=True):
    """Main stroke plus a faint offset 'sketch' line."""
    s = P(d, w, fill, stroke)
    if ghost:
        s += (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.1" opacity="0.32" '
              f'transform="translate(2.2,-1.6)" vector-effect="non-scaling-stroke" '
              f'stroke-linecap="round" stroke-linejoin="round"></path>')
    return s


def FILLONLY(d, fill):
    return f'<path d="{d}" fill="{fill}" stroke="none"></path>'


def E(cx, cy, rx, ry, w=3.0, fill="none", stroke=INK, ghost=False, op=None):
    o = f' opacity="{op}"' if op is not None else ""
    s = (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" '
         f'stroke-width="{w}" vector-effect="non-scaling-stroke"{o}></ellipse>')
    if ghost:
        s += (f'<ellipse cx="{cx+2}" cy="{cy-1.5}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" '
              f'stroke-width="1.1" opacity="0.3" vector-effect="non-scaling-stroke"></ellipse>')
    return s


def C(cx, cy, r, **kw):
    return E(cx, cy, r, r, **kw)


def G(content, x=0, y=0, s=1.0, rot=0, flip=False, op=None):
    sx = -s if flip else s
    t = f"translate({x} {y})"
    if rot:
        t += f" rotate({rot})"
    t += f" scale({sx} {s})"
    o = f' opacity="{op}"' if op is not None else ""
    return f'<g transform="{t}"{o}>{content}</g>'


def star(cx, cy, r, points=5, inner=0.45, rot=-90):
    pts = []
    for i in range(points * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / points)
        pts.append(f"{cx + rr*math.cos(a):.1f} {cy + rr*math.sin(a):.1f}")
    return "M " + " L ".join(pts) + " Z"


def sparkle(cx, cy, r, w=2.4):
    """Four-point diamond sparkle."""
    d = (f"M {cx} {cy-r} Q {cx+r*0.18} {cy-r*0.18} {cx+r} {cy} "
         f"Q {cx+r*0.18} {cy+r*0.18} {cx} {cy+r} Q {cx-r*0.18} {cy+r*0.18} {cx-r} {cy} "
         f"Q {cx-r*0.18} {cy-r*0.18} {cx} {cy-r} Z")
    return P(d, w, FILL)


def diamond_gem(cx, cy, s, w=2.4, rot=0):
    d = (f"M {-s} {-s*0.35} L {-s*0.55} {-s*0.8} L {s*0.55} {-s*0.8} L {s} {-s*0.35} L 0 {s} Z "
         f"M {-s} {-s*0.35} L {s} {-s*0.35} M {-s*0.55} {-s*0.8} L {-s*0.3} {-s*0.35} L 0 {s} "
         f"M {s*0.55} {-s*0.8} L {s*0.3} {-s*0.35} L 0 {s} M {-s*0.3} {-s*0.35} L 0 {-s*0.8} L {s*0.3} {-s*0.35}")
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{P(d, w, FILL)}</g>'


def speed_lines(x0, y0, x1, y1, n, spread, w=2.2, op=0.7):
    out = []
    for i in range(n):
        off = (i - (n - 1) / 2) * spread
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        f = 0.55 + 0.45 * ((i * 37) % 10) / 10
        ax, ay = x0 + nx * off, y0 + ny * off
        bx, by = ax + dx * f, ay + dy * f
        out.append(P(f"M {ax:.1f} {ay:.1f} L {bx:.1f} {by:.1f}", w, op=op))
    return "".join(out)


def defs(pid):
    return f'''<defs>
<filter id="{pid}-pencil" x="-2%" y="-2%" width="104%" height="104%">
<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="warp"></feTurbulence>
<feDisplacementMap in="SourceGraphic" in2="warp" scale="3.2" xChannelSelector="R" yChannelSelector="G" result="wob"></feDisplacementMap>
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11" result="grain"></feTurbulence>
<feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.05" result="ga"></feColorMatrix>
<feComposite in="wob" in2="ga" operator="in" result="grained"></feComposite>
<feMerge><feMergeNode in="grained"></feMergeNode></feMerge>
</filter>
<filter id="{pid}-paper" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" seed="2" result="n"></feTurbulence>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.32  0 0 0 0 0.27  0 0 0 0.10 0" result="tint"></feColorMatrix>
<feComposite in="tint" in2="SourceGraphic" operator="in"></feComposite>
</filter>
<pattern id="{pid}-hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
<line x1="0" y1="0" x2="0" y2="9" stroke="{SOFT}" stroke-width="1.6"></line>
</pattern>
<pattern id="{pid}-hatchd" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
<line x1="0" y1="0" x2="0" y2="6" stroke="{INK}" stroke-width="1.6"></line>
</pattern>
<pattern id="{pid}-xhatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
<line x1="0" y1="0" x2="0" y2="8" stroke="{SOFT}" stroke-width="1.3"></line>
<line x1="0" y1="0" x2="8" y2="0" stroke="{SOFT}" stroke-width="1.3"></line>
</pattern>
<pattern id="{pid}-fine" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
<line x1="0" y1="0" x2="0" y2="5" stroke="{SOFT}" stroke-width="1"></line>
</pattern>
<pattern id="{pid}-stripe" width="16" height="16" patternUnits="userSpaceOnUse">
<rect x="0" y="0" width="16" height="7" fill="#4f4f4f"></rect>
</pattern>
<pattern id="{pid}-stip" width="7" height="7" patternUnits="userSpaceOnUse">
<circle cx="2" cy="2" r="1" fill="{SOFT}"></circle><circle cx="5.5" cy="5" r="0.9" fill="{SOFT}"></circle>
</pattern>
</defs>'''


class Pal:
    """Pattern references for a panel."""
    def __init__(self, pid):
        self.hatch = f"url(#{pid}-hatch)"
        self.hatchd = f"url(#{pid}-hatchd)"
        self.xhatch = f"url(#{pid}-xhatch)"
        self.fine = f"url(#{pid}-fine)"
        self.stip = f"url(#{pid}-stip)"
        self.stripe = f"url(#{pid}-stripe)"


# ---------------------------------------------------------------- SITHARA
def sithara_head(pal, gaze=(0, 0), brows="normal", mouth="smile", eyes="open", blush=True):
    """Head of radius ~100 centred at 0,0. Signature top-knot sprout."""
    out = []
    # ears
    out.append(SK("M -94 -14 C -124 -18 -126 32 -92 28", 3, FILL))
    out.append(SK("M 94 -14 C 124 -18 126 32 92 28", 3, FILL))
    # top-knot sprout (behind head outline top)
    out.append(SK("M -6 -92 C -24 -122 -52 -140 -58 -118 C -44 -128 -24 -126 -10 -108 "
                  "C -14 -140 4 -168 24 -160 C 10 -150 6 -132 6 -108 "
                  "C 18 -132 46 -142 58 -124 C 40 -124 22 -112 10 -92 Z", 2.6, HAIR))
    # head
    out.append(SK("M 0 -96 C 62 -96 102 -56 102 2 C 102 62 60 96 0 96 C -60 96 -102 62 -102 2 "
                  "C -102 -56 -62 -96 0 -96 Z", 3.4, FILL))
    # hair band of the top-knot
    out.append(E(0, -95, 15, 7, 2.6, "#7a756d"))
    # baby wisps
    out.append(P("M -34 -86 Q -30 -70 -18 -64", 2))
    out.append(P("M -8 -90 Q -6 -74 2 -66", 2))
    out.append(P("M 18 -88 Q 22 -74 32 -68", 2))
    out.append(FILLONLY("M -60 -70 C -30 -94 30 -94 60 -70 C 30 -82 -30 -82 -60 -70 Z", pal.fine))
    gx, gy = gaze
    if eyes == "open":
        for ex in (-38, 38):
            out.append(E(ex, 8, 18, 22, 2.8, "#ffffff"))
            out.append(C(ex + gx, 10 + gy, 12, w=1, fill=INK, stroke=INK))
            out.append(C(ex + gx + 4, 4 + gy, 4, w=0.5, fill="#ffffff", stroke="#ffffff"))
    elif eyes == "proud":
        out.append(P("M -56 14 Q -38 -6 -20 14", 4))
        out.append(P("M 20 14 Q 38 -6 56 14", 4))
    elif eyes == "wide":
        for ex in (-38, 38):
            out.append(E(ex, 8, 19, 24, 2.8, "#ffffff"))
            out.append(C(ex + gx, 10 + gy, 8, w=1, fill=INK, stroke=INK))
    elif eyes == "sleep":
        for ex in (-38, 38):
            out.append(P(f"M {ex-18} 8 Q {ex} 20 {ex+18} 8", 3.6))
            out.append(P(f"M {ex-10} 16 l -3 6 M {ex} 19 l 0 6 M {ex+10} 16 l 3 6", 1.6))
    elif eyes == "peek":
        out.append(P("M -56 8 Q -38 20 -20 8", 3.6))
        out.append(P("M -48 16 l -3 6 M -38 19 l 0 6 M -28 16 l 3 6", 1.6))
        ex, tilt = 38, -3
        out.append(E(ex, 10, 18, 20, 2.8, "#ffffff"))
        out.append(C(ex + gx, 16 + gy, 11, w=1, fill=INK, stroke=INK))
        out.append(C(ex + gx + 4, 11 + gy, 3.5, w=0.5, fill="#ffffff", stroke="#ffffff"))
        out.append(FILLONLY(f"M {ex-22} -16 L {ex+22} -16 L {ex+22} {8+tilt} L {ex-22} {8-tilt} Z", FILL))
        out.append(P(f"M {ex-20} {9-tilt} Q {ex} 5 {ex+20} {9+tilt}", 4))
    elif eyes in ("cry", "squeeze"):
        for ex in (-38, 38):
            k = 1 if ex < 0 else -1
            out.append(P(f"M {ex-18*k} -4 L {ex+14*k} 10 L {ex-18*k} 24", 4.2))
    elif eyes == "smirk":
        # heavy half-closed lids, looking straight at the reader
        for ex, tilt in ((-38, 3), (38, -3)):
            out.append(E(ex, 10, 18, 20, 2.8, "#ffffff"))
            out.append(C(ex + gx, 16 + gy, 11, w=1, fill=INK, stroke=INK))
            out.append(C(ex + gx + 4, 11 + gy, 3.5, w=0.5, fill="#ffffff", stroke="#ffffff"))
            out.append(FILLONLY(f"M {ex-22} -16 L {ex+22} -16 L {ex+22} {8+tilt} L {ex-22} {8-tilt} Z", FILL))
            out.append(P(f"M {ex-20} {9-tilt} Q {ex} {5} {ex+20} {9+tilt}", 4))
            out.append(P(f"M {ex-16} 28 Q {ex} 33 {ex+16} 28", 1.4, op=0.6))
    # small bindi
    out.append(C(0, -40, 5.5, w=1, fill=INK, stroke=INK))
    # brows
    if brows == "normal":
        out.append(P("M -50 -24 Q -38 -32 -26 -26", 2.4))
        out.append(P("M 26 -26 Q 38 -32 50 -24", 2.4))
    elif brows == "determined":
        out.append(P("M -54 -30 L -24 -20", 3.6))
        out.append(P("M 24 -20 L 54 -30", 3.6))
    elif brows == "raised":
        out.append(P("M -52 -34 Q -38 -44 -24 -36", 2.4))
        out.append(P("M 24 -36 Q 38 -44 52 -34", 2.4))
    elif brows == "sad":
        out.append(P("M -54 -24 Q -40 -30 -24 -42", 3))
        out.append(P("M 24 -42 Q 40 -30 54 -24", 3))
    elif brows == "smirk":
        out.append(P("M -54 -36 Q -40 -50 -24 -40", 3))
        out.append(P("M 22 -20 Q 38 -24 54 -18", 3.4))
    # nose
    out.append(P("M -7 40 Q 0 47 7 40", 2.4))
    # blush
    if blush:
        out.append(FILLONLY("M -80 46 a 17 10 0 1 0 34 0 a 17 10 0 1 0 -34 0 Z", pal.fine))
        out.append(FILLONLY("M 46 46 a 17 10 0 1 0 34 0 a 17 10 0 1 0 -34 0 Z", pal.fine))
    # mouth
    if mouth == "smile":
        out.append(P("M -16 60 Q 0 72 16 60", 3))
    elif mouth == "flat":
        out.append(P("M -10 64 Q 0 66 10 63", 3))
    elif mouth == "smug":
        out.append(P("M -18 62 Q 4 74 20 56", 3.2))
        out.append(P("M 16 54 Q 22 56 22 61", 2))
    elif mouth == "wail":
        out.append(SK("M -30 52 Q 0 42 30 52 Q 34 90 0 92 Q -34 90 -30 52 Z", 3, "#3a3a3a", ghost=False))
        out.append(FILLONLY("M -18 84 Q 0 72 18 84 Q 10 91 0 91 Q -10 91 -18 84 Z", "#a29d93"))
        out.append(SK("M -9 48 L -2 47 L -2 57 L -9 57 Z", 1.4, "#ffffff", ghost=False))
        out.append(SK("M 2 47 L 9 48 L 9 57 L 2 57 Z", 1.4, "#ffffff", ghost=False))
    elif mouth == "spit":
        out.append(E(0, 64, 12, 9, 3, "#3a3a3a"))
        out.append(P("M -24 60 Q -16 50 -9 57", 2.4))
        out.append(P("M 24 60 Q 16 50 9 57", 2.4))
    elif mouth == "smirk":
        out.append(P("M -16 66 Q 6 70 22 52", 3.4))
        out.append(P("M 19 47 Q 27 51 25 59", 2.2))
    elif mouth == "o":
        out.append(E(0, 64, 8, 10, 2.8, INK))
    elif mouth == "paci":
        out.append(E(0, 64, 30, 19, 3, "#ffffff", ghost=True))
        out.append(C(0, 64, 8, w=2.4, fill=LIGHT))
        out.append(P("M -13 74 C -16 98 16 98 13 74", 3))
    if eyes == "cry":
        for ex in (-38, 38):
            out.append(SK(f"M {ex-8} 26 C {ex-14} 50 {ex-16} 74 {ex-11} 98 L {ex+9} 98 C {ex+10} 70 {ex+8} 48 {ex+8} 26 Z",
                          2.2, "#ffffff", ghost=False))
            out.append(P(f"M {ex-2} 40 L {ex-3} 80", 1.2, op=0.5))
    return "".join(out)


def sithara_torso(pal, w=3.2, b=250):
    """Onesie torso under a head at 0,0 (head radius 100). Star emblem on chest."""
    out = []
    out.append(SK(f"M -62 84 C -92 110 -104 190 -94 240 L -94 {b} L 94 {b} L 94 240 C 104 190 92 110 62 84 "
                  "C 30 100 -30 100 -62 84 Z", w, FILL))
    out.append(P("M -40 92 Q 0 116 40 92", 2.4))  # collar
    out.append(SK(star(0, 168, 30), 2.6, LIGHT))
    return "".join(out)


# ---------------------------------------------------------------- ANU
def anu_hair_back(pal):
    return SK("M -90 -40 C -112 -140 112 -140 90 -40 C 104 30 110 110 96 176 "
              "C 60 186 -60 186 -96 176 C -110 110 -104 30 -90 -40 Z", 3, HAIR)


def anu_head(pal, gaze=(0, 0), brows="normal", mouth="smile", eyes="open", earrings=True):
    out = []
    # ears + jhumka earrings
    out.append(SK("M -76 -6 C -98 -10 -98 28 -74 26", 2.6, FILL))
    out.append(SK("M 76 -6 C 98 -10 98 28 74 26", 2.6, FILL))
    if earrings:
        for sx in (-1, 1):
            x = 84 * sx
            out.append(C(x, 34, 5, w=2.2, fill=FILL))
            out.append(SK(f"M {x-11} 58 Q {x} 36 {x+11} 58 Z", 2.2, LIGHT, ghost=False))
            out.append(C(x, 62, 3, w=1.5, fill=INK))
    # face
    out.append(SK("M -78 -24 C -80 46 -44 100 0 102 C 44 100 80 46 78 -24 "
                  "C 78 -84 42 -104 0 -104 C -42 -104 -78 -84 -78 -24 Z", 3.2, FILL))
    # hair top with centre parting
    out.append(SK("M -86 6 C -96 -86 -44 -122 0 -116 C 44 -122 96 -86 86 6 "
                  "C 76 -46 46 -70 6 -84 L 0 -74 L -6 -84 C -46 -70 -76 -46 -86 6 Z", 2.8, HAIR))
    out.append(P("M -60 -86 Q -40 -70 -30 -74", 1.6, stroke="#8d887f"))
    out.append(P("M 60 -86 Q 40 -70 30 -74", 1.6, stroke="#8d887f"))
    # bindi
    out.append(C(0, -44, 5.5, w=1, fill=INK))
    gx, gy = gaze
    if eyes == "open":
        for sx in (-1, 1):
            ex = 33 * sx
            out.append(FILLONLY(f"M {ex-18} 2 Q {ex} -14 {ex+18} 2 Q {ex} 12 {ex-18} 2 Z", "#ffffff"))
            out.append(C(ex + gx, 2 + gy, 9, w=1, fill=INK))
            out.append(C(ex + gx + 3, -2 + gy, 3, w=0.5, fill="#fff", stroke="#fff"))
            out.append(P(f"M {ex-20} 3 Q {ex} -16 {ex+20} 1", 3.6))
            out.append(P(f"M {ex+20*sx} {1 if sx>0 else 3} l {7*sx} -6", 2.4))
            out.append(P(f"M {ex-14} 8 Q {ex} 13 {ex+14} 8", 1.4))
    elif eyes == "wide":
        for sx in (-1, 1):
            ex = 33 * sx
            out.append(E(ex, 0, 17, 15, 2.6, "#ffffff"))
            out.append(C(ex + gx, 1 + gy, 6.5, w=1, fill=INK))
            out.append(P(f"M {ex+17*sx} -4 l {7*sx} -6", 2.2))
    elif eyes == "closed":
        for sx in (-1, 1):
            ex = 33 * sx
            out.append(P(f"M {ex-18} 0 Q {ex} 10 {ex+18} 0", 3.4))
    elif eyes == "squeeze":
        for sx in (-1, 1):
            ex = 33 * sx
            out.append(P(f"M {ex+16*sx} -8 L {ex-14*sx} 2 L {ex+16*sx} 12", 3.6))
    elif eyes == "tired":
        for sx in (-1, 1):
            ex = 33 * sx
            out.append(FILLONLY(f"M {ex-18} 2 Q {ex} -14 {ex+18} 2 Q {ex} 12 {ex-18} 2 Z", "#ffffff"))
            out.append(C(ex + gx, 5 + gy, 8, w=1, fill=INK))
            out.append(FILLONLY(f"M {ex-21} -16 L {ex+21} -16 L {ex+21} 2 Q {ex} -1 {ex-21} 2 Z", FILL))
            out.append(P(f"M {ex-20} 3 Q {ex} -2 {ex+20} 3", 3.8))
            out.append(P(f"M {ex-16} 13 Q {ex} 21 {ex+16} 13", 2, op=0.85))
            out.append(P(f"M {ex-12} 19 Q {ex} 26 {ex+12} 19", 1.4, op=0.6))
    # brows
    if brows == "normal":
        out.append(P("M -54 -24 Q -36 -34 -16 -26", 3))
        out.append(P("M 16 -26 Q 36 -34 54 -24", 3))
    elif brows == "raised":
        out.append(P("M -54 -34 Q -36 -50 -16 -40", 3))
        out.append(P("M 16 -40 Q 36 -50 54 -34", 3))
    elif brows == "worried":
        out.append(P("M -54 -26 Q -36 -30 -16 -42", 3))
        out.append(P("M 16 -42 Q 36 -30 54 -26", 3))
    # nose
    out.append(P("M 4 12 Q 8 30 -2 36 Q 4 40 10 37", 2.2))
    # mouth
    if mouth == "smile":
        out.append(P("M -22 60 Q 0 74 22 60", 3))
    elif mouth == "talk":
        out.append(SK("M -22 58 Q 0 86 22 58 Q 0 64 -22 58 Z", 2.6, INK, ghost=False))
    elif mouth == "flat":
        out.append(P("M -15 64 Q 0 66 15 63", 3))
    elif mouth == "grimace":
        out.append(SK("M -24 56 L 24 56 Q 28 66 24 76 L -24 76 Q -28 66 -24 56 Z", 2.6, "#ffffff", ghost=False))
        out.append(P("M -24 66 L 24 66 M -12 56 L -12 76 M 0 56 L 0 76 M 12 56 L 12 76", 1.6))
    elif mouth == "gasp":
        out.append(E(0, 66, 12, 16, 2.8, INK))
    elif mouth == "agape":
        out.append(SK("M -16 56 Q 0 50 16 56 Q 18 84 0 88 Q -18 84 -16 56 Z", 2.6, INK, ghost=False))
    return "".join(out)


def anu_torso(pal, b=330):
    """Kurti with round neckline under head at 0,0."""
    out = []
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    out.append(SK(f"M -32 132 C -90 140 -140 160 -150 230 L -158 {b} L 158 {b} L 150 230 "
                  "C 140 160 90 140 32 132 C 18 150 -18 150 -32 132 Z", 3, FILL))
    out.append(P("M -36 134 C -30 176 30 176 36 134", 2.6))
    # little kurti print
    pts = [(-100, 230), (-60, 280), (80, 220), (110, 290), (40, 300), (-120, 300)]
    yy = 360
    while yy < b - 10:
        pts += [(-110, yy), (-40, yy + 30), (60, yy + 10), (120, yy + 40)]
        yy += 80
    for (x, y) in pts:
        out.append(P(f"M {x-6} {y} L {x} {y-7} L {x+6} {y} L {x} {y+7} Z", 1.6, LIGHT))
    return "".join(out)


# ---------------------------------------------------------------- THA
def tha_head(pal, gaze=(0, 0), brows="normal", mouth="talk", eyes="open"):
    out = []
    out.append(SK("M -80 -10 C -104 -14 -104 30 -78 28", 2.6, FILL))
    out.append(SK("M 80 -10 C 104 -14 104 30 78 28", 2.6, FILL))
    out.append(SK("M -82 -28 C -84 44 -60 98 0 102 C 60 98 84 44 82 -28 "
                  "C 82 -90 46 -106 0 -106 C -46 -106 -82 -90 -82 -28 Z", 3.2, FILL))
    # stubble beard
    out.append(FILLONLY("M -80 6 C -74 70 -44 100 0 102 C 44 100 74 70 80 6 "
                        "L 66 12 C 62 62 38 86 0 90 C -38 86 -62 62 -66 12 Z", pal.stip))
    # hair
    out.append(SK("M -90 -14 C -100 -84 -64 -128 -10 -126 C 44 -134 100 -100 90 -14 "
                  "C 84 -46 74 -58 60 -62 L 46 -50 L 36 -70 L 14 -56 L 0 -74 L -18 -58 "
                  "L -36 -72 L -50 -56 C -68 -54 -84 -42 -90 -14 Z", 2.8, HAIR))
    gx, gy = gaze
    # eyes
    if eyes == "open":
        for sx in (-1, 1):
            ex = 34 * sx
            out.append(C(ex + gx, 4 + gy, 8, w=1, fill=INK))
            out.append(C(ex + gx + 2.5, 1 + gy, 2.5, w=0.5, fill="#fff", stroke="#fff"))
    elif eyes == "wide":
        for sx in (-1, 1):
            ex = 34 * sx
            out.append(E(ex, 4, 15, 15, 2.4, "#ffffff"))
            out.append(C(ex + gx, 4 + gy, 5, w=1, fill=INK))
    elif eyes == "happy":
        for sx in (-1, 1):
            ex = 34 * sx
            out.append(P(f"M {ex-14} 8 Q {ex} -6 {ex+14} 8", 3.6))
    elif eyes == "squeeze":
        for sx in (-1, 1):
            ex = 34 * sx
            out.append(P(f"M {ex+14*sx} -6 L {ex-12*sx} 4 L {ex+14*sx} 14", 3.6))
    # glasses
    out.append(SK("M -62 -16 Q -62 -22 -56 -22 L -12 -22 Q -6 -22 -6 -16 L -8 20 Q -8 28 -16 28 "
                  "L -54 28 Q -62 28 -62 20 Z", 3))
    out.append(SK("M 62 -16 Q 62 -22 56 -22 L 12 -22 Q 6 -22 6 -16 L 8 20 Q 8 28 16 28 "
                  "L 54 28 Q 62 28 62 20 Z", 3))
    out.append(P("M -6 -10 Q 0 -16 6 -10", 3))
    out.append(P("M -62 -12 L -80 -16 M 62 -12 L 80 -16", 3))
    # brows
    if brows == "normal":
        out.append(P("M -58 -38 Q -36 -46 -14 -38", 5))
        out.append(P("M 14 -38 Q 36 -46 58 -38", 5))
    elif brows == "raised":
        out.append(P("M -58 -48 Q -36 -62 -14 -50", 5))
        out.append(P("M 14 -50 Q 36 -62 58 -48", 5))
    elif brows == "worried":
        out.append(P("M -58 -36 Q -36 -40 -14 -54", 5))
        out.append(P("M 14 -54 Q 36 -40 58 -36", 5))
    elif brows == "alarm":
        out.append(P("M -58 -40 Q -36 -44 -14 -56", 5))
        out.append(P("M 14 -56 Q 36 -44 58 -40", 5))
    # nose
    out.append(P("M 0 20 Q 10 40 0 46 Q -6 48 -10 44", 2.4))
    # moustache
    out.append(SK("M -34 58 C -18 46 -6 50 0 54 C 6 50 18 46 34 58 C 22 64 10 62 0 60 "
                  "C -10 62 -22 64 -34 58 Z", 2.2, HAIR, ghost=False))
    if mouth == "talk":
        out.append(SK("M -18 70 Q 0 88 18 70 Q 0 74 -18 70 Z", 2.4, INK, ghost=False))
    elif mouth == "shout":
        out.append(SK("M -32 66 Q 0 60 32 66 Q 34 104 0 108 Q -34 104 -32 66 Z", 2.8, "#3a3a3a", ghost=False))
        out.append(FILLONLY("M -28 67 Q 0 62 28 67 L 26 76 Q 0 71 -26 76 Z", "#ffffff"))
        out.append(FILLONLY("M -18 96 Q 0 84 18 96 Q 10 106 0 106 Q -10 106 -18 96 Z", "#a29d93"))
    elif mouth == "agape":
        out.append(SK("M -16 68 Q 0 64 16 68 Q 18 96 0 98 Q -18 96 -16 68 Z", 2.6, "#3a3a3a", ghost=False))
        out.append(FILLONLY("M -13 69 Q 0 66 13 69 L 12 75 Q 0 72 -12 75 Z", "#ffffff"))
        out.append(FILLONLY("M -10 90 Q 0 82 10 90 Q 6 96 0 96 Q -6 96 -10 90 Z", "#a29d93"))
    elif mouth == "smile":
        out.append(P("M -18 72 Q 0 82 18 72", 3))
    elif mouth == "flat":
        out.append(P("M -14 74 L 14 74", 3))
    elif mouth == "bleh":
        out.append(SK("M -26 66 Q 0 60 26 66 Q 22 88 0 90 Q -22 88 -26 66 Z", 2.6, "#3a3a3a", ghost=False))
        out.append(SK("M -13 78 Q -16 112 0 114 Q 16 112 13 78 Z", 2.4, "#bdb8ae", ghost=False))
        out.append(P("M 0 84 L 0 104", 1.4, op=0.6))
    return "".join(out)


def tha_torso(pal, b=330):
    out = []
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    out.append(SK(f"M -34 128 C -100 136 -150 156 -160 230 L -166 {b} L 166 {b} L 160 230 "
                  "C 150 156 100 136 34 128 Z", 3, FILL))
    # shirt collar + placket
    out.append(SK("M -38 126 L -10 176 L -54 168 Z", 2.6, FILL))
    out.append(SK("M 38 126 L 10 176 L 54 168 Z", 2.6, FILL))
    out.append(P(f"M 0 160 L 0 {b}", 2.2))
    for y in range(200, b - 10, 45):
        out.append(C(8, y, 3.5, w=1.6, fill=FILL))
    out.append(FILLONLY(f"M -150 240 L -60 200 L -60 {b} L -160 {b} Z", pal.fine))
    return "".join(out)


# ---------------------------------------------------------------- POLICE OFFICER
def cop_head(pal, mouth="smile", eyes="happy"):
    out = []
    out.append(SK("M -82 -6 C -104 -10 -104 30 -78 28", 2.6, FILL))
    out.append(SK("M 82 -6 C 104 -10 104 30 78 28", 2.6, FILL))
    out.append(SK("M -84 -30 C -88 50 -56 104 0 106 C 56 104 88 50 84 -30 "
                  "C 84 -80 46 -96 0 -96 C -46 -96 -84 -80 -84 -30 Z", 3.2, FILL))
    # peaked cap
    out.append(SK("M -92 -40 C -96 -110 -40 -142 0 -140 C 40 -142 96 -110 92 -40 Z", 3, LIGHT))
    out.append(SK("M -92 -40 L 92 -40 L 92 -58 L -92 -58 Z", 3, MID))
    out.append(SK("M -96 -40 C -60 -16 60 -16 96 -40 C 60 -28 -60 -28 -96 -40 Z", 3, HAIR))
    out.append(SK(star(0, -86, 18, points=6, inner=0.55), 2.4, FILL))
    # eyes
    if eyes == "happy":
        out.append(P("M -50 6 Q -34 -8 -18 6", 4))
        out.append(P("M 18 6 Q 34 -8 50 6", 4))
    else:
        out.append(C(-34, 4, 8, w=1, fill=INK))
        out.append(C(34, 4, 8, w=1, fill=INK))
    out.append(P("M -56 -16 Q -36 -24 -16 -16", 5))
    out.append(P("M 16 -16 Q 36 -24 56 -16", 5))
    out.append(P("M 0 14 Q 12 38 0 44 Q -6 46 -10 42", 2.6))
    # big moustache
    out.append(SK("M -58 66 C -40 44 -10 46 0 54 C 10 46 40 44 58 66 C 46 60 30 62 20 66 "
                  "C 10 64 4 62 0 62 C -4 62 -10 64 -20 66 C -30 62 -46 60 -58 66 Z", 2.4, HAIR, ghost=False))
    if mouth == "smile":
        out.append(SK("M -24 72 Q 0 96 24 72 Q 0 78 -24 72 Z", 2.4, INK, ghost=False))
    return "".join(out)


def cop_torso(pal, b=340):
    out = []
    out.append(FILLONLY("M -31 70 L -33 140 L 33 140 L 31 70 Z", FILL))
    out.append(SK("M -30 96 L -32 136 M 30 96 L 32 136", 2.8))
    out.append(SK(f"M -36 128 C -110 138 -160 160 -168 240 L -174 {b} L 174 {b} L 168 240 "
                  "C 160 160 110 138 36 128 Z", 3, LIGHT))
    out.append(SK("M -40 126 L -6 178 L -60 172 Z", 2.6, LIGHT))
    out.append(SK("M 40 126 L 6 178 L 60 172 Z", 2.6, LIGHT))
    out.append(P(f"M 0 170 L 0 {b}", 2.2))
    for y in range(205, b - 10, 45):
        out.append(C(8, y, 4, w=1.6, fill=FILL))
    out.append(SK("M -172 380 L 172 380 L 172 410 L -172 410 Z", 2.6, HAIR) if b > 420 else "")
    out.append(SK("M -24 378 L 24 378 L 24 412 L -24 412 Z", 2.4, MID) if b > 420 else "")
    # epaulettes
    out.append(SK("M -150 168 L -80 146 L -76 164 L -146 186 Z", 2.4, MID))
    out.append(SK("M 150 168 L 80 146 L 76 164 L 146 186 Z", 2.4, MID))
    # badge + name plate
    out.append(SK("M -120 210 L -70 210 L -70 226 L -120 226 Z", 2.2, FILL))
    out.append(SK("M 70 200 L 110 200 L 110 236 Q 90 250 70 236 Z", 2.2, MID))
    return "".join(out)


# ================================================================ v2 bodies (arms + better clothes)
def tube2(x0, y0, x1, y1, w0, w1, fill=FILL, sw=3, ghost=True):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    a = (x0 + nx * w0 / 2, y0 + ny * w0 / 2)
    b = (x1 + nx * w1 / 2, y1 + ny * w1 / 2)
    c = (x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    e = (x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    d = (f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f} "
         f"Q {x1+dx/L*w1*0.65:.1f} {y1+dy/L*w1*0.65:.1f} {c[0]:.1f} {c[1]:.1f} L {e[0]:.1f} {e[1]:.1f} Z")
    return SK(d, sw, fill, ghost=ghost)


def hand2(grip=True):
    """Hand pointing +x from the wrist at 0,0; thumb on the -y side."""
    out = []
    L = 25 if grip else 34
    out.append(tube2(16, -14, 36, -26, 14, 12, ghost=False))
    for i in range(4):
        fy = -13 + i * 8.8
        ln = L - abs(i - 1.2) * 4.5
        out.append(tube2(34, fy, 34 + ln, fy + (i - 1.5) * 2.2, 11, 10, sw=2.6, ghost=False))
    out.append(SK("M -2 -16 C 12 -22 30 -22 42 -18 C 47 -6 47 10 42 22 C 30 26 12 25 -2 18 Z", 2.8, FILL))
    out.append(P("M 30 -10 Q 34 -6 33 -1", 1.4, op=0.6))
    return "".join(out)


def anu_body(pal, b=620):
    out = []
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    out.append(SK(f"M -32 132 C -72 136 -108 146 -120 172 C -128 214 -124 286 -112 360 "
                  f"C -104 420 -110 500 -124 {b} L 124 {b} C 110 500 104 420 112 360 "
                  "C 124 286 128 214 120 172 C 108 146 72 136 32 132 C 18 150 -18 150 -32 132 Z", 3, FILL))
    out.append(P("M -36 134 C -30 186 30 186 36 134", 2.6))
    out.append(P("M -44 136 C -38 198 38 198 44 136", 1.5, op=0.7))
    out.append(P("M 0 186 L 0 300", 2))
    for y in (214, 244, 274):
        out.append(C(0, y, 3, w=1.4, fill=FILL))
    pts = [(-70, 230), (60, 236), (-86, 320), (80, 330), (-40, 380), (44, 400), (-80, 450), (76, 470),
           (-30, 520), (30, 560), (-84, 580), (86, 600)]
    for (x, y) in pts:
        if y < b - 12:
            out.append(P(f"M {x-6} {y} L {x} {y-7} L {x+6} {y} L {x} {y+7} Z", 1.6, LIGHT))
    return "".join(out)


def anu_arm_down(pal, sx, b):
    out = []
    out.append(SK(f"M {170*sx} 466 L {164*sx} {b} L {118*sx} {b} L {112*sx} 470 Z", 2.8, FILL))
    out.append(P(f"M {150*sx} 520 Q {156*sx} 528 {152*sx} 536", 1.4, op=0.6))
    out.append(SK(f"M {96*sx} 146 C {136*sx} 146 {160*sx} 172 {164*sx} 222 L {172*sx} 472 "
                  f"L {110*sx} 478 L {108*sx} 250 C {108*sx} 210 {104*sx} 180 {96*sx} 146 Z", 3, FILL))
    out.append(P(f"M {171*sx} 458 L {110*sx} 464", 1.6, op=0.8))
    for (x, y) in [(138, 300), (142, 400)]:
        out.append(P(f"M {x*sx-6} {y} L {x*sx} {y-7} L {x*sx+6} {y} L {x*sx} {y+7} Z", 1.6, LIGHT))
    return "".join(out)


def anu_upper_arm_hold(pal, sx, ey):
    return SK(f"M {96*sx} 146 C {136*sx} 146 {160*sx} 172 {164*sx} 222 L {170*sx} {ey-10} "
              f"C {170*sx} {ey+20} {150*sx} {ey+34} {128*sx} {ey+30} C {112*sx} {ey+26} {106*sx} {ey+10} "
              f"{106*sx} {ey-10} L {108*sx} 250 C {108*sx} 210 {104*sx} 180 {96*sx} 146 Z", 3, FILL)


def anu_forearm_hold(pal, sx, ey, wx):
    """Forearm running from the elbow (local x ~138*sx) to wrist x wx at height ey."""
    out = []
    cx = 182 * sx
    out.append(tube2(cx, ey, wx, ey - 4, 40, 36))
    out.append(tube2(136 * sx, ey, cx + 6 * sx, ey, 52, 48))
    out.append(P(f"M {cx} {ey-22} L {cx} {ey+22}", 1.6, op=0.8))
    return "".join(out)


def tha_body(pal, b=640):
    out = []
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    out.append(SK(f"M -34 128 C -86 134 -122 146 -132 176 C -138 240 -134 330 -130 420 L -128 {b} "
                  f"L 128 {b} L 130 420 C 134 330 138 240 132 176 C 122 146 86 134 34 128 Z", 3, FILL))
    out.append(FILLONLY(f"M -128 250 L -74 236 L -74 {b} L -128 {b} Z", pal.fine))
    out.append(SK("M -38 126 L -10 176 L -54 168 Z", 2.6, FILL))
    out.append(SK("M 38 126 L 10 176 L 54 168 Z", 2.6, FILL))
    out.append(P(f"M 0 160 L 0 {b}", 2.2))
    for y in range(200, b - 10, 50):
        out.append(C(8, y, 3.5, w=1.6, fill=FILL))
    out.append(SK("M 44 220 L 98 220 L 96 278 Q 70 286 46 278 Z", 2.4, FILL, ghost=False))
    out.append(P("M 45 236 L 97 236", 1.8))
    out.append(P("M 66 214 L 66 236", 3, stroke="#5c5c5c"))
    return "".join(out)


def tha_arm_down(pal, sx, b):
    out = []
    out.append(SK(f"M {182*sx} 326 L {174*sx} {b} L {126*sx} {b} L {120*sx} 332 Z", 2.8, FILL))
    out.append(P(f"M {150*sx} 430 Q {158*sx} 438 {152*sx} 446", 1.4, op=0.6))
    out.append(SK(f"M {100*sx} 140 C {146*sx} 140 {172*sx} 168 {176*sx} 220 L {186*sx} 334 "
                  f"L {116*sx} 342 L {112*sx} 240 C {110*sx} 196 {108*sx} 166 {100*sx} 140 Z", 3, FILL))
    out.append(P(f"M {185*sx} 318 L {116*sx} 326", 1.8))
    if sx < 0:
        out.append(FILLONLY(f"M {176*sx} 220 L {186*sx} 334 L {150*sx} 338 L {146*sx} 220 Z", pal.fine))
    return "".join(out)


def sithara_seated(pal, arms="sides", legs=(-1, 1)):
    """Legs dangling, rounded onesie, hands clasped on tummy. Head drawn separately at 0,0."""
    out = []
    for sx in legs:
        out.append(tube2(sx * 44, 240, sx * 50, 340, 46, 40))
        out.append(E(sx * 54, 350, 27, 15, 2.8, FILL))
        out.append(P(f"M {sx*54 - 14} 360 Q {sx*54} 366 {sx*54 + 14} 360", 1.4, op=0.6))
    out.append(SK("M -62 84 C -92 110 -104 190 -94 240 C -92 266 -60 278 -30 272 L 30 272 "
                  "C 60 278 92 266 94 240 C 104 190 92 110 62 84 C 30 100 -30 100 -62 84 Z", 3.2, FILL))
    out.append(P("M -40 92 Q 0 116 40 92", 2.4))
    out.append(SK(star(0, 160, 28), 2.6, LIGHT))
    out.append(P("M -30 272 Q 0 262 30 272", 1.6, op=0.7))
    if arms == "sides":
        for sx in (-1, 1):
            out.append(tube2(sx * 78, 104, sx * 98, 170, 38, 32))
            out.append(P(f"M {sx*62} 112 L {sx*96} 120", 1.6, op=0.8))
            out.append(C(sx * 100, 182, 19, w=2.8, fill=FILL))
    return "".join(out)


def arm_across(x_elbow, x_edge, x_wrist, y, sleeve_w=50, skin_w0=40, skin_w1=36, cuff=True):
    """Forearm wrapping round the front of a held baby: sleeve cuff at the elbow, then bare forearm."""
    out = []
    sx = 1 if x_wrist > x_elbow else -1
    cuff_end = x_edge + 14 * sx
    out.append(tube2(cuff_end - 4 * sx, y, x_wrist, y - 3, skin_w0, skin_w1))
    out.append(tube2(x_elbow, y + 2, cuff_end, y, sleeve_w, sleeve_w - 2))
    if cuff:
        out.append(P(f"M {cuff_end - 3*sx} {y - sleeve_w/2 + 3} L {cuff_end - 3*sx} {y + sleeve_w/2 - 3}", 1.6, op=0.8))
    return "".join(out)
