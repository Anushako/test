"""Episodes 2-4."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from kit import *
from panels import panel1


def cube(x, y, s=56, letter="A"):
    h = s / 2
    out = [SK(f"M {x-h} {y-h} L {x+h} {y-h} L {x+h} {y+h} L {x-h} {y+h} Z", 2.6, FILL)]
    out.append(SK(f"M {x-h} {y-h} L {x-h+14} {y-h-12} L {x+h+14} {y-h-12} L {x+h} {y-h} Z", 2.2, LIGHT, ghost=False))
    out.append(SK(f"M {x+h} {y-h} L {x+h+14} {y-h-12} L {x+h+14} {y+h-12} L {x+h} {y+h} Z", 2.2, MID, ghost=False))
    if letter == "A":
        out.append(P(f"M {x-10} {y+14} L {x} {y-14} L {x+10} {y+14} M {x-6} {y+4} L {x+6} {y+4}", 2.4))
    else:
        out.append(P(f"M {x-8} {y-14} L {x-8} {y+14} M {x-8} {y-14} Q {x+12} {y-12} {x-6} {y} Q {x+14} {y+4} {x-8} {y+14}", 2.4))
    return "".join(out)


def amma_phone_ear(sx):
    rot, flip = (-90, False) if sx > 0 else (90, True)
    return (tube2(sx * 168, 330, sx * 124, 98, 42, 34) + G(phone_shape(46, 96), sx * 100, 24, 1.0, rot=-14 * sx)
            + G(hand2(grip=True), sx * 124, 98, 1.0, rot=rot - 8 * sx, flip=flip))


def bowl():
    return SK("M -54 0 Q -52 44 0 46 Q 52 44 54 0 Z", 2.8, FILL) + E(0, 0, 54, 10, 2.6, LIGHT)


# ======================================================================= EPISODE 2: RAIN CHECK
def e2p2(pid):
    pal = Pal(pid)
    s = [floor(990), door(110, 160, 390, 1000), window(pid, 420, 190, 640, 440, "storm", curtains=False)]
    NX, NY, NS = 250, 400, 0.78
    s.append(G(nanna_full(pal, 860, dict(gaze=(7, 1), mouth="smile"), backpack=True), NX, NY, NS))
    s.append(keys(NX + 168 * NS, NY + 566 * NS, 0.9))
    hold, _ = amma_hold(pal, 830, 430, 0.8, -1, dict(gaze=(-3, 0), mouth="smile"),
                        dict(gaze=(-7, -7), brows="determined", mouth="flat"))
    s.append(hold)
    html = (caption(700, 56, 330, "Monday, 8:30 a.m.", 34)
            + balloon(46, 56, 500, "Bye bye, kanna! Nanna’s off to the Kondapur office.", 38, tail=(200, 10, 96)))
    return svg_wrap(pid, "".join(s)), html


def e2p3(pid):
    pal = Pal(pid)
    s = [floor(1000), door(80, 150, 380, 1000), frame_pic(470, 170, 610, 290, "family")]
    NX, NY, NS = 230, 440, 0.95
    s.append(G(nanna_full(pal, (1075 - NY) / NS, dict(gaze=(8, 2), brows="worried", mouth="talk"), backpack=True), NX, NY, NS))
    s.append(sweat(NX + 96 * NS, NY - 78 * NS, 1.2))
    arms = s_arm(-78, 104, -205, 46) + s_arm(78, 104, 176, 6)
    hold, (SX, SY, SS) = amma_hold(pal, 830, 420, 0.9, -1, dict(gaze=(-6, 5), brows="worried", mouth="flat"),
                                   dict(eyes="cry", brows="sad", mouth="wail"), sith_arms="none", sith_extra=arms)
    s.append(hold)
    for (dx, dy, r) in [(-140, -40, -30), (-170, 10, -70), (150, -60, 30), (150, -110, 60)]:
        s.append(tear(SX + dx * SS, SY + dy * SS, 1.3, r))
    html = (balloon(46, 56, 450, "Aww, don’t cry, kanna! Nanna will be back by evening!", 36, tail=(190, 10, 70))
            + burst2(500, 36, 540, 230, "WAAAAH!", 76, tip=(112, 462)))
    return svg_wrap(pid, "".join(s)), html


def e2p4(pid):
    pal = Pal(pid)
    s = [floor(960), window(pid, 470, 190, 700, 440, "storm"), sofa_back(90, 840, 560, 820, pal)]
    NX, NY, NS = 340, 520, 0.82
    s.append(G(nanna_bust(pal, 400) + tha_head(pal, gaze=(5, 6), brows="worried", mouth="talk"), NX, NY, NS))
    s.append(tube2(NX - 150 * NS, NY + 330 * NS, NX - 60, 770, 40 * NS, 34 * NS))
    s.append(tube2(NX + 150 * NS, NY + 330 * NS, NX + 60, 770, 40 * NS, 34 * NS))
    s.append(laptop_back(NX - 110, 640, NX + 110, 800))
    s.append(sofa_front(90, 840, 820, 950, pal))
    SX, SS = 610, 0.6
    SY = 830 - 272 * SS
    s.append(G(sithara_seated(pal) + sithara_head(pal, eyes="proud", mouth="smile"), SX, SY, SS))
    s.append(tear(SX - 56 * SS, SY + 48 * SS, 0.9))
    s.append(tear(SX + 58 * SS, SY + 54 * SS, 0.8))
    AX, AY, AS = 930, 420, 0.78
    g = (amma_ponytail(pal, 1) + amma_arm_down(pal, 1) + amma_body(pal, (1075 - AY) / AS)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1)
         + amma_head(pal, gaze=(-7, 5), brows="raised", mouth="flat")
         + tube2(-170, 330, -96, 250, 42, 36) + G(mug(), -58, 214, 1.1) + G(hand2(grip=True), -96, 250, 1.0, rot=-20))
    s.append(G(g, AX, AY, AS))
    html = (balloon(46, 220, 440, "Okay, okay… I’ll work from home today.", 36, tail=(260, 30, 46))
            + balloon(580, 56, 450, "She never cries when you leave…", 36, tail=(330, 20, 110)))
    return svg_wrap(pid, "".join(s)), html


def e2p5(pid):
    pal = Pal(pid)
    s = [floor(720), plant(960, 760, 0.9)]
    s.append(SK("M 60 600 L 820 600 L 820 730 L 60 730 Z", 3, MID))
    s.append(FILLONLY("M 60 600 L 820 600 L 820 730 L 60 730 Z", pal.hatch))
    band = (SK("M 130 452 L 750 452 L 750 540 L 130 540 Z", 2, "#efe8d6", ghost=False)
            + SK("M 130 452 L 372 452 L 372 492 L 130 492 Z", 2, "#3a3a3a", ghost=False)
            + SK("M 150 176 L 224 176 L 224 208 L 150 208 Z", 2, "#3a3a3a", ghost=False))
    s.append(tv(pid, 110, 140, 770, 560, news_scene(pid, 130, 160, 750, 540) + band))
    s.append(G(amma_bust(pal, 340, back=True) + amma_back_head(pal), 300, 730, 0.85))
    s.append(G(nanna_bust(pal, 340, back=True) + nanna_back_head(pal), 700, 720, 0.9))
    s.append(G(sithara_back_head(pal), 500, 810, 0.5))
    s.append(sofa_back(30, 1050, 870, 1070, pal))
    html = (caption(46, 50, 360, "Two hours later…", 34)
            + label(251, 472, "BREAKING NEWS", 24, color="#ffffff")
            + label(187, 192, "LIVE", 20, color="#ffffff")
            + label(440, 517, "KONDAPUR: HEAVY RAIN · TRAFFIC STUCK FOR 4+ HOURS", 21)
            + balloon(790, 210, 250, "I’d still be stuck in that!", 36, tail=(70, -100, 230)))
    return svg_wrap(pid, "".join(s)), html


def e2p6(pid):
    pal = Pal(pid)
    s = [floor(960), window(pid, 400, 150, 680, 400, "rain"), sofa_back(90, 990, 540, 820, pal)]
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 400)
               + amma_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(7, 6)), 290, 500, 0.85))
    s.append(G(nanna_bust(pal, 400) + tha_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(-7, 6)), 790, 490, 0.88))
    s.append(sofa_front(90, 990, 820, 950, pal))
    SX, SS = 540, 0.72
    SY = 830 - 272 * SS
    s.append(G(sithara_seated(pal) + sithara_head(pal, eyes="smirk", brows="smirk", mouth="smirk"), SX, SY, SS))
    for (x, y, r) in [(430, 560, 20), (660, 540, 16), (450, 700, 12), (640, 700, 11)]:
        s.append(sparkle(x, y, r, 2.4))
    for (x, y) in [(200, 360), (900, 350)]:
        s.append(sweat(x, y, 1.1))
    html = sfx(170, 240, "?!", 96, rot=-10) + sfx(830, 220, "!?", 96, rot=10)
    return svg_wrap(pid, "".join(s)), html


# ======================================================================= EPISODE 3: THE BANK CALL
def e3p2(pid):
    pal = Pal(pid)
    s = [floor(960), wall_clock(890, 340, 46, 3, 0), frame_pic(570, 300, 710, 420, "hills"),
         sofa_back(100, 980, 540, 810, pal)]
    AX, AY, AS = 400, 480, 0.9
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 390)
               + amma_head(pal, eyes="wide", brows="worried", mouth="gasp", gaze=(3, 0)) + amma_phone_ear(1), AX, AY, AS))
    s.append(sofa_front(100, 980, 810, 950, pal))
    s.append(cube(860, 786, 50, "B") + cube(872, 734, 46, "A"))
    SX, SS = 720, 0.62
    SY = 820 - 272 * SS
    g = (sithara_seated(pal, arms="none") + sithara_head(pal, gaze=(-8, -2), mouth="flat")
         + cube(0, 176, 60, "A") + s_arm(-78, 104, -34, 196) + s_arm(78, 104, 34, 196))
    s.append(G(g, SX, SY, SS))
    html = (caption(46, 56, 330, "Sunday afternoon.", 34)
            + pballoon(470, 56, 570, "Madam, I’m calling from your bank. Your account will be BLOCKED today!", 36,
                       tail=(70, -50, 240))
            + balloon(46, 200, 320, "Oh no! What should I do?", 36, tail=(240, 40, 60)))
    return svg_wrap(pid, "".join(s)), html


def e3p3(pid):
    pal = Pal(pid)
    s = [frame_pic(100, 220, 250, 340, "family"), sofa_back(60, 1020, 600, 930, pal)]
    AX, AY, AS = 730, 470, 1.0
    g = (amma_ponytail(pal, 1) + amma_bust(pal, 480) + amma_head(pal, gaze=(-6, 7), mouth="talk")
         + tube2(-168, 340, -128, 186, 42, 36) + G(phone_shape(64, 120, back=True), -122, 116, 1.0, rot=-8)
         + G(hand2(grip=True), -128, 186, 1.0, rot=84, flip=True))
    s.append(G(g, AX, AY, AS))
    s.append(sofa_front(60, 1020, 930, 1060, pal))
    SX, SS = 320, 0.85
    SY = 940 - 272 * SS
    s.append(G(sithara_seated(pal) + sithara_head(pal, eyes="smirk", gaze=(9, -3), brows="determined", mouth="flat"),
               SX, SY, SS))
    html = (pballoon(46, 56, 520, "Just tell me the OTP you got. Quickly, madam!", 36, tail=(470, 70, 330))
            + balloon(640, 130, 380, "It’s 4… 8… 2…", 38, tail=(90, -10, 110)))
    return svg_wrap(pid, "".join(s)), html


def e3p4(pid):
    pal = Pal(pid)
    s = [sofa_back(60, 1020, 620, 880, pal)]
    AX, AY, AS = 840, 480, 0.9
    g = (amma_ponytail(pal, 1) + amma_bust(pal, 450)
         + amma_head(pal, eyes="wide", brows="raised", mouth="gasp", gaze=(-8, -4))
         + arm_up_hand(-168, 330, -128, 110, -1, 1.0, grip=False))
    s.append(G(g, AX, AY, AS))
    s.append(sofa_front(60, 1020, 880, 1010, pal))
    SX, SS = 470, 0.78
    SY = 890 - 272 * SS
    arms = s_arm(-78, 104, -160, -70) + s_arm(78, 104, 108, 184)
    s.append(G(sithara_seated(pal, arms="none") + sithara_head(pal, gaze=(-8, -7), brows="determined", mouth="smug")
               + arms, SX, SY, SS))
    hx, hy = SX - 160 * SS, SY - 70 * SS
    s.append(P(f"M {hx-14} {hy-24} C {hx-50} {hy-220} 330 300 236 252", 2.4, op=0.6,
               extra=' stroke-dasharray="10 10"'))
    s.append(speed_lines(250, 270, 330, 330, 3, 18, 2.2, 0.6))
    s.append(G(phone_shape(44, 92), 200, 228, 1.1, rot=-40))
    html = (burst2(560, 40, 470, 210, "SITHARA!", 62, tip=(240, 330))
            + sfx(60, 520, "YOINK!", 76, rot=-10))
    return svg_wrap(pid, "".join(s)), html


def e3p5(pid):
    pal = Pal(pid)
    s = [frame_pic(110, 600, 240, 700, "hills")]
    AX, AY, AS = 250, 450, 0.95
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 700)
               + amma_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(9, 6)), AX, AY, AS))
    s.append(SK("M 480 274 Q 480 230 524 230 L 806 230 Q 850 230 850 274 L 850 966 Q 850 1010 806 1010 "
                "L 524 1010 Q 480 1010 480 966 Z", 3.4, HAIR))
    s.append(SK("M 498 262 L 832 262 L 832 982 L 498 982 Z", 2, "#f7f4ec", ghost=False))
    s.append(SK("M 630 240 L 700 240 L 700 252 L 630 252 Z", 1.6, INK, ghost=False))
    s.append(tube2(AX + 165 * AS, AY + 360 * AS, 486, 904, 44, 38))
    s.append(G(hand2(grip=True), 486, 904, 1.3, rot=-62))
    screen = (f'<div style="position: absolute; left: 498px; top: 262px; width: 334px; height: 600px; box-sizing: border-box; '
              f'padding: 40px 22px 0; display: flex; flex-direction: column; align-items: center; gap: 26px; '
              f'font-family: {FONT_D}; color: #1f1f1f">'
              f'<div style="background: #3a3a3a; color: #ffffff; border-radius: 999px; padding: 8px 20px; font-size: 26px">'
              f'Call ended · 00:47</div>'
              f'<div style="align-self: flex-start; margin-top: 30px; font-size: 22px; color: #5c5c5c; letter-spacing: 1px">'
              f'BNK-ALERT · now</div>'
              f'<div style="align-self: flex-start; margin-top: -14px; background: #efe8d6; border: 2px solid {INK}; '
              f'border-radius: 20px 20px 20px 4px; padding: 16px 18px; font-size: 30px; line-height: 1.15">'
              f'<b>4821</b> is your OTP to pay <b>₹49,999</b>. Do NOT share it with anyone, not even bank staff.</div>'
              f'</div>')
    html = balloon(46, 56, 400, "₹49,999?! That was a SCAM call!", 38, tail=(200, 10, 130)) + screen
    return svg_wrap(pid, "".join(s)), html


def e3p6(pid):
    pal = Pal(pid)
    s = [floor(980), window(pid, 700, 200, 900, 400, "clear"), plant(970, 970, 0.85)]
    AX, AY, AS = 380, 440, 0.92
    s.append(G(phone_shape(40, 84), AX - 166 * AS, AY + 566 * AS, 1.0, rot=6))
    extra = (G(toy_phone(1.0, rot=12), 116, -6) + s_arm(78, 104, 124, 44) + s_arm(-78, 104, -100, 182))
    hold, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="wide", brows="raised", mouth="agape", gaze=(7, 5)),
                                   dict(eyes="smirk", brows="smirk", mouth="smirk"), sith_arms="none", sith_extra=extra)
    s.append(hold)
    for (x, y, r) in [(SX - 120, SY - 40, 18), (SX + 150, SY + 60, 14), (SX - 110, SY + 120, 11)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(sweat(AX - 120, AY - 110, 1.1))
    html = sfx(150, 170, "?!", 96, rot=-10)
    return svg_wrap(pid, "".join(s)), html


# ======================================================================= EPISODE 4: NANNA'S FAMOUS PAPPU
def jar_lbl(cx, ybase, text, w=90, h=120, size=22, rot=0):
    x, y = jar_label_pos(cx, ybase, w, h)
    return label(x, y, text, size, rot=rot)


def e4p2(pid):
    pal = Pal(pid)
    CT = 760
    s = [tiles(300, CT), shelf(690, 1010, 430), jar(780, 430), jar(910, 430)]
    NX, NY, NS = 380, 400, 0.95
    s.append(G(nanna_bust(pal, 420) + apron(420) + tha_head(pal, gaze=(6, 4), mouth="talk"), NX, NY, NS))
    s.append(counter(CT, pal))
    s.append(hob(470, 750, CT))
    s.append(P("M 572 566 L 646 672", 7))
    s.append(pot(610, CT - 24, 230, 105))
    s.append(P("M 572 566 L 612 624", 7))
    s.append(tube2(NX + 165 * NS, NY + 330 * NS, 556, 552, 40 * NS, 34 * NS))
    s.append(G(hand2(grip=True), 556, 552, NS, rot=58))
    SX, SY, SS = 860, 630, 0.6
    s.append(high_chair_back(SX, SY, SS))
    s.append(G(sithara_seated(pal) + sithara_head(pal, gaze=(-8, -3), mouth="flat"), SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    html = (balloon(46, 56, 560, "Ammamma is coming for lunch! Time for Nanna’s famous tomato pappu!", 36, tail=(300, 0, 46))
            + caption(700, 56, 320, "Saturday morning.", 34)
            + jar_lbl(780, 430, "SALT") + jar_lbl(910, 430, "SUGAR", size=20))
    return svg_wrap(pid, "".join(s)), html


def e4p3(pid):
    pal = Pal(pid)
    CT = 880
    s = [tiles(300, CT), shelf(620, 900, 360), jar(720, 360)]
    s.append(E(840, 356, 44, 7, 2, "none", op=0.6))
    NX, NY, NS = 320, 410, 1.0
    s.append(G(nanna_bust(pal, 500) + apron(500) + tha_head(pal, eyes="happy", brows="raised", mouth="talk"), NX, NY, NS))
    s.append(jar(190, 720, 96, 140))
    s.append(arm_up_hand(150, 880, 186, 762, -1, 1.0))
    s.append(counter(CT, pal))
    s.append(hob(600, 880, CT))
    s.append(pot(730, CT - 24, 220, 100))
    s.append(tube2(NX + 165, NY + 350, 560, 650, 40, 34))
    s.append(P("M 596 650 L 676 674", 6))
    s.append(E(694, 680, 26, 13, 2.6, FILL))
    s.append(SK("M 672 676 Q 694 656 716 676 Z", 1.8, "#ffffff", ghost=False))
    for (x, y) in [(704, 704), (712, 724), (700, 738), (716, 750), (708, 768)]:
        s.append(C(x, y, 3, w=1.2, fill="#ffffff"))
    s.append(G(hand2(grip=True), 560, 650, 1.0, rot=12))
    for (x, y, sc) in [(70, 250, 1.0), (130, 205, 0.8), (190, 250, 0.9), (470, 230, 0.85)]:
        s.append(note(x, y, sc))
    SX, SY, SS = 940, 640, 0.55
    s.append(high_chair_back(SX, SY, SS))
    s.append(G(sithara_seated(pal) + sithara_head(pal, gaze=(-9, 0), brows="smirk", mouth="flat"), SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    html = (sfx(54, 96, "La la laaa~", 56, rot=-6, weight=400)
            + jar_lbl(720, 360, "SALT") + jar_lbl(190, 720, "SUGAR", 96, 140, 26))
    return svg_wrap(pid, "".join(s)), html


def e4p4(pid):
    pal = Pal(pid)
    CT = 800
    s = [tiles(300, CT), counter(CT, pal)]
    NX, NY, NS = 300, 440, 1.0
    s.append(G(nanna_bust(pal, 640) + apron(640) + tha_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(8, 2)),
               NX, NY, NS))
    for (x, y, r) in [(262, 380, 9), (338, 428, 8), (350, 366, 6), (236, 456, 7), (318, 520, 9), (250, 600, 10)]:
        s.append(blob(x, y, r, seed=x * 7 + y))
    s.append(tube2(NX + 165, NY + 350, 560, 660, 42, 36))
    s.append(P("M 600 656 L 680 646", 5))
    s.append(E(700, 644, 24, 12, 2.4, FILL))
    s.append(G(hand2(grip=True), 560, 660, 1.0, rot=-8))
    SX, SY, SS = 820, 600, 0.75
    s.append(high_chair_back(SX, SY, SS))
    arms = s_arm(-78, 104, -100, 182) + s_arm(78, 104, 204, 130)
    s.append(G(sithara_seated(pal, arms="none") + sithara_head(pal, eyes="squeeze", brows="determined", mouth="spit"),
               SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    s.append(G(arms, SX, SY, SS))
    for k, (x, y, r) in enumerate([(738, 640, 7), (704, 622, 8), (664, 600, 7), (618, 578, 9), (566, 556, 7),
                                   (510, 534, 8), (456, 510, 6), (700, 596, 5), (640, 572, 5)]):
        s.append(blob(x, y, r, seed=k * 13))
    s.append(P("M 970 760 C 1000 680 1000 600 980 540", 2.4, op=0.6, extra=' stroke-dasharray="10 10"'))
    s.append(G(bowl(), 968, 500, 1.0, rot=160))
    for (x, y, r) in [(930, 450, 12), (990, 430, 10), (960, 410, 8), (1010, 470, 9)]:
        s.append(blob(x, y, r, seed=x + y))
    html = (balloon(46, 56, 420, "First taste for my princess!", 36, tail=(200, 20, 100))
            + sfx(420, 250, "PTOOO!", 84, rot=-8)
            + sfx(760, 380, "SPLAT!", 60, rot=12))
    return svg_wrap(pid, "".join(s)), html


def e4p5(pid):
    pal = Pal(pid)
    CT = 860
    s = [tiles(300, CT), shelf(60, 300, 380), jar(150, 380)]
    s.append(E(250, 376, 40, 7, 2, "none", op=0.6))
    s.append(counter(CT, pal))
    NX, NY, NS = 440, 470, 1.0
    s.append(G(nanna_bust(pal, 600) + apron(600, stains=True)
               + tha_head(pal, eyes="wide", brows="alarm", mouth="bleh", gaze=(8, -2)), NX, NY, NS))
    for (x, y, r) in [(404, 412, 7), (486, 456, 6), (372, 480, 7)]:
        s.append(blob(x, y, r, seed=x + y))
    s.append(jar(706, 600, 110, 160))
    s.append(arm_up_hand(605, 810, 700, 652, 1, 1.1))
    s.append(sweat(320, 330, 1.2))
    s.append(sweat(580, 320, 1.0))
    html = (balloon(46, 56, 500, "BLEH! Wait… is this SUGAR?!", 38, tail=(330, 40, 130))
            + sfx(640, 60, "DING DONG!", 56, rot=6)
            + balloon(700, 160, 330, "Alludu! I’m heeere!", 36, tail=(290, 40, 40))
            + jar_lbl(150, 380, "SALT") + jar_lbl(706, 600, "SUGAR", 110, 160, 32))
    return svg_wrap(pid, "".join(s)), html


def e4p6(pid):
    pal = Pal(pid)
    CT = 860
    s = [tiles(300, CT), shelf(690, 1010, 400), jar(790, 400, 90, 150), jar(920, 400, 90, 150)]
    s.append(G(SK("M -38 -20 L 38 -20 L 38 20 L -38 20 Z", 2, "#efe8d6", ghost=False), 922, 376, 1.0, rot=-6))
    NX, NY, NS = 360, 480, 0.95
    s.append(G(nanna_bust(pal, 420) + apron(420, stains=True) + tha_head(pal, gaze=(8, 4), brows="raised", mouth="flat"),
               NX, NY, NS))
    s.append(counter(CT, pal))
    s.append(pot(150, CT - 24 + 24, 190, 95))
    for (x, y, sc) in [(250, 360, 1.1), (474, 380, 1.0), (240, 460, 0.8)]:
        s.append(sweat(x, y, sc))
    SX, SY, SS = 820, 640, 0.72
    s.append(high_chair_back(SX, SY, SS))
    s.append(G(sithara_seated(pal) + sithara_head(pal, eyes="smirk", brows="smirk", mouth="smirk"), SX, SY, SS))
    s.append(high_chair_tray(SX, SY, SS))
    for (x, y, r) in [(SX - 120, SY - 30, 18), (SX + 120, SY + 30, 14), (SX - 100, SY + 120, 10)]:
        s.append(sparkle(x, y, r, 2.4))
    html = (caption(46, 46, 400, "One crazy hour later…", 34)
            + balloon(46, 150, 470, "Wah! Perfect pappu, alludu!", 38, tail=(40, -50, 40))
            + sfx(480, 300, "?!", 80, rot=8)
            + jar_lbl(790, 400, "SALT", 90, 150) + jar_lbl(920, 400, "SUGAR", 90, 150, 20)
            + label(922, 376, "NOT SALT!", 15, rot=-6))
    return svg_wrap(pid, "".join(s)), html


def cover(name, cw):
    return lambda pid: panel1(pid, name, cw)


EPISODES = {
    "E2-Rain-Check": [("P1", cover("Rain Check", 380)), ("P2", e2p2), ("P3", e2p3), ("P4", e2p4), ("P5", e2p5),
                      ("P6", e2p6)],
    "E3-The-Bank-Call": [("P1", cover("The Bank Call", 420)), ("P2", e3p2), ("P3", e3p3), ("P4", e3p4), ("P5", e3p5),
                         ("P6", e3p6)],
    "E4-Nannas-Famous-Pappu": [("P1", cover("Nanna’s Famous Pappu", 520)), ("P2", e4p2), ("P3", e4p3), ("P4", e4p4),
                               ("P5", e4p5), ("P6", e4p6)],
}
