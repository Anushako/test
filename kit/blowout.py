"""Nobody told me diaper explosions have perfect timing.
P1 at the front door, all three dressed up for a wedding, clock 6:58, Amma: "Ready! Finally!"
P2 clock 6:59, BLORRP!, stink lines; Sithara innocent; Amma and Nanna frozen in horror."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import stink

WALL = "#f6f2e9"
DUP = "#e2dccf"       # Amma's dupatta
DUP_B = "#9a958c"
SHAWL = "#d9d2c3"     # Nanna's festive shawl
SHAWL_B = "#7a756d"
FROCK = "#dcd6ca"     # Sithara's frilly dress
FROCK_D = "#c8c2b6"


# ------------------------------------------------------------------ outfits (local coords, head at 0,0)
def jasmine(sx=-1):
    """A string of jasmine buds pinned along the ponytail (ponytail swings to side sx)."""
    pts = [(-72, -84), (-92, -88), (-112, -80), (-126, -64), (-136, -44), (-142, -22), (-144, 0), (-142, 22),
           (-138, 44), (-134, 64)]
    out = []
    for k, (x, y) in enumerate(pts):
        x = x * -sx if sx > 0 else x
        rot = -30 + k * 14
        out.append(G(E(0, 0, 10, 7, 1.8, "#ffffff", ghost=False), x, y, 1.0, rot=rot))
        out.append(C(x + (3 if k % 2 else -3), y - 1, 1.6, w=0.6, fill=LIGHT, stroke=LIGHT))
    for (x, y, r) in [(-86, -98, -40), (-140, -50, 70)]:
        out.append(G(leaf(0.55), x if sx < 0 else -x, y, 1.0, rot=r))
    return "".join(out)


def dupatta():
    """Dupatta over the frame-left shoulder, across the chest to the frame-right hip; end hanging at the back."""
    out = []
    hang = "M -150 150 C -190 220 -200 340 -196 470 L -150 476 C -150 360 -140 250 -118 180 Z"
    out.append(SK(hang, 2.8, DUP))
    out.append(P("M -192 452 L -152 458", 2.2, stroke=DUP_B))
    band = ("M -96 136 C -60 150 -36 150 -10 148 C 40 200 100 300 150 400 "
            "L 120 450 C 70 360 10 260 -60 200 C -100 190 -150 180 -168 186 C -160 160 -130 138 -96 136 Z")
    out.append(SK(band, 2.8, DUP))
    # borders along both edges + little butis
    out.append(P("M -10 156 C 40 206 98 304 142 398", 3, stroke=DUP_B, op=0.9))
    out.append(P("M -158 180 C -110 184 -70 196 -54 210 C 14 268 70 360 116 440", 3, stroke=DUP_B, op=0.9))
    for (x, y) in [(-100, 168), (-40, 190), (10, 230), (50, 290), (90, 350)]:
        out.append(P(f"M {x-5} {y} L {x} {y-6} L {x+5} {y} L {x} {y+6} Z", 1.4, fill=DUP_B))
    return "".join(out)


def shawl():
    """Festive shawl draped over both shoulders, ends hanging down the front."""
    out = []
    for sx in (-1, 1):
        d = (f"M {sx*40} 122 C {sx*110} 122 {sx*176} 140 {sx*196} 210 L {sx*186} 300 L {sx*176} 470 "
             f"L {sx*70} 472 C {sx*66} 340 {sx*54} 220 {sx*36} 140 Z")
        out.append(SK(d, 3, SHAWL))
        out.append(P(f"M {sx*76} 440 L {sx*174} 438", 6, stroke=SHAWL_B, op=0.85))
        out.append(P(f"M {sx*78} 424 L {sx*174} 422", 1.6, stroke=SHAWL_B, op=0.8))
        out.append(P(f"M {sx*48} 150 C {sx*64} 230 {sx*72} 340 {sx*76} 466", 2.4, stroke=SHAWL_B, op=0.8))
        for k in range(11):
            x = sx * (76 + k * 9.5)
            out.append(P(f"M {x} 472 L {x + sx*1} 490", 1.6))
        for (x, y) in [(110, 250), (100, 330), (120, 380), (130, 200)]:
            out.append(P(f"M {sx*x-6} {y} L {sx*x} {y-7} L {sx*x+6} {y} L {sx*x} {y+7} Z", 1.4, fill=SHAWL_B))
    return "".join(out)


def frilly_dress():
    """Frilly pinafore dress over the onesie (seated Sithara), the onesie and its star still showing."""
    out = []
    for sx in (-1, 1):
        out.append(SK(f"M {sx*34} 98 L {sx*54} 98 L {sx*68} 194 L {sx*46} 194 Z", 2.2, FROCK, ghost=False))

    def tier(y0, y1, w0, w1, n):
        step = 2 * w1 / n
        hem = " ".join(f"Q {w1 - step*(k+0.5):.0f} {y1 + (10 if k % 2 else 4)} {w1 - step*(k+1):.0f} {y1}" for k in range(n))
        return (f"M {-w0} {y0} Q 0 {y0+10} {w0} {y0} C {w0+16} {y0+20} {w1-6} {y1-24} {w1} {y1} " + hem
                + f" C {-w1+6} {y1-24} {-w0-16} {y0+20} {-w0} {y0} Z")
    out.append(SK(tier(232, 310, 104, 150, 12), 2.8, FROCK))
    out.append(SK(tier(188, 252, 72, 120, 10), 2.8, FROCK))
    for k in range(12):
        x = -150 + k * 25
        out.append(P(f"M {x+4} 300 q 10 8 18 0", 1.4, op=0.7))
    for k in range(10):
        x = -120 + k * 24
        out.append(P(f"M {x+4} 244 q 10 8 18 0", 1.4, op=0.7))
    for x in (-60, -20, 20, 60):
        out.append(P(f"M {x} 204 Q {x*1.3:.0f} 226 {x*1.6:.0f} 248", 1.2, op=0.5))
        out.append(P(f"M {x*1.5:.0f} 262 Q {x*1.8:.0f} 282 {x*2.1:.0f} 302", 1.2, op=0.5))
    out.append(SK("M -74 184 Q 0 196 74 184 L 76 204 Q 0 216 -76 204 Z", 2.4, FROCK_D, ghost=False))
    out.append(SK("M -8 194 L -32 180 L -30 210 Z M 8 194 L 32 180 L 30 210 Z", 1.8, "#ffffff", ghost=False))
    # puff sleeves
    for sx in (-1, 1):
        out.append(SK(f"M {sx*50} 94 C {sx*100} 78 {sx*122} 126 {sx*98} 142 C {sx*78} 140 {sx*64} 126 {sx*50} 112 Z",
                      2.4, FROCK, ghost=False))
    return "".join(out)


def sith_arms():
    out = []
    for sx in (-1, 1):
        out.append(tube2(sx * 84, 112, sx * 100, 172, 36, 30))
        out.append(C(sx * 102, 182, 18, w=2.8, fill=FILL))
    return "".join(out)


def amma_hold_dressed(pal, AX, AY, AS, head_kw, sith_head_kw, extra_head=""):
    """kit.amma_hold (Sithara on the frame-right hip) with the wedding extras layered in."""
    sx = 1
    SX = AX + sx * 205 * AS
    SY = AY + 232 * AS
    SS = 0.8 * AS
    lap = SY + 232 * SS
    edge = SX - sx * 94 * SS
    wrist = SX + sx * (94 * SS - 68 * AS)
    b = (1075 - AY) / AS
    grp = amma_ponytail(pal, -sx) + jasmine(-sx) + amma_arm_down(pal, -sx)
    grp += (amma_upper_arm_hold(pal, sx, (lap - AY) / AS) + amma_body(pal, b)
            + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + dupatta())
    s = [G(grp, AX, AY, AS), G(amma_head(pal, **head_kw) + extra_head, AX, AY, AS)]
    sith = (sithara_seated(pal, arms="none") + frilly_dress() + sith_arms() + sithara_head(pal, **sith_head_kw))
    s.append(G(sith, SX, SY, SS))
    s.append(tube2(edge - sx * 14 * AS, lap + 4 * AS, wrist, lap, 44 * AS, 38 * AS))
    s.append(G(hand2(grip=True), wrist, lap, AS, rot=25 * sx, flip=sx < 0))
    return "".join(s), (SX, SY, SS)


def nanna_dressed(pal, NX, NY, NS, head_kw):
    b = (1075 - NY) / NS
    g = (nanna_arm_down(pal, -1) + nanna_arm_down(pal, 1) + nanna_body(pal, b)
         + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1) + shawl() + tha_head(pal, **head_kw)
         + keys(166, 500, 1.1))
    return G(g, NX, NY, NS)


def digital_clock(x, y, w=210, h=92):
    return (SK(f"M {x-w/2} {y-h/2+12} Q {x-w/2} {y-h/2} {x-w/2+12} {y-h/2} L {x+w/2-12} {y-h/2} "
               f"Q {x+w/2} {y-h/2} {x+w/2} {y-h/2+12} L {x+w/2} {y+h/2-12} Q {x+w/2} {y+h/2} {x+w/2-12} {y+h/2} "
               f"L {x-w/2+12} {y+h/2} Q {x-w/2} {y+h/2} {x-w/2} {y+h/2-12} Z", 3, HAIR)
            + SK(f"M {x-w/2+14} {y-h/2+14} L {x+w/2-14} {y-h/2+14} L {x+w/2-14} {y+h/2-14} L {x-w/2+14} {y+h/2-14} Z",
                 2, "#eeeadf", ghost=False))


def clock_label(x, y, t):
    return label(x, y + 2, t, 58, color=INK, font=FONT_T, extra="; letter-spacing: 4px")


def hall(pid):
    s = [FILLONLY("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", WALL), floor(930)]
    s.append(door(780, 250, 1010, 930))
    s.append(digital_clock(880, 120))
    return "".join(s)


CX, CY = 880, 120
AX, AY, AS = 265, 470, 0.82
NX, NY, NS = 640, 476, 0.82


# ------------------------------------------------------------------ panels
def b1(pid):
    pal = Pal(pid)
    s = [hall(pid)]
    s.append(nanna_dressed(pal, NX, NY, NS, dict(eyes="happy", brows="normal", mouth="smile")))
    g, (SX, SY, SS) = amma_hold_dressed(pal, AX, AY, AS, dict(eyes="open", brows="raised", mouth="talk", gaze=(4, 2)),
                                        dict(eyes="open", mouth="smile", gaze=(0, 2)))
    s.append(g)
    for (x, y, r) in [(470, 520, 12), (120, 360, 12), (800, 420, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    html = (caption(46, 46, 640, "Nobody told me diaper explosions have perfect timing.", 44)
            + clock_label(CX, CY, "6:58")
            + balloon(60, 196, 360, "Ready! Finally!", 44, tail=(220, 30, 120))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def b2(pid):
    pal = Pal(pid)
    s = [hall(pid)]
    # emphasis on the clock
    for a in (-160, -130, -50, -20, 20, 160, 200):
        ra = math.radians(a)
        s.append(P(f"M {CX + 128*math.cos(ra):.0f} {CY + 62*math.sin(ra):.0f} "
                   f"L {CX + 150*math.cos(ra):.0f} {CY + 76*math.sin(ra):.0f}", 2.6))
    s.append(nanna_dressed(pal, NX, NY, NS, dict(eyes="wide", brows="alarm", mouth="agape", gaze=(-7, 6))))
    g, (SX, SY, SS) = amma_hold_dressed(pal, AX, AY, AS, dict(eyes="wide", brows="raised", mouth="gasp", gaze=(8, 6)),
                                        dict(eyes="open", brows="raised", mouth="smile", gaze=(-8, -9)))
    s.append(g)
    s.append(stink(SX - 112, SY + 150, 120, 0.85) + stink(SX + 122, SY + 160, 130, 0.85)
             + stink(SX - 70, SY - 50, 70, 0.6) + stink(SX + 80, SY - 40, 70, 0.6))
    # frozen: shock lines + sweat
    for (hx, hy) in [(AX, AY), (NX, NY)]:
        for a in (-150, -120, -90, -60, -30):
            ra = math.radians(a)
            r = 112
            s.append(P(f"M {hx + r*math.cos(ra):.0f} {hy + r*1.05*math.sin(ra):.0f} "
                       f"L {hx + (r+26)*math.cos(ra):.0f} {hy + (r+26)*1.05*math.sin(ra):.0f}", 2.6))
    s.append(sweat(AX - 100, AY - 40, 1.2) + sweat(NX + 96, NY - 40, 1.2))
    html = (caption(46, 46, 600, "…one minute before you leave.", 44)
            + clock_label(CX, CY, "6:59")
            + sfx(300, 900, "BLORRP!", 84, rot=-6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", b1), ("2", b2)]
