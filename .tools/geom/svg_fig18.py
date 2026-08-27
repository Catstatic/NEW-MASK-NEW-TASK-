"""Emit the six SVGs for APEX FIGURES XVIII from /tmp/fig18_geom.json."""
import json
G = json.load(open('/tmp/fig18_geom.json'))
BG,BD,TX,MU,CU,HI,GR,PK,AX = '#0b1118','#2a3a4c','#e6edf3','#b6c2cf','#7ec8ff','#e3bd6e','#9ad7a8','#ff8aa0','#8aa0b5'
def head(h): return (f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" '
                     f'font-family="ui-sans-serif,system-ui,sans-serif">'
                     f'<rect x="0" y="0" width="640" height="{h}" fill="{BG}"/>'
                     f'<rect x="0.5" y="0.5" width="639" height="{h-1}" fill="none" stroke="{BD}"/>')
def T(x,y,s,fs=13,col=TX,anc='middle',w=None,it=None):
    a=f' text-anchor="{anc}"' if anc else ''
    b=f' font-weight="{w}"' if w else ''
    i=f' font-style="{it}"' if it else ''
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{col}"{a}{b}{i}>{s}</text>'
def PL(pts,col,w=2.0,dash=None,cap=' stroke-linejoin="round" stroke-linecap="round"'):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" '
            f'stroke="{col}" stroke-width="{w}"{d}{cap}/>')
def L(x1,y1,x2,y2,col,w=1.4,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{d}/>'
ARROW=(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
       f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{HI}"/></marker>'
       f'<marker id="ac" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
       f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{CU}"/></marker>'
       f'<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
       f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{AX}"/></marker></defs>')
out={}

# ---------------------------------------------------------------- F1 Grotrian
f=G['F1']; s=[head(f['h']),ARROW]
s.append(T(320,26,'Sodium: partial Grotrian diagram (energies in eV above 3s)',14,TX,w='600'))
for l,cx in f['col'].items():
    s.append(T(int(cx),50,{'0':'S  (l = 0)','1':'P  (l = 1)','2':'D  (l = 2)'}[l],13,MU))
for k,v in f['lev'].items():
    s.append(L(v['x0'],v['y'],v['x1'],v['y'],GR if v['l']==0 else (CU if v['l']==1 else HI),3.0))
    s.append(T(v['x0']-7,v['y']+4,k,13,TX,anc='end'))
    s.append(T(v['x1']+7,v['y']+4,f"{v['E']:.3f}",11,MU,anc='start'))
LAB={'T1':(10,'start'),'T2':(-10,'end'),'T3':(10,'start'),'T4':(-10,'end')}
for t in f['trans']:
    x1,y1,x2,y2=t['xs'],t['yu'],t['xd'],t['yl']
    fr=(y2-8-y1)/(y2-y1); xe=x1+(x2-x1)*fr
    s.append(f'<line x1="{x1}" y1="{y1}" x2="{round(xe,2)}" y2="{y2-8}" stroke="{HI}" '
             f'stroke-width="1.8" marker-end="url(#ah)"/>')
    dx,anc=LAB[t['tag']]
    s.append(T(round((x1+x2)/2+dx,2),round((y1+y2)/2+4,2),t['tag'],13,HI,anc=anc,w='600'))
s.append(L(60,312,600,312,AX,1.2))
s.append(T(320,332,'each arrow is a candidate transition; judge it by the l values of its two levels',12,MU))
out['F1']=''.join(s)+'</svg>'

# ---------------------------------------------------------------- F2 P/R sticks
f=G['F2']; s=[head(f['h'])]
s.append(T(320,26,'Vibration-rotation band of a diatomic molecule (absorption)',14,TX,w='600'))
s.append(L(78,f['py0'],616,f['py0'],AX,1.4))
s.append(L(78,f['py0'],78,52,AX,1.4))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.2)); s.append(T(px,f['py0']+20,str(v),11,MU))
s.append(T(347,f['py0']+42,'wavenumber  (cm^-1)',12,MU))
s.append(f'<text x="30" y="176" font-size="12" fill="{MU}" text-anchor="middle" transform="rotate(-90 30 176)">absorbance</text>')
for st in f['sticks']:
    col=CU if st['br']=='R' else PK
    s.append(L(st['px'],f['py0'],st['px'],st['py'],col,2.4))
s.append(L(f['pxc'],f['py0'],f['pxc'],62,HI,1.3,'5 4'))
s.append(T(f['pxc'],54,'band centre',11,HI))
gy=f['py0']-150
s.append(f'<line x1="{f["pxP0"]}" y1="{gy}" x2="{f["pxR0"]}" y2="{gy}" stroke="{HI}" stroke-width="1.5" '
         f'marker-start="url(#ah)" marker-end="url(#ah)"/>'.replace('<line','<line'))
s.append(ARROW)
s.append(T((f['pxP0']+f['pxR0'])/2,gy-9,'gap',12,HI,w='600'))
s.append(T(150,80,'P branch',13,PK,w='600'))
s.append(T(500,80,'R branch',13,CU,w='600'))
s.append(T(320,f['h']-14,'adjacent lines inside either branch are equally spaced',12,MU))
out['F2']=''.join(s)+'</svg>'

# ---------------------------------------------------------------- F3 X-ray tube
f=G['F3']; s=[head(f['h'])]
s.append(T(320,26,'X-ray tube output from a molybdenum target at two tube voltages',14,TX,w='600'))
s.append(L(78,f['py0'],616,f['py0'],AX,1.4)); s.append(L(78,f['py0'],78,50,AX,1.4))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.2)); s.append(T(px,f['py0']+20,str(v),11,MU))
s.append(T(347,f['py0']+42,'wavelength  (pm)',12,MU))
s.append(f'<text x="30" y="175" font-size="12" fill="{MU}" text-anchor="middle" transform="rotate(-90 30 175)">intensity per unit wavelength</text>')
s.append(PL(f['c50'],HI,2.2)); s.append(PL(f['c35'],CU,2.2))
for px,top,lab,col,anc,dx in ((f['pka'],f['pkaTop'],'K-alpha',GR,'start',7),
                              (f['pkb'],f['pkbTop'],'K-beta',GR,'end',-7)):
    s.append(L(px,f['py0'],px,top,col,2.2))
    s.append(T(px+dx,top-7,lab,11,col,anc=anc,w='600'))
for px,lab,col,dy in ((f['pl50'],'B',HI,0),(f['pl35'],'A',CU,0)):
    s.append(L(px,f['py0'],px,66,col,1.3,'4 4'))
    s.append(T(px,58,lab,13,col,w='600'))
s.append(T(556,120,'50 kV',12,HI,anc='end',w='600')); s.append(T(556,176,'35 kV',12,CU,anc='end',w='600'))
s.append(T(320,f['h']-14,'A and B mark where each continuum stops; the sharp lines do not move',12,MU))
out['F3']=''.join(s)+'</svg>'

# ---------------------------------------------------------------- F4 keyhole
f=G['F4']; s=[head(f['h']),ARROW]
cx,cy=f['cx'],f['cy']
s.append(T(320,26,'Contour in the complex z plane; branch point at the origin',14,TX,w='600'))
s.append(L(40,cy,624,cy,AX,1.1)); s.append(L(cx,300,cx,44,AX,1.1))
s.append(T(618,cy-10,'Re z',12,MU,anc='end')); s.append(T(cx+30,52,'Im z',12,MU))
s.append(f'<line x1="{f["cutx0"]}" y1="{cy}" x2="{f["cutx1"]}" y2="{cy}" stroke="{PK}" '
         f'stroke-width="5" stroke-linecap="butt" opacity="0.55"/>')
s.append(T(560,cy+22,'branch cut',12,PK,w='600'))
s.append(PL(f['big'],CU,2.2)); s.append(PL(f['sml'],CU,2.2))
s.append(PL(f['top'],CU,2.2)); s.append(PL(f['bot'],CU,2.2))
mid=f['big'][len(f['big'])//2]
s.append(f'<line x1="{mid[0]}" y1="{mid[1]-1}" x2="{mid[0]}" y2="{mid[1]+16}" stroke="{CU}" '
         f'stroke-width="2" marker-end="url(#ac)"/>')
s.append(f'<circle cx="{f["pole"][0]}" cy="{f["pole"][1]}" r="4.5" fill="{HI}"/>')
s.append(T(f['pole'][0],f['pole'][1]-13,'z = -1',12,HI,w='600'))
s.append(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{PK}"/>')
s.append(T(cx-8,cy+30,'0',12,PK,anc='end',w='600'))
s.append(T(cx+126,72,'radius R',12,CU,anc='start'))
s.append(T(cx-16,cy+68,'radius e',12,CU,anc='end'))
s.append(T(320,f['h']-12,'the two straight runs lie just above and just below the cut; R -> infinity and e -> 0',12,MU))
out['F4']=''.join(s)+'</svg>'

# ---------------------------------------------------------------- F5 Green tent
f=G['F5']; s=[head(f['h'])]
s.append(T(320,26,'Green function G(x, x0) of an operator on 0 &#8804; x &#8804; 1 with fixed ends',14,TX,w='600'))
s.append(L(82,f['py0'],610,f['py0'],AX,1.4)); s.append(L(82,f['py0'],82,56,AX,1.4))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.2))
    s.append(T(px,f['py0']+20,f'{v:g}',11,MU))
for v,py in f['yticks']:
    s.append(L(82,py,77,py,AX,1.2)); s.append(T(71,py+4,f'{v:g}',11,MU,anc='end'))
s.append(T(346,f['py0']+42,'x',12,MU,it='italic'))
s.append(f'<text x="26" y="176" font-size="12" fill="{MU}" text-anchor="middle" transform="rotate(-90 26 176)">G(x, x0)</text>')
s.append(PL(f['pts'],CU,2.6))
s.append(L(f['pxp'],f['py0'],f['pxp'],f['pyp'],HI,1.3,'4 4'))
s.append(f'<circle cx="{f["pxp"]}" cy="{f["pyp"]}" r="4" fill="{HI}"/>')
s.append(T(f['pxp'],f['py0']+34,'x0',11,HI,w='600'))
s.append(T(f['pxp']+14,f['pyp']-12,'kink at x = x0',12,HI,anc='start',w='600'))
s.append(T(470,110,'straight on both sides of the kink',12,MU,anc='middle'))
s.append(T(320,f['h']-14,'G vanishes at x = 0 and at x = 1; the peak height and the slopes are readable',12,MU))
out['F5']=''.join(s)+'</svg>'

# ---------------------------------------------------------------- F6 least squares
f=G['F6']; s=[head(f['H'])]
s.append(T(320,24,'Photoelectric effect: stopping voltage against light frequency',14,TX,w='600'))
s.append(L(82,f['py0'],610,f['py0'],AX,1.4)); s.append(L(82,f['py0'],82,46,AX,1.4))
for v,px in f['xticks']:
    s.append(L(px,f['py0'],px,f['py0']+5,AX,1.2)); s.append(T(px,f['py0']+19,f'{v:g}',11,MU))
for v,py in f['yticks']:
    s.append(L(82,py,77,py,AX,1.2)); s.append(T(71,py+4,f'{v:.1f}',11,MU,anc='end'))
s.append(f'<text x="26" y="130" font-size="12" fill="{MU}" text-anchor="middle" transform="rotate(-90 26 130)">stopping voltage  (V)</text>')
s.append(PL(f['line'],HI,2.0))
for px,py in f['pts']:
    s.append(f'<circle cx="{px}" cy="{py}" r="4.2" fill="none" stroke="{CU}" stroke-width="2"/>')
s.append(T(330,86,'best straight line through the six points',12,HI))
# residual strip
s.append(L(82,f['rzero'],610,f['rzero'],AX,1.2,'5 4'))
for v,py in f['rticks']:
    s.append(T(71,py+4,f'{v:g}',10,MU,anc='end'))
for (px,py) in f['res']:
    s.append(L(px,f['rzero'],px,py,PK,1.6))
    s.append(f'<circle cx="{px}" cy="{py}" r="3.2" fill="{PK}"/>')
s.append(T(320,f['H']-30,'frequency  (10^14 Hz)',12,MU))
s.append(T(600,f['rzero']-26,'residuals (mV)',11,PK,anc='end'))
s.append(T(320,f['H']-10,'the residual strip below shares the same frequency axis',12,MU))
out['F6']=''.join(s)+'</svg>'

json.dump(out,open('/tmp/fig18_svg.json','w'))
import xml.dom.minidom as md
for k,v in out.items():
    md.parseString(v); print(f"{k}: {len(v):6d} B  XML OK")
