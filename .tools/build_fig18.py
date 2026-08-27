#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig18.js  (APEX FIGURES XVIII).

atomic 6 + mathphys 6. Targets the two worst figure-coverage lanes in the
fleet: atomic sat at 27% (9 of 33) and mathphys at 29% (14 of 48).

Six figures come from /tmp/fig18_svg.json (regenerate with
.tools/geom/gen_fig18.py then .tools/geom/svg_fig18.py). All twelve questions
are figure-based: each panel carries two questions that read it differently,
which is how a real paper reuses a diagram.

All LaTeX lives in Python r-strings and is emitted through json.dumps, so
backslashes survive into the JS file untouched. Never double them by hand.
"""
import io
import json

SVG = json.load(open("/tmp/fig18_svg.json"))
GEO = json.load(open("/tmp/fig18_geom.json"))

BANK_ID = "pf-apex-fig-18"
Q = []


def add(qid, lane, sub, qtype, stem, opts, ans, sol, tags, fig="", cap=""):
    marks = 2
    Q.append({
        "id": qid, "n": len(Q) + 1, "lane": lane, "sub": sub, "type": qtype,
        "marks": marks, "diff": "apex",
        "stem": stem, "figSvg": fig, "figCaption": cap,
        "opts": opts, "ans": ans, "sol": sol, "tags": tags,
        "correctMarks": marks,
        "wrongMarks": 0.66 if qtype == "MCQ" else 0,
    })


F1, F2, F3, F4, F5, F6 = (SVG["F1"], SVG["F2"], SVG["F3"],
                          SVG["F4"], SVG["F5"], SVG["F6"])

C1 = "Levels are drawn in columns of orbital angular momentum; energies in eV above 3s."
C2 = "Two branches of equally spaced lines with a wider gap at the band centre."
C3 = "Continuum plus sharp lines; A and B mark the short-wavelength limits."
C4 = "Keyhole contour: large circle, small circle, and two runs along the cut."
C5 = "A tent-shaped function, zero at both ends, with a kink at the source point."
C6 = "Stopping voltage against frequency, with the residuals of the straight-line fit."

# ------------------------------------------------------------- 01 MSQ  F1
add("AF18-01", "atomic", "selection-rules", "MSQ",
    r"""The figure is a partial Grotrian diagram for sodium, with four candidate transitions marked $T_1$ to $T_4$. Electric-dipole (E1) radiation requires $\Delta \ell=\pm 1$. Which statement(s) is/are CORRECT?""",
    [r"""$T_1$ and $T_2$ are E1-allowed, while $T_3$ and $T_4$ are not""",
     r"""$T_4$ is forbidden because it connects two states of the same orbital angular momentum""",
     r"""$T_3$ is forbidden as an E1 transition, but it can still proceed as an electric quadrupole (E2) transition""",
     r"""$T_3$ is allowed, because the energy released is larger than for $T_1$"""],
    [0, 1, 2],
    r"""Read the column of each level, not its height. $T_1$ is $3p\to 3s$ and $T_2$ is $4p\to 3s$: both change $\ell$ by one, so both are E1-allowed. $T_3$ is $3d\to 3s$ with $\Delta\ell=2$, and $T_4$ is $4s\to 3s$ with $\Delta\ell=0$; both violate the E1 rule. The statement about $T_3$ proceeding by quadrupole radiation is correct — $\Delta\ell=2$ with no parity change is exactly what E2 allows, which is why such lines appear as weak forbidden lines in low-density sources. The false statement is the one that appeals to the size of the energy released: the transition rate depends on the matrix element and the selection rules, and no amount of released energy can switch on a transition that the dipole operator forbids.""",
    ["atomic", "grotrian", "selection-rules", "dipole"], F1, C1)

# ------------------------------------------------------------- 02 NAT  F1
add("AF18-02", "atomic", "transition-wavelength", "NAT",
    r"""In the same Grotrian diagram, the level energies are given in eV above the $3s$ ground state. Using $hc=1239.84\ \mathrm{eV\,nm}$, the wavelength of the photon emitted in the transition $T_2$ is ................ nm (two decimal places).""",
    [], "328.50 to 332.00",
    r"""$T_2$ runs from $4p$ down to $3s$. The diagram gives $E(4p)=3.7529\ \mathrm{eV}$ and $E(3s)=0$, so $\Delta E=3.7529\ \mathrm{eV}$ and $\lambda=hc/\Delta E=1239.84/3.7529=330.37\ \mathrm{nm}$, in the near ultraviolet. Two traps are built into the figure. Reading the nearby $3d$ level instead gives $1239.84/3.6171=342.77\ \mathrm{nm}$, and taking the strong, familiar $3p\to 3s$ transition gives the sodium D wavelength $1239.84/2.1044=589.17\ \mathrm{nm}$ — the yellow line everyone remembers, but not the one asked for. The transition must be traced to the level that its arrow actually starts on.""",
    ["atomic", "grotrian", "photon-energy", "wavelength"], F1, C1)

# ------------------------------------------------------------- 03 MCQ  F2
add("AF18-03", "atomic", "rovibrational-band", "MCQ",
    r"""The figure is the vibration-rotation absorption band of a heteronuclear diatomic molecule, treated as a rigid rotor and harmonic oscillator. Lines within each branch are equally spaced, and the gap straddling the band centre is exactly twice that spacing. The correct reading of this structure is""",
    [r"""the in-branch spacing is $2B$ and the central gap is $4B$, the gap arising because no line with $\Delta J=0$ occurs""",
     r"""the in-branch spacing is $B$ and the central gap is $2B$, the gap arising because the $J=0$ level is empty""",
     r"""the in-branch spacing is $2B$ and the central gap is $4B$, the gap arising because the lowest rotational level is forbidden by the Pauli principle""",
     r"""the in-branch spacing is $4B$ and the central gap is $8B$, the two branches being the $P$ and $R$ branches of two different vibrational modes"""],
    0,
    r"""For a rigid rotor the rotational terms are $F(J)=BJ(J+1)$. In the $R$ branch ($\Delta J=+1$) the lines fall at $\tilde\nu_0+2B(J+1)$ and in the $P$ branch ($\Delta J=-1$) at $\tilde\nu_0-2BJ$, so consecutive lines inside either branch are separated by $2B$. The first $R$ line sits at $\tilde\nu_0+2B$ and the first $P$ line at $\tilde\nu_0-2B$, leaving a $4B$ hole across the centre. That hole is the missing $Q$ branch: for a ${}^{1}\Sigma\to{}^{1}\Sigma$ transition $\Delta J=0$ is forbidden, so no line sits at the band origin itself. Nothing here involves an empty $J=0$ level (it is in fact the most populated at low temperature), the Pauli principle (which matters for homonuclear molecules, not this one), or a second vibrational mode.""",
    ["atomic", "molecular-spectra", "rigid-rotor", "P-R-branch"], F2, C2)

# ------------------------------------------------------------- 04 NAT  F2
add("AF18-04", "atomic", "bond-length", "NAT",
    r"""For the band shown, the wide gap across the band centre is measured to be $80\ \mathrm{cm^{-1}}$. The molecule is $^{1}\mathrm{H}^{19}\mathrm{F}$, for which the reduced mass is $0.9571\ \mathrm{u}$ with $1\ \mathrm{u}=1.6605\times10^{-27}\ \mathrm{kg}$. Taking $h=6.626\times10^{-34}\ \mathrm{J\,s}$ and $c=2.998\times10^{10}\ \mathrm{cm\,s^{-1}}$, the bond length is ................ pm (two decimal places).""",
    [], "92.90 to 94.80",
    r"""The central gap is $4B$, so $B=80/4=20\ \mathrm{cm^{-1}}$. Then $I=\dfrac{h}{8\pi^{2}cB}=\dfrac{6.626\times10^{-34}}{8\pi^{2}\left(2.998\times10^{10}\right)(20)}=1.3996\times10^{-47}\ \mathrm{kg\,m^{2}}$. With $\mu=0.9571\times1.6605\times10^{-27}=1.5892\times10^{-27}\ \mathrm{kg}$, the bond length follows from $I=\mu r^{2}$: $r=\sqrt{1.3996\times10^{-47}/1.5892\times10^{-27}}=9.385\times10^{-11}\ \mathrm{m}=93.85\ \mathrm{pm}$. The decisive step is dividing the gap by four. Treating the gap as $2B$ gives $B=40\ \mathrm{cm^{-1}}$ and the far too short $66.36\ \mathrm{pm}$; taking the gap itself as $B$ gives $46.92\ \mathrm{pm}$. Using the hydrogen mass in place of the reduced mass is a milder error, giving $91.45\ \mathrm{pm}$.""",
    ["atomic", "molecular-spectra", "rotational-constant", "moment-of-inertia"], F2, C2)

# ------------------------------------------------------------- 05 NAT  F3
add("AF18-05", "atomic", "duane-hunt-limit", "NAT",
    r"""The figure shows the output of an X-ray tube with a molybdenum target, recorded at two tube voltages. The continuum stops abruptly at $A$ for the lower voltage and at $B$ for the higher one. If $A$ corresponds to a tube voltage of $35\ \mathrm{kV}$, the wavelength at $A$ is ................ pm (two decimal places). Use $hc=1239.84\ \mathrm{eV\,nm}$.""",
    [], "34.90 to 35.95",
    r"""The sharp short-wavelength edge is the Duane–Hunt limit: an electron that gives up its entire kinetic energy $eV$ in a single collision produces the most energetic photon possible, so $\lambda_{\min}=hc/eV$. With $V=35\ \mathrm{kV}$, $\lambda_{\min}=1239.84\ \mathrm{eV\,nm}/35000\ \mathrm{eV}=0.035424\ \mathrm{nm}=35.42\ \mathrm{pm}$. Note what the limit does and does not depend on: it is fixed by the accelerating voltage alone, which is why raising the voltage moves the edge to shorter wavelength (the mark at $B$, $24.80\ \mathrm{pm}$ for $50\ \mathrm{kV}$), while the target material is irrelevant to it. The sharp $K$ lines, by contrast, belong to molybdenum and do not shift at all when the voltage changes.""",
    ["atomic", "x-ray-spectra", "duane-hunt", "bremsstrahlung"], F3, C3)

# ------------------------------------------------------------- 06 MSQ  F3
add("AF18-06", "atomic", "x-ray-tube-spectrum", "MSQ",
    r"""Still referring to the two X-ray spectra, which statement(s) is/are CORRECT?""",
    [r"""The wavelengths of the two sharp peaks are the same on both curves, being fixed by the target element and not by the tube voltage""",
     r"""The short-wavelength cut-off moves to smaller $\lambda$ when the tube voltage is raised""",
     r"""The peak labelled $K_\alpha$ lies at longer wavelength than the one labelled $K_\beta$, because the $K_\alpha$ transition releases less energy""",
     r"""If the tube voltage were lowered to $15\ \mathrm{kV}$, the continuum would weaken but the two sharp peaks would remain, merely reduced in height"""],
    [0, 1, 2],
    r"""The continuum is bremsstrahlung, and its edge $\lambda_{\min}=hc/eV$ depends only on the accelerating voltage; raising the voltage from $35$ to $50\ \mathrm{kV}$ moves the edge from $35.42$ to $24.80\ \mathrm{pm}$. The sharp lines are characteristic radiation from molybdenum, so they stay put at $70.93$ and $63.22\ \mathrm{pm}$. $K_\alpha$ ($L\to K$) involves a smaller energy drop than $K_\beta$ ($M\to K$), so it lies at the longer wavelength, exactly as drawn. The false statement concerns the $15\ \mathrm{kV}$ tube. Characteristic lines are not merely weakened by a low voltage — they are switched off entirely. Producing them requires ejecting a $K$-shell electron, which for molybdenum costs $20.0\ \mathrm{keV}$; at $15\ \mathrm{keV}$ no electron in the beam can do it, so only the continuum survives.""",
    ["atomic", "x-ray-spectra", "characteristic-lines", "absorption-edge"], F3, C3)

# ------------------------------------------------------------- 07 NAT  F4
add("AF18-07", "mathphys", "contour-integration", "NAT",
    r"""The keyhole contour in the figure is used to evaluate $\displaystyle I=\int_{0}^{\infty}\frac{x^{-1/2}}{1+x}\,dx$, with the branch of $z^{-1/2}$ cut along the positive real axis and $0\le\arg z<2\pi$. The value of $I$ is ................ (three decimal places).""",
    [], "3.130 to 3.152",
    r"""On the upper run $z=x$ and the integrand is $x^{-1/2}/(1+x)$. On the lower run $\arg z=2\pi$, so $z^{-1/2}=x^{-1/2}e^{-i\pi}=-x^{-1/2}$; since that run is traversed backwards, it contributes a second copy of $+I$ rather than cancelling the first, and the two runs together give $2I$. The circles contribute nothing: the large one dies as $R^{-1/2}$ and the small one vanishes as $\varepsilon^{1/2}$. The only pole enclosed is $z=-1=e^{i\pi}$, where the residue is $\left(e^{i\pi}\right)^{-1/2}=e^{-i\pi/2}=-i$. Hence $2I=2\pi i(-i)=2\pi$ and $I=\pi=3.142$. A useful check is the substitution $x=t^{2}$, which turns the integral into $2\int_0^\infty dt/(1+t^{2})=2\cdot\pi/2=\pi$, and the general result $\int_0^\infty x^{a-1}/(1+x)\,dx=\pi/\sin \pi a$ at $a=\tfrac12$.""",
    ["mathphys", "complex-analysis", "branch-cut", "residue-theorem"], F4, C4)

# ------------------------------------------------------------- 08 MCQ  F4
add("AF18-08", "mathphys", "branch-cuts", "MCQ",
    r"""Concerning the contour drawn in the figure, which statement is CORRECT?""",
    [r"""The two straight runs do not cancel, because $z^{-1/2}$ returns to $-1$ times its original value after a circuit about the origin""",
     r"""The two straight runs cancel exactly, so the whole integral is carried by the small circle about the origin""",
     r"""The small circle must be kept at finite radius, since the integrand has a simple pole at the origin""",
     r"""The contour encloses no singularity at all, so the integral vanishes by Cauchy's theorem"""],
    0,
    r"""The origin is a branch point, not a pole. Going once round it multiplies $z^{-1/2}$ by $e^{-i\pi}=-1$, so the integrand on the lower lip is the negative of that on the upper lip; combined with the reversed direction of travel the two runs add instead of cancelling, which is the whole reason the keyhole works. The small circle contributes nothing in the limit: near the origin the integrand behaves as $z^{-1/2}$, whose contour contribution scales as $\varepsilon\cdot\varepsilon^{-1/2}=\varepsilon^{1/2}\to 0$, and a genuine simple pole would be needed to give a finite residue there. The contour is also not free of singularities: the pole at $z=-1$ sits inside it, which is precisely what produces the answer $\pi$.""",
    ["mathphys", "complex-analysis", "branch-point", "multivalued"], F4, C4)

# ------------------------------------------------------------- 09 MSQ  F5
add("AF18-09", "mathphys", "greens-function", "MSQ",
    r"""The figure shows the Green function $G(x,x_0)$ satisfying $-\dfrac{d^{2}G}{dx^{2}}=\delta(x-x_0)$ on $0\le x\le 1$ with $G=0$ at both ends, drawn for $x_0=0.3$. Which statement(s) is/are CORRECT?""",
    [r"""$G$ is continuous at $x=x_0$, while its first derivative jumps there by $-1$""",
     r"""The peak value is $x_0(1-x_0)=0.21$""",
     r"""$G(x,x_0)=G(x_0,x)$, a symmetry that follows from the operator being self-adjoint with these boundary conditions""",
     r"""Both straight segments would keep the same slopes if the source were moved to $x_0=0.5$"""],
    [0, 1, 2],
    r"""Integrating the defining equation across an interval straddling the source gives $-\left[G'\right]_{x_0^-}^{x_0^+}=1$, so the slope drops by exactly one unit while $G$ itself stays continuous — the kink in the figure. Solving on each side with the end conditions gives $G=x(1-x_0)$ for $x<x_0$ and $G=x_0(1-x)$ for $x>x_0$, so the peak is $x_0(1-x_0)=0.3\times0.7=0.21$, as marked. The symmetry $G(x,x_0)=G(x_0,x)$ is manifest in those expressions and reflects the self-adjointness of $-d^{2}/dx^{2}$ under these boundary conditions. The false claim is that the slopes would survive a move of the source: they are $1-x_0=0.7$ and $-x_0=-0.3$ here, but would become $+0.5$ and $-0.5$ for a central source. Only their difference, the jump of $-1$, is fixed.""",
    ["mathphys", "greens-function", "boundary-value-problem", "self-adjoint"], F5, C5)

# ------------------------------------------------------------- 10 NAT  F5
add("AF18-10", "mathphys", "greens-function-solution", "NAT",
    r"""Using the Green function drawn in the figure, the solution of $-\dfrac{d^{2}y}{dx^{2}}=1$ on $0\le x\le 1$ with $y(0)=y(1)=0$ is $y(x)=\displaystyle\int_{0}^{1}G(x,x')\,dx'$. The value of $y$ at the midpoint $x=0.5$ is ................ (three decimal places).""",
    [], "0.120 to 0.130",
    r"""Fix $x=0.5$ and integrate over the source position: $y(0.5)=\int_{0}^{0.5}x'(1-0.5)\,dx'+\int_{0.5}^{1}0.5\,(1-x')\,dx'$, where the first piece uses the branch with $x'<x$ and the second the branch with $x'>x$. Each integral gives $0.0625$, so $y(0.5)=0.125$. The direct route confirms it: integrating $-y''=1$ twice with $y(0)=y(1)=0$ gives $y=x(1-x)/2$, whose midpoint value is $0.5\times0.5/2=0.125$. Two traps are worth naming. The peak of the drawn Green function is $0.21$, but that is $G$ at one source point, not the accumulated solution. And forgetting the factor of one half in $x(1-x)/2$ — that is, quoting $x(1-x)=0.25$ — doubles the answer.""",
    ["mathphys", "greens-function", "poisson-equation", "superposition"], F5, C5)

# ------------------------------------------------------------- 11 NAT  F6
add("AF18-11", "mathphys", "least-squares-fit", "NAT",
    r"""In a photoelectric experiment the stopping voltage $V_s$ is measured at six frequencies; the figure shows the data, the unweighted least-squares straight line, and the residuals. The fitted line is $V_s=m\nu+c$ with $m=4.1457\times10^{-15}\ \mathrm{V\,s}$ and $c=-2.2482\ \mathrm{V}$. Taking $e=1.6022\times10^{-19}\ \mathrm{C}$, the Planck constant obtained from this fit is ................ $\times10^{-34}\ \mathrm{J\,s}$ (three decimal places).""",
    [], "6.550 to 6.750",
    r"""Einstein's relation $eV_s=h\nu-\phi$ rearranges to $V_s=(h/e)\nu-\phi/e$, so the slope of this plot is $h/e$, not $h$. Hence $h=me=4.1457\times10^{-15}\times1.6022\times10^{-19}=6.642\times10^{-34}\ \mathrm{J\,s}$, about $0.3\%$ above the accepted value — a realistic outcome for six points with millivolt scatter. The commonest error is to report the slope itself, $4.146\times10^{-15}$, having forgotten the factor of $e$. A second trap is to use only the first and last points, which gives a slope of $4.160\times10^{-15}$ and $h=6.665\times10^{-34}$: it ignores four measurements and is precisely what least squares exists to avoid. The intercept is a bonus, giving the work function $\phi=-c=2.248\ \mathrm{eV}$.""",
    ["mathphys", "least-squares", "error-analysis", "photoelectric"], F6, C6)

# ------------------------------------------------------------- 12 MCQ  F6
add("AF18-12", "mathphys", "residual-analysis", "MCQ",
    r"""The lower strip of the figure plots the residuals of the same fit. Which conclusion is best supported by the figure and by the properties of an unweighted least-squares straight line?""",
    [r"""The residuals sum to zero by construction and show no systematic trend with frequency, so a straight line is an adequate model and the scatter is consistent with random measurement error""",
     r"""The residuals sum to zero by construction, which proves that the fitted line is the correct physical law""",
     r"""The largest residual, about $-10\ \mathrm{mV}$, shows that the corresponding point is an outlier and must be discarded before quoting $h$""",
     r"""The residuals curve systematically, indicating that $V_s$ depends quadratically on $\nu$"""],
    0,
    r"""Two normal equations are solved when a straight line is fitted without weights, and they force $\sum r_i=0$ and $\sum \nu_i r_i=0$. The vanishing sum is therefore automatic and carries no information about whether the model is right — an argument that a zero sum proves the physical law is circular. What is informative is the pattern: the residuals here change sign irregularly and show no curvature or drift, which is what random error looks like and what justifies the straight-line model. A single residual of $-10\ \mathrm{mV}$ against a scatter of a few millivolts is well within normal fluctuation for six points and provides no licence to discard data; deleting inconvenient points is how a spurious precision is manufactured. Claiming a systematic curve is simply not what the strip shows.""",
    ["mathphys", "error-analysis", "residuals", "goodness-of-fit"], F6, C6)

# ---------------------------------------------------------------- de-pattern
# Authored draft had every MCQ key at A and every MSQ trap at slot D
# (recurring defects: all-same keys, lesson bv). Re-letter deterministically.
# Solutions argue by CONTENT only, so re-lettering cannot invalidate any prose.
PERMS = {
    "AF18-01": [0, 3, 1, 2],   # MSQ trap D -> B
    "AF18-03": [1, 2, 3, 0],   # MCQ key  A -> D
    "AF18-06": [0, 1, 3, 2],   # MSQ trap D -> C
    "AF18-08": [0, 1, 2, 3],   # MCQ key  A -> A
    "AF18-09": [3, 0, 1, 2],   # MSQ trap D -> A
    "AF18-12": [1, 2, 0, 3],   # MCQ key  A -> C
}
for _q in Q:
    _p = PERMS.get(_q["id"])
    if not _p:
        assert _q["type"] == "NAT", _q["id"]
        continue
    assert sorted(_p) == [0, 1, 2, 3]
    _old = list(_q["opts"])
    _q["opts"] = [_old[i] for i in _p]
    if _q["type"] == "MCQ":
        _q["ans"] = _p.index(_q["ans"])
    else:
        _q["ans"] = sorted(_p.index(a) for a in _q["ans"])
    assert len(set(_q["opts"])) == 4, _q["id"]

# no positional prose may survive a re-lettering
import re as _re
_POS = _re.compile(r"\b[Oo]ption [A-D]\b|\bthe (first|second|third|fourth) option\b")
for _q in Q:
    assert not _POS.search(_q["sol"]), _q["id"] + " positional prose"

# answer-key histograms must not be degenerate
_keys = [q["ans"] for q in Q if q["type"] == "MCQ"]
assert len(set(_keys)) == 3, "MCQ keys clustered: " + str(_keys)
_slots = []
for _q in Q:
    if _q["type"] == "MSQ":
        _s = set(_q["ans"])
        _slots.append(next(i for i in range(4) if i not in _s))
assert len(set(_slots)) == 3, "MSQ traps clustered at slot(s): " + str(_slots)

# ---------------------------------------------------------------- assemble
assert len(Q) == 12, len(Q)
assert sum(1 for q in Q if q["figSvg"]) == 12
assert len({q["id"] for q in Q}) == 12

tally, parts = {}, {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
    parts[q["lane"]] = parts.get(q["lane"], 0) + 1
assert tally == {"MSQ": 3, "NAT": 6, "MCQ": 3}, tally
assert parts == {"atomic": 6, "mathphys": 6}, parts

BANK = {
    "id": BANK_ID,
    "label": "APEX FIGURES XVIII - atomic and mathematical physics: spectra, contours, fitting",
    "series": "APEX-GATE",
    "stage": "apex",
    "minted": "2026-08-27",
    "aiGenerated": True,
    "note": ("AI-generated GATE-level practice. Twelve figure-based questions built on six "
             "verified diagrams - a sodium Grotrian diagram, a P/R rovibrational band, an "
             "X-ray tube spectrum, a keyhole contour with a branch cut, a Green function, "
             "and a least-squares fit with residuals. Not a past paper."),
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
io.open("/home/user/paperforge-bank-apex-fig18.js", "w", encoding="utf-8").write(js)
print("wrote paperforge-bank-apex-fig18.js  %d B" % len(js))
print("  type tally:", tally)
print("  lanes:", parts)
print("  figures:", BANK["figCount"])
