"""Builds the 8 panels: SVG illustration + HTML lettering overlays."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from lib import *
from cast import *

FONT_D = "'Patrick Hand', 'Comic Relief', cursive"
FONT_T = "'Cabin Sketch', 'Patrick Hand', cursive"


# ============================================================ lettering (HTML)
def _ghost():
    return ('<div style="position: absolute; inset: -3px; border: 1.3px solid rgba(42,42,42,0.3); '
            'border-radius: inherit; transform: translate(4px, -3px); pointer-events: none"></div>')


def balloon(x, y, w, text, size=38, tail=None, pad="28px 40px"):
    """tail = (base_x within balloon, dx, dy) -> tip relative to base on bottom edge."""
    t = ""
    if tail:
        bx, dx, dy = tail
        half = 17
        minx = min(-half, dx) - 8
        maxx = max(half, dx) + 8
        ox, oy = -minx, 16
        Wt, Ht = maxx - minx, oy + dy + 10
        fill = (f"M {ox-half} {oy-14} L {ox+half} {oy-14} L {ox+half} {oy} "
                f"Q {ox+dx*0.45+4} {oy+dy*0.5} {ox+dx} {oy+dy} Q {ox+dx*0.35-6} {oy+dy*0.5} {ox-half} {oy} Z")
        sides = (f"M {ox-half} {oy-5} L {ox-half} {oy} Q {ox+dx*0.35-6} {oy+dy*0.5} {ox+dx} {oy+dy} "
                 f"Q {ox+dx*0.45+4} {oy+dy*0.5} {ox+half} {oy} L {ox+half} {oy-5}")
        t = (f'<svg width="{Wt}" height="{Ht}" viewBox="0 0 {Wt} {Ht}" aria-hidden="true" '
             f'style="position: absolute; left: {bx-ox}px; top: calc(100% + 1.5px - {oy}px); overflow: visible">'
             f'<path d="{fill}" fill="#ffffff" stroke="none"></path>'
             f'<path d="{sides}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"></path>'
             f'</svg>')
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; box-sizing: border-box; '
            f'padding: {pad}; background: #ffffff; border: 3px solid {INK}; '
            f'border-radius: 50% 48% 52% 50% / 54% 50% 50% 46%; font-family: {FONT_D}; font-size: {size}px; '
            f'line-height: 1.12; text-align: center; color: #1f1f1f">'
            f'{_ghost()}<div style="position: relative">{text}</div>{t}</div>')


def caption(x, y, w, text, size=38):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; box-sizing: border-box; '
            f'padding: 18px 28px; background: #efe8d6; border: 3px solid {INK}; '
            f'border-radius: 6px 16px 8px 14px / 14px 6px 16px 8px; font-family: {FONT_D}; font-size: {size}px; '
            f'line-height: 1.15; color: #1f1f1f">{_ghost()}<div style="position: relative">{text}</div></div>')


def sfx(x, y, text, size=110, rot=-8, weight=700, color=INK):
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; transform: rotate({rot}deg); '
            f'transform-origin: left top; font-family: {FONT_T}; font-weight: {weight}; font-size: {size}px; '
            f'line-height: 1; color: {color}; white-space: nowrap; letter-spacing: 2px; '
            f'text-shadow: 4px 4px 0 #ffffff, -4px -4px 0 #ffffff, 4px -4px 0 #ffffff, -4px 4px 0 #ffffff, '
            f'0 5px 0 #ffffff, 5px 0 0 #ffffff">{text}</div>')


def burst(x, y, w, h, text, size=86, tail=None, seed=3):
    """Jagged shout balloon. tail = (tip_x, tip_y) in burst-local px."""
    cx, cy = w / 2, h / 2
    n = 22
    pts = []
    for i in range(n * 2):
        a = 2 * math.pi * i / (n * 2)
        jitter = 1 + 0.07 * math.sin(i * 2.7 + seed)
        r = (1.0 if i % 2 == 0 else 0.80) * jitter
        pts.append((cx + (w / 2 - 6) * r * math.cos(a), cy + (h / 2 - 6) * r * math.sin(a)))
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    tl = ""
    if tail:
        tx, ty = tail
        bx = cx + (tx - cx) * 0.28
        by = cy + (ty - cy) * 0.55
        tl = (f'<path d="M {bx-30} {by-6} L {bx+(tx-bx)*0.5+20} {by+(ty-by)*0.45} L {bx+(tx-bx)*0.5-4} {by+(ty-by)*0.5+4} '
              f'L {tx} {ty} L {bx+(tx-bx)*0.4-22} {by+(ty-by)*0.42+10} L {bx+(tx-bx)*0.42-2} {by+(ty-by)*0.38} L {bx+24} {by} Z" '
              f'fill="#ffffff" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"></path>')
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; '
            f'display: flex; align-items: center; justify-content: center">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" '
            f'style="position: absolute; left: 0; top: 0; overflow: visible">{tl}'
            f'<path d="{d}" fill="#ffffff" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"></path>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.2" opacity="0.3" transform="translate(5 -4)"></path>'
            f'</svg><div style="position: relative; font-family: {FONT_T}; font-weight: 700; font-size: {size}px; '
            f'line-height: 1; color: {INK}; letter-spacing: 2px">{text}</div></div>')


# ============================================================ shared bits
def hand(x, y, r=22, rot=0, fill=FILL):
    d = (f"M {-r} {-r*0.2} C {-r} {-r*1.1} {r*0.9} {-r*1.15} {r} {-r*0.1} "
         f"C {r*1.05} {r*0.8} {-r*0.6} {r*1.05} {-r*0.95} {r*0.35} Z")
    th = f"M {-r*0.7} {-r*0.55} C {-r*1.5} {-r*0.9} {-r*1.6} {-r*0.1} {-r*0.95} {r*0.05}"
    return f'<g transform="translate({x} {y}) rotate({rot})">{SK(d, 2.8, fill)}{SK(th, 2.6, fill, ghost=False)}</g>'


def tube(x0, y0, x1, y1, w0, w1, fill=FILL, sw=3):
    """Tapered limb from (x0,y0) to (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    a = (x0 + nx * w0 / 2, y0 + ny * w0 / 2)
    b = (x1 + nx * w1 / 2, y1 + ny * w1 / 2)
    c = (x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    e = (x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    d = (f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f} "
         f"Q {x1+dx/L*w1*0.6:.1f} {y1+dy/L*w1*0.6:.1f} {c[0]:.1f} {c[1]:.1f} L {e[0]:.1f} {e[1]:.1f} Z")
    return SK(d, sw, fill)


def border():
    x0, y0, x1, y1 = 30, 30, 1050, 1050
    d = (f"M {x0-9} {y0+1} L {x1+7} {y0} M {x1} {y0-8} L {x1+1} {y1+9} "
         f"M {x1+8} {y1} L {x0-7} {y1+1} M {x0} {y1+7} L {x0-1} {y0-9}")
    return P(d, 5) + P(d.replace("M", "M ").replace("L", "L "), 1.4, op=0.35,
                       extra=' transform="translate(3 -2)"')


def svg_wrap(pid, inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080" '
            f'aria-hidden="true" style="position: absolute; left: 0; top: 0; display: block">'
            f'{defs(pid)}<clipPath id="{pid}-clip"><rect x="31" y="31" width="1018" height="1018"></rect></clipPath>'
            f'<rect x="0" y="0" width="1080" height="1080" fill="{PAPER}"></rect>'
            f'<rect x="0" y="0" width="1080" height="1080" fill="{PAPER}" filter="url(#{pid}-paper)"></rect>'
            f'<g clip-path="url(#{pid}-clip)"><g filter="url(#{pid}-pencil)">{inner}</g></g>'
            f'<g filter="url(#{pid}-pencil)">{border()}</g></svg>')


def cloud(x, y, s=1.0):
    d = ("M -90 20 C -120 20 -120 -20 -86 -22 C -84 -56 -40 -66 -20 -40 C -6 -70 50 -70 56 -30 "
         "C 96 -36 110 18 76 22 Z")
    return G(SK(d, 2.6, FILL), x, y, s)


def palm(x, y, s=1.0, pal=None):
    out = [SK("M -10 0 C -14 -100 -2 -200 24 -290 L 44 -286 C 20 -200 12 -100 16 0 Z", 2.8, FILL)]
    for yy in range(-270, -10, 26):
        out.append(P(f"M {-6 + (yy+290)*-0.02} {yy} q 14 6 26 0", 1.6))
    for fr in ["M 34 -290 C -20 -330 -90 -320 -130 -270 C -80 -296 -30 -296 30 -282",
               "M 34 -290 C 80 -340 150 -330 180 -280 C 130 -306 80 -300 38 -280",
               "M 34 -292 C 10 -360 -40 -380 -70 -370 C -30 -356 0 -330 30 -290",
               "M 36 -292 C 70 -370 120 -380 150 -360 C 110 -350 70 -330 40 -290",
               "M 32 -288 C -30 -280 -80 -230 -96 -190 C -60 -230 -20 -260 32 -282",
               "M 38 -288 C 100 -280 140 -230 150 -190 C 120 -230 80 -260 38 -282"]:
        out.append(SK(fr, 2.6, LIGHT))
    return G("".join(out), x, y, s)


def tree(x, y, s=1.0):
    out = [SK("M -14 0 L -10 -90 L 10 -90 L 14 0", 2.6, FILL)]
    out.append(SK("M -70 -90 C -110 -100 -100 -160 -60 -160 C -60 -210 0 -224 20 -190 "
                  "C 50 -220 110 -200 96 -150 C 130 -130 110 -84 70 -90 C 50 -70 -40 -70 -70 -90 Z", 2.6, LIGHT))
    out.append(FILLONLY("M 20 -100 C 60 -100 90 -110 96 -150 C 110 -110 90 -90 60 -88 Z", "#9a958c"))
    return G("".join(out), x, y, s)


def bird(x, y, s=1.0):
    return G(P("M -20 0 Q -10 -12 0 0 Q 10 -12 20 0", 2.4), x, y, s)


# ============================================================ profile heads (P2)
def profile_head(kind):
    out = []
    head = ("M 30 -98 C -40 -104 -88 -60 -86 -12 L -104 14 L -84 22 C -84 50 -66 92 -20 100 "
            "C 30 106 80 70 86 10 C 92 -50 70 -94 30 -98 Z")
    if kind == "anu":
        out.append(SK("M 84 -60 C 136 -56 158 -10 148 56 C 132 26 114 4 90 -24 Z", 2.6, HAIR))
        out.append(E(92, -46, 9, 14, 2.2, LIGHT))
        out.append(SK(head, 3, FILL))
        out.append(SK("M -84 -24 C -84 -90 -20 -118 40 -104 C 96 -90 104 -30 96 30 "
                      "C 80 -10 50 -40 10 -50 C -30 -58 -64 -46 -84 -24 Z", 2.4, HAIR))
        out.append(C(-52, -4, 9, w=1, fill=INK))
        out.append(P("M -66 -12 Q -52 -22 -38 -14", 3))
        out.append(P("M -78 58 Q -66 62 -58 56", 3))
        out.append(SK("M 24 -10 C 44 -14 44 22 22 22", 2.2, FILL, ghost=False))
        out.append(C(30, 44, 9, w=2))
    elif kind == "tha":
        out.append(SK(head, 3, FILL))
        out.append(FILLONLY("M -80 30 C -70 80 -30 100 10 100 C 50 96 76 60 84 20 C 40 50 0 50 -80 30 Z",
                            "#bdb8ae"))
        out.append(SK("M -84 -30 C -90 -100 0 -126 60 -104 C 104 -84 104 -20 92 16 "
                      "C 84 -24 60 -44 30 -52 C -10 -62 -50 -58 -84 -30 Z", 2.4, HAIR))
        out.append(SK("M -84 -22 L -40 -22 L -42 8 L -82 8 Z", 2.6))
        out.append(P("M -40 -16 L 26 -10", 2.6))
        out.append(C(-62, -6, 7, w=1, fill=INK))
        out.append(SK("M -96 38 C -80 30 -66 32 -56 40 C -70 44 -84 44 -96 38 Z", 2, HAIR, ghost=False))
        out.append(SK("M 22 -10 C 44 -14 44 22 20 22", 2.2, FILL, ghost=False))
    elif kind == "sithara":
        out.append(SK("M 6 -92 C 0 -130 -30 -150 -50 -140 C -30 -132 -14 -116 -6 -96 "
                      "C 10 -140 40 -150 56 -134 C 36 -128 20 -114 14 -92 Z", 2.4, HAIR))
        out.append(SK("M 10 -96 C 70 -96 104 -50 100 10 C 96 66 56 98 0 96 C -50 94 -88 60 -90 20 "
                      "L -102 10 L -90 0 C -90 -60 -50 -96 10 -96 Z", 3, FILL))
        out.append(E(-46, -4, 13, 17, 1, INK))
        out.append(C(-42, -10, 4, w=0.5, fill="#fff", stroke="#fff"))
        out.append(P("M -76 46 Q -64 54 -54 46", 2.6))
        out.append(SK("M 26 -10 C 50 -14 50 24 24 22", 2.2, FILL, ghost=False))
        out.append(E(0, -94, 12, 6, 2, "#7a756d"))
    return "".join(out)


# ============================================================ PANEL 1 – title
def sithara_standing(pal):
    out = []
    out.append(SK("M -58 96 C -96 180 -112 290 -96 382 C -50 404 0 392 40 410 C 100 396 170 420 248 378 "
                  "C 206 330 160 250 140 170 C 120 122 90 104 58 96 Z", 3, LIGHT))
    out.append(FILLONLY("M 60 120 C 100 200 150 300 200 380 C 160 396 120 396 80 402 C 70 300 66 200 60 120 Z",
                        pal.hatch))
    out.append(SK("M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z", 3, FILL))
    out.append(SK("M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z", 3, FILL))
    out.append(E(-44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(E(44, 350, 36, 16, 3, FILL, ghost=True))
    out.append(sithara_torso(pal))
    for sx in (-1, 1):
        d = (f"M {-70*sx} 112 C {-114*sx} 120 {-148*sx} 152 {-142*sx} 184 C {-136*sx} 210 {-112*sx} 216 "
             f"{-92*sx} 214 L {-92*sx} 190 C {-104*sx} 188 {-114*sx} 180 {-112*sx} 170 C {-108*sx} 152 "
             f"{-94*sx} 146 {-80*sx} 148 Z")
        out.append(SK(d, 3, FILL))
        out.append(C(-94 * sx, 202, 19, w=3, fill=FILL))
    out.append(sithara_head(pal, brows="determined", mouth="smug"))
    out.append(SK("M 0 100 L -26 86 L -24 114 Z", 2.4, LIGHT))
    out.append(SK("M 0 100 L 26 86 L 24 114 Z", 2.4, LIGHT))
    return "".join(out)


def sithara_silhouette(pal):
    f = pal.hatch
    parts = [
        "M -58 96 C -96 180 -112 290 -96 382 C -50 404 0 392 40 410 C 100 396 170 420 248 378 "
        "C 206 330 160 250 140 170 C 120 122 90 104 58 96 Z",
        "M -66 236 C -74 280 -72 320 -64 342 L -16 342 C -14 312 -14 276 -16 240 Z",
        "M 16 240 C 14 276 14 312 16 342 L 64 342 C 72 320 74 280 66 236 Z",
        "M -80 350 a 36 16 0 1 0 72 0 a 36 16 0 1 0 -72 0 Z",
        "M 8 350 a 36 16 0 1 0 72 0 a 36 16 0 1 0 -72 0 Z",
        "M -62 84 C -92 110 -104 190 -92 250 L 92 250 C 104 190 92 110 62 84 C 30 100 -30 100 -62 84 Z",
        "M 0 -96 C 62 -96 102 -56 102 2 C 102 62 60 96 0 96 C -60 96 -102 62 -102 2 C -102 -56 -62 -96 0 -96 Z",
        "M -6 -92 C -24 -122 -52 -140 -58 -118 C -44 -128 -24 -126 -10 -108 C -14 -140 4 -168 24 -160 "
        "C 10 -150 6 -132 6 -108 C 18 -132 46 -142 58 -124 C 40 -124 22 -112 10 -92 Z",
    ]
    for sx in (-1, 1):
        parts.append(f"M {-70*sx} 112 C {-114*sx} 120 {-148*sx} 152 {-142*sx} 184 C {-136*sx} 210 {-112*sx} 216 "
                     f"{-92*sx} 214 L {-80*sx} 148 Z")
    return "".join(FILLONLY(p, f) for p in parts)


def panel1(pid, episode="The Car Door", cw=380):
    pal = Pal(pid)
    s = []
    # rays
    for i in range(0, 360, 10):
        a = math.radians(i)
        s.append(P(f"M {540+330*math.cos(a):.0f} {640+330*math.sin(a):.0f} "
                   f"L {540+760*math.cos(a):.0f} {640+760*math.sin(a):.0f}", 1.8, op=0.4))
    # giant hero shadow on the wall
    s.append(G(sithara_silhouette(pal), 740, 560, 1.32, op=0.7))
    # ground
    s.append(E(540, 912, 190, 20, 0, Pal(pid).hatch, stroke="none"))
    s.append(P("M 120 930 Q 540 912 960 930", 2.6))
    s.append(P("M 200 960 Q 540 946 880 962", 1.6, op=0.6))
    s.append(G(sithara_standing(pal), 540, 572, 0.92))
    for (x, y, r) in [(250, 520, 22), (840, 610, 16), (300, 760, 13), (790, 430, 12)]:
        s.append(sparkle(x, y, r))
    html = (
        f'<div style="position: absolute; left: 0; top: 64px; width: 1080px; text-align: center; '
        f'font-family: {FONT_T}; font-weight: 700; font-size: 168px; line-height: 1; color: {INK}; '
        f'letter-spacing: 6px; text-shadow: 5px 5px 0 {PAPER}, -5px -5px 0 {PAPER}, 5px -5px 0 {PAPER}, -5px 5px 0 {PAPER}">SITHARA</div>'
        f'<div style="position: absolute; left: 0; top: 246px; width: 1080px; text-align: center; '
        f'font-family: {FONT_D}; font-size: 68px; line-height: 1; color: #1f1f1f; '
        f'text-shadow: 4px 4px 0 {PAPER}, -4px -4px 0 {PAPER}, 4px -4px 0 {PAPER}, -4px 4px 0 {PAPER}">the Secret Superhero</div>'
        + caption(1020 - cw, 960, cw, f"Episode: {episode}", 34)
    )
    return svg_wrap(pid, "".join(s)), html


# ============================================================ PANEL 2 – the drive
CAR_BODY = ("M 300 880 C 286 878 280 860 282 840 C 284 815 292 800 312 792 L 420 770 C 440 766 452 760 462 748 "
            "L 520 662 C 528 652 540 648 556 648 L 750 646 C 768 646 778 652 786 664 L 832 744 "
            "C 840 760 842 780 842 800 L 842 862 C 842 874 836 880 826 880 L 798 880 "
            "C 796 840 772 812 738 812 C 704 812 680 840 678 880 L 452 880 "
            "C 450 840 426 812 392 812 C 358 812 334 840 332 880 Z")
WIN_F = "M 470 760 L 524 670 C 530 662 538 660 548 660 L 628 660 L 628 760 Z"
WIN_R = "M 642 660 L 748 660 C 758 660 764 664 770 672 L 812 752 L 642 760 Z"


def wheel(x, y, r=48):
    out = [C(x, y, r, w=3.2, fill=HAIR, ghost=True), C(x, y, r * 0.48, w=2.6, fill=LIGHT)]
    for k in range(5):
        a = math.radians(k * 72 + 10)
        out.append(P(f"M {x+r*0.12*math.cos(a):.1f} {y+r*0.12*math.sin(a):.1f} "
                     f"L {x+r*0.44*math.cos(a):.1f} {y+r*0.44*math.sin(a):.1f}", 2))
    out.append(C(x, y, r * 0.1, w=1.5, fill=INK))
    return "".join(out)


def panel2(pid):
    pal = Pal(pid)
    s = []
    # sky details
    s.append(C(905, 175, 52, w=3, fill=FILL, ghost=True))
    for i in range(12):
        a = math.radians(i * 30 + 8)
        s.append(P(f"M {905+68*math.cos(a):.0f} {175+68*math.sin(a):.0f} L {905+96*math.cos(a):.0f} {175+96*math.sin(a):.0f}", 2.4))
    s.append(cloud(560, 330, 1.0))
    s.append(cloud(860, 420, 0.7))
    s.append(bird(700, 250, 1.0))
    s.append(bird(752, 222, 0.8))
    s.append(bird(640, 222, 0.7))
    # buildings
    for (bx, bw, bt) in [(50, 120, 520), (160, 150, 600), (300, 110, 560)]:
        s.append(SK(f"M {bx} 840 L {bx} {bt} L {bx+bw} {bt} L {bx+bw} 840", 2.6, FILL))
        for wy in range(bt + 30, 800, 60):
            for wx in range(bx + 20, bx + bw - 30, 44):
                s.append(SK(f"M {wx} {wy} L {wx+24} {wy} L {wx+24} {wy+30} L {wx} {wy+30} Z", 1.8, LIGHT, ghost=False))
    s.append(palm(930, 845, 1.0))
    # road
    s.append(FILLONLY("M 30 838 L 1050 838 L 1050 1050 L 30 1050 Z", "#f3eee2"))
    s.append(P("M 30 838 L 1050 838", 3))
    s.append(P("M 30 1006 L 1050 1006", 3))
    s.append(FILLONLY("M 30 1006 L 1050 1006 L 1050 1050 L 30 1050 Z", pal.hatch))
    for x in range(40, 1050, 150):
        s.append(P(f"M {x} 968 L {x+80} 968", 4))
    # car shadow + motion
    s.append(E(565, 930, 300, 16, 0, pal.hatchd, stroke="none", op=0.7))
    s.append(speed_lines(870, 760, 1040, 760, 5, 26, 2.4, 0.6))
    for (px, py, pr) in [(880, 905, 20), (912, 890, 14), (936, 910, 10)]:
        s.append(C(px, py, pr, w=2.2, fill=FILL))
    # car
    s.append(SK(CAR_BODY, 3.4, FILL))
    s.append(FILLONLY("M 300 840 L 842 840 L 842 862 C 842 874 836 880 826 880 L 798 880 C 796 840 772 812 738 812 "
                      "C 704 812 680 840 678 880 L 452 880 C 450 840 426 812 392 812 C 358 812 334 840 332 880 "
                      "L 300 880 C 286 878 280 860 282 840 Z", pal.hatch))
    s.append(SK(WIN_F, 2.8, "#e9e4d8"))
    s.append(SK(WIN_R, 2.8, "#e9e4d8"))
    s.append(f'<clipPath id="{pid}-win"><path d="{WIN_F}"></path></clipPath>')
    ppl = (G(profile_head("tha"), 588, 694, 0.36) + G(profile_head("anu"), 545, 712, 0.33)
           + G(profile_head("sithara"), 500, 742, 0.27))
    s.append(f'<g clip-path="url(#{pid}-win)">{ppl}</g>')
    s.append(P("M 470 760 L 628 760", 3))
    s.append(P("M 462 760 L 462 868 M 636 660 L 636 878 M 812 752 L 812 860", 2.4))
    s.append(SK("M 580 790 L 618 790 L 618 800 L 580 800 Z", 2, LIGHT, ghost=False))
    s.append(SK("M 692 790 L 728 790 L 728 800 L 692 800 Z", 2, LIGHT, ghost=False))
    s.append(SK("M 298 806 L 336 798 L 338 822 L 300 828 Z", 2.4, "#ffffff"))
    s.append(SK("M 828 760 L 842 764 L 842 806 L 832 806 Z", 2.2, MID, ghost=False))
    s.append(SK("M 470 752 L 448 742 C 436 738 428 750 434 758 L 448 768 Z", 2.4, LIGHT))
    s.append(wheel(392, 880))
    s.append(wheel(738, 880))
    html = caption(64, 66, 620, "Amma, Nanna and baby Sithara<br>head out for a drive.", 42)
    return svg_wrap(pid, "".join(s)), html


# ============================================================ front (windshield) view: P3, P4, P6
GLASS = "M 130 172 L 870 172 L 905 720 L 85 720 Z"


def front_back(pal, pid, police=False, door_open=False):
    s = []
    # outside world behind car
    s.append(cloud(170, 70, 0.7))
    s.append(cloud(960, 90, 0.6))
    s.append(cloud(700, -10, 0.6))
    s.append(tree(70, 420, 1.1))
    s.append(tree(1010, 430, 1.2))
    s.append(tree(930, 330, 0.8))
    # glass + interior
    s.append(SK(GLASS, 3, "#ece7da"))
    s.append(FILLONLY(GLASS, pal.hatch))
    rw = "M 300 238 L 690 238 L 720 430 L 270 430 Z"
    s.append(SK(rw, 2.8, PAPER))
    s.append(P("M 280 380 L 712 380", 1.6, op=0.6))
    s.append(P("M 470 380 L 420 430 M 520 380 L 570 430", 1.6, op=0.6))
    s.append(C(330, 330, 34, w=2, fill=LIGHT))
    s.append(C(660, 320, 30, w=2, fill=LIGHT))
    if police:
        # police car approaching, seen through the rear window
        s.append(SK("M 440 380 L 446 352 Q 450 340 462 340 L 538 340 Q 550 340 554 352 L 560 380 "
                    "L 566 384 L 566 418 L 434 418 L 434 384 Z", 2.6, FILL))
        s.append(SK("M 452 376 L 458 352 L 542 352 L 548 376 Z", 2, LIGHT, ghost=False))
        s.append(SK("M 470 330 L 530 330 L 530 340 L 470 340 Z", 2.4, MID, ghost=False))
        s.append(C(446, 398, 7, w=2, fill="#fff"))
        s.append(C(554, 398, 7, w=2, fill="#fff"))
        for k in range(7):
            a = math.radians(-160 + k * 23)
            s.append(P(f"M {500+40*math.cos(a):.0f} {330+40*math.sin(a):.0f} L {500+66*math.cos(a):.0f} {330+66*math.sin(a):.0f}", 2.4))
    if door_open:
        pass
    # front seat headrests
    s.append(SK("M 214 250 Q 214 222 244 222 L 356 222 Q 386 222 386 250 L 386 330 L 214 330 Z", 2.6, LIGHT))
    s.append(SK("M 576 244 Q 576 216 606 216 L 714 216 Q 744 216 744 244 L 744 324 L 576 324 Z", 2.6, LIGHT))
    return "".join(s)


def front_wheel(pal):
    s = []
    s.append(E(300, 652, 126, 92, 16, "none", stroke=INK))
    s.append(E(300, 652, 126, 92, 9, "none", stroke="#8a857c"))
    s.append(SK("M 250 652 L 350 652 L 330 690 L 270 690 Z", 2.6, LIGHT))
    s.append(P("M 186 640 L 252 656 M 414 640 L 348 656", 10, stroke=INK))
    s.append(P("M 186 640 L 252 656 M 414 640 L 348 656", 5, stroke="#8a857c"))
    return "".join(s)


def front_front(pal, pid, door_open=False, mirror_biker=False):
    s = []
    # dashboard
    s.append(SK("M 85 720 L 905 720 L 893 676 C 640 660 360 660 100 676 Z", 3, MID))
    s.append(FILLONLY("M 85 720 L 905 720 L 899 700 L 92 700 Z", pal.hatchd))
    # glass glare
    s.append(f'<path d="M 150 520 L 176 520 L 250 180 L 224 180 Z" fill="#ffffff" opacity="0.7"></path>')
    s.append(FILLONLY("M 840 520 L 862 520 L 878 600 L 856 600 Z", "#ffffff"))
    # pillars + roof
    s.append(SK("M 95 135 L 130 172 L 85 720 L 36 720 Z", 3, FILL))
    s.append(SK("M 905 135 L 870 172 L 905 720 L 955 720 Z", 3, FILL))
    s.append(SK("M 60 150 C 250 82 750 82 940 150 L 905 172 C 760 132 240 132 95 172 Z", 3, FILL))
    s.append(FILLONLY("M 36 720 L 85 720 L 130 172 L 95 135 L 60 150 Z", pal.fine))
    # rear-view mirror + charm
    s.append(P("M 495 172 L 495 196", 4))
    s.append(SK("M 440 196 L 550 196 Q 558 196 558 206 L 556 228 Q 554 236 546 236 L 444 236 "
                "Q 436 236 434 228 L 432 206 Q 432 196 440 196 Z", 2.8, LIGHT))
    s.append(P("M 495 236 L 495 282", 2))
    s.append(SK(star(495, 296, 14), 2.2, FILL))
    s.append(P("M 490 312 L 488 330 M 500 312 L 502 330", 1.8))
    # wipers
    s.append(P("M 190 716 L 470 698", 5))
    s.append(P("M 560 716 L 830 698", 5))
    # hood
    s.append(SK("M 36 720 L 955 720 C 990 820 1004 930 1010 1050 L 34 1050 L 34 760 Z", 3.2, FILL))
    s.append(P("M 300 732 C 292 850 284 950 276 1050", 2, op=0.7))
    s.append(P("M 700 732 C 712 850 722 950 732 1050", 2, op=0.7))
    s.append(FILLONLY("M 955 720 C 990 820 1004 930 1010 1050 L 900 1050 C 900 930 900 820 905 720 Z", pal.hatch))
    s.append(SK("M 34 870 C 300 892 700 892 1008 868", 3))
    s.append(SK("M 60 884 L 250 902 L 236 952 L 50 934 Z", 2.8, "#ffffff"))
    s.append(SK("M 940 884 L 750 902 L 764 952 L 950 934 Z", 2.8, "#ffffff"))
    s.append(C(150, 918, 16, w=2, fill=LIGHT))
    s.append(C(850, 918, 16, w=2, fill=LIGHT))
    s.append(SK("M 330 908 L 660 908 Q 676 908 674 924 L 668 960 L 332 960 L 326 924 Q 324 908 330 908 Z", 2.8, MID))
    for gy in (922, 936, 950):
        s.append(P(f"M 340 {gy} L 660 {gy}", 2, stroke="#5c5c5c"))
    s.append(SK(star(495, 934, 16, points=4, inner=0.4), 2.2, "#ffffff"))
    s.append(FILLONLY("M 236 952 L 50 934 L 34 960 L 260 960 Z", pal.hatch))
    if door_open:
        # door swung open, mirror going with it
        s.append(SK("M 908 330 L 1052 268 L 1052 742 L 936 760 Z", 3.2, FILL))
        s.append(SK("M 922 352 L 1052 300 L 1052 470 L 930 500 Z", 2.6, "#ece7da"))
        s.append(FILLONLY("M 936 520 L 1052 494 L 1052 742 L 936 760 Z", pal.hatch))
        for k in range(3):
            s.append(P(f"M {960+k*28} {214-k*14} Q {1000+k*20} {250} {1010+k*16} {290+k*10}", 2.4, op=0.8))
    else:
        s.append(P("M 948 676 L 966 660", 6))
        s.append(SK("M 960 540 C 1000 526 1044 534 1046 568 L 1046 650 C 1032 676 990 680 962 666 "
                    "C 948 640 948 566 960 540 Z", 3, LIGHT))
        s.append(SK("M 970 552 C 998 542 1034 548 1036 574 L 1036 642 C 1022 660 994 662 972 652 "
                    "C 962 630 962 572 970 552 Z", 2.4, "#f7f4ec"))
        if mirror_biker:
            # tiny reflection: helmeted rider with a sack, sparkle
            m = []
            m.append(C(992, 590, 10, w=2, fill=HAIR))
            m.append(SK("M 984 600 L 1000 600 L 1004 628 L 980 628 Z", 2, FILL, ghost=False))
            m.append(C(1016, 598, 11, w=2, fill=LIGHT))
            m.append(P("M 1010 588 L 1018 586", 1.6))
            m.append(P("M 976 628 L 1008 628 M 986 634 L 974 646 M 1000 634 L 1012 646", 2))
            m.append(sparkle(1024, 578, 8, 1.6))
            m.append(sparkle(1010, 572, 5, 1.4))
            s.append("".join(m))
    return "".join(s)


def tha_front(pal, head_kw, raise_hand=False):
    s = []
    s.append(G(nanna_bust(pal), 300, 390, 0.9))
    if raise_hand:
        s.append(tube(176, 560, 134, 470, 52, 40))
        s.append(hand(130, 450, 26, -160))
    else:
        s.append(tube(174, 566, 180, 616, 54, 44))
    s.append(tube(426, 566, 418, 616, 54, 44))
    s.append(G(tha_head(pal, **head_kw), 300, 390, 0.9))
    return "".join(s)


def tha_hands(raise_hand=False):
    out = ""
    if not raise_hand:
        out += hand(186, 628, 24, 80)
    out += hand(414, 628, 24, 100)
    return out


def panel3(pid):
    pal = Pal(pid)
    s = [front_back(pal, pid)]
    s.append(tha_front(pal, dict(gaze=(6, 0), mouth="talk")))
    s.append(front_wheel(pal))
    s.append(tha_hands())
    # Anu + Sithara
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal), 660, 372, 0.86))
    s.append(G(amma_head(pal, gaze=(-5, 0), mouth="talk"), 660, 372, 0.86))
    s.append(G(sithara_torso(pal), 768, 574, 0.6))
    s.append(G(sithara_head(pal, gaze=(8, 0), brows="determined", mouth="flat"), 768, 574, 0.6))
    s.append(front_front(pal, pid, mirror_biker=True))
    s.append(tube(560, 640, 700, 674, 40, 34))
    s.append(hand(708, 676, 22, 10))
    s.append(hand(822, 676, 15, -10))
    s.append(tube(806, 640, 822, 670, 24, 20))
    inner = f'<g transform="translate(0 90)">{"".join(s)}</g>'
    html = (balloon(48, 108, 560, "Hey, be careful! She’s been trying to open the car door these days.",
                    38, tail=(250, -10, 56))
            + balloon(640, 150, 390, "Yaya, keeping an eye on her.", 38, tail=(110, -70, 58)))
    return svg_wrap(pid, inner), html


def anu_back_head(pal):
    out = []
    out.append(SK("M -76 -6 C -98 -10 -98 28 -74 26", 2.6, FILL))
    out.append(SK("M 76 -6 C 98 -10 98 28 74 26", 2.6, FILL))
    out.append(SK("M -90 -40 C -112 -140 112 -140 90 -40 C 104 30 110 110 96 176 "
                  "C 60 186 -60 186 -96 176 C -110 110 -104 30 -90 -40 Z", 3, HAIR))
    for k in range(-3, 4):
        out.append(P(f"M {k*18} -110 C {k*24} -40 {k*26} 60 {k*24} 170", 1.4, stroke="#8d887f"))
    for sx in (-1, 1):
        out.append(SK(f"M {88*sx} -8 C {108*sx} -12 {108*sx} 26 {86*sx} 24", 2.6, FILL))
        out.append(C(96 * sx, 34, 5, w=2, fill=FILL))
        out.append(SK(f"M {96*sx-11} 58 Q {96*sx} 36 {96*sx+11} 58 Z", 2.2, LIGHT, ghost=False))
    return "".join(out)


def panel4(pid):
    pal = Pal(pid)
    s = [front_back(pal, pid)]
    # pacifier on the back seat, Anu reaching
    s.append(E(452, 380, 24, 15, 2.8, "#ffffff"))
    s.append(C(452, 380, 6, w=2, fill=LIGHT))
    s.append(P("M 442 392 C 440 410 466 410 462 392", 2.4))
    s.append(P("M 420 352 L 410 340 M 452 346 L 452 330 M 484 352 L 494 340", 2.2))
    s.append(tha_front(pal, dict(eyes="wide", brows="alarm", mouth="shout"), raise_hand=True))
    s.append(front_wheel(pal))
    s.append(tha_hands(raise_hand=True))
    # Anu turned round, reaching back
    s.append(G(amma_bust(pal, back=True), 650, 380, 0.86))
    s.append(G(amma_back_head(pal), 630, 380, 0.86, rot=-8))
    s.append(tube(570, 530, 498, 404, 46, 34))
    s.append(hand(490, 396, 20, -125))
    # Sithara reaching for the door
    s.append(G(sithara_torso(pal), 772, 574, 0.6))
    s.append(G(sithara_head(pal, gaze=(9, -2), brows="determined", mouth="smug"), 772, 574, 0.6))
    s.append(front_front(pal, pid, door_open=True))
    s.append(tube(812, 630, 930, 590, 26, 20))
    s.append(hand(936, 588, 15, -10))
    s.append(tube(732, 640, 726, 672, 24, 20))
    s.append(hand(726, 678, 15, 10))
    inner = f'<g transform="translate(0 90)">{"".join(s)}</g>'
    html = (burst(40, 56, 540, 250, "OH NOOO!", 92, tail=(250, 300))
            + caption(640, 52, 390, "Amma turns back for the pacifier. Meanwhile…", 34)
            + sfx(836, 246, "CLICK!", 60, rot=16))
    return svg_wrap(pid, inner), html


# ============================================================ PANEL 5 – the crash (rear view)
def bike(pal):
    out = []
    out.append(wheel(-92, 0, 44))
    out.append(wheel(92, 0, 44))
    out.append(P("M -92 0 L -20 -46 L 56 -46 L 92 0 M -20 -46 L 0 0 L 56 -46", 5))
    out.append(SK("M -74 -58 L -6 -58 L -4 -48 L -70 -48 Z", 2.4, HAIR))
    out.append(SK("M -8 -64 Q 22 -82 54 -60 L 44 -44 L -4 -46 Z", 2.6, LIGHT))
    out.append(P("M 66 -76 L 56 -46 M 54 -82 L 78 -70", 4))
    out.append(SK("M 78 -64 L 92 -60 L 90 -46 L 76 -50 Z", 2.2, "#fff", ghost=False))
    return "".join(out)


def flying_biker(pal):
    out = []
    # legs
    out.append(tube(-14, 70, -80, 150, 40, 32, LIGHT))
    out.append(tube(20, 70, 100, 130, 40, 32, LIGHT))
    out.append(SK("M -104 148 L -70 140 L -66 166 L -100 172 Z", 2.4, HAIR))
    out.append(SK("M 104 118 L 132 140 L 116 160 L 92 140 Z", 2.4, HAIR))
    # arms
    out.append(tube(-34, -20, -120, -70, 34, 28, MID))
    out.append(tube(34, -20, 118, -90, 34, 28, MID))
    out.append(hand(-128, -76, 18, -150))
    out.append(hand(124, -98, 18, -40))
    # jacket torso (from behind)
    out.append(SK("M -50 -36 C -60 20 -40 80 0 84 C 40 80 60 20 50 -36 C 20 -50 -20 -50 -50 -36 Z", 3, MID))
    out.append(P("M 0 -40 L 0 80", 2))
    # helmet (back)
    out.append(C(0, -78, 46, w=3.2, fill=HAIR, ghost=True))
    out.append(P("M -40 -96 Q 0 -126 40 -96", 4, stroke="#bdb8ae"))
    out.append(P("M -44 -64 Q 0 -50 44 -64", 3, stroke="#bdb8ae"))
    return "".join(out)


def sack(pal, open_=True):
    out = [SK("M -46 -30 C -86 10 -80 96 0 100 C 80 96 86 10 46 -30 C 30 -20 -30 -20 -46 -30 Z", 3, LIGHT)]
    out.append(FILLONLY("M 20 -10 C 60 20 60 80 10 96 C 50 70 50 20 20 -10 Z", pal.hatch))
    out.append(SK("M -40 -30 C -30 -50 30 -50 40 -30", 3, LIGHT))
    if open_:
        out.append(SK("M -40 -30 C -50 -60 -10 -76 0 -60 C 14 -80 54 -64 40 -30", 2.6, LIGHT))
    return "".join(out)


def panel5(pid):
    pal = Pal(pid)
    s = []
    # world: horizon + road converging
    s.append(P("M 30 470 L 1050 470", 2.2))
    for (tx, ts) in [(860, 0.7), (960, 0.9), (1030, 0.6)]:
        s.append(tree(tx, 474, ts))
    s.append(FILLONLY("M 540 470 L 1050 470 L 1050 1050 L -200 1050 Z", "#f1ecdf"))
    s.append(P("M 530 470 L -120 1050", 3))
    s.append(P("M 560 470 L 1240 1050", 3))
    for (x0, y0, x1) in [(200, 990, 260), (900, 980, 960), (120, 900, 150)]:
        s.append(P(f"M {x0} {y0} L {x1} {y0+4}", 1.6, op=0.5))
    s.append(cloud(760, 160, 0.8))
    s.append(cloud(980, 290, 0.6))
    # car rear
    s.append(E(640, 945, 230, 16, 0, pal.hatchd, stroke="none", op=0.7))
    # open door (behind body edge)
    s.append(SK("M 456 600 L 322 572 L 326 800 L 456 812 Z", 3.2, FILL))
    s.append(SK("M 446 610 L 334 588 L 336 684 L 446 694 Z", 2.6, "#ece7da"))
    s.append(FILLONLY("M 456 700 L 326 690 L 326 800 L 456 812 Z", pal.hatch))
    body = ("M 450 902 L 450 700 C 450 660 460 620 480 600 L 500 530 C 506 512 520 504 540 504 L 740 504 "
            "C 760 504 774 512 780 530 L 800 600 C 820 620 830 660 830 700 L 830 902 Z")
    s.append(SK(body, 3.4, FILL))
    s.append(SK("M 462 884 L 530 884 L 530 946 Q 530 952 522 952 L 470 952 Q 462 952 462 946 Z", 2.6, HAIR))
    s.append(SK("M 750 884 L 818 884 L 818 946 Q 818 952 810 952 L 758 952 Q 750 952 750 946 Z", 2.6, HAIR))
    rw = ("M 512 540 C 516 528 524 524 536 524 L 744 524 C 756 524 764 528 768 540 L 782 612 L 498 612 Z")
    s.append(SK(rw, 2.8, "#ece7da"))
    s.append(f'<clipPath id="{pid}-rw"><path d="{rw}"></path></clipPath>')
    heads = (C(708, 600, 40, w=2.6, fill=HAIR) + C(590, 604, 38, w=2.6, fill=HAIR)
             + G(SK("M -6 -92 C -24 -122 -52 -140 -58 -118 C -44 -128 -24 -126 -10 -108 "
                    "C -14 -140 4 -168 24 -160 C 10 -150 6 -132 6 -108 C 18 -132 46 -142 58 -124 "
                    "C 40 -124 22 -112 10 -92 Z", 2.4, HAIR) + C(0, -40, 60, w=2.6, fill=FILL), 528, 640, 0.42))
    s.append(f'<g clip-path="url(#{pid}-rw)">{heads}</g>')
    s.append(SK("M 456 660 L 500 652 L 500 704 L 452 710 Z", 2.4, MID))
    s.append(SK("M 824 660 L 780 652 L 780 704 L 828 710 Z", 2.4, MID))
    s.append(SK("M 446 820 L 834 820 L 834 870 Q 834 890 814 890 L 466 890 Q 446 890 446 870 Z", 2.8, LIGHT))
    s.append(SK("M 584 756 L 696 756 L 696 798 L 584 798 Z", 2.4, "#ffffff"))
    s.append(P("M 600 770 L 680 770 M 600 784 L 660 784", 2, op=0.6))
    s.append(P("M 618 650 L 662 650", 4))
    # impact star
    s.append(SK(star(318, 640, 70, points=9, inner=0.5, rot=-80), 3, "#ffffff"))
    # bike skidding
    s.append(G(bike(pal), 190, 850, 1.05, rot=-24))
    s.append(speed_lines(160, 940, 330, 1000, 3, 22, 2.4, 0.6))
    # flying rider + sack + diamonds
    s.append(P("M 260 760 C 230 640 220 520 250 430", 2.4, op=0.55))
    s.append(P("M 300 770 C 290 650 300 520 330 450", 2.4, op=0.55))
    s.append(G(flying_biker(pal), 260, 330, 0.9, rot=-18))
    for (x, y, r) in [(160, 230, 14), (370, 220, 12), (190, 120, 10)]:
        s.append(SK(star(x, y, r), 2.2, FILL))
    s.append(G(sack(pal), 560, 250, 0.75, rot=28))
    for (x, y, sz, rot) in [(470, 160, 22, 10), (650, 130, 20, -20), (700, 250, 24, 25), (520, 370, 18, 0),
                            (420, 290, 17, -15), (760, 360, 20, 12), (610, 410, 15, 30)]:
        s.append(diamond_gem(x, y, sz, 2.2, rot))
    for (x, y, r) in [(430, 140, 12), (720, 190, 14), (660, 330, 10), (480, 420, 10), (780, 280, 9)]:
        s.append(sparkle(x, y, r, 2))
    html = sfx(56, 452, "BONK!", 128, rot=-10)
    return svg_wrap(pid, "".join(s)), html


# ============================================================ PANEL 6 – OMG
def panel6(pid):
    pal = Pal(pid)
    s = [front_back(pal, pid, police=True)]
    s.append(tha_front(pal, dict(eyes="wide", brows="raised", mouth="agape")))
    s.append(front_wheel(pal))
    s.append(tha_hands())
    s.append(G(amma_ponytail(pal, -1) + amma_bust(pal), 660, 372, 0.86))
    s.append(G(amma_head(pal, eyes="wide", brows="worried", mouth="gasp", gaze=(-3, 0)), 660, 372, 0.86))
    s.append(hand(604, 420, 18, 100))
    s.append(hand(716, 420, 18, 80))
    s.append(G(sithara_torso(pal), 772, 574, 0.6))
    s.append(G(sithara_head(pal, mouth="paci", gaze=(-5, 3), brows="raised"), 772, 574, 0.6))
    s.append(front_front(pal, pid))
    s.append(hand(716, 678, 15, 10))
    s.append(hand(826, 678, 15, -10))
    # sweat drops
    for (x, y) in [(214, 300), (402, 296)]:
        s.append(SK(f"M {x} {y} Q {x+12} {y+22} {x} {y+28} Q {x-12} {y+22} {x} {y} Z", 2.2, "#fff"))
    inner = f'<g transform="translate(0 90)">{"".join(s)}</g>'
    html = (balloon(560, 120, 470, "OMG! Let’s go apologize!", 46, tail=(110, -10, 70))
            + sfx(64, 70, "WEE-OOO", 58, rot=-6, weight=400)
            + sfx(150, 150, "WEE-OOO", 46, rot=-3, weight=400))
    return svg_wrap(pid, inner), html


# ============================================================ PANEL 7 – the police
def thief(pal):
    out = []
    # legs
    out.append(tube(-30, 120, -120, 170, 46, 38, HAIR))
    out.append(tube(30, 120, 110, 176, 46, 38, HAIR))
    out.append(SK("M -150 160 L -116 152 L -112 186 L -146 190 Z", 2.4, INK))
    out.append(SK("M 140 168 L 108 158 L 104 192 L 138 196 Z", 2.4, INK))
    # striped jumper
    body = "M -70 34 C -86 80 -82 120 -64 142 L 64 142 C 82 120 86 80 70 34 C 30 48 -30 48 -70 34 Z"
    out.append(SK(body, 3, FILL))
    out.append(FILLONLY(body, pal.stripe))
    for sx in (-1, 1):
        a = f"M {-58*sx} 44 L {-20*sx} 98 L {-6*sx} 88 L {-40*sx} 34 Z"
        out.append(SK(a, 2.8, FILL))
        out.append(FILLONLY(a, pal.stripe))
    # handcuffs
    out.append(C(-14, 104, 14, w=3.4, fill="none"))
    out.append(C(14, 104, 14, w=3.4, fill="none"))
    out.append(hand(-14, 116, 13, 60))
    out.append(hand(14, 116, 13, 120))
    # head
    out.append(SK("M 0 -70 C 46 -70 64 -36 62 0 C 60 34 36 50 0 50 C -36 50 -60 34 -62 0 C -64 -36 -46 -70 0 -70 Z",
                  3, FILL))
    out.append(FILLONLY("M -56 14 C -50 40 -20 50 0 50 C 20 50 50 40 56 14 C 40 30 20 34 0 34 C -20 34 -40 30 -56 14 Z",
                        pal.stip))
    # beanie
    out.append(SK("M -64 -24 C -70 -96 70 -96 64 -24 Z", 2.8, HAIR))
    out.append(SK("M -68 -34 L 68 -34 L 66 -18 L -66 -18 Z", 2.6, "#7a756d"))
    # domino mask with dizzy spiral eyes
    out.append(SK("M -62 -12 C -30 -24 30 -24 62 -12 L 58 16 C 30 8 -30 8 -58 16 Z", 2.4, INK, ghost=False))
    for ex in (-24, 24):
        out.append(E(ex, 0, 14, 10, 1.6, "#ffffff"))
        out.append(P(f"M {ex} 0 m -6 0 a 6 5 0 1 1 6 5 a 3.5 3 0 1 1 -3 -4", 1.8))
    out.append(P("M -4 14 Q 2 22 -2 26", 2.2))
    out.append(P("M -16 34 Q -6 28 4 34 Q 10 40 16 32", 2.6))
    return "".join(out)


def jeep(pal):
    out = []
    out.append(SK("M -150 60 L -150 0 L -110 -10 L -80 -70 L 90 -70 L 110 -10 L 150 0 L 150 60 Z", 3, FILL))
    out.append(SK("M -70 -60 L -20 -60 L -20 -10 L -96 -10 Z", 2.4, "#ece7da"))
    out.append(SK("M -6 -60 L 80 -60 L 98 -10 L -6 -10 Z", 2.4, "#ece7da"))
    out.append(SK("M -20 -86 L 40 -86 L 40 -70 L -20 -70 Z", 2.4, MID))
    out.append(FILLONLY("M -150 20 L 150 20 L 150 34 L -150 34 Z", pal.hatchd))
    out.append(wheel(-90, 64, 34))
    out.append(wheel(90, 64, 34))
    for k in range(5):
        a = math.radians(-150 + k * 30)
        out.append(P(f"M {10+30*math.cos(a):.0f} {-86+30*math.sin(a):.0f} L {10+52*math.cos(a):.0f} {-86+52*math.sin(a):.0f}", 2.4))
    return "".join(out)


def panel7(pid):
    pal = Pal(pid)
    s = []
    s.append(P("M 30 640 L 1050 640", 2.2))
    s.append(FILLONLY("M 30 640 L 1050 640 L 1050 1050 L 30 1050 Z", "#f1ecdf"))
    s.append(P("M 30 820 L 1050 820", 1.6, op=0.5))
    s.append(palm(1000, 650, 0.8))
    s.append(cloud(640, 190, 0.7))
    s.append(G(jeep(pal), 520, 590, 0.75))
    # Tha (behind Anu)
    s.append(G(nanna_standing(pal, 800, dict(brows="raised", mouth="flat", gaze=(-6, 0))), 950, 410, 0.84))
    # Anu carrying Sithara on her hip; her arm wraps round Sithara's lap
    AX, AY, AS = 790, 462, 0.8
    SX, SY, SS = 668, 700, 0.56
    lap = SY + 232 * SS
    edge = SX + 94 * SS
    s.append(G(amma_ponytail(pal, -1) + amma_arm_down(pal, 1) + amma_upper_arm_hold(pal, -1, (lap - AY) / AS)
               + amma_body(pal, 760) + amma_sleeve(pal, -1) + amma_sleeve(pal, 1), AX, AY, AS))
    s.append(G(amma_head(pal, brows="raised", mouth="smile", gaze=(-5, 0)), AX, AY, AS))
    s.append(G(sithara_seated(pal), SX, SY, SS))
    s.append(G(sithara_head(pal, mouth="paci", gaze=(-7, 0)), SX, SY, SS))
    wrist = SX - 94 * SS + 68 * 0.8
    s.append(tube2(edge + 10, lap + 4, wrist, lap, 34, 29))
    s.append(G(hand2(grip=True), wrist, lap, 0.8, rot=-25, flip=True))
    # police officer holding the sack
    s.append(G(cop_torso(pal, b=640), 250, 470, 0.95))
    s.append(tube(394, 640, 430, 560, 56, 44, LIGHT))
    s.append(G(sack(pal, open_=True), 452, 620, 0.82, rot=-8))
    s.append(hand(430, 540, 26, -60))
    for (x, y, sz, rot) in [(436, 500, 13, -10), (470, 492, 11, 20)]:
        s.append(diamond_gem(x, y, sz, 2, rot))
    for (x, y, r) in [(500, 470, 12), (404, 470, 9)]:
        s.append(sparkle(x, y, r, 2))
    s.append(G(cop_head(pal), 250, 470, 0.95))
    # thief, sitting, cuffed, in front
    s.append(G(thief(pal), 520, 872, 0.9))
    for (x, y, r) in [(450, 782, 11), (594, 776, 10), (522, 756, 9)]:
        s.append(SK(star(x, y, r), 1.8, FILL))
    s.append(G(C(0, 0, 40, w=3, fill=HAIR) + P("M -34 -14 Q 0 -40 34 -14", 3.4, stroke="#bdb8ae"), 396, 1000, 0.85))
    html = balloon(46, 44, 640, "Thank you! This thief was escaping after stealing diamonds from a jewellery shop. "
                   "You three caught him!", 36, tail=(210, -8, 50), pad="28px 48px")
    return svg_wrap(pid, "".join(s)), html


# ============================================================ PANEL 8 – the look
def panel8(pid):
    pal = Pal(pid)
    s = []
    for i in range(0, 360, 9):
        a = math.radians(i)
        s.append(P(f"M {530+250*math.cos(a):.0f} {700+250*math.sin(a):.0f} "
                   f"L {530+800*math.cos(a):.0f} {700+800*math.sin(a):.0f}", 1.6, op=0.35))
    TX, TY = 822, 440
    s.append(G(nanna_standing(pal, 660, dict(eyes="wide", brows="raised", mouth="agape", gaze=(-7, 5))), TX, TY, 1.0))
    AX, AY = 318, 460
    SX, SY, SS = 530, 688, 0.86
    lap = SY + 232 * SS
    edge = SX - 94 * SS
    s.append(G(amma_ponytail(pal, -1) + amma_arm_down(pal, -1) + amma_upper_arm_hold(pal, 1, lap - AY)
               + amma_body(pal, 640) + amma_sleeve(pal, -1) + amma_sleeve(pal, 1), AX, AY, 1.0))
    s.append(G(amma_head(pal, eyes="wide", brows="raised", mouth="agape", gaze=(7, 5)), AX, AY, 1.0))
    s.append(G(sithara_seated(pal), SX, SY, SS))
    s.append(G(sithara_head(pal, eyes="smirk", brows="smirk", mouth="smirk"), SX, SY, SS))
    wrist = SX + 94 * SS - 68 * 1.0
    s.append(tube2(edge - 14, lap + 4, wrist, lap, 44, 38))
    s.append(G(hand2(grip=True), wrist, lap, 1.0, rot=25))
    for (x, y, r) in [(400, 600, 22), (676, 560, 18), (440, 500, 11), (640, 486, 10)]:
        s.append(sparkle(x, y, r, 2.6))
    s.append(sparkle(530 + 20, 688 + 0.86 * 142, 15, 2.4))
    for (x, y) in [(206, 340), (936, 318)]:
        s.append(SK(f"M {x} {y} Q {x+14} {y+26} {x} {y+34} Q {x-14} {y+26} {x} {y} Z", 2.4, "#fff"))
    html = sfx(150, 130, "?!", 96, rot=-10) + sfx(840, 110, "!?", 96, rot=10)
    return svg_wrap(pid, "".join(s)), html


PANELS = [
    ("Main", "Title", panel1),
    ("P2-Drive", "The drive", panel2),
    ("P3-Careful", "Be careful", panel3),
    ("P4-Door", "The door", panel4),
    ("P5-Bonk", "Bonk", panel5),
    ("P6-Apologize", "Let's apologize", panel6),
    ("P7-Police", "The police", panel7),
    ("P8-Proud", "Proud", panel8),
]
