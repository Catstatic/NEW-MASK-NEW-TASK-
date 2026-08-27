#!/usr/bin/env python3
# APEX TEXT IX  (pf-apex-nf-9, stage N9) - 12 non-figure GATE/CSIR-level questions.
# Lanes are level at 8 each, so this bank is weighted by EXAM WEIGHTAGE instead:
# quantum x3, em x3, classical x3, mathphys x2, electronics x1.
# Key steering: series MCQ ledger is B:42 C:34 A:19 D:14, so this bank uses keys
# D,A,D,A,C and NO B at all. MSQ false options go to A,B,A (ledger A:5 B:6).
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

# ---------------- 01  quantum / ladder-operators  (NAT) ----------------
add(id="AN9-01", lane="quantum", sub="ladder-operators", type="NAT",
    stem=r"For a one-dimensional harmonic oscillator the ladder operators satisfy "
         r"$\hat{a}|n\rangle=\sqrt{n}\,|n-1\rangle$ and "
         r"$\hat{a}^{\dagger}|n\rangle=\sqrt{n+1}\,|n+1\rangle$. In the number state $|n=4\rangle$, the "
         r"expectation value $\langle 4|\hat{a}^{\dagger}\hat{a}^{\dagger}\hat{a}\hat{a}|4\rangle$ is",
    opts=[], ans="11.5 to 12.5",
    sol=r"Work from the right. $\hat{a}\hat{a}|4\rangle=\hat{a}\left(\sqrt{4}\,|3\rangle\right)"
        r"=\sqrt{4}\sqrt{3}\,|2\rangle$, and applying the two raising operators returns the state to "
        r"$|4\rangle$ with the same pair of factors, so the expectation value is "
        r"$4\times3=12$. In general "
        r"$\langle n|\hat{a}^{\dagger}\hat{a}^{\dagger}\hat{a}\hat{a}|n\rangle=n(n-1)$, which is the "
        r"normally-ordered second moment $\langle\hat{n}(\hat{n}-1)\rangle$ - exactly the quantity that "
        r"vanishes for $n=0$ and $n=1$ because a state with fewer than two quanta cannot have two removed. "
        r"Traps: quoting $n^{2}=16$ by treating the operators as commuting, or $n(n+1)=20$ by raising before "
        r"lowering. The ORDER matters, since $[\hat{a},\hat{a}^{\dagger}]=1$.",
    tags=["ladder operators", "number states", "normal ordering"])

# ---------------- 02  quantum / uncertainty-principle  (MCQ, key D) ----------------
add(id="AN9-02", lane="quantum", sub="uncertainty-principle", type="MCQ",
    stem=r"The position-momentum uncertainty relation is $\Delta x\,\Delta p\ge\dfrac{\hbar}{2}$. "
         r"Which statement is CORRECT?",
    opts=[r"It expresses a limitation of real measuring apparatus, so a sufficiently refined instrument "
          r"could beat the bound",
          r"Equality holds for every energy eigenstate $|n\rangle$ of the harmonic oscillator",
          r"The energy-time relation $\Delta E\,\Delta t\ge\dfrac{\hbar}{2}$ permits energy conservation to "
          r"be violated for sufficiently short times",
          r"The bound is saturated by Gaussian wave packets, so the oscillator GROUND state and the coherent "
          r"states have $\Delta x\,\Delta p=\dfrac{\hbar}{2}$ exactly"],
    ans=3,
    sol=r"The relation follows from the commutator $[\hat x,\hat p]=i\hbar$ through the Cauchy-Schwarz "
        r"inequality: it is a property of the STATE, not of the apparatus, which disposes of A. Saturation "
        r"requires a Gaussian wavefunction, so the $n=0$ oscillator state and the coherent states built from "
        r"it achieve it - but excited states do not: "
        r"$\Delta x\,\Delta p=\left(n+\tfrac12\right)\hbar$, which is why B fails for every $n\ge1$. "
        r"C is a persistent misreading: time is a parameter in quantum mechanics, not an operator, and the "
        r"energy-time relation says only that a state which changes appreciably in a time $\Delta t$ must "
        r"have an energy spread of at least $\hbar/2\Delta t$. Energy conservation holds exactly at every "
        r"instant; the natural linewidth of an excited level, $\Gamma\tau\approx\hbar$, is the honest "
        r"application.",
    tags=["uncertainty principle", "coherent states", "energy-time"])

# ---------------- 03  quantum / density-matrix  (MSQ, false at A) ----------------
add(id="AN9-03", lane="quantum", sub="density-matrix", type="MSQ",
    stem=r"A quantum system is described by a density operator $\rho$. Which statement(s) is/are CORRECT?",
    opts=[r"A PURE state satisfies $\mathrm{Tr}(\rho^{2})<1$, which is what distinguishes it from a mixture",
          r"$\rho$ is Hermitian and positive semi-definite with $\mathrm{Tr}\,\rho=1$",
          r"For a maximally mixed qubit $\rho=\tfrac12 I$, and then $\mathrm{Tr}(\rho^{2})=\tfrac12$",
          r"The expectation value of an observable is $\langle A\rangle=\mathrm{Tr}(\rho A)$"],
    ans=[1, 2, 3],
    sol=r"B lists the defining properties, C is the standard example, and D is the trace rule that replaces "
        r"$\langle\psi|A|\psi\rangle$ once the state may be mixed. A is the trap, and it has the inequality "
        r"exactly backwards. A pure state is a projector, $\rho=|\psi\rangle\langle\psi|$, so "
        r"$\rho^{2}=\rho$ and $\mathrm{Tr}(\rho^{2})=1$; a MIXTURE has $\mathrm{Tr}(\rho^{2})<1$, with the "
        r"minimum $1/d$ reached by the maximally mixed state in $d$ dimensions. The quantity "
        r"$\mathrm{Tr}(\rho^{2})$ is called the purity, and the distinction matters physically: a "
        r"superposition and a statistical mixture of the same two states give different interference, and "
        r"only the density matrix formalism keeps them apart.",
    tags=["density matrix", "purity", "mixed states"])

# ---------------- 04  em / plasma-frequency  (NAT) ----------------
add(id="AN9-04", lane="em", sub="plasma-frequency", type="NAT",
    stem=r"A region of the ionosphere has free-electron number density "
         r"$n=1.0\times10^{12}\,\mathrm{m^{-3}}$. Using "
         r"$\omega_p=\sqrt{\dfrac{ne^{2}}{\varepsilon_0m_e}}$ with $e=1.602\times10^{-19}\,\mathrm{C}$, "
         r"$\varepsilon_0=8.854\times10^{-12}\,\mathrm{F\,m^{-1}}$ and "
         r"$m_e=9.109\times10^{-31}\,\mathrm{kg}$, the plasma FREQUENCY $f_p=\omega_p/2\pi$, in MHz "
         r"(one decimal place), is",
    opts=[], ans="8.6 to 9.3",
    sol=r"$\dfrac{ne^{2}}{\varepsilon_0m_e}"
        r"=\dfrac{(1.0\times10^{12})(1.602\times10^{-19})^{2}}{(8.854\times10^{-12})(9.109\times10^{-31})}"
        r"=\dfrac{2.566\times10^{-26}}{8.065\times10^{-42}}=3.182\times10^{15}$, so "
        r"$\omega_p=5.64\times10^{7}\,\mathrm{rad\,s^{-1}}$ and "
        r"$f_p=\dfrac{5.64\times10^{7}}{2\pi}=8.98\times10^{6}\,\mathrm{Hz}\approx9.0\,\mathrm{MHz}$. "
        r"The trap is stopping at $\omega_p$ and quoting $56.4$, confusing angular frequency with frequency. "
        r"The physics is the basis of short-wave radio: below $f_p$ the dielectric function "
        r"$\varepsilon=1-\omega_p^{2}/\omega^{2}$ is negative, the wave is evanescent and is reflected back "
        r"to the ground, while above $f_p$ it propagates straight through - which is why satellite links use "
        r"frequencies far above $10\,\mathrm{MHz}$.",
    tags=["plasma frequency", "ionosphere", "cutoff"])

# ---------------- 05  em / larmor-formula  (MCQ, key A) ----------------
add(id="AN9-05", lane="em", sub="larmor-formula", type="MCQ",
    stem=r"A point charge $q$ moves through VACUUM in a straight line at constant velocity. "
         r"Which statement is CORRECT?",
    opts=[r"It does not radiate at all; radiation requires acceleration, the emitted power being "
          r"$P=\dfrac{q^{2}a^{2}}{6\pi\varepsilon_0c^{3}}$",
          r"It radiates at a rate proportional to $v^{2}$, since a moving charge carries energy",
          r"It radiates because a charge in motion constitutes an electric current, and currents produce "
          r"magnetic fields",
          r"It radiates at a rate proportional to $v^{4}$, by analogy with Rayleigh scattering"],
    ans=0,
    sol=r"The Larmor formula makes the criterion explicit: the radiated power depends on the ACCELERATION, "
        r"not the velocity, so a uniformly moving charge radiates nothing. That has to be so by relativity - "
        r"one can always boost to the charge's rest frame, where it is plainly a static Coulomb field, and "
        r"whether energy is radiated cannot depend on the observer. Options B, C and D all wrongly tie "
        r"radiation to velocity; a steady current does produce a magnetostatic field, but a static field "
        r"transports no energy to infinity. One genuine caveat, excluded here by the word vacuum: in a "
        r"MEDIUM a charge moving faster than the local phase velocity $c/n$ does radiate, which is Cherenkov "
        r"emission - and even that is not a counterexample to Larmor, since it is a property of the medium "
        r"rather than of the unaccelerated charge.",
    tags=["Larmor formula", "radiation criterion", "Cherenkov"])

# ---------------- 06  em / multipole-expansion  (MSQ, false at B) ----------------
add(id="AN9-06", lane="em", sub="multipole-expansion", type="MSQ",
    stem=r"The potential of a localised static charge distribution is expanded in multipoles, "
         r"$V(\mathbf{r})=\dfrac{1}{4\pi\varepsilon_0}\left[\dfrac{Q}{r}"
         r"+\dfrac{\mathbf{p}\cdot\hat{r}}{r^{2}}+\dots\right]$. Which statement(s) is/are CORRECT?",
    opts=[r"The monopole term vanishes for an overall neutral distribution",
          r"The dipole moment $\mathbf{p}=\int\mathbf{r}'\rho\,d^{3}r'$ is independent of the choice of "
          r"origin for any distribution whatsoever",
          r"For a distribution of zero total charge, the dipole moment IS independent of the choice of origin",
          r"Successive terms fall off with increasing powers of $1/r$, so the expansion is most useful far "
          r"from the distribution"],
    ans=[0, 2, 3],
    sol=r"A and D are immediate from the form of the expansion. B is the trap and C is its correct "
        r"restriction. Shifting the origin by $\mathbf{a}$ sends "
        r"$\mathbf{p}\to\int(\mathbf{r}'-\mathbf{a})\rho\,d^{3}r'=\mathbf{p}-Q\mathbf{a}$, so the dipole "
        r"moment changes unless the total charge $Q$ vanishes. That is why it is meaningful to speak of "
        r"the dipole moment of a water molecule or of a neutral antenna, but the dipole moment of a single "
        r"point charge is whatever you want it to be - it depends entirely on where you put the origin. "
        r"The same pattern continues up the hierarchy: each multipole moment is origin independent only when "
        r"all the LOWER ones vanish.",
    tags=["multipole expansion", "dipole moment", "origin dependence"])

# ---------------- 07  classical / kepler-third-law  (NAT) ----------------
add(id="AN9-07", lane="classical", sub="kepler-third-law", type="NAT",
    stem=r"A hypothetical planet orbits the Sun with a period of $27$ years. Using Kepler's third law "
         r"$T^{2}\propto a^{3}$ and taking the Earth's orbit as $1\,\mathrm{AU}$ with a period of $1$ year, "
         r"the semi-major axis of the planet's orbit, in astronomical units, is",
    opts=[], ans="8.8 to 9.2",
    sol=r"In these units $T^{2}=a^{3}$ exactly, so $a=T^{2/3}=27^{2/3}=\left(27^{1/3}\right)^{2}=3^{2}=9$ "
        r"astronomical units. Traps: taking the cube root alone and answering $3$, or inverting the exponent "
        r"to get $27^{3/2}=140$. A useful check on the exponent is a known case - Jupiter at "
        r"$5.2\,\mathrm{AU}$ has a period of $11.9$ years, and $5.2^{3/2}=11.9$. "
        r"Note that the law in this simple form assumes the planet's mass is negligible; the exact statement "
        r"is $T^{2}=\dfrac{4\pi^{2}a^{3}}{G(M+m)}$, so the total mass appears, which is precisely how binary "
        r"star masses are weighed.",
    tags=["Kepler's third law", "orbital scaling", "astronomical units"])

# ---------------- 08  classical / euler-rigid-body  (MCQ, key D) ----------------
add(id="AN9-08", lane="classical", sub="euler-rigid-body", type="MCQ",
    stem=r"A rigid body with three DISTINCT principal moments of inertia $I_1<I_2<I_3$ is set spinning in "
         r"free space with no external torque. Regarding the stability of steady rotation about each "
         r"principal axis,",
    opts=[r"rotation is stable about all three axes, since angular momentum is conserved",
          r"rotation is stable only about the axis of largest moment, $I_3$",
          r"rotation is unstable about $I_1$ and $I_3$, and stable about the intermediate axis $I_2$",
          r"rotation is stable about $I_1$ and $I_3$, but UNSTABLE about the intermediate axis $I_2$"],
    ans=3,
    sol=r"Linearising Euler's equations about steady rotation shows that small transverse disturbances grow "
        r"exponentially only for the intermediate axis: the growth rate involves the product "
        r"$(I_2-I_1)(I_2-I_3)$, which is NEGATIVE for the intermediate axis and positive for the other two, "
        r"turning oscillatory solutions into growing ones. This is the tennis-racket theorem, demonstrated "
        r"famously by the Dzhanibekov effect - a wing nut spinning in orbit flips end over end at regular "
        r"intervals. Toss a book spinning about its intermediate axis and it will tumble every time, while "
        r"about the other two axes it spins cleanly. Conservation of angular momentum, invoked in option A, "
        r"is perfectly true and says nothing about stability: both $L$ and the kinetic energy are conserved "
        r"throughout the tumble.",
    tags=["Euler equations", "intermediate axis theorem", "rotational stability"])

# ---------------- 09  classical / small-oscillations  (MSQ, false at A) ----------------
add(id="AN9-09", lane="classical", sub="small-oscillations", type="MSQ",
    stem=r"A conservative mechanical system is expanded about a stable equilibrium, giving kinetic and "
         r"potential quadratic forms with matrices $M$ and $K$. Which statement(s) is/are CORRECT?",
    opts=[r"The number of normal modes equals the number of PARTICLES in the system",
          r"The normal-mode frequencies follow from the generalised eigenvalue problem "
          r"$\det\!\left(K-\omega^{2}M\right)=0$",
          r"A mode of zero frequency corresponds to a direction in which the potential does not change, such "
          r"as a rigid translation of the whole system",
          r"Normal coordinates diagonalise the kinetic and potential energies SIMULTANEOUSLY, so the system "
          r"becomes a set of independent oscillators"],
    ans=[1, 2, 3],
    sol=r"B is the standard eigenvalue condition, C identifies the zero modes, and D states why normal "
        r"coordinates are worth finding at all - the coupled problem separates completely. A is the trap: "
        r"the count is set by the number of DEGREES OF FREEDOM, not the number of particles. A linear "
        r"triatomic molecule constrained to one dimension has three degrees of freedom and three modes, one "
        r"of them the zero-frequency translation; the same three atoms free in space have nine degrees of "
        r"freedom, of which three are translations and two are rotations, leaving four genuine vibrational "
        r"modes. Constraints reduce the count, so particles and modes coincide only by accident.",
    tags=["small oscillations", "normal modes", "degrees of freedom"])

# ---------------- 10  mathphys / fourier-series  (NAT) ----------------
add(id="AN9-10", lane="mathphys", sub="fourier-series", type="NAT",
    stem=r"A symmetric square wave alternates between $+1$ and $-1$ with zero mean. Its Fourier series is "
         r"$f(t)=\dfrac{4}{\pi}\left[\sin\omega t+\dfrac{1}{3}\sin3\omega t+\dfrac{1}{5}\sin5\omega t"
         r"+\dots\right]$. Using Parseval's theorem, the percentage of the total power carried by the "
         r"FUNDAMENTAL alone is (one decimal place)",
    opts=[], ans="80.5 to 81.6",
    sol=r"The mean square of the square wave itself is $\langle f^{2}\rangle=1$, since $f=\pm1$ everywhere. "
        r"The fundamental has amplitude $4/\pi$, and a sinusoid of amplitude $A$ has mean square $A^{2}/2$, "
        r"so its power is $\dfrac{1}{2}\left(\dfrac{4}{\pi}\right)^{2}=\dfrac{8}{\pi^{2}}=0.8106$. "
        r"The fundamental therefore carries $81.1\%$ of the total, and all the odd harmonics together supply "
        r"the remaining $18.9\%$ - the third alone contributes $8/(9\pi^{2})=9.0\%$. "
        r"Parseval's theorem is doing the work: total power is the sum of the powers of the harmonics, with "
        r"no cross terms, because distinct harmonics are orthogonal over a period. The trap is forgetting "
        r"the factor $\tfrac12$ relating amplitude to mean square, which gives an impossible $162\%$.",
    tags=["Fourier series", "Parseval", "harmonic power"])

# ---------------- 11  mathphys / delta-composite  (MCQ, key A) ----------------
add(id="AN9-11", lane="mathphys", sub="delta-composite", type="MCQ",
    stem=r"Using $\delta\!\left(g(x)\right)=\sum_i\dfrac{\delta(x-x_i)}{\left|g'(x_i)\right|}$, where the "
         r"$x_i$ are the simple zeros of $g$, the integral "
         r"$\displaystyle\int_{-\infty}^{\infty}\delta\!\left(x^{2}-4\right)x^{2}\,dx$ equals",
    opts=[r"$2$", r"$1$", r"$8$", r"$4$"],
    ans=0,
    sol=r"Here $g(x)=x^{2}-4$ has two simple zeros, $x=\pm2$, and $g'(x)=2x$ gives "
        r"$\left|g'(\pm2)\right|=4$ at each. Hence "
        r"$\delta(x^{2}-4)=\dfrac{\delta(x-2)+\delta(x+2)}{4}$, and integrating against $x^{2}$ picks up "
        r"$\dfrac{4}{4}+\dfrac{4}{4}=2$. "
        r"Option C is the commonest error - evaluating $x^{2}=4$ at both roots and adding, while forgetting "
        r"the Jacobian factor $1/|g'|$. Option D keeps the Jacobian but counts only one root, an easy slip "
        r"when the quadratic is written in a form where the negative root is less visible. The scaling rule "
        r"is the one-root special case: $\delta(ax)=\delta(x)/|a|$, which is why the delta function is "
        r"properly a DENSITY rather than a function.",
    tags=["delta function", "composite argument", "Jacobian"])

# ---------------- 12  electronics / integrator  (MCQ, key C) ----------------
add(id="AN9-12", lane="electronics", sub="integrator", type="MCQ",
    stem=r"An ideal inverting op-amp integrator has input resistor $R=100\,\mathrm{k}\Omega$ and feedback "
         r"capacitor $C=10\,\mathrm{nF}$, with supply rails at $\pm12\,\mathrm{V}$. A steady "
         r"$+1.0\,\mathrm{V}$ is applied at $t=0$ with the capacitor initially uncharged. The output reaches "
         r"$-10\,\mathrm{V}$ after",
    opts=[r"$1.0\,\mathrm{ms}$", r"$100\,\mathrm{ms}$", r"$10\,\mathrm{ms}$", r"$1.0\,\mathrm{s}$"],
    ans=2,
    sol=r"The virtual earth at the inverting input forces a constant current $V_{in}/R$ through the "
        r"capacitor, so the output ramps linearly: "
        r"$\dfrac{dV_{out}}{dt}=-\dfrac{V_{in}}{RC}"
        r"=-\dfrac{1.0}{(10^{5})(10^{-8})}=-\dfrac{1.0}{10^{-3}}=-1000\,\mathrm{V\,s^{-1}}$. "
        r"Reaching $-10\,\mathrm{V}$ therefore takes $t=\dfrac{10}{1000}=10\,\mathrm{ms}$, comfortably "
        r"inside the rails. Note the output is a RAMP, not the exponential of a passive RC network - the "
        r"feedback holds the capacitor's left plate at $0\,\mathrm{V}$ so the charging current never decays. "
        r"The trap answers come from using $RC=1\,\mathrm{ms}$ as the answer directly, or from an order-of-"
        r"magnitude slip in the nanofarads. In practice a large resistor is placed across $C$, since with "
        r"purely capacitive feedback the DC gain is infinite and the amplifier's input offset would ramp the "
        r"output into a rail on its own.",
    tags=["op-amp integrator", "virtual earth", "ramp output"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-9",
    "label": "APEX TEXT IX \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N9",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 9, weighted by exam weightage rather than lane balance: quantum, "
            "electromagnetism and classical mechanics x3 each. Ladder algebra, purity, plasma cutoff, "
            "the Larmor criterion, origin dependence of multipoles, the intermediate-axis theorem, "
            "Parseval and composite delta arguments. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-9\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf9.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
