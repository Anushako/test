"""Nobody told me: the family bed comes with sound effects.
Anusha's gas idea (2026-12-03): all three asleep, a fart wakes everyone, Amma blames Nanna's junk food,
Nanna blames Amma's postpartum hormones, the baby smirks: it was her."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *

TINT = 0.15


# ------------------------------------------------------------------ html bits
def thought(x, y, w, h, text, size=40, trail=()):
    """Cloud-shaped thought balloon; trail = [(cx, cy, r), ...] in panel coords."""
    cx, cy = w / 2, h / 2
    rx, ry = w / 2 * 0.86, h / 2 * 0.80
    n = 16
    pts = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
    d = f"M {pts[0][0]:.1f} {pts[0][1]:.1f} "
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        k = 1.30 + 0.05 * math.sin(i * 2.3)
        qx, qy = cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)
        p = pts[(i + 1) % n]
        d += f"Q {qx:.1f} {qy:.1f} {p[0]:.1f} {p[1]:.1f} "
    d += "Z"
    dots = "".join(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="3"></circle>'
                   for (tx, ty, r) in trail)
    trail_svg = (f'<svg width="1080" height="1080" viewBox="0 0 1080 1080" aria-hidden="true" '
                 f'style="position: absolute; left: 0; top: 0; overflow: visible">{dots}</svg>')
    bub = (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; '
           f'display: flex; align-items: center; justify-content: center">'
           f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" '
           f'style="position: absolute; left: 0; top: 0; overflow: visible">'
           f'<path d="{d}" fill="#ffffff" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"></path>'
           f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.2" opacity="0.3" transform="translate(5 -4)"></path>'
           f'</svg><div style="position: relative; width: {w * 0.72:.0f}px; font-family: {FONT_D}; font-size: {size}px; '
           f'line-height: 1.12; text-align: center; color: #1f1f1f">{text}</div></div>')
    return trail_svg + bub


# ------------------------------------------------------------------ props
def stink(x, y, h=110, op=0.75, w=2.4):
    """Three wavy lines rising from (x, y)."""
    out = []
    for dx, hh in ((-24, h * 0.85), (0, h), (24, h * 0.8)):
        q = hh / 4
        out.append(P(f"M {x+dx} {y} q 13 {-q/2:.0f} 0 {-q:.0f} q -13 {-q/2:.0f} 0 {-q:.0f} "
                     f"q 13 {-q/2:.0f} 0 {-q:.0f} q -13 {-q/2:.0f} 0 {-q:.0f}", w, stroke=SOFT, op=op))
    return "".join(out)


def headboard():
    return (SK("M 80 760 L 80 440 Q 80 404 116 404 L 964 404 Q 1000 404 1000 440 L 1000 760 Z", 3, MID)
            + P("M 120 450 L 960 450", 1.4, op=0.5) + P("M 540 450 L 540 760", 1.4, op=0.35))


def pillow(x, y, rx, ry):
    return (E(x, y, rx, ry, 3, "#ffffff", ghost=True)
            + P(f"M {x-rx*0.6} {y+ry*0.35} Q {x} {y+ry*0.6} {x+rx*0.6} {y+ry*0.35}", 1.3, op=0.45))


def blanket(d, ys, x0, x1):
    out = [SK(d, 3, LIGHT)]
    for y in ys:
        out.append(P(f"M {x0} {y} Q {(x0+x1)/2} {y-14} {x1} {y}", 1.6, op=0.55))
    return "".join(out)


def amma_lying(pal, x, y, s, head_kw, rot=0, tail=-1, extra=""):
    g = amma_ponytail(pal, tail) + amma_bust(pal, 330) + amma_head(pal, **head_kw) + extra
    return G(g, x, y, s, rot=rot)


def nanna_lying(pal, x, y, s, head_kw, rot=0, extra=""):
    return G(nanna_bust(pal, 330) + tha_head(pal, **head_kw) + extra, x, y, s, rot=rot)


def sith_lying_front(pal, x, y, s, head_kw, rot=0):
    return G(sithara_torso(pal) + sithara_head(pal, **head_kw), x, y, s, rot=rot)


# custom expressions (drawn on top of a head with eyes/brows/mouth switched off)
NANNA_SLEEP = (P("M -48 6 Q -34 16 -20 6", 3.4) + P("M 20 6 Q 34 16 48 6", 3.4)
               + E(0, 78, 9, 7, 2.6, INK))
AMMA_DISGUST = (P("M -56 -32 Q -38 -28 -14 -16", 3.4) + P("M 14 -16 Q 38 -28 56 -32", 3.4)
                + P("M -9 -6 Q 0 -10 9 -6", 1.6, op=0.8) + P("M -7 1 Q 0 -2 7 1", 1.4, op=0.7)
                + P("M -26 66 q 9 -9 17 0 q 9 9 17 0 q 9 -9 17 0", 3))
AMMA_SIDEEYE = (P("M -56 -30 Q -38 -26 -14 -16", 3.2) + P("M 14 -16 Q 38 -26 56 -30", 3.2)
                + P("M -16 64 Q 2 60 18 66", 3))
NANNA_PITY = P("M -20 80 Q 0 68 20 80", 3)


def bedroom(pid, clock_mm=0):
    s = [floor(900), night_window(pid, 760, 130, 960, 310), wall_clock(650, 300, 40, 3, clock_mm)]
    s.append(headboard())
    return "".join(s)


# family layout for the wide shots
AXP, AYP, ASP = 300, 590, 0.8
NXP, NYP, NSP = 780, 588, 0.8
SXP, SYP, SSP = 540, 652, 0.56
BLANKET_WIDE = ("M 40 1060 L 40 792 C 100 762 200 754 300 758 C 400 762 450 772 540 770 "
                "C 630 772 680 762 780 758 C 880 754 980 762 1040 792 L 1040 1060 Z")


# ------------------------------------------------------------------ panels
def g1(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 0)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(amma_lying(pal, AXP, AYP, ASP, dict(eyes="closed", brows="normal", mouth="flat"), rot=-6))
    s.append(nanna_lying(pal, NXP, NYP, NSP, dict(eyes="none", brows="normal", mouth="none"), rot=6,
                         extra=NANNA_SLEEP))
    s.append(sith_lying_front(pal, SXP, SYP, SSP, dict(eyes="sleep", mouth="smile")))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    s.append(night(TINT))
    html = (caption(46, 46, 680, "Nobody told me the family bed comes with sound effects.", 40)
            + sfx(400, 470, "z z z", 40, rot=-12, weight=400, color="#5c5c5c")
            + sfx(870, 456, "z z Z", 44, rot=-12, weight=400, color="#5c5c5c")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g2(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 1)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(amma_lying(pal, AXP, AYP - 8, ASP, dict(eyes="wide", brows="raised", mouth="gasp", gaze=(0, -2)), rot=-3))
    s.append(nanna_lying(pal, NXP, NYP - 8, NSP, dict(eyes="wide", brows="raised", mouth="none", gaze=(0, -2)), rot=3,
                         extra=E(0, 84, 11, 15, 2.6, INK)))
    s.append(sith_lying_front(pal, SXP, SYP - 4, SSP, dict(eyes="wide", brows="raised", mouth="o", gaze=(0, -6))))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    # the blanket rumbles
    for (x, y) in [(430, 840), (650, 846), (540, 900)]:
        s.append(P(f"M {x-34} {y} q 11 -10 22 0 q 11 10 22 0 q 11 -10 22 0", 2.4, op=0.8))
    s.append(stink(470, 800, 70, 0.55) + stink(640, 806, 60, 0.5))
    # shock lines round the heads
    for (hx, hy, r) in [(AXP, AYP - 8, 120), (NXP, NYP - 8, 120), (SXP, SYP - 4, 78)]:
        for a in (-150, -120, -90, -60, -30):
            ra = math.radians(a)
            x0, y0 = hx + r * math.cos(ra), hy + r * 1.05 * math.sin(ra)
            x1, y1 = hx + (r + 26) * math.cos(ra), hy + (r + 26) * 1.05 * math.sin(ra)
            s.append(P(f"M {x0:.0f} {y0:.0f} L {x1:.0f} {y1:.0f}", 2.6))
    s.append(night(TINT))
    html = (burst2(46, 56, 560, 240, "PRRRRRT!", 70, seed=5)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g3(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(SK("M 30 560 L 1050 560 L 1050 1060 L 30 1060 Z", 3, MID))       # headboard, close
    s.append(pillow(380, 780, 330, 104))
    s.append(amma_lying(pal, 380, 660, 1.7, dict(eyes="tired", brows="x", mouth="x", gaze=(9, 3)),
                        rot=-4, extra=AMMA_DISGUST))
    bl = "M 30 1060 L 30 930 C 160 900 300 896 420 904 C 600 916 800 940 1050 930 L 1050 1060 Z"
    s.append(blanket(bl, (990, 1040), 40, 1040))
    s.append(stink(820, 760, 140, 0.6) + stink(700, 600, 110, 0.45))
    s.append(night(TINT))
    html = (thought(530, 60, 500, 280, "Okay. He’s eating too much junk.", 42,
                    trail=((560, 372, 16), (530, 412, 11), (508, 442, 7)))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g4(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(SK("M 30 560 L 1050 560 L 1050 1060 L 30 1060 Z", 3, MID))
    s.append(pillow(700, 780, 330, 104))
    s.append(nanna_lying(pal, 700, 660, 1.7, dict(eyes="open", brows="worried", mouth="none", gaze=(-9, 3)),
                         rot=6, extra=NANNA_PITY))
    bl = "M 30 1060 L 30 930 C 280 940 480 916 660 904 C 780 896 920 900 1050 930 L 1050 1060 Z"
    s.append(blanket(bl, (990, 1040), 40, 1040))
    s.append(night(TINT))
    html = (thought(46, 60, 520, 290, "Oh, it’s postpartum hormones… poor girl.", 42,
                    trail=((530, 380, 16), (566, 418, 11), (592, 448, 7)))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g5(pid):
    pal = Pal(pid)
    s = [floor(900), night_window(pid, 90, 80, 290, 240), wall_clock(840, 170, 40, 3, 2)]
    s.append(SK("M 30 330 L 1050 330 L 1050 1060 L 30 1060 Z", 3, MID))
    s.append(P("M 30 376 L 1050 376", 1.4, op=0.5))
    s.append(pillow(120, 640, 230, 80) + pillow(960, 640, 230, 80))
    s.append(amma_lying(pal, 120, 470, 1.25, dict(eyes="tired", brows="x", mouth="x", gaze=(10, 2)),
                        rot=-6, tail=-1, extra=AMMA_SIDEEYE))
    s.append(nanna_lying(pal, 960, 470, 1.25, dict(eyes="open", brows="worried", mouth="none", gaze=(-10, 2)),
                         rot=6, extra=NANNA_PITY))
    s.append(sith_lying_front(pal, 540, 520, 1.45, dict(eyes="smirk", brows="smirk", mouth="smirk")))
    bl = ("M 30 1060 L 30 850 C 140 826 260 818 380 828 C 460 836 500 846 540 846 "
          "C 580 846 620 836 700 828 C 820 818 940 826 1050 850 L 1050 1060 Z")
    s.append(blanket(bl, (930, 1010), 40, 1040))
    # the evidence: a little puff escaping from under the blanket, right where she is
    s.append(dcloud(520, 874, 0.72, fill=LIGHT) + dcloud(600, 842, 0.46, fill=LIGHT))
    s.append(stink(612, 808, 100, 0.8) + stink(440, 830, 70, 0.6))
    s.append(night(TINT * 0.8))
    html = (sfx(650, 874, "pfft…", 54, rot=-8, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", g1), ("2", g2), ("3", g3), ("4", g4), ("5", g5)]
