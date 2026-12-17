"""Draw the site's decorations in the manner of the manuscript: iron-gall ink outlines with green, blue,
red-brown and ochre washes on vellum. Original drawings, made for this site. Run once:
python tools/make_art.py  (writes assets/plant.svg, assets/rosette.svg, assets/pipe.svg, assets/script.svg)"""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
INK, INK2 = "#4a3119", "#6b4a2b"
GREEN, GREEN2 = "#7d9a4f", "#a7bd78"
BLUE, RED, OCHRE = "#7f9cbf", "#a8583c", "#c99a4e"
random.seed(408)  # Beinecke MS 408


def wob(x, s=1.2):
    return x + random.uniform(-s, s)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<g stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')


def leaf(cx, cy, ang, ln, wd, fill):
    """A pointed leaf with a midrib and veins, drawn from (cx,cy) along angle ang."""
    a = math.radians(ang)
    ex, ey = cx + ln * math.cos(a), cy + ln * math.sin(a)
    nx, ny = -math.sin(a) * wd, math.cos(a) * wd
    mx, my = cx + ln * .45 * math.cos(a), cy + ln * .45 * math.sin(a)
    d = (f"M{cx:.1f},{cy:.1f} Q{wob(mx + nx):.1f},{wob(my + ny):.1f} {ex:.1f},{ey:.1f} "
         f"Q{wob(mx - nx):.1f},{wob(my - ny):.1f} {cx:.1f},{cy:.1f}Z")
    s = f'<path d="{d}" fill="{fill}" fill-opacity=".78" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<path d="M{cx:.1f},{cy:.1f} L{ex:.1f},{ey:.1f}" stroke="{INK2}" stroke-width=".9" fill="none"/>'
    for t in (.3, .5, .7):
        px, py = cx + ln * t * math.cos(a), cy + ln * t * math.sin(a)
        for sgn in (1, -1):
            vx = px + (ln * .12 * math.cos(a)) + sgn * nx * .55
            vy = py + (ln * .12 * math.sin(a)) + sgn * ny * .55
            s += f'<path d="M{px:.1f},{py:.1f} L{vx:.1f},{vy:.1f}" stroke="{INK2}" stroke-width=".7" fill="none"/>'
    return s


def plant():
    b = ""
    # bulbous roots, ochre and red-brown, as in the herbal pages
    b += (f'<path d="M100,250 C70,252 52,270 58,292 C62,306 80,312 92,300 C96,312 110,314 116,300 '
          f'C128,312 148,304 146,288 C150,268 130,252 100,250Z" fill="{OCHRE}" fill-opacity=".75" stroke="{INK}" stroke-width="1.8"/>')
    for x0, x1 in ((66, 40), (84, 70), (118, 132), (138, 166)):
        b += f'<path d="M{x0},300 C{x0 - 4},314 {x1 + 6},318 {x1},336" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<path d="M78,270 C90,262 112,262 126,272" fill="none" stroke="{RED}" stroke-width="1.2"/>'
    # stem
    b += f'<path d="M100,252 C96,200 106,150 100,60" fill="none" stroke="{GREEN}" stroke-width="5"/>'
    b += f'<path d="M100,252 C96,200 106,150 100,60" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    for (y, ang, ln, wd, side) in ((222, 200, 78, 20, 1), (205, -20, 74, 19, 1), (178, 195, 66, 17, 1),
                                   (160, -15, 70, 18, 1), (132, 205, 56, 15, 1), (115, -25, 58, 15, 1)):
        b += leaf(100 + (2 if side else 0), y, ang, ln, wd, GREEN if y % 2 else GREEN2)
    # flower head: blue petals around a red-brown disc
    for k in range(9):
        a = math.radians(-90 + (k - 4) * 22)
        x, y = 100 + 34 * math.cos(a), 60 + 34 * math.sin(a)
        b += (f'<path d="M100,60 Q{100 + 22 * math.cos(a - .35):.1f},{60 + 22 * math.sin(a - .35):.1f} {x:.1f},{y:.1f} '
              f'Q{100 + 22 * math.cos(a + .35):.1f},{60 + 22 * math.sin(a + .35):.1f} 100,60Z" fill="{BLUE}" fill-opacity=".8" stroke="{INK}" stroke-width="1.3"/>')
    b += f'<ellipse cx="100" cy="62" rx="15" ry="11" fill="{RED}" fill-opacity=".85" stroke="{INK}" stroke-width="1.5"/>'
    for k in range(7):
        b += f'<circle cx="{92 + k * 2.6:.1f}" cy="{60 + (k % 2) * 4}" r="1.1" fill="{INK}"/>'
    return svg(200, 340, b)


def rosette():
    c = 110
    b = f'<circle cx="{c}" cy="{c}" r="104" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="{c}" cy="{c}" r="96" fill="{BLUE}" fill-opacity=".22" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<circle cx="{c}" cy="{c}" r="70" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    # ring of tiny "words" between the circles, as the text written around the diagrams
    for k in range(36):
        a = math.radians(k * 10)
        x, y = c + 83 * math.cos(a), c + 83 * math.sin(a)
        b += (f'<path d="M{x - 3:.1f},{y:.1f} a3,3 0 1 0 6,0 a3,3 0 1 0 -6,0" fill="none" stroke="{INK2}" stroke-width=".9" '
              f'transform="rotate({k * 10 + 90} {x:.1f} {y:.1f})"/>')
    # star rays
    for k in range(16):
        a = math.radians(k * 22.5)
        r1, r2 = (68, 30) if k % 2 == 0 else (52, 30)
        b += f'<path d="M{c + r2 * math.cos(a - .12):.1f},{c + r2 * math.sin(a - .12):.1f} L{c + r1 * math.cos(a):.1f},{c + r1 * math.sin(a):.1f} L{c + r2 * math.cos(a + .12):.1f},{c + r2 * math.sin(a + .12):.1f}Z" fill="{OCHRE if k % 2 else RED}" fill-opacity=".7" stroke="{INK}" stroke-width="1.1"/>'
    b += f'<circle cx="{c}" cy="{c}" r="28" fill="{GREEN2}" fill-opacity=".75" stroke="{INK}" stroke-width="1.4"/>'
    # small stars, ink, in the centre
    for k in range(7):
        a = math.radians(k * 51.4)
        x, y = c + 15 * math.cos(a), c + 15 * math.sin(a)
        b += f'<path d="M{x:.1f},{y - 3.5:.1f} L{x + 1:.1f},{y - 1:.1f} L{x + 3.5:.1f},{y:.1f} L{x + 1:.1f},{y + 1:.1f} L{x:.1f},{y + 3.5:.1f} L{x - 1:.1f},{y + 1:.1f} L{x - 3.5:.1f},{y:.1f} L{x - 1:.1f},{y - 1:.1f}Z" fill="{INK}"/>'
    b += f'<circle cx="{c}" cy="{c}" r="3" fill="{RED}" stroke="{INK}"/>'
    return svg(220, 220, b)


def pipe():
    """A divider like the tubes and pools of the bathing section: a pipe with joints and blue water."""
    b = (f'<path d="M6,20 C120,6 220,32 300,20 C380,8 480,32 594,20" fill="none" stroke="{INK}" stroke-width="12"/>'
         f'<path d="M6,20 C120,6 220,32 300,20 C380,8 480,32 594,20" fill="none" stroke="{GREEN2}" stroke-width="9.4"/>'
         f'<path d="M6,20 C120,6 220,32 300,20 C380,8 480,32 594,20" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="14 9" stroke-opacity=".85"/>')
    for x in (70, 160, 250, 350, 440, 530):
        y = 20 + 8 * math.sin(x / 600 * 2 * math.pi * 2 + 1.2) * .6
        b += f'<rect x="{x - 4}" y="{y - 10:.1f}" width="8" height="20" rx="2" fill="{RED}" fill-opacity=".75" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<circle cx="300" cy="20" r="13" fill="{OCHRE}" fill-opacity=".85" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<path d="M293,20 a3.5,3.5 0 1 1 7,0 a3.5,3.5 0 1 0 7,0 a3.5,3.5 0 1 0 -7,0 a3.5,3.5 0 1 1 -7,0" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return svg(600, 40, b)


# --- a line of pseudo-glyphs in the manner of the script (invented shapes, not real words) ---
def g_o(x):
    return f"M{x + 5},14 a5,5.5 0 1 0 0.1,0", 11


def g_a(x):
    return f"M{x + 5},14 a5,5.5 0 1 0 0.1,0 M{x + 10},12 v7 q0,2 2,2", 13


def g_i(x):
    return f"M{x + 2},11 v8 q0,2 2,2", 6


def g_n(x):
    return f"M{x + 1},21 v-7 q0,-4 4,-4 q4,0 4,5 v6 q0,2 2,1", 12


def g_d(x):
    return f"M{x + 5},14 a5,5.5 0 1 0 0.1,0 M{x + 10},18 C{x + 12},6 {x + 4},2 {x + 2},6", 13


def g_y(x):
    return f"M{x + 5},14 a5,5.5 0 1 0 0.1,0 M{x + 10},12 v10 q0,6 -6,6", 13


def g_ch(x):
    return f"M{x + 9},11 a5,5 0 1 0 0,8 M{x + 18},11 a5,5 0 1 0 0,8 M{x + 5},9 h12", 20


def g_k(x):  # a "gallows" letter: two tall loops
    return f"M{x + 2},21 L{x + 4},3 C{x + 8},1 {x + 12},4 {x + 9},9 L{x + 14},6 C{x + 18},4 {x + 20},10 {x + 16},14 L{x + 15},21 M{x},14 h22", 24


def g_r(x):
    return f"M{x + 2},21 v-9 q2,-2 5,0 q3,3 0,6", 10


def g_l(x):
    return f"M{x + 2},20 q3,-14 6,-6 q-2,6 -6,6", 10


GLYPHS = {"o": g_o, "a": g_a, "i": g_i, "n": g_n, "d": g_d, "y": g_y, "c": g_ch, "k": g_k, "r": g_r, "l": g_l}


def script(words="kcoy daiin ockcy okair lol dain okcy", color=INK):
    x, d = 4, ""
    for w in words.split():
        for ch in w:
            path, adv = GLYPHS[ch](x)
            d += path + " "
            x += adv
        x += 12
    return svg(x, 30, f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"/>')


if __name__ == "__main__":
    os.makedirs(A, exist_ok=True)
    for name, data in (("plant.svg", plant()), ("rosette.svg", rosette()), ("pipe.svg", pipe()), ("script.svg", script())):
        with open(os.path.join(A, name), "w", encoding="utf-8") as f:
            f.write(data)
    print("art written")
