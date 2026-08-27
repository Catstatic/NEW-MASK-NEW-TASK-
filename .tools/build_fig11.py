#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig11.js  --  APEX FIGURES XI
Solid state (6) + classical mechanics (6), every question figure-based.

Geometry for every plotted curve is computed in numpy (see /tmp/fig11_geom.json)
and injected as polyline point strings, so markers provably lie on curves.
"""
import json
import io

G = json.load(open("/tmp/fig11_geom.json"))

BG, BRD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PNK = "#9ad7a8", "#ff8aa0"
AX = "#8aa0b5"
FONT = "ui-sans-serif,system-ui,sans-serif"

# ---- geometry constants ----------------------------------------------------

F1 = G["F1"]
F2 = G["F2"]
F3 = G["F3"]
F4 = G["F4"]
F5 = G["F5"]
F7 = G["F7"]
F10G = G["F10"]
F11 = G["F11"]
F12 = G["F12"]


def svg(w, h, body):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'font-family="%s">'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s" stroke="%s"/>'
            '%s</svg>') % (w, h, FONT, w, h, BG, BRD, body)


def title(x, t):
    return ('<text x="%d" y="20" fill="%s" font-size="13" '
            'text-anchor="middle">%s</text>' % (x, TXT, t))


# ============================================================ 01 NAT  Sommerfeld
f01 = svg(470, 250, ''.join([
    title(235, "low-temperature heat capacity of a metal"),
    '<g stroke="#1b2836" stroke-width="1">',
    '<path d="M%.1f,%.1f L445,%.1f"/>' % (F1["x0"], F1["y1"], F1["y1"]),
    '<path d="M%.1f,%.1f L445,%.1f"/>' % (F1["x0"], F1["y2"], F1["y2"]),
    '<path d="M%.1f,%.1f L445,%.1f"/></g>' % (F1["x0"], F1["y3"], F1["y3"]),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.1f,%.1f L445,%.1f"/>' % (F1["x0"], F1["y0"], F1["y0"]),
    '<path d="M%.1f,%.1f L%.1f,50"/></g>' % (F1["x0"], F1["y0"], F1["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F1["line"], CURVE),
    '<path d="M%.1f,%.1f L445,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % (F1["x0"], F1["icy"], F1["icy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F1["icx"], F1["icy"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">intercept &#947;</text>'
    % (F1["icx"] + 14, F1["icy"] - 10, HI),
    '<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>' % (F1["ax"], F1["ay"], GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'slope &#946;</text>' % (F1["ax"] - 6, F1["ay"] - 12, GRN),
    '<g fill="%s" font-size="11">' % DIM,
    '<text x="%.1f" y="%.1f" text-anchor="end">0</text>' % (F1["x0"] - 8, F1["y0"] + 4),
    '<text x="%.1f" y="%.1f" text-anchor="end">1</text>' % (F1["x0"] - 8, F1["y1"] + 4),
    '<text x="%.1f" y="%.1f" text-anchor="end">2</text>' % (F1["x0"] - 8, F1["y2"] + 4),
    '<text x="%.1f" y="%.1f" text-anchor="end">3</text>' % (F1["x0"] - 8, F1["y3"] + 4),
    '<text x="%.1f" y="%.1f" text-anchor="middle">10</text>' % (F1["t10"], F1["y0"] + 17),
    '<text x="%.1f" y="%.1f" text-anchor="middle">20</text>' % (F1["t20"], F1["y0"] + 17),
    '<text x="%.1f" y="%.1f" text-anchor="middle">30</text>' % (F1["t30"], F1["y0"] + 17),
    '</g>',
    '<text x="270" y="242" fill="%s" font-size="12" text-anchor="middle">'
    'T&#178; (K&#178;)</text>' % DIM,
    '<text x="26" y="128" fill="%s" font-size="11" '
    'transform="rotate(-90 26,128)" text-anchor="middle">'
    'C/T (mJ mol&#8315;&#185; K&#8315;&#178;)</text>' % DIM,
]))

# ============================================================ 02 NAT  hysteresis
f02 = svg(470, 262, ''.join([
    title(235, "hysteresis loop of a transformer core"),
    '<g stroke="%s" stroke-width="1.3" fill="none">' % AX,
    '<path d="M%.1f,%.1f L%.1f,%.1f"/>' % (F2["xl"], F2["cy"], F2["xr"], F2["cy"]),
    '<path d="M%.1f,%.1f L%.1f,%.1f"/></g>' % (F2["cx"], F2["yt"], F2["cx"], F2["yb"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F2["loop"], CURVE),
    '<circle cx="%.1f" cy="%.1f" r="3.8" fill="%s"/>' % (F2["hc_p"], F2["cy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="3.8" fill="%s"/>' % (F2["hc_m"], F2["cy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="3.8" fill="%s"/>' % (F2["cx"], F2["br_p"], GRN),
    '<circle cx="%.1f" cy="%.1f" r="3.8" fill="%s"/>' % (F2["cx"], F2["br_m"], GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '+H_c</text>' % (F2["hc_p"] + 16, F2["cy"] + 18, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '-H_c</text>' % (F2["hc_m"] - 16, F2["cy"] - 10, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">+B_r</text>'
    % (F2["cx"] + 9, F2["br_p"] + 4, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">-B_r</text>'
    % (F2["cx"] - 9, F2["br_m"] + 4, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'H (kA/m)</text>' % (F2["xr"] - 2, F2["cy"] - 10, DIM),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'B (T)</text>' % (F2["cx"] - 30, F2["yt"] + 4, DIM),
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'for the calculation, idealise the loop as a rectangle '
    '2H_c wide and 2B_r tall</text>' % DIM,
]))

# ============================================================ 03 MSQ  2D Debye
f03 = svg(470, 254, ''.join([
    title(235, "phonon heat capacity of a 2D crystal (log-log)"),
    '<g stroke="#1b2836" stroke-width="1">',
    ''.join('<path d="M%.1f,%.1f L440,%.1f"/>' % (F3["ox"], y, y) for y in F3["yg"]),
    ''.join('<path d="M%.1f,%.1f L%.1f,46"/>' % (x, F3["oy"], x) for x in F3["xg"]),
    '</g>',
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.1f,%.1f L440,%.1f"/>' % (F3["ox"], F3["oy"], F3["oy"]),
    '<path d="M%.1f,%.1f L%.1f,46"/></g>' % (F3["ox"], F3["oy"], F3["ox"]),
    '<polyline points="%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" '
    'stroke-width="2.6"/>'
    % (F3["lx0"], F3["ly0"], F3["lx1"], F3["ly1"], CURVE),
    '<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" '
    'stroke="%s" stroke-width="2.6"/>'
    % (F3["lx1"], F3["ly1"], F3["lx1"] + 36, F3["ly1"] - 18,
       F3["lx1"] + 74, F3["ly1"] - 25, 432.0, F3["ly1"] - 26, CURVE),
    '<path d="M%.1f,%.1f L440,%.1f" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="6 4"/>'
    % (F3["ox"], F3["ly1"] - 26, F3["ly1"] - 26, GRN),
    '<text x="360" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'classical limit</text>' % (F3["ly1"] - 32, GRN),
    '<g stroke="%s" stroke-width="1.6" fill="none">' % HI,
    '<path d="M%.1f,%.1f L%.1f,%.1f"/>' % (F3["tx0"], F3["ty0"], F3["tx1"], F3["ty0"]),
    '<path d="M%.1f,%.1f L%.1f,%.1f"/></g>' % (F3["tx1"], F3["ty0"], F3["tx1"], F3["ty1"]),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12" text-anchor="middle">'
    '1 decade</text>' % ((F3["tx0"] + F3["tx1"]) / 2, F3["ty0"] + 16, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="13">?</text>'
    % (F3["tx1"] + 8, (F3["ty0"] + F3["ty1"]) / 2, HI),
    '<text x="276" y="228" fill="%s" font-size="12" text-anchor="middle">'
    'log T</text>' % DIM,
    '<text x="30" y="122" fill="%s" font-size="12" '
    'transform="rotate(-90 30,122)" text-anchor="middle">log C</text>' % DIM,
    '<text x="276" y="244" fill="%s" font-size="10" text-anchor="middle">'
    'gridlines are one decade apart on both axes</text>' % DIM,
]))

# ============================================================ 04 NAT  powder XRD
bars = []
for p in F4["peaks"]:
    top = F4["y0"] - p["h"] * (F4["y0"] - F4["top"])
    bars.append('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>'
                % (p["x"], F4["y0"], p["x"], top, CURVE))
    bars.append('<text x="%.1f" y="%.1f" fill="%s" font-size="10" '
                'text-anchor="middle">%s</text>'
                % (p["x"], top - 6, DIM, p["hkl"]))
first = F4["peaks"][0]
f04 = svg(480, 250, ''.join([
    title(240, "X-ray powder pattern of a cubic metal"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L460,%.0f"/><path d="M%.0f,%.0f L%.0f,50"/></g>'
    % (F4["x0"], F4["y0"], F4["y0"], F4["x0"], F4["y0"], F4["x0"]),
    ''.join(bars),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>'
    % (first["x"], F4["y0"] - first["h"] * (F4["y0"] - F4["top"]), HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'first reflection, 2&#952; = 44.0&#176;</text>'
    % (first["x"] + 66, F4["y0"] - first["h"] * (F4["y0"] - F4["top"]) - 16, HI),
    '<g fill="%s" font-size="11" text-anchor="middle">' % DIM,
    '<text x="%.0f" y="%.0f">30</text>' % (F4["x0"], F4["y0"] + 18),
    '<text x="%.0f" y="%.0f">140</text>' % (F4["x1"], F4["y0"] + 18),
    '</g>',
    '<text x="240" y="238" fill="%s" font-size="12" text-anchor="middle">'
    '2&#952; (degrees)</text>' % DIM,
    '<text x="30" y="125" fill="%s" font-size="12" '
    'transform="rotate(-90 30,125)" text-anchor="middle">intensity</text>' % DIM,
]))

# ============================================================ 05 MCQ  2D bands
f05 = svg(470, 262, ''.join([
    title(235, "free-electron bands of a 2D square lattice"),
    '<g stroke="#1b2836" stroke-width="1">',
    '<path d="M%.1f,%.1f L%.1f,%.1f"/>' % (F5["l"], F5["cy"], F5["r"], F5["cy"]),
    '<path d="M%.1f,%.1f L%.1f,%.1f"/></g>' % (F5["cx"], F5["t"], F5["cx"], F5["b"]),
    '<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s" '
    'fill-opacity="0.10" stroke="%s" stroke-width="1.8"/>'
    % (F5["l"], F5["b"], F5["r"], F5["b"], F5["r"], F5["t"], F5["l"], F5["t"],
       CURVE, AX),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2" '
    'stroke-dasharray="5 3"/>' % (F5["gx"], F5["gy"], F5["xx"], F5["xy"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2" '
    'stroke-dasharray="5 3"/>' % (F5["xx"], F5["xy"], F5["mx"], F5["my"], HI),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F5["gx"], F5["gy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F5["xx"], F5["xy"], GRN),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F5["mx"], F5["my"], PNK),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="13">&#915;</text>'
    % (F5["gx"] - 16, F5["gy"] + 5, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="13">X</text>'
    % (F5["xx"] + 9, F5["xy"] + 5, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="13">M</text>'
    % (F5["mx"] + 9, F5["my"] + 4, PNK),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '&#960;/a</text>' % ((F5["gx"] + F5["xx"]) / 2, F5["cy"] + 17, DIM),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'first Brillouin zone</text>' % (F5["cx"] - 40, F5["b"] + 18, DIM),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">k_x</text>'
    % (F5["r"] + 12, F5["cy"] + 22, DIM),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'k_y</text>' % (F5["cx"] - 10, F5["t"] - 8, DIM),
    '<text x="398" y="196" fill="%s" font-size="11" text-anchor="middle">'
    'empty lattice</text>' % DIM,
    '<text x="398" y="214" fill="%s" font-size="11" text-anchor="middle">'
    'E = &#8463;&#178;k&#178;/2m</text>' % DIM,
    '<text x="235" y="252" fill="%s" font-size="11" text-anchor="middle">'
    '&#915; zone centre, X edge midpoint, M corner</text>' % DIM,
]))

# ============================================================ 06 MSQ  Fermi surf
f06 = svg(470, 255, ''.join([
    title(235, "Fermi circle inside the square Brillouin zone"),
    '<g stroke="%s" stroke-width="1.6" fill="none">' % AX,
    '<path d="M140,205 L340,205 L340,55 L140,55 Z"/></g>',
    '<circle cx="240" cy="130" r="62" fill="%s" fill-opacity="0.18" '
    'stroke="%s" stroke-width="2.2"/>' % (CURVE, CURVE),
    '<circle cx="240" cy="130" r="3.6" fill="%s"/>' % HI,
    '<text x="232" y="148" fill="%s" font-size="12">&#915;</text>' % HI,
    '<path d="M240,130 L302,130" stroke="%s" stroke-width="1.6" '
    'stroke-dasharray="4 3"/>' % HI,
    '<text x="273" y="120" fill="%s" font-size="12" text-anchor="middle">'
    'k_F</text>' % HI,
    '<path d="M340,86 L372,86" stroke="%s" stroke-width="1.4"/>' % GRN,
    '<text x="376" y="90" fill="%s" font-size="11">zone edge &#960;/a</text>' % GRN,
    '<text x="235" y="238" fill="%s" font-size="11" text-anchor="middle">'
    'circle lies entirely within the zone</text>' % DIM,
]))

# ============================================================ 07 NAT  resonance
f07 = svg(470, 250, ''.join([
    title(235, "amplitude resonance of a driven oscillator"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M95,205 L450,205"/><path d="M95,205 L95,50"/></g>',
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F7["curve"], CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="5 3"/>' % (F7["lox"], F7["hy"], F7["hix"], F7["hy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F7["lox"], F7["hy"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F7["hix"], F7["hy"], HI),
    '<path d="M%.1f,205 L%.1f,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="3 3"/>' % (F7["pkx"], F7["pkx"], F7["pky"], GRN),
    '<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>' % (F7["pkx"], F7["pky"], GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'peak at 400 rad/s</text>' % (F7["pkx"] + 4, F7["pky"] - 12, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'A_max/&#8730;2</text>' % (F7["lox"] - 12, F7["hy"] + 4, HI),
    '<text x="%.1f" y="225" fill="%s" font-size="11" text-anchor="middle">'
    '386.9</text>' % (F7["lox"], DIM),
    '<text x="%.1f" y="225" fill="%s" font-size="11" text-anchor="middle">'
    '411.9</text>' % (F7["hix"], DIM),
    '<text x="235" y="242" fill="%s" font-size="12" text-anchor="middle">'
    'drive frequency &#969; (rad/s)</text>' % DIM,
    '<text x="32" y="128" fill="%s" font-size="12" '
    'transform="rotate(-90 32,128)" text-anchor="middle">amplitude</text>' % DIM,
]))

# ============================================================ 08 NAT  composite I
f08 = svg(470, 250, ''.join([
    title(235, "disc with a rod fixed along a radius"),
    # disc
    '<circle cx="200" cy="140" r="72" fill="%s" fill-opacity="0.16" '
    'stroke="%s" stroke-width="2.2"/>' % (CURVE, CURVE),
    '<circle cx="200" cy="140" r="4" fill="%s"/>' % HI,
    # rod outward along +x from rim
    '<path d="M272,140 L416,140" stroke="%s" stroke-width="7" '
    'stroke-linecap="round"/>' % GRN,
    '<path d="M200,140 L272,140" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="4 3"/>' % HI,
    '<text x="236" y="132" fill="%s" font-size="12" text-anchor="middle">'
    'R</text>' % HI,
    '<text x="344" y="128" fill="%s" font-size="12" text-anchor="middle">'
    'L</text>' % GRN,
    '<text x="200" y="52" fill="%s" font-size="12" text-anchor="middle">'
    'disc, mass M</text>' % CURVE,
    '<text x="344" y="163" fill="%s" font-size="12" text-anchor="middle">'
    'rod, mass m</text>' % GRN,
    # axis symbol through centre
    '<circle cx="200" cy="140" r="11" fill="none" stroke="%s" '
    'stroke-width="1.4"/>' % HI,
    '<text x="200" y="230" fill="%s" font-size="11" text-anchor="middle">'
    'axis through the centre, perpendicular to the page</text>' % DIM,
]))

# ============================================================ 09 MSQ  triatomic
def spring(x1, x2, y, n=6):
    seg = (x2 - x1) / (2.0 * n)
    d = "M%.1f,%.1f" % (x1, y)
    for i in range(2 * n):
        d += " L%.1f,%.1f" % (x1 + seg * (i + 0.5), y + (8 if i % 2 == 0 else -8))
    d += " L%.1f,%.1f" % (x2, y)
    return '<path d="%s" stroke="%s" stroke-width="1.7" fill="none"/>' % (d, DIM)


def mode_row(y, arrows, label):
    xs = [150, 250, 350]
    out = [spring(xs[0] + 20, xs[1] - 22, y), spring(xs[1] + 22, xs[2] - 20, y)]
    for x, (dx, col) in zip(xs, arrows):
        r = 18 if x == 240 else 14
        out.append('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.25" '
                   'stroke="%s" stroke-width="1.8"/>' % (x, y, r, col, col))
        if dx:
            x1 = x + (r + 4) * (1 if dx > 0 else -1)
            x2 = x1 + 20 * (1 if dx > 0 else -1)
            out.append('<path d="M%.0f,%d L%.0f,%d" stroke="%s" stroke-width="2.2"/>'
                       % (x1, y, x2, y, HI))
            # arrowhead: apex AT x2 pointing the way the mass moves
            sgn = 1 if dx > 0 else -1
            out.append('<path d="M%.0f,%d L%.0f,%d L%.0f,%d Z" fill="%s"/>'
                       % (x2 + 8 * sgn, y, x2, y - 5, x2, y + 5, HI))
    out.append('<text x="30" y="%d" fill="%s" font-size="12">%s</text>'
               % (y + 4, TXT, label))
    return ''.join(out)


f09 = svg(470, 275, ''.join([
    title(235, "normal modes of a linear triatomic molecule"),
    mode_row(78, [(-1, CURVE), (0, PNK), (1, CURVE)], "mode 1"),
    mode_row(150, [(1, CURVE), (1, PNK), (1, CURVE)], "mode 2"),
    mode_row(230, [(1, CURVE), (-1, PNK), (1, CURVE)], "mode 3"),
    '<text x="235" y="44" fill="%s" font-size="10.5" text-anchor="middle">'
    'outer masses m, central mass M, springs k; arrows show instantaneous '
    'displacement</text>' % DIM,
]))

# ============================================================ 10 MCQ  ladder
f10 = svg(470, 262, ''.join([
    title(235, "ladder leaning against a smooth wall"),
    '<path d="M%.1f,42 L%.1f,%.1f" stroke="%s" stroke-width="3"/>'
    % (F10G["wall"], F10G["wall"], F10G["floor"], AX),
    '<path d="M%.1f,%.1f L430,%.1f" stroke="%s" stroke-width="3"/>'
    % (F10G["wall"] - 12, F10G["floor"], F10G["floor"], AX),
    '<g stroke="%s" stroke-width="1" opacity="0.5">' % AX,
    ''.join('<path d="M%d,%.1f L%d,%.1f"/>' % (x, F10G["floor"], x - 9,
                                               F10G["floor"] + 10)
            for x in range(int(F10G["wall"]) + 12, 428, 22)),
    ''.join('<path d="M%.1f,%d L%.1f,%d"/>' % (F10G["wall"], y,
                                               F10G["wall"] - 10, y - 9)
            for y in range(52, int(F10G["floor"]) - 4, 22)),
    '</g>',
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="5.5" '
    'stroke-linecap="round"/>'
    % (F10G["tx"], F10G["ty"], F10G["fx"], F10G["fy"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.7"/>'
    % (F10G["arc"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="13" text-anchor="middle">'
    '60&#176;</text>' % (F10G["lblx"], F10G["lbly"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>'
    % (F10G["mx"], F10G["my"], GRN),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.2"/>'
    % (F10G["mx"], F10G["my"], F10G["mx"], F10G["my"] + 44, GRN),
    '<path d="M%.1f,%.1f l-4.5,-9 l9,0 Z" fill="%s"/>'
    % (F10G["mx"], F10G["my"] + 46, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12" text-anchor="end">W</text>'
    % (F10G["mx"] - 8, F10G["my"] + 30, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">centre of mass</text>'
    % (F10G["mx"] + 14, F10G["my"] - 4, GRN),
    '<text x="352" y="112" fill="%s" font-size="11" text-anchor="middle">'
    'wall: frictionless</text>' % DIM,
    '<text x="352" y="132" fill="%s" font-size="11" text-anchor="middle">'
    'floor: friction &#956;</text>' % DIM,
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'uniform ladder, on the verge of slipping</text>' % DIM,
]))

# ============================================================ 11 NAT  Hohmann
f11 = svg(500, 268, ''.join([
    title(250, "Hohmann transfer between circular orbits"),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8" '
    'stroke-dasharray="5 4"/>' % (F11["c2"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8" '
    'stroke-dasharray="4 3"/>' % (F11["c1"], GRN),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.8"/>'
    % (F11["ell"], HI),
    '<circle cx="%.1f" cy="%.1f" r="6.5" fill="#f2d98a"/>'
    % (F11["cx"], F11["cy"]),
    '<circle cx="%.1f" cy="%.1f" r="4.6" fill="%s"/>'
    % (F11["p1x"], F11["p1y"], GRN),
    '<circle cx="%.1f" cy="%.1f" r="4.6" fill="%s"/>'
    % (F11["p2x"], F11["p2y"], CURVE),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">burn 1</text>'
    % (F11["p1x"] + 10, F11["p1y"] - 10, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'burn 2</text>' % (F11["p2x"] - 10, F11["p2y"] - 10, CURVE),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'Earth</text>' % (F11["cx"] - 26, F11["cy"] + 5, DIM),
    '<g font-size="11">',
    '<text x="376" y="62" fill="%s">r&#8321; = 7000 km</text>' % GRN,
    '<text x="376" y="82" fill="%s">r&#8322; = 42000 km</text>' % CURVE,
    '<text x="376" y="102" fill="%s">transfer ellipse</text></g>' % HI,
    '<text x="250" y="258" fill="%s" font-size="11" text-anchor="middle">'
    'the ellipse is tangent to the inner circle at burn 1 and to the outer '
    'circle at burn 2</text>' % DIM,
]))

# ============================================================ 12 MSQ  Foucault
f12 = svg(470, 268, ''.join([
    title(235, "Foucault pendulum and the Coriolis deflection"),
    '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" '
    'stroke-width="1.8"/>' % (F12["gx"], F12["gy"], F12["R"], AX),
    '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="25" fill="none" stroke="%s" '
    'stroke-width="1.1" stroke-dasharray="4 3"/>'
    % (F12["gx"], F12["gy"], F12["R"], DIM),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="4 3"/>'
    % (F12["gx"], F12["gy"] - F12["R"] - 14, F12["gx"],
       F12["gy"] + F12["R"] + 14, DIM),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'rotation axis</text>' % (F12["gx"], F12["gy"] - F12["R"] - 20, DIM),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.2"/>'
    % (F12["gx"], F12["gy"], F12["eqx"], F12["gy"], DIM),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.5"/>'
    % (F12["gx"], F12["gy"], F12["px"], F12["py"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.5"/>'
    % (F12["latarc"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4.8" fill="%s"/>'
    % (F12["px"], F12["py"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">latitude &#955;</text>'
    % (F12["lblx"], F12["lbly"], HI),
    '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" '
    'stroke-width="1.4"/>' % (F12["icx"], F12["icy"], F12["iR"], AX),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>'
    % (F12["icx"] - 44, F12["icy"] + 28, F12["icx"] + 44, F12["icy"] - 28, CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2" '
    'stroke-dasharray="5 3"/>'
    % (F12["icx"] - 30, F12["icy"] - 42, F12["icx"] + 30, F12["icy"] + 42, PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F12["rot"], GRN),
    '<path d="M%.1f,%.1f l-7,-5 l1,9 Z" fill="%s"/>'
    % (F12["tipx"], F12["tipy"], GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'swing plane turns</text>' % (F12["icx"], F12["icy"] - F12["iR"] - 26, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="10" text-anchor="middle">'
    'later</text>' % (F12["icx"] - 40, F12["icy"] - 46, PNK),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'viewed from above</text>' % (F12["icx"], F12["icy"] + F12["iR"] + 22, DIM),
    '<text x="235" y="258" fill="%s" font-size="11" text-anchor="middle">'
    'northern hemisphere; sidereal day = 23.9345 h</text>' % DIM,
]))

Q = []


def add(qid, lane, sub, typ, stem, fig, cap, opts, ans, sol, tags):
    Q.append(dict(
        id=qid, n=len(Q) + 1, lane=lane, sub=sub, type=typ, marks=2,
        diff="apex", stem=stem, figSvg=fig, figCaption=cap,
        opts=opts, ans=ans, sol=sol, tags=tags,
        correctMarks=2, wrongMarks=(0.66 if typ == "MCQ" else 0),
    ))


# --------------------------------------------------------------- 01
add("AF11-01", "solid", "heat capacity", "NAT",
    r"The figure plots $C/T$ against $T^{2}$ for a metal at low temperature, "
    r"where $C$ is the molar heat capacity. The line is straight with intercept "
    r"$\gamma = 0.70$ mJ mol$^{-1}$ K$^{-2}$ and slope "
    r"$\beta = 0.048$ mJ mol$^{-1}$ K$^{-4}$. Using "
    r"$\beta = \tfrac{12\pi^{4}}{5}\,\dfrac{R}{\Theta_D^{3}}$ with "
    r"$R = 8.314$ J mol$^{-1}$ K$^{-1}$, the Debye temperature $\Theta_D$ in "
    r"kelvin is (round to the nearest integer)",
    f01, "C/T versus T-squared for a metal; the intercept gives the electronic term.",
    [], "340 to 347",
    r"Below $\Theta_D$ the molar heat capacity is $C = \gamma T + \beta T^{3}$, so "
    r"$C/T = \gamma + \beta T^{2}$: the intercept is the electronic (Sommerfeld) "
    r"term and the slope is the lattice term. Only the SLOPE is wanted here. "
    r"Invert $\beta = \tfrac{12\pi^{4}}{5} R/\Theta_D^{3}$ to get "
    r"$\Theta_D = \left(\tfrac{12\pi^{4}R}{5\beta}\right)^{1/3}$. "
    r"Numerator: $\tfrac{12\pi^{4}}{5}R = 2.368 \times 8.314 \times 98.6/5$; "
    r"evaluated exactly, $\tfrac{12\pi^{4}}{5}R = 1943.8$ J mol$^{-1}$ K$^{-1}$. "
    r"The slope must be converted to SI: "
    r"$\beta = 0.048$ mJ mol$^{-1}$ K$^{-4}$ $= 4.8\times10^{-5}$ J mol$^{-1}$ K$^{-4}$. "
    r"Then $\Theta_D^{3} = 1943.8/4.8\times10^{-5} = 4.049\times10^{7}$ K$^{3}$, "
    r"so $\Theta_D = 343$ K. "
    r"Trap: leaving $\beta$ in mJ gives $\Theta_D = 34.3$ K, ten times too small; "
    r"a second trap is using the intercept $\gamma$, which fixes the electronic "
    r"term and says nothing about $\Theta_D$.",
    ["Debye temperature", "Sommerfeld term", "C/T versus T^2 plot", "unit conversion"])

# --------------------------------------------------------------- 02
add("AF11-02", "solid", "magnetism", "NAT",
    r"The hysteresis loop of a transformer core is idealised as a RECTANGLE of "
    r"half-width $H_c = 1.5$ kA m$^{-1}$ and half-height $B_r = 0.60$ T, as "
    r"sketched. The core volume is $2.0\times10^{-4}$ m$^{3}$ and it is driven "
    r"at $50$ Hz. The hysteresis power loss in watts is",
    f02, "Idealised rectangular B-H loop with coercivity and remanence marked.",
    [], "34.0 to 38.0",
    r"The energy dissipated per unit volume per cycle equals the AREA enclosed by "
    r"the $B$-$H$ loop, $w = \oint H\,dB$. For a rectangle of half-width $H_c$ and "
    r"half-height $B_r$ the full width is $2H_c$ and the full height is $2B_r$, so "
    r"the area is $w = (2H_c)(2B_r) = 4 H_c B_r$. "
    r"Numerically $w = 4 \times 1.5\times10^{3} \times 0.60 = 3.6\times10^{3}$ J m$^{-3}$ "
    r"per cycle. Multiply by the volume: "
    r"$3.6\times10^{3} \times 2.0\times10^{-4} = 0.72$ J per cycle. "
    r"Multiply by the frequency: $P = 0.72 \times 50 = 36$ W. "
    r"Trap 1: using $H_c B_r = 900$ J m$^{-3}$ (one quadrant only) gives 9 W. "
    r"Trap 2: forgetting the kilo in $H_c$ gives 0.036 W. "
    r"Note the loop area is a LOSS per cycle, so the power scales linearly with "
    r"frequency, which is why laminated cores are rated by frequency.",
    ["hysteresis loss", "B-H loop area", "coercivity", "remanence"])

# --------------------------------------------------------------- 03
add("AF11-03", "solid", "phonons", "MSQ",
    r"The figure shows the phonon contribution to the heat capacity of a "
    r"TWO-dimensional crystal on log-log axes. At low temperature the plot is a "
    r"straight line of slope marked $?$, and at high temperature it saturates. "
    r"Which statement(s) is/are CORRECT?",
    f03, "Log-log plot of phonon heat capacity for a 2D crystal.",
    [r"The low-temperature slope would still be $2$ if the crystal were "
     r"three-dimensional",
     r"The marked low-temperature slope is $2$, i.e. $C \propto T^{2}$",
     r"The saturation value is the Dulong-Petit limit $2Nk_B$ per atom in 2D",
     r"In $d$ dimensions the low-temperature Debye heat capacity behaves as "
     r"$C \propto T^{\,d}$"],
    [1, 2, 3],
    r"In the Debye model the low-temperature heat capacity comes from long-wavelength "
    r"acoustic phonons with $\omega = v k$. The number of modes below $\omega$ scales "
    r"as the volume of a $d$-dimensional ball in $k$-space, $\propto k^{d}$, so the "
    r"density of states is $g(\omega) \propto \omega^{d-1}$. Each mode contributes "
    r"appreciably only if $\hbar\omega \lesssim k_BT$, and carrying out the standard "
    r"integral gives $C \propto T^{\,d}$. "
    r"Option D states this general result and is correct; in $d = 2$ it gives "
    r"$C \propto T^{2}$, so the marked slope on a log-log plot is exactly 2 and "
    r"Option B is correct. "
    r"At high temperature every mode carries $k_B$ by equipartition; a 2D crystal has "
    r"$2N$ vibrational modes, so $C \to 2Nk_B$, and Option C is correct. "
    r"Option A is the trap: in three dimensions the same argument gives the familiar "
    r"$C \propto T^{3}$ law, slope 3, not 2. The dimensionality enters through the "
    r"phase-space counting, not through the dispersion.",
    ["2D Debye model", "dimensionality", "T^d law", "Dulong-Petit"])

# --------------------------------------------------------------- 04
add("AF11-04", "solid", "crystallography", "NAT",
    r"The figure is an X-ray powder pattern of a cubic metal taken with "
    r"Cu-K$\alpha$ radiation, $\lambda = 1.54$ A. The reflections are indexed as "
    r"shown, and the FIRST reflection $(110)$ occurs at $2\theta = 44.0^\circ$. "
    r"The cubic lattice parameter $a$ in angstroms is",
    f04, "Indexed powder diffraction pattern of a body-centred cubic metal.",
    [], "2.88 to 2.94",
    r"Bragg's law is $\lambda = 2 d_{hkl}\sin\theta$, and for a cubic lattice "
    r"$d_{hkl} = a/\sqrt{h^{2}+k^{2}+l^{2}}$. Combining, "
    r"$a = \dfrac{\lambda\sqrt{h^{2}+k^{2}+l^{2}}}{2\sin\theta}$. "
    r"The first peak is indexed $(110)$, so $\sqrt{h^2+k^2+l^2} = \sqrt{2}$. "
    r"The peak is quoted as $2\theta = 44.0^\circ$, hence "
    r"$\theta = 22.0^\circ$ and $\sin\theta = 0.3746$. "
    r"Then $d_{110} = 1.54/(2\times0.3746) = 2.056$ A and "
    r"$a = \sqrt{2}\times 2.056 = 2.91$ A. "
    r"Trap 1: using $2\theta$ in place of $\theta$ gives $\sin 44^\circ = 0.6947$ and "
    r"$a = 1.57$ A. "
    r"Trap 2: forgetting the $\sqrt{2}$, i.e. treating the first line as $(100)$, "
    r"gives 2.06 A. The indexing matters: the allowed reflections here have "
    r"$h+k+l$ even, the signature of a BCC lattice, so the first line cannot be "
    r"$(100)$. The observed $\sin^{2}\theta$ ratios $1:2:3:4:5:6$ confirm this.",
    ["Bragg law", "powder diffraction", "cubic indexing", "systematic absences"])

# --------------------------------------------------------------- 05
add("AF11-05", "solid", "band structure", "MCQ",
    r"The square shown is the first Brillouin zone of a 2D square lattice of "
    r"constant $a$; $\Gamma$ is the zone centre, $X$ the midpoint of an edge and "
    r"$M$ a corner. In the empty-lattice (free-electron) approximation "
    r"$E = \hbar^{2}k^{2}/2m$, the ratio $E(M)/E(X)$ is",
    f05, "First Brillouin zone of a 2D square lattice with the points Gamma, X and M.",
    [r"$2$", r"$\sqrt{2}$", r"$4$", r"$1$"], 0,
    r"Place $\Gamma$ at the origin. The zone boundary of a square lattice of constant "
    r"$a$ lies at $\pm\pi/a$ in each direction. "
    r"The edge midpoint is $X = (\pi/a,\,0)$, so $k_X^{2} = (\pi/a)^{2}$. "
    r"The corner is $M = (\pi/a,\,\pi/a)$, so "
    r"$k_M^{2} = (\pi/a)^{2} + (\pi/a)^{2} = 2(\pi/a)^{2}$. "
    r"Since the empty-lattice energy is proportional to $k^{2}$, "
    r"$E(M)/E(X) = k_M^{2}/k_X^{2} = 2$, which is Option A. "
    r"Option B is the classic trap: $\sqrt{2}$ is the ratio of the LENGTHS "
    r"$|k_M|/|k_X|$, not of the energies, and the energy goes as the SQUARE of the "
    r"wavevector. Option C would follow from squaring twice. Option D would require "
    r"the corner and the edge midpoint to be equidistant from $\Gamma$, which the "
    r"figure plainly contradicts.",
    ["Brillouin zone", "empty lattice", "high-symmetry points", "2D square lattice"])

# --------------------------------------------------------------- 06
add("AF11-06", "solid", "Fermi surface", "MSQ",
    r"The figure shows the Fermi circle of a 2D free-electron metal drawn inside "
    r"the square first Brillouin zone; the circle lies entirely within the zone. "
    r"Which statement(s) is/are CORRECT?",
    f06, "Fermi circle contained within the square first Brillouin zone.",
    [r"The metal has a partially filled band and therefore conducts",
     r"Because the circle does not touch the zone boundary, the crystal potential "
     r"can have no effect anywhere on the Fermi surface",
     r"For free electrons in 2D the density of states is independent of energy",
     r"The Fermi wavevector satisfies $k_F = \sqrt{2\pi n}$ with $n$ the areal "
     r"electron density"],
    [0, 2, 3],
    r"Option A is correct: states inside the circle are occupied and those just "
    r"outside are empty, within the same band, which is the definition of a partially "
    r"filled band and hence metallic conduction. "
    r"Option C is correct and is special to two dimensions. With "
    r"$E = \hbar^{2}k^{2}/2m$, the number of states up to $k$ is "
    r"$N = 2\times \pi k^{2}/(2\pi/L)^{2}$, giving $g(E) = m/(\pi\hbar^{2})$, a "
    r"constant. "
    r"Option D is correct: setting $n = k_F^{2}/2\pi$ from the same counting and "
    r"inverting gives $k_F = \sqrt{2\pi n}$. "
    r"Option B is the trap. A weak periodic potential distorts states most strongly "
    r"where they are degenerate, i.e. at the zone boundary, but it also mixes plane "
    r"waves everywhere else at second order, shifting energies and making the true "
    r"constant-energy contour non-circular. Saying the potential can have NO effect "
    r"anywhere is too strong; the correct statement is that no gap OPENS on this "
    r"Fermi surface because it never reaches the boundary.",
    ["2D Fermi surface", "density of states", "Brillouin zone", "nearly free electrons"])

# --------------------------------------------------------------- 07
add("AF11-07", "classical", "oscillations", "NAT",
    r"The amplitude resonance curve of a lightly damped driven oscillator is shown. "
    r"The peak sits at $\omega_0 = 400$ rad s$^{-1}$ and the two marked points, "
    r"where the amplitude has fallen to $A_{\max}/\sqrt{2}$, are at "
    r"$386.9$ and $411.9$ rad s$^{-1}$. The quality factor $Q$ of the oscillator is",
    f07, "Resonance curve with the half-power points marked.",
    [], "15.0 to 17.0",
    r"For a lightly damped oscillator the quality factor is the ratio of the "
    r"resonant frequency to the full width of the resonance measured between the "
    r"half-power points, $Q = \omega_0/\Delta\omega$. "
    r"The marked points are exactly the half-power (or $-3$ dB) points, since the "
    r"power goes as the square of the amplitude and "
    r"$(1/\sqrt{2})^{2} = 1/2$. "
    r"The width is $\Delta\omega = 411.9 - 386.9 = 25.0$ rad s$^{-1}$. "
    r"Hence $Q = 400/25.0 = 16$. "
    r"Trap 1: using the HALF width $12.5$ rad s$^{-1}$ gives 32, double the correct "
    r"value. "
    r"Trap 2: reading the marked amplitude as half rather than $1/\sqrt{2}$ of the "
    r"peak gives a different width and a wrong $Q$; the $1/\sqrt{2}$ amplitude is "
    r"what corresponds to half POWER. "
    r"As a check, $Q = 16$ implies a damping constant "
    r"$\gamma = \omega_0/Q = 25$ s$^{-1}$, consistent with the width read off the "
    r"figure.",
    ["quality factor", "resonance width", "half-power points", "damped oscillator"])

# --------------------------------------------------------------- 08
add("AF11-08", "classical", "rigid body", "NAT",
    r"A uniform disc of mass $M = 2.0$ kg and radius $R = 0.30$ m has a thin "
    r"uniform rod of mass $m = 1.0$ kg and length $L = 0.60$ m rigidly fixed along "
    r"a radius produced, so that the rod runs from the rim outward, as shown. The "
    r"moment of inertia of the whole body about the axis through the disc centre "
    r"perpendicular to the page, in kg m$^{2}$, is",
    f08, "Uniform disc with a rod fixed radially outward from the rim.",
    [], "0.46 to 0.50",
    r"Moments of inertia about a common axis simply add. "
    r"Disc about its own centre, perpendicular axis: "
    r"$I_{\text{disc}} = \tfrac12 MR^{2} = \tfrac12(2.0)(0.30)^{2} = 0.090$ kg m$^{2}$. "
    r"For the rod, note carefully that it does NOT start at the axis: it runs from "
    r"$r = R = 0.30$ m to $r = R + L = 0.90$ m. Integrating directly with linear "
    r"density $m/L$, "
    r"$I_{\text{rod}} = \int_{R}^{R+L} \frac{m}{L} r^{2}\,dr "
    r"= \frac{m}{3L}\left[(R+L)^{3} - R^{3}\right]$. "
    r"Numerically $\frac{1.0}{3(0.60)}\left[0.729 - 0.027\right] = 0.390$ kg m$^{2}$. "
    r"Equivalently, by the parallel-axis theorem about the rod's own centre at "
    r"$R + L/2 = 0.60$ m: "
    r"$\tfrac{1}{12}(1.0)(0.60)^{2} + (1.0)(0.60)^{2} = 0.030 + 0.360 = 0.390$, "
    r"which agrees. "
    r"Total $I = 0.090 + 0.390 = 0.48$ kg m$^{2}$. "
    r"Trap: using $\tfrac13 mL^{2} = 0.12$ for the rod, the formula for a rod pivoted "
    r"at ITS OWN end, ignores that the rod is displaced by $R$ from the axis and "
    r"gives 0.21.",
    ["moment of inertia", "parallel axis theorem", "composite body", "integration"])

# --------------------------------------------------------------- 09
add("AF11-09", "classical", "normal modes", "MSQ",
    r"The figure shows the three normal modes of a linear symmetric triatomic "
    r"molecule (outer masses $m$, central mass $M$, springs of stiffness $k$), "
    r"restricted to motion along the axis. Arrows give the instantaneous "
    r"displacements. Which statement(s) is/are CORRECT?",
    f09, "The three longitudinal normal modes of a linear symmetric triatomic molecule.",
    [r"Mode 2, in which all three atoms move together, has $\omega = 0$ and is a "
     r"pure translation",
     r"Mode 1, in which the central atom is at rest, has $\omega^{2} = k/m$",
     r"The three angular frequencies are in the ratio $1 : 2 : 3$",
     r"Mode 3 has $\omega^{2} = \dfrac{k}{m}\left(1 + \dfrac{2m}{M}\right)$"],
    [0, 1, 3],
    r"Write the equations of motion for displacements $x_1, x_2, x_3$ and solve the "
    r"eigenvalue problem for $\mathbf{M}^{-1}\mathbf{K}$. The three eigenvalues are "
    r"$\omega^{2} = 0$, $\omega^{2} = k/m$ and "
    r"$\omega^{2} = \dfrac{k}{m} + \dfrac{2k}{M}$. "
    r"Option A is correct: the uniform-translation mode costs no spring energy, so "
    r"$\omega = 0$; it is the zero mode guaranteed by momentum conservation. "
    r"Option B is correct: if the heavy central atom stays fixed, each outer mass is "
    r"a single mass on a single spring, giving $\omega^{2} = k/m$. This is the "
    r"symmetric stretch. "
    r"Option D is correct: factorising the third eigenvalue, "
    r"$\dfrac{k}{m} + \dfrac{2k}{M} = \dfrac{k}{m}\left(1 + \dfrac{2m}{M}\right)$, "
    r"the asymmetric stretch, which always lies HIGHEST because the central atom "
    r"recoils against both springs. "
    r"Option C is the trap: normal-mode frequencies of a mass-spring chain are not in "
    r"integer ratios. For CO$_2$ ($m = 16$, $M = 12$) the two non-zero frequencies "
    r"are in the ratio $\sqrt{1 + 32/12} = 1.91$, not 2.",
    ["normal modes", "triatomic molecule", "zero mode", "eigenvalue problem"])

# --------------------------------------------------------------- 10
add("AF11-10", "classical", "statics", "MCQ",
    r"A uniform ladder leans at $60^\circ$ to the horizontal against a "
    r"FRICTIONLESS vertical wall, with friction coefficient $\mu$ at the floor, as "
    r"shown. The minimum $\mu$ for which the ladder does not slip is",
    f10, "Uniform ladder against a smooth wall, floor friction mu.",
    [r"$\dfrac{1}{2\tan 60^\circ} \approx 0.29$",
     r"$\dfrac{1}{\tan 60^\circ} \approx 0.58$",
     r"$\dfrac{\tan 60^\circ}{2} \approx 0.87$",
     r"$\dfrac{1}{2\sin 60^\circ} \approx 0.58$"], 0,
    r"Let the ladder have length $L$, weight $W$, and make angle $\theta$ with the "
    r"floor. Because the wall is frictionless it exerts only a horizontal normal "
    r"force $N_w$. The floor exerts a normal force $N_f$ and friction $f$. "
    r"Vertical equilibrium: $N_f = W$. "
    r"Horizontal equilibrium: $f = N_w$. "
    r"Take torques about the foot of the ladder. The weight acts at the midpoint, "
    r"with moment arm $(L/2)\cos\theta$, and the wall force acts at the top, with "
    r"moment arm $L\sin\theta$: "
    r"$W\,(L/2)\cos\theta = N_w\,L\sin\theta$, so "
    r"$N_w = \tfrac{W}{2}\cot\theta$. "
    r"At the verge of slipping $f = \mu N_f$, giving "
    r"$\mu W = \tfrac{W}{2}\cot\theta$ and hence "
    r"$\mu_{\min} = \dfrac{1}{2\tan\theta}$. "
    r"At $\theta = 60^\circ$, $\mu_{\min} = 1/(2\times1.732) = 0.29$, Option A. "
    r"Option B drops the factor 2, which comes from the weight acting at the MIDPOINT "
    r"rather than the top. Option C inverts the ratio. Option D uses $\sin$ where the "
    r"torque balance requires $\cot$.",
    ["statics", "torque balance", "friction", "ladder problem"])

# --------------------------------------------------------------- 11
add("AF11-11", "classical", "orbits", "NAT",
    r"A satellite is transferred from a circular orbit of radius "
    r"$r_1 = 7000$ km to a coplanar circular orbit of radius $r_2 = 42000$ km by a "
    r"Hohmann transfer, as shown: the transfer ellipse touches the inner circle at "
    r"periapsis and the outer circle at apoapsis. Taking "
    r"$GM_\oplus = 3.986\times10^{5}$ km$^{3}$ s$^{-2}$, the TIME spent on the "
    r"transfer ellipse, in hours, is",
    f11, "Hohmann transfer ellipse tangent to both circular orbits.",
    [], "5.1 to 5.5",
    r"The transfer ellipse touches both circles, so its major axis spans them: "
    r"$2a_t = r_1 + r_2$, giving "
    r"$a_t = (7000 + 42000)/2 = 24500$ km. "
    r"Kepler's third law gives the FULL period "
    r"$T = 2\pi\sqrt{a_t^{3}/GM}$. The transfer covers exactly HALF the ellipse, "
    r"from periapsis to apoapsis, so the time required is "
    r"$t = \tfrac{T}{2} = \pi\sqrt{a_t^{3}/GM}$. "
    r"Compute $a_t^{3} = 1.4706\times10^{13}$ km$^{3}$, so "
    r"$a_t^{3}/GM = 3.690\times10^{7}$ s$^{2}$ and "
    r"$\sqrt{\cdot} = 6074$ s. "
    r"Then $t = \pi \times 6074 = 1.908\times10^{4}$ s $= 5.30$ hours. "
    r"Trap 1: quoting the full period gives 10.6 hours. "
    r"Trap 2: using $r_2$ rather than $a_t$ as the semi-major axis gives 12.0 hours. "
    r"Trap 3: forgetting that $a_t$ is the MEAN of the two radii and using their sum "
    r"gives a result larger by $2^{3/2}$.",
    ["Hohmann transfer", "Kepler third law", "orbital mechanics", "semi-major axis"])

# --------------------------------------------------------------- 12
add("AF11-12", "classical", "rotating frames", "MSQ",
    r"A Foucault pendulum is operated at latitude $\lambda$ in the northern "
    r"hemisphere, as sketched. The plane of swing is observed to rotate. Taking the "
    r"sidereal day as $23.9345$ h, which statement(s) is/are CORRECT?",
    f12, "Foucault pendulum: latitude on the rotating Earth and the precessing swing plane.",
    [r"The plane rotates at $\Omega\sin\lambda$, so the period of one full turn is "
     r"$23.9345/\sin\lambda$ hours",
     r"Seen from above, the plane turns CLOCKWISE in the northern hemisphere",
     r"At latitude $52^\circ$ the plane completes one turn in about $30.4$ hours",
     r"The effect vanishes at the poles and is largest at the equator"],
    [0, 1, 2],
    r"The Coriolis acceleration in the Earth frame is "
    r"$-2\boldsymbol{\Omega}\times\mathbf{v}$. For horizontal motion only the "
    r"VERTICAL component of $\boldsymbol{\Omega}$, namely $\Omega\sin\lambda$, "
    r"rotates the swing plane; the horizontal component merely produces a small "
    r"vertical force. "
    r"Option A is therefore correct: the precession rate is "
    r"$\Omega\sin\lambda$ and the period is the sidereal day divided by "
    r"$\sin\lambda$. "
    r"Option B is correct: in the northern hemisphere $\sin\lambda > 0$ and the "
    r"deflection is to the right of the motion, so viewed from above the plane turns "
    r"clockwise. "
    r"Option C is correct: at $\lambda = 52^\circ$, $\sin\lambda = 0.7880$ and "
    r"$23.9345/0.7880 = 30.4$ hours. "
    r"Option D is the trap, and it is exactly inverted. At the pole "
    r"$\sin\lambda = 1$ and the period is one sidereal day, the LARGEST possible "
    r"effect; at the equator $\sin\lambda = 0$ and the plane does not rotate at all. "
    r"Using the solar day of 24 h instead of the sidereal day gives 30.5 h, a small "
    r"but systematic error.",
    ["Coriolis force", "Foucault pendulum", "rotating frame", "latitude dependence"])

assert len(Q) == 12, len(Q)

# --------------------------------------------------------------- permute MCQs
PERMS = {5: "BDAC", 10: "CABD"}          # 1-based question number -> letter order
# only Q05 and Q10 are MCQ in this bank


def permute(q, order):
    old = q["opts"]
    idx = ["ABCD".index(c) for c in order]
    q["opts"] = [old[i] for i in idx]
    q["ans"] = idx.index(q["ans"])
    remap = {"ABCD"[i]: "ABCD"[idx.index(i)] for i in range(4)}
    q["sol"] = __import__("re").sub(r"Option ([A-D])",
                                    lambda m: "Option " + remap[m.group(1)], q["sol"])


for q in Q:
    if q["type"] == "MCQ" and q["n"] in PERMS:
        permute(q, PERMS[q["n"]])

# --------------------------------------------------------------- asserts
tally = {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
print("type tally:", tally)
assert tally == {"NAT": 6, "MSQ": 4, "MCQ": 2}, tally   # NAT-heavy by design

keys = "".join("ABCD"[q["ans"]] for q in Q if q["type"] == "MCQ")
print("MCQ keys:", keys)
assert len(set(keys)) >= 2, "key spread too narrow"
for i in range(1, len(keys)):
    assert keys[i] != keys[i - 1], "adjacent repeat in " + keys

msq_false = []
for q in Q:
    if q["type"] == "MSQ":
        wrong = tuple(i for i in range(4) if i not in q["ans"])
        msq_false.append(wrong)
print("MSQ false-option positions:", msq_false)
assert len(set(msq_false)) == len(msq_false), "MSQ false options share a position"

for q in Q:
    assert q["figSvg"].startswith("<svg") and len(q["figSvg"]) > 400, q["id"]
    assert q["figCaption"], q["id"]
    assert len(q["sol"]) > 400, (q["id"], len(q["sol"]))
    assert "PLACEHOLDER" not in json.dumps(q).upper(), q["id"]
    if q["type"] == "NAT":
        assert q["opts"] == [] and " to " in q["ans"], q["id"]
    else:
        assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, q["id"]

lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1
print("lane mix:", lanes)
assert lanes == {"solid": 6, "classical": 6}, lanes

bank = {
    "id": "pf-apex-fig-11",
    "label": "APEX FIGURES XI - Solid State & Classical Mechanics (GATE level)",
    "series": "APEX-FIG",
    "stage": "F11",
    "minted": "2026-08-27",
    "aiGenerated": True,
    "note": ("AI-authored GATE-level practice set. Every question is figure-based. "
             "Not a past paper."),
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 12,
    "partCounts": {"FIG": 12},
    "typeTally": tally,
    "questions": Q,
}

out = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
       "window.FORGE_BANKS[\"pf-apex-fig-11\"] = "
       + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
path = "/home/user/paperforge-bank-apex-fig11.js"
io.open(path, "w", encoding="utf-8").write(out)
print("wrote %s (%d bytes)" % (path, len(out.encode("utf-8"))))
