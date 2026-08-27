#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig17.js  (APEX FIGURES XVII).

relativity 8 + em 2 + nuclear 2. Targets the worst figure-coverage lane in
the fleet: relativity sat at 14% (3 of 21 questions).

Six figures come from /tmp/fig17_svg.json (regenerate with
.tools/geom/gen_fig17.py then .tools/geom/svg_fig17.py). Six further
questions reuse those panels from a different angle, which is how a real
paper works -- one diagram, several linked questions.

All LaTeX lives in Python r-strings and is emitted through json.dumps, so
backslashes survive into the JS file untouched. Never double them by hand.
"""
import io
import json

SVG = json.load(open("/tmp/fig17_svg.json"))
GEO = json.load(open("/tmp/fig17_geom.json"))

BANK_ID = "pf-apex-fig-17"
Q = []


def add(qid, lane, sub, qtype, stem, opts, ans, sol, tags,
        fig="", cap=""):
    n = len(Q) + 1
    marks = 2
    item = {
        "id": qid, "n": n, "lane": lane, "sub": sub, "type": qtype,
        "marks": marks, "diff": "apex",
        "stem": stem,
        "figSvg": fig, "figCaption": cap,
        "opts": opts, "ans": ans, "sol": sol, "tags": tags,
        "correctMarks": marks,
        "wrongMarks": 0.66 if qtype == "MCQ" else 0,
    }
    Q.append(item)


F1, F2, F3, F4, F5, F6 = (SVG["f1"], SVG["f2"], SVG["f3"],
                          SVG["f4"], SVG["f5"], SVG["f6"])

# ----------------------------------------------------------------- 01 MCQ F1
add("AF17-01", "relativity", "spacetime-diagram", "MCQ",
    r"""The Minkowski diagram (units $c=1$) shows the axes of an inertial frame $S$, the light cone through the origin $O$, and the axes of a frame $S'$ moving at $\beta=0.6$. Three events $P$, $Q$ and $R$ are marked. Which classification is correct?""",
    [r"""$P$ spacelike, $Q$ timelike, $R$ lightlike""",
     r"""$P$ timelike, $Q$ spacelike, $R$ lightlike""",
     r"""$P$ lightlike, $Q$ timelike, $R$ spacelike""",
     r"""all three are spacelike, since each lies to the right of the $ct'$ axis"""],
    0,
    r"""Classification uses the invariant $s^{2}=(ct)^{2}-x^{2}$, not the position relative to any frame's axes. Reading coordinates from the diagram: $P=(2.6,\,1.0)$ gives $s^{2}=1-6.76<0$, spacelike; $Q=(1.0,\,2.6)$ gives $s^{2}=6.76-1>0$, timelike; $R=(1.6,\,1.6)$ gives $s^{2}=0$, lightlike, and indeed $R$ sits exactly on the dashed cone. The final option states the trap explicitly: the interval is frame-INDEPENDENT, so no statement about which side of a boosted axis an event falls on can determine it.""",
    ["relativity", "minkowski", "invariant-interval"],
    F1, r"""Dashed line is the light cone ct = x; the green lines are the ct' and x' axes of the boosted frame."""),

# ----------------------------------------------------------------- 02 NAT F1
add("AF17-02", "relativity", "simultaneity", "NAT",
    r"""In the same diagram, the $x'$ axis is the locus of events simultaneous with $O$ in the frame $S'$ moving at $\beta=0.600$. Event $P$ has coordinates $(x,ct)=(2.60,\,1.00)$ in $S$. Calculate the time coordinate $ct'$ of $P$ in the frame $S'$.""",
    [], "-0.710 to -0.690",
    r"""The Lorentz transformation gives $ct'=\gamma\!\left(ct-\beta x\right)$ with $\gamma=\left(1-0.36\right)^{-1/2}=1.250$. Substituting, $ct'=1.250\left(1.00-0.600\times2.60\right)=1.250\times(-0.560)=-0.700$. The negative sign is the physics: although $P$ lies in the FUTURE in $S$ ($ct=+1$), it lies in the PAST in $S'$, because it sits below the $x'$ axis on the diagram. This sign reversal is possible only for spacelike separation, which is exactly why it carries no causal paradox.""",
    ["relativity", "lorentz-transformation", "relativity-of-simultaneity"],
    F1, r"""Events below the x' axis have negative ct' even when ct is positive."""),

# ----------------------------------------------------------------- 03 NAT F2
add("AF17-03", "relativity", "length-contraction", "NAT",
    r"""The graph shows the contracted length $L$ of a rod of proper length $L_0=10.0\ \mathrm{m}$ as a function of $\beta$. Read the graph to identify the regime, then calculate the speed parameter $\beta$ at which the rod's measured length is exactly $8.00\ \mathrm{m}$.""",
    [], "0.594 to 0.606",
    r"""Length contraction gives $L=L_0\sqrt{1-\beta^{2}}$, so $\sqrt{1-\beta^{2}}=L/L_0=0.800$ and hence $\beta=\sqrt{1-0.64}=\sqrt{0.36}=0.600$. The graph confirms the value lies between the marked point at $\beta=0.8$ (where $L=6\ \mathrm{m}$) and the low-speed region. The trap is to assume linearity and interpolate to $\beta=0.2$ from a $20\%$ length reduction: the curve is manifestly not a straight line, and at $\beta=0.2$ the contraction is only about $2\%$.""",
    ["relativity", "length-contraction", "graph-reading"],
    F2, r"""Marked point: beta = 0.8 gives L = 6.0 m for a proper length of 10 m."""),

# ----------------------------------------------------------------- 04 MSQ F2
add("AF17-04", "relativity", "length-contraction", "MSQ",
    r"""Referring to the length-contraction curve, which statement(s) is/are CORRECT?""",
    [r"""The curve meets the vertical axis at the proper length, since $L\to L_0$ as $\beta\to0$""",
     r"""The contraction acts only along the direction of motion; transverse dimensions are unchanged""",
     r"""The rod's proper length is the greatest length any inertial observer measures""",
     r"""An observer riding with the rod measures it to be shorter by the factor $1/\gamma$"""],
    [0, 1, 2],
    r"""At $\beta=0$ the graph reads $10\ \mathrm{m}$, the proper length, and the curve falls monotonically thereafter. Contraction is purely longitudinal, which is why a moving cube is measured as a rectangular box rather than a smaller cube. Since $\sqrt{1-\beta^{2}}\le1$, the proper length is the maximum over all frames. The false option misplaces the observer: in the rod's OWN rest frame it is at rest and measures exactly $L_0$. Contraction is measured by observers who see the rod MOVING.""",
    ["relativity", "length-contraction", "proper-length"],
    F2, r"""L = L0 sqrt(1 - beta^2), monotonically decreasing from the proper length."""),

# ----------------------------------------------------------------- 05 NAT F3
add("AF17-05", "relativity", "doppler", "NAT",
    r"""The graph shows the ratio of observed to emitted wavelength for a receding source (longitudinal) and for a source crossing the line of sight (transverse). A galaxy recedes radially at $\beta=0.600$, and a line of rest wavelength $486.0\ \mathrm{nm}$ is observed. Calculate the observed wavelength, in $\mathrm{nm}$.""",
    [], "965.0 to 979.0",
    r"""The longitudinal recession Doppler factor is $\sqrt{\dfrac{1+\beta}{1-\beta}}=\sqrt{\dfrac{1.6}{0.4}}=\sqrt{4}=2.000$, which is the marked point on the upper curve. Hence $\lambda_{\mathrm{obs}}=2.000\times486.0=972.0\ \mathrm{nm}$. The trap is to use the TRANSVERSE factor $\gamma=1.250$, giving $607.5\ \mathrm{nm}$: the lower curve applies only when the source moves perpendicular to the line of sight, where the shift is purely a time-dilation effect and is much smaller.""",
    ["relativity", "doppler", "redshift"],
    F3, r"""Upper curve: longitudinal recession. Lower curve: transverse (gamma only)."""),

# ----------------------------------------------------------------- 06 MCQ F3
add("AF17-06", "relativity", "doppler", "MCQ",
    r"""Both curves in the figure start at the value $1$ when $\beta=0$, but they separate rapidly. The reason the transverse curve rises so much more slowly is that""",
    [r"""the transverse shift is a classical effect and the longitudinal one is relativistic""",
     r"""transverse motion produces no change in the photon's energy at all""",
     r"""the transverse shift is a pure time-dilation effect of order $\beta^{2}$, whereas the longitudinal shift has a first-order $\beta$ term""",
     r"""the transverse curve describes an approaching source, so the two shifts partly cancel"""],
    2,
    r"""Expanding for small $\beta$: the longitudinal factor is $\sqrt{(1+\beta)/(1-\beta)}\approx1+\beta$, linear, while the transverse factor is $\gamma\approx1+\tfrac{1}{2}\beta^{2}$, quadratic. At $\beta=0.1$ that is a $10\%$ shift against a $0.5\%$ shift. The claim that the transverse shift is classical inverts the physics: the transverse effect has NO classical counterpart and is a pure prediction of special relativity. The claim of no energy change is contradicted by the graph itself, which shows the lower curve rising above one. The claim about approach misdescribes the curve, which is drawn for transverse motion.""",
    ["relativity", "doppler", "transverse-doppler"],
    F3, r"""Longitudinal is first order in beta; transverse is second order."""),

# ----------------------------------------------------------------- 07 NAT F4
add("AF17-07", "relativity", "time-dilation", "NAT",
    r"""The semi-logarithmic plot shows the surviving fraction of muons ($\beta=0.9950$, proper mean life $2.197\ \mathrm{\mu s}$) against the depth of atmosphere traversed. Calculate the surviving fraction after $15.00\ \mathrm{km}$, expressed as a percentage.""",
    [], "9.90 to 10.45",
    r"""The laboratory flight time is $t=\dfrac{15000}{0.9950\times2.998\times10^{8}}=5.029\times10^{-5}\ \mathrm{s}$. With $\gamma=\left(1-0.9950^{2}\right)^{-1/2}=10.013$, the dilated mean life is $\gamma\tau=2.200\times10^{-5}\ \mathrm{s}$, so the surviving fraction is $e^{-t/\gamma\tau}=e^{-2.286}=0.1017$, that is $10.2\%$. Without dilation the exponent would be $-22.89$, giving $1.1\times10^{-8}\%$ — the eight-order-of-magnitude gap between the two curves on the plot, and the reason atmospheric muons reach sea level at all.""",
    ["relativity", "time-dilation", "muon-decay"],
    F4, r"""Solid: with time dilation. Dashed: classical prediction, eight decades lower at 15 km."""),

# ----------------------------------------------------------------- 08 MSQ F4
add("AF17-08", "relativity", "time-dilation", "MSQ",
    r"""Concerning the muon-survival plot, which statement(s) is/are CORRECT?""",
    [r"""Both curves are straight on a logarithmic axis because decay is exponential in time""",
     r"""The two curves differ by the constant factor $\gamma$ in the exponent, not by a change in the decay law""",
     r"""In the muon's own rest frame the atmosphere is length-contracted, giving the same survival fraction""",
     r"""The muon's proper mean life is longer in the laboratory frame because the muon physically decays more slowly"""],
    [0, 1, 2],
    r"""Exponential decay plots as a straight line on a log axis, and the two lines differ only in slope, by the factor $\gamma$ in $e^{-t/\gamma\tau}$. The rest-frame description is fully equivalent: the muon sees $15\ \mathrm{km}/\gamma=1.50\ \mathrm{km}$ of atmosphere passing in a proper time $5.02\ \mathrm{\mu s}$, giving the identical fraction. The false option misuses the term: the PROPER mean life is frame-invariant by definition, $2.197\ \mathrm{\mu s}$ in every frame. What is longer in the laboratory is the coordinate lifetime, and no physical change occurs to the muon.""",
    ["relativity", "time-dilation", "length-contraction", "frame-equivalence"],
    F4, r"""Straight lines on a log axis; the two differ only by the factor gamma in the exponent."""),

# ----------------------------------------------------------------- 09 NAT F5
add("AF17-09", "relativity", "momentum-energy", "NAT",
    r"""The graph compares the relativistic momentum $p=\gamma m v$ with the classical $p=mv$, both in units of $mc$. Calculate the value of $\beta$ at which the relativistic momentum is exactly twice the classical value.""",
    [], "0.860 to 0.870",
    r"""The ratio of the two curves is $\dfrac{\gamma\beta}{\beta}=\gamma$, so the condition is simply $\gamma=2$. That gives $\sqrt{1-\beta^{2}}=\tfrac{1}{2}$, hence $\beta=\dfrac{\sqrt{3}}{2}=0.8660$. This is the same speed at which the kinetic energy equals the rest energy, a useful landmark. The trap is to set $\gamma\beta=2\beta$ and attempt to solve for $\beta$ algebraically after cancelling incorrectly, or to read the point where the curves are separated by two UNITS rather than by a factor of two.""",
    ["relativity", "relativistic-momentum", "lorentz-factor"],
    F5, r"""The vertical ratio between the two curves at any beta is exactly gamma."""),

# ----------------------------------------------------------------- 10 MCQ F6
add("AF17-10", "relativity", "length-contraction", "MCQ",
    r"""The spacetime diagram is drawn in the BARN frame. A pole of proper length $10\ \mathrm{m}$ moves at $\beta=0.8$ through a barn of rest length $6\ \mathrm{m}$; the vertical lines are the barn ends and the slanted lines the pole ends. At $ct=7.5\ \mathrm{m}$ the two pole worldlines lie exactly on the two barn worldlines. In the POLE's rest frame, the correct description is""",
    [r"""the pole is contracted to $6\ \mathrm{m}$ and it also fits exactly, as in the barn frame""",
     r"""the barn is contracted to $3.6\ \mathrm{m}$ and the $10\ \mathrm{m}$ pole never fits inside it""",
     r"""the barn is contracted to $3.6\ \mathrm{m}$ but the pole still fits, because lengths are relative""",
     r"""the pole fits only if the barn doors are closed simultaneously in the pole frame"""],
    1,
    r"""In the barn frame the pole is contracted to $10/\gamma=10/1.667=6.00\ \mathrm{m}$ and exactly fits, which the diagram shows at $ct=7.5\ \mathrm{m}$. In the POLE's frame the pole is $10\ \mathrm{m}$ and the BARN is contracted to $6/1.667=3.60\ \mathrm{m}$, so it emphatically does not fit. There is no contradiction because "both ends inside at the same moment" is a statement about SIMULTANEITY, which the two frames do not share: in the pole frame the far door opens before the near door closes. The distractor asserting that the pole is contracted in its own rest frame and fits in both frames states a frame-independent fit, which is precisely the error: contraction is never observed in the object's own rest frame.""",
    ["relativity", "length-contraction", "relativity-of-simultaneity"],
    F6, r"""Vertical lines: barn ends. Slanted lines: pole ends. The dashed line marks ct = 7.5 m."""),

# ----------------------------------------------------------------- 11 NAT F6
add("AF17-11", "em", "field-transformation", "NAT",
    r"""A region contains a pure electric field $E=3.00\times10^{5}\ \mathrm{V\,m^{-1}}$ with $\mathbf{B}=0$ in frame $S$. An observer moves perpendicular to $\mathbf{E}$ at $\beta=0.800$. Calculate the magnetic field magnitude measured in the moving frame, in $\mathrm{mT}$.""",
    [], "1.320 to 1.348",
    r"""The transverse field transformations give $B'_{\perp}=\gamma\left(B-\dfrac{v}{c^{2}}E\right)$, which with $B=0$ reduces to $B'=\dfrac{\gamma\beta E}{c}$. With $\gamma=1.6667$ and $\beta=0.800$, $B'=\dfrac{1.6667\times0.800\times3.00\times10^{5}}{2.998\times10^{8}}=1.334\times10^{-3}\ \mathrm{T}=1.33\ \mathrm{mT}$. The physical point is that "electric" and "magnetic" are not separately frame-independent: a pure electric field in one frame has a magnetic component in another. Omitting $\gamma$ gives $0.800\ \mathrm{mT}$, the common slip.""",
    ["em", "field-transformation", "relativity"],
    "", ""),

# ----------------------------------------------------------------- 12 MSQ
add("AF17-12", "nuclear", "threshold-energy", "MSQ",
    r"""Antiprotons are produced by the reaction $p+p\to p+p+p+\bar{p}$, a proton beam striking a stationary hydrogen target. Taking $m_pc^{2}=938.3\ \mathrm{MeV}$, which statement(s) is/are CORRECT?""",
    [r"""The threshold requires $\sqrt{s}=4m_pc^{2}$, since all four final particles are produced at rest in the centre-of-mass frame""",
     r"""The threshold beam KINETIC energy is about $5.63\ \mathrm{GeV}$""",
     r"""Baryon number conservation is what forces the antiproton to be accompanied by an extra proton""",
     r"""In a collider with two equal counter-rotating beams, each beam would need $5.63\ \mathrm{GeV}$ of kinetic energy"""],
    [0, 1, 2],
    r"""At threshold the four final particles move together, so the invariant mass is $\sqrt{s}=4m_pc^{2}=3753\ \mathrm{MeV}$. For a fixed target $s=2m_pc^{2}\left(E_{\mathrm{lab}}+m_pc^{2}\right)$, giving $E_{\mathrm{lab}}=6568\ \mathrm{MeV}$ and a kinetic energy of $6568-938=5630\ \mathrm{MeV}=5.63\ \mathrm{GeV}$. Baryon number $+1+1\to+1+1+1-1$ balances only with the extra proton. The false option is the whole argument for colliders: with head-on equal beams $\sqrt{s}=2E_{\mathrm{beam}}$, so each beam needs only $2m_pc^{2}=1877\ \mathrm{MeV}$ total, a kinetic energy of about $0.94\ \mathrm{GeV}$ — six times less.""",
    ["nuclear", "threshold-energy", "invariant-mass", "relativity"],
    "", "")

# ---------------------------------------------------------------- assemble
assert len(Q) == 12, len(Q)
assert sum(1 for q in Q if q["figSvg"]) == 10, sum(1 for q in Q if q["figSvg"])

tally = {}
parts = {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
    parts[q["lane"]] = parts.get(q["lane"], 0) + 1

BANK = {
    "id": BANK_ID,
    "label": "APEX FIGURES XVII - relativity: spacetime, contraction, kinematics",
    "series": "APEX-GATE",
    "stage": "apex",
    "minted": "2026-08-27",
    "aiGenerated": True,
    "note": ("AI-generated GATE-level practice. Ten figure-based questions built on six "
             "verified relativity diagrams - Minkowski spacetime, length contraction, "
             "Doppler factors, muon survival, momentum, and the pole-and-barn paradox - "
             "plus field transformation and production threshold. Not a past paper."),
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": sum(1 for q in Q if q["figSvg"]),
    "partCounts": parts,
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = Object.assign(window.FORGE_BANKS || {}, "
      + json.dumps({BANK_ID: BANK}, ensure_ascii=False, indent=1) + ");\n")
io.open("/home/user/paperforge-bank-apex-fig17.js", "w", encoding="utf-8").write(js)
print("wrote paperforge-bank-apex-fig17.js  %d B" % len(js))
print("  type tally:", tally)
print("  lanes:", parts)
print("  figures:", BANK["figCount"])
