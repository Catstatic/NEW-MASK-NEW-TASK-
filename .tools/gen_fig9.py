import math, json
def P(p): return "M"+" ".join(f"{x:.0f},{y:.0f}" for x,y in p)
out={}

# ---- Q3 central-force conics r = p/(1+e cos th) ----
cx,cy,sc=250,126,26
def conic(e,n=300,rmax=4.6,p=1.0):
    pts=[]
    for i in range(n+1):
        th=-math.pi+2*math.pi*i/n
        d=1+e*math.cos(th)
        if d<=0.02: 
            if pts: pts.append(None)
            continue
        r=p/d
        if r>rmax:
            if pts: pts.append(None)
            continue
        X=cx+sc*r*math.cos(th); Y=cy-sc*r*math.sin(th)
        if not (34<X<372 and 34<Y<226):        # keep strictly inside the frame
            if pts: pts.append(None)
            continue
        pts.append((X,Y))
    segs=[];cur=[]
    for q in pts:
        if q is None:
            if len(cur)>1: segs.append(cur)
            cur=[]
        else: cur.append(q)
    if len(cur)>1: segs.append(cur)
    return " ".join(P(s) for s in segs)
out['Q3']=dict(ell=conic(0.0,p=0.62),ell2=conic(0.55),par=conic(1.0),hyp=conic(1.6),cx=cx,cy=cy)
print("Q3 conics: e=0 circle, e=0.55 ellipse, e=1 parabola (E=0), e=1.6 hyperbola")

# ---- Q5 rocket: v/ve = ln(m0/m) ----
def rx(r): return 64+(r-1)/6.0*350
def ry(v): return 194-v/2.0*152
rk=[(rx(1+6.0*i/120), ry(math.log(1+6.0*i/120))) for i in range(121)]
out['Q5']=dict(curve=P(rk),y0=round(ry(0)),x0=round(rx(1)),
  xe=round(rx(math.e)),ye=round(ry(1.0)),y1=round(ry(1.0)))
print("Q5 rocket: mass ratio e=2.718 -> dv=ve ; ratio e^2=7.39 -> dv=2ve")

# ---- Q7 Rutherford b vs theta:  b = (D/2) cot(th/2) ----
def bx(t): return 62+t/180.0*356
def by(b): return 196-b/3.0*152
ru=[(bx(t), by(0.5/math.tan(math.radians(t)/2))) for t in [i*180/200 for i in range(6,201)]
    if 0.5/math.tan(math.radians(t)/2) <= 3.0]
out['Q7']=dict(curve=P(ru),y0=round(by(0)),x0=round(bx(0)),
  x90=round(bx(90)),y90=round(by(0.5/math.tan(math.radians(45)))),x180=round(bx(180)))
print("Q7 Rutherford: b->inf as th->0 (grazing); b->0 as th->180 (head-on)")

# ---- Q8 gamma spectrum: Compton continuum + edge + photopeak ----
E0=0.662; me=0.511
edge=2*E0*E0/(me+2*E0)
back=E0-edge
def gx(E): return 58+E/0.80*366
def gy(c): return 196-c*146
sp=[]
for i in range(401):
    E=0.80*i/400
    v=0.0
    if E<edge: v=0.30+0.34*(E/edge)**2.4          # Compton continuum rising to the edge
    if E<edge: v*= 1/(1+math.exp((E-edge)/0.004)) # sharp cut at the edge
    v+=0.92*math.exp(-0.5*((E-E0)/0.021)**2)      # full-energy photopeak
    v+=0.42*math.exp(-0.5*((E-back)/0.016)**2)    # backscatter peak
    sp.append((gx(E),gy(min(v,1.0))))
out['Q8']=dict(curve=P(sp),y0=round(gy(0)),
  xedge=round(gx(edge)),xpk=round(gx(E0)),xback=round(gx(back)))
print("Q8 Cs-137: E=%.3f  Compton edge=%.4f MeV  backscatter=%.4f"%(E0,edge,back))

# ---- Q9 nuclear radius R = R0 A^(1/3) ----
def nx(a13): return 64+(a13-1.5)/5.2*352
def ny(R): return 194-R/8.4*150
ln=[(nx(1.5+5.2*i/80), ny(1.2*(1.5+5.2*i/80))) for i in range(81)]
mk={A:[round(nx(A**(1/3))),round(ny(1.2*A**(1/3)))] for A in (27,125,216)}
out['Q9']=dict(line=P(ln),mk=mk,y0=round(ny(0)),x0=round(nx(1.5)))
print("Q9 R=1.2A^(1/3): A=125 -> A^(1/3)=5.0 -> R=6.0 fm")

# ---- Q10 fission barrier V vs deformation ----
def dx(d): return 62+d/5.0*356
def dy(v): return 176-v/1.35*136
fb=[]
for i in range(201):
    d=5.0*i/200
    v=1.02*math.exp(-((d-1.55)/1.05)**2)-0.62/(1+math.exp(-(d-2.9)*2.1))+0.02
    fb.append((dx(d),dy(v)))
out['Q10']=dict(curve=P(fb),y0=round(dy(0)),x0=round(dx(0)),
  xtop=round(dx(1.55)),ytop=round(dy(1.04)),xsc=round(dx(4.6)),ysc=round(dy(-0.58)))
print("Q10 fission: barrier peak = saddle point; beyond scission Coulomb repulsion drives fragments apart")

# ---- Q12 neutron attenuation I=I0 exp(-mu x) semilog + linear ----
def ax(x): return 62+x/5.0*356
def ay(v): return 192-v*148
at=[(ax(5.0*i/140), ay(math.exp(-0.55*(5.0*i/140)))) for i in range(141)]
hl=math.log(2)/0.55
out['Q12']=dict(curve=P(at),y0=round(ay(0)),x0=round(ax(0)),
  xh=round(ax(hl)),yh=round(ay(0.5)),y1=round(ay(1.0)))
print("Q12 attenuation: I/I0=0.5 at x=ln2/mu=%.3f (half-value layer)"%hl)

json.dump(out,open('/home/user/.tools/fig9_paths.json','w'))
print("sizes:",{k:len(str(v)) for k,v in out.items()})
