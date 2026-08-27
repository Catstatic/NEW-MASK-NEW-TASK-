#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig14.js  --  APEX FIGURES XIV
Thermodynamics (4) + electromagnetism (4) + solid state (4).

Curves in F1/F3/F4/F6/F11/F12 are computed in numpy from the real functions
(Brayton isobars, Newton exponential, Einstein and Debye integrals, damped RLC
ringdown, Curie-Weiss lines, resistivity curves) and cached in
/tmp/fig14_geom.json.
"""
import io
import json
import re

G = json.load(open("/tmp/fig14_geom.json"))

BG, BRD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PNK = "#9ad7a8", "#ff8aa0"
AX = "#8aa0b5"
FONT = "ui-sans-serif,system-ui,sans-serif"

F1, F3, F4 = G["F1"], G["F3"], G["F4"]
F6, F11, F12 = G["F6"], G["F11"], G["F12"]


def svg(w, h, body):
    return ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" '
            'font-family="%s">'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s" stroke="%s"/>'
            '%s</svg>') % (w, h, FONT, w, h, BG, BRD, body)


def title(x, t):
    return ('<text x="%d" y="20" fill="%s" font-size="13" '
            'text-anchor="middle">%s</text>' % (x, TXT, t))


# ================================================= 01 NAT Brayton on T-s
f01 = svg(470, 252, ''.join([
    title(235, "Brayton cycle on the temperature-entropy plane"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L452,%.0f"/>' % (F1["x0"], F1["y0"], F1["y0"]),
    '<path d="M%.0f,%.0f L%.0f,48"/></g>' % (F1["x0"], F1["y0"], F1["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F1["hi"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F1["lo"], CURVE),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4"/>'
    % (F1["x1"], F1["y1"], F1["x2"], F1["y2"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4"/>'
    % (F1["x3"], F1["y3"], F1["x4"], F1["y4"], HI),
    ''.join('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (F1[a], F1[b], TXT)
            for a, b in (("x1", "y1"), ("x2", "y2"), ("x3", "y3"), ("x4", "y4"))),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">1</text>'
    % (F1["x1"] - 15, F1["y1"] + 14, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">2</text>'
    % (F1["x2"] - 15, F1["y2"] - 4, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">3</text>'
    % (F1["x3"] + 8, F1["y3"] - 2, TXT),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="12">4</text>'
    % (F1["x4"] + 8, F1["y4"] + 6, TXT),
    '<text x="196" y="76" fill="%s" font-size="11">high-pressure isobar</text>'
    % PNK,
    '<text x="212" y="186" fill="%s" font-size="11">low-pressure isobar</text>'
    % CURVE,
    '<text x="%.1f" y="%.1f" fill="%s" font-size="10" text-anchor="end">'
    'isentropic</text>' % (F1["x3"] - 8, F1["y3"] + 46, HI),
    '<text x="275" y="238" fill="%s" font-size="12" text-anchor="middle">'
    'entropy s</text>' % DIM,
    '<text x="28" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 28,126)" text-anchor="middle">'
    'temperature T</text>' % DIM,
]))

# ================================================= 02 MSQ cascade engines
f02 = svg(470, 258, ''.join([
    title(235, "two Carnot engines in cascade"),
    '<rect x="70" y="46" width="330" height="26" fill="%s" fill-opacity="0.24" '
    'stroke="%s" stroke-width="1.4"/>' % (PNK, PNK),
    '<text x="235" y="64" fill="%s" font-size="11" text-anchor="middle">'
    'hot reservoir  T&#8321; = 800 K</text>' % PNK,
    '<rect x="70" y="116" width="330" height="26" fill="%s" '
    'fill-opacity="0.20" stroke="%s" stroke-width="1.4"/>' % (HI, HI),
    '<text x="235" y="134" fill="%s" font-size="11" text-anchor="middle">'
    'intermediate reservoir  T&#8322; = ?</text>' % HI,
    '<rect x="70" y="186" width="330" height="26" fill="%s" '
    'fill-opacity="0.22" stroke="%s" stroke-width="1.4"/>' % (CURVE, CURVE),
    '<text x="235" y="204" fill="%s" font-size="11" text-anchor="middle">'
    'cold reservoir  T&#8323; = 200 K</text>' % CURVE,
    '<circle cx="150" cy="94" r="17" fill="none" stroke="%s" '
    'stroke-width="1.8"/>' % GRN,
    '<text x="150" y="98" fill="%s" font-size="11" text-anchor="middle">'
    'E&#8321;</text>' % GRN,
    '<circle cx="150" cy="164" r="17" fill="none" stroke="%s" '
    'stroke-width="1.8"/>' % GRN,
    '<text x="150" y="168" fill="%s" font-size="11" text-anchor="middle">'
    'E&#8322;</text>' % GRN,
    '<path d="M150,72 L150,77" stroke="%s" stroke-width="2"/>' % DIM,
    '<path d="M150,111 L150,116" stroke="%s" stroke-width="2"/>' % DIM,
    '<path d="M150,142 L150,147" stroke="%s" stroke-width="2"/>' % DIM,
    '<path d="M150,181 L150,186" stroke="%s" stroke-width="2"/>' % DIM,
    '<path d="M167,94 L232,94" stroke="%s" stroke-width="2"/>' % GRN,
    '<path d="M232,94 l-9,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<text x="248" y="98" fill="%s" font-size="11">W&#8321;</text>' % GRN,
    '<path d="M167,164 L232,164" stroke="%s" stroke-width="2"/>' % GRN,
    '<path d="M232,164 l-9,-4 l0,8 Z" fill="%s"/>' % GRN,
    '<text x="248" y="168" fill="%s" font-size="11">W&#8322;</text>' % GRN,
    '<text x="235" y="234" fill="%s" font-size="11" text-anchor="middle">'
    'all the heat rejected by E&#8321; is taken in by E&#8322;</text>' % DIM,
    '<text x="235" y="250" fill="%s" font-size="11" text-anchor="middle">'
    'T&#8322; is chosen so that the two engines have EQUAL efficiency</text>' % DIM,
]))

# ================================================= 03 NAT Newton cooling
f03 = svg(470, 250, ''.join([
    title(235, "cooling of a body in a constant-temperature room"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F3["x0"], F3["y0"], F3["y0"]),
    '<path d="M%.0f,%.0f L%.0f,50"/></g>' % (F3["x0"], F3["y0"], F3["x0"]),
    '<path d="M%.0f,%.1f L450,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % (F3["x0"], F3["yamb"], F3["yamb"], GRN),
    '<text x="404" y="%.1f" fill="%s" font-size="11">room 20 &#176;C</text>'
    % (F3["yamb"] - 8, GRN),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F3["curve"], CURVE),
    '<circle cx="%.0f" cy="%.1f" r="4.2" fill="%s"/>'
    % (F3["x0"], F3["y90"], HI),
    '<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>'
    % (F3["t10"], F3["y60"], HI),
    '<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="1.1" '
    'stroke-dasharray="4 3"/>' % (F3["t10"], F3["y60"], F3["t10"], F3["y0"], HI),
    '<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '10 min</text>' % (F3["t10"], F3["y0"] + 16, HI),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '90</text>' % (F3["x0"] - 6, F3["y90"] + 4, DIM),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '60</text>' % (F3["x0"] - 6, F3["y60"] + 4, DIM),
    '<text x="%.0f" y="%.1f" fill="%s" font-size="11" text-anchor="end">'
    '40</text>' % (F3["x0"] - 6, F3["y40"] + 4, DIM),
    '<text x="275" y="236" fill="%s" font-size="12" text-anchor="middle">'
    'time (minutes)</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'temperature (&#176;C)</text>' % DIM,
]))

# ================================================= 04 MSQ Einstein vs Debye
f04 = svg(470, 252, ''.join([
    title(235, "lattice heat capacity: Einstein and Debye models"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F4["x0"], F4["y0"], F4["y0"]),
    '<path d="M%.0f,%.0f L%.0f,50"/></g>' % (F4["x0"], F4["y0"], F4["x0"]),
    '<path d="M%.0f,%.1f L450,%.1f" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="5 3"/>' % (F4["x0"], F4["ydp"], F4["ydp"], HI),
    '<text x="404" y="%.1f" fill="%s" font-size="11" text-anchor="middle">'
    '3R</text>' % (F4["ydp"] - 8, HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F4["deb"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
    % (F4["ein"], PNK),
    '<text x="210" y="86" fill="%s" font-size="11">Debye</text>' % CURVE,
    '<text x="268" y="150" fill="%s" font-size="11">Einstein</text>' % PNK,
    '<text x="275" y="238" fill="%s" font-size="12" text-anchor="middle">'
    'reduced temperature T/&#920;</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'molar heat capacity</text>' % DIM,
]))

# ================================================= 05 MCQ Fresnel slab
f05 = svg(470, 250, ''.join([
    title(235, "light passing through a glass slab at normal incidence"),
    '<rect x="190" y="60" width="96" height="140" fill="%s" '
    'fill-opacity="0.16" stroke="%s" stroke-width="1.6"/>' % (CURVE, CURVE),
    '<text x="238" y="52" fill="%s" font-size="11" text-anchor="middle">'
    'glass n = 1.5</text>' % CURVE,
    '<path d="M60,120 L188,120" stroke="%s" stroke-width="2.6"/>' % HI,
    '<path d="M188,120 l-10,-4 l0,9 Z" fill="%s"/>' % HI,
    '<text x="66" y="110" fill="%s" font-size="11">incident, intensity '
    'I&#8320;</text>' % HI,
    '<path d="M190,120 L286,120" stroke="%s" stroke-width="2.2" '
    'stroke-dasharray="6 4"/>' % DIM,
    '<path d="M288,120 L420,120" stroke="%s" stroke-width="2.6"/>' % GRN,
    '<path d="M420,120 l-10,-4 l0,9 Z" fill="%s"/>' % GRN,
    '<text x="356" y="110" fill="%s" font-size="11" text-anchor="middle">'
    'transmitted</text>' % GRN,
    '<path d="M186,132 L96,166" stroke="%s" stroke-width="2"/>' % PNK,
    '<path d="M96,166 l9,1 l-3,-9 Z" fill="%s"/>' % PNK,
    '<text x="112" y="184" fill="%s" font-size="11">reflected at</text>' % PNK,
    '<text x="112" y="198" fill="%s" font-size="11">the front face</text>' % PNK,
    '<path d="M290,132 L360,168" stroke="%s" stroke-width="2"/>' % PNK,
    '<path d="M360,168 l-9,0 l3,-9 Z" fill="%s"/>' % PNK,
    '<text x="372" y="180" fill="%s" font-size="11" text-anchor="middle">'
    'and the back face</text>' % PNK,
    '<text x="235" y="228" fill="%s" font-size="11" text-anchor="middle">'
    'the glass itself does not absorb; ignore multiple internal '
    'reflections</text>' % DIM,
    '<text x="235" y="244" fill="%s" font-size="11" text-anchor="middle">'
    'surrounding medium is air, n = 1.00</text>' % DIM,
]))

# ================================================= 06 NAT RLC ringdown
f06 = svg(470, 250, ''.join([
    title(235, "free ringdown of a series RLC circuit"),
    '<path d="M%.0f,%.1f L448,%.1f" stroke="%s" stroke-width="1.3"/>'
    % (F6["x0"], F6["ymid"], F6["ymid"], AX),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="5 3"/>' % (F6["env"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="5 3"/>' % (F6["envn"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>'
    % (F6["curve"], CURVE),
    '<text x="330" y="76" fill="%s" font-size="11">decay envelope</text>' % HI,
    '<text x="275" y="222" fill="%s" font-size="11" text-anchor="middle">'
    'L = 10 mH, C = 100 nF, R = 50 &#937;</text>' % DIM,
    '<text x="275" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'capacitor charged, then the switch is closed at t = 0</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'capacitor voltage</text>' % DIM,
]))

# ================================================= 07 MCQ coaxial line
f07 = svg(470, 258, ''.join([
    title(235, "cross-section of an air-filled coaxial cable"),
    '<circle cx="200" cy="132" r="86" fill="none" stroke="%s" '
    'stroke-width="2.2"/>' % CURVE,
    '<circle cx="200" cy="132" r="29" fill="%s" fill-opacity="0.45" '
    'stroke="%s" stroke-width="2"/>' % (HI, HI),
    '<circle cx="200" cy="132" r="86" fill="%s" fill-opacity="0.05"/>' % CURVE,
    '<path d="M200,132 L229,132" stroke="%s" stroke-width="1.8"/>' % TXT,
    '<text x="212" y="126" fill="%s" font-size="11">a</text>' % TXT,
    '<path d="M200,132 L200,46" stroke="%s" stroke-width="1.8"/>' % TXT,
    '<text x="207" y="80" fill="%s" font-size="11">b</text>' % TXT,
    '<text x="330" y="196" fill="%s" font-size="11" text-anchor="middle">'
    'current I flows in the inner conductor</text>' % HI,
    '<text x="330" y="86" fill="%s" font-size="11">outer conductor</text>'
    % CURVE,
    '<text x="330" y="176" fill="%s" font-size="11">inner conductor</text>' % HI,
    '<path d="M326,90 L286,104" stroke="%s" stroke-width="1.2"/>' % CURVE,
    '<path d="M326,172 L232,150" stroke="%s" stroke-width="1.2"/>' % HI,
    '<text x="235" y="236" fill="%s" font-size="11" text-anchor="middle">'
    'a = 1.0 mm, b = 3.0 mm, dielectric is air</text>' % DIM,
    '<text x="235" y="252" fill="%s" font-size="11" text-anchor="middle">'
    'the region between the conductors carries the fields</text>' % DIM,
]))

# ================================================= 08 MSQ magnetic dipole
f08 = svg(470, 258, ''.join([
    title(235, "current loop in a uniform magnetic field"),
    '<g stroke="%s" stroke-width="1.6">' % CURVE,
    ''.join('<path d="M70,%d L410,%d"/>' % (y, y) for y in (58, 92, 126, 160, 194)),
    '</g>',
    '<g fill="%s">' % CURVE,
    ''.join('<path d="M410,%d l-9,-4 l0,8 Z"/>' % y
            for y in (58, 92, 126, 160, 194)),
    '</g>',
    '<text x="82" y="46" fill="%s" font-size="11">uniform B</text>' % CURVE,
    '<ellipse cx="235" cy="126" rx="30" ry="60" fill="%s" fill-opacity="0.16" '
    'stroke="%s" stroke-width="2.4" transform="rotate(28 235,126)"/>'
    % (HI, HI),
    '<path d="M235,126 L292,90" stroke="%s" stroke-width="2.4"/>' % GRN,
    '<path d="M292,90 l-4,9 l9,-2 Z" fill="%s"/>' % GRN,
    '<text x="300" y="86" fill="%s" font-size="11">m</text>' % GRN,
    '<path d="M235,126 L299,126" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="4 3"/>' % DIM,
    '<path d="M281.0,126.0 A 46 46 0 0 0 273.9,101.4" fill="none" '
    'stroke="%s" stroke-width="1.3"/>' % DIM,
    '<text x="296" y="113" fill="%s" font-size="11">&#952;</text>' % DIM,
    '<text x="235" y="222" fill="%s" font-size="11" text-anchor="middle">'
    'rigid planar loop, magnetic moment m = 0.5 A m&#178;, B = 0.2 T</text>' % DIM,
    '<text x="235" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'the loop may rotate freely but cannot translate</text>' % DIM,
    '<text x="235" y="254" fill="%s" font-size="11" text-anchor="middle">'
    '&#952; is the angle between m and B</text>' % DIM,
]))

# ================================================= 09 NAT Hall angle
f09 = svg(470, 256, ''.join([
    title(235, "Hall geometry in a doped semiconductor bar"),
    '<rect x="110" y="86" width="250" height="86" fill="%s" '
    'fill-opacity="0.14" stroke="%s" stroke-width="1.8"/>' % (CURVE, CURVE),
    '<path d="M56,129 L110,129" stroke="%s" stroke-width="2.6"/>' % HI,
    '<path d="M360,129 L414,129" stroke="%s" stroke-width="2.6"/>' % HI,
    '<path d="M414,129 l-10,-4 l0,9 Z" fill="%s"/>' % HI,
    '<text x="58" y="112" fill="%s" font-size="11">current I</text>' % HI,
    '<g stroke="%s" stroke-width="1.4" fill="none">' % GRN,
    ''.join('<circle cx="%d" cy="%d" r="7"/>' % (x, y)
            for x, y in [(160, 108), (235, 108), (310, 108),
                         (160, 150), (235, 150), (310, 150)]),
    '</g>',
    '<g fill="%s">' % GRN,
    ''.join('<circle cx="%d" cy="%d" r="2.2"/>' % (x, y)
            for x, y in [(160, 108), (235, 108), (310, 108),
                         (160, 150), (235, 150), (310, 150)]),
    '</g>',
    '<text x="235" y="68" fill="%s" font-size="11" text-anchor="middle">'
    'B = 0.80 T out of the page</text>' % GRN,
    '<path d="M124,178 L124,196" stroke="%s" stroke-width="1.6"/>' % PNK,
    '<path d="M346,178 L346,196" stroke="%s" stroke-width="1.6"/>' % PNK,
    '<text x="235" y="204" fill="%s" font-size="10" text-anchor="middle">'
    'Hall voltage measured across the bar</text>' % PNK,
    '<text x="235" y="226" fill="%s" font-size="11" text-anchor="middle">'
    'electron mobility &#956; = 0.25 m&#178; V&#8315;&#185; s&#8315;&#185;</text>'
    % DIM,
    '<text x="235" y="244" fill="%s" font-size="11" text-anchor="middle">'
    'the total current direction inside the bar tilts away from the applied '
    'field</text>' % DIM,
]))

# ================================================= 10 MCQ Einstein relation
f10 = svg(470, 250, ''.join([
    title(235, "diffusion and drift of carriers in a semiconductor"),
    '<rect x="90" y="70" width="290" height="96" fill="%s" '
    'fill-opacity="0.10" stroke="%s" stroke-width="1.6"/>' % (CURVE, AX),
    # carrier gradient: dense at left, sparse at right
    ''.join('<circle cx="%d" cy="%d" r="3.4" fill="%s"/>' % (x, y, CURVE)
            for x, y in [(104, 88), (112, 118), (106, 148), (126, 100),
                         (122, 136), (140, 84), (144, 122), (138, 156),
                         (162, 104), (166, 140), (186, 92), (192, 130),
                         (216, 112), (244, 138), (272, 100), (306, 126),
                         (344, 108)]),
    '<path d="M120,182 L340,182" stroke="%s" stroke-width="2"/>' % HI,
    '<path d="M340,182 l-10,-4 l0,9 Z" fill="%s"/>' % HI,
    '<text x="230" y="200" fill="%s" font-size="11" text-anchor="middle">'
    'net diffusion, from high to low concentration</text>' % HI,
    '<text x="112" y="60" fill="%s" font-size="11">high n</text>' % CURVE,
    '<text x="352" y="60" fill="%s" font-size="11">low n</text>' % CURVE,
    '<text x="235" y="224" fill="%s" font-size="11" text-anchor="middle">'
    'electron mobility &#956; = 0.135 m&#178; V&#8315;&#185; s&#8315;&#185;, '
    'temperature 300 K</text>' % DIM,
    '<text x="235" y="240" fill="%s" font-size="11" text-anchor="middle">'
    'the same scattering governs both drift and diffusion</text>' % DIM,
]))

# ================================================= 11 MSQ Curie-Weiss
f11 = svg(470, 250, ''.join([
    title(235, "inverse susceptibility of three magnetic materials"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F11["x0"], F11["y0"], F11["y0"]),
    '<path d="M%.0f,%.0f L%.0f,50"/></g>' % (F11["x0"], F11["y0"], F11["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F11["para"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F11["ferro"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
    % (F11["anti"], CURVE),
    '<circle cx="%.1f" cy="%.0f" r="4.2" fill="%s"/>'
    % (F11["xTc"], F11["y0"], PNK),
    '<text x="%.1f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    '&#920; &gt; 0</text>' % (F11["xTc"] + 6, F11["y0"] + 16, PNK),
    '<text x="330" y="96" fill="%s" font-size="11">antiferro</text>' % CURVE,
    '<text x="330" y="132" fill="%s" font-size="11">para</text>' % HI,
    '<text x="330" y="176" fill="%s" font-size="11">ferro</text>' % PNK,
    '<text x="275" y="234" fill="%s" font-size="12" text-anchor="middle">'
    'temperature T</text>' % DIM,
    '<text x="26" y="124" fill="%s" font-size="12" '
    'transform="rotate(-90 26,124)" text-anchor="middle">'
    'inverse susceptibility 1/&#967;</text>' % DIM,
]))

# ================================================= 12 MSQ resistivity curves
f12 = svg(470, 254, ''.join([
    title(235, "resistivity versus temperature for three solids"),
    '<g stroke="%s" stroke-width="1.4" fill="none">' % AX,
    '<path d="M%.0f,%.0f L450,%.0f"/>' % (F12["x0"], F12["y0"], F12["y0"]),
    '<path d="M%.0f,%.0f L%.0f,50"/></g>' % (F12["x0"], F12["y0"], F12["x0"]),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F12["sem"], PNK),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F12["met"], HI),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F12["sup"], CURVE),
    '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>'
    % (F12["supflat"], CURVE),
    '<circle cx="%.1f" cy="%.0f" r="4.2" fill="%s"/>'
    % (F12["xTc"], F12["y0"], CURVE),
    '<text x="%.1f" y="%.0f" fill="%s" font-size="11" text-anchor="middle">'
    'T_c</text>' % (F12["xTc"], F12["y0"] + 16, CURVE),
    '<text x="212" y="72" fill="%s" font-size="11">semiconductor</text>' % PNK,
    '<text x="392" y="146" fill="%s" font-size="11" text-anchor="middle">'
    'metal</text>' % HI,
    '<text x="150" y="150" fill="%s" font-size="11">superconductor</text>'
    % CURVE,
    '<path d="M186,154 L214,186" stroke="%s" stroke-width="1.1"/>' % CURVE,
    '<text x="275" y="238" fill="%s" font-size="12" text-anchor="middle">'
    'temperature T (K)</text>' % DIM,
    '<text x="26" y="126" fill="%s" font-size="12" '
    'transform="rotate(-90 26,126)" text-anchor="middle">'
    'resistivity &#961;</text>' % DIM,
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
add("AF14-01", "thermo", "cycles", "NAT",
    r"The figure is an ideal air-standard Brayton cycle on the $T$-$s$ plane: "
    r"isentropic compression $1\to2$, constant-pressure heat addition "
    r"$2\to3$, isentropic expansion $3\to4$ and constant-pressure heat "
    r"rejection $4\to1$. The pressure ratio is $r_p = p_2/p_1 = 8$ and "
    r"$\gamma = 1.4$. The thermal efficiency, expressed as a PERCENTAGE, is",
    f01, "Brayton cycle drawn on the temperature-entropy plane.",
    [], "43.5 to 46.0",
    r"For the ideal Brayton cycle the efficiency depends only on the pressure "
    r"ratio: "
    r"$\eta = 1 - r_p^{-(\gamma-1)/\gamma}$. "
    r"The exponent is $\dfrac{\gamma-1}{\gamma} = \dfrac{0.4}{1.4} = 0.2857$. "
    r"So $r_p^{0.2857} = 8^{0.2857} = 1.8114$, and "
    r"$\eta = 1 - \dfrac{1}{1.8114} = 1 - 0.5520 = 0.448$, that is $44.8\%$. "
    r"To see where this comes from, note the isentropic relations give "
    r"$T_2/T_1 = T_3/T_4 = r_p^{(\gamma-1)/\gamma}$. Heat in is "
    r"$c_p(T_3-T_2)$ and heat out is $c_p(T_4-T_1)$, so "
    r"$\eta = 1 - \dfrac{T_4-T_1}{T_3-T_2} = 1 - \dfrac{T_1}{T_2}$ after "
    r"factoring, which is the result above. "
    r"Trap 1: using the OTTO formula $1 - r^{-(\gamma-1)}$ with $r_p$ in place "
    r"of a volume ratio, giving $56.5\%$. The Brayton exponent carries the extra "
    r"division by $\gamma$ because the cycle is specified by a PRESSURE ratio, "
    r"not a volume ratio. "
    r"Trap 2: writing $1 - 1/r_p = 87.5\%$. "
    r"Note the efficiency is independent of the peak temperature $T_3$, which is "
    r"why the figure does not need to give it.",
    ["Brayton cycle", "pressure ratio", "isentropic", "gas turbine"])

# ------------------------------------------------------------------- 02
add("AF14-02", "thermo", "second law", "MSQ",
    r"Two Carnot engines operate in cascade as shown, between $T_1 = 800$ K and "
    r"$T_3 = 200$ K, with all the heat rejected by the first engine absorbed by "
    r"the second. The intermediate temperature $T_2$ is chosen so that the two "
    r"engines have EQUAL efficiency. Which statement(s) is/are CORRECT?",
    f02, "Two Carnot engines in cascade sharing an intermediate reservoir.",
    [r"$T_2 = 400$ K, the geometric mean of $T_1$ and $T_3$",
     r"Each engine has efficiency $50\%$",
     r"$T_2 = 500$ K, the arithmetic mean of $T_1$ and $T_3$",
     r"The combined efficiency equals that of a single Carnot engine between "
     r"$T_1$ and $T_3$"],
    [0, 1, 3],
    r"Equal efficiencies means "
    r"$1 - \dfrac{T_2}{T_1} = 1 - \dfrac{T_3}{T_2}$, hence "
    r"$\dfrac{T_2}{T_1} = \dfrac{T_3}{T_2}$ and $T_2^{2} = T_1T_3$. "
    r"So $T_2 = \sqrt{800 \times 200} = \sqrt{160000} = 400$ K, the GEOMETRIC "
    r"mean. Option A is correct and Option C is the trap: the arithmetic mean "
    r"$500$ K would give efficiencies of $37.5\%$ and $60\%$, which are not "
    r"equal. "
    r"Option B is correct: each engine then has "
    r"$\eta = 1 - 400/800 = 1 - 200/400 = 0.50$. "
    r"Option D is correct, and it holds for ANY intermediate temperature, not "
    r"just this one. Writing the cascade as a single device, the fraction of "
    r"heat surviving to the cold sink is "
    r"$(1-\eta_1)(1-\eta_2) = \dfrac{T_2}{T_1}\cdot\dfrac{T_3}{T_2} "
    r"= \dfrac{T_3}{T_1}$, "
    r"so $\eta_{\text{total}} = 1 - T_3/T_1 = 1 - 200/800 = 0.75$, exactly the "
    r"single-stage Carnot value. Here $1-(0.5)(0.5) = 0.75$ confirms it. "
    r"Cascading reversible engines therefore buys no extra efficiency, which is "
    r"a direct consequence of the second law.",
    ["Carnot cascade", "geometric mean", "second law", "combined efficiency"])

# ------------------------------------------------------------------- 03
add("AF14-03", "thermo", "heat transfer", "NAT",
    r"A body initially at $90\,{}^\circ$C cools in a room held at "
    r"$20\,{}^\circ$C, following Newton's law of cooling. The figure shows that "
    r"it reaches $60\,{}^\circ$C after $10$ minutes. The FURTHER time, in "
    r"minutes, needed for it to cool from $60\,{}^\circ$C to $40\,{}^\circ$C is",
    f03, "Exponential cooling curve approaching room temperature.",
    [], "11.9 to 12.9",
    r"Newton's law gives an exponential approach to the ambient temperature: "
    r"$T(t) - T_a = (T_0 - T_a)e^{-kt}$, "
    r"so it is the EXCESS temperature that decays exponentially, not $T$ itself. "
    r"From the first stage, the excess falls from $70$ K to $40$ K in $10$ min: "
    r"$e^{-10k} = 40/70$, so "
    r"$k = \dfrac{1}{10}\ln\dfrac{70}{40} = 0.05596$ min$^{-1}$. "
    r"For the second stage the excess must fall from $40$ K to $20$ K: "
    r"$\Delta t = \dfrac{1}{k}\ln\dfrac{40}{20} = \dfrac{0.6931}{0.05596} "
    r"= 12.39$ min. "
    r"Trap 1: assuming a constant cooling RATE. The first $30$ K took $10$ min, "
    r"so a linear guess gives $20 \times 10/30 = 6.7$ min. That is far too "
    r"short, because the body cools more slowly as it approaches the room "
    r"temperature. "
    r"Trap 2: computing the total time from $90\,{}^\circ$C, which is $22.4$ min, "
    r"and forgetting to subtract the $10$ min already elapsed. "
    r"A useful check: each halving of the EXCESS takes the same time, "
    r"$\ln 2/k = 12.4$ min, and $40$ K to $20$ K is exactly one halving.",
    ["Newton cooling", "exponential decay", "excess temperature", "half-life"])

# ------------------------------------------------------------------- 04
add("AF14-04", "solid", "lattice heat capacity", "MSQ",
    r"The figure compares the Einstein and Debye predictions for the molar "
    r"lattice heat capacity, plotted against reduced temperature. Which "
    r"statement(s) is/are CORRECT?",
    f04, "Einstein and Debye heat capacities versus reduced temperature.",
    [r"Both models approach the Dulong-Petit value $3R$ at high temperature",
     r"At low temperature the Debye curve lies ABOVE the Einstein curve",
     r"The Einstein model fails at low temperature because it predicts an "
     r"exponential fall instead of the observed $T^{3}$ law",
     r"The Debye model treats every oscillator as having the same frequency"],
    [0, 1, 2],
    r"Option A is correct. At high temperature both models must reproduce "
    r"classical equipartition, giving $C \to 3R = 24.9$ J mol$^{-1}$ K$^{-1}$, "
    r"and the figure shows both curves flattening onto the dashed $3R$ line. "
    r"Option C is correct and is the historical failure of the Einstein model. "
    r"With a single frequency $\omega_E$, the heat capacity carries a Boltzmann "
    r"factor: "
    r"$C \propto \left(\dfrac{\Theta_E}{T}\right)^{2}"
    r"e^{-\Theta_E/T}$ as $T \to 0$, "
    r"which dies away far too fast. The Debye model instead allows acoustic "
    r"modes of arbitrarily low frequency, and integrating over them gives "
    r"$C \propto T^{3}$, matching experiment. "
    r"Option B is correct and follows directly: a power law beats an exponential "
    r"at small $T$, so the Debye curve sits above. Evaluating both at "
    r"$T/\Theta = 0.1$ gives a ratio of about $18$, clearly visible in the "
    r"figure. "
    r"Option D is the trap, and it describes the EINSTEIN model. Debye's whole "
    r"contribution was to replace the single frequency with a spectrum of "
    r"elastic waves, $g(\omega) \propto \omega^{2}$, cut off at $\omega_D$ so "
    r"that the total number of modes equals $3N$.",
    ["Einstein model", "Debye model", "Dulong-Petit", "low-temperature limit"])

# ------------------------------------------------------------------- 05
add("AF14-05", "em", "optics of interfaces", "MCQ",
    r"Light of intensity $I_0$ falls at NORMAL incidence on a non-absorbing "
    r"glass slab of refractive index $1.5$ in air, as shown. Counting the "
    r"reflection losses at BOTH surfaces but ignoring multiple internal "
    r"reflections, the fraction of $I_0$ that emerges is closest to",
    f05, "Normal-incidence transmission through a glass slab with two surfaces.",
    [r"$0.92$", r"$0.96$", r"$0.98$", r"$0.85$"], 0,
    r"At normal incidence the Fresnel reflectance is "
    r"$R = \left(\dfrac{n_2-n_1}{n_2+n_1}\right)^{2}$. "
    r"For air to glass, "
    r"$R = \left(\dfrac{1.5-1.0}{1.5+1.0}\right)^{2} "
    r"= \left(\dfrac{0.5}{2.5}\right)^{2} = 0.04$, "
    r"the familiar $4\%$ loss per surface. "
    r"The transmittance of one surface is $1 - R = 0.96$. The beam crosses TWO "
    r"surfaces, air-to-glass and then glass-to-air, and the reflectance is the "
    r"same at both because the formula is symmetric under exchange of $n_1$ and "
    r"$n_2$. "
    r"Hence the emerging fraction is "
    r"$(1-R)^{2} = 0.96^{2} = 0.9216 \approx 0.92$, which is Option A: about "
    r"$8\%$ is lost overall. "
    r"Option B is wrong because it counts only one surface. "
    r"Option C is wrong because it uses $R = 0.02$, which comes from forgetting "
    r"to square the amplitude ratio; $R$ is a ratio of INTENSITIES, so the "
    r"amplitude coefficient $0.2$ must be squared. "
    r"Option D is wrong; it is roughly what you would get from four surfaces. "
    r"This $4\%$ per surface is exactly why camera lenses with many elements "
    r"need anti-reflection coatings.",
    ["Fresnel reflectance", "normal incidence", "two surfaces", "anti-reflection"])

# ------------------------------------------------------------------- 06
add("AF14-06", "em", "circuits", "NAT",
    r"The figure shows the free ringdown of a series RLC circuit with "
    r"$L = 10$ mH, $C = 100$ nF and $R = 50\,\Omega$, after a charged capacitor "
    r"is connected across the coil at $t = 0$. The quality factor $Q$ of the "
    r"circuit is",
    f06, "Damped oscillatory ringdown of a series RLC circuit.",
    [], "6.0 to 6.6",
    r"For a series RLC circuit the quality factor is "
    r"$Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}$. "
    r"Compute the characteristic impedance first: "
    r"$\sqrt{L/C} = \sqrt{\dfrac{10\times10^{-3}}{100\times10^{-9}}} "
    r"= \sqrt{10^{5}} = 316.2\,\Omega$. "
    r"Then $Q = 316.2/50 = 6.32$. "
    r"Equivalently $Q = \omega_0 L/R$ with "
    r"$\omega_0 = 1/\sqrt{LC} = 3.162\times10^{4}$ rad s$^{-1}$, giving "
    r"$Q = (3.162\times10^{4})(10^{-2})/50 = 6.32$, the same value. "
    r"The resonant frequency is $f_0 = \omega_0/2\pi = 5033$ Hz. "
    r"Consistency with the figure: the circuit is underdamped because "
    r"$R < 2\sqrt{L/C} = 632\,\Omega$, so oscillations are visible, and the "
    r"number of cycles before the envelope falls to $1/e$ is about "
    r"$Q/\pi \approx 2$, which matches the drawn decay. "
    r"Trap 1: using $Q = R\sqrt{C/L}$, the reciprocal, giving $0.158$. That form "
    r"is the quality factor of a PARALLEL RLC circuit. "
    r"Trap 2: forgetting the square root and computing $L/(RC)$.",
    ["quality factor", "series RLC", "damped oscillation", "characteristic impedance"])

# ------------------------------------------------------------------- 07
add("AF14-07", "em", "transmission lines", "MCQ",
    r"The figure is the cross-section of an air-filled coaxial cable with inner "
    r"radius $a = 1.0$ mm and outer radius $b = 3.0$ mm. Using "
    r"$C' = 2\pi\varepsilon_0/\ln(b/a)$ and "
    r"$L' = (\mu_0/2\pi)\ln(b/a)$ per unit length, the characteristic impedance "
    r"$Z_0 = \sqrt{L'/C'}$ is closest to",
    f07, "Cross-section of an air-filled coaxial cable.",
    [r"$66\,\Omega$", r"$50\,\Omega$", r"$120\,\Omega$", r"$33\,\Omega$"], 0,
    r"Form the ratio before putting in numbers, because most factors cancel: "
    r"$\dfrac{L'}{C'} = \dfrac{(\mu_0/2\pi)\ln(b/a)}"
    r"{2\pi\varepsilon_0/\ln(b/a)} "
    r"= \dfrac{\mu_0}{4\pi^{2}\varepsilon_0}\left[\ln\dfrac{b}{a}\right]^{2}$. "
    r"Taking the square root, "
    r"$Z_0 = \dfrac{1}{2\pi}\sqrt{\dfrac{\mu_0}{\varepsilon_0}}"
    r"\ln\dfrac{b}{a} = \dfrac{377}{2\pi}\ln\dfrac{b}{a} "
    r"= 60\ln\dfrac{b}{a}\ \Omega$, "
    r"using the impedance of free space $\sqrt{\mu_0/\varepsilon_0} = 377\,\Omega$. "
    r"With $b/a = 3$, $\ln 3 = 1.0986$, so "
    r"$Z_0 = 60 \times 1.0986 = 65.9\,\Omega$, about $66\,\Omega$, which is "
    r"Option A. "
    r"Option B is wrong: $50\,\Omega$ is the industry standard, but it requires "
    r"$b/a = e^{50/60} = 2.30$, not 3. Choosing the familiar number instead of "
    r"computing is the trap here. "
    r"Option C is wrong because it omits the factor $2\pi$, and Option D is "
    r"wrong because it inverts the ratio. "
    r"As a check, $1/\sqrt{L'C'} = c$ exactly for an air line, confirming the "
    r"expressions are mutually consistent.",
    ["coaxial cable", "characteristic impedance", "per-unit-length parameters",
     "free-space impedance"])

# ------------------------------------------------------------------- 08
add("AF14-08", "em", "magnetostatics", "MSQ",
    r"A rigid planar current loop of magnetic moment $m = 0.5$ A m$^{2}$ sits "
    r"in a uniform field $B = 0.2$ T, free to rotate but not to translate, as "
    r"shown. Which statement(s) is/are CORRECT?",
    f08, "Current loop of moment m at angle theta in a uniform magnetic field.",
    [r"The torque is greatest when $\mathbf{m}$ is parallel to $\mathbf{B}$",
     r"The maximum torque on the loop is $0.10$ N m",
     r"The net force on the loop is zero because the field is uniform",
     r"The work needed to turn the loop from aligned to anti-aligned is "
     r"$0.20$ J"],
    [1, 2, 3],
    r"The torque on a magnetic dipole is "
    r"$\boldsymbol{\tau} = \mathbf{m}\times\mathbf{B}$, of magnitude "
    r"$mB\sin\theta$. "
    r"Option B is correct: the maximum occurs at $\theta = 90^\circ$ and equals "
    r"$mB = 0.5 \times 0.2 = 0.10$ N m. "
    r"Option A is the trap. At $\theta = 0$ the moment is parallel to the field, "
    r"$\sin\theta = 0$, and the torque VANISHES; that is the stable equilibrium, "
    r"not the maximum. "
    r"Option C is correct. The net force is "
    r"$\mathbf{F} = \nabla(\mathbf{m}\cdot\mathbf{B})$, which vanishes when $B$ "
    r"is uniform. A uniform field therefore turns a dipole but never drags it, "
    r"which is why compass needles rotate rather than fly north. "
    r"Option D is correct. The orientation energy is "
    r"$U = -\mathbf{m}\cdot\mathbf{B} = -mB\cos\theta$, so turning from "
    r"$\theta = 0$ to $\theta = 180^\circ$ costs "
    r"$\Delta U = (+mB) - (-mB) = 2mB = 2 \times 0.10 = 0.20$ J. "
    r"Note the factor 2, easily lost by computing only $mB$.",
    ["magnetic dipole", "torque", "orientation energy", "uniform field"])

# ------------------------------------------------------------------- 09
add("AF14-09", "solid", "transport", "NAT",
    r"In the Hall bar shown, a magnetic field $B = 0.80$ T is applied "
    r"perpendicular to a current-carrying doped semiconductor whose electron "
    r"mobility is $\mu = 0.25$ m$^{2}$ V$^{-1}$ s$^{-1}$. The Hall angle, "
    r"defined by $\tan\theta_H = \mu B$, in DEGREES, is",
    f09, "Hall bar with current, perpendicular field and Hall voltage contacts.",
    [], "10.8 to 11.8",
    r"The Hall angle measures how far the total current density is rotated away "
    r"from the applied electric field by the magnetic force. It is set by the "
    r"product of mobility and field: "
    r"$\tan\theta_H = \mu B = 0.25 \times 0.80 = 0.20$. "
    r"Hence "
    r"$\theta_H = \arctan(0.20) = 11.31^\circ$. "
    r"The physical content is worth stating. In steady state the transverse "
    r"Hall field balances the magnetic force on the carriers, and the ratio of "
    r"the transverse to the longitudinal field is exactly "
    r"$E_y/E_x = \mu B = \omega_c\tau$, "
    r"the number of radians a carrier turns between collisions. So $\mu B = 0.2$ "
    r"means each electron completes only about $0.03$ of a cyclotron orbit "
    r"before scattering: this is the weak-field regime. "
    r"Trap 1: reporting $0.20$, the tangent, instead of the angle. The question "
    r"asks for degrees. "
    r"Trap 2: computing $\arcsin(0.2) = 11.54^\circ$ rather than the arctangent; "
    r"the two are close here, which is why the tolerance band matters. "
    r"Trap 3: treating $\mu B$ as dimensionless only by accident. Check: "
    r"m$^{2}$ V$^{-1}$ s$^{-1}$ times T gives V s m$^{-2}$ times m$^{2}$ "
    r"V$^{-1}$ s$^{-1}$, which is indeed dimensionless.",
    ["Hall angle", "mobility", "cyclotron frequency", "weak-field transport"])

# ------------------------------------------------------------------- 10
add("AF14-10", "solid", "semiconductors", "MCQ",
    r"Electrons in the semiconductor of the figure have mobility "
    r"$\mu = 0.135$ m$^{2}$ V$^{-1}$ s$^{-1}$ at $300$ K. Using the Einstein "
    r"relation $D/\mu = k_BT/q$ with $k_BT/q = 0.02585$ V, the diffusion "
    r"coefficient $D$, in cm$^{2}$ s$^{-1}$, is closest to",
    f10, "Carrier concentration gradient driving diffusion in a semiconductor.",
    [r"$35$", r"$3.5$", r"$350$", r"$5.2$"], 0,
    r"The Einstein relation links diffusion to drift because both are limited by "
    r"the same scattering: "
    r"$D = \mu\,\dfrac{k_BT}{q} = 0.135 \times 0.02585 "
    r"= 3.49\times10^{-3}$ m$^{2}$ s$^{-1}$. "
    r"The answer is requested in cm$^{2}$ s$^{-1}$, and since "
    r"$1$ m$^{2} = 10^{4}$ cm$^{2}$, "
    r"$D = 3.49\times10^{-3} \times 10^{4} = 34.9$ cm$^{2}$ s$^{-1}$, about "
    r"$35$, which is Option A. "
    r"Option B is wrong by a factor of ten and is what you get from a slipped "
    r"decimal in the unit conversion; this is the intended trap, since the "
    r"quantity is naturally computed in SI but always quoted in CGS. "
    r"Option C is wrong by the reciprocal conversion, multiplying by $10^{5}$. "
    r"Option D is wrong because it uses $k_BT$ in eV as though it were volts "
    r"divided by an extra factor. "
    r"The thermal voltage $k_BT/q = 25.85$ mV at room temperature is worth "
    r"memorising: it also sets the $60$ mV/decade slope of a diode "
    r"characteristic and the $kT/q$ term in the Shockley equation.",
    ["Einstein relation", "diffusion coefficient", "mobility", "thermal voltage"])

# ------------------------------------------------------------------- 11
add("AF14-11", "solid", "magnetism", "MSQ",
    r"The figure shows the inverse magnetic susceptibility $1/\chi$ against "
    r"temperature for three materials, all with the same Curie constant. Which "
    r"statement(s) is/are CORRECT?",
    f11, "Inverse susceptibility versus temperature for para-, ferro- and antiferromagnets.",
    [r"The line through the origin is a simple paramagnet obeying the Curie law",
     r"The line intercepting the positive $T$ axis is a ferromagnet above its "
     r"Curie temperature",
     r"The line whose extrapolation meets the temperature axis at a NEGATIVE "
     r"value is an antiferromagnet",
     r"Below the ordering temperature all three curves continue as straight "
     r"lines"],
    [0, 1, 2],
    r"The Curie-Weiss law is "
    r"$\chi = \dfrac{C}{T-\Theta}$, so "
    r"$\dfrac{1}{\chi} = \dfrac{T-\Theta}{C}$. "
    r"Plotted against $T$ this is a straight line of slope $1/C$ whose intercept "
    r"on the temperature axis is $\Theta$. Since all three materials share the "
    r"same $C$, the three lines are parallel and differ only in $\Theta$, "
    r"exactly as drawn. "
    r"Option A is correct: $\Theta = 0$ gives $\chi = C/T$, the Curie law of "
    r"non-interacting moments, and the line passes through the origin. "
    r"Option B is correct: $\Theta > 0$ signals ferromagnetic exchange, and "
    r"$\chi$ diverges as $T \to \Theta^{+}$, which is why the line meets the "
    r"axis at a positive temperature. "
    r"Option C is correct: $\Theta < 0$ means antiferromagnetic coupling, so the "
    r"extrapolated intercept is negative even though the material orders at a "
    r"positive Neel temperature. "
    r"Option D is the trap. Curie-Weiss behaviour is a HIGH-temperature "
    r"paramagnetic result. Below the ordering temperature the material develops "
    r"spontaneous order, $\chi$ is no longer a simple function of $T$, and the "
    r"straight lines do not continue.",
    ["Curie-Weiss law", "susceptibility", "ferromagnetism", "antiferromagnetism"])

# ------------------------------------------------------------------- 12
add("AF14-12", "solid", "transport", "MSQ",
    r"The figure shows resistivity against temperature for three solids: a "
    r"metal, a semiconductor and a superconductor. Which statement(s) is/are "
    r"CORRECT?",
    f12, "Resistivity versus temperature for a metal, a semiconductor and a superconductor.",
    [r"The metal's resistivity rises with temperature because phonon scattering "
     r"increases",
     r"A metal cooled towards absolute zero must reach exactly zero resistivity",
     r"The semiconductor's resistivity falls with temperature because carriers "
     r"are thermally excited across the gap",
     r"The superconductor's resistivity is exactly zero below $T_c$, not merely "
     r"very small"],
    [0, 2, 3],
    r"Option A is correct. In a metal the carrier density is essentially fixed, "
    r"so the temperature dependence comes entirely from scattering. Above the "
    r"Debye temperature the phonon population grows linearly with $T$, giving "
    r"$\rho \propto T$, the straight rise in the figure. "
    r"Option C is correct. In a semiconductor the opposite factor dominates: the "
    r"carrier concentration rises as "
    r"$n \propto e^{-E_g/2k_BT}$, "
    r"which overwhelms the weaker mobility decrease, so $\rho$ falls "
    r"exponentially as the sample warms. The competition between these two "
    r"mechanisms is the whole distinction between a metal and a semiconductor. "
    r"Option D is correct. Persistent-current experiments bound the "
    r"superconducting resistivity below any measurable value; it is a distinct "
    r"thermodynamic phase, not an extrapolation. "
    r"Option B is the trap. A real metal saturates at a finite RESIDUAL "
    r"resistivity set by impurities and lattice defects, which do not freeze out "
    r"with temperature. Matthiessen's rule states this as "
    r"$\rho = \rho_{\text{imp}} + \rho_{\text{ph}}(T)$, "
    r"and only the second term vanishes at $T = 0$. The figure shows the metal "
    r"levelling off at a nonzero value, in contrast to the superconductor "
    r"dropping to identically zero.",
    ["resistivity", "phonon scattering", "residual resistivity", "Matthiessen's rule"])

assert len(Q) == 12, len(Q)

# --------------------------------------------------------------- permute MCQs
# order[i] names the SOURCE option that moves into new slot i
PERMS = {5: "CABD", 7: "BCAD", 10: "DBCA"}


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
assert tally == {"NAT": 4, "MSQ": 5, "MCQ": 3}, tally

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
assert lanes == {"thermo": 3, "solid": 5, "em": 4}, lanes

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
    "id": "pf-apex-fig-14",
    "label": "APEX FIGURES XIV - Thermal, EM & Solid State (GATE level)",
    "series": "APEX-FIG",
    "stage": "F14",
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
       "window.FORGE_BANKS[\"pf-apex-fig-14\"] = "
       + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
path = "/home/user/paperforge-bank-apex-fig14.js"
io.open(path, "w", encoding="utf-8").write(out)
print("wrote %s (%d bytes)" % (path, len(out.encode("utf-8"))))
