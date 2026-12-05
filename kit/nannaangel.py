"""Nobody told me she's an angel… for Nanna.
Anusha's idea: babies are all nice with dad and play tantrums with moms. Kind to Nanna."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import nanna_arm_down, nanna_body, nanna_sleeve


def nanna_hold(pal, NX, NY, NS, sx, head_kw, sith_head_kw, sith_extra=None):
    """Nanna standing with Sithara on his hip (side sx), like kit.amma_hold."""
    SX = NX + sx * 205 * NS
    SY = NY + 232 * NS
    SS = 0.8 * NS
    lap = SY + 232 * SS
    edge = SX - sx * 94 * SS
    wrist = SX + sx * (94 * SS - 68 * NS)
    b = (1075 - NY) / NS
    grp = (nanna_arm_down(pal, -sx) + anu_upper_arm_hold(pal, sx, (lap - NY) / NS) + nanna_body(pal, b)
           + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1))
    s = [G(grp, NX, NY, NS), G(tha_head(pal, **head_kw), NX, NY, NS)]
    s.append(G(sithara_seated(pal, arms="sides"), SX, SY, SS))
    s.append(G(sithara_head(pal, **sith_head_kw), SX, SY, SS))
    if sith_extra:
        s.append(G(sith_extra, SX, SY, SS))
    s.append(tube2(edge - sx * 14 * NS, lap + 4 * NS, wrist, lap, 44 * NS, 38 * NS))
    s.append(G(hand2(grip=True), wrist, lap, NS, rot=25 * sx, flip=sx < 0))
    return "".join(s), (SX, SY, SS)


def nanna_stand(pal, NX, NY, NS, head_kw):
    b = (1075 - NY) / NS
    g = (nanna_arm_down(pal, -1) + nanna_arm_down(pal, 1) + nanna_body(pal, b)
         + nanna_sleeve(pal, -1) + nanna_sleeve(pal, 1) + tha_head(pal, **head_kw))
    return G(g, NX, NY, NS)


def room(pid):
    return floor(930) + window(pid, 690, 120, 930, 340, "clear", curtains=True) + plant(960, 930, 0.8)


def heart_s(x, y, r):
    d = (f"M {x} {y+r*0.9} C {x-r*1.4} {y} {x-r} {y-r} {x} {y-r*0.35} "
         f"C {x+r} {y-r} {x+r*1.4} {y} {x} {y+r*0.9} Z")
    return SK(d, 2.2, "#ffffff", ghost=False)


# ------------------------------------------------------------------ panels
def n1(pid):
    pal = Pal(pid)
    s = [room(pid)]
    g, (SX, SY, SS) = nanna_hold(pal, 400, 460, 0.82, 1,
                                 dict(eyes="happy", brows="raised", mouth="smile"),
                                 dict(eyes="proud", brows="raised", mouth="smile"))
    s.append(g)
    # angelic glow round Sithara
    s.append(E(SX, SY - 190 * SS, 50, 12, 3.2, "none") + E(SX, SY - 190 * SS, 50, 12, 1.2, "none", op=0.35))
    for (x, y, r) in [(SX - 110, SY - 40, 16), (SX + 112, SY - 70, 18), (SX + 120, SY + 60, 12), (SX - 100, SY + 90, 12)]:
        s.append(sparkle(x, y, r, 2.4))
    s.append(heart_s(SX + 90, SY - 140, 14) + heart_s(SX + 130, SY - 112, 10))
    html = (caption(46, 46, 600, "Nobody told me she’s an angel…<br>for Nanna.", 40)
            + balloon(46, 210, 360, "She’s SO easy!", 40, tail=(250, 30, 70))
            + sfx(SX + 40, SY - 226, "hee hee!", 40, rot=-8, weight=400)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def n2(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(nanna_stand(pal, 230, 470, 0.8, dict(eyes="happy", brows="normal", mouth="smile", gaze=(6, 0))))
    quiver = (P("M -40 100 q 8 -6 16 0 q 8 6 16 0 q 8 -6 16 0 q 8 6 16 0", 2.2)
              + P("M -112 -10 l -14 -6 M -114 10 l -16 0 M 112 -10 l 14 -6 M 114 10 l 16 0", 2.2))
    g, (SX, SY, SS) = amma_hold(pal, 730, 470, 0.8, -1,
                                dict(eyes="open", brows="raised", mouth="smile", gaze=(-7, 4)),
                                dict(eyes="wide", brows="sad", mouth="flat", gaze=(4, -4)),
                                sith_extra=quiver)
    s.append(g)
    html = (caption(46, 46, 520, "Then I hold her for one minute.", 40)
            + balloon(46, 200, 400, "Here, take her a sec.", 38, tail=(170, 20, 74))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def n3(pid):
    pal = Pal(pid)
    s = [room(pid)]
    s.append(nanna_stand(pal, 230, 470, 0.8, dict(eyes="wide", brows="alarm", mouth="agape", gaze=(6, 0))))
    flail = s_arm(-78, 104, -170, -40) + s_arm(78, 104, 150, -60)
    tears = (P("M -130 -60 l -18 -10", 2.4) + P("M 128 -70 l 20 -12", 2.4))
    g, (SX, SY, SS) = amma_hold(pal, 730, 470, 0.8, -1,
                                dict(eyes="tired", brows="normal", mouth="flat", gaze=(0, 0)),
                                dict(eyes="cry", brows="sad", mouth="wail"),
                                sith_extra=tears)
    s.append(g)
    s.append(G(flail, SX, SY, SS))
    s.append(tear(SX - 120, SY - 80, 1.3, -30) + tear(SX + 116, SY - 96, 1.3, 30))
    html = (balloon(46, 110, 420, "What did you DO?!", 40, tail=(184, 6, 132))
            + burst2(300, 320, 330, 170, "WAAAH!", 56, seed=4)
            + balloon(690, 210, 330, "I held her.", 40, tail=(90, -14, 70))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", n1), ("2", n2), ("3", n3)]
