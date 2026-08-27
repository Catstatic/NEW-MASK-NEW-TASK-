import math, json

def P(pts):
    return "M" + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)

out = {}

# ---- Q1 pendulum phase portrait (theta,thetadot) ----
def qx(t):  return 52 + (t + math.pi) / (2 * math.pi) * 356
def qy(td): return 118 - td / 2.6 * 78
def lib(t0, n=44):
    up = [(qx(-t0 + 2*t0*i/n), qy( math.sqrt(max(2*(math.cos(-t0+2*t0*i/n)-math.cos(t0)),0)))) for i in range(n+1)]
    dn = [(qx(-t0 + 2*t0*i/n), qy(-math.sqrt(max(2*(math.cos(-t0+2*t0*i/n)-math.cos(t0)),0)))) for i in range(n+1)]
    return P(up) + " " + P(list(reversed(dn))) + " Z"
def sep(s, n=56):
    return P([(qx(-math.pi+2*math.pi*i/n), qy(s*2*math.cos((-math.pi+2*math.pi*i/n)/2))) for i in range(n+1)])
def rot(E, s, n=48):
    return P([(qx(-math.pi+2*math.pi*i/n), qy(s*math.sqrt(2*(E+math.cos(-math.pi+2*math.pi*i/n))))) for i in range(n+1)])
out['Q1'] = dict(lib1=lib(0.85), lib2=lib(1.8), sepU=sep(1), sepD=sep(-1),
                 rotU=rot(1.7,1), rotD=rot(1.7,-1),
                 cx=round(qx(0)), cy=round(qy(0)), xL=round(qx(-math.pi)), xR=round(qx(math.pi)))

# ---- Q2 Fermi-Dirac ----
def fx(E): return 62 + E/2.0*360
def fy(f): return 188 - f*134
kT=0.075
out['Q2'] = dict(
  curve=P([(fx(2.0*i/120), fy(1/(math.exp((2.0*i/120-1)/kT)+1))) for i in range(121)]),
  step=f"M{fx(0):.0f},{fy(1):.0f} L{fx(1):.0f},{fy(1):.0f} L{fx(1):.0f},{fy(0):.0f} L{fx(2):.0f},{fy(0):.0f}",
  xmu=round(fx(1)), yhalf=round(fy(.5)), y1=round(fy(1)), y0=round(fy(0)))

# ---- Q3 Planck ----
h,c,kB = 6.62607015e-34, 2.99792458e8, 1.380649e-23
def pl(l,T): return (2*h*c**2/l**5)/(math.exp(h*c/(l*kB*T))-1)
def px_(nm): return 64+nm/2600.0*354
def py_(f):  return 196-f*140
pk = max(pl(n*1e-9,5000) for n in range(30,2601))
q3={}
for T,k in ((5000,'hot'),(3000,'cool')):
    q3[k]=P([(px_(30+2570*i/90), py_(pl((30+2570*i/90)*1e-9,T)/pk)) for i in range(91)])
    lm=2.897771955e-3/T*1e9
    q3[k+'_px']=round(px_(lm)); q3[k+'_py']=round(py_(pl(lm*1e-9,T)/pk))
out['Q3']=q3
print("Wien: 5000K->%.0fnm  3000K->%.0fnm | T(580nm)=%.0f"%(2.897771955e-3/5000*1e9, 2.897771955e-3/3000*1e9, 2.897771955e-3/580e-9))

# ---- Q5 Franck-Hertz ----
def hx(V): return 58+V/16.0*366
def hy(I): return 196-I*136
pts=[]
for i in range(321):
    V=16.0*i/320
    base=0.06+0.055*V
    dip=sum(math.exp(-((V-p)/0.62)**2) for p in (4.9,9.8,14.7))
    pts.append((hx(V), hy(max(0.03, base*(1-0.72*dip)+0.02))))
out['Q5']=dict(curve=P(pts), p1=round(hx(4.9)), p2=round(hx(9.8)), p3=round(hx(14.7)), ybase=round(hy(0)))

# ---- Q9 damped oscillator ----
def dx(t): return 56+t/12.0*366
def dy(y): return 120-y*70
und=P([(dx(12.0*i/300), dy(math.exp(-0.22*(12.0*i/300))*math.cos(2.4*(12.0*i/300)))) for i in range(301)])
env=P([(dx(12.0*i/120), dy( math.exp(-0.22*(12.0*i/120)))) for i in range(121)])
env2=P([(dx(12.0*i/120), dy(-math.exp(-0.22*(12.0*i/120)))) for i in range(121)])
crit=P([(dx(12.0*i/120), dy((1+1.9*(12.0*i/120))*math.exp(-1.9*(12.0*i/120)))) for i in range(121)])
over=P([(dx(12.0*i/120), dy(math.exp(-0.55*(12.0*i/120)))) for i in range(121)])
out['Q9']=dict(und=und, env=env, env2=env2, crit=crit, over=over, y0=round(dy(0)))

# ---- Q12 Lissajous x=sin(2t) y=sin(t) ----
out['Q12']=dict(curve=P([(222+96*math.sin(2*2*math.pi*i/200), 116-66*math.sin(2*math.pi*i/200)) for i in range(201)])+" Z")

json.dump(out, open('/home/user/.tools/fig5_paths.json','w'))
print("sizes:", {k: sum(len(str(x)) for x in v.values()) for k,v in out.items()})
