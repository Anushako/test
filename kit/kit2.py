"""Props and characters for episodes 5-6 (Nap Time, Monkey Business)."""
from kit import *
from panels import wheel

MFUR = "#9a958c"
MFACE = "#efe8d6"
MPAW = "#d9d4c9"
ROAD = "#d9d4c9"


# ------------------------------------------------------------------ small props
def leaf(s=1.0, rot=0, x=0, y=0):
    d = "M 0 0 C 10 -16 34 -16 46 0 C 34 16 10 16 0 0 Z"
    return G(SK(d, 2, "#bdb8ae", ghost=False) + P("M 0 0 L 46 0", 1.2), x, y, s, rot=rot)


def biscuit(x, y, r=18, bitten=False):
    out = [C(x, y, r, w=2.4, fill=LIGHT)]
    for (dx, dy) in [(-6, -6), (6, -4), (-2, 6), (8, 7), (-9, 4)]:
        out.append(C(x + dx * r / 18, y + dy * r / 18, 1.6, w=0.6, fill=INK))
    if bitten:
        out.append(C(x + r * 0.8, y - r * 0.6, r * 0.45, w=2, fill=PAPER))
    return "".join(out)


def pacifier(x, y, s=1.0):
    return G(E(0, 0, 22, 14, 2.6, "#ffffff") + C(0, 0, 6, w=2, fill=LIGHT) + P("M -10 12 C -12 28 12 28 10 12", 2.4), x, y, s)


# ------------------------------------------------------------------ bedroom
def doorway_back(x0, y0, x1, y1):
    s = [SK(f"M {x0-18} {y0-18} L {x1+18} {y0-18} L {x1+18} {y1} L {x0-18} {y1} Z", 3, FILL)]
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6, "#8a857c", ghost=False))
    s.append(FILLONLY(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", "url(#{}-hatch)"))
    return "".join(s)


def door_panel(x0, y0, x1, y1, knob_left=True):
    s = [SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.8, "#e6e1d5")]
    if x1 - x0 > 90:
        s.append(SK(f"M {x0+24} {y0+30} L {x1-24} {y0+30} L {x1-24} {y0+260} L {x0+24} {y0+260} Z", 2, LIGHT, ghost=False))
        s.append(SK(f"M {x0+24} {y0+300} L {x1-24} {y0+300} L {x1-24} {y0+620} L {x0+24} {y0+620} Z", 2, LIGHT, ghost=False))
    kx = x0 + 22 if knob_left else x1 - 22
    s.append(C(kx, y0 + 290, 9, w=2.4, fill=MID))
    return "".join(s)


def crib_back(x0, x1, ytop, ymat, pal):
    s = [SK(f"M {x0} {ytop-30} L {x1} {ytop-30} L {x1} {ytop-8} L {x0} {ytop-8} Z", 2.6, FILL)]
    for x in range(int(x0) + 30, int(x1), 56):
        s.append(P(f"M {x} {ytop-8} L {x} {ymat}", 7, stroke="#d9d4c9"))
    s.append(SK(f"M {x0+6} {ymat} L {x1-6} {ymat} L {x1-6} {ymat+40} L {x0+6} {ymat+40} Z", 2.4, "#f3f0e8"))
    return "".join(s)


def crib_front(x0, x1, ytop, ybot, pal, gap=None):
    s = []
    for x in range(int(x0) + 30, int(x1), 56):
        if gap and gap[0] <= x <= gap[1]:
            continue
        s.append(SK(f"M {x-7} {ytop+18} L {x+7} {ytop+18} L {x+7} {ybot} L {x-7} {ybot} Z", 2.2, FILL, ghost=False))
    s.append(SK(f"M {x0-10} {ytop} Q {x0-10} {ytop-6} {x0} {ytop-6} L {x1} {ytop-6} Q {x1+10} {ytop-6} {x1+10} {ytop} "
                f"L {x1+10} {ytop+20} L {x0-10} {ytop+20} Z", 2.8, FILL))
    s.append(SK(f"M {x0} {ybot} L {x1} {ybot} L {x1} {ybot+22} L {x0} {ybot+22} Z", 2.6, FILL))
    for px in (x0 - 26, x1 + 4):
        s.append(SK(f"M {px} {ytop-50} Q {px+11} {ytop-64} {px+22} {ytop-50} L {px+22} {ybot+110} L {px} {ybot+110} Z", 2.8, FILL))
    return "".join(s)


def sithara_lying(pal, x, y, s, head_kw, clues=False):
    out = [E(x - 20 * s, y + 46 * s, 150 * s, 46 * s, 3, "#ffffff", ghost=True)]
    head = sithara_head(pal, **head_kw)
    if clues:
        head += leaf(1.3, 35, 26, -150)
        head += f'<ellipse cx="-64" cy="44" rx="22" ry="11" fill="{SOFT}" opacity="0.35"></ellipse>'
        head += P("M -78 40 L -52 48 M -74 48 L -56 52", 1.2, op=0.6)
    out.append(G(head, x, y, s, rot=-75))
    bx = x + 82 * s
    d = (f"M {bx} {y+84*s} C {bx-14*s} {y+10*s} {bx+30*s} {y-56*s} {bx+120*s} {y-58*s} "
         f"C {bx+220*s} {y-64*s} {bx+300*s} {y-40*s} {bx+340*s} {y+14*s} L {bx+352*s} {y+84*s} Z")
    out.append(SK(d, 3, FILL))
    for (dx, dy) in [(60, -10), (140, -30), (220, -20), (290, 10), (110, 40), (200, 40), (270, 56)]:
        out.append(SK(star(bx + dx * s, y + dy * s, 11 * s), 1.4, LIGHT, ghost=False))
    out.append(P(f"M {bx+10*s} {y+20*s} Q {bx+40*s} {y-6*s} {bx+90*s} {y-6*s}", 1.6, op=0.6))
    if clues:
        cp = f"M {bx+300*s} {y+84*s} L {bx+400*s} {y+92*s} L {bx+344*s} {y+40*s} Z"
        out.append(SK(cp, 2.4, LIGHT))
        out.append(FILLONLY(cp, pal.hatch))
    return "".join(out)


def sithara_back_standing(pal, wind=1):
    out = []
    out.append(SK("M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z", 3, FILL))
    out.append(SK("M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z", 3, FILL))
    out.append(E(-44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(E(44, 350, 36, 16, 3, FILL, ghost=True))
    for sx in (-1, 1):
        out.append(s_arm(sx * 70, 112, sx * 150, 196))
    out.append(SK("M -62 84 C -92 110 -104 190 -92 250 L 92 250 C 104 190 92 110 62 84 C 30 100 -30 100 -62 84 Z", 3.2, FILL))
    cape = (f"M -50 92 C -92 160 -112 250 {-104+40*wind} 330 Q -40 346 0 332 Q 70 352 {130+60*wind} {316-20*wind} "
            f"C {110+30*wind} 250 92 160 50 92 Q 0 108 -50 92 Z")
    out.append(SK(cape, 3, LIGHT))
    out.append(FILLONLY(f"M 20 110 C 60 180 {100+40*wind} 260 {130+60*wind} {316-20*wind} Q 70 352 20 336 Z", pal.hatch))
    out.append(P("M -20 110 C -30 200 -40 260 -50 336", 1.6, op=0.7))
    out.append(P("M 10 112 C 20 200 30 270 40 338", 1.6, op=0.7))
    out.append(sithara_back_head(pal))
    out.append(SK("M 0 98 L -24 86 L -22 112 Z", 2.2, LIGHT))
    out.append(SK("M 0 98 L 24 86 L 22 112 Z", 2.2, LIGHT))
    return "".join(out)


def sithara_hero(pal, head_kw):
    """Front view, cape blowing right, left hand on hip, right arm raised up-back."""
    out = []
    out.append(SK("M -58 96 C -96 180 -112 290 -96 382 C -50 404 0 392 40 410 C 120 400 200 410 300 340 "
                  "C 240 300 180 230 150 160 C 120 118 90 104 58 96 Z", 3, LIGHT))
    out.append(FILLONLY("M 60 120 C 110 200 170 280 260 350 C 180 390 120 396 80 402 C 70 300 66 200 60 120 Z", pal.hatch))
    out.append(SK("M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z", 3, FILL))
    out.append(SK("M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z", 3, FILL))
    out.append(E(-44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(E(44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(sithara_torso(pal))
    sx = -1  # frame-right hand on hip
    d = (f"M {-70*sx} 112 C {-114*sx} 120 {-148*sx} 152 {-142*sx} 184 C {-136*sx} 210 {-112*sx} 216 "
         f"{-92*sx} 214 L {-92*sx} 190 C {-104*sx} 188 {-114*sx} 180 {-112*sx} 170 C {-108*sx} 152 "
         f"{-94*sx} 146 {-80*sx} 148 Z")
    out.append(SK(d, 3, FILL))
    out.append(C(-94 * sx, 202, 19, w=3, fill=FILL))
    out.append(s_arm(-70, 112, -150, -150, 38, 32, 21))
    out.append(sithara_head(pal, **head_kw))
    out.append(SK("M 0 100 L -26 86 L -24 114 Z", 2.4, LIGHT))
    out.append(SK("M 0 100 L 26 86 L 24 114 Z", 2.4, LIGHT))
    return "".join(out)


# ------------------------------------------------------------------ street
def window_open(pid, x0, y0, x1, y1, outside="", key="wo"):
    cid = f"{pid}-{key}"
    w, h = x1 - x0, y1 - y0
    s = [SK(f"M {x0-16} {y0-16} L {x1+16} {y0-16} L {x1+16} {y1+16} L {x0-16} {y1+16} Z", 3, FILL)]
    s.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"></rect></clipPath>')
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6, "#f6f2ea", ghost=False))
    s.append(f'<g clip-path="url(#{cid})">{outside}</g>')
    for sx, xe in ((-1, x0), (1, x1)):
        d = f"M {xe} {y0} L {xe+sx*70} {y0+26} L {xe+sx*70} {y1+6} L {xe} {y1} Z"
        s.append(SK(d, 2.8, "#e9e4d8"))
        s.append(SK(f"M {xe+sx*12} {y0+30} L {xe+sx*58} {y0+46} L {xe+sx*58} {y1-16} L {xe+sx*12} {y1-24} Z", 1.8, "#f6f2ea", ghost=False))
    s.append(SK(f"M {x0-30} {y1+16} L {x1+30} {y1+16} L {x1+26} {y1+34} L {x0-26} {y1+34} Z", 2.8, FILL))
    return "".join(s)


def tanker_side(pal):
    out = [SK("M -210 -64 L 214 -64 L 214 -44 L -210 -44 Z", 2.6, HAIR)]
    tank = "M -170 -190 L 50 -190 C 96 -190 96 -64 50 -64 L -170 -64 C -216 -64 -216 -190 -170 -190 Z"
    out.append(SK(tank, 3, LIGHT))
    out.append(FILLONLY("M -200 -110 L 80 -110 L 80 -66 L -200 -66 Z", pal.hatch))
    for x in (-110, -10):
        out.append(P(f"M {x} -190 L {x} -64", 2, op=0.7))
    out.append(SK("M 104 -44 L 104 -176 Q 104 -192 120 -192 L 170 -192 Q 196 -188 204 -160 L 218 -100 L 218 -44 Z", 3, FILL))
    out.append(SK("M 150 -178 L 176 -178 Q 190 -174 196 -152 L 204 -112 L 150 -112 Z", 2.2, "#e9e4d8", ghost=False))
    for x in (-150, -64, 168):
        out.append(wheel(x, -34, 34))
    return "".join(out)


def tanker_front(pal, cx, top, w=440):
    hw = w / 2
    s = [SK(f"M {cx-hw*0.9} {top+90} C {cx-hw*0.9} {top-30} {cx+hw*0.9} {top-30} {cx+hw*0.9} {top+90} Z", 3, LIGHT)]
    s.append(FILLONLY(f"M {cx+hw*0.3} {top+90} C {cx+hw*0.5} {top+10} {cx+hw*0.85} {top+20} {cx+hw*0.9} {top+90} Z", pal.hatch))
    s.append(SK(f"M {cx-hw} {top+110} Q {cx-hw} {top+70} {cx-hw+40} {top+70} L {cx+hw-40} {top+70} Q {cx+hw} {top+70} "
                f"{cx+hw} {top+110} L {cx+hw} {top+480} L {cx-hw} {top+480} Z", 3.2, FILL))
    s.append(SK(f"M {cx-130} {top+82} L {cx+130} {top+82} L {cx+130} {top+122} L {cx-130} {top+122} Z", 2.4, "#ffffff", ghost=False))
    for sx in (-1, 1):
        x_in, x_out = cx + sx * 8, cx + sx * (hw - 28)
        d = f"M {x_in} {top+140} L {x_out} {top+140} L {x_out} {top+280} L {x_in} {top+280} Z"
        s.append(SK(d, 2.6, "#e9e4d8"))
        s.append(P(f"M {x_in+sx*30} {top+268} L {x_in+sx*110} {top+150}", 2.4, stroke="#ffffff"))
        s.append(P(f"M {x_in+sx*70} {top+268} L {x_in+sx*150} {top+150}", 1.6, stroke="#ffffff"))
        s.append(P(f"M {cx+sx*(hw-4)} {top+160} L {cx+sx*(hw+40)} {top+150} L {cx+sx*(hw+40)} {top+240}", 3))
        s.append(SK(f"M {cx+sx*(hw+26)} {top+180} L {cx+sx*(hw+56)} {top+180} L {cx+sx*(hw+56)} {top+250} L {cx+sx*(hw+26)} {top+250} Z",
                    2.4, MID))
        s.append(C(cx + sx * (hw - 64), top + 360, 34, w=3, fill="#ffffff", ghost=True))
        s.append(C(cx + sx * (hw - 64), top + 360, 18, w=1.6, fill=LIGHT))
        s.append(SK(f"M {cx+sx*(hw-90)} {top+480} L {cx+sx*(hw-10)} {top+480} L {cx+sx*(hw-10)} {top+580} L {cx+sx*(hw-90)} {top+580} Z",
                    2.6, INK))
    s.append(P(f"M {cx-60} {top+274} L {cx-10} {top+236} M {cx+60} {top+274} L {cx+110} {top+236}", 3.4))
    s.append(SK(f"M {cx-hw*0.5} {top+310} L {cx+hw*0.5} {top+310} L {cx+hw*0.5} {top+420} L {cx-hw*0.5} {top+420} Z", 2.8, MID))
    for k in range(5):
        y = top + 326 + k * 20
        s.append(P(f"M {cx-hw*0.5+10} {y} L {cx+hw*0.5-10} {y}", 2.4, stroke="#5c5c5c"))
    s.append(SK(f"M {cx-hw-14} {top+440} L {cx+hw+14} {top+440} L {cx+hw+14} {top+490} L {cx-hw-14} {top+490} Z", 3, HAIR))
    s.append(SK(f"M {cx-62} {top+450} L {cx+62} {top+450} L {cx+62} {top+480} L {cx-62} {top+480} Z", 2, "#ffffff", ghost=False))
    return "".join(s)


def tiny_runner(x, y, s=1.0):
    out = [C(0, -118, 14, w=2.2, fill=FILL)]
    out.append(P("M 0 -104 L 4 -56", 4))
    out.append(P("M 2 -94 L -16 -128 M 2 -94 L 22 -126", 3))
    out.append(P("M 4 -56 L -14 -26 L -6 0 M 4 -56 L 22 -30 L 34 -18", 3.4))
    out.append(SK("M -10 -66 L 18 -66 L 22 -40 L -14 -40 Z", 1.8, FILL, ghost=False))
    return G("".join(out), x, y, s)


def veg_cart(x0, x1, y, pal, wheel_r=70):
    out = []
    out.append(P(f"M {x1-20} {y+20} L {x1+70} {y-6}", 7))
    rr = random.Random(5)
    for k in range(26):
        vx = rr.uniform(x0 + 30, x1 - 30)
        vy = y - rr.uniform(0, 46)
        kind = rr.choice(["tom", "tom", "onion", "brinjal", "cab"])
        if kind == "tom":
            out.append(C(vx, vy, 18, w=2.2, fill=LIGHT))
            out.append(P(f"M {vx-6} {vy-16} L {vx} {vy-12} L {vx+6} {vy-16}", 1.6))
        elif kind == "onion":
            out.append(C(vx, vy, 16, w=2.2, fill="#f3f0e8"))
            out.append(P(f"M {vx} {vy-16} L {vx+2} {vy-26}", 1.6))
        elif kind == "brinjal":
            out.append(G(E(0, 0, 26, 13, 2.2, HAIR) + P("M 22 -6 L 32 -12", 2), vx, vy, 1.0, rot=rr.uniform(-30, 30)))
        else:
            out.append(C(vx, vy, 26, w=2.2, fill="#e9e4d8"))
            out.append(P(f"M {vx-14} {vy} Q {vx} {vy-14} {vx+14} {vy}", 1.4))
    out.append(SK(f"M {x0} {y} L {x1} {y} L {x1-10} {y+44} L {x0+10} {y+44} Z", 3, "#d4cfc4"))
    out.append(P(f"M {x0+10} {y+22} L {x1-10} {y+22}", 1.4, op=0.7))
    wx, wy = x1 - 90, y + 44 + wheel_r * 0.6
    out.append(C(wx, wy, wheel_r, w=3.4, fill="none", ghost=True))
    out.append(C(wx, wy, wheel_r - 10, w=1.6, fill="none"))
    for k in range(8):
        a = math.radians(k * 45)
        out.append(P(f"M {wx} {wy} L {wx+(wheel_r-8)*math.cos(a):.1f} {wy+(wheel_r-8)*math.sin(a):.1f}", 2.2))
    out.append(C(wx, wy, 9, w=2, fill=MID))
    return "".join(out)


def vendor(pal, b=330):
    out = []
    out.append(FILLONLY("M -29 70 L -31 140 L 31 140 L 29 70 Z", FILL))
    out.append(SK("M -28 92 L -30 136 M 28 92 L 30 136", 2.8))
    out.append(SK(f"M -34 128 C -100 136 -146 156 -154 230 L -160 {b} L 160 {b} L 154 230 C 146 156 100 136 34 128 Z", 3, FILL))
    vest = (f"M -96 150 C -84 200 -96 260 -100 {b} L 100 {b} C 96 260 84 200 96 150 C 74 144 56 150 44 134 "
            f"Q 0 196 -44 134 C -56 150 -74 144 -96 150 Z")
    out.append(SK(vest, 2.6, "#ffffff"))
    out.append(SK("M 40 132 L 90 144 L 130 330 L 88 330 L 56 170 Z", 2.4, LIGHT))
    for y in range(160, 330, 34):
        out.append(P(f"M {60+ (y-150)*0.18} {y} L {96+(y-150)*0.2} {y+4}", 1.2, op=0.7))
    # head
    out.append(SK("M -80 -10 C -104 -14 -104 30 -78 28", 2.6, FILL))
    out.append(SK("M 80 -10 C 104 -14 104 30 78 28", 2.6, FILL))
    out.append(SK("M -82 -28 C -84 44 -60 98 0 102 C 60 98 84 44 82 -28 C 82 -90 46 -106 0 -106 C -46 -106 -82 -90 -82 -28 Z",
                  3.2, FILL))
    out.append(FILLONLY("M -80 6 C -74 70 -44 100 0 102 C 44 100 74 70 80 6 L 66 12 C 62 62 38 86 0 90 C -38 86 -62 62 -66 12 Z",
                        pal.stip))
    out.append(SK("M -90 -24 C -100 -110 100 -110 90 -24 C 60 -44 -60 -44 -90 -24 Z", 2.8, LIGHT))
    out.append(P("M -70 -50 Q 0 -70 70 -50 M -60 -76 Q 0 -94 60 -76", 1.6, op=0.7))
    out.append(SK("M 84 -40 C 110 -52 120 -30 104 -16 C 118 -6 106 14 90 2 Z", 2.4, LIGHT))
    for sx in (-1, 1):
        ex = 32 * sx
        out.append(E(ex, 2, 15, 15, 2.4, "#ffffff"))
        out.append(C(ex, 3, 5, w=1, fill=INK))
        out.append(P(f"M {ex-20} -26 Q {ex} -38 {ex+20} -26", 4, stroke="#8d887f"))
        out.append(P(f"M {ex-12} 22 Q {ex} 28 {ex+12} 22", 1.2, op=0.6))
    out.append(P("M 0 16 Q 10 36 0 42 Q -6 44 -10 40", 2.4))
    out.append(SK("M -60 62 C -40 40 -10 44 0 52 C 10 44 40 40 60 62 C 46 58 30 60 20 64 C 10 62 4 60 0 60 "
                  "C -4 60 -10 62 -20 64 C -30 60 -46 58 -60 62 Z", 2.4, "#ffffff", ghost=False))
    out.append(SK("M -20 68 Q 0 64 20 68 Q 22 94 0 96 Q -22 94 -20 68 Z", 2.6, "#3a3a3a", ghost=False))
    return "".join(out)


# ------------------------------------------------------------------ balcony
def balcony_bg(pid, pal, rail_y, tree=True):
    s = [cloud(300, 300, 0.7), cloud(720, 260, 0.55)]
    for (bx, bw, bt) in [(40, 150, 470), (180, 120, 520), (300, 170, 440), (460, 130, 500), (580, 160, 460),
                         (730, 120, 520)]:
        s.append(SK(f"M {bx} {rail_y} L {bx} {bt} L {bx+bw} {bt} L {bx+bw} {rail_y} Z", 2.2, "#efeae0", ghost=False))
        for wy in range(bt + 24, rail_y - 20, 52):
            for wx in range(bx + 18, bx + bw - 24, 40):
                s.append(SK(f"M {wx} {wy} L {wx+20} {wy} L {wx+20} {wy+26} L {wx} {wy+26} Z", 1.4, "#e3ded3", ghost=False))
    if tree:
        s.append(SK(f"M 930 {rail_y} L 944 380 L 976 380 L 990 {rail_y} Z", 2.6, MID))
        canopy = ("M 840 400 C 790 380 800 300 850 290 C 840 220 910 190 950 220 C 980 170 1060 190 1060 250 "
                  "L 1060 420 C 1040 450 980 440 960 420 C 930 450 860 440 840 400 Z")
        s.append(SK(canopy, 3, LIGHT))
        s.append(FILLONLY("M 960 300 C 1000 300 1040 330 1060 360 L 1060 420 C 1040 450 980 440 960 420 Z", pal.hatch))
        s.append(P("M 944 400 L 900 350 M 970 390 L 1010 330", 2.4))
    return "".join(s)


def railing(rail_y, floor_y, pal):
    s = [FILLONLY(f"M 30 {floor_y} L 1050 {floor_y} L 1050 1050 L 30 1050 Z", "#ebe6da")]
    for yy in range(floor_y + 30, 1050, 40):
        s.append(P(f"M 30 {yy} L 1050 {yy}", 1.1, op=0.35))
    for x in range(64, 1050, 64):
        s.append(SK(f"M {x-7} {rail_y+16} L {x+7} {rail_y+16} L {x+7} {floor_y} L {x-7} {floor_y} Z", 2, FILL, ghost=False))
    s.append(SK(f"M 30 {rail_y-16} L 1050 {rail_y-16} L 1050 {rail_y+16} L 30 {rail_y+16} Z", 3, FILL))
    s.append(SK(f"M 30 {floor_y-16} L 1050 {floor_y-16} L 1050 {floor_y} L 30 {floor_y} Z", 2.6, MID))
    return "".join(s)


def clothes(y0=150, y1=176):
    def ly(x):
        return y0 + (y1 - y0) * (x - 30) / 1020
    s = [P(f"M 30 {y0} L 1050 {y1}", 2.2)]
    x = 420
    y = ly(x)
    s.append(SK(f"M {x-70} {y} L {x+70} {y} L {x+110} {y+40} L {x+84} {y+66} L {x+60} {y+52} L {x+60} {y+170} "
                f"L {x-60} {y+170} L {x-60} {y+52} L {x-84} {y+66} L {x-110} {y+40} Z", 2.6, NTEE))
    s.append(SK(f"M {x-24} {y} Q {x} {y+22} {x+24} {y}", 2, FILL, ghost=False))
    x = 640
    y = ly(x)
    s.append(SK(f"M {x-60} {y} L {x+60} {y} L {x+60} {y+190} L {x-60} {y+190} Z", 2.6, "#f3f0e8"))
    for k in range(3):
        s.append(P(f"M {x-60} {y+130+k*16} L {x+60} {y+130+k*16}", 2, stroke="#8a857c"))
    for x in (380, 460, 600, 680):
        yy = ly(x)
        s.append(SK(f"M {x-4} {yy-10} L {x+4} {yy-10} L {x+4} {yy+12} L {x-4} {yy+12} Z", 1.6, MID, ghost=False))
    return "".join(s)


def tiny_onesie(x, y, s=1.0):
    d = "M -34 0 L 34 0 L 60 26 L 44 46 L 30 36 L 30 110 Q 0 126 -30 110 L -30 36 L -44 46 L -60 26 Z"
    return G(SK(d, 2.4, FILL) + SK(star(0, 52, 16), 1.8, LIGHT, ghost=False), x, y, s)


# ------------------------------------------------------------------ monkey
def monkey_head(pal, expr="grin", gaze=(0, 0)):
    out = []
    for sx in (-1, 1):
        out.append(C(sx * 84, -6, 24, w=2.8, fill=MFUR, ghost=True))
        out.append(C(sx * 84, -6, 13, w=1.6, fill="#e9e4d8"))
    head = "M -80 4 C -86 -60 -44 -98 0 -98 C 44 -98 86 -60 80 4 C 82 54 46 88 0 90 C -46 88 -82 54 -80 4 Z"
    out.append(SK(head, 3, MFUR))
    out.append(FILLONLY(head, pal.fine))
    out.append(P("M -24 -94 L -14 -118 L -4 -98 L 6 -122 L 14 -98 L 26 -116 L 30 -92", 2.4))
    mask = "M 0 -46 C 22 -72 68 -64 64 -14 C 62 30 36 72 0 80 C -36 72 -62 30 -64 -14 C -68 -64 -22 -72 0 -46 Z"
    out.append(SK(mask, 2.6, MFACE))
    gx, gy = gaze
    if expr in ("grin", "neutral", "chew"):
        out.append(P("M -50 -26 Q -28 -40 -6 -26", 4.4))
        out.append(P("M 6 -26 Q 28 -40 50 -26", 4.4))
        for ex in (-26, 26):
            out.append(C(ex + gx, -8 + gy, 8, w=1, fill=INK))
            out.append(C(ex + gx + 3, -11 + gy, 2.5, w=0.5, fill="#ffffff", stroke="#ffffff"))
    elif expr == "scared":
        out.append(P("M -48 -44 Q -28 -56 -8 -40", 3.4))
        out.append(P("M 8 -40 Q 28 -56 48 -44", 3.4))
        for ex in (-26, 26):
            out.append(E(ex, -8, 14, 16, 2.4, "#ffffff"))
            out.append(C(ex + gx, -6 + gy, 4, w=1, fill=INK))
    elif expr == "meek":
        out.append(P("M -48 -30 Q -28 -32 -8 -44", 3.4))
        out.append(P("M 8 -44 Q 28 -32 48 -30", 3.4))
        for ex in (-26, 26):
            out.append(P(f"M {ex-12} -8 Q {ex} 2 {ex+12} -8", 3.2))
    out.append(C(-7, 20, 3.5, w=1, fill=INK))
    out.append(C(7, 20, 3.5, w=1, fill=INK))
    out.append(P("M -16 10 Q 0 4 16 10", 1.6, op=0.6))
    if expr == "grin":
        out.append(SK("M -36 36 Q 0 72 36 36 Q 0 48 -36 36 Z", 2.4, "#3a3a3a", ghost=False))
        out.append(FILLONLY("M -31 39 Q 0 52 31 39 L 28 46 Q 0 60 -28 46 Z", "#ffffff"))
        for tx in (-18, -6, 6, 18):
            out.append(P(f"M {tx} 44 L {tx} 52", 1.2))
    elif expr == "scared":
        out.append(P("M -24 48 q 6 -7 12 0 t 12 0 t 12 0 t 12 0", 2.6))
    elif expr == "meek":
        out.append(P("M -14 46 Q 0 54 14 46", 2.6))
    elif expr == "chew":
        out.append(P("M -18 46 Q 0 52 18 46", 2.6))
        out.append(f'<ellipse cx="44" cy="40" rx="16" ry="12" fill="{MFACE}" stroke="{INK}" stroke-width="2"></ellipse>')
    else:
        out.append(P("M -16 46 Q 0 50 16 46", 2.4))
    return "".join(out)


def monkey_body(pal, tail_side=1):
    out = []
    t = (f"M {tail_side*40} 236 C {tail_side*120} 256 {tail_side*176} 206 {tail_side*164} 130 "
         f"C {tail_side*154} 80 {tail_side*110} 90 {tail_side*120} 120")
    out.append(P(t, 16))
    out.append(P(t, 10, stroke=MFUR))
    torso = "M -52 70 C -82 120 -84 200 -62 244 L 62 244 C 84 200 82 120 52 70 C 30 82 -30 82 -52 70 Z"
    out.append(SK(torso, 3, MFUR))
    out.append(FILLONLY(torso, pal.fine))
    out.append(E(0, 168, 32, 54, 2, MPAW))
    for sx in (-1, 1):
        out.append(E(sx * 58, 226, 34, 30, 3, MFUR))
        out.append(SK(f"M {sx*44} 250 L {sx*96} 252 Q {sx*104} 262 {sx*94} 268 L {sx*40} 266 Z", 2.4, MPAW, ghost=False))
    return "".join(out)


def m_arm(x0, y0, x1, y1):
    return tube2(x0, y0, x1, y1, 28, 22, fill=MFUR) + E(x1, y1, 14, 12, 2.2, MPAW)


def monkey(pal, expr="grin", gaze=(0, 0), arms="", head_rot=0, tail_side=1, extra_back=""):
    """Sitting monkey, feet at local y ~268. arms: svg in local coords drawn over the body."""
    return (monkey_body(pal, tail_side) + extra_back + arms
            + G(monkey_head(pal, expr, gaze), 0, 0, 1.0, rot=head_rot))
