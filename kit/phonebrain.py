"""Nobody told me about mom brain: searching for the phone while holding it (and calling Nanna from it)."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import DENIM


# ------------------------------------------------------------------ helpers (local coords, head at 0,0)
def phone_up(sx, wx=290, wy=210, ex=250, ey=380):
    """Arm out from the sleeve, elbow down, forearm up, phone held up in the hand."""
    out = [tube2(sx * 160, 290, sx * ex, ey, 42, 38), tube2(sx * ex, ey, sx * wx, wy, 38, 34)]
    out.append(G(phone_shape(46, 96), sx * (wx + 4), wy - 66, 1.0, rot=6 * sx))
    rot, flip = (-90, False) if sx > 0 else (90, True)
    out.append(G(hand2(grip=True), sx * wx, wy, 1.0, rot=rot, flip=flip))
    return "".join(out)


def phone_ear(sx):
    """Phone pressed to the ear (from the standing body's sleeve)."""
    rot, flip = (-90, False) if sx > 0 else (90, True)
    return (tube2(sx * 176, 290, sx * 124, 98, 42, 34) + G(phone_shape(46, 96), sx * 100, 24, 1.0, rot=-14 * sx)
            + G(hand2(grip=True), sx * 124, 98, 1.0, rot=rot - 8 * sx, flip=flip))


def glasses_on_head():
    return (C(-36, -118, 26, w=3, fill="#e9e6df") + C(36, -118, 26, w=3, fill="#e9e6df")
            + P("M -10 -120 Q 0 -128 10 -120", 3) + P("M -62 -116 L -86 -96 M 62 -116 L 86 -96", 2.6))


def amma_custom(pal, b, head_kw, right_arm, down_side=-1, extra=""):
    g = amma_ponytail(pal, -1 if down_side < 0 else 1)
    g += amma_arm_down(pal, down_side)
    g += right_arm + amma_body(pal, b) + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + amma_head(pal, **head_kw)
    return g + extra


def cushion(x, y, rot=0, s=1.0):
    d = "M -70 -36 Q -80 -40 -76 -28 Q -84 0 -76 28 Q -80 40 -66 36 Q 0 46 66 36 Q 80 40 76 28 Q 84 0 76 -28 Q 80 -40 66 -36 Q 0 -46 -70 -36 Z"
    return G(SK(d, 2.8, "#e6e1d5") + P("M -40 -10 Q 0 4 40 -10", 1.3, op=0.5), x, y, s, rot=rot)


def living(pid, pal):
    return floor(930) + frame_pic(760, 140, 940, 280, "family") + sofa_back(380, 1010, 560, 800, pal)


# ------------------------------------------------------------------ panels
def p1(pid):
    pal = Pal(pid)
    s = [living(pid, pal)]
    AX, AY, AS = 330, 420, 0.82
    b = (1075 - AY) / AS
    s.append(G(amma_custom(pal, b, dict(eyes="wide", brows="worried", mouth="gasp", gaze=(6, 6)),
                           phone_up(1), extra=messy() + glasses_on_head()), AX, AY, AS))
    s.append(sofa_front(380, 1010, 800, 930, pal, arms=False))
    # cushions flying out of the sofa
    s.append(cushion(760, 420, -24, 0.9) + cushion(930, 520, 30, 0.8) + cushion(720, 660, 10, 0.75))
    for (x, y, a) in [(700, 500, -40), (880, 600, 20), (690, 730, -10)]:
        s.append(P(f"M {x} {y} q 10 30 0 50", 2.4, op=0.7))
    s.append(sweat(AX - 110, AY - 60, 1.1))
    html = (caption(46, 46, 640, "Nobody told me about mom brain.", 42)
            + sfx(600, 300, "WHERE IS IT?!", 50, rot=-4)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def p2(pid):
    pal = Pal(pid)
    s = [living(pid, pal)]
    s.append(cushion(560, 960, 8, 0.8) + cushion(820, 990, -12, 0.85) + cushion(120, 980, 20, 0.7))
    AX, AY, AS = 560, 420, 0.82
    b = (1075 - AY) / AS
    s.append(G(amma_custom(pal, b, dict(eyes="wide", brows="worried", mouth="talk", gaze=(-6, 0)),
                           phone_ear(1), extra=messy() + glasses_on_head()), AX, AY, AS))
    s.append(sweat(AX - 120, AY - 40, 1.1))
    html = (balloon(46, 60, 470, "Have you seen my phone?! I can’t find it anywhere!", 40, tail=(330, 90, 110))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def p3(pid):
    pal = Pal(pid)
    s = [floor(930), door(70, 150, 330, 930)]
    s.append(cushion(560, 990, 8, 0.8) + cushion(930, 950, -12, 0.7))
    # Nanna just home, in the doorway, phone at his ear, deadpan
    NX, NY, NS = 200, 360, 0.74
    b = (1075 - NY) / NS
    g = (nanna_arm_down(pal, -1) + nanna_body(pal, b) + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1)
         + tha_head(pal, eyes="open", brows="normal", mouth="flat", gaze=(8, 2)) + phone_ear(1))
    s.append(G(g, NX, NY, NS))
    # Amma staring at the phone in her own hand
    AX, AY, AS = 720, 430, 0.82
    bA = (1075 - AY) / AS
    s.append(G(amma_custom(pal, bA, dict(eyes="wide", brows="raised", mouth="flat", gaze=(-8, -4)),
                           phone_up(-1, wx=210, wy=170, ex=230, ey=380), down_side=1, extra=messy() + glasses_on_head()), AX, AY, AS))
    s.append(sweat(AX + 100, AY - 70, 1.2))
    html = (balloon(330, 60, 420, "…You’re calling me from it.", 40, tail=(70, -120, 120))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", p1), ("2", p2), ("3", p3)]
