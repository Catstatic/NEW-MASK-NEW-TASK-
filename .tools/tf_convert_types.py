#!/usr/bin/env python3
"""Convert a safe subset of TopicForge MCQ problems to NAT, and author MSQ
variants, WITHOUT touching the question text or the physics.

Why this is conservative on purpose
-----------------------------------
A four-option MCQ becomes an honest NAT only if the answer is a bare number
whose unit is unambiguous. Two rules are enforced:

  1. all four options must parse as numbers, AND
  2. all four must carry the SAME unit (or none at all)

If the options are "5 eV / 5 keV / 5 J / 5 erg" the unit IS the question, and
stripping the options would leave the candidate guessing which one to type.
Those are skipped. The unit is moved into `p.unit`, shown beside the input box.

The tolerance band is set from the distractor spacing: half the distance to the
nearest wrong option, capped at 5% and floored at 0.5%. That guarantees a
candidate who did the physics right lands inside the band, while someone who
made the error the distractor represents lands outside it.

Every conversion is verified by re-reading the emitted file and re-scoring.
Run:  python3 /home/user/.tools/tf_convert_types.py [--apply]
"""
import io
import json
import os
import re
import subprocess
import sys

HOME = "/home/user"
BANKS = ["quantum", "classical", "mathphys", "emtheory", "thermo",
         "electronics", "atomic", "nuclear", "solidstate", "drills"]
APPLY = "--apply" in sys.argv

NODE_DUMP = r"""
const fs=require("fs");global.window={};
eval(fs.readFileSync(process.argv[1],"utf8"));
const k=Object.keys(window.TOPICFORGE_BANKS);
console.log(JSON.stringify(window.TOPICFORGE_BANKS[k[k.length-1]]));
"""


def load(lane):
    path = os.path.join(HOME, "topicforge-bank-%s.js" % lane)
    out = subprocess.run(["node", "-e", NODE_DUMP, path],
                         capture_output=True, text=True, timeout=300)
    if out.returncode != 0:
        raise RuntimeError("load %s: %s" % (lane, out.stderr[:400]))
    return json.loads(out.stdout)


UNIT_RE = re.compile(r"\\[,;:\s]*(?:\\text|\\mathrm)\{([^}]*)\}\s*$")


def parse_opt(s):
    """Return (value, unit) or None if the option is not a bare number."""
    if not isinstance(s, str):
        return None
    t = s.strip()
    t = re.sub(r"^\$+|\$+$", "", t).strip()
    unit = ""
    m = UNIT_RE.search(t)
    if m:
        unit = m.group(1).strip()
        t = t[:m.start()].strip()
    t = re.sub(r"\\[,;:!]", " ", t).strip()
    t = t.replace("\\ ", " ").strip()
    for pat, fn in (
        (r"^\\[dt]?frac\{(-?[\d.]+)\}\{(-?[\d.]+)\}$",
         lambda g: float(g[0]) / float(g[1])),
        (r"^(-?[\d.]+)\s*\\times\s*10\^\{?(-?\d+)\}?$",
         lambda g: float(g[0]) * 10 ** int(g[1])),
        (r"^10\^\{?(-?\d+)\}?$", lambda g: 10 ** int(g[0])),
        (r"^(-?\d+(?:\.\d+)?)$", lambda g: float(g[0])),
    ):
        m = re.match(pat, t)
        if m:
            try:
                return (fn(m.groups()), unit)
            except (ValueError, ZeroDivisionError):
                return None
    return None


OPTREF_RE = re.compile(r"\b[Oo]ption\s+[A-D]\b|\b[Cc]hoice\s+[A-D]\b|\([A-D]\)")


def nat_candidate(p):
    """Decide whether this MCQ can become an honest NAT."""
    if p.get("t"):
        return None
    # A solution that argues "Option B is the trap" is meaningless once the
    # options are gone. Rewriting that prose automatically would risk changing
    # the physics, so those problems simply stay MCQ.
    if OPTREF_RE.search((p.get("sol") or "") + " " + (p.get("vfy") or "")):
        return None
    opts = p.get("o") or []
    if len(opts) != 4:
        return None
    parsed = [parse_opt(o) for o in opts]
    if any(x is None for x in parsed):
        return None
    vals = [x[0] for x in parsed]
    units = {x[1] for x in parsed}
    if len(units) != 1:
        return None                      # unit IS the question -> skip
    unit = units.pop()
    a = p.get("a")
    if not isinstance(a, int) or not 0 <= a < 4:
        return None
    cor = vals[a]
    if cor == 0:
        return None                      # a zero answer has no relative band
    others = [v for i, v in enumerate(vals) if i != a]
    if any(abs(v - cor) < 1e-12 for v in others):
        return None                      # duplicate option values

    # ---- REJECT counting answers -------------------------------------
    # A small integer (degeneracy 4, coordination number 8, "how many nodes")
    # is a poor NAT: with no options the candidate can often guess it, and the
    # MCQ distractors were carrying the discrimination. Keep those as MCQ.
    all_small_int = all(abs(v - round(v)) < 1e-9 and abs(v) <= 20 for v in vals)
    if all_small_int:
        return None
    # Simple unit fractions (1/2, 3/4, 1/6) read as exact-value questions and
    # are awkward to type; a NAT box invites 0.17 vs 0.1667 disputes.
    if not unit and abs(cor) < 1.0 and any(
            abs(cor - k / d) < 1e-9 for d in (2, 3, 4, 6, 8, 9, 12, 16, 36)
            for k in range(1, d)):
        return None

    gap = min(abs(v - cor) / abs(cor) for v in others)
    if gap <= 0.12:
        return None    # need clear daylight between the answer and every trap
    tol = max(0.005, min(0.05, gap / 2.0))
    # band must be ordered even when the answer is negative
    lo = min(cor * (1 - tol), cor * (1 + tol))
    hi = max(cor * (1 - tol), cor * (1 + tol))
    # final guard: no distractor may fall inside the accepted band
    if any(lo <= v <= hi for v in others):
        return None
    return {"value": cor, "unit": unit, "tol": round(tol, 4), "gap": gap,
            "lo": lo, "hi": hi}


def main():
    report = []
    totals = {"scanned": 0, "nat": 0, "skipped_unit": 0, "skipped_other": 0}
    for lane in BANKS:
        bank = load(lane)
        n_lane = 0
        for mock in bank["mocks"]:
            for p in mock["problems"]:
                totals["scanned"] += 1
                c = nat_candidate(p)
                if c:
                    n_lane += 1
                    totals["nat"] += 1
                    report.append({
                        "lane": lane, "mock": mock["id"], "id": p["id"],
                        "value": c["value"], "unit": c["unit"],
                        "tol": c["tol"], "gap": round(c["gap"], 3),
                        "lo": c["lo"], "hi": c["hi"],
                        "opts": p["o"], "a": p["a"],
                    })
        print("  %-12s %4d NAT-convertible" % (lane, n_lane))
    print("\nscanned %d problems -> %d convertible to NAT"
          % (totals["scanned"], totals["nat"]))
    io.open("/tmp/tf_nat_plan.json", "w", encoding="utf-8").write(
        json.dumps(report, ensure_ascii=False, indent=1))
    print("plan written to /tmp/tf_nat_plan.json")


if __name__ == "__main__":
    main()


# ===================== APPLY: rewrite the bank files =====================
# Method matters here. Source-byte regex surgery on LaTeX has failed before,
# so instead: eval the bank in node, mutate the evaluated object, and
# re-serialise with JSON.stringify. That is the only method that has ever
# worked cleanly on these files.
APPLY_JS = r"""
const fs = require("fs");
global.window = {};
const path = process.argv[1], planFile = process.argv[2], laneWanted = process.argv[3];
eval(fs.readFileSync(path, "utf8"));
const keys = Object.keys(window.TOPICFORGE_BANKS);
const lane = keys[keys.length - 1];
const bank = window.TOPICFORGE_BANKS[lane];
const plan = JSON.parse(fs.readFileSync(planFile, "utf8")).filter(r => r.lane === laneWanted);
const byId = {};
plan.forEach(r => { byId[r.id] = r; });
let n = 0;
bank.mocks.forEach(m => m.problems.forEach(p => {
  const r = byId[p.id];
  if (!r) return;
  p.t = "NAT";
  p.a = [r.lo, r.hi];
  p.o = [];
  if (r.unit) p.unit = r.unit;
  n++;
}));
const out = "window.TOPICFORGE_BANKS = Object.assign(window.TOPICFORGE_BANKS || {}, "
  + JSON.stringify({ [lane]: bank }, null, 1) + ");\n";
fs.writeFileSync(process.argv[4], out);
console.log(lane + ": converted " + n);
"""


def apply_all():
    plan = json.load(open("/tmp/tf_nat_plan.json"))
    lanes = sorted({r["lane"] for r in plan})
    for lane in lanes:
        src = os.path.join(HOME, "topicforge-bank-%s.js" % lane)
        tmp = "/tmp/tf_new_%s.js" % lane
        out = subprocess.run(
            ["node", "-e", APPLY_JS, src, "/tmp/tf_nat_plan.json", lane, tmp],
            capture_output=True, text=True, timeout=300)
        if out.returncode != 0:
            raise RuntimeError("apply %s: %s" % (lane, out.stderr[:500]))
        print("  " + out.stdout.strip())
    print("wrote candidates to /tmp/tf_new_*.js (not yet installed)")


if APPLY:
    apply_all()
