import math, json

def P(pts): return "M" + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
out = {}

# ---- Q1 odd-A mass parabola (minimum must sit at the BOTTOM) ----
def z2x(Z): return 62 + (Z - 48.6) / 6.8 * 356
def m2y(M): return 188 - M / 9.0 * 148          # M=0 -> bottom
par = [(z2x(48.6 + 6.8*i/80), m2y(0.62*(48.6 + 6.8*i/80 - 52)**2)) for i in range(81)]
out['Q1'] = dict(curve=P(par), pts={str(Z): [round(z2x(Z)), round(m2y(0.62*(Z-52)**2))] for Z in (50,51,52,53,54)})
print("Q1 min at Z=52 y=%d (bottom), edge y=%d (top)" % (m2y(0), m2y(0.62*11.56)))

# ---- Q2 alpha decay Coulomb barrier ----
R, V0, k, E = 1.0, 1.0, 1.0, 0.34
def r2x(r): return 96 + r/6.2*322
def v2y(V): return 118 - V*62
coul = [(r2x(R + (6.2-R)*i/90), v2y(k/(R + (6.2-R)*i/90))) for i in range(91)]
out['Q2'] = dict(coul=P(coul), xR=round(r2x(R)), xb=round(r2x(k/E)), yTop=round(v2y(k/R)),
                 yE=round(v2y(E)), yWell=round(v2y(-V0)), y0=round(v2y(0)), x0=round(r2x(0)))
print("Q2 top y=%d  E y=%d  exit b=%.2f fm-units" % (v2y(1.0), v2y(E), k/E))

# ---- Q3 Debye C_V ----
def debye(x):
    u = 1.0/x; n = 400; h = u/n; s = 0.0
    for i in range(n+1):
        t = i*h
        f = 0.0 if t == 0 else t**4*math.exp(t)/(math.exp(t)-1)**2
        s += f*(1 if i in (0, n) else (4 if i % 2 else 2))
    return 3*x**3*s*h/3
def dx(t): return 62 + t/1.6*360
def dy(c): return 196 - c*132
out['Q3'] = dict(curve=P([(dx(1.6*i/110), dy(debye(1.6*i/110))) for i in range(1,111)]),
                 xtheta=round(dx(1.0)), y1=round(dy(1.0)), y0=round(dy(0.0)), ytheta=round(dy(debye(1.0))))
print("Q3 C(0.05)=%.4f C(0.1)=%.4f ratio=%.2f (T^3 -> 8)" % (debye(.05), debye(.1), debye(.1)/debye(.05)))

# ---- Q4 Langevin ----
def L(x): return 1.0/math.tanh(x) - 1.0/x if x > 1e-6 else x/3.0
def lx(v): return 64 + v/6.0*356
def ly(m): return 194 - m*138
out['Q4'] = dict(curve=P([(lx(6.0*i/120), ly(L(6.0*i/120))) for i in range(121)]),
                 tangent=P([(lx(0), ly(0)), (lx(1.7), ly(1.7/3.0))]),
                 y1=round(ly(1.0)), y0=round(ly(0.0)))
print("Q4 L(6)=%.3f slope0=1/3" % L(6))

# ---- Q9 full-wave rectifier ----
def rx(t): return 58 + t/4.0*366
def ry(v): return 178 - v*118
out['Q9'] = dict(fw=P([(rx(4.0*i/240), ry(abs(math.sin(math.pi*4.0*i/240)))) for i in range(241)]),
                 inp=P([(rx(4.0*i/240), ry(math.sin(math.pi*4.0*i/240))) for i in range(241)]),
                 y0=round(ry(0)), yTop=round(ry(1)), yNeg=round(ry(-1)))

# ---- Q10 dipole radiation pattern r = sin^2(theta) ----
cx, cy, sc = 236, 128, 84
out['Q10'] = dict(curve=P([(cx + sc*math.sin(2*math.pi*i/240)**2*math.sin(2*math.pi*i/240),
                            cy - sc*math.sin(2*math.pi*i/240)**2*math.cos(2*math.pi*i/240)) for i in range(241)])+" Z",
                  cx=cx, cy=cy, sc=sc)
print("Q10 sin^2 30 = %.2f of peak" % (math.sin(math.pi/6)**2))

# ---- Q11 diatomic chain dispersion (m=1, M=2, C=1) ----
m1, m2, C = 1.0, 2.0, 1.0
def br(q):
    s = C*(1/m1 + 1/m2)
    d = C*math.sqrt(max((1/m1+1/m2)**2 - 4*math.sin(q/2)**2/(m1*m2), 0))
    return math.sqrt(max(s-d, 0)), math.sqrt(max(s+d, 0))
def qx(q): return 236 + q/math.pi*172
def wy(w): return 194 - w/1.85*146
ac = [(qx(-math.pi+2*math.pi*i/120), wy(br(-math.pi+2*math.pi*i/120)[0])) for i in range(121)]
op = [(qx(-math.pi+2*math.pi*i/120), wy(br(-math.pi+2*math.pi*i/120)[1])) for i in range(121)]
wa, wo = br(math.pi)
out['Q11'] = dict(ac=P(ac), op=P(op), xL=round(qx(-math.pi)), xR=round(qx(math.pi)), x0=round(qx(0)),
                  yOptMax=round(wy(br(0)[1])), yGapLo=round(wy(wa)), yGapHi=round(wy(wo)), y0=round(wy(0)))
print("Q11 edge: ac=%.3f op=%.3f | optical max q=0: %.3f" % (wa, wo, br(0)[1]))

# ---- Q6 four vector-field panels ----
def panel(fn, ox, oy, col, w=96, g=4):
    s = []
    for i in range(g):
        for j in range(g):
            u = -1 + 2*(i+.5)/g; v = -1 + 2*(j+.5)/g
            fx, fy = fn(u, v); n = math.hypot(fx, fy)
            if n < 1e-9: continue
            fx, fy = fx/n*14, fy/n*14
            px = ox + (u+1)/2*w; py = oy + (1-(v+1)/2)*w
            x2, y2 = px+fx, py-fy; a = math.atan2(-fy, fx)
            s.append(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="1.5"/>')
            s.append(f'<polygon points="{x2:.0f},{y2:.0f} {x2-5*math.cos(a-.42):.0f},{y2-5*math.sin(a-.42):.0f} '
                     f'{x2-5*math.cos(a+.42):.0f},{y2-5*math.sin(a+.42):.0f}" fill="{col}"/>')
    return "".join(s)
out['Q6'] = dict(
  A=panel(lambda u,v:(u,v),   38, 52, '#7ec8ff'),   # div>0 curl=0
  B=panel(lambda u,v:(-v,u), 168, 52, '#e3bd6e'),   # div=0 curl>0
  C=panel(lambda u,v:(v,u),  298, 52, '#9ad7a8'))   # div=0 curl=0 (shear trap)
print("Q6 A div=2 curl=0 | B div=0 curl=2 | C div=0 curl=0 (looks swirly)")

json.dump(out, open('/home/user/.tools/fig6_paths.json','w'))
print("OK sizes:", {k: len(str(v)) for k,v in out.items()})
