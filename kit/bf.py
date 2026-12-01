"""Nobody told me: breastfeeding, what they said vs what it actually is."""
import sys
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from panels import bird

BS = 0.55  # baby scale inside Amma-local coordinates


def sash():
    d = "M -104 132 C -70 130 -40 150 -10 190 C 20 230 70 280 110 330 L 60 336 C 20 290 -20 250 -60 214 C -80 196 -100 170 -112 150 Z"
    out = [SK(d, 2.6, "#efe8d6")]
    for (x, y) in [(-80, 160), (-50, 190), (-20, 220), (10, 250), (40, 280), (70, 310)]:
        out.append(C(x, y, 3.5, w=1, fill=LIGHT))
    return "".join(out)


def baby_side(pal, head="back", head_kw=None, legs=("far", "near"), arm=True):
    """Toddler lying sideways, head at 0,0 (radius 100), body and bent legs to the right."""
    out = []
    if "far" in legs:
        out.append(tube2(250, 90, 330, 112, 44, 40) + tube2(330, 112, 330, 200, 40, 36) + E(344, 212, 30, 17, 2.8, FILL))
    body = "M 60 -60 C 140 -80 260 -70 300 -10 C 330 40 300 110 230 120 C 160 128 80 110 50 60 C 30 20 30 -40 60 -60 Z"
    out.append(SK(body, 3.2, FILL))
    out.append(SK(star(180, 28, 26, rot=-60), 2.2, LIGHT, ghost=False))
    if "near" in legs:
        out.append(tube2(270, 60, 360, 40, 46, 42) + tube2(360, 40, 380, 150, 42, 38) + E(394, 162, 30, 17, 2.8, FILL))
    if head == "back":
        out.append(G(sithara_back_head(pal), 0, 0, 1.0, rot=-25))
    else:
        out.append(G(sithara_head(pal, **(head_kw or {})), 0, 0, 1.0, rot=-75))
    if arm:
        out.append(tube2(110, 40, 150, 140, 36, 30) + C(152, 150, 19, w=2.8, fill=FILL))
    return "".join(out)


def nursing(pal, head_kw, tired=False, legs=("far", "near"), arm=True, extra_baby=""):
    """Amma-local: bust + head + baby cradled across her chest, back of baby's head toward us."""
    out = [amma_ponytail(pal, 1 if tired else -1), amma_bust(pal, 640), sash()]
    out.append(amma_head(pal, **head_kw))
    if tired:
        out.append(messy())
    out.append(G(baby_side(pal, "back", legs=legs, arm=arm), -40, 206, 0.5))
    out.append(extra_baby)
    out.append(tube2(-160, 262, 112, 300, 44, 38) + G(hand2(grip=True), 112, 300, 1.0, rot=-12))
    return "".join(out)


def bfp1(pid):
    pal = Pal(pid)
    s = [C(540, 560, 380, w=0, fill="#f6f0de", stroke="none")]
    for k in range(0, 360, 12):
        a = math.radians(k)
        s.append(P(f"M {540+300*math.cos(a):.0f} {560+300*math.sin(a):.0f} L {540+700*math.cos(a):.0f} {560+700*math.sin(a):.0f}", 1.4, op=0.3))
    s.append(SK("M 300 1060 L 300 360 Q 300 250 420 240 L 660 240 Q 780 250 780 360 L 780 1060 Z", 3, LIGHT))
    s.append(SK("M 300 520 Q 240 520 240 600 L 240 1060 L 330 1060 L 330 560 Z M 780 520 Q 840 520 840 600 L 840 1060 L 750 1060 L 750 560 Z", 3, LIGHT))
    s.append(G(nursing(pal, dict(eyes="closed", mouth="smile")), 540, 400, 1.0))
    for (x, y, r) in [(180, 300, 26), (900, 280, 20), (860, 520, 14), (210, 560, 16), (420, 180, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    for (x, y, sc) in [(830, 190, 1.0), (880, 230, 0.8)]:
        s.append(bird(x, y, sc))
    for (x, y) in [(140, 760), (950, 760)]:
        s.append(G(SK("M 0 0 C -30 -40 30 -40 0 0 Z M 0 0 C 40 -30 40 30 0 0 Z M 0 0 C 30 40 -30 40 0 0 Z M 0 0 C -40 30 -40 -30 0 0 Z", 2, FILL)
                   + C(0, 0, 9, w=1.6, fill=LIGHT) + P("M 0 30 L 0 120", 2.4), x, y, 1.0))
    html = (caption(46, 46, 560, "What they said breastfeeding is:", 38)
            + label(540, 990, "Peaceful. Natural. Magical.", 46, color=INK, font=FONT_T,
                    extra="; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1")
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def bfp2(pid):
    pal = Pal(pid)
    s = [floor(960), frame_pic(560, 250, 700, 360, "hills"), sofa_back(90, 760, 540, 820, pal)]
    AX, AY, AS = 360, 470, 0.9
    s.append(G(nursing(pal, dict(eyes="tired", brows="worried", mouth="flat", gaze=(6, 0)), tired=True)
               + tube2(150, 180, 330, 150, 40, 34) + G(hand2(grip=False), 330, 150, 1.0, rot=-6), AX, AY, AS))
    s.append(P("M 690 560 L 720 548 M 692 594 L 724 596 M 688 626 L 716 642", 2, op=0.7))
    s.append(sofa_front(90, 760, 820, 950, pal))
    s.append(SK("M 860 700 L 1010 700 L 1010 720 L 860 720 Z", 2.6, MID))
    s.append(P("M 880 720 L 880 960 M 990 720 L 990 960", 5))
    s.append(SK("M 912 620 L 948 620 L 952 700 L 908 700 Z", 2.4, "#e9e4d8"))
    s.append(SK("M 920 596 L 940 596 L 940 620 L 920 620 Z", 2, MID, ghost=False))
    s.append(G(phone_shape(44, 92), 330, 1004, 1.0, rot=80))
    s.append(sweat(250, 360, 1.1))
    html = (caption(46, 46, 520, "What it actually is: 45 minutes pinned to the sofa.", 36)
            + label(930, 560, "water", 30, rot=-6, bold=False)
            + label(330, 1004, "2%", 22, color="#ffffff", rot=-10)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def bfp3(pid):
    pal = Pal(pid)
    s = [frame_pic(110, 230, 250, 340, "family")]
    AX, AY, AS = 560, 430, 1.15
    baby_arm = (tube2(-16, 196, -56, 120, 22, 19) + tube2(-56, 120, -78, 64, 19, 17) + C(-80, 56, 12, w=2.6, fill=FILL))
    hoop = P("M -84 40 C -90 46 -88 52 -82 54", 2.4)
    kick = (tube2(104, 236, 146, 170, 24, 21) + tube2(146, 170, 54, 112, 21, 19)
            + G(E(0, 0, 17, 10, 2.6, FILL), 44, 106, 1.0, rot=-30))
    g = nursing(pal, dict(eyes="squeeze", brows="worried", mouth="grimace"), tired=True, legs=("far",), arm=False,
                extra_baby=baby_arm + hoop + kick)
    s.append(G(g, AX, AY, AS))
    html = (caption(46, 46, 560, "Feeding a toddler who thinks it’s yoga class.", 36)
            + sfx(150, 380, "TUG!", 64, rot=-12) + sfx(760, 330, "OW.", 60, rot=10)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def bfp4(pid):
    pal = Pal(pid)
    s = [floor(900), wall_clock(940, 330, 42, 3, 0)]
    AX, AY, AS = 520, 400, 0.95
    s.append(G(amma_ponytail(pal, 1) + amma_bust(pal, 560)
               + amma_head(pal, eyes="wide", brows="raised", mouth="gasp", gaze=(-7, 7)) + messy(), AX, AY, AS, rot=-6))
    s.append(bed_side(840))
    s.append(E(220, 822, 140, 36, 3, "#ffffff", ghost=True))
    s.append(G(baby_side(pal, "front", dict(eyes="wide", mouth="flat"), arm=False), 330, 752, 0.55))
    s.append(tube2(AX - 150 * AS, AY + 280 * AS, 372, 806, 44, 38) + G(hand2(grip=True), 372, 806, 0.95, rot=175))
    s.append(tube2(AX + 120 * AS, AY + 290 * AS, 520, 818, 44, 38) + G(hand2(grip=True), 520, 818, 0.95, rot=175))
    for (x, y, sc) in [(470, 330, 1.1), (760, 300, 1.0), (430, 420, 0.8)]:
        s.append(sweat(x, y, sc))
    for k in range(5):
        a = math.radians(-150 + k * 25)
        s.append(P(f"M {330+70*math.cos(a):.0f} {700+70*math.sin(a):.0f} L {330+104*math.cos(a):.0f} {700+104*math.sin(a):.0f}", 3))
    s.append(night())
    html = (caption(46, 46, 470, "The 3 a.m. transfer.", 40)
            + label(720, 226, "slowly… slowly…", 30, rot=-6, bold=False, color="#1f1f1f")
            + sfx(170, 540, "POP!", 70, rot=-10)
            + caption(520, 930, 470, "Repeat every 2 hours.", 38)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", bfp1), ("2", bfp2), ("3", bfp3), ("4", bfp4)]
