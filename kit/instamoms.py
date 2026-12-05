"""Nobody told me my best friends would be moms I've never met.
Anusha's idea: Instagram mom accounts become the friends we never had (sees something weird in baby,
gets scared, insta moms say it's normal). Generic phone feed: no app logo, no real app UI, no handles.
The 'weird thing' is harmless (2 a.m. hiccups); nothing suggests skipping the doctor."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from gas import (headboard, pillow, blanket, amma_lying, nanna_lying, sith_lying_front, NANNA_SLEEP,
                 BLANKET_WIDE, AXP, AYP, ASP, NXP, NYP, NSP, SXP, SYP, SSP)

TINT = 0.16


def bedroom(pid, hh=2, mm=0):
    return (floor(900) + night_window(pid, 760, 130, 960, 310) + wall_clock(650, 300, 40, hh, mm) + headboard())


def glow(x0, y0, x1, y1, spread=120, op=0.32):
    """Soft light cone from a phone screen (x0..x1 at y0) widening towards y1."""
    d = f"M {x0} {y0} L {x1} {y0} L {x1+spread} {y1} L {x0-spread} {y1} Z"
    return f'<path d="{d}" fill="#fffbe8" opacity="{op}"></path>'


def phone_big(x0, y0, x1, y1):
    out = [SK(f"M {x0+30} {y0} L {x1-30} {y0} Q {x1} {y0} {x1} {y0+30} L {x1} {y1-30} Q {x1} {y1} {x1-30} {y1} "
              f"L {x0+30} {y1} Q {x0} {y1} {x0} {y1-30} L {x0} {y0+30} Q {x0} {y0} {x0+30} {y0} Z", 3.4, HAIR)]
    out.append(SK(f"M {x0+16} {y0+40} L {x1-16} {y0+40} L {x1-16} {y1-40} L {x0+16} {y1-40} Z", 2, "#fdfcf8", ghost=False))
    out.append(E((x0 + x1) / 2, y0 + 20, 20, 5, 1.6, "#8a857c"))
    return "".join(out)


def post_card(x, y, w, text, size=30):
    """HTML comment card with a round avatar."""
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; box-sizing: border-box; '
            f'padding: 14px 18px 14px 74px; background: #ffffff; border: 2.5px solid {INK}; border-radius: 22px; '
            f'font-family: {FONT_D}; font-size: {size}px; line-height: 1.12; color: #1f1f1f">'
            f'<div style="position: absolute; left: 14px; top: 12px; width: 46px; height: 46px; border-radius: 50%; '
            f'border: 2.5px solid {INK}; background: #d9d4c9; box-sizing: border-box"></div>{text}</div>')


def feed(x, y, w, texts, size=31):
    cards = "".join(post_card(0, 0, w, t, size).replace("position: absolute; left: 0px; top: 0px;",
                                                         "position: relative; margin-bottom: 26px;")
                    for t in texts)
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px">{cards}</div>'


def amma_sitting_up(pal, x, y, s, head_kw):
    return G(amma_ponytail(pal, -1) + amma_bust(pal, 420) + amma_head(pal, **head_kw) + messy(), x, y, s)


NANNA_HALF = (P("M -48 6 Q -34 16 -20 6", 3.4)                                      # left eye shut
              + C(34, 6, 7, w=1, fill=INK) + P("M 20 -2 Q 34 -8 48 -2", 3)              # right eye barely open
              + P("M -12 76 Q 0 72 12 76", 2.6))


# ------------------------------------------------------------------ panels
def m1(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 2, 0)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(nanna_lying(pal, NXP, NYP, NSP, dict(eyes="none", brows="normal", mouth="none"), rot=6,
                         extra=NANNA_SLEEP))
    s.append(sith_lying_front(pal, SXP, SYP, SSP, dict(eyes="sleep", mouth="o")))
    s.append(amma_sitting_up(pal, 270, 440, 0.82, dict(eyes="wide", brows="worried", mouth="gasp", gaze=(9, 8))))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    s.append(sweat(372, 330, 1.1) + sweat(166, 360, 0.9))
    s.append(night(TINT))
    html = (caption(46, 46, 680, "Nobody told me my best friends would be moms I’ve never met.", 40)
            + sfx(560, 520, "hic!", 40, rot=-10, weight=400)
            + sfx(610, 460, "HIC!", 56, rot=-6)
            + sfx(470, 470, "hic!", 36, rot=8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def m2(pid):
    pal = Pal(pid)
    s = [floor(960)]
    s.append(night_window(pid, 90, 140, 290, 320))
    AX, AY, AS = 270, 600, 1.05
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 440)
               + amma_head(pal, eyes="wide", brows="raised", mouth="flat", gaze=(10, 4)) + messy(), AX, AY, AS))
    px0, py0, px1, py1 = 520, 150, 960, 1000
    s.append(night(TINT))
    s.append(phone_big(px0, py0, px1, py1))
    s.append(f'<path d="M {px0} 260 L {px0} 900 L 340 760 L 330 430 Z" fill="#fffbe8" opacity="0.28"></path>')
    html = (caption(46, 46, 300, "2:07 a.m.", 38)
            + feed(552, 214, 376, ["Mine did that too! 🙋‍♀️", "Hiccups at 2 a.m.? Totally normal 🙌",
                                   "Welcome to the club, babe 😂", "Ours too, every night this week 🫶",
                                   "Same here! Go back to sleep, mama ❤️"], size=34)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def m3(pid):
    pal = Pal(pid)
    s = [bedroom(pid, 2, 20)]
    s.append(pillow(300, 672, 168, 50) + pillow(780, 672, 168, 50))
    s.append(amma_lying(pal, AXP, AYP, ASP, dict(eyes="closed", brows="normal", mouth="smile"), rot=-6))
    s.append(nanna_lying(pal, NXP, NYP, NSP, dict(eyes="none", brows="normal", mouth="none", gaze=(-8, 0)), rot=6,
                         extra=NANNA_HALF))
    s.append(sith_lying_front(pal, SXP, SYP, SSP, dict(eyes="sleep", mouth="smile")))
    s.append(blanket(BLANKET_WIDE, (850, 930, 1010), 80, 1000))
    # phone on Amma's chest, screen glowing
    ph = (SK("M -44 -22 L 44 -22 L 44 22 L -44 22 Z", 2.6, HAIR) + SK("M -36 -15 L 36 -15 L 36 15 L -36 15 Z", 1.6, "#fdfcf8", ghost=False))
    s.append(G(ph, 300, 790, 1.0, rot=-8))
    s.append(night(TINT))
    s.append('<path d="M 262 776 L 338 770 L 380 650 L 220 660 Z" fill="#fffbe8" opacity="0.35"></path>')
    html = (balloon(46, 220, 400, "Goodnight, besties.", 38, tail=(240, 10, 110), pad="24px 30px")
            + balloon(630, 330, 400, "Who are you talking to?", 36, tail=(160, 8, 120), pad="24px 30px")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", m1), ("2", m2), ("3", m3)]
