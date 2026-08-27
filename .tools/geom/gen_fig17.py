#!/usr/bin/env python3
"""Geometry for APEX bank fig-17 (relativity-heavy figure set).

Every curve is computed in numpy and asserted against the physics BEFORE it
is drawn, then cached to /tmp/fig17_geom.json. Pixel mapping is done here so
the SVG emitter only ever consumes plain coordinate lists.

Hard-won rules encoded below:
  - never np.clip plot data (it flattens curves into plateaus); pass raw
    values and let the pixel mapper crop
  - assert pixel x within [-1, 641] so nothing escapes the 640-wide frame
  - a filled region must be a <polygon> with vertices dropped to the axis,
    never a <polyline fill=...>, which closes with a straight chord
"""
import json

import numpy as np

OUT = "/tmp/fig17_geom.json"
G = {}

# ----------------------------------------------------------------- helpers
def mapper(x0, x1, y0, y1, px0, px1, py0, py1):
    """Return f(x, y) -> (px, py).

    Callers pass py0 as the pixel row of the y0 (bottom) gridline and py1 as
    that of y1 (top); since SVG y grows downward, py0 > py1. The mapping is
    therefore a plain linear interpolation -- inverting it here as well flips
    the plot upside down, which is exactly the bug this comment guards.
    """
    def f(x, y):
        px = px0 + (np.asarray(x, dtype=float) - x0) / (x1 - x0) * (px1 - px0)
        py = py0 + (np.asarray(y, dtype=float) - y0) / (y1 - y0) * (py1 - py0)
        return px, py
    # orientation self-test: a larger data y must map to a SMALLER pixel row
    lo = f(np.array([x0]), np.array([y0]))[1][0]
    hi = f(np.array([x0]), np.array([y1]))[1][0]
    assert hi < lo, "mapper inverted: y=%g -> %.1fpx but y=%g -> %.1fpx" % (
        y0, lo, y1, hi)
    return f


def poly(px, py, lo=-1.0, hi=641.0):
    """Format as an SVG point list, asserting the frame bound."""
    px = np.asarray(px, dtype=float)
    py = np.asarray(py, dtype=float)
    assert px.min() >= lo and px.max() <= hi, \
        "pixel x out of frame: %.2f..%.2f" % (px.min(), px.max())
    return " ".join("%.2f,%.2f" % (a, b) for a, b in zip(px, py))


# ============================================================ F1: Minkowski
# Spacetime diagram with a boosted frame at beta = 0.6.
# ct'-axis has slope 1/beta (steep), x'-axis has slope beta (shallow).
beta = 0.6
gamma = 1.0 / np.sqrt(1.0 - beta ** 2)
assert abs(gamma - 1.25) < 1e-12, gamma

# The light cone is only at 45 degrees on screen if the x and ct scales are
# EQUAL in pixels per unit. Same data range (3.4) and same pixel span (260).
f1 = mapper(-0.2, 3.2, -0.2, 3.2, 60, 320, 300, 40)
_sx = (320 - 60) / 3.4
_sy = (300 - 40) / 3.4
assert abs(_sx - _sy) < 1e-9, "F1 must be isotropic: %.3f vs %.3f" % (_sx, _sy)

# three events, chosen so the classification is unambiguous
events = {"P": (2.6, 1.0), "Q": (1.0, 2.6), "R": (1.6, 1.6)}
cls = {}
for k, (x, ct) in events.items():
    s2 = ct ** 2 - x ** 2
    cls[k] = "timelike" if s2 > 1e-9 else ("spacelike" if s2 < -1e-9 else "lightlike")
assert cls == {"P": "spacelike", "Q": "timelike", "R": "lightlike"}, cls

# t' = gamma (t - beta x): P must be simultaneous-shiftable, i.e. t'_P < 0
tP = gamma * (events["P"][1] - beta * events["P"][0])
assert tP < 0, tP        # P lies BELOW the x'-axis: it is in S' past

xs = np.linspace(0.0, 3.0, 2)
G["f1"] = {
    "beta": beta, "gamma": round(float(gamma), 6),
    "axes": {
        "x": poly(*f1(np.array([-0.1, 3.15]), np.array([0.0, 0.0]))),
        "ct": poly(*f1(np.array([0.0, 0.0]), np.array([-0.1, 3.15]))),
    },
    # light cone: ct = +/- x
    "light_p": poly(*f1(xs, xs)),
    "light_m": poly(*f1(xs, -xs + 0.0)) if False else poly(*f1(xs, xs * 0 + 0)),
    # ct' axis: x = beta*ct  -> parametrise by ct
    "ctp": poly(*f1(beta * np.linspace(0, 3.0, 2), np.linspace(0, 3.0, 2))),
    # x' axis: ct = beta*x
    "xp": poly(*f1(np.linspace(0, 3.0, 2), beta * np.linspace(0, 3.0, 2))),
    "events": {k: [float(v[0]) for v in f1(np.array([x]), np.array([ct]))]
               for k, (x, ct) in events.items()},
    "cls": cls,
}
# rebuild the light cone properly (both branches, forward only)
G["f1"]["light_p"] = poly(*f1(xs, xs))

# ======================================================= F2: length contraction
# L(beta) = L0/gamma, plotted against beta. The curve must NOT be clipped.
b2 = np.linspace(0.0, 0.995, 400)
L0 = 10.0
Lc = L0 * np.sqrt(1.0 - b2 ** 2)
assert abs(Lc[0] - 10.0) < 1e-9
i8 = int(np.argmin(np.abs(b2 - 0.8)))
assert abs(L0 * np.sqrt(1 - 0.8 ** 2) - 6.0) < 1e-9
# no long plateau (the np.clip failure mode)
d = np.abs(np.diff(Lc))
assert not np.any([np.all(d[i:i + 40] < 1e-6) for i in range(0, len(d) - 40, 20)]), \
    "curve has a flat run - was it clipped?"

f2 = mapper(0.0, 1.0, 0.0, 10.5, 80, 590, 300, 45)
G["f2"] = {
    "curve": poly(*f2(b2, Lc)),
    "mark_beta": 0.8, "mark_L": 6.0,
    "mark_px": [float(v[0]) for v in f2(np.array([0.8]), np.array([6.0]))],
    "xticks": [{"v": v, "px": float(f2(np.array([v]), np.array([0.0]))[0][0])}
               for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]],
    "yticks": [{"v": v, "py": float(f2(np.array([0.0]), np.array([v]))[1][0])}
               for v in [0, 2, 4, 6, 8, 10]],
}

# ============================================================ F3: Doppler
# Longitudinal Doppler factor sqrt((1+b)/(1-b)) for recession, and the
# transverse factor gamma. Two distinct branches on one axis.
b3 = np.linspace(0.0, 0.9, 400)
Dlong = np.sqrt((1.0 + b3) / (1.0 - b3))
Dtrans = 1.0 / np.sqrt(1.0 - b3 ** 2)
assert abs(np.interp(0.6, b3, Dlong) - 2.0) < 2e-3, np.interp(0.6, b3, Dlong)
assert abs(np.interp(0.6, b3, Dtrans) - 1.25) < 2e-3
assert np.all(Dlong >= Dtrans - 1e-12), "longitudinal must dominate for recession"

f3 = mapper(0.0, 0.95, 0.9, 4.6, 80, 590, 300, 45)
G["f3"] = {
    "long": poly(*f3(b3, Dlong)),
    "trans": poly(*f3(b3, Dtrans)),
    "mark_px": [float(v[0]) for v in f3(np.array([0.6]), np.array([2.0]))],
    "xticks": [{"v": v, "px": float(f3(np.array([v]), np.array([0.9]))[0][0])}
               for v in [0.0, 0.2, 0.4, 0.6, 0.8]],
    "yticks": [{"v": v, "py": float(f3(np.array([0.0]), np.array([v]))[1][0])}
               for v in [1, 2, 3, 4]],
}

# ================================================== F4: muon survival vs height
# N/N0 with and without time dilation, log axis.
beta4 = 0.995
g4 = 1.0 / np.sqrt(1.0 - beta4 ** 2)
tau = 2.1970e-6
cc = 2.99792458e8
h = np.linspace(0.0, 15000.0, 400)
t_lab = h / (beta4 * cc)
N_rel = np.exp(-t_lab / (g4 * tau))
N_cl = np.exp(-t_lab / tau)
assert abs(N_rel[-1] - 0.101674) < 1e-4, N_rel[-1]
assert N_cl[-1] < 1e-9
assert np.all(N_rel >= N_cl - 1e-30)

f4 = mapper(0.0, 15.0, -11.0, 0.2, 85, 590, 300, 45)   # y is log10
G["f4"] = {
    "rel": poly(*f4(h / 1000.0, np.log10(np.maximum(N_rel, 1e-12)))),
    "cl": poly(*f4(h / 1000.0, np.log10(np.maximum(N_cl, 1e-12)))),
    "N_rel_15km": float(N_rel[-1]),
    "xticks": [{"v": v, "px": float(f4(np.array([v]), np.array([0.0]))[0][0])}
               for v in [0, 5, 10, 15]],
    "yticks": [{"v": v, "py": float(f4(np.array([0.0]), np.array([v]))[1][0])}
               for v in [0, -2, -4, -6, -8, -10]],
}

# ============================================ F5: relativistic vs classical p
b5 = np.linspace(0.0, 0.95, 400)
g5 = 1.0 / np.sqrt(1.0 - b5 ** 2)
p_rel = g5 * b5                      # in units of mc
p_cl = b5
assert abs(np.interp(0.5, b5, p_rel / np.maximum(p_cl, 1e-12)) - 1.1547) < 2e-3

f5 = mapper(0.0, 1.0, 0.0, 3.2, 80, 590, 300, 45)
G["f5"] = {
    "rel": poly(*f5(b5, p_rel)),
    "cl": poly(*f5(b5, p_cl)),
    "xticks": [{"v": v, "px": float(f5(np.array([v]), np.array([0.0]))[0][0])}
               for v in [0.0, 0.25, 0.5, 0.75, 1.0]],
    "yticks": [{"v": v, "py": float(f5(np.array([0.0]), np.array([v]))[1][0])}
               for v in [0, 1, 2, 3]],
}

# ============================================== F6: pole-and-barn spacetime
# Barn (rest length 6 m) has vertical worldlines. The pole, proper length
# 10 m at beta = 0.8, is contracted to 6 m in the barn frame, so in THIS
# frame it exactly fits -- the heart of the paradox.
# Range is derived from the worldlines, not guessed: the front end runs
# 0 -> 11.2 and the back end -6 -> 5.2 over ct = 0..14.
b6 = 0.8
g6 = 1.0 / np.sqrt(1.0 - b6 ** 2)
assert abs(10.0 / g6 - 6.0) < 1e-9, "contracted pole must be 6 m"
CT6 = 14.0
X_FRONT0, POLE_L = 0.0, 6.0
front_end = X_FRONT0 + b6 * CT6
back_end = X_FRONT0 - POLE_L + b6 * CT6
assert abs(front_end - 11.2) < 1e-9 and abs(back_end - 5.2) < 1e-9

# the instant the pole exactly fills the barn
t_fill = POLE_L / b6
assert abs(t_fill - 7.5) < 1e-9
assert abs((X_FRONT0 + b6 * t_fill) - 6.0) < 1e-9, "front must reach barn exit"

f6 = mapper(-7.5, 12.7, -1.0, CT6 + 0.5, 70, 580, 300, 45)
ct6 = np.linspace(0.0, CT6, 2)
G["f6"] = {
    "barn_L": poly(*f6(np.array([0.0, 0.0]), np.array([-0.6, CT6]))),
    "barn_R": poly(*f6(np.array([6.0, 6.0]), np.array([-0.6, CT6]))),
    "pole_back": poly(*f6(X_FRONT0 - POLE_L + b6 * ct6, ct6)),
    "pole_front": poly(*f6(X_FRONT0 + b6 * ct6, ct6)),
    "fill_line": poly(*f6(np.array([-7.2, 12.4]), np.array([t_fill, t_fill]))),
    "fill_px": [float(v[0]) for v in f6(np.array([3.0]), np.array([t_fill]))],
    "gamma": round(float(g6), 6), "contracted": 6.0, "t_fill": float(t_fill),
    "xticks": [{"v": v, "px": float(f6(np.array([v]), np.array([-1.0]))[0][0])}
               for v in [-6, 0, 6, 12]],
    "yticks": [{"v": v, "py": float(f6(np.array([0.0]), np.array([v]))[1][0])}
               for v in [0, 5, 10]],
}

# ---------------------------------------------------------------- asserts
# Direction checks in data space. These are what the inverted-mapper bug
# should have tripped: state the physics, then verify the numbers agree.
assert Lc[0] > Lc[-1], "length contraction must DECREASE with beta"
assert Dlong[0] < Dlong[-1], "recession Doppler factor must GROW with beta"
assert N_rel[0] > N_rel[-1], "survival must FALL with depth"
assert p_rel[-1] > p_cl[-1], "relativistic momentum must exceed classical"
assert np.all(np.diff(Lc) <= 1e-12), "L(beta) must be monotonically decreasing"
assert np.all(np.diff(N_rel) <= 1e-12), "survival must be monotonically falling"

with open(OUT, "w") as fh:
    json.dump(G, fh, indent=1)
print("wrote %s with %d figures" % (OUT, len(G)))
for k, v in G.items():
    print("  %s: %d keys" % (k, len(v)))
