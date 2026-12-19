"""The jeans audition (backup idea, week of 22-27 Dec).
My pre-pregnancy jeans hold auditions. Month 3: stuck at the knees. Month 9: past the thighs! Month 18: buttoned! ...can't sit down.
GUARDRAILS: Amma's long T-shirt covers her to mid-thigh in every panel (no underwear shown, fly hidden until it's
buttoned). Kind to Amma: no diet, weight-loss or body-shaming talk; the jeans are the stubborn ones.
The "PRE-PREGNANCY" hang tag is on the jeans in every panel."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart, DENIM

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"
WOOD = "#c9c2b4"


# ------------------------------------------------------------------ body parts (Amma-local, head at 0,0)
def long_tee(tuck=False):
    """Amma's loose heart tee, long enough to reach mid-thigh. tuck=True: front tucked in (waistband shows)."""
    out = [FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL),
           SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8)]
    if tuck:
        hem = "Q -100 528 -66 522 Q -46 516 -42 474 Q 0 450 42 474 Q 46 516 66 522 Q 100 528 150 516"
    else:
        hem = "Q -76 532 0 526 Q 76 532 150 516"
    tee = ("M -32 132 C -82 138 -112 150 -126 178 C -134 270 -140 400 -150 516 "
           + hem + " C 140 400 134 270 126 178 C 112 150 82 138 32 132 C 18 146 -18 146 -32 132 Z")
    out.append(SK(tee, 3, FILL))
    out.append(P("M -38 134 C -30 172 30 172 38 134", 2.6))
    out.append(P("M -46 136 C -38 184 38 184 46 136", 1.5, op=0.7))
    out.append(P("M -60 300 Q -40 330 -50 380 M 60 330 Q 46 370 56 420", 1.3, op=0.55))
    if tuck:
        out.append(P("M -52 500 Q -46 470 -26 462 M 52 500 Q 46 470 26 462", 1.3, op=0.6))
    out.append(SK(_heart(52, 240, 18), 2.2, LIGHT, ghost=False))
    return "".join(out)


def foot(x, y, sx):
    return SK(f"M {x - sx*30} {y+2} C {x - sx*32} {y-16} {x + sx*30} {y-20} {x + sx*52} {y} "
              f"C {x + sx*56} {y+16} {x - sx*20} {y+18} {x - sx*30} {y+2} Z", 2.8, FILL)


def leg(pal, hip, knee, ankle, sx, jeans_from=None):
    """Bare leg hip->knee->ankle with a foot. jeans_from: 'knee' (jeans from just above the knee),
    'hip' (jeans all the way up), or None (bare)."""
    out = []
    sh = tube2(knee[0], knee[1], ankle[0], ankle[1], 76, 54)
    th = tube2(hip[0], hip[1], knee[0], knee[1], 104, 80)
    out.append(foot(ankle[0], ankle[1] + 14, sx))
    out.append(sh)
    out.append(th)
    if jeans_from:
        # jeans leg (drawn over the skin): from a point on the thigh down to the ankle
        if jeans_from == "hip":
            top = hip
        else:
            t = 0.72
            top = (hip[0] + (knee[0] - hip[0]) * t, hip[1] + (knee[1] - hip[1]) * t)
        js = tube2(knee[0], knee[1], ankle[0], ankle[1] - 6, 88, 66, fill=DENIM)
        jt = tube2(top[0], top[1], knee[0], knee[1], 110 if jeans_from == "hip" else 98, 90, fill=DENIM)
        out.append(js + tube2(knee[0], knee[1], ankle[0], ankle[1] - 6, 88, 66, fill=pal.fine, sw=0, ghost=False))
        out.append(jt + tube2(top[0], top[1], knee[0], knee[1], 110 if jeans_from == "hip" else 98, 90,
                              fill=pal.fine, sw=0, ghost=False))
        # hem cuff and a seam
        ax, ay = ankle[0], ankle[1] - 6
        out.append(P(f"M {ax-30} {ay-12} L {ax+30} {ay-12}", 1.6, op=0.8))
        out.append(P(f"M {knee[0] + sx*30} {knee[1] - 40} Q {knee[0] + sx*36} {knee[1]} {ax + sx*26} {ay - 20}", 1.3, op=0.6))
        # knee creases
        out.append(P(f"M {knee[0]-24} {knee[1]-6} q 12 8 24 2 M {knee[0]-14} {knee[1]+14} q 12 6 26 0", 1.4, op=0.7))
    return "".join(out)


def arm_to(sx, wx, wy, hand_rot=None, elbow=None):
    """Bare arm from under the sleeve to a gripping hand at (wx, wy) (hand pointing down)."""
    if elbow:
        ex, ey = elbow
        out = [tube2(sx * 156, 280, ex, ey, 42, 38), tube2(ex, ey, wx, wy, 38, 34)]
    else:
        out = [tube2(sx * 156, 280, wx, wy, 42, 34)]
    rot = 90 if sx < 0 else -90
    out.append(G(hand2(grip=True), wx, wy + 4, 0.95, rot=hand_rot if hand_rot is not None else rot, flip=sx > 0))
    return "".join(out)


def tag_global(ax, ay, cx, cy, rot):
    """Hang tag (white card + string) in panel coords: string from (ax, ay) to the tag at (cx, cy)."""
    w, h = 224, 52
    card = (f"M {-w/2+18} {-h/2} L {w/2} {-h/2} L {w/2} {h/2} L {-w/2+18} {h/2} L {-w/2} 0 Z")
    g = SK(card, 2.6, "#ffffff") + C(-w / 2 + 16, 0, 5, w=2, fill=PAPER)
    rad = math.radians(rot)
    hx, hy = cx + (-w / 2 + 16) * math.cos(rad), cy + (-w / 2 + 16) * math.sin(rad)
    return P(f"M {ax} {ay} Q {(ax+hx)/2 - 10} {(ay+hy)/2 + 14} {hx} {hy}", 2) + G(g, cx, cy, 1.0, rot=rot)


def tag_text(cx, cy, rot):
    return label(cx + 8, cy, "PRE-PREGNANCY", 25, rot=rot, font=FONT_D)


def room(pid, wx=700):
    return floor(880) + window(pid, wx, 200, wx + 230, 430, "clear", curtains=True) + frame_pic(80, 250, 230, 380, "hills")


def chair(x, yfloor, s=1.0):
    """Plain wooden chair, side view, seat facing right."""
    g = [SK("M -86 0 L -72 0 L -64 -470 L -82 -470 Z", 2.6, WOOD),                 # back leg + post
         SK("M 70 0 L 84 0 L 84 -210 L 70 -210 Z", 2.6, WOOD),                      # front leg
         SK("M -90 -224 L 96 -224 L 96 -204 L -90 -204 Z", 2.8, WOOD),              # seat
         SK("M -86 -60 L 80 -60 L 80 -48 L -86 -48 Z", 2, WOOD, ghost=False),       # stretcher
         SK("M -78 -440 L -50 -440 L -50 -310 L -78 -310 Z", 2.4, "#b9b2a4")]       # backrest
    g.append(P("M -72 -420 L -56 -420 M -72 -330 L -56 -330", 1.2, op=0.5))
    return G("".join(g), x, yfloor, s)


# ------------------------------------------------------------------ panels
AX, AS = 560, 0.84


def j1(pid):
    pal = Pal(pid)
    AY = 300
    s = [room(pid)]
    hipL, hipR = (-52, 470), (52, 470)
    kL, kR = (-126, 630), (126, 630)
    aL, aR = (-84, 812), (84, 812)
    g = [amma_ponytail(pal, 1)]
    g.append(leg(pal, hipL, kL, aL, -1, jeans_from="knee") + leg(pal, hipR, kR, aR, 1, jeans_from="knee"))
    # the jeans' waist, stretched tight between the knees like a hammock
    ham = "M -166 588 L 166 588 L 168 616 Q 136 624 104 650 Q 40 708 0 712 Q -40 708 -104 650 Q -136 624 -168 616 Z"
    g.append(SK(ham, 3, DENIM) + FILLONLY(ham, pal.fine))
    g.append(SK("M -166 580 L 166 580 L 168 602 L -168 602 Z", 2.6, DENIM))
    for x in (-124, -40, 40, 124):
        g.append(SK(f"M {x-6} 576 L {x+6} 576 L {x+6} 608 L {x-6} 608 Z", 1.6, LIGHT, ghost=False))
    for k, x in enumerate((-80, -20, 30, 90)):                        # strain lines
        g.append(P(f"M {x} 614 L {x + (8 if k % 2 else -8)} 640", 1.6, op=0.7))
    g.append(long_tee())
    g.append(amma_sleeve(pal, -1) + amma_sleeve(pal, 1))
    g.append(arm_to(-1, -140, 566, elbow=(-184, 430)) + arm_to(1, 140, 566, elbow=(184, 430)))
    g.append(amma_head(pal, eyes="squeeze", brows="worried", mouth="grimace", gaze=(0, 8)))
    s.append(G("".join(g), AX, AY, AS))
    s.append(sweat(AX - 120, AY - 70, 1.1) + sweat(AX - 150, AY - 10, 0.9))
    # tug lines at the fists
    for sx in (-1, 1):
        fx, fy = AX + sx * 140 * AS, AY + 594 * AS
        s.append(P(f"M {fx + sx*44} {fy - 10} L {fx + sx*76} {fy - 30} M {fx + sx*46} {fy + 14} L {fx + sx*80} {fy + 8}", 2.4, op=0.8))
    # tag hanging from a front belt loop, between the knees
    ax, ay = AX + 40 * AS, AY + 606 * AS
    tcx, tcy, rot = AX + 150, AY + 700 * AS + 40, -8
    s.append(tag_global(ax, ay, tcx, tcy, rot))
    html = (caption(46, 46, 820, "My pre-pregnancy jeans hold auditions. Month 3:", 42)
            + tag_text(tcx, tcy, rot)
            + sfx(AX + 236, AY + 250, "nnngh!", 46, rot=-8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def j2(pid):
    pal = Pal(pid)
    AY = 236
    s = [room(pid)]
    # hop! shadow on the floor and speed lines under her feet
    fy = AY + 830 * AS
    s.append(E(AX, 1000, 110, 12, 0, "#e2ddd0", stroke="none"))
    for dx in (-50, 0, 50):
        s.append(P(f"M {AX + dx} {fy + 24} L {AX + dx} {fy + 74}", 2.6, op=0.6))
    g = [amma_ponytail(pal, 1)]
    g.append(leg(pal, (-50, 470), (-66, 640), (-44, 800), -1, jeans_from="hip"))
    g.append(leg(pal, (50, 470), (66, 640), (44, 800), 1, jeans_from="hip"))
    # the jeans' waistband, already past the thighs, just under the tee hem
    g.append(SK("M -150 514 L 150 514 L 146 540 L -146 540 Z", 2.6, DENIM))
    for x in (-110, 110):
        g.append(SK(f"M {x-6} 510 L {x+6} 510 L {x+6} 546 L {x-6} 546 Z", 1.6, LIGHT, ghost=False))
    g.append(long_tee())
    g.append(amma_sleeve(pal, -1) + amma_sleeve(pal, 1))
    g.append(arm_to(-1, -138, 506) + arm_to(1, 138, 506))
    g.append(amma_head(pal, eyes="open", brows="worried", mouth="grimace", gaze=(0, 6)))
    s.append(G("".join(g), AX, AY, AS))
    s.append(sweat(AX - 124, AY - 60, 1.0))
    # tug lines at the fists, bounce arcs by her head
    for sx in (-1, 1):
        fx, fy2 = AX + sx * 138 * AS, AY + 530 * AS
        s.append(P(f"M {fx + sx*44} {fy2 - 10} L {fx + sx*76} {fy2 - 30} M {fx + sx*46} {fy2 + 14} L {fx + sx*80} {fy2 + 8}", 2.4, op=0.8))
        s.append(P(f"M {AX + sx*176} {AY + 20} q {sx*24} -20 {sx*12} -50", 2.4, op=0.7))
    # tag hanging from a belt loop on her right hip
    ax, ay = AX + 110 * AS, AY + 546 * AS
    tcx, tcy, rot = AX + 230, AY + 650 * AS, -10
    s.append(tag_global(ax, ay, tcx, tcy, rot))
    html = (caption(46, 46, 560, "Month 9: past the thighs!", 44)
            + tag_text(tcx, tcy, rot)
            + sfx(AX - 380, AY + 600, "hop!", 60, rot=-12)
            + sfx(AX - 330, AY + 700, "hop!", 50, rot=-6)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def j3(pid):
    pal = Pal(pid)
    AX3, AY = 600, 300
    s = [room(pid, wx=760)]
    s.append(chair(310, 1030, 1.05))
    g = [amma_ponytail(pal, 1)]
    g.append(leg(pal, (-46, 470), (-48, 640), (-46, 808), -1, jeans_from="hip"))
    g.append(leg(pal, (46, 470), (48, 640), (46, 808), 1, jeans_from="hip"))
    # waistband + button showing at the front tuck
    g.append(SK("M -120 462 L 120 462 L 122 488 L -122 488 Z", 2.6, DENIM))
    g.append(C(0, 475, 8, w=2.2, fill="#e9e4d8"))
    g.append(long_tee(tuck=True))
    g.append(amma_arm_down(pal, -1) + amma_arm_down(pal, 1))
    g.append(amma_sleeve(pal, -1) + amma_sleeve(pal, 1))
    g.append(amma_head(pal, eyes="closed", brows="raised", mouth="smile", gaze=(0, 0)))
    s.append(G("".join(g), AX3, AY, AS))
    # stiff-as-a-board lines by her knees, a sparkle on the button, a sweat drop
    for sx in (-1, 1):
        kx, ky = AX3 + sx * 110 * AS, AY + 640 * AS
        s.append(P(f"M {kx + sx*10} {ky - 30} L {kx + sx*30} {ky - 30} M {kx + sx*10} {ky} L {kx + sx*34} {ky} "
                   f"M {kx + sx*10} {ky + 30} L {kx + sx*30} {ky + 30}", 2.2, op=0.75))
    s.append(sparkle(AX3 + 34, AY + 446 * AS, 16, 2.4) + sparkle(AX3 - 36, AY + 456 * AS, 10, 2))
    s.append(sweat(AX3 - 118, AY - 60, 1.2))
    # tag on its string from the front belt loop
    ax, ay = AX3 + 112 * AS, AY + 524 * AS
    tcx, tcy, rot = AX3 + 220, AY + 600 * AS, -8
    s.append(tag_global(ax, ay, tcx, tcy, rot))
    html = (caption(46, 46, 640, "Month 18: buttoned! …can't sit down.", 44)
            + tag_text(tcx, tcy, rot)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", j1), ("2", j2), ("3", j3)]
