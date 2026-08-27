#!/usr/bin/env python3
"""Regenerate /tmp/fig14_geom.json (kept in .tools so a /tmp wipe is recoverable)."""
import numpy as np, json
G={}
def fmt(p): return " ".join("%.1f,%.1f"%q for q in p)
# F1 Brayton on T-s
g=1.4; rp=8.0; cp=1.005; T1,T3=300.0,1400.0
T2=T1*rp**((g-1)/g); T4=T3*rp**(-(g-1)/g)
s3=cp*np.log(T3/T2)
px0,px1,py0,py1=100.0,440.0,205.0,55.0
smax=s3*1.35; Tmax=1600.0
sx=lambda s:px0+(s+0.15*s3)/smax*(px1-px0); sy=lambda T:py0-T/Tmax*(py0-py1)
sv=np.linspace(0,s3,120)
hi=[(sx(s),sy(T2*np.exp(s/cp))) for s in sv]
lo=[(sx(s),sy(T1*np.exp(s/cp))) for s in sv]
assert all(h[1]<l[1] for h,l in zip(hi,lo)), "isobars cross"
assert all(py1<=p[1]<=py0 for p in hi+lo), "outside frame"
G["F1"]=dict(hi=fmt(hi),lo=fmt(lo),x2=sx(0),y2=sy(T2),x3=sx(s3),y3=sy(T3),
             x1=sx(0),y1=sy(T1),x4=sx(s3),y4=sy(T4),x0=px0,y0=py0)
# F3 Newton cooling
k=np.log(70.0/40.0)/10.0
t=np.linspace(0,30,400); T=20.0+70.0*np.exp(-k*t)
px0,px1,py0,py1=100.0,440.0,200.0,58.0
sxx=lambda X:px0+X/30.0*(px1-px0); syy=lambda Y:py0-(Y-10.0)/85.0*(py0-py1)
assert abs((20+70*np.exp(-k*10))-60.0)<1e-9
G["F3"]=dict(curve=fmt([(sxx(a),syy(b)) for a,b in zip(t,T)]),yamb=syy(20.0),
             x0=px0,y0=py0,x1=px1,t10=sxx(10.0),y60=syy(60.0),y90=syy(90.0),
             y40=syy(40.0),t40=sxx(np.log(70.0/20.0)/k))
# F4 Einstein vs Debye
R=8.314462618
x=np.linspace(0.04,1.6,400)
E=3*R*(1/x)**2*np.exp(1/x)/(np.exp(1/x)-1)**2
D=[]
for uu in x:
    xd=1.0/uu; z=np.linspace(1e-6,xd,600)
    D.append(9*R*(uu**3)*np.trapezoid(z**4*np.exp(z)/(np.exp(z)-1)**2,z))
D=np.array(D)
assert all(D[:120]>E[:120]), "Debye must exceed Einstein at low T"
px0,px1,py0,py1=100.0,440.0,200.0,58.0
sx4=lambda u:px0+u/1.6*(px1-px0); sy4=lambda C:py0-C/(3*R*1.08)*(py0-py1)
G["F4"]=dict(ein=fmt([(sx4(a),sy4(b)) for a,b in zip(x,E)]),
             deb=fmt([(sx4(a),sy4(b)) for a,b in zip(x,D)]),
             ydp=sy4(3*R),x0=px0,y0=py0,x1=px1)
# F6 RLC ringdown
L,Cf,Rr=10e-3,100e-9,50.0
w0=1/np.sqrt(L*Cf); al=Rr/(2*L); wd=np.sqrt(w0**2-al**2)
tt=np.linspace(0,1.2e-3,900); v=np.exp(-al*tt)*np.cos(wd*tt)
px0,px1=100.0,440.0
sx6=lambda T_:px0+T_/1.2e-3*(px1-px0); sy6=lambda V:130.0-V*66.0
G["F6"]=dict(curve=fmt([(sx6(a),sy6(b)) for a,b in zip(tt,v)]),
             env=fmt([(sx6(a),sy6(np.exp(-al*a))) for a in tt]),
             envn=fmt([(sx6(a),sy6(-np.exp(-al*a))) for a in tt]),
             ymid=sy6(0),x0=px0,x1=px1)
# F11 Curie-Weiss
T11=np.linspace(0,320,300)
px0,px1,py0,py1=100.0,440.0,200.0,56.0
sx11=lambda T_:px0+T_/320.0*(px1-px0); sy11=lambda Y:py0-Y/3.2*(py0-py1)
G["F11"]=dict(para=fmt([(sx11(a),sy11(a/120.0)) for a in T11]),
  ferro=fmt([(sx11(a),sy11(max((a-120.0)/120.0,0))) for a in T11 if a>=120]),
  anti=fmt([(sx11(a),sy11((a+120.0)/120.0)) for a in T11]),
  xTc=sx11(120.0),y0=py0,x0=px0,x1=px1,yint=sy11(1.0))
# F12 resistivity
T12=np.linspace(2,300,400)
met=0.12+T12/300.0*0.85
sem=2.6*np.exp(-(T12-2)/95.0)+0.06
px0,px1,py0,py1=100.0,440.0,200.0,56.0
sx12=lambda T_:px0+T_/300.0*(px1-px0); sy12=lambda Y:py0-Y/2.9*(py0-py1)
G["F12"]=dict(met=fmt([(sx12(a),sy12(b)) for a,b in zip(T12,met)]),
  sem=fmt([(sx12(a),sy12(b)) for a,b in zip(T12,sem)]),
  sup=fmt([(sx12(a),sy12(0.10+(a-40)/300.0*0.8)) for a in T12 if a>=40]),
  supflat=fmt([(sx12(a),sy12(0.0)) for a in [2,40]]),
  xTc=sx12(40.0),y0=py0,x0=px0,x1=px1)
json.dump(G,open("/tmp/fig14_geom.json","w"))
print("regenerated /tmp/fig14_geom.json:",list(G))
