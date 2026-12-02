"""Nobody told me: a washroom break counts as abandonment (Anusha's idea, 2026-12-02)."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart

DARK = "#6a6c78"


def amma_std(pal, AX, AY, AS, head_kw, tired=False, tail=1):
    b = (1075 - AY) / AS
    g = (amma_ponytail(pal, tail) + amma_arm_down(pal, -1) + amma_arm_down(pal, 1) + amma_body(pal, b)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + amma_head(pal, **head_kw))
    if tired:
        g += messy()
    return G(g, AX, AY, AS)


def block(x, y, s=46, mark="star"):
    out = SK(f"M {x} {y-s} L {x+s} {y-s} L {x+s} {y} L {x} {y} Z", 2.6, LIGHT)
    if mark == "star":
        out += SK(star(x + s / 2, y - s / 2, s * 0.28), 1.6, FILL, ghost=False)
    else:
        out += C(x + s / 2, y - s / 2, s * 0.22, w=1.6, fill=FILL)
    return out


def bucket(x, y, s=1.0):
    g = (SK("M -70 -120 L 70 -120 L 56 0 L -56 0 Z", 2.8, LIGHT)
         + E(0, -120, 70, 14, 2.6, "#e6e1d5")
         + P("M -66 -118 C -60 -190 60 -190 66 -118", 2.4)
         + P("M -50 -80 L 50 -80", 1.2, op=0.5))
    return G(g, x, y, s)


def jug(x, y, s=1.0):
    g = (SK("M 30 -50 C 70 -50 70 -6 30 -10", 3, "none")
         + SK("M -34 -70 L 34 -70 L 30 0 L -30 0 Z", 2.6, FILL)
         + E(0, -70, 34, 7, 2.2, "#e6e1d5"))
    return G(g, x, y, s)


def fingers(cx, y, s=1.0):
    out = []
    for i, dx in enumerate((-27, -9, 9, 27)):
        ln = 30 - abs(i - 1.5) * 5
        tx, ty = cx + dx * s + (i - 1.5) * 2, y + ln * s
        out.append(tube2(cx + dx * s, y - 4, tx, ty, 17 * s, 15 * s, sw=2.6, ghost=False))
        out.append(P(f"M {tx-4.5*s:.1f} {ty-2*s:.1f} Q {tx:.1f} {ty-8*s:.1f} {tx+4.5*s:.1f} {ty-2*s:.1f}", 1.4, op=0.7))
    return "".join(out)


def sith_floor(pal, SX, SY, SS, head_kw, arms=""):
    """Sithara sitting on the floor, legs forward (feet toward us)."""
    feet = "".join(E(sx * 50, 286, 30, 17, 2.8, FILL) + P(f"M {sx*50-14} 296 Q {sx*50} 302 {sx*50+14} 296", 1.4, op=0.6)
                   for sx in (-1, 1))
    return G(sithara_seated(pal, arms="none", legs=()) + feet + arms + sithara_head(pal, **head_kw), SX, SY, SS)


def heart(x, y, r):
    return SK(_heart(x, y, r), 2.2, LIGHT, ghost=False)


# ------------------------------------------------------------------ panels
def wr1(pid):
    pal = Pal(pid)
    s = [floor(880)]
    # open bathroom doorway on the right
    s.append(SK("M 640 190 L 930 190 L 930 880 L 640 880 Z", 3, FILL))
    s.append(SK("M 660 210 L 910 210 L 910 880 L 660 880 Z", 2.6, MID, ghost=False))
    s.append(P("M 660 560 L 910 560", 1.2, op=0.5))
    s.append(SK("M 930 200 L 1000 172 L 1000 906 L 930 880 Z", 2.8, "#e6e1d5"))
    s.append(amma_std(pal, 752, 330, 0.85, dict(eyes="open", brows="raised", mouth="smile", gaze=(-10, 2))))
    # Sithara on the floor with her blocks
    s.append(block(110, 900) + block(170, 912, 40, "dot") + block(130, 852, 40, "dot"))
    s.append(sith_floor(pal, 330, 640, 0.8, dict(eyes="wide", brows="sad", mouth="flat", gaze=(10, 0)),
                        arms=s_arm(-78, 104, -96, 190) + s_arm(78, 104, 96, 190)))
    s.append(P("M 296 708 q 6 -6 12 0 q 6 6 12 0", 1.8))   # wobbly lip
    s.append(sweat(420, 540, 0.9))
    html = (caption(46, 46, 640, "Nobody told me a washroom break counts as abandonment.", 40)
            + balloon(300, 210, 380, "Back in two minutes, kanna!", 36, tail=(318, 50, 44))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def wr2(pid):
    pal = Pal(pid)
    s = [floor(880)]
    s.append(SK("M 640 190 L 930 190 L 930 880 L 640 880 Z", 3, FILL))
    s.append(door_panel(660, 210, 910, 880, knob_left=True))
    SX, SS = 540, 0.85
    SY = 1000 - 365 * SS
    arms = s_arm(-78, 104, -150, -70) + s_arm(78, 104, 150, -50)
    s.append(G(sithara_seated(pal, arms="none") + arms
               + sithara_head(pal, eyes="cry", brows="sad", mouth="wail"), SX, SY, SS))
    s.append(tear(400, 560, 1.4, -40) + tear(690, 520, 1.4, 40) + tear(380, 640, 1.1, -60))
    html = (caption(46, 46, 440, "Two seconds later.", 40)
            + burst2(50, 190, 560, 270, "WAAAAH!", 76, tip=(450, 340))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def wr3(pid):
    pal = Pal(pid)
    s = [tiles(30, 900)]
    s.append(FILLONLY("M 30 900 L 1050 900 L 1050 1050 L 30 1050 Z", "#ece7dc"))
    s.append(P("M 30 900 L 1050 900", 2.6))
    for x in range(30, 1050, 120):
        s.append(P(f"M {x} 900 L {x-40} 1050", 1.2, op=0.45))
    s.append(P("M 30 970 L 1050 970", 1.2, op=0.45))
    # the door, from inside
    s.append(SK("M 330 150 L 770 150 L 770 900 L 330 900 Z", 3, FILL))
    s.append(door_panel(352, 172, 748, 884, knob_left=False))
    s.append(SK("M 352 884 L 748 884 L 748 902 L 352 902 Z", 2.4, DARK, ghost=False))
    s.append(fingers(470, 900, 1.35) + fingers(630, 900, 1.35))
    s.append(bucket(900, 1010, 0.95) + jug(160, 1000, 1.0))
    for (x, y) in [(470, 968), (630, 968)]:
        s.append(P(f"M {x-58} {y-20} l -16 -6 M {x-60} {y} l -18 2 M {x+58} {y-20} l 16 -6 M {x+60} {y} l 18 2", 2.2))
    html = (caption(46, 46, 300, "Inside.", 40)
            + sfx(560, 560, "sniff… sniff…", 44, rot=-6, weight=400, color="#5c5c5c")
            + sfx(470, 700, "waaah…", 52, rot=4, weight=400, color="#5c5c5c")
            + balloon(110, 230, 360, "I’m RIGHT HERE!", 40, tail=(40, -80, 70))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def wr4(pid):
    pal = Pal(pid)
    s = [floor(880)]
    s.append(SK("M 820 190 L 1050 190 L 1050 880 L 820 880 Z", 3, FILL))
    s.append(door_panel(840, 210, 1060, 880, knob_left=True))
    AX, AY, AS = 600, 330, 0.9
    SX, SS = 468, 0.8
    SY = 1035 - 365 * SS
    # Sithara's far hand peeks round the back of Amma's leg
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="tired", brows="normal", mouth="flat", gaze=(-8, 8)), tired=True, tail=-1))
    hx, hy = (596 - SX) / SS, (826 - SY) / SS
    near = s_arm(78, 104, hx, hy, w0=40, w1=34, hand_r=20)
    other = s_arm(-78, 104, -96, 190)
    head = G(sithara_head(pal, eyes="cry", brows="sad", mouth="smile", gaze=(6, -4)), 0, 0, 1, rot=12)
    s.append(G(sithara_seated(pal, arms="none") + other + head + near, SX, SY, SS))
    for (x, y, r) in [(250, 640, 18), (300, 540, 13), (190, 760, 14), (340, 700, 11)]:
        s.append(heart(x, y, r))
    for (x, y, r) in [(220, 560, 12), (380, 500, 10)]:
        s.append(sparkle(x, y, r, 2.2))
    html = (caption(46, 46, 640, "Two minutes later. A reunion like I came back from war.", 40)
            + balloon(700, 250, 320, "I went to pee.", 40, tail=(50, -64, 52))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", wr1), ("2", wr2), ("3", wr3), ("4", wr4)]
