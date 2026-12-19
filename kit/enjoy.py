"""Enjoy every moment (backup idea, week of 22-27 Dec 2026).
P1 at the park a kind aunty beams: "Enjoy every moment! It goes so fast!"
P2 3 a.m., spit-up on the shoulder, giggling wide-awake baby: "Enjoying… every… moment." """
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from evnight import laugh_mouth
from panels import tree, bird

GREY_HAIR = "#8e8a82"
SAREE = "#e7e1d4"
BORDER = "#8f8a81"
BLOUSE = "#a9a49a"
GRASS = "#e9e5d6"


# ------------------------------------------------------------------ extra people (generic, kind)
def elder_head(pal, hair=GREY_HAIR, bun=True, jasmine=False, glasses=False, **kw):
    """A kind older lady: greying hair in a bun, jhumkas, smile lines. Head centred at 0,0 like anu_head."""
    out = []
    if bun:
        out.append(SK("M -44 -112 C -50 -160 50 -160 44 -112 C 30 -98 -30 -98 -44 -112 Z", 2.8, hair))
        out.append(P("M -30 -130 Q 0 -146 30 -130 M -26 -116 Q 0 -128 26 -116", 1.4, stroke="#d8d3c8"))
        if jasmine:
            for k in range(7):
                a = math.radians(200 + k * 23)
                out.append(C(56 * math.cos(a) * 0.9, -122 + 30 * math.sin(a), 8, w=1.8, fill="#ffffff"))
    head = anu_head(pal, **kw).replace(f'fill="{HAIR}"', f'fill="{hair}"')
    out.append(head)
    # silver streaks from the parting
    out.append(P("M -6 -82 C -30 -76 -56 -58 -70 -30", 2, stroke="#e8e4da"))
    out.append(P("M 6 -82 C 34 -78 60 -60 72 -30", 2, stroke="#e8e4da"))
    # smile lines and laugh crinkles
    for sx in (-1, 1):
        out.append(P(f"M {sx*44} 40 Q {sx*50} 58 {sx*40} 72", 1.6, op=0.7))
        out.append(P(f"M {sx*58} -8 l {sx*10} -5 M {sx*58} 2 l {sx*11} 2", 1.3, op=0.6))
    if glasses:
        for sx in (-1, 1):
            out.append(C(33 * sx, 2, 25, w=2.6))
        out.append(P("M -8 0 Q 0 -6 8 0", 2.4) + P("M -58 -2 L -78 -8 M 58 -2 L 78 -8", 2.4))
    return "".join(out)


def saree_body(pal, b=640, pallu=1):
    """Blouse + saree with the pallu over one shoulder (pallu=+1: over the viewer-right shoulder)."""
    out = []
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    body = (f"M -32 132 C -92 138 -128 152 -140 186 C -150 300 -150 420 -158 {b} L 158 {b} "
            "C 150 420 150 300 140 186 C 128 152 92 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(body, 3, SAREE))
    # little woven buttis on the saree
    for (x, y) in [(-100, 520), (-40, 600), (40, 540), (100, 620), (-110, 700), (60, 720), (-20, 800), (110, 820)]:
        if y < b - 20:
            out.append(P(f"M {x-6} {y} L {x} {y-7} L {x+6} {y} L {x} {y+7} Z", 1.4, LIGHT))
    # pleats at the front
    for x in (-30, -10, 10, 30):
        out.append(P(f"M {x} 520 L {x*1.3:.0f} {b-6}", 1.4, op=0.6))
    out.append(P("M -46 136 C -38 176 38 176 46 136", 2.4))
    # the pallu band, from the opposite hip up over the shoulder
    p = pallu
    band = (f"M {-150*p} 470 L {-50*p} 500 C {10*p} 400 {80*p} 270 {120*p} 170 "
            f"L {62*p} 136 C {30*p} 240 {-60*p} 360 {-148*p} 400 Z")
    out.append(SK(band, 2.8, SAREE))
    edge1 = f"M {-150*p} 470 L {-50*p} 500 C {10*p} 400 {80*p} 270 {120*p} 170"
    edge2 = f"M {-150*p} 452 L {-56*p} 480 C {2*p} 384 {70*p} 260 {108*p} 166"
    out.append(P(edge2, 9, stroke=BORDER) + P(edge1, 2.6))
    for t in range(6):
        x = -120 * p + t * 40 * p
        y = 470 - t * 54
        out.append(P(f"M {x-4} {y} L {x} {y-5} L {x+4} {y} L {x} {y+5} Z", 1.2, "#ffffff", op=0.9))
    out.append(P(f"M {-20*p} 420 C {20*p} 330 {60*p} 250 {90*p} 190", 1.3, op=0.5))
    return "".join(out)


def blouse_sleeve(sx):
    d = (f"M {sx*40} 136 C {sx*104} 138 {sx*138} 156 {sx*150} 200 L {sx*160} 262 "
         f"L {sx*112} 270 C {sx*112} 230 {sx*114} 200 {sx*108} 166 Z")
    return SK(d, 2.8, BLOUSE) + P(f"M {sx*114} 258 L {sx*158} 251", 4, stroke=BORDER)


def aunty(pal, head_kw, b=640, pallu=1, hands="clasp", **elder_kw):
    """Standing aunty in a saree. hands: 'clasp' (hands together at the chest) or 'down'."""
    g = []
    if hands == "down":
        for sx in (-1, 1):
            g.append(tube2(sx * 140, 240, sx * 150, 470, 40, 32))
            rot, flip = (90, False) if sx < 0 else (-90, True)
            g.append(G(hand2(grip=False), sx * 150, 476, 0.9, rot=rot, flip=flip))
    g.append(saree_body(pal, b, pallu))
    g.append(blouse_sleeve(-1) + blouse_sleeve(1))
    if hands == "clasp":
        # hands pressed together at the chest, delighted
        for sx in (-1, 1):
            g.append(tube2(sx * 138, 250, sx * 124, 410, 40, 36))
            g.append(tube2(sx * 124, 410, sx * 18, 352, 38, 32))
            g.append(C(sx * 124, 410, 18, w=0, fill=FILL, stroke="none"))
        g.append(SK("M -26 362 C -36 310 -16 262 0 254 C 16 262 36 310 26 362 Z", 2.8, FILL))
        g.append(P("M 0 262 L 0 356", 1.8) + P("M -14 292 l -8 4 M 14 292 l 8 4 M -18 316 l -8 4 M 18 316 l 8 4", 1.3, op=0.6))
        for sx in (-1, 1):
            g.append(E(sx * 30, 368, 10, 20, 2.4, "none", ) + E(sx * 40, 374, 10, 20, 2, "none"))
    g.append(elder_head(pal, **head_kw, **elder_kw))
    return "".join(g)


# ------------------------------------------------------------------ props / places
def park(pid, pal):
    s = [cloud(820, 130, 0.55), cloud(560, 200, 0.4)]
    s.append(tree(130, 700, 1.7) + tree(960, 690, 1.3))
    s.append(FILLONLY("M 30 690 L 1050 690 L 1050 1050 L 30 1050 Z", GRASS))
    s.append(P("M 30 690 L 1050 690", 2.6))
    # a park bench in the back
    s.append(SK("M 380 610 L 700 610 L 700 640 L 380 640 Z", 2.4, LIGHT))
    s.append(SK("M 380 660 L 700 660 L 700 682 L 380 682 Z", 2.4, LIGHT))
    s.append(P("M 400 682 L 400 730 M 680 682 L 680 730 M 400 640 L 400 660 M 680 640 L 680 660", 3))
    for (x, y) in [(80, 760), (300, 740), (980, 760), (620, 760), (90, 990), (960, 1010)]:
        s.append(P(f"M {x-12} {y} q 2 -16 -6 -26 M {x} {y} q 0 -20 4 -32 M {x+12} {y} q 2 -14 10 -22", 2, op=0.7))
    for (x, y) in [(940, 300), (980, 280)]:
        s.append(bird(x, y, 0.9))
    return "".join(s)


def spit_patch(x, y, s=1.0):
    """Wet spit-up patch on a T-shirt shoulder."""
    d = ("M -52 -20 C -60 -44 -30 -58 -6 -50 C 16 -62 50 -50 52 -26 C 66 -8 50 16 30 14 "
         "C 26 30 34 52 22 56 C 12 58 12 40 8 24 C -10 34 -40 30 -46 10 C -64 4 -62 -10 -52 -20 Z")
    g = (SK(d, 2.2, "#d3cec3") + P("M -30 -30 Q -16 -40 0 -36", 2.2, stroke="#ffffff")
         + P("M 20 -34 Q 32 -30 36 -20", 1.8, stroke="#ffffff") + SK("M 22 70 Q 30 82 22 88 Q 14 82 22 70 Z", 1.8, "#d3cec3", ghost=False))
    return G(g, x, y, s)


# ------------------------------------------------------------------ panels
def en1(pid):
    pal = Pal(pid)
    s = [park(pid, pal)]
    # Amma (right) with Sithara on her hip, Sithara nearest the aunty
    AX, AY, AS = 775, 470, 0.78
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, -1, dict(eyes="open", brows="normal", mouth="smile", gaze=(-8, 2)),
                                dict(eyes="open", brows="raised", mouth="smile", gaze=(-10, -2)))
    s.append(g)
    # the aunty, leaning in towards them, beaming
    KX, KY, KS = 285, 470, 0.78
    head_kw = dict(eyes="closed", brows="raised", mouth="talk", gaze=(8, 0))
    k = aunty(pal, head_kw, b=(1075 - KY) / KS + 40, pallu=1, hands="clasp", jasmine=True)
    s.append(G(G(k, 0, 0, KS), KX, KY, 1.0, rot=12))
    for (x, y, r) in [(SX - 40, SY - 130, 12), (KX + 190, KY - 60, 14), (KX + 210, KY + 20, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    html = (caption(46, 46, 330, "At the park:", 48)
            + balloon(210, 156, 560, "Enjoy every moment!<br>It goes so fast!", 46, tail=(190, -20, 150))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def en2(pid):
    pal = Pal(pid)
    s = [floor(950), night_window(pid, 760, 150, 960, 330), wall_clock(620, 170, 44, 3, 0)]
    AX, AY, AS = 500, 450, 0.88
    arms = s_arm(-78, 104, -160, -40) + s_arm(78, 104, 168, -30)
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="tired", brows="normal", mouth="flat", gaze=(0, 2)),
                                dict(eyes="proud", brows="raised", mouth="none"), sith_arms="none",
                                sith_extra=arms + laugh_mouth())
    s.append(g)
    s.append(G(messy() + P("M -88 -60 C -116 -40 -112 -10 -96 6", 2) + P("M 40 -110 C 46 -140 72 -142 70 -124", 2),
               AX, AY, AS))
    s.append(spit_patch(AX - 92 * AS, AY + 200 * AS, 0.85))
    for (x, y, r) in [(SX + 150, SY - 140, 14), (SX + 200, SY + 40, 12), (SX + 180, SY - 40, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    s.append(night(0.2))
    html = (caption(46, 46, 240, "3 a.m.:", 48)
            + balloon(46, 150, 390, "Enjoying…<br>every…<br>moment.", 46, tail=(290, 40, 90))
            + sfx(SX + 40, SY - 250, "hehehe!", 46, rot=8)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", en1), ("2", en2)]
