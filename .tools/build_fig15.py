#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig15.js  --  APEX FIGURES XV
Classical mechanics (6) + mathematical physics (6), every question figure-based.

Geometry comes from .tools/geom/gen_fig15.py -> /tmp/fig15_geom.json:
real cycloid, Duffing level sets, Fourier partial sums, conformal image of a
grid, and the image of the unit square under a 2x2 matrix.
"""
import io
import json
import re

G = json.load(open("/tmp/fig15_geom.json"))

BG, BRD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PNK = "#9ad7a8", "#ff8aa0"
AX = "#8aa0b5"
FONT = "ui-sans-serif,system-ui,sans-serif"

F2, F4, F7 = G["F2"], G["F4"], G["F7"]
F1S = G["F1S"]
F8, F11, F12 = G["F8"], G["F11"], G["F12"]


def svg(w, h, body):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'font-family="%s">'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s" stroke="%s"/>'
            '%s</svg>') % (w, h, FONT, w, h, BG, BRD, body)


def title(x, t):
    return ('<text x="%d" y="20" fill="%s" font-size="13" '
            'text-anchor="middle">%s</text>' % (x, TXT, t))


# ================================================= 01 NAT billiard ball
f01 = svg(470, 226, ''.join([
    title(235, "cue strike on a billiard ball"),
    '<path d="M70,196 L410,196" stroke="%s" stroke-width="2.4"/>' % AX,
    '<text x="86" y="190" fill="%s" font-size="11">table</text>' % DIM,
    '<circle cx="235" cy="146" r="50" fill="%s" fill-opacity="0.16" '
    'stroke="%s" stroke-width="2"/>' % (CURVE, CURVE),
    '<circle cx="235" cy="146" r="3" fill="%s"/>' % TXT,
    '<path d="M175,146 L410,146" stroke="%s" stroke-width="1" '
    'stroke-dasharray="4 3"/>' % DIM,
    '<text x="392" y="140" fill="%s" font-size="10">centre line</text>' % DIM,
    '<path d="M118,%.1f L%.1f,%.1f" stroke="%s" stroke-width="3"/>'
    % (F1S["yh"], F1S["xs"] - 4, F1S["yh"], HI),
    '<path d="M%.1f,%.1f l-9,-4 l0,8 Z" fill="%s"/>'
    % (F1S["xs"], F1S["yh"], HI),
    '<text x="112" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'cue</text>' % (F1S["yh"] - 8, HI),
    '<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s"/>'
    % (F1S["xs"], F1S["yh"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.6"/>'
    % (F1S["cx"] + 62, F1S["yh"], F1S["cx"] + 62, F1S["cy"], GRN),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="0.9" '
    'stroke-dasharray="3 3"/>'
    % (F1S["xs"], F1S["yh"], F1S["cx"] + 62, F1S["yh"], GRN),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">h</text>'
    % (F1S["cx"] + 68, (F1S["yh"] + F1S["cy"]) / 2 + 4, GRN),
    '<path d="M235,196 L235,146" stroke="%s" stroke-width="1" '
    'stroke-dasharray="3 3"/>' % DIM,
    '<text x="248" y="176" fill="%s" font-size="10">R</text>' % DIM,
    '<text x="235" y="216" fill="%s" font-size="11" text-anchor="middle">'
    'uniform solid sphere, radius R, struck horizontally a height h above the '
    'centre</text>' % DIM,
]))

# ================================================= 02 MSQ brachistochrone
f02 = svg(470, 232, ''.join([
    title(235, "descent along a cycloid and along a straight chord"),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F2["x0"], F2["y0"], HI),
    '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (F2["x1"], F2["y1"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    'A</text>' % (F2["x0"] - 8, F2["y0"] + 4, HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11">B</text>'
    % (F2["x1"] + 8, F2["y1"] + 4, HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4"/>'
    % (F2["x0"], F2["y0"], F2["x1"], F2["y1"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.8"/>'
    % (F2["cyc"], CURVE),
    '<text x="196" y="112" fill="%s" font-size="11">straight chord</text>' % PNK,
    '<text x="150" y="186" fill="%s" font-size="11">cycloid</text>' % CURVE,
    '<path d="M96,60 L96,196" stroke="%s" stroke-width="1" '
    'stroke-dasharray="3 3"/>' % DIM,
    '<text x="84" y="132" fill="%s" font-size="10" '
    'transform="rotate(-90 84,132)" text-anchor="middle">gravity</text>' % DIM,
    '<path d="M62,96 L62,140" stroke="%s" stroke-width="1.6"/>' % DIM,
    '<path d="M62,140 l-4,-9 l8,0 Z" fill="%s"/>' % DIM,
    '<text x="235" y="212" fill="%s" font-size="11" text-anchor="middle">'
    'a bead slides without friction from rest at A to B under gravity</text>'
    % DIM,
    '<text x="235" y="226" fill="%s" font-size="11" text-anchor="middle">'
    'B lies at the lowest point of the cycloid</text>' % DIM,
]))

# ================================================= 03 NAT Atwood, massive pulley
f03 = svg(470, 258, ''.join([
    title(235, "Atwood machine with a massive pulley"),
    '<circle cx="235" cy="82" r="34" fill="%s" fill-opacity="0.16" '
    'stroke="%s" stroke-width="2.2"/>' % (HI, HI),
    '<circle cx="235" cy="82" r="3.4" fill="%s"/>' % TXT,
    '<path d="M235,48 L235,40" stroke="%s" stroke-width="2"/>' % AX,
    '<path d="M206,40 L264,40" stroke="%s" stroke-width="2.6"/>' % AX,
    '<text x="278" y="72" fill="%s" font-size="11">uniform disc</text>' % HI,
    '<text x="278" y="88" fill="%s" font-size="11">M = 1.0 kg</text>' % HI,
    '<text x="278" y="104" fill="%s" font-size="11">radius R</text>' % HI,
    '<path d="M201,82 L201,168" stroke="%s" stroke-width="2"/>' % DIM,
    '<path d="M269,82 L269,140" stroke="%s" stroke-width="2"/>' % DIM,
    '<rect x="180" y="168" width="42" height="34" fill="%s" '
    'fill-opacity="0.22" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="201" y="190" fill="%s" font-size="11" text-anchor="middle">'
    '3 kg</text>' % CURVE,
    '<rect x="248" y="140" width="42" height="34" fill="%s" '
    'fill-opacity="0.22" stroke="%s" stroke-width="1.6"/>' % (GRN, GRN),
    '<text x="269" y="162" fill="%s" font-size="11" text-anchor="middle">'
    '2 kg</text>' % GRN,
    '<path d="M160,176 L160,206" stroke="%s" stroke-width="1.8"/>' % CURVE,
    '<path d="M160,206 l-4,-9 l8,0 Z" fill="%s"/>' % CURVE,
    '<path d="M310,156 L310,126" stroke="%s" stroke-width="1.8"/>' % GRN,
    '<path d="M310,126 l-4,9 l8,0 Z" fill="%s"/>' % GRN,
    '<text x="235" y="230" fill="%s" font-size="11" text-anchor="middle">'
    'the string does not slip on the pulley and the bearing is '
    'frictionless</text>' % DIM,
    '<text x="235" y="246" fill="%s" font-size="11" text-anchor="middle">'
    'take g = 9.81 m s&#8315;&#178;</text>' % DIM,
]))

# ================================================= 04 MSQ Duffing double well
f04 = svg(470, 250, ''.join([
    title(235, "double-well potential and its phase portrait"),
    # phase portrait, left
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F4["cx"] - 96, F4["cy"], F4["cx"] + 96, F4["cy"], AX),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F4["cx"], F4["cy"] - 62, F4["cx"], F4["cy"] + 62, AX),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="1.7"/>' % (seg, CURVE)
            for seg in F4["orb"].get("in1", [])),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="1.7"/>' % (seg, CURVE)
            for seg in F4["orb"].get("in2", [])),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="2.2"/>' % (seg, PNK)
            for seg in F4["orb"].get("sep", [])),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="1.7"/>' % (seg, GRN)
            for seg in F4["orb"].get("out", [])),
    '<circle cx="%.0f" cy="%.0f" r="3.4" fill="%s"/>'
    % (F4["cx"] - F4["sx"], F4["cy"], TXT),
    '<circle cx="%.0f" cy="%.0f" r="3.4" fill="%s"/>'
    % (F4["cx"] + F4["sx"], F4["cy"], TXT),
    '<circle cx="%.0f" cy="%.0f" r="3.4" fill="%s"/>'
    % (F4["cx"], F4["cy"], PNK),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="10" text-anchor="middle">'
    'phase plane (x, p)</text>' % (F4["cx"], F4["cy"] + 84, DIM),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="10">separatrix</text>'
    % (F4["cx"] - 96, F4["cy"] - 68, PNK),
    # potential, right
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F4["vx0"] - 96, F4["vym"] + 12, F4["vx0"] + 96, F4["vym"] + 12, AX),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F4["pot"], HI),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="10" text-anchor="middle">'
    'V(x)</text>' % (F4["vx0"], F4["vy0"] - 14, HI),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="10" text-anchor="middle">'
    'potential</text>' % (F4["vx0"], F4["vym"] + 30, DIM),
    '<text x="235" y="242" fill="%s" font-size="11" text-anchor="middle">'
    'V(x) = -x&#178;/2 + x&#8308;/4, in units where the mass is 1</text>' % DIM,
]))

# ================================================= 05 MCQ conical pendulum
f05 = svg(470, 258, ''.join([
    title(235, "conical pendulum"),
    '<path d="M150,50 L330,50" stroke="%s" stroke-width="2.6"/>' % AX,
    '<circle cx="240" cy="50" r="3.4" fill="%s"/>' % TXT,
    '<path d="M240,50 L318,172" stroke="%s" stroke-width="2.2"/>' % HI,
    '<circle cx="318" cy="172" r="9" fill="%s"/>' % CURVE,
    '<path d="M240,50 L240,172" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="4 3"/>' % DIM,
    '<ellipse cx="240" cy="172" rx="78" ry="20" fill="none" stroke="%s" '
    'stroke-width="1.4" stroke-dasharray="5 4"/>' % GRN,
    '<path d="M240,86 A 36 36 0 0 0 262,101" fill="none" stroke="%s" '
    'stroke-width="1.2"/>' % DIM,
    '<text x="252" y="84" fill="%s" font-size="11">&#952;</text>' % DIM,
    '<text x="268" y="110" fill="%s" font-size="11">L = 1.0 m</text>' % HI,
    '<path d="M318,182 L318,214" stroke="%s" stroke-width="1.8"/>' % PNK,
    '<path d="M318,214 l-4,-9 l8,0 Z" fill="%s"/>' % PNK,
    '<text x="332" y="204" fill="%s" font-size="11">mg</text>' % PNK,
    '<text x="150" y="186" fill="%s" font-size="11">horizontal circle</text>'
    % GRN,
    '<text x="235" y="234" fill="%s" font-size="11" text-anchor="middle">'
    'the bob sweeps a horizontal circle at constant angular speed '
    '&#969; = 4.0 rad s&#8315;&#185;</text>' % DIM,
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'the string is light and inextensible; g = 9.81 m s&#8315;&#178;</text>' % DIM,
]))

# ================================================= 06 NAT catenary
f06 = svg(470, 252, ''.join([
    title(235, "cable hanging under its own weight"),
    '<path d="M110,66 L110,58" stroke="%s" stroke-width="2"/>' % AX,
    '<path d="M360,66 L360,58" stroke="%s" stroke-width="2"/>' % AX,
    '<path d="M92,58 L128,58" stroke="%s" stroke-width="2.6"/>' % AX,
    '<path d="M342,58 L378,58" stroke="%s" stroke-width="2.6"/>' % AX,
    # catenary y = a cosh(x/a), a=20, x in [-10,10] scaled
    '<path d="M110,66 C150,132 190,158 235,158 C280,158 320,132 360,66" '
    'fill="none" stroke="%s" stroke-width="2.8"/>' % CURVE,
    '<path d="M110,66 L360,66" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="5 3"/>' % DIM,
    '<path d="M235,66 L235,158" stroke="%s" stroke-width="1.6"/>' % HI,
    '<text x="248" y="116" fill="%s" font-size="11">sag</text>' % HI,
    '<text x="235" y="52" fill="%s" font-size="11" text-anchor="middle">'
    'span 2L = 20 m</text>' % DIM,
    '<path d="M110,80 L235,80" stroke="%s" stroke-width="1.2"/>' % DIM,
    '<path d="M110,80 l9,-4 l0,8 Z" fill="%s"/>' % DIM,
    '<path d="M235,80 l-9,-4 l0,8 Z" fill="%s"/>' % DIM,
    '<text x="172" y="94" fill="%s" font-size="10" text-anchor="middle">'
    'L = 10 m</text>' % DIM,
    '<circle cx="235" cy="158" r="4" fill="%s"/>' % CURVE,
    '<text x="235" y="180" fill="%s" font-size="10" text-anchor="middle">'
    'lowest point</text>' % CURVE,
    '<text x="235" y="212" fill="%s" font-size="11" text-anchor="middle">'
    'the cable hangs as y = a cosh(x/a) with a = 20 m, measured from the '
    'lowest point</text>' % DIM,
    '<text x="235" y="234" fill="%s" font-size="11" text-anchor="middle">'
    'the supports are at equal height</text>' % DIM,
]))

# ================================================= 07 MSQ Gibbs phenomenon
f07 = svg(470, 288, ''.join([
    title(235, "partial sums of the Fourier series of a square wave"),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F7["x0"], F7["ymid"], F7["x1"], F7["ymid"], AX),
    '<path d="M%.0f,%.1f L%.0f,%.1f" stroke="%s" stroke-width="1" '
    'stroke-dasharray="4 3"/>' % (F7["x0"], F7["y1"], F7["x1"], F7["y1"], DIM),
    '<path d="M%.0f,%.1f L%.0f,%.1f" stroke="%s" stroke-width="1" '
    'stroke-dasharray="4 3"/>' % (F7["x0"], F7["yov"], F7["x1"], F7["yov"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="4.5" '
    'stroke-opacity="0.55"/>' % (F7["sq"], TXT),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6"/>'
    % (F7["n3"], GRN),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8"/>'
    % (F7["n9"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6"/>'
    % (F7["n40"], CURVE),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="10" text-anchor="end">'
    'exact square wave (thick grey)</text>' % (F7["x1"] - 4, F7["y1"] + 22, TXT),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="10">overshoot</text>'
    % (F7["x0"] + 6, F7["yov"] - 6, PNK),
    '<text x="126" y="256" fill="%s" font-size="10">N = 3</text>' % GRN,
    '<text x="196" y="256" fill="%s" font-size="10">N = 9</text>' % HI,
    '<text x="266" y="256" fill="%s" font-size="10">N = 40</text>' % CURVE,
    '<text x="235" y="276" fill="%s" font-size="11" text-anchor="middle">'
    'more terms narrow the ripple but do not reduce its height</text>' % DIM,
]))

# ================================================= 08 NAT radius of convergence
f08 = svg(470, 252, ''.join([
    title(235, "singularities of f(z) = 1/(1 + z&#178;) in the complex plane"),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.3"/>'
    % (F8["cx"] - 96, F8["cy"], F8["cx"] + 190, F8["cy"], AX),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.3"/>'
    % (F8["cx"], F8["cy"] - 84, F8["cx"], F8["cy"] + 84, AX),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11">Re z</text>'
    % (F8["cx"] + 196, F8["cy"] + 4, DIM),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11">Im z</text>'
    % (F8["cx"] + 6, F8["cy"] - 90, DIM),
    '<circle cx="%.0f" cy="%.0f" r="%.1f" fill="%s" fill-opacity="0.08" '
    'stroke="%s" stroke-width="1.8" stroke-dasharray="6 4"/>'
    % (F8["ax"], F8["ay"], F8["R"], CURVE, CURVE),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.6"/>'
    % (F8["ax"], F8["ay"], F8["px"], F8["py"], HI),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'R</text>' % ((F8["ax"] + F8["px"]) / 2 + 12,
                  (F8["ay"] + F8["py"]) / 2 - 6, HI),
    '<circle cx="%.0f" cy="%.0f" r="5" fill="%s"/>' % (F8["px"], F8["py"], PNK),
    '<circle cx="%.0f" cy="%.0f" r="5" fill="%s"/>' % (F8["qx"], F8["qy"], PNK),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11">z = +i</text>'
    % (F8["px"] + 10, F8["py"] - 6, PNK),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11">z = -i</text>'
    % (F8["qx"] + 10, F8["qy"] + 14, PNK),
    '<circle cx="%.0f" cy="%.0f" r="4.6" fill="%s"/>' % (F8["ax"], F8["ay"], GRN),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'expansion point z = 2</text>' % (F8["ax"], F8["ay"] + 22, GRN),
    '<text x="235" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'the Taylor series of f about z = 2 converges inside the dashed disc</text>'
    % DIM,
]))

# ================================================= 09 MCQ Laplace relaxation
f09 = svg(470, 256, ''.join([
    title(235, "relaxation solution of Laplace's equation on a square grid"),
    ''.join('<path d="M%d,70 L%d,190" stroke="%s" stroke-width="1"/>'
            % (150 + 30 * i, 150 + 30 * i, BRD) for i in range(5)),
    ''.join('<path d="M150,%d L270,%d" stroke="%s" stroke-width="1"/>'
            % (70 + 30 * j, 70 + 30 * j, BRD) for j in range(5)),
    '<path d="M150,70 L270,70" stroke="%s" stroke-width="3"/>' % PNK,
    '<text x="210" y="60" fill="%s" font-size="11" text-anchor="middle">'
    'V = 100 V</text>' % PNK,
    '<path d="M150,190 L270,190" stroke="%s" stroke-width="3"/>' % CURVE,
    '<path d="M150,70 L150,190" stroke="%s" stroke-width="3"/>' % CURVE,
    '<path d="M270,70 L270,190" stroke="%s" stroke-width="3"/>' % CURVE,
    '<text x="210" y="206" fill="%s" font-size="11" text-anchor="middle">'
    'V = 0</text>' % CURVE,
    '<text x="138" y="134" fill="%s" font-size="11" text-anchor="end">'
    'V = 0</text>' % CURVE,
    '<text x="278" y="200" fill="%s" font-size="11">V = 0</text>' % CURVE,
    '<circle cx="210" cy="130" r="6" fill="%s"/>' % HI,
    '<text x="210" y="152" fill="%s" font-size="11" text-anchor="middle">'
    'P</text>' % HI,
    ''.join('<circle cx="%d" cy="%d" r="3" fill="%s"/>' % (x, y, DIM)
            for x, y in [(180, 130), (240, 130), (210, 100), (210, 160)]),
    '<text x="366" y="106" fill="%s" font-size="11" text-anchor="middle">'
    'the relaxation rule sets</text>' % DIM,
    '<text x="366" y="122" fill="%s" font-size="11" text-anchor="middle">'
    'each interior value to the</text>' % DIM,
    '<text x="366" y="138" fill="%s" font-size="11" text-anchor="middle">'
    'mean of its four</text>' % DIM,
    '<text x="366" y="154" fill="%s" font-size="11" text-anchor="middle">'
    'nearest neighbours</text>' % DIM,
    '<text x="235" y="236" fill="%s" font-size="11" text-anchor="middle">'
    'P is the centre of the square; the four marked dots are its '
    'neighbours</text>' % DIM,
]))

# ================================================= 10 NAT random walk
f10 = svg(470, 252, ''.join([
    title(235, "one-dimensional random walk"),
    '<path d="M60,150 L420,150" stroke="%s" stroke-width="1.8"/>' % AX,
    ''.join('<path d="M%d,144 L%d,156" stroke="%s" stroke-width="1.2"/>'
            % (60 + 40 * i, 60 + 40 * i, AX) for i in range(10)),
    '<circle cx="240" cy="150" r="5" fill="%s"/>' % HI,
    '<text x="240" y="172" fill="%s" font-size="11" text-anchor="middle">'
    'start</text>' % HI,
    # a few sample steps
    '<path d="M240,132 L280,132" stroke="%s" stroke-width="1.8"/>' % GRN,
    '<path d="M280,132 l-8,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<path d="M280,116 L240,116" stroke="%s" stroke-width="1.8"/>' % PNK,
    '<path d="M240,116 l8,-4 l0,8 Z" fill="%s"/>' % PNK,
    '<path d="M240,100 L280,100" stroke="%s" stroke-width="1.8"/>' % GRN,
    '<path d="M280,100 l-8,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<path d="M240,84 L280,84" stroke="%s" stroke-width="1.8"/>' % GRN,
    '<path d="M280,84 l-8,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<text x="300" y="88" fill="%s" font-size="10">right, probability '
    '1/2</text>' % GRN,
    '<text x="300" y="120" fill="%s" font-size="10">left, probability '
    '1/2</text>' % PNK,
    '<text x="118" y="182" fill="%s" font-size="10" text-anchor="middle">'
    'each step has length a = 1</text>' % DIM,
    '<text x="235" y="202" fill="%s" font-size="11" text-anchor="middle">'
    'the walker takes N = 100 independent steps, left or right with equal '
    'probability</text>' % DIM,
    '<text x="235" y="224" fill="%s" font-size="11" text-anchor="middle">'
    'successive steps are uncorrelated</text>' % DIM,
]))

# ================================================= 11 MSQ conformal map
f11 = svg(470, 240, ''.join([
    title(235, "the map w = z&#178; applied to a grid"),
    '<text x="%.0f" y="46" fill="%s" font-size="11" text-anchor="middle">'
    'z plane</text>' % (F11["zx"] + 30, DIM),
    '<text x="%.0f" y="46" fill="%s" font-size="11" text-anchor="middle">'
    'w plane</text>' % (F11["wx"] + 20, DIM),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F11["zx"] - 16, F11["zy"], F11["zx"] + 78, F11["zy"], AX),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F11["zx"], F11["zy"] + 16, F11["zx"], F11["zy"] - 78, AX),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="1.4"/>' % (ln, CURVE) for ln in F11["z"]),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F11["wx"] - 30, F11["wy"], F11["wx"] + 78, F11["wy"], AX),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F11["wx"], F11["wy"] + 30, F11["wx"], F11["wy"] - 78, AX),
    ''.join('<polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="1.4"/>' % (ln, HI) for ln in F11["w"]),
    '<path d="M216,132 L264,132" stroke="%s" stroke-width="2"/>' % GRN,
    '<path d="M264,132 l-9,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<text x="240" y="124" fill="%s" font-size="11" text-anchor="middle">'
    'w = z&#178;</text>' % GRN,
    '<text x="235" y="212" fill="%s" font-size="11" text-anchor="middle">'
    'a square grid in the first quadrant and its image under the map</text>'
    % DIM,
    '<text x="235" y="230" fill="%s" font-size="11" text-anchor="middle">'
    'the map is analytic everywhere; its derivative vanishes only at '
    'z = 0</text>' % DIM,
]))

# ================================================= 12 MCQ linear map
f12 = svg(470, 254, ''.join([
    title(235, "image of the unit square under a linear map"),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F12["ox"] - 40, F12["oy"], F12["ox"] + 240, F12["oy"], AX),
    '<path d="M%.0f,%.0f L%.0f,%.0f" stroke="%s" stroke-width="1.2"/>'
    % (F12["ox"], F12["oy"] + 30, F12["ox"], F12["oy"] - 140, AX),
    '<polygon points="%s" fill="%s" fill-opacity="0.22" stroke="%s" '
    'stroke-width="2"/>' % (F12["sq"], CURVE, CURVE),
    '<polygon points="%s" fill="%s" fill-opacity="0.14" stroke="%s" '
    'stroke-width="2"/>' % (F12["im"], HI, HI),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="end">'
    'unit square</text>' % (F12["ox"] - 6, F12["oy"] - 30, CURVE),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11">image</text>'
    % (F12["ox"] + 128, F12["oy"] - 96, HI),
    '<text x="%.0f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'O</text>' % (F12["ox"] - 12, F12["oy"] + 16, DIM),
    '<text x="235" y="222" fill="%s" font-size="12" text-anchor="middle">'
    'the map is x &#8594; Ax with A = [[2, 1], [1, 2]]</text>' % DIM,
    '<text x="235" y="242" fill="%s" font-size="11" text-anchor="middle">'
    'the drawing is not to scale; use the matrix, not the picture</text>'
    % DIM,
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
add("AF15-01", "classical", "rigid body", "NAT",
    r"A uniform solid billiard ball of radius $R$ rests on a table. It is "
    r"struck a sharp horizontal blow at a height $h$ ABOVE its centre, as "
    r"shown. For the ball to roll without slipping immediately after the "
    r"impact, with no frictional impulse required, the ratio $h/R$ must be",
    f01, "Cue striking a billiard ball a height h above its centre.",
    [], "0.38 to 0.42",
    r"Treat the blow as an impulse $J$ delivered horizontally. "
    r"Linear impulse gives the centre-of-mass speed: "
    r"$J = Mv$, so $v = J/M$. "
    r"Angular impulse about the CENTRE gives the spin, with moment arm $h$: "
    r"$Jh = I_{cm}\omega = \tfrac{2}{5}MR^{2}\omega$, so "
    r"$\omega = \dfrac{5Jh}{2MR^{2}}$. "
    r"Rolling without slipping requires $v = \omega R$: "
    r"$\dfrac{J}{M} = \dfrac{5Jh}{2MR^{2}}\cdot R = \dfrac{5Jh}{2MR}$. "
    r"The impulse and mass cancel, leaving "
    r"$1 = \dfrac{5h}{2R}$, hence "
    r"$\dfrac{h}{R} = \dfrac{2}{5} = 0.40$. "
    r"So the cue must strike at $0.4R$ above the centre, that is $1.4R$ above "
    r"the table. This height is called the CENTRE OF PERCUSSION for rolling, and "
    r"it is why a cue is held slightly above the ball's midline. "
    r"Trap 1: answering $1.4$, the height above the TABLE rather than above the "
    r"centre. The question asks for $h$ measured from the centre, as the figure "
    r"marks. "
    r"Trap 2: using $I = \tfrac{2}{3}MR^{2}$, the value for a hollow SHELL, "
    r"which gives $h/R = 2/3$. "
    r"Note that if $h$ is smaller the ball slides forward and friction acts "
    r"backwards; if larger it over-spins and friction acts forwards.",
    ["centre of percussion", "impulse", "rolling constraint", "moment of inertia"])

# ------------------------------------------------------------------- 02
add("AF15-02", "classical", "variational mechanics", "MSQ",
    r"A bead slides from rest at $A$ to $B$ without friction under gravity, "
    r"along either the cycloid or the straight chord shown. $B$ is at the "
    r"lowest point of the cycloid. Which statement(s) is/are CORRECT?",
    f02, "Cycloid and straight chord joining the same two points under gravity.",
    [r"The cycloid gives the shorter descent time, even though it is the longer "
     r"path",
     r"The straight chord is the shorter path but takes about $19\%$ longer",
     r"Both paths give the same arrival SPEED at $B$",
     r"The cycloid wins because gravity does more total work along it"],
    [0, 1, 2],
    r"Option A is correct: this is the brachistochrone result. The cycloid is "
    r"geometrically longer but drops the bead steeply at the start, building "
    r"speed early, and the time saved outweighs the extra distance. "
    r"Option B is correct, and the factor can be computed exactly here. For the "
    r"cycloid from cusp to lowest point the descent time is "
    r"$t_{c} = \pi\sqrt{a/g}$. "
    r"For the straight chord, the drop is $2a$ over a horizontal run $\pi a$, so "
    r"the length is $\ell = a\sqrt{\pi^{2}+4}$ and the acceleration along it is "
    r"$g(2a/\ell)$, giving "
    r"$t_{\ell} = \sqrt{2\ell/(g\cdot 2a/\ell)} "
    r"= \dfrac{a\sqrt{\pi^{2}+4}}{\sqrt{ga}}$. "
    r"The ratio is "
    r"$t_{\ell}/t_{c} = \sqrt{\pi^{2}+4}/\pi = 1.185$, so the chord takes about "
    r"$19\%$ longer. "
    r"Option C is correct. Both paths start at rest and end at the same depth, "
    r"and the constraint force does no work on a frictionless track, so energy "
    r"conservation gives $v = \sqrt{2g\,\Delta y}$ regardless of the route. Only "
    r"the TIME differs. "
    r"Option D is the trap. Gravity is conservative, so the work done depends "
    r"only on the height drop, which is identical for both paths. Equal work, "
    r"equal final speed, different time.",
    ["brachistochrone", "cycloid", "calculus of variations", "energy conservation"])

# ------------------------------------------------------------------- 03
add("AF15-03", "classical", "rotational dynamics", "NAT",
    r"In the Atwood machine shown, masses of $3.0$ kg and $2.0$ kg hang from a "
    r"light inextensible string passing over a uniform disc pulley of mass "
    r"$M = 1.0$ kg. The string does not slip and the bearing is frictionless. "
    r"The acceleration of the masses, in m s$^{-2}$, is",
    f03, "Atwood machine whose pulley is a uniform disc of finite mass.",
    [], "1.72 to 1.84",
    r"Because the pulley has mass, it must be given angular acceleration, so the "
    r"string tensions on the two sides are NOT equal. Write the three equations. "
    r"Heavy mass: $m_1g - T_1 = m_1a$. "
    r"Light mass: $T_2 - m_2g = m_2a$. "
    r"Pulley: $(T_1 - T_2)R = I\alpha$ with $I = \tfrac12 MR^{2}$ and "
    r"$\alpha = a/R$, which reduces to "
    r"$T_1 - T_2 = \tfrac12 Ma$. "
    r"Adding all three eliminates both tensions: "
    r"$(m_1 - m_2)g = \left(m_1 + m_2 + \tfrac{M}{2}\right)a$, "
    r"so "
    r"$a = \dfrac{(m_1-m_2)g}{m_1+m_2+M/2} "
    r"= \dfrac{(1.0)(9.81)}{3.0+2.0+0.5} = \dfrac{9.81}{5.5} = 1.78$ m s$^{-2}$. "
    r"The pulley therefore behaves like an extra $M/2 = 0.5$ kg of inertia, the "
    r"factor $1/2$ coming from $I = \tfrac12MR^{2}$. Note $R$ cancels entirely, "
    r"which is why the figure need not give it. "
    r"Trap 1: ignoring the pulley, giving $9.81/5.0 = 1.96$ m s$^{-2}$. "
    r"Trap 2: adding the full $M$ rather than $M/2$, giving $1.635$ m s$^{-2}$.",
    ["Atwood machine", "massive pulley", "rotational inertia", "unequal tensions"])

# ------------------------------------------------------------------- 04
add("AF15-04", "classical", "nonlinear dynamics", "MSQ",
    r"The figure shows the potential $V(x) = -x^{2}/2 + x^{4}/4$ and the "
    r"corresponding phase portrait in the $(x, p)$ plane, for unit mass. Which "
    r"statement(s) is/are CORRECT?",
    f04, "Double-well potential with its phase portrait and separatrix.",
    [r"Every orbit encircles both wells, since the potential is symmetric",
     r"There are three equilibria, at $x = 0$ and $x = \pm 1$",
     r"The origin is an unstable saddle point; $x = \pm 1$ are stable centres",
     r"The separatrix is the orbit of energy $E = 0$, which passes through the "
     r"origin"],
    [1, 2, 3],
    r"Equilibria are the stationary points of $V$: "
    r"$V'(x) = -x + x^{3} = x(x^{2}-1) = 0$, giving $x = 0, \pm1$. Option B is "
    r"correct. "
    r"Stability follows from the second derivative, "
    r"$V''(x) = -1 + 3x^{2}$. "
    r"At $x = 0$, $V'' = -1 < 0$, a maximum, so the origin is an UNSTABLE saddle "
    r"in the phase plane. At $x = \pm1$, $V'' = +2 > 0$, minima, so those are "
    r"stable centres surrounded by closed orbits. Option C is correct, and the "
    r"figure shows exactly this: small loops about each minimum. "
    r"Option D is correct. The well depth is $V(\pm1) = -1/4$ and the barrier top "
    r"is $V(0) = 0$, so the orbit with exactly $E = 0$ is the one that just "
    r"reaches the saddle. That figure-of-eight curve is the separatrix, drawn "
    r"heavier in the phase portrait, and it divides trapped from untrapped "
    r"motion. "
    r"Option A is the trap. Orbits with $-1/4 < E < 0$ are confined to ONE well "
    r"and cannot cross the barrier; only orbits with $E > 0$ have enough energy "
    r"to encircle both. Symmetry of the potential does not imply that every "
    r"trajectory respects it, and indeed the low-energy orbits break it "
    r"spontaneously.",
    ["double well", "phase portrait", "separatrix", "stability"])

# ------------------------------------------------------------------- 05
add("AF15-05", "classical", "circular motion", "MCQ",
    r"A conical pendulum of length $L = 1.0$ m sweeps a horizontal circle at "
    r"constant angular speed $\omega = 4.0$ rad s$^{-1}$, as shown. Taking "
    r"$g = 9.81$ m s$^{-2}$, the half-angle $\theta$ between the string and the "
    r"vertical is closest to",
    f05, "Conical pendulum sweeping a horizontal circle.",
    [r"$52^\circ$", r"$38^\circ$", r"$60^\circ$", r"$26^\circ$"], 0,
    r"Resolve the string tension $T$. Vertically it must support the weight: "
    r"$T\cos\theta = mg$. "
    r"Horizontally it supplies the centripetal force for a circle of radius "
    r"$r = L\sin\theta$: "
    r"$T\sin\theta = m\omega^{2}r = m\omega^{2}L\sin\theta$. "
    r"The second equation gives $T = m\omega^{2}L$ directly, since $\sin\theta$ "
    r"cancels. Substituting into the first, "
    r"$\cos\theta = \dfrac{g}{\omega^{2}L} = \dfrac{9.81}{16.0 \times 1.0} "
    r"= 0.613$, "
    r"so $\theta = \arccos(0.613) = 52.2^\circ$, which is Option A. "
    r"Option B, $38^\circ$, is the complement, from taking the arcsine instead of "
    r"the arccosine. "
    r"Option C is wrong; $60^\circ$ would require $\omega^{2}L = 2g$, that is "
    r"$\omega = 4.43$ rad s$^{-1}$. "
    r"Option D is wrong, corresponding to $\arccos$ of the reciprocal. "
    r"A structural check worth making: $\cos\theta = g/(\omega^{2}L)$ can only be "
    r"satisfied if $\omega^{2}L > g$, that is $\omega > 3.13$ rad s$^{-1}$ here. "
    r"Below that critical rate no conical motion exists and the bob simply hangs "
    r"vertically. At $4.0$ rad s$^{-1}$ we are just above threshold, which is why "
    r"the angle is moderate rather than close to $90^\circ$.",
    ["conical pendulum", "centripetal force", "circular motion", "threshold rate"])

# ------------------------------------------------------------------- 06
add("AF15-06", "classical", "statics", "NAT",
    r"A uniform flexible cable hangs between two supports at equal height, "
    r"spanning $2L = 20$ m, taking the catenary shape $y = a\cosh(x/a)$ measured "
    r"from its lowest point, with $a = 20$ m. The SAG at the centre, in metres, "
    r"is",
    f06, "Cable hanging as a catenary between two level supports.",
    [], "2.45 to 2.65",
    r"With the lowest point at $x = 0$, the height of the cable above that point "
    r"is "
    r"$s(x) = a\cosh(x/a) - a = a\left[\cosh(x/a) - 1\right]$. "
    r"The sag is this quantity evaluated at the support, $x = L = 10$ m: "
    r"$s = 20\left[\cosh(0.5) - 1\right]$. "
    r"Now $\cosh(0.5) = \tfrac12(e^{0.5} + e^{-0.5}) "
    r"= \tfrac12(1.64872 + 0.60653) = 1.12763$. "
    r"Hence "
    r"$s = 20 \times 0.12763 = 2.553$ m. "
    r"Trap 1: forgetting to subtract $a$, which gives $22.55$ m, the height above "
    r"the DIRECTRIX rather than the sag. "
    r"Trap 2: using the parabolic approximation $s \approx L^{2}/(2a) = 2.50$ m. "
    r"That is the shallow-sag limit, obtained from the first term of the "
    r"expansion $\cosh u \approx 1 + u^{2}/2$, and here it is low by $2.1\%$. "
    r"Since the question specifies the exact catenary, the tolerance band "
    r"deliberately excludes it. "
    r"A useful related fact: the tension at the support exceeds that at the "
    r"lowest point by exactly the factor $\cosh(L/a) = 1.128$, so a shallower "
    r"cable is a more tightly stressed one.",
    ["catenary", "hyperbolic cosine", "sag", "parabolic approximation"])

# ------------------------------------------------------------------- 07
add("AF15-07", "mathphys", "Fourier analysis", "MSQ",
    r"The figure shows partial sums of the Fourier series of a square wave for "
    r"$N = 3$, $9$ and $40$ terms. Which statement(s) is/are CORRECT?",
    f07, "Fourier partial sums of a square wave showing the Gibbs overshoot.",
    [r"The overshoot near the jump does not shrink as $N$ increases",
     r"The overshoot approaches about $9\%$ of the total jump",
     r"The ripple becomes narrower as $N$ increases, so the series converges in "
     r"the mean-square sense",
     r"With enough terms the overshoot can be made arbitrarily small"],
    [0, 1, 2],
    r"This is the Gibbs phenomenon. "
    r"Option A is correct and Option D is the trap. As $N$ grows the overshoot "
    r"MOVES closer to the discontinuity and becomes narrower, but its HEIGHT "
    r"tends to a fixed nonzero limit. Adding terms never removes it. "
    r"Option B is correct. The limiting peak value of the partial sum is "
    r"$\dfrac{2}{\pi}\,\mathrm{Si}(\pi) = \dfrac{2}{\pi}(1.85194) = 1.17898$ "
    r"times the half-jump, an overshoot of $17.9\%$ of the HALF-jump. Since the "
    r"full jump is twice the half-jump, that is $8.95\%$ of the total jump, the "
    r"familiar '9 percent' figure. Both descriptions appear in textbooks, so read "
    r"carefully which one is meant; this option specifies the total jump. "
    r"Option C is correct and is the resolution of the paradox. The overshoot "
    r"occupies a shrinking interval, so its contribution to "
    r"$\int|f - S_N|^{2}$ tends to zero. The series converges in the "
    r"mean-square sense and at every point of continuity, but NOT uniformly "
    r"across the jump.",
    ["Gibbs phenomenon", "Fourier series", "convergence", "square wave"])

# ------------------------------------------------------------------- 08
add("AF15-08", "mathphys", "complex analysis", "NAT",
    r"The function $f(z) = \dfrac{1}{1+z^{2}}$ has simple poles at $z = \pm i$, "
    r"marked in the figure. Its Taylor series about the point $z = 2$ converges "
    r"inside a disc centred there. The radius of convergence of that series is",
    f08, "Poles of 1/(1+z^2) and the disc of convergence about z = 2.",
    [], "2.20 to 2.27",
    r"The radius of convergence of a Taylor series equals the distance from the "
    r"expansion point to the NEAREST singularity in the complex plane. This is "
    r"true even when the function looks perfectly well behaved along the real "
    r"axis, which is the whole lesson of the problem. "
    r"The singularities are the zeros of $1 + z^{2}$, namely $z = +i$ and "
    r"$z = -i$. The expansion point is $z = 2$, that is the point $(2, 0)$. "
    r"The distance to either pole is the same by symmetry: "
    r"$|2 - i| = \sqrt{2^{2} + (-1)^{2}} = \sqrt{5} = 2.236$. "
    r"So $R = \sqrt{5} \approx 2.24$. "
    r"Trap 1: answering $2$, the distance to the origin, or $1$, the distance "
    r"from the ORIGIN to a pole. The expansion point is $z = 2$, not $z = 0$. "
    r"Trap 2: looking only along the real axis, where $f$ is smooth and bounded "
    r"everywhere, and concluding the series converges for all real $x$. It does "
    r"not: the real Taylor series about $x = 2$ diverges for "
    r"$|x - 2| > \sqrt5$, and the reason is invisible without going into the "
    r"complex plane. "
    r"The classic illustration is $1/(1+x^{2})$ about $x = 0$, which has $R = 1$ "
    r"despite the function being perfectly smooth on the whole real line.",
    ["radius of convergence", "complex singularities", "Taylor series", "poles"])

# ------------------------------------------------------------------- 09
add("AF15-09", "mathphys", "boundary value problems", "MCQ",
    r"The figure shows a square grid used to solve Laplace's equation by "
    r"relaxation. The top edge is held at $100$ V and the other three edges at "
    r"$0$ V. Using the relaxation rule that each interior point equals the mean "
    r"of its four nearest neighbours, the converged potential at the CENTRE "
    r"point $P$ is",
    f09, "Square relaxation grid with one edge at 100 V and three at 0 V.",
    [r"$25$ V", r"$50$ V", r"$33$ V", r"$100/\pi$ V"], 0,
    r"The elegant route is symmetry, not iteration. Consider four separate "
    r"problems, each with a DIFFERENT single edge at $100$ V and the other three "
    r"at $0$ V. By the rotational symmetry of the square, the centre value is "
    r"the same number $V_c$ in all four. "
    r"Laplace's equation is linear, so superposing all four gives a problem with "
    r"ALL edges at $100$ V. That configuration has the trivial solution "
    r"$V \equiv 100$ everywhere, in particular $100$ V at the centre. "
    r"Therefore "
    r"$4V_c = 100$, giving $V_c = 25$ V, which is Option A. "
    r"Direct relaxation confirms it: iterating the four-point average on a "
    r"$5\times5$ grid converges to exactly $25.000$ V at the centre. "
    r"Option B is wrong: $50$ V would be the average of the hot and cold edges, "
    r"which is the answer for a ONE-dimensional problem between two plates, not "
    r"for a square with three cold sides. "
    r"Option C is wrong, being $100/3$, as if only three edges mattered. "
    r"Option D is wrong; $100/\pi$ has no basis here, though transcendental "
    r"constants do appear in the full Fourier-series solution at other points. "
    r"Note the mean-value property at work: the centre value is the average over "
    r"the boundary, and the hot edge occupies one quarter of it.",
    ["Laplace equation", "relaxation method", "mean value property", "superposition"])

# ------------------------------------------------------------------- 10
add("AF15-10", "mathphys", "statistics", "NAT",
    r"A walker takes $N = 100$ independent steps on a line, each of length "
    r"$a = 1$, moving left or right with equal probability, as sketched. The "
    r"root-mean-square displacement from the origin after the $100$ steps is",
    f10, "One-dimensional random walk with equal left and right probabilities.",
    [], "9.5 to 10.5",
    r"Let the displacement be $x = \sum_{i=1}^{N} s_i$ with each "
    r"$s_i = \pm a$ equally likely. "
    r"The mean vanishes by symmetry: $\langle s_i\rangle = 0$, so "
    r"$\langle x\rangle = 0$. The walker has no preferred direction. "
    r"For the mean square, expand: "
    r"$\langle x^{2}\rangle = \sum_i \langle s_i^{2}\rangle "
    r"+ \sum_{i\neq j}\langle s_is_j\rangle$. "
    r"Each $s_i^{2} = a^{2}$ with certainty, giving $Na^{2}$. The cross terms "
    r"vanish because distinct steps are INDEPENDENT, so "
    r"$\langle s_is_j\rangle = \langle s_i\rangle\langle s_j\rangle = 0$. "
    r"Hence "
    r"$\langle x^{2}\rangle = Na^{2}$ and "
    r"$x_{\text{rms}} = \sqrt{N}\,a = \sqrt{100} = 10$. "
    r"Trap 1: answering $0$. That is the MEAN displacement, not the "
    r"root-mean-square. The question asks for the typical distance, which is "
    r"nonzero precisely because $x^{2}$ cannot cancel. "
    r"Trap 2: answering $100$, which is $Na$, the total path LENGTH travelled. "
    r"The walker covers $100$ units of ground but ends up only about $10$ from "
    r"the start. "
    r"This $\sqrt{N}$ law is the same one behind diffusion, "
    r"$\langle x^{2}\rangle = 2Dt$, and behind the $\sqrt{N}$ counting "
    r"uncertainty in radioactive decay.",
    ["random walk", "root mean square", "independence", "square-root law"])

# ------------------------------------------------------------------- 11
add("AF15-11", "mathphys", "complex analysis", "MSQ",
    r"The figure shows a square grid in the first quadrant of the $z$ plane and "
    r"its image under the analytic map $w = z^{2}$. Which statement(s) is/are "
    r"CORRECT?",
    f11, "A square grid and its image under the conformal map w = z squared.",
    [r"Away from the origin the map preserves angles between intersecting "
     r"curves",
     r"The map doubles the argument of $z$, so the quadrant opens into a "
     r"half-plane",
     r"Angles are preserved at every point including $z = 0$, since the map is "
     r"analytic everywhere",
     r"A small element of area is scaled by $|2z|^{2}$"],
    [0, 1, 3],
    r"An analytic map is conformal wherever its derivative is nonzero. "
    r"Option A is correct: for $w = z^{2}$, $dw/dz = 2z$, which is nonzero away "
    r"from the origin, so the image of the orthogonal grid meets at right angles "
    r"everywhere it is drawn, as the figure shows. "
    r"Option B is correct. Writing $z = re^{i\phi}$ gives "
    r"$w = r^{2}e^{2i\phi}$, so radii double their angle. The quadrant "
    r"$0 < \phi < \pi/2$ maps onto $0 < 2\phi < \pi$, the upper half-plane. "
    r"Option D is correct. A conformal map scales lengths locally by "
    r"$|f'(z)| = |2z|$, so areas scale by the squared modulus, "
    r"$|f'(z)|^{2} = |2z|^{2} = 4|z|^{2}$. This is exactly the Jacobian "
    r"determinant of the underlying real map. "
    r"Option C is the trap. Analyticity alone is not enough: conformality fails "
    r"wherever $f'(z) = 0$, and here $f'(0) = 0$. At the origin angles are "
    r"DOUBLED rather than preserved, which is precisely why the right angle of "
    r"the quadrant becomes the straight angle of the half-plane. Such a point is "
    r"called a critical point of the map.",
    ["conformal map", "analytic function", "critical point", "Jacobian"])

# ------------------------------------------------------------------- 12
add("AF15-12", "mathphys", "linear algebra", "MCQ",
    r"The unit square is mapped by the linear transformation "
    r"$\mathbf{x}\mapsto A\mathbf{x}$ with "
    r"$A = \begin{pmatrix} 2 & 1 \\ 1 & 2\end{pmatrix}$, as sketched. The AREA "
    r"of the image parallelogram is",
    f12, "Unit square and its image under a 2x2 linear map.",
    [r"$3$", r"$4$", r"$\sqrt{3}$", r"$5$"], 0,
    r"A linear map multiplies every area by the absolute value of its "
    r"determinant. "
    r"$\det A = (2)(2) - (1)(1) = 4 - 1 = 3$. "
    r"The unit square has area $1$, so the image has area "
    r"$|\det A| \times 1 = 3$, which is Option A. "
    r"Option B is wrong: $4$ is the TRACE, $2 + 2$. The trace gives the sum of "
    r"the eigenvalues and controls stability, not area; confusing the two is the "
    r"intended trap. "
    r"Option C is wrong, being $\sqrt{\det A}$, which would be the LINEAR scale "
    r"factor if the map were an isotropic dilation, but this map is not. "
    r"Option D is wrong; $5$ is the sum of squares of a row. "
    r"A cross-check via eigenvalues: solving "
    r"$\det(A - \lambda I) = (2-\lambda)^{2} - 1 = 0$ gives $\lambda = 1$ and "
    r"$\lambda = 3$, with eigenvectors $(1,-1)$ and $(1,1)$. The map leaves the "
    r"antidiagonal direction unchanged and stretches the diagonal direction by "
    r"$3$. The area factor is the PRODUCT of eigenvalues, "
    r"$1 \times 3 = 3$, agreeing with the determinant, while their SUM is the "
    r"trace $4$. That contrast is the point of the question.",
    ["determinant", "area scaling", "eigenvalues", "linear map"])

assert len(Q) == 12, len(Q)

# --------------------------------------------------------------- permute MCQs
# order[i] names the SOURCE option that moves into new slot i
PERMS = {5: "CABD", 9: "BCAD", 12: "DBCA"}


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
from collections import Counter
cnt = Counter(m for m in msq_false if m)
assert max(cnt.values()) <= 2, "MSQ false options cluster: %s" % cnt

lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1
print("lane mix:", lanes)
assert lanes == {"classical": 6, "mathphys": 6}, lanes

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
    "id": "pf-apex-fig-15",
    "label": "APEX FIGURES XV - Classical & Mathematical Physics (GATE level)",
    "series": "APEX-FIG",
    "stage": "F15",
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
       "window.FORGE_BANKS[\"pf-apex-fig-15\"] = "
       + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
path = "/home/user/paperforge-bank-apex-fig15.js"
io.open(path, "w", encoding="utf-8").write(out)
print("wrote %s (%d bytes)" % (path, len(out.encode("utf-8"))))
