"""Nobody told me about growth spurts (Anusha's idea: growth spurts come with extra crankiness).
Monday: sweet. Wednesday: wailing because the banana broke. Friday: bigger, and so is the attitude."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std, sith_floor
from kit2 import tiny_onesie
from cast import _heart

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"
BANANA = "#efe6c4"
FLOOR_Y = 800


def room(pid):
    return floor(FLOOR_Y) + window(pid, 690, 110, 940, 330, "clear", curtains=True) + plant(110, FLOOR_Y, 0.75)


def banana_half(x, y, s=1.0, rot=0, flip=False):
    d = "M 0 0 C 20 -40 70 -60 120 -54 C 90 -36 50 -16 20 18 Z"
    g = (SK(d, 2.8, BANANA) + P("M 10 2 C 34 -26 70 -42 108 -48", 1.2, op=0.5)
         + SK("M 116 -56 L 132 -62 L 128 -48 Z", 2, MID, ghost=False))
    # broken end
    g += P("M 0 0 L 6 -6 L 10 4 L 16 -2 L 20 18", 2)
    return G(g, x, y, s, rot=rot, flip=flip)


# ------------------------------------------------------------------ panels
def g1(pid):
    pal = Pal(pid)
    s = [room(pid)]
    SX, SS = 470, 0.85
    SY = 905 - 286 * SS
    hug = s_arm(-78, 104, -30, 150) + s_arm(78, 104, 30, 150)
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="proud", brows="normal", mouth="smile"), arms=hug))
    s.append(amma_std(pal, 820, 420, 0.8, dict(eyes="closed", brows="normal", mouth="smile", gaze=(-6, 4))))
    for (x, y, r) in [(330, 520, 16), (610, 500, 14), (280, 680, 12), (640, 680, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(SK(_heart(470, 470, 20), 2.4, LIGHT, ghost=False) + SK(_heart(560, 430, 13), 2, LIGHT, ghost=False))
    html = (caption(46, 46, 560, "Nobody told me about growth spurts.", 40)
            + label(470, 990, "Monday.", 64, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g2(pid):
    pal = Pal(pid)
    s = [room(pid)]
    SX, SS = 400, 0.85
    SY = 905 - 286 * SS
    # arms up, a banana half in each fist
    lh, rh = (-150, -10), (150, -10)
    arms = s_arm(-78, 104, *lh) + s_arm(78, 104, *rh)
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="cry", brows="sad", mouth="wail"), arms=arms))
    s.append(banana_half(SX + lh[0] * SS - 6, SY + lh[1] * SS - 6, 0.8, rot=200, flip=True))
    s.append(banana_half(SX + rh[0] * SS + 6, SY + rh[1] * SS - 6, 0.8, rot=-20))
    for (x, y, r) in [(SX - 96, SY - 70, -30), (SX + 98, SY - 74, 30)]:
        s.append(tear(x, y, 1.1, rot=r))
    s.append(amma_std(pal, 830, 420, 0.8, dict(eyes="wide", brows="raised", mouth="flat", gaze=(-9, 6))))
    s.append(sweat(830 + 92, 420 - 70, 1.1))
    html = (caption(46, 46, 340, "Wednesday.", 40)
            + burst2(150, 270, 400, 200, "WAAAH!", 64, seed=4)
            + label(400, 990, "The banana broke in half.", 46, color=INK, font=FONT_D, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def g3(pid):
    pal = Pal(pid)
    s = [room(pid)]
    AX, AY, AS = 330, 400, 0.82
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="tired", brows="raised", mouth="flat", gaze=(9, 6))))
    hx, hy = AX + 162 * AS, AY + 506 * AS          # Amma's right hand
    s.append(tiny_onesie(hx + 4, hy - 6, 0.95))
    # bigger Sithara, arms crossed, onesie riding up over her tummy
    SX, SS = 740, 1.08
    SY = 935 - 286 * SS
    tummy = (SK("M -88 250 C -84 284 84 284 88 250 Z", 2.6, FILL) + P("M -4 262 Q 0 268 4 262", 1.8))
    crossed = (s_arm(-78, 104, 46, 176) + s_arm(78, 104, -46, 162))
    s.append(G(sithara_seated(pal, arms="none", legs=()), SX, SY, SS))
    s.append(G(tummy, SX, SY, SS))
    feet = "".join(E(sx * 50, 286, 30, 17, 2.8, FILL) for sx in (-1, 1))
    s.append(G(feet + crossed + sithara_head(pal, eyes="open", brows="determined", mouth="flat", gaze=(-6, 0)),
               SX, SY, SS))
    # growth marks: "too short" arrows on the onesie
    html = (caption(46, 46, 300, "Friday.", 40)
            + balloon(380, 110, 360, "She grew overnight.", 38, tail=(70, -40, 120), pad="22px 30px")
            + label(540, 992, "So did the attitude.", 60, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", g1), ("2", g2), ("3", g3)]
