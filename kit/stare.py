"""Nobody told me diaper duty is a staring contest.
P1 a smell fills the living room; Amma (phone) and Nanna (newspaper) freeze, eyes peeking at each other.
P2 "First one to blink changes it." Eyes locked, sweating; Sithara waddles between them, pleased."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import stink
from washroom import sith_floor
from wwemat import GRIN

PAPERC = "#fffefa"
CHAIR = "#d4cfc4"
CHAIR_D = "#b9b4aa"
SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


# ------------------------------------------------------------------ props
def phone_up_front(w=130, h=212):
    """Phone held up in front of the lower face (back of the phone to us). Local centre 0,0."""
    return G(phone_shape(w, h, back=True), 0, 0, 1.0)


def newspaper(w=400, h=280):
    """Open newspaper seen from the back, centred on 0,0 (top edge at -h/2)."""
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    d = (f"M {x0} {y0+6} Q {x0/2} {y0-6} 0 {y0+4} Q {x1/2} {y0-6} {x1} {y0+6} "
         f"L {x1+4} {y1} Q {x1/2} {y1-8} 0 {y1} Q {x0/2} {y1-8} {x0-4} {y1} Z")
    out = [SK(d, 3, PAPERC)]
    out.append(P(f"M 0 {y0+6} L 0 {y1-2}", 2, op=0.6))
    # headline bar + columns of 'print' (just lines, no words)
    for side in (-1, 1):
        cx0 = 18 if side > 0 else x0 + 18
        cx1 = x1 - 18 if side > 0 else -18
        out.append(SK(f"M {cx0} {y0+24} L {cx1} {y0+24} L {cx1} {y0+52} L {cx0} {y0+52} Z", 1.4, LIGHT, ghost=False))
        mid = (cx0 + cx1) / 2
        for k, yy in enumerate(range(int(y0 + 74), int(y1 - 16), 18)):
            out.append(P(f"M {cx0} {yy} L {mid-8} {yy}", 1.3, op=0.45))
            out.append(P(f"M {mid+8} {yy} L {cx1} {yy}", 1.3, op=0.45))
        out.append(SK(f"M {mid+8} {y0+80} L {cx1} {y0+80} L {cx1} {y0+150} L {mid+8} {y0+150} Z", 1.2,
                      "#e6e1d5", ghost=False) if side > 0 else "")
    return "".join(out)


def grip(x, y, sx, s=1.0):
    """Hand holding an edge, fingers up, thumb toward the middle."""
    rot, flip = (-90, False) if sx > 0 else (90, True)
    return G(hand2(grip=True), x, y, s, rot=rot, flip=flip)


def armchair_back(x0, x1, ytop, yseat):
    return (SK(f"M {x0} {yseat} L {x0} {ytop+40} Q {x0} {ytop} {x0+40} {ytop} L {x1-40} {ytop} "
               f"Q {x1} {ytop} {x1} {ytop+40} L {x1} {yseat} Z", 3, CHAIR)
            + P(f"M {x0+30} {ytop+30} Q {(x0+x1)/2} {ytop+44} {x1-30} {ytop+30}", 1.6, op=0.6))


def armchair_front(pal, x0, x1, yseat, ybot):
    s = [SK(f"M {x0} {yseat} L {x1} {yseat} L {x1} {ybot} L {x0} {ybot} Z", 3, CHAIR_D)]
    s.append(FILLONLY(f"M {x0} {yseat+40} L {x1} {yseat+40} L {x1} {ybot} L {x0} {ybot} Z", pal.hatch))
    for (a0, a1) in ((x0 - 50, x0 + 20), (x1 - 20, x1 + 50)):
        s.append(SK(f"M {a0} {ybot} L {a0} {yseat-90} Q {a0} {yseat-130} {(a0+a1)/2} {yseat-130} "
                    f"Q {a1} {yseat-130} {a1} {yseat-90} L {a1} {ybot} Z", 3, CHAIR))
    for fx in (x0 - 30, x1 + 30):
        s.append(SK(f"M {fx-10} {ybot} L {fx+10} {ybot} L {fx+7} {ybot+20} L {fx-7} {ybot+20} Z", 2.2, HAIR, ghost=False))
    return "".join(s)


def drift(x0, y0, x1, y1, amp=9, n=5, w=2.4, op=0.7):
    """Wavy smell line drifting from (x0, y0) to (x1, y1)."""
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    d = f"M {x0:.0f} {y0:.0f} "
    for k in range(n):
        sgn = 1 if k % 2 == 0 else -1
        cx = x0 + dx * (k + 0.5) + nx * amp * sgn
        cy = y0 + dy * (k + 0.5) + ny * amp * sgn
        d += f"Q {cx:.0f} {cy:.0f} {x0 + dx*(k+1):.0f} {y0 + dy*(k+1):.0f} "
    return P(d, w, stroke=SOFT, op=op)


# narrowed, suspicious brows and the 'locked' stare (drawn over heads with brows switched off)
AMMA_SUSP = P("M -54 -22 Q -36 -24 -14 -16", 3.4) + P("M 14 -16 Q 36 -24 54 -22", 3.4)
AMMA_GLARE = P("M -56 -30 L -12 -14", 4) + P("M 12 -14 L 56 -30", 4)
NANNA_SUSP = P("M -58 -34 Q -36 -36 -14 -30", 5) + P("M 14 -30 Q 36 -36 58 -34", 5)
NANNA_GLARE = P("M -58 -44 L -14 -26", 5.4) + P("M 14 -26 L 58 -44", 5.4)


def amma_phone(pal, AX, AY, AS, head_kw, extra="", b=330):
    """Seated Amma (bust), phone held up hiding her nose and mouth."""
    g = amma_ponytail(pal, -1) + amma_bust(pal, b) + amma_head(pal, **head_kw) + extra
    for sx in (-1, 1):
        g += tube2(sx * 146, b - 10, sx * 86, 196, 40, 34)
    g += G(phone_up_front(), 0, 132, 1.0, rot=-3)
    for sx in (-1, 1):
        g += grip(sx * 70, 196, -sx, 0.95)
    return G(g, AX, AY, AS)


def nanna_paper(pal, NX, NY, NS, head_kw, extra="", b=330, paper_y=176):
    """Seated Nanna (bust) behind an open newspaper; only his eyes and glasses peek over."""
    g = nanna_bust(pal, b) + tha_head(pal, **head_kw) + extra
    g += G(newspaper(420, 290), 0, paper_y, 1.0)
    for sx in (-1, 1):
        g += grip(sx * 206, paper_y - 40, -sx, 1.0)
    return G(g, NX, NY, NS)


# ------------------------------------------------------------------ panels
def s1(pid):
    pal = Pal(pid)
    s = [floor(900), frame_pic(470, 300, 620, 400, "family")]
    # sofa (left) with Amma
    s.append(sofa_back(50, 440, 640, 830, pal))
    AX, AY, AS = 245, 550, 0.82
    s.append(amma_phone(pal, AX, AY, AS, dict(eyes="open", brows="none", mouth="flat", gaze=(10, 1)), AMMA_SUSP))
    s.append(sofa_front(50, 440, 830, 930, pal, arms=False))
    # armchair (right) with Nanna
    s.append(armchair_back(680, 1000, 560, 830))
    NX, NY, NS = 840, 550, 0.82
    s.append(nanna_paper(pal, NX, NY, NS, dict(eyes="open", brows="none", mouth="flat", gaze=(-10, 2)), NANNA_SUSP))
    s.append(armchair_front(pal, 680, 1000, 830, 930))
    # Sithara on the floor, happily playing, the smell rising from her
    SX, SY, SS = 545, 800, 0.5
    arms = s_arm(-74, 110, -120, 200, 36, 30, 18) + s_arm(74, 110, 120, 200, 36, 30, 18)
    s.append(stink(545, 760, 100, 0.7))
    s.append(sith_floor(pal, SX, SY, SS, dict(eyes="open", mouth="smile", gaze=(0, 2)), arms=arms))
    # the smell drifts out to both of them
    for k, (yy, op) in enumerate(((690, 0.75), (720, 0.6), (650, 0.5))):
        s.append(drift(490, yy, 400 - k * 14, yy - 110, op=op))
        s.append(drift(600, yy, 690 + k * 14, yy - 110, op=op))
    s.append(sweat(AX + 92, AY - 92, 1.0) + sweat(NX + 96, NY - 70, 1.0))
    html = (caption(46, 46, 700, "Nobody told me diaper duty is a staring contest.", 44)
            + sfx(470, 470, "sniff…", 44, rot=-8, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def s2(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(sofa_back(30, 420, 660, 900, pal))
    s.append(armchair_back(660, 1050, 620, 900))
    AX, AY, AS = 215, 440, 1.2
    s.append(amma_phone(pal, AX, AY, AS, dict(eyes="wide", brows="none", mouth="flat", gaze=(9, 1)),
                        AMMA_GLARE, b=480))
    NX, NY, NS = 865, 440, 1.2
    s.append(nanna_paper(pal, NX, NY, NS, dict(eyes="wide", brows="none", mouth="flat", gaze=(-8, 0)),
                         NANNA_GLARE, b=480, paper_y=170))
    # the locked stare
    zz = "M 340 422 L 410 404 L 470 436 L 540 406 L 600 436 L 670 410 L 730 426"
    s.append(P(zz, 3.4) + P(zz, 1.2, op=0.35, extra='transform="translate(4 -4)"'))
    for (x, y) in [(AX + 118, AY - 104), (AX + 136, AY - 40), (NX + 124, NY - 104), (NX + 142, NY - 36)]:
        s.append(sweat(x, y, 1.2))
    # Sithara waddling between them, very pleased with herself
    SX, SY, SS = 526, 742, 0.56
    sith = []
    sith.append(SK("M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z", 3, FILL))
    sith.append(SK("M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z", 3, FILL))
    sith.append(E(-50, 350, 36, 16, 3, FILL, ghost=True) + E(50, 350, 36, 16, 3, FILL, ghost=True))
    sith.append(sithara_torso(pal))
    sith.append(s_arm(-74, 110, -176, 168) + s_arm(74, 110, 176, 168))
    sith.append(sithara_head(pal, eyes="proud", brows="raised", mouth="none") + GRIN)
    s.append(stink(SX - 120, SY + 120, 120, 0.7) + stink(SX + 130, SY + 110, 110, 0.7))
    s.append(G("".join(sith), SX, SY, SS, rot=-6))
    # waddle marks
    for sx in (-1, 1):
        s.append(P(f"M {SX + sx*150} {SY+170} q {sx*18} 22 0 44", 2.6, op=0.8)
                 + P(f"M {SX + sx*172} {SY+160} q {sx*22} 30 0 62", 2.2, op=0.6))
    s.append(drift(SX - 60, SY - 120, SX - 150, SY - 210, op=0.6) + drift(SX + 60, SY - 120, SX + 150, SY - 210, op=0.6))
    html = (caption(46, 46, 620, "First one to blink changes it.", 44)
            + handle_tag().replace('letter-spacing: 1px"', 'letter-spacing: 1px' + SHADOW + '"'))
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", s1), ("2", s2)]
