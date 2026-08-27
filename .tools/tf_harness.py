#!/usr/bin/env python3
"""Regenerate /tmp/tf_logic.js by extracting the scoring helpers from the LIVE
topicforge-panel.js, and ensure /tmp/node_modules/katex exists.

/tmp does not persist. When it is wiped, any verification that requires katex
or the logic harness crashes -- and if its stderr is being discarded, the
crash looks like a silent pass. Run this first, every session.
"""
import io
import os
import re
import subprocess
import sys

NAMES = ["qType", "natBand", "natTarget", "parseNat", "sameSet",
         "hasAnswer", "isCorrect", "marksFor", "ansLetters", "fmtNum"]


def extract():
    src = io.open("/home/user/topicforge-panel.js", encoding="utf-8").read()
    out, missing = [], []
    for n in NAMES:
        m = re.search(r"^[ \t]*function\s+" + n + r"\s*\(", src, re.M)
        if not m:
            missing.append(n)
            continue
        i = src.index("{", m.end() - 1)
        d = 0
        for j in range(i, len(src)):
            if src[j] == "{":
                d += 1
            elif src[j] == "}":
                d -= 1
                if d == 0:
                    break
        out.append(src[m.start():j + 1])
    if missing:
        raise SystemExit("PANEL CHANGED - helpers not found: %s" % missing)
    io.open("/tmp/tf_logic.js", "w", encoding="utf-8").write(
        "\n".join(out) + "\nmodule.exports={" + ",".join(NAMES) + "};\n")
    r = subprocess.run(["node", "-e", "require('/tmp/tf_logic.js')"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("harness does not load:\n" + r.stderr[:800])
    print("harness: %d helpers extracted from live panel" % len(out))


def katex():
    if os.path.isdir("/tmp/node_modules/katex"):
        print("katex: present")
        return
    print("katex: installing...")
    subprocess.run(["npm", "install", "katex@0.16.11", "--silent"],
                   cwd="/tmp", check=True, timeout=600)
    print("katex: restored")


if __name__ == "__main__":
    extract()
    katex()
    sys.exit(0)
