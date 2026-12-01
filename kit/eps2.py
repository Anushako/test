"""Episodes 5-6: Nap Time, Monkey Business."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from kit2 import *
from panels import panel1


def cover(name, cw):
    return lambda pid: panel1(pid, name, cw)


# ======================================================================= EPISODE 5: NAP TIME
def crib_scene(pal, pid, head_kw, clues=False):
    s = [crib_back(560, 1000, 600, 760, pal)]
    s.append(sithara_lying(pal, 640, 716, 0.55, head_kw, clues))
    s.append(crib_front(560, 1000, 600, 800, pal, gap=(590, 700)))
    return "".join(s)


def street_far(pal, pid, x0, y0, x1, y1, crowd=False):
    """Outside view: road sloping from upper-right to lower-left."""
    s = [FILLONLY(f"M {x0} {y0} L {x1} {y1} L {x0} {y1} Z", "#f6f2ea")]
    s.append(cloud(x0 + 160, y0 + 60, 0.5))
    for (bx, bw, bt) in [(x0 + 20, 120, 230), (x0 + 150, 100, 200), (x0 + 270, 140, 250), (x0 + 430, 110, 210),
                         (x0 + 560, 120, 240)]:
        s.append(SK(f"M {bx} {y1} L {bx} {y0+bt-110} L {bx+bw} {y0+bt-110} L {bx+bw} {y1} Z", 2, "#ece7dc", ghost=False))
    road = f"M {x1} {y0+220} L {x1} {y0+300} L {x0} {y1} L {x0} {y1-80} Z"
    s.append(SK(road, 2.4, ROAD, ghost=False))
    for k in range(5):
        fx = x1 - 60 - k * 130
        fy = y0 + 260 + (x1 - fx) * 200 / (x1 - x0)
        s.append(P(f"M {fx} {fy} L {fx-50} {fy+18}", 3, stroke="#ffffff"))
    return "".join(s)


def e5p2(pid):
    pal = Pal(pid)
    s = [floor(900), window(pid, 640, 170, 900, 420, "clear")]
    s.append(SK("M 62 152 L 398 152 L 398 900 L 62 900 Z", 3, FILL))
    s.append(SK("M 80 170 L 380 170 L 380 900 L 80 900 Z", 2.6, "#8a857c", ghost=False))
    s.append(FILLONLY("M 80 170 L 380 170 L 380 900 L 80 900 Z", pal.hatch))
    s.append(door_panel(300, 170, 380, 900, knob_left=True))
    AX, AY, AS = 200, 430, 0.82
    g = (amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + amma_body(pal, (900 - AY) / AS + 40)
         + amma_sleeve(pal, -1) + amma_sleeve(pal, 1) + amma_head(pal, gaze=(7, 5), mouth="smile")
         + arm_up_hand(168, 330, 128, 168, 1, 1.0))
    s.append(G(g, AX, AY, AS))
    s.append(crib_scene(pal, pid, dict(eyes="sleep", mouth="paci")))
    html = (caption(700, 56, 300, "2 p.m. Nap time.", 34)
            + balloon(46, 60, 400, "Sweet dreams, kanna…", 36, tail=(160, 20, 150)))
    return svg_wrap(pid, "".join(s)), html


def e5p3(pid):
    pal = Pal(pid)
    s = [floor(900)]
    s.append(door(40, 170, 220, 900))
    outside = street_far(pal, pid, 300, 140, 840, 640)
    outside += G(tanker_side(pal), 500, 566, 0.42, flip=True)
    outside += speed_lines(600, 520, 700, 490, 4, 14, 2, 0.6)
    outside += tiny_runner(600, 520, 0.8)
    outside += G(veg_cart(-120, 120, 0, pal, 40) + tiny_runner(-40, -10, 0.9), 360, 610, 0.5)
    s.append(window_open(pid, 300, 140, 840, 640, outside))
    s.append(crib_back(900, 1110, 640, 780, pal))
    s.append(SK("M 920 780 C 940 740 1000 730 1060 760 L 1060 780 Z", 2.6, FILL))
    s.append(pacifier(960, 762, 0.8))
    s.append(crib_front(900, 1110, 640, 820, pal))
    SX, SS = 772, 0.58
    SY = 674 - 366 * SS
    s.append(G(sithara_back_standing(pal, wind=-1), SX, SY, SS))
    html = (caption(46, 46, 520, "The moment the door clicks shut…", 34)
            + sfx(70, 330, "click", 44, rot=-8, weight=400)
            + label(504, 509, "WATER", 14)
            + balloon(470, 322, 190, "STOP! STOP!", 22, tail=(120, 10, 46), pad="10px 16px"))
    return svg_wrap(pid, "".join(s)), html


def e5p4(pid):
    pal = Pal(pid)
    s = [FILLONLY("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", "#f6f2ea")]
    for (bx, bw, bt) in [(30, 170, 150), (190, 120, 230), (820, 150, 170), (950, 110, 120)]:
        s.append(SK(f"M {bx} 760 L {bx} {bt} L {bx+bw} {bt} L {bx+bw} 760 Z", 2.4, "#ece7dc", ghost=False))
        for wy in range(bt + 30, 720, 70):
            for wx in range(bx + 22, bx + bw - 30, 50):
                s.append(SK(f"M {wx} {wy} L {wx+26} {wy} L {wx+26} {wy+34} L {wx} {wy+34} Z", 1.6, "#e3ded3", ghost=False))
    s.append(SK("M 470 330 L 650 330 L 1080 1060 L 0 1060 Z", 2.6, ROAD, ghost=False))
    s.append(speed_lines(250, 260, 330, 330, 4, 30, 2.4, 0.5))
    s.append(speed_lines(830, 260, 750, 330, 4, 30, 2.4, 0.5))
    s.append(tanker_front(pal, 560, 160, 440))
    for (x, y, sc) in [(330, 750, 0.9), (800, 750, 0.9), (250, 790, 0.7), (880, 790, 0.7)]:
        s.append(cloud(x, y, sc))
    s.append(P("M 420 760 L 400 880 M 700 760 L 720 880", 6, op=0.4))
    SX, SS = 560, 0.7
    SY = 980 - 366 * SS
    s.append(G(sithara_hero(pal, dict(eyes="smirk", brows="determined", mouth="smug")), SX, SY, SS))
    s.append(SK(star(SX - 150 * SS, SY - 150 * SS, 34, points=8, inner=0.5, rot=-80), 2.4, "#ffffff"))
    s.append(G(vendor(pal, 330) + arm_up_hand(-150, 300, -170, 60, -1, 1.0, grip=False)
               + arm_up_hand(150, 300, 170, 60, 1, 1.0, grip=False), 170, 730, 0.72))
    s.append(veg_cart(30, 400, 870, pal, 70))
    s.append(sweat(250, 640, 1.1))
    html = (sfx(50, 50, "SCREEEECH!", 88, rot=-4)
            + sfx(700, 500, "THUD!", 56, rot=10)
            + label(560, 262, "WATER", 26)
            + balloon(40, 420, 210, "Ayyo!!", 36, tail=(110, 10, 90)))
    return svg_wrap(pid, "".join(s)), html


def e5p5(pid):
    pal = Pal(pid)
    s = [floor(900)]
    outside = street_far(pal, pid, 640, 170, 900, 420)
    outside += G(tanker_side(pal), 760, 400, 0.3, flip=True)
    for k, (x, y) in enumerate([(720, 395), (740, 400), (800, 398), (820, 404), (845, 396)]):
        outside += tiny_runner(x, y, 0.35)
    s.append(window_open(pid, 640, 170, 900, 420, outside))
    s.append(SK("M 62 152 L 398 152 L 398 900 L 62 900 Z", 3, FILL))
    s.append(SK("M 80 170 L 380 170 L 380 900 L 80 900 Z", 2.6, "#8a857c", ghost=False))
    s.append(FILLONLY("M 80 170 L 380 170 L 380 900 L 80 900 Z", pal.hatch))
    AX, AY, AS = 160, 440, 0.8
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal, 560) + amma_head(pal, gaze=(8, 5), mouth="smile"), AX, AY, AS))
    s.append(door_panel(214, 170, 380, 900, knob_left=True))
    s.append(G(hand2(grip=True), 206, 520, 0.8, rot=-90))
    s.append(crib_scene(pal, pid, dict(eyes="sleep", mouth="paci"), clues=True))
    html = (caption(700, 46, 320, "Ten minutes later…", 34)
            + balloon(46, 60, 470, "Aww… she slept so well today!", 36, tail=(120, 20, 210)))
    return svg_wrap(pid, "".join(s)), html


def e5p6(pid):
    pal = Pal(pid)
    s = [FILLONLY("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", "#f3efe6")]
    for x in range(60, 1050, 110):
        s.append(SK(f"M {x-10} 30 L {x+10} 30 L {x+10} 900 L {x-10} 900 Z", 2, "#e3ded3", ghost=False))
    s.append(E(520, 610, 340, 110, 3, "#ffffff", ghost=True))
    head = (sithara_head(pal, eyes="peek", brows="smirk", mouth="smirk") + leaf(1.3, 35, 26, -150)
            + f'<ellipse cx="-64" cy="44" rx="22" ry="11" fill="{SOFT}" opacity="0.25"></ellipse>')
    s.append(G(head, 520, 470, 1.55, rot=-12))
    bl = "M 30 1060 L 30 724 C 200 654 380 646 520 672 C 700 646 880 656 1050 724 L 1050 1060 Z"
    s.append(SK(bl, 3, FILL))
    for (x, y) in [(120, 800), (260, 760), (420, 820), (600, 790), (760, 760), (900, 820), (330, 900), (700, 900)]:
        s.append(SK(star(x, y, 16), 1.6, LIGHT, ghost=False))
    cp = "M 860 668 L 980 640 L 930 712 Z"
    s.append(SK(cp, 2.4, LIGHT))
    s.append(FILLONLY(cp, pal.hatch))
    s.append(C(400, 684, 28, w=2.8, fill=FILL))
    s.append(C(642, 680, 28, w=2.8, fill=FILL))
    s.append(SK("M 30 940 L 1050 940 L 1050 976 L 30 976 Z", 3, FILL))
    for x in range(60, 1050, 90):
        s.append(SK(f"M {x-9} 976 L {x+9} 976 L {x+9} 1060 L {x-9} 1060 Z", 2.2, FILL, ghost=False))
    for (x, y, r) in [(680, 380, 22), (740, 450, 13)]:
        s.append(sparkle(x, y, r, 2.4))
    html = sfx(700, 200, "zzz…", 84, rot=-8, weight=400)
    return svg_wrap(pid, "".join(s)), html


# ======================================================================= EPISODE 6: MONKEY BUSINESS
RAIL, FL = 760, 1000


def e6p2(pid):
    pal = Pal(pid)
    s = [balcony_bg(pid, pal, RAIL)]
    s.append(G(monkey_head(pal, "grin", gaze=(-6, 2)), 900, 726, 0.55))
    s.append(railing(RAIL, FL, pal))
    s.append(E(872, 748, 12, 10, 2.2, MPAW) + E(928, 748, 12, 10, 2.2, MPAW))
    s.append(G(phone_shape(40, 84), 700, 736, 1.0, rot=90))
    s.append(clothes(150, 176))
    AX, AY, AS = 330, 430, 0.85
    extra = s_arm(-78, 104, -100, 182) + s_arm(78, 104, 112, 44) + biscuit(118, 30, 22)
    hold, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(gaze=(-4, -6), mouth="smile"),
                                   dict(gaze=(9, 2), brows="determined", mouth="flat"), sith_arms="none",
                                   sith_extra=extra, other="none")
    s.append(hold)
    s.append(tube2(AX - 120 * AS, AY + 170 * AS, AX - 200 * AS, AY + 20 * AS, 44 * AS, 40 * AS))
    s.append(tube2(AX - 200 * AS, AY + 20 * AS, AX - 186 * AS, AY - 236 * AS, 40 * AS, 34 * AS))
    s.append(tiny_onesie(AX - 186 * AS, 152, 1.1))
    s.append(G(hand2(grip=True), AX - 186 * AS, AY - 236 * AS, AS, rot=90 - 4, flip=True))
    html = (caption(700, 46, 330, "Sunday. Laundry day.", 34)
            + balloon(470, 230, 380, "Sun’s out! Perfect drying weather.", 34, tail=(60, -70, 80)))
    return svg_wrap(pid, "".join(s)), html


def e6p3(pid):
    pal = Pal(pid)
    s = [balcony_bg(pid, pal, RAIL), railing(RAIL, FL, pal), clothes(150, 176)]
    MX, MS = 760, 0.8
    MY = RAIL - 16 - 268 * MS
    arms = (m_arm(50, 90, 110, -60) + G(phone_shape(40, 84), 122, -96, 1.0, rot=20)
            + m_arm(-50, 90, -130, 70) + biscuit(-146, 72, 24, bitten=False))
    s.append(G(monkey(pal, "grin", gaze=(-6, 0), arms=arms), MX, MY, MS))
    s.append(speed_lines(560, 690, 640, 630, 3, 16, 2.2, 0.6))
    s.append(P("M 680 744 L 640 744 M 690 732 L 650 726", 2, op=0.6))
    AX, AY, AS = 240, 430, 0.85
    extra = s_arm(-78, 104, -100, 182) + s_arm(78, 104, 196, 80)
    hold, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="wide", brows="raised", mouth="gasp", gaze=(8, 0)),
                                   dict(eyes="wide", brows="raised", mouth="o", gaze=(8, 0)), sith_arms="none",
                                   sith_extra=extra)
    s.append(hold)
    html = (burst2(30, 40, 560, 210, "HEY! MY PHONE!", 50, tip=(230, 300))
            + sfx(700, 300, "SNATCH!", 64, rot=-8))
    return svg_wrap(pid, "".join(s)), html


def broom(x0, y0, x1, y1):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    tip = (x1 + ux * 170, y1 + uy * 170)
    d = (f"M {x1+px*12:.1f} {y1+py*12:.1f} L {tip[0]+px*60:.1f} {tip[1]+py*60:.1f} "
         f"Q {tip[0]+ux*20:.1f} {tip[1]+uy*20:.1f} {tip[0]-px*60:.1f} {tip[1]-py*60:.1f} "
         f"L {x1-px*12:.1f} {y1-py*12:.1f} Z")
    out = [P(f"M {x0} {y0} L {x1} {y1}", 13), P(f"M {x0} {y0} L {x1} {y1}", 8, stroke="#d4cfc4")]
    out.append(SK(d, 2.6, "#d9d4c9"))
    for k in (-40, -20, 0, 20, 40):
        out.append(P(f"M {x1+px*k*0.2:.1f} {y1+py*k*0.2:.1f} L {tip[0]+px*k:.1f} {tip[1]+py*k:.1f}", 1.2, op=0.7))
    out.append(SK(f"M {x1-px*16-ux*10:.1f} {y1-py*16-uy*10:.1f} L {x1+px*16-ux*10:.1f} {y1+py*16-uy*10:.1f} "
                  f"L {x1+px*16+ux*14:.1f} {y1+py*16+uy*14:.1f} L {x1-px*16+ux*14:.1f} {y1-py*16+uy*14:.1f} Z", 2.2, MID, ghost=False))
    return "".join(out)


def e6p4(pid):
    pal = Pal(pid)
    s = [balcony_bg(pid, pal, RAIL), railing(RAIL, FL, pal), clothes(150, 176)]
    MX, MS = 820, 0.8
    MY = RAIL - 16 - 268 * MS
    arms = (m_arm(50, 90, 104, -70) + G(phone_shape(40, 84), 112, -108, 1.0, rot=-15)
            + m_arm(-50, 90, -28, 46) + biscuit(-40, 44, 22, bitten=True))
    s.append(G(monkey(pal, "chew", gaze=(-6, 0), arms=arms), MX, MY, MS))
    for (x, y) in [(770, 640), (760, 670), (785, 690)]:
        s.append(C(x, y, 3, w=1, fill=LIGHT))
    NX, NY, NS = 290, 420, 0.85
    g = (nanna_body(pal, (1075 - NY) / NS) + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1)
         + tha_head(pal, eyes="wide", brows="alarm", mouth="shout", gaze=(8, 0))
         + broom(-40, 300, 300, 30)
         + tube2(-150, 300, 54, 258, 44, 38) + G(hand2(grip=True), 54, 258, 1.0, rot=-30)
         + tube2(150, 260, 196, 112, 44, 38) + G(hand2(grip=True), 196, 112, 1.0, rot=-50))
    s.append(G(g, NX, NY, NS))
    html = (balloon(46, 56, 330, "Careful! Don’t make him throw it!", 32, tail=(30, -50, 40))
            + balloon(420, 60, 300, "Shoo! SHOO!", 40, tail=(60, -110, 160))
            + sfx(670, 300, "CRUNCH CRUNCH", 38, rot=8))
    return svg_wrap(pid, "".join(s)), html


def e6p5(pid):
    pal = Pal(pid)
    R = 690
    s = [balcony_bg(pid, pal, R, tree=True)]
    for k in range(0, 360, 8):
        a = math.radians(k)
        s.append(P(f"M {820+170*math.cos(a):.0f} {470+170*math.sin(a):.0f} L {820+900*math.cos(a):.0f} {470+900*math.sin(a):.0f}",
                   1.4, op=0.3))
    s.append(railing(R, 960, pal))
    MX, MS = 820, 0.85
    MY = R - 16 - 268 * MS
    arms = (m_arm(50, 90, 110, -60) + G(phone_shape(40, 84), 120, -96, 1.0, rot=10)
            + m_arm(-50, 90, -28, 46) + biscuit(-40, 44, 22, bitten=True))
    s.append(G(monkey(pal, "scared", gaze=(-5, 2), arms=arms), MX, MY, MS))
    for (x, y) in [(790, 560), (800, 590), (812, 620)]:
        s.append(C(x, y, 3, w=1, fill=LIGHT))
    s.append(sweat(730, 300, 1.2))
    s.append(sweat(912, 310, 1.0))
    SX, SY, SS = 300, 700, 1.3
    for k in (-14, 0, 14):
        s.append(P(f"M {SX+70} {SY-10+k} L 740 {470+k*1.6}", 2.2, op=0.45, extra=' stroke-dasharray="14 10"'))
    s.append(G(sithara_seated(pal) + sithara_head(pal, eyes="smirk", brows="determined", mouth="flat", gaze=(10, -5)),
               SX, SY, SS))
    lap = SY + 232 * SS
    s.append(tube2(20, lap + 10, 392, lap, 74, 64))
    s.append(G(hand2(grip=True), 392, lap, 1.6, rot=25))
    html = sfx(860, 200, "GULP!", 64, rot=8)
    return svg_wrap(pid, "".join(s)), html


def e6p6(pid):
    pal = Pal(pid)
    s = [balcony_bg(pid, pal, RAIL), railing(RAIL, FL, pal), clothes(150, 176)]
    MX, MS = 870, 0.8
    MY = RAIL - 16 - 268 * MS
    arms = (m_arm(-50, 90, -126, 96) + m_arm(50, 90, -84, 140)
            + G(phone_shape(40, 84), -146, 92, 1.0, rot=-70) + biscuit(-100, 150, 20, bitten=True))
    s.append(G(monkey(pal, "meek", arms="", head_rot=-14), MX, MY, MS))
    s.append(G(arms, MX, MY, MS))
    s.append(sweat(MX + 70, MY - 70, 1.0))
    NX, NY, NS = 150, 420, 0.8
    s.append(G(nanna_full(pal, (1075 - NY) / NS, dict(eyes="wide", brows="raised", mouth="agape", gaze=(8, 3))), NX, NY, NS))
    AX, AY, AS = 430, 430, 0.85
    extra = s_arm(-78, 104, -100, 182) + s_arm(78, 104, 206, 70)
    hold, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1, dict(eyes="wide", brows="raised", mouth="agape", gaze=(8, 3)),
                                   dict(eyes="smirk", brows="smirk", mouth="smirk"), sith_arms="none", sith_extra=extra)
    s.append(hold)
    for (x, y, r) in [(SX - 110, SY - 60, 16), (SX + 90, SY - 120, 13), (MX - 160, MY + 40, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    html = sfx(90, 200, "?!", 90, rot=-10) + sfx(440, 190, "!?", 90, rot=10)
    return svg_wrap(pid, "".join(s)), html


EPISODES2 = {
    "E5-Nap-Time": [("P1", cover("Nap Time", 320)), ("P2", e5p2), ("P3", e5p3), ("P4", e5p4), ("P5", e5p5),
                    ("P6", e5p6)],
    "E6-Monkey-Business": [("P1", cover("Monkey Business", 420)), ("P2", e6p2), ("P3", e6p3), ("P4", e6p4),
                           ("P5", e6p5), ("P6", e6p6)],
}
