"""Nobody told me the whole world wants to feed her sugar… the moment you say no.
Anusha's idea (2026-12-05): "The entire world wants to feed her sugar if you want to avoid that"."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart, DENIM
from washroom import sith_floor

SWEET = "#e3d7bb"
SWEET_D = "#cdbf9f"


# ------------------------------------------------------------------ sweets
def laddoo(x, y, r=30):
    out = [C(x, y, r, w=2.8, fill=SWEET, ghost=True)]
    for k in range(14):
        a = k * 2.4
        rr = r * (0.15 + 0.7 * ((k * 37) % 10) / 10)
        out.append(C(x + rr * math.cos(a), y + rr * math.sin(a), 3.2, w=1.2, fill="none", stroke=SOFT))
    out.append(P(f"M {x-r*0.62:.0f} {y-r*0.1:.0f} Q {x-r*0.55:.0f} {y-r*0.6:.0f} {x-r*0.08:.0f} {y-r*0.68:.0f}", 3.2, stroke="#ffffff"))
    out.append(P(f"M {x-r*0.7:.0f} {y+r*0.5:.0f} Q {x:.0f} {y+r*1.0:.0f} {x+r*0.7:.0f} {y+r*0.5:.0f}", 1.4, op=0.5))
    return "".join(out)


def jalebi(x, y, s=1.0):
    d = ("M 0 0 C 10 -10 22 0 16 14 C 8 30 -20 26 -26 6 C -32 -18 -8 -36 16 -32 "
         "C 44 -28 52 4 40 24 C 26 46 -10 50 -32 36")
    g = P(d, 13, stroke=INK) + P(d, 8.5, stroke=SWEET_D)
    return G(g, x, y, s)


def biscuit(x, y, r=30):
    out = [SK(f"M {x-r} {y} L {x-r} {y+9} A {r} {r*0.5} 0 0 0 {x+r} {y+9} L {x+r} {y} Z", 2.6, SWEET_D)]
    out.append(E(x, y, r, r * 0.5, 2.8, SWEET))
    for (dx, dy) in [(-10, -4), (10, -3), (0, 5), (-14, 6), (14, 6)]:
        out.append(C(x + dx * r / 30, y + dy * r / 30, 2.2, w=1, fill=SOFT, stroke=SOFT))
    return "".join(out)


def lollipop(x, y, s=1.0, rot=0):
    g = (P("M 0 0 L 0 90", 5) + P("M 0 0 L 0 90", 2.4, stroke="#ffffff")
         + C(0, -30, 34, w=2.8, fill="#ffffff")
         + P("M 0 -30 m -4 0 a 4 4 0 1 1 8 0 a 10 10 0 1 1 -18 0 a 16 16 0 1 1 30 0 a 22 22 0 1 1 -42 0", 2.6))
    return G(g, x, y, s, rot=rot)


def jaggery(x, y, s=1.0):
    d = "M -34 10 L -26 -24 L 6 -32 L 34 -14 L 30 20 L -6 28 Z"
    return G(SK(d, 2.8, "#b9ad92") + P("M -26 -24 L -6 -4 L 34 -14 M -6 -4 L -6 28", 1.4, op=0.6), x, y, s)


# ------------------------------------------------------------------ relatives' hands (no faces)
def reach(x0, y0, x1, y1, sleeve=LIGHT, bangles=0, w=50):
    """Arm reaching in from the panel edge (x0, y0) to the wrist (x1, y1); hand points onward."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    cx, cy = x1 - ux * 70, y1 - uy * 70                       # sleeve ends 70 px before the wrist
    out = [tube2(cx, cy, x1, y1, w - 10, w - 14)]
    for k in range(bangles):
        bx, by = x1 - ux * (18 + k * 9), y1 - uy * (18 + k * 9)
        out.append(P(f"M {bx - uy*20:.0f} {by + ux*20:.0f} L {bx + uy*20:.0f} {by - ux*20:.0f}", 3.4, stroke=MID))
    out.append(tube2(x0 - ux * 30, y0 - uy * 30, cx + ux * 6, cy + uy * 6, w + 8, w + 4, fill=sleeve))
    flip = ux < 0
    rot = ang if not flip else ang - 180
    out.append(G(hand2(grip=False), x1, y1, 1.05, rot=rot, flip=flip))
    return "".join(out)


def offer(x0, y0, x1, y1, sweet, sleeve=LIGHT, bangles=0):
    """Arm + the sweet held just past the fingertips."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    sx, sy = x1 + ux * 62 - uy * -6, y1 + uy * 62 - 26
    return reach(x0, y0, x1, y1, sleeve, bangles) + sweet(sx, sy)


# ------------------------------------------------------------------ amma pieces
ANGRY = P("M -54 -32 L -16 -20", 3.6) + P("M 16 -20 L 54 -32", 3.6)


def goal(x0, x1, ytop, ybot):
    out = []
    for x in range(x0 + 30, x1, 44):
        out.append(P(f"M {x} {ytop+10} L {x} {ybot}", 1.1, op=0.35))
    for y in range(ytop + 40, ybot, 44):
        out.append(P(f"M {x0+10} {y} L {x1-10} {y}", 1.1, op=0.35))
    for xx in (x0, x1 - 26):
        out.append(SK(f"M {xx} {ytop} L {xx+26} {ytop} L {xx+26} {ybot} L {xx} {ybot} Z", 3, "#ffffff"))
    out.append(SK(f"M {x0} {ytop-24} L {x1} {ytop-24} L {x1} {ytop+2} L {x0} {ytop+2} Z", 3, "#ffffff"))
    return "".join(out)


def glove(x, y, s=1.0, rot=0, flip=False):
    """Goalkeeper glove, palm facing us, fingers up. (x, y) = wrist."""
    out = [SK("M -30 0 L 30 0 L 32 30 L -32 30 Z", 2.8, MID)]                       # cuff
    out.append(P("M -30 12 L 30 12", 1.4, op=0.6))
    fingers = [(-30, -112, 22), (-10, -128, 22), (10, -126, 22), (30, -110, 22)]
    for (fx, fy, fw) in fingers:
        out.append(tube2(fx * 0.9, -50, fx, fy, fw + 2, fw, fill=LIGHT, sw=2.8))
    out.append(tube2(-38, -30, -78, -72, 24, 22, fill=LIGHT, sw=2.8))                 # thumb
    out.append(SK("M -44 -70 C -46 -30 -40 0 -30 2 L 30 2 C 42 0 46 -30 44 -70 C 30 -82 -30 -82 -44 -70 Z",
                  3, LIGHT))
    out.append(SK("M -26 -56 C -28 -30 -24 -14 -16 -12 L 16 -12 C 24 -14 28 -30 26 -56 Z", 2, "#e6e1d5", ghost=False))
    return G("".join(out), x, y, s, rot=rot, flip=flip)


def keeper(pal, AX, AY, AS, head_kw):
    b = (1075 - AY) / AS
    g = [amma_ponytail(pal, 1)]
    for sx in (-1, 1):
        g.append(tube2(sx * 170, 230, sx * 330, 40, 44, 38))                              # bare arm, raised
    g.append(amma_body(pal, b))
    for sx in (-1, 1):
        g.append(tube2(sx * 100, 182, sx * 206, 150, 98, 84))                             # sleeve, lifted
    g.append(amma_head(pal, **head_kw) + ANGRY)
    for sx in (-1, 1):
        g.append(glove(sx * 336, 40, 1.0, rot=sx * 28))
    return G("".join(g), AX, AY, AS)


def room(pid):
    return floor(900) + frame_pic(110, 300, 290, 450, "family")


# ------------------------------------------------------------------ panels
def su1(pid):
    pal = Pal(pid)
    s = [floor(900), frame_pic(840, 210, 1000, 350, "family")]
    g, _ = amma_hold(pal, 650, 440, 0.8, 1, dict(eyes="open", brows="raised", mouth="talk", gaze=(-6, 2)),
                     dict(eyes="open", brows="normal", mouth="smile", gaze=(-6, 0)))
    s.append(g)
    html = (caption(46, 46, 700, "Nobody told me the whole world wants to feed her sugar…", 40)
            + balloon(150, 296, 400, "We’re trying no sugar for now!", 40, tail=(300, 160, 64))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def su2(pid):
    pal = Pal(pid)
    s = [room(pid)]
    AX, AY, AS = 520, 480, 0.78
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="wide", brows="worried", mouth="gasp", gaze=(6, 0)),
                                dict(eyes="wide", brows="raised", mouth="o", gaze=(9, -3)))
    s.append(g)
    s.append(sweat(AX - 96, AY - 70, 1.1) + sweat(AX + 92, AY - 92, 0.9))
    for (x, y, r) in [(SX + 92, SY - 92, 14), (SX - 90, SY - 104, 11)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(offer(30, 600, 230, 556, lambda x, y: laddoo(x, y, 34), sleeve=MID, bangles=3))
    s.append(offer(30, 900, 250, 850, lambda x, y: jaggery(x, y + 10, 1.0), sleeve="#e6e1d5"))
    s.append(offer(1050, 460, 896, 520, lambda x, y: lollipop(x, y + 20, 0.9, rot=-20), sleeve=LIGHT, bangles=2))
    s.append(offer(1050, 900, 880, 860, lambda x, y: jalebi(x, y + 6, 1.0), sleeve="#8f8a81"))
    html = (caption(46, 46, 470, "…the moment you say no.", 40)
            + balloon(46, 166, 360, "Just one laddoo!", 38, tail=(40, -78, 34))
            + balloon(590, 120, 440, "One small piece won’t hurt!", 38, tail=(390, 80, 34))
            + balloon(46, 668, 360, "It’s only jaggery!", 38, tail=(40, -78, 34))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def su3(pid):
    pal = Pal(pid)
    s = [floor(900), goal(120, 960, 300, 900)]
    sith = sith_floor(pal, 790, 712, 0.6, dict(eyes="wide", brows="raised", mouth="o", gaze=(-9, -6)),
                      arms=s_arm(-78, 104, -150, 20) + s_arm(78, 104, 120, 150))
    s.append(sith)
    s.append(keeper(pal, 470, 430, 0.74, dict(eyes="open", brows="x", mouth="grimace", gaze=(-7, -3))))
    # incoming sweets
    s.append(laddoo(160, 300, 30) + speed_lines(150, 330, 30, 400, 3, 16))         # bounced off the left glove
    for a in (-70, -30, 10, 50):
        ra = math.radians(a)
        s.append(P(f"M {222+40*math.cos(ra):.0f} {322+40*math.sin(ra):.0f} L {222+62*math.cos(ra):.0f} {322+62*math.sin(ra):.0f}", 2.6))
    s.append(jalebi(860, 330, 0.9) + speed_lines(920, 340, 1040, 380, 3, 16))
    s.append(biscuit(250, 760, 30) + speed_lines(210, 770, 40, 820, 3, 14))
    html = (caption(46, 46, 620, "New job: full-time goalkeeper.", 42)
            + sfx(40, 520, "SAVE!", 54, rot=-10)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", su1), ("2", su2), ("3", su3)]
