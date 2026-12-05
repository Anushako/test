"""Nobody told me everyone would ask the same question.
Backup idea: "Is she sleeping through the night yet?" asked by everyone, every day."""
import sys, math
sys.path.insert(0, "/home/claude/sithara")
from launch import *
from kit2 import vendor
from washroom import amma_std

SHADOW = "; text-shadow: 3px 3px 0 #fbf8f1, -3px -3px 0 #fbf8f1, 3px -3px 0 #fbf8f1, -3px 3px 0 #fbf8f1"


def doorway(pal, x0, y0, x1, y1):
    s = [SK(f"M {x0-22} {y0-22} L {x1+22} {y0-22} L {x1+22} {y1} L {x0-22} {y1} Z", 3, FILL)]
    s.append(SK(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", 2.6, "#b9b4aa", ghost=False))
    s.append(FILLONLY(f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z", pal.hatchd))
    return "".join(s)


def milk_packet(x, y, rot=0):
    d = "M -34 -46 Q -40 -46 -40 -38 L -42 38 Q -42 48 -32 48 L 32 48 Q 42 48 42 38 L 40 -38 Q 40 -46 34 -46 Z"
    g = (SK(d, 2.6, "#ffffff") + P("M -40 -30 L 40 -30", 1.4, op=0.6)
         + SK("M -18 -6 Q 0 -22 18 -6 Q 18 14 0 20 Q -18 14 -18 -6 Z", 1.8, LIGHT, ghost=False))
    return G(g, x, y, 1.0, rot=rot)


def umbrella_peek(x, y, pid):
    """An open umbrella poking in from the right edge (visitor out of frame), with rain behind."""
    d = ("M -150 0 C -140 -90 -60 -130 0 -132 C 60 -130 140 -90 150 0 "
         "Q 112 -16 75 0 Q 37 -16 0 0 Q -37 -16 -75 0 Q -112 -16 -150 0 Z")
    g = SK(d, 3, MID) + P("M 0 -132 L 0 -150", 3)
    for k in (-75, 0, 75):
        g += P(f"M {k} 0 Q {k*0.6:.0f} -70 0 -132", 1.4, op=0.6)
    return G(g, x, y, 1.0) + P(f"M {x} {y} L {x+6} {y+200}", 5)


# ------------------------------------------------------------------ panels
def q1(pid):
    pal = Pal(pid)
    s = [floor(920)]
    s.append(doorway(pal, 600, 170, 960, 1060))
    MX, MY, MS = 790, 440, 0.95
    s.append(G(vendor(pal, (1075 - MY) / MS), MX, MY, MS))
    s.append(milk_packet(710, 700, -8) + milk_packet(780, 710, 6))
    s.append(C(746, 742, 22, w=2.8, fill=FILL))            # his hand under the packets
    g, _ = amma_hold(pal, 340, 450, 0.82, -1,
                     dict(eyes="tired", brows="normal", mouth="flat", gaze=(8, 0)),
                     dict(eyes="sleep", mouth="paci"))
    s.append(g + G(messy(), 340, 450, 0.82))
    html = (caption(46, 46, 520, "Nobody told me everyone would ask the same question.", 38)
            + balloon(600, 130, 430, "Sleeping through the night yet?", 38, tail=(90, -10, 150))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def chat_bubble(name, text, left=True):
    al = "flex-start" if left else "flex-end"
    return (f'<div style="align-self: {al}; max-width: 88%; background: #ffffff; border: 2.4px solid {INK}; '
            f'border-radius: 18px 18px 18px 4px; padding: 10px 16px; margin: 8px 0; font-family: {FONT_D}; color: #1f1f1f">'
            f'<div style="font-size: 22px; color: #6a665f">{name}</div>'
            f'<div style="font-size: 32px; line-height: 1.1">{text}</div></div>')


def q2(pid):
    pal = Pal(pid)
    s = [FILLONLY("M 30 30 L 1050 30 L 1050 1050 L 30 1050 Z", "#ebe6da")]
    # Amma's hand holding a big phone
    px0, py0, px1, py1 = 290, 140, 790, 1100
    d = (f"M {px0} {py0+40} Q {px0} {py0} {px0+40} {py0} L {px1-40} {py0} Q {px1} {py0} {px1} {py0+40} "
         f"L {px1} {py1} L {px0} {py1} Z")
    # palms behind the phone, thumbs over its edges
    s.append(E(px0 - 10, 1010, 120, 170, 3, FILL) + E(px1 + 10, 1030, 120, 170, 3, FILL))
    s.append(SK(d, 3.4, HAIR))
    s.append(SK(f"M {px0+24} {py0+60} L {px1-24} {py0+60} L {px1-24} {py1} L {px0+24} {py1} Z", 2, "#f7f4ec", ghost=False))
    s.append(E((px0 + px1) / 2, py0 + 30, 40, 6, 2, "#8a857c"))
    # thumb over the edge
    s.append(G(E(0, 0, 30, 52, 3, FILL) + P("M -12 -30 Q 0 -40 12 -30", 1.6, op=0.6), px0 + 14, 900, 1.0, rot=20))
    s.append(G(E(0, 0, 30, 52, 3, FILL) + P("M -12 -30 Q 0 -40 12 -30", 1.6, op=0.6), px1 - 14, 930, 1.0, rot=-20))
    bubbles = (chat_bubble("Pinni", "Sleeping through the night yet? 🙂")
               + chat_bubble("Ammamma", "Is she sleeping through the night?")
               + chat_bubble("Pedananna", "Sleeping through the night yet??")
               + chat_bubble("Cousin", "sleeping thru the night yet? 😄")
               + chat_bubble("Neighbour aunty", "Sleeping through the night yet? 🙏"))
    screen = (f'<div style="position: absolute; left: {px0+40}px; top: {py0+80}px; width: {px1-px0-80}px; '
              f'height: {py1-py0-140}px; overflow: hidden; display: flex; flex-direction: column">'
              f'<div style="font-family: {FONT_D}; font-size: 26px; color: #5c5c5c; text-align: center; '
              f'border-bottom: 2px solid #cfcac0; padding-bottom: 8px; margin-bottom: 4px">Family 👨‍👩‍👧 (42)</div>'
              f'{bubbles}</div>')
    html = (caption(46, 46, 420, "The family group, daily:", 36)
            + screen
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


def q3(pid):
    pal = Pal(pid)
    s = [floor(920)]
    s.append(doorway(pal, 720, 170, 1060, 1060))
    AX, AY, AS = 420, 330, 0.9
    s.append(amma_std(pal, AX, AY, AS, dict(eyes="tired", brows="normal", mouth="flat", gaze=(10, 0)), tired=True, tail=-1))
    s.append(rain(740, 190, 1050, 1040, 26, ln=44, slant=8, w=1.8, op=0.55, seed=5))
    s.append(umbrella_peek(1010, 400, pid))
    s.append(tube2(1070, 640, 1022, 596, 46, 40) + C(1018, 592, 22, w=2.8, fill=FILL))   # visitor's arm, from off-panel
    tx, ty = AX, AY + 330 * AS
    html = (caption(46, 46, 340, "Next visitor.", 40)
            + label(tx, ty + 6, "NO, SHE<br>ISN’T.", 44, rot=-4, font=FONT_T,
                    extra="; white-space: normal; text-align: center; line-height: 1.0; width: 230px")
            + balloon(470, 150, 500, "…I was going to ask<br>about the weather.", 36, tail=(320, 150, 80))
            + handle_tag())
    return svg_wrap(pid, "".join(s)), html


PANELS = [("1", q1), ("2", q2), ("3", q3)]
