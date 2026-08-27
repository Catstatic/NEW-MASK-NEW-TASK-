#!/usr/bin/env python3
"""Emit the six fig-17 SVGs from the cached geometry.

Fleet palette and the standard root header (no height:auto -- that makes
cairosvg render a zero-height blank).
"""
import json
import xml.etree.ElementTree as ET

BG = "#0b1118"
BORDER = "#2a3a4c"
INK = "#e6edf3"
INK2 = "#b6c2cf"
CURVE = "#7ec8ff"
HI = "#e3bd6e"
GREEN = "#9ad7a8"
PINK = "#ff8aa0"
AXIS = "#8aa0b5"

G = json.load(open("/tmp/fig17_geom.json"))


def head(h, title):
    assert len(title) <= 640 // 7, "title too long: %d chars" % len(title)
    return (
        '<svg viewBox="0 0 640 %d" xmlns="http://www.w3.org/2000/svg" '
        'font-family="ui-sans-serif,system-ui,sans-serif">'
        '<rect x="0" y="0" width="640" height="%d" fill="%s"/>'
        '<rect x="0.5" y="0.5" width="639" height="%d" fill="none" stroke="%s"/>'
        '<text x="320" y="24" fill="%s" font-size="14" font-weight="600" '
        'text-anchor="middle">%s</text>' % (h, h, BG, h - 1, BORDER, INK, title)
    )


def txt(x, y, s, fill=INK2, size=11, anchor="middle", weight="400"):
    return ('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" text-anchor="%s" '
            'font-weight="%s">%s</text>' % (x, y, fill, size, anchor, weight, s))


def line(x1, y1, x2, y2, stroke=AXIS, w=1.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" '
            'stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, stroke, w, d))


def pl(pts, stroke, w=2.2, dash=None, op=1.0):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.1f" '
            'stroke-opacity="%.2f"%s/>' % (pts, stroke, w, op, d))


def dot(x, y, r=4.0, fill=HI):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, fill)


OUT = {}

# ------------------------------------------------------------------- F1
f = G["f1"]
s = [head(348, "Minkowski diagram: boosted frame at beta = 0.6")]
s.append(pl(f["axes"]["x"], AXIS, 1.4))
s.append(pl(f["axes"]["ct"], AXIS, 1.4))
s.append(pl(f["light_p"], HI, 1.6, dash="5 4", op=0.9))
s.append(pl(f["ctp"], GREEN, 2.0))
s.append(pl(f["xp"], GREEN, 2.0))
for k, (x, y) in f["events"].items():
    s.append(dot(x, y, 4.5, PINK))
    s.append(txt(x + 11, y + 4, k, INK, 12, "start", "600"))
s.append(txt(326, 302, "x", INK2, 12, "start"))
s.append(txt(52, 46, "ct", INK2, 12, "end"))
# legend, clear of the 45-degree plot box
LX = 360
s.append(txt(LX, 62, "beta = 0.6,  gamma = 1.25", INK, 11, "start", "600"))
s.append(line(LX, 84, LX + 26, 84, HI, 1.6, dash="5 4"))
s.append(txt(LX + 34, 88, "light cone  ct = x", INK2, 10, "start"))
s.append(line(LX, 106, LX + 26, 106, GREEN, 2.0))
s.append(txt(LX + 34, 110, "ct' and x' axes of S'", INK2, 10, "start"))
s.append('<circle cx="%d" cy="128" r="4.5" fill="%s"/>' % (LX + 13, PINK))
s.append(txt(LX + 34, 132, "events P, Q, R", INK2, 10, "start"))
s.append(txt(LX, 168, "P:  spacelike from O", INK2, 10, "start"))
s.append(txt(LX, 188, "Q:  timelike from O", INK2, 10, "start"))
s.append(txt(LX, 208, "R:  on the light cone", INK2, 10, "start"))
s.append(txt(LX, 240, "the x' axis is the set of events", INK2, 9, "start"))
s.append(txt(LX, 256, "simultaneous in S', slope beta", INK2, 9, "start"))
OUT["f1"] = "".join(s) + "</svg>"

# ------------------------------------------------------------------- F2
f = G["f2"]
s = [head(348, "Length contraction: L = L0 / gamma against beta")]
s.append(line(80, 300, 592, 300, AXIS, 1.3))
s.append(line(80, 300, 80, 42, AXIS, 1.3))
for t in f["xticks"]:
    s.append(line(t["px"], 300, t["px"], 305, AXIS, 1.0))
    s.append(txt(t["px"], 318, "%.1f" % t["v"], INK2, 10))
for t in f["yticks"]:
    s.append(line(76, t["py"], 80, t["py"], AXIS, 1.0))
    s.append(txt(70, t["py"] + 4, "%d" % t["v"], INK2, 10, "end"))
s.append(pl(f["curve"], CURVE, 2.6))
mx, my = f["mark_px"]
s.append(line(mx, 300, mx, my, HI, 1.1, dash="4 3"))
s.append(line(80, my, mx, my, HI, 1.1, dash="4 3"))
s.append(dot(mx, my, 4.5, HI))
s.append(txt(300, 250, "beta = 0.8,  L = 6.0 m", HI, 10, "middle"))
s.append(txt(336, 338, "beta = v / c", INK2, 11))
s.append(txt(22, 172, "L  (m)", INK2, 11, "middle"))
s.append(txt(470, 70, "proper length L0 = 10 m", INK2, 10))
OUT["f2"] = "".join(s) + "</svg>"

# ------------------------------------------------------------------- F3
f = G["f3"]
s = [head(348, "Doppler factor: longitudinal recession vs transverse")]
s.append(line(80, 300, 592, 300, AXIS, 1.3))
s.append(line(80, 300, 80, 42, AXIS, 1.3))
for t in f["xticks"]:
    s.append(line(t["px"], 300, t["px"], 305, AXIS, 1.0))
    s.append(txt(t["px"], 318, "%.1f" % t["v"], INK2, 10))
for t in f["yticks"]:
    s.append(line(76, t["py"], 80, t["py"], AXIS, 1.0))
    s.append(txt(70, t["py"] + 4, "%d" % t["v"], INK2, 10, "end"))
s.append(pl(f["trans"], GREEN, 4.5, op=0.55))
s.append(pl(f["long"], CURVE, 2.6))
mx, my = f["mark_px"]
s.append(dot(mx, my, 4.5, HI))
# The two curves converge at low beta, so there is no clear space beside them.
# A grid scan of the panel showed the upper-left quadrant is entirely free;
# labels live there with leader lines back to their curves.
s.append(line(mx - 6, my - 4, 330, 150, HI, 0.9, dash="3 3"))
s.append(txt(326, 148, "beta = 0.6:  factor 2.00", HI, 10, "end"))
s.append(txt(132, 92, "longitudinal (receding)", CURVE, 10, "start"))
s.append(line(254, 96, 310, 124, CURVE, 0.9, dash="3 3"))
s.append(txt(132, 130, "transverse (gamma only)", GREEN, 10, "start"))
s.append(line(258, 134, 336, 214, GREEN, 0.9, dash="3 3"))
s.append(txt(336, 338, "beta = v / c", INK2, 11))
s.append(txt(300, 44, "observed / emitted wavelength", INK2, 10, "middle"))
OUT["f3"] = "".join(s) + "</svg>"

# ------------------------------------------------------------------- F4
f = G["f4"]
s = [head(348, "Muon survival fraction vs atmospheric depth (beta = 0.995)")]
s.append(line(85, 300, 592, 300, AXIS, 1.3))
s.append(line(85, 300, 85, 42, AXIS, 1.3))
for t in f["xticks"]:
    s.append(line(t["px"], 300, t["px"], 305, AXIS, 1.0))
    s.append(txt(t["px"], 318, "%d" % t["v"], INK2, 10))
for t in f["yticks"]:
    s.append(line(81, t["py"], 85, t["py"], AXIS, 1.0))
    s.append(txt(75, t["py"] + 4, "1e%d" % t["v"], INK2, 9, "end"))
s.append(pl(f["cl"], PINK, 2.4, dash="6 4"))
s.append(pl(f["rel"], CURVE, 2.6))
s.append(txt(300, 96, "with time dilation", CURVE, 10, "start"))
s.append(txt(190, 232, "no dilation (classical)", PINK, 10, "start"))
s.append(txt(336, 338, "depth travelled  (km)", INK2, 11))
s.append(txt(300, 44, "surviving fraction N / N0", INK2, 10, "middle"))
OUT["f4"] = "".join(s) + "</svg>"

# ------------------------------------------------------------------- F5
f = G["f5"]
s = [head(348, "Momentum: relativistic gamma*beta vs classical beta")]
s.append(line(80, 300, 592, 300, AXIS, 1.3))
s.append(line(80, 300, 80, 42, AXIS, 1.3))
for t in f["xticks"]:
    s.append(line(t["px"], 300, t["px"], 305, AXIS, 1.0))
    s.append(txt(t["px"], 318, "%.2f" % t["v"], INK2, 10))
for t in f["yticks"]:
    s.append(line(76, t["py"], 80, t["py"], AXIS, 1.0))
    s.append(txt(70, t["py"] + 4, "%d" % t["v"], INK2, 10, "end"))
s.append(pl(f["cl"], GREEN, 4.5, op=0.55))
s.append(pl(f["rel"], CURVE, 2.6))
s.append(txt(250, 92, "relativistic  p = gamma m v", CURVE, 10, "start"))
s.append(txt(404, 268, "classical  p = m v", GREEN, 10, "middle"))
s.append(txt(336, 338, "beta = v / c", INK2, 11))
s.append(txt(300, 44, "p  (units of mc)", INK2, 10, "middle"))
OUT["f5"] = "".join(s) + "</svg>"

# ------------------------------------------------------------------- F6
f = G["f6"]
s = [head(348, "Pole and barn in the barn frame (beta = 0.8)")]
s.append(line(70, 300, 592, 300, AXIS, 1.3))
for t in f["xticks"]:
    s.append(line(t["px"], 300, t["px"], 305, AXIS, 1.0))
    s.append(txt(t["px"], 318, "%d" % t["v"], INK2, 10))
for t in f["yticks"]:
    s.append(txt(64, t["py"] + 4, "%d" % t["v"], INK2, 10, "end"))
s.append(pl(f["fill_line"], HI, 1.2, dash="5 4", op=0.85))
s.append(pl(f["barn_L"], GREEN, 2.6))
s.append(pl(f["barn_R"], GREEN, 2.6))
s.append(pl(f["pole_back"], CURVE, 2.4))
s.append(pl(f["pole_front"], CURVE, 2.4))
fx, fy = f["fill_px"]
s.append(txt(452, fy - 16, "ct = 7.5: pole exactly fills barn", HI, 10, "middle"))
s.append(txt(78, 62, "barn ends (rest length 6 m)", GREEN, 10, "start"))
s.append(txt(474, 74, "pole ends (contracted to 6 m)", CURVE, 10, "middle"))
s.append(txt(336, 338, "x  (m)", INK2, 11))
s.append(txt(38, 172, "ct (m)", INK2, 11, "middle"))
OUT["f6"] = "".join(s) + "</svg>"

# validate XML well-formedness on every figure
for k, v in OUT.items():
    ET.fromstring(v)
json.dump(OUT, open("/tmp/fig17_svg.json", "w"))
print("emitted %d SVGs, all XML well-formed" % len(OUT))
for k, v in OUT.items():
    print("  %s: %d B" % (k, len(v)))
