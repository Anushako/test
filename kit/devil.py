"""Nobody told me: the crying comes with a committee.
Anusha's single-comic idea: the baby cries; exhausted Amma has two personas on her shoulders.
Devil: "It's okay to smack her." (kept as written, Anusha's call; no hitting shown)
Angel: "Poor baby, maybe something's bothering her."
Amma just keeps rocking her."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from cast import _heart

TINT = 0.13
DARK = "#6a665f"     # devil's tee


# ------------------------------------------------------------------ mini personas (local coords, head at 0,0)
def mini_tee(fill, heart=True):
    body = ("M -32 132 C -96 138 -140 156 -150 226 L -150 300 Q 0 318 150 300 L 150 226 "
            "C 140 156 96 138 32 132 C 18 146 -18 146 -32 132 Z")
    out = [FILLONLY("M -27 70 L -29 146 L 29 146 L 27 70 Z", FILL),
           SK("M -26 92 L -28 140 M 26 92 L 28 140", 2.8),
           SK(body, 3, fill),
           P("M -38 134 C -30 172 30 172 38 134", 2.6)]
    if heart:
        out.append(SK(_heart(48, 226, 16), 2.2, LIGHT if fill == FILL else "#ffffff", ghost=False))
    return "".join(out)


def bat_wing(sx):
    d = (f"M {sx*120} 170 C {sx*200} 90 {sx*280} 70 {sx*330} 110 "
         f"C {sx*300} 130 {sx*300} 160 {sx*312} 190 C {sx*276} 176 {sx*252} 190 {sx*246} 224 "
         f"C {sx*214} 206 {sx*186} 214 {sx*176} 248 C {sx*160} 220 {sx*140} 210 {sx*120} 220 Z")
    return SK(d, 3, MID) + P(f"M {sx*130} 186 L {sx*322} 112 M {sx*130} 196 L {sx*300} 184 M {sx*128} 206 L {sx*238} 220", 1.4, op=0.6)


def feather_wing(sx):
    """Rounded angel wing with scalloped feather tips."""
    d = (f"M {sx*118} 176 C {sx*150} 96 {sx*230} 48 {sx*318} 58 "
         f"C {sx*350} 62 {sx*352} 96 {sx*326} 108 "
         f"Q {sx*346} 136 {sx*312} 150 "
         f"Q {sx*326} 182 {sx*286} 190 "
         f"Q {sx*290} 222 {sx*248} 222 "
         f"Q {sx*240} 252 {sx*200} 244 "
         f"Q {sx*180} 268 {sx*140} 250 Z")
    lines = (f"M {sx*160} 196 Q {sx*240} 120 {sx*318} 96 M {sx*156} 214 Q {sx*230} 170 {sx*302} 150 "
             f"M {sx*150} 230 Q {sx*200} 210 {sx*252} 210")
    return SK(d, 3, "#ffffff") + P(lines, 1.3, op=0.5)


def horns():
    out = []
    for sx in (-1, 1):
        d = f"M {sx*34} -100 C {sx*44} -150 {sx*70} -176 {sx*96} -184 C {sx*86} -160 {sx*78} -128 {sx*66} -92 Z"
        out.append(SK(d, 3, MID))
    return "".join(out)


def devil_tail():
    d = "M 90 290 C 170 330 210 290 236 240 C 250 214 262 206 280 200"
    tip = "M 266 186 L 304 192 L 282 224 Z"
    return P(d, 5) + P(d, 2.4, stroke=MID) + SK(tip, 2.6, MID)


def trident():
    shaft = P("M -196 330 L -196 40", 5)
    head = P("M -230 70 Q -228 30 -232 10 M -196 40 L -196 0 M -162 70 Q -164 30 -160 10 M -230 70 Q -196 92 -162 70", 4)
    tips = "".join(SK(f"M {x-10} {y+6} L {x} {y-16} L {x+10} {y+6} Z", 2, INK, ghost=False)
                   for (x, y) in [(-232, 8), (-196, -2), (-160, 8)])
    return shaft + head + tips


DEVIL_FACE = (P("M -58 -30 L -16 -12", 4) + P("M 16 -12 L 58 -30", 4)               # sharp V brows
              + P("M -40 52 Q 0 86 40 52", 3.2) + P("M -40 52 Q 0 64 40 52", 2)     # sly grin
              + P("M 34 50 L 46 44", 2.4))
ANGEL_FACE = (P("M -54 -26 Q -36 -40 -14 -30", 3) + P("M 14 -30 Q 36 -40 54 -26", 3)   # soft worried brows
              + E(0, 64, 13, 10, 2.6, INK))                                          # little "oh" mouth


def mini_devil(pal):
    puff = dcloud(-70, 310, 1.5, fill=MID) + dcloud(80, 316, 1.3, fill=MID)
    g = (bat_wing(-1) + bat_wing(1) + devil_tail() + amma_ponytail(pal, 1) + mini_tee(DARK) + puff
         + horns() + amma_head(pal, eyes="open", brows="x", mouth="x", gaze=(5, 4)) + DEVIL_FACE
         + trident()
         + tube2(-150, 250, -196, 200, 36, 30) + C(-196, 196, 20, w=2.8, fill=FILL))
    return g


def mini_angel(pal):
    halo = E(0, -170, 70, 18, 4, "none") + E(0, -170, 70, 18, 1.4, "none", op=0.4)
    puff = dcloud(-70, 310, 1.5, fill="#ffffff") + dcloud(80, 316, 1.3, fill="#ffffff")
    g = (feather_wing(-1) + feather_wing(1) + amma_ponytail(pal, -1) + mini_tee(FILL) + puff
         + amma_head(pal, eyes="open", brows="x", mouth="x", gaze=(-5, 4)) + ANGEL_FACE + halo)
    return g


# ------------------------------------------------------------------ panel
AX, AY, AS = 540, 560, 0.86


def dv1(pid):
    pal = Pal(pid)
    s = [floor(905), wall_clock(118, 770, 40, 3, 0)]
    # Amma, exhausted, rocking crying Sithara on her hip
    cry_arms = s_arm(-78, 104, -150, -10) + s_arm(78, 104, 150, -10)
    g, (SX, SY, SS) = amma_hold(pal, AX, AY, AS, 1,
                                dict(eyes="tired", brows="worried", mouth="flat", gaze=(7, 5)),
                                dict(eyes="cry", brows="sad", mouth="wail"),
                                sith_arms="none", sith_extra=cry_arms)
    s.append(g)
    s.append(G(messy(), AX, AY, AS))
    # rocking motion arcs
    for (x, y, sx) in [(410, 780, -1), (395, 830, -1), (930, 860, 1), (948, 905, 1)]:
        s.append(P(f"M {x} {y} q {sx*16} 22 0 44", 2.6, op=0.75))
    # tears flying off Sithara
    for (x, y, r) in [(SX - 96, SY - 70, -30), (SX + 98, SY - 74, 30)]:
        s.append(G(SK("M 0 -14 C 8 -2 10 6 0 12 C -10 6 -8 -2 0 -14 Z", 2.2, "#ffffff", ghost=False), x, y, 1.0, rot=r))
    # the committee
    s.append(G(mini_devil(pal), 246, 525, 0.45))
    s.append(G(mini_angel(pal), 830, 480, 0.45))
    s.append(night(TINT))
    html = (caption(46, 46, 580, "Nobody told me the crying comes with a committee.", 40)
            + balloon(46, 214, 420, "“It’s okay to smack her.”", 38, tail=(200, -4, 96), pad="24px 30px")
            + balloon(636, 110, 400, "“Poor baby, maybe something’s bothering&nbsp;her.”", 33, tail=(194, -2, 104),
                      pad="22px 30px")
            + sfx(832, 712, "WAAAH!", 56, rot=8)
            + caption(46, 878, 330, "Me: still rocking her. Hour two.", 36)
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", dv1)]
