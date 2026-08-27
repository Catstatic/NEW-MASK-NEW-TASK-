#!/usr/bin/env python3
# APEX TEXT VII  (pf-apex-nf-7, stage N7) - 12 non-figure GATE/CSIR-level questions.
# Lane plan: statmech x2 and nuclear x2 (the two lanes at 5), plus one each into
# thermo, em, solid, relativity, atomic, classical, mathphys, electronics -> all lanes reach 7.
import json, io

Q = []

def add(**kw):
    kw['n'] = len(Q) + 1
    kw['marks'] = 2
    kw['diff'] = 'apex'
    kw['figSvg'] = ''
    kw['correctMarks'] = 2
    kw['wrongMarks'] = 0.66 if kw['type'] == 'MCQ' else 0
    Q.append(kw)

# ---------------- 01  statmech / sackur-tetrode  (MSQ, key [0,1,2]) ----------------
add(id="AN7-01", lane="statmech", sub="sackur-tetrode", type="MSQ",
    stem=r"The Sackur-Tetrode equation gives the absolute entropy of a monatomic ideal gas, "
         r"$S=Nk_B\left[\ln\!\left(\dfrac{V}{N}\left(\dfrac{4\pi mU}{3Nh^{2}}\right)^{3/2}\right)"
         r"+\dfrac{5}{2}\right]$. Which statement(s) is/are CORRECT?",
    opts=[r"The absolute entropy of a classical ideal gas can be fixed without any reference to Planck's "
          r"constant",
          r"Omitting the Gibbs factor $1/N!$ from the partition function makes the resulting entropy "
          r"non-extensive",
          r"Removing the partition between two equal volumes of the SAME gas at the same temperature and "
          r"pressure gives $\Delta S=0$",
          r"Removing the partition between two DIFFERENT ideal gases, each of $N$ particles in volume $V$ at "
          r"the same $T$ and $P$, gives $\Delta S=2Nk_B\ln2$"],
    ans=[1, 2, 3],
    sol=r"Without $1/N!$ the entropy acquires a term $Nk_B\ln V$ rather than $Nk_B\ln(V/N)$, so doubling the "
        r"system does not double $S$ - the Gibbs paradox, giving B. For identical gases the final state is "
        r"macroscopically indistinguishable from the initial one, so $\Delta S=0$, giving C. For DIFFERENT "
        r"gases each species genuinely expands from $V$ to $2V$, contributing $Nk_B\ln2$ apiece for a total of "
        r"$2Nk_B\ln2$, giving D - and the discontinuity between C and D as the two species are made more and "
        r"more alike is the paradox itself, resolved by indistinguishability being all-or-nothing. "
        r"A is the trap: $h$ sits inside the logarithm precisely because a classical phase-space volume has no "
        r"natural unit. Classical thermodynamics alone fixes entropy only up to an additive constant; the "
        r"cell size $h^{3}$ per degree of freedom is an irreducibly quantum input.",
    tags=["Sackur-Tetrode", "Gibbs paradox", "extensivity"])

# ---------------- 02  statmech / random-walk  (NAT) ----------------
add(id="AN7-02", lane="statmech", sub="random-walk", type="NAT",
    stem=r"A freely jointed polymer chain consists of $N=1.0\times10^{4}$ rigid segments, each of length "
         r"$a=0.15\,\mathrm{nm}$, with the direction of every segment independent of all the others. The "
         r"root-mean-square end-to-end distance of the chain, in nanometres, is",
    opts=[], ans="14.0 to 16.0",
    sol=r"The end-to-end vector is a sum of $N$ independent steps, "
        r"$\mathbf{R}=\sum_i\mathbf{a}_i$. Squaring, "
        r"$\langle R^{2}\rangle=\sum_i\langle a_i^{2}\rangle+\sum_{i\neq j}\langle\mathbf{a}_i\cdot\mathbf{a}_j\rangle$, "
        r"and the cross terms vanish because the directions are uncorrelated. Hence "
        r"$R_{\mathrm{rms}}=a\sqrt{N}=0.15\times100=15\,\mathrm{nm}$. "
        r"The trap is quoting the CONTOUR length $Na=1500\,\mathrm{nm}$, which is a hundred times larger: a "
        r"random coil is enormously more compact than the stretched chain, and that entropic preference for "
        r"the coiled state is the origin of rubber elasticity. The same $\sqrt{N}$ law governs diffusion, "
        r"where $\langle x^{2}\rangle=2Dt$ makes the distance grow only as $\sqrt{t}$.",
    tags=["random walk", "polymer coil", "root-N law"])

# ---------------- 03  nuclear / spin-parity  (MCQ, key D) ----------------
add(id="AN7-03", lane="nuclear", sub="spin-parity", type="MCQ",
    stem=r"The single-particle shell-model levels fill in the order "
         r"$1s_{1/2}\,(2),\,1p_{3/2}\,(6),\,1p_{1/2}\,(8),\,1d_{5/2}\,(14),\dots$ where the bracketed "
         r"number is the cumulative occupancy. The ground-state spin and parity $J^{\pi}$ of "
         r"$^{17}\mathrm{O}$ (that is, $Z=8$, $N=9$) is predicted to be",
    opts=[r"$\tfrac12^{+}$", r"$\tfrac52^{-}$", r"$\tfrac32^{-}$", r"$\tfrac52^{+}$"],
    ans=3,
    sol=r"With $Z=8$ the protons fill through $1p_{1/2}$ and form a closed, spin-zero core. Of the nine "
        r"neutrons, eight also close that core, leaving ONE unpaired neutron, which occupies the next level "
        r"$1d_{5/2}$. The whole ground-state angular momentum is therefore that of the single valence "
        r"nucleon, $J=\tfrac52$. Parity is fixed by its orbital angular momentum through $\pi=(-1)^{\ell}$, "
        r"and the letter $d$ means $\ell=2$, so $\pi=(-1)^{2}=+$. Hence $J^{\pi}=\tfrac52^{+}$, which is what "
        r"is measured. Option B is the trap for anyone who reads the subscript $\tfrac52$ correctly but "
        r"forgets that parity comes from $\ell$ rather than from $j$; option A wrongly assigns the valence "
        r"neutron to the filled $1p_{1/2}$ level.",
    tags=["shell model", "spin-parity assignment", "valence nucleon"])

# ---------------- 04  nuclear / radiocarbon  (NAT) ----------------
add(id="AN7-04", lane="nuclear", sub="radiocarbon", type="NAT",
    stem=r"A wooden artefact shows a $^{14}\mathrm{C}$ specific activity that is $30\%$ of the value found in "
         r"living wood. Taking the half-life of $^{14}\mathrm{C}$ as $5730\,\mathrm{y}$, the age of the "
         r"artefact, in years, is closest to",
    opts=[], ans="9800 to 10100",
    sol=r"Activity tracks the surviving nuclei, so $\dfrac{A}{A_0}=e^{-\lambda t}=0.30$ with "
        r"$\lambda=\dfrac{\ln2}{t_{1/2}}$. Inverting, "
        r"$t=\dfrac{t_{1/2}}{\ln2}\ln\!\left(\dfrac{1}{0.30}\right)"
        r"=\dfrac{5730}{0.6931}(1.2040)=5730\times1.737\approx9950\,\mathrm{y}$. "
        r"A useful sanity check: $30\%$ lies between $50\%$ (one half-life, $5730\,\mathrm{y}$) and $25\%$ "
        r"(two half-lives, $11460\,\mathrm{y}$), and closer to the latter - so any answer outside that "
        r"window is wrong. The classic error is treating the decay as linear and computing "
        r"$0.30\times5730$ or $0.70\times5730$; decay is exponential, and only the LOGARITHM of the activity "
        r"ratio is proportional to time.",
    tags=["radiocarbon dating", "exponential decay", "half-life"])

# ---------------- 05  thermo / gibbs-free-energy  (MCQ, key B) ----------------
add(id="AN7-05", lane="thermo", sub="gibbs-free-energy", type="MCQ",
    stem=r"A system exchanges heat and volume with a large reservoir. Which statement about the approach to "
         r"equilibrium is CORRECT?",
    opts=[r"The internal energy $U$ of the system is minimised at constant $T$ and $P$",
          r"The Gibbs function $G=U+PV-TS$ is minimised at constant $T$ and $P$, while the Helmholtz function "
          r"$F=U-TS$ is minimised at constant $T$ and $V$",
          r"The entropy of the SYSTEM alone is maximised at constant $T$ and $P$",
          r"The Gibbs function is minimised at constant $T$ and $V$"],
    ans=1,
    sol=r"The fundamental criterion is that the TOTAL entropy of system plus reservoir increases. Writing the "
        r"reservoir's entropy change as $-\left(\Delta U+P\Delta V\right)/T$ and adding the system's "
        r"$\Delta S$ gives $\Delta S_{\mathrm{tot}}=-\Delta G/T$ at fixed $T$ and $P$, so maximising total "
        r"entropy is exactly equivalent to MINIMISING $G$. Holding $T$ and $V$ instead removes the $P\Delta V$ "
        r"term and the same argument delivers $F$, which is why B pairs each potential with its own natural "
        r"variables and D mismatches them. Option C is the standard error of applying the entropy-maximum "
        r"principle to the system in isolation - correct only for a system at fixed energy and volume, not "
        r"one coupled to a bath. Option A has no general basis: at constant $T$ and $P$ a system will happily "
        r"raise its energy if the entropy gain pays for it, which is precisely what endothermic reactions and "
        r"melting do.",
    tags=["thermodynamic potentials", "Gibbs minimum", "natural variables"])

# ---------------- 06  em / boundary-conditions  (MSQ, key [0,1,2]) ----------------
add(id="AN7-06", lane="em", sub="boundary-conditions", type="MSQ",
    stem=r"Two linear media meet at an interface that may carry a free surface charge density $\sigma_f$ and "
         r"a free surface current density $\mathbf{K}_f$. Which statement(s) about the fields at the "
         r"interface is/are CORRECT?",
    opts=[r"The normal component of $\mathbf{B}$ is continuous",
          r"The tangential component of $\mathbf{H}$ is continuous under all circumstances",
          r"The tangential component of $\mathbf{E}$ is continuous",
          r"The normal component of $\mathbf{D}$ jumps by $\sigma_f$"],
    ans=[0, 2, 3],
    sol=r"Each condition comes from one Maxwell equation. $\nabla\cdot\mathbf{B}=0$ applied to a pillbox "
        r"gives $B_{1\perp}=B_{2\perp}$, so A holds - there are no magnetic monopoles to create a jump. "
        r"$\nabla\times\mathbf{E}=-\partial\mathbf{B}/\partial t$ applied to a shrinking loop gives "
        r"$E_{1\parallel}=E_{2\parallel}$, since the enclosed flux vanishes with the loop area, so C holds. "
        r"$\nabla\cdot\mathbf{D}=\rho_f$ gives $D_{1\perp}-D_{2\perp}=\sigma_f$, so D holds. "
        r"B is the trap: the Ampere-Maxwell law gives "
        r"$\mathbf{H}_{1\parallel}-\mathbf{H}_{2\parallel}=\mathbf{K}_f\times\hat{n}$, so the tangential "
        r"component of $\mathbf{H}$ is continuous only when there is NO free surface current. It is "
        r"discontinuous at the surface of a perfect conductor or an idealised current sheet - which is "
        r"exactly the case where the condition matters most.",
    tags=["boundary conditions", "Maxwell equations", "surface current"])

# ---------------- 07  solid / bloch-theorem  (MSQ, key [0,1,2]) ----------------
add(id="AN7-07", lane="solid", sub="bloch-theorem", type="MSQ",
    stem=r"Bloch's theorem concerns an electron in a perfectly periodic crystal potential "
         r"$V(\mathbf{r}+\mathbf{R})=V(\mathbf{r})$ for every lattice vector $\mathbf{R}$. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"The eigenstates take the form $\psi_{\mathbf{k}}(\mathbf{r})"
          r"=e^{i\mathbf{k}\cdot\mathbf{r}}u_{\mathbf{k}}(\mathbf{r})$ with $u_{\mathbf{k}}$ having the "
          r"periodicity of the lattice",
          r"$\hbar\mathbf{k}$ is the crystal momentum, and $\psi_{\mathbf{k}}$ is NOT an eigenstate of the "
          r"momentum operator $\hat{\mathbf{p}}$",
          r"The theorem holds only for a weak periodic potential, and fails in the tight-binding regime",
          r"States labelled $\mathbf{k}$ and $\mathbf{k}+\mathbf{G}$, with $\mathbf{G}$ a reciprocal lattice "
          r"vector, describe the same physical state"],
    ans=[0, 1, 3],
    sol=r"A is the statement of the theorem, following from the commutation of the Hamiltonian with lattice "
        r"translations. B is the essential caveat: acting with $\hat{\mathbf{p}}$ on "
        r"$e^{i\mathbf{k}\cdot\mathbf{r}}u_{\mathbf{k}}$ produces an extra term in $\nabla u_{\mathbf{k}}$, "
        r"so $\hbar\mathbf{k}$ is a quantum number labelling the translation eigenvalue rather than a true "
        r"mechanical momentum - which is why crystal momentum is conserved only modulo $\mathbf{G}$, the "
        r"origin of Umklapp processes. C follows because $e^{i\mathbf{G}\cdot\mathbf{R}}=1$, so all distinct "
        r"states can be folded into a single Brillouin zone. C is the trap: Bloch's theorem is EXACT for any "
        r"periodic potential of any strength - it is a symmetry result, not an approximation. Nearly-free "
        r"electron and tight binding are merely two limits in which the resulting band structure is easy to "
        r"compute.",
    tags=["Bloch theorem", "crystal momentum", "Brillouin zone"])

# ---------------- 08  relativity / twin-paradox  (MCQ, key C) ----------------
add(id="AN7-08", lane="relativity", sub="twin-paradox", type="MCQ",
    stem=r"One twin travels to a distant star at high speed and returns, while the other stays on Earth. "
         r"Which statement CORRECTLY resolves the apparent paradox?",
    opts=[r"The situation is perfectly symmetric, so on reunion the twins are the same age",
          r"The stay-at-home twin is younger, having remained in a single inertial frame throughout",
          r"The travelling twin is younger; the asymmetry is that she does not remain in one inertial frame, "
          r"having turned around, so the reciprocal time-dilation argument cannot be applied to her",
          r"The effect cannot be described without general relativity, since the traveller accelerates"],
    ans=2,
    sol=r"Time dilation is reciprocal only between two INERTIAL observers, and the traveller is not one - she "
        r"occupies two different inertial frames joined by a turnaround, so she may not simply reverse the "
        r"argument. The cleanest formulation avoids frames altogether: elapsed proper time is the invariant "
        r"length $\displaystyle\int\sqrt{1-v^{2}/c^{2}}\,dt$ of a worldline, and among all worldlines joining "
        r"two events the straight, unaccelerated one is a MAXIMUM. The stay-at-home twin's path is that "
        r"straight line, so she ages most, ruling out A and B. D overstates the case: special relativity "
        r"handles accelerated observers perfectly well, and general relativity is needed only when gravity "
        r"is present. The effect is routinely confirmed - by flown atomic clocks, and by the extended "
        r"laboratory lifetimes of circulating unstable particles.",
    tags=["twin paradox", "proper time", "inertial frames"])

# ---------------- 09  atomic / stark-effect  (MCQ, key A) ----------------
add(id="AN7-09", lane="atomic", sub="stark-effect", type="MCQ",
    stem=r"A hydrogen atom is placed in a weak uniform electric field. Which statement is CORRECT?",
    opts=[r"The $n=2$ manifold shows a LINEAR Stark shift, because the degenerate $2s$ and $2p$ states of "
          r"opposite parity are mixed by the field",
          r"Every atomic level shifts quadratically, since a stationary state can never possess a permanent "
          r"electric dipole moment",
          r"The ground state of hydrogen shows a linear Stark shift proportional to the applied field",
          r"There is no Stark effect in hydrogen, because the nucleus is a point charge"],
    ans=0,
    sol=r"A non-degenerate level has definite parity, so $\langle\mathbf{d}\rangle=0$ and the first-order "
        r"shift $-\langle\mathbf{d}\rangle\cdot\mathbf{E}$ vanishes, leaving a quadratic shift. That is "
        r"exactly the situation for the hydrogen GROUND state, which rules out C. But hydrogen's $n=2$ level "
        r"is four-fold degenerate and contains states of BOTH parities, $2s$ ($\ell=0$) and $2p$ "
        r"($\ell=1$). Degenerate perturbation theory then diagonalises the field within that manifold, "
        r"mixing $2s$ with $2p_0$ into combinations carrying a permanent dipole $\pm3ea_0$; the level splits "
        r"linearly into three, with the $m=\pm1$ states unshifted. So B is true only for non-degenerate "
        r"levels and fails here - the accidental $\ell$ degeneracy of the Coulomb potential is what makes "
        r"hydrogen special.",
    tags=["Stark effect", "degenerate perturbation theory", "parity"])

# ---------------- 10  classical / canonical-transformation  (MCQ, key C) ----------------
add(id="AN7-10", lane="classical", sub="canonical-transformation", type="MCQ",
    stem=r"A transformation $(q,p)\to(Q,P)$ for one degree of freedom is canonical if and only if the Poisson "
         r"bracket $\{Q,P\}_{q,p}=\dfrac{\partial Q}{\partial q}\dfrac{\partial P}{\partial p}"
         r"-\dfrac{\partial Q}{\partial p}\dfrac{\partial P}{\partial q}$ equals $1$. Which of the following "
         r"is canonical?",
    opts=[r"$Q=q^{2},\;P=2qp$", r"$Q=\sqrt{q},\;P=p\sqrt{q}$", r"$Q=q^{2},\;P=\dfrac{p}{2q}$",
          r"$Q=p^{2},\;P=q^{2}$"],
    ans=2,
    sol=r"Evaluate the bracket in each case. "
        r"For C, $\dfrac{\partial Q}{\partial q}=2q$ and $\dfrac{\partial P}{\partial p}=\dfrac{1}{2q}$, "
        r"while $\dfrac{\partial Q}{\partial p}=0$, so $\{Q,P\}=2q\cdot\dfrac{1}{2q}=1$: canonical. "
        r"For A the same derivatives give $2q\cdot 2q=4q^{2}\neq1$. "
        r"For B, $\dfrac{1}{2\sqrt q}\cdot\sqrt q=\tfrac12\neq1$ - a constant, so the transformation is only "
        r"canonical up to a scale factor, the commonest near-miss. "
        r"For D, $\{Q,P\}=0-2p\cdot2q=-4pq\neq1$. "
        r"The geometric content is that a canonical transformation preserves the symplectic form, hence "
        r"phase-space area - Liouville's theorem - which is why only C is an admissible change of variables "
        r"in Hamiltonian mechanics.",
    tags=["canonical transformation", "Poisson bracket", "Liouville"])

# ---------------- 11  mathphys / cayley-hamilton  (NAT) ----------------
add(id="AN7-11", lane="mathphys", sub="cayley-hamilton", type="NAT",
    stem=r"Let $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Using the Cayley-Hamilton theorem, the $(1,1)$ "
         r"element of $A^{3}$ is",
    opts=[], ans="13.5 to 14.5",
    sol=r"The characteristic polynomial is $\lambda^{2}-(\mathrm{tr}A)\lambda+\det A"
        r"=\lambda^{2}-4\lambda+3$, so Cayley-Hamilton gives $A^{2}=4A-3I$. Then "
        r"$A^{3}=A(4A-3I)=4A^{2}-3A=4(4A-3I)-3A=13A-12I$. "
        r"Hence $A^{3}=13\begin{pmatrix}2&1\\1&2\end{pmatrix}-12I"
        r"=\begin{pmatrix}14&13\\13&14\end{pmatrix}$, and the $(1,1)$ element is $14$. "
        r"Check independently with eigenvalues $3$ and $1$: the symmetric combination scales by $3^{3}=27$ "
        r"and the antisymmetric one by $1$, giving $\tfrac12(27+1)=14$ on the diagonal and "
        r"$\tfrac12(27-1)=13$ off it - the same matrix. The trap is cubing the entries individually, which "
        r"would give $8$; matrix powers are not elementwise.",
    tags=["Cayley-Hamilton", "matrix powers", "characteristic polynomial"])

# ---------------- 12  electronics / schmitt-trigger  (NAT) ----------------
add(id="AN7-12", lane="electronics", sub="schmitt-trigger", type="NAT",
    stem=r"In a NON-inverting Schmitt trigger the inverting input is grounded, the signal reaches the "
         r"non-inverting input through $R_1=10\,\mathrm{k}\Omega$, and feedback arrives there from the output "
         r"through $R_2=100\,\mathrm{k}\Omega$. The op-amp saturates at $\pm12\,\mathrm{V}$. The width of the "
         r"hysteresis window, in volts (one decimal place), is",
    opts=[], ans="2.3 to 2.5",
    sol=r"Superposition at the non-inverting node gives "
        r"$V_{+}=\dfrac{R_2V_{in}+R_1V_{out}}{R_1+R_2}$, and the comparator switches when $V_{+}$ crosses the "
        r"grounded reference, $V_{+}=0$. That condition is "
        r"$V_{in}=-\dfrac{R_1}{R_2}V_{out}$. With $V_{out}=+12\,\mathrm{V}$ the lower trip point is "
        r"$-1.2\,\mathrm{V}$; with $V_{out}=-12\,\mathrm{V}$ the upper trip point is $+1.2\,\mathrm{V}$. "
        r"The hysteresis width is the separation of the two, "
        r"$V_H=2\dfrac{R_1}{R_2}V_{sat}=2(0.1)(12)=2.4\,\mathrm{V}$. "
        r"Traps: quoting a single threshold, $1.2\,\mathrm{V}$, instead of the window; and inverting the "
        r"resistor ratio to get $R_2/R_1=10$ and an impossible $240\,\mathrm{V}$. The purpose of the window "
        r"is noise immunity - once the output has flipped, the input must travel the full "
        r"$2.4\,\mathrm{V}$ back before it can flip again, so a noisy slow-moving signal cannot cause "
        r"repeated false triggering near the threshold.",
    tags=["Schmitt trigger", "hysteresis", "positive feedback"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-7",
    "label": "APEX TEXT VII \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N7",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 7. Gibbs paradox and random walks, shell-model spin-parity and radiocarbon, "
            "thermodynamic potentials, field boundary conditions, Bloch's theorem, the twin paradox, the "
            "linear Stark effect, canonical transformations, Cayley-Hamilton and Schmitt hysteresis. "
            "AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-7\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf7.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
