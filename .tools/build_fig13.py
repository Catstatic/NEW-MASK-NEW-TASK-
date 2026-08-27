#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig13.js  --  APEX FIGURES XIII
Quantum mechanics (6) + electronics (6), every question figure-based.

Curves in F1/F3/F4/F6/F7/F8/F9/F10 are computed in numpy (finite-difference
eigenstates, exact transmission coefficient, real Bode response) and cached in
/tmp/fig13_geom.json, so drawn features match the physics by construction.
"""
import io
import json
import re

G = json.load(open("/tmp/fig13_geom.json"))

BG, BRD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PNK = "#9ad7a8", "#ff8aa0"
AX = "#8aa0b5"
FONT = "ui-sans-serif,system-ui,sans-serif"

F1, F3, F4, F6 = G["F1"], G["F3"], G["F4"], G["F6"]
F7, F8, F9, F10 = G["F7"], G["F8"], G["F9"], G["F10"]


def svg(w, h, body):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'font-family="%s">'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s" stroke="%s"/>'
            '%s</svg>') % (w, h, FONT, w, h, BG, BRD, body)


def title(x, t):
    return ('<text x="%d" y="20" fill="%s" font-size="13" '
            'text-anchor="middle">%s</text>' % (x, TXT, t))


# ================================================ 01 NAT double-well doublet
f01 = svg(470, 252, ''.join([
    title(235, "lowest doublet of a symmetric double well"),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F1["pot"], AX),
    '<path d="M%.0f,%.1f L%.0f,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>'
    % (F1["x0"], F1["yE0"], F1["x1"], F1["yE0"], DIM),
    '<path d="M%.0f,%.1f L%.0f,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>'
    % (F1["x0"], F1["yE1"], F1["x1"], F1["yE1"], DIM),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F1["psi0"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F1["psi1"], PNK),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'E&#8320;</text>' % (F1["x0"] - 6, F1["yE0"] + 4, DIM),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'E&#8321;</text>' % (F1["x0"] - 6, F1["yE1"] + 4, DIM),
    '<text x="120" y="150" fill="%s" font-size="11">symmetric (no node)</text>'
    % CURVE,
    '<text x="120" y="86" fill="%s" font-size="11">antisymmetric (one node)'
    '</text>' % PNK,
    '<text x="%.1f" y="212" fill="%s" font-size="11" text-anchor="middle">'
    'barrier</text>' % ((F1["xb0"] + F1["xb1"]) / 2, DIM),
    '<text x="235" y="236" fill="%s" font-size="11" text-anchor="middle">'
    'the two levels are split by &#916;E = 1.2 meV</text>' % DIM,
]))

# ============================================ 02 MCQ sequential Stern-Gerlach
f02 = svg(490, 250, ''.join([
    title(245, "three Stern-Gerlach analysers in series"),
    '<path d="M40,130 L96,130" stroke="%s" stroke-width="2.4"/>' % HI,
    '<text x="40" y="118" fill="%s" font-size="11">unpolarised</text>' % HI,
    # box 1: z
    '<rect x="96" y="96" width="70" height="68" fill="%s" fill-opacity="0.14" '
    'stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="131" y="126" fill="%s" font-size="12" text-anchor="middle">'
    'SG</text>' % CURVE,
    '<text x="131" y="144" fill="%s" font-size="12" text-anchor="middle">'
    'z</text>' % CURVE,
    '<path d="M166,112 L214,112" stroke="%s" stroke-width="2.4"/>' % GRN,
    '<text x="190" y="104" fill="%s" font-size="11" text-anchor="middle">'
    '+z</text>' % GRN,
    '<path d="M166,150 L200,150" stroke="%s" stroke-width="1.6" '
    'stroke-dasharray="4 3"/>' % PNK,
    '<text x="204" y="150" fill="%s" font-size="10" text-anchor="start">'
    'blocked</text>' % PNK,
    # box 2: n at 60 deg
    '<rect x="214" y="78" width="70" height="68" fill="%s" fill-opacity="0.14" '
    'stroke="%s" stroke-width="1.6"/>' % (HI, HI),
    '<text x="249" y="108" fill="%s" font-size="12" text-anchor="middle">'
    'SG</text>' % HI,
    '<text x="249" y="126" fill="%s" font-size="12" text-anchor="middle">'
    'n&#770;</text>' % HI,
    '<path d="M284,94 L332,94" stroke="%s" stroke-width="2.4"/>' % GRN,
    '<text x="308" y="86" fill="%s" font-size="11" text-anchor="middle">'
    '+n&#770;</text>' % GRN,
    '<path d="M284,132 L314,132" stroke="%s" stroke-width="1.6" '
    'stroke-dasharray="4 3"/>' % PNK,
    # box 3: z again
    '<rect x="332" y="60" width="70" height="68" fill="%s" fill-opacity="0.14" '
    'stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="367" y="90" fill="%s" font-size="12" text-anchor="middle">'
    'SG</text>' % CURVE,
    '<text x="367" y="108" fill="%s" font-size="12" text-anchor="middle">'
    'z</text>' % CURVE,
    '<path d="M402,76 L452,76" stroke="%s" stroke-width="2.4"/>' % GRN,
    '<text x="440" y="68" fill="%s" font-size="11" text-anchor="middle">'
    '+z ?</text>' % GRN,
    '<text x="245" y="192" fill="%s" font-size="11" text-anchor="middle">'
    'n&#770; lies at 60&#176; to the z axis</text>' % DIM,
    '<text x="245" y="214" fill="%s" font-size="11" text-anchor="middle">'
    'only the upper (+) beam is passed on at each stage</text>' % DIM,
    '<text x="245" y="234" fill="%s" font-size="11" text-anchor="middle">'
    'spin-1/2 particles throughout</text>' % DIM,
]))

# ============================================ 03 MSQ hydrogen radial density
f03 = svg(470, 250, ''.join([
    title(235, "radial probability density of hydrogen"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F3["x0"], F3["y0"], F3["y0"]),
    '<path d="M%.0f,%.0f L%.0f,%.0f"/></g>'
    % (F3["x0"], F3["y0"], F3["x0"], F3["ytop"] - 4),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F3["p1s"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F3["p2s"], GRN),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F3["p2p"], PNK),
    '<path d="M%.1f,%.0f L%.1f,%.0f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="4 3"/>' % (F3["x1s"], F3["y0"], F3["x1s"],
                                  F3["ytop"] + 6, CURVE),
    '<path d="M%.1f,%.0f L%.1f,%.0f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="4 3"/>' % (F3["x2p"], F3["y0"], F3["x2p"], 96.0, PNK),
    '<text x="%.1f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'r = a&#8320;</text>' % (F3["x1s"] + 4, F3["y0"] + 16, CURVE),
    '<text x="%.1f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'r = 4a&#8320;</text>' % (F3["x2p"], F3["y0"] + 16, PNK),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    '1s</text>' % (F3["l1sx"] + 16, F3["l1sy"] + 12, CURVE),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    '2s</text>' % (F3["l2sx"] + 14, F3["l2sy"], GRN),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    '2p</text>' % (F3["l2px"] - 4, F3["l2py"], PNK),
    '<text x="275" y="238" fill="%s" font-size="12" text-anchor="middle">'
    'radius r (units of a&#8320;)</text>' % DIM,
    '<text x="26" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 26,126)" text-anchor="middle">'
    'P(r) = r&#178;|R(r)|&#178;</text>' % DIM,
]))

# ============================================ 04 NAT transmission resonance
f04 = svg(470, 250, ''.join([
    title(235, "transmission through a finite square well"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F4["x0"], F4["y0"], F4["y0"]),
    '<path d="M%.0f,%.0f L%.0f,52"/></g>' % (F4["x0"], F4["y0"], F4["x0"]),
    '<path d="M%.0f,%.1f L450,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>' % (F4["x0"], F4["y1"], F4["y1"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F4["curve"], CURVE),
    ''.join('<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>'
            % (F4[k], F4["y1"], HI) for k in ("r1", "r2", "r3")),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'first resonance</text>' % (F4["r1"] + 30, F4["y1"] - 10, HI),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'T = 1</text>' % (F4["x0"] - 6, F4["y1"] + 4, HI),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '0</text>' % (F4["x0"] - 6, F4["y0"] + 4, DIM),
    '<text x="275" y="236" fill="%s" font-size="12" text-anchor="middle">'
    'incident energy E (eV)</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'transmission T</text>' % DIM,
    '<text x="330" y="172" fill="%s" font-size="10" text-anchor="middle">'
    'well depth 10 eV, width 5 &#197;</text>' % DIM,
]))

# ============================================ 05 MSQ normal Zeeman effect
f05 = svg(470, 254, ''.join([
    title(235, "normal Zeeman effect of a singlet line"),
    '<text x="118" y="46" fill="%s" font-size="11" text-anchor="middle">'
    'B = 0</text>' % DIM,
    '<text x="330" y="46" fill="%s" font-size="11" text-anchor="middle">'
    'B = 1.5 T</text>' % DIM,
    # upper level splits into 3
    '<path d="M70,80 L166,80" stroke="%s" stroke-width="2.4"/>' % CURVE,
    '<text x="60" y="84" fill="%s" font-size="11" text-anchor="end">'
    '&#185;P&#8321;</text>' % CURVE,
    ''.join('<path d="M262,%d L390,%d" stroke="%s" stroke-width="2.2"/>'
            % (y, y, CURVE) for y in (62, 80, 98)),
    '<g fill="%s" font-size="10">' % DIM,
    '<text x="398" y="66">m = +1</text>',
    '<text x="398" y="84">m = 0</text>',
    '<text x="398" y="102">m = -1</text></g>',
    '<path d="M166,80 L262,62" stroke="%s" stroke-width="0.9" '
    'stroke-dasharray="3 3"/>' % DIM,
    '<path d="M166,80 L262,98" stroke="%s" stroke-width="0.9" '
    'stroke-dasharray="3 3"/>' % DIM,
    # lower level unsplit
    '<path d="M70,180 L166,180" stroke="%s" stroke-width="2.4"/>' % GRN,
    '<text x="60" y="184" fill="%s" font-size="11" text-anchor="end">'
    '&#185;S&#8320;</text>' % GRN,
    '<path d="M262,180 L390,180" stroke="%s" stroke-width="2.2"/>' % GRN,
    '<text x="398" y="184" fill="%s" font-size="10">m = 0</text>' % DIM,
    # three transitions
    '<path d="M292,66 L292,176" stroke="%s" stroke-width="1.8"/>' % PNK,
    '<path d="M326,84 L326,176" stroke="%s" stroke-width="1.8"/>' % HI,
    '<path d="M360,102 L360,176" stroke="%s" stroke-width="1.8"/>' % PNK,
    ''.join('<path d="M%d,176 l-4,-9 l8,0 Z" fill="%s"/>' % (x, c)
            for x, c in ((292, PNK), (326, HI), (360, PNK))),
    '<text x="292" y="200" fill="%s" font-size="10" text-anchor="middle">'
    '&#963;&#8315;</text>' % PNK,
    '<text x="326" y="200" fill="%s" font-size="10" text-anchor="middle">'
    '&#960;</text>' % HI,
    '<text x="360" y="200" fill="%s" font-size="10" text-anchor="middle">'
    '&#963;&#8314;</text>' % PNK,
    '<text x="235" y="226" fill="%s" font-size="11" text-anchor="middle">'
    'selection rule &#916;m = 0, &#177;1; the line becomes a triplet</text>' % DIM,
    '<text x="235" y="244" fill="%s" font-size="11" text-anchor="middle">'
    'spin-singlet states, so the splitting is the normal one</text>' % DIM,
]))

# ============================================ 06 NAT two-state beat
f06 = svg(470, 250, ''.join([
    title(235, "expectation value of position in a two-state superposition"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,206 L450,206"/>' % F6["x0"],
    '<path d="M%.0f,206 L%.0f,48"/></g>' % (F6["x0"], F6["x0"]),
    '<path d="M%.0f,%.1f L450,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>' % (F6["x0"], F6["ymid"], F6["ymid"], DIM),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F6["curve"], CURVE),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'L/2</text>' % (F6["x0"] - 6, F6["ymid"] + 4, DIM),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.3" '
    'stroke-dasharray="4 3"/>'
    % (F6["perA"], F6["ymin"], F6["perA"], 62.0, HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.3" '
    'stroke-dasharray="4 3"/>'
    % (F6["perB"], F6["ymin"], F6["perB"], 62.0, HI),
    '<path d="M%.1f,68 L%.1f,68" stroke="%s" stroke-width="1.4"/>'
    % (F6["perA"], F6["perB"], HI),
    '<text x="%.1f" y="62" fill="%s" font-size="11" text-anchor="middle">'
    'one full period</text>'
    % ((F6["perA"] + F6["perB"]) / 2, HI),
    '<text x="275" y="234" fill="%s" font-size="12" text-anchor="middle">'
    'time</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'expectation value of x</text>' % DIM,
]))

# ============================================ 07 NAT ripple counter
f07 = svg(470, 262, ''.join([
    title(235, "3-bit asynchronous (ripple) counter"),
    '<g fill="%s" font-size="11" text-anchor="end">' % DIM,
    '<text x="92" y="92">clock</text>',
    '<text x="92" y="132">Q&#8320;</text>',
    '<text x="92" y="172">Q&#8321;</text>',
    '<text x="92" y="212">Q&#8322;</text></g>',
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F7["clk"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F7["q0"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F7["q1"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (F7["q2"], GRN),
    '<text x="235" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'three negative-edge-triggered T flip-flops, each toggling on every '
    'input edge</text>' % DIM,
    '<text x="235" y="256" fill="%s" font-size="11" text-anchor="middle">'
    'clock frequency 12 MHz</text>' % DIM,
]))

# ============================================ 08 MCQ Schmitt hysteresis
f08 = svg(470, 262, ''.join([
    title(235, "transfer characteristic of a Schmitt trigger"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M70,%.1f L440,%.1f"/>' % (F8["y0"], F8["y0"]),
    '<path d="M%.1f,48 L%.1f,206"/></g>' % (F8["x0"], F8["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F8["up"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F8["dn"], PNK),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>'
    % (F8["xUT"], F8["y0"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>'
    % (F8["xLT"], F8["y0"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'V&#8314;</text>' % (F8["xUT"] + 22, F8["y0"] + 18, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    'V&#8315;</text>' % (F8["xLT"] - 22, F8["y0"] - 10, HI),
    '<text x="400" y="%.1f" fill="%s" font-size="11">+12 V</text>'
    % (F8["yp"] - 8, DIM),
    '<text x="380" y="%.1f" fill="%s" font-size="11">-12 V</text>'
    % (F8["ym"] + 16, DIM),
    '<text x="360" y="70" fill="%s" font-size="11">rising input</text>' % CURVE,
    '<text x="96" y="176" fill="%s" font-size="11">falling input</text>' % PNK,
    '<text x="235" y="230" fill="%s" font-size="10" text-anchor="middle">'
    'non-inverting configuration, R&#8321; = 10 k&#937;, R&#8322; = 50 k&#937;, '
    'saturation &#177;12 V</text>' % DIM,
    '<text x="235" y="248" fill="%s" font-size="10" text-anchor="middle">'
    'the non-inverting input is driven through R&#8321;; the inverting input is '
    'grounded</text>' % DIM,
]))

# ============================================ 09 NAT integrator
f09 = svg(470, 252, ''.join([
    title(235, "op-amp integrator driven by a square wave"),
    '<text x="60" y="60" fill="%s" font-size="11">input</text>' % HI,
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>'
    % (F9["sq"], HI),
    '<text x="60" y="152" fill="%s" font-size="11">output</text>' % CURVE,
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F9["tri"], CURVE),
    '<path d="M%.0f,88 L%.0f,88" stroke="%s" stroke-width="0.9" '
    'stroke-dasharray="3 3"/>' % (F9["x0"], F9["x1"], DIM),
    '<path d="M%.0f,178 L%.0f,178" stroke="%s" stroke-width="0.9" '
    'stroke-dasharray="3 3"/>' % (F9["x0"], F9["x1"], DIM),
    '<text x="235" y="212" fill="%s" font-size="11" text-anchor="middle">'
    'R = 10 k&#937;, C = 10 nF; input &#177;2 V square wave at 1 kHz</text>' % DIM,
    '<text x="235" y="230" fill="%s" font-size="11" text-anchor="middle">'
    'ideal op-amp, supply rails &#177;12 V</text>' % DIM,
    '<text x="235" y="246" fill="%s" font-size="11" text-anchor="middle">'
    'the output is the triangular wave</text>' % DIM,
]))

# ============================================ 10 MSQ two-pole Bode plot
f10 = svg(470, 258, ''.join([
    title(235, "Bode plot of a two-pole low-pass filter"),
    '<g stroke="%s" stroke-width="1.3" fill="none">' % AX,
    '<path d="M%.0f,120 L448,120"/>' % F10["x0"],
    '<path d="M%.0f,44 L%.0f,120"/></g>' % (F10["x0"], F10["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F10["mag"], CURVE),
    '<path d="M%.1f,44 L%.1f,206" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>' % (F10["xfp"], F10["xfp"], HI),
    '<text x="%.1f" y="40" fill="%s" font-size="11" text-anchor="middle">'
    'f&#8320;</text>' % (F10["xfp"], HI),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '0 dB</text>' % (F10["x0"] - 6, F10["ymag0"] + 4, DIM),
    '<text x="300" y="66" fill="%s" font-size="11">gain</text>' % CURVE,
    '<g stroke="%s" stroke-width="1.3" fill="none">' % AX,
    '<path d="M%.0f,206 L448,206"/>' % F10["x0"],
    '<path d="M%.0f,130 L%.0f,206"/></g>' % (F10["x0"], F10["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F10["ph"], PNK),
    '<text x="300" y="196" fill="%s" font-size="11">phase</text>' % PNK,
    '<g fill="%s" font-size="10" text-anchor="end">' % DIM,
    '<text x="%.0f" y="154">0&#176;</text>' % (F10["x0"] - 6),
    '<text x="%.0f" y="202">-180&#176;</text>' % (F10["x0"] - 6),
    '</g>',
    '<text x="275" y="234" fill="%s" font-size="11" text-anchor="middle">'
    'frequency (logarithmic axis, one decade per division)</text>' % DIM,
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'two identical real poles at f&#8320;</text>' % DIM,
]))

# ============================================ 11 MCQ current mirror
f11 = svg(470, 262, ''.join([
    title(235, "BJT current mirror"),
    '<path d="M120,60 L120,96" stroke="%s" stroke-width="2"/>' % HI,
    '<path d="M330,60 L330,110" stroke="%s" stroke-width="2"/>' % HI,
    '<path d="M60,60 L400,60" stroke="%s" stroke-width="2"/>' % HI,
    '<text x="410" y="64" fill="%s" font-size="11">+V</text>' % HI,
    '<rect x="106" y="96" width="28" height="40" fill="none" stroke="%s" '
    'stroke-width="1.8"/>' % CURVE,
    '<text x="120" y="122" fill="%s" font-size="11" text-anchor="middle">'
    'R</text>' % CURVE,
    '<text x="150" y="86" fill="%s" font-size="11">I_ref</text>' % HI,
    '<path d="M120,136 L120,166" stroke="%s" stroke-width="2"/>' % AX,
    '<text x="356" y="96" fill="%s" font-size="11">I_out</text>' % GRN,
    # transistors as simple blocks
    '<rect x="96" y="166" width="48" height="42" fill="%s" '
    'fill-opacity="0.14" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="120" y="192" fill="%s" font-size="11" text-anchor="middle">'
    'Q&#8321;</text>' % CURVE,
    '<rect x="306" y="166" width="48" height="42" fill="%s" '
    'fill-opacity="0.14" stroke="%s" stroke-width="1.6"/>' % (GRN, GRN),
    '<text x="330" y="192" fill="%s" font-size="11" text-anchor="middle">'
    'Q&#8322;</text>' % GRN,
    '<path d="M330,110 L330,166" stroke="%s" stroke-width="2"/>' % AX,
    '<path d="M144,178 L306,178" stroke="%s" stroke-width="1.8"/>' % DIM,
    '<text x="225" y="172" fill="%s" font-size="10" text-anchor="middle">'
    'bases tied together</text>' % DIM,
    '<path d="M120,208 L120,228 L330,228 L330,208" fill="none" stroke="%s" '
    'stroke-width="2"/>' % AX,
    '<path d="M210,228 L210,240" stroke="%s" stroke-width="2"/>' % AX,
    '<path d="M198,240 L222,240" stroke="%s" stroke-width="2.4"/>' % AX,
    '<text x="235" y="256" fill="%s" font-size="11" text-anchor="middle">'
    'matched transistors, identical V_BE, finite &#946; = 100</text>' % DIM,
]))

# ============================================ 12 MSQ NAND network
f12 = svg(480, 258, ''.join([
    title(240, "logic network built from four NAND gates"),
    '<g fill="%s" font-size="12">' % TXT,
    '<text x="46" y="96">A</text><text x="46" y="176">B</text></g>',
    '<path d="M58,92 L104,92" stroke="%s" stroke-width="1.8"/>' % AX,
    '<path d="M58,172 L104,172" stroke="%s" stroke-width="1.8"/>' % AX,
    # gate 1
    '<rect x="104" y="112" width="52" height="40" fill="%s" '
    'fill-opacity="0.12" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="130" y="137" fill="%s" font-size="11" text-anchor="middle">'
    'NAND</text>' % CURVE,
    '<path d="M78,92 L78,122 L104,122" fill="none" stroke="%s" '
    'stroke-width="1.6"/>' % AX,
    '<path d="M78,172 L78,142 L104,142" fill="none" stroke="%s" '
    'stroke-width="1.6"/>' % AX,
    '<path d="M156,132 L186,132" stroke="%s" stroke-width="1.8"/>' % AX,
    # gate 2 (A, g1)
    '<rect x="186" y="66" width="52" height="40" fill="%s" '
    'fill-opacity="0.12" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="212" y="91" fill="%s" font-size="11" text-anchor="middle">'
    'NAND</text>' % CURVE,
    '<path d="M104,92 L186,76" fill="none" stroke="%s" stroke-width="1.6"/>'
    % AX,
    '<path d="M186,132 L186,96" fill="none" stroke="%s" stroke-width="1.6"/>'
    % AX,
    # gate 3 (B, g1)
    '<rect x="186" y="158" width="52" height="40" fill="%s" '
    'fill-opacity="0.12" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="212" y="183" fill="%s" font-size="11" text-anchor="middle">'
    'NAND</text>' % CURVE,
    '<path d="M104,172 L186,188" fill="none" stroke="%s" stroke-width="1.6"/>'
    % AX,
    '<path d="M186,132 L186,168" fill="none" stroke="%s" stroke-width="1.6"/>'
    % AX,
    # gate 4
    '<rect x="286" y="112" width="52" height="40" fill="%s" '
    'fill-opacity="0.12" stroke="%s" stroke-width="1.6"/>' % (GRN, GRN),
    '<text x="312" y="137" fill="%s" font-size="11" text-anchor="middle">'
    'NAND</text>' % GRN,
    '<path d="M238,86 L262,86 L262,122 L286,122" fill="none" stroke="%s" '
    'stroke-width="1.6"/>' % AX,
    '<path d="M238,178 L262,178 L262,142 L286,142" fill="none" stroke="%s" '
    'stroke-width="1.6"/>' % AX,
    '<path d="M338,132 L392,132" stroke="%s" stroke-width="1.8"/>' % GRN,
    '<text x="402" y="136" fill="%s" font-size="12">Y</text>' % TXT,
    '<text x="240" y="228" fill="%s" font-size="11" text-anchor="middle">'
    'all four gates are two-input NAND gates</text>' % DIM,
    '<text x="240" y="246" fill="%s" font-size="11" text-anchor="middle">'
    'the first gate feeds one input of each of the middle two</text>' % DIM,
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
add("AF13-01", "quantum", "tunnelling", "NAT",
    r"The figure shows the two lowest eigenstates of a symmetric double well: "
    r"a nodeless symmetric state of energy $E_0$ and an antisymmetric state "
    r"with one node at energy $E_1$, split by $\Delta E = E_1 - E_0 = 1.2$ meV. "
    r"A particle is prepared at $t = 0$ entirely in the LEFT well, "
    r"$|\psi(0)\rangle = (|\psi_0\rangle + |\psi_1\rangle)/\sqrt{2}$. The time "
    r"in picoseconds for the particle to be found entirely in the RIGHT well "
    r"for the first time is",
    f01, "Symmetric and antisymmetric states of a double well, split by 1.2 meV.",
    [], "1.66 to 1.78",
    r"Each eigenstate evolves with its own phase, "
    r"$|\psi(t)\rangle = \tfrac{1}{\sqrt2}\left(e^{-iE_0t/\hbar}|\psi_0\rangle "
    r"+ e^{-iE_1t/\hbar}|\psi_1\rangle\right)$. "
    r"Factoring out the overall phase, the physics is in the RELATIVE phase "
    r"$e^{-i\Delta E\,t/\hbar}$. "
    r"The particle sits entirely in the right well when that relative phase "
    r"reaches $-1$, since the left-localised combination is "
    r"$(\psi_0 + \psi_1)/\sqrt2$ and the right-localised one is "
    r"$(\psi_0 - \psi_1)/\sqrt2$. "
    r"So we need $\Delta E\,t/\hbar = \pi$, giving "
    r"$t = \dfrac{\pi\hbar}{\Delta E} = \dfrac{h}{2\Delta E}$. "
    r"Numerically, with $h = 4.136\times10^{-15}$ eV s and "
    r"$\Delta E = 1.2\times10^{-3}$ eV, "
    r"$t = \dfrac{4.136\times10^{-15}}{2 \times 1.2\times10^{-3}} "
    r"= 1.72\times10^{-12}$ s $= 1.72$ ps. "
    r"Trap 1: using $t = h/\Delta E = 3.45$ ps, which is the FULL period for a "
    r"round trip back to the left well, not the first arrival on the right. "
    r"Trap 2: using $\hbar/\Delta E = 0.55$ ps, dropping the factor $\pi$. "
    r"This tunnelling oscillation is exactly the mechanism behind the ammonia "
    r"maser inversion doublet.",
    ["double well", "tunnelling oscillation", "energy splitting", "coherent dynamics"])

# ------------------------------------------------------------------- 02
add("AF13-02", "quantum", "spin measurement", "MCQ",
    r"In the arrangement shown, a beam passes a first Stern-Gerlach analyser "
    r"oriented along $z$ and only the $+z$ output is kept. That beam enters a "
    r"second analyser along $\hat{n}$, at $60^\circ$ to $z$, and only the "
    r"$+\hat{n}$ output is kept. This finally enters a third analyser along "
    r"$z$. The probability that a particle leaving the first analyser emerges "
    r"in the $+z$ channel of the third is",
    f02, "Three Stern-Gerlach analysers in series: z, then n at 60 degrees, then z.",
    [r"$9/16$", r"$1/4$", r"$3/4$", r"$1/16$"], 0,
    r"For spin-1/2 the probability of measuring $+\hat{n}$ on a state polarised "
    r"along $+\hat{m}$ is $\cos^{2}(\theta/2)$, where $\theta$ is the angle "
    r"BETWEEN the two axes. The half-angle is the crucial feature of spin-1/2. "
    r"Stage 2: $P(+\hat{n}\,|\,+z) = \cos^{2}(60^\circ/2) = \cos^{2}30^\circ "
    r"= (\sqrt3/2)^{2} = 3/4$. "
    r"Stage 3: after the second measurement the state is polarised along "
    r"$+\hat{n}$, and the angle back to $z$ is again $60^\circ$, so "
    r"$P(+z\,|\,+\hat{n}) = 3/4$ as well. "
    r"The measurements are sequential and the intermediate state is definite, so "
    r"the probabilities multiply: "
    r"$P = \tfrac34 \times \tfrac34 = 9/16 = 0.5625$, which is Option A. "
    r"Option C, $3/4$, is just one stage. "
    r"Option B, $1/4$, uses $\cos^{2}\theta$ instead of $\cos^{2}(\theta/2)$ and "
    r"is the classic spin-1/2 error. "
    r"Option D, $1/16$, compounds that same mistake twice. "
    r"Note the striking point: without the middle analyser, a $+z$ beam would "
    r"pass the third analyser with probability 1. Inserting a measurement "
    r"REDUCES the throughput to $9/16$.",
    ["Stern-Gerlach", "sequential measurement", "spin-1/2 projection", "half-angle"])

# ------------------------------------------------------------------- 03
add("AF13-03", "quantum", "hydrogen atom", "MSQ",
    r"The figure shows the radial probability density $P(r) = r^{2}|R(r)|^{2}$ "
    r"for the $1s$, $2s$ and $2p$ states of hydrogen. Which statement(s) is/are "
    r"CORRECT?",
    f03, "Radial probability densities of the hydrogen 1s, 2s and 2p states.",
    [r"The $1s$ density peaks at $r = a_0$, the Bohr radius",
     r"The $2p$ density peaks at $r = 4a_0$, matching the $n = 2$ Bohr orbit",
     r"The $2s$ state has a radial node, so $P(r)$ touches zero at $r = 2a_0$",
     r"$P(r)$ vanishes at $r = 0$ for every state because of the $r^{2}$ factor"],
    [0, 1, 2, 3],
    r"All four statements are correct, which is itself the trap: MSQ candidates "
    r"expect at least one false option and talk themselves out of a true one. "
    r"Option A: for $1s$, $P \propto r^{2}e^{-2r/a_0}$. Setting "
    r"$dP/dr = 0$ gives $2r - 2r^{2}/a_0 = 0$, so $r = a_0$ exactly. "
    r"Option B: for $2p$, $P \propto r^{4}e^{-r/a_0}$, and $dP/dr = 0$ gives "
    r"$4r^{3} - r^{4}/a_0 = 0$, so $r = 4a_0$. This coincides with the Bohr "
    r"radius $n^{2}a_0$ for $n = 2$, a genuine correspondence for the maximum-$l$ "
    r"state of each shell. "
    r"Option C: the $2s$ radial function carries the factor $(2 - r/a_0)$, which "
    r"vanishes at $r = 2a_0$, so $P$ touches zero there. Note the $2s$ PEAK is "
    r"not at $2a_0$; it lies further out, near $5.2a_0$. The option only claims "
    r"the node, which is correct. "
    r"Option D: even though $|R(0)|^{2}$ is finite and nonzero for $s$ states, "
    r"the volume element supplies $r^{2}$, so $P(0) = 0$ always. The electron "
    r"has vanishing probability of being found in a shell of zero radius, which "
    r"is a statement about the SHELL, not about the wavefunction.",
    ["radial probability", "hydrogen wavefunctions", "radial nodes", "Bohr radius"])

# ------------------------------------------------------------------- 04
add("AF13-04", "quantum", "scattering", "NAT",
    r"The figure shows the transmission coefficient $T(E)$ for a beam incident "
    r"on a finite square WELL of depth $V_0 = 10$ eV and width $L = 5$ "
    r"$\text{\AA}$. Perfect transmission occurs whenever an integer number of "
    r"half wavelengths fits inside the well. The energy of the FIRST "
    r"transmission resonance, in eV, is",
    f04, "Transmission coefficient versus energy for a finite square well.",
    [], "3.35 to 3.72",
    r"Inside the well the kinetic energy is $E + V_0$, so the internal wave "
    r"number is $k_2 = \sqrt{2m(E+V_0)}/\hbar$. "
    r"The transmission coefficient "
    r"$T = \left[1 + \dfrac{V_0^{2}\sin^{2}(k_2L)}{4E(E+V_0)}\right]^{-1}$ "
    r"reaches exactly 1 when $\sin(k_2L) = 0$, that is $k_2L = n\pi$: an "
    r"integer number of half wavelengths spans the well, and the reflections "
    r"from the two edges interfere destructively. "
    r"Setting $k_2 = n\pi/L$ gives "
    r"$E_n = \dfrac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}} - V_0$. "
    r"With $L = 5\times10^{-10}$ m the first factor is "
    r"$\dfrac{\pi^{2}(1.055\times10^{-34})^{2}}{2(9.109\times10^{-31})"
    r"(5\times10^{-10})^{2}} = 2.168\times10^{-19}$ J $= 13.54$ eV. "
    r"For $n = 1$: $E_1 = 13.54 - 10 = 3.54$ eV. "
    r"Trap 1: forgetting to subtract $V_0$, giving $13.5$ eV. The energy is "
    r"measured from OUTSIDE the well, but the wavelength is set by the energy "
    r"INSIDE. "
    r"Trap 2: using $n = 1$ with $2L$, the round-trip length. "
    r"The next resonances are at $14.1$ eV and $27.6$ eV, visible in the figure "
    r"and matching $n = 2, 3$. This is the Ramsauer-Townsend effect.",
    ["transmission resonance", "finite square well", "Ramsauer-Townsend", "matching"])

# ------------------------------------------------------------------- 05
add("AF13-05", "atomic", "Zeeman effect", "MSQ",
    r"The figure is the normal Zeeman splitting of a singlet transition "
    r"$^{1}P_1 \to {}^{1}S_0$ in a field $B = 1.5$ T. Which statement(s) is/are "
    r"CORRECT? (Take $\mu_B = 5.788\times10^{-5}$ eV T$^{-1}$.)",
    f05, "Normal Zeeman effect: a singlet line splitting into three components.",
    [r"The splitting between adjacent components is $\mu_B B = 8.68\times10^{-5}$ eV",
     r"The pattern has three components because the LOWER level also splits "
     r"into three",
     r"The frequency shift of each shifted component is about $21$ GHz",
     r"Observed transverse to $B$, all three components are visible"],
    [0, 2, 3],
    r"For the NORMAL Zeeman effect the states are spin singlets ($S = 0$), so "
    r"$g_J = 1$ and each level shifts by $\Delta E = m_J\mu_B B$. "
    r"Option A is correct: adjacent $m_J$ values differ by 1, so the spacing is "
    r"$\mu_B B = 5.788\times10^{-5} \times 1.5 = 8.68\times10^{-5}$ eV. "
    r"Option C is correct: the corresponding frequency shift is "
    r"$\Delta\nu = \Delta E/h = 8.68\times10^{-5}/4.136\times10^{-15} "
    r"= 2.10\times10^{10}$ Hz, about $21$ GHz. Equivalently "
    r"$\mu_BB/h = 14$ GHz T$^{-1}$ times $1.5$ T. "
    r"Option D is correct: viewed perpendicular to $B$ one sees the unshifted "
    r"$\pi$ component (linearly polarised parallel to $B$) and both $\sigma$ "
    r"components, so all three appear. Viewed ALONG $B$ the $\pi$ component "
    r"vanishes and only the two circularly polarised $\sigma$ lines survive. "
    r"Option B is the trap. The lower level is $^{1}S_0$ with $J = 0$, so it has "
    r"a single $m_J = 0$ sublevel and does NOT split, exactly as the figure "
    r"shows. The three lines arise because the UPPER $J = 1$ level splits into "
    r"three, and the selection rule $\Delta m = 0, \pm1$ then permits three "
    r"transitions.",
    ["normal Zeeman effect", "Bohr magneton", "selection rules", "polarisation"])

# ------------------------------------------------------------------- 06
add("AF13-06", "quantum", "time evolution", "NAT",
    r"A particle in a one-dimensional infinite well of width $L$ is prepared in "
    r"the equal superposition $\psi = (\psi_1 + \psi_2)/\sqrt{2}$ of the two "
    r"lowest stationary states. The figure shows the resulting oscillation of "
    r"$\langle x\rangle$ about $L/2$. If the ground-state energy is $E_1$, the "
    r"period of the oscillation equals $\alpha\pi\hbar/E_1$. The value of "
    r"$\alpha$ is",
    f06, "Oscillation of the position expectation value in a two-state superposition.",
    [], "0.63 to 0.70",
    r"The cross term between the two stationary states carries the time "
    r"dependence "
    r"$\langle x\rangle(t) = \dfrac{L}{2} + C\cos\!\left(\dfrac{(E_2-E_1)t}"
    r"{\hbar}\right)$, "
    r"so the angular frequency is $\omega = (E_2 - E_1)/\hbar$. "
    r"For the infinite well $E_n = n^{2}E_1$, hence "
    r"$E_2 - E_1 = 4E_1 - E_1 = 3E_1$ and $\omega = 3E_1/\hbar$. "
    r"The period is therefore "
    r"$T = \dfrac{2\pi}{\omega} = \dfrac{2\pi\hbar}{3E_1} "
    r"= \dfrac{2}{3}\cdot\dfrac{\pi\hbar}{E_1}$, "
    r"so $\alpha = 2/3 = 0.667$. "
    r"Trap 1: writing $E_2 - E_1 = 2E_1$ by assuming a linear ladder, which "
    r"gives $\alpha = 1$. The well is NOT harmonic; its levels go as $n^{2}$. "
    r"Trap 2: using $E_2 - E_1 = 3E_1$ but forgetting the $2\pi$, giving "
    r"$\alpha = 1/3$. "
    r"Two checks. The amplitude is "
    r"$C = 16L/(9\pi^{2}) \approx 0.18L$, so $\langle x\rangle$ swings between "
    r"about $0.32L$ and $0.68L$, matching the figure. And $\langle H\rangle$ is "
    r"constant throughout, since each stationary state keeps its probability; "
    r"only the interference term moves.",
    ["two-state superposition", "infinite well", "Bohr frequency", "expectation value"])

# ------------------------------------------------------------------- 07
add("AF13-07", "electronics", "digital", "NAT",
    r"The timing diagram is that of a 3-bit asynchronous ripple counter built "
    r"from negative-edge-triggered T flip-flops, each toggling on every falling "
    r"edge of its input, with $Q_0$ clocking the second stage and $Q_1$ the "
    r"third. If the input clock runs at $12$ MHz, the frequency at the $Q_2$ "
    r"output, in MHz, is",
    f07, "Timing waveforms of a 3-bit ripple counter.",
    [], "1.40 to 1.60",
    r"Each toggle flip-flop changes state once per active input edge, so its "
    r"output completes one full cycle for every TWO input cycles. Each stage "
    r"therefore divides the frequency by exactly 2. "
    r"With three stages in cascade the total division is "
    r"$2^{3} = 8$, so "
    r"$f_{Q_2} = \dfrac{12\ \text{MHz}}{8} = 1.5$ MHz. "
    r"The figure confirms this directly: in the span where the clock shows 16 "
    r"cycles, $Q_0$ shows 8, $Q_1$ shows 4 and $Q_2$ shows 2. "
    r"Trap 1: dividing by the NUMBER of flip-flops, $12/3 = 4$ MHz. The division "
    r"is exponential in the stage count, not linear. "
    r"Trap 2: dividing by $2\times3 = 6$, giving $2$ MHz. "
    r"Worth noting for the exam: this counter is ASYNCHRONOUS, so the stages do "
    r"not switch simultaneously and propagation delays accumulate down the "
    r"chain, producing decoding glitches. That limits the usable speed but does "
    r"NOT change the division ratio, which remains exactly 8.",
    ["ripple counter", "frequency division", "T flip-flop", "asynchronous logic"])

# ------------------------------------------------------------------- 08
add("AF13-08", "electronics", "op-amp circuits", "MCQ",
    r"The figure is the transfer characteristic of a NON-INVERTING Schmitt "
    r"trigger whose inverting input is grounded, with $R_1 = 10$ k$\Omega$ from "
    r"the signal source to the non-inverting input, $R_2 = 50$ k$\Omega$ of "
    r"feedback from the output, and saturation at $\pm12$ V. The width of the "
    r"hysteresis, $V_+ - V_-$, is",
    f08, "Hysteresis loop of a non-inverting Schmitt trigger.",
    [r"$4.8$ V", r"$4.0$ V", r"$2.4$ V", r"$24$ V"], 0,
    r"In the non-inverting configuration the inverting input sits at ground, so "
    r"switching occurs when the voltage at the NON-inverting node passes zero. "
    r"Superposing the source $V_{in}$ through $R_1$ and the output $V_{sat}$ "
    r"through $R_2$ at that node: "
    r"$\dfrac{V_{in} - 0}{R_1} + \dfrac{V_{sat} - 0}{R_2} = 0$, "
    r"which gives the threshold "
    r"$V_{th} = -V_{sat}\dfrac{R_1}{R_2}$. "
    r"With the output at $-12$ V the circuit switches when "
    r"$V_{in} = +12 \times \tfrac{10}{50} = +2.4$ V; with the output at $+12$ V "
    r"it switches back at $V_{in} = -2.4$ V. "
    r"The hysteresis width is therefore "
    r"$V_+ - V_- = 2V_{sat}R_1/R_2 = 2 \times 2.4 = 4.8$ V, which is Option A. "
    r"Option C, $2.4$ V, is one threshold rather than the full width. "
    r"Option B, $4.0$ V, is wrong: it uses the divider ratio "
    r"$R_1/(R_1+R_2) = 1/6$, which belongs to the INVERTING Schmitt trigger, "
    r"where the feedback network divides the output down onto the non-inverting "
    r"input. Recognising which configuration is drawn is the whole point here. "
    r"Option D is wrong because it is the full output swing, $2V_{sat}$, ignoring "
    r"the feedback ratio entirely.",
    ["Schmitt trigger", "hysteresis", "positive feedback", "threshold voltage"])

# ------------------------------------------------------------------- 09
add("AF13-09", "electronics", "op-amp circuits", "NAT",
    r"An ideal op-amp integrator with $R = 10$ k$\Omega$ and $C = 10$ nF is "
    r"driven by a $\pm2$ V square wave at $1$ kHz, producing the triangular "
    r"output shown. The peak-to-peak amplitude of the output triangle, in "
    r"volts, is",
    f09, "Square-wave input and triangular output of an op-amp integrator.",
    [], "9.4 to 10.6",
    r"For the inverting integrator the virtual earth forces the input current "
    r"$V_{in}/R$ through the capacitor, so "
    r"$\dfrac{dV_{out}}{dt} = -\dfrac{V_{in}}{RC}$. "
    r"The input is constant over each half cycle, so the output ramps linearly. "
    r"The time constant is $RC = 10^{4} \times 10^{-8} = 10^{-4}$ s. "
    r"The ramp RATE is "
    r"$\dfrac{V_{in}}{RC} = \dfrac{2}{10^{-4}} = 2\times10^{4}$ V s$^{-1}$. "
    r"The input holds each level for HALF a period, "
    r"$\dfrac{T}{2} = \dfrac{1}{2 \times 1000} = 5\times10^{-4}$ s. "
    r"Hence the output travels "
    r"$\Delta V = 2\times10^{4} \times 5\times10^{-4} = 10$ V from trough to "
    r"peak, so the peak-to-peak amplitude is $10$ V. "
    r"Trap 1: using the full period instead of the half period, giving $20$ V, "
    r"which would in any case be clipped by the $\pm12$ V rails. "
    r"Trap 2: quoting $\pm5$ V, the peak amplitude rather than peak-to-peak. "
    r"Check the rails: the triangle is symmetric about zero, so it runs between "
    r"$-5$ V and $+5$ V, comfortably inside $\pm12$ V, and the output is not "
    r"clipped. This is why the figure shows clean straight ramps.",
    ["op-amp integrator", "virtual earth", "ramp rate", "square-wave response"])

# ------------------------------------------------------------------- 10
add("AF13-10", "electronics", "filters", "MSQ",
    r"The Bode plot shows the gain and phase of a low-pass filter with TWO "
    r"identical real poles at $f_0$. Which statement(s) is/are CORRECT?",
    f10, "Gain and phase Bode plot of a two-pole low-pass filter.",
    [r"At $f = f_0$ the gain is down by $3$ dB",
     r"Well above $f_0$ the gain falls at $40$ dB per decade",
     r"The high-frequency roll-off equals $12$ dB per octave",
     r"The phase shift approaches $-180^\circ$ at high frequency"],
    [1, 2, 3],
    r"Each real pole contributes $-20$ dB/decade of roll-off and $-90^\circ$ of "
    r"phase, and the contributions add. "
    r"Option B is correct: two poles give $-40$ dB/decade far above $f_0$, and "
    r"measuring the plotted curve between $10f_0$ and $100f_0$ confirms exactly "
    r"$-40$ dB. "
    r"Option C is correct and is the same statement in different units. One "
    r"octave is a factor 2, and $40\log_{10}2 = 40 \times 0.301 = 12.0$ dB, so "
    r"$40$ dB/decade $= 12$ dB/octave. "
    r"Option D is correct: each pole asymptotes to $-90^\circ$, so the total "
    r"tends to $-180^\circ$, as the lower trace shows. At $f_0$ itself the phase "
    r"is $-90^\circ$, halfway. "
    r"Option A is the trap. A SINGLE pole is down $3$ dB at its corner. With two "
    r"coincident poles the magnitude is "
    r"$|H| = \left[1+(f/f_0)^{2}\right]^{-1}$, so at $f = f_0$ it is "
    r"$1/2$, that is $-6$ dB, not $-3$ dB. The $-3$ dB point of the overall "
    r"response lies BELOW $f_0$, at $f_0\sqrt{\sqrt2 - 1} = 0.64f_0$.",
    ["Bode plot", "two-pole filter", "roll-off", "phase response"])

# ------------------------------------------------------------------- 11
add("AF13-11", "electronics", "analogue circuits", "MCQ",
    r"In the BJT current mirror shown, the two transistors are matched and "
    r"share the same base-emitter voltage, and each has finite current gain "
    r"$\beta = 100$. The base currents are drawn from the reference branch. The "
    r"ratio $I_{out}/I_{ref}$ is closest to",
    f11, "Two-transistor BJT current mirror with matched devices.",
    [r"$0.980$", r"$1.000$", r"$0.990$", r"$0.909$"], 0,
    r"Because the transistors are matched and share $V_{BE}$, their collector "
    r"currents are equal: $I_{C1} = I_{C2} = I_C$, and each base draws "
    r"$I_B = I_C/\beta$. "
    r"The reference current must supply the collector current of $Q_1$ AND both "
    r"base currents: "
    r"$I_{ref} = I_C + 2I_B = I_C\left(1 + \dfrac{2}{\beta}\right)$, "
    r"while the output is just $I_{out} = I_C$. "
    r"Hence "
    r"$\dfrac{I_{out}}{I_{ref}} = \dfrac{1}{1 + 2/\beta} "
    r"= \dfrac{1}{1 + 0.02} = 0.9804$, which is Option A. "
    r"The mirror therefore under-delivers by about $2\%$, the classic "
    r"finite-$\beta$ base-current error. "
    r"Option B is wrong because it assumes infinite $\beta$; the question "
    r"explicitly gives $\beta = 100$. "
    r"Option C is wrong because it uses $1/(1 + 1/\beta)$, counting only ONE "
    r"base current when two must be supplied. "
    r"Option D is wrong because it uses $\beta/(\beta+10)$ or similar; note that "
    r"adding an emitter-follower buffer transistor (the Wilson or beta-helper "
    r"mirror) reduces the error to order $2/\beta^{2}$, about $0.02\%$.",
    ["current mirror", "base current error", "finite beta", "matched transistors"])

# ------------------------------------------------------------------- 12
add("AF13-12", "electronics", "digital", "MSQ",
    r"The network in the figure uses four two-input NAND gates. The first gate "
    r"forms $\overline{AB}$, which feeds one input of the second gate (whose "
    r"other input is $A$) and one input of the third gate (whose other input is "
    r"$B$); the fourth gate combines those two outputs. Which statement(s) "
    r"is/are CORRECT?",
    f12, "Four-NAND network with the first gate feeding the middle two.",
    [r"The output is $Y = A \oplus B$, the exclusive-OR",
     r"$Y = 1$ only when exactly one of $A$, $B$ is 1",
     r"The NAND gate is functionally complete, so any Boolean function can be "
     r"built from NAND gates alone",
     r"The circuit reduces to $Y = AB$, since two inversions cancel"],
    [0, 1, 2],
    r"Work through the algebra. Let $g_1 = \overline{AB}$. Then "
    r"$g_2 = \overline{A\,g_1} = \overline{A\,\overline{AB}}$ and "
    r"$g_3 = \overline{B\,g_1} = \overline{B\,\overline{AB}}$, and finally "
    r"$Y = \overline{g_2g_3}$. "
    r"Applying De Morgan, $Y = \overline{g_2} + \overline{g_3} "
    r"= A\overline{AB} + B\overline{AB} "
    r"= A(\overline{A}+\overline{B}) + B(\overline{A}+\overline{B}) "
    r"= A\overline{B} + \overline{A}B$, "
    r"which is exactly the exclusive-OR. Option A is correct. "
    r"Enumerating confirms it: $(0,0)\to0$, $(0,1)\to1$, $(1,0)\to1$, "
    r"$(1,1)\to0$. "
    r"Option B is correct, being the verbal statement of the same truth table. "
    r"Option C is correct: NAND is functionally complete, since "
    r"$\overline{A} = \overline{AA}$ gives NOT, and AND and OR then follow. This "
    r"circuit is the standard demonstration that even XOR needs no other gate "
    r"type. "
    r"Option D is the trap: the two inversions do NOT cancel, because $g_1$ is "
    r"recombined with the ORIGINAL inputs rather than simply inverted again. "
    r"Checking $(1,1)$ settles it: $g_1 = 0$, so $g_2 = g_3 = 1$ and $Y = 0$, "
    r"whereas $AB$ would be 1.",
    ["NAND network", "exclusive-OR", "functional completeness", "De Morgan"])

assert len(Q) == 12, len(Q)

# --------------------------------------------------------------- permute MCQs
# verified mapping: order[i] names the SOURCE option for new slot i
PERMS = {2: "DBCA", 8: "CABD", 11: "BDAC"}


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
assert tally == {"NAT": 5, "MSQ": 4, "MCQ": 3}, tally

keys = "".join("ABCD"[q["ans"]] for q in Q if q["type"] == "MCQ")
print("MCQ keys:", keys)
assert len(set(keys)) == len(keys), "MCQ keys repeat: " + keys

msq_false = []
for q in Q:
    if q["type"] == "MSQ":
        msq_false.append(tuple(i for i in range(4) if i not in q["ans"]))
print("MSQ false-option positions:", msq_false)
seen = [m for m in msq_false if m]
assert len(set(seen)) == len(seen), "MSQ false options share a position"

lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1
print("lane mix:", lanes)
assert lanes == {"quantum": 5, "atomic": 1, "electronics": 6}, lanes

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
        for i in range(4):
            assert ("Option " + "ABCD"[i]) in q["sol"], (q["id"], "ABCD"[i])

bank = {
    "id": "pf-apex-fig-13",
    "label": "APEX FIGURES XIII - Quantum & Electronics (GATE level)",
    "series": "APEX-FIG",
    "stage": "F13",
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
       "window.FORGE_BANKS[\"pf-apex-fig-13\"] = "
       + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
path = "/home/user/paperforge-bank-apex-fig13.js"
io.open(path, "w", encoding="utf-8").write(out)
print("wrote %s (%d bytes)" % (path, len(out.encode("utf-8"))))
