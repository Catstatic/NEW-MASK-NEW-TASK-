#!/usr/bin/env python3
"""Layout audit for fig-17: true bounding-box overlap, anchor-aware.

The naive check "same y and close x" is wrong for SVG text because x means
different things per text-anchor. An end-anchored tick label at x=70 occupies
[70-w, 70], not [70, 70+w], so it was reported as colliding with a start-
anchored label 40px to its right that it does not touch at all.
"""
import json
import re
import sys

CHAR_W = 5.2      # approx advance width at font-size 10-11
ASCENT = 9.0
DESCENT = 3.0
LEGEND_OK = {"events P, Q, R"}


def boxes(svg):
    out = []
    pat = (r'<text x="([\d.]+)" y="([\d.]+)" fill="[^"]*" font-size="(\d+)" '
           r'text-anchor="(\w+)"[^>]*>([^<]*)</text>')
    for m in re.finditer(pat, svg):
        x, y, size, anch, s = (float(m.group(1)), float(m.group(2)),
                               int(m.group(3)), m.group(4), m.group(5))
        w = len(s) * CHAR_W * size / 10.0
        x0 = {"start": x, "end": x - w}.get(anch, x - w / 2.0)
        out.append((x0, y - ASCENT, x0 + w, y + DESCENT, s))
    return out


def pts(s):
    return [tuple(map(float, p.split(","))) for p in s.split()]


def main():
    G = json.load(open("/tmp/fig17_geom.json"))
    S = json.load(open("/tmp/fig17_svg.json"))
    bad = 0
    for k in sorted(S):
        B = boxes(S[k])
        for (x0, y0, x1, y1, s) in B:
            if s.strip() in LEGEND_OK:
                continue
            for key, pl in G.get(k, {}).items():
                if not isinstance(pl, str) or "," not in pl:
                    continue
                if any(x0 - 2 < px < x1 + 2 and y0 - 2 < py < y1 + 2
                       for (px, py) in pts(pl)):
                    bad += 1
                    print("  %s: '%s' overlaps curve %s" % (k, s[:30], key))
        for i in range(len(B)):
            for j in range(i + 1, len(B)):
                a, b = B[i], B[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    bad += 1
                    print("  %s: '%s' overlaps '%s'" % (k, a[4][:24], b[4][:24]))
    print("fig-17 layout overlaps: %d" % bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
