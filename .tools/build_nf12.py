#!/usr/bin/env python3
# APEX TEXT XII  (pf-apex-nf-12, stage N12) - 12 non-figure GATE-level questions.
# FIRST exam-weighted bank (user approved 'exam_weighted'): deficits were
# quantum +24, em +17, classical +12, mathphys +11, solid/nuclear/atomic +9.
# Lane plan: quantum x4, em x3, classical x2, mathphys x1, nuclear x1, atomic x1.
# NO relativity / optics / electronics / thermo / statmech - all already over target.
# Key steering: series MCQ ledger B:42 C:37 A:25 D:20 -> use D,A,D,C,A (no B).
# MSQ false options at A,B,A (series D:20 C:14 A:10 B:9).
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

# ---------------- 01  quantum / virial-theorem  (NAT) ----------------
add(id="AN12-01", lane="quantum", sub="virial-theorem", type="NAT",
    stem=r"For the ground state of the hydrogen atom the total energy is $-13.6\,\mathrm{eV}$. Using the "
         r"quantum virial theorem for a Coulomb potential, the expectation value of the KINETIC energy "
         r"$\langle T\rangle$, in eV, is",
    opts=[], ans="13.3 to 13.9",
    sol=r"For a potential homogeneous of degree $n$ the virial theorem gives "
        r"$2\langle T\rangle=n\langle V\rangle$. The Coulomb potential has $n=-1$, so "
        r"$2\langle T\rangle=-\langle V\rangle$, i.e. $\langle V\rangle=-2\langle T\rangle$. "
        r"Substituting into $E=\langle T\rangle+\langle V\rangle$ gives "
        r"$E=\langle T\rangle-2\langle T\rangle=-\langle T\rangle$, hence "
        r"$\langle T\rangle=-E=+13.6\,\mathrm{eV}$ and $\langle V\rangle=-27.2\,\mathrm{eV}$. "
        r"The kinetic energy is POSITIVE even though the total energy is negative - binding comes from the "
        r"potential term outrunning it. Traps: answering $-13.6$ by copying the total energy's sign, or "
        r"$6.8$ by halving. A useful cross-check is that $\langle V\rangle=-27.2\,\mathrm{eV}$ equals "
        r"$-e^{2}/4\pi\varepsilon_0a_0$ evaluated at the Bohr radius, exactly as the theorem demands.",
    tags=["virial theorem", "Coulomb potential", "expectation values"])

# ---------------- 02  quantum / spin-precession  (MCQ, key D) ----------------
add(id="AN12-02", lane="quantum", sub="spin-precession", type="MCQ",
    stem=r"A spin-$\tfrac{1}{2}$ particle is prepared in the eigenstate of $\hat{S}_x$ with eigenvalue "
         r"$+\hbar/2$ and placed in a uniform field $\mathbf{B}=B\hat{z}$. With "
         r"$\omega=\gamma B$, the expectation value $\langle S_x\rangle(t)$ is",
    opts=[r"$\dfrac{\hbar}{2}$, constant in time, since $\hat{S}_x$ commutes with the Hamiltonian",
          r"$\dfrac{\hbar}{2}e^{-\omega t}$, decaying as the spin relaxes into the field direction",
          r"$0$ for all $t>0$, because the initial state is not an energy eigenstate",
          r"$\dfrac{\hbar}{2}\cos\omega t$, the spin precessing in the $xy$ plane"],
    ans=3,
    sol=r"The Hamiltonian is $\hat{H}=-\gamma B\hat{S}_z$, so $\hat{S}_z$ is conserved but $\hat{S}_x$ is "
        r"not: $[\hat{S}_x,\hat{S}_z]\neq0$, which kills A immediately. Ehrenfest's theorem gives "
        r"$\dfrac{d\langle\mathbf{S}\rangle}{dt}=\gamma\langle\mathbf{S}\rangle\times\mathbf{B}$, the "
        r"classical precession equation, so the vector sweeps around $\hat{z}$ at the Larmor frequency "
        r"with $\langle S_x\rangle=\dfrac{\hbar}{2}\cos\omega t$ and "
        r"$\langle S_y\rangle=-\dfrac{\hbar}{2}\sin\omega t$, while $\langle S_z\rangle=0$ throughout. "
        r"Option B invents dissipation - Schrodinger evolution is unitary, and a closed spin in a static "
        r"field never relaxes; that requires coupling to a bath. Option C confuses 'not stationary' with "
        r"'zero', but a superposition of the two $\hat{S}_z$ eigenstates keeps a definite phase relationship "
        r"whose interference is precisely the precession.",
    tags=["Larmor precession", "Ehrenfest theorem", "unitary evolution"])

# ---------------- 03  quantum / degenerate-perturbation  (MSQ, false at A) ----------------
add(id="AN12-03", lane="quantum", sub="degenerate-perturbation", type="MSQ",
    stem=r"A perturbation $\hat{H}'$ acts on a set of degenerate unperturbed states. Which statement(s) "
         r"is/are CORRECT?",
    opts=[r"The first-order shifts are the DIAGONAL elements $\langle n|\hat{H}'|n\rangle$ evaluated in any "
          r"convenient basis of the degenerate subspace",
          r"The correct zeroth-order states are the eigenvectors of $\hat{H}'$ restricted to the degenerate "
          r"subspace",
          r"If $\hat{H}'$ is already diagonal in the chosen basis, ordinary non-degenerate perturbation "
          r"theory may be used directly",
          r"A symmetry operator commuting with both $\hat{H}_0$ and $\hat{H}'$ can be used to pre-select a "
          r"basis in which the perturbation is block-diagonal"],
    ans=[1, 2, 3],
    sol=r"The whole point of degenerate perturbation theory is that the naive formula fails. One must "
        r"DIAGONALISE the matrix of $\hat{H}'$ within the degenerate subspace; its eigenvalues are the "
        r"first-order shifts and its eigenvectors are the correct zeroth-order states, giving B. If the "
        r"matrix happens to be diagonal already, those conditions are met trivially and the ordinary "
        r"formula applies, giving C. D is standard practice - choosing simultaneous eigenstates of a good "
        r"symmetry (parity, $\hat{L}_z$, and so on) blocks the matrix and often makes it diagonal without "
        r"any work, which is why the linear Stark effect is set up in the parabolic basis. "
        r"A is the trap. It quietly says 'any convenient basis', but off-diagonal elements within the "
        r"degenerate subspace are generally non-zero, and ignoring them gives wrong shifts and a divergent "
        r"second order from the vanishing energy denominator.",
    tags=["degenerate perturbation theory", "secular matrix", "good quantum numbers"])

# ---------------- 04  quantum / tunnelling-current  (MCQ, key A) ----------------
add(id="AN12-04", lane="quantum", sub="tunnelling-current", type="MCQ",
    stem=r"In a scanning tunnelling microscope the tunnelling current through the vacuum gap varies as "
         r"$I\propto e^{-2\kappa d}$ with $\kappa=\sqrt{2m\phi}/\hbar$. For a work function "
         r"$\phi\approx4\,\mathrm{eV}$, $\kappa\approx10^{10}\,\mathrm{m^{-1}}$. Increasing the gap by "
         r"$0.1\,\mathrm{nm}$ - about one atomic diameter - changes the current by roughly a factor",
    opts=[r"$e^{-2}\approx0.14$, a drop of nearly an order of magnitude",
          r"$e^{-0.2}\approx0.82$, a drop of under a fifth",
          r"$0.5$, since the current simply halves per atomic step",
          r"$e^{-20}\approx2\times10^{-9}$, so the current vanishes entirely"],
    ans=0,
    sol=r"The exponent changes by $2\kappa\,\Delta d=2(10^{10})(10^{-10})=2$, so the current falls by "
        r"$e^{-2}\approx0.135$ - very nearly one order of magnitude for ONE atomic diameter. This ferocious "
        r"sensitivity is exactly why the STM achieves atomic resolution: essentially all the current flows "
        r"through the single foremost atom of the tip, since any atom set back by one diameter contributes "
        r"roughly a tenth as much. Option B drops the factor $2$ AND misplaces a decade, using "
        r"$\kappa\Delta d=0.1$. Option D overshoots by a factor of ten in the exponent, "
        r"$\Delta d=1\,\mathrm{nm}$ rather than $0.1\,\mathrm{nm}$. Option C invents a linear rule of thumb "
        r"where the physics is exponential.",
    tags=["quantum tunnelling", "STM", "exponential sensitivity"])

# ---------------- 05  em / displacement-current  (NAT) ----------------
add(id="AN12-05", lane="em", sub="displacement-current", type="NAT",
    stem=r"A parallel-plate capacitor with circular plates of radius $R=5.0\,\mathrm{cm}$ is being charged "
         r"so that the conduction current in the leads is $2.0\,\mathrm{A}$. Between the plates, at a radial "
         r"distance $r=2.5\,\mathrm{cm}$ from the axis, the magnitude of the magnetic field, in "
         r"microtesla, is",
    opts=[], ans="3.8 to 4.2",
    sol=r"Inside the gap there is no conduction current, but the changing electric flux supplies a "
        r"displacement current with the SAME total value, $2.0\,\mathrm{A}$, spread uniformly over the "
        r"plate area. The fraction enclosed by an Amperian loop of radius $r$ is "
        r"$I_{\mathrm{enc}}=I\dfrac{r^{2}}{R^{2}}=2.0\times\dfrac{(0.025)^{2}}{(0.050)^{2}}=0.50\,\mathrm{A}$. "
        r"Then $B=\dfrac{\mu_0I_{\mathrm{enc}}}{2\pi r}"
        r"=\dfrac{(4\pi\times10^{-7})(0.50)}{2\pi(0.025)}=4.0\times10^{-6}\,\mathrm{T}$. "
        r"Equivalently $B=\dfrac{\mu_0Ir}{2\pi R^{2}}$, linear in $r$ inside, matching the field of a "
        r"uniform current-carrying wire. Traps: using the full $2.0\,\mathrm{A}$ gives $16\,\mu\mathrm{T}$, "
        r"and scaling as $r/R$ rather than $r^{2}/R^{2}$ gives $8.0\,\mu\mathrm{T}$.",
    tags=["displacement current", "Ampere-Maxwell law", "enclosed fraction"])

# ---------------- 06  em / magnetic-vector-potential  (MSQ, false at B) ----------------
add(id="AN12-06", lane="em", sub="magnetic-vector-potential", type="MSQ",
    stem=r"Concerning the magnetic vector potential $\mathbf{A}$ defined by "
         r"$\mathbf{B}=\nabla\times\mathbf{A}$, which statement(s) is/are CORRECT?",
    opts=[r"$\mathbf{A}$ is not unique: adding the gradient of any scalar function leaves $\mathbf{B}$ "
          r"unchanged",
          r"Because only $\mathbf{B}$ is measurable, $\mathbf{A}$ can have no observable consequences "
          r"whatsoever",
          r"In the Coulomb gauge $\nabla\cdot\mathbf{A}=0$, and for magnetostatics each Cartesian component "
          r"obeys a Poisson equation",
          r"The canonical momentum of a charge in a field is $\mathbf{p}=m\mathbf{v}+q\mathbf{A}$, which is "
          r"itself gauge dependent"],
    ans=[0, 2, 3],
    sol=r"A is the gauge freedom: $\nabla\times(\nabla\chi)=0$ identically, so "
        r"$\mathbf{A}\to\mathbf{A}+\nabla\chi$ changes nothing physical. Imposing "
        r"$\nabla\cdot\mathbf{A}=0$ reduces Ampere's law to "
        r"$\nabla^{2}\mathbf{A}=-\mu_0\mathbf{J}$, three Poisson equations, giving C. D is the standard "
        r"minimal-coupling result, and the canonical momentum genuinely does shift under a gauge change - "
        r"which is fine, because it is not the measured momentum. "
        r"B is the trap, and it is the interesting one. The Aharonov-Bohm effect shows that a charged "
        r"particle travelling through a region of ZERO field can still pick up a measurable phase "
        r"$\dfrac{q}{\hbar}\oint\mathbf{A}\cdot d\boldsymbol{\ell}$, set by the enclosed flux. What is "
        r"observable is the gauge-invariant loop integral, not $\mathbf{A}$ pointwise - so $\mathbf{A}$ is "
        r"more than mere bookkeeping.",
    tags=["gauge freedom", "Coulomb gauge", "Aharonov-Bohm"])

# ---------------- 07  em / dielectric-boundary  (MCQ, key D) ----------------
add(id="AN12-07", lane="em", sub="dielectric-boundary", type="MCQ",
    stem=r"A parallel-plate capacitor is filled with a dielectric slab of permittivity "
         r"$\varepsilon_r=4$ occupying HALF the gap, the interface being parallel to the plates. With a "
         r"free charge density $\sigma_f$ on the plates, the ratio of the electric field in the vacuum half "
         r"to that in the dielectric half is",
    opts=[r"$1:1$, since the field between capacitor plates is uniform",
          r"$1:4$, the field being larger inside the dielectric",
          r"$2:1$, following the square root of the permittivity ratio",
          r"$4:1$, the field being reduced inside the dielectric by the factor $\varepsilon_r$"],
    ans=3,
    sol=r"The interface is perpendicular to the field, so the relevant matching condition is on the NORMAL "
        r"component of $\mathbf{D}$: with no free charge at the interface, $D$ is continuous and equals "
        r"$\sigma_f$ in both media. Since $D=\varepsilon_0\varepsilon_rE$, "
        r"$E_{\mathrm{vac}}=\dfrac{\sigma_f}{\varepsilon_0}$ while "
        r"$E_{\mathrm{diel}}=\dfrac{\sigma_f}{4\varepsilon_0}$, a ratio of $4:1$. "
        r"The field is SMALLER in the dielectric because bound surface charge partially cancels the free "
        r"charge - which is the whole mechanism by which a dielectric raises capacitance. Option A would "
        r"hold only for a single uniform medium; option B inverts the effect, and would have the dielectric "
        r"concentrating the field; option C misremembers the rule as involving $\sqrt{\varepsilon_r}$, which "
        r"belongs to the refractive index, not the electrostatic boundary condition.",
    tags=["boundary conditions", "normal D continuity", "bound charge"])

# ---------------- 08  classical / rutherford-scattering-classical  (MCQ, key C) ----------------
add(id="AN12-08", lane="classical", sub="scattering-cross-section", type="MCQ",
    stem=r"In a central-force scattering experiment the impact parameter and deflection angle are related "
         r"by $b(\theta)$. The differential cross-section is "
         r"$\dfrac{d\sigma}{d\Omega}=\dfrac{b}{\sin\theta}\left|\dfrac{db}{d\theta}\right|$. The absolute "
         r"value is required because",
    opts=[r"the cross-section is defined only up to a sign convention",
          r"$\theta$ can exceed $\pi$ for strongly attractive potentials",
          r"$b$ usually DECREASES as $\theta$ increases, making the derivative negative, while an area must "
          r"be positive",
          r"the solid angle $d\Omega=2\pi\sin\theta\,d\theta$ changes sign at $\theta=\pi$"],
    ans=2,
    sol=r"Physically, a particle aimed nearly head-on ($b$ small) is deflected strongly, while a distant "
        r"one ($b$ large) barely deviates, so $\theta$ is a DECREASING function of $b$ and "
        r"$db/d\theta<0$. The cross-section counts an annular area of beam, "
        r"$d\sigma=2\pi b\,|db|$, mapped onto the solid angle "
        r"$d\Omega=2\pi\sin\theta\,|d\theta|$; areas are intrinsically positive, so the modulus is "
        r"mandatory. Option A treats a measurable area as a convention. Option B is false for the usual "
        r"definition, where $\theta$ is confined to $[0,\pi]$. Option D misreads the geometry: "
        r"$\sin\theta\geq0$ on that whole range, and the genuine issue at $\theta=\pi$ is the "
        r"backward-glory divergence of $1/\sin\theta$, not a sign change.",
    tags=["differential cross-section", "impact parameter", "Jacobian"])

# ---------------- 09  classical / constrained-lagrangian  (MSQ, false at A) ----------------
add(id="AN12-09", lane="classical", sub="constrained-lagrangian", type="MSQ",
    stem=r"A bead slides without friction on a rigid wire hoop that is forced to rotate about a vertical "
         r"diameter at CONSTANT angular velocity $\Omega$. Taking the polar angle $\theta$ as the single "
         r"generalised coordinate, which statement(s) is/are CORRECT?",
    opts=[r"The total mechanical energy $T+V$ of the bead is conserved, since the constraint is frictionless",
          r"The Lagrangian has no explicit time dependence, so the Jacobi integral $h$ is conserved",
          r"The conserved $h$ is NOT equal to $T+V$, because the constraint is rheonomic",
          r"For $\Omega$ above a critical value the equilibrium at the bottom becomes unstable and off-axis "
          r"equilibria appear"],
    ans=[1, 2, 3],
    sol=r"With $\Omega$ imposed, the kinetic energy is "
        r"$T=\tfrac{1}{2}mR^{2}\dot{\theta}^{2}+\tfrac{1}{2}mR^{2}\Omega^{2}\sin^{2}\theta$ and $t$ does "
        r"not appear explicitly, so the Jacobi integral "
        r"$h=\dot{\theta}\dfrac{\partial L}{\partial\dot{\theta}}-L$ is conserved, giving B. But the "
        r"constraint is RHEONOMIC - the hoop is driven - so $T$ is not homogeneous of degree two in "
        r"$\dot{\theta}$ and $h=\tfrac{1}{2}mR^{2}\dot{\theta}^{2}-\tfrac{1}{2}mR^{2}\Omega^{2}\sin^{2}\theta"
        r"+mgR(1-\cos\theta)\neq T+V$, giving C. Setting $\partial h/\partial\theta=0$ yields "
        r"$\cos\theta_0=g/R\Omega^{2}$, real once $\Omega^{2}>g/R$ - a pitchfork bifurcation, giving D. "
        r"A is the trap: the external agency holding $\Omega$ fixed must do work on the bead, so $T+V$ "
        r"genuinely is NOT conserved even though nothing dissipates.",
    tags=["rheonomic constraint", "Jacobi integral", "bifurcation"])

# ---------------- 10  mathphys / dirac-delta-derivative  (NAT) ----------------
add(id="AN12-10", lane="mathphys", sub="delta-derivative", type="NAT",
    stem=r"Evaluate the integral $\displaystyle\int_{-\infty}^{\infty}\delta'(x-2)\,\left(x^{3}+x\right)dx$, "
         r"where $\delta'$ denotes the derivative of the Dirac delta.",
    opts=[], ans="-13.5 to -12.5",
    sol=r"The defining property of the delta derivative follows from integrating by parts and discarding "
        r"the boundary term: "
        r"$\displaystyle\int\delta'(x-a)f(x)\,dx=-f'(a)$. Note the MINUS sign - it is the single most "
        r"common slip here. With $f(x)=x^{3}+x$ we get $f'(x)=3x^{2}+1$, so $f'(2)=13$ and the integral "
        r"equals $-13$. "
        r"Traps: $+13$ from forgetting the sign; $10$ from evaluating $f(2)=8+2$ as if the delta had no "
        r"derivative; and $12$ from differentiating but dropping the constant term. The generalisation "
        r"$\int\delta^{(n)}(x-a)f(x)dx=(-1)^{n}f^{(n)}(a)$ is worth remembering, since the alternating sign "
        r"is exactly what makes distributions consistent under repeated integration by parts.",
    tags=["distributions", "delta derivative", "integration by parts"])

# ---------------- 11  nuclear / binding-energy-fusion  (MCQ, key A) ----------------
add(id="AN12-11", lane="nuclear", sub="fusion-energetics", type="MCQ",
    stem=r"The deuterium-tritium fusion reaction "
         r"${}^{2}\mathrm{H}+{}^{3}\mathrm{H}\to{}^{4}\mathrm{He}+n$ releases $17.6\,\mathrm{MeV}$. Almost "
         r"exactly $80\%$ of this energy is carried by the neutron because",
    opts=[r"momentum conservation splits the energy inversely as the masses, and the neutron is about four "
          r"times lighter than the alpha",
          r"the neutron is uncharged and so escapes the Coulomb barrier without loss",
          r"the alpha particle is left in an excited state that retains most of the energy",
          r"the neutron is emitted first and takes whatever energy it needs"],
    ans=0,
    sol=r"The products separate back-to-back from an effectively stationary compound system, so their "
        r"momenta are equal and opposite: $p_n=p_\alpha$. Non-relativistically "
        r"$E=\dfrac{p^{2}}{2m}$, so the kinetic energy divides INVERSELY as the mass, "
        r"$\dfrac{E_n}{E_\alpha}=\dfrac{m_\alpha}{m_n}\approx\dfrac{4}{1}$. The neutron therefore takes "
        r"$\dfrac{4}{5}$ of $17.6\,\mathrm{MeV}\approx14.1\,\mathrm{MeV}$ and the alpha "
        r"$3.5\,\mathrm{MeV}$ - the two numbers quoted in every fusion-reactor design, where the alpha "
        r"stays behind to heat the plasma while the neutron escapes to breed tritium. Option B confuses "
        r"the ENTRANCE channel barrier with the energy split. Option C contradicts the given "
        r"$Q$-value, which already refers to ground states. Option D is not a physical argument at all.",
    tags=["Q-value sharing", "momentum conservation", "D-T fusion"])

# ---------------- 12  atomic / doppler-broadening  (MCQ, key A... set to C per steering) ----------------
add(id="AN12-12", lane="atomic", sub="line-broadening", type="MCQ",
    stem=r"A spectral line from a gas of atoms shows both natural and Doppler broadening. Which statement "
         r"correctly contrasts the two mechanisms?",
    opts=[r"Both are homogeneous and both give Lorentzian profiles, differing only in width",
          r"Natural broadening is Gaussian from the spread of excited-state lifetimes; Doppler broadening "
          r"is Lorentzian from the velocity distribution",
          r"Natural broadening is homogeneous and Lorentzian, set by the excited-state lifetime through "
          r"$\Delta\nu\approx1/2\pi\tau$; Doppler broadening is inhomogeneous and Gaussian, scaling as "
          r"$\sqrt{T/M}$",
          r"Doppler broadening can be removed by cooling, whereas natural broadening can be removed by "
          r"reducing the gas pressure"],
    ans=2,
    sol=r"Natural broadening is the uncertainty-principle width of the excited level: every atom in the "
        r"sample has the SAME Lorentzian response, so the broadening is homogeneous and "
        r"$\Delta\nu\approx\dfrac{1}{2\pi\tau}$. Doppler broadening instead assigns each atom a different "
        r"centre frequency according to its velocity along the line of sight; the Maxwell-Boltzmann "
        r"distribution is Gaussian, so the envelope is Gaussian with width proportional to "
        r"$\sqrt{T/M}$, and it is inhomogeneous - the sample is a mixture of distinguishable subgroups, "
        r"which is what makes Lamb-dip and saturated-absorption spectroscopy possible. The convolution of "
        r"the two is the Voigt profile. Option B swaps the two line shapes outright. Option A ignores the "
        r"homogeneous/inhomogeneous distinction entirely. Option D is half right - cooling does narrow the "
        r"Doppler width - but natural broadening is fixed by $\tau$ and no amount of pressure reduction "
        r"removes it; pressure broadening is a THIRD, separate mechanism.",
    tags=["natural linewidth", "Doppler width", "homogeneous vs inhomogeneous"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-12",
    "label": "APEX TEXT XII \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N12",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "First EXAM-WEIGHTED text set: lanes chosen by GATE PH weightage rather than by flat balancing, "
            "so quantum x4 and EM x3 lead, with classical x2 and one each of math-physics, nuclear and "
            "atomic. Virial theorem, Larmor precession, degenerate perturbation theory, STM tunnelling, "
            "displacement current, the vector potential and Aharonov-Bohm, dielectric boundary matching, "
            "the scattering Jacobian, a rheonomic bead-on-hoop, the delta derivative, D-T energy sharing "
            "and line-broadening mechanisms. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-12\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf12.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
