"""Breastfeeding, v2: what they said (every 3 hours-ish) vs reality (every feeling = feed)."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from bf import *

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


def tally_board(n):
    s = [SK("M 720 140 L 1020 140 L 1020 290 L 720 290 Z", 3, "#f3f0e8")]
    x, y = 744, 214
    for k in range(n):
        g, i = divmod(k, 5)
        gx = x + (g % 6) * 46
        gy = y + (g // 6) * 52
        if i < 4:
            s.append(P(f"M {gx+i*8} {gy} L {gx+i*8+2} {gy+36}", 2.6))
        else:
            s.append(P(f"M {gx-6} {gy+30} L {gx+32} {gy+6}", 2.6))
    return "".join(s)


def reality(pid, cap, sith_kw, arms, extra, tally, amma_kw, tired, bottom, sfx_html=""):
    pal = Pal(pid)
    s = [floor(880), tally_board(tally)]
    s.append(sofa_back(600, 1040, 610, 830, pal))
    s.append(G(nursing(pal, amma_kw, tired=tired), 810, 500, 0.6))
    s.append(sofa_front(600, 1040, 830, 950, pal, arms=False))
    s.append(SK("M 70 880 L 520 880 L 500 930 L 90 930 Z", 2.4, "#ece7dc"))
    SX, SS = 290, 0.78
    SY = 878 - 272 * SS
    s.append(G(sithara_seated(pal, arms="none") + sithara_head(pal, **sith_kw) + arms, SX, SY, SS))
    s.append(extra)
    s.append(P("M 440 640 C 490 600 560 600 610 640", 6))
    s.append(P("M 582 606 L 612 642 L 572 658", 6))
    html = (caption(46, 46, 620, cap, 38)
            + label(870, 170, "Feeds today:", 24, bold=False)
            + label(540, 992, bottom, 72, color=INK, font=FONT_T, extra=SHADOW)
            + sfx_html + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def b2p1(pid):
    pal = Pal(pid)
    s = [C(560, 560, 380, w=0, fill="#f6f0de", stroke="none")]
    for k in range(0, 360, 12):
        a = math.radians(k)
        s.append(P(f"M {560+300*math.cos(a):.0f} {560+300*math.sin(a):.0f} L {560+700*math.cos(a):.0f} {560+700*math.sin(a):.0f}", 1.4, op=0.3))
    s.append(SK("M 90 170 L 330 170 L 330 470 L 90 470 Z", 3, "#f3f0e8"))
    s.append(P("M 160 158 L 210 140 L 260 158", 2.2))
    s.append(wall_clock(950, 300, 46, 3, 0))
    s.append(SK("M 360 1060 L 360 360 Q 360 250 480 240 L 700 240 Q 820 250 820 360 L 820 1060 Z", 3, LIGHT))
    s.append(G(nursing(pal, dict(eyes="closed", mouth="smile")), 590, 400, 1.0))
    for (x, y, r) in [(880, 200, 20), (900, 520, 14), (400, 200, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 400, "What they said:", 40)
            + label(210, 212, "FEEDS", 26)
            + "".join(label(210, 262 + 46 * i, f"{t}  ✓" if i < 3 else t, 30, bold=False) for i, t in enumerate(["9:00", "12:00", "3:00", "6:00"]))
            + label(540, 992, "Feed every 3 hours-ish.", 60, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def b2p2(pid):
    arms = s_arm(-78, 104, -150, -10) + s_arm(78, 104, 150, -10)
    return reality(pid, "What it actually is: she’s angry…", dict(eyes="squeeze", brows="determined", mouth="wail"),
                   arms, "", 7, dict(eyes="open", brows="worried", mouth="flat", gaze=(-4, 4)), False, "Feed.",
                   sfx(110, 400, "GRRR!", 60, rot=-10))


def b2p3(pid):
    extra = biscuit(400, 905, 16) + biscuit(436, 912, 14) + tear(180, 560, 1.2, -40) + tear(400, 560, 1.2, 40)
    return reality(pid, "She’s sad…", dict(eyes="cry", brows="sad", mouth="wail"), "", extra, 11,
                   dict(eyes="tired", brows="worried", mouth="flat"), False, "Feed.")


def b2p4(pid):
    arms = s_arm(-78, 104, -92, 30) + s_arm(78, 104, 92, 30)
    extra = sweat(170, 520, 1.1) + sweat(410, 510, 1.0)
    return reality(pid, "She’s anxious…", dict(eyes="wide", brows="sad", mouth="o"), arms, extra, 16,
                   dict(eyes="tired", brows="worried", mouth="flat"), True, "Feed.",
                   sfx(60, 330, "Cooker whistle!", 44, rot=-8))


def b2p5(pid):
    arms = s_arm(-78, 104, -140, -60) + s_arm(78, 104, 140, -60)
    extra = wall_clock(520, 300, 44, 4, 30) + SK("M 120 830 C 200 800 380 800 470 830 L 480 880 L 110 880 Z", 2.6, LIGHT)
    return reality(pid, "She woke up…", dict(eyes="open", brows="normal", mouth="o"), arms, extra, 22,
                   dict(eyes="tired", brows="worried", mouth="flat"), True, "Feed.")


def b2p6(pid):
    extra = (sweat(700, 380, 1.1) + sweat(900, 370, 1.0)
             + P("M 296 718 Q 300 740 294 752", 2.4, stroke="#8a857c"))
    return reality(pid, "And when she’s actually hungry?", dict(eyes="open", brows="raised", mouth="o"), "", extra, 31,
                   dict(eyes="tired", brows="worried", mouth="flat"), True, "Also feed.",
                   sfx(120, 420, "grumble…", 40, rot=-6, weight=400))


PANELS = [("1", b2p1), ("2", b2p2), ("3", b2p3), ("4", b2p4), ("5", b2p5), ("6", b2p6)]
