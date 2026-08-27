#!/usr/bin/env python3
# APEX TEXT XIII  (pf-apex-nf-13, stage N13) - 12 non-figure GATE-level questions.
# Second exam-weighted bank. Deficits after nf12: quantum +20, em +14, classical +10,
# mathphys +10, solid +9, nuclear +8, atomic +8.
# Lane plan: quantum x4, em x3, classical x2, solid x1, nuclear x1, mathphys x1.
# Key steering: series MCQ ledger B:42 C:39 A:27 D:22 -> use A,D,A,D,A (no B, no C).
# MSQ false options at B,A,B (series D:20 C:14 A:12 B:10).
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

# ---------------- 01  quantum / hellmann-feynman  (NAT) ----------------
add(id="AN13-01", lane="quantum", sub="hellmann-feynman", type="NAT",
    stem=r"A one-dimensional harmonic oscillator has $\hbar\omega=1.00\,\mathrm{eV}$. Using the "
         r"Hellmann-Feynman theorem with $\omega$ as the parameter, the expectation value of the POTENTIAL "
         r"energy $\langle V\rangle$ in the $n=2$ state, in eV, is",
    opts=[], ans="1.20 to 1.30",
    sol=r"The theorem states $\dfrac{\partial E_n}{\partial\lambda}"
        r"=\left\langle\dfrac{\partial\hat{H}}{\partial\lambda}\right\rangle$. Taking "
        r"$\lambda=\omega$ with $E_n=\left(n+\tfrac{1}{2}\right)\hbar\omega$ gives "
        r"$\dfrac{\partial E_n}{\partial\omega}=\left(n+\tfrac{1}{2}\right)\hbar$, while "
        r"$\hat{H}=\dfrac{\hat{p}^{2}}{2m}+\tfrac{1}{2}m\omega^{2}\hat{x}^{2}$ gives "
        r"$\dfrac{\partial\hat{H}}{\partial\omega}=m\omega\hat{x}^{2}$. Hence "
        r"$\langle m\omega\hat{x}^{2}\rangle=\left(n+\tfrac{1}{2}\right)\hbar$, and multiplying by "
        r"$\omega/2$ gives "
        r"$\langle V\rangle=\tfrac{1}{2}\left(n+\tfrac{1}{2}\right)\hbar\omega=\tfrac{1}{2}E_n$. "
        r"For $n=2$, $E_2=2.5\,\mathrm{eV}$ so $\langle V\rangle=1.25\,\mathrm{eV}$. "
        r"This reproduces the virial result $\langle T\rangle=\langle V\rangle$ for a quadratic potential. "
        r"Traps: quoting the full $E_2=2.5$, or $0.25$ from using the ground state $n=0$.",
    tags=["Hellmann-Feynman theorem", "harmonic oscillator", "virial equality"])

# ---------------- 02  quantum / coherent-states  (MSQ, false at B) ----------------
add(id="AN13-02", lane="quantum", sub="coherent-states", type="MSQ",
    stem=r"A coherent state $|\alpha\rangle$ of a harmonic oscillator is defined by "
         r"$\hat{a}|\alpha\rangle=\alpha|\alpha\rangle$. Which statement(s) is/are CORRECT?",
    opts=[r"It is an eigenstate of the non-Hermitian annihilation operator, so $\alpha$ may be any complex "
          r"number",
          r"Coherent states with different $\alpha$ are mutually orthogonal and form a complete "
          r"ORTHONORMAL basis",
          r"The photon-number distribution is Poissonian with mean $|\alpha|^{2}$ and variance also "
          r"$|\alpha|^{2}$",
          r"It saturates the uncertainty product at $\Delta x\,\Delta p=\hbar/2$, and the wave packet keeps "
          r"its shape while its centre follows the classical trajectory"],
    ans=[0, 2, 3],
    sol=r"A holds because $\hat{a}$ is not Hermitian, so its eigenvalues need not be real - which is what "
        r"lets $\alpha$ encode both amplitude and phase. Expanding in number states gives "
        r"$|\langle n|\alpha\rangle|^{2}=e^{-|\alpha|^{2}}\dfrac{|\alpha|^{2n}}{n!}$, a Poisson "
        r"distribution whose mean and variance are both $|\alpha|^{2}$, giving C; this is why the shot "
        r"noise of a laser scales as $\sqrt{N}$. D is the sense in which coherent states are the most "
        r"classical: they are minimum-uncertainty packets that do not spread in a harmonic potential. "
        r"B is the trap. Coherent states are NOT orthogonal - "
        r"$|\langle\beta|\alpha\rangle|^{2}=e^{-|\alpha-\beta|^{2}}$, which is small for well-separated "
        r"states but never zero. They form an OVERCOMPLETE set, and the resolution of the identity carries "
        r"a factor $1/\pi$ over the complex plane.",
    tags=["coherent states", "Poisson statistics", "overcompleteness"])

# ---------------- 03  quantum / angular-momentum-cone  (MCQ, key A) ----------------
add(id="AN13-03", lane="quantum", sub="angular-momentum-cone", type="MCQ",
    stem=r"For an orbital angular momentum state with $l=1$ and $m=+1$, the angle between the angular "
         r"momentum vector and the $z$ axis is",
    opts=[r"$45^\circ$", r"$0^\circ$", r"$90^\circ$", r"$60^\circ$"],
    ans=0,
    sol=r"The magnitude is $|\mathbf{L}|=\sqrt{l(l+1)}\,\hbar=\sqrt{2}\,\hbar$, while the projection is "
        r"$L_z=m\hbar=\hbar$. Therefore "
        r"$\cos\theta=\dfrac{L_z}{|\mathbf{L}|}=\dfrac{1}{\sqrt{2}}$, giving "
        r"$\theta=45^\circ$. "
        r"The angle can never be zero for any finite $l$, because $\sqrt{l(l+1)}>l$ always - the vector "
        r"cannot align with $z$ without making $L_x$ and $L_y$ simultaneously zero, which the commutation "
        r"relations forbid. That is exactly the content of option B, the most tempting distractor: $m=l$ is "
        r"the maximal projection, not a full alignment. Option D comes from using "
        r"$|\mathbf{L}|=(l+1)\hbar=2\hbar$ instead of $\sqrt{l(l+1)}\,\hbar$, and option C would require "
        r"$m=0$.",
    tags=["angular momentum", "vector model", "maximal projection"])

# ---------------- 04  quantum / measurement-postulate  (MCQ, key D) ----------------
add(id="AN13-04", lane="quantum", sub="measurement-postulate", type="MCQ",
    stem=r"A particle in an infinite square well is prepared in the state "
         r"$\psi=\dfrac{1}{\sqrt{5}}\left(\psi_1+2\psi_2\right)$, where $\psi_n$ are normalised energy "
         r"eigenstates. An energy measurement is made, followed IMMEDIATELY by a second one. The correct "
         r"description is",
    opts=[r"the first measurement gives $E_2$ with probability $2/\sqrt{5}$, and the state continues to "
          r"evolve as a superposition",
          r"the first measurement gives $E_2$ with probability $1/2$, since there are two terms in the "
          r"superposition",
          r"the first gives $E_2$ with probability $4/5$, and the second again gives $E_2$ with probability "
          r"$4/5$",
          r"the first gives $E_2$ with probability $4/5$, and the second then gives $E_2$ with certainty"],
    ans=3,
    sol=r"Probabilities are the SQUARED moduli of the amplitudes: "
        r"$P(E_2)=\left|\dfrac{2}{\sqrt{5}}\right|^{2}=\dfrac{4}{5}$ and "
        r"$P(E_1)=\dfrac{1}{5}$, which correctly sum to one. Option A quotes the bare amplitude "
        r"$2/\sqrt{5}=0.894$ as a probability - a value that is at least less than one, which is why the "
        r"error survives careless checking. Option B ignores the unequal weights entirely. "
        r"After a result $E_2$ the state COLLAPSES to $\psi_2$, an energy eigenstate, which thereafter "
        r"evolves only by the phase $e^{-iE_2t/\hbar}$. A repeated measurement therefore returns $E_2$ with "
        r"certainty, making D correct and C wrong. C treats the two measurements as independent draws from "
        r"the original distribution, forgetting that the first one changed the state.",
    tags=["Born rule", "wavefunction collapse", "repeated measurement"])

# ---------------- 05  em / magnetic-energy-density  (NAT) ----------------
add(id="AN13-05", lane="em", sub="magnetic-energy-density", type="NAT",
    stem=r"A long solenoid has $n=1000$ turns per metre and carries a current of $2.0\,\mathrm{A}$. The "
         r"magnetic energy density stored inside it, in $\mathrm{J\,m^{-3}}$, is",
    opts=[], ans="2.40 to 2.60",
    sol=r"Inside a long solenoid the field is $B=\mu_0nI=(4\pi\times10^{-7})(1000)(2.0)"
        r"=2.51\times10^{-3}\,\mathrm{T}$. The magnetic energy density is "
        r"$u=\dfrac{B^{2}}{2\mu_0}=\dfrac{(2.51\times10^{-3})^{2}}{2(4\pi\times10^{-7})}"
        r"=2.51\,\mathrm{J\,m^{-3}}$. "
        r"Algebraically $u=\tfrac{1}{2}\mu_0n^{2}I^{2}$, which is quicker and shows the quadratic "
        r"dependence on both $n$ and $I$. The commonest trap is omitting the factor of two and quoting "
        r"$B^{2}/\mu_0=5.03$; a second is using $\mu_0B^{2}/2$, which is dimensionally wrong by "
        r"$\mu_0^{2}$. For comparison, the electric energy density in air at the breakdown field is of the "
        r"same order, around $40\,\mathrm{J\,m^{-3}}$, which is why magnetic energy storage is not "
        r"dramatically denser than electrostatic at laboratory field strengths.",
    tags=["solenoid field", "energy density", "factor of two"])

# ---------------- 06  em / magnetization-h-field  (MSQ, false at A) ----------------
add(id="AN13-06", lane="em", sub="magnetization-h-field", type="MSQ",
    stem=r"A sphere is uniformly magnetised with magnetisation $\mathbf{M}$ and carries no free current. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"Inside the sphere $\mathbf{H}$ and $\mathbf{B}$ are parallel and point in the SAME direction",
          r"The bound surface current density is $\mathbf{K}_b=\mathbf{M}\times\hat{n}$",
          r"Since $\nabla\times\mathbf{H}=\mathbf{J}_{\mathrm{free}}$, here $\mathbf{H}$ is curl-free and "
          r"can be written as the gradient of a scalar potential",
          r"In a LINEAR medium $\mathbf{M}=\chi_m\mathbf{H}$ and the permeability is "
          r"$\mu=\mu_0(1+\chi_m)$"],
    ans=[1, 2, 3],
    sol=r"B is the standard bound-current result, and it is the surface current that generates the whole "
        r"external dipole field. With no free current, $\nabla\times\mathbf{H}=0$, so $\mathbf{H}$ derives "
        r"from a magnetic scalar potential - the technique used to solve exactly this problem - giving C. "
        r"D is the definition of a linear magnetic medium. "
        r"A is the trap, and the uniformly magnetised sphere is the classic counterexample. The interior "
        r"fields are $\mathbf{B}=\tfrac{2}{3}\mu_0\mathbf{M}$ but "
        r"$\mathbf{H}=-\tfrac{1}{3}\mathbf{M}$: they are ANTIPARALLEL. The demagnetising field opposes "
        r"$\mathbf{M}$, and $\mathbf{H}$ is not merely a rescaled $\mathbf{B}$. Checking "
        r"$\mathbf{B}=\mu_0(\mathbf{H}+\mathbf{M})=\mu_0(-\tfrac{1}{3}+1)\mathbf{M}"
        r"=\tfrac{2}{3}\mu_0\mathbf{M}$ confirms the pair is consistent.",
    tags=["demagnetising field", "bound currents", "H versus B"])

# ---------------- 07  em / motional-emf  (MCQ, key A) ----------------
add(id="AN13-07", lane="em", sub="motional-emf", type="MCQ",
    stem=r"A straight conducting bar of length $L$ rotates in a plane at constant angular velocity $\omega$ "
         r"about one of its ends, in a uniform magnetic field $B$ perpendicular to that plane. The emf "
         r"between the ends of the bar is",
    opts=[r"$\tfrac{1}{2}B\omega L^{2}$", r"$B\omega L^{2}$", r"$B\omega L$",
          r"zero, because the bar encloses no area and so no flux changes"],
    ans=0,
    sol=r"An element at radius $r$ moves with speed $v=\omega r$, so the motional force per unit charge is "
        r"$vB=\omega rB$ directed along the bar. Integrating from the pivot to the tip, "
        r"$\mathcal{E}=\displaystyle\int_0^{L}\omega Br\,dr=\tfrac{1}{2}B\omega L^{2}$. "
        r"Equivalently, the bar sweeps area at the rate $\tfrac{1}{2}L^{2}\omega$, and multiplying by $B$ "
        r"gives the same result - this is the Faraday-disc or homopolar generator. Option B forgets the "
        r"integration and multiplies by the tip speed as though the whole bar moved at $\omega L$. Option C "
        r"is dimensionally inconsistent with an emf. Option D is the conceptual trap: no closed circuit is "
        r"drawn, but the magnetic force still separates charge until the electrostatic field balances it, "
        r"so a potential difference genuinely appears across an isolated bar.",
    tags=["motional emf", "rotating rod", "homopolar generator"])

# ---------------- 08  classical / action-angle-variables  (MCQ, key D) ----------------
add(id="AN13-08", lane="classical", sub="action-angle-variables", type="MCQ",
    stem=r"For a one-dimensional harmonic oscillator of angular frequency $\omega$ and energy $E$, the "
         r"action variable is $J=\oint p\,dq$ taken over one full cycle. The correct pair of results is",
    opts=[r"$J=E/\omega$, and $\partial H/\partial J=\omega$",
          r"$J=2\pi E\omega$, and $\partial H/\partial J=1/2\pi\omega$",
          r"$J=E/2\pi\omega$, and $\partial H/\partial J=2\pi\omega$",
          r"$J=2\pi E/\omega$, and $\partial H/\partial J=\omega/2\pi$, which is the frequency $\nu$"],
    ans=3,
    sol=r"The phase-space orbit is the ellipse "
        r"$\dfrac{p^{2}}{2m}+\dfrac{m\omega^{2}q^{2}}{2}=E$, with semi-axes "
        r"$p_{\max}=\sqrt{2mE}$ and $q_{\max}=\sqrt{2E/m\omega^{2}}$. Its enclosed area is "
        r"$\pi p_{\max}q_{\max}=\dfrac{2\pi E}{\omega}$, so $J=\dfrac{2\pi E}{\omega}$ and hence "
        r"$H=\dfrac{J\omega}{2\pi}$. Differentiating, "
        r"$\dfrac{\partial H}{\partial J}=\dfrac{\omega}{2\pi}=\nu$ - the defining property of action-angle "
        r"variables, that the derivative of the Hamiltonian with respect to the action returns the orbital "
        r"FREQUENCY, not the angular frequency. Option A is what one gets by using the convention "
        r"$J=\oint p\,dq/2\pi$ and then quoting the answer for the other convention; the two differ by "
        r"exactly $2\pi$, and mixing them is the standard error here.",
    tags=["action-angle variables", "phase-space area", "frequency"])

# ---------------- 09  classical / quality-factor  (NAT) ----------------
add(id="AN13-09", lane="classical", sub="quality-factor", type="NAT",
    stem=r"A lightly damped oscillator has quality factor $Q=50$. After the drive is removed, the number "
         r"of complete oscillations it performs before its stored ENERGY falls to $1/e$ of the initial "
         r"value is approximately",
    opts=[], ans="7.6 to 8.3",
    sol=r"For light damping the stored energy decays as "
        r"$E(t)=E_0e^{-\omega_0t/Q}$, so the energy time constant is $\tau=Q/\omega_0$. The period is "
        r"$T=2\pi/\omega_0$, and the number of cycles in one time constant is "
        r"$N=\dfrac{\tau}{T}=\dfrac{Q/\omega_0}{2\pi/\omega_0}=\dfrac{Q}{2\pi}"
        r"=\dfrac{50}{6.283}=7.96$. "
        r"Note that $\omega_0$ cancels - the answer depends only on $Q$, which is the point of defining it. "
        r"The trap is answering $50$, treating $Q$ itself as a cycle count; it is $2\pi$ times too large "
        r"because $Q=2\pi\times$(energy stored)/(energy lost per cycle). A second trap is using the "
        r"AMPLITUDE decay time $2Q/\omega_0$, which is twice as long and gives $15.9$ cycles, since energy "
        r"goes as amplitude squared.",
    tags=["quality factor", "energy decay", "damped oscillator"])

# ---------------- 10  solid / drude-model  (MSQ, false at B) ----------------
add(id="AN13-10", lane="solid", sub="drude-model", type="MSQ",
    stem=r"Concerning the Drude free-electron model of a metal, which statement(s) is/are CORRECT?",
    opts=[r"The DC conductivity is $\sigma=ne^{2}\tau/m$, with $\tau$ the mean free time between "
          r"collisions",
          r"It correctly predicts the MAGNITUDE of the electronic contribution to the heat capacity at "
          r"room temperature",
          r"At finite frequency the conductivity becomes complex, "
          r"$\sigma(\omega)=\dfrac{\sigma_0}{1+i\omega\tau}$",
          r"It gives roughly the right Wiedemann-Franz ratio, but partly because two large errors cancel"],
    ans=[0, 2, 3],
    sol=r"A is the central Drude result and C its straightforward AC generalisation, which also yields the "
        r"plasma edge that makes metals reflective below $\omega_p$. D is the celebrated near-miss: Drude "
        r"overestimates the electronic heat capacity by about a hundred and underestimates the mean square "
        r"velocity by a comparable factor, and in the Lorenz number the two errors largely cancel, giving "
        r"agreement that looked far more convincing in 1900 than it deserved. "
        r"B is the trap and is the model's outright failure. Applying equipartition gives "
        r"$c_v=\tfrac{3}{2}nk_B$ per electron, roughly a hundred times the observed value, because "
        r"electrons obey Fermi-Dirac statistics: only the fraction $\sim k_BT/E_F$ near the Fermi surface "
        r"can absorb thermal energy, so the true result is linear in $T$ and far smaller.",
    tags=["Drude model", "Wiedemann-Franz", "electronic heat capacity"])

# ---------------- 11  nuclear / mirror-nuclei  (NAT) ----------------
add(id="AN13-11", lane="nuclear", sub="mirror-nuclei", type="NAT",
    stem=r"Treating a nucleus as a uniformly charged sphere of radius $R=1.2\,A^{1/3}\,\mathrm{fm}$, with "
         r"$e^{2}/4\pi\varepsilon_0=1.44\,\mathrm{MeV\,fm}$, the Coulomb energy difference between the "
         r"mirror nuclei ${}^{15}\mathrm{O}$ $(Z=8)$ and ${}^{15}\mathrm{N}$ $(Z=7)$, in MeV, is",
    opts=[], ans="4.00 to 4.20",
    sol=r"The Coulomb energy of a uniformly charged sphere is "
        r"$E_C=\dfrac{3}{5}\dfrac{Z(Z-1)e^{2}}{4\pi\varepsilon_0R}$. For mirror nuclei of the same $A$ the "
        r"radius is common, so the difference involves "
        r"$Z_1(Z_1-1)-Z_2(Z_2-1)=8(7)-7(6)=56-42=14$. "
        r"With $A^{1/3}=15^{1/3}=2.466$, the radius is $R=2.96\,\mathrm{fm}$, so "
        r"$\Delta E_C=\dfrac{3}{5}\times\dfrac{1.44}{2.96}\times14=0.6\times0.4865\times14"
        r"=4.09\,\mathrm{MeV}$. "
        r"Because the strong interaction is charge symmetric, essentially this whole difference shows up as "
        r"the beta-decay energy of ${}^{15}\mathrm{O}$ - which is how nuclear radii were first extracted "
        r"from mirror pairs. Traps: dropping the $3/5$ gives $6.8$, and using $Z^{2}$ rather than "
        r"$Z(Z-1)$ gives $15$ in place of $14$ and hence $4.38$.",
    tags=["mirror nuclei", "Coulomb energy", "charge symmetry"])

# ---------------- 12  mathphys / vector-field-singularity  (MCQ, key A) ----------------
add(id="AN13-12", lane="mathphys", sub="curvilinear-divergence", type="MCQ",
    stem=r"Consider the vector field $\mathbf{F}=\dfrac{\hat{r}}{r^{2}}$ in three dimensions. Its "
         r"divergence is",
    opts=[r"zero for $r\neq0$, together with a delta-function contribution "
          r"$4\pi\delta^{3}(\mathbf{r})$ at the origin",
          r"$\dfrac{2}{r^{3}}$, obtained by differentiating the radial component",
          r"zero everywhere including the origin, since the $r^{2}$ factors cancel exactly",
          r"$\dfrac{1}{r^{2}}$, decreasing radially outward"],
    ans=0,
    sol=r"In spherical coordinates "
        r"$\nabla\cdot\mathbf{F}=\dfrac{1}{r^{2}}\dfrac{\partial}{\partial r}\left(r^{2}F_r\right)$. With "
        r"$F_r=1/r^{2}$ the bracket is the constant $1$, whose derivative vanishes, so the divergence is "
        r"zero for every $r\neq0$. But the divergence theorem gives "
        r"$\oint\mathbf{F}\cdot d\mathbf{a}=\dfrac{1}{R^{2}}\left(4\pi R^{2}\right)=4\pi$ for a sphere of "
        r"ANY radius, which cannot be reproduced by an integrand that vanishes everywhere. The resolution "
        r"is a delta function at the origin, where the field is singular and the naive differentiation is "
        r"invalid. Option C draws the wrong conclusion from the correct algebra and is the standard trap; "
        r"option B forgets the $1/r^{2}$ prefactor of the curvilinear divergence and differentiates "
        r"$F_r$ alone. This field is $-\nabla(1/r)$ up to sign, so the result is equivalent to "
        r"$\nabla^{2}(1/r)=-4\pi\delta^{3}(\mathbf{r})$, the Green function of the Laplacian.",
    tags=["divergence in spherical coordinates", "delta function", "Green function"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-13",
    "label": "APEX TEXT XIII \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N13",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Second exam-weighted text set: quantum x4, EM x3, classical x2, plus one each of solid state, "
            "nuclear and mathematical physics. Hellmann-Feynman, coherent states, the angular-momentum "
            "cone, the Born rule and collapse, solenoid energy density, the demagnetising field of a "
            "magnetised sphere, the rotating-rod emf, action-angle variables, Q-factor energy decay, "
            "the Drude model's one real failure, mirror-nuclei Coulomb energy and the delta function "
            "hiding in a divergence. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-13\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf13.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
