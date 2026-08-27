#!/usr/bin/env python3
"""Layout audit for fig-20: anchor-aware bounding-box overlap.

Hardened after two failures of the inherited fig-17 tool (lesson bo):
  * its regex hard-coded the ATTRIBUTE ORDER (x,y,fill,font-size,anchor) and so
    matched zero <text> elements in this emitter -> it reported a perfect 0
    while being completely blind.  Attributes are now parsed order-agnostically.
  * fig-20 stores curves as JSON lists of [x,y], not as "x,y x,y" strings, so
    the curve-collision arm never ran either.  Both shapes are handled now.
Run with --selftest to prove the detector still fires on a planted overlap.
"""
import json, re, sys

CHAR_W, ASCENT, DESCENT = 5.35, 9.0, 3.2
# annotations intentionally placed on open canvas inside a plot region
ALLOW = set()

def _attrs(tag):
    return dict(re.findall(r'([a-zA-Z-]+)="([^"]*)"', tag))

def boxes(svg):
    out = []
    for m in re.finditer(r'<text\b([^>]*)>(.*?)</text>', svg, re.S):
        a = _attrs(m.group(1)); s = re.sub(r'\s+', ' ', m.group(2)).strip()
        if not s or 'x' not in a or 'y' not in a:
            continue
        if 'transform' in a:          # rotated axis titles live outside the plot
            continue
        x, y = float(a['x']), float(a['y'])
        size = float(a.get('font-size', 13))
        anch = a.get('text-anchor', 'start')
        w = len(s) * CHAR_W * size / 10.0
        h_up, h_dn = ASCENT * size / 13.0, DESCENT * size / 13.0
        x0 = {'start': x, 'end': x - w}.get(anch, x - w / 2.0)
        out.append((x0, y - h_up, x0 + w, y + h_dn, s))
    return out

def curves(fig):
    """yield (name, [(x,y),...]) for every polyline-ish entry, list OR string."""
    for key, v in fig.items():
        if isinstance(v, str) and ',' in v:
            try: yield key, [tuple(map(float, p.split(','))) for p in v.split()]
            except ValueError: pass
        elif isinstance(v, list) and v and isinstance(v[0], (list, tuple)) \
                and len(v[0]) == 2 and all(isinstance(c, (int, float)) for c in v[0]):
            yield key, [(float(p[0]), float(p[1])) for p in v]

def run(S, G, verbose=True):
    bad = 0
    for k in sorted(S):
        B = boxes(S[k])
        if verbose and not B:
            print("  %s: WARNING no <text> parsed -- audit would be blind" % k); bad += 1
        for (x0, y0, x1, y1, s) in B:
            if s in ALLOW: continue
            for name, pl in curves(G.get(k, {})):
                if any(x0 - 1 < px < x1 + 1 and y0 - 1 < py < y1 + 1 for px, py in pl):
                    bad += 1
                    if verbose: print("  %s: text '%s' overlaps curve %s" % (k, s[:34], name))
                    break
        for i in range(len(B)):
            for j in range(i + 1, len(B)):
                a, b = B[i], B[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    bad += 1
                    if verbose: print("  %s: text '%s' overlaps text '%s'" % (k, a[4][:26], b[4][:26]))
    return bad

def main():
    G = json.load(open('/tmp/fig20_geom.json'))
    S = json.load(open('/tmp/fig20_svg.json'))
    if '--selftest' in sys.argv:
        n_txt = sum(len(boxes(v)) for v in S.values())
        print('selftest: parsed %d text elements across %d figures' % (n_txt, len(S)))
        assert n_txt > 40, 'parser is blind'
        probe = dict(S)
        _k = sorted(S)[0]
        probe[_k] = S[_k].replace('</svg>',
            '<text x="300" y="150" font-size="13" fill="#fff" text-anchor="middle">COLLIDE_ONE</text>'
            '<text x="300" y="152" font-size="13" fill="#fff" text-anchor="middle">COLLIDE_TWO</text></svg>')
        hits = run(probe, G, verbose=False)
        assert hits > 0, 'AUDIT IS BLIND: planted overlap not detected'
        print('selftest: planted overlap detected (%d hits) -- detector works' % hits)
    bad = run(S, G)
    print('fig-20 layout overlaps: %d' % bad)
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
