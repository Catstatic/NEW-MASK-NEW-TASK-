#!/usr/bin/env python3
"""Regenerate /tmp/fig15_geom.json (persistent so a /tmp wipe is one command to fix)."""
import numpy as np, json
G={}
def fmt(p): return " ".join("%.1f,%.1f"%q for q in p)

# ---- F2 brachistochrone: cycloid vs straight chord ------------------------
a=1.0
th=np.linspace(0,np.pi,240)
xc=a*(th-np.sin(th)); yc=a*(1-np.cos(th))
X0,X1=110.0,400.0; Y0=70.0
sx=lambda x:X0+x/(np.pi*a)*(X1-X0)
sy=lambda y:Y0+y/(2*a)*110.0
cyc=[(sx(x),sy(y)) for x,y in zip(xc,yc)]
assert abs(cyc[-1][0]-X1)<0.6 and abs(cyc[-1][1]-(Y0+110.0))<0.6
G["F2"]=dict(cyc=fmt(cyc),x0=X0,y0=Y0,x1=X1,y1=Y0+110.0)

# ---- F4 Duffing double-well potential + phase portrait --------------------
x=np.linspace(-1.75,1.75,300)
V=-x**2/2+x**4/4
PX0,PX1=250.0,438.0
vx=lambda X:PX0+(X+1.75)/3.5*(PX1-PX0)
vy=lambda Y:150.0-(Y+0.25)/0.85*96.0
G["F4"]=dict(pot=fmt([(vx(a_),vy(b)) for a_,b in zip(x,V)]),
             vx0=vx(0.0),vy0=vy(0.0),vxm=vx(-1.0),vxp=vx(1.0),vym=vy(-0.25))
# phase portrait: level sets of E = p^2/2 + V(x)
CX,CY=126.0,126.0; SX,SY=52.0,46.0
orb={}
for name,E in (("in1",-0.18),("in2",-0.08),("sep",0.0),("out",0.16)):
    pts=[]
    for xx in np.linspace(-1.8,1.8,900):
        val=2*(E-(-xx**2/2+xx**4/4))
        if val>=0:
            pts.append((xx,np.sqrt(val)))
    if not pts: continue
    up=[(CX+p[0]*SX,CY-p[1]*SY) for p in pts]
    dn=[(CX+p[0]*SX,CY+p[1]*SY) for p in reversed(pts)]
    # split into connected branches by x-gap so disjoint wells are not joined
    def branches(seq):
        out=[[seq[0]]]
        for q in seq[1:]:
            if abs(q[0]-out[-1][-1][0])>14.0: out.append([q])
            else: out[-1].append(q)
        return out
    orb[name]=[fmt(b) for b in branches(up)]+[fmt(b) for b in branches(dn)]
G["F4"]["orb"]=orb
G["F4"].update(cx=CX,cy=CY,sx=SX,sy=SY)

# ---- F7 Gibbs phenomenon: partial sums of a square wave -------------------
xs=np.linspace(-0.55,0.55,1400)
def part(t,N): return sum(4/(np.pi*(2*k+1))*np.sin((2*k+1)*np.pi*t) for k in range(N))
X0,X1=104.0,440.0; YM=132.0; AMP=54.0
gx=lambda t:X0+(t+0.55)/1.10*(X1-X0)
gy=lambda v:YM-v*AMP
G["F7"]=dict(
  sq=fmt([(gx(-0.55),gy(-1)),(gx(-0.001),gy(-1)),(gx(0.001),gy(1)),(gx(0.55),gy(1))]),
  n3=fmt([(gx(t),gy(part(t,3))) for t in xs]),
  n9=fmt([(gx(t),gy(part(t,9))) for t in xs]),
  n40=fmt([(gx(t),gy(part(t,40))) for t in xs]),
  ymid=YM,x0=X0,x1=X1,y1=gy(1.0),yov=gy(1.17898))
pk=max(part(np.linspace(1e-5,0.3,40000),40))
assert 1.17<pk<1.19, pk

# ---- F8 radius of convergence: poles at +-i, centre at z=2 ----------------
CX,CY,S=214.0,130.0,44.0
G["F8"]=dict(cx=CX,cy=CY,s=S,
  px=CX,py=CY-S,qx=CX,qy=CY+S,
  ax=CX+2*S,ay=CY,R=np.sqrt(5.0)*S)
assert abs(np.hypot(2,1)-np.sqrt(5))<1e-12

# ---- F11 conformal map w = z^2 --------------------------------------------
def gridlines(u0,u1,v0,v1,n=5,m=160):
    hs,vs=[],[]
    for u in np.linspace(u0,u1,n):
        hs.append([(u,v) for v in np.linspace(v0,v1,m)])
    for v in np.linspace(v0,v1,n):
        vs.append([(u,v) for u in np.linspace(u0,u1,m)])
    return hs+vs
ZX,ZY,ZS=112.0,132.0,40.0
WX,WY,WS=330.0,132.0,11.0
zl=gridlines(0.2,1.4,0.2,1.4)
G["F11"]=dict(
  z=[fmt([(ZX+p[0]*ZS,ZY-p[1]*ZS) for p in ln]) for ln in zl],
  w=[fmt([(WX+(p[0]**2-p[1]**2)*WS,WY-(2*p[0]*p[1])*WS) for p in ln]) for ln in zl],
  zx=ZX,zy=ZY,wx=WX,wy=WY)

# ---- F12 linear map of the unit square ------------------------------------
OX,OY,SS=150.0,178.0,46.0
sq=[(0,0),(1,0),(1,1),(0,1),(0,0)]
A=np.array([[2.0,1.0],[1.0,2.0]])
im=[tuple(A.dot(np.array(p))) for p in sq]
G["F12"]=dict(
  sq=fmt([(OX+p[0]*SS,OY-p[1]*SS) for p in sq]),
  im=fmt([(OX+p[0]*SS*0.62,OY-p[1]*SS*0.62) for p in im]),
  ox=OX,oy=OY,s=SS,
  e1=fmt([(OX,OY),(OX+1.0*SS*0.62*3,OY-1.0*SS*0.62*3)]),
  e2=fmt([(OX,OY),(OX+1.0*SS*0.62,OY+1.0*SS*0.62)]))
json.dump(G,open("/tmp/fig15_geom.json","w"))
print("saved /tmp/fig15_geom.json:",list(G))
