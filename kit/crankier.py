"""Nobody told me I'd have to wait my turn to be cranky.
Anusha's idea: "Moms can't be the crankier ones anymore" (scene chosen by Claude; she gave no scene)."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std, sith_floor, block

TINT = 0.08

WOBBLE = P("M -22 66 q 6 -6 11 0 q 6 6 11 0 q 6 -6 11 0 q 6 6 11 0", 3)
CALM = P("M -16 62 Q 0 70 16 62", 3)


def storm(x, y, s=1.0, raining=True, frozen=False, seed=2):
    out = [dcloud(x - 40 * s, y, 1.25 * s, fill=MID), dcloud(x + 60 * s, y + 10 * s, 1.0 * s, fill=MID)]
    if raining:
        out.append(rain(x - 120 * s, y + 30 * s, x + 130 * s, y + 110 * s, 10, ln=34 * s, slant=6, w=2.2, op=0.8, seed=seed))
    if frozen:
        for k, dx in enumerate((-90, -40, 10, 60, 110)):
            out.append(G(SK("M 0 -10 Q 7 2 0 8 Q -7 2 0 -10 Z", 2, "#ffffff", ghost=False),
                         x + dx * s, y + (46 + (k % 2) * 22) * s, 1.1 * s))
    return "".join(out)


def room(pid, frame=True):
    return floor(880) + (frame_pic(870, 380, 1010, 500, "family") if frame else "")


def blocks():
    return block(420, 905, 46, "star") + block(474, 905, 46, "A") + block(447, 860, 46, "B")


AX, AY, AS = 700, 440, 0.82


# ------------------------------------------------------------------ panels
def c1(pid):
    pal = Pal(pid)
    s = [room(pid), blocks()]
    s.append(sith_floor(pal, 250, 726, 0.66, dict(eyes="open", brows="normal", mouth="smile", gaze=(8, 6))))
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="open", brows="worried", mouth="x", gaze=(-4, 2)), tired=True))
    s.append(G(WOBBLE, AX, AY, AS))
    s.append(tear(AX - 52, AY + 40, 0.9) + tear(AX + 52, AY + 40, 0.9))
    s.append(storm(AX, 214, 1.0))
    s.append(night(TINT))
    html = (caption(46, 46, 450, "Nobody told me I’d have to wait my turn to be cranky.", 38)
            + balloon(46, 262, 530, "That’s it. I’m going to cry.", 36, tail=(430, 120, 130), pad="24px 30px")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def c2(pid):
    pal = Pal(pid)
    s = [room(pid), blocks().replace("", "") ]
    arms = s_arm(-78, 104, -150, -20) + s_arm(78, 104, 150, -20)
    s.append(sith_floor(pal, 250, 726, 0.66, dict(eyes="cry", brows="sad", mouth="wail"), arms=arms))
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="wide", brows="raised", mouth="flat", gaze=(-10, 4)), tired=True))
    s.append(storm(AX, 214, 1.0, raining=False, frozen=True))
    for (x, y, r) in [(150, 640, -30), (350, 640, 30)]:
        s.append(tear(x, y, 1.2, rot=r))
    s.append(night(TINT))
    html = (burst2(40, 250, 520, 250, "WAAAAAH!", 74, tip=(210, 360), seed=4)
            + sfx(830, 330, "!", 80, rot=6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def c3(pid):
    pal = Pal(pid)
    s = [room(pid, frame=False), blocks()]
    g, (SX, SY, SS) = amma_hold(pal, 520, 430, 0.86, 1,
                                dict(eyes="closed", brows="normal", mouth="x"),
                                dict(eyes="cry", brows="sad", mouth="wail"))
    s.append(g)
    s.append(G(CALM + messy(), 520, 430, 0.86))
    # the storm, shrunk to one sad little puff
    s.append(dcloud(520, 250, 0.45, fill=MID) + G(SK("M 0 -10 Q 7 2 0 8 Q -7 2 0 -10 Z", 2, "#ffffff", ghost=False), 524, 284, 0.9))
    # gentle pats
    for (x, y) in [(SX + 70, SY + 40), (SX + 84, SY + 70)]:
        s.append(P(f"M {x} {y} q 14 -6 22 4", 2.4))
    s.append(night(TINT))
    html = (balloon(610, 200, 400, "Okay, okay… you go&nbsp;first.", 38, tail=(50, -40, 130))
            + sfx(820, 640, "pat pat", 40, rot=-8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", c1), ("2", c2), ("3", c3)]
