"""Emit six SVGs for APEX FIGURES XX from /tmp/fig20_geom.json."""
import json
G=json.load(open('/tmp/fig20_geom.json'))
BG,BD,TX,MU,CU,HI,GR,PK,AX='#0b1118','#2a3a4c','#e6edf3','#b6c2cf','#7ec8ff','#e3bd6e','#9ad7a8','#ff8aa0','#8aa0b5'
def head(h): return (f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" '
  f'font-family="ui-sans-serif,system-ui,sans-serif"><rect x="0" y="0" width="640" height="{h}" fill="{BG}"/>'
  f'<rect x="0.5" y="0.5" width="639" height="{h-1}" fill="none" stroke="{BD}"/>')
def T(x,y,s,fs=13,col=TX,anc='middle',w=None,it=None):
    a=f' text-anchor="{anc}"' if anc else ''; b=f' font-weight="{w}"' if w else ''
    i=f' font-style="{it}"' if it else ''
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}"{a}{b}{i}>{s}</text>'
def PLL(pts,col,w=2.3,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" '
            f'stroke-width="{w}"{d} stroke-linejoin="round" stroke-linecap="round"/>')
def L(x1,y1,x2,y2,col,w=1.3,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{d}/>'
def VT(x,y,s,col=MU,fs=12): return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}" '
  f'text-anchor="middle" transform="rotate(-90 {x} {y})">{s}</text>')
def axes(s,f,x0,x1,pb,pt,xt,yt,xfmt='{:g}',yfmt='{:g}'):
    s.append(L(x0,pb,x1,pb,AX,1.3)); s.append(L(x0,pb,x0,pt,AX,1.3))
    for v,px in xt: s.append(L(px,pb,px,pb+5,AX,1.1)); s.append(T(px,pb+19,xfmt.format(v),11,MU))
    for v,py in yt: s.append(L(x0,py,x0-5,py,AX,1.1)); s.append(T(x0-10,py+4,yfmt.format(v),11,MU,anc='end'))
out={}

# G1 standing wave
f=G['G1']; s=[head(f['h'])]
s.append(T(320,26,'Voltage envelope on a mismatched lossless transmission line',14,TX,w='600'))
axes(s,f,90,600,292,58,f['xticks'],f['yticks'])
s.append(L(90,f['py1'],600,f['py1'],MU,1.2,'5 4'))
s.append(PLL(f['env'],CU,2.5))
for k,lab,col,dy in (('pmax','maximum',HI,-14),('pmin','minimum',PK,20)):
    s.append(f'<circle cx="{f[k][0]}" cy="{f[k][1]}" r="4.5" fill="{col}"/>')
    s.append(T(f[k][0]+10,f[k][1]+dy,lab,12,col,anc='start',w='600'))
s.append(T(320,332,'distance from the load  (wavelengths)',12,MU))
s.append(VT(28,175,'|V| / |V incident|'))
s.append(T(320,f['h']-8,'the ratio of the two marked values is the standing wave ratio',12,MU))
out['G1']=''.join(s)+'</svg>'

# G2 skin depth
f=G['G2']; s=[head(f['h'])]
s.append(T(320,26,'Skin depth of copper against frequency, on logarithmic axes',14,TX,w='600'))
axes(s,f,92,600,292,58,f['xticks'],f['yticks'],'10^{:g}','10^{:g}')
s.append(PLL(f['pts'],CU,2.5))
s.append(L(f['p1M'][0],292,f['p1M'][0],f['p1M'][1],HI,1.2,'4 4'))
s.append(f'<circle cx="{f["p1M"][0]}" cy="{f["p1M"][1]}" r="4.5" fill="{HI}"/>')
s.append(T(f['p1M'][0]+12,f['p1M'][1]-10,'1 MHz',12,HI,anc='start',w='600'))
s.append(T(320,332,'frequency  (Hz)',12,MU))
s.append(VT(30,175,'skin depth  (micrometre)'))
s.append(T(320,f['h']-8,'read the slope to identify the power of frequency',12,MU))
out['G2']=''.join(s)+'</svg>'

# G3 hysteresis
f=G['G3']; s=[head(f['h'])]
s.append(T(320,26,'Hysteresis loop of a soft ferromagnet over one full cycle',14,TX,w='600'))
BOT,LFT=300,92
s.append(L(LFT,BOT,600,BOT,AX,1.3)); s.append(L(LFT,BOT,LFT,58,AX,1.3))
s.append(L(LFT,f['py0'],600,f['py0'],AX,1.0,'4 5'))     # centred zero lines, no labels on them
s.append(L(f['px0'],BOT,f['px0'],58,AX,1.0,'4 5'))
for v,px in f['xticks']:
    s.append(L(px,BOT,px,BOT+5,AX,1.1)); s.append(T(px,BOT+18,f'{v:g}',11,MU))
for v,py in f['yticks']:
    s.append(L(LFT,py,LFT-5,py,AX,1.1)); s.append(T(LFT-9,py+4,f'{v:g}',11,MU,anc='end'))
s.append(PLL(f['loop'],CU,2.4))
s.append(f'<circle cx="{f["pBr"][0]}" cy="{f["pBr"][1]}" r="4.5" fill="{GR}"/>')
s.append(f'<circle cx="{f["pHc"][0]}" cy="{f["pHc"][1]}" r="4.5" fill="{PK}"/>')
s.append(L(f['pBr'][0],f['pBr'][1]-6,347,72,GR,1.1))
s.append(T(345,68,'remanence',12,GR,anc='start',w='600'))
s.append(L(f['pHc'][0],f['pHc'][1]+6,234,183,PK,1.1))
s.append(T(230,188,'coercivity',12,PK,anc='end',w='600'))
s.append(T(320,336,'H  (A/m)',12,MU))
s.append(VT(30,178,'B  (T)'))
s.append(T(320,f['h']-8,'the area enclosed by the loop is the energy dissipated per cycle',12,MU))
out['G3']=''.join(s)+'</svg>'

# G4 T-s diagram
f=G['G4']; s=[head(f['h'])]
s.append(T(320,26,'Two engines between the same reservoirs on the temperature-entropy plane',14,TX,w='600'))
axes(s,f,96,600,292,58,f['xticks'],f['yticks'])
s.append(f'<polygon points="{" ".join(f"{x},{y}" for x,y in f["real"])}" fill="{HI}" opacity="0.13" stroke="none"/>')
s.append(f'<polygon points="{" ".join(f"{x},{y}" for x,y in f["carnot"])}" fill="{CU}" opacity="0.16" stroke="none"/>')
s.append(PLL(f['real'],HI,2.3)); s.append(PLL(f['carnot'],CU,2.5))
s.append(T(596,f['pTh']-9,'hot reservoir',11,MU,anc='end'))
s.append(T(596,f['pTc']+18,'cold reservoir',11,MU,anc='end'))
for i,(lab,col) in enumerate((('reversible cycle',CU),('irreversible cycle',HI))):
    s.append(L(120,86+i*21-4,152,86+i*21-4,col,2.3))
    s.append(T(158,86+i*21,lab,12,col,anc='start',w='600'))
s.append(T(320,332,'entropy  (J/K)',12,MU))
s.append(VT(30,175,'temperature  (K)'))
s.append(T(320,f['h']-8,'the wider cycle rejects more entropy to the cold reservoir',12,MU))
out['G4']=''.join(s)+'</svg>'

# G5 Stefan
f=G['G5']; s=[head(f['h'])]
s.append(T(320,26,'Net radiant flux from a grey surface to surroundings at 300 K',14,TX,w='600'))
axes(s,f,96,600,292,58,f['xticks'],f['yticks'])
s.append(PLL(f['pts'],CU,2.5))
s.append(L(f['p800'][0],292,f['p800'][0],f['p800'][1],HI,1.2,'4 4'))
s.append(f'<circle cx="{f["p800"][0]}" cy="{f["p800"][1]}" r="4.5" fill="{HI}"/>')
s.append(T(f['p800'][0]-12,f['p800'][1]-10,'800 K',12,HI,anc='end',w='600'))
s.append(T(320,332,'surface temperature  (K)',12,MU))
s.append(VT(30,175,'net flux  (kW / m^2)'))
s.append(T(320,f['h']-8,'the flux vanishes when the surface reaches the surrounding temperature',12,MU))
out['G5']=''.join(s)+'</svg>'

# G6 Clausius-Clapeyron
f=G['G6']; s=[head(f['h'])]
s.append(T(320,26,'Vapour pressure of water plotted as ln P against reciprocal temperature',14,TX,w='600'))
axes(s,f,96,600,292,58,f['xticks'],f['yticks'],'{:g}','{:g}')
s.append(PLL(f['pts'],CU,2.5))
for k,lab,col in (('p100','101.3 kPa',GR),('p80','80 kPa',HI)):
    s.append(f'<circle cx="{f[k][0]}" cy="{f[k][1]}" r="4.5" fill="{col}"/>')
s.append(L(f['p100'][0]-5,f['p100'][1]+4,193,145,GR,1.1))
s.append(T(190,149,'101.3 kPa',12,GR,anc='end',w='600'))
s.append(L(f['p80'][0]+3,f['p80'][1]-5,289,145,HI,1.1))
s.append(T(290,140,'80 kPa',12,HI,anc='start',w='600'))
s.append(T(320,332,'1000 / T   (K^-1)',12,MU))
s.append(VT(30,175,'ln [ P / kPa ]'))
s.append(T(320,f['h']-8,'the slope of this straight line is set by the latent heat',12,MU))
out['G6']=''.join(s)+'</svg>'

json.dump(out,open('/tmp/fig20_svg.json','w'))
import xml.dom.minidom as md
for k,v in out.items(): md.parseString(v); print(f"{k}: {len(v):6d} B XML OK")
