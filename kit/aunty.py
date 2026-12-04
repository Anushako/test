"""Nobody told me: every relative is a baby expert ("Yes, aunty.").
Backup idea: relatives' advice, all in one visit: "Give her ghee!" "She's too thin!" "Too fat!"
"Cover her head!" "Why no socks?" Amma nodding at all of it.
Twist: she follows all of it, and the next visit complains about exactly that."""
import sys, math, random
sys.path.insert(0, "/home/claude/sithara")
from launch import *


# ------------------------------------------------------------------ props
def chappals(seed=4, x0=70, x1=380, y0=955, y1=1020, n=5):
    """A pile of guests' slippers by the door, in pairs."""
    r = random.Random(seed)
    sole = ("M -42 0 C -42 -12 -20 -14 0 -13 C 24 -15 44 -11 44 0 "
            "C 44 11 24 15 0 13 C -20 14 -42 12 -42 0 Z")
    one = lambda fill: SK(sole, 2.6, fill) + P("M 24 0 L 0 -12 M 24 0 L 0 12", 3.2) + C(24, 0, 3, w=1, fill=INK)
    out = []
    for k in range(n):
        x, y = x0 + (x1 - x0) * k / (n - 1) + r.uniform(-14, 14), r.uniform(y0, y1)
        rot = r.uniform(-35, 35) + (180 if k % 2 else 0)
        fill = ("#ffffff", LIGHT, MID)[k % 3]
        pair = G(one(fill), 0, -16, 1.0) + G(one(fill), 8, 16, 1.0)
        out.append(G(pair, x, y, 0.9, rot=rot))
    return "".join(out)


def cap():
    """Woolly cap over Sithara's head (Sithara-local coords)."""
    dome = "M -104 -36 C -110 -120 -60 -158 0 -158 C 60 -158 110 -120 104 -36 Z"
    out = [SK(dome, 3, LIGHT)]
    for x in range(-80, 90, 20):
        out.append(P(f"M {x} -54 Q {x*0.8:.0f} -110 {x*0.5:.0f} -150", 1.3, op=0.45))
    out.append(SK("M -110 -58 L 110 -58 L 108 -30 L -108 -30 Z", 2.8, "#e6e1d5"))
    for x in range(-96, 100, 16):
        out.append(P(f"M {x} -55 L {x} -33", 1.2, op=0.5))
    out.append(C(0, -170, 26, w=2.6, fill="#e6e1d5"))
    for a in range(0, 360, 45):
        ra = math.radians(a)
        out.append(P(f"M {14*math.cos(ra):.0f} {-170+14*math.sin(ra):.0f} l {8*math.cos(ra):.0f} {8*math.sin(ra):.0f}", 1.2, op=0.5))
    return "".join(out)


def socks_seated():
    """Socks on sithara_seated's dangling feet (feet at +-54, 350)."""
    out = []
    for sx in (-1, 1):
        x = sx * 54
        d = f"M {x-30} 306 L {x+30} 306 L {x+31} 352 Q {x+30} 370 {x} 370 Q {x-30} 370 {x-31} 352 Z"
        out.append(SK(d, 2.8, LIGHT))
        out.append(SK(f"M {x-31} 306 L {x+31} 306 L {x+31} 322 L {x-31} 322 Z", 2.4, "#e6e1d5", ghost=False))
        for k in range(-24, 30, 8):
            out.append(P(f"M {x+k} 308 L {x+k} 320", 1, op=0.5))
    return "".join(out)


def room(pid):
    return floor(930) + frame_pic(830, 120, 1000, 270, "family") + chappals()


AX, AY, AS = 640, 450, 0.82
OFF = (40, -78, 34)      # balloon tail heading off-panel to the left (base_x, dx, dy)


def hold(pal, head_kw, sith_kw, bundled=False, extra_head=""):
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, head_kw, sith_kw,
                                sith_extra=(cap() + socks_seated()) if bundled else None)
    return g + (G(extra_head, AX, AY, AS) if extra_head else "")


# ------------------------------------------------------------------ panels
def a1(pid):
    pal = Pal(pid)
    s = [room(pid), hold(pal, dict(eyes="open", brows="raised", mouth="smile", gaze=(-8, 0)),
                         dict(eyes="open", brows="raised", mouth="o", gaze=(-9, -2)))]
    html = (caption(46, 46, 600, "Nobody told me every relative is a baby expert.", 40)
            + balloon(46, 250, 340, "Give her ghee!", 40, tail=OFF)
            + balloon(56, 450, 360, "She’s too thin!", 40, tail=OFF)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def a2(pid):
    pal = Pal(pid)
    nod = P("M -40 -150 q 40 -20 80 0", 2.6) + P("M -30 -170 q 30 -14 60 0", 2, op=0.7)
    s = [room(pid), hold(pal, dict(eyes="closed", brows="worried", mouth="smile"),
                         dict(eyes="wide", brows="raised", mouth="flat", gaze=(-9, 0)), extra_head=nod)]
    s.append(sweat(AX + 98, AY - 70, 1.2))
    html = (balloon(46, 46, 300, "Too fat!", 42, tail=OFF)
            + balloon(46, 236, 380, "Cover her head!", 40, tail=OFF)
            + balloon(56, 430, 380, "Why no socks?!", 40, tail=OFF)
            + sfx(738, 440, "yes aunty…<br>yes aunty…", 36, rot=-6, weight=400, color="#3a3a3a")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def a3(pid):
    pal = Pal(pid)
    s = [floor(900), frame_pic(120, 150, 300, 300, "family")]
    SX, SY, SS = 540, 470, 1.15
    s.append(G(sithara_seated(pal, arms="sides") + socks_seated()
               + sithara_head(pal, eyes="open", brows="normal", mouth="flat", gaze=(0, 2)) + cap(), SX, SY, SS))
    # a little bowl of ghee beside her, freshly spooned
    gx, gy = 820, 900
    s.append(SK(f"M {gx-70} {gy-60} Q {gx} {gy+20} {gx+70} {gy-60} Z", 3, "#ffffff"))
    s.append(E(gx, gy - 60, 70, 14, 2.6, "#f3e9c8"))
    s.append(P(f"M {gx+30} {gy-70} L {gx+110} {gy-150}", 4) + E(gx + 22, gy - 64, 18, 9, 2.4, "#f3e9c8"))
    for (x, y, r) in [(330, 420, 16), (760, 380, 14), (300, 700, 12), (790, 640, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 520, "So I did everything they said.", 40)
            + label(820, 940, "ghee", 30, font=FONT_D, bold=False)
            + caption(46, 944, 440, "✓ ghee &nbsp;✓ cap &nbsp;✓ socks", 34)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def a4(pid):
    pal = Pal(pid)
    s = [room(pid), hold(pal, dict(eyes="tired", brows="normal", mouth="flat", gaze=(0, 0)),
                         dict(eyes="open", brows="normal", mouth="flat", gaze=(0, 0)), bundled=True)]
    s.append("".join(C(752 + 22 * k, 468, 6, w=1, fill=INK) for k in range(3)))
    html = (caption(46, 46, 300, "Next visit.", 40)
            + burst2(36, 176, 500, 290, "SOCKS?!<br>In THIS heat?!", 48, seed=7)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", a1), ("2", a2), ("3", a3), ("4", a4)]
