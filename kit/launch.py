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


def n1p1(pid):
    pal = Pal(pid)
    s = [floor(880), night_window(pid, 640, 170, 880, 390), wall_clock(470, 330, 46, 2, 0)]
    # bed
    s.append(SK("M 30 560 L 70 560 L 70 1060 L 30 1060 Z", 3, MID))
    s.append(SK("M 30 760 L 700 760 L 700 860 L 30 860 Z", 3, "#f3f0e8"))
    s.append(SK("M 30 860 L 700 860 L 700 1060 L 30 1060 Z", 3, LIGHT))
    s.append(E(190, 742, 140, 42, 3, "#ffffff", ghost=True))
    head = amma_ponytail(pal, 1) + amma_head(pal, eyes="wide", brows="worried", mouth="flat", gaze=(0, 6))
    s.append(G(head, 200, 690, 0.82, rot=-80))
    bl = "M 262 770 C 250 700 300 650 380 652 C 500 650 620 660 690 700 L 700 772 Z"
    s.append(SK(bl, 3, FILL))
    s.append(P("M 280 740 Q 330 712 400 712", 1.6, op=0.6))
    for (x, y) in [(380, 700), (480, 690), (580, 710), (440, 740), (640, 740)]:
        s.append(SK(star(x, y, 10), 1.4, LIGHT, ghost=False))
    # crib with Sithara
    s.append(crib_back(740, 1040, 600, 760, pal))
    s.append(sithara_lying(pal, 800, 712, 0.42, dict(eyes="sleep", mouth="paci")))
    s.append(crib_front(740, 1040, 600, 800, pal, gap=(760, 860)))
    s.append(night())
    html = caption(46, 46, 560, "Nobody told me I’d keep checking if she’s still breathing…", 36) + handle_tag()
    return svg_wrap(pid, "".join(s)), html


def n1p2(pid):
    pal = Pal(pid)
    s = [floor(940), wall_clock(170, 330, 46, 2, 5)]
    AX, AY, AS = 640, 400, 0.95
    s.append(G(amma_ponytail(pal, 1) + amma_bust(pal, 520)
               + amma_head(pal, eyes="wide", brows="worried", mouth="flat", gaze=(-6, 7)) + messy(), AX, AY, AS))
    s.append(crib_back(160, 920, 640, 860, pal))
    s.append(sithara_lying(pal, 360, 800, 0.8, dict(eyes="sleep", mouth="paci")))
    s.append(tube2(AX - 150 * AS, AY + 300 * AS, 452, 740, 42 * AS, 36 * AS))
    s.append(G(hand2(grip=False), 452, 740, 0.95, rot=125))
    s.append(crib_front(160, 920, 640, 900, pal, gap=(250, 520)))
    s.append(night())
    html = caption(46, 46, 470, "…every. five. minutes.", 40) + handle_tag()
    return svg_wrap(pid, "".join(s)), html


def n1p3(pid):
    pal = Pal(pid)
    s = [floor(940), window(pid, 420, 150, 640, 360, "clear", curtains=False)]
    s.append(C(530, 210, 30, w=2.4, fill=FILL))
    AX, AY, AS = 300, 430, 0.88
    g = (amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + amma_body(pal, (1075 - AY) / AS)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
         + amma_head(pal, eyes="tired", brows="worried", mouth="flat", gaze=(4, 2)) + messy()
         + tube2(170, 330, 96, 250, 42, 36) + G(mug(), 58, 214, 1.1)
         + G(hand2(grip=True), 96, 250, 1.0, rot=200, flip=False))
    s.append(G(g, AX, AY, AS))
    SX, SY, SS = 830, 600, 0.7
    s.append(crib_back(640, 1040, 660, SY + 272 * SS, pal))
    arms = s_arm(-78, 104, -140, -30) + s_arm(78, 104, 140, -30)
    s.append(G(sithara_seated(pal, arms="none") + sithara_head(pal, eyes="proud", mouth="smile") + arms, SX, SY, SS))
    s.append(crib_front(640, 1040, int(SY + 157 * SS), int(SY + 272 * SS + 40), pal))
    for (x, y, r) in [(700, 470, 18), (960, 460, 14), (980, 560, 10)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(560, 46, 470, "Her: 8 hours of sleep.", 38)
            + caption(46, 900, 330, "Me: 0.", 40) + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", n1p1), ("2", n1p2), ("3", n1p3)]
