#!/usr/bin/env python3
"""Re-permute MCQ options across paperforge-bank-apex-nf8..nf19.

The fleet had a guessable answer-key pattern: the first four MCQs read DADA in
nine of twelve banks. Each bank was individually defensible but the fleet was
not. This rewrites the option ORDER only - no question text, no physics, no
correct answer changes. Three things must move together:

  1. q.opts        - the option strings, reordered
  2. q.ans         - the index, so it still points at the SAME option text
  3. q.sol         - every "Option X" reference, re-lettered to the new position

Approach: operate on the parsed JS objects (via node), never on source bytes.
"""
import json
import subprocess
import sys

BANKS = list(range(8, 20))
PLAN = json.load(open("/tmp/nf_keyplan.json"))

# Emit a node program that loads each bank, permutes, verifies and rewrites.
NODE = r"""
const fs = require("fs");
const PLAN = %PLAN%;
const report = [];

function permuteQuestion(q, targetLetter) {
  const cur = q.ans;                       // index of the correct option now
  const tgt = "ABCD".indexOf(targetLetter);
  if (cur === tgt) return {moved:false, map:null};

  // Build a permutation that is a single transposition: swap the correct
  // option into the target slot. Minimal disturbance, and it cannot collide.
  const order = [0,1,2,3];
  order[cur] = tgt; order[tgt] = cur;

  const oldOpts = q.opts.slice();
  const newOpts = new Array(4);
  for (let newPos = 0; newPos < 4; newPos++) {
    // option that was at order[newPos] moves to newPos
    newOpts[newPos] = oldOpts[order[newPos]];
  }
  // letter remap: old letter -> new letter
  const remap = {};
  for (let newPos = 0; newPos < 4; newPos++) {
    remap["ABCD"[order[newPos]]] = "ABCD"[newPos];
  }

  const newAns = tgt;
  if (newOpts[newAns] !== oldOpts[cur]) throw new Error(q.id + " answer text moved");
  if (newOpts.slice().sort().join("|") !== oldOpts.slice().sort().join("|"))
    throw new Error(q.id + " option set changed");

  const oldSol = q.sol;
  const newSol = oldSol.replace(/([Oo]ption )([A-D])/g, (m, pre, L) => pre + remap[L]);

  q.opts = newOpts; q.ans = newAns; q.sol = newSol;
  return {moved:true, map:remap, oldOpts:oldOpts};
}

for (const k of Object.keys(PLAN)) {
  const file = "paperforge-bank-apex-nf" + k + ".js";
  global.window = {};
  eval(fs.readFileSync(file, "utf8"));
  const id = "pf-apex-nf-" + k;
  const b = window.FORGE_BANKS[id];
  const target = PLAN[k];

  const mcqs = b.questions.filter(q => q.type === "MCQ");
  if (mcqs.length !== target.length)
    throw new Error(id + " expected " + target.length + " MCQ, found " + mcqs.length);

  const before = mcqs.map(q => "ABCD"[q.ans]).join("");
  mcqs.forEach((q, i) => permuteQuestion(q, target[i]));
  const after = mcqs.map(q => "ABCD"[q.ans]).join("");
  if (after !== target) throw new Error(id + " key " + after + " != plan " + target);

  // ---- per-question verification -------------------------------------
  for (const q of b.questions) {
    if (q.type !== "MCQ") continue;
    if (new Set(q.opts).size !== 4) throw new Error(q.id + " duplicate option");
    if (q.opts.length !== 4) throw new Error(q.id + " opt count");
    const me = "ABCD"[q.ans];
    for (const m of (q.sol.match(/[Oo]ption ([A-D])/g) || []))
      if (m.slice(-1) === me) throw new Error(q.id + " sol now names its own letter " + me);
  }

  let out = "window.FORGE_BANKS = window.FORGE_BANKS || {};\n";
  out += "window.FORGE_BANKS[" + JSON.stringify(id) + "] = "
       + JSON.stringify(b, null, 2) + ";\n";
  fs.writeFileSync(file + ".new", out);
  report.push({bank:id, before:before, after:after, target:target});
}
console.log(JSON.stringify(report, null, 1));
""".replace("%PLAN%", json.dumps(PLAN))

open("/tmp/repermute.js", "w").write(NODE)
r = subprocess.run(["node", "/tmp/repermute.js"], cwd="/home/user",
                   capture_output=True, text=True)
if r.returncode:
    print("FAILED\n", r.stderr[:3000])
    sys.exit(1)
for row in json.loads(r.stdout):
    print("  %-16s %-8s -> %-8s  %s" % (row["bank"], row["before"], row["after"],
                                        "OK" if row["after"] == row["target"] else "MISMATCH"))
print("\nwrote .new files (not yet installed)")
