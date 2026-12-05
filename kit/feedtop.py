"""Nobody told me: before baby / after baby, what 'that button' means (Anusha's idea, G-rated rework:
Amma from behind, fully clothed; the joke is two excited faces)."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import heart


def amma_behind(pal, AX, AY, AS, tug=True):
    b = (1075 - AY) / AS
    g = amma_bust(pal, b, back=True)
    if tug:   # one hand up at the neckline, tugging the collar
        g += tube2(150, 300, 86, 176, 42, 36) + G(hand2(grip=True), 84, 170, 0.95, rot=-165, flip=True)
    g += amma_back_head(pal)
    return G(g, AX, AY, AS)


def room(pid, pic=True, pl=True):
    return floor(900) + (frame_pic(120, 120, 300, 260, "family") if pic else "") + (plant(990, 900, 0.7) if pl else "")


def nanna_sofa(pal, NX, NY, NS, x0, x1, kw, front=True):
    out = sofa_back(x0, x1, NY - 150 * NS, NY + 250 * NS, pal)
    out += G(nanna_bust(pal, 330) + tha_head(pal, **kw), NX, NY, NS)
    out += sofa_front(x0, x1, NY + 250 * NS, 900, pal, arms=False)
    return out


NKW = dict(eyes="wide", brows="raised", mouth="smile", gaze=(-8, 0))


def baby_chair(pal, SX, SY, SS, cheer=True, eyes="proud"):
    arms = s_arm(-78, 104, -150, -40) + s_arm(78, 104, 150, -40) if cheer else ""
    out = high_chair_back(SX, SY, SS)
    out += G(sithara_seated(pal, arms="none") + arms
             + sithara_head(pal, eyes=eyes, brows="raised", mouth="smile", gaze=(-8, 0)), SX, SY, SS)
    return out + high_chair_tray(SX, SY, SS)


def f1(pid):
    pal = Pal(pid)
    s = [room(pid), nanna_sofa(pal, 790, 470, 0.85, 540, 1040, NKW)]
    s.append(amma_behind(pal, 280, 500, 0.95))
    for (x, y, r) in [(690, 300, 14), (900, 290, 16)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(heart(985, 330, 20) + heart(650, 360, 16))
    html = (caption(46, 46, 660, "Nobody told me what that button would mean. Before baby:", 38) + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def f2(pid):
    pal = Pal(pid)
    s = [room(pid, pl=False), baby_chair(pal, 700, 440, 0.95)]
    s.append(amma_behind(pal, 250, 500, 0.95))
    for (x, y, r) in [(560, 250, 16), (860, 230, 14), (880, 520, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 420, "After baby:", 40)
            + burst2(480, 80, 440, 170, "YAAAY!", 80, seed=5) + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def f3(pid):
    pal = Pal(pid)
    s = [room(pid, pic=False, pl=False)]
    s.append(nanna_sofa(pal, 520, 520, 0.72, 340, 700, NKW))
    s.append(baby_chair(pal, 810, 470, 0.62, eyes="wide"))
    s.append(amma_behind(pal, 170, 540, 0.8))
    s.append(sparkle(430, 330, 12, 2.4) + sparkle(900, 280, 12, 2.4) + heart(640, 330, 14))
    html = (caption(46, 46, 560, "Same button. New customer.", 40)
            + balloon(36, 180, 300, "Same face. Different shift.", 34, tail=(150, -20, 100))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", f1), ("2", f2), ("3", f3)]
