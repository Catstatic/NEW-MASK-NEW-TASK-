#!/usr/bin/env python3
# APEX TEXT XIX  (pf-apex-nf-19, stage N19) - FINAL GATE-programme bank.
# Closes the last gaps: quantum +4, classical +3, em/mathphys/solid/nuclear/atomic +2,
# thermo/statmech +2, electronics +1.
# Lane plan: quantum x2, classical x2, statmech x2, em x1, mathphys x1, solid x1,
#            nuclear x1, relativity x1, electronics x1.
# Key steering: series MCQ ledger B:42 C:40 A:39 D:38 -> use D,A,D,C,A (spread, no extra B).
# MSQ false options at A,B,C (series D:20, A/B/C all 18).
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

# ---------------- 01  relativity / muon-survival  (NAT) ----------------
add(id="AN19-01", lane="relativity", sub="muon-survival", type="NAT",
    stem=r"Muons created $10.0\,\mathrm{km}$ up in the atmosphere travel downward at $0.980c$ and have a "
         r"proper mean life $\tau=2.197\,\mu\mathrm{s}$. Taking $c=2.998\times10^{8}\,\mathrm{m\,s^{-1}}$, "
         r"the fraction surviving to sea level (three decimal places) is",
    opts=[], ans="0.040 to 0.052",
    sol=r"In the laboratory frame the journey takes "
        r"$t=\dfrac{10^{4}}{0.980\times2.998\times10^{8}}=3.404\times10^{-5}\,\mathrm{s}$, which is more "
        r"than fifteen laboratory lifetimes. But decay is governed by the muon's PROPER time, and with "
        r"$\gamma=\dfrac{1}{\sqrt{1-0.980^{2}}}=5.025$ the muon experiences only "
        r"$t'=t/\gamma=6.773\times10^{-6}\,\mathrm{s}$, about three proper lifetimes. Hence "
        r"$N/N_0=e^{-t'/\tau}=e^{-3.083}=0.046$. "
        r"Ignoring dilation entirely gives $e^{-15.49}=1.9\times10^{-7}$ - a discrepancy of five orders of "
        r"magnitude, and precisely the Rossi-Hall observation that confirmed time dilation in 1941. In the "
        r"muon's own frame nothing is dilated at all; instead the atmosphere is length-contracted to "
        r"$10/5.025=1.99\,\mathrm{km}$, and the two descriptions agree exactly, as they must.",
    tags=["time dilation", "proper time", "length contraction equivalence"])

# ---------------- 02  quantum / gaussian-wavepacket  (MCQ, key D) ----------------
add(id="AN19-02", lane="quantum", sub="wavepacket-spreading", type="MCQ",
    stem=r"A free-particle Gaussian wave packet of initial width $\sigma_0$ evolves in time. Its width "
         r"grows as $\sigma(t)=\sigma_0\sqrt{1+\left(\hbar t/2m\sigma_0^{2}\right)^{2}}$. It follows that",
    opts=[r"a NARROWER initial packet spreads more slowly, since it is more localised",
          r"the packet spreads at the same rate regardless of $\sigma_0$",
          r"the spreading is a measurement disturbance and vanishes if the particle is left unobserved",
          r"a narrower initial packet spreads FASTER, because a tighter position localisation implies a "
          r"broader momentum spread"],
    ans=3,
    sol=r"The characteristic spreading time is $t_s=2m\sigma_0^{2}/\hbar$, which DECREASES as "
        r"$\sigma_0^{2}$ shrinks, so tightly localised packets disperse fastest - option A has the "
        r"dependence exactly backwards. Physically this is the uncertainty principle in motion: squeezing "
        r"$\Delta x$ forces $\Delta p\geq\hbar/2\Delta x$, and that momentum spread translates into a "
        r"velocity spread $\Delta p/m$ which pulls the packet apart. Option C misattributes a purely "
        r"unitary effect to measurement; the Schrodinger equation spreads the packet with no observer "
        r"present. For an electron with $\sigma_0=1\,\text{nm}$ the spreading time is about "
        r"$10^{-14}\,\mathrm{s}$, whereas for a $1\,\mathrm{g}$ bead with $\sigma_0=1\,\mu\mathrm{m}$ it "
        r"exceeds the age of the universe - which is why classical objects hold their shape.",
    tags=["wave packet dispersion", "uncertainty principle", "free evolution"])

# ---------------- 03  quantum / symmetrization  (MSQ, false at A) ----------------
add(id="AN19-03", lane="quantum", sub="symmetrization-postulate", type="MSQ",
    stem=r"Two identical non-interacting particles occupy single-particle states $\psi_a$ and $\psi_b$. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"For fermions the spatial wavefunction must always be antisymmetric",
          r"For bosons the probability of finding both particles at the same point is ENHANCED relative "
          r"to distinguishable particles",
          r"Two fermions in the same spin state cannot occupy the same spatial orbital",
          r"The exchange effect produces an effective attraction for bosons and repulsion for fermions, "
          r"even with no interaction potential"],
    ans=[1, 2, 3],
    sol=r"For bosons the symmetric combination gives a constructive cross term, doubling the coincidence "
        r"probability - the bunching seen in Hanbury Brown-Twiss interferometry, giving B. C is the Pauli "
        r"exclusion principle. D is the exchange force, a purely statistical effect with no potential "
        r"behind it, responsible for both the covalent bond and the stability of white dwarfs. "
        r"A is the trap. What must be antisymmetric is the TOTAL wavefunction, spatial times spin. Two "
        r"electrons in the spin SINGLET have an antisymmetric spin factor, so their spatial part must be "
        r"SYMMETRIC - which is exactly the configuration of the hydrogen molecule's bonding orbital, where "
        r"both electrons pile up between the nuclei. Requiring spatial antisymmetry always would forbid "
        r"the chemical bond outright.",
    tags=["symmetrisation postulate", "exchange force", "bunching"])

# ---------------- 04  electronics / opamp-bandwidth  (NAT) ----------------
add(id="AN19-04", lane="electronics", sub="gain-bandwidth-tradeoff", type="NAT",
    stem=r"An operational amplifier has a gain-bandwidth product of $1.0\,\mathrm{MHz}$. It is wired as a "
         r"NON-INVERTING amplifier with $R_f=9.0\,\mathrm{k\Omega}$ and $R_{\mathrm{in}}=1.0\,\mathrm{k\Omega}$ "
         r"to ground. The closed-loop $-3\,\mathrm{dB}$ bandwidth, in kHz, is",
    opts=[], ans="95 to 105",
    sol=r"The non-inverting closed-loop gain is "
        r"$A=1+\dfrac{R_f}{R_{\mathrm{in}}}=1+9=10$. Since the gain-bandwidth product is constant, "
        r"$f_{3\mathrm{dB}}=\dfrac{1.0\times10^{6}}{10}=1.0\times10^{5}\,\mathrm{Hz}=100\,\mathrm{kHz}$. "
        r"The trap is the leading $1$: dropping it gives a gain of $9$ - the INVERTING value - and "
        r"hence $111\,\mathrm{kHz}$. The distinction is sharpest at low gain, where a non-inverting "
        r"buffer has $A=1$ and full bandwidth, while an inverting stage with equal resistors has "
        r"$A=-1$ yet only HALF the bandwidth, because the feedback factor depends on the NOISE gain "
        r"$1+R_f/R_{\mathrm{in}}$ in both configurations. Note also that the slew rate imposes a "
        r"separate large-signal limit which is often the real constraint in practice.",
    tags=["gain-bandwidth product", "non-inverting amplifier", "noise gain"])

# ---------------- 05  statmech / thermal-de-broglie  (NAT) ----------------
add(id="AN19-05", lane="statmech", sub="thermal-wavelength", type="NAT",
    stem=r"The thermal de Broglie wavelength is $\lambda_{\mathrm{th}}=\dfrac{h}{\sqrt{2\pi mk_BT}}$. For "
         r"helium-4 atoms ($m=6.690\times10^{-27}\,\mathrm{kg}$) at $T=1.00\,\mathrm{K}$, with "
         r"$h=6.626\times10^{-34}\,\mathrm{J\,s}$ and $k_B=1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$, "
         r"$\lambda_{\mathrm{th}}$ in nanometres is",
    opts=[], ans="0.83 to 0.91",
    sol=r"The denominator is "
        r"$\sqrt{2\pi(6.690\times10^{-27})(1.381\times10^{-23})(1.00)}=7.620\times10^{-25}$, giving "
        r"$\lambda_{\mathrm{th}}=\dfrac{6.626\times10^{-34}}{7.620\times10^{-25}}"
        r"=8.70\times10^{-10}\,\mathrm{m}=0.870\,\mathrm{nm}$. "
        r"The significance is the comparison with the interparticle spacing, about $0.36\,\mathrm{nm}$ in "
        r"liquid helium: since $\lambda_{\mathrm{th}}$ EXCEEDS it, the wave packets overlap, the atoms "
        r"cease to be distinguishable and quantum statistics takes over - which is why helium-4 becomes "
        r"superfluid near $2.17\,\mathrm{K}$. At room temperature the same atom has "
        r"$\lambda_{\mathrm{th}}=0.05\,\mathrm{nm}$, far below the spacing, and the gas is classical. The "
        r"trap is dropping the $2\pi$, which inflates the answer by a factor $\sqrt{2\pi}=2.5$.",
    tags=["thermal wavelength", "quantum degeneracy criterion", "superfluidity"])

# ---------------- 06  statmech / ensembles  (MSQ, false at B) ----------------
add(id="AN19-06", lane="statmech", sub="ensemble-equivalence", type="MSQ",
    stem=r"Concerning the microcanonical, canonical and grand canonical ensembles, which statement(s) "
         r"is/are CORRECT?",
    opts=[r"In the thermodynamic limit the three ensembles give the same values for intensive quantities",
          r"The canonical ensemble describes a system of fixed energy, which is why $E$ appears in the "
          r"Boltzmann factor",
          r"Energy fluctuations in the canonical ensemble satisfy "
          r"$\left\langle\Delta E^{2}\right\rangle=k_BT^{2}C_V$, so the RELATIVE fluctuation vanishes as "
          r"$1/\sqrt{N}$",
          r"The grand canonical ensemble is the natural choice when particle number can change, with "
          r"$\mu$ conjugate to $N$"],
    ans=[0, 2, 3],
    sol=r"A is ensemble equivalence, and C is the reason it holds: the relative energy spread scales as "
        r"$1/\sqrt{N}$ and becomes utterly negligible for macroscopic systems, so fixing $E$ or fixing $T$ "
        r"describes the same physics. D is the definition of the grand ensemble, indispensable for "
        r"quantum statistics and for chemical equilibrium. "
        r"B is the trap and inverts the defining property. The canonical ensemble has fixed TEMPERATURE, "
        r"not fixed energy - the system exchanges heat freely with a reservoir and its energy fluctuates, "
        r"which is precisely what C quantifies. It is the MICROCANONICAL ensemble that fixes $E$. The "
        r"Boltzmann factor $e^{-E/k_BT}$ contains $E$ as the variable being weighted, not as a constraint.",
    tags=["ensemble equivalence", "energy fluctuations", "canonical versus microcanonical"])

# ---------------- 07  classical / virial-gas  (MCQ, key D) ----------------
add(id="AN19-07", lane="classical", sub="virial-coefficient", type="MCQ",
    stem=r"The van der Waals equation "
         r"$\left(P+\dfrac{a}{V_m^{2}}\right)\left(V_m-b\right)=RT$ can be expanded as a virial series. "
         r"The second virial coefficient is $B(T)=b-\dfrac{a}{RT}$. The Boyle temperature, at which a real "
         r"gas behaves ideally to first order, is",
    opts=[r"$T_B=\dfrac{a}{Rb^{2}}$", r"$T_B=\dfrac{b}{Ra}$", r"$T_B=\dfrac{ab}{R}$",
          r"$T_B=\dfrac{a}{Rb}$"],
    ans=3,
    sol=r"The Boyle temperature is defined by $B(T_B)=0$, so "
        r"$b=\dfrac{a}{RT_B}$ and therefore $T_B=\dfrac{a}{Rb}$. Dimensional analysis alone selects this "
        r"answer: $a$ carries units of $\mathrm{Pa\,m^{6}\,mol^{-2}}$ and $b$ of "
        r"$\mathrm{m^{3}\,mol^{-1}}$, so $a/Rb$ has units of temperature while $a/Rb^{2}$ does not - "
        r"checking dimensions disposes of options A, B and C without any physics. "
        r"Below $T_B$ the attractive term $-a/RT$ dominates, $B<0$, and the gas is more compressible than "
        r"ideal; above it the excluded-volume term $b$ wins and $B>0$. For nitrogen $T_B\approx327\,\mathrm{K}$, "
        r"which is why room-temperature nitrogen is very nearly ideal. Note $T_B$ is roughly three times "
        r"the critical temperature $T_c=8a/27Rb$, another quick consistency check.",
    tags=["virial expansion", "Boyle temperature", "dimensional analysis"])

# ---------------- 08  classical / noether-symmetry  (MSQ, false at C) ----------------
add(id="AN19-08", lane="classical", sub="cyclic-coordinates", type="MSQ",
    stem=r"A Lagrangian $L(q,\dot{q},t)$ describes a mechanical system. Which statement(s) is/are "
         r"CORRECT?",
    opts=[r"If a coordinate $q_k$ does not appear in $L$, its conjugate momentum "
          r"$p_k=\partial L/\partial\dot{q}_k$ is conserved",
          r"If $L$ has no explicit time dependence, the Jacobi integral is conserved",
          r"Adding a total time derivative $\dfrac{dF(q,t)}{dt}$ to $L$ changes the equations of motion "
          r"and hence the conserved quantities",
          r"Rotational invariance about an axis implies conservation of the corresponding component of "
          r"angular momentum"],
    ans=[0, 1, 3],
    sol=r"A defines a cyclic coordinate, and follows immediately from the Euler-Lagrange equation with "
        r"$\partial L/\partial q_k=0$. B is the energy-like Jacobi integral, and D is Noether's theorem "
        r"applied to rotations. "
        r"C is the trap and is false in a subtle way. Adding a total time derivative leaves the "
        r"equations of motion COMPLETELY unchanged, because the extra contribution to the action is a pure "
        r"boundary term that vanishes under variation with fixed endpoints. This gauge freedom is not "
        r"idle: it is what allows the electromagnetic Lagrangian to be written in different gauges, and it "
        r"does shift the canonical momenta and the numerical value of $L$ while leaving all physical "
        r"predictions intact.",
    tags=["cyclic coordinates", "Noether's theorem", "total derivative gauge"])

# ---------------- 09  em / lorentz-force-work  (MCQ, key A) ----------------
add(id="AN19-09", lane="em", sub="magnetic-force-work", type="MCQ",
    stem=r"A permanent magnet lifts an iron nail against gravity, evidently doing work on it. Yet the "
         r"magnetic part of the Lorentz force, $q\mathbf{v}\times\mathbf{B}$, can do no work at all. The "
         r"resolution is that",
    opts=[r"the work is done by internal forces within the magnetised material, with the magnetic field "
          r"acting only as an intermediary that redirects energy",
          r"the Lorentz force does do work when the charges are bound rather than free",
          r"the magnet loses mass equivalent to the work performed",
          r"gravity, not magnetism, supplies the energy, since the nail falls toward the magnet"],
    ans=0,
    sol=r"The statement $\mathbf{F}\cdot\mathbf{v}=q\left(\mathbf{v}\times\mathbf{B}\right)\cdot\mathbf{v}=0$ "
        r"is an exact identity - the force is always perpendicular to the velocity, so B cannot be right "
        r"regardless of whether charges are bound. What actually happens is that the field exerts torques "
        r"on the magnetic dipoles in the iron, and the energy is delivered through the INTERNAL "
        r"electromagnetic and quantum-mechanical interactions of the material, ultimately traceable to the "
        r"exchange energy that aligns the electron spins. Equivalently, energy flows through the field "
        r"itself as described by the Poynting vector, and the magnetic force merely steers it. Option C "
        r"invokes a mass defect that is real in principle but utterly negligible and not the mechanism. "
        r"Option D reverses the energy bookkeeping - the nail rises, gaining gravitational potential "
        r"energy, so gravity is the energy SINK here, not the source.",
    tags=["magnetic force does no work", "energy bookkeeping", "dipole torque"])

# ---------------- 10  solid / bloch-oscillation  (MCQ, key C) ----------------
add(id="AN19-10", lane="solid", sub="bloch-oscillations", type="MCQ",
    stem=r"An electron in a perfect crystal band is subjected to a constant uniform electric field, with "
         r"no scattering. Semiclassically $\hbar\dot{k}=-eE$. The resulting motion in real space is",
    opts=[r"uniform acceleration, exactly as for a free electron",
          r"a constant drift velocity set by the mobility",
          r"an OSCILLATION of period $T=h/eEa$, the electron traversing the Brillouin zone and Bragg "
          r"reflecting at the boundary",
          r"an exponential runaway as the electron gains energy without limit"],
    ans=2,
    sol=r"The field sweeps $k$ linearly in time, so the electron traverses the Brillouin zone of width "
        r"$2\pi/a$ in a time $T=\dfrac{2\pi\hbar}{eEa}=\dfrac{h}{eEa}$. But the band velocity "
        r"$v=\dfrac{1}{\hbar}\dfrac{\partial\varepsilon}{\partial k}$ changes SIGN in the upper half of "
        r"the band, where the effective mass is negative, so the electron decelerates, Bragg reflects at "
        r"the zone boundary and returns - executing a real-space oscillation rather than drifting. Option "
        r"A ignores the lattice entirely, and option B describes what actually happens in a real crystal, "
        r"where scattering every $\sim10^{-14}\,\mathrm{s}$ randomises $k$ long before a Bloch period of "
        r"$\sim10^{-10}\,\mathrm{s}$ elapses - which is why Ohm's law holds and Bloch oscillations were "
        r"observed only in semiconductor superlattices, where a large artificial $a$ shortens $T$ "
        r"dramatically.",
    tags=["Bloch oscillations", "Brillouin zone", "negative effective mass"])

# ---------------- 11  nuclear / neutrino-detection  (MCQ, key A) ----------------
add(id="AN19-11", lane="nuclear", sub="beta-decay-neutrino", type="MCQ",
    stem=r"The continuous energy spectrum of electrons emitted in beta decay was historically puzzling, "
         r"since a two-body decay would give a sharp line. Pauli's resolution and its testable "
         r"consequence were that",
    opts=[r"a third, nearly massless neutral particle shares the energy, so the electron spectrum is "
          r"continuous up to an ENDPOINT equal to the $Q$-value",
          r"energy is not conserved in individual nuclear events, only statistically",
          r"the nucleus recoils with a variable energy that broadens the line",
          r"the electrons lose variable energy escaping the atomic electron cloud"],
    ans=0,
    sol=r"A three-body final state - daughter, electron and antineutrino - allows the available energy to "
        r"be shared continuously, so the electron spectrum runs from zero up to a sharp endpoint at the "
        r"full $Q$-value, reached when the neutrino takes essentially nothing. That endpoint is the "
        r"testable prediction, and its precise shape is still the most sensitive laboratory probe of the "
        r"neutrino mass, pursued in tritium experiments such as KATRIN. Option B was Bohr's rival "
        r"proposal, abandoned once the neutrino was detected by Cowan and Reines in 1956. Option C fails "
        r"quantitatively: in a genuine two-body decay the recoil energy is FIXED by kinematics, not "
        r"variable, and in any case is tiny for a heavy daughter. Option D would produce a small "
        r"low-energy distortion, not a spectrum extending smoothly to zero. Pauli's neutrino also rescued "
        r"angular momentum conservation, since without it beta decay would change the nuclear spin by a "
        r"half-integer amount.",
    tags=["beta spectrum", "neutrino hypothesis", "endpoint energy"])

# ---------------- 12  mathphys / fourier-uncertainty  (NAT) ----------------
add(id="AN19-12", lane="mathphys", sub="fourier-width-product", type="NAT",
    stem=r"A Gaussian $f(x)=e^{-ax^{2}}$ has Fourier transform proportional to $e^{-k^{2}/4a}$. Defining "
         r"the widths as the standard deviations of $|f|^{2}$ and $|\tilde{f}|^{2}$, namely "
         r"$\sigma_x=1/2\sqrt{a}$ and $\sigma_k=\sqrt{a}$, the product $\sigma_x\sigma_k$ is",
    opts=[], ans="0.45 to 0.55",
    sol=r"Squaring the position function gives $e^{-2ax^{2}}$, a Gaussian of variance "
        r"$\sigma_x^{2}=\dfrac{1}{4a}$, so $\sigma_x=\dfrac{1}{2\sqrt{a}}$. Squaring the transform gives "
        r"$e^{-k^{2}/2a}$, of variance $\sigma_k^{2}=a$, so $\sigma_k=\sqrt{a}$. The product is "
        r"$\sigma_x\sigma_k=\dfrac{1}{2\sqrt{a}}\times\sqrt{a}=\dfrac{1}{2}$, "
        r"INDEPENDENT of $a$. "
        r"This is the classical bandwidth theorem, and multiplying by $\hbar$ converts it directly into "
        r"$\Delta x\,\Delta p=\hbar/2$ - the Gaussian saturates the Heisenberg bound precisely because it "
        r"is its own Fourier transform in shape. Squeezing $a$ narrows the packet in $x$ and broadens it "
        r"in $k$ by exactly the compensating amount. Any other profile gives a product strictly greater "
        r"than $\tfrac12$; a square pulse, for instance, has a sinc transform with divergent second "
        r"moment.",
    tags=["bandwidth theorem", "Gaussian self-transform", "uncertainty saturation"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-19",
    "label": "APEX TEXT XIX \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N19",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Final bank of the exam-weighted GATE programme, closing every remaining lane gap: quantum "
            "x2, classical x2, statistical mechanics x2, and one each of EM, math-physics, solid state, "
            "nuclear, relativity and electronics. Muon survival and the Rossi-Hall test, wave-packet "
            "spreading, why the chemical bond needs symmetric space, gain-bandwidth with the noise-gain "
            "trap, the thermal wavelength criterion for superfluidity, ensemble equivalence, the Boyle "
            "temperature by dimensions, total-derivative gauge freedom, how a magnet lifts a nail, "
            "Bloch oscillations, Pauli's neutrino endpoint and the bandwidth theorem. AI-generated "
            "practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-19\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf19.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
