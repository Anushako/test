"""Nobody told me about Newton's fourth law (Anusha's idea, 2026-12-05):
babies don't hear the loudest noises sometimes but can hear a pin drop sometimes,
especially when mom really wants the baby to sleep."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *

STEEL = "#e4e6e8"


# ------------------------------------------------------------------ props
def cooker(x, y, s=1.0):
    """Pressure cooker whistling, (x, y) = bottom centre."""
    out = [SK("M 70 -70 L 180 -76 L 182 -60 L 72 -54 Z", 2.6, HAIR, ghost=False)]           # body handle
    out.append(SK("M -80 0 L -84 -88 Q -84 -100 -72 -100 L 72 -100 Q 84 -100 84 -88 L 80 0 Z", 3, STEEL))
    out.append(P("M -64 -84 L -62 -14", 4, stroke="#ffffff"))
    out.append(E(0, -102, 90, 14, 2.8, "#f4f5f6", ghost=True))
    out.append(SK("M 56 -112 L 196 -122 L 198 -106 L 58 -98 Z", 2.6, HAIR, ghost=False))   # lid handle
    out.append(SK("M -12 -114 L 12 -114 L 9 -138 L -9 -138 Z", 2.4, MID))                   # whistle weight
    out.append(C(0, -146, 9, w=2.4, fill=MID))
    for (dx, ln) in [(-60, 110), (0, 150), (60, 110)]:                                         # steam jet
        out.append(P(f"M {dx*0.15:.0f} -160 q {dx*0.3-14:.0f} {-ln*0.25:.0f} {dx*0.45:.0f} {-ln*0.5:.0f} "
                     f"q {dx*0.3+14:.0f} {-ln*0.25:.0f} {dx*0.55:.0f} {-ln*0.5:.0f}", 2.8, op=0.8))
    out.append(G(SK("M -90 20 C -120 20 -120 -20 -86 -22 C -84 -56 -40 -66 -20 -40 C -6 -70 50 -70 56 -30 "
                    "C 96 -36 110 18 76 22 Z", 2.6, "#ffffff"), 0, -300, 1.15))
    return G("".join(out), x, y, s)


def kitchen_door(pid, x0, y0, x1, y1):
    s = [SK(f"M {x0-18} {y0-18} L {x1+18} {y0-18} L {x1+18} {y1} L {x0-18} {y1} Z", 3, FILL)]
    s.append(FILLONLY(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", "#efeadf"))
    for y in range(y0 + 50, y1, 50):
        s.append(P(f"M {x0} {y} L {x1} {y}", 1.1, op=0.4))
    for k, y in enumerate(range(y0, y1, 50)):
        for x in range(x0 + (0 if k % 2 else 35), x1, 70):
            s.append(P(f"M {x} {y} L {x} {min(y+50, y1)}", 1.1, op=0.4))
    s.append(P(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6))
    ct = y1 - 210
    s.append(SK(f"M {x0} {ct} L {x1} {ct} L {x1} {y1} L {x0} {y1} Z", 2.8, FILL, ghost=False))
    s.append(SK(f"M {x0} {ct-20} L {x1} {ct-20} L {x1} {ct} L {x0} {ct} Z", 2.6, MID, ghost=False))
    s.append(SK(f"M {x0+40} {ct+40} L {x1-40} {ct+40} L {x1-40} {y1} L {x0+40} {y1} Z", 2, "#f7f4ec", ghost=False))
    return "".join(s), ct - 20


def bangle(x, y, s=1.0, rot=0):
    return G(E(0, 0, 18, 7, 3, "none") + E(0, 0, 18, 7, 1.2, "none", stroke=MID, op=0.8), x, y, s, rot=rot)


def room_night(pid):
    return floor(950) + night_window(pid, 770, 150, 960, 330) + wall_clock(190, 250, 42, 11, 50)


# ------------------------------------------------------------------ panels
def w1(pid):
    pal = Pal(pid)
    s = [floor(920)]
    door, ctop = kitchen_door(pid, 70, 300, 340, 920)
    s.append(door)
    s.append(SK(f"M 110 {ctop-30} L 300 {ctop-30} L 300 {ctop} L 110 {ctop} Z", 2.4, HAIR, ghost=False))  # hob
    s.append(cooker(180, ctop - 30, 0.8))
    s.append(window(pid, 720, 290, 960, 480, "clear", curtains=False))
    for (x, y, r) in [(980, 300, 0), (700, 330, 0)]:
        pass
    s.append(G(note(0, 0, 1.0), 690, 320, 1.0) + G(note(0, 0, 1.0), 990, 270, 0.9))
    s.append(sofa_back(420, 1050, 600, 840, pal))
    NX, NY, NS = 720, 496, 0.8
    s.append(G(nanna_bust(pal, (880 - NY) / NS)
               + tha_head(pal, eyes="squeeze", brows="worried", mouth="flat", gaze=(0, 0)), NX, NY, NS))
    s.append(sofa_front(420, 1050, 840, 960, pal))
    SX, SS = 720, 0.6
    SY = 852 - 272 * SS
    s.append(G(sithara_seated(pal, arms="sides")
               + sithara_head(pal, eyes="sleep", brows="normal", mouth="smile"), SX, SY, SS))
    for sx in (-1, 1):                                   # Nanna's hands at her sides
        ex, ey = NX + sx * 150 * NS, NY + 330 * NS
        wx, wy = SX + sx * 74, SY + 210 * SS
        s.append(tube2(ex, ey, wx, wy, 40 * NS, 34 * NS))
        s.append(G(hand2(grip=True), wx, wy, 0.78, rot=-80 if sx < 0 else -100, flip=sx > 0))
    html = (caption(46, 46, 790, "Nobody told me about Newton’s fourth law:", 40)
            + caption(46, 140, 660, "Babies sleep through the loudest noises…", 40)
            + sfx(70, 330, "WHEEEE!", 60, rot=-8)
            + sfx(760, 210, "DHAM! DHAM!", 46, rot=6)
            + label(SX + 120, SY - 30, "z z z", 32, rot=-10, bold=False)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


AX, AY, AS = 500, 400, 0.84


def held(pal, amma_kw, sith_kw, sith_extra=None, tired=False):
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, amma_kw, sith_kw,
                                sith_arms="sides" if sith_extra is None else "none", sith_extra=sith_extra)
    if tired:
        g += G(messy(), AX, AY, AS)
    return g, (SX, SY, SS)


def w2(pid):
    pal = Pal(pid)
    s = [room_night(pid)]
    g, (SX, SY, SS) = held(pal, dict(eyes="wide", brows="worried", mouth="grimace", gaze=(-8, 9)),
                           dict(eyes="sleep", brows="normal", mouth="smile"))
    s.append(g)
    hx, hy = AX - 162 * AS, AY + 506 * AS                  # her free hand
    s.append(bangle(hx + 4, hy - 34, 1.3, rot=10))         # the one still on
    s.append(bangle(hx - 6, hy + 128, 1.5, rot=-24))       # the one falling
    for k in range(3):
        s.append(P(f"M {hx - 34 + k * 26} {hy + 50} L {hx - 34 + k * 26} {hy + 96}", 2.2, op=0.7))
    for (x0, y0, x1, y1) in [(AX - 140, AY - 120, AX - 170, AY - 150), (AX + 140, AY - 120, AX + 170, AY - 150),
                             (AX, AY - 150, AX, AY - 190)]:
        s.append(P(f"M {x0} {y0} L {x1} {y1}", 2.6))
    s.append(sweat(AX + 110, AY - 70, 1.1))
    s.append(night(0.2))
    html = (caption(46, 46, 520, "…but hear a pin drop.", 42)
            + sfx(110, 470, "tiptoe…<br>tiptoe…", 36, rot=-6, weight=400, color="#3a3a3a")
            + sfx(hx - 120, hy + 150, "tink.", 40, rot=0, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def w3(pid):
    pal = Pal(pid)
    s = [room_night(pid)]
    arms = s_arm(-78, 104, -150, -50) + s_arm(78, 104, 150, -60)
    g, (SX, SY, SS) = held(pal, dict(eyes="tired", brows="normal", mouth="flat", gaze=(0, 0)),
                           dict(eyes="wide", brows="raised", mouth="smile", gaze=(-4, -2)), sith_extra=arms, tired=True)
    s.append(g)
    hx, hy = AX - 162 * AS, AY + 506 * AS
    s.append(bangle(hx - 40, 975, 1.5, rot=0))              # still on the floor
    ex, ey = AX + 38 * AS, AY - 8 * AS                     # twitching eye
    for (dx, dy, ln) in [(52, -30, 22), (60, -4, 24), (50, 22, 20)]:
        s.append(P(f"M {ex + dx*AS:.0f} {ey + dy*AS:.0f} l {ln*0.9:.0f} {dy*0.25:.0f}", 2.4))
    for (x, y, r) in [(SX + 150, SY - 150, 16), (SX + 190, SY - 40, 12), (SX + 170, SY + 70, 10), (SX + 40, SY - 190, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(night(0.2))
    html = (caption(46, 46, 640, "Especially when Amma really wants her to sleep.", 42)
            + label(ex + 120, ey - 60, "*twitch*", 30, rot=-8, bold=False)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", w1), ("2", w2), ("3", w3)]
