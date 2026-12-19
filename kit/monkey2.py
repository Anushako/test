"""Little monkey (2/3). Anusha's idea, Dec 2026. One mouth: busy feeding. Two hands: looking for a job.
GUARDRAIL: Amma's T-shirt always covers her; Sithara's face is tucked under the side of the T-shirt (only the back
of her head shows); nothing of Amma's chest is drawn. Tea is hot: it never spills towards the baby. No advice."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from monkey1 import *
from cast import _heart

AX, AY, AS = 420, 322, 1.0


def held_sithara(pal):
    """Sithara in the crook of Amma's left arm (viewer's right), back to us, face under the side of the T-shirt."""
    g = [tube2(204, 392, -96, 362, 40, 36)]                                    # forearm, behind her
    g.append(knee_leg(-116, 282, -162, 312, -158, 374, w=(48, 42, 36)) + sole(-158, 396, 180, 0.85))
    g.append(knee_leg(-112, 352, -130, 410, -98, 448, w=(48, 42, 36)) + sole(-90, 468, 160, 0.85))
    g.append(G(lying_body(0, 0), 46, 316, 0.9, flip=True))
    g.append(G(back_head(pal, tuft=True), 116, 312, 0.8, rot=70))
    flap = "M 30 226 L 66 228 C 80 262 82 352 64 396 L 30 398 Z"
    g.append(FILLONLY(flap, FILL) + G(FILLONLY(flap, pal.fine), op=0.6))
    g.append(P("M 66 228 C 80 262 82 352 64 396", 3.2) + P("M 58 234 C 71 266 73 348 56 390", 1.3, op=0.55))
    g.append(P("M 40 256 Q 52 290 50 320", 1.4, op=0.5))
    return "".join(g)


def amma_base(pal, ponytail):
    g = [ponytail, amma_legs(pal), tube2(156, 280, 204, 392, 42, 40) + C(204, 392, 20, w=0, fill=FILL, stroke="none")]
    g.append(tube2(-176, 292, -232, 330, 42, 40) + C(-232, 330, 20, w=0, fill=FILL, stroke="none"))
    g.append(amma_torso(pal) + SK(_heart(52, 236, 18), 2.2, LIGHT, ghost=False))
    g.append(amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + tee_shade(pal))
    return g


def bent_arm(x0, y0, ex, ey, x1, y1, w=26):
    """Sithara's chubby arm with an elbow: shoulder -> elbow -> hand."""
    return (tube2(x0, y0, ex, ey, w + 2, w) + C(ex, ey, w / 2 - 1, w=0, fill=FILL, stroke="none")
            + tube2(ex, ey, x1, y1, w, w - 2) + C(x1, y1, 16, w=2.8, fill=FILL))


def b1(pid):
    pal = Pal(pid)
    s = [room(pid), bed2()]
    g = amma_base(pal, amma_ponytail(pal, -1))
    g.append(held_sithara(pal))
    g.append(tube2(-232, 330, -80, 106, 40, 36))
    g.append(amma_head(pal, eyes="closed", brows="normal", mouth="smile"))
    g.append(G(mug(), -18, 84, 0.9, flip=True))
    g.append(G(hand2(grip=True), -80, 106, 0.95, rot=-40))
    s.append(G("".join(g), AX, AY, AS))
    html = (caption(46, 46, 560, "One mouth: busy feeding.", 42)
            + sfx(AX + 214, AY + 420, "glug glug", 32, rot=-8, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


HEADT = 'translate(22 58) rotate(16) scale(0.94 1.1)'


def head_pt(x, y):
    """Amma head-local -> Amma-local for HEADT."""
    x, y = x * 0.94, y * 1.1
    r = math.radians(16)
    return 22 + x * math.cos(r) - y * math.sin(r), 58 + x * math.sin(r) + y * math.cos(r)


def b2(pid):
    pal = Pal(pid)
    s = [room(pid), bed2()]
    # ponytail yanked sideways
    tx, ty = head_pt(66, -74)
    hx, hy = 156, 196
    tail_d = (f"M {tx-16:.0f} {ty-6:.0f} Q 196 30 {hx+12:.0f} {hy-14:.0f} L {hx-8:.0f} {hy-10:.0f} "
              f"Q 166 50 {tx+10:.0f} {ty+14:.0f} Z")
    tail = (SK(tail_d, 2.8, HAIR)
            + "".join(P(f"M {tx+k*5:.0f} {ty+4:.0f} Q {184+k*4} 40 {hx+k*3:.0f} {hy-16:.0f}", 1.3, stroke="#8d887f")
                      for k in (-1, 0, 1))
            + G(E(0, 0, 13, 9, 2.4, LIGHT), tx, ty, 1, rot=40))
    g = amma_base(pal, "")
    g.append(tail)
    g.append(held_sithara(pal))
    # tea arm jolted away to the left; a little slosh flies out to the left, away from the baby
    g.append(tube2(-232, 330, -150, 170, 40, 36))
    head = (anu_head(pal, eyes="squeeze", brows="worried", mouth="grimace", earrings=False)
            + P("M -20 -84 C -50 -80 -70 -60 -80 -30", 1.4, stroke="#8d887f")
            + P("M 20 -84 C 50 -80 70 -60 80 -30", 1.4, stroke="#8d887f")
            + C(-84, 38, 9, w=2.2)
            + SK("M 76 22 C 86 36 90 48 90 58 C 84 62 78 60 77 54 C 75 44 74 34 72 24 Z", 2.2, FILL, ghost=False)
            + E(90, 70, 9, 13, 2.4))
    g.append(f'<g transform="{HEADT}">{head}</g>')
    g.append(G(mug(), -118, 154, 0.9, rot=-38, flip=True))
    g.append(G(hand2(grip=True), -150, 170, 0.95, rot=-70))
    for (x, y, r) in [(-180, 96, 9), (-206, 124, 7), (-198, 72, 6)]:
        g.append(SK(f"M {x} {y-r*1.4} Q {x+r} {y} {x} {y+r} Q {x-r} {y} {x} {y-r*1.4} Z", 2, LIGHT, ghost=False))
    g.append(P("M -144 108 Q -162 86 -188 82", 2.4, op=0.8))
    # Sithara's two busy hands: earring and ponytail
    ex, ey = head_pt(90, 74)
    g.append(s_arm(-2, 254, ex, ey, 26, 22, 15))
    g.append(s_arm(18, 268, hx, hy, 26, 22, 15))
    for (x0, y0, x1, y1) in [(hx + 24, hy - 20, hx + 46, hy - 30), (hx + 26, hy + 6, hx + 48, hy + 10),
                             (ex + 22, ey - 6, ex + 40, ey - 12)]:
        g.append(P(f"M {x0:.0f} {y0:.0f} L {x1:.0f} {y1:.0f}", 2.4))
    g.append(sweat(-64, -40, 1.0))
    s.append(G("".join(g), AX, AY, AS))
    # the balcony monkey copies her: tugging its own ear
    front = m_arm(52, 96, 100, 14) + P("M 124 -6 L 144 -14 M 126 20 L 148 24", 2.2)
    mk, (MX, MY, MS) = sill_monkey(pal, 0.55, "grin", (-6, 2), arms=m_arm(-50, 90, -70, 160), head_rot=14,
                                   front=front)
    s.append(mk)
    html = (caption(46, 46, 600, "Two hands: looking for a job.", 42)
            + sfx(560, 150, "ooh ooh<br>aah aah!", 40, rot=-8, weight=700)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", b1), ("2", b2)]
