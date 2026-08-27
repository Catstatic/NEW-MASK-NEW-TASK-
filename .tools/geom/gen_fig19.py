"""Geometry for APEX FIGURES XIX (statmech + quantum). -> /tmp/fig19_geom.json"""
import json, numpy as np
from scipy.optimize import brentq
W=640; G={}
def mapper(x0,x1,y0,y1,px0,px1,py_bot,py_top):
    assert x1>x0 and y1>y0; assert py_bot>py_top,"py_bot must be BELOW py_top"
    mx=lambda x: px0+(np.asarray(x,float)-x0)/(x1-x0)*(px1-px0)
    my=lambda y: py_bot+(np.asarray(y,float)-y0)/(y1-y0)*(py_top-py_bot)
    assert float(my(y1))<float(my(y0)),"mapper inverted!"
    assert abs(float(my(y0))-py_bot)<1e-9 and abs(float(mx(x0))-px0)<1e-9
    return mx,my
def frame(n,pts,h):
    for px,py in pts:
        assert -1<=px<=W+1, f"{n}: x={px:.2f} out of [0,{W}]"
        assert -1<=py<=h+1, f"{n}: y={py:.2f} out of [0,{h}]"
def P(mx,my,xs,ys): return [(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in zip(xs,ys)]

# ---------------- F1 Ising mean-field graphical solution
H=364; m=np.linspace(-1.25,1.25,500)
RS=[(0.5,2.0),(1.0,1.0),(1.5,1/1.5)]
mx,my=mapper(-1.25,1.25,-1.25,1.25,88,600,300,52)
f={'h':H,'py0':round(float(my(0)),2),'px0':round(float(mx(0)),2),
   'diag':P(mx,my,m,m),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-1,-0.5,0,0.5,1)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-1,-0.5,0,0.5,1)]}
sols={}
for tr,r in RS:
    f[f'c{int(tr*10)}']=P(mx,my,m,np.tanh(r*m))
    sols[tr]=0.0 if r<=1 else brentq(lambda z: np.tanh(r*z)-z,1e-9,1-1e-15)
f['msol']=round(sols[0.5],6)
f['pmsol']=(round(float(mx(sols[0.5])),2),round(float(my(sols[0.5])),2))
assert abs(sols[0.5]-0.957504)<1e-5 and sols[1.5]==0.0 and sols[1.0]==0.0
lo=np.tanh(2.0*m); assert lo[m>0.9][-1]<1.0
assert f['c5'][0][1]>f['c5'][-1][1], "tanh must RISE on the page"
sl=np.gradient(np.tanh(2.0*m),m)[np.argmin(abs(m))]; assert abs(sl-2.0)<0.05, "slope at origin = Tc/T"
frame('F1',f['diag']+f['c5']+f['c10']+f['c15'],H); G['F1']=f

# ---------------- F2 two-level entropy, negative temperature
H=364; x=np.linspace(0.001,0.999,600); S=-(x*np.log(x)+(1-x)*np.log(1-x))
mx,my=mapper(0,1,0,0.80,88,600,296,58)
k=8.617333262e-5; eps=0.10
f={'h':H,'pts':P(mx,my,x,S),'py0':round(float(my(0)),2),
   'pxhalf':round(float(mx(0.5)),2),'pymax':round(float(my(np.log(2))),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,0.25,0.5,0.75,1.0)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,0.2,0.4,0.6,np.log(2))],
   'ln2':round(float(np.log(2)),4)}
for xx in (0.25,0.75):
    f[f'p{int(xx*100)}']=(round(float(mx(xx)),2),round(float(my(-(xx*np.log(xx)+(1-xx)*np.log(1-xx)))),2))
f['T75']=round(float(1.0/((k/eps)*np.log((1-0.75)/0.75))),3)
assert abs(f['T75']+1056.289)<0.01 and f['T75']<0
i=np.argmax(S); assert abs(x[i]-0.5)<0.005, "entropy peaks at half filling"
assert S[0]<0.01 and S[-1]<0.01
assert f['pymax']<f['py0']
lft=np.array(f['pts'])[:i]; rgt=np.array(f['pts'])[i:]
assert all(np.diff(lft[:,1])<=1e-6), "S must rise left of the peak"
assert all(np.diff(rgt[:,1])>=-1e-6), "S must fall right of the peak"
frame('F2',f['pts'],H); G['F2']=f

# ---------------- F3 Debye T^3 vs Einstein (log-log)
H=364; R=8.314462618; thD=428.0
T=np.logspace(np.log10(2),np.log10(60),400)
CD=(12*np.pi**4/5)*R*(T/thD)**3
xE=thD/T; CE=3*R*xE**2*np.exp(xE)/(np.exp(xE)-1)**2
lx=np.log10(T); YLO=-8.0
mx,my=mapper(np.log10(2),np.log10(60),YLO,1.0,90,600,296,56)
# The Einstein curve falls to 1e-60 at 2 K. Do NOT clip the VALUES (that draws a
# false plateau, lesson br) -- restrict the DOMAIN to where the curve is on-panel
# and let it leave the frame at the left edge.
_keepE = np.log10(CE) >= YLO
assert _keepE.any() and not _keepE[0], "Einstein curve should exit the panel on the left"
lxE, CEv = lx[_keepE], np.log10(CE)[_keepE]
f={'h':H,'debye':P(mx,my,lx,np.log10(CD)),'einstein':P(mx,my,lxE,CEv),
   'xticks':[(v,round(float(mx(np.log10(v))),2)) for v in (2,5,10,20,50)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-8,-6,-4,-2,0)],
   'cv20':round(float((12*np.pi**4/5)*R*(20/thD)**3),5),
   'p20':(round(float(mx(np.log10(20))),2),round(float(my(np.log10((12*np.pi**4/5)*R*(20/thD)**3))),2))}
assert abs(f['cv20']-0.19834)<3e-4
sl=np.polyfit(lx,np.log10(CD),1)[0]; assert abs(sl-3.0)<1e-6, f"Debye log-log slope must be 3, got {sl}"
assert all(CD>CE), "Debye must exceed Einstein everywhere at low T"
# the two models CONVERGE as T rises (83 decades apart at 2 K, 0.72 at 60 K):
# assert the shrinking gap, not a fixed one
_d = np.log10(CD) - np.log10(CE)
assert _d[0] > 50 and _d[-1] < 1.5, f"gap should collapse from >50 decades to <1.5, got {_d[0]:.1f}->{_d[-1]:.1f}"
assert all(np.diff(_d) < 0), "the Debye/Einstein gap must shrink monotonically with T"
assert f['debye'][0][1]>f['debye'][-1][1], "Cv must RISE with T on the page"
frame('F3',f['debye']+f['einstein'],H); G['F3']=f

# ---------------- F4 avoided crossing
H=364; V=0.35; lam=np.linspace(-1.4,1.4,501)   # odd count -> lambda=0 is ON the grid
assert abs(lam[len(lam)//2])<1e-15, 'lambda=0 must be sampled exactly'
Ep=np.sqrt(lam**2+V**2); Em=-Ep
mx,my=mapper(-1.4,1.4,-1.6,1.6,90,600,300,56)
f={'h':H,'up':P(mx,my,lam,Ep),'dn':P(mx,my,lam,Em),
   'd1':P(mx,my,lam,lam),'d2':P(mx,my,lam,-lam),
   'V':V,'gap0':round(2*V,4),'gap05':round(float(np.sqrt(4*0.25+4*V**2)),6),
   'pgapx':round(float(mx(0)),2),'pgu':round(float(my(V)),2),'pgd':round(float(my(-V)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-1,-0.5,0,0.5,1)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-1.5,-1,-0.5,0,0.5,1,1.5)]}
assert abs(f['gap05']-1.220656)<1e-5
assert abs(Ep.min()-V)<1e-12, f'minimum of upper branch must equal V, got {Ep.min()}'
assert abs(lam[np.argmin(Ep)])<0.01, "minimum gap must sit at lambda=0"
assert all(Ep>Em) and all(Ep>=V-1e-12)
assert f['pgu']<f['pgd'], "upper branch must be higher on the page"
frame('F4',f['up']+f['dn']+f['d1']+f['d2'],H); G['F4']=f

# ---------------- F5 s-wave phase shift + cross section
H=364; E=np.linspace(0.02,4.0,500)
Er,Gam=1.6,0.9
d0=np.arctan2(Gam/2,(Er-E))     # rises through pi/2 at resonance
mx,my=mapper(0,4,0,np.pi,90,600,296,58)
f={'h':H,'pts':P(mx,my,E,d0),'Er':Er,
   'pxr':round(float(mx(Er)),2),'pyhalf':round(float(my(np.pi/2)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,1,2,3,4)],
   'yticks':[('0',round(float(my(0)),2)),('pi/2',round(float(my(np.pi/2)),2)),('pi',round(float(my(np.pi)),2))],
   'k':1.2,'d0q':0.40,'sigma':round(float((4*np.pi/1.2**2)*np.sin(0.40)**2),5)}
assert abs(f['sigma']-1.32337)<1e-4
i=np.argmin(abs(E-Er)); assert abs(d0[i]-np.pi/2)<0.02, "delta must pass pi/2 at resonance"
assert all(np.diff(d0)>0), "phase shift must increase monotonically through the resonance"
assert d0[0]<0.6 and d0[-1]>2.5
assert f['pts'][0][1]>f['pts'][-1][1], "delta must RISE on the page"
frame('F5',f['pts'],H); G['F5']=f

# ---------------- F6 variational energy curve
H=364; a=np.linspace(0.02,1.0,500); Ea=1.5*a-2*np.sqrt(2*a/np.pi)
astar=8/(9*np.pi); Emin=1.5*astar-2*np.sqrt(2*astar/np.pi)
mx,my=mapper(0,1.0,-0.55,0.30,92,600,268,56)
f={'h':H,'pts':P(mx,my,a,Ea),'astar':round(float(astar),6),'Emin':round(float(Emin),6),
   'EminEV':round(float(Emin*27.211386245988),4),'exact':-0.5,
   'pmin':(round(float(mx(astar)),2),round(float(my(Emin)),2)),
   'pex':round(float(my(-0.5)),2),'py0':round(float(my(0)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,0.25,0.5,0.75,1.0)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-0.5,-0.25,0,0.25)]}
assert abs(Emin+4/(3*np.pi))<1e-12 and abs(f['EminEV']+11.5489)<2e-3
assert Emin>-0.5, "variational bound must lie ABOVE the exact ground state"
assert abs(a[np.argmin(Ea)]-astar)<0.005
assert f['pmin'][1]<f['pex'], "minimum must sit above the exact line on the page"
assert f['pmin'][1]>f['py0'], "minimum energy is negative -> below the zero line"
frame('F6',f['pts'],H); G['F6']=f

json.dump(G,open('/tmp/fig19_geom.json','w'))
print("fig19 geometry OK")
print(f"  F1 m(0.5Tc)={G['F1']['msol']}  F2 T={G['F2']['T75']} K  F3 Cv20={G['F3']['cv20']}")
print(f"  F4 gap0={G['F4']['gap0']} gap05={G['F4']['gap05']}  F5 sigma={G['F5']['sigma']}  F6 Emin={G['F6']['EminEV']} eV")
