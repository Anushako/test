"""Nobody told me hot chai is a myth.
Backup idea: hot chai, reheated four times, finished cold."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *

CTOP = 790          # counter top


def cold_mug(skin=True, frost=True):
    out = [SK("M 22 -16 C 44 -16 44 18 22 18", 3.4, "none")]
    out.append(SK("M -24 -30 L 24 -30 L 22 30 Q 20 36 14 36 L -14 36 Q -20 36 -22 30 Z", 2.8, FILL))
    out.append(E(0, -30, 24, 6, 2.4, "#8a857c"))
    if skin:
        out.append(P("M -18 -31 q 4 -3 8 0 q 4 3 8 0 q 4 -3 8 0 q 4 3 8 0", 1.4, stroke="#f3efe4"))
    if frost:
        for x in (-18, -6, 8, 18):
            out.append(SK(f"M {x-4} -24 L {x+4} -24 L {x} {-10 - (x % 7)} Z", 1.2, "#ffffff", ghost=False))
    return "".join(out)


def amma_mug(pal, AX, AY, AS, head_kw, mug_svg, tired=False):
    """Amma behind the counter holding a mug up near her chin (pose from launch.n1p3, mirrored)."""
    g = (amma_ponytail(pal, -1) + amma_bust(pal, 360) + amma_head(pal, **head_kw) + (messy() if tired else "")
         + tube2(170, 330, 100, 252, 42, 36) + G(mug_svg, 54, 206, 1.45) + G(hand2(grip=True), 100, 252, 1.0, rot=200))
    return G(g, AX, AY, AS)


def kitchen(pal):
    return tiles(330, CTOP - 24) + counter(CTOP, pal)


def microwave(x0, y0, x1, y1, inside=""):
    out = [SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 3.2, "#e6e1d5")]
    dx1 = x0 + (x1 - x0) * 0.7
    out.append(SK(f"M {x0+18} {y0+18} L {dx1} {y0+18} L {dx1} {y1-18} L {x0+18} {y1-18} Z", 2.6, "#6a6c78", ghost=False))
    out.append(inside)
    out.append(SK(f"M {x0+18} {y0+18} L {dx1} {y0+18} L {dx1} {y1-18} L {x0+18} {y1-18} Z", 2.6, "none", ghost=False))
    out.append(P(f"M {dx1-20} {y0+40} L {dx1-20} {y1-40}", 4))                   # handle
    px = dx1 + 18
    out.append(SK(f"M {px} {y0+22} L {x1-18} {y0+22} L {x1-18} {y0+60} L {px} {y0+60} Z", 2, "#ffffff", ghost=False))
    for r in range(3):
        for c in range(2):
            out.append(C(px + 22 + c * 38, y0 + 92 + r * 34, 11, w=2, fill=LIGHT))
    return "".join(out)


def snowflake(x, y, r):
    out = []
    for a in (0, 60, 120):
        ra = math.radians(a)
        out.append(P(f"M {x-r*math.cos(ra):.1f} {y-r*math.sin(ra):.1f} L {x+r*math.cos(ra):.1f} {y+r*math.sin(ra):.1f}", 2.2))
    return "".join(out)


# ------------------------------------------------------------------ panels
def c1(pid):
    pal = Pal(pid)
    s = [kitchen(pal)]
    s.append(amma_mug(pal, 420, 440, 1.0, dict(eyes="closed", brows="normal", mouth="smile"), mug()))
    for x in (482, 504):
        s.append(P(f"M {x} 596 C {x-12} 576 {x+12} 556 {x} 532", 2.4, op=0.8))
    for (x, y, r) in [(250, 330, 16), (640, 300, 18), (660, 470, 12), (210, 520, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 700, "Nobody told me hot chai is a myth.", 40)
            + burst2(600, 200, 420, 200, "AMMAAA!", 60, tip=(440, 116), seed=2)
            + sfx(536, 410, "ahh", 46, rot=-6, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def c2(pid):
    pal = Pal(pid)
    s = [kitchen(pal)]
    s.append(G(amma_ponytail(pal, 1) + amma_bust(pal, 360)
               + amma_head(pal, eyes="tired", brows="worried", mouth="flat", gaze=(-9, 4)) + messy(), 860, 470, 0.86))
    inside = G(mug(), 300, 690, 1.3)
    s.append(microwave(130, 540, 640, CTOP - 24, inside=inside))
    for k, (hh, mm) in enumerate([(9, 0), (11, 0), (1, 0), (4, 0)]):
        x = 170 + k * 170
        s.append(wall_clock(x, 230, 46, hh, mm))
    html = (caption(46, 46, 560, "Reheat. Reheat. Reheat. Reheat.", 38)
            + "".join(label(170 + k * 170, 310, f"×{k+1}", 34, font=FONT_D) for k in range(4))
            + sfx(470, 420, "BEEP!", 60, rot=-8)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def c3(pid):
    pal = Pal(pid)
    s = [kitchen(pal), wall_clock(860, 200, 50, 4, 0)]
    s.append(amma_mug(pal, 420, 440, 1.0, dict(eyes="tired", brows="normal", mouth="flat", gaze=(4, 6)),
                      cold_mug(), tired=True))
    for (x, y, r) in [(560, 590, 16), (590, 660, 11), (380, 600, 12), (548, 700, 9)]:
        s.append(snowflake(x, y, r))
    html = (balloon(560, 240, 440, "Cold chai.<br>My favourite.", 40, tail=(60, -110, 100))
            + caption(46, 46, 300, "4 p.m.", 40)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", c1), ("2", c2), ("3", c3)]
