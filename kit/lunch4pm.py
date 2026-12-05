"""Nobody told me lunch would be at 4 p.m.
Backup idea: Amma's lunch at 4 p.m., standing up, eaten off the baby's leftover plate."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from washroom import amma_std

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


def plate(x, y, s=1.0, leftovers=True, banana=True):
    out = [E(0, 0, 120, 34, 3, "#ffffff", ghost=True), E(0, -2, 88, 22, 1.4, "none", op=0.5)]
    if leftovers:
        # squished rice blobs and smears
        for (dx, dy, r) in [(-50, -4, 16), (-28, 6, 12), (-62, 8, 10), (10, -8, 9), (24, 4, 7)]:
            out.append(blob(dx, dy, r, seed=dx * 3 + dy))
        out.append(P("M -20 -14 q 20 6 40 -2", 1.6, op=0.6))
    if banana:
        out.append(SK("M 30 -8 C 50 -26 86 -24 100 -6 C 84 -12 56 -12 40 2 Z", 2.4, "#f3e9c8", ghost=False))
        out.append(P("M 30 -8 l -6 -4", 2.4))
    return G("".join(out), x, y, s)


def kitchen(pid, CT, pal, clock=(880, 210), mm=0):
    return tiles(300, CT) + wall_clock(clock[0], clock[1], 62, 4, mm)


CHEW = (P("M -18 64 q 9 7 18 0 q 9 -7 18 0", 3) + E(52, 52, 16, 12, 2, "none", op=0.7))


def chair(pal, SX, SY, SS, head_kw, arms_extra="", seated_arms="sides"):
    return (high_chair_back(SX, SY, SS)
            + G(sithara_seated(pal, arms=seated_arms) + sithara_head(pal, **head_kw) + arms_extra, SX, SY, SS)
            + high_chair_tray(SX, SY, SS))


# ------------------------------------------------------------------ panels
def l1(pid):
    pal = Pal(pid)
    s = [floor(900), wall_clock(850, 250, 78, 4, 0)]
    # Sithara in her high chair, happily done with lunch, behind Amma
    SX, SY, SS = 190, 520, 0.62
    s.append(chair(pal, SX, SY, SS, dict(eyes="proud", mouth="smile")))
    s.append(plate(SX, SY + 200 * SS, 0.55))
    s.append(amma_std(pal, 560, 400, 0.84, dict(eyes="tired", brows="worried", mouth="flat", gaze=(9, -6)), tired=True))
    # growl lines round her tummy
    for (x0, y0, x1, y1) in [(640, 690, 680, 676), (646, 716, 690, 718), (640, 742, 678, 758)]:
        s.append(P(f"M {x0} {y0} L {x1} {y1}", 2.6))
    html = (caption(46, 46, 640, "Nobody told me lunch would be at 4&nbsp;p.m.", 40)
            + sfx(700, 660, "GRRRR", 60, rot=-6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def l2(pid):
    pal = Pal(pid)
    CT = 740
    s = [kitchen(pid, CT, pal, clock=(900, 200), mm=5)]
    AX, AY, AS = 400, 430, 0.95
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 420)
               + amma_head(pal, eyes="tired", brows="normal", mouth="x", gaze=(2, 12)) + CHEW + messy(), AX, AY, AS))
    s.append(counter(CT, pal))
    # her plate-raid: Sithara's plate on the counter
    s.append(plate(430, CT - 18, 1.05))
    # hand up to her mouth with a pinch of leftovers
    hx, hy = 470, 548
    s.append(tube2(AX + 150 * AS, AY + 330 * AS, hx, hy + 12, 40, 34))
    s.append(G(hand2(grip=True), hx, hy, 0.95, rot=-70))
    s.append(blob(hx - 12, hy - 22, 8, seed=7))
    # Sithara watching from the high chair
    SX, SY, SS = 760, 600, 0.58
    s.append(chair(pal, SX, SY, SS, dict(eyes="wide", brows="raised", mouth="o", gaze=(-9, 2))))
    html = (caption(46, 46, 500, "Standing up. Off her plate.", 40)
            + sfx(530, 420, "nom", 46, rot=-8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def l3(pid):
    pal = Pal(pid)
    CT = 860
    s = [kitchen(pid, CT, pal, clock=(500, 170), mm=12)]
    AX, AY, AS = 290, 470, 1.05
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 400)
               + amma_head(pal, eyes="tired", brows="normal", mouth="flat", gaze=(10, 4)) + messy(), AX, AY, AS))
    s.append(counter(CT, pal))
    # Sithara holds out her soggy, half-eaten biscuit
    SX, SY, SS = 740, 520, 0.78
    bx, by = (600 - SX) / SS, (560 - SY) / SS
    arm = s_arm(-78, 104, bx, by)
    s.append(high_chair_back(SX, SY, SS))
    s.append(G(sithara_seated(pal, arms="none") + arm
               + sithara_head(pal, eyes="proud", brows="raised", mouth="smile"), SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    s.append(biscuit(586, 534, 26, bitten=True))
    for (x, y, sc) in [(590, 580, 0.9), (604, 610, 0.7)]:
        s.append(tear(x, y, sc))           # drips of drool
    for (x, y, r) in [(650, 470, 14), (700, 600, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    html = (balloon(390, 200, 300, "…Dessert.", 44, tail=(40, -24, 110))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", l1), ("2", l2), ("3", l3)]
