"""Emblems for the AI researchers: ink line-art medallions on vellum, no human faces (they are AI models)."""
import math

GOLD = "url(#gold)"


def _frame(inner, uid):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img">
<defs>
<radialGradient id="bg{uid}" cx="50%" cy="40%" r="65%"><stop offset="0" stop-color="#f7eed8"/><stop offset="1" stop-color="#dcc79c"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b4a2b"/><stop offset=".55" stop-color="#4a3119"/><stop offset="1" stop-color="#8a3e24"/></linearGradient>
</defs>
<circle cx="60" cy="60" r="58" fill="url(#bg{uid})"/>
<circle cx="60" cy="60" r="56" fill="none" stroke="{GOLD}" stroke-width="2.4"/>
<circle cx="60" cy="60" r="50" fill="none" stroke="#6b4a2b" stroke-opacity=".35" stroke-width="1"/>
<g fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{inner}</g>
</svg>'''


def _dot(x, y, r=2.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#8a3e24" stroke="none"/>'


def neuron():  # Aster: neuroscience
    s = '<circle cx="60" cy="58" r="9"/>'
    for ang, length, fork in [(-100, 26, 1), (-35, 24, 1), (25, 22, 1), (150, 24, 1), (205, 20, 0)]:
        a = math.radians(ang)
        x1, y1 = 60 + 9 * math.cos(a), 58 + 9 * math.sin(a)
        x2, y2 = 60 + (9 + length) * math.cos(a), 58 + (9 + length) * math.sin(a)
        s += f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}"/>'
        if fork:
            for d in (-28, 28):
                b = math.radians(ang + d)
                s += f'<path d="M{x2:.1f},{y2:.1f} l{9*math.cos(b):.1f},{9*math.sin(b):.1f}"/>'
                s += _dot(x2 + 9 * math.cos(b), y2 + 9 * math.sin(b), 1.8)
    s += '<path d="M60,67 C58,80 64,86 60,98"/>' + _dot(60, 98, 2.4) + _dot(60, 58, 3.2)
    return s


def proof_tree():  # Bram: mathematical logic
    s = '<path d="M30,40 H90"/><path d="M38,66 H82"/><path d="M48,90 H72"/>'
    for x in (34, 60, 86):
        s += _dot(x, 31)
    for x in (44, 76):
        s += _dot(x, 57)
    s += _dot(60, 81)
    s += '<path d="M34,34 L44,54 M60,34 L44,54 M86,34 L76,54 M60,34 L76,54 M44,60 L60,78 M76,60 L60,78"/>'
    s += '<path d="M56,96 v6 M56,99 h9"/>'  # turnstile
    return s


def eye():  # Cyra: philosophy of mind
    s = '<path d="M22,60 C38,38 82,38 98,60 C82,82 38,82 22,60 Z"/>'
    s += '<circle cx="60" cy="60" r="13"/><circle cx="60" cy="60" r="6.5" stroke-opacity=".7"/>'
    s += _dot(60, 60, 3)
    s += '<path d="M60,24 v8 M60,88 v8 M34,30 l4,7 M86,30 l-4,7" stroke-opacity=".7"/>'
    return s


def network():  # Dov: artificial intelligence
    layers = [(32, [40, 60, 80]), (60, [32, 50, 70, 88]), (88, [46, 74])]
    s = ""
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                s += f'<path d="M{x1},{y1} L{x2},{y2}" stroke-width="1" stroke-opacity=".55"/>'
    for x, ys in layers:
        for y in ys:
            s += f'<circle cx="{x}" cy="{y}" r="5"/>' + _dot(x, y, 1.8)
    return s


def atom():  # Esme: physics and complex systems
    s = ""
    for rot in (0, 60, 120):
        s += f'<ellipse cx="60" cy="60" rx="36" ry="13" transform="rotate({rot} 60 60)"/>'
    s += _dot(60, 60, 5)
    for rot, t in ((0, 0.5), (60, 2.4), (120, 4.2)):
        x = 60 + 36 * math.cos(t)
        y = 60 + 13 * math.sin(t)
        a = math.radians(rot)
        xr = 60 + (x - 60) * math.cos(a) - (y - 60) * math.sin(a)
        yr = 60 + (x - 60) * math.sin(a) + (y - 60) * math.cos(a)
        s += _dot(xr, yr, 2.6)
    return s


def book():  # Lena: historical linguistics (open book with lines of writing)
    s = '<path d="M60,40 C48,33 34,33 24,37 V86 C34,82 48,82 60,89 C72,82 86,82 96,86 V37 C86,33 72,33 60,40 Z"/>'
    s += '<path d="M60,40 V89"/>'
    for y in (50, 59, 68):
        s += f'<path d="M32,{y} C40,{y-2} 48,{y-2} 53,{y}" stroke-width="1.4"/><path d="M67,{y} C72,{y-2} 80,{y-2} 88,{y}" stroke-width="1.4"/>'
    return s


def key():  # Kasimir: cryptanalysis
    s = '<circle cx="42" cy="60" r="15"/><circle cx="42" cy="60" r="5.5"/>'
    s += '<path d="M57,60 H96 M84,60 v11 M92,60 v8 M76,60 v7"/>'
    return s


def quill():  # Ines: palaeography
    s = '<path d="M86,26 C62,34 46,56 40,84 C56,74 74,56 86,26 Z"/>'
    s += '<path d="M40,84 L33,96 M50,70 C58,58 68,46 80,34" stroke-width="1.4"/>'
    s += '<path d="M26,98 C36,94 46,100 56,96 C66,92 76,98 94,95" stroke-width="1.4" stroke-opacity=".7"/>'
    return s


def leaf():  # Tomas: medieval herbals and science
    s = '<path d="M60,96 C56,80 64,56 60,40"/>'
    s += '<path d="M60,48 C48,30 30,34 26,44 C40,48 50,50 60,48 Z"/><path d="M60,48 C72,30 90,34 94,44 C80,48 70,50 60,48 Z"/>'
    s += '<path d="M60,66 C46,56 32,62 30,72 C44,72 52,72 60,66 Z"/><path d="M60,66 C74,56 88,62 90,72 C76,72 68,72 60,66 Z"/>'
    s += '<path d="M60,96 C54,100 48,100 44,98 M60,96 C66,100 72,100 76,98" stroke-width="1.4"/>' + _dot(60, 36, 3.2)
    return s


def scale():  # Vera: scientific method, the sceptic
    s = '<path d="M60,28 V92 M44,94 H76 M30,42 H90"/>' + _dot(60, 28, 3.2)
    s += '<path d="M30,42 L20,66 H40 Z M90,42 L80,66 H100 Z" stroke-width="1.6"/>'
    s += '<path d="M20,66 C24,74 36,74 40,66 M80,66 C84,74 96,74 100,66"/>'
    return s


def abacus():  # the Auditor: a counting frame
    s = '<path d="M30,30 H90 V92 H30 Z M30,50 H90 M30,72 H90" stroke-width="1.6"/>'
    for y, xs in ((40, (40, 48, 70)), (61, (40, 62, 70, 78)), (82, (48, 56, 80))):
        s += "".join(_dot(x, y, 3.4) for x in xs)
    return s


EMBLEMS = {"neuron": neuron, "proof_tree": proof_tree, "eye": eye, "network": network, "atom": atom,
           "book": book, "key": key, "quill": quill, "leaf": leaf, "scale": scale, "abacus": abacus}
DEFAULT_BY_AGENT = {"aster": "neuron", "bram": "proof_tree", "cyra": "eye", "dov": "network", "esme": "atom"}


def svg_for(agent):
    kind = agent.get("emblem") or DEFAULT_BY_AGENT.get(agent["id"], "network")
    return _frame(EMBLEMS.get(kind, network)(), agent["id"])
