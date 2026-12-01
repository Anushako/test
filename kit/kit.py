"""Rooms, furniture, props and pose helpers for episodes 2-4."""
import math, random
from cast import *
from panels import (balloon, caption, sfx, burst, svg_wrap, hand, tube, cloud, sparkle, FONT_D, FONT_T)

SOFA = "#d4cfc4"
SOFA_D = "#b9b4aa"
TILE = "#efeadf"
FOOD = "#bdb8ae"


# ------------------------------------------------------------------ html bits
def pballoon(x, y, w, text, size=36, tail=None, pad="26px 38px"):
    """Voice coming out of a phone: dashed balloon."""
    h = balloon(x, y, w, text, size, tail, pad)
    h = h.replace(f"border: 3px solid {INK}", f"border: 3px dashed {INK}")
    h = h.replace('stroke-width="3" stroke-linecap="round"', 'stroke-width="3" stroke-dasharray="9 6" stroke-linecap="round"')
    return h


def label(cx, cy, text, size=24, rot=0, bold=True, color="#1f1f1f", font=None, extra=""):
    f = font or FONT_D
    fw = 700 if bold else 400
    return (f'<div style="position: absolute; left: {cx}px; top: {cy}px; transform: translate(-50%, -50%) rotate({rot}deg); '
            f'font-family: {f}; font-weight: {fw}; font-size: {size}px; line-height: 1; color: {color}; '
            f'white-space: nowrap; letter-spacing: 1px{extra}">{text}</div>')


# ------------------------------------------------------------------ weather / room
def dcloud(x, y, s=1.0, fill=MID):
    d = ("M -90 20 C -120 20 -120 -20 -86 -22 C -84 -56 -40 -66 -20 -40 C -6 -70 50 -70 56 -30 "
         "C 96 -36 110 18 76 22 Z")
    return G(SK(d, 2.6, fill), x, y, s)


def bolt(x, y, s=1.0):
    d = "M 0 0 L 30 0 L 14 40 L 34 40 L -6 110 L 4 56 L -16 56 Z"
    return G(SK(d, 2.4, "#ffffff"), x, y, s)


def rain(x0, y0, x1, y1, n, ln=40, slant=14, w=1.8, op=0.7, seed=1):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x = r.uniform(x0, x1)
        y = r.uniform(y0, max(y0 + 1, y1 - ln))
        out.append(P(f"M {x:.0f} {y:.0f} L {x-slant:.0f} {y+ln:.0f}", w, op=op))
    return "".join(out)


def window(pid, x0, y0, x1, y1, weather="storm", curtains=True, key="w"):
    cid = f"{pid}-{key}"
    w, h = x1 - x0, y1 - y0
    sky = {"storm": "#d6d1c6", "rain": "#c9c4b9", "clear": "#f6f2ea"}[weather]
    inner = []
    if weather in ("storm", "rain"):
        sil = (f"M {x0} {y1} L {x0} {y0+h*0.70} L {x0+w*0.16} {y0+h*0.70} L {x0+w*0.16} {y0+h*0.58} "
               f"L {x0+w*0.32} {y0+h*0.58} L {x0+w*0.32} {y0+h*0.75} L {x0+w*0.5} {y0+h*0.75} "
               f"L {x0+w*0.5} {y0+h*0.64} L {x0+w*0.63} {y0+h*0.64} L {x0+w*0.63} {y0+h*0.8} "
               f"L {x0+w*0.8} {y0+h*0.8} L {x0+w*0.8} {y0+h*0.6} L {x1} {y0+h*0.6} L {x1} {y1} Z")
        inner.append(FILLONLY(sil, "#b5b0a6"))
        inner.append(dcloud(x0 + w * 0.22, y0 + h * 0.16, 1.05, "#8a857c"))
        inner.append(dcloud(x0 + w * 0.78, y0 + h * 0.12, 1.0, MID))
        inner.append(dcloud(x0 + w * 0.52, y0 + h * 0.3, 0.9, "#7a756d"))
        n = 28 if weather == "storm" else 90
        inner.append(rain(x0, y0 + h * 0.25, x1 + 20, y1, n, seed=len(pid) + int(x0)))
        if weather == "storm":
            inner.append(bolt(x0 + w * 0.40, y0 + h * 0.30, 0.85))
    else:
        inner.append(cloud(x0 + w * 0.3, y0 + h * 0.3, 0.6))
    s = []
    if curtains:
        s.append(P(f"M {x0-80} {y0-34} L {x1+80} {y0-34}", 5))
    s.append(SK(f"M {x0-14} {y0-14} L {x1+14} {y0-14} L {x1+14} {y1+14} L {x0-14} {y1+14} Z", 3, FILL))
    s.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"></rect></clipPath>')
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6, sky, ghost=False))
    s.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    s.append(SK(f"M {mx-6} {y0} L {mx+6} {y0} L {mx+6} {y1} L {mx-6} {y1} Z", 2.4, FILL, ghost=False))
    s.append(SK(f"M {x0} {my-6} L {x1} {my-6} L {x1} {my+6} L {x0} {my+6} Z", 2.4, FILL, ghost=False))
    s.append(SK(f"M {x0-28} {y1+14} L {x1+28} {y1+14} L {x1+24} {y1+32} L {x0-24} {y1+32} Z", 2.8, FILL))
    if curtains:
        for sx, xe in ((-1, x0), (1, x1)):
            outer = xe + sx * 84
            inner_x = xe - sx * 18
            d = (f"M {outer} {y0-34} L {inner_x} {y0-34} C {inner_x+sx*20} {y0+h*0.4} {xe+sx*30} {y0+h*0.55} "
                 f"{xe+sx*44} {y0+h*0.62} C {xe+sx*30} {y0+h*0.8} {xe+sx*40} {y1+40} {xe+sx*50} {y1+60} "
                 f"L {outer+sx*6} {y1+60} Z")
            s.append(SK(d, 2.8, LIGHT))
            for k in (0.3, 0.6):
                fx = inner_x + (outer - inner_x) * k
                s.append(P(f"M {fx} {y0-26} C {fx+sx*8} {y0+h*0.4} {fx+sx*14} {y0+h*0.7} {fx+sx*16} {y1+56}", 1.4, op=0.6))
            s.append(SK(f"M {xe+sx*30} {y0+h*0.58} L {xe+sx*70} {y0+h*0.6} L {xe+sx*70} {y0+h*0.66} "
                        f"L {xe+sx*30} {y0+h*0.65} Z", 2, MID, ghost=False))
    return "".join(s)


def floor(y, op=0.5):
    s = FILLONLY(f"M 30 {y} L 1050 {y} L 1050 1050 L 30 1050 Z", "#f1ecdf")
    s += P(f"M 30 {y} L 1050 {y}", 2.6)
    s += P(f"M 30 {y-16} L 1050 {y-16}", 1.6, op=0.7)
    for k, yy in enumerate(range(y + 40, 1050, 50)):
        s += P(f"M 30 {yy} L 1050 {yy}", 1.2, op=op * 0.6)
    return s


def door(x0, y0, x1, y1):
    s = [SK(f"M {x0-18} {y0-18} L {x1+18} {y0-18} L {x1+18} {y1} L {x0-18} {y1} Z", 3, FILL)]
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.8, "#e6e1d5"))
    pw = (x1 - x0) - 60
    s.append(SK(f"M {x0+30} {y0+30} L {x0+30+pw} {y0+30} L {x0+30+pw} {y0+260} L {x0+30} {y0+260} Z", 2, LIGHT, ghost=False))
    s.append(SK(f"M {x0+30} {y0+300} L {x0+30+pw} {y0+300} L {x0+30+pw} {y0+640} L {x0+30} {y0+640} Z", 2, LIGHT, ghost=False))
    s.append(C(x1 - 26, y0 + 290, 9, w=2.4, fill=MID))
    return "".join(s)


def frame_pic(x0, y0, x1, y1, kind="hills"):
    s = [SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 3, MID)]
    s.append(SK(f"M {x0+12} {y0+12} L {x1-12} {y0+12} L {x1-12} {y1-12} L {x0+12} {y1-12} Z", 2, "#f7f4ec", ghost=False))
    w, h = x1 - x0 - 24, y1 - y0 - 24
    ax, ay = x0 + 12, y0 + 12
    if kind == "hills":
        s.append(P(f"M {ax} {ay+h*0.8} L {ax+w*0.35} {ay+h*0.35} L {ax+w*0.55} {ay+h*0.6} L {ax+w*0.75} {ay+h*0.42} L {ax+w} {ay+h*0.8}", 2))
        s.append(C(ax + w * 0.78, ay + h * 0.22, h * 0.1, w=1.8))
    else:  # family doodle
        for k, r in enumerate((h * 0.16, h * 0.16, h * 0.1)):
            cx = ax + w * (0.25 + k * 0.25)
            s.append(C(cx, ay + h * 0.4, r, w=1.6))
            s.append(P(f"M {cx} {ay+h*0.4+r} L {cx} {ay+h*0.85}", 1.6))
    return "".join(s)


def wall_clock(x, y, r=46, hh=3, mm=0):
    s = [C(x, y, r, w=3, fill=FILL, ghost=True), C(x, y, r - 8, w=1.4, op=0.6)]
    for k in range(12):
        a = math.radians(k * 30)
        s.append(P(f"M {x+(r-14)*math.sin(a):.1f} {y-(r-14)*math.cos(a):.1f} L {x+(r-8)*math.sin(a):.1f} {y-(r-8)*math.cos(a):.1f}", 1.8))
    ah = math.radians(hh * 30 + mm * 0.5)
    am = math.radians(mm * 6)
    s.append(P(f"M {x} {y} L {x+r*0.45*math.sin(ah):.1f} {y-r*0.45*math.cos(ah):.1f}", 3.6))
    s.append(P(f"M {x} {y} L {x+r*0.7*math.sin(am):.1f} {y-r*0.7*math.cos(am):.1f}", 2.6))
    s.append(C(x, y, 4, w=1, fill=INK))
    return "".join(s)


def plant(x, y, s=1.0):
    out = []
    for (a, ln) in [(-60, 150), (-30, 190), (-5, 210), (20, 180), (50, 150), (-80, 110), (75, 110)]:
        r = math.radians(a)
        tx, ty = ln * math.sin(r), -ln * math.cos(r)
        nx, ny = math.cos(r) * 24, math.sin(r) * 24
        d = (f"M 0 -40 C {tx*0.4+nx:.0f} {ty*0.4-40+ny:.0f} {tx*0.8+nx*0.6:.0f} {ty*0.8-40+ny*0.6:.0f} {tx:.0f} {ty-40:.0f} "
             f"C {tx*0.8-nx*0.6:.0f} {ty*0.8-40-ny*0.6:.0f} {tx*0.4-nx:.0f} {ty*0.4-40-ny:.0f} 0 -40 Z")
        out.append(SK(d, 2.4, LIGHT))
        out.append(P(f"M 0 -40 L {tx*0.9:.0f} {ty*0.9-40:.0f}", 1.2, op=0.6))
    out.append(SK("M -54 -50 L 54 -50 L 42 40 L -42 40 Z", 2.8, MID))
    out.append(SK("M -60 -64 L 60 -64 L 60 -46 L -60 -46 Z", 2.6, MID))
    return G("".join(out), x, y, s)


def sofa_back(x0, x1, ytop, yseat, pal):
    s = [SK(f"M {x0} {yseat} L {x0} {ytop+34} Q {x0} {ytop} {x0+34} {ytop} L {x1-34} {ytop} "
            f"Q {x1} {ytop} {x1} {ytop+34} L {x1} {yseat} Z", 3, SOFA)]
    n = 3
    for k in range(1, n):
        x = x0 + (x1 - x0) * k / n
        s.append(P(f"M {x} {ytop+16} C {x-4} {(ytop+yseat)/2} {x+4} {(ytop+yseat)/2} {x} {yseat}", 2, op=0.8))
    s.append(FILLONLY(f"M {x0+4} {yseat-36} L {x1-4} {yseat-36} L {x1-4} {yseat} L {x0+4} {yseat} Z", pal.fine))
    return "".join(s)


def sofa_front(x0, x1, yseat, ybot, pal, arms=True):
    s = []
    s.append(SK(f"M {x0} {yseat+6} Q {x0} {yseat-10} {x0+20} {yseat-10} L {x1-20} {yseat-10} Q {x1} {yseat-10} "
                f"{x1} {yseat+6} L {x1} {yseat+64} L {x0} {yseat+64} Z", 3, SOFA))
    mid = (x0 + x1) / 2
    s.append(P(f"M {mid} {yseat-6} L {mid} {yseat+62}", 2, op=0.8))
    s.append(SK(f"M {x0} {yseat+64} L {x1} {yseat+64} L {x1} {ybot} L {x0} {ybot} Z", 3, SOFA_D))
    s.append(FILLONLY(f"M {x0} {yseat+64} L {x1} {yseat+64} L {x1} {ybot} L {x0} {ybot} Z", pal.hatch))
    for fx in (x0 + 30, x1 - 30):
        s.append(SK(f"M {fx-12} {ybot} L {fx+12} {ybot} L {fx+8} {ybot+22} L {fx-8} {ybot+22} Z", 2.2, HAIR, ghost=False))
    if arms:
        for (a0, a1) in ((x0 - 80, x0 + 24), (x1 - 24, x1 + 80)):
            s.append(SK(f"M {a0} {ybot} L {a0} {yseat-110} Q {a0} {yseat-150} {(a0+a1)/2} {yseat-150} "
                        f"Q {a1} {yseat-150} {a1} {yseat-110} L {a1} {ybot} Z", 3, SOFA))
            s.append(P(f"M {a0+10} {yseat-112} Q {(a0+a1)/2} {yseat-126} {a1-10} {yseat-112}", 1.6, op=0.7))
    return "".join(s)


def car_back(x, y, s=1.0):
    d = ("M -60 0 L -60 -34 Q -60 -40 -52 -42 L -36 -70 Q -32 -76 -24 -76 L 24 -76 Q 32 -76 36 -70 "
         "L 52 -42 Q 60 -40 60 -34 L 60 0 Z")
    out = [SK(d, 2.4, FILL, ghost=False)]
    out.append(SK("M -30 -68 L 30 -68 L 44 -44 L -44 -44 Z", 1.8, "#cfcac0", ghost=False))
    out.append(SK("M -56 -30 L -40 -30 L -40 -20 L -56 -20 Z", 1.6, HAIR, ghost=False))
    out.append(SK("M 40 -30 L 56 -30 L 56 -20 L 40 -20 Z", 1.6, HAIR, ghost=False))
    out.append(SK("M -16 -18 L 16 -18 L 16 -8 L -16 -8 Z", 1.4, "#ffffff", ghost=False))
    out.append(SK("M -56 0 L -40 0 L -40 10 L -56 10 Z M 40 0 L 56 0 L 56 10 L 40 10 Z", 1.6, INK, ghost=False))
    out.append(P("M -70 12 Q -40 6 -10 12 M 10 12 Q 40 6 70 12", 1.4, op=0.7))
    return G("".join(out), x, y, s)


def tv(pid, x0, y0, x1, y1, inner=""):
    cid = f"{pid}-tv"
    s = [SK(f"M {x0} {y0+16} Q {x0} {y0} {x0+16} {y0} L {x1-16} {y0} Q {x1} {y0} {x1} {y0+16} "
            f"L {x1} {y1-16} Q {x1} {y1} {x1-16} {y1} L {x0+16} {y1} Q {x0} {y1} {x0} {y1-16} Z", 3.4, HAIR)]
    sx0, sy0, sx1, sy1 = x0 + 20, y0 + 20, x1 - 20, y1 - 20
    s.append(f'<clipPath id="{cid}"><rect x="{sx0}" y="{sy0}" width="{sx1-sx0}" height="{sy1-sy0}"></rect></clipPath>')
    s.append(SK(f"M {sx0} {sy0} L {sx1} {sy0} L {sx1} {sy1} L {sx0} {sy1} Z", 2, "#e8e3d8", ghost=False))
    s.append(f'<g clip-path="url(#{cid})">{inner}</g>')
    mx = (x0 + x1) / 2
    s.append(SK(f"M {mx-40} {y1} L {mx+40} {y1} L {mx+60} {y1+40} L {mx-60} {y1+40} Z", 2.6, MID))
    return "".join(s)


def news_scene(pid, sx0, sy0, sx1, sy1):
    w, h = sx1 - sx0, sy1 - sy0
    s = [FILLONLY(f"M {sx0} {sy0} L {sx1} {sy0} L {sx1} {sy1} L {sx0} {sy1} Z", "#b8b3a9")]
    s.append(dcloud(sx0 + w * 0.2, sy0 + h * 0.1, 1.2, "#7a756d"))
    s.append(dcloud(sx0 + w * 0.65, sy0 + h * 0.06, 1.3, "#6f6a62"))
    # buildings both sides
    for (bx, bw, bt) in [(sx0, w * 0.14, 0.18), (sx0 + w * 0.12, w * 0.1, 0.3), (sx1 - w * 0.14, w * 0.14, 0.15),
                         (sx1 - w * 0.24, w * 0.1, 0.32)]:
        s.append(SK(f"M {bx} {sy1} L {bx} {sy0+h*bt} L {bx+bw} {sy0+h*bt} L {bx+bw} {sy1} Z", 2, "#d4cfc4", ghost=False))
    # road + water
    road = f"M {sx0+w*0.42} {sy0+h*0.36} L {sx0+w*0.58} {sy0+h*0.36} L {sx1+40} {sy1} L {sx0-40} {sy1} Z"
    s.append(SK(road, 2, "#cfcac0", ghost=False))
    for k in range(6):
        yy = sy0 + h * (0.45 + k * 0.08)
        s.append(P(f"M {sx0+w*0.2+k*6} {yy} Q {sx0+w*0.35} {yy-4} {sx0+w*0.5} {yy} T {sx0+w*0.8-k*6} {yy}", 1.2, op=0.6))
    # traffic jam
    rows = [(0.42, 0.24, [0.45, 0.55]), (0.55, 0.38, [0.38, 0.5, 0.62]), (0.72, 0.6, [0.28, 0.44, 0.6, 0.76]),
            (0.95, 0.9, [0.12, 0.34, 0.56, 0.78, 1.0])]
    for (yf, sc, xs) in rows:
        for xf in xs:
            s.append(car_back(sx0 + w * xf, sy0 + h * yf, sc))
    s.append(rain(sx0, sy0, sx1 + 40, sy1, 110, ln=34, slant=12, w=1.6, op=0.75, seed=7))
    return "".join(s)


# ------------------------------------------------------------------ kitchen
def tiles(y0, y1):
    s = [FILLONLY(f"M 30 {y0} L 1050 {y0} L 1050 {y1} L 30 {y1} Z", TILE)]
    for y in range(int(y0), int(y1), 60):
        s.append(P(f"M 30 {y} L 1050 {y}", 1.2, op=0.45))
    for k, y in enumerate(range(int(y0), int(y1), 60)):
        off = 0 if k % 2 == 0 else 40
        for x in range(30 + off, 1050, 80):
            s.append(P(f"M {x} {y} L {x} {min(y+60, y1)}", 1.2, op=0.45))
    return "".join(s)


def counter(ytop, pal, x0=30, x1=1050):
    s = [SK(f"M {x0} {ytop} L {x1} {ytop} L {x1} 1060 L {x0} 1060 Z", 3, FILL)]
    for dx in range(x0 + 20, x1 - 40, 250):
        s.append(SK(f"M {dx} {ytop+40} L {dx+220} {ytop+40} L {dx+220} 1060 L {dx} 1060 Z", 2, "#f7f4ec", ghost=False))
        s.append(SK(f"M {dx+96} {ytop+70} L {dx+124} {ytop+70}", 4))
    s.append(SK(f"M {x0} {ytop-24} L {x1} {ytop-24} L {x1} {ytop} L {x0} {ytop} Z", 3, MID))
    s.append(FILLONLY(f"M {x0} {ytop} L {x1} {ytop} L {x1} {ytop+14} L {x0} {ytop+14} Z", pal.hatchd))
    return "".join(s)


def hob(x0, x1, ytop):
    return SK(f"M {x0} {ytop-36} L {x1} {ytop-36} L {x1} {ytop-24} L {x0} {ytop-24} Z", 2.6, HAIR, ghost=False)


def pot(cx, ybase, w=230, h=105, steam=True, food=True):
    hw = w / 2
    top = ybase - h
    s = []
    for sx in (-1, 1):
        s.append(SK(f"M {cx+sx*hw} {top+18} C {cx+sx*(hw+30)} {top+14} {cx+sx*(hw+30)} {top+40} {cx+sx*hw} {top+40}", 3, "none"))
    s.append(SK(f"M {cx-hw} {top} L {cx-hw+6} {ybase-16} Q {cx-hw+10} {ybase} {cx-hw+30} {ybase} "
                f"L {cx+hw-30} {ybase} Q {cx+hw-10} {ybase} {cx+hw-6} {ybase-16} L {cx+hw} {top} Z", 3, LIGHT))
    s.append(P(f"M {cx-hw+20} {top+30} L {cx-hw+24} {ybase-20}", 1.6, stroke="#ffffff"))
    s.append(E(cx, top, hw, 16, 3, "#8a857c", ghost=True))
    if food:
        s.append(E(cx, top + 4, hw - 12, 10, 1, FOOD, stroke="#5c5c5c"))
    if steam:
        for k, dx in enumerate((-50, 0, 50)):
            x = cx + dx
            s.append(P(f"M {x} {top-24} C {x-16} {top-50} {x+16} {top-70} {x} {top-96} C {x-14} {top-116} {x+10} {top-130} {x} {top-150}",
                       2, op=0.55))
    return "".join(s)


def jar(cx, ybase, w=90, h=120, lid=True, level=0.66):
    hw = w / 2
    s = []
    body = (f"M {cx-hw} {ybase-h+10} Q {cx-hw} {ybase-h} {cx-hw+10} {ybase-h} L {cx+hw-10} {ybase-h} "
            f"Q {cx+hw} {ybase-h} {cx+hw} {ybase-h+10} L {cx+hw} {ybase-10} Q {cx+hw} {ybase} {cx+hw-10} {ybase} "
            f"L {cx-hw+10} {ybase} Q {cx-hw} {ybase} {cx-hw} {ybase-10} Z")
    s.append(SK(body, 2.8, "#f3f0e8"))
    lv = ybase - h * level
    s.append(FILLONLY(f"M {cx-hw+4} {lv} L {cx+hw-4} {lv} L {cx+hw-4} {ybase-6} Q {cx+hw-4} {ybase-4} {cx+hw-10} {ybase-4} "
                      f"L {cx-hw+10} {ybase-4} Q {cx-hw+4} {ybase-4} {cx-hw+4} {ybase-6} Z", "#ffffff"))
    s.append(P(f"M {cx-hw+4} {lv} Q {cx} {lv-6} {cx+hw-4} {lv}", 1.4, op=0.7))
    s.append(P(f"M {cx-hw+10} {ybase-h+16} L {cx-hw+10} {ybase-20}", 2, stroke="#ffffff"))
    lw, lh = w * 0.76, h * 0.3
    s.append(SK(f"M {cx-lw/2} {ybase-h*0.62} L {cx+lw/2} {ybase-h*0.62} L {cx+lw/2} {ybase-h*0.62+lh} "
                f"L {cx-lw/2} {ybase-h*0.62+lh} Z", 2, "#ffffff", ghost=False))
    if lid:
        s.append(SK(f"M {cx-hw-4} {ybase-h-22} L {cx+hw+4} {ybase-h-22} L {cx+hw+4} {ybase-h+2} L {cx-hw-4} {ybase-h+2} Z",
                    2.6, MID))
    return "".join(s)


def jar_label_pos(cx, ybase, w=90, h=120):
    return cx, ybase - h * 0.62 + h * 0.15


def shelf(x0, x1, y):
    s = [SK(f"M {x0} {y} L {x1} {y} L {x1} {y+16} L {x0} {y+16} Z", 2.6, FILL)]
    for bx in (x0 + 40, x1 - 40):
        s.append(SK(f"M {bx-6} {y+16} L {bx+6} {y+16} L {bx+6} {y+50} Q {bx} {y+30} {bx-30} {y+20} L {bx-6} {y+16} Z", 2, MID, ghost=False))
    return "".join(s)


def high_chair_back(SX, SY, SS):
    d = ("M -118 300 L -118 -10 Q -118 -60 -60 -66 L 60 -66 Q 118 -60 118 -10 L 118 300 Z")
    out = [SK(d, 3, LIGHT)]
    out.append(P("M -96 -20 Q 0 -52 96 -20", 1.6, op=0.6))
    for sx in (-1, 1):
        out.append(SK(f"M {sx*110} 290 L {sx*126} 290 L {sx*190} 1400 L {sx*168} 1400 Z", 2.6, MID))
    out.append(SK("M -150 760 L 150 760 L 150 778 L -150 778 Z", 2.2, MID))
    return G("".join(out), SX, SY, SS)


def high_chair_tray(SX, SY, SS):
    d = "M -170 206 Q -170 190 -150 190 L 150 190 Q 170 190 170 206 L 166 236 Q 160 250 140 250 L -140 250 Q -160 250 -166 236 Z"
    return G(SK(d, 3, FILL) + P("M -150 208 L 150 208", 1.4, op=0.6), SX, SY, SS)


def apron(b=420, stains=False, pal=None):
    out = []
    out.append(P("M -58 180 C -60 140 -40 112 -30 108 M 58 180 C 60 140 40 112 30 108", 3))
    d = (f"M -62 178 L 62 178 L 70 296 C 96 306 108 330 110 {b} L -110 {b} C -108 330 -96 306 -70 296 Z")
    out.append(SK(d, 3, "#f7f4ec"))
    out.append(P("M -70 296 L -130 290 M 70 296 L 130 290", 2.6))
    out.append(SK("M -44 340 L 44 340 L 44 392 L -44 392 Z", 2.2, "#f7f4ec", ghost=False))
    out.append(P("M -62 196 L 62 196", 1.4, op=0.6))
    if stains:
        for (x, y, r) in [(-30, 230, 10), (24, 262, 7), (-60, 360, 9), (54, 330, 12), (10, 300, 6)]:
            out.append(blob(x, y, r, seed=x + y))
    return "".join(out)


def blob(x, y, r, seed=0):
    rr = random.Random(seed)
    pts = []
    for k in range(9):
        a = 2 * math.pi * k / 9
        q = r * rr.uniform(0.7, 1.25)
        pts.append((x + q * math.cos(a), y + q * math.sin(a)))
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    return SK(d, 1.8, FOOD, ghost=False)


def backpack_back():
    return SK("M -98 124 Q -98 94 -70 94 L 70 94 Q 98 94 98 124 L 102 430 L -102 430 Z", 3, MID)


def backpack_straps():
    out = []
    for sx in (-1, 1):
        out.append(SK(f"M {sx*50} 132 C {sx*60} 200 {sx*66} 262 {sx*70} 340 L {sx*96} 336 C {sx*92} 262 {sx*86} 196 {sx*78} 132 Z",
                      2.6, HAIR))
        out.append(SK(f"M {sx*62} 262 L {sx*92} 262 L {sx*92} 280 L {sx*62} 280 Z", 1.8, LIGHT, ghost=False))
    return "".join(out)


def keys(x, y, s=1.0):
    out = [C(0, 0, 10, w=2.4)]
    out.append(SK("M 4 8 L 10 40 L 18 38 L 16 46 L 10 48 L 12 56 L 6 58 Z", 2, LIGHT, ghost=False))
    out.append(SK("M -6 8 L -20 36 L -12 40 L -24 52 L -30 46 Z", 2, MID, ghost=False))
    return G("".join(out), x, y, s)


def phone_shape(w=44, h=92, back=False):
    hw, hh = w / 2, h / 2
    d = (f"M {-hw} {-hh+8} Q {-hw} {-hh} {-hw+8} {-hh} L {hw-8} {-hh} Q {hw} {-hh} {hw} {-hh+8} "
         f"L {hw} {hh-8} Q {hw} {hh} {hw-8} {hh} L {-hw+8} {hh} Q {-hw} {hh} {-hw} {hh-8} Z")
    out = [SK(d, 2.6, HAIR)]
    if back:
        out.append(C(-hw + 12, -hh + 14, 5, w=1.6, fill="#8a857c"))
        out.append(C(-hw + 12, -hh + 28, 5, w=1.6, fill="#8a857c"))
    return "".join(out)


def toy_phone(s=1.0, rot=0):
    out = []
    out.append(P("M 14 -50 L 20 -74", 4))
    out.append(C(20, -78, 6, w=2.2, fill=LIGHT))
    out.append(SK("M -30 -46 Q -30 -56 -20 -56 L 20 -56 Q 30 -56 30 -46 L 30 46 Q 30 56 20 56 L -20 56 "
                  "Q -30 56 -30 46 Z", 2.8, LIGHT))
    out.append(SK("M -18 -42 L 18 -42 L 18 -12 L -18 -12 Z", 2, FILL, ghost=False))
    out.append(P("M -8 -30 a 2 2 0 1 0 0.1 0 M 8 -30 a 2 2 0 1 0 0.1 0 M -8 -22 Q 0 -16 8 -22", 1.6))
    for r in range(3):
        for c in range(2):
            out.append(C(-9 + c * 18, 2 + r * 15, 5, w=1.6, fill="#ffffff"))
    return G("".join(out), 0, 0, s, rot=rot)


def mug():
    out = [SK("M 22 -16 C 44 -16 44 18 22 18", 3.4, "none")]
    out.append(SK("M -24 -30 L 24 -30 L 22 30 Q 20 36 14 36 L -14 36 Q -20 36 -22 30 Z", 2.8, FILL))
    out.append(E(0, -30, 24, 6, 2.4, "#8a857c"))
    for dx in (-8, 8):
        out.append(P(f"M {dx} -44 C {dx-8} -56 {dx+8} -64 {dx} -78", 1.8, op=0.55))
    return "".join(out)


def laptop_back(x0, y0, x1, y1):
    s = [SK(f"M {x0} {y1} L {x0+6} {y0+12} Q {x0+8} {y0} {x0+20} {y0} L {x1-20} {y0} Q {x1-8} {y0} {x1-6} {y0+12} L {x1} {y1} Z",
            3, "#cfcac0")]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    s.append(C(cx, cy, 16, w=2, fill=FILL))
    s.append(SK(f"M {x0-14} {y1} L {x1+14} {y1} L {x1+10} {y1+12} L {x0-10} {y1+12} Z", 2.4, MID, ghost=False))
    return "".join(s)


def note(x, y, s=1.0):
    d = "M 0 0 a 10 7 -20 1 0 0.1 0 Z"
    out = [f'<ellipse cx="0" cy="0" rx="11" ry="8" transform="rotate(-20)" fill="{INK}" stroke="{INK}" stroke-width="1"></ellipse>']
    out.append(P("M 10 -2 L 10 -50 Q 24 -40 26 -26", 3))
    return G("".join(out), x, y, s)


def sweat(x, y, s=1.0):
    return G(SK("M 0 0 Q 12 22 0 30 Q -12 22 0 0 Z", 2.2, "#ffffff"), x, y, s)


def tear(x, y, s=1.0, rot=0):
    return G(SK("M 0 -12 Q 9 2 0 10 Q -9 2 0 -12 Z", 2, "#ffffff", ghost=False), x, y, s, rot=rot)


# ------------------------------------------------------------------ characters
def s_arm(x0, y0, x1, y1, w0=38, w1=32, hand_r=19):
    return tube2(x0, y0, x1, y1, w0, w1) + C(x1, y1, hand_r, w=2.8, fill=FILL)


def sithara_back_head(pal):
    out = []
    out.append(SK("M -94 -14 C -124 -18 -126 32 -92 28", 3, FILL))
    out.append(SK("M 94 -14 C 124 -18 126 32 92 28", 3, FILL))
    out.append(SK("M -6 -92 C -24 -122 -52 -140 -58 -118 C -44 -128 -24 -126 -10 -108 "
                  "C -14 -140 4 -168 24 -160 C 10 -150 6 -132 6 -108 "
                  "C 18 -132 46 -142 58 -124 C 40 -124 22 -112 10 -92 Z", 2.6, HAIR))
    out.append(SK("M 0 -96 C 62 -96 102 -56 102 2 C 102 62 60 96 0 96 C -60 96 -102 62 -102 2 "
                  "C -102 -56 -62 -96 0 -96 Z", 3.4, FILL))
    out.append(FILLONLY("M -86 -40 C -60 -94 60 -94 86 -40 C 70 10 -70 10 -86 -40 Z", pal.fine))
    out.append(E(0, -95, 15, 7, 2.6, "#7a756d"))
    for (x0, y0, x1, y1) in [(-40, -60, -20, -30), (0, -70, 2, -36), (40, -60, 22, -30)]:
        out.append(P(f"M {x0} {y0} Q {(x0+x1)/2-4} {(y0+y1)/2} {x1} {y1}", 1.6, op=0.7))
    return "".join(out)


def nanna_back_head(pal):
    out = []
    out.append(SK("M -80 -10 C -104 -14 -104 30 -78 28", 2.6, FILL))
    out.append(SK("M 80 -10 C 104 -14 104 30 78 28", 2.6, FILL))
    out.append(SK("M -82 -28 C -84 44 -60 98 0 102 C 60 98 84 44 82 -28 "
                  "C 82 -90 46 -106 0 -106 C -46 -106 -82 -90 -82 -28 Z", 3.2, FILL))
    out.append(SK("M -88 -10 C -98 -92 -56 -128 0 -128 C 56 -128 98 -92 88 -10 C 86 30 72 56 48 66 "
                  "L 32 58 L 16 68 L 0 60 L -16 68 L -32 58 L -48 66 C -72 56 -86 30 -88 -10 Z", 2.8, HAIR))
    out.append(P("M -86 -14 L -100 -8 M 86 -14 L 100 -8", 3))
    return "".join(out)


def amma_hold(pal, AX, AY, AS, sx, head_kw, sith_head_kw, sith_arms="sides", sith_extra=None,
              other="down", b=None):
    SX = AX + sx * 205 * AS
    SY = AY + 232 * AS
    SS = 0.8 * AS
    lap = SY + 232 * SS
    edge = SX - sx * 94 * SS
    wrist = SX + sx * (94 * SS - 68 * AS)
    if b is None:
        b = (1075 - AY) / AS
    grp = amma_ponytail(pal, -sx)
    if other == "down":
        grp += amma_arm_down(pal, -sx)
    grp += (amma_upper_arm_hold(pal, sx, (lap - AY) / AS) + amma_body(pal, b)
            + amma_sleeve(pal, -1) + amma_sleeve(pal, 1))
    s = [G(grp, AX, AY, AS), G(amma_head(pal, **head_kw), AX, AY, AS)]
    s.append(G(sithara_seated(pal, arms=sith_arms), SX, SY, SS))
    s.append(G(sithara_head(pal, **sith_head_kw), SX, SY, SS))
    if sith_extra:
        s.append(G(sith_extra, SX, SY, SS))
    s.append(tube2(edge - sx * 14 * AS, lap + 4 * AS, wrist, lap, 44 * AS, 38 * AS))
    s.append(G(hand2(grip=True), wrist, lap, AS, rot=25 * sx, flip=sx < 0))
    return "".join(s), (SX, SY, SS)


def nanna_full(pal, b, head_kw, backpack=False, apron_on=False):
    g = backpack_back() if backpack else ""
    g += (nanna_arm_down(pal, -1) + nanna_arm_down(pal, 1) + nanna_body(pal, b)
          + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1))
    if backpack:
        g += backpack_straps()
    if apron_on:
        g += apron(min(b, 520))
    return g + tha_head(pal, **head_kw)


def arm_up_hand(ex, ey, wx, wy, sx, scale=1.0, grip=True, w0=40, w1=34):
    """Forearm from elbow to wrist, hand pointing up (fingers to -y), thumb toward the body."""
    rot, flip = (-90, False) if sx > 0 else (90, True)
    return tube2(ex, ey, wx, wy, w0, w1) + G(hand2(grip=grip), wx, wy, scale, rot=rot, flip=flip)


def burst2(x, y, w, h, text, size=86, tip=None, seed=3):
    """Shout balloon with a clean jagged wedge tail. tip in burst-local px."""
    cx, cy = w / 2, h / 2
    n = 22
    pts = []
    for i in range(n * 2):
        a = 2 * math.pi * i / (n * 2)
        jit = 1 + 0.07 * math.sin(i * 2.7 + seed)
        r = (1.0 if i % 2 == 0 else 0.80) * jit
        pts.append((cx + (w / 2 - 6) * r * math.cos(a), cy + (h / 2 - 6) * r * math.sin(a)))
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    tl = ""
    if tip:
        tx, ty = tip
        dx, dy = tx - cx, ty - cy
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        px, py = -uy, ux
        rx, ry = (w / 2 - 6) * 0.72, (h / 2 - 6) * 0.72
        t = 1 / math.sqrt((ux / rx) ** 2 + (uy / ry) ** 2)
        bx, by = cx + ux * t, cy + uy * t
        hw = 24
        f1, f2 = 0.55, 0.45
        m1 = (bx + (tx - bx) * f1 + px * 16, by + (ty - by) * f1 + py * 16)
        m2 = (bx + (tx - bx) * f2 - px * 4, by + (ty - by) * f2 - py * 4)
        td = (f"M {bx+px*hw:.1f} {by+py*hw:.1f} L {m1[0]:.1f} {m1[1]:.1f} L {tx:.1f} {ty:.1f} "
              f"L {m2[0]:.1f} {m2[1]:.1f} L {bx-px*hw:.1f} {by-py*hw:.1f} Z")
        tl = f'<path d="{td}" fill="#ffffff" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"></path>'
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; '
            f'display: flex; align-items: center; justify-content: center">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" '
            f'style="position: absolute; left: 0; top: 0; overflow: visible">{tl}'
            f'<path d="{d}" fill="#ffffff" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"></path>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.2" opacity="0.3" transform="translate(5 -4)"></path>'
            f'</svg><div style="position: relative; font-family: {FONT_T}; font-weight: 700; font-size: {size}px; '
            f'line-height: 1; color: {INK}; letter-spacing: 2px">{text}</div></div>')
