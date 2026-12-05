"""Nobody told me: leaving the house is a 45-minute mission.
Backup idea: 45 minutes, 3 bags, forgot the diapers anyway.
P1 10:00, the pile (diapers planted) / P2 10:45 at the door, 3 bags: WE'RE OUT! (diapers still on the sofa) /
P3 click. the door locks. ...the diapers."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import thought
from washroom import amma_std, sith_floor, block

FLOOR = 900


# ------------------------------------------------------------------ props
def diapers(x, y, s=1.0):
    """Diaper pack, (x, y) = bottom centre."""
    g = (SK("M -90 0 L -90 -120 Q -90 -132 -78 -132 L 78 -132 Q 90 -132 90 -120 L 90 0 Z", 3, "#ffffff")
         + SK("M -90 -96 L 90 -96 L 90 -40 L -90 -40 Z", 2, LIGHT, ghost=False)
         + P("M -40 -132 Q 0 -150 40 -132", 3))
    return G(g, x, y, s)


def wipes(x, y, s=1.0):
    g = (SK("M -70 0 L -70 -44 Q -70 -54 -60 -54 L 60 -54 Q 70 -54 70 -44 L 70 0 Z", 2.8, LIGHT)
         + SK("M -30 -54 L 30 -54 L 30 -40 L -30 -40 Z", 1.8, "#ffffff", ghost=False))
    return G(g, x, y, s)


def bottle(x, y, s=1.0, rot=0):
    g = (SK("M -24 0 L -24 -90 L 24 -90 L 24 0 Z", 2.8, "#ffffff")
         + SK("M -26 -90 L 26 -90 L 22 -110 L -22 -110 Z", 2.4, LIGHT)
         + SK("M -10 -110 Q 0 -140 10 -110 Z", 2.2, MID)
         + "".join(P(f"M -24 {-20 - k*20} L -10 {-20 - k*20}", 1.4) for k in range(3)))
    return G(g, x, y, s, rot=rot)


def clothes(x, y, s=1.0):
    g = ""
    for k, f in enumerate(("#ffffff", LIGHT, "#e6e1d5", "#ffffff")):
        yy = -k * 26
        g += SK(f"M -70 {yy} Q -74 {yy-26} -60 {yy-28} L 60 {yy-28} Q 74 {yy-26} 70 {yy} Z", 2.4, f)
    return G(g, x, y, s)


def tote(x, y, s=1.0, strap_to=None, fill=MID):
    """Tote bag body with bottom centre (x, y); strap_to = (x, y) of the shoulder, global."""
    body = G(SK("M -80 0 L -66 -150 L 66 -150 L 80 0 Z", 3, fill) + P("M -50 -110 L 50 -110", 1.4, op=0.5), x, y, s)
    strap = ""
    if strap_to:
        sx, sy = strap_to
        strap = P(f"M {x-50*s} {y-150*s} L {sx} {sy}", 6) + P(f"M {x+50*s} {y-150*s} L {sx+16} {sy+4}", 6)
    return strap + body


def shopper(hx, hy, s=1.0):
    """Shopping bag hanging from a hand at (hx, hy)."""
    g = (P("M -40 40 Q -40 -6 0 -6 Q 40 -6 40 40", 4)
         + SK("M -70 40 L 70 40 L 80 200 L -80 200 Z", 3, LIGHT)
         + P("M -60 80 L 60 80", 1.2, op=0.4))
    return G(g, hx, hy, s)


def sofa(pid, pal, x0, x1):
    return sofa_back(x0, x1, 640, 800, pal) + sofa_front(x0, x1, 800, 900, pal)


def bags_on(pal, AX, AY, AS):
    """Backpack straps + tote on the free (left) shoulder + shopper in the left hand."""
    out = [G(backpack_straps(), AX, AY, AS)]
    shoulder = (AX - 118 * AS, AY + 150 * AS)
    out.append(tote(AX - 210 * AS, AY + 470 * AS, 0.95 * AS, strap_to=shoulder))
    out.append(shopper(AX - 162 * AS, AY + 512 * AS, 0.8 * AS))
    return "".join(out)


# ------------------------------------------------------------------ panels
def l1(pid):
    pal = Pal(pid)
    s = [floor(FLOOR), wall_clock(930, 260, 52, 10, 0), frame_pic(560, 250, 740, 390, "family")]
    s.append(amma_std(pal, 790, 470, 0.78, dict(eyes="wide", brows="worried", mouth="flat", gaze=(-9, 6)), tail=1))
    # the pile: a mountain, with a flag on top
    s.append(clothes(220, 1010, 1.0) + diapers(400, 1010, 1.0) + wipes(570, 1012, 1.0))
    s.append(clothes(330, 878, 0.8) + bottle(480, 878, 0.8, rot=6) + block(560, 960, 46, "heart"))
    s.append(E(390, 812, 84, 30, 2.8, LIGHT) + P("M 330 800 Q 390 790 450 800", 1.4, op=0.5))    # rolled blanket
    s.append(block(360, 782, 42, "star") + bottle(430, 790, 0.55, rot=-14))
    s.append(P("M 400 744 L 400 610", 3.2) + SK("M 400 612 L 470 632 L 400 654 Z", 2.4, "#ffffff", ghost=False))
    s.append(sith_floor(pal, 108, 770, 0.6, dict(eyes="open", brows="raised", mouth="smile", gaze=(8, 4))))
    s.append(sweat(694, 400, 1.1))
    html = (caption(46, 46, 600, "Nobody told me leaving the house is a 45-minute mission.", 40)
            + label(400, 944, "DIAPERS", 26, font=FONT_D)
            + label(930, 340, "10:00", 34, font=FONT_D)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def l2(pid):
    pal = Pal(pid)
    AX, AY, AS = 560, 440, 0.8
    s = [floor(FLOOR), door(80, 170, 340, FLOOR), wall_clock(940, 190, 52, 10, 45)]
    s.append(sofa(pid, pal, 760, 1060))
    s.append(diapers(880, 800, 0.6))                       # left behind on the sofa
    s.append(G(backpack_back(), AX, AY, AS))
    g, _ = amma_hold(pal, AX, AY, AS, 1, dict(eyes="closed", brows="raised", mouth="smile"),
                     dict(eyes="open", brows="normal", mouth="smile", gaze=(-4, 0)))
    s.append(g)
    s.append(bags_on(pal, AX, AY, AS))
    for (x, y, r) in [(400, 300, 16), (760, 330, 14), (420, 520, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (balloon(380, 70, 400, "WE’RE OUT!", 52, tail=(150, 20, 110))
            + label(880, 740, "DIAPERS", 18, font=FONT_D)
            + label(940, 270, "10:45", 34, font=FONT_D)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def l3(pid):
    pal = Pal(pid)
    AX, AY, AS = 640, 440, 0.8
    s = [floor(FLOOR), door(120, 170, 400, FLOOR), plant(950, FLOOR, 0.8)]
    s.append(SK(f"M 110 {FLOOR+20} L 410 {FLOOR+20} L 430 {FLOOR+70} L 90 {FLOOR+70} Z", 2.6, LIGHT))   # doormat
    s.append(G(backpack_back(), AX, AY, AS))
    g, _ = amma_hold(pal, AX, AY, AS, 1, dict(eyes="wide", brows="raised", mouth="gasp", gaze=(-6, 0)),
                     dict(eyes="open", brows="normal", mouth="flat", gaze=(0, 0)))
    s.append(g)
    s.append(bags_on(pal, AX, AY, AS))
    s.append(sweat(AX + 100, AY - 80, 1.2) + sweat(AX - 104, AY - 40, 1.0))
    for a in (-150, -120, -90, -60, -30):
        import math
        ra = math.radians(a)
        r = 118
        s.append(P(f"M {AX + r*math.cos(ra):.0f} {AY + r*math.sin(ra):.0f} "
                   f"L {AX + (r+26)*math.cos(ra):.0f} {AY + (r+26)*math.sin(ra):.0f}", 2.6))
    html = (caption(46, 46, 300, "10:46.", 40)
            + sfx(330, 470, "CLICK.", 44, rot=-6, weight=400)
            + thought(560, 40, 470, 230, "…the diapers.", 46, trail=((640, 284, 14), (650, 318, 9)))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", l1), ("2", l2), ("3", l3)]
