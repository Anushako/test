"""Anusha's idea: it's freezing cold for the parents, the baby wants no blanket.
Situation only (no blanket or sleep advice): big bed, co-sleeping, night."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import (bedroom, pillow, blanket, amma_lying, nanna_lying, sith_lying_front, BLANKET_WIDE,
                 AXP, AYP, ASP, NXP, NYP, NSP, SXP, SYP, SSP)
from cast import _heart

TINT = 0.15
SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"

# chattering teeth for Nanna (his head has its own mouth switched off)
NANNA_TEETH = (SK("M -24 70 L 24 70 Q 28 80 24 90 L -24 90 Q -28 80 -24 70 Z", 2.6, "#ffffff", ghost=False)
               + P("M -24 80 L 24 80 M -12 70 L -12 90 M 0 70 L 0 90 M 12 70 L 12 90", 1.6))


def snowflake(x, y, r=12, w=2):
    out = []
    for a in (0, 60, 120):
        ra = math.radians(a)
        out.append(P(f"M {x - r*math.cos(ra):.1f} {y - r*math.sin(ra):.1f} L {x + r*math.cos(ra):.1f} {y + r*math.sin(ra):.1f}", w))
    return "".join(out)


def icicles(x0, x1, y, n=9, ln=40):
    out = []
    step = (x1 - x0) / n
    for k in range(n):
        x = x0 + step * (k + 0.5)
        h = ln * (0.6 + 0.4 * ((k * 37) % 5) / 4)
        out.append(SK(f"M {x-9:.0f} {y} L {x+9:.0f} {y} L {x:.0f} {y+h:.0f} Z", 2, "#ffffff", ghost=False))
    return "".join(out)


def shiver(x, y, h=60):
    return "".join(P(f"M {x+dx} {y} l 8 {h/6:.0f} l -8 {h/6:.0f} l 8 {h/6:.0f} l -8 {h/6:.0f} l 8 {h/6:.0f} l -8 {h/6:.0f}",
                     2.4, op=0.8) for dx in (0, 16))


def frost_head(x, y, s):
    """Snow cap + nose icicle for a frozen-stiff parent (head centre x, y)."""
    cap = SK(f"M {x-80*s:.0f} {y-80*s:.0f} C {x-70*s:.0f} {y-140*s:.0f} {x+70*s:.0f} {y-140*s:.0f} {x+80*s:.0f} {y-80*s:.0f} "
             f"C {x+40*s:.0f} {y-104*s:.0f} {x-40*s:.0f} {y-104*s:.0f} {x-80*s:.0f} {y-80*s:.0f} Z", 2.4, "#ffffff", ghost=False)
    drip = SK(f"M {x-6*s:.0f} {y+44*s:.0f} L {x+6*s:.0f} {y+44*s:.0f} L {x:.0f} {y+70*s:.0f} Z", 1.8, "#ffffff", ghost=False)
    return cap + drip


def sith_starfish(pal, x, y, s):
    """Lying on her back, arms and legs flung wide, face up to the viewer."""
    limbs = (s_arm(-78, 104, -200, -20) + s_arm(78, 104, 200, -30)
             + tube2(-44, 236, -150, 330, 46, 40) + E(-160, 340, 27, 17, 2.8, FILL)
             + tube2(44, 236, 150, 330, 46, 40) + E(160, 340, 27, 17, 2.8, FILL))
    body = sithara_torso(pal, b=262)
    return G(limbs + body + sithara_head(pal, eyes="sleep", brows="normal", mouth="smile"), x, y, s)


# ------------------------------------------------------------------ panels
def w1(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 0), icicles(90, 990, 404, 14, 46)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(amma_lying(pal, AXP, AYP, ASP, dict(eyes="wide", brows="worried", mouth="grimace", gaze=(0, -2)), rot=-6))
    s.append(nanna_lying(pal, NXP, NYP, NSP, dict(eyes="wide", brows="worried", mouth="none", gaze=(0, -2)), rot=6,
                         extra=NANNA_TEETH))
    s.append(sith_lying_front(pal, SXP, SYP, SSP, dict(eyes="sleep", mouth="smile")))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    s.append(shiver(150, 560) + shiver(430, 560) + shiver(624, 560) + shiver(910, 560))
    for (x, y, r) in [(140, 330, 12), (360, 250, 10), (560, 330, 14), (980, 420, 10), (220, 460, 9), (880, 300, 12)]:
        s.append(snowflake(x, y, r))
    s.append(night(TINT))
    html = (caption(46, 46, 640, "Nobody told me babies come with their own weather.", 40)
            + sfx(150, 470, "brrr", 40, rot=-8, weight=400, color="#3a3a3a")
            + sfx(840, 470, "brrr", 40, rot=8, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def w2(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(SK("M 30 560 L 1050 560 L 1050 1060 L 30 1060 Z", 3, MID))       # headboard, close
    s.append(pillow(540, 790, 470, 110))
    s.append(amma_lying(pal, 300, 680, 1.4, dict(eyes="closed", brows="normal", mouth="smile", gaze=(8, 2)), rot=-4))
    s.append(sith_lying_front(pal, 760, 690, 0.95, dict(eyes="sleep", brows="normal", mouth="smile")))
    # her own little blanket, pulled up to her chin
    bl = "M 560 1060 L 560 900 C 640 880 720 872 800 874 C 880 876 960 884 1050 900 L 1050 1060 Z"
    s.append(SK(bl, 3, LIGHT))
    for (x, y) in [(640, 950), (760, 940), (880, 950), (700, 1010), (830, 1010), (960, 1010)]:
        s.append(SK(star(x, y, 13), 1.6, "#ffffff", ghost=False))
    # Amma's arm reaching over to tuck it in
    s.append(tube2(420, 1060, 600, 902, 52, 44))
    s.append(G(hand2(grip=True), 604, 898, 1.2, rot=-20))
    s.append(SK(_heart(560, 560, 18), 2.2, LIGHT, ghost=False) + SK(_heart(620, 520, 12), 2, LIGHT, ghost=False))
    s.append(night(TINT))
    html = (caption(46, 46, 470, "So I tucked her in. Gently.", 40)
            + sfx(866, 836, "tuck, tuck…", 32, rot=-6, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def w3(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 0), icicles(90, 990, 404, 14, 70)]
    s.append(pillow(240, 672, 150, 48) + pillow(840, 672, 150, 48))
    s.append(amma_lying(pal, 200, AYP, ASP, dict(eyes="wide", brows="worried", mouth="grimace", gaze=(0, 0)), rot=-4))
    s.append(nanna_lying(pal, 880, NYP, NSP, dict(eyes="wide", brows="worried", mouth="none", gaze=(0, 0)), rot=4,
                         extra=NANNA_TEETH))
    s.append(frost_head(200, AYP, ASP) + frost_head(880, NYP, NSP))
    # the parents' blanket, but she's on top of everything, flung wide, toasty
    bl = ("M 40 1060 L 40 800 C 120 780 260 774 400 790 C 480 800 600 800 680 790 "
          "C 820 774 960 780 1040 800 L 1040 1060 Z")
    s.append(blanket(bl, (870, 950, 1020), 80, 1000))
    s.append(sith_starfish(pal, 540, 676, 0.72))
    # her little blanket, kicked off and flying out of frame
    s.append(G(SK("M -90 -40 C -40 -70 40 -60 90 -30 C 70 10 80 40 60 60 C 10 40 -50 50 -90 30 Z", 3, LIGHT)
               + SK(star(-30, -10, 12), 1.6, "#ffffff", ghost=False) + SK(star(30, 10, 12), 1.6, "#ffffff", ghost=False),
               960, 940, 0.9, rot=-25))
    for (x0, y0) in [(800, 900), (790, 940), (800, 980)]:
        s.append(P(f"M {x0} {y0} L {x0+60} {y0-10}", 2.6))
    for (x, y, r) in [(140, 330, 12), (360, 250, 10), (980, 420, 10), (880, 300, 12), (700, 260, 9)]:
        s.append(snowflake(x, y, r))
    s.append(night(TINT * 0.9))
    html = (caption(46, 46, 380, "Two seconds later.", 40)
            + sfx(780, 820, "FWOOP!", 46, rot=-14)
            + label(540, 1000, "Her: toasty. Us: frozen.", 56, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", w1), ("2", w2), ("3", w3)]
