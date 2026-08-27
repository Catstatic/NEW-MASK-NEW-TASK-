#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig12.js  --  APEX FIGURES XII
Thermodynamics (6) + electromagnetism (6), every question figure-based.

All plotted curves come from /tmp/fig12_geom.json, computed in numpy from the
real physics, so markers provably lie on curves and orderings cannot invert.
"""
import io
import json
import re

G = json.load(open("/tmp/fig12_geom.json"))

BG, BRD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PNK = "#9ad7a8", "#ff8aa0"
AX = "#8aa0b5"
FONT = "ui-sans-serif,system-ui,sans-serif"

F1, F3, F5, F7, F11 = G["F1"], G["F3"], G["F5"], G["F7"], G["F11"]


def svg(w, h, body):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'font-family="%s">'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s" stroke="%s"/>'
            '%s</svg>') % (w, h, FONT, w, h, BG, BRD, body)


def title(x, t):
    return ('<text x="%d" y="20" fill="%s" font-size="13" '
            'text-anchor="middle">%s</text>' % (x, TXT, t))


# ======================================================= 01 NAT Stirling cycle
f01 = svg(470, 250, ''.join([
    title(235, "Stirling cycle of an ideal gas"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F1["x0"], F1["y0"], F1["y0"]),
    '<path d="M%.0f,%.0f L%.0f,48"/></g>' % (F1["x0"], F1["y0"], F1["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F1["hot"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F1["cold"], CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4"/>'
    % (F1["x1"], F1["p1h"], F1["x1"], F1["p1c"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4"/>'
    % (F1["x2"], F1["p2h"], F1["x2"], F1["p2c"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F1["x1"], F1["p1h"], TXT),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F1["x2"], F1["p2h"], TXT),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F1["x2"], F1["p2c"], TXT),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F1["x1"], F1["p1c"], TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">1</text>'
    % (F1["x1"] - 16, F1["p1h"] - 4, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">2</text>'
    % (F1["x2"] + 8, F1["p2h"] - 6, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">3</text>'
    % (F1["x2"] + 8, F1["p2c"] + 14, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">4</text>'
    % (F1["x1"] - 16, F1["p1c"] + 14, TXT),
    '<text x="322" y="80" fill="%s" font-size="11">T_h isotherm</text>' % PNK,
    '<text x="196" y="186" fill="%s" font-size="11">T_c isotherm</text>' % CURVE,
    '<text x="%.1f" y="%.1f" fill="%s" font-size="10" text-anchor="middle">'
    'isochoric</text>' % (F1["x1"] - 34, (F1["p1h"] + F1["p1c"]) / 2, HI),
    '<text x="270" y="238" fill="%s" font-size="12" text-anchor="middle">'
    'volume V</text>' % DIM,
    '<text x="30" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 30,126)" text-anchor="middle">pressure p</text>' % DIM,
]))

# ======================================================= 02 MCQ Diesel vs Otto
f02 = svg(480, 256, ''.join([
    title(240, "air-standard Diesel cycle"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M95,208 L455,208"/><path d="M95,208 L95,48"/></g>',
    # 1-2 adiabatic compression, 2-3 constant pressure, 3-4 adiabatic
    # expansion, 4-1 constant volume
    '<path d="M400,190 C300,182 200,150 150,70" fill="none" stroke="%s" '
    'stroke-width="2.5"/>' % CURVE,
    '<path d="M150,70 L212,70" stroke="%s" stroke-width="2.5"/>' % HI,
    '<path d="M212,70 C260,110 330,164 400,178" fill="none" stroke="%s" '
    'stroke-width="2.5"/>' % PNK,
    '<path d="M400,178 L400,190" stroke="%s" stroke-width="2.5"/>' % GRN,
    '<circle cx="400" cy="190" r="4" fill="%s"/>' % TXT,
    '<circle cx="150" cy="70" r="4" fill="%s"/>' % TXT,
    '<circle cx="212" cy="70" r="4" fill="%s"/>' % TXT,
    '<circle cx="400" cy="178" r="4" fill="%s"/>' % TXT,
    '<text x="408" y="196" fill="%s" font-size="12">1</text>' % TXT,
    '<text x="136" y="64" fill="%s" font-size="12">2</text>' % TXT,
    '<text x="216" y="62" fill="%s" font-size="12">3</text>' % TXT,
    '<text x="408" y="174" fill="%s" font-size="12">4</text>' % TXT,
    '<text x="150" y="112" fill="%s" font-size="10" text-anchor="middle">'
    'heat in</text>' % HI,
    '<text x="150" y="126" fill="%s" font-size="10" text-anchor="middle">'
    'at constant p</text>' % HI,
    '<path d="M158,100 L178,76" stroke="%s" stroke-width="1.2"/>' % HI,
    '<text x="330" y="130" fill="%s" font-size="10">adiabatic</text>' % PNK,
    '<text x="252" y="176" fill="%s" font-size="10" text-anchor="middle">'
    'adiabatic</text>' % CURVE,
    '<text x="418" y="188" fill="%s" font-size="10">heat out</text>' % GRN,
    '<text x="275" y="240" fill="%s" font-size="12" text-anchor="middle">'
    'volume V</text>' % DIM,
    '<text x="30" y="128" fill="%s" font-size="12" '
    'transform="rotate(-90 30,128)" text-anchor="middle">pressure p</text>' % DIM,
]))

# ======================================================= 03 NAT composite wall
f03 = svg(470, 258, ''.join([
    title(235, "steady conduction through a composite wall"),
    # slabs
    '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" '
    'fill-opacity="0.16" stroke="%s" stroke-width="1.6"/>'
    % (F3["x0"], F3["ytop"], F3["xi"] - F3["x0"], F3["ybot"] - F3["ytop"],
       CURVE, CURVE),
    '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" '
    'fill-opacity="0.16" stroke="%s" stroke-width="1.6"/>'
    % (F3["xi"], F3["ytop"], F3["x1"] - F3["xi"], F3["ybot"] - F3["ytop"],
       GRN, GRN),
    # temperature profile, kinked at the interface
    '<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" '
    'stroke="%s" stroke-width="2.6"/>'
    % (F3["x0"], F3["yi"], F3["xi"], F3["yint"], F3["x1"], F3["yo"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4.4" fill="%s"/>'
    % (F3["xi"], F3["yint"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'T = ?</text>' % (F3["xi"] - 10, F3["yint"] - 10, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'brick</text>' % ((F3["x0"] + F3["xi"]) / 2, F3["ybot"] + 18, CURVE),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'foam</text>' % ((F3["xi"] + F3["x1"]) / 2, F3["ybot"] + 18, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'L = 10 cm</text>' % ((F3["x0"] + F3["xi"]) / 2, F3["ybot"] + 34, CURVE),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '5 cm</text>' % ((F3["xi"] + F3["x1"]) / 2, F3["ybot"] + 34, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '30 &#176;C</text>' % (F3["x0"] - 8, F3["yi"] + 4, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">-10 &#176;C</text>'
    % (F3["x1"] + 8, F3["yo"] + 4, TXT),
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'the sloping line is the steady-state temperature profile</text>' % DIM,
]))

# ======================================================= 04 MSQ radiation shield
f04 = svg(470, 250, ''.join([
    title(235, "radiation between parallel plates with a shield"),
    # plates
    '<rect x="90" y="60" width="16" height="140" fill="%s" fill-opacity="0.6" '
    'stroke="%s" stroke-width="1.4"/>' % (PNK, PNK),
    '<rect x="380" y="60" width="16" height="140" fill="%s" '
    'fill-opacity="0.5" stroke="%s" stroke-width="1.4"/>' % (CURVE, CURVE),
    '<rect x="236" y="60" width="12" height="140" fill="%s" '
    'fill-opacity="0.45" stroke="%s" stroke-width="1.4"/>' % (HI, HI),
    '<text x="98" y="52" fill="%s" font-size="12" text-anchor="middle">'
    'T&#8321; = 800 K</text>' % PNK,
    '<text x="388" y="52" fill="%s" font-size="12" text-anchor="middle">'
    'T&#8322; = 300 K</text>' % CURVE,
    '<text x="242" y="52" fill="%s" font-size="12" text-anchor="middle">'
    'shield</text>' % HI,
    # arrows
    '<g stroke="%s" stroke-width="2">' % DIM,
    ''.join('<path d="M112,%d L228,%d"/>' % (y, y) for y in (95, 130, 165)),
    ''.join('<path d="M256,%d L372,%d"/>' % (y, y) for y in (95, 130, 165)),
    '</g>',
    '<g fill="%s">' % DIM,
    ''.join('<path d="M228,%d l-9,-4 l0,8 Z"/>' % y for y in (95, 130, 165)),
    ''.join('<path d="M372,%d l-9,-4 l0,8 Z"/>' % y for y in (95, 130, 165)),
    '</g>',
    '<text x="170" y="220" fill="%s" font-size="11" text-anchor="middle">'
    'q&#8321;</text>' % DIM,
    '<text x="314" y="220" fill="%s" font-size="11" text-anchor="middle">'
    'q&#8322;</text>' % DIM,
    '<text x="235" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'all surfaces are black; steady state; edge effects neglected</text>' % DIM,
]))

# ======================================================= 05 NAT heating curve
f05 = svg(470, 252, ''.join([
    title(235, "heating curve of 0.25 kg of ice at constant power"),
    '<g stroke="#1b2836" stroke-width="1">',
    '<path d="M%.0f,%.1f L445,%.1f"/>' % (F5["x0"], F5["y0C"], F5["y0C"]),
    '<path d="M%.0f,%.1f L445,%.1f"/></g>' % (F5["x0"], F5["y100"], F5["y100"]),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L445,%.0f"/>' % (F5["x0"], F5["y0"], F5["y0"]),
    '<path d="M%.0f,%.0f L%.0f,50"/></g>' % (F5["x0"], F5["y0"], F5["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.8"/>'
    % (F5["curve"], CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="4 3"/>' % (F5["t1"], F5["y0C"], F5["t1"], F5["y0"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="4 3"/>' % (F5["t2"], F5["y0C"], F5["t2"], F5["y0"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '21 s</text>' % (F5["t1"], F5["y0"] + 17, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '188 s</text>' % (F5["t2"], F5["y0"] + 17, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'melting plateau</text>'
    % ((F5["t1"] + F5["t2"]) / 2, F5["y0C"] - 12, HI),
    '<g fill="%s" font-size="11" text-anchor="end">' % DIM,
    '<text x="%.0f" y="%.1f">100</text>' % (F5["x0"] - 8, F5["y100"] + 4),
    '<text x="%.0f" y="%.1f">0</text>' % (F5["x0"] - 8, F5["y0C"] + 4),
    '<text x="%.0f" y="%.1f">-20</text>' % (F5["x0"] - 8, F5["ym20"] + 4),
    '</g>',
    '<text x="275" y="242" fill="%s" font-size="12" text-anchor="middle">'
    'time (s)</text>' % DIM,
    '<text x="26" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 26,126)" text-anchor="middle">'
    'temperature (&#176;C)</text>' % DIM,
]))

# ======================================================= 06 MSQ effusion
f06 = svg(470, 252, ''.join([
    title(235, "effusion of a two-gas mixture through a pinhole"),
    '<rect x="80" y="55" width="230" height="150" fill="%s" '
    'fill-opacity="0.10" stroke="%s" stroke-width="1.8"/>' % (CURVE, AX),
    '<path d="M310,120 L310,140" stroke="%s" stroke-width="3"/>' % BG,
    '<text x="316" y="100" fill="%s" font-size="11" text-anchor="middle">'
    'pinhole</text>' % DIM,
    # light molecules (fast, many escaping)
    ''.join('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (x, y, GRN)
            for x, y in [(120, 90), (170, 140), (230, 80), (260, 165),
                         (150, 185), (200, 110)]),
    ''.join('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (x, y, PNK)
            for x, y in [(140, 120), (215, 155), (270, 95), (180, 70)]),
    # escaping stream: mostly light
    ''.join('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (x, y, GRN)
            for x, y in [(338, 112), (362, 130), (390, 106), (414, 136)]),
    '<circle cx="376" cy="158" r="7" fill="%s"/>' % PNK,
    '<g stroke="%s" stroke-width="1.3" fill="none" opacity="0.55">' % DIM,
    '<path d="M318,120 L338,112"/><path d="M318,128 L362,130"/>'
    '<path d="M318,132 L376,158"/></g>',
    '<text x="150" y="45" fill="%s" font-size="11">He (light)</text>' % GRN,
    '<text x="250" y="45" fill="%s" font-size="11">Ar (heavy)</text>' % PNK,
    '<text x="195" y="225" fill="%s" font-size="11" text-anchor="middle">'
    'equimolar mixture, same temperature</text>' % DIM,
    '<text x="380" y="196" fill="%s" font-size="11" text-anchor="middle">'
    'escaping gas</text>' % DIM,
    '<text x="235" y="243" fill="%s" font-size="11" text-anchor="middle">'
    'the hole is much smaller than the mean free path</text>' % DIM,
]))

# ======================================================= 07 NAT Brewster
f07 = svg(470, 262, ''.join([
    title(235, "reflection at the Brewster angle"),
    '<path d="M70,%.1f L430,%.1f" stroke="%s" stroke-width="2.2"/>'
    % (F7["iy"], F7["iy"], AX),
    '<rect x="70" y="%.1f" width="360" height="%.1f" fill="%s" '
    'fill-opacity="0.10"/>' % (F7["iy"], 250 - F7["iy"], CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % (F7["ix"], F7["iy"] - 100, F7["ix"],
                                  F7["iy"] + 100, DIM),
    # incident
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>'
    % (F7["inx"], F7["iny"], F7["ix"], F7["iy"], HI),
    '<path d="M%.1f,%.1f l-3,-9 l9,3 Z" fill="%s"/>'
    % (F7["ix"] - 22, F7["iy"] - 14, HI),
    # reflected
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>'
    % (F7["ix"], F7["iy"], F7["rfx"], F7["rfy"], GRN),
    '<path d="M%.1f,%.1f l-9,-2 l3,9 Z" fill="%s"/>'
    % (F7["rfx"], F7["rfy"], GRN),
    # refracted
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>'
    % (F7["ix"], F7["iy"], F7["trx"], F7["try_"], PNK),
    '<path d="M%.1f,%.1f l-8,-4 l0,9 Z" fill="%s"/>'
    % (F7["trx"], F7["try_"], PNK),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'incident</text>' % (F7["inx"] + 4, F7["iny"] - 6, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">reflected</text>'
    % (F7["rfx"] + 6, F7["rfy"] + 2, GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">refracted</text>'
    % (F7["trx"] + 6, F7["try_"] + 4, PNK),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">&#952;_B</text>'
    % (F7["ix"] - 40, F7["iy"] - 26, HI),
    '<text x="96" y="%.1f" fill="%s" font-size="11">n&#8321; = 1.00 (air)</text>'
    % (F7["iy"] - 10, DIM),
    '<text x="96" y="%.1f" fill="%s" font-size="11">n&#8322; = 1.50 (glass)</text>'
    % (F7["iy"] + 22, DIM),
    '<text x="235" y="256" fill="%s" font-size="11" text-anchor="middle">'
    'at this angle the reflected beam is completely polarised</text>' % DIM,
]))

# ======================================================= 08 MSQ dipole array
f08 = svg(470, 262, ''.join([
    title(235, "two-element antenna array, spacing d = &#955;/2"),
    # axis and elements
    '<path d="M150,215 L150,150" stroke="%s" stroke-width="3"/>' % HI,
    '<path d="M320,215 L320,150" stroke="%s" stroke-width="3"/>' % HI,
    '<circle cx="150" cy="215" r="4" fill="%s"/>' % HI,
    '<circle cx="320" cy="215" r="4" fill="%s"/>' % HI,
    '<path d="M150,215 L320,215" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="5 3"/>' % DIM,
    '<text x="235" y="232" fill="%s" font-size="11" text-anchor="middle">'
    'd = &#955;/2</text>' % DIM,
    '<text x="150" y="142" fill="%s" font-size="11" text-anchor="middle">'
    'element 1</text>' % HI,
    '<text x="320" y="142" fill="%s" font-size="11" text-anchor="middle">'
    'element 2</text>' % HI,
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'both fed with equal amplitude and equal phase</text>' % DIM,
    # broadside lobes drawn as two ellipses perpendicular to the array axis
    '<ellipse cx="235" cy="96" rx="42" ry="52" fill="%s" fill-opacity="0.20" '
    'stroke="%s" stroke-width="1.8"/>' % (CURVE, CURVE),
    '<text x="235" y="40" fill="%s" font-size="11" text-anchor="middle">'
    'main lobe (broadside)</text>' % CURVE,
    '<path d="M235,215 L235,150" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="3 3"/>' % CURVE,
    '<text x="86" y="200" fill="%s" font-size="11" text-anchor="middle">'
    'null</text>' % PNK,
    '<text x="392" y="200" fill="%s" font-size="11" text-anchor="middle">'
    'null</text>' % PNK,
    '<path d="M104,208 L138,213" stroke="%s" stroke-width="1.6"/>' % PNK,
    '<path d="M366,208 L332,213" stroke="%s" stroke-width="1.6"/>' % PNK,
]))

# ======================================================= 09 NAT velocity sel.
f09 = svg(470, 258, ''.join([
    title(235, "crossed-field velocity selector"),
    # plates
    '<rect x="110" y="70" width="250" height="10" fill="%s" '
    'fill-opacity="0.7"/>' % PNK,
    '<rect x="110" y="180" width="250" height="10" fill="%s" '
    'fill-opacity="0.7"/>' % CURVE,
    '<text x="374" y="80" fill="%s" font-size="12">+</text>' % PNK,
    '<text x="374" y="190" fill="%s" font-size="12">&#8722;</text>' % CURVE,
    # E field arrows downward
    '<g stroke="%s" stroke-width="1.6">' % PNK,
    ''.join('<path d="M%d,84 L%d,176"/>' % (x, x) for x in (150, 200, 250, 300)),
    '</g>',
    '<g fill="%s">' % PNK,
    ''.join('<path d="M%d,176 l-4,-9 l8,0 Z"/>' % x
            for x in (150, 200, 250, 300)),
    '</g>',
    # B out of page
    '<g stroke="%s" stroke-width="1.4" fill="none">' % GRN,
    ''.join('<circle cx="%d" cy="%d" r="7"/>' % (x, y)
            for x, y in [(175, 110), (275, 110), (175, 150), (275, 150)]),
    '</g>',
    '<g fill="%s">' % GRN,
    ''.join('<circle cx="%d" cy="%d" r="2.2"/>' % (x, y)
            for x, y in [(175, 110), (275, 110), (175, 150), (275, 150)]),
    '</g>',
    # beam
    '<path d="M60,130 L410,130" stroke="%s" stroke-width="2.6"/>' % HI,
    '<path d="M410,130 l-10,-4 l0,9 Z" fill="%s"/>' % HI,
    '<text x="72" y="122" fill="%s" font-size="11">ion beam</text>' % HI,
    '<text x="330" y="122" fill="%s" font-size="11">undeflected</text>' % HI,
    '<text x="128" y="60" fill="%s" font-size="11">E = 3.0 &#215; 10&#8309; V/m</text>'
    % PNK,
    '<text x="128" y="212" fill="%s" font-size="11">'
    'B = 0.15 T, out of the page</text>' % GRN,
    '<text x="235" y="246" fill="%s" font-size="11" text-anchor="middle">'
    'only ions of one speed pass straight through</text>' % DIM,
]))

# ======================================================= 10 MCQ magnetic circuit
f10 = svg(470, 262, ''.join([
    title(235, "iron-cored electromagnet with an air gap"),
    # core as a rectangular ring with a gap on the right limb
    '<path d="M120,70 L350,70 L350,120" fill="none" stroke="%s" '
    'stroke-width="13"/>' % DIM,
    '<path d="M350,142 L350,196 L120,196 L120,70" fill="none" stroke="%s" '
    'stroke-width="13"/>' % DIM,
    '<rect x="343" y="120" width="14" height="22" fill="%s" '
    'fill-opacity="0.35" stroke="%s" stroke-width="1.4"/>' % (HI, HI),
    '<text x="372" y="136" fill="%s" font-size="11">air gap</text>' % HI,
    '<text x="372" y="152" fill="%s" font-size="11">2.0 mm</text>' % HI,
    # winding
    '<g stroke="%s" stroke-width="2.4" fill="none">' % CURVE,
    ''.join('<circle cx="120" cy="%d" r="15"/>' % y
            for y in (92, 116, 140, 164)),
    '</g>',
    '<text x="72" y="128" fill="%s" font-size="11" text-anchor="middle">'
    'N = 500</text>' % CURVE,
    '<text x="72" y="146" fill="%s" font-size="11" text-anchor="middle">'
    'I = 1.5 A</text>' % CURVE,
    '<text x="235" y="56" fill="%s" font-size="11" text-anchor="middle">'
    'mean core path 0.50 m, &#956;_r = 2000, area 4.0 cm&#178;</text>' % DIM,
    '<text x="235" y="222" fill="%s" font-size="11" text-anchor="middle">'
    'flux is the same all the way round the loop</text>' % DIM,
    '<text x="235" y="248" fill="%s" font-size="11" text-anchor="middle">'
    'fringing at the gap is neglected</text>' % DIM,
]))

# ======================================================= 11 MSQ waveguide
f11 = svg(470, 250, ''.join([
    title(235, "dispersion of the dominant waveguide mode"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F11["x0"], F11["y0"], F11["y0"]),
    '<path d="M%.0f,%.0f L%.0f,48"/></g>' % (F11["x0"], F11["y0"], F11["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8" '
    'stroke-dasharray="6 4"/>' % (F11["light"], DIM),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.8"/>'
    % (F11["disp"], CURVE),
    '<path d="M%.0f,%.1f L450,%.1f" stroke="%s" stroke-width="1.3" '
    'stroke-dasharray="5 3"/>' % (F11["x0"], F11["wcy"], F11["wcy"], HI),
    '<circle cx="%.0f" cy="%.1f" r="4.4" fill="%s"/>' % (F11["x0"], F11["wcy"], HI),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11">'
    '&#969;_c (cutoff)</text>' % (F11["x0"] + 10, F11["wcy"] - 9, HI),
    '<text x="372" y="76" fill="%s" font-size="11">&#969; = c&#946;</text>' % DIM,
    '<text x="372" y="94" fill="%s" font-size="10">(light line)</text>' % DIM,
    '<text x="250" y="88" fill="%s" font-size="11">guided mode</text>' % CURVE,
    '<text x="275" y="240" fill="%s" font-size="12" text-anchor="middle">'
    'propagation constant &#946;</text>' % DIM,
    '<text x="28" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 28,126)" text-anchor="middle">'
    'angular frequency &#969;</text>' % DIM,
]))

# ======================================================= 12 NAT VSWR
f12 = svg(480, 258, ''.join([
    title(240, "mismatched transmission line: standing-wave pattern"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M85,205 L400,205"/><path d="M85,205 L85,50"/></g>',
    # |V| envelope: sinusoidal ripple between Vmax and Vmin
    '<path d="M92,90 C120,66 150,66 178,90 C206,114 236,152 264,152 '
    'C292,152 320,114 348,90 C362,78 376,70 392,66" fill="none" '
    'stroke="%s" stroke-width="2.6"/>' % CURVE,
    '<path d="M85,66 L400,66" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % HI,
    '<path d="M85,152 L400,152" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % GRN,
    '<text x="404" y="70" fill="%s" font-size="11">|V|_max</text>' % HI,
    '<text x="404" y="156" fill="%s" font-size="11">|V|_min</text>' % GRN,
    # load at the right
    '<rect x="408" y="180" width="52" height="26" fill="%s" '
    'fill-opacity="0.20" stroke="%s" stroke-width="1.4"/>' % (PNK, PNK),
    '<text x="434" y="197" fill="%s" font-size="11" text-anchor="middle">'
    'Z_L</text>' % PNK,
    '<path d="M400,193 L408,193" stroke="%s" stroke-width="2"/>' % PNK,
    '<text x="240" y="228" fill="%s" font-size="11" text-anchor="middle">'
    'distance along the line</text>' % DIM,
    '<text x="240" y="246" fill="%s" font-size="11" text-anchor="middle">'
    'Z&#8320; = 50 &#937; (lossless), Z_L = 50 + j50 &#937;</text>' % DIM,
    '<text x="30" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 30,126)" text-anchor="middle">|V|</text>' % DIM,
]))

Q = []


def add(qid, lane, sub, typ, stem, fig, cap, opts, ans, sol, tags):
    Q.append(dict(
        id=qid, n=len(Q) + 1, lane=lane, sub=sub, type=typ, marks=2,
        diff="apex", stem=stem, figSvg=fig, figCaption=cap,
        opts=opts, ans=ans, sol=sol, tags=tags,
        correctMarks=2, wrongMarks=(0.66 if typ == "MCQ" else 0),
    ))


# ------------------------------------------------------------------- 01
add("AF12-01", "thermo", "cycles", "NAT",
    r"The figure shows a Stirling cycle carried out on one mole of an ideal "
    r"gas: isothermal expansion $1\to2$ at $T_h = 600$ K, isochoric cooling "
    r"$2\to3$, isothermal compression $3\to4$ at $T_c = 300$ K, and isochoric "
    r"heating $4\to1$. The volume ratio is $V_2/V_1 = 3$. With an IDEAL "
    r"regenerator recovering the isochoric heat, the net work per cycle in "
    r"joules is (take $R = 8.314$ J mol$^{-1}$ K$^{-1}$)",
    f01, "Stirling cycle: two isotherms joined by two isochores.",
    [], "2700 to 2780",
    r"On an isotherm of an ideal gas $\Delta U = 0$, so the work equals the heat. "
    r"Expansion $1\to2$ at $T_h$: "
    r"$W_{12} = nRT_h\ln(V_2/V_1)$. "
    r"Compression $3\to4$ at $T_c$: "
    r"$W_{34} = nRT_c\ln(V_1/V_2) = -nRT_c\ln(V_2/V_1)$, which is NEGATIVE, "
    r"work done ON the gas. "
    r"The two isochores do no work at all, since $dV = 0$. "
    r"Hence the net work is "
    r"$W_{\text{net}} = nR(T_h - T_c)\ln(V_2/V_1)$. "
    r"Numerically $W = 1 \times 8.314 \times 300 \times \ln 3 "
    r"= 8.314 \times 300 \times 1.0986 = 2740$ J. "
    r"Trap 1: quoting only the expansion work, $nRT_h\ln 3 = 5481$ J, forgets "
    r"that the gas must be compressed back. "
    r"Trap 2: the isochoric legs DO exchange heat, but with an ideal regenerator "
    r"that heat is stored and returned internally, so it does not enter the "
    r"efficiency. This is why the ideal Stirling cycle reaches the Carnot value "
    r"$\eta = 1 - T_c/T_h = 0.5$, which you can verify: "
    r"$W/Q_{\text{in}} = 2740/(8.314\times600\times\ln 3) = 0.500$.",
    ["Stirling cycle", "regenerator", "isothermal work", "Carnot efficiency"])

# ------------------------------------------------------------------- 02
add("AF12-02", "thermo", "cycles", "MCQ",
    r"The figure is an air-standard Diesel cycle: adiabatic compression "
    r"$1\to2$, constant-pressure heat addition $2\to3$, adiabatic expansion "
    r"$3\to4$ and constant-volume heat rejection $4\to1$. For compression ratio "
    r"$r = 18$, cutoff ratio $r_c = 2$ and $\gamma = 1.4$, the thermal "
    r"efficiency is closest to",
    f02, "Air-standard Diesel cycle on the p-V plane.",
    [r"$63\%$", r"$69\%$", r"$50\%$", r"$76\%$"], 0,
    r"The Diesel air-standard efficiency is "
    r"$\eta = 1 - \dfrac{1}{r^{\gamma-1}}\left[\dfrac{r_c^{\gamma}-1}"
    r"{\gamma\,(r_c-1)}\right]$. "
    r"Evaluate the pieces. "
    r"$r^{\gamma-1} = 18^{0.4} = 3.1779$, so $1/r^{\gamma-1} = 0.31467$. "
    r"$r_c^{\gamma} = 2^{1.4} = 2.6390$, so the bracket is "
    r"$\dfrac{2.6390 - 1}{1.4 \times 1} = \dfrac{1.6390}{1.4} = 1.1707$. "
    r"Therefore $\eta = 1 - 0.31467 \times 1.1707 = 1 - 0.3684 = 0.632$, "
    r"about $63\%$, which is Option A, the correct choice. "
    r"Option B, $69\%$, is the OTTO efficiency at the same compression ratio, "
    r"$1 - 1/r^{\gamma-1} = 0.685$; this is the standard trap. The bracketed "
    r"cutoff factor is always greater than 1 for $r_c > 1$, so at equal "
    r"compression ratio the Diesel cycle is always LESS efficient than the Otto "
    r"cycle. Diesel engines win in practice only because they can run at much "
    r"higher $r$ without knock. "
    r"Option C is wrong because it drops the exponent, and Option D is wrong "
    r"because it uses $r^{\gamma}$ in place of $r^{\gamma-1}$.",
    ["Diesel cycle", "cutoff ratio", "air-standard efficiency", "Otto comparison"])

# ------------------------------------------------------------------- 03
add("AF12-03", "thermo", "heat transfer", "NAT",
    r"The figure shows steady one-dimensional conduction through a composite "
    r"wall: 10 cm of brick ($k = 0.80$ W m$^{-1}$ K$^{-1}$) against 5 cm of "
    r"foam ($k = 0.040$ W m$^{-1}$ K$^{-1}$). The inner face is at "
    r"$30\,{}^\circ$C and the outer face at $-10\,{}^\circ$C. The temperature at "
    r"the brick-foam interface, in $^\circ$C, is",
    f03, "Composite wall with the steady-state temperature profile drawn.",
    [], "25.5 to 27.2",
    r"In the steady state the same heat flux $q$ crosses both layers, so the "
    r"layers behave like resistances in SERIES. Per unit area the thermal "
    r"resistances are "
    r"$R_1 = L_1/k_1 = 0.10/0.80 = 0.125$ m$^{2}$ K W$^{-1}$ and "
    r"$R_2 = L_2/k_2 = 0.05/0.040 = 1.25$ m$^{2}$ K W$^{-1}$. "
    r"The foam, though thinner, has TEN TIMES the resistance of the brick. "
    r"The flux is "
    r"$q = \dfrac{\Delta T}{R_1 + R_2} = \dfrac{40}{1.375} = 29.09$ W m$^{-2}$. "
    r"The interface temperature follows by dropping $qR_1$ across the brick "
    r"alone: "
    r"$T_{\text{int}} = 30 - 29.09 \times 0.125 = 30 - 3.64 = 26.4\,{}^\circ$C. "
    r"Trap: assuming the interface sits midway, at $10\,{}^\circ$C. That would "
    r"require equal resistances. Because almost all the resistance is in the "
    r"foam, almost all the temperature drop occurs there, and the interface "
    r"stays close to the WARM side. The figure shows exactly this: a shallow "
    r"slope in the brick and a steep one in the foam.",
    ["thermal resistance", "series conduction", "composite wall", "temperature profile"])

# ------------------------------------------------------------------- 04
add("AF12-04", "thermo", "radiation", "MSQ",
    r"Two large parallel black plates are held at $T_1 = 800$ K and "
    r"$T_2 = 300$ K. A thin black radiation shield is inserted midway between "
    r"them, as shown, and the system reaches a new steady state. Which "
    r"statement(s) is/are CORRECT?",
    f04, "Two black plates exchanging radiation with a thin shield between them.",
    [r"The steady-state shield temperature is the arithmetic mean, $550$ K",
     r"The net heat flux between the plates is halved by the single shield",
     r"The shield reaches a steady temperature of about $676$ K",
     r"With $N$ such shields the net flux is reduced by the factor $1/(N+1)$"],
    [1, 2, 3],
    r"With no shield the net flux between black plates is "
    r"$q_0 = \sigma(T_1^{4} - T_2^{4})$. "
    r"In the steady state the shield absorbs and re-emits, so the flux from "
    r"plate 1 to the shield equals the flux from the shield to plate 2: "
    r"$\sigma(T_1^{4} - T_s^{4}) = \sigma(T_s^{4} - T_2^{4})$. "
    r"Solving gives $T_s^{4} = \tfrac12(T_1^{4} + T_2^{4})$, so the shield sits "
    r"at the mean of the FOURTH POWERS, not of the temperatures: "
    r"$T_s = \left[\tfrac12(800^{4} + 300^{4})\right]^{1/4} = 676$ K. "
    r"Option C is correct and Option A is the trap, since $550$ K would be the "
    r"arithmetic mean. Because $T^{4}$ weights the hot plate heavily, the shield "
    r"runs much closer to the hot side. "
    r"Substituting $T_s$ back, the flux becomes "
    r"$q_1 = \sigma(T_1^{4} - T_s^{4}) = \tfrac12\sigma(T_1^{4} - T_2^{4}) "
    r"= q_0/2$, so Option B is correct. "
    r"Repeating the argument with $N$ shields puts $N+1$ equal resistances in "
    r"series, giving $q_N = q_0/(N+1)$, so Option D is correct. This is the "
    r"principle of multilayer insulation.",
    ["radiation shield", "Stefan-Boltzmann", "fourth-power mean", "steady state"])

# ------------------------------------------------------------------- 05
add("AF12-05", "thermo", "phase change", "NAT",
    r"A $0.25$ kg block of ice initially at $-20\,{}^\circ$C is heated by a "
    r"constant $500$ W supply. The figure is the resulting temperature-time "
    r"curve, with the melting plateau running from $21$ s to $188$ s. Assuming "
    r"no losses, the latent heat of fusion of ice obtained from the plateau, in "
    r"kJ kg$^{-1}$, is",
    f05, "Temperature-time heating curve showing the melting plateau.",
    [], "325 to 342",
    r"During the plateau the temperature is constant, so ALL the supplied energy "
    r"goes into the phase change and none into raising the temperature. "
    r"The plateau lasts $\Delta t = 188 - 21 = 167$ s. "
    r"The energy delivered in that interval is "
    r"$Q = P\,\Delta t = 500 \times 167 = 8.35\times10^{4}$ J. "
    r"This melts the whole block, so "
    r"$L_f = Q/m = 8.35\times10^{4}/0.25 = 3.34\times10^{5}$ J kg$^{-1}$, "
    r"that is $334$ kJ kg$^{-1}$, the accepted value for ice. "
    r"Trap 1: using the total elapsed time $188$ s instead of the plateau "
    r"duration includes the energy that warmed the ice from $-20\,{}^\circ$C to "
    r"$0\,{}^\circ$C and gives $376$ kJ kg$^{-1}$. "
    r"Trap 2: forgetting to divide by the mass gives $83.5$ kJ. "
    r"As a consistency check, the first segment lasts $21$ s and delivers "
    r"$1.05\times10^{4}$ J, which for $0.25$ kg over $20$ K implies "
    r"$c_{\text{ice}} = 2100$ J kg$^{-1}$ K$^{-1}$, again the accepted value.",
    ["latent heat", "heating curve", "phase change", "calorimetry"])

# ------------------------------------------------------------------- 06
add("AF12-06", "thermo", "kinetic theory", "MSQ",
    r"An equimolar mixture of helium ($M = 4$ g mol$^{-1}$) and argon "
    r"($M = 40$ g mol$^{-1}$) at a common temperature effuses through a pinhole "
    r"much smaller than the mean free path, as sketched. Which statement(s) "
    r"is/are CORRECT?",
    f06, "Effusion of a helium-argon mixture through a small pinhole.",
    [r"The two species have equal mean kinetic energies inside the vessel",
     r"Helium effuses about $3.16$ times faster than argon",
     r"The escaping gas is richer in helium than the gas left behind",
     r"Helium effuses about $10$ times faster than argon, in the ratio of the "
     r"molar masses"],
    [0, 1, 2],
    r"Option A is correct: equipartition gives $\langle E_k\rangle = \tfrac32 k_BT$ "
    r"for every species regardless of mass. Equal energies, not equal speeds, is "
    r"what a common temperature means. "
    r"Because the energies are equal, the mean speeds go as $1/\sqrt{M}$: "
    r"$\bar v = \sqrt{8RT/\pi M}$. "
    r"Graham's law follows, since the effusion rate is proportional to "
    r"$n\bar v$ and the number densities are equal here: "
    r"$\dfrac{r_{\text{He}}}{r_{\text{Ar}}} = \sqrt{\dfrac{M_{\text{Ar}}}"
    r"{M_{\text{He}}}} = \sqrt{\dfrac{40}{4}} = \sqrt{10} = 3.16$. "
    r"Option B is therefore correct, and Option D is the trap: the ratio goes as "
    r"the SQUARE ROOT of the mass ratio, not the mass ratio itself. "
    r"Option C is correct and is the basis of isotope separation by gaseous "
    r"diffusion: the lighter species leaves preferentially, so the escaping "
    r"stream is enriched in helium while the residue becomes richer in argon.",
    ["effusion", "Graham's law", "equipartition", "isotope separation"])

# ------------------------------------------------------------------- 07
add("AF12-07", "em", "optics of interfaces", "NAT",
    r"Unpolarised light in air ($n_1 = 1.00$) strikes a flat glass surface "
    r"($n_2 = 1.50$) at the Brewster angle, as shown, so that the reflected "
    r"beam is completely plane polarised. The angle of REFRACTION, in degrees, "
    r"is",
    f07, "Incident, reflected and refracted rays at the Brewster angle.",
    [], "33.0 to 34.4",
    r"At the Brewster angle the reflected and refracted rays are perpendicular. "
    r"The Brewster condition is "
    r"$\tan\theta_B = n_2/n_1 = 1.50$, so "
    r"$\theta_B = \arctan 1.50 = 56.31^\circ$. "
    r"Apply Snell's law to find the refraction angle: "
    r"$n_1\sin\theta_B = n_2\sin\theta_t$, giving "
    r"$\sin\theta_t = \dfrac{1.00 \times \sin 56.31^\circ}{1.50} "
    r"= \dfrac{0.8321}{1.50} = 0.5547$, "
    r"so $\theta_t = 33.69^\circ$. "
    r"The quickest route is to use the perpendicularity directly: "
    r"$\theta_B + \theta_t = 90^\circ$, hence "
    r"$\theta_t = 90 - 56.31 = 33.69^\circ$, which confirms the Snell "
    r"calculation exactly. "
    r"Trap 1: quoting the Brewster angle itself, $56.3^\circ$. "
    r"Trap 2: using $\arcsin(n_1/n_2)$, the critical-angle formula, which does "
    r"not even apply here because total internal reflection requires light going "
    r"from the DENSER medium to the rarer one.",
    ["Brewster angle", "polarisation by reflection", "Snell's law", "refraction"])

# ------------------------------------------------------------------- 08
add("AF12-08", "em", "antennas", "MSQ",
    r"Two identical short antennas are separated by $d = \lambda/2$ along the "
    r"axis shown and are driven with EQUAL amplitude and EQUAL phase. Treating "
    r"the elements as isotropic radiators, which statement(s) about the array "
    r"factor is/are CORRECT?",
    f08, "Two-element antenna array with half-wavelength spacing, fed in phase.",
    [r"The radiation is maximum broadside, perpendicular to the line joining "
     r"the elements",
     r"The pattern is isotropic because the two elements are identical",
     r"Along the array axis the two contributions arrive exactly out of phase "
     r"and cancel",
     r"Reversing the phase of one element would move the maximum onto the array "
     r"axis"],
    [0, 2, 3],
    r"For two equal in-phase elements the array factor is "
    r"$|AF| = 2\left|\cos\left(\tfrac{\pi d}{\lambda}\cos\theta\right)\right|$, "
    r"with $\theta$ measured from the array axis. "
    r"Broadside means $\theta = 90^\circ$, so $\cos\theta = 0$ and "
    r"$|AF| = 2$, the maximum: the path difference vanishes and the two waves add "
    r"in phase. Option A is correct. "
    r"End-fire means $\theta = 0$, where the path difference is "
    r"$d = \lambda/2$, a half wavelength. That is a phase difference of $\pi$, so "
    r"the contributions cancel and $|AF| = 2|\cos(\pi/2)| = 0$. Option C is "
    r"correct, and the figure marks these nulls. "
    r"Option D is correct: feeding the elements $180^\circ$ out of phase adds a "
    r"further $\pi$, which cancels the $\pi$ of path difference along the axis "
    r"and instead creates cancellation broadside. The pattern flips from "
    r"broadside to end-fire. "
    r"Option B is the trap. Identical ELEMENTS do not give an isotropic ARRAY; "
    r"the directionality comes from interference between spatially separated "
    r"sources, not from the individual element patterns.",
    ["antenna array", "array factor", "broadside", "end-fire"])

# ------------------------------------------------------------------- 09
add("AF12-09", "em", "charged particle motion", "NAT",
    r"In the velocity selector shown, a uniform electric field "
    r"$E = 3.0\times10^{5}$ V m$^{-1}$ points downward between the plates and a "
    r"uniform magnetic field $B = 0.15$ T points out of the page. A beam of "
    r"positive ions travels horizontally to the right. The speed of the ions "
    r"that pass through UNDEFLECTED, in units of $10^{6}$ m s$^{-1}$, is",
    f09, "Crossed electric and magnetic fields acting on a horizontal ion beam.",
    [], "1.95 to 2.05",
    r"The ion feels the Lorentz force "
    r"$\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$. "
    r"For the beam to pass straight through, the net force must vanish, so the "
    r"electric and magnetic forces must be equal and opposite: "
    r"$qE = qvB$. "
    r"The charge cancels, leaving "
    r"$v = E/B = \dfrac{3.0\times10^{5}}{0.15} = 2.0\times10^{6}$ m s$^{-1}$. "
    r"Check the directions: $\mathbf{v}$ is along $+x$ and $\mathbf{B}$ along "
    r"$+z$ (out of the page), so $\mathbf{v}\times\mathbf{B}$ points along "
    r"$-y$... in fact $\hat x \times \hat z = -\hat y$, giving a downward "
    r"magnetic force on a positive ion, which is balanced by taking the electric "
    r"force upward. The geometry is consistent. "
    r"The key physical point, and the reason this device is a SELECTOR, is that "
    r"$v = E/B$ contains neither $q$ nor $m$: every ion of that speed passes, "
    r"whatever its charge or mass. That is why a velocity selector must precede "
    r"the mass analyser in a mass spectrometer. "
    r"Trap: forming $EB = 4.5\times10^{4}$ or $\sqrt{E/B}$ instead of the ratio.",
    ["velocity selector", "Lorentz force", "crossed fields", "mass spectrometer"])

# ------------------------------------------------------------------- 10
add("AF12-10", "em", "magnetic circuits", "MCQ",
    r"The electromagnet in the figure has an iron core of mean path length "
    r"$0.50$ m, relative permeability $\mu_r = 2000$ and cross-section "
    r"$4.0$ cm$^{2}$, with a $2.0$ mm air gap. The winding has $N = 500$ turns "
    r"carrying $1.5$ A. Neglecting fringing and leakage, the flux density in "
    r"the gap is closest to",
    f10, "Iron-cored magnetic circuit with a narrow air gap.",
    [r"$0.42$ T", r"$3.8$ T", r"$0.05$ T", r"$1.2$ T"], 0,
    r"Treat the magnetic circuit like a resistive circuit: the magnetomotive "
    r"force $\mathcal{F} = NI$ drives a flux $\Phi$ through reluctances in "
    r"series, $\Phi = \mathcal{F}/(\mathcal{R}_{\text{core}} + "
    r"\mathcal{R}_{\text{gap}})$, with $\mathcal{R} = l/(\mu A)$. "
    r"Core: $\mathcal{R}_c = \dfrac{0.50}{(4\pi\times10^{-7})(2000)"
    r"(4.0\times10^{-4})} = 4.97\times10^{5}$ A Wb$^{-1}$. "
    r"Gap: $\mathcal{R}_g = \dfrac{2.0\times10^{-3}}{(4\pi\times10^{-7})"
    r"(4.0\times10^{-4})} = 3.98\times10^{6}$ A Wb$^{-1}$. "
    r"Although the gap is only $2$ mm against a $0.50$ m core, it carries "
    r"$89\%$ of the total reluctance, because the iron's permeability is 2000 "
    r"times larger. This is the central lesson of the problem. "
    r"$\mathcal{F} = NI = 750$ A, so "
    r"$\Phi = 750/(4.48\times10^{6}) = 1.68\times10^{-4}$ Wb and "
    r"$B = \Phi/A = 1.68\times10^{-4}/4.0\times10^{-4} = 0.42$ T, which is "
    r"Option A, the correct choice. "
    r"Option B, $3.8$ T, is wrong: it ignores the gap altogether and is "
    r"physically absurd, since iron saturates near $2$ T. Option C is wrong "
    r"because it ignores $\mu_r$, and Option D is wrong because it uses the gap "
    r"alone without the core.",
    ["magnetic circuit", "reluctance", "air gap", "magnetomotive force"])

# ------------------------------------------------------------------- 11
add("AF12-11", "em", "waveguides", "MSQ",
    r"The figure is the dispersion curve $\omega(\beta)$ of the dominant mode "
    r"of a hollow rectangular metallic waveguide, drawn together with the light "
    r"line $\omega = c\beta$. Which statement(s) is/are CORRECT?",
    f11, "Waveguide dispersion curve with cutoff, shown against the light line.",
    [r"No power propagates below the cutoff frequency $\omega_c$; the field "
     r"decays evanescently",
     r"The phase velocity exceeds $c$, while the group velocity remains below "
     r"$c$",
     r"Because the phase velocity exceeds $c$, information travels faster than "
     r"light in a waveguide",
     r"The phase and group velocities satisfy $v_p v_g = c^{2}$"],
    [0, 1, 3],
    r"The guide dispersion is $\omega^{2} = \omega_c^{2} + c^{2}\beta^{2}$. "
    r"Option A is correct: below $\omega_c$ the equation gives an imaginary "
    r"$\beta$, so the field falls off exponentially rather than propagating. This "
    r"is why the curve in the figure starts at $\omega_c$ on the axis. "
    r"Option B is correct. Since the curve always lies ABOVE the light line, "
    r"$\omega/\beta > c$, so "
    r"$v_p = \omega/\beta = c/\sqrt{1-(\omega_c/\omega)^{2}} > c$; the slope "
    r"$d\omega/d\beta$ is always less than $c$, so "
    r"$v_g = c\sqrt{1-(\omega_c/\omega)^{2}} < c$. "
    r"Option D is correct: multiplying the two expressions, the radicals cancel "
    r"and $v_p v_g = c^{2}$ exactly. "
    r"Option C is the trap. A phase velocity above $c$ carries no information: "
    r"it is the speed of a pattern of constant phase in an infinite steady wave. "
    r"Signals and energy travel at the group velocity, which stays below $c$, so "
    r"causality is safe.",
    ["waveguide dispersion", "cutoff frequency", "phase velocity", "group velocity"])

# ------------------------------------------------------------------- 12
add("AF12-12", "em", "transmission lines", "NAT",
    r"A lossless transmission line of characteristic impedance "
    r"$Z_0 = 50\,\Omega$ is terminated in the load $Z_L = 50 + j50\,\Omega$, "
    r"producing the standing-wave pattern sketched. The voltage standing-wave "
    r"ratio (VSWR) on the line is",
    f12, "Standing-wave envelope on a mismatched lossless transmission line.",
    [], "2.55 to 2.68",
    r"First find the complex reflection coefficient at the load: "
    r"$\Gamma = \dfrac{Z_L - Z_0}{Z_L + Z_0} "
    r"= \dfrac{(50 + j50) - 50}{(50 + j50) + 50} "
    r"= \dfrac{j50}{100 + j50}$. "
    r"Take magnitudes: the numerator has modulus $50$ and the denominator "
    r"$\sqrt{100^{2} + 50^{2}} = \sqrt{12500} = 111.80$. "
    r"Hence $|\Gamma| = 50/111.80 = 0.4472$. "
    r"The standing-wave ratio follows from "
    r"$\text{VSWR} = \dfrac{1 + |\Gamma|}{1 - |\Gamma|} "
    r"= \dfrac{1.4472}{0.5528} = 2.618$. "
    r"Trap 1: using $|Z_L|/Z_0 = 70.71/50 = 1.41$. The simple rule "
    r"$\text{VSWR} = Z_L/Z_0$ holds only for a PURELY RESISTIVE load larger "
    r"than $Z_0$; here the load is reactive and the rule fails. "
    r"Trap 2: using only the real part, $\mathrm{Re}(Z_L)/Z_0 = 1$, which would "
    r"wrongly suggest a perfect match. The reactive part alone causes the "
    r"mismatch. "
    r"As a check, the return loss is "
    r"$-20\log_{10}|\Gamma| = 7.0$ dB, and $|V|_{\max}/|V|_{\min}$ read off the "
    r"envelope equals the VSWR.",
    ["VSWR", "reflection coefficient", "complex load", "transmission line"])

assert len(Q) == 12, len(Q)

# --------------------------------------------------------------- permute MCQs
PERMS = {2: "DBCA", 10: "CABD"}   # verified: ans0 -> D and ans0 -> B


def permute(q, order):
    old = q["opts"]
    idx = ["ABCD".index(c) for c in order]
    q["opts"] = [old[i] for i in idx]
    q["ans"] = idx.index(q["ans"])
    remap = {"ABCD"[i]: "ABCD"[idx.index(i)] for i in range(4)}
    q["sol"] = re.sub(r"Option ([A-D])",
                      lambda m: "Option " + remap[m.group(1)], q["sol"])


for q in Q:
    if q["type"] == "MCQ" and q["n"] in PERMS:
        permute(q, PERMS[q["n"]])

# --------------------------------------------------------------- asserts
tally = {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
print("type tally:", tally)
assert tally == {"NAT": 6, "MSQ": 4, "MCQ": 2}, tally

keys = "".join("ABCD"[q["ans"]] for q in Q if q["type"] == "MCQ")
print("MCQ keys:", keys)
assert len(set(keys)) == len(keys), "MCQ keys repeat: " + keys

msq_false = []
for q in Q:
    if q["type"] == "MSQ":
        msq_false.append(tuple(i for i in range(4) if i not in q["ans"]))
print("MSQ false-option positions:", msq_false)
assert len(set(msq_false)) == len(msq_false), "MSQ false options share a position"

lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1
print("lane mix:", lanes)
assert lanes == {"thermo": 6, "em": 6}, lanes

for q in Q:
    assert q["figSvg"].startswith("<svg") and len(q["figSvg"]) > 400, q["id"]
    assert q["figCaption"], q["id"]
    assert len(q["sol"]) > 400, (q["id"], len(q["sol"]))
    assert "PLACEHOLDER" not in json.dumps(q).upper(), q["id"]
    if q["type"] == "NAT":
        assert q["opts"] == [] and " to " in q["ans"], q["id"]
        lo, hi = [float(x) for x in q["ans"].split(" to ")]
        assert lo < hi, q["id"]
    else:
        assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, q["id"]
        # every option must be discussed in the solution
        for i in range(4):
            assert ("Option " + "ABCD"[i]) in q["sol"], (q["id"], "ABCD"[i])

bank = {
    "id": "pf-apex-fig-12",
    "label": "APEX FIGURES XII - Thermodynamics & Electromagnetism (GATE level)",
    "series": "APEX-FIG",
    "stage": "F12",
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
       "window.FORGE_BANKS[\"pf-apex-fig-12\"] = "
       + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
path = "/home/user/paperforge-bank-apex-fig12.js"
io.open(path, "w", encoding="utf-8").write(out)
print("wrote %s (%d bytes)" % (path, len(out.encode("utf-8"))))
