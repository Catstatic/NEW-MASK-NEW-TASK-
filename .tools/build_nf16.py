#!/usr/bin/env python3
# APEX TEXT XVI  (pf-apex-nf-16, stage N16) - 12 non-figure GATE-level questions.
# Fifth exam-weighted bank. Deficits after nf15: quantum +9, mathphys +7, em +6,
# classical +6, solid +5, nuclear +5, atomic +5.
# Lane plan: quantum x3, mathphys x3, em x2, classical x2, solid x1, atomic x1.
# Key steering: series MCQ ledger B:42 C:39 A:34 D:30 -> use D,A,D,A,C (no B).
# MSQ false options at A,B,C (series D:20, A/B/C all 15 - keep avoiding D).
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

# ---------------- 01  solid / landau-levels  (NAT) ----------------
add(id="AN16-01", lane="solid", sub="landau-levels", type="NAT",
    stem=r"Free electrons in a magnetic field occupy Landau levels separated by $\hbar\omega_c$ with "
         r"$\omega_c=eB/m$. Using $m=9.109\times10^{-31}\,\mathrm{kg}$, "
         r"$e=1.602\times10^{-19}\,\mathrm{C}$, $\hbar=1.055\times10^{-34}\,\mathrm{J\,s}$ and "
         r"$k_B=1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$, the field at which the Landau spacing equals "
         r"$k_BT$ at $T=4.2\,\mathrm{K}$, in tesla, is",
    opts=[], ans="3.00 to 3.25",
    sol=r"Setting $\hbar\dfrac{eB}{m}=k_BT$ and solving, "
        r"$B=\dfrac{k_BTm}{\hbar e}=\dfrac{(1.381\times10^{-23})(4.2)(9.109\times10^{-31})}"
        r"{(1.055\times10^{-34})(1.602\times10^{-19})}=3.13\,\mathrm{T}$. "
        r"This is why quantum oscillations - de Haas-van Alphen and Shubnikov-de Haas - require both "
        r"liquid-helium temperatures and superconducting magnets: the levels must be resolved against "
        r"thermal smearing. Note the condition depends on $T$ and on the effective mass, so in "
        r"semiconductors where $m^{*}$ may be $0.05\,m_e$ the same resolution is reached at fields twenty "
        r"times smaller. Traps: including the zero-point offset and equating $\tfrac{1}{2}\hbar\omega_c$ "
        r"to $k_BT$ doubles the answer to $6.25\,\mathrm{T}$; the SPACING carries no factor of a half.",
    tags=["Landau levels", "cyclotron energy", "quantum oscillations"])

# ---------------- 02  quantum / wkb-quantization  (MCQ, key D) ----------------
add(id="AN16-02", lane="quantum", sub="wkb-quantization", type="MCQ",
    stem=r"The WKB quantisation condition for a potential with two smooth turning points is "
         r"$\oint p\,dq=\left(n+\tfrac{1}{2}\right)h$. Applied to the potential $V=\alpha|x|^{\nu}$, the "
         r"energy levels scale with quantum number as",
    opts=[r"$E_n\propto n^{2}$ for every $\nu$", r"$E_n\propto n$ for every $\nu$",
          r"$E_n\propto n^{\nu}$",
          r"$E_n\propto n^{2\nu/(\nu+2)}$"],
    ans=3,
    sol=r"The turning point is at $x_t=(E/\alpha)^{1/\nu}$, so the momentum integral "
        r"$\displaystyle\oint\sqrt{2m\left(E-\alpha|x|^{\nu}\right)}\,dx$ scales as "
        r"$E^{1/2}\times E^{1/\nu}=E^{\frac{1}{2}+\frac{1}{\nu}}$ once the length is rescaled. Setting "
        r"that proportional to $n$ and inverting gives "
        r"$E_n\propto n^{\frac{1}{1/2+1/\nu}}=n^{\frac{2\nu}{\nu+2}}$. "
        r"Test it against known cases: $\nu=2$ gives $E\propto n$, the harmonic oscillator; "
        r"$\nu\to\infty$ gives $E\propto n^{2}$, the infinite square well, whose walls are the limit of a "
        r"steepening power law; and $\nu=1$ gives $E\propto n^{2/3}$, the linear potential whose levels "
        r"are the Airy zeros. Options A and B each promote one special case to a universal law, and are "
        r"exactly the answers a candidate reaches by recalling the well or the oscillator alone.",
    tags=["WKB approximation", "power-law potential", "limiting cases"])

# ---------------- 03  quantum / spin-singlet-triplet  (MSQ, false at A) ----------------
add(id="AN16-03", lane="quantum", sub="spin-singlet-triplet", type="MSQ",
    stem=r"Two spin-$\tfrac{1}{2}$ particles are combined. Which statement(s) about the resulting singlet "
         r"and triplet states is/are CORRECT?",
    opts=[r"The singlet $\tfrac{1}{\sqrt2}\left(|\uparrow\downarrow\rangle-"
          r"|\downarrow\uparrow\rangle\right)$ is a product state, since it is built from definite "
          r"single-particle spins",
          r"The triplet states are symmetric under particle exchange and the singlet is antisymmetric",
          r"$\langle\mathbf{S}_1\cdot\mathbf{S}_2\rangle=+\tfrac{\hbar^{2}}{4}$ for the triplet and "
          r"$-\tfrac{3\hbar^{2}}{4}$ for the singlet",
          r"The singlet is rotationally invariant, having the same form along any quantisation axis"],
    ans=[1, 2, 3],
    sol=r"B is the exchange symmetry that pairs with spatial antisymmetry in the Pauli principle. For C, "
        r"use $\mathbf{S}_1\cdot\mathbf{S}_2=\tfrac{1}{2}\left(S^{2}-S_1^{2}-S_2^{2}\right)$: with "
        r"$S=1$ this gives $\tfrac{1}{2}\left(2-\tfrac34-\tfrac34\right)\hbar^{2}=+\tfrac{\hbar^{2}}{4}$, "
        r"and with $S=0$ it gives $-\tfrac{3\hbar^{2}}{4}$. D holds because the singlet carries total "
        r"angular momentum zero, so it is a scalar under rotations - the reason it is the natural resource "
        r"for Bell tests. "
        r"A is the trap. The singlet is the canonical ENTANGLED state: it cannot be written as "
        r"$|\chi_1\rangle\otimes|\chi_2\rangle$ for any pair of single-particle spinors. Each particle "
        r"alone is in a completely mixed state with no definite spin whatsoever, and measuring one "
        r"instantly fixes the other along the same axis.",
    tags=["singlet and triplet", "entanglement", "spin algebra"])

# ---------------- 04  quantum / hydrogen-degeneracy  (MCQ, key A) ----------------
add(id="AN16-04", lane="quantum", sub="hydrogen-degeneracy", type="MCQ",
    stem=r"In the non-relativistic hydrogen atom the energy depends only on $n$, so states of different "
         r"$l$ are degenerate. This 'accidental' degeneracy",
    opts=[r"reflects a hidden symmetry - conservation of the Laplace-Runge-Lenz vector - special to the "
          r"exact $1/r$ potential",
          r"holds for any spherically symmetric potential, being a consequence of rotational invariance "
          r"alone",
          r"is a coincidence of the algebra with no underlying symmetry, hence the name",
          r"is removed as soon as electron spin is included, even without relativistic corrections"],
    ans=0,
    sol=r"Rotational invariance alone guarantees only the $(2l+1)$-fold degeneracy in $m$; the extra "
        r"degeneracy in $l$ is peculiar to the Coulomb potential, which is why B is false - in an alkali "
        r"atom the screened potential is still spherical yet $3s$, $3p$ and $3d$ separate clearly. The "
        r"$1/r$ law additionally conserves the Laplace-Runge-Lenz vector, whose components close with "
        r"the angular momentum into an $SO(4)$ algebra, and it is that larger symmetry group which forces "
        r"all $n^{2}$ states to share an energy. Pauli exploited exactly this to solve hydrogen "
        r"algebraically before the Schrodinger equation was written down, so option C's 'no underlying "
        r"symmetry' is historically and mathematically wrong. Option D confuses degeneracy with spin "
        r"multiplicity: spin doubles every level uniformly and splits nothing until spin-orbit coupling "
        r"enters.",
    tags=["Runge-Lenz vector", "SO(4) symmetry", "accidental degeneracy"])

# ---------------- 05  em / mutual-inductance  (NAT) ----------------
add(id="AN16-05", lane="em", sub="mutual-inductance", type="NAT",
    stem=r"A long solenoid of radius $2.0\,\mathrm{cm}$ has $n_1=1000$ turns per metre. A short coil of "
         r"$N_2=50$ turns and larger radius is wound tightly around its middle. The mutual inductance of "
         r"the pair, in microhenry, is",
    opts=[], ans="76 to 82",
    sol=r"The trick is to compute the flux through the OUTER coil due to the inner solenoid, because the "
        r"solenoid's field is confined to its own cross-section: outside it the field is essentially zero. "
        r"So the relevant area is $\pi r_1^{2}$, using the SOLENOID's radius, not the outer coil's. With "
        r"$B=\mu_0n_1I$, "
        r"$M=\dfrac{N_2\Phi}{I}=\mu_0n_1N_2\pi r_1^{2}"
        r"=(4\pi\times10^{-7})(1000)(50)\pi(0.020)^{2}=7.90\times10^{-5}\,\mathrm{H}=79\,\mu\mathrm{H}$. "
        r"Attempting the reciprocal calculation - flux through the solenoid from the outer coil - is far "
        r"harder, yet must give the same answer, since $M_{12}=M_{21}$ always. That reciprocity is the "
        r"real lesson: always compute the easy direction. The trap is using the outer coil's radius, "
        r"which counts flux through empty space where no field exists.",
    tags=["mutual inductance", "reciprocity", "flux confinement"])

# ---------------- 06  em / poynting-resistor  (MSQ, false at B) ----------------
add(id="AN16-06", lane="em", sub="poynting-resistor", type="MSQ",
    stem=r"A cylindrical resistor carries a steady current $I$ with a potential difference $V$ across its "
         r"ends. Consider the Poynting vector $\mathbf{S}=\tfrac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$ at "
         r"its surface. Which statement(s) is/are CORRECT?",
    opts=[r"$\mathbf{S}$ points radially INWARD everywhere on the curved surface",
          r"The energy delivered to the resistor flows along the wire from the battery, parallel to the "
          r"current, and $\mathbf{S}$ merely bookkeeps it",
          r"The total inward flux of $\mathbf{S}$ over the surface equals $VI$, matching the Joule "
          r"dissipation",
          r"Outside the wire $\mathbf{S}$ has a component parallel to the wire, describing energy "
          r"transported through the surrounding FIELD from source to load"],
    ans=[0, 2, 3],
    sol=r"At the surface $\mathbf{E}$ is axial, of magnitude $V/L$, while $\mathbf{B}$ is azimuthal, of "
        r"magnitude $\mu_0I/2\pi a$. Their cross product points radially inward, giving A, with magnitude "
        r"$S=\dfrac{VI}{2\pi aL}$. Multiplying by the curved area $2\pi aL$ returns exactly $VI$, giving "
        r"C - the field delivers precisely what is dissipated. D is the striking consequence: energy does "
        r"not travel inside the copper at all but through the space AROUND it, entering sideways through "
        r"the surface. "
        r"B is the trap, and it is the intuition almost everyone starts with. Electrons drift at "
        r"millimetres per second and carry negligible kinetic energy; the power flows in the "
        r"electromagnetic field between conductors, which is why a transmission line's geometry matters "
        r"and why energy reaches a load at nearly the speed of light.",
    tags=["Poynting vector", "energy flow", "Joule heating"])

# ---------------- 07  classical / parametric-resonance  (MCQ, key D) ----------------
add(id="AN16-07", lane="classical", sub="parametric-resonance", type="MCQ",
    stem=r"A child pumps a swing by periodically raising and lowering their centre of mass, thereby "
         r"modulating the effective pendulum length. This is parametric resonance. The most effective "
         r"driving frequency is approximately",
    opts=[r"equal to the natural frequency $\omega_0$, as in ordinary forced resonance",
          r"$\omega_0/2$, half the natural frequency", r"much lower than $\omega_0$, in the adiabatic regime",
          r"$2\omega_0$, twice the natural frequency"],
    ans=3,
    sol=r"Parametric driving modulates a PARAMETER of the system rather than applying an external force, "
        r"so the equation takes the Mathieu form "
        r"$\ddot{\theta}+\omega_0^{2}\left[1+h\cos\omega t\right]\theta=0$. The principal instability "
        r"tongue sits at $\omega=2\omega_0$, because the parameter must be varied TWICE per oscillation - "
        r"the child rises at each extreme of the swing and drops at each passage through the bottom, "
        r"doing net positive work on both halves of the cycle. Option A is the answer for ordinary forced "
        r"resonance, where a force is applied directly; the distinction is the whole point of the "
        r"question. Weaker resonances do exist at $2\omega_0/n$, so B is a genuine but sub-dominant tongue "
        r"requiring larger modulation depth to overcome damping. Unlike forced resonance, parametric "
        r"growth is exponential and requires a non-zero initial amplitude - a swing at perfect rest cannot "
        r"be pumped.",
    tags=["parametric resonance", "Mathieu equation", "instability tongue"])

# ---------------- 08  classical / rolling-constraint  (NAT) ----------------
add(id="AN16-08", lane="classical", sub="rolling-constraint", type="NAT",
    stem=r"A uniform solid sphere is released from rest and rolls WITHOUT SLIPPING down an incline of "
         r"angle $30^\circ$. Taking $g=9.81\,\mathrm{m\,s^{-2}}$, its acceleration along the incline, in "
         r"$\mathrm{m\,s^{-2}}$, is",
    opts=[], ans="3.40 to 3.60",
    sol=r"For rolling without slipping the acceleration is "
        r"$a=\dfrac{g\sin\theta}{1+I/mR^{2}}$. A uniform solid sphere has "
        r"$I=\tfrac{2}{5}mR^{2}$, so the denominator is $1+\tfrac{2}{5}=\tfrac{7}{5}$ and "
        r"$a=\dfrac{5}{7}g\sin30^\circ=\dfrac{5}{7}(9.81)(0.5)=3.50\,\mathrm{m\,s^{-2}}$. "
        r"The factor $\tfrac57$ is universal for solid spheres, independent of both mass and radius - "
        r"which is why all solid spheres tie in a race, and why a hollow sphere "
        r"$\left(I=\tfrac23mR^{2}\right)$ at $\tfrac35g\sin\theta$ always loses. Traps: ignoring rotation "
        r"gives the sliding value $g\sin\theta=4.91$; and using the disc's $\tfrac12mR^{2}$ gives "
        r"$\tfrac23g\sin\theta=3.27$. Note that friction is essential to rolling yet does NO work here, "
        r"since the contact point is instantaneously at rest.",
    tags=["rolling without slipping", "moment of inertia", "constraint"])

# ---------------- 09  mathphys / gamma-function  (NAT) ----------------
add(id="AN16-09", lane="mathphys", sub="gamma-function", type="NAT",
    stem=r"Evaluate $\displaystyle\int_{0}^{\infty}x^{4}e^{-x^{2}}\,dx$ (three decimal places).",
    opts=[], ans="0.650 to 0.680",
    sol=r"Substitute $t=x^{2}$, so $x=t^{1/2}$ and $dx=\tfrac{1}{2}t^{-1/2}dt$. The integral becomes "
        r"$\displaystyle\frac{1}{2}\int_0^{\infty}t^{3/2}e^{-t}\,dt=\frac{1}{2}\Gamma\!\left(\frac52\right)$. "
        r"Using $\Gamma(z+1)=z\Gamma(z)$ down to $\Gamma\!\left(\tfrac12\right)=\sqrt{\pi}$: "
        r"$\Gamma\!\left(\tfrac52\right)=\tfrac32\cdot\tfrac12\cdot\sqrt{\pi}=\tfrac34\sqrt{\pi}$, so the "
        r"integral is $\tfrac38\sqrt{\pi}=0.665$. "
        r"The single commonest error is forgetting the Jacobian factor $\tfrac12$ from the substitution, "
        r"which gives $\Gamma\!\left(\tfrac52\right)=1.329$ - exactly double. A useful cross-check is the "
        r"general formula $\displaystyle\int_0^{\infty}x^{2n}e^{-x^{2}}dx"
        r"=\frac{(2n-1)!!}{2^{n+1}}\sqrt{\pi}$, which for $n=2$ gives "
        r"$\dfrac{3}{8}\sqrt{\pi}$, confirming the result.",
    tags=["gamma function", "substitution Jacobian", "Gaussian moments"])

# ---------------- 10  mathphys / hermitian-operators  (MSQ, false at C) ----------------
add(id="AN16-10", lane="mathphys", sub="hermitian-operators", type="MSQ",
    stem=r"Let $\hat{A}$ and $\hat{B}$ be Hermitian operators on a complex Hilbert space. Which "
         r"statement(s) is/are CORRECT?",
    opts=[r"The commutator $[\hat{A},\hat{B}]$ is anti-Hermitian, so $i[\hat{A},\hat{B}]$ is Hermitian",
          r"The anticommutator $\{\hat{A},\hat{B}\}=\hat{A}\hat{B}+\hat{B}\hat{A}$ is Hermitian",
          r"The product $\hat{A}\hat{B}$ is always Hermitian, being a product of Hermitian operators",
          r"Eigenvectors of $\hat{A}$ belonging to distinct eigenvalues are orthogonal"],
    ans=[0, 1, 3],
    sol=r"Taking daggers, $\left(\hat{A}\hat{B}\right)^{\dagger}"
        r"=\hat{B}^{\dagger}\hat{A}^{\dagger}=\hat{B}\hat{A}$ - the ORDER reverses. Hence "
        r"$[\hat{A},\hat{B}]^{\dagger}=\hat{B}\hat{A}-\hat{A}\hat{B}=-[\hat{A},\hat{B}]$, which is "
        r"anti-Hermitian, and multiplying by $i$ restores Hermiticity, giving A. The same computation "
        r"leaves the anticommutator unchanged, giving B. D is the standard orthogonality theorem. "
        r"C is the trap: the product is Hermitian only if $\hat{A}$ and $\hat{B}$ COMMUTE. The classic "
        r"counterexample is $\hat{x}\hat{p}$, which is not Hermitian and therefore not observable, whereas "
        r"the symmetrised combination $\tfrac{1}{2}\left(\hat{x}\hat{p}+\hat{p}\hat{x}\right)$ is - "
        r"precisely the anticommutator of B, and the reason it appears in the virial theorem.",
    tags=["Hermitian operators", "commutator algebra", "symmetrisation"])

# ---------------- 11  mathphys / group-theory-basics  (MCQ, key C) ----------------
add(id="AN16-11", lane="mathphys", sub="group-representations", type="MCQ",
    stem=r"For a finite group of order $g$ with irreducible representations of dimensions $d_i$, the "
         r"fundamental constraint is $\sum_i d_i^{2}=g$. A group of order $6$ therefore has",
    opts=[r"six one-dimensional irreducible representations",
          r"one one-dimensional and one two-dimensional representation only",
          r"either six one-dimensional representations, or two one-dimensional and one two-dimensional",
          r"three two-dimensional representations"],
    ans=2,
    sol=r"The constraint admits exactly two partitions of $6$ into squares: "
        r"$1+1+1+1+1+1$ and $1+1+4$. The first is realised by the cyclic group $C_6$, which is abelian, "
        r"and indeed every irreducible representation of an abelian group is one-dimensional. The second "
        r"is realised by $S_3$, the symmetric group on three objects - equivalently $C_{3v}$, the symmetry "
        r"group of an equilateral triangle - whose two-dimensional representation describes the "
        r"degenerate $E$ modes familiar from molecular vibrations. Option D fails the count, since "
        r"$3\times4=12\neq6$. Option B omits representations entirely and gives $1+4=5$. The number of "
        r"irreducible representations also equals the number of CONJUGACY CLASSES, which is six for "
        r"$C_6$ and three for $S_3$ - a second check that both options in C are consistent.",
    tags=["representation theory", "dimension theorem", "conjugacy classes"])

# ---------------- 12  atomic / spin-orbit-doublet  (NAT) ----------------
add(id="AN16-12", lane="atomic", sub="sodium-d-doublet", type="NAT",
    stem=r"The sodium D lines lie at $589.0\,\mathrm{nm}$ and $589.6\,\mathrm{nm}$. Using "
         r"$hc=1240\,\mathrm{eV\,nm}$, the spin-orbit splitting of the $3p$ level, in milli-electron-volts, "
         r"is",
    opts=[], ans="2.05 to 2.25",
    sol=r"For a small wavelength difference it is cleanest to differentiate "
        r"$E=hc/\lambda$, giving "
        r"$|\Delta E|=\dfrac{hc\,\Delta\lambda}{\lambda^{2}}"
        r"=\dfrac{(1240)(0.6)}{(589.3)^{2}}=2.14\times10^{-3}\,\mathrm{eV}=2.14\,\mathrm{meV}$. "
        r"Computing the two energies separately and subtracting gives the same value, but demands five "
        r"significant figures throughout to avoid catastrophic cancellation - the differential form is "
        r"safer. "
        r"The splitting arises because the $3p$ level divides into $^{2}P_{3/2}$ and $^{2}P_{1/2}$, while "
        r"the $3s$ ground state has $l=0$ and cannot split. The trap is computing "
        r"$hc/\Delta\lambda=2067\,\mathrm{eV}$, treating the wavelength DIFFERENCE as if it were a "
        r"wavelength - an answer six orders of magnitude too large, which dimensional intuition alone "
        r"should reject.",
    tags=["spin-orbit splitting", "sodium D lines", "differential approximation"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-16",
    "label": "APEX TEXT XVI \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N16",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Fifth exam-weighted text set: quantum x3, mathematical physics x3, EM x2, classical x2, "
            "solid state x1, atomic x1. Landau spacing versus thermal energy, WKB power-law scaling and "
            "its limiting cases, singlet entanglement, the hidden SO(4) of hydrogen, mutual-inductance "
            "reciprocity, Poynting flow into a resistor, parametric resonance at twice the natural "
            "frequency, the rolling five-sevenths, a gamma-function Jacobian, Hermitian product algebra, "
            "the representation dimension theorem and the sodium doublet. AI-generated practice, not a "
            "past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-16\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf16.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
