"""What's faster than the speed of light? A toddler who saw the fridge open. (Anusha's idea, 2026-12-05)"""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std, sith_floor, block

FR = "#f3f0e8"      # fridge body
GLOW = "#fffbe8"


# ------------------------------------------------------------------ props
def fridge_open(x0, x1, ytop, ybot, door_w=150):
    """Fridge with its door swung open toward the right. Inside lit, shelves with food."""
    out = [SK(f"M {x0} {ytop} L {x1} {ytop} L {x1} {ybot} L {x0} {ybot} Z", 3.2, FR)]
    ix0, ix1, iy0, iy1 = x0 + 18, x1 - 18, ytop + 18, ybot - 30
    out.append(SK(f"M {ix0} {iy0} L {ix1} {iy0} L {ix1} {iy1} L {ix0} {iy1} Z", 2.6, GLOW, ghost=False))
    # freezer line + shelves
    fz = ytop + (ybot - ytop) * 0.3
    out.append(SK(f"M {x0} {fz-10} L {x1} {fz-10} L {x1} {fz+10} L {x0} {fz+10} Z", 2.4, FR, ghost=False))
    for k in range(1, 4):
        y = fz + (iy1 - fz) * k / 4
        out.append(P(f"M {ix0} {y} L {ix1} {y}", 2.4))
    w = ix1 - ix0
    # food: a bowl, a milk bottle, fruit, a box
    y1 = fz + (iy1 - fz) * 1 / 4
    out.append(SK(f"M {ix0+20} {y1} L {ix0+20} {y1-70} Q {ix0+34} {y1-90} {ix0+48} {y1-70} L {ix0+48} {y1} Z", 2.4, "#ffffff", ghost=False))
    out.append(SK(f"M {ix0+70} {y1} Q {ix0+110} {y1-46} {ix0+150} {y1} Z", 2.4, LIGHT, ghost=False))
    y2 = fz + (iy1 - fz) * 2 / 4
    for k in range(3):
        out.append(C(ix0 + 40 + k * 40, y2 - 22, 20, w=2.2, fill=LIGHT if k % 2 else "#ffffff"))
    y3 = fz + (iy1 - fz) * 3 / 4
    out.append(SK(f"M {ix0+w*0.5} {y3} L {ix0+w*0.5} {y3-60} L {ix1-16} {y3-60} L {ix1-16} {y3} Z", 2.2, MID, ghost=False))
    # door, open toward us/right
    out.append(SK(f"M {x1} {ytop} L {x1+door_w} {ytop+30} L {x1+door_w} {ybot+16} L {x1} {ybot} Z", 3, FR))
    out.append(SK(f"M {x1+10} {ytop+40} L {x1+door_w-12} {ytop+64} L {x1+door_w-12} {ytop+120} L {x1+10} {ytop+100} Z", 1.8, LIGHT, ghost=False))
    out.append(SK(f"M {x1+10} {fz+60} L {x1+door_w-12} {fz+76} L {x1+door_w-12} {fz+130} L {x1+10} {fz+118} Z", 1.8, LIGHT, ghost=False))
    out.append(SK(f"M {x0-14} {fz+40} L {x0-4} {fz+40} L {x0-4} {fz+170} L {x0-14} {fz+170} Z", 2.4, MID, ghost=False))
    return "".join(out)


def glow_rays(cx, cy, r0, r1, a0=-150, a1=-30, n=6):
    out = []
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / (n - 1))
        out.append(P(f"M {cx+r0*math.cos(a):.0f} {cy+r0*math.sin(a):.0f} L {cx+r1*math.cos(a):.0f} {cy+r1*math.sin(a):.0f}", 2.4, op=0.7))
    return "".join(out)


def kitchen(pid):
    return tiles(120, 900) + floor(900)


def sith_back_standing(pal):
    """Back view, standing, NO cape (ordinary baby)."""
    out = []
    out.append(SK("M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z", 3, FILL))
    out.append(SK("M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z", 3, FILL))
    out.append(E(-44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(E(44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(SK("M -62 84 C -92 110 -104 190 -92 250 L 92 250 C 104 190 92 110 62 84 C 30 100 -30 100 -62 84 Z", 3.2, FILL))
    out.append(P("M -40 250 Q 0 240 40 250", 1.6, op=0.6))
    # both arms reaching up into the fridge
    out.append(s_arm(-70, 112, -130, -40) + s_arm(70, 112, 130, -50))
    out.append(sithara_back_head(pal))
    return "".join(out)


# ------------------------------------------------------------------ panels
def f1(pid):
    pal = Pal(pid)
    s = [kitchen(pid)]
    s.append(fridge_open(700, 900, 230, 900, 130))
    s.append(glow_rays(800, 560, 150, 210, -170, -10, 7))
    s.append(amma_std(pal, 560, 430, 0.74, dict(eyes="open", brows="raised", mouth="smile", gaze=(9, 2)), tail=-1))
    # Sithara far away, mid-play with her blocks
    s.append(sith_floor(pal, 150, 826, 0.42, dict(eyes="wide", brows="raised", mouth="o", gaze=(9, 0)),
                        arms=s_arm(-78, 104, -120, 170) + s_arm(78, 104, 120, 170)))
    s.append(block(70, 960, 36, "star") + block(222, 968, 36, "A") + block(90, 924, 30, "B"))
    html = (caption(46, 46, 780, "What’s faster than the speed of light?", 44)
            + sfx(140, 676, "!", 64, rot=0)
            + sfx(900, 170, "click", 40, rot=10, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def f2(pid):
    pal = Pal(pid)
    s = [kitchen(pid)]
    # speed lines across the floor
    s.append(SK("M 940 230 L 1060 230 L 1060 900 L 940 900 Z", 3.2, FR) + SK("M 958 250 L 1060 250 L 1060 870 L 958 870 Z", 2.4, GLOW, ghost=False))
    s.append(glow_rays(1000, 560, 90, 150, 150, 210, 4))
    for k, y in enumerate((700, 750, 800, 850, 900)):
        s.append(P(f"M {60+k*30} {y} L {600+k*20} {y}", 3 if k % 2 else 2, op=0.6))
    # ghost copies trailing behind
    for k, (x, op) in enumerate([(220, 0.18), (380, 0.32), (540, 0.5)]):
        s.append(G(sithara_seated(pal, arms="none", legs=()) + sithara_head(pal, eyes="wide", brows="determined", mouth="flat"),
                   x, 740, 0.56, rot=18, op=op))
    # cartoon running-feet whirl under the real one
    for k in range(4):
        s.append(E(735, 925, 70 - k * 12, 20 - k * 3, 2.2, "none", op=0.75))
    # the real one, out in front
    arms = s_arm(-78, 104, -40, 220) + s_arm(78, 104, 210, 40)
    s.append(G(sithara_seated(pal, arms="none", legs=()) + arms
               + sithara_head(pal, eyes="wide", brows="determined", mouth="o", gaze=(10, 0)), 760, 730, 0.62, rot=18))
    # dust puffs + flying blocks
    s.append(dcloud(150, 960, 0.9, fill=LIGHT) + dcloud(310, 985, 0.7, fill=LIGHT))
    s.append(G(block(0, 0, 40, "A"), 140, 470, 1, rot=-30) + G(block(0, 0, 36, "star"), 330, 400, 1, rot=25)
             + G(block(0, 0, 34, "B"), 120, 600, 1, rot=50))
    html = (sfx(400, 260, "ZOOM!", 120, rot=-6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def f3(pid):
    pal = Pal(pid)
    s = [kitchen(pid)]
    s.append(fridge_open(560, 800, 200, 900, 150))
    s.append(glow_rays(680, 520, 160, 220, -170, -10, 7))
    # Sithara already there, head practically inside the bottom shelf
    s.append(G(sith_back_standing(pal), 680, 656, 0.78))
    # Amma, blown back by the wind of her passing
    wind = (P("M 90 -120 C 130 -134 170 -112 210 -128", 2) + P("M 100 -90 C 150 -100 190 -78 230 -92", 2)
            + P("M 70 -150 C 110 -170 150 -150 186 -168", 2))
    s.append(amma_std(pal, 250, 440, 0.74, dict(eyes="wide", brows="raised", mouth="agape", gaze=(10, 0)), tail=1))
    s.append(G(messy() + wind, 250, 440, 0.74))
    for (x0, x1, y) in [(380, 540, 700), (370, 520, 760), (390, 530, 820)]:
        s.append(P(f"M {x0} {y} L {x1} {y}", 2.6, op=0.7))
    html = (caption(46, 46, 720, "A toddler who saw the fridge open.", 44)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", f1), ("2", f2), ("3", f3)]
