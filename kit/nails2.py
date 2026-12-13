"""Anusha's redo (2026-12-13): "No one tells that nails grow faster than they are cut."
Morning: cut everything. / Evening: it's back. (Exaggerated on purpose: her call.)"""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import sith_floor
from nails import clippers, room


def zoom_long(cx, cy, r, tx, ty):
    """Magnifier inset: one fingertip with a LONG curved nail; pointer line to (tx, ty)."""
    out = [P(f"M {tx} {ty} L {cx + r*0.72:.0f} {cy + r*0.3:.0f}", 2, op=0.7)]
    out.append(C(cx, cy, r, w=3.2, fill="#ffffff", ghost=True))
    cid = "zoomlong"
    out.append(f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r-3}"></circle></clipPath>')
    fw = 26
    fing = (f"M {cx-fw-20} {cy+r+10} L {cx-fw-20} {cy+30} Q {cx-fw-20} {cy-4} {cx-20} {cy-4} "
            f"Q {cx+fw-20} {cy-4} {cx+fw-20} {cy+30} L {cx+fw-20} {cy+r+10} Z")
    nail = (f"M {cx-38} {cy+40} L {cx-38} {cy+10} Q {cx-36} {cy-50} {cx+10} {cy-74} "
            f"Q {cx+40} {cy-84} {cx+46} {cy-66} Q {cx+20} {cy-58} {cx+4} {cy-40} "
            f"Q {cx-6} {cy-20} {cx-2} {cy+10} L {cx-2} {cy+40} Q {cx-20} {cy+46} {cx-38} {cy+40} Z")
    inner = (SK(fing, 3, FILL) + SK(nail, 2.8, "#f6f2ea")
             + P(f"M {cx-28} {cy+20} Q {cx-26} {cy-30} {cx+4} {cy-56}", 2, stroke="#ffffff"))
    out.append(f'<g clip-path="url(#{cid})">{inner}</g>')
    out.append(sparkle(cx + r - 6, cy - r + 10, 13, 2.4) + sparkle(cx - r + 8, cy - r + 24, 9, 2))
    return "".join(out)


def sun(x, y, r=30):
    out = [C(x, y, r, w=2.6, fill="#fbf3dc")]
    for k in range(8):
        import math
        a = math.radians(k * 45)
        out.append(P(f"M {x + (r+10)*math.cos(a):.0f} {y + (r+10)*math.sin(a):.0f} "
                     f"L {x + (r+24)*math.cos(a):.0f} {y + (r+24)*math.sin(a):.0f}", 2.2))
    return "".join(out)


def nails_on(hx, hy, n=4, ln=52):
    """Long, curved nails fanning out from a mitten hand at (hx, hy) (Sithara-local coords)."""
    out = []
    for k in range(n):
        dx = -15 + k * 10
        out.append(P(f"M {hx+dx} {hy-16} Q {hx+dx-4} {hy-16-ln} {hx+dx+12} {hy-18-ln*1.15:.0f}", 3.6))
    return "".join(out)


def m1(pid):
    pal = Pal(pid)
    s = [room(pid, wx=760, plant_on=False), sun(950, 200, 26)]
    AX, AY, AS = 400, 450, 0.82
    b = (1075 - AY) / AS
    up = tube2(150, 230, 250, 150, 44, 40) + arm_up_hand(250, 150, 236, -60, 1, 1.0, grip=True)
    g = (amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + up + amma_body(pal, b)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
         + amma_head(pal, eyes="closed", brows="raised", mouth="smile"))
    s.append(G(g, AX, AY, AS))
    cx, cy = AX + 236 * AS, AY - 60 * AS - 70
    s.append(G(clippers(2.0, rot=-35), cx + 6, cy + 10, 1.0))
    for (x, y, r) in [(cx - 70, cy - 40, 16), (cx + 70, cy - 20, 18), (cx - 40, cy + 70, 10), (cx + 60, cy + 70, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    # Sithara on the floor, neat short nails, content
    SX, SS = 860, 0.7
    SY = 905 - 286 * SS
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="open", brows="normal", mouth="smile", gaze=(-9, -4)),
                        arms=s_arm(-78, 104, -96, 190) + s_arm(78, 104, 96, 190)))
    html = (caption(46, 46, 640, "No one tells that nails grow faster than they are cut.", 40)
            + caption(46, 196, 420, "Morning: cut everything.", 38)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def m2(pid):
    pal = Pal(pid)
    s = [floor(860), night_window(pid, 640, 170, 880, 390)]
    AX, AY, AS = 300, 470, 1.0
    b = (1075 - AY) / AS
    g = (amma_ponytail(pal, -1) + amma_bust(pal, b)
         + amma_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(8, 4)))
    s.append(G(g, AX, AY, AS))
    s.append(sweat(AX + 100, AY - 96, 1.2))
    # Sithara, both hands up, long nails on show
    SX, SS = 780, 0.9
    SY = 940 - 286 * SS
    lhx, lhy, rhx, rhy = -150, -100, 150, -110
    arms = (s_arm(-78, 104, lhx, lhy) + s_arm(78, 104, rhx, rhy)
            + nails_on(lhx, lhy) + nails_on(rhx, rhy))
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="proud", brows="raised", mouth="smile"), arms=arms))
    nx, ny = SX + (rhx + 10) * SS, SY + (rhy - 50) * SS
    zx, zy, zr = 540, 360, 100
    s.append(zoom_long(zx, zy, zr, nx - 8, ny + 6))
    s.append(night(0.10))
    html = (caption(46, 46, 420, "Evening: it’s back.", 42)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", m1), ("2", m2)]
