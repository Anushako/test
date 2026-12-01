"""Launch post: Nobody told me #1."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from kit2 import *

HANDLE = '@nobodytoldamma'


def handle_tag():
    return label(938, 1022, HANDLE, 20, bold=False, color="#5c5c5c")


def night(alpha=0.17):
    return f'<rect x="30" y="30" width="1020" height="1020" fill="#20222e" opacity="{alpha}"></rect>'


def messy():
    return (P("M -58 -96 C -80 -122 -98 -114 -102 -98", 2) + P("M -18 -114 C -26 -142 -8 -152 2 -136", 2)
            + P("M 28 -112 C 38 -140 62 -138 60 -122", 2) + P("M 72 -84 C 98 -98 106 -84 98 -72", 2))


def night_window(pid, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    s = [SK(f"M {x0-14} {y0-14} L {x1+14} {y0-14} L {x1+14} {y1+14} L {x0-14} {y1+14} Z", 3, FILL)]
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.4, "#6a6c78", ghost=False))
    mx, my = x0 + w * 0.68, y0 + h * 0.32
    s.append(C(mx, my, 34, w=2.4, fill="#f6f2ea"))
    s.append(C(mx + 16, my - 10, 30, w=0, fill="#6a6c78", stroke="none"))
    for (sx, sy) in [(0.2, 0.25), (0.35, 0.6), (0.85, 0.75), (0.15, 0.8)]:
        s.append(sparkle(x0 + w * sx, y0 + h * sy, 8, 1.6))
    s.append(SK(f"M {x0+w/2-6} {y0} L {x0+w/2+6} {y0} L {x0+w/2+6} {y1} L {x0+w/2-6} {y1} Z", 2, FILL, ghost=False))
    s.append(SK(f"M {x0-26} {y1+14} L {x1+26} {y1+14} L {x1+22} {y1+30} L {x0-22} {y1+30} Z", 2.6, FILL))
    return "".join(s)


def bed_side(ymat, x1=1050):
    """Side view of the big bed, headboard on the left."""
    return (SK(f"M 30 {ymat-230} L 72 {ymat-230} L 72 1060 L 30 1060 Z", 3, MID)
            + SK(f"M 72 {ymat} L {x1} {ymat} L {x1} {ymat+90} L 72 {ymat+90} Z", 3, "#f3f0e8")
            + SK(f"M 72 {ymat+90} L {x1} {ymat+90} L {x1} 1060 L 72 1060 Z", 3, LIGHT))


def stripes_blanket(d, ys, x0, x1):
    out = [SK(d, 3, LIGHT)]
    for y in ys:
        out.append(P(f"M {x0} {y} Q {(x0+x1)/2} {y-14} {x1} {y}", 1.6, op=0.55))
    return "".join(out)


def n1p1(pid):
    pal = Pal(pid)
    s = [floor(880), night_window(pid, 640, 170, 880, 390), wall_clock(470, 330, 46, 2, 0)]
    s.append(bed_side(760, 960))
    s.append(E(210, 712, 150, 44, 3, "#ffffff", ghost=True))
    head = amma_ponytail(pal, 1) + amma_head(pal, eyes="wide", brows="worried", mouth="flat", gaze=(-4, 7))
    s.append(G(head, 220, 650, 0.85, rot=-80))
    bl = "M 296 766 C 290 676 360 600 470 600 C 640 596 840 630 950 700 L 956 766 Z"
    s.append(stripes_blanket(bl, (650, 690, 730), 330, 940))
    s.append(sithara_lying(pal, 372, 728, 0.46, dict(eyes="sleep", mouth="paci")))
    s.append(night())
    html = caption(46, 46, 560, "Nobody told me I’d be checking if she’s okay…", 38) + handle_tag()
    return svg_wrap(pid, "".join(s)), html


def n1p2(pid):
    pal = Pal(pid)
    s = [floor(940), wall_clock(820, 300, 46, 2, 5)]
    AX, AY, AS = 640, 430, 0.92
    s.append(G(amma_ponytail(pal, 1) + amma_bust(pal, 520)
               + amma_head(pal, eyes="wide", brows="worried", mouth="flat", gaze=(-6, 7)) + messy(), AX, AY, AS, rot=-8))
    s.append(bed_side(840))
    bl = "M 420 846 C 430 770 540 736 660 738 C 820 736 960 760 1050 800 L 1050 846 Z"
    s.append(stripes_blanket(bl, (780, 810), 470, 1040))
    s.append(sithara_lying(pal, 330, 790, 0.75, dict(eyes="sleep", mouth="paci")))
    s.append(tube2(520, 700, 446, 736, 40, 34))
    s.append(G(hand2(grip=False), 446, 736, 0.9, rot=140))
    s.append(night())
    html = caption(46, 46, 470, "…every. five. minutes.", 40) + handle_tag()
    return svg_wrap(pid, "".join(s)), html


def n1p3(pid):
    pal = Pal(pid)
    s = [window(pid, 420, 130, 640, 340, "clear", curtains=False), C(530, 190, 30, w=2.4, fill=FILL)]
    s.append(SK("M 30 560 Q 540 500 1050 560 L 1050 840 L 30 840 Z", 3, MID))
    s.append(SK("M 30 820 L 1050 820 L 1050 1060 L 30 1060 Z", 3, "#f3f0e8"))
    AX, AY, AS = 330, 450, 0.9
    g = (amma_ponytail(pal, -1) + amma_bust(pal, 520)
         + amma_head(pal, eyes="tired", brows="worried", mouth="flat", gaze=(4, 2)) + messy()
         + tube2(170, 330, 96, 250, 42, 36) + G(mug(), 58, 214, 1.1)
         + G(hand2(grip=True), 96, 250, 1.0, rot=200))
    s.append(G(g, AX, AY, AS))
    SX, SS = 790, 0.72
    SY = 900 - 272 * SS
    arms = s_arm(-78, 104, -140, -30) + s_arm(78, 104, 140, -30)
    s.append(G(sithara_seated(pal, arms="none") + sithara_head(pal, eyes="proud", mouth="smile") + arms, SX, SY, SS))
    bl = ("M 30 1060 L 30 840 C 120 800 300 790 460 806 C 560 816 640 850 700 868 "
          "C 800 856 960 850 1050 860 L 1050 1060 Z")
    s.append(stripes_blanket(bl, (900, 960, 1020), 40, 1040))
    for (x, y, r) in [(680, 520, 18), (930, 500, 14), (960, 620, 10)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(560, 46, 470, "Her: 8 hours of sleep.", 38)
            + caption(46, 940, 330, "Me: 0.", 40) + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", n1p1), ("2", n1p2), ("3", n1p3)]
