"""Little monkey (1/3). Anusha's idea, Dec 2026: breastfeeding a toddler = feeding a little monkey.
GUARDRAIL: Amma's T-shirt always covers her. Feeding is shown only as Sithara's head tucked under the T-shirt
(a T-shirt-coloured lump with the hem edge across her neck). Nothing of Amma's chest is drawn. No feeding advice.
Shared helpers (room, window, sill monkey, lump) are imported by monkey2.py and monkey3.py."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart, DENIM
from stretchy import amma_legs, amma_torso, upper_arm, baby_foot, bed_back, WALL, TEE
from gas import pillow


# ------------------------------------------------------------------ room
WX0, WY0, WX1, WY1 = 810, 100, 990, 330      # the window the balcony monkey sits in
SILL = WY1 + 16


def mwindow(pid, x0=WX0, y0=WY0, x1=WX1, y1=WY1, night_sky=False):
    """Open window (no glass), sill in front: the balcony monkey sits on the sill."""
    cid = f"{pid}-mw"
    w, h = x1 - x0, y1 - y0
    s = [SK(f"M {x0-16} {y0-16} L {x1+16} {y0-16} L {x1+16} {y1+16} L {x0-16} {y1+16} Z", 3, FILL)]
    s.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"></rect></clipPath>')
    sky = "#6a6c78" if night_sky else "#f6f2ea"
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6, sky, ghost=False))
    inner = []
    if night_sky:
        mx, my = x0 + w * 0.28, y0 + h * 0.24
        inner.append(C(mx, my, 26, w=2.4, fill="#f6f2ea"))
        inner.append(C(mx + 13, my - 8, 23, w=0, fill=sky, stroke="none"))
        for (sx, sy) in [(0.72, 0.18), (0.86, 0.42), (0.12, 0.62), (0.6, 0.5)]:
            inner.append(sparkle(x0 + w * sx, y0 + h * sy, 7, 1.6))
    else:
        inner.append(cloud(x0 + w * 0.3, y0 + h * 0.22, 0.5))
        canopy = (f"M {x1-80} {y1+10} C {x1-110} {y1-40} {x1-80} {y1-90} {x1-40} {y1-96} "
                  f"C {x1-30} {y1-140} {x1+20} {y1-150} {x1+40} {y1-120} L {x1+40} {y1+10} Z")
        inner.append(SK(canopy, 2.6, LIGHT))
        inner.append(P(f"M {x1-30} {y1-20} Q {x1-10} {y1-60} {x1+10} {y1-70}", 2, op=0.6))
    s.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
    s.append(SK(f"M {x0-30} {y1+16} L {x1+30} {y1+16} L {x1+26} {y1+34} L {x0-26} {y1+34} Z", 2.8, FILL))
    return "".join(s)


def room(pid, night_sky=False):
    return FILLONLY("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", WALL) + mwindow(pid, night_sky=night_sky)


def sill_monkey(pal, MS=0.55, expr="grin", gaze=(-6, 2), arms="", head_rot=0, front=""):
    """The balcony monkey sitting on the window sill. Returns (svg, (MX, MY, MS))."""
    MX = (WX0 + WX1) / 2
    MY = SILL - 268 * MS
    return G(monkey(pal, expr, gaze, arms=arms, head_rot=head_rot) + front, MX, MY, MS), (MX, MY, MS)


def scorecard(cx, cy, w=120, h=100, rot=0):
    d = f"M {-w/2} {-h/2} L {w/2} {-h/2} L {w/2} {h/2} L {-w/2} {h/2} Z"
    return G(SK(d, 3, "#ffffff") + P(f"M {-w/2+10} {h/2-10} L {w/2-10} {h/2-10}", 1.2, op=0.4), cx, cy, 1.0, rot=rot)


# ------------------------------------------------------------------ the T-shirt over her head
def lump(d, hem, folds=()):
    """d: closed outline of the T-shirt pulled over Sithara's head. hem: the hem edge across her neck."""
    out = [SK(d, 3, FILL)]
    out.append(P(hem, 3.2))
    for f in folds:
        out.append(P(f, 1.5, op=0.55))
    return "".join(out)


def foot(x, y, rot=0, s=0.82):
    return G(baby_foot(0, 0, 0), x, y, s, rot=rot)


# ------------------------------------------------------------------ big bed
def bed2(hb_top=420, top=650, front=900, base=990):
    s = [SK(f"M 70 {top+60} L 70 {hb_top} Q 70 {hb_top-30} 104 {hb_top-30} L 976 {hb_top-30} "
            f"Q 1010 {hb_top-30} 1010 {hb_top} L 1010 {top+60} Z", 3, MID)]
    s.append(P(f"M 110 {hb_top+14} L 970 {hb_top+14}", 1.4, op=0.5))
    s.append(SK(f"M 60 {top} L 1020 {top} L 1044 {front} L 36 {front} Z", 3, "#f3f0e8"))
    for k in (0.35, 0.7):
        y = top + (front - top) * k
        s.append(P(f"M {60 - (y-top)*0.1:.0f} {y:.0f} Q 540 {y-10:.0f} {1020 + (y-top)*0.1:.0f} {y:.0f}", 1.2, op=0.3))
    s.append(SK(f"M 36 {front} L 1044 {front} L 1044 {base} L 36 {base} Z", 3, LIGHT))
    s.append(SK(f"M 30 {base} L 1050 {base} L 1050 1060 L 30 1060 Z", 3, "#ece7da"))
    s.append(pillow(230, top - 18, 150, 44) + pillow(830, top - 18, 150, 44))
    return "".join(s)


def sleeve_d(sx):
    return (f"M {sx*40} 136 C {sx*110} 136 {sx*170} 160 {sx*188} 220 L {sx*198} 304 "
            f"L {sx*112} 312 C {sx*114} 260 {sx*118} 210 {sx*110} 160 Z")


def tee_shade(pal, op=0.6):
    """Light pencil shading on Amma's T-shirt so the baby's white onesie reads in front of it."""
    return G(FILLONLY(TEE, pal.fine) + FILLONLY(sleeve_d(-1), pal.fine) + FILLONLY(sleeve_d(1), pal.fine), op=op)


def tee_lump(fill_d, strokes, folds=(), pal=None, shade=None):
    out = [FILLONLY(fill_d, FILL)]
    if pal:
        out.append(G(FILLONLY(fill_d, pal.fine), op=0.6))
    if shade and pal:
        out.append(FILLONLY(shade, pal.fine))
    for d in strokes:
        out.append(SK(d, 3))
    for f in folds:
        out.append(P(f, 1.5, op=0.55))
    return "".join(out)


# ------------------------------------------------------------------ Sithara from behind (her face is towards Amma)
def sith_back_body(pal):
    """Onesie from behind, head (drawn separately) at 0,0; legs drawn separately from the hips (+-44, 240)."""
    d = ("M -62 84 C -92 110 -104 190 -94 240 C -92 266 -60 280 -30 274 L 30 274 "
         "C 60 280 92 266 94 240 C 104 190 92 110 62 84 C 30 96 -30 96 -62 84 Z")
    out = [SK(d, 3.2, FILL)]
    out.append(P("M -38 90 Q 0 102 38 90", 2))
    out.append(P("M -62 226 Q -30 256 0 240 Q 30 256 62 226", 1.8, op=0.75))
    out.append(P("M 0 240 L 0 272", 1.6, op=0.7))
    out.append(P("M -50 140 Q -30 180 -40 220 M 50 140 Q 30 180 40 220", 1.3, op=0.45))
    return "".join(out)


def sole(x, y, rot=0, s=1.0):
    """A chubby little foot seen from the sole, toes at local -y."""
    g = (SK("M -22 -18 C -24 -48 24 -48 22 -18 C 22 10 16 34 0 36 C -16 34 -22 10 -22 -18 Z", 2.8, FILL)
         + "".join(C(-16 + k * 8, -46 + abs(k - 2) * 3, 6 - abs(k - 1.5) * 0.6, w=1.8, fill=FILL) for k in range(5))
         + P("M -8 6 Q 0 12 8 6", 1.3, op=0.5))
    return G(g, x, y, s, rot=rot)


def bleg(x0, y0, x1, y1, w0=46, w1=40):
    return tube2(x0, y0, x1, y1, w0, w1) + P(f"M {x0 + (x1-x0)*0.55:.0f} {y0 + (y1-y0)*0.55 - 6:.0f} q 6 6 12 4", 1.3, op=0.5)


def back_head(pal, tuft=True):
    """Back of Sithara's head (her face is turned to Amma). Top-knot sprout optional."""
    out = [SK("M -94 -14 C -124 -18 -126 32 -92 28", 3, FILL), SK("M 94 -14 C 124 -18 126 32 92 28", 3, FILL)]
    if tuft:
        out.append(SK("M -6 -92 C -24 -122 -52 -140 -58 -118 C -44 -128 -24 -126 -10 -108 "
                      "C -14 -140 4 -168 24 -160 C 10 -150 6 -132 6 -108 "
                      "C 18 -132 46 -142 58 -124 C 40 -124 22 -112 10 -92 Z", 2.6, HAIR))
    out.append(SK("M 0 -96 C 62 -96 102 -56 102 2 C 102 62 60 96 0 96 C -60 96 -102 62 -102 2 "
                  "C -102 -56 -62 -96 0 -96 Z", 3.4, FILL))
    out.append(FILLONLY("M -86 -40 C -60 -94 60 -94 86 -40 C 70 10 -70 10 -86 -40 Z", pal.fine))
    if tuft:
        out.append(E(0, -95, 15, 7, 2.6, "#7a756d"))
    for (x0, y0, x1, y1) in [(-40, -60, -20, -30), (0, -70, 2, -36), (40, -60, 22, -30)]:
        out.append(P(f"M {x0} {y0} Q {(x0+x1)/2-4} {(y0+y1)/2} {x1} {y1}", 1.6, op=0.7))
    out.append(P("M -30 80 Q 0 90 30 80", 1.4, op=0.5))
    return "".join(out)


def knee_leg(hx, hy, kx, ky, ax, ay, w=(54, 48, 40)):
    """Chubby bent leg: hip -> knee -> ankle."""
    return (tube2(hx, hy, kx, ky, w[0], w[1]) + C(kx, ky, w[1] / 2 - 1, w=0, fill=FILL, stroke="none")
            + tube2(kx, ky, ax, ay, w[1], w[2])
            + P(f"M {kx-10:.0f} {ky+4:.0f} q 8 8 18 4", 1.4, op=0.6))


def upside_body(cx):
    """Sithara's onesie from behind, upside down: neck at the bottom (y~366), round bum at the top (y~170)."""
    d = (f"M {cx-42} 366 C {cx-74} 360 {cx-86} 340 {cx-82} 318 C {cx-84} 284 {cx-80} 258 {cx-88} 232 "
         f"C {cx-100} 190 {cx-66} 162 {cx-28} 172 Q {cx} 184 {cx+28} 172 "
         f"C {cx+66} 162 {cx+100} 190 {cx+88} 232 C {cx+80} 258 {cx+84} 284 {cx+82} 318 "
         f"C {cx+86} 340 {cx+74} 360 {cx+42} 366 Z")
    out = [SK(d, 3.2, FILL)]
    out.append(P(f"M {cx} 182 Q {cx-3} 204 {cx} 226", 1.8, op=0.8))
    out.append(P(f"M {cx-84} 226 Q {cx-40} 250 {cx} 236 Q {cx+40} 250 {cx+84} 226", 1.6, op=0.6))
    out.append(P(f"M {cx-38} 360 Q {cx} 348 {cx+38} 360", 2))
    return "".join(out)


# ------------------------------------------------------------------ panels
AX, AY, AS = 440, 322, 1.0
HEM = "M -146 452 Q -72 470 0 462 Q 72 470 146 452"


def lying_body(nx, cy):
    """Sithara's onesie from behind, lying on her side: neck at x=nx (left), round bum on the right."""
    d = (f"M {nx} {cy-44} C {nx+10} {cy-70} {nx+30} {cy-76} {nx+52} {cy-74} C {nx+90} {cy-76} {nx+118} {cy-72} "
         f"{nx+140} {cy-80} C {nx+182} {cy-92} {nx+206} {cy-60} {nx+198} {cy-26} Q {nx+188} {cy} {nx+198} {cy+26} "
         f"C {nx+206} {cy+60} {nx+182} {cy+92} {nx+140} {cy+80} C {nx+118} {cy+72} {nx+90} {cy+76} {nx+52} {cy+74} "
         f"C {nx+30} {cy+76} {nx+10} {cy+70} {nx} {cy+44} Z")
    out = [SK(d, 3.2, FILL)]
    out.append(P(f"M {nx+194} {cy} Q {nx+172} {cy-2} {nx+152} {cy}", 1.8, op=0.8))
    out.append(P(f"M {nx+142} {cy-78} Q {nx+128} {cy} {nx+142} {cy+78}", 1.5, op=0.55))
    out.append(P(f"M {nx+8} {cy-36} Q {nx+18} {cy} {nx+8} {cy+36}", 2))
    return "".join(out)


def sprout():
    """Sithara's top-knot sprout, base at the origin, pointing up (-y)."""
    d = ("M -6 8 C -24 -22 -52 -40 -58 -18 C -44 -28 -24 -26 -10 -8 "
         "C -14 -40 4 -68 24 -60 C 10 -50 6 -32 6 -8 "
         "C 18 -32 46 -42 58 -24 C 40 -24 22 -12 10 8 Z")
    return SK(d, 2.6, HAIR) + E(0, 6, 15, 7, 2.6, "#7a756d")


def m1(pid):
    pal = Pal(pid)
    s = [room(pid), bed2()]
    g = [amma_ponytail(pal, 1), amma_legs(pal), upper_arm(-1, 430), upper_arm(1, 414), amma_torso(pal),
         SK(_heart(52, 236, 18), 2.2, LIGHT, ghost=False), amma_sleeve(pal, -1) + amma_sleeve(pal, 1), tee_shade(pal)]
    # her left forearm cradles Sithara's head from underneath (behind her)
    g.append(tube2(-176, 434, 10, 528, 40, 36))
    # Sithara lying across the lap, back to us; her face goes up under the T-shirt hem
    g.append(knee_leg(146, 436, 206, 442, 226, 502, w=(48, 42, 36)) + sole(228, 524, 176, 0.85))
    g.append(knee_leg(144, 506, 190, 538, 240, 552, w=(48, 42, 36)) + sole(262, 552, 96, 0.85))
    g.append(G(lying_body(0, 0), -16, 470, 0.9))
    g.append(G(back_head(pal, tuft=True), -86, 452, 0.8, rot=-80))
    flap = "M -150 360 L 6 360 L 6 428 Q -40 452 -86 450 Q -126 448 -150 430 Z"
    g.append(FILLONLY(flap, FILL) + G(FILLONLY(flap, pal.fine), op=0.6))
    g.append(P("M -150 430 Q -126 448 -86 450 Q -40 452 6 428", 3.2)
             + P("M -146 422 Q -124 440 -86 442 Q -42 444 2 420", 1.3, op=0.55))
    for f in ("M -120 392 Q -112 414 -114 440", "M -60 388 Q -52 414 -56 444", "M -20 396 Q -12 412 -18 432"):
        g.append(P(f, 1.4, op=0.5))
    g.append(tube2(178, 418, 136, 456, 40, 36) + G(hand2(grip=False), 136, 456, 0.95, rot=150))
    g.append(amma_head(pal, eyes="closed", brows="normal", mouth="smile"))
    s.append(G("".join(g), AX, AY, AS))
    for (x, y, r) in [(AX + 128, AY - 84, 13), (AX + 160, AY - 122, 10)]:
        s.append(SK(_heart(x, y, r), 2, "#ffffff", ghost=False))
    html = (caption(46, 46, 720, "Nobody told me feeding a toddler means feeding a little monkey.", 40)
            + sfx(90, 690, "glug glug", 34, rot=-8, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


# Amma's deadpan face; her left cheek (viewer's right) squished up by a little foot
DEADPAN_SQUISH = G(
    FILLONLY("M 15 2 Q 33 -14 51 2 Q 33 12 15 2 Z", "#ffffff") + C(33, 4, 8, w=1, fill=INK)
    + FILLONLY("M 12 -16 L 54 -16 L 54 2 Q 33 -1 12 2 Z", FILL) + P("M 13 2 Q 33 -1 53 2", 3.8)
    + P("M -52 -4 Q -34 -10 -16 -4", 3.6) + P("M -50 4 Q -34 -2 -18 4", 2)
    + P("M 16 -26 L 54 -26", 3) + P("M -54 -38 Q -36 -42 -16 -34", 3)
    + P("M -2 66 Q 14 64 30 58", 3), flip=True)


def m2(pid):
    pal = Pal(pid)
    s = [room(pid), bed2()]
    HXA, HYA, HR = 0, 50, -8                     # Amma's head, slumped and pushed sideways by the foot
    g = [G(amma_ponytail(pal, 1), HXA, HYA, 1, rot=HR), amma_legs(pal)]
    for sx in (-1, 1):
        g.append(tube2(sx * 156, 280, sx * 236, 500, 42, 36))
        g.append(G(hand2(grip=True), sx * 240, 510, 0.95, rot=90, flip=sx > 0))
    g.append(amma_torso(pal) + SK(_heart(52, 236, 18), 2.2, LIGHT, ghost=False))
    g.append(amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + tee_shade(pal))
    # Sithara upside down, back to us: head under the T-shirt, bum up, legs in the air
    cx = 10
    g.append(knee_leg(cx - 62, 194, -116, 158, -140, 100) + sole(-146, 70, -8, 1.0))      # leg in the air
    g.append(G(back_head(pal, tuft=False), cx, 440, 0.85, rot=180))
    g.append(upside_body(cx))
    fill_d = ("M -96 452 C -90 444 -40 452 10 452 C 60 452 110 444 118 452 "
              "C 124 500 84 540 10 540 C -64 540 -104 500 -96 452 Z")
    g.append(tee_lump(fill_d, ["M -146 452 Q -116 462 -96 456 C -104 500 -64 540 10 540 C 84 540 124 500 116 456 "
                               "Q 136 462 146 452",
                               "M -96 456 C -90 448 -40 452 10 452 C 60 452 110 448 116 456"],
                      folds=("M -80 480 Q -70 506 -50 522", "M 100 480 Q 90 506 70 522", "M -20 530 Q 10 536 40 530",
                             "M -60 454 L -56 468", "M 76 454 L 72 468"),
                      pal=pal, shade="M -96 456 C -104 500 -64 540 10 540 C 84 540 124 500 116 456 "
                                     "C 100 520 -80 524 -96 456 Z"))
    g.append(P("M -90 466 C -80 460 -40 462 10 462 C 60 462 100 460 110 466", 1.3, op=0.6))
    g.append(s_arm(-66, 334, -114, 392, 32, 28, 16) + s_arm(86, 334, 134, 392, 32, 28, 16))
    g.append(G(amma_head(pal, eyes="none", brows="none", mouth="none") + DEADPAN_SQUISH, HXA, HYA, 1, rot=HR))
    # the other leg: foot pressed flat on Amma's cheek
    g.append(knee_leg(cx + 62, 194, 128, 170, 100, 128) + sole(76, 116, -64, 1.0))
    for (x0, y0, x1, y1) in [(24, 84, 10, 74), (30, 130, 14, 140), (50, 62, 44, 48)]:
        g.append(P(f"M {x0} {y0} L {x1} {y1}", 2.4))
    s.append(G("".join(g), AX, AY, AS))
    # the balcony monkey, scorecard up
    arms = m_arm(50, 90, 136, -50) + scorecard(150, -126, 120, 100, rot=6) + m_arm(-50, 90, -96, 150)
    mk, (MX, MY, MS) = sill_monkey(pal, 0.55, "grin", (-6, 2), arms=arms)
    s.append(mk)
    html = (caption(46, 46, 380, "Two minutes later:", 40)
            + label(MX + 150 * MS, MY - 126 * MS, "10", 44)
            + sfx(560, 118, "ooh ooh<br>aah aah!", 40, rot=-8, weight=700)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", m1), ("2", m2)]
