"""Geometry for APEX FIGURES XX (em + thermo). -> /tmp/fig20_geom.json"""
import json, numpy as np
W=640; G={}
def mapper(x0,x1,y0,y1,px0,px1,pb,pt):
    assert x1>x0 and y1>y0 and pb>pt
    mx=lambda x: px0+(np.asarray(x,float)-x0)/(x1-x0)*(px1-px0)
    my=lambda y: pb+(np.asarray(y,float)-y0)/(y1-y0)*(pt-pb)
    assert float(my(y1))<float(my(y0)),"mapper inverted!"
    return mx,my
def frame(n,pts,h):
    for px,py in pts:
        assert -1<=px<=W+1, f"{n}: x={px:.2f} out of frame"
        assert -1<=py<=h+1, f"{n}: y={py:.2f} out of frame"
def P(mx,my,xs,ys): return [(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in zip(xs,ys)]

# G1 standing wave on a mismatched line (VSWR)
H=364; Z0,ZL=50.0,25+75j
Gm=(ZL-Z0)/(ZL+Z0); mag=abs(Gm); ph=np.angle(Gm)
z=np.linspace(0,2.0,1601)                     # in wavelengths from the load
# the envelope extrema occur where (ph - 4 pi z) is a multiple of pi; make sure the
# grid lands on them exactly, otherwise max/min (and hence VSWR) are under-sampled
_zext=[(ph-k*np.pi)/(4*np.pi) for k in range(-8,9)]
_zext=[v for v in _zext if 0<=v<=2.0]
z=np.unique(np.concatenate([z,_zext]))
env=abs(1+mag*np.exp(1j*(ph-4*np.pi*z)))
mx,my=mapper(0,2.0,0,2.0,90,600,292,58)
f={'h':H,'env':P(mx,my,z,env),'vswr':round(float((1+mag)/(1-mag)),4),'mag':round(float(mag),6),
   'vmax':round(float(env.max()),4),'vmin':round(float(env.min()),4),
   'py1':round(float(my(1.0)),2),'py0':round(float(my(0)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (0,0.5,1.0,1.5,2.0)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,0.5,1.0,1.5,2.0)]}
imax=int(np.argmax(env)); imin=int(np.argmin(env))
f['pmax']=(round(float(mx(z[imax])),2),round(float(my(env[imax])),2))
f['pmin']=(round(float(mx(z[imin])),2),round(float(my(env[imin])),2))
assert abs(f['vswr']-6.8541)<2e-3
assert abs(env.max()-(1+mag))<1e-9 and abs(env.min()-(1-mag))<1e-9, (env.max(),1+mag,env.min(),1-mag)
assert abs(f['vswr']-env.max()/env.min())<1e-4, "VSWR must equal max/min of the drawn envelope"  # f['vswr'] is stored rounded to 4dp
# maxima repeat every half wavelength
pk=[z[i] for i in range(1,len(z)-1) if env[i]>env[i-1] and env[i]>env[i+1]]
assert len(pk)>=3 and abs((pk[1]-pk[0])-0.5)<0.02, f"maxima spacing must be lambda/2, got {np.diff(pk)[:3]}"
assert f['pmax'][1]<f['pmin'][1], "max must be higher on the page than min"
frame('G1',f['env'],H); G['G1']=f

# G2 skin depth vs frequency (log-log)
H=364; mu0=4e-7*np.pi; sig=5.96e7
fr=np.logspace(1,10,400); dl=np.sqrt(2/(2*np.pi*fr*mu0*sig))
lx,ly=np.log10(fr),np.log10(dl*1e6)          # microns
mx,my=mapper(1,10,-1,4,92,600,292,58)
f={'h':H,'pts':P(mx,my,lx,ly),
   'xticks':[(v,round(float(mx(v)),2)) for v in (2,4,6,8,10)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-1,0,1,2,3,4)],
   'd1M':round(float(np.sqrt(2/(2*np.pi*1e6*mu0*sig))*1e6),4)}
f['p1M']=(round(float(mx(6.0)),2),round(float(my(np.log10(f['d1M']))),2))
assert abs(f['d1M']-65.1924)<1e-3
sl=np.polyfit(lx,ly,1)[0]; assert abs(sl+0.5)<1e-6, f"log-log slope must be -1/2, got {sl}"
assert f['pts'][0][1]<f['pts'][-1][1], "skin depth must FALL with frequency (curve descends)"
frame('G2',f['pts'],H); G['G2']=f

# G3 hysteresis loop
H=364; Bs,Hc,Hm=1.2,80.0,200.0
t=np.linspace(0,2*np.pi,600)
Hh=Hm*np.cos(t)
Bh=Bs*np.tanh((Hh+Hc*np.sign(np.sin(t)+1e-12))/60.0)
mx,my=mapper(-220,220,-1.5,1.5,92,600,296,58)
f={'h':H,'loop':P(mx,my,Hh,Bh),'Bs':Bs,'Hc':Hc,
   'area':round(4*Bs*Hc,1),'loss50':round(4*Bs*Hc*50*2e-3,2),
   'px0':round(float(mx(0)),2),'py0':round(float(my(0)),2),
   'pBr':(round(float(mx(0)),2),round(float(my(Bs*np.tanh(Hc/60.0))),2)),
   'pHc':(round(float(mx(-Hc)),2),round(float(my(0)),2)),
   'xticks':[(v,round(float(mx(v)),2)) for v in (-200,-100,0,100,200)],
   'yticks':[(v,round(float(my(v)),2)) for v in (-1.5,-1,-0.5,0,0.5,1,1.5)]}
up=Bh[np.sin(t)>0]; dn=Bh[np.sin(t)<0]
assert Bh.max()<=Bs+1e-9 and Bh.min()>=-Bs-1e-9
i0=int(np.argmin(abs(Hh-0)))
assert abs(Bh).max()>0.5, "loop must actually open"
# the loop must enclose area: B at H=0 differs between the two traversals
b_at_0=[Bh[i] for i in range(1,len(t)) if Hh[i-1]*Hh[i]<=0]
assert len(b_at_0)>=2 and abs(b_at_0[0]-b_at_0[1])>0.5, "remanence: two distinct B at H=0"
frame('G3',f['loop'],H); G['G3']=f

# G4 T-s diagram: real engine vs Carnot rectangle
H=364; Th,Tc=600.0,300.0
s1,s2=1.0,3.0
mx,my=mapper(0.4,3.6,240,660,96,600,292,58)
Th_w,Tc_w=560.0,330.0        # working fluid never reaches the reservoir temperatures
carnot=[(s1,Tc),(s1,Th),(s2,Th),(s2,Tc),(s1,Tc)]
real=[(s1,Tc_w),(s1,Th_w),(s2+0.5,Th_w),(s2+0.5,Tc_w),(s1,Tc_w)]
f={'h':H,'carnot':[(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in carnot],
   'real':[(round(float(mx(a)),2),round(float(my(b)),2)) for a,b in real],
   'Th':Th,'Tc':Tc,'Thw':Th_w,'Tcw':Tc_w,'eta':round(1-Tc/Th,4),'Sgen':0.5,'Wc':500.0,'Wr':350.0,
   'pTh':round(float(my(Th)),2),'pTc':round(float(my(Tc)),2),
   'xticks':[(v,round(float(mx(v)),2)) for v in (1.0,2.0,3.0,3.5)],
   'yticks':[(v,round(float(my(v)),2)) for v in (300,400,500,600)]}
assert abs(f['eta']-0.5)<1e-9
assert f['pTh']<f['pTc'], "hot reservoir must be higher on the page"
assert f['real'][2][0]>f['carnot'][2][0], "irreversible engine must reject more entropy"
assert Tc<Tc_w<Th_w<Th, "the working fluid must stay strictly inside the reservoir temperatures"
_cy=[y for _,y in f['carnot']]; _ry=[y for _,y in f['real']]
assert min(_ry)>min(_cy) and max(_ry)<max(_cy), "the irreversible outline must sit inside vertically"
assert (1-Tc_w/Th_w) < f['eta'], "the irreversible cycle must have the lower ideal efficiency"
frame('G4',f['carnot']+f['real'],H); G['G4']=f

# G5 Stefan-Boltzmann net flux vs hot-side temperature
H=364; sb=5.670374419e-8; eps=0.85; T2=300.0
T1=np.linspace(300,1000,500); q=eps*sb*(T1**4-T2**4)/1000.0
mx,my=mapper(300,1000,0,50,96,600,292,58)
f={'h':H,'pts':P(mx,my,T1,q),'eps':eps,'T2':T2,
   'q800':round(float(eps*sb*(800.0**4-T2**4)/1000.0),4),
   'p800':(round(float(mx(800)),2),round(float(my(eps*sb*(800.0**4-T2**4)/1000.0)),2)),
   'xticks':[(v,round(float(mx(v)),2)) for v in (300,500,700,900)],
   'yticks':[(v,round(float(my(v)),2)) for v in (0,10,20,30,40,50)]}
assert abs(f['q800']-19.3516)<2e-3
assert abs(q[0])<1e-9, "net flux must vanish when the two temperatures are equal"
assert all(np.diff(q)>0), "net flux must increase with hot-side temperature"
assert f['pts'][0][1]>f['pts'][-1][1], "flux must rise on the page"
frame('G5',f['pts'],H); G['G5']=f

# G6 Clausius-Clapeyron: ln P vs 1/T
H=364; Lv,R=40660.0,8.314462618; T0,P0=373.15,101325.0
Tk=np.linspace(340,380,400); Pk=P0*np.exp(-Lv/R*(1/Tk-1/T0))
x=1000.0/Tk; y=np.log(Pk/1000.0)
mx,my=mapper(2.60,2.95,3.4,5.2,96,600,292,58)
T80=1/(1/T0-(R/Lv)*np.log(80000.0/P0))
f={'h':H,'pts':P(mx,my,x,y),'T80C':round(float(T80-273.15),3),'Lv':Lv,
   'p80':(round(float(mx(1000.0/T80)),2),round(float(my(np.log(80.0))),2)),
   'p100':(round(float(mx(1000.0/T0)),2),round(float(my(np.log(101.325))),2)),
   'xticks':[(v,round(float(mx(v)),2)) for v in (2.6,2.7,2.8,2.9)],
   'yticks':[(v,round(float(my(v)),2)) for v in (3.5,4.0,4.5,5.0)]}
assert abs(f['T80C']-93.391)<0.01
sl=np.polyfit(x,y,1)[0]
assert abs(sl*1000*R+Lv)<1.0, f"slope must be -Lv/R (per 1000/T): got {-sl*1000*R:.1f} vs {Lv}"
# the array runs right-to-left in x (T ascending => 1000/T descending), so test the
# VISUAL direction by sorting on the pixel x, not by array order
_sp=sorted(f['pts'])
assert _sp[0][1]<_sp[-1][1], "ln P must FALL as 1/T rises (curve descends to the right)"
assert f['p80'][1]>f['p100'][1], "80 kPa point must sit below the 101 kPa point"
frame('G6',f['pts'],H); G['G6']=f

json.dump(G,open('/tmp/fig20_geom.json','w'))
print("fig20 geometry OK")
print(f"  G1 VSWR={G['G1']['vswr']}  G2 delta(1MHz)={G['G2']['d1M']} um  G3 loss={G['G3']['loss50']} W")
print(f"  G4 eta={G['G4']['eta']} Sgen={G['G4']['Sgen']}  G5 q={G['G5']['q800']} kW/m2  G6 Tb={G['G6']['T80C']} C")
