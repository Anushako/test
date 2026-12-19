"""Self-service. ANUSHA'S OWN IDEA, her words exactly:
"After a certain age, babies want to eat everything themselves… but sadly can't clean themselves."
(Her note: floor, baby, everything becomes messy.)
Food is rice and dal only (no small round foods). No feeding advice."""
import sys, math, random
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from mashstone import steel_bowl, spoon_in, STEEL
from washroom import bucket

DAL = "#ddd2b0"


def rice(x, y, s=1.0, rot=0):
    """One grain of rice."""
    return G(E(0, 0, 7, 3.2, 1.6, "#ffffff", ghost=False), x, y, s, rot=rot)


def rice_scatter(pts, s=1.0, seed=1):
    rr = random.Random(seed)
    return "".join(rice(x, y, s, rr.uniform(-80, 80)) for (x, y) in pts)


def rice_cloud(x0, y0, x1, y1, n, s=1.0, seed=1):
    rr = random.Random(seed)
    return "".join(rice(rr.uniform(x0, x1), rr.uniform(y0, y1), s, rr.uniform(-80, 80)) for _ in range(n))


def smooth(pts):
    """Closed smooth path through pts (Catmull-Rom -> cubic Bezier)."""
    n = len(pts)
    d = f"M {pts[0][0]:.1f} {pts[0][1]:.1f} "
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C {c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} "
    return d + "Z"


def dal_splat(x, y, r, seed=0, drip=0):
    """A splat of dal (lumpy blob with a few droplets; optional drip down a wall)."""
    rr = random.Random(seed)
    pts = []
    for k in range(8):
        a = 2 * math.pi * k / 8 + rr.uniform(-0.25, 0.25)
        q = r * rr.uniform(0.7, 1.25)
        pts.append((x + q * math.cos(a), y + q * math.sin(a) * 0.85))
    d = smooth(pts)
    out = [SK(d, 2, DAL, ghost=False)]
    if drip:
        out.append(SK(f"M {x-6} {y+r*0.6} L {x-6} {y+r*0.6+drip} Q {x} {y+r*0.6+drip+12} {x+6} {y+r*0.6+drip} "
                      f"L {x+6} {y+r*0.6} Z", 1.8, DAL, ghost=False))
    for k in range(3):
        a = rr.uniform(0, 2 * math.pi)
        dist = r * rr.uniform(1.5, 2.0)
        out.append(C(x + dist * math.cos(a), y + dist * math.sin(a), max(3, r * 0.14), w=1.4, fill=DAL))
    return "".join(out)


def puddle(x, y, rx, ry, seed=0):
    rr = random.Random(seed)
    pts = []
    for k in range(14):
        a = 2 * math.pi * k / 14
        q = rr.uniform(0.8, 1.15)
        pts.append((x + rx * q * math.cos(a), y + ry * q * math.sin(a)))
    d = smooth(pts)
    return SK(d, 2, DAL, ghost=False) + P(f"M {x-rx*0.5} {y-ry*0.3} q {rx*0.2} {-ry*0.2} {rx*0.4} 0", 1.6, stroke="#ffffff")


def bowl_rice_dal(x, y, s=1.0):
    """Steel bowl of rice with dal on top."""
    g = (steel_bowl(0, 0, 1.0, food=False)
         + SK("M -80 2 Q -60 -34 -10 -36 Q 50 -40 80 2 Q 40 12 0 12 Q -40 12 -80 2 Z", 2, "#ffffff", ghost=False)
         + SK("M -50 -8 Q -20 -30 20 -28 Q 50 -24 58 -4 Q 20 4 -50 -8 Z", 1.8, DAL, ghost=False)
         + rice_scatter([(-62, -6), (-48, -20), (-26, -30), (30, -32), (64, -8), (46, -26)], 1.0, seed=4))
    return G(g, x, y, s)


def mop(x, ytop, yfloor):
    """Long-handled mop standing on the floor at x."""
    out = [SK(f"M {x-7} {ytop} L {x+7} {ytop} L {x+7} {yfloor-70} L {x-7} {yfloor-70} Z", 2.6, MID)]
    head = (f"M {x-22} {yfloor-86} C {x-60} {yfloor-70} {x-92} {yfloor-20} {x-96} {yfloor} "
            f"L {x+96} {yfloor} C {x+92} {yfloor-20} {x+60} {yfloor-70} {x+22} {yfloor-86} Z")
    out.append(SK(head, 2.8, "#e9e4d8"))
    for k in range(11):
        dx = -80 + k * 16
        out.append(P(f"M {x+dx*0.2:.0f} {yfloor-80} Q {x+dx*0.7 + (8 if k % 2 else -8):.0f} {yfloor-40} "
                     f"{x+dx:.0f} {yfloor-2}", 1.6, op=0.7))
    out.append(SK(f"M {x-24} {yfloor-96} L {x+24} {yfloor-96} L {x+20} {yfloor-80} L {x-20} {yfloor-80} Z", 2.4, MID))
    return "".join(out)


# ------------------------------------------------------------------ panels
def ss1(pid):
    pal = Pal(pid)
    s = [tiles(240, 860), floor(860)]
    s.append(wall_clock(930, 330, 50, 1, 0))
    # Sithara in her high chair
    SX, SY, SS = 700, 470, 0.82
    s.append(high_chair_back(SX, SY, SS))
    s.append(G(sithara_seated(pal, arms="none")
               + sithara_head(pal, eyes="open", brows="determined", mouth="flat", gaze=(-10, 4)), SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    # the bowl of rice and dal, landing on the tray
    BX, BY, BS = 620, 610, 0.72
    s.append(bowl_rice_dal(BX, BY, BS))
    # Amma handing it over (her hand on the left of the bowl)
    AX, AY, AS = 250, 330, 0.92
    b = (1075 - AY) / AS
    hx, hy = (BX - 90 * BS - 6 - AX) / AS, (BY + 6 - AY) / AS
    reach = tube2(166, 262, hx - 6, hy + 4, 42, 36)
    g = (amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + amma_body(pal, b) + amma_sleeve(pal, -1)
         + reach + amma_sleeve(pal, 1)
         + amma_head(pal, eyes="wide", brows="raised", mouth="smile", gaze=(10, 6))
         + G(hand2(grip=True), hx - 10, hy + 4, 0.95, rot=-20))
    s.append(G(g, AX, AY, AS))
    # Sithara: one hand on the bowl, the other holding the spoon up high (just grabbed from Amma)
    lx, ly = (BX + 40 - SX) / SS, (BY - 4 - SY) / SS
    arms = s_arm(-78, 104, lx, ly) + s_arm(78, 104, 168, -40)
    s.append(G(arms, SX, SY, SS))
    spx, spy = SX + 168 * SS, SY - 40 * SS
    s.append(spoon_in(spx - 4, spy + 10, spx - 30, spy - 120))
    s.append(G(C(0, 0, 19, w=2.8, fill=FILL), spx, spy, SS))
    # snatch arc from Amma's side to the spoon
    s.append(P(f"M {spx-250} {spy-70} Q {spx-140} {spy-170} {spx-50} {spy-130}", 2.6, op=0.75))
    s.append(P(f"M {spx-236} {spy-40} Q {spx-130} {spy-130} {spx-56} {spy-100}", 2, op=0.55))
    s.append(sparkle(spx + 50, spy - 40, 12, 2.2))
    html = (caption(46, 46, 760, "After a certain age, babies want to eat everything themselves…", 42)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def ss2(pid):
    pal = Pal(pid)
    YF = 840
    s = [tiles(240, YF), floor(YF)]
    # dal on the wall
    for (x, y, r, sd, dr) in [(150, 330, 30, 1, 40), (420, 290, 22, 2, 30), (560, 420, 26, 3, 0),
                              (880, 300, 18, 4, 26), (250, 520, 20, 5, 34), (990, 500, 16, 6, 0)]:
        s.append(dal_splat(x, y, r, sd, dr))
    s.append(rice_cloud(60, 270, 620, 600, 26, 1.0, seed=9))
    # the floor
    for (x, y, rx, ry, sd) in [(200, 930, 110, 28, 1), (560, 980, 90, 24, 2), (420, 880, 60, 16, 3),
                               (110, 1010, 60, 18, 4), (700, 900, 60, 16, 5)]:
        s.append(puddle(x, y, rx, ry, sd))
    s.append(rice_cloud(50, YF + 20, 760, 1040, 60, 1.2, seed=11))
    # Sithara in the high chair, covered in it, VERY pleased
    SX, SY, SS = 330, 470, 0.82
    s.append(high_chair_back(SX, SY, SS))
    face = (dal_splat(-52, 30, 14, 7) + dal_splat(48, -50, 12, 8) + dal_splat(30, 70, 10, 9)
            + rice_scatter([(-30, -70), (12, -84), (60, 20), (-70, 60), (-10, 90), (40, -10)], 1.2, seed=3))
    body = (dal_splat(-30, 140, 22, 10) + dal_splat(40, 210, 18, 11) + dal_splat(-50, 240, 14, 12)
            + rice_scatter([(10, 130), (-60, 190), (60, 160), (-10, 240), (30, 110)], 1.3, seed=5))
    arms = s_arm(-78, 104, -170, -30) + s_arm(78, 104, 168, -40)
    s.append(G(sithara_seated(pal, arms="none") + body + arms
               + sithara_head(pal, eyes="proud", brows="raised", mouth="smile", gaze=(0, 0)) + face, SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    # tray: tipped-over bowl, puddle of dal, rice everywhere; dal dripping off the tray
    s.append(puddle(SX - 30, SY + 196 * SS, 80, 12, 21))
    s.append(G(steel_bowl(0, 0, 1.0, food=False), SX + 82, SY + 150 * SS, 0.6, rot=180))
    s.append(dal_splat(SX + 82, SY + 128 * SS, 10, 22))
    s.append(rice_scatter([(SX - 110, SY + 186 * SS), (SX - 70, SY + 194 * SS), (SX + 10, SY + 190 * SS),
                           (SX + 120, SY + 200 * SS), (SX - 20, SY + 200 * SS)], 1.3, seed=7))
    for dx in (-90, 20, 110):
        s.append(SK(f"M {SX+dx-6} {SY+244*SS} L {SX+dx-6} {SY+244*SS+30} Q {SX+dx} {SY+244*SS+44} {SX+dx+6} "
                    f"{SY+244*SS+30} L {SX+dx+6} {SY+244*SS} Z", 1.8, DAL, ghost=False))
    # high-chair legs splashed
    s.append(dal_splat(SX - 150, 820, 14, 31) + dal_splat(SX + 160, 760, 12, 32))
    # spoon held up in triumph
    spx, spy = SX + 168 * SS, SY - 40 * SS
    s.append(spoon_in(spx - 4, spy + 10, spx - 24, spy - 120))
    s.append(dal_splat(spx - 26, spy - 124, 10, 33))
    s.append(G(C(0, 0, 19, w=2.8, fill=FILL), spx, spy, SS))
    s.append(G(C(0, 0, 19, w=2.8, fill=FILL) + dal_splat(0, 0, 9, 34), SX - 170 * SS, SY - 30 * SS, SS))
    for (x, y, r) in [(SX - 220, SY - 120, 16), (SX + 230, SY + 40, 14), (SX + 60, SY - 190, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    # Amma: tired, rice in her hair, mop in hand, bucket at her feet
    AX, AY, AS = 790, 380, 0.82
    b = (1075 - AY) / AS
    up = tube2(-160, 290, -214, 380, 42, 38) + arm_up_hand(-214, 380, -236, 250, -1, 0.95, grip=True)
    g = (amma_ponytail(pal, 1) + amma_arm_down(pal, 1) + amma_body(pal, b) + up
         + dal_splat(40, 330, 20, 41) + dal_splat(-70, 420, 14, 42)
         + amma_sleeve(pal, 1) + amma_sleeve(pal, -1)
         + amma_head(pal, eyes="tired", brows="worried", mouth="flat", gaze=(-10, 4)) + messy()
         + rice_scatter([(-40, -96), (-10, -108), (24, -100), (54, -84), (-66, -76), (6, -88), (36, -112)], 1.6, seed=8)
         + dal_splat(-20, -96, 12, 43))
    mx = AX - 236 * AS
    s.append(mop(mx, AY + 40, 1046))
    s.append(G(g, AX, AY, AS))
    s.append(bucket(980, 1046, 0.9))
    s.append(sweat(AX + 100, AY - 40, 1.0))
    html = (caption(46, 46, 640, "…but sadly can't clean themselves.", 42)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", ss1), ("2", ss2)]
