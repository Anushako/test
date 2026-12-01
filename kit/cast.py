"""Amma and Nanna in their casual looks: T-shirts, jeans, Amma's ponytail."""
from lib import *

NTEE = "#8f8a81"      # Nanna's T-shirt (dark grey ringer tee)
DENIM = "#c4bfb4"     # jeans


# ------------------------------------------------------------------ AMMA
def amma_ponytail(pal, sx=1):
    """Ponytail peeking out behind the head (front view), swinging to side sx."""
    def m(d):  # mirror an x-positive path
        out = []
        for tok in d.split():
            out.append(tok)
        return d
    tail = ("M {a} -84 C {b} -104 {c} -66 {d} -4 C {e} 40 {f} 70 {g} 104 "
            "C {h} 84 {i} 44 {j} 2 C {k} -30 {l} -52 {n} -60 Z").format(
        a=50*sx, b=114*sx, c=156*sx, d=146*sx, e=140*sx, f=124*sx, g=134*sx,
        h=104*sx, i=96*sx, j=102*sx, k=104*sx, l=86*sx, n=62*sx)
    out = [SK(tail, 2.8, HAIR)]
    for k in range(3):
        out.append(P(f"M {(74+k*14)*sx} -74 C {(128+k*6)*sx} -60 {(124+k*4)*sx} 10 {(112+k*6)*sx} {60+k*10}",
                     1.4, stroke="#8d887f"))
    out.append(E(66 * sx, -74, 13, 9, 2.4, LIGHT))   # scrunchie
    return "".join(out)


def amma_head(pal, **kw):
    kw.setdefault("earrings", False)
    out = [anu_head(pal, **kw)]
    # pulled-back strands
    out.append(P("M -20 -84 C -50 -80 -70 -60 -80 -30", 1.4, stroke="#8d887f"))
    out.append(P("M 20 -84 C 50 -80 70 -60 80 -30", 1.4, stroke="#8d887f"))
    # small hoops
    for sx in (-1, 1):
        out.append(C(84 * sx, 38, 9, w=2.2))
    return "".join(out)


def amma_back_head(pal):
    out = []
    for sx in (-1, 1):
        out.append(SK(f"M {84*sx} -8 C {106*sx} -12 {106*sx} 26 {84*sx} 24", 2.6, FILL))
        out.append(C(92 * sx, 38, 9, w=2.2))
    cap = ("M -88 -30 C -100 -126 100 -126 88 -30 C 92 26 72 74 40 92 "
           "L -40 92 C -72 74 -92 26 -88 -30 Z")
    out.append(SK(cap, 3, HAIR))
    for (x, y) in [(-40, -88), (-14, -94), (14, -94), (40, -88), (-64, -64), (64, -64)]:
        out.append(P(f"M {x} {y} C {x*0.7} {y*0.7} {x*0.3} -40 {x*0.08} -28", 1.4, stroke="#8d887f"))
    for (x, y) in [(-62, 56), (-30, 78), (30, 78), (62, 56)]:
        out.append(P(f"M {x} {y} C {x*0.7} {y*0.5} {x*0.3} 0 {x*0.08} -20", 1.4, stroke="#8d887f"))
    tail = "M -18 -20 C -34 40 -26 110 -6 176 C 8 150 26 100 20 40 C 18 10 14 -8 18 -20 Z"
    out.append(SK(tail, 2.8, HAIR))
    out.append(P("M -4 0 C -10 60 -6 120 -2 160 M 8 0 C 10 60 6 110 2 150", 1.3, stroke="#8d887f"))
    out.append(E(0, -24, 22, 12, 2.6, LIGHT))
    return "".join(out)


def _heart(x, y, r):
    return (f"M {x} {y+r*0.9} C {x-r*1.4} {y} {x-r} {y-r} {x} {y-r*0.35} "
            f"C {x+r} {y-r} {x+r*1.4} {y} {x} {y+r*0.9} Z")


def amma_bust(pal, b=330, back=False):
    """Loose drop-shoulder T-shirt, cropped (car panels)."""
    out = []
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    body = (f"M -32 132 C -100 138 -152 156 -164 236 L -170 {b} L 170 {b} L 164 236 "
            "C 152 156 100 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(body, 3, FILL))
    for sx in (-1, 1):
        # skin below the sleeve hem
        out.append(SK(f"M {sx*168} 300 L {sx*170} {b} L {sx*124} {b} L {sx*122} 304 Z", 2.6, FILL))
        out.append(P(f"M {sx*120} 168 C {sx*126} 220 {sx*124} 262 {sx*122} 304", 1.8, op=0.8))
        out.append(P(f"M {sx*122} 304 L {sx*168} 298", 2.4))
        out.append(P(f"M {sx*140} 250 Q {sx*150} 262 {sx*148} 278", 1.3, op=0.6))
    if not back:
        out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
        out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
        out.append(SK(_heart(48, 236, 16), 2.2, LIGHT, ghost=False))
    else:
        out.append(P("M -36 134 C -26 150 26 150 36 134", 2.2))
    return "".join(out)


def amma_body(pal, b=640):
    """Standing: loose tee over jeans. Sleeves come from amma_sleeve."""
    out = []
    jeans = (f"M -122 400 C -124 520 -126 {b-60} -128 {b} L -8 {b} L 0 540 L 8 {b} "
             f"L 128 {b} C 126 {b-60} 124 520 122 400 Z")
    out.append(SK(jeans, 3, DENIM))
    out.append(FILLONLY(jeans, pal.fine))
    out.append(P("M 0 452 L 0 540", 2))
    out.append(P("M -6 452 C -8 500 6 518 18 512", 1.5, op=0.8))
    out.append(P(f"M -112 470 C -116 {b-80} -118 {b-40} -120 {b} M 112 470 C 116 {b-80} 118 {b-40} 120 {b}",
                 1.3, op=0.7))
    out.append(P("M -112 456 Q -82 470 -66 446 M 112 456 Q 82 470 66 446", 1.8))
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    tee = ("M -32 132 C -82 138 -112 150 -126 178 C -134 270 -138 370 -146 452 "
           "Q -72 470 0 462 Q 72 470 146 452 C 138 370 134 270 126 178 "
           "C 112 150 82 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(tee, 3, FILL))
    out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
    out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
    out.append(P("M -60 300 Q -40 330 -50 380 M 60 330 Q 46 370 56 420", 1.3, op=0.55))
    out.append(SK(_heart(52, 240, 18), 2.2, LIGHT, ghost=False))
    return "".join(out)


def amma_sleeve(pal, sx):
    d = (f"M {sx*40} 136 C {sx*110} 136 {sx*170} 160 {sx*188} 220 L {sx*198} 304 "
         f"L {sx*112} 312 C {sx*114} 260 {sx*118} 210 {sx*110} 160 Z")
    return SK(d, 3, FILL) + P(f"M {sx*114} 300 L {sx*197} 293", 1.4, op=0.7)


def amma_arm_down(pal, sx):
    """Bare arm hanging from the sleeve; draw BEFORE amma_body, sleeve after."""
    out = [tube2(sx * 154, 280, sx * 162, 500, 42, 34)]
    rot, flip = (90, False) if sx < 0 else (-90, True)
    out.append(G(hand2(grip=False), sx * 162, 506, 0.95, rot=rot, flip=flip))
    return "".join(out)


def amma_upper_arm_hold(pal, sx, ey):
    return anu_upper_arm_hold(pal, sx, ey)


# ------------------------------------------------------------------ NANNA
def nanna_bust(pal, b=330, back=False):
    """Ringer T-shirt, cropped (car panels)."""
    out = []
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    body = (f"M -34 128 C -100 136 -150 156 -160 230 L -166 {b} L 166 {b} L 160 230 "
            "C 150 156 100 136 34 128 C 20 142 -20 142 -34 128 Z")
    out.append(SK(body, 3, NTEE))
    for sx in (-1, 1):
        out.append(SK(f"M {sx*162} 262 L {sx*166} {b} L {sx*120} {b} L {sx*120} 268 Z", 2.6, FILL))
        out.append(SK(f"M {sx*120} 248 L {sx*161} 242 L {sx*163} 264 L {sx*120} 270 Z", 2.4, FILL, ghost=False))
        out.append(P(f"M {sx*112} 150 C {sx*122} 190 {sx*122} 220 {sx*120} 248", 1.8, op=0.8))
    if back:
        out.append(SK("M -36 128 C -26 142 26 142 36 128 L 44 132 C 32 156 -32 156 -44 132 Z", 2.4, FILL, ghost=False))
    else:
        out.append(SK("M -36 128 C -26 160 26 160 36 128 L 44 132 C 32 172 -32 172 -44 132 Z", 2.4, FILL, ghost=False))
    return "".join(out)


def nanna_body(pal, b=640):
    out = []
    jeans = (f"M -128 400 C -130 520 -132 {b-60} -134 {b} L -8 {b} L 0 540 L 8 {b} "
             f"L 134 {b} C 132 {b-60} 130 520 128 400 Z")
    out.append(SK(jeans, 3, DENIM))
    out.append(FILLONLY(jeans, pal.fine))
    out.append(P("M 0 448 L 0 540", 2))
    out.append(P("M -6 448 C -8 500 6 518 18 512", 1.5, op=0.8))
    out.append(P(f"M -118 470 C -122 {b-80} -124 {b-40} -126 {b} M 118 470 C 122 {b-80} 124 {b-40} 126 {b}",
                 1.3, op=0.7))
    out.append(P("M -118 452 Q -86 466 -70 442 M 118 452 Q 86 466 70 442", 1.8))
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    tee = ("M -34 128 C -86 134 -122 146 -132 176 C -136 260 -134 340 -134 430 "
           "Q 0 446 134 430 C 134 340 136 260 132 176 C 122 146 86 134 34 128 "
           "C 20 142 -20 142 -34 128 Z")
    out.append(SK(tee, 3, NTEE))
    out.append(P("M -134 420 Q 0 436 134 420", 1.4, op=0.6))
    out.append(SK("M -36 128 C -26 160 26 160 36 128 L 44 132 C 32 172 -32 172 -44 132 Z", 2.4, FILL, ghost=False))
    return "".join(out)


def nanna_sleeve(pal, sx):
    d = (f"M {sx*44} 132 C {sx*120} 132 {sx*170} 156 {sx*180} 214 L {sx*186} 250 "
         f"L {sx*124} 258 C {sx*126} 220 {sx*124} 190 {sx*114} 156 Z")
    rib = (f"M {sx*124} 244 L {sx*184} 236 L {sx*187} 258 L {sx*124} 266 Z")
    return SK(d, 3, NTEE) + SK(rib, 2.4, FILL, ghost=False)


def nanna_arm_down(pal, sx):
    out = [tube2(sx * 152, 250, sx * 160, 470, 44, 36)]
    rot, flip = (90, False) if sx < 0 else (-90, True)
    out.append(G(hand2(grip=False), sx * 160, 476, 1.0, rot=rot, flip=flip))
    return "".join(out)


def nanna_standing(pal, b, head_kw):
    return (nanna_arm_down(pal, -1) + nanna_arm_down(pal, 1) + nanna_body(pal, b)
            + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1) + tha_head(pal, **head_kw))
