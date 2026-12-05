"""Nobody told me: crying comes as a multiple-choice question.
Anusha's idea: judging if it's hunger or sleep becomes critical thinking at the peak crying moment.
P1 wailing / P2 the quiz in Amma's head / P3 tried A, tried B / P4 answer: C (both)."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import thought
from kit2 import biscuit


def room(pid, clock=True, pic=True):
    s = [floor(920)]
    if clock:
        s.append(wall_clock(140, 300, 46, 7, 20))
    if pic:
        s.append(frame_pic(860, 140, 1010, 270, "family"))
    return "".join(s)


def wail_arms():
    return s_arm(-78, 104, -150, -20) + s_arm(78, 104, 150, -20)


def rock_arcs(xs, y0, y1):
    out = []
    for (x, sx) in xs:
        for k, y in enumerate((y0, y1)):
            out.append(P(f"M {x+sx*k*14} {y} q {sx*18} 24 0 48", 2.6, op=0.8))
    return "".join(out)


def bowl_spilled(x, y):
    out = [G(SK("M -70 -10 Q 0 70 70 -10 Z", 3, "#ffffff") + E(0, -10, 70, 14, 2.6, "#f3e9c8"), x, y, 1.0, rot=-28)]
    out.append(SK(f"M {x+40} {y+34} C {x+80} {y+20} {x+150} {y+30} {x+170} {y+52} C {x+130} {y+70} {x+70} {y+66} {x+40} {y+34} Z",
                  2.2, "#f3e9c8", ghost=False))
    out.append(P(f"M {x-120} {y+50} L {x-40} {y+30}", 5) + E(x - 30, y + 28, 16, 9, 2.4, "#e4e6e8"))
    for (dx, dy) in [(190, 40), (200, 20), (110, 78)]:
        out.append(C(x + dx, y + dy, 5, w=1.4, fill="#f3e9c8"))
    return "".join(out)


# ------------------------------------------------------------------ panels
def h1(pid):
    pal = Pal(pid)
    AX, AY, AS = 500, 470, 0.85
    s = [room(pid)]
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1,
                                dict(eyes="wide", brows="worried", mouth="flat", gaze=(8, 4)),
                                dict(eyes="cry", brows="sad", mouth="wail"),
                                sith_arms="none", sith_extra=wail_arms())
    s.append(g)
    s.append(sweat(AX - 96, AY - 70, 1.1))
    for (x, y, r) in [(SX - 100, SY - 80, -30), (SX + 104, SY - 84, 30)]:
        s.append(tear(x, y, 1.2, rot=r))
    html = (caption(46, 46, 560, "Nobody told me crying comes as a multiple-choice question.", 40)
            + burst2(600, 280, 420, 230, "WAAAH!", 72, tip=(110, 310), seed=4)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def h2(pid):
    pal = Pal(pid)
    AX, AY, AS = 320, 590, 1.25
    s = [floor(980), wall_clock(130, 150, 56, 7, 21)]
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1,
                                dict(eyes="wide", brows="worried", mouth="flat", gaze=(4, -8)),
                                dict(eyes="cry", brows="sad", mouth="wail"),
                                sith_arms="none", sith_extra=wail_arms())
    s.append(g)
    s.append(G(messy(), AX, AY, AS))
    s.append(sweat(AX + 128, AY - 110, 1.3) + sweat(AX - 140, AY - 60, 1.1))
    quiz = ('<div style="text-align: left; line-height: 1.22">'
            '<b>Why is she crying?</b><br>A) Hungry<br>B) Sleepy<br>C) Both<br>D) None of the above</div>')
    html = (thought(470, 50, 570, 430, quiz, 38, trail=((470, 470, 18), (430, 508, 12), (402, 536, 8)))
            + sfx(40, 230, "TICK TOCK", 38, rot=-8, weight=400)
            + sfx(760, 620, "WAAAH!", 60, rot=8)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def h3(pid):
    pal = Pal(pid)
    AX, AY, AS = 540, 460, 0.82
    s = [room(pid, clock=False, pic=False)]
    s.append(bowl_spilled(230, 950))
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1,
                                dict(eyes="squeeze", brows="worried", mouth="grimace"),
                                dict(eyes="cry", brows="sad", mouth="wail"),
                                sith_arms="none", sith_extra=wail_arms())
    s.append(g)
    s.append(G(messy(), AX, AY, AS))
    s.append(rock_arcs([(400, -1), (880, 1)], 640, 700))
    for (x, y, r) in [(SX - 100, SY - 80, -30), (SX + 104, SY - 84, 30), (SX + 130, SY - 30, 60)]:
        s.append(tear(x, y, 1.2, rot=r))
    html = (caption(46, 46, 470, "A) Food? Rejected.", 38)
            + caption(46, 150, 470, "B) Rocking? LOUDER.", 38)
            + burst2(560, 80, 470, 290, "WAAAAAH!!", 54, tip=(170, 430), seed=9)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def h4(pid):
    pal = Pal(pid)
    AX, AY, AS = 470, 470, 0.88
    s = [room(pid, clock=False), wall_clock(140, 300, 46, 7, 31)]
    munch = (s_arm(78, 104, 34, 74) + biscuit(28, 72, 26, bitten=True)
             + "".join(C(x, y, 4, w=1, fill=LIGHT) for (x, y) in [(-10, 110), (14, 124), (40, 116), (-24, 132)]))
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1,
                                dict(eyes="tired", brows="worried", mouth="flat", gaze=(6, 4)),
                                dict(eyes="sleep", brows="normal", mouth="smile"),
                                sith_arms="none", sith_extra=munch)
    s.append(g)
    s.append(G(messy(), AX, AY, AS))
    s.append(sweat(AX - 100, AY - 60, 1.1))
    html = (caption(46, 46, 400, "Ten minutes later.", 40)
            + balloon(170, 190, 330, "Answer: C.", 44, tail=(230, 40, 90))
            + sfx(SX + 70, SY - 150, "munch", 38, rot=-10, weight=400)
            + sfx(SX + 96, SY - 96, "z z z", 34, rot=-12, weight=400, color="#5c5c5c")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", h1), ("2", h2), ("3", h3), ("4", h4)]
