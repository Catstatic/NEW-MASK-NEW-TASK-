"""Emit six SVGs for APEX FIGURES XIX from /tmp/fig19_geom.json."""
import json
G=json.load(open('/tmp/fig19_geom.json'))
BG,BD,TX,MU,CU,HI,GR,PK,AX='#0b1118','#2a3a4c','#e6edf3','#b6c2cf','#7ec8ff','#e3bd6e','#9ad7a8','#ff8aa0','#8aa0b5'
def head(h): return (f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" '
  f'font-family="ui-sans-serif,system-ui,sans-serif"><rect x="0" y="0" width="640" height="{h}" fill="{BG}"/>'
  f'<rect x="0.5" y="0.5" width="639" height="{h-1}" fill="none" stroke="{BD}"/>')
def T(x,y,s,fs=13,col=TX,anc='middle',w=None,it=None):
    a=f' text-anchor="{anc}"' if anc else ''; b=f' font-weight="{w}"' if w else ''
    i=f' font-style="{it}"' if it else ''
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}"{a}{b}{i}>{s}</text>'
def PLL(pts,col,w=2.2,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" '
            f'stroke-width="{w}"{d} stroke-linejoin="round" stroke-linecap="round"/>')
def L(x1,y1,x2,y2,col,w=1.3,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{d}/>'
def VT(x,y,s,col=MU,fs=12): return (f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}" '
  f'text-anchor="middle" transform="rotate(-90 {x} {y})">{s}</text>')
out={}

# F1 Ising
f=G['F1']; s=[head(f['h'])]
s.append(T(320,26,'Graphical solution of the mean-field equation m = tanh(m Tc / T)',14,TX,w='600'))
s.append(L(88,f['py0'],600,f['py0'],AX,1.3)); s.append(L(f['px0'],300,f['px0'],52,AX,1.3))
for v,px in f['xticks']:
    if v: s.append(L(px,f['py0'],px,f['py0']+5,AX,1.1)); s.append(T(px,f['py0']+19,f'{v:g}',11,MU))
for v,py in f['yticks']:
    if v: s.append(L(f['px0'],py,f['px0']-5,py,AX,1.1)); s.append(T(f['px0']-10,py+4,f'{v:g}',11,MU,anc='end'))
s.append(PLL(f['diag'],MU,1.6,'5 4'))
s.append(PLL(f['c15'],GR,2.2)); s.append(PLL(f['c10'],HI,2.2)); s.append(PLL(f['c5'],CU,2.4))
s.append(f'<circle cx="{f["pmsol"][0]}" cy="{f["pmsol"][1]}" r="4.5" fill="{CU}"/>')
s.append(f'<circle cx="{f["px0"]}" cy="{f["py0"]}" r="4.5" fill="{GR}"/>')
s.append(T(612,f['py0']+4,'m',12,MU,anc='end',it='italic'))
s.append(T(f['px0']+16,60,'y',12,MU,anc='start',it='italic'))

for _i,(_lab,_c,_dash) in enumerate((('T = 0.5 Tc',CU,None),('T = Tc',HI,None),
                                     ('T = 1.5 Tc',GR,None),('y = m',MU,'5 4'))):
    _ly = 91 + _i*21
    s.append(L(121,_ly-4,153,_ly-4,_c,2.2,_dash))
    s.append(T(159,_ly,_lab,12,_c,anc='start',w='600'))
s.append(T(320,f['h']-14,'intersections of each curve with the dashed line are the solutions',12,MU))
out['F1']=''.join(s)+'</svg>'

# F2 entropy
f=G['F2']; s=[head(f['h'])]
s.append(T(320,26,'Entropy of N two-level systems against the fraction x in the upper state',14,TX,w='600'))
s.append(L(88,f['py0'],600,f['py0'],AX,1.3)); s.append(L(88,f['py0'],88,58,AX,1.3))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.1)); s.append(T(px,f['py0']+19,f'{v:g}',11,MU))
for v,py in f['yticks']:
    s.append(L(88,py,83,py,AX,1.1)); s.append(T(77,py+4,('ln2' if abs(v-f['ln2'])<1e-3 else f'{v:g}'),11,MU,anc='end'))
s.append(PLL(f['pts'],CU,2.6))
s.append(L(f['pxhalf'],f['py0'],f['pxhalf'],f['pymax'],HI,1.2,'4 4'))
for k,col in (('p25',GR),('p75',PK)):
    s.append(f'<circle cx="{f[k][0]}" cy="{f[k][1]}" r="4.5" fill="{col}"/>')
s.append(T(f['p25'][0]-6,f['p25'][1]-14,'P',13,GR,anc='end',w='600'))
s.append(T(f['p75'][0]+6,f['p75'][1]-14,'Q',13,PK,anc='start',w='600'))
s.append(T(320,f['py0']+40,'x  =  fraction of systems in the upper level',12,MU))
s.append(VT(30,178,'S / N k'))
s.append(T(320,f['h']-14,'the slope dS/dE fixes 1/T; note its sign on either side of the peak',12,MU))
out['F2']=''.join(s)+'</svg>'

# F3 Debye vs Einstein
f=G['F3']; s=[head(f['h'])]
s.append(T(320,26,'Low-temperature heat capacity: two models on logarithmic axes',14,TX,w='600'))
s.append(L(90,296,600,296,AX,1.3)); s.append(L(90,296,90,56,AX,1.3))
for v,px in f['xticks']:
    s.append(L(px,296,px,301,AX,1.1)); s.append(T(px,315,str(v),11,MU))
for v,py in f['yticks']:
    s.append(L(90,py,85,py,AX,1.1)); s.append(T(79,py+4,f'10^{v:g}',11,MU,anc='end'))
s.append(PLL(f['einstein'],PK,2.2)); s.append(PLL(f['debye'],CU,2.4))
s.append(f'<circle cx="{f["p20"][0]}" cy="{f["p20"][1]}" r="4.5" fill="{HI}"/>')
s.append(L(f['p20'][0],f['p20'][1]-6,336,152,HI,1.1))
s.append(T(330,148,'20 K',12,HI,anc='start',w='600'))
s.append(T(596,110,'Debye',12,CU,anc='end',w='600'))
s.append(T(596,240,'Einstein',12,PK,anc='end',w='600'))
s.append(T(320,336,'temperature  (K)',12,MU))
s.append(VT(28,176,'Cv  (J / mol K)'))
s.append(T(320,f['h']-8,'read the slope of the straight curve to identify its power law',12,MU))
out['F3']=''.join(s)+'</svg>'

# F4 avoided crossing
f=G['F4']; s=[head(f['h'])]
s.append(T(320,26,'Energy levels of a two-state system against a control parameter',14,TX,w='600'))
py0=[p for v,p in f['yticks'] if v==0][0]
s.append(L(90,py0,600,py0,AX,1.3)); s.append(L(f['pgapx'],300,f['pgapx'],56,AX,1.3))
for v,px in f['xticks']:
    if v: s.append(L(px,py0,px,py0+5,AX,1.1)); s.append(T(px,py0+18,f'{v:g}',11,MU))
for v,py in f['yticks']:
    if v: s.append(L(f['pgapx'],py,f['pgapx']-5,py,AX,1.1)); s.append(T(f['pgapx']-9,py+4,f'{v:g}',11,MU,anc='end'))
s.append(PLL(f['d1'],MU,1.5,'5 4')); s.append(PLL(f['d2'],MU,1.5,'5 4'))
s.append(PLL(f['up'],CU,2.5)); s.append(PLL(f['dn'],HI,2.5))
s.append(L(f['pgapx']+34,f['pgu'],f['pgapx']+34,f['pgd'],GR,1.6))
s.append(L(f['pgapx']+28,f['pgu'],f['pgapx']+40,f['pgu'],GR,1.6))
s.append(L(f['pgapx']+28,f['pgd'],f['pgapx']+40,f['pgd'],GR,1.6))
s.append(T(f['pgapx']+48,(f['pgu']+f['pgd'])/2+4,'minimum gap',12,GR,anc='start',w='600'))
s.append(T(330,119,'dashed: the uncoupled levels',12,MU,anc='middle'))
s.append(L(462,107,470.5,117,CU,1.1))
s.append(T(460,101,'upper branch',12,CU,anc='middle',w='600'))
s.append(L(462,252,470.5,239,HI,1.1))
s.append(T(460,260,'lower branch',12,HI,anc='middle',w='600'))
s.append(T(320,338,'control parameter  (eV)',12,MU))
s.append(T(320,f['h']-8,'the two branches never touch, however the parameter is tuned',12,MU))
out['F4']=''.join(s)+'</svg>'

# F5 phase shift
f=G['F5']; s=[head(f['h'])]
s.append(T(320,26,'s-wave scattering phase shift against energy',14,TX,w='600'))
s.append(L(90,296,600,296,AX,1.3)); s.append(L(90,296,90,58,AX,1.3))
for v,px in f['xticks']:
    s.append(L(px,296,px,301,AX,1.1)); s.append(T(px,315,str(v),11,MU))
for lab,py in f['yticks']:
    s.append(L(90,py,85,py,AX,1.1)); s.append(T(79,py+4,lab,11,MU,anc='end'))
s.append(PLL(f['pts'],CU,2.6))
s.append(L(f['pxr'],296,f['pxr'],f['pyhalf'],HI,1.2,'4 4'))
s.append(L(90,f['pyhalf'],f['pxr'],f['pyhalf'],HI,1.2,'4 4'))
s.append(f'<circle cx="{f["pxr"]}" cy="{f["pyhalf"]}" r="4.5" fill="{HI}"/>')
s.append(T(f['pxr']+12,f['pyhalf']+18,'resonance',12,HI,anc='start',w='600'))
s.append(T(320,336,'energy  (MeV)',12,MU))
s.append(VT(30,176,'phase shift  (rad)'))
s.append(T(320,f['h']-8,'the elastic cross section follows from the phase shift alone',12,MU))
out['F5']=''.join(s)+'</svg>'

# F6 variational
f=G['F6']; s=[head(f['h'])]
s.append(T(320,26,'Variational energy of a trial wavefunction against its parameter',14,TX,w='600'))
s.append(L(92,f['py0'],600,f['py0'],AX,1.3)); s.append(L(92,268,92,56,AX,1.3))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.1)); s.append(T(px,f['py0']+18,f'{v:g}',11,MU))
for v,py in f['yticks']:
    s.append(L(92,py,87,py,AX,1.1)); s.append(T(81,py+4,f'{v:g}',11,MU,anc='end'))
s.append(L(92,f['pex'],600,f['pex'],PK,1.8,'6 4'))
s.append(T(596,f['pex']-9,'exact ground state',12,PK,anc='end',w='600'))
s.append(PLL(f['pts'],CU,2.6))
s.append(f'<circle cx="{f["pmin"][0]}" cy="{f["pmin"][1]}" r="4.5" fill="{HI}"/>')
s.append(T(f['pmin'][0]+12,f['pmin'][1]-10,'minimum',12,HI,anc='start',w='600'))
s.append(T(320,300,'variational parameter  (atomic units)',12,MU))
s.append(VT(30,150,'energy  (hartree)'))
s.append(T(320,f['h']-8,'the trial energy can approach the true value but never fall below it',12,MU))
out['F6']=''.join(s)+'</svg>'

json.dump(out,open('/tmp/fig19_svg.json','w'))
import xml.dom.minidom as md
for k,v in out.items(): md.parseString(v); print(f"{k}: {len(v):6d} B XML OK")
