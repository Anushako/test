"""Backup idea: "Sleep when the baby sleeps." Amma does every chore instead; the moment she lies down, the baby wakes."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std, bucket
from gas import headboard, pillow, blanket, amma_lying, sith_lying_front

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


def plates(x, y, n=4):
    out = []
    for k in range(n):
        out.append(E(x, y - k * 16, 74, 14, 2.6, "#ffffff"))
    return "".join(out)


def bottle(x, y, s=1.0):
    g = (SK("M -22 0 L 22 0 L 22 -90 Q 22 -104 8 -108 L -8 -108 Q -22 -104 -22 -90 Z", 2.6, "#ffffff")
         + SK("M -14 -108 L 14 -108 L 14 -124 L -14 -124 Z", 2.2, LIGHT, ghost=False)
         + SK("M -6 -124 Q 0 -150 6 -124 Z", 2, LIGHT, ghost=False)
         + P("M -22 -30 L -10 -30 M -22 -50 L -10 -50 M -22 -70 L -10 -70", 1.4, op=0.7))
    return G(g, x, y, s)


def speed(x0, y0, n=5, ln=90, gap=34, w=2.6):
    return "".join(P(f"M {x0} {y0+k*gap} L {x0+ln} {y0+k*gap}", w, op=0.8) for k in range(n))


# ------------------------------------------------------------------ panels
def s1(pid):
    pal = Pal(pid)
    s = [floor(900), wall_clock(560, 250, 40, 1, 0)]
    # the big bed on the left two-thirds
    s.append(SK("M 50 780 L 50 470 Q 50 440 80 440 L 600 440 Q 630 440 630 470 L 630 780 Z", 3, MID))
    s.append(P("M 86 486 L 594 486", 1.4, op=0.5))
    s.append(pillow(200, 680, 120, 40) + pillow(470, 680, 120, 40))
    s.append(sith_lying_front(pal, 330, 676, 0.56, dict(eyes="sleep", mouth="smile")))
    bl = ("M 40 1060 L 40 800 C 120 780 240 772 330 776 C 420 780 520 790 650 806 L 650 1060 Z")
    s.append(blanket(bl, (870, 950, 1020), 60, 640))
    # doorway on the right, Amma slipping out
    s.append(door(740, 240, 1010, 1060))
    s.append(amma_std(pal, 880, 500, 0.66, dict(eyes="wide", brows="raised", mouth="flat", gaze=(-9, 2)), tail=1))
    html = (caption(46, 46, 640, "Everyone said: “Sleep when the baby sleeps.”", 40)
            + sfx(300, 520, "z z z", 40, rot=-12, weight=400, color="#5c5c5c")
            + sfx(640, 300, "tiptoe…", 34, rot=-6, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def s2(pid):
    pal = Pal(pid)
    s = [floor(860)]
    AX, AY, AS = 560, 400, 0.8
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="squeeze", brows="worried", mouth="grimace"), tired=True))
    s.append(sweat(AX + 96, AY - 72, 1.2) + sweat(AX - 104, AY - 40, 1.0))
    s.append(speed(330, 520, 5, 110, 40) + speed(760, 560, 5, 110, 40))
    # the chores, all done at speed
    s.append(bucket(170, 960, 1.0))
    for (x, y, r) in [(130, 820, -20), (200, 810, 15)]:
        s.append(G(SK("M -30 -20 L 30 -20 L 34 20 L -34 20 Z", 2.2, LIGHT, ghost=False), x, y, 1.0, rot=r))
    s.append(plates(880, 980, 5))
    s.append(bottle(800, 990, 0.9) + bottle(960, 990, 0.9))
    html = (caption(46, 46, 360, "So I did the…", 40)
            + caption(700, 46, 334, "✓ laundry<br>✓ dishes<br>✓ bottles<br>✓ floor<br>✓ more laundry", 34)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def s3(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(SK("M 30 560 L 1050 560 L 1050 1060 L 30 1060 Z", 3, MID))        # headboard, close
    s.append(pillow(540, 790, 470, 110))
    s.append(amma_lying(pal, 360, 690, 1.45, dict(eyes="tired", brows="normal", mouth="flat", gaze=(10, 2)),
                        rot=-6, tail=-1, extra=messy()))
    s.append(sith_lying_front(pal, 790, 690, 1.0, dict(eyes="wide", brows="raised", mouth="smile", gaze=(-12, 2))))
    bl = "M 30 1060 L 30 950 C 200 930 400 928 560 936 C 760 946 900 940 1050 950 L 1050 1060 Z"
    s.append(blanket(bl, (1000, 1040), 40, 1040))
    for (x, y, r) in [(900, 520, 16), (680, 540, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 520, "The second I lay down…", 40)
            + balloon(700, 230, 260, "HI!", 64, tail=(120, -10, 150), pad="18px 30px")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", s1), ("2", s2), ("3", s3)]
