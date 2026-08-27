"""Emit SVGs for APEX FIGURES XXI and XXII."""
import json, numpy as np
BG,BD,TX,MU,CU,HI,GR,PK,AX='#0b1118','#2a3a4c','#e6edf3','#b6c2cf','#7ec8ff','#e3bd6e','#9ad7a8','#ff8aa0','#8aa0b5'
def head(h): return (f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" '
  f'font-family="ui-sans-serif,system-ui,sans-serif"><rect x="0" y="0" width="640" height="{h}" fill="{BG}"/>'
  f'<rect x="0.5" y="0.5" width="639" height="{h-1}" fill="none" stroke="{BD}"/>')
def T(x,y,s,fs=13,col=TX,anc='middle',w=None):
    a=f' text-anchor="{anc}"' if anc else ''; b=f' font-weight="{w}"' if w else ''
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}"{a}{b}>{s}</text>'
def PLL(p,c,w=2.3,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ''
    return (f'<polyline points="{" ".join(f"{x},{y}" for x,y in p)}" fill="none" stroke="{c}" '
            f'stroke-width="{w}"{dd} stroke-linejoin="round" stroke-linecap="round"/>')
def L(x1,y1,x2,y2,c,w=1.3,d=None):
    dd=f' stroke-dasharray="{d}"' if d else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{dd}/>'
def VT(x,y,s,c=MU,fs=12): return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{c}" '
  f'text-anchor="middle" transform="rotate(-90 {x} {y})">{s}</text>')
def axes(s,x0,pb,pt,xt,yt,xf='{:g}',yf='{:g}',x1=600):
    s.append(L(x0,pb,x1,pb,AX,1.3)); s.append(L(x0,pb,x0,pt,AX,1.3))
    for v,px in xt: s.append(L(px,pb,px,pb+5,AX,1.1)); s.append(T(px,pb+19,xf.format(v),11,MU))
    for v,py in yt: s.append(L(x0,py,x0-5,py,AX,1.1)); s.append(T(x0-10,py+4,yf.format(v),11,MU,anc='end'))

G=json.load(open('/tmp/fig21_geom.json')); out={}
f=G['H1']; s=[head(f['h'])]
s.append(T(320,26,'Magnitude response of a single-pole RC low-pass filter',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'],'{:g}','{:g}')
s.append(PLL(f['pts'],CU,2.5))
s.append(L(f['pfc'],290,f['pfc'],f['pm3'][1],HI,1.2,'4 4'))
s.append(f'<circle cx="{f["pm3"][0]}" cy="{f["pm3"][1]}" r="4.5" fill="{HI}"/>')
s.append(T(f['pm3'][0]+12,f['pm3'][1]-10,'corner frequency',12,HI,anc='start',w='600'))
s.append(T(320,332,'log10 ( f / f_corner )',12,MU))
s.append(VT(30,175,'gain  (dB)'))
s.append(T(320,f['h']-8,'the far slope fixes the roll-off rate per decade',12,MU))
out['H1']=''.join(s)+'</svg>'

f=G['H2']; s=[head(f['h'])]
s.append(T(320,26,'Op-amp integrator: input step and output waveform',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'])
s.append(L(92,f['pzero'],600,f['pzero'],AX,1.0,'4 5'))
s.append(PLL(f['vin'],PK,2.2)); s.append(PLL(f['vout'],CU,2.6))
s.append(f'<circle cx="{f["p2ms"][0]}" cy="{f["p2ms"][1]}" r="4.5" fill="{HI}"/>')
for i,(lab,c) in enumerate((('input',PK),('output',CU))):
    s.append(L(430,86+i*21-4,462,86+i*21-4,c,2.3)); s.append(T(468,86+i*21,lab,12,c,anc='start',w='600'))
s.append(T(320,332,'time  (ms)',12,MU))
s.append(VT(30,175,'voltage  (V)'))
s.append(T(320,f['h']-8,'the output ramps while the input is held, then holds when it returns to zero',12,MU))
out['H2']=''.join(s)+'</svg>'

f=G['H3']; s=[head(f['h'])]
s.append(T(320,26,'Transfer characteristic of a comparator with positive feedback',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'])
s.append(L(92,f['py0'],600,f['py0'],AX,1.0,'4 5'))
s.append(PLL(f['up'],CU,2.5)); s.append(PLL(f['dn'],HI,2.5))
for px,lab,c in ((f['put'],'upper',CU),(f['plt'],'lower',HI)):
    s.append(L(px,290,px,f['py0'],c,1.1,'4 4'))
# place each label beside the MIDPOINT of its own vertical switching edge, and add
# sweep-direction arrows so the two branches cannot be confused
_ymid=(f['py0'])
s.append(T(f['put']+10,_ymid-8,'switches here as',12,CU,anc='start',w='600'))
s.append(T(f['put']+10,_ymid+8,'the input RISES',12,CU,anc='start',w='600'))
s.append(T(f['plt']-10,_ymid-8,'switches here as',12,HI,anc='end',w='600'))
s.append(T(f['plt']-10,_ymid+8,'the input FALLS',12,HI,anc='end',w='600'))
s.append(T(320,332,'input voltage  (V)',12,MU))
s.append(VT(30,175,'output voltage  (V)'))
s.append(T(320,f['h']-8,'the output switches at different inputs going up and coming down',12,MU))
out['H3']=''.join(s)+'</svg>'

f=G['H4']; s=[head(f['h'])]
s.append(T(320,26,'DC load line and operating point of a biased transistor stage',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'])
s.append(PLL(f['load'],CU,2.5))
s.append(f'<circle cx="{f["pq"][0]}" cy="{f["pq"][1]}" r="5" fill="{HI}"/>')
s.append(L(f['pq'][0],290,f['pq'][0],f['pq'][1],HI,1.1,'4 4'))
s.append(L(92,f['pq'][1],f['pq'][0],f['pq'][1],HI,1.1,'4 4'))
s.append(T(f['pq'][0]+12,f['pq'][1]-12,'operating point',12,HI,anc='start',w='600'))
s.append(L(f['psat'][0]+3,f['psat'][1]+3,116,79,MU,1.0))
s.append(T(100,74,'saturation end',11,MU,anc='start'))
s.append(L(f['pcut'][0]-3,f['pcut'][1]-3,540,303,MU,1.0))
s.append(T(545,308,'cut-off end',11,MU,anc='end'))
s.append(T(320,332,'collector-emitter voltage  (V)',12,MU))
s.append(VT(30,175,'collector current  (mA)'))
s.append(T(320,f['h']-8,'the operating point must lie on the line drawn by the bias resistors',12,MU))
out['H4']=''.join(s)+'</svg>'
json.dump(out,open('/tmp/fig21_svg.json','w'))

G2=json.load(open('/tmp/fig22_geom.json')); o2={}
f=G2['K1']; s=[head(f['h'])]
s.append(T(320,26,'Superconducting energy gap against reduced temperature',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'])
s.append(PLL(f['pts'],CU,2.6))
s.append(T(320,332,'T / Tc',12,MU))
s.append(VT(30,175,'gap / gap at zero temperature'))
s.append(T(290,122,'gap is nearly flat well below Tc',12,MU,anc='middle'))
s.append(T(320,f['h']-8,'the gap closes continuously as the transition is approached',12,MU))
o2['K1']=''.join(s)+'</svg>'

f=G2['K2']; s=[head(f['h'])]
s.append(T(320,26,'Depletion region of an abrupt p-n junction (not to scale vertically)',14,TX,w='600'))
y0,ytop=f['py0'],f['ptop']
s.append(L(92,y0,600,y0,AX,1.3))
for v,px in f['xticks']: s.append(L(px,y0,px,y0+5,AX,1.1)); s.append(T(px,y0+19,f'{v:g}',11,MU))
s.append(f'<rect x="{f["pxp"]}" y="{ytop}" width="{f["pj"]-f["pxp"]}" height="{y0-ytop}" fill="{PK}" opacity="0.30"/>')
s.append(f'<rect x="{f["pj"]}" y="{ytop}" width="{f["pxn"]-f["pj"]}" height="{y0-ytop}" fill="{CU}" opacity="0.22"/>')
s.append(L(f['pj'],ytop-12,f['pj'],y0+12,HI,1.6))
s.append(T(f['pj'],ytop-20,'junction',12,HI,w='600'))
s.append(T(f['pxp']-10,(ytop+y0)/2,'p side',12,PK,anc='end',w='600'))
s.append(T(f['pxn']+10,(ytop+y0)/2,'n side',12,CU,anc='start',w='600'))
s.append(T((f['pxp']+f['pj'])/2,y0+38,'heavily doped',11,PK))
s.append(T((f['pj']+f['pxn'])/2,y0+38,'lightly doped',11,CU))
s.append(T(320,y0+62,'position  (micrometre)',12,MU))
s.append(T(320,f['h']-8,'the shaded region carries the uncompensated dopant charge',12,MU))
o2['K2']=''.join(s)+'</svg>'

f=G2['K3']; s=[head(f['h'])]
s.append(T(320,26,'Radii of the dark rings in a Newton rings experiment',14,TX,w='600'))
axes(s,92,290,58,f['xticks'],f['yticks'])
for px,py in f['pts']: s.append(f'<circle cx="{px}" cy="{py}" r="3.6" fill="none" stroke="{CU}" stroke-width="2"/>')
s.append(f'<circle cx="{f["p10"][0]}" cy="{f["p10"][1]}" r="5" fill="{HI}"/>')
s.append(T(f['p10'][0]+12,f['p10'][1]+16,'tenth ring',12,HI,anc='start',w='600'))
s.append(T(320,332,'ring number',12,MU))
s.append(VT(30,175,'radius  (mm)'))
s.append(T(320,f['h']-8,'the rings crowd together as the order increases',12,MU))
o2['K3']=''.join(s)+'</svg>'

f=G2['K4']; s=[head(f['h'])]
cx,cy,cr,cl,ln=f['cx'],f['cy'],f['coreR'],f['cladR'],f['len']
s.append(T(320,26,'Step-index optical fibre and its acceptance cone',14,TX,w='600'))
# three stacked bands, all centred on the axis y = cy: clad / core / clad
s.append(f'<rect x="{cx}" y="{cy-cl}" width="{ln}" height="{cl-cr}" fill="{CU}" opacity="0.10" stroke="{AX}"/>')
s.append(f'<rect x="{cx}" y="{cy+cr}" width="{ln}" height="{cl-cr}" fill="{CU}" opacity="0.10" stroke="{AX}"/>')
s.append(f'<rect x="{cx}" y="{cy-cr}" width="{ln}" height="{2*cr}" fill="{CU}" opacity="0.30" stroke="{CU}"/>')
# acceptance cone: apex ON the fibre face, opening left
th=np.radians(f['theta']); dxc=120.0; half=dxc*np.tan(th)
s.append(f'<path d="M {cx} {cy} L {cx-dxc} {cy-half:.1f} L {cx-dxc} {cy+half:.1f} Z" '
         f'fill="{HI}" opacity="0.22" stroke="{HI}" stroke-width="1.3"/>')
# axis only OUTSIDE the fibre, so it never crosses the core label
s.append(L(cx-dxc-14,cy,cx-2,cy,MU,1.0,'5 4'))
s.append(T(cx-dxc-20,cy+4,'axis',11,MU,anc='end'))
s.append(T(cx-dxc+30,cy-half-10,'acceptance cone',12,HI,anc='start',w='600'))
s.append(T(cx+ln/2,cy+5,'core',13,TX,w='600'))
s.append(T(cx+ln+9,cy+4,'n1',12,CU,anc='start',w='600'))
s.append(T(cx+ln/2,cy-cr-11,'cladding',11,MU))
s.append(T(cx+ln+9,cy-(cr+cl)/2+4,'n2',12,MU,anc='start',w='600'))
s.append(T(320,f['h']-32,'guiding requires n1 greater than n2',12,MU))
s.append(T(320,f['h']-12,'the acceptance angle is fixed by the two refractive indices alone',12,MU))
o2['K4']=''.join(s)+'</svg>'
json.dump(o2,open('/tmp/fig22_svg.json','w'))

import xml.dom.minidom as md
for tag,dd in (('21',out),('22',o2)):
    for k,v in dd.items(): md.parseString(v); print(f"fig{tag} {k}: {len(v):6d} B XML OK")
