"""My to-do list (backup idea, week of 22-27 Dec 2026).
P1 before baby: a long, ambitious list. P2 after baby: one tiny note, "drink water", unticked;
the glass of water beside her untouched, with a cobweb on it."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from dayplan import paper, PAPERC

WALL = "#f6f2e9"
TABLE = "#d9d3c6"
STICKY = "#efe9d2"
LIST = ["6 a.m. gym", "Finish book chapter", "Learn French", "Meal prep", "Read 2 books", "Call friends"]


def box(x, y, s=26):
    return SK(f"M {x} {y} L {x+s} {y} L {x+s} {y+s} L {x} {y+s} Z", 2.4, "#ffffff", ghost=False)


def list_html(x, y, size, lh, items):
    rows = "".join(f'<div style="height: {lh}px; white-space: nowrap">{t}</div>' for t in items)
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; font-family: {FONT_D}; font-size: {size}px; '
            f'line-height: {lh}px; color: #2a2a2a">{rows}</div>')


def living(pid, sun=True):
    s = [SK("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", 0, WALL, ghost=False), floor(960)]
    s.append(window(pid, 760, 150, 980, 400, "clear", curtains=False))
    if sun:
        s.append(C(870, 230, 34, w=2.4, fill="#fffaf0"))
        for a in range(0, 360, 45):
            r = math.radians(a)
            s.append(P(f"M {870+46*math.cos(r):.0f} {230+46*math.sin(r):.0f} l {14*math.cos(r):.0f} {14*math.sin(r):.0f}", 2))
    return "".join(s)


def glass(x, y, s=1.0, web=True):
    """Full glass of water on a table (x, y = base centre)."""
    g = [SK("M -40 -150 L 40 -150 L 32 0 L -32 0 Z", 2.8, "#f4f6f6")]
    g.append(FILLONLY("M -38 -128 L 38 -128 L 32 0 L -32 0 Z", "#dfe3e4"))
    g.append(E(0, -128, 38, 7, 2, "#eef1f2"))
    g.append(P("M -24 -110 L -20 -20", 3, stroke="#ffffff"))
    g.append(E(0, -150, 40, 8, 2.6, "none"))
    if web:
        # a little cobweb from the rim to the back, plus dust
        cx, cy = 40, -150
        cx = -40
        for a in (-175, -150, -125, -100):
            r = math.radians(a)
            g.append(P(f"M {cx} {cy} L {cx+110*math.cos(r):.0f} {cy+110*math.sin(r):.0f}", 1.4))
        for rr in (40, 70, 100):
            pts = [(cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))) for a in (-175, -150, -125, -100)]
            d = f"M {pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(
                f"Q {(pts[i][0]+pts[i+1][0])/2 - 6:.0f} {(pts[i][1]+pts[i+1][1])/2 + 6:.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}"
                for i in range(3))
            g.append(P(d, 1.2))
        # tiny spider on a thread
        g.append(P("M -110 -250 L -110 -214", 1.2) + C(-110, -208, 6, w=1.4, fill=INK)
                 + P("M -118 -212 l -6 -4 M -118 -206 l -7 2 M -102 -212 l 6 -4 M -102 -206 l 7 2", 1.2))
        for (dx, dy) in [(-30, -160), (-10, -166), (14, -162), (-44, -40), (36, -70)]:
            g.append(C(dx, dy, 2, w=0.8, fill=MID))
    return G("".join(g), x, y, s)


# ------------------------------------------------------------------ panels
def td1(pid):
    pal = Pal(pid)
    s = [living(pid), plant(130, 960, 0.85)]
    AX, AY, AS = 520, 330, 0.8
    b = (1075 - AY) / AS
    g = (amma_ponytail(pal, 1) + amma_body(pal, b) + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
         + amma_head(pal, eyes="open", brows="raised", mouth="smile", gaze=(0, 6)))
    s.append(G(g, AX, AY, AS))
    # the list, held up in front with both hands
    PX, PY, PW, PH = 520, 735, 470, 470
    s.append(paper(PX, PY, PW, PH, rot=0))
    for k in range(len(LIST)):
        s.append(box(PX - PW / 2 + 52, PY - PH / 2 + 74 + k * 62, 28))
    for sx in (-1, 1):
        wx, wy = PX + sx * (PW / 2 + 22), PY - PH / 2 + 80
        s.append(G(hand2(grip=True), wx, wy, 0.85, rot=0, flip=sx > 0))
    for (x, y, r) in [(300, 260, 16), (760, 280, 14), (250, 440, 12), (800, 470, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 600, "My to-do list before baby:", 46)
            + list_html(PX - PW / 2 + 98, PY - PH / 2 + 64, 42, 62, LIST)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def td2(pid):
    pal = Pal(pid)
    s = [living(pid, sun=False)]
    # side table with the untouched glass of water
    s.append(SK("M 60 700 L 330 700 L 330 726 L 60 726 Z", 2.8, TABLE))
    s.append(P("M 84 726 L 84 960 M 306 726 L 306 960", 5))
    s.append(glass(220, 700, 1.15))
    AX, AY, AS = 640, 420, 0.82
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="tired", brows="worried", mouth="flat", gaze=(-8, -6)),
                                dict(eyes="open", brows="raised", mouth="smile", gaze=(-8, -4)), other="none")
    # free arm up, holding the tiny note
    nx, ny = AX - 330 * AS, AY + 40 * AS
    ex, ey = AX - 300 * AS, AY + 380 * AS
    arm = (tube2(AX - 168 * AS, AY + 280 * AS, ex, ey, 42 * AS, 38 * AS)
           + tube2(ex, ey, nx + 6, ny + 70, 38 * AS, 34 * AS)
           + C(ex, ey, 16, w=0, fill=FILL, stroke="none"))
    s.append(arm)
    s.append(g)
    s.append(G(messy() + P("M -88 -60 C -116 -40 -112 -10 -96 6", 2), AX, AY, AS))
    NW, NH = 180, 124
    s.append(G(SK(f"M {-NW/2} {-NH/2} L {NW/2} {-NH/2} L {NW/2} {NH/2} L {-NW/2} {NH/2} Z", 2.6, STICKY)
               + box(-NW / 2 + 18, -12, 26), nx, ny, 1.0, rot=-6))
    s.append(G(hand2(grip=True), nx + 6, ny + 74, 0.8, rot=-100))
    html = (caption(46, 46, 300, "After baby:", 46)
            + f'<div style="position: absolute; left: {nx - NW/2 + 52}px; top: {ny - 28}px; transform: rotate(-6deg); '
              f'font-family: {FONT_D}; font-size: 30px; line-height: 1.0; color: #2a2a2a; white-space: nowrap">drink water</div>'
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", td1), ("2", td2)]
