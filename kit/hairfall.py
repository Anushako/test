"""Nobody told me about postpartum hair fall. (Backup idea, week of 22-27 Dec)
P1: a big clump in the brush. P2: it's everywhere: sofa, floor, Nanna's shoulder, his dal, and on Sithara's head
as a second top-knot. Light and kind; no medical advice."""
import sys, math, random
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import sith_floor
from mashstone import steel_bowl

STRAND = "#2e2e2e"
DAL = "#ddd2b0"


def strand(d, w=2.4, halo=True):
    """One long hair: dark line with a thin paper halo so it reads on any tone."""
    out = []
    if halo:
        out.append(P(d, w + 3.4, stroke="#fbf8f1", op=0.9))
    out.append(P(d, w, stroke=STRAND))
    return "".join(out)


def curly(x, y, length=160, rot=0, loops=2, seed=0, w=2.4, halo=True):
    """A long, wavy, slightly curly hair starting at (x, y), heading in direction rot (degrees)."""
    rr = random.Random(seed)
    a = math.radians(rot)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    n = 3 + loops
    seg = length / n
    d = f"M {x:.1f} {y:.1f} "
    cx, cy = x, y
    for k in range(n):
        side = 1 if k % 2 == 0 else -1
        amp = rr.uniform(14, 26)
        nx, ny = cx + ux * seg, cy + uy * seg
        if k in range(1, 1 + loops):
            # a little loop
            lx, ly = cx + ux * seg * 0.5 + px * side * amp, cy + uy * seg * 0.5 + py * side * amp
            d += (f"C {cx + px*side*amp*1.6:.1f} {cy + py*side*amp*1.6:.1f} {lx + ux*seg*0.6:.1f} {ly + uy*seg*0.6:.1f} "
                  f"{lx:.1f} {ly:.1f} C {lx - ux*seg*0.5:.1f} {ly - uy*seg*0.5:.1f} {nx - px*side*amp:.1f} {ny - py*side*amp:.1f} "
                  f"{nx:.1f} {ny:.1f} ")
        else:
            d += (f"Q {cx + ux*seg*0.5 + px*side*amp:.1f} {cy + uy*seg*0.5 + py*side*amp:.1f} {nx:.1f} {ny:.1f} ")
        cx, cy = nx, ny
    return strand(d, w, halo)


def clump(cx, cy, r, seed=3, n=26):
    """A tangled ball of hair."""
    rr = random.Random(seed)
    out = [E(cx, cy, r * 0.9, r * 0.7, 0, "#6a6660", stroke="none", op=0.35)]
    for k in range(n):
        a0 = rr.uniform(0, 2 * math.pi)
        r0 = r * rr.uniform(0.2, 0.9)
        x0, y0 = cx + r0 * math.cos(a0), cy + r0 * math.sin(a0) * 0.75
        x1, y1 = cx + r * rr.uniform(-0.9, 0.9), cy + r * rr.uniform(-0.7, 0.7)
        c1 = (cx + r * rr.uniform(-1.2, 1.2), cy + r * rr.uniform(-1.0, 1.0))
        c2 = (cx + r * rr.uniform(-1.2, 1.2), cy + r * rr.uniform(-1.0, 1.0))
        out.append(P(f"M {x0:.1f} {y0:.1f} C {c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {x1:.1f} {y1:.1f}",
                     rr.uniform(1.6, 2.6), stroke=STRAND))
    return "".join(out)


def brush(x, y, s=1.0, rot=0):
    """Paddle hairbrush, (x, y) = top of the handle where the fist holds it; head above."""
    g = [SK("M -11 0 L 11 0 L 13 -110 L -13 -110 Z", 2.6, MID),
         SK("M -62 -120 C -66 -250 66 -250 62 -120 C 58 -96 -58 -96 -62 -120 Z", 3, "#5c5a56"),
         SK("M -50 -126 C -54 -232 54 -232 50 -126 C 46 -110 -46 -110 -50 -126 Z", 2, LIGHT, ghost=False)]
    for row in range(5):
        yy = -128 - row * 20
        for col in range(-2, 3):
            g.append(C(col * 17, yy, 3.2, w=1.2, fill="#ffffff"))
    return G("".join(g), x, y, s, rot=rot)


# ------------------------------------------------------------------ panels
def hf1(pid):
    pal = Pal(pid)
    s = [floor(900), frame_pic(90, 260, 250, 390, "family"), plant(960, 900, 0.8)]
    AX, AY, AS = 440, 450, 1.0
    b = (1075 - AY) / AS
    from nails import bust_reach
    up = tube2(150, 290, 236, 360, 46, 42) + arm_up_hand(236, 360, 262, 150, 1, 1.0, grip=True)
    g = (amma_ponytail(pal, 1) + bust_reach(pal, b, reach_sx=1) + amma_sleeve(pal, 1) + up
         + amma_head(pal, eyes="wide", brows="raised", mouth="gasp", gaze=(10, -4)))
    s.append(G(g, AX, AY, AS))
    # the brush in her fist, with a BIG clump of hair in the bristles
    hx, hy = AX + 262 * AS, AY + 120 * AS
    s.append(brush(hx, hy, 1.15, rot=8))
    bx, by = hx + 22, hy - 200
    s.append(clump(bx, by, 74, seed=5, n=34))
    for (dx, ln, rot, sd) in [(-30, 210, 100, 1), (10, 240, 92, 2), (40, 190, 84, 3), (-50, 160, 110, 4)]:
        s.append(curly(bx + dx, by + 40, ln, rot, loops=1, seed=sd, w=2.2))
    # a few loose hairs drifting down
    s.append(curly(860, 640, 130, 70, loops=1, seed=11, w=2) + curly(150, 520, 120, 60, loops=1, seed=12, w=2))
    html = (caption(46, 46, 560, "Nobody told me about postpartum hair fall.", 44)
            + sfx(200, 420, "!!", 90, rot=-8)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def hf2(pid):
    pal = Pal(pid)
    s = [floor(860), frame_pic(520, 220, 680, 340, "hills")]
    # sofa with Nanna, bowl of dal in his hands
    s.append(sofa_back(400, 1040, 480, 740, pal))
    NX, NY, NS = 780, 440, 0.74
    nb = (850 - NY) / NS
    g = (nanna_bust(pal, nb)
         + tha_head(pal, eyes="open", brows="raised", mouth="flat", gaze=(-4, 12)))
    s.append(G(g, NX, NY, NS))
    s.append(sofa_front(400, 1040, 740, 860, pal))
    # hair on Nanna's shoulder (his left = our right)
    s.append(strand(f"M {NX+36} {NY+150*NS:.0f} C {NX+70} {NY+120*NS:.0f} {NX+96} {NY+170*NS:.0f} {NX+84} {NY+196*NS:.0f} "
                    f"C {NX+72} {NY+222*NS:.0f} {NX+110} {NY+236*NS:.0f} {NX+126} {NY+214*NS:.0f}", 2.8))
    # bowl in his hands, a hair curling out of the dal
    BX, BY = NX - 10, NY + 330 * NS
    for sx in (-1, 1):
        ex, ey = NX + sx * 150 * NS, NY + 250 * NS
        wx, wy = BX + sx * 70, BY + 28
        s.append(tube2(ex, ey, wx, wy, 40 * NS, 34 * NS))
    for sx in (-1, 1):
        wx, wy = BX + sx * 62, BY + 30
        s.append(G(hand2(grip=True), wx, wy, 0.74, rot=-60 if sx < 0 else -120, flip=sx > 0))
    s.append(steel_bowl(BX, BY, 0.85, food=False))
    s.append(SK(f"M {BX-68} {BY+2} Q {BX} {BY-24} {BX+68} {BY+2} Q {BX} {BY+12} {BX-68} {BY+2} Z", 1.8, DAL, ghost=False))
    s.append(strand(f"M {BX-20} {BY-4} C {BX-30} {BY-60} {BX+30} {BY-80} {BX+10} {BY-40} "
                    f"C {BX-6} {BY-10} {BX+40} {BY-70} {BX+56} {BY-110}", 2.6))
    # hair on the sofa
    s.append(curly(450, 560, 140, 30, loops=2, seed=31) + curly(940, 760, 150, 170, loops=2, seed=32)
             + curly(560, 780, 120, -10, loops=1, seed=33) + curly(990, 540, 110, 120, loops=1, seed=34))
    # hair on the floor, plus one rolling hair-tumbleweed
    s.append(curly(80, 900, 170, 10, loops=2, seed=41) + curly(500, 1000, 180, -20, loops=2, seed=42)
             + curly(820, 960, 160, 190, loops=2, seed=43) + curly(380, 900, 120, 30, loops=1, seed=44))
    s.append(clump(690, 990, 34, seed=9, n=18))
    for dy in (-14, 6, 24):
        s.append(P(f"M {640} {990+dy} L {600} {990+dy}", 2, op=0.6))
    # Sithara on the floor with Amma's hair curled on her head like a second top-knot. Very proud.
    SX, SS = 250, 0.95
    SY = 1016 - 286 * SS
    knot = strand("M 34 -94 C 30 -140 52 -176 86 -178 C 122 -180 132 -140 108 -128 C 84 -116 72 -146 92 -156 "
                  "C 108 -164 116 -146 104 -142 M 34 -94 C 50 -110 60 -100 58 -92", 4.2)
    arms = s_arm(78, 104, 122, 196) + s_arm(-78, 104, -122, 196)
    s.append(G(sithara_seated(pal, arms="none", legs=()) + "".join(
        E(sx * 50, 286, 30, 17, 2.8, FILL) for sx in (-1, 1)) + arms
        + sithara_head(pal, eyes="proud", brows="raised", mouth="smile") + knot, SX, SY, SS))
    for (x, y, r) in [(SX + 150, SY - 190, 16), (SX - 130, SY - 120, 12), (SX + 180, SY - 90, 10)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 560, "It's everywhere. Including her.", 44)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", hf1), ("2", hf2)]
