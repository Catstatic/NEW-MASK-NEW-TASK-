import math, json
def P(p): return "M"+" ".join(f"{x:.0f},{y:.0f}" for x,y in p)
out={}

# ---- Q2 BE vs FD vs MB occupation, x=(E-mu)/kT ----
def bx(x): return 66+(x-0.45)/2.55*352
def by(f): return 196-min(f,2.2)/2.2*152
be=[(bx(0.45+2.55*i/120), by(1/(math.exp(0.45+2.55*i/120)-1))) for i in range(121)]
fd=[(bx(0.45+2.55*i/120), by(1/(math.exp(0.45+2.55*i/120)+1))) for i in range(121)]
mb=[(bx(0.45+2.55*i/120), by(math.exp(-(0.45+2.55*i/120)))) for i in range(121)]
out['Q2']=dict(be=P(be),fd=P(fd),mb=P(mb),y0=round(by(0)),y1=round(by(1)),x0=round(bx(0.45)))
print("Q2 x=0.45: BE=%.2f MB=%.2f FD=%.2f (MB between) | x=3: BE=%.3f MB=%.3f FD=%.3f"%(
 1/(math.exp(.45)-1),math.exp(-.45),1/(math.exp(.45)+1),1/(math.exp(3)-1),math.exp(-3),1/(math.exp(3)+1)))

# ---- Q3 waveguide dispersion w=sqrt(wc^2+(c b)^2) ----
wc=1.0
def wx(b): return 62+b/3.2*352
def wy(w): return 194-w/3.5*152
disp=[(wx(3.2*i/110), wy(math.sqrt(wc**2+(3.2*i/110)**2))) for i in range(111)]
light=[(wx(0),wy(0)),(wx(3.2),wy(3.2))]
out['Q3']=dict(disp=P(disp),light=P(light),ywc=round(wy(wc)),y0=round(wy(0)),x0=round(wx(0)))
print("Q3 cutoff at b=0 -> w=wc=%.1f ; asymptote approaches light line"%wc)

# ---- Q4 grating N-slit intensity, N=5 ----
d_lam=2.2
def gx(s): return 236+s/1.15*172
def gy(I): return 196-I*150
pts=[]
for i in range(561):
    s=-1.15+2.3*i/560
    a=math.pi*d_lam*s
    v=1.0 if abs(math.sin(a))<1e-9 else (math.sin(5*a)/(5*math.sin(a)))**2
    pts.append((gx(s),gy(v)))
out['Q4']=dict(curve=P(pts),y0=round(gy(0)),
  m0=round(gx(0)),m1=round(gx(1/d_lam)),mm1=round(gx(-1/d_lam)))
print("Q4 N=5 grating: principal maxima at sin th = m*lam/d ; secondary maxima N-2=3")

# ---- Q7 BJT common-emitter output characteristics ----
def cx(v): return 62+v/12.0*360
def cy(i): return 196-i/6.0*152
fams=[]
for ib,ic in ((10,1.2),(20,2.4),(30,3.6),(40,4.8)):
    pts=[]
    for i in range(121):
        v=12.0*i/120
        val=ic*(1-math.exp(-v/0.45))*(1+0.012*v)
        pts.append((cx(v),cy(val)))
    fams.append((ib,P(pts),round(cy(ic*1.02))))
out['Q7']=dict(f=fams,y0=round(cy(0)),
  load=P([(cx(0),cy(5.0)),(cx(10.0),cy(0))]),
  qx=round(cx(5.2)),qy=round(cy(2.45)))
print("Q7 load line: Vcc=10V, Ic_sat=5mA -> Rc=2k ; Q at Ib=20uA")

# ---- Q8 superconductor Hc(T)=Hc0(1-(T/Tc)^2) ----
def sx(t): return 64+t/1.12*352
def sy(h): return 194-h/1.08*150
hc=[(sx(1.12*i/110), sy(max(1-(1.12*i/110)**2,0))) for i in range(int(110/1.12)+1)]
out['Q8']=dict(curve=P(hc),xtc=round(sx(1.0)),y0=round(sy(0)),yh0=round(sy(1.0)),x0=round(sx(0)))
print("Q8 Hc parabola: Hc(0)=Hc0, Hc(Tc)=0, Hc(0.5Tc)=%.2f Hc0"%(1-0.25))

# ---- Q9 Bessel J0, J1 ----
def J(n,x,N=400):
    h=math.pi/N; s=0
    for i in range(N+1):
        t=i*h; f=math.cos(n*t-x*math.sin(t))
        s+=f*(1 if i in(0,N) else (4 if i%2 else 2))
    return s*h/3/math.pi
def jx(x): return 62+x/12.0*360
def jy(v): return 118-v*72
j0=[(jx(12.0*i/160), jy(J(0,12.0*i/160))) for i in range(161)]
j1=[(jx(12.0*i/160), jy(J(1,12.0*i/160))) for i in range(161)]
out['Q9']=dict(j0=P(j0),j1=P(j1),y0=round(jy(0)),ytop=round(jy(1.0)))
print("Q9 J0(0)=%.3f J1(0)=%.3f | first zero J0 at x=%.3f"%(J(0,0),J(1,0),2.4048))

# ---- Q12 SHO parabola with equally spaced levels ----
def px(x): return 232+x*74
def py(E): return 202-E*30
par=[(px(-2.3+4.6*i/120), py(0.5*(-2.3+4.6*i/120)**2*2.2)) for i in range(121)]
lv=[]
for n in range(4):
    E=(n+0.5)*1.15
    xt=math.sqrt(2*E/2.2)
    lv.append((n,round(px(-xt)),round(px(xt)),round(py(E))))
out['Q12']=dict(par=P(par),lv=lv,y0=round(py(0)),cx=round(px(0)))
print("Q12 levels equally spaced by hbar*omega; ZPE = half spacing above the well bottom")

json.dump(out,open('/home/user/.tools/fig7_paths.json','w'))
print("sizes:",{k:len(str(v)) for k,v in out.items()})
