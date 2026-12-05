"""Nobody told me pregnancy comes with a free gift: back pain. (Anusha's idea, postpartum angle)"""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart, DENIM
from washroom import sith_floor, block

RIBBON = "#9a958c"


# ------------------------------------------------------------------ props
def gift(x, y, w=300, h=230):
    """Wrapped gift box, bottom-centre at (x, y)."""
    x0, x1, yt = x - w / 2, x + w / 2, y - h
    out = [SK(f"M {x0} {y} L {x1} {y} L {x1} {yt} L {x0} {yt} Z", 3.2, "#f3f0e8")]
    out.append(SK(f"M {x0-14} {yt} L {x1+14} {yt} L {x1+14} {yt-46} L {x0-14} {yt-46} Z", 3, "#e6e1d5"))
    out.append(SK(f"M {x-20} {y} L {x+20} {y} L {x+20} {yt-46} L {x-20} {yt-46} Z", 2.4, RIBBON, ghost=False))
    for k in range(5):
        out.append(C(x0 + 40 + k * 55, yt + 60 + (k % 2) * 70, 10, w=1.6, fill=LIGHT))
    # bow
    out.append(SK(f"M {x} {yt-46} C {x-90} {yt-140} {x-140} {yt-60} {x} {yt-46} Z", 3, RIBBON))
    out.append(SK(f"M {x} {yt-46} C {x+90} {yt-140} {x+140} {yt-60} {x} {yt-46} Z", 3, RIBBON))
    out.append(C(x, yt - 50, 18, w=2.8, fill=RIBBON))
    # tag on a string
    out.append(P(f"M {x+20} {yt-40} Q {x+120} {yt-10} {x+150} {yt+40}", 2))
    out.append(G(SK("M -70 -32 L 70 -32 L 70 32 L -70 32 L -90 0 Z", 2.8, "#ffffff", ghost=False)
                 + C(-72, 0, 5, w=1.6, fill="none"), x + 200, yt + 70, 1.0, rot=14))
    return "".join(out)


def jeans(pal, b):
    j = (f"M -122 400 C -124 520 -126 {b-60} -128 {b} L -8 {b} L 0 540 L 8 {b} "
         f"L 128 {b} C 126 {b-60} 124 520 122 400 Z")
    return (SK(j, 3, DENIM) + FILLONLY(j, pal.fine) + P("M 0 452 L 0 540", 2)
            + P(f"M -112 470 C -116 {b-80} -118 {b-40} -120 {b} M 112 470 C 116 {b-80} 118 {b-40} 120 {b}", 1.3, op=0.7)
            + P("M -112 456 Q -82 470 -66 446 M 112 456 Q 82 470 66 446", 1.8))


def torso(pal):
    out = [FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL), SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8)]
    tee = ("M -32 132 C -82 138 -112 150 -126 178 C -134 270 -138 370 -146 452 "
           "Q -72 470 0 462 Q 72 470 146 452 C 138 370 134 270 126 178 "
           "C 112 150 82 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(tee, 3, FILL))
    out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
    out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
    out.append(SK(_heart(52, 240, 18), 2.2, LIGHT, ghost=False))
    return "".join(out)


def tilt(content, px, py, deg):
    return f'<g transform="rotate({deg} {px} {py})">{content}</g>'


# ------------------------------------------------------------------ panels
def b1(pid):
    pal = Pal(pid)
    s = [floor(920), frame_pic(120, 200, 290, 340, "family")]
    s.append(gift(720, 960, 330, 250))
    for (x, y, r) in [(520, 560, 16), (930, 500, 18), (560, 820, 12), (980, 760, 14)]:
        s.append(sparkle(x, y, r, 2.6))
    g, _ = amma_hold(pal, 250, 460, 0.74, 1, dict(eyes="open", brows="raised", mouth="flat", gaze=(10, 2)),
                     dict(eyes="open", mouth="smile", gaze=(9, 0)))
    s.append(g)
    html = (caption(46, 46, 900, "Nobody told me pregnancy comes with a free gift.", 42)
            + label(918, 781, "BACK PAIN", 26, rot=14, font=FONT_T)
            + burst2(800, 210, 250, 150, "FREE!", 44, seed=4)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def b2(pid):
    pal = Pal(pid)
    s = [floor(920), wall_clock(880, 220, 44, 6, 0), frame_pic(120, 200, 290, 340, "family")]
    AX, AY, AS = 520, 440, 0.82
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="tired", brows="worried", mouth="grimace", gaze=(4, 4)),
                                dict(eyes="open", mouth="smile", gaze=(-6, -4)))
    g += G(messy(), AX, AY, AS)
    s.append(tilt(g, AX, 1060, -11))
    # strain lines at the lower back, a heavy-weight arrow on the hip
    for a in (150, 175, 200):
        r = math.radians(a)
        s.append(P(f"M {AX-150+40*math.cos(r):.0f} {800+40*math.sin(r):.0f} L {AX-150+72*math.cos(r):.0f} {800+72*math.sin(r):.0f}", 2.6))
    s.append(sweat(AX - 130, AY - 70, 1.1))
    html = (caption(46, 46, 620, "11 kg. On one hip. All. Day.", 42)
            + sfx(150, 720, "creak", 54, rot=-8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def b3(pid):
    pal = Pal(pid)
    s = [floor(920)]
    AX, AY, AS = 400, 420, 0.82
    b = (1075 - AY) / AS
    PIV = (0, 440)
    # hand on the lower back (frame-left arm), the other reaching for the toy
    back_hand = (tube2(-160, 280, -150, 400, 42, 36)
                 + G(hand2(grip=True), -150, 420, 1.0, rot=20, flip=True))
    reach = tube2(152, 280, 166, 560, 42, 34) + G(hand2(grip=False), 166, 566, 1.0, rot=-90, flip=True)
    upper = (amma_ponytail(pal, 1) + back_hand + reach + torso(pal) + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
             + amma_head(pal, eyes="squeeze", brows="worried", mouth="grimace") + messy())
    body = jeans(pal, b) + tilt(upper, PIV[0], PIV[1], 30)
    s.append(G(body, AX, AY, AS))
    # the toy, just out of reach
    s.append(block(500, 1035, 50, "star"))
    # pain burst at the lower back
    bx, by = AX - 40, AY + 450 * AS
    for a in range(0, 360, 45):
        r = math.radians(a)
        s.append(P(f"M {bx+28*math.cos(r):.0f} {by+28*math.sin(r):.0f} L {bx+52*math.cos(r):.0f} {by+52*math.sin(r):.0f}", 2.6))
    # Sithara on the floor, waiting for her toy
    s.append(sith_floor(pal, 880, 760, 0.6, dict(eyes="open", brows="raised", mouth="o", gaze=(-9, 2))))
    html = (sfx(100, 560, "CRACK!", 64, rot=-10)
            + balloon(560, 60, 400, "I live here now.", 44, tail=(110, -40, 150))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", b1), ("2", b2), ("3", b3)]
