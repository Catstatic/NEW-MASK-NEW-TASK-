#!/usr/bin/env python3
"""TopicForge full render + integrity gate.

Run after ANY change to a topicforge bank file.

Note on the bare-percent rule: a `%` inside $...$ starts a LaTeX comment and
silently eats the rest of the line -- that is a real defect. A `%` in ordinary
prose ("about 4% of the light") is fine. The earlier gate flagged both and
produced 16 false positives, so it now only inspects math segments.
"""
import json
import subprocess
import sys

JS = r"""
const katex = require("/tmp/node_modules/katex");
const fs = require("fs");
global.window = {};
fs.readdirSync("/home/user").filter(f => /^topicforge-bank-.*\.js$/.test(f))
  .forEach(f => eval(fs.readFileSync("/home/user/" + f, "utf8")));
const B = window.TOPICFORGE_BANKS;
const R = { mocks: 0, q: 0, frag: 0, errs: [], types: {}, dup: 0,
            msDrift: [], perfect: [], blank: [], units: [], posref: [] };
const ids = new Set();

function qType(p){ return p.t || "MCQ"; }
function isCorrect(p, a){
  const t = qType(p);
  if (a === undefined || a === null) return false;
  if (t === "NAT"){
    const v = parseFloat(String(a).replace(/\s+/g, ""));
    if (!isFinite(v)) return false;
    if (Array.isArray(p.a)) return v >= p.a[0] && v <= p.a[1];
    const tol = Math.max(Math.abs(p.a) * (p.natTol || 0.01), 1e-9);
    return Math.abs(v - p.a) <= tol;
  }
  if (t === "MSQ"){
    if (!Array.isArray(a)) return false;
    const x = [...a].sort(), y = [...p.a].sort();
    return x.length === y.length && x.every((v, i) => v === y[i]);
  }
  return a === p.a;
}
const POSREF = [/[Oo]ption\s+[A-D]\b/, /[Oo]ption[- ]\d/, /\boptions?\s+\d/,
                /[Cc]hoice\s+[A-D]\b/, /marking both \d/, /\bstatements?\s+\d/];

Object.entries(B).forEach(([lane, b]) => b.mocks.forEach(m => {
  R.mocks++;
  let expect = 0, gotPerfect = 0, gotBlank = 0;
  m.problems.forEach(p => {
    R.q++;
    const t = qType(p); R.types[t] = (R.types[t] || 0) + 1;
    if (ids.has(p.id)) R.dup++; ids.add(p.id);
    const sch = b.meta.scheme[p.diff] || { p: 0, n: 0 };
    expect += sch.p;
    // scoring
    let ans;
    if (t === "NAT") ans = String((p.a[0] + p.a[1]) / 2);
    else if (t === "MSQ") ans = p.a.slice();
    else ans = p.a;
    if (isCorrect(p, ans)) gotPerfect += sch.p;
    if (isCorrect(p, undefined)) gotBlank += sch.p;
    // typed problems must not carry positional prose (options may be rotated)
    if (t !== "MCQ"){
      const prose = (p.sol || "") + " " + (p.vfy || "");
      POSREF.forEach(re => { if (re.test(prose)) R.posref.push(p.id + " :: " + re); });
    }
    if (t === "NAT"){
      if (!Array.isArray(p.a) || !(p.a[0] < p.a[1])) R.errs.push(p.id + " bad NAT band");
      if ((p.o || []).length) R.errs.push(p.id + " NAT keeps options");
      if (p.unit && /\\/.test(p.unit) && !/\$/.test(p.unit))
        R.units.push(p.id + " raw-latex unit " + JSON.stringify(p.unit));
    }
    if (t === "MSQ" && new Set(p.o).size !== 4) R.errs.push(p.id + " dup options");
    // render
    [p.q, p.sol, p.vfy].concat(p.o || []).forEach(s => {
      if (!s) return;
      const parts = String(s).split("$");
      for (let i = 1; i < parts.length; i += 2){
        R.frag++;
        if (/%/.test(parts[i].replace(/\\%/g, "")))
          R.errs.push(p.id + " BARE % INSIDE MATH");
        try { katex.renderToString(parts[i], { throwOnError: true }); }
        catch (e){ R.errs.push(p.id + " :: " + e.message.slice(0, 90)); }
      }
    });
  });
  if (m.maxScore !== undefined && Math.abs(m.maxScore - expect) > 0.01)
    R.msDrift.push(m.id + " stored " + m.maxScore + " computed " + expect);
  if (Math.abs(gotPerfect - expect) > 0.001) R.perfect.push(m.id);
  if (gotBlank !== 0) R.blank.push(m.id);
}));
console.log(JSON.stringify(R));
"""


def main():
    out = subprocess.run(["node", "-e", JS], capture_output=True, text=True,
                         cwd="/home/user", timeout=900)
    if out.returncode != 0:
        print("GATE CRASHED:\n" + out.stderr[:2000])
        return 1
    R = json.loads(out.stdout)
    n = R["q"]
    print("=== TOPICFORGE GATE ===")
    print("mocks %d · questions %d" % (R["mocks"], n))
    t = R["types"]
    print("types: " + " · ".join("%s %d (%.1f%%)" % (k, v, 100.0 * v / n)
                                 for k, v in sorted(t.items())))
    print("KaTeX fragments %d" % R["frag"])
    checks = [
        ("render/format errors", R["errs"]),
        ("duplicate ids", R["dup"]),
        ("maxScore drift", R["msDrift"]),
        ("perfect-run failures", R["perfect"]),
        ("blank-run failures", R["blank"]),
        ("raw-latex units", R["units"]),
        ("positional option refs", R["posref"]),
    ]
    bad = 0
    for name, v in checks:
        cnt = v if isinstance(v, int) else len(v)
        bad += cnt
        print("  %-24s %d" % (name, cnt))
        if not isinstance(v, int):
            for x in v[:8]:
                print("      " + str(x))
    print("GATE: " + ("PASS" if bad == 0 else "FAIL (%d)" % bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
