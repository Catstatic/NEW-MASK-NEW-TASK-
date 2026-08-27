"""Geometry for APEX FIGURES XXI (em+electronics) and XXII (solid+optics).
Writes /tmp/fig21_geom.json and /tmp/fig22_geom.json."""
import json, numpy as np
W=640
def mapper(x0,x1,y0,y1,px0,px1,pb,pt):
    assert x1>x0 and y1>y0 and pb>pt
    mx=lambda x: px0+(np.asarray(x,float)-x0)/(x1-x0)*(px1-px0)
    my=lambda y: pb+(np.asarray(y,float)-y0)/(y1-y0)*(pt-pb)
    assert float(my(y1))<float(my(y0)),"mapper inverted!"
    return mx,my
def frame(n,pts,h):
    for px,py in pts:
        assert -1<=px<=W+1, f"{n}: x={px:.2f} off-canvas"
        assert -1<=py<=h+1, f"{n}: y={py:.2f} off-canvas"
def P(mx,my,xs,ys): return [(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in zip(xs,ys)]

# ================= BANK 21 =================
G={}
# H1 RC low-pass Bode magnitude
H=364; R,C=4700.0,10e-9; fc=1/(2*np.pi*R*C)
f=np.logspace(np.log10(fc)-2,np.log10(fc)+2,501)
f=np.unique(np.concatenate([f,[fc]]))     # the corner must be ON the grid
mag=20*np.log10(1/np.sqrt(1+(f/fc)**2))
lx=np.log10(f/fc)
assert np.isclose(lx,0).any(), 'f = fc must be sampled'
mx,my=mapper(-2,2,-45,8,92,600,290,58)
d={'h':H,'pts':P(mx,my,lx,mag),'fc':round(float(fc),4),
   'pfc':round(float(mx(0)),2),'p3db':round(float(my(-20*np.log10(np.sqrt(2)))),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-2,-1,0,1,2)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-40,-30,-20,-10,0)]}
d['pm3']=(round(float(mx(0)),2),round(float(my(-3.0103)),2))
# asymptote slope must be -20 dB/decade far above fc
hi=lx>1.0; sl=np.polyfit(lx[hi],mag[hi],1)[0]
assert abs(sl+20)<0.2, f"roll-off must be -20 dB/decade, got {sl:.3f}"
assert abs(mag[np.argmin(abs(lx))]+3.0103)<1e-3, "must be -3 dB at the corner"
assert d['pts'][0][1]<d['pts'][-1][1], "gain must FALL with frequency on the page"
frame('H1',d['pts'],H); G['H1']=d
# H2 op-amp integrator waveforms
H=364; t=np.linspace(0,5e-3,500)
vin=np.where(t<2e-3,-0.5,0.0)
vout=np.where(t<2e-3,0.5*t/(100e3*10e-9),0.5*2e-3/(100e3*10e-9))
mx,my=mapper(0,5,-1.2,1.4,92,600,290,58)
d={'h':H,'vin':P(mx,my,t*1e3,vin),'vout':P(mx,my,t*1e3,vout),
   'vfinal':round(float(vout[-1]),6),'tau':1.0,
   'p2ms':(round(float(mx(2.0)),2),round(float(my(1.0)),2)),
   'pzero':round(float(my(0.0)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,1,2,3,4,5)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-1,-0.5,0,0.5,1)]}
assert abs(d['vfinal']-1.0)<1e-9
ramp=np.array(d['vout'])[t<2e-3]
assert abs(ramp[:,1]-np.polyval(np.polyfit(ramp[:,0],ramp[:,1],1),ramp[:,0])).max()<0.6, "integrator output must be a straight ramp"
assert ramp[0][1]>ramp[-1][1], "output must RISE for a negative input"
hold=np.array(d['vout'])[t>=2e-3]
assert abs(hold[:,1]-hold[0][1]).max()<0.6, "output must hold flat once the input returns to zero"
frame('H2',d['vin']+d['vout'],H); G['H2']=d
# H3 Schmitt trigger transfer characteristic (hysteresis)
H=364; Vs,R1,R2=12.0,10e3,47e3; ut=Vs*R1/R2
mx,my=mapper(-6,6,-14,14,92,600,290,58)
up=[(-6,-Vs),(ut,-Vs),(ut,Vs),(6,Vs)]
dn=[(6,Vs),(-ut,Vs),(-ut,-Vs),(-6,-Vs)]
d={'h':H,'up':[(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in up],
   'dn':[(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in dn],
   'ut':round(float(ut),6),'lt':round(float(-ut),6),'width':round(float(2*ut),6),
   'put':round(float(mx(ut)),2),'plt':round(float(mx(-ut)),2),
   'py0':round(float(my(0)),2),'px0':round(float(mx(0)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-6,-3,0,3,6)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-12,-6,0,6,12)]}
assert d['plt']<d['put'], "lower threshold must lie left of the upper one"
assert abs(d['width']-2*ut)<1e-5   # width is stored rounded to 6dp
frame('H3',d['up']+d['dn'],H); G['H3']=d
# H4 BJT voltage-divider bias load line + Q point
H=364; Vcc,Rc,Re=12.0,2.2e3,1e3
# clip the load line to the physical first quadrant: Vce from 0 up to Vcc.
# (Running Ic beyond Vcc/(Rc+Re) pushes Vce negative and draws outside the axes.)
Vce_ll=np.linspace(0.0,Vcc,300)
Ic_ax=(Vcc-Vce_ll)/(Rc+Re)
assert Ic_ax.min()>=0 and Vce_ll.min()>=0, "load line must stay in the first quadrant"
# The DC load line is Vce = Vcc - Ic(Rc+Re), which assumes Ie = Ic. The exact bias
# solution uses Ie = (beta+1)Ib, giving Vce = 7.7554 V -- 8.8 mV off the line. Plot the
# Q point ON the line (the standard graphical construction) and keep the exact value for
# the question, whose 3-figure answer (7.76 V) covers both.
Icq = 1.323675e-3
Vceq = Vcc - Icq*(Rc+Re)
mx,my=mapper(0,13,0,4.5,92,600,290,58)   # headroom so the saturation end clears the top tick
d={'h':H,'load':P(mx,my,Vce_ll*1,Ic_ax*1e3),
   'Icq':round(Icq*1e3,4),'Vceq':round(Vceq,4),
   'pq':(round(float(mx(Vceq)),2),round(float(my(Icq*1e3)),2)),
   'psat':(round(float(mx(0)),2),round(float(my(Vcc/(Rc+Re)*1e3)),2)),
   'pcut':(round(float(mx(Vcc)),2),round(float(my(0)),2)),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,3,6,9,12)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,1,2,3,4)]}
ld=np.array(d['load'])
assert abs(ld[:,1]-np.polyval(np.polyfit(ld[:,0],ld[:,1],1),ld[:,0])).max()<0.6, "load line must be straight"
assert min(np.hypot(ld[:,0]-d['pq'][0],ld[:,1]-d['pq'][1]))<2.0, "Q point must lie ON the load line"
assert abs(Vcc-Icq*(Rc+Re)-Vceq)<1e-9, "Q point must satisfy the load-line equation"
_Vth=12*10e3/57e3; _Rth=47e3*10e3/57e3; _Ib=(_Vth-0.7)/(_Rth+151*1e3)
_Vexact=Vcc-150*_Ib*Rc-151*_Ib*Re
assert abs(Vceq-_Vexact)<0.02, "graphical and exact Vce must agree to better than 20 mV"
d['VceExact']=round(float(_Vexact),4); d['IcExact']=round(float(150*_Ib*1e3),4)
assert d['psat'][1]<d['pcut'][1], "saturation end must be higher on the page"
_ld=np.array(d['load'])
assert _ld[:,0].min()>=92-0.5, "load line must not run left of the y axis"
assert _ld[:,1].max()<=290+0.5, "load line must not run below the x axis"
frame('H4',d['load'],H); G['H4']=d
json.dump(G,open('/tmp/fig21_geom.json','w'))
print("fig21 geometry OK:",{k:round(v['h']) for k,v in G.items()})
print(f"   H1 fc={G['H1']['fc']} Hz  H2 Vfinal={G['H2']['vfinal']} V  H3 UTP={G['H3']['ut']} width={G['H3']['width']}  H4 Q=({G['H4']['Vceq']} V,{G['H4']['Icq']} mA)")

# ================= BANK 22 =================
G2={}
# K1 BCS-like gap vs T
H=364; Tc=9.25
tr=np.linspace(0.001,1.0,400)
gapr=np.tanh(1.74*np.sqrt(np.maximum(1/tr-1,0)))     # standard interpolation
mx,my=mapper(0,1.0,0,1.15,92,600,290,58)
d={'h':H,'pts':P(mx,my,tr,gapr),'Tc':Tc,
   'gap0meV':round(float(3.53*8.617333262e-5*Tc*1000/2),4),
   'twogap':round(float(3.53*8.617333262e-5*Tc*1000),4),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,0.25,0.5,0.75,1.0)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,0.25,0.5,0.75,1.0)]}
assert gapr[0]>0.99, "gap must saturate at low T"
assert gapr[-1]<0.05, "gap must close at Tc"
assert all(np.diff(gapr)<1e-9), "gap must decrease monotonically with T"
assert d['pts'][0][1]<d['pts'][-1][1], "curve must fall on the page"
frame('K1',d['pts'],H); G2['K1']=d
# K2 p-n junction band/charge diagram (depletion widths)
H=300
Na,Nd=1e17,1e16
# derive the widths, never hard-code rounded ones (they must satisfy Na xp = Nd xn exactly)
_kT=1.380649e-23*300/1.602176634e-19; _ni=1.5e10
_Vbi=_kT*np.log(Na*Nd/_ni**2); _es=11.7*8.8541878128e-14
_W=np.sqrt(2*_es*_Vbi/1.602176634e-19*(1/Na+1/Nd))
W_um=float(_W*1e4); xn=float(_W*Na/(Na+Nd)*1e4); xp=float(_W*Nd/(Na+Nd)*1e4)
mx,my=mapper(-0.10,0.45,-1.3,1.3,92,600,250,70)
d={'h':H,'W':round(W_um,6),'xn':round(xn,6),'xp':round(xp,6),'Vbi':round(float(_Vbi),6),
   'pj':round(float(mx(0)),2),'pxn':round(float(mx(xn)),2),'pxp':round(float(mx(-xp)),2),
   'py0':round(float(my(0)),2),
   'ptop':round(float(my(1.0)),2),'pbot':round(float(my(-0.1)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-0.1,0,0.1,0.2,0.3,0.4)],
   'yticks':[]}
assert abs((xn+xp)-W_um)<1e-12, "widths must sum to W"
assert abs(Na*xp-Nd*xn)/(Na*xp)<1e-12, "charge neutrality Na xp = Nd xn"
assert xn>xp, "depletion must extend further into the lightly doped side"
assert abs(xn/xp-Na/Nd)/(Na/Nd)<1e-12, "width ratio must equal the doping ratio"
assert d['pxp']<d['pj']<d['pxn']
frame('K2',[(d['pxp'],d['py0']),(d['pxn'],d['py0'])],H); G2['K2']=d
# K3 Newton's rings radii
H=364; Rl,lam=1.5,589e-9
n=np.arange(1,16); rn=np.sqrt(n*lam*Rl)*1e3
mx,my=mapper(0,16,0,3.9,92,600,290,58)
d={'h':H,'pts':P(mx,my,n,rn),'r10':round(float(np.sqrt(10*lam*Rl)*1e3),4),
   'p10':(round(float(mx(10)),2),round(float(my(np.sqrt(10*lam*Rl)*1e3)),2)),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,4,8,12,16)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,1,2,3)]}
# r must go as sqrt(n): r^2 linear in n
assert abs(np.polyfit(n,rn**2,1)[1])<1e-9, "r^2 must be proportional to n with zero intercept"
assert all(np.diff(rn)>0) and all(np.diff(np.diff(rn))<0), "radii increase but crowd together"
frame('K3',d['pts'],H); G2['K3']=d
# K4 fibre acceptance cone
H=300
d={'h':H,'n1':1.48,'n2':1.46,'NA':round(float(np.sqrt(1.48**2-1.46**2)),6),
   'theta':round(float(np.degrees(np.arcsin(np.sqrt(1.48**2-1.46**2)))),4),
   'V':round(float(2*np.pi*2e-6*np.sqrt(1.48**2-1.46**2)/1.31e-6),6),
   'cx':256.0,'cy':150.0,'coreR':24.0,'cladR':50.0,'len':310.0}
assert d['NA']<1 and 0<d['theta']<90
assert d['coreR']<d['cladR'], 'core must be inside the cladding'
import math as _m
assert d['cy']-d['cladR']>40 and d['cy']+d['cladR']<d['h']-50, 'fibre must fit the panel'
assert 120*_m.tan(_m.radians(d['theta']))+d['cy']<d['h']-50, 'cone must fit the panel'
assert d['V']<2.405, "must be single mode for the question to be sound"
G2['K4']=d
json.dump(G2,open('/tmp/fig22_geom.json','w'))
print("fig22 geometry OK")
print(f"   K1 2gap={G2['K1']['twogap']} meV  K2 W={G2['K2']['W']} um xn/xp={G2['K2']['xn']/G2['K2']['xp']:.2f}  K3 r10={G2['K3']['r10']} mm  K4 NA={G2['K4']['NA']} V={G2['K4']['V']}")
