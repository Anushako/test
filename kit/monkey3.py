"""Little monkey (3/3). Anusha's idea, Dec 2026. Switching sides at 2 months vs at 18 months.
Night, the big bed (never a crib). No feeding is drawn in either panel: P1 is the gentle hand-over, P2 the climb.
Nothing of Amma's chest is drawn; her T-shirt and the blanket cover her. No advice."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from monkey1 import *
from cast import _heart
from gas import amma_lying, blanket

TINT = 0.16
AX, AY, AS = 440, 322, 1.0


def dashed_arc(d, w=2.6):
    return P(d, w, op=0.75, extra=' stroke-dasharray="14 12"')


def arrow_head(x, y, rot):
    return G(P("M -18 -12 L 0 0 L -18 12", 3), x, y, 1.0, rot=rot)


def c1(pid):
    pal = Pal(pid)
    s = [room(pid, night_sky=True), bed2()]
    g = [amma_ponytail(pal, 1), amma_legs(pal)]
    for sx in (-1, 1):
        g.append(tube2(sx * 156, 280, sx * 182, 410, 42, 40) + C(sx * 182, 410, 20, w=0, fill=FILL, stroke="none"))
    g.append(amma_torso(pal) + SK(_heart(52, 236, 18), 2.2, LIGHT, ghost=False)
             + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + tee_shade(pal))
    # forearms forward, hands under the tiny baby
    g.append(tube2(-182, 410, -124, 372, 40, 36) + tube2(182, 410, 116, 368, 40, 36))
    # tiny 2-month-old Sithara, fast asleep, lifted across from one arm to the other
    BX, BY, BS = -60, 318, 0.44
    bean = "M -22 290 C 4 276 54 278 76 292 C 94 302 94 334 76 344 C 54 356 4 356 -22 344 Z"
    g.append(E(94, 304, 12, 8, 2.4, FILL) + E(96, 330, 12, 8, 2.4, FILL))
    g.append(SK(bean, 2.8, FILL) + SK(star(30, 318, 11), 2, LIGHT, ghost=False)
             + P("M -14 296 Q -4 318 -14 340", 1.8))
    g.append(G(sithara_head(pal, eyes="sleep", brows="normal", mouth="smile"), BX, BY, BS, rot=-40))
    g.append(C(-20, 300, 10, w=2.4, fill=FILL))
    g.append(G(hand2(grip=False), -124, 372, 0.95, rot=-6))
    g.append(G(hand2(grip=False), 116, 368, 0.95, rot=-170, flip=False))
    g.append(dashed_arc("M -176 300 C -120 170 120 170 168 290"))
    g.append(arrow_head(170, 294, 64))
    g.append(amma_head(pal, eyes="open", brows="normal", mouth="smile", gaze=(0, 6)))
    s.append(G("".join(g), AX, AY, AS))
    for (x, y, r) in [(AX - 150, AY + 120, 12), (AX + 186, AY + 90, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    s.append(night(TINT))
    html = (caption(46, 46, 600, "Switching sides at 2 months:", 42)
            + sfx(AX - 190, AY + 214, "z z z", 30, rot=-10, weight=400, color="#5c5c5c")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def notepad(x, y, rot=-8):
    d = "M -40 -52 L 40 -52 L 40 52 L -40 52 Z"
    g = SK(d, 2.6, "#ffffff") + P("M -40 -40 L 40 -40", 2)
    g += "".join(P(f"M -28 {yy} L {28 - (yy % 3) * 6} {yy}", 1.4, op=0.6) for yy in (-24, -10, 4, 18, 32))
    return G(g, x, y, 1.0, rot=rot)


def c2(pid):
    pal = Pal(pid)
    s = [room(pid, night_sky=True)]
    # the big bed from above-ish: headboard, wide pillow, Amma flat on her back
    s.append(SK("M 70 820 L 70 420 Q 70 390 104 390 L 976 390 Q 1010 390 1010 420 L 1010 820 Z", 3, MID))
    s.append(P("M 110 436 L 970 436", 1.4, op=0.5))
    s.append(SK("M 40 640 L 1040 640 L 1040 1060 L 40 1060 Z", 3, "#f3f0e8"))
    s.append(pillow(440, 704, 260, 76))
    HX, HY, HS = 440, 664, 1.12
    # hair pulled up into Sithara's fists
    pulls = (P("M 40 -96 C 50 -120 60 -132 66 -150", 2.4, stroke=HAIR) + P("M 56 -90 C 70 -110 80 -120 92 -132", 2.4,
                                                                                stroke=HAIR)
             + P("M 70 -76 C 90 -92 100 -100 114 -108", 2.4, stroke=HAIR))
    s.append(amma_lying(pal, HX, HY, HS, dict(eyes="wide", brows="raised", mouth="flat", gaze=(0, -3)), rot=0, tail=-1,
                        extra=pulls))
    s.append(G(tee_shade(pal), HX, HY, HS))
    bl = "M 40 1060 L 40 900 C 200 880 330 876 440 880 C 560 884 700 890 1040 900 L 1040 1060 Z"
    s.append(blanket(bl, (950, 1010), 50, 1030))
    # Sithara climbing over Amma's face like a tree, heading for the other side
    SX, SY, SS = 640, 470, 0.74
    s.append(knee_leg(476, 530, 344, 520, 300, 566, w=(44, 40, 34)) + sole(282, 584, 200, 0.8))       # back leg
    s.append(G(sithara_seated(pal, arms="none", legs=()), SX, SY, SS, rot=56))
    s.append(knee_leg(500, 560, 456, 608, 384, 590, w=(46, 40, 34)) + sole(360, 582, 250, 0.8))      # knee on forehead
    s.append(s_arm(600, 540, 526, 568, 28, 24, 16) + s_arm(556, 476, 496, 548, 28, 24, 16))
    s.append(G(sithara_head(pal, eyes="open", brows="determined", mouth="flat", gaze=(10, 3)), SX, SY, SS, rot=18))
    s.append(dashed_arc("M 210 470 C 320 330 640 300 790 470"))
    s.append(arrow_head(794, 476, 52))
    for (x0, y0, x1, y1) in [(328, 640, 298, 632), (330, 676, 298, 684), (552, 640, 582, 632), (552, 676, 584, 684)]:
        s.append(P(f"M {x0} {y0} L {x1} {y1}", 2.4))
    # the balcony monkey at the night window, taking notes
    arms = (m_arm(-50, 90, -30, 150) + notepad(-6, 150, -8) + m_arm(50, 90, 30, 136)
            + P("M 30 136 L 4 112", 4) + P("M 30 136 L 4 112", 2, stroke="#d9d4c9"))
    mk, (MX, MY, MS) = sill_monkey(pal, 0.55, "neutral", (-2, 5), arms="", front=arms)
    s.append(mk)
    s.append(night(TINT))
    html = (caption(46, 46, 620, "Switching sides at 18 months:", 42)
            + sfx(560, 150, "ooh ooh<br>aah aah!", 40, rot=-8, weight=700)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", c1), ("2", c2)]
