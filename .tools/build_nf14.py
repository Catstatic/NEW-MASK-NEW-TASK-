#!/usr/bin/env python3
# APEX TEXT XIV  (pf-apex-nf-14, stage N14) - 12 non-figure GATE-level questions.
# Third exam-weighted bank. Deficits after nf13: quantum +16, em +11, mathphys +9,
# classical +8, solid +8, atomic +8, nuclear +7.
# Lane plan: quantum x4, em x3, mathphys x2, solid x1, atomic x1, nuclear x1.
# Key steering: series MCQ ledger B:42 C:39 A:30 D:24 -> use D,A,D,A,D (no B, no C).
# MSQ false options at B,A,B (series D:20 C:14 A:13 B:12).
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

# ---------------- 01  quantum / sudden-approximation  (NAT) ----------------
add(id="AN14-01", lane="quantum", sub="sudden-approximation", type="NAT",
    stem=r"A particle sits in the ground state of an infinite square well of width $L$. The right-hand "
         r"wall is SUDDENLY moved to $x=2L$, doubling the width. The probability that a subsequent energy "
         r"measurement finds the particle in the ground state of the NEW well is",
    opts=[], ans="0.34 to 0.38",
    sol=r"In the sudden approximation the wavefunction has no time to change, so the probability is the "
        r"squared overlap of the old state with the new eigenstate. With "
        r"$\psi_i=\sqrt{\tfrac{2}{L}}\sin\dfrac{\pi x}{L}$ on $[0,L]$ and "
        r"$\phi_1=\sqrt{\tfrac{1}{L}}\sin\dfrac{\pi x}{2L}$ on $[0,2L]$, the integral runs only over "
        r"$[0,L]$ because $\psi_i$ vanishes beyond: "
        r"$\langle\phi_1|\psi_i\rangle=\dfrac{\sqrt{2}}{L}\displaystyle\int_0^{L}"
        r"\sin\dfrac{\pi x}{L}\sin\dfrac{\pi x}{2L}\,dx=\dfrac{\sqrt{2}}{L}\cdot\dfrac{4L}{3\pi}"
        r"=\dfrac{4\sqrt{2}}{3\pi}$. "
        r"Squaring gives $P=\dfrac{32}{9\pi^{2}}=0.360$. "
        r"Traps: answering $0.5$ by guessing that a doubled well splits the probability evenly, or $1$ by "
        r"assuming the ground state maps to the ground state. Note the expansion also has weight in "
        r"$\phi_2$, which is in fact the LARGEST single component at $0.5$, since $\phi_2$ on $[0,2L]$ "
        r"matches the original half-sine exactly.",
    tags=["sudden approximation", "overlap integral", "infinite well"])

# ---------------- 02  quantum / adiabatic-theorem  (MCQ, key D) ----------------
add(id="AN14-02", lane="quantum", sub="adiabatic-theorem", type="MCQ",
    stem=r"A quantum system is prepared in the ground state of $\hat{H}(0)$, and the Hamiltonian is then "
         r"deformed VERY SLOWLY to $\hat{H}(T)$. According to the adiabatic theorem, the final state is",
    opts=[r"an equal superposition of all eigenstates of $\hat{H}(T)$, since slow driving distributes the "
          r"population",
          r"unchanged, since a slow perturbation transfers no energy at all",
          r"the ground state of $\hat{H}(0)$ still, because slow evolution cannot alter the state",
          r"the instantaneous ground state of $\hat{H}(T)$, up to phase, provided the gap to the first "
          r"excited state never closes"],
    ans=3,
    sol=r"The adiabatic theorem says a system stays in the instantaneous $n$th eigenstate if the "
        r"Hamiltonian changes slowly compared with $\hbar/\Delta E$, where $\Delta E$ is the gap to "
        r"neighbouring levels. The STATE therefore follows the deformation - it is the quantum NUMBER, not "
        r"the state vector, that is preserved. Option C confuses the two, and option B compounds the error: "
        r"the energy does change, because the eigenvalue itself moves, which is precisely how adiabatic "
        r"quantum computation and slow magnetic-field sweeps work. The gap condition in D is essential; at "
        r"a level crossing the theorem fails and transitions occur, which is the content of the "
        r"Landau-Zener formula. Option A describes the opposite, SUDDEN, limit - and even then the "
        r"distribution is set by overlap integrals, never equal.",
    tags=["adiabatic theorem", "energy gap", "Landau-Zener"])

# ---------------- 03  quantum / one-dim-bound-states  (MSQ, false at B) ----------------
add(id="AN14-03", lane="quantum", sub="one-dim-bound-states", type="MSQ",
    stem=r"Consider the bound states of a particle in an arbitrary one-dimensional potential $V(x)$. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"Bound-state energy levels in one dimension are always non-degenerate",
          r"If $V(x)$ is symmetric, $V(-x)=V(x)$, then the GROUND state may be either even or odd "
          r"depending on the depth of the well",
          r"The $n$th bound state, counting the ground state as $n=1$, has exactly $n-1$ nodes in the "
          r"classically allowed region",
          r"If $V(x)$ is symmetric, every non-degenerate bound state is an eigenstate of parity"],
    ans=[0, 2, 3],
    sol=r"A is the standard one-dimensional non-degeneracy theorem, proved from the Wronskian of two "
        r"supposed solutions with the same energy. C is the oscillation theorem, which orders the spectrum "
        r"by node count. D follows because $[\hat{H},\hat{P}]=0$ for symmetric $V$, so a non-degenerate "
        r"eigenstate must also be a parity eigenstate. "
        r"B is the trap. The ground state of a symmetric potential is ALWAYS even, without exception and "
        r"regardless of depth. An odd state must vanish at the origin, which forces at least one node, and "
        r"by the oscillation theorem a state with a node cannot be the lowest. This is why even the "
        r"shallowest symmetric well in one dimension binds at least one even state, while an odd state may "
        r"not exist at all.",
    tags=["non-degeneracy", "oscillation theorem", "parity"])

# ---------------- 04  quantum / partial-waves  (MCQ, key A) ----------------
add(id="AN14-04", lane="quantum", sub="partial-waves", type="MCQ",
    stem=r"A particle of wavenumber $k$ scatters from a short-range potential of range $R$. In the "
         r"low-energy limit $kR\ll1$, the scattering is",
    opts=[r"dominated by the $l=0$ partial wave, giving an isotropic cross-section "
          r"$\sigma\to4\pi a^{2}$ with $a$ the scattering length",
          r"dominated by large $l$, since many partial waves fit within the range $R$",
          r"strongly forward-peaked, because the de Broglie wavelength is much smaller than $R$",
          r"zero, because a slow particle cannot penetrate the centrifugal barrier"],
    ans=0,
    sol=r"Semiclassically a partial wave of angular momentum $l$ corresponds to an impact parameter "
        r"$b\approx l/k$, so only waves with $l\lesssim kR$ reach the potential at all. When $kR\ll1$ that "
        r"admits $l=0$ alone: higher waves are shut out by the centrifugal barrier "
        r"$l(l+1)\hbar^{2}/2mr^{2}$, and their phase shifts vanish as $\delta_l\sim(kR)^{2l+1}$. "
        r"A pure $s$-wave has no angular dependence, so the differential cross-section is isotropic and "
        r"$\sigma=\dfrac{4\pi}{k^{2}}\sin^{2}\delta_0\to4\pi a^{2}$ as $k\to0$. Options B and C both "
        r"describe the HIGH-energy limit, where $kR\gg1$ and forward diffraction dominates. Option D "
        r"over-applies the barrier argument: it suppresses $l\geq1$, but the $s$-wave feels no centrifugal "
        r"term whatsoever, and low-energy cross-sections are typically LARGE, not zero.",
    tags=["partial-wave expansion", "s-wave dominance", "scattering length"])

# ---------------- 05  em / charge-relaxation  (NAT) ----------------
add(id="AN14-05", lane="em", sub="charge-relaxation", type="NAT",
    stem=r"Excess free charge placed inside a conductor decays as $\rho(t)=\rho_0e^{-t/\tau}$ with "
         r"$\tau=\varepsilon/\sigma$. For copper, $\sigma=5.9\times10^{7}\,\mathrm{S\,m^{-1}}$ and "
         r"$\varepsilon\approx\varepsilon_0=8.85\times10^{-12}\,\mathrm{F\,m^{-1}}$. The relaxation time "
         r"$\tau$, in units of $10^{-19}\,\mathrm{s}$, is",
    opts=[], ans="1.40 to 1.60",
    sol=r"Combining the continuity equation with Ohm's law and Gauss's law gives "
        r"$\dfrac{\partial\rho}{\partial t}+\dfrac{\sigma}{\varepsilon}\rho=0$, hence the stated "
        r"exponential. Substituting, "
        r"$\tau=\dfrac{8.85\times10^{-12}}{5.9\times10^{7}}=1.50\times10^{-19}\,\mathrm{s}$, so the answer "
        r"is $1.50$ in the requested units. "
        r"This is an absurdly short time - shorter than any meaningful electromagnetic response, and in "
        r"fact shorter than the Drude collision time, so the Drude derivation is not really valid here. "
        r"What survives is the qualitative conclusion that free charge reaches the SURFACE essentially "
        r"instantaneously, which is exactly the assumption behind electrostatics of conductors. Traps: "
        r"inverting the ratio gives $6.7\times10^{18}$, and multiplying rather than dividing gives "
        r"$5.2\times10^{-4}$.",
    tags=["charge relaxation", "continuity equation", "conductor electrostatics"])

# ---------------- 06  em / retarded-potentials  (MSQ, false at A) ----------------
add(id="AN14-06", lane="em", sub="retarded-potentials", type="MSQ",
    stem=r"Concerning retarded potentials and the fields of a moving point charge, which statement(s) "
         r"is/are CORRECT?",
    opts=[r"The retarded FIELDS may be obtained simply by replacing $t$ with $t-r/c$ in the "
          r"corresponding electrostatic and magnetostatic field formulae",
          r"The Lienard-Wiechert potentials contain an extra factor "
          r"$\left(1-\hat{r}\cdot\boldsymbol{\beta}\right)^{-1}$ beyond naive retardation",
          r"In the Coulomb gauge the scalar potential responds instantaneously to charge motion, yet the "
          r"physical fields remain causal",
          r"The field of an accelerating charge contains a term falling as $1/r$, which is what carries "
          r"energy to infinity"],
    ans=[1, 2, 3],
    sol=r"B is the essential subtlety: the retarded integral picks up a Jacobian from the fact that the "
        r"source moves while the signal propagates, producing the beaming denominator "
        r"$(1-\hat{r}\cdot\boldsymbol{\beta})$ that concentrates synchrotron radiation into a forward "
        r"cone. C is the classic gauge paradox - the Coulomb-gauge scalar potential is genuinely "
        r"instantaneous, but the vector potential compensates exactly so that $\mathbf{E}$ and "
        r"$\mathbf{B}$ never outrun light. D is the radiation field, distinguished from the $1/r^{2}$ "
        r"velocity field precisely because only $1/r$ survives the $r^{2}$ of the surface integral. "
        r"A is the trap. Naive retardation works for the POTENTIALS, giving the Lienard-Wiechert forms, "
        r"but not for the fields: $\mathbf{E}$ and $\mathbf{B}$ involve derivatives of the potentials, and "
        r"differentiating the retarded time itself generates the acceleration-dependent radiation terms "
        r"that a simple substitution would miss entirely.",
    tags=["Lienard-Wiechert", "retardation", "radiation field"])

# ---------------- 07  em / dielectric-sphere  (MCQ, key D) ----------------
add(id="AN14-07", lane="em", sub="dielectric-sphere", type="MCQ",
    stem=r"A uniform dielectric sphere of relative permittivity $\varepsilon_r=4$ is placed in a "
         r"previously uniform electric field $E_0$. The field INSIDE the sphere is uniform and equal to",
    opts=[r"$E_0/4$, the applied field divided by the relative permittivity",
          r"$E_0$, unchanged, since the sphere carries no free charge",
          r"$3E_0/4$", r"$E_0/2$"],
    ans=3,
    sol=r"Solving Laplace's equation with the standard boundary conditions gives the classic result "
        r"$E_{\mathrm{in}}=\dfrac{3E_0}{\varepsilon_r+2}$, so with $\varepsilon_r=4$ the interior field is "
        r"$\dfrac{3E_0}{6}=\dfrac{E_0}{2}$. "
        r"The reduction comes from the depolarising field of the bound surface charge, which for a SPHERE "
        r"carries the geometrical factor $1/3$; that is why the answer is not simply "
        r"$E_0/\varepsilon_r$. Option A is the correct answer for a different geometry - an infinite slab "
        r"perpendicular to the field - and is the trap for anyone who memorises one boundary-value problem "
        r"and applies it everywhere. Option B ignores polarisation entirely. As a check, "
        r"$\varepsilon_r\to1$ gives $E_{\mathrm{in}}\to E_0$ as it must, and "
        r"$\varepsilon_r\to\infty$ gives zero, reproducing a conductor.",
    tags=["boundary-value problem", "depolarising factor", "polarised sphere"])

# ---------------- 08  mathphys / contour-double-pole  (NAT) ----------------
add(id="AN14-08", lane="mathphys", sub="contour-double-pole", type="NAT",
    stem=r"Evaluate $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{\left(x^{2}+1\right)^{2}}$ using the "
         r"residue theorem.",
    opts=[], ans="1.53 to 1.61",
    sol=r"Close the contour in the upper half plane, where the only singularity is a DOUBLE pole at "
        r"$z=i$. For a pole of order two the residue requires a derivative: "
        r"$\mathrm{Res}=\displaystyle\lim_{z\to i}\frac{d}{dz}\left[\frac{(z-i)^{2}}"
        r"{(z-i)^{2}(z+i)^{2}}\right]=\lim_{z\to i}\frac{d}{dz}(z+i)^{-2}"
        r"=\lim_{z\to i}\frac{-2}{(z+i)^{3}}$. "
        r"With $(2i)^{3}=-8i$ this is $\dfrac{-2}{-8i}=\dfrac{1}{4i}$, and the integral equals "
        r"$2\pi i\times\dfrac{1}{4i}=\dfrac{\pi}{2}=1.571$. "
        r"Traps: treating the pole as simple gives $\pi=3.14$; forgetting that the contour encloses only "
        r"ONE of the two poles gives $0$; and omitting the factor $2\pi i$ leaves $0.25$. A quick sanity "
        r"check is that this integrand is strictly smaller than $1/(x^{2}+1)$, whose integral is $\pi$, so "
        r"any answer at or above $\pi$ must be wrong.",
    tags=["residue theorem", "higher-order pole", "contour integration"])

# ---------------- 09  mathphys / frobenius-method  (MCQ, key A) ----------------
add(id="AN14-09", lane="mathphys", sub="frobenius-method", type="MCQ",
    stem=r"For the equation $x^{2}y''+xy'-y=0$, a Frobenius solution $y=\sum_k a_kx^{k+r}$ is sought about "
         r"$x=0$. The indicial equation and its roots are",
    opts=[r"$r^{2}-1=0$, giving $r=\pm1$", r"$r^{2}+1=0$, giving $r=\pm i$",
          r"$r(r-1)=0$, giving $r=0,1$", r"$r^{2}-r-1=0$, giving $r=\dfrac{1\pm\sqrt{5}}{2}$"],
    ans=0,
    sol=r"Substituting the lowest-order term $a_0x^{r}$ and collecting the coefficient of $x^{r}$: the "
        r"first term contributes $r(r-1)a_0$, the second $ra_0$, and the third $-a_0$. Setting the sum to "
        r"zero gives $r(r-1)+r-1=r^{2}-1=0$, so $r=+1$ and $r=-1$. "
        r"This is a Cauchy-Euler equation, and indeed $y=x$ and $y=1/x$ are exact solutions, which is a "
        r"quick way to confirm the roots. Note the roots differ by the INTEGER $2$, the awkward case in "
        r"which the smaller root may fail to generate an independent series and a logarithmic term can be "
        r"required - though here it happens not to be. Option C forgets the $xy'$ and $-y$ contributions "
        r"entirely, keeping only $r(r-1)$ from the leading term, which is the most common slip.",
    tags=["Frobenius method", "indicial equation", "Cauchy-Euler"])

# ---------------- 10  solid / density-of-states-dimensionality  (MSQ, false at B) ----------------
add(id="AN14-10", lane="solid", sub="dos-dimensionality", type="MSQ",
    stem=r"For free electrons with the parabolic dispersion $E=\hbar^{2}k^{2}/2m$, which statement(s) about "
         r"the density of states $g(E)$ is/are CORRECT?",
    opts=[r"In three dimensions $g(E)\propto\sqrt{E}$",
          r"In two dimensions $g(E)\propto E$, rising linearly from the band edge",
          r"In one dimension $g(E)\propto E^{-1/2}$, which DIVERGES at the band edge",
          r"The dimensionality enters through the $k$-space volume element, giving "
          r"$g(E)\propto E^{(d-2)/2}$ in $d$ dimensions"],
    ans=[0, 2, 3],
    sol=r"Counting states in $k$-space, the shell volume in $d$ dimensions goes as $k^{d-1}dk$, and with "
        r"$k\propto\sqrt{E}$ and $dk\propto E^{-1/2}dE$ one gets the general result "
        r"$g(E)\propto E^{(d-2)/2}$, which is D. Setting $d=3$ gives $\sqrt{E}$, giving A, and $d=1$ gives "
        r"$E^{-1/2}$ with its van Hove divergence at the band edge, giving C. "
        r"B is the trap. Putting $d=2$ into the same formula gives $E^{0}$ - the two-dimensional density of "
        r"states is CONSTANT, independent of energy. This flatness is not a curiosity: it is why the "
        r"quantum Hall effect has such clean plateaux, and why a two-dimensional electron gas has a "
        r"Fermi energy strictly proportional to areal density. Guessing a linear rise mistakes the "
        r"$k$-space circumference for the answer, forgetting the $dk/dE$ factor.",
    tags=["density of states", "dimensionality", "van Hove singularity"])

# ---------------- 11  atomic / exchange-splitting  (MCQ, key D) ----------------
add(id="AN14-11", lane="atomic", sub="exchange-splitting", type="MCQ",
    stem=r"In helium, the $1s2s$ configuration gives rise to a spin singlet (parahelium) and a spin "
         r"triplet (orthohelium). The observed ordering and its cause are",
    opts=[r"the singlet lies lower, because paired spins have lower magnetic energy",
          r"the triplet is forbidden by the Pauli principle and does not occur",
          r"the two are degenerate, since the Coulomb interaction does not involve spin",
          r"the triplet lies lower, because its ANTISYMMETRIC spatial wavefunction keeps the electrons "
          r"apart and reduces their Coulomb repulsion"],
    ans=3,
    sol=r"The Hamiltonian contains no spin term, so option C's premise is right but its conclusion is "
        r"wrong: the total wavefunction must be antisymmetric, which CORRELATES spin with spatial "
        r"symmetry. A symmetric triplet spin state forces an antisymmetric spatial state, which vanishes "
        r"when $\mathbf{r}_1=\mathbf{r}_2$ and so keeps the electrons apart, lowering the electrostatic "
        r"repulsion by the exchange integral $K$. The triplet therefore lies BELOW the singlet by "
        r"$2K$ - typically around $0.8\,\mathrm{eV}$ in helium, which is enormous compared with any "
        r"magnetic effect, disposing of option A. The same mechanism is Hund's first rule and, in solids, "
        r"the origin of ferromagnetism. Option B misapplies the Pauli principle: it forbids only the "
        r"triplet of the $1s^{2}$ GROUND configuration, where both electrons share identical spatial "
        r"quantum numbers, not the excited $1s2s$.",
    tags=["exchange interaction", "ortho versus para helium", "Hund's first rule"])

# ---------------- 12  nuclear / alpha-recoil  (NAT) ----------------
add(id="AN14-12", lane="nuclear", sub="alpha-recoil", type="NAT",
    stem=r"The alpha decay ${}^{226}\mathrm{Ra}\to{}^{222}\mathrm{Rn}+\alpha$ has a $Q$-value of "
         r"$4.87\,\mathrm{MeV}$. Treating the parent as being at rest and using mass numbers for the "
         r"masses, the kinetic energy of the emitted alpha particle, in MeV, is",
    opts=[], ans="4.74 to 4.82",
    sol=r"Momentum conservation makes the two fragments recoil back-to-back with equal momenta, so the "
        r"kinetic energy divides inversely as the masses and the alpha takes the fraction "
        r"$\dfrac{A_D}{A_D+4}$ of $Q$: "
        r"$E_\alpha=4.87\times\dfrac{222}{226}=4.784\,\mathrm{MeV}$. "
        r"The daughter carries the remaining $4.87\times\dfrac{4}{226}=0.086\,\mathrm{MeV}$ - small, but "
        r"far above any chemical bond energy, which is why alpha decay shatters the host lattice and "
        r"causes radiation damage in minerals. "
        r"Traps: quoting the full $4.87$ as though the heavy daughter absorbed no recoil, which is the "
        r"error the question is built to catch; and inverting the mass ratio to give "
        r"$4.87\times\dfrac{4}{226}=0.086$, the DAUGHTER's energy rather than the alpha's.",
    tags=["alpha decay", "recoil energy", "momentum conservation"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-14",
    "label": "APEX TEXT XIV \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N14",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Third exam-weighted text set: quantum x4, EM x3, mathematical physics x2, plus one each of "
            "solid state, atomic and nuclear. Sudden approximation overlap, the adiabatic theorem and its "
            "gap condition, one-dimensional node and parity theorems, s-wave dominance, charge relaxation "
            "in copper, Lienard-Wiechert subtleties, the dielectric sphere, a double-pole contour "
            "integral, the Frobenius indicial equation, density of states by dimensionality, helium "
            "exchange splitting and alpha-decay recoil. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-14\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf14.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
