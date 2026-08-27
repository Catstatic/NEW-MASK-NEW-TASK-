"""Geometry for APEX FIGURES XVIII (atomic + mathematical physics).
Every panel asserts its own physics in DATA space and its own frame in PIXEL space.
Output: /tmp/fig18_geom.json
"""
import json, numpy as np

W = 640
G = {}

# ---------------------------------------------------------------- mapper
def mapper(x0, x1, y0, y1, px0, px1, py_bot, py_top):
    """data -> pixels. py_bot is the pixel ROW of y0 and must be BELOW py_top."""
    assert x1 > x0 and y1 > y0, "data ranges must be increasing"
    assert py_bot > py_top, "py_bot must be a LARGER pixel row than py_top"
    def mx(x): return px0 + (np.asarray(x, float) - x0) / (x1 - x0) * (px1 - px0)
    def my(y): return py_bot + (np.asarray(y, float) - y0) / (y1 - y0) * (py_top - py_bot)
    # orientation self-test: larger data y MUST give a smaller pixel row
    assert float(my(y1)) < float(my(y0)), "mapper inverted!"
    assert abs(float(my(y0)) - py_bot) < 1e-9 and abs(float(my(y1)) - py_top) < 1e-9
    assert abs(float(mx(x0)) - px0) < 1e-9 and abs(float(mx(x1)) - px1) < 1e-9
    return mx, my

def frame(name, pts, h):
    """pixel-frame assert: every point inside the canvas."""
    for (px, py) in pts:
        assert -1 <= px <= W + 1, f"{name}: x={px:.2f} outside [0,{W}]"
        assert -1 <= py <= h + 1, f"{name}: y={py:.2f} outside [0,{h}]"

# ================================================================ F1 Grotrian (Na)
H1 = 348
EV = {'3s': 0.0, '3p': 2.1044, '4s': 3.1913, '3d': 3.6171, '4p': 3.7529, '5s': 4.1160}
LQ = {'3s': 0, '3p': 1, '4s': 0, '3d': 2, '4p': 1, '5s': 0}
COL = {0: 140, 1: 330, 2: 520}
HW = 48
mx1, my1 = mapper(0, 1, 0.0, 5.20, 0, 1, 296, 62)
lev = {}
for k, e in EV.items():
    cx = COL[LQ[k]]
    lev[k] = {'x0': cx - HW, 'x1': cx + HW, 'y': round(float(my1(e)), 2), 'E': e, 'l': LQ[k]}
# four candidate transitions: 2 E1-allowed, 2 forbidden.  src/dst x chosen to avoid crossings.
TR = [('T1', '3p', '3s', 295.0, 158.0),
      ('T2', '4p', '3s', 330.0, 130.0),
      ('T3', '3d', '3s', 555.0, 182.0),
      ('T4', '4s', '3s', 110.0, 105.0)]
hc = 1239.84
trans = []
for tag, up, lo, xs_, xd_ in TR:
    dl = abs(LQ[up] - LQ[lo]); dE = EV[up] - EV[lo]
    trans.append({'tag': tag, 'up': up, 'lo': lo, 'dl': dl, 'allowed': dl == 1,
                  'dE': round(dE, 4), 'lam': round(hc / dE, 2),
                  'xs': xs_, 'xd': xd_, 'yu': lev[up]['y'], 'yl': lev[lo]['y']})
def _ax(t, y):
    return t['xs'] + (y - t['yu']) / (t['yl'] - t['yu']) * (t['xd'] - t['xs'])
# --- physics asserts
assert [t['allowed'] for t in trans] == [True, True, False, False]
assert abs(trans[1]['lam'] - 330.37) < 0.05, trans[1]['lam']
assert abs(trans[0]['lam'] - 589.17) < 0.05
assert lev['5s']['y'] < lev['4p']['y'] < lev['3d']['y'] < lev['4s']['y'] < lev['3p']['y'] < lev['3s']['y']
for t in trans:
    assert t['yu'] < t['yl'], t['tag']                              # arrows point DOWN the page
    assert lev[t['up']]['x0'] <= t['xs'] <= lev[t['up']]['x1'], t['tag']   # tail sits on its level
    assert lev[t['lo']]['x0'] <= t['xd'] <= lev[t['lo']]['x1'], t['tag']   # head sits on its level
# no arrow may run across an intervening level bar
for t in trans:
    for k, v in lev.items():
        if k in (t['up'], t['lo']): continue
        if t['yu'] < v['y'] < t['yl']:
            xh = _ax(t, v['y'])
            assert not (v['x0'] - 4 <= xh <= v['x1'] + 4), f"{t['tag']} crosses bar {k} at x={xh:.1f}"
# no two arrows may cross each other
for i in range(len(trans)):
    for j in range(i + 1, len(trans)):
        a, b = trans[i], trans[j]
        lo_y, hi_y = max(a['yu'], b['yu']), min(a['yl'], b['yl'])
        if hi_y <= lo_y: continue
        d0 = _ax(a, lo_y + 0.5) - _ax(b, lo_y + 0.5)
        d1 = _ax(a, hi_y - 0.5) - _ax(b, hi_y - 0.5)
        assert d0 * d1 > 0, f"arrows {a['tag']} and {b['tag']} cross"
frame('F1', [(v['x0'], v['y']) for v in lev.values()] + [(v['x1'], v['y']) for v in lev.values()]
      + [(t['xs'], t['yu']) for t in trans] + [(t['xd'], t['yl']) for t in trans], H1)
G['F1'] = {'h': H1, 'lev': lev, 'trans': trans, 'col': COL, 'hw': HW}

# ================================================================ F2 P/R branch stick spectrum
H2 = 364
Bc, NU0 = 20.0, 4000.0
kT = 208.5   # cm^-1 at 300 K
sticks = []
for J in range(0, 7):                       # R branch: J -> J+1
    w = NU0 + 2 * Bc * (J + 1)
    I = (2 * J + 1) * np.exp(-Bc * J * (J + 1) / kT)
    sticks.append({'br': 'R', 'J': J, 'w': w, 'I': float(I)})
for J in range(1, 8):                       # P branch: J -> J-1
    w = NU0 - 2 * Bc * J
    I = (2 * J + 1) * np.exp(-Bc * J * (J + 1) / kT)
    sticks.append({'br': 'P', 'J': J, 'w': w, 'I': float(I)})
Imax = max(s['I'] for s in sticks)
for s in sticks: s['I'] /= Imax
# derive the axis from the LINE POSITIONS, never guess (lesson bp)
_wlo = min(s['w'] for s in sticks); _whi = max(s['w'] for s in sticks)
X2LO = float(np.floor((_wlo - 30) / 100.0) * 100); X2HI = float(np.ceil((_whi + 30) / 100.0) * 100)
assert X2LO < _wlo and _whi < X2HI, "axis must strictly contain every stick"
mx2, my2 = mapper(X2LO, X2HI, 0.0, 1.25, 78, 616, 292, 60)
for s in sticks:
    s['px'] = round(float(mx2(s['w'])), 2); s['py'] = round(float(my2(s['I'])), 2)
PY0_2 = round(float(my2(0.0)), 2)
Rw = sorted(s['w'] for s in sticks if s['br'] == 'R')
Pw = sorted((s['w'] for s in sticks if s['br'] == 'P'), reverse=True)
# --- physics asserts
assert Rw[0] - Pw[0] == 4 * Bc == 80.0, "central gap must be 4B"
assert Rw[1] - Rw[0] == 2 * Bc == 40.0, "in-branch spacing must be 2B"
assert Pw[0] - Pw[1] == 2 * Bc
assert not any(abs(s['w'] - NU0) < 1e-9 for s in sticks), "no Q branch line at the centre"
assert all(s['px'] < float(mx2(NU0)) for s in sticks if s['br'] == 'P')
assert all(s['px'] > float(mx2(NU0)) for s in sticks if s['br'] == 'R')
assert PY0_2 > min(s['py'] for s in sticks), "sticks must rise UP from the baseline"
frame('F2', [(s['px'], s['py']) for s in sticks], H2)
G['F2'] = {'h': H2, 'sticks': sticks, 'py0': PY0_2, 'nu0': NU0, 'B': Bc,
           'pxc': round(float(mx2(NU0)), 2), 'pxR0': round(float(mx2(Rw[0])), 2),
           'pxP0': round(float(mx2(Pw[0])), 2),
           'xticks': [(int(v), round(float(mx2(v)), 2)) for v in np.arange(X2LO, X2HI + 1, 100)]}

# ================================================================ F3 X-ray tube spectrum
H3 = 364
HC_PM = 1239.84e3     # eV*pm
def kramers(lam, lmin):
    out = np.where(lam > lmin, (lam / lmin - 1.0) / lam**2, 0.0)
    return out
LMIN = {35: HC_PM / 35000.0, 50: HC_PM / 50000.0}
lam = np.linspace(18, 120, 900)
raw = {kv: kramers(lam, LMIN[kv]) for kv in (35, 50)}
scale = max(raw[50].max(), raw[35].max())
curv = {kv: raw[kv] / scale for kv in (35, 50)}
mx3, my3 = mapper(18, 120, 0.0, 1.30, 78, 616, 292, 58)
KA, KB = 70.93, 63.22            # Mo K lines (pm)
G3 = {'h': H3, 'lmin': {str(k): round(v, 2) for k, v in LMIN.items()},
      'ka': KA, 'kb': KB,
      'pka': round(float(mx3(KA)), 2), 'pkb': round(float(mx3(KB)), 2),
      'py0': round(float(my3(0.0)), 2),
      'pl35': round(float(mx3(LMIN[35])), 2), 'pl50': round(float(mx3(LMIN[50])), 2),
      'xticks': [(int(v), round(float(mx3(v)), 2)) for v in (20, 40, 60, 80, 100, 120)]}
for kv in (35, 50):
    pts = [(round(float(mx3(a)), 2), round(float(my3(b)), 2)) for a, b in zip(lam, curv[kv])]
    G3[f'c{kv}'] = pts
G3['pkaTop'] = round(float(my3(1.22)), 2); G3['pkbTop'] = round(float(my3(0.86)), 2)
# --- physics asserts
assert LMIN[50] < LMIN[35], "higher kV must cut off at SHORTER wavelength"
assert abs(LMIN[35] - 35.42) < 0.02 and abs(LMIN[50] - 24.80) < 0.02
assert LMIN[35] < KB < KA, "both K lines must lie beyond the 35 kV cutoff"
assert curv[50].max() > curv[35].max(), "50 kV curve must be the taller one"
i35 = np.argmax(curv[35]); i50 = np.argmax(curv[50])
assert lam[i50] < lam[i35], "50 kV peak must sit at shorter wavelength"
assert curv[35][lam <= LMIN[35]].max() == 0.0, "no intensity below the cutoff"
assert G3['pl50'] < G3['pl35'] < G3['pkb'] < G3['pka'], "pixel order of the four marks"
frame('F3', G3['c35'] + G3['c50'], H3)
G['F3'] = G3

# ================================================================ F4 keyhole contour
H4 = 330
cx, cy = 320.0, 176.0
R, EPS, DY = 118.0, 20.0, 9.0
th_big = np.linspace(np.arcsin(DY / R), 2 * np.pi - np.arcsin(DY / R), 400)
th_sml = np.linspace(np.arcsin(DY / EPS), 2 * np.pi - np.arcsin(DY / EPS), 200)
big = [(round(cx + R * np.cos(t), 2), round(cy - R * np.sin(t), 2)) for t in th_big]
sml = [(round(cx + EPS * np.cos(t), 2), round(cy - EPS * np.sin(t), 2)) for t in th_sml][::-1]
xs_e, xs_R = cx + np.sqrt(EPS**2 - DY**2), cx + np.sqrt(R**2 - DY**2)
POLE = (round(cx - 78.0, 2), round(cy, 2))
G4 = {'h': H4, 'cx': cx, 'cy': cy, 'R': R, 'eps': EPS, 'dy': DY,
      'big': big, 'sml': sml,
      'top': [(round(xs_e, 2), round(cy - DY, 2)), (round(xs_R, 2), round(cy - DY, 2))],
      'bot': [(round(xs_R, 2), round(cy + DY, 2)), (round(xs_e, 2), round(cy + DY, 2))],
      'pole': POLE, 'cutx0': round(cx + 2, 2), 'cutx1': 624.0}
# --- geometry asserts
assert big[0][1] < cy and big[-1][1] > cy, "big circle must open on the cut, above then below"
assert G4['top'][0][1] < cy < G4['bot'][0][1], "top segment above the cut, bottom below"
assert POLE[0] < cx, "pole at z=-1 must lie on the NEGATIVE real axis"
assert abs(np.hypot(POLE[0] - cx, POLE[1] - cy) - 78.0) < 1e-6
assert EPS < 78.0 < R, "pole must be enclosed: outside the small circle, inside the big one"
assert G4['cutx1'] > cx + R, "branch cut must extend past the big circle"
frame('F4', big + sml + G4['top'] + G4['bot'] + [POLE], H4)
G['F4'] = G4

# ================================================================ F5 Green's function tent
H5 = 364
XP = 0.30
gx = np.linspace(0, 1, 401)
gy = np.where(gx < XP, gx * (1 - XP), XP * (1 - gx))
mx5, my5 = mapper(0, 1, 0.0, 0.26, 82, 610, 292, 62)
G5 = {'h': H5, 'xp': XP, 'peak': round(float(XP * (1 - XP)), 4),
      'pts': [(round(float(mx5(a)), 2), round(float(my5(b)), 2)) for a, b in zip(gx, gy)],
      'pxp': round(float(mx5(XP)), 2), 'pyp': round(float(my5(XP * (1 - XP))), 2),
      'py0': round(float(my5(0.0)), 2),
      'xticks': [(v, round(float(mx5(v)), 2)) for v in (0, 0.3, 0.5, 1.0)],
      'yticks': [(v, round(float(my5(v)), 2)) for v in (0, 0.1, 0.21)]}
sl_l = (XP * (1 - XP) - 0.0) / (XP - 0.0)
sl_r = (0.0 - XP * (1 - XP)) / (1.0 - XP)
G5['slopeL'], G5['slopeR'], G5['jump'] = round(sl_l, 4), round(sl_r, 4), round(sl_r - sl_l, 4)
# --- physics asserts
assert abs(gy[0]) < 1e-12 and abs(gy[-1]) < 1e-12, "G must vanish at both fixed ends"
assert abs(G5['peak'] - 0.21) < 1e-9
assert abs(G5['jump'] + 1.0) < 1e-9, "slope jump must be exactly -1 for -d2/dx2"
assert G5['pyp'] < G5['py0'], "the kink must be ABOVE the baseline on the page"
kpx = G5['pxp']
assert all(p[1] >= G5['pyp'] - 1e-9 for p in G5['pts']), "peak must be the topmost point"
assert G5['pts'][0][0] < kpx < G5['pts'][-1][0]
frame('F5', G5['pts'], H5)
G['F5'] = G5

# ================================================================ F6 least squares (photoelectric)
H6 = 360
NU = np.array([5.5, 6.5, 7.5, 8.5, 9.5, 10.5])        # 1e14 Hz
VS = np.array([0.030, 0.450, 0.860, 1.280, 1.680, 2.110])
xb, yb = NU.mean(), VS.mean()
m = ((NU - xb) * (VS - yb)).sum() / ((NU - xb)**2).sum()
c = yb - m * xb
res = VS - (m * NU + c)
mslope_SI = m * 1e-15 * 10          # V per Hz  (m is V per 1e14 Hz)
E_C = 1.602176634e-19
h_fit = mslope_SI * E_C
mx6, my6 = mapper(5.0, 11.0, -0.10, 2.40, 82, 610, 214, 52)
rx6, ry6 = mapper(5.0, 11.0, -13.0, 9.0, 82, 610, 312, 252)
G6 = {'h': H6,
      'pts': [(round(float(mx6(a)), 2), round(float(my6(b)), 2)) for a, b in zip(NU, VS)],
      'line': [(round(float(mx6(5.0)), 2), round(float(my6(m * 5.0 + c)), 2)),
               (round(float(mx6(11.0)), 2), round(float(my6(m * 11.0 + c)), 2))],
      'res': [(round(float(rx6(a)), 2), round(float(ry6(b * 1000)), 2)) for a, b in zip(NU, res)],
      'rzero': round(float(ry6(0.0)), 2),
      'py0': round(float(my6(-0.10)), 2),
      'slope': round(float(m), 6), 'inter': round(float(c), 6),
      'h': round(float(h_fit) * 1e34, 4), 'phi': round(float(-c), 4),
      'xticks': [(v, round(float(mx6(v)), 2)) for v in (5, 6, 7, 8, 9, 10, 11)],
      'yticks': [(v, round(float(my6(v)), 2)) for v in (0.0, 0.5, 1.0, 1.5, 2.0)],
      'rticks': [(v, round(float(ry6(v)), 2)) for v in (-10, 0, 5)]}
G6['h'] = round(float(h_fit) * 1e34, 4)
# --- physics / statistics asserts
assert abs(res.sum()) < 1e-12, "unweighted LSQ residuals must sum to zero"
assert abs(((NU - xb) * res).sum()) < 1e-12, "residuals must be orthogonal to x"
assert abs(m * xb + c - yb) < 1e-12, "fit must pass through the centroid"
assert 6.55 < h_fit * 1e34 < 6.75, h_fit
assert abs(h_fit * 1e34 - 6.6422) < 5e-3
assert -c > 0, "intercept must be negative so that phi > 0"
assert G6['line'][0][1] > G6['line'][1][1], "V_s must RISE with frequency on the page"
assert max(abs(r) for r in res) * 1000 < 13.0
frame('F6', G6['pts'] + G6['line'] + G6['res'], H6)
G6['H'] = H6
G['F6'] = G6

json.dump(G, open('/tmp/fig18_geom.json', 'w'))
print("geometry OK -> /tmp/fig18_geom.json")
print(f"  F1 Grotrian  : T2 lambda = {trans[1]['lam']} nm ; allowed = {[t['tag'] for t in trans if t['allowed']]} ; forbidden = {[t['tag'] for t in trans if not t['allowed']]}")
print(f"  F2 P/R sticks: gap {Rw[0]-Pw[0]:.0f} = 4B, spacing {Rw[1]-Rw[0]:.0f} = 2B, {len(sticks)} lines")
print(f"  F3 X-ray     : lmin(35kV)={LMIN[35]:.2f} pm  lmin(50kV)={LMIN[50]:.2f} pm  Ka={KA} Kb={KB}")
print(f"  F4 keyhole   : R={R} eps={EPS} pole at x={POLE[0]} (offset {cx-POLE[0]:.0f})")
print(f"  F5 Green     : peak={G5['peak']} slopes {G5['slopeL']}/{G5['slopeR']} jump={G5['jump']}")
print(f"  F6 LSQ       : slope={m:.6f} V/(1e14 Hz) intercept={c:.6f} V  h={h_fit*1e34:.4f}e-34  phi={-c:.4f} eV")
