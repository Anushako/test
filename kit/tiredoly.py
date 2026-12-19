"""3 a.m. in our bed: the tired olympics.
P1 Amma and Nanna whisper-argue over the score (headboard scoreboard AMMA 2 - NANNA 1), Sithara awake between them.
P2 "Gold medal:" Sithara sitting up, wide awake, beaming, paper gold medal; both parents slumped."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import headboard, pillow, blanket, amma_lying, nanna_lying, sith_lying_front, BLANKET_WIDE, TINT
from wwemat import GRIN

PAPERC = "#fffefa"
MEDAL = "#e4dccb"
WHISPER = 38


def scoreboard():
    """Hand-made paper sign taped to the headboard (text is an HTML label)."""
    x0, y0, x1, y1 = 360, 424, 720, 496
    g = SK(f"M {x0} {y0} L {x1} {y0+4} L {x1-2} {y1} L {x0+2} {y1-2} Z", 2.8, PAPERC)
    for (tx, ty, r) in ((x0 + 8, y0 + 2, -30), (x1 - 8, y0 + 6, 30)):
        g += G(SK("M -22 -9 L 22 -9 L 22 9 L -22 9 Z", 1.6, "#e9e4d8", ghost=False), tx, ty, 1.0, rot=r)
    return g


def score_label():
    return label(540, 461, "AMMA 2 – NANNA 1", 36, rot=0.6, color=INK)


def bedroom(pid):
    s = [floor(900), wall_clock(540, 196, 36, 3, 0)]
    s.append(headboard())
    s.append(scoreboard())
    return "".join(s)


AMMA_CROSS = P("M -56 -34 Q -36 -30 -14 -22", 3.4) + P("M 14 -22 Q 36 -30 56 -34", 3.4)
NANNA_CROSS = P("M -58 -38 Q -36 -34 -14 -28", 5) + P("M 14 -28 Q 36 -34 58 -38", 5)


def nanna_tired_eyes(gx=0, gy=0, droop=0):
    out = []
    for sx in (-1, 1):
        ex = 34 * sx
        out.append(C(ex + gx, 8 + gy + droop * 0.5, 7, w=1, fill=INK))
        out.append(FILLONLY(f"M {ex-17} -12 L {ex+17} -12 L {ex+17} {3+droop} L {ex-17} {3+droop} Z", FILL))
        out.append(P(f"M {ex-16} {4+droop} Q {ex} {-1+droop} {ex+16} {4+droop}", 3.6))
        out.append(P(f"M {ex-12} 18 Q {ex} 24 {ex+12} 18", 1.6, op=0.7))
    return "".join(out)


AXP, AYP, ASP = 300, 590, 0.8
NXP, NYP, NSP = 780, 588, 0.8


# ------------------------------------------------------------------ panels
def t1(pid):
    pal = Pal(pid)
    s = [bedroom(pid)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(amma_lying(pal, AXP, AYP, ASP, dict(eyes="tired", brows="none", mouth="talk", gaze=(9, 2)),
                        rot=9, tail=-1, extra=AMMA_CROSS + messy()))
    s.append(nanna_lying(pal, NXP, NYP, NSP, dict(eyes="none", brows="none", mouth="talk"), rot=-9,
                         extra=nanna_tired_eyes(-8, 1) + NANNA_CROSS))
    s.append(sith_lying_front(pal, 540, 652, 0.56, dict(eyes="open", mouth="smile", gaze=(0, -7))))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    s.append(night(TINT))
    html = (caption(46, 46, 800, "3 a.m. in our bed: the tired olympics.", 44)
            + score_label()
            + pballoon(50, 262, 380, "I fed her twice.", WHISPER, tail=(250, 46, 170))
            + pballoon(640, 238, 390, "I changed her once… loudly.", WHISPER, tail=(150, -30, 160))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def medal():
    """Paper gold medal on a broad paper ribbon (local coords of Sithara's head at 0,0)."""
    out = [SK("M -46 88 L -14 200 L 4 196 L -24 86 Z", 2.4, LIGHT, ghost=False),
           SK("M 46 88 L 14 200 L -4 196 L 24 86 Z", 2.4, LIGHT, ghost=False)]
    out.append(C(0, 214, 44, w=3, fill=MEDAL, ghost=True))
    out.append(C(0, 214, 33, w=1.6, op=0.7))
    out.append(SK(star(0, 214, 22), 2.2, "#fffdf6", ghost=False))
    return "".join(out)


def t2(pid):
    pal = Pal(pid)
    s = [bedroom(pid)]
    s.append(pillow(250, 690, 168, 50) + pillow(830, 690, 168, 50))
    s.append(amma_lying(pal, 250, 626, ASP, dict(eyes="tired", brows="worried", mouth="flat", gaze=(0, 4)),
                        rot=-16, tail=-1, extra=messy()))
    s.append(nanna_lying(pal, 830, 624, NSP, dict(eyes="none", brows="worried", mouth="flat"), rot=16,
                         extra=nanna_tired_eyes(0, 2, droop=4)))
    # Sithara sitting up, arms up, beaming, with her paper gold medal
    SX, SY, SS = 540, 616, 0.62
    arms = s_arm(-74, 108, -176, -40) + s_arm(74, 108, 176, -40)
    g = (arms + sithara_seated(pal, arms="none", legs=()) + sithara_head(pal, eyes="open", mouth="none", gaze=(0, 2))
         + GRIN + medal())
    s.append(G(g, SX, SY, SS))
    for (x, y, r) in [(390, 560, 16), (700, 548, 18), (430, 660, 11), (660, 690, 12), (540, 790, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    bl = ("M 40 1060 L 40 800 C 100 772 200 764 300 768 C 400 772 450 780 540 776 "
          "C 630 780 680 772 780 768 C 880 764 980 772 1040 800 L 1040 1060 Z")
    s.append(blanket(bl, (860, 940, 1016), 80, 1000))
    # slumped: little droop lines over the parents
    for (x, y) in [(250, 500), (830, 500)]:
        s.append(P(f"M {x-30} {y} q 6 16 0 30 M {x} {y-8} q 6 16 0 30 M {x+30} {y} q 6 16 0 30", 2.2, op=0.7))
    s.append(night(TINT))
    html = (caption(46, 46, 330, "Gold medal:", 50)
            + score_label()
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", t1), ("2", t2)]
