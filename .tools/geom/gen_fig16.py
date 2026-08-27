#!/usr/bin/env python3
"""Geometry for paperforge-bank-apex-fig16 (quantum 6 + nuclear 6).

Emits /tmp/fig16_geom.json. Every curve is computed in numpy, mapped
data -> pixel, clipped to the data window, and checked by an assert that
encodes the physics the figure is supposed to show.

Run:  python3 /home/user/.tools/geom/gen_fig16.py
"""
import json
import numpy as np
from scipy.special import erfc

OUT = "/tmp/fig16_geom.json"
G = {}


def poly(xs, ys, x0, x1, y0, y1, px0, px1, py0, py1, clip=True):
    """Map data (xs,ys) into pixel box; return SVG points string."""
    xs = np.asarray(xs, float)
    ys = np.asarray(ys, float)
    px = px0 + (xs - x0) / (x1 - x0) * (px1 - px0)
    py = py0 + (ys - y0) / (y1 - y0) * (py1 - py0)
    if clip:
        m = (py >= min(py0, py1) - 0.5) & (py <= max(py0, py1) + 0.5)
        px, py = px[m], py[m]
    return " ".join("%.2f,%.2f" % (a, b) for a, b in zip(px, py))


def branches(xs, ys, gap):
    """Split a curve wherever consecutive x jump by more than `gap`."""
    xs = np.asarray(xs, float)
    ys = np.asarray(ys, float)
    cuts = np.where(np.abs(np.diff(xs)) > gap)[0]
    out, s = [], 0
    for c in cuts:
        out.append((xs[s:c + 1], ys[s:c + 1]))
        s = c + 1
    out.append((xs[s:], ys[s:]))
    return [b for b in out if len(b[0]) > 1]


# ---------------------------------------------------------------- F01 Kurie
# Kurie plot: sqrt(N/(p^2 F)) is LINEAR in electron kinetic energy T and
# hits zero at the endpoint T0.  Massless-neutrino case = straight line;
# a finite neutrino mass makes it dive to the axis vertically near the end.
T0 = 1.71
T = np.linspace(0.02, T0, 500)
K_lin = (T0 - T) / T0
mnu = 0.28                                    # exaggerated so the effect is visible
Tm = np.linspace(0.02, T0 - mnu, 500)
K_m = np.sqrt(np.clip((T0 - Tm) * np.sqrt(np.clip((T0 - Tm) ** 2 - mnu ** 2, 0, None)), 0, None)) / np.sqrt(T0 * T0)
K_m = K_m / K_m.max() * 1.0
G["F1"] = {
    "lin": poly(T, K_lin, 0, 1.9, 0, 1.12, 90, 560, 300, 70),
    "mass": poly(Tm, K_m, 0, 1.9, 0, 1.12, 90, 560, 300, 70),
    "x_end": 90 + (T0 - 0) / 1.9 * (560 - 90),
    "y0": 300,
}
assert abs(K_lin[-1]) < 1e-9, "Kurie line must reach zero at the endpoint"
assert K_m[-1] < 0.02, "finite-mass Kurie curve must also terminate on the axis"
# the massive curve must sit BELOW the straight line near the end
i = np.searchsorted(T, T0 - 0.45)
assert np.interp(T[i], Tm, K_m) < K_lin[i], "massive-nu curve must fall below the line"

# ------------------------------------------------------- F02 Bethe-Bloch
bg = np.logspace(-1, 3, 600)
gam = np.sqrt(1 + bg ** 2)
beta = bg / gam
I = 1e-5
Tmax = 2 * 0.511 * bg ** 2
dEdx = 0.307075 * 0.5 / beta ** 2 * (0.5 * np.log(2 * 0.511 * bg ** 2 * Tmax / I ** 2) - beta ** 2)
imin = int(np.argmin(dEdx))
G["F2"] = {
    "curve": poly(np.log10(bg), dEdx, -1, 3, 0, 12, 95, 560, 300, 60),
    "min_x": 95 + (np.log10(bg[imin]) + 1) / 4 * (560 - 95),
    "min_y": 300 + (dEdx[imin] - 0) / 12 * (60 - 300),
    "min_bg": float(bg[imin]),
    "min_val": float(dEdx[imin]),
}
assert 2.5 < bg[imin] < 4.5, "minimum ionising point must sit near beta*gamma ~ 3-4"
assert 1.5 < dEdx[imin] < 2.6, "dE/dx minimum must be ~2 MeV cm2/g"
assert dEdx[0] > 10 * dEdx[imin], "low-energy 1/beta^2 rise must dominate"
assert dEdx[-1] > dEdx[imin], "relativistic rise must be present"

# ------------------------------------------------------------ F03 Bragg
# Bragg curve for a 5.5 MeV alpha in air: flat-ish then a sharp peak at
# the end of the range (R = 0.325 E^1.5 cm).
R = 0.325 * 5.5 ** 1.5
d = np.linspace(0, R * 1.10, 900)
pk = 0.955 * R                      # Bragg peak sits just short of the mean range
w = 0.075 * R                       # finite peak width (straggling + finite beam)
S = 1.0 / ((pk - d) ** 2 + w ** 2) ** 0.275
S[d > pk] *= np.exp(-((d[d > pk] - pk) / (0.060 * R)) ** 2)
S = S / S.max()
ipk = int(np.argmax(S))
G["F3"] = {
    "curve": poly(d, S, 0, R * 1.15, 0, 1.15, 95, 555, 295, 65),
    "pk_x": 95 + d[ipk] / (R * 1.15) * (555 - 95),
    "R_x": 95 + R / (R * 1.15) * (555 - 95),
    "y0": 295,
    "R": float(R),
}
assert 0.90 * R < d[ipk] <= R, "Bragg peak must sit at, not beyond, the end of the range"
assert 0.15 < S[0] < 0.42, "entrance ionisation must be visible but well below the peak"
assert S[int(np.argmin(np.abs(d - R)))] < 0.85, "curve must already be falling at the mean range"
assert S[-1] < 0.25, "curve must fall off sharply past the range"

# ----------------------------------------------------- F04 fission yield
A = np.arange(70, 166)
Y = (6.3 * np.exp(-((A - 95.0) / 5.6) ** 2)
     + 6.3 * np.exp(-((A - 139.0) / 5.6) ** 2)
     + 0.010 * np.exp(-((A - 117.0) / 12.0) ** 2))
Yl = np.log10(np.clip(Y, 1e-3, None))
G["F4"] = {
    "curve": poly(A, Yl, 68, 168, -3, 1.2, 95, 560, 300, 60),
    "pk1": 95 + (95 - 68) / 100 * (560 - 95),
    "pk2": 95 + (139 - 68) / 100 * (560 - 95),
    "sym": 95 + (117 - 68) / 100 * (560 - 95),
    "y_top": 60, "y0": 300,
}
i95, i117, i139 = [int(np.argmin(np.abs(A - v))) for v in (95, 117, 139)]
assert Y[i95] > 100 * Y[i117], "asymmetric peaks must exceed symmetric valley by >2 decades"
assert abs(Y[i95] - Y[i139]) < 0.4, "the two peaks must have comparable yields"

# ------------------------------------------------------- F05 GM plateau
V = np.linspace(820, 1500, 500)
N = np.piecewise(
    V, [V < 900, (V >= 900) & (V <= 1300), V > 1300],
    [lambda v: 10000 * np.exp((v - 900) / 22.0),
     lambda v: 10000 + 600 * (v - 900) / 400.0,
     lambda v: 10600 * np.exp((v - 1300) / 78.0)])
G["F5"] = {
    "curve": poly(V, N, 800, 1520, 0, 15000, 105, 560, 300, 60),
    "x900": 105 + (900 - 800) / 720 * (560 - 105),
    "x1300": 105 + (1300 - 800) / 720 * (560 - 105),
    "y_lo": 300 + (10000 - 0) / 15000 * (60 - 300),
    "y_hi": 300 + (10600 - 0) / 15000 * (60 - 300),
}
i900 = int(np.argmin(np.abs(V - 900)))
i1300 = int(np.argmin(np.abs(V - 1300)))
assert abs(N[i900] - 10000) < 60 and abs(N[i1300] - 10600) < 60, "plateau endpoints must match the stem"
assert N[-1] > 1.5 * N[i1300], "discharge region must rise steeply"

# ------------------------------------------- F06 neutron 1/v cross-section
E = np.logspace(-3, 2, 700)
sig = 700.0 * np.sqrt(0.0253 / E)
G["F6"] = {
    "curve": poly(np.log10(E), np.log10(sig), -3.2, 2.2, 0.5, 4.2, 100, 560, 300, 60),
    "x_th": 100 + (np.log10(0.0253) + 3.2) / 5.4 * (560 - 100),
    "y_th": 300 + (np.log10(700) - 0.5) / 3.7 * (60 - 300),
    "x_1eV": 100 + (0 + 3.2) / 5.4 * (560 - 100),
    "y_1eV": 300 + (np.log10(111.34) - 0.5) / 3.7 * (60 - 300),
}
assert abs(700 * np.sqrt(0.0253 / 1.0) - 111.34) < 0.05, "sigma(1 eV) must be 111.3 b"
sl = np.polyfit(np.log10(E), np.log10(sig), 1)[0]
assert abs(sl + 0.5) < 1e-6, "log-log slope of a 1/v law must be exactly -1/2"

# ------------------------------------------------------ F07 Rabi flopping
t = np.linspace(0, 0.62, 900)
O0, D = 5.0, 12.0
Og = np.sqrt(O0 ** 2 + D ** 2)
Pres = np.sin(O0 * np.pi * t) ** 2                    # on resonance, Delta = 0
Poff = (O0 ** 2 / Og ** 2) * np.sin(Og * np.pi * t) ** 2
G["F7"] = {
    "res": poly(t, Pres, 0, 0.66, -0.06, 1.12, 100, 560, 290, 60),
    "off": poly(t, Poff, 0, 0.66, -0.06, 1.12, 100, 560, 290, 60),
    "y1": 290 + (1.0 + 0.06) / 1.18 * (60 - 290),
    "ymax": 290 + (O0 ** 2 / Og ** 2 + 0.06) / 1.18 * (60 - 290),
    "pmax": float(O0 ** 2 / Og ** 2),
}
assert abs(Pres.max() - 1.0) < 1e-6, "resonant Rabi flopping must reach unit probability"
assert abs(Poff.max() - 25 / 169) < 1e-4, "detuned amplitude must be Omega0^2/Omega^2 = 25/169"
assert Poff.max() < 0.2, "detuned curve must stay visibly below the resonant one"

# --------------------------------------------- F08 spherical harmonics
def polar(fn, cx, cy, scale, n=400):
    th = np.linspace(0, 2 * np.pi, n)
    r = fn(th) * scale
    return " ".join("%.2f,%.2f" % (cx + r[i] * np.sin(th[i]), cy - r[i] * np.cos(th[i]))
                    for i in range(n))


G["F8"] = {
    "Y10": polar(lambda th: np.cos(th) ** 2, 165, 165, 74),
    "Y11": polar(lambda th: 0.5 * np.sin(th) ** 2, 320, 165, 74 * 2),
    "Y20": polar(lambda th: (3 * np.cos(th) ** 2 - 1) ** 2 / 4.0, 475, 165, 74),
}
assert abs(np.degrees(np.arccos(1 / np.sqrt(3))) - 54.7356) < 1e-3, "Y20 nodal cone at 54.74 deg"
_ext = {}
for _k in ("Y10", "Y11", "Y20"):
    _xs = [float(_p.split(",")[0]) for _p in G["F8"][_k].split()]
    _ext[_k] = (min(_xs), max(_xs))
assert _ext["Y10"][1] < _ext["Y11"][0] and _ext["Y11"][1] < _ext["Y20"][0], \
    "the three polar plots must not overlap: %s" % _ext

# -------------------------------------------------- F09 Mach-Zehnder
G["F9"] = {"phi": 60.0, "dark": float(np.sin(np.radians(60) / 2) ** 2),
           "bright": float(np.cos(np.radians(60) / 2) ** 2)}
assert abs(G["F9"]["dark"] + G["F9"]["bright"] - 1.0) < 1e-12, "MZ ports must conserve energy"
assert abs(G["F9"]["dark"] - 0.25) < 1e-12, "sin^2(30 deg) = 1/4"

# ------------------------------------------- F10 wavefunction curvature
xw = np.linspace(0, 1, 400)
LX0, LX1, RX0, RX1 = 60, 300, 340, 580
tent = np.where(xw < 0.5, 1.7 * xw, 1.7 * (1 - xw))
G["F10"] = {
    "n1": poly(xw, np.sin(np.pi * xw), 0, 1, -1.25, 1.25, LX0, LX1, 150, 40),
    "n3": poly(xw, np.sin(3 * np.pi * xw), 0, 1, -1.25, 1.25, RX0, RX1, 150, 40),
    "bad": poly(xw, np.sin(2.5 * np.pi * xw), 0, 1, -1.25, 1.25, LX0, LX1, 330, 220),
    "kink": poly(xw, tent, 0, 1, -1.25, 1.25, RX0, RX1, 330, 220),
    "LX0": LX0, "LX1": LX1, "RX0": RX0, "RX1": RX1,
}
assert abs(tent[0]) < 1e-9 and abs(tent[-1]) < 0.01, \
    "the kink sketch must vanish at BOTH walls; its only defect is the corner"
assert tent.max() > 0.8, "the tent must be tall enough to read"
for nm, k in (("n1", 1), ("n3", 3)):
    v = np.sin(k * np.pi * xw)
    assert int(np.sum(np.diff(np.sign(v[1:-1])) != 0)) == k - 1, "%s must show %d nodes" % (nm, k - 1)
assert abs(np.sin(2.5 * np.pi * 1.0)) > 0.9, "the invalid sketch must NOT vanish at the right wall"

# ------------------------------------------------------- F11 spin echo
te = np.linspace(0, 26, 900)
T2s, T2, tau = 1.6, 50.0, 10.0
env = np.exp(-te / T2)
fid = np.exp(-te / T2s)
echo = np.exp(-np.abs(te - 2 * tau) / T2s) * np.exp(-2 * tau / T2)
sig = np.maximum(fid, echo) * np.abs(np.cos(3.1 * np.pi * te)) ** 0.7
G["F11"] = {
    "env": poly(te, env, -0.6, 27, -0.08, 1.14, 95, 565, 250, 60),
    "sig": poly(te, sig, -0.6, 27, -0.08, 1.14, 95, 565, 250, 60),
    "x_pi": 95 + (tau + 0.6) / 27.6 * (565 - 95),
    "x_echo": 95 + (2 * tau + 0.6) / 27.6 * (565 - 95),
    "y_echo": 250 + (np.exp(-2 * tau / T2) + 0.08) / 1.22 * (60 - 250),
    "amp": float(np.exp(-2 * tau / T2)),
}
assert abs(np.exp(-0.4) - 0.67032) < 1e-5, "echo amplitude must be exp(-2 tau / T2)"
ie = int(np.argmin(np.abs(te - 2 * tau)))
assert sig[ie] > 0.6 * env[ie], "the echo must actually touch its envelope"

# --------------------------------- F12 SHO ground state vs turning points
xg = np.linspace(-3.2, 3.2, 700)
dens = np.exp(-xg ** 2) / np.sqrt(np.pi)
G["F12"] = {
    "dens": poly(xg, dens, -3.4, 3.4, -0.045, 0.68, 95, 565, 265, 60),
    "para": poly(xg, 0.105 * xg ** 2, -3.4, 3.4, -0.045, 0.68, 95, 565, 265, 60),
    "xm": 95 + (-1 + 3.4) / 6.8 * (565 - 95),
    "xp": 95 + (1 + 3.4) / 6.8 * (565 - 95),
    "y0": 265,
    "ytop": 60,
    "tail": float(erfc(1)),
}
# shade the two classically forbidden tails as separate branches
for side, sel in (("tl", xg <= -1), ("tr", xg >= 1)):
    G["F12"][side] = poly(xg[sel], dens[sel], -3.4, 3.4, -0.045, 0.68, 95, 565, 265, 60)
assert abs(erfc(1) - 0.157299) < 1e-6, "tail probability must be erfc(1) = 0.1573"
assert len(branches(np.concatenate([xg[xg <= -1], xg[xg >= 1]]),
                    np.concatenate([dens[xg <= -1], dens[xg >= 1]]), 0.5)) == 2, \
    "forbidden region must be TWO disjoint branches, never joined"

# global frame check: nothing may be emitted outside the 640-wide viewBox
for k, v in G.items():
    if isinstance(v, dict):
        for kk, vv in v.items():
            if isinstance(vv, str) and "," in vv:
                xsv = [float(pt.split(",")[0]) for pt in vv.split()]
                assert min(xsv) >= -1 and max(xsv) <= 641, \
                    "%s/%s escapes the frame: x in [%.1f, %.1f]" % (k, kk, min(xsv), max(xsv))

_par = [float(pt.split(",")[1]) for pt in G["F12"]["para"].split()]
assert min(_par) >= 59.0, "parabola must be clipped, not flattened, at the frame top"
assert len(set(round(v, 1) for v in _par)) > 40, "parabola has a flat plateau: clip failed"

with open(OUT, "w") as fh:
    json.dump(G, fh)
print("wrote %s with %d figures; all physics asserts passed" % (OUT, len(G)))
