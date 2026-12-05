"""Nobody told me: her nails grow faster than I can cut them (Anusha's idea, 2026-12-05).
Monday nail No. 1 / Wednesday nail No. 10, DONE / Thursday: nail No. 1 is back, and already used."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import sith_floor

SCRATCH = "#b0aba1"


# ------------------------------------------------------------------ props
def clippers(s=1.0, rot=0):
    """Tiny baby nail clippers, pointing +x."""
    g = (SK("M -34 -7 L 30 -9 Q 42 -8 42 0 Q 42 8 30 9 L -34 7 Q -42 0 -34 -7 Z", 2.4, "#e4e6e8")
         + SK("M -30 -10 L 26 -28 Q 36 -30 36 -22 L -24 -6 Z", 2.4, "#f4f5f6")
         + C(-26, 0, 5, w=1.6, fill=MID)
         + P("M 30 -2 L 42 0", 1.6))
    return G(g, 0, 0, s, rot=rot)


def room(pid, wx=620, plant_on=True):
    return (floor(860) + window(pid, wx, 150, wx + 240, 380, "clear", curtains=True)
            + (plant(950, 860, 0.7) if plant_on else ""))


def bust_reach(pal, b, reach_sx=1):
    """amma_bust, but the arm on side reach_sx is left off (drawn separately, reaching out)."""
    from cast import _heart
    out = []
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    body = (f"M -32 132 C -100 138 -152 156 -164 236 L -170 {b} L 170 {b} L 164 236 "
            "C 152 156 100 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(body, 3, FILL))
    for sx in (-1, 1):
        if sx == reach_sx:
            out.append(P(f"M {sx*120} 168 C {sx*126} 220 {sx*124} 262 {sx*122} 304", 1.8, op=0.8))
            out.append(P(f"M {sx*122} 304 L {sx*168} 298", 2.4))
            continue
        out.append(SK(f"M {sx*168} 300 L {sx*170} {b} L {sx*124} {b} L {sx*122} 304 Z", 2.6, FILL))
        out.append(P(f"M {sx*120} 168 C {sx*126} 220 {sx*124} 262 {sx*122} 304", 1.8, op=0.8))
        out.append(P(f"M {sx*122} 304 L {sx*168} 298", 2.4))
    out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
    out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
    out.append(SK(_heart(48, 236, 16), 2.2, LIGHT, ghost=False))
    return "".join(out)


def zoom(cx, cy, r, tx, ty):
    """Magnifier inset at (cx, cy): one fingertip with a sharp little nail; pointer line to (tx, ty)."""
    out = [P(f"M {tx} {ty} L {cx + r*0.72:.0f} {cy - r*0.3:.0f}", 2, op=0.7)]
    out.append(C(cx, cy, r, w=3.2, fill="#ffffff", ghost=True))
    cid = "zoomclip"
    out.append(f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r-3}"></circle></clipPath>')
    fw = 30
    fing = (f"M {cx-fw} {cy+r+10} L {cx-fw} {cy-26} Q {cx-fw} {cy-62} {cx} {cy-62} "
            f"Q {cx+fw} {cy-62} {cx+fw} {cy-26} L {cx+fw} {cy+r+10} Z")
    nail = (f"M {cx-22} {cy-6} Q {cx} {cy+4} {cx+22} {cy-6} L {cx+22} {cy-46} "
            f"Q {cx+20} {cy-70} {cx+6} {cy-84} L {cx-4} {cy-70} Q {cx-22} {cy-62} {cx-22} {cy-40} Z")
    inner = (SK(fing, 3, FILL) + SK(nail, 2.8, "#f6f2ea")
             + P(f"M {cx-12} {cy-14} L {cx-12} {cy-44}", 2, stroke="#ffffff")
             + P(f"M {cx-fw+6} {cy+30} Q {cx} {cy+38} {cx+fw-6} {cy+30}", 1.3, op=0.5))
    out.append(f'<g clip-path="url(#{cid})">{inner}</g>')
    out.append(sparkle(cx + 34, cy - 74, 13, 2.4) + sparkle(cx - 46, cy - 60, 9, 2))
    return "".join(out)


def scratches(x, y, s=1.0):
    out = []
    for k in range(3):
        out.append(P(f"M {x + k*11*s:.0f} {y + k*4*s:.0f} l {16*s:.0f} {26*s:.0f}", 3.2, stroke="#7d786f"))
    return "".join(out)


def motion_arc(cx, cy, r, a0, a1, w=2.4, op=0.8):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    return P(f"M {p0[0]:.0f} {p0[1]:.0f} A {r} {r} 0 {large} 1 {p1[0]:.0f} {p1[1]:.0f}", w, op=op)


# ------------------------------------------------------------------ panels
def n1(pid):
    pal = Pal(pid)
    s = [room(pid)]
    # Amma, kneeling behind on the left, reaching in with the clippers
    AX, AY, AS = 330, 500, 0.9
    b = (1075 - AY) / AS
    wx, wy = 600, 690                                   # her wrist, panel coords
    lwx, lwy = (wx - AX) / AS, (wy - AY) / AS
    g = (amma_ponytail(pal, -1) + tube2(146, 290, lwx, lwy, 42, 36) + bust_reach(pal, b, 1)
         + amma_head(pal, eyes="wide", brows="worried", mouth="grimace", gaze=(9, 6)) + messy())
    s.append(G(g, AX, AY, AS))
    s.append(G(hand2(grip=True), wx, wy, AS, rot=-28))
    s.append(G(clippers(1.6, rot=-28), wx + 40, wy - 26, 1.0))
    s.append(sweat(AX - 110, AY - 90, 1.2) + sweat(AX + 112, AY - 70, 1.0))
    # Sithara, wriggling on the floor: arms and legs everywhere
    SX, SS = 790, 0.82
    SY = 905 - 286 * SS
    ghost_arms = (s_arm(-78, 104, -150, 40) + s_arm(78, 104, 160, 30))
    arms = s_arm(-78, 104, -170, -60) + s_arm(78, 104, 176, -40)
    s.append(G(ghost_arms, SX, SY, SS, op=0.3))
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="squeeze", brows="determined", mouth="wail"), arms=arms))
    for (cx, cy, r, a0, a1) in [(SX - 150, SY + 10, 90, 160, 250), (SX + 150, SY + 20, 90, -70, 20),
                                 (SX - 160, SY + 30, 120, 170, 240), (SX + 160, SY + 30, 120, -60, 10)]:
        s.append(motion_arc(cx, cy, r, a0, a1))
    for (x0, y0, x1, y1) in [(SX - 60, SY - 120, SX - 90, SY - 150), (SX + 60, SY - 120, SX + 90, SY - 150),
                             (SX, SY - 140, SX, SY - 176)]:
        s.append(P(f"M {x0} {y0} L {x1} {y1}", 2.6))
    html = (caption(46, 46, 640, "Nobody told me her nails grow faster than I can cut them.", 40)
            + sfx(505, 372, "wriggle<br>wriggle!", 46, rot=-8, weight=400)
            + caption(46, 206, 360, "Monday: nail No. 1", 36)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def n2(pid):
    pal = Pal(pid)
    s = [room(pid, wx=760, plant_on=False)]
    AX, AY, AS = 400, 360, 0.82
    b = (1075 - AY) / AS
    up = tube2(150, 230, 250, 150, 44, 40) + arm_up_hand(250, 150, 236, -60, 1, 1.0, grip=True)
    g = (amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + up + amma_body(pal, b)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
         + amma_head(pal, eyes="closed", brows="raised", mouth="smile") + messy())
    s.append(G(g, AX, AY, AS))
    cx, cy = AX + 236 * AS, AY - 60 * AS - 70                # clippers above her fist
    s.append(G(clippers(2.0, rot=-35), cx + 6, cy + 10, 1.0))
    for (x, y, r) in [(cx - 70, cy - 40, 16), (cx + 70, cy - 20, 18), (cx - 40, cy + 70, 10), (cx + 60, cy + 70, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(sweat(AX - 100, AY - 80, 1.2) + sweat(AX - 70, AY - 30, 0.9) + sweat(AX + 96, AY - 64, 1.0))
    # Sithara on the floor, entirely unimpressed
    SX, SS = 860, 0.7
    SY = 905 - 286 * SS
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="open", brows="normal", mouth="flat", gaze=(-9, -4)),
                        arms=s_arm(-78, 104, -96, 190) + s_arm(78, 104, 96, 190)))
    html = (caption(46, 46, 600, "Wednesday: nail No. 10. DONE.", 42)
            + sfx(70, 430, "*pant*<br>*pant*", 40, rot=-6, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def n3(pid):
    pal = Pal(pid)
    s = [room(pid)]
    AX, AY, AS = 320, 470, 1.0
    b = (1075 - AY) / AS
    g = (amma_ponytail(pal, -1) + amma_bust(pal, b)
         + amma_head(pal, eyes="tired", brows="normal", mouth="flat", gaze=(0, 0)) + scratches(30, 14, 1.5))
    s.append(G(g, AX, AY, AS))
    # Sithara, one hand up, showing off the nail
    SX, SS = 770, 0.9
    SY = 940 - 286 * SS
    hx, hy = 150, -110
    arms = s_arm(-78, 104, -96, 190) + s_arm(78, 104, hx, hy)
    nail = P(f"M {hx-6} {hy-18} Q {hx+4} {hy-38} {hx+16} {hy-30}", 3.4) + P(f"M {hx-6} {hy-18} Q {hx+6} {hy-26} {hx+16} {hy-30}", 1.6)
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="proud", brows="raised", mouth="smug"), arms=arms + nail))
    nx, ny = SX + (hx + 6) * SS, SY + (hy - 30) * SS
    zx, zy, zr = 560, 420, 90
    s.append(zoom(zx, zy, zr, nx - 8, ny + 6))
    html = (caption(46, 46, 620, "Thursday: nail No. 1 is back. She’s already used it.", 40)
            + label(zx, zy + zr + 36, "nail No. 1", 36, font=FONT_D)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", n1), ("2", n2), ("3", n3)]
