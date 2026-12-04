"""Nobody told me: the ₹3,000 toy vs the steel tumbler and the cardboard box it came in.
One sentence across three panels; the joke lands on the box."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std, sith_floor

STEEL = "#e4e6e8"
CARD = "#d8cdb6"
CARD_D = "#c2b69c"


# ------------------------------------------------------------------ props
def fancy_toy(x, y, s=1.0, tag=True, tilt=0):
    """Activity cube: buttons, a dial, a bead maze on top. (x, y) = bottom centre."""
    out = [SK("M -150 0 L -150 -230 L 150 -230 L 150 0 Z", 3.2, "#f3f0e8")]
    out.append(SK("M -150 -230 L -110 -270 L 190 -270 L 150 -230 Z", 3, LIGHT))
    out.append(SK("M 150 0 L 190 -40 L 190 -270 L 150 -230 Z", 3, MID))
    # buttons and dial
    for (bx, by, r) in [(-90, -160, 26), (-20, -160, 26), (50, -160, 26)]:
        out.append(C(bx, by, r, w=2.8, fill=LIGHT) + C(bx, by, r * 0.45, w=1.6, fill="#ffffff"))
    out.append(C(90, -70, 40, w=3, fill="#ffffff") + P("M 90 -70 L 112 -96", 3))
    for k in range(8):
        a = math.radians(k * 45)
        out.append(P(f"M {90+46*math.cos(a):.0f} {-70+46*math.sin(a):.0f} l {6*math.cos(a):.0f} {6*math.sin(a):.0f}", 1.6))
    out.append(SK("M -120 -40 L 20 -40 L 20 -100 L -120 -100 Z", 2.4, "#ffffff", ghost=False))
    for k in range(5):
        out.append(SK(f"M {-108+k*26} -48 L {-90+k*26} -48 L {-90+k*26} -92 L {-108+k*26} -92 Z", 1.4, LIGHT, ghost=False))
    # bead maze
    wire = "M -100 -250 C -100 -380 -20 -400 0 -330 C 20 -270 80 -420 120 -330 L 130 -260"
    out.append(P(wire, 4))
    for t in (0.15, 0.35, 0.55, 0.75):
        bx = -100 + 230 * t
        by = -330 - 60 * math.sin(t * math.pi * 2.2)
        out.append(C(bx, by, 16, w=2.6, fill=LIGHT if t < 0.5 else "#ffffff"))
    g = "".join(out)
    if tag:
        g += P("M -110 -268 Q -150 -300 -190 -250", 2) + G(SK("M -54 -26 L 54 -26 L 54 26 L -54 26 L -70 0 Z", 2.6, "#ffffff", ghost=False), -210, -226, 1.0, rot=-10)
    return G(g, x, y, s, rot=tilt)


def tumbler(x, y, s=1.0, rot=0):
    d = "M -46 -120 L 46 -120 L 36 0 L -36 0 Z"
    g = (SK(d, 3, STEEL) + E(0, -120, 46, 10, 2.6, "#f4f5f6")
         + P("M -26 -104 L -20 -14", 4, stroke="#ffffff") + P("M 24 -100 L 18 -20", 1.6, op=0.5)
         + P("M -40 -84 L 40 -84", 1.2, op=0.4))
    return G(g, x, y, s, rot=rot)


def spoon(x0, y0, x1, y1):
    return P(f"M {x0} {y0} L {x1} {y1}", 5) + P(f"M {x0} {y0} L {x1} {y1}", 2.2, stroke=STEEL)


def box_back(x0, x1, ytop):
    """Back wall + back flap of an open cardboard box."""
    return (SK(f"M {x0+30} {ytop-40} L {x1-30} {ytop-40} L {x1} {ytop} L {x0} {ytop} Z", 3, CARD_D)
            + SK(f"M {x0+40} {ytop-40} L {x1-40} {ytop-40} L {x1-60} {ytop-150} L {x0+60} {ytop-150} Z", 3, CARD))


def box_front(x0, x1, ytop, ybot):
    out = [SK(f"M {x0} {ytop} L {x1} {ytop} L {x1} {ybot} L {x0} {ybot} Z", 3.2, CARD)]
    out.append(SK(f"M {x0} {ytop} L {x0-90} {ytop-70} L {x0-60} {ytop+30} L {x0} {ytop+40} Z", 3, CARD_D))   # left flap
    out.append(SK(f"M {x1} {ytop} L {x1+90} {ytop-70} L {x1+60} {ytop+30} L {x1} {ytop+40} Z", 3, CARD_D))   # right flap
    out.append(SK(f"M {x0+(x1-x0)/2-40} {ytop} L {x0+(x1-x0)/2+40} {ytop} L {x0+(x1-x0)/2+40} {ytop+90} "
                  f"L {x0+(x1-x0)/2-40} {ytop+90} Z", 1.6, "#e9e1cf", ghost=False))                       # tape
    for k in range(4):
        out.append(P(f"M {x0+20} {ytop+120+k*40} L {x1-20} {ytop+124+k*40}", 1, op=0.25))
    return "".join(out)


def room(pid):
    return floor(860) + window(pid, 700, 120, 950, 360, "clear", curtains=True) + plant(120, 860, 0.8)


# ------------------------------------------------------------------ panels
def t1(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(fancy_toy(560, 940, 0.92))
    for (x, y, r) in [(330, 470, 18), (790, 450, 16), (380, 650, 12), (820, 640, 14), (600, 360, 12)]:
        s.append(sparkle(x, y, r, 2.6))
    s.append(sith_floor(pal, 170, 680, 0.66, dict(eyes="wide", brows="raised", mouth="o", gaze=(9, -2))))
    s.append(amma_std(pal, 880, 440, 0.76, dict(eyes="open", brows="raised", mouth="smile", gaze=(-9, 4)), tail=1))
    html = (caption(46, 46, 580, "Nobody told me I’d spend ₹3,000 on a toy…", 40)
            + label(367, 732, "₹3,000", 30, rot=-10, font=FONT_D)
            + sfx(330, 230, "TA-DA!", 66, rot=-6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def t2(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(fancy_toy(905, 985, 0.46, tag=True, tilt=-10))
    SX, SY, SS = 500, 640, 0.9
    hx, hy = (722 - SX) / SS, (716 - SY) / SS          # spoon hand, mid-strike
    arms = s_arm(-78, 104, -160, -30) + s_arm(78, 104, hx, hy)
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="proud", brows="raised", mouth="smile")))
    s.append(tumbler(696, 852, 0.85, rot=180))          # upside down on the floor beside her
    s.append(spoon(728, 708, 700, 846))
    s.append(G(arms, SX, SY, SS))
    for (x0, y0, x1, y1) in [(654, 842, 620, 822), (652, 858, 614, 864), (744, 842, 776, 820), (746, 858, 786, 862)]:
        s.append(P(f"M {x0} {y0} L {x1} {y1}", 2.6))
    html = (caption(46, 46, 600, "…so she could bang a steel tumbler…", 40)
            + sfx(770, 620, "CLANG!", 72, rot=8)
            + sfx(150, 560, "CLANG!", 56, rot=-10)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def t3(pid):
    pal = Pal(pid)
    s = [room(pid)]
    bx0, bx1, btop, bbot = 330, 750, 720, 1000
    s.append(box_back(bx0, bx1, btop))
    SX, SY, SS = 540, 560, 0.95
    arms = s_arm(-78, 104, -170, -40) + s_arm(78, 104, 170, -40)
    s.append(G(sithara_seated(pal, arms="none", legs=()) + arms
               + sithara_head(pal, eyes="proud", brows="raised", mouth="smile"), SX, SY, SS))
    s.append(box_front(bx0, bx1, btop, bbot))
    # the toy, abandoned on its side, and the tumbler rolled away
    s.append(fancy_toy(930, 900, 0.38, tag=True, tilt=-80))
    s.append(tumbler(200, 990, 0.85, rot=-70))
    for (x, y, r) in [(300, 440, 18), (790, 430, 16), (250, 620, 12), (830, 600, 14)]:
        s.append(sparkle(x, y, r, 2.6))
    html = (caption(46, 46, 560, "…and sit in the box it came in.", 40)
            + label(540, 870, "THIS SIDE UP ↑", 28, font=FONT_D)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", t1), ("2", t2), ("3", t3)]
