#!/usr/bin/env python3
# APEX TEXT XV  (pf-apex-nf-15, stage N15) - 12 non-figure GATE-level questions.
# Fourth exam-weighted bank. Deficits after nf14: quantum +12, em +8, classical +8,
# mathphys +7, solid +7, atomic +7, nuclear +6.
# Lane plan: quantum x3, em x2, classical x2, solid x2, atomic x2, nuclear x1.
# Key steering: series MCQ ledger B:42 C:39 A:32 D:27 -> use D,A,D,D,A (no B, no C).
# MSQ false options at A,B,C (series D:20, A/B/C all 14 - avoid D entirely).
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

# ---------------- 01  quantum / berry-phase  (MCQ, key D) ----------------
add(id="AN15-01", lane="quantum", sub="berry-phase", type="MCQ",
    stem=r"A quantum system is carried adiabatically around a CLOSED loop in parameter space, returning "
         r"to its starting Hamiltonian. Beyond the usual dynamical phase "
         r"$-\tfrac{1}{\hbar}\int E\,dt$, the state acquires a Berry phase. This geometric phase",
    opts=[r"can always be removed by a suitable choice of the phase of the basis states, and so has no "
          r"physical content",
          r"is simply the dynamical phase re-expressed in different variables",
          r"vanishes for any closed loop, since the Hamiltonian returns to its initial form",
          r"depends only on the GEOMETRY of the circuit traced in parameter space, not on how quickly it "
          r"is traversed"],
    ans=3,
    sol=r"The Berry phase is $\gamma=i\oint\langle n|\nabla_{\mathbf{R}}n\rangle\cdot d\mathbf{R}$, an "
        r"integral over the PATH in parameter space with no reference to the elapsed time. That is exactly "
        r"what distinguishes it from the dynamical phase, which does depend on duration - so B is wrong, "
        r"and C mistakes the Hamiltonian returning to itself for the STATE returning to itself. "
        r"Option A is the subtle one and was the reason the effect went unnoticed for decades: the "
        r"integrand is indeed gauge dependent, and for an OPEN path the phase can be redefined away. But "
        r"around a closed loop the total is gauge invariant modulo $2\pi$ and genuinely observable - as an "
        r"interference fringe shift, in the Aharonov-Bohm effect, or as the $\pi$ phase a spin-$\tfrac12$ "
        r"picks up under a $2\pi$ rotation. For a spin in a slowly rotating field the phase equals minus "
        r"half the SOLID ANGLE subtended at the origin, a purely geometric quantity.",
    tags=["Berry phase", "adiabatic transport", "gauge invariance"])

# ---------------- 02  quantum / path-integral  (MSQ, false at A) ----------------
add(id="AN15-02", lane="quantum", sub="path-integral", type="MSQ",
    stem=r"In Feynman's path-integral formulation the propagator is written as a sum over histories. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"Only paths satisfying the classical equations of motion contribute to the sum",
          r"Every path contributes a factor $e^{iS/\hbar}$, all with the SAME magnitude and differing only "
          r"in phase",
          r"The classical limit emerges by stationary phase: as $\hbar\to0$ the dominant contribution "
          r"comes from paths near the extremum of $S$",
          r"The propagator is equivalent to the matrix element "
          r"$\langle x_f|e^{-i\hat{H}T/\hbar}|x_i\rangle$ of the evolution operator"],
    ans=[1, 2, 3],
    sol=r"B states the defining rule - amplitudes of unit modulus, so no path is preferred by weight, only "
        r"by interference. C is how classical mechanics is recovered: away from the extremum, $S$ varies "
        r"rapidly on the scale of $\hbar$ and neighbouring paths cancel in pairs, while near the "
        r"stationary point they add coherently, which is why the principle of least action holds at all. "
        r"D is the equivalence to the Schrodinger picture. "
        r"A is the trap, and it inverts the entire idea. ALL paths contribute, including wildly "
        r"non-differentiable ones that zig-zag faster than light; the classical trajectory is "
        r"distinguished only by the fact that its neighbours interfere constructively. If the sum were "
        r"restricted to classical paths there would be no interference, no tunnelling and no quantum "
        r"mechanics left in the formulation.",
    tags=["path integral", "stationary phase", "classical limit"])

# ---------------- 03  quantum / momentum-space-wavefunction  (NAT) ----------------
add(id="AN15-03", lane="quantum", sub="momentum-space-wavefunction", type="NAT",
    stem=r"The single bound state of the attractive delta-function potential has the position-space "
         r"wavefunction $\psi(x)=\sqrt{\kappa}\,e^{-\kappa|x|}$. If the momentum of the particle is "
         r"measured, the probability that the result satisfies $|p|<\hbar\kappa$ is (three decimal places)",
    opts=[], ans="0.800 to 0.835",
    sol=r"Fourier transforming the two-sided exponential gives a Lorentzian amplitude, "
        r"$\phi(p)\propto\dfrac{1}{p^{2}+\hbar^{2}\kappa^{2}}$, so the momentum density is "
        r"$|\phi(p)|^{2}\propto\dfrac{1}{\left(p^{2}+a^{2}\right)^{2}}$ with $a=\hbar\kappa$. "
        r"Using $\displaystyle\int\frac{dp}{(p^{2}+a^{2})^{2}}"
        r"=\frac{p}{2a^{2}(p^{2}+a^{2})}+\frac{1}{2a^{3}}\arctan\frac{p}{a}$, the total over all $p$ is "
        r"$\dfrac{\pi}{2a^{3}}$, while the portion with $|p|<a$ is "
        r"$\dfrac{1}{2a^{3}}+\dfrac{\pi}{4a^{3}}$. The ratio simplifies beautifully to "
        r"$P=\dfrac{2+\pi}{2\pi}=\dfrac{1}{2}+\dfrac{1}{\pi}=0.818$. "
        r"The wide momentum tail is the price of the cusp at the origin: a kink in $\psi$ means slowly "
        r"decaying Fourier components. Traps: answering $0.5$ by assuming the median sits at $\hbar\kappa$, "
        r"or $0.683$ by importing the Gaussian one-sigma figure, which does not apply to a Lorentzian.",
    tags=["Fourier transform", "momentum distribution", "delta-function well"])

# ---------------- 04  em / electrostatic-shielding  (MSQ, false at B) ----------------
add(id="AN15-04", lane="em", sub="electrostatic-shielding", type="MSQ",
    stem=r"A point charge $+q$ sits inside a cavity within a NEUTRAL, isolated conductor. Which "
         r"statement(s) is/are CORRECT?",
    opts=[r"A charge $-q$ is induced on the cavity wall and $+q$ appears on the outer surface",
          r"The conductor shields the exterior from the interior charge, so no field exists outside",
          r"The field within the conducting material itself is zero in electrostatic equilibrium, however "
          r"the interior charge is placed",
          r"If the outer surface is spherical, the charge on it is distributed UNIFORMLY regardless of "
          r"where the charge sits within the cavity"],
    ans=[0, 2, 3],
    sol=r"A follows from a Gaussian surface drawn inside the metal, where $\mathbf{E}=0$ forces the "
        r"enclosed charge to vanish; charge conservation on a neutral conductor then puts $+q$ outside. C "
        r"is the definition of equilibrium - any residual field would drive currents. D is the elegant "
        r"consequence: the cavity's details are screened by the induced wall charge, so the outer surface "
        r"knows only the TOTAL enclosed charge and arranges itself symmetrically. "
        r"B is the trap, and it gets the direction of shielding backwards. A conductor shields its "
        r"INTERIOR from outside fields, but an isolated one does not hide an interior charge: the $+q$ on "
        r"the outer surface produces a perfectly ordinary external field, indistinguishable from a point "
        r"charge at the centre. Only GROUNDING the conductor removes it, by letting that $+q$ flow away.",
    tags=["electrostatic shielding", "induced charge", "Faraday cage"])

# ---------------- 05  em / toroid-inductance  (NAT) ----------------
add(id="AN15-05", lane="em", sub="toroid-inductance", type="NAT",
    stem=r"A toroid of rectangular cross-section has $N=500$ turns, inner radius $a=4.0\,\mathrm{cm}$, "
         r"outer radius $b=6.0\,\mathrm{cm}$ and height $h=2.0\,\mathrm{cm}$. Its self-inductance "
         r"$L=\dfrac{\mu_0N^{2}h}{2\pi}\ln\dfrac{b}{a}$, in millihenry, is",
    opts=[], ans="0.39 to 0.42",
    sol=r"The field inside a toroid is $B=\dfrac{\mu_0NI}{2\pi r}$, which is NOT uniform across the "
        r"cross-section, so the flux must be integrated over $r$ - that integration is what produces the "
        r"logarithm. Evaluating the prefactor, "
        r"$\dfrac{\mu_0N^{2}h}{2\pi}=\dfrac{(4\pi\times10^{-7})(500)^{2}(0.020)}{2\pi}"
        r"=2\times10^{-7}\times250000\times0.020=1.00\times10^{-3}$. "
        r"With $\ln\dfrac{6}{4}=\ln1.5=0.4055$, the inductance is "
        r"$L=4.05\times10^{-4}\,\mathrm{H}=0.41\,\mathrm{mH}$. "
        r"Traps: replacing the logarithm by the naive uniform-field estimate $(b-a)/a=0.5$ gives "
        r"$0.50\,\mathrm{mH}$; and using $N$ rather than $N^{2}$ - forgetting that the flux is linked $N$ "
        r"times AND generated by $N$ turns - is off by a factor of $500$.",
    tags=["toroid", "self-inductance", "flux linkage"])

# ---------------- 06  classical / hamilton-jacobi  (MCQ, key A) ----------------
add(id="AN15-06", lane="classical", sub="hamilton-jacobi", type="MCQ",
    stem=r"Hamilton's principal function $S(q,\alpha,t)$ satisfies the Hamilton-Jacobi equation. The "
         r"correct statement of that equation and of what it accomplishes is",
    opts=[r"$\dfrac{\partial S}{\partial t}+H\!\left(q,\dfrac{\partial S}{\partial q},t\right)=0$; it "
          r"generates a canonical transformation to variables that are all CONSTANTS of the motion",
          r"$\dfrac{\partial S}{\partial t}=L$; it converts the Lagrangian into the Hamiltonian by a "
          r"Legendre transformation",
          r"$\dfrac{\partial^{2}S}{\partial t^{2}}+H=0$; it is a second-order wave equation whose "
          r"characteristics are the classical trajectories",
          r"$\dfrac{\partial S}{\partial q}=-H$; it expresses conservation of energy along each "
          r"trajectory"],
    ans=0,
    sol=r"One seeks a canonical transformation whose new Hamiltonian $K$ vanishes identically. Then every "
        r"new coordinate and momentum is constant, and the dynamics is solved. Demanding "
        r"$K=H+\partial S/\partial t=0$ with $p=\partial S/\partial q$ gives precisely the equation in A, "
        r"a FIRST-order nonlinear partial differential equation in the $q$'s and $t$. Option C wrongly "
        r"promotes it to second order. Option B confuses $S$ with the action integral of the Lagrangian - "
        r"related, since $dS/dt=L$ along the actual path, but that is a total derivative and not the "
        r"Hamilton-Jacobi equation. Option D is dimensionally inconsistent, since $\partial S/\partial q$ "
        r"is a momentum. The formulation is worth knowing because substituting "
        r"$\psi\sim e^{iS/\hbar}$ into the Schrodinger equation returns the Hamilton-Jacobi equation to "
        r"leading order in $\hbar$ - the bridge to the WKB approximation.",
    tags=["Hamilton-Jacobi equation", "canonical transformation", "WKB connection"])

# ---------------- 07  classical / reduced-mass  (NAT) ----------------
add(id="AN15-07", lane="classical", sub="reduced-mass", type="NAT",
    stem=r"In muonic hydrogen a muon of mass $207\,m_e$ replaces the electron, orbiting a proton of mass "
         r"$1836\,m_e$. Using the reduced mass and scaling the ordinary hydrogen ground-state energy of "
         r"$13.6\,\mathrm{eV}$, the binding energy of muonic hydrogen, in keV, is",
    opts=[], ans="2.45 to 2.60",
    sol=r"The two-body problem reduces to a single particle of mass "
        r"$\mu=\dfrac{m_1m_2}{m_1+m_2}=\dfrac{(207)(1836)}{207+1836}m_e"
        r"=\dfrac{380052}{2043}m_e=186.0\,m_e$. "
        r"Since the Rydberg energy is directly proportional to the reduced mass, "
        r"$E=13.6\times186.0=2530\,\mathrm{eV}=2.53\,\mathrm{keV}$. "
        r"The nuclear recoil correction matters far more here than in ordinary hydrogen: for the electron "
        r"$\mu$ differs from $m_e$ by only $0.05\%$, whereas the muon is heavy enough that $\mu$ is fully "
        r"$10\%$ below $207\,m_e$. The trap is exactly that - using $207\,m_e$ directly gives "
        r"$2.82\,\mathrm{keV}$, an error far larger than the experimental precision. The orbit also "
        r"shrinks by the same factor $186$, which is why muonic atoms probe the proton's charge radius.",
    tags=["reduced mass", "muonic atom", "Rydberg scaling"])

# ---------------- 08  solid / structure-factor  (MSQ, false at C) ----------------
add(id="AN15-08", lane="solid", sub="structure-factor", type="MSQ",
    stem=r"X-ray diffraction from a crystal with a basis shows systematic absences governed by the "
         r"geometrical structure factor $F_{hkl}$. Which statement(s) is/are CORRECT?",
    opts=[r"For a body-centred cubic lattice, reflections with $h+k+l$ ODD are absent",
          r"$F_{hkl}$ is the Fourier transform of the electron density of the BASIS, evaluated at the "
          r"reciprocal lattice vector",
          r"For a face-centred cubic lattice, reflections are absent whenever $h+k+l$ is odd",
          r"The measured intensity is proportional to $|F_{hkl}|^{2}$, so the phase of $F_{hkl}$ is not "
          r"directly observable"],
    ans=[0, 1, 3],
    sol=r"For bcc the basis is at $(0,0,0)$ and $\left(\tfrac12,\tfrac12,\tfrac12\right)$, giving "
        r"$F=f\left[1+e^{i\pi(h+k+l)}\right]$, which vanishes when $h+k+l$ is odd - so A holds, and the "
        r"first bcc line is $(110)$. B is the definition, and D is the phase problem that makes "
        r"crystallography hard. "
        r"C is the trap: it applies the bcc rule to fcc. The fcc basis has four atoms, and "
        r"$F=f\left[1+e^{i\pi(h+k)}+e^{i\pi(k+l)}+e^{i\pi(h+l)}\right]$, which is $4f$ when $h,k,l$ are "
        r"ALL EVEN or ALL ODD and zero otherwise. The condition is on MIXED parity, not on the sum: "
        r"$(111)$ has $h+k+l=3$, odd, yet is the strongest fcc reflection - the immediate counterexample.",
    tags=["structure factor", "systematic absences", "bcc versus fcc"])

# ---------------- 09  solid / reciprocal-lattice  (MCQ, key D) ----------------
add(id="AN15-09", lane="solid", sub="reciprocal-lattice", type="MCQ",
    stem=r"The reciprocal lattice of a face-centred cubic direct lattice with conventional cube edge $a$ "
         r"is",
    opts=[r"also face-centred cubic, with conventional cube edge $2\pi/a$",
          r"simple cubic, with cube edge $2\pi/a$",
          r"hexagonal close packed",
          r"body-centred cubic, with conventional cube edge $4\pi/a$"],
    ans=3,
    sol=r"Applying $\mathbf{b}_1=2\pi\dfrac{\mathbf{a}_2\times\mathbf{a}_3}"
        r"{\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3)}$ to the fcc primitive vectors returns the "
        r"primitive vectors of a BODY-CENTRED cubic lattice whose conventional cube has edge "
        r"$4\pi/a$. The pairing is reciprocal in both senses: the reciprocal of bcc is fcc, and applying "
        r"the construction twice returns the original lattice. This is why the fcc Brillouin zone - the "
        r"truncated octahedron, the Wigner-Seitz cell of a bcc lattice - carries the familiar labels "
        r"$\Gamma$, $X$, $L$ and $W$ used in every band structure of silicon, copper or aluminium. "
        r"Option A is the common wrong guess by false symmetry; only the SIMPLE cubic lattice is its own "
        r"reciprocal, which is what option B half-remembers.",
    tags=["reciprocal lattice", "Brillouin zone", "fcc-bcc duality"])

# ---------------- 10  atomic / lamb-shift  (MCQ, key D) ----------------
add(id="AN15-10", lane="atomic", sub="lamb-shift", type="MCQ",
    stem=r"In hydrogen the $2S_{1/2}$ and $2P_{1/2}$ levels are exactly degenerate according to the Dirac "
         r"equation, yet they are observed to be split by about $1057\,\mathrm{MHz}$. This Lamb shift "
         r"arises from",
    opts=[r"the magnetic interaction between the electron and the proton spin",
          r"the spin-orbit coupling, which was omitted from the Dirac treatment",
          r"the relativistic correction to the electron's kinetic energy",
          r"quantum-electrodynamic radiative corrections - vacuum fluctuations smearing the electron's "
          r"position, together with vacuum polarisation"],
    ans=3,
    sol=r"Fine structure - the relativistic kinetic correction, spin-orbit coupling and the Darwin term - "
        r"is already contained in the Dirac equation, and it is precisely their combination that leaves "
        r"$2S_{1/2}$ and $2P_{1/2}$ degenerate, depending on $j$ but not on $l$. Options B and C are "
        r"therefore already accounted for and cannot explain the splitting. Option A describes HYPERFINE "
        r"structure, which is smaller still and splits each level rather than separating these two. "
        r"The resolution is field-theoretic: the electron interacts with its own radiation field, and "
        r"zero-point fluctuations jitter its position over a region small compared with the Bohr radius. "
        r"That smearing weakens the Coulomb attraction only where the potential is sharply curved - at the "
        r"origin - so it raises the $S$ state, which alone has non-zero density there. Measured by Lamb "
        r"and Retherford in 1947, it forced the development of renormalised QED.",
    tags=["Lamb shift", "QED radiative correction", "Dirac degeneracy"])

# ---------------- 11  atomic / vibrational-spectra  (NAT) ----------------
add(id="AN15-11", lane="atomic", sub="vibrational-spectra", type="NAT",
    stem=r"The fundamental vibrational band of ${}^{1}\mathrm{H}{}^{35}\mathrm{Cl}$ lies at "
         r"$2886\,\mathrm{cm^{-1}}$. Treating the molecule as a harmonic oscillator with "
         r"$1\,\mathrm{u}=1.6605\times10^{-27}\,\mathrm{kg}$ and "
         r"$c=2.998\times10^{10}\,\mathrm{cm\,s^{-1}}$, the force constant, in "
         r"$\mathrm{N\,m^{-1}}$, is",
    opts=[], ans="470 to 485",
    sol=r"The reduced mass dominates the calculation: "
        r"$\mu=\dfrac{(1)(35)}{36}=0.9722\,\mathrm{u}=1.614\times10^{-27}\,\mathrm{kg}$ - close to the "
        r"hydrogen mass, because the chlorine barely moves. The wavenumber converts to an angular "
        r"frequency by $\omega=2\pi c\tilde{\nu}=2\pi(2.998\times10^{10})(2886)"
        r"=5.436\times10^{14}\,\mathrm{rad\,s^{-1}}$. Then "
        r"$k=\mu\omega^{2}=(1.614\times10^{-27})(5.436\times10^{14})^{2}=477\,\mathrm{N\,m^{-1}}$. "
        r"Traps: omitting the $2\pi$ in $\omega=2\pi c\tilde{\nu}$ divides $k$ by $4\pi^{2}$, giving "
        r"about $12$; and using the hydrogen mass alone instead of $\mu$ overestimates $k$ by roughly "
        r"$3\%$, which is small here but becomes serious for a molecule such as CO where both atoms are "
        r"comparable.",
    tags=["force constant", "reduced mass", "wavenumber conversion"])

# ---------------- 12  nuclear / electron-capture  (MCQ, key A) ----------------
add(id="AN15-12", lane="nuclear", sub="electron-capture", type="MCQ",
    stem=r"A proton-rich nucleus may decay either by positron emission or by orbital electron capture. "
         r"The essential distinction is that",
    opts=[r"positron emission requires a nuclear mass difference of at least "
          r"$2m_ec^{2}=1.022\,\mathrm{MeV}$, whereas electron capture has no such threshold, so a window "
          r"exists in which ONLY capture can occur",
          r"electron capture emits a positron as well, and so is always the more energetic channel",
          r"electron capture increases the atomic number by one, while positron emission decreases it",
          r"electron capture is forbidden for nuclei with an odd number of protons"],
    ans=0,
    sol=r"Both channels convert a proton into a neutron, so BOTH decrease $Z$ by one at fixed $A$ - which "
        r"disposes of C. Writing the energetics in terms of ATOMIC masses, capture requires only "
        r"$M(Z)>M(Z-1)$, whereas positron emission requires "
        r"$M(Z)>M(Z-1)+2m_ec^{2}$: the extra $1.022\,\mathrm{MeV}$ pays for creating the positron and for "
        r"the electron the daughter atom must shed. When the mass difference falls in between, electron "
        r"capture proceeds alone - as in ${}^{7}\mathrm{Be}$, which captures with a half-life of "
        r"$53$ days and cannot emit a positron at all. Option B is simply wrong about the products: "
        r"capture emits a neutrino and characteristic X-rays as the vacancy refills, no positron. Option D "
        r"invents a selection rule. Capture also depends on electron density at the nucleus, so its rate "
        r"can be shifted slightly by the chemical environment - almost unique among nuclear processes.",
    tags=["electron capture", "positron emission", "1.022 MeV threshold"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-15",
    "label": "APEX TEXT XV \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N15",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Fourth exam-weighted text set: quantum x3, EM x2, classical x2, solid state x2, atomic x2 "
            "and nuclear x1. Berry phase geometry, the path integral over all histories, the Lorentzian "
            "momentum tail of a cusped state, shielding that only works one way, toroid flux linkage, "
            "Hamilton-Jacobi as the bridge to WKB, muonic reduced mass, bcc versus fcc absences, the "
            "fcc-bcc reciprocal duality, the Lamb shift as QED, the HCl force constant and the "
            "1.022 MeV capture window. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-15\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf15.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
