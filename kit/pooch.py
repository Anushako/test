"""Nobody told me: the mom pooch (Anusha's idea: the stomach's memoir of the baby; it stays a long time)."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart, DENIM

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


def pooch_body(pal, b=640, pooch=1.0):
    """amma_body, but the tee rides up a little over a soft round tummy."""
    out = []
    jeans = (f"M -122 400 C -124 520 -126 {b-60} -128 {b} L -8 {b} L 0 560 L 8 {b} "
             f"L 128 {b} C 126 {b-60} 124 520 122 400 Z")
    out.append(SK(jeans, 3, DENIM))
    out.append(FILLONLY(jeans, pal.fine))
    out.append(P(f"M -112 490 C -116 {b-80} -118 {b-40} -120 {b} M 112 490 C 116 {b-80} 118 {b-40} 120 {b}",
                 1.3, op=0.7))
    out.append(P("M -124 452 Q 0 474 124 452", 2.4))            # waistband
    out.append(P("M -112 476 Q -84 488 -70 466 M 112 476 Q 84 488 70 466", 1.8))  # pockets
    out.append(P("M 0 500 L 0 560", 2))
    out.append(P("M -6 500 C -8 536 6 548 18 544", 1.5, op=0.8))
    # tummy peeking out between tee hem and waistband
    d = 34 * pooch
    tum = (f"M -100 400 L -100 430 C -104 {454+d*0.5:.0f} -64 {470+d:.0f} 0 {472+d:.0f} "
           f"C 64 {470+d:.0f} 104 {454+d*0.5:.0f} 100 430 L 100 400 Z")
    out.append(SK(tum, 3, FILL))
    out.append(P(f"M -5 {446+d*0.6:.0f} Q 0 {454+d*0.6:.0f} 5 {446+d*0.6:.0f}", 2))   # navel
    out.append(P(f"M -70 {458+d*0.7:.0f} Q -40 {474+d*0.9:.0f} -10 {476+d*0.9:.0f}", 1.3, op=0.5))
    # neck
    out.append(FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL))
    out.append(SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8))
    # tee: hem rides up in the middle, sides round out a touch over the tummy
    tee = ("M -32 132 C -82 138 -112 150 -126 178 C -134 270 -146 360 -150 440 "
           "Q -112 452 -76 438 Q 0 404 76 438 Q 112 452 150 440 C 146 360 134 270 126 178 "
           "C 112 150 82 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(tee, 3, FILL))
    out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
    out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
    out.append(P("M -96 330 Q -116 380 -100 424 M 96 330 Q 116 380 100 424", 1.3, op=0.55))
    out.append(SK(_heart(52, 240, 18), 2.2, LIGHT, ghost=False))
    return "".join(out)


def amma_standing(pal, AX, AY, AS, head_kw, pooch=1.0, tired=False):
    b = (1075 - AY) / AS
    g = (amma_ponytail(pal, 1) + amma_arm_down(pal, -1) + amma_arm_down(pal, 1) + pooch_body(pal, b, pooch)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + amma_head(pal, **head_kw))
    if tired:
        g += messy()
    return G(g, AX, AY, AS)


def amma_holding(pal, AX, AY, AS, head_kw, sith_head_kw, sith_arms="", tired=False, sx=1, sxoff=190,
                 seated_arms="none", pooch=1.0):
    """Amma (pooch body) with Sithara on her hip; Sithara-local extras in sith_arms."""
    SX = AX + sx * sxoff * AS
    SY = AY + 232 * AS
    SS = 0.8 * AS
    lap = SY + 232 * SS
    edge = SX - sx * 94 * SS
    wrist = SX + sx * (94 * SS - 68 * AS)
    b = (1075 - AY) / AS
    grp = (amma_ponytail(pal, -sx) + amma_arm_down(pal, -sx)
           + amma_upper_arm_hold(pal, sx, (lap - AY) / AS) + pooch_body(pal, b, pooch)
           + amma_sleeve(pal, -1) + amma_sleeve(pal, 1))
    head = amma_head(pal, **head_kw) + (messy() if tired else "")
    s = [G(grp, AX, AY, AS), G(head, AX, AY, AS)]
    s.append(G(sithara_seated(pal, arms=seated_arms), SX, SY, SS))
    s.append(G(sithara_head(pal, **sith_head_kw) + sith_arms, SX, SY, SS))
    s.append(tube2(edge - sx * 14 * AS, lap + 4 * AS, wrist, lap, 44 * AS, 38 * AS))
    s.append(G(hand2(grip=True), wrist, lap, AS, rot=25 * sx, flip=sx < 0))
    return "".join(s), (SX, SY, SS)


def room(pid, plant_on=True):
    s = [floor(900)]
    s.append(frame_pic(110, 250, 290, 400, "family"))
    if plant_on:
        s.append(plant(930, 900, 0.95))
    return "".join(s)


AX, AY, AS = 540, 300, 0.95


def pp1(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(amma_standing(pal, AX, AY, AS, dict(eyes="wide", brows="raised", mouth="flat", gaze=(0, 12)), pooch=1.15))
    for (x, y, r) in [(330, 690, 14), (750, 700, 12)]:
        s.append(sparkle(x, y, r, 2.2))
    html = (caption(46, 46, 700, "Nobody told me the bump doesn’t leave with the baby.", 40)
            + sfx(760, 190, "?", 110, rot=8)
            + label(540, 992, "Day 1.", 72, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def pp2(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(amma_standing(pal, AX, AY, AS, dict(eyes="squeeze", brows="worried", mouth="grimace"), pooch=0.6))
    s.append(sweat(690, 230, 1.1) + sweat(395, 250, 1.0))
    html = (caption(46, 46, 420, "6 months later.", 40)
            + sfx(735, 360, "*sucks in*", 46, rot=-6, weight=400)
            + label(540, 992, "Still here.", 72, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def pp3(pid):
    pal = Pal(pid)
    s = [room(pid)]
    ax = 480
    s.append(amma_standing(pal, ax, AY, AS, dict(eyes="tired", brows="worried", mouth="flat", gaze=(6, 10)),
                           pooch=1.15, tired=True))
    SX, SS = 655, 0.85
    SY = 1035 - 365 * SS
    hx, hy = (548 - SX) / SS, (752 - SY) / SS          # hand on the tummy, Sithara-local
    arms = s_arm(-78, 104, hx, hy) + s_arm(78, 104, 98, 176)
    s.append(G(sithara_seated(pal, arms="none") + arms
               + sithara_head(pal, eyes="open", mouth="smile", gaze=(-8, -6)), SX, SY, SS))
    for (dx, dy) in [(-34, -30), (-44, -6)]:
        s.append(P(f"M {548+dx} {752+dy} q -12 -6 -18 -16", 2.4))
    html = (caption(46, 46, 440, "18 months later.", 40)
            + sfx(705, 575, "pat pat", 50, rot=-10)
            + label(285, 992, "Still. Here.", 72, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def pp4(pid):
    pal = Pal(pid)
    s = [room(pid)]
    g, _ = amma_holding(pal, AX, AY, AS, dict(eyes="closed", brows="normal", mouth="smile", gaze=(4, 6)),
                        dict(eyes="sleep", mouth="paci"), seated_arms="sides", pooch=1.15)
    s.append(g)
    for (x, y, r) in [(300, 560, 16), (860, 470, 14), (820, 300, 10)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 760, "Turns out my stomach is writing a memoir about her.", 40)
            + label(520, 992, "It’s a very long book.", 60, color=INK, font=FONT_T, extra=SHADOW)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", pp1), ("2", pp2), ("3", pp3), ("4", pp4)]
