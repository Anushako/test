"""The second one? (backup idea, week of 22-27 Dec 2026).
P1 at every family function three kind relatives ask about the second baby; Amma, plate in hand, frozen smile.
P2 "Me, who hasn't slept in 18 months:" twitching eye, forced smile, Sithara yanking her ponytail."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from enjoy import elder_head, saree_body, blouse_sleeve, aunty, GREY_HAIR

KURTA = "#dcd6ca"
WALL = "#f6f2e9"
STEEL = "#e4e6e8"
MARIGOLD = "#c9c3b6"


# ------------------------------------------------------------------ the uncle
def uncle_head(pal, gaze=(0, 0), mouth="talk", eyes="open"):
    out = []
    out.append(SK("M -80 -10 C -104 -14 -104 30 -78 28", 2.6, FILL))
    out.append(SK("M 80 -10 C 104 -14 104 30 78 28", 2.6, FILL))
    out.append(SK("M -82 -28 C -84 44 -60 98 0 102 C 60 98 84 44 82 -28 "
                  "C 82 -90 46 -110 0 -110 C -46 -110 -82 -90 -82 -28 Z", 3.2, FILL))
    # balding: grey hair only round the sides
    for sx in (-1, 1):
        out.append(SK(f"M {sx*84} -6 C {sx*92} -40 {sx*84} -66 {sx*62} -82 C {sx*70} -60 {sx*72} -40 {sx*70} -8 Z",
                      2.4, GREY_HAIR))
    out.append(P("M -30 -84 Q 0 -92 30 -84 M -24 -70 Q 0 -76 24 -70", 1.4, op=0.55))
    out.append(P("M -50 -96 Q -40 -104 -30 -100", 1.6, stroke="#ffffff"))
    gx, gy = gaze
    if eyes == "open":
        for sx in (-1, 1):
            ex = 32 * sx
            out.append(C(ex + gx, 4 + gy, 8, w=1, fill=INK))
            out.append(C(ex + gx + 2.5, 1 + gy, 2.5, w=0.5, fill="#fff", stroke="#fff"))
            out.append(P(f"M {ex+16*sx} 8 l {8*sx} 4 M {ex+16*sx} 0 l {9*sx} -2", 1.3, op=0.6))
    elif eyes == "closed":
        for sx in (-1, 1):
            out.append(P(f"M {32*sx-16} 6 Q {32*sx} -6 {32*sx+16} 6", 3.2))
    # bushy grey brows
    out.append(P("M -54 -26 Q -36 -38 -16 -28", 6, stroke=GREY_HAIR) + P("M 16 -28 Q 36 -38 54 -26", 6, stroke=GREY_HAIR))
    out.append(P("M 4 14 Q 10 34 -2 40 Q 4 44 12 40", 2.4))
    # big grey moustache
    out.append(SK("M -50 62 C -34 40 -10 44 0 52 C 10 44 34 40 50 62 C 36 58 22 62 12 64 C 6 60 -6 60 -12 64 "
                  "C -22 62 -36 58 -50 62 Z", 2.4, GREY_HAIR, ghost=False))
    if mouth == "talk":
        out.append(SK("M -16 70 Q 0 68 16 70 Q 14 84 0 86 Q -14 84 -16 70 Z", 2.4, "#5a5a5a", ghost=False))
    else:
        out.append(P("M -16 74 Q 0 84 16 74", 3))
    for sx in (-1, 1):
        out.append(P(f"M {sx*50} 46 Q {sx*58} 66 {sx*48} 80", 1.5, op=0.6))
    return "".join(out)


def kurta_body(pal, b=640):
    out = []
    for sx in (-1, 1):
        out.append(tube2(sx * 150, 220, sx * 158, 470, 46, 40, fill=KURTA))
        rot, flip = (90, False) if sx < 0 else (-90, True)
        out.append(G(hand2(grip=False), sx * 158, 478, 0.95, rot=rot, flip=flip))
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    body = (f"M -34 128 C -96 134 -132 150 -142 190 C -150 300 -148 420 -154 {b} L 154 {b} "
            "C 148 420 150 300 142 190 C 132 150 96 134 34 128 Z")
    out.append(SK(body, 3, KURTA))
    out.append(SK("M -34 128 L -32 104 L 32 104 L 34 128 Q 0 138 -34 128 Z", 2.4, KURTA, ghost=False))
    out.append(P("M 0 134 L 0 300", 2.2))
    for y in (160, 200, 240, 280):
        out.append(C(8, y, 4, w=1.6, fill=FILL))
    for sx in (-1, 1):
        out.append(P(f"M {sx*112} 170 C {sx*120} 260 {sx*118} 360 {sx*120} 460", 1.6, op=0.6))
    return "".join(out)


# ------------------------------------------------------------------ props
def garland(x0, x1, y, sag=60, n=3):
    """Marigold swags along the wall."""
    out = []
    w = (x1 - x0) / n
    for k in range(n):
        a = x0 + k * w
        for t in range(0, 15):
            u = t / 14
            x = a + w * u
            yy = y + sag * 4 * u * (1 - u)
            out.append(C(x, yy, 11, w=1.8, fill=MARIGOLD))
            out.append(C(x, yy, 4, w=0, fill=MID, stroke="none"))
        # hanging tassel
        out.append(P(f"M {a} {y} L {a} {y+40}", 2) + C(a, y + 48, 9, w=1.8, fill=MARIGOLD))
    out.append(P(f"M {x1} {y} L {x1} {y+40}", 2) + C(x1, y + 48, 9, w=1.8, fill=MARIGOLD))
    return "".join(out)


def thali_full(x, y, s=1.0):
    """Steel plate held flat, loaded with a little of everything."""
    g = [E(0, 0, 120, 36, 3, STEEL, ghost=True), E(0, 0, 92, 25, 1.6, "#f4f5f6")]
    g.append(SK("M -70 -4 C -70 -30 -30 -34 -20 -8 C -30 6 -60 8 -70 -4 Z", 2.2, "#ffffff"))   # rice
    g.append(E(10, -12, 22, 9, 2.2, "#b9b4aa"))      # katori of curry
    g.append(SK("M 40 -10 C 50 -26 78 -22 80 -6 C 70 4 50 4 40 -10 Z", 2.2, LIGHT))           # sweet
    g.append(C(-8, 12, 9, w=2, fill="#ddd8cc") + C(26, 12, 8, w=2, fill="#ddd8cc"))
    g.append(P("M -100 -12 Q -60 -30 -10 -30", 2.2, stroke="#ffffff"))
    return G("".join(g), x, y, s)


def dark_circles(op=0.55):
    out = []
    for sx in (-1, 1):
        ex = 33 * sx
        out.append(SK(f"M {ex-20} 14 Q {ex} 30 {ex+20} 14 Q {ex} 22 {ex-20} 14 Z", 1.2, MID, ghost=False).replace(
            'fill="#9a958c"', f'fill="#9a958c" fill-opacity="{op}"'))
        out.append(P(f"M {ex-16} 26 Q {ex} 34 {ex+16} 26", 1.4, op=0.6))
    return "".join(out)


def amma_plate(pal, AX, AY, AS, head_kw):
    """Amma standing, holding a full plate at her waist with both hands."""
    b = (1075 - AY) / AS
    g = [amma_ponytail(pal, 1), amma_body(pal, b), amma_sleeve(pal, -1), amma_sleeve(pal, 1)]
    for sx in (-1, 1):
        g.append(tube2(sx * 156, 286, sx * 158, 440, 42, 38))
        g.append(tube2(sx * 158, 440, sx * 96, 404, 38, 34))
        g.append(C(sx * 158, 440, 18, w=0, fill=FILL, stroke="none"))
    g.append(G(hand2(grip=False), -100, 412, 0.9, rot=-10))
    g.append(G(hand2(grip=False), 100, 412, 0.9, rot=10, flip=True))
    g.append(thali_full(0, 392, 1.15))
    for sx in (-1, 1):
        g.append(E(sx * 112, 378, 9, 13, 2.4, FILL))       # thumbs over the rim
    g.append(amma_head(pal, **head_kw) + dark_circles())
    return G("".join(g), AX, AY, AS)


# ------------------------------------------------------------------ panels
def so1(pid):
    pal = Pal(pid)
    s = [SK("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", 0, WALL, ghost=False), floor(980)]
    s.append(garland(60, 1020, 150, sag=70, n=4))
    RY, RS = 625, 0.62
    rb = (1075 - RY) / RS
    # R1: aunty in a saree, jasmine in her bun
    s.append(G(aunty(pal, dict(eyes="open", brows="raised", mouth="talk", gaze=(8, 2)), b=rb, pallu=1, hands="down",
                     jasmine=True), 150, RY, RS))
    # R2: uncle in a kurta, grinning
    s.append(G(kurta_body(pal, rb) + uncle_head(pal, gaze=(8, 0), mouth="talk"), 385, RY - 10, RS))
    # R3: granny with glasses, white hair, hands clasped, laughing "ha!"
    s.append(G(aunty(pal, dict(eyes="closed", brows="raised", mouth="talk"), b=rb, pallu=1, hands="clasp",
                     hair="#c9c5bc", glasses=True), 615, RY + 10, RS))
    # Amma, plate in hand, frozen smile
    AX, AY, AS = 868, 610, 0.72
    s.append(amma_plate(pal, AX, AY, AS, dict(eyes="open", brows="raised", mouth="grimace", gaze=(-9, 0))))
    s.append(sweat(AX - 92, AY - 50, 1.0))
    html = (caption(46, 46, 560, "At every family function:", 44)
            + balloon(46, 210, 320, "So… when’s the second one?", 36, tail=(130, -14, 170), pad="24px 30px")
            + balloon(380, 290, 300, "Second one when?", 36, tail=(110, -24, 120), pad="24px 30px")
            + balloon(690, 360, 340, "Don’t wait too long, ha!", 36, tail=(60, -90, 80), pad="24px 30px")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def so2(pid):
    pal = Pal(pid)
    s = [SK("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", 0, WALL, ghost=False)]
    s.append(garland(60, 1020, 150, sag=70, n=4))
    AX, AY, AS = 400, 610, 1.6
    TILT = 9                                               # head pulled towards the yank
    SX, SY, SS = 700, 712, 0.82                            # Sithara peeking over the shoulder
    hx, hy = 806, 610                                      # her fist on the ponytail
    # Sithara's body behind Amma's shoulder, one foot pushing on Amma's arm
    s.append(G(tube2(40, 240, 20, 330, 46, 40) + sithara_seated(pal, arms="none", legs=()), SX, SY, SS))
    s.append(G(amma_bust(pal, 400), AX, AY, AS))
    head = (amma_head(pal, eyes="open", brows="raised", mouth="grimace", gaze=(2, 0)) + dark_circles() + messy())
    # twitching eye (viewer's left): heavy, jumpy lid
    ex = -33
    head += FILLONLY(f"M {ex-22} -16 L {ex+22} -16 L {ex+22} 0 L {ex-22} 4 Z", FILL)
    head += P(f"M {ex-21} 4 Q {ex} -4 {ex+21} 0", 3.8)
    for (dy, ln) in [(-20, 16), (0, 18), (20, 14)]:
        head += P(f"M {ex-26} {dy} l {-ln} {dy*0.3:.0f}", 2.4)
    s.append(G(G(head, 0, -100, 1.0), AX, AY + 100 * AS, AS, rot=TILT))
    # stretched ponytail from the hair tie to Sithara's fist
    r = math.radians(TILT)
    lx, ly = 66, -74 - 100
    tx = AX + AS * (lx * math.cos(r) - ly * math.sin(r))
    ty = AY + 100 * AS + AS * (lx * math.sin(r) + ly * math.cos(r))
    tail = (f"M {tx:.0f} {ty-16:.0f} C {tx+120:.0f} {ty-80:.0f} {hx-20} {hy-150} {hx-16} {hy} "
            f"L {hx+16} {hy} C {hx+20} {hy-170} {tx+120:.0f} {ty-110:.0f} {tx:.0f} {ty+18:.0f} Z")
    s.append(SK(tail, 3, HAIR))
    s.append(P(f"M {tx+8:.0f} {ty-4:.0f} C {tx+110:.0f} {ty-90:.0f} {hx-4} {hy-160} {hx} {hy-10}", 1.4, stroke="#8d887f"))
    s.append(E(tx, ty, 16, 24, 2.6, LIGHT))
    for (dx, dy) in [(-30, -34), (0, -44), (28, -36)]:
        s.append(P(f"M {tx+dx:.0f} {ty+dy:.0f} l {6+dx*0.2:.0f} -16", 2.4))
    # Sithara's head, the arm hooked over Amma's shoulder, the fist up on the ponytail
    s.append(G(sithara_head(pal, eyes="open", brows="determined", mouth="smile", gaze=(-8, -8)), SX, SY, SS))
    hook = (tube2(SX - 48, SY + 84, SX - 120, SY + 136, 32, 28) + C(SX - 126, SY + 140, 17, w=2.8, fill=FILL))
    s.append(hook)
    s.append(G(s_arm(70, 100, (hx - SX) / SS, (hy - SY) / SS + 18, 38, 32, 22), SX, SY, SS)
             + P(f"M {hx-14} {hy+6} l 10 4 M {hx-16} {hy+18} l 12 2", 1.6))
    ex_abs = AX + AS * (-33 * math.cos(r) - (2 - 100) * math.sin(r))
    ey_abs = AY + 100 * AS + AS * (-33 * math.sin(r) + (2 - 100) * math.cos(r))
    html = (caption(46, 46, 720, "Me, who hasn’t slept in 18 months:", 44)
            + label(180, ey_abs - 50, "*twitch*", 42, rot=-10, bold=False)
            + sfx(hx - 10, hy - 260, "yank!", 46, rot=8)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", so1), ("2", so2)]
