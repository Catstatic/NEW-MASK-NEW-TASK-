import math, json
def P(p): return "M"+" ".join(f"{x:.0f},{y:.0f}" for x,y in p)
out={}

# ---- Q3 Moseley plot sqrt(nu) = a(Z-1) ----
def mx(Z): return 62+(Z-10)/42*352
def my(s): return 196-s/2.6*152
a=0.0605                      # arbitrary slope units
line=[(mx(10+42*i/80), my(a*(10+42*i/80-1))) for i in range(81)]
mk={Z:[round(mx(Z)),round(my(a*(Z-1)))] for Z in (20,30,40)}
out['Q3']=dict(line=P(line),mk=mk,y0=round(my(0)),x0=round(mx(10)))
print("Q3 Moseley: sqrt(nu) linear in Z, intercept at Z=1 (screening)")

# ---- Q5 rigid-rotor rotational spectrum, equally spaced 2B ----
def rx(v): return 58+v/120.0*368
out['Q5']=dict(lines=[[round(rx(20*(j+1))),20*(j+1)] for j in range(5)],y0=190,ytop=64)
print("Q5 lines at 20,40,60,80,100 cm-1 -> spacing 2B=20 -> B=10")

# ---- Q7 Legendre polynomials ----
def P0(x):return 1.0
def P1(x):return x
def P2(x):return 0.5*(3*x*x-1)
def P3(x):return 0.5*(5*x**3-3*x)
def lx(x): return 232+x*168
def ly(v): return 120-v*74
leg={}
for nm,f in (('p0',P0),('p1',P1),('p2',P2),('p3',P3)):
    leg[nm]=P([(lx(-1+2*i/120), ly(f(-1+2*i/120))) for i in range(121)])
anch={'a0':(-0.55,P0(-0.55)),'a1':(0.62,P1(0.62)),'a2':(0.0,P2(0.0)),'a3':(-0.62,P3(-0.62))}
out['Q7']=dict(**leg,y0=round(ly(0)),y1=round(ly(1)),ym1=round(ly(-1)),
               xL=round(lx(-1)),xR=round(lx(1)),cx=round(lx(0)),
               **{k+'x':round(lx(v[0])) for k,v in anch.items()},
               **{k+'y':round(ly(v[1])) for k,v in anch.items()})
print('Q7 label anchors:',{k:(round(v[0],2),round(v[1],2)) for k,v in anch.items()})
print("Q7 Legendre: P_n(1)=1 all n; P2 has 2 zeros, P3 has 3 zeros (parity alternates)")

# ---- Q8 Gaussian with +-1 sigma shaded ----
def gx(z): return 234+z/3.4*186
def gy(v): return 190-v*136
g=[(gx(-3.4+6.8*i/160), gy(math.exp(-0.5*(-3.4+6.8*i/160)**2))) for i in range(161)]
sh=[(gx(-1),gy(0))]+[(gx(-1+2*i/60), gy(math.exp(-0.5*(-1+2*i/60)**2))) for i in range(61)]+[(gx(1),gy(0))]
def erf(x): return math.erf(x)
out['Q8']=dict(curve=P(g),shade=P(sh)+" Z",y0=round(gy(0)),cx=round(gx(0)),
               xm1=round(gx(-1)),xp1=round(gx(1)),ypk=round(gy(1)))
print("Q8 area within +-1 sigma = %.4f  (+-2 sigma = %.4f)"%(erf(1/math.sqrt(2)),erf(2/math.sqrt(2))))

# ---- Q9 ellipse from quadratic form, semi-axes 1/2 and 1 -> eigenvalues 4 and 1 ----
cx,cy=228,124; A,Bx=52,104
ell=[(cx+A*math.cos(2*math.pi*i/120), cy-Bx*math.sin(2*math.pi*i/120)) for i in range(121)]
out['Q9']=dict(ell=P(ell)+" Z",cx=cx,cy=cy,ax=A,by=Bx)
print("Q9 x^T A x =1 with semi-axes a=1/2 (x), b=1 (y) -> eigenvalues 1/a^2=4, 1/b^2=1")

# ---- Q10 rect <-> sinc Fourier pair ----
def sx(f): return 236+f/4.2*180
def sy(v): return 118-v*66
sinc=[]
for i in range(281):
    f=-4.2+8.4*i/280
    v=1.0 if abs(f)<1e-9 else math.sin(math.pi*f)/(math.pi*f)
    sinc.append((sx(f),sy(v)))
out['Q10']=dict(sinc=P(sinc),y0=round(sy(0)),cx=round(sx(0)),
                z1=round(sx(1)),zm1=round(sx(-1)),ytop=round(sy(1)))
print("Q10 rect width T <-> sinc, first zero at f=1/T; narrower rect => broader sinc")

# ---- Q11 delta sequence: Gaussians of shrinking width, unit area ----
def dxp(x): return 230+x*150
def dyp(v): return 194-v*140
seq={}
for k,(s,nm) in enumerate(((0.60,'w'),(0.30,'m'),(0.15,'n'))):
    pk=1/(s*math.sqrt(2*math.pi))
    scale=1/ (1/(0.15*math.sqrt(2*math.pi)))       # normalise tallest to 1
    seq[nm]=P([(dxp(-1.5+3*i/200), dyp(1/(s*math.sqrt(2*math.pi))*math.exp(-0.5*((-1.5+3*i/200)/s)**2)*scale)) for i in range(201)])
out['Q11']=dict(**seq,y0=round(dyp(0)),cx=round(dxp(0)))
print("Q11 delta sequence: peak 1/(s sqrt(2pi)) grows, width shrinks, AREA stays 1")

# ---- Q12 energy-momentum hyperbola E^2 = p^2c^2 + m^2c^4 ----
def ex(p): return 232+p/3.4*186
def ey(E): return 200-E/3.8*158
hyp=[(ex(-3.4+6.8*i/160), ey(math.sqrt(1+(-3.4+6.8*i/160)**2))) for i in range(161)]
asyU=[(ex(-3.4),ey(3.4)),(ex(0),ey(0)),(ex(3.4),ey(3.4))]
out['Q12']=dict(hyp=P(hyp),asy=P(asyU),y0=round(ey(0)),cx=round(ex(0)),
                ym=round(ey(1.0)))
print("Q12 hyperbola vertex at E=mc^2 (p=0); asymptote E=pc is the massless/light line")

json.dump(out,open('/home/user/.tools/fig8_paths.json','w'))
print("sizes:",{k:len(str(v)) for k,v in out.items()})
