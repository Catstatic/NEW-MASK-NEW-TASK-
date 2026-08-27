window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-19"] = {
  "id": "pf-apex-nf-19",
  "label": "APEX TEXT XIX — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N19",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Final bank of the exam-weighted GATE programme, closing every remaining lane gap: quantum x2, classical x2, statistical mechanics x2, and one each of EM, math-physics, solid state, nuclear, relativity and electronics. Muon survival and the Rossi-Hall test, wave-packet spreading, why the chemical bond needs symmetric space, gain-bandwidth with the noise-gain trap, the thermal wavelength criterion for superfluidity, ensemble equivalence, the Boyle temperature by dimensions, total-derivative gauge freedom, how a magnet lifts a nail, Bloch oscillations, Pauli's neutrino endpoint and the bandwidth theorem. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 4,
    "MCQ": 5,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN19-01",
      "lane": "relativity",
      "sub": "muon-survival",
      "type": "NAT",
      "stem": "Muons created $10.0\\,\\mathrm{km}$ up in the atmosphere travel downward at $0.980c$ and have a proper mean life $\\tau=2.197\\,\\mu\\mathrm{s}$. Taking $c=2.998\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$, the fraction surviving to sea level (three decimal places) is",
      "opts": [],
      "ans": "0.040 to 0.052",
      "sol": "In the laboratory frame the journey takes $t=\\dfrac{10^{4}}{0.980\\times2.998\\times10^{8}}=3.404\\times10^{-5}\\,\\mathrm{s}$, which is more than fifteen laboratory lifetimes. But decay is governed by the muon's PROPER time, and with $\\gamma=\\dfrac{1}{\\sqrt{1-0.980^{2}}}=5.025$ the muon experiences only $t'=t/\\gamma=6.773\\times10^{-6}\\,\\mathrm{s}$, about three proper lifetimes. Hence $N/N_0=e^{-t'/\\tau}=e^{-3.083}=0.046$. Ignoring dilation entirely gives $e^{-15.49}=1.9\\times10^{-7}$ - a discrepancy of five orders of magnitude, and precisely the Rossi-Hall observation that confirmed time dilation in 1941. In the muon's own frame nothing is dilated at all; instead the atmosphere is length-contracted to $10/5.025=1.99\\,\\mathrm{km}$, and the two descriptions agree exactly, as they must.",
      "tags": [
        "time dilation",
        "proper time",
        "length contraction equivalence"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-02",
      "lane": "quantum",
      "sub": "wavepacket-spreading",
      "type": "MCQ",
      "stem": "A free-particle Gaussian wave packet of initial width $\\sigma_0$ evolves in time. Its width grows as $\\sigma(t)=\\sigma_0\\sqrt{1+\\left(\\hbar t/2m\\sigma_0^{2}\\right)^{2}}$. It follows that",
      "opts": [
        "the packet spreads at the same rate regardless of $\\sigma_0$",
        "a narrower initial packet spreads FASTER, because a tighter position localisation implies a broader momentum spread",
        "the spreading is a measurement disturbance and vanishes if the particle is left unobserved",
        "a NARROWER initial packet spreads more slowly, since it is more localised"
      ],
      "ans": 1,
      "sol": "The characteristic spreading time is $t_s=2m\\sigma_0^{2}/\\hbar$, which DECREASES as $\\sigma_0^{2}$ shrinks, so tightly localised packets disperse fastest - option D has the dependence exactly backwards. Physically this is the uncertainty principle in motion: squeezing $\\Delta x$ forces $\\Delta p\\geq\\hbar/2\\Delta x$, and that momentum spread translates into a velocity spread $\\Delta p/m$ which pulls the packet apart. Option C misattributes a purely unitary effect to measurement; the Schrodinger equation spreads the packet with no observer present. For an electron with $\\sigma_0=1\\,\\text{nm}$ the spreading time is about $10^{-14}\\,\\mathrm{s}$, whereas for a $1\\,\\mathrm{g}$ bead with $\\sigma_0=1\\,\\mu\\mathrm{m}$ it exceeds the age of the universe - which is why classical objects hold their shape.",
      "tags": [
        "wave packet dispersion",
        "uncertainty principle",
        "free evolution"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN19-03",
      "lane": "quantum",
      "sub": "symmetrization-postulate",
      "type": "MSQ",
      "stem": "Two identical non-interacting particles occupy single-particle states $\\psi_a$ and $\\psi_b$. Which statement(s) is/are CORRECT?",
      "opts": [
        "For fermions the spatial wavefunction must always be antisymmetric",
        "For bosons the probability of finding both particles at the same point is ENHANCED relative to distinguishable particles",
        "Two fermions in the same spin state cannot occupy the same spatial orbital",
        "The exchange effect produces an effective attraction for bosons and repulsion for fermions, even with no interaction potential"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "For bosons the symmetric combination gives a constructive cross term, doubling the coincidence probability - the bunching seen in Hanbury Brown-Twiss interferometry, giving B. C is the Pauli exclusion principle. D is the exchange force, a purely statistical effect with no potential behind it, responsible for both the covalent bond and the stability of white dwarfs. A is the trap. What must be antisymmetric is the TOTAL wavefunction, spatial times spin. Two electrons in the spin SINGLET have an antisymmetric spin factor, so their spatial part must be SYMMETRIC - which is exactly the configuration of the hydrogen molecule's bonding orbital, where both electrons pile up between the nuclei. Requiring spatial antisymmetry always would forbid the chemical bond outright.",
      "tags": [
        "symmetrisation postulate",
        "exchange force",
        "bunching"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-04",
      "lane": "electronics",
      "sub": "gain-bandwidth-tradeoff",
      "type": "NAT",
      "stem": "An operational amplifier has a gain-bandwidth product of $1.0\\,\\mathrm{MHz}$. It is wired as a NON-INVERTING amplifier with $R_f=9.0\\,\\mathrm{k\\Omega}$ and $R_{\\mathrm{in}}=1.0\\,\\mathrm{k\\Omega}$ to ground. The closed-loop $-3\\,\\mathrm{dB}$ bandwidth, in kHz, is",
      "opts": [],
      "ans": "95 to 105",
      "sol": "The non-inverting closed-loop gain is $A=1+\\dfrac{R_f}{R_{\\mathrm{in}}}=1+9=10$. Since the gain-bandwidth product is constant, $f_{3\\mathrm{dB}}=\\dfrac{1.0\\times10^{6}}{10}=1.0\\times10^{5}\\,\\mathrm{Hz}=100\\,\\mathrm{kHz}$. The trap is the leading $1$: dropping it gives a gain of $9$ - the INVERTING value - and hence $111\\,\\mathrm{kHz}$. The distinction is sharpest at low gain, where a non-inverting buffer has $A=1$ and full bandwidth, while an inverting stage with equal resistors has $A=-1$ yet only HALF the bandwidth, because the feedback factor depends on the NOISE gain $1+R_f/R_{\\mathrm{in}}$ in both configurations. Note also that the slew rate imposes a separate large-signal limit which is often the real constraint in practice.",
      "tags": [
        "gain-bandwidth product",
        "non-inverting amplifier",
        "noise gain"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-05",
      "lane": "statmech",
      "sub": "thermal-wavelength",
      "type": "NAT",
      "stem": "The thermal de Broglie wavelength is $\\lambda_{\\mathrm{th}}=\\dfrac{h}{\\sqrt{2\\pi mk_BT}}$. For helium-4 atoms ($m=6.690\\times10^{-27}\\,\\mathrm{kg}$) at $T=1.00\\,\\mathrm{K}$, with $h=6.626\\times10^{-34}\\,\\mathrm{J\\,s}$ and $k_B=1.381\\times10^{-23}\\,\\mathrm{J\\,K^{-1}}$, $\\lambda_{\\mathrm{th}}$ in nanometres is",
      "opts": [],
      "ans": "0.83 to 0.91",
      "sol": "The denominator is $\\sqrt{2\\pi(6.690\\times10^{-27})(1.381\\times10^{-23})(1.00)}=7.620\\times10^{-25}$, giving $\\lambda_{\\mathrm{th}}=\\dfrac{6.626\\times10^{-34}}{7.620\\times10^{-25}}=8.70\\times10^{-10}\\,\\mathrm{m}=0.870\\,\\mathrm{nm}$. The significance is the comparison with the interparticle spacing, about $0.36\\,\\mathrm{nm}$ in liquid helium: since $\\lambda_{\\mathrm{th}}$ EXCEEDS it, the wave packets overlap, the atoms cease to be distinguishable and quantum statistics takes over - which is why helium-4 becomes superfluid near $2.17\\,\\mathrm{K}$. At room temperature the same atom has $\\lambda_{\\mathrm{th}}=0.05\\,\\mathrm{nm}$, far below the spacing, and the gas is classical. The trap is dropping the $2\\pi$, which inflates the answer by a factor $\\sqrt{2\\pi}=2.5$.",
      "tags": [
        "thermal wavelength",
        "quantum degeneracy criterion",
        "superfluidity"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-06",
      "lane": "statmech",
      "sub": "ensemble-equivalence",
      "type": "MSQ",
      "stem": "Concerning the microcanonical, canonical and grand canonical ensembles, which statement(s) is/are CORRECT?",
      "opts": [
        "In the thermodynamic limit the three ensembles give the same values for intensive quantities",
        "The canonical ensemble describes a system of fixed energy, which is why $E$ appears in the Boltzmann factor",
        "Energy fluctuations in the canonical ensemble satisfy $\\left\\langle\\Delta E^{2}\\right\\rangle=k_BT^{2}C_V$, so the RELATIVE fluctuation vanishes as $1/\\sqrt{N}$",
        "The grand canonical ensemble is the natural choice when particle number can change, with $\\mu$ conjugate to $N$"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A is ensemble equivalence, and C is the reason it holds: the relative energy spread scales as $1/\\sqrt{N}$ and becomes utterly negligible for macroscopic systems, so fixing $E$ or fixing $T$ describes the same physics. D is the definition of the grand ensemble, indispensable for quantum statistics and for chemical equilibrium. B is the trap and inverts the defining property. The canonical ensemble has fixed TEMPERATURE, not fixed energy - the system exchanges heat freely with a reservoir and its energy fluctuates, which is precisely what C quantifies. It is the MICROCANONICAL ensemble that fixes $E$. The Boltzmann factor $e^{-E/k_BT}$ contains $E$ as the variable being weighted, not as a constraint.",
      "tags": [
        "ensemble equivalence",
        "energy fluctuations",
        "canonical versus microcanonical"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-07",
      "lane": "classical",
      "sub": "virial-coefficient",
      "type": "MCQ",
      "stem": "The van der Waals equation $\\left(P+\\dfrac{a}{V_m^{2}}\\right)\\left(V_m-b\\right)=RT$ can be expanded as a virial series. The second virial coefficient is $B(T)=b-\\dfrac{a}{RT}$. The Boyle temperature, at which a real gas behaves ideally to first order, is",
      "opts": [
        "$T_B=\\dfrac{a}{Rb^{2}}$",
        "$T_B=\\dfrac{b}{Ra}$",
        "$T_B=\\dfrac{ab}{R}$",
        "$T_B=\\dfrac{a}{Rb}$"
      ],
      "ans": 3,
      "sol": "The Boyle temperature is defined by $B(T_B)=0$, so $b=\\dfrac{a}{RT_B}$ and therefore $T_B=\\dfrac{a}{Rb}$. Dimensional analysis alone selects this answer: $a$ carries units of $\\mathrm{Pa\\,m^{6}\\,mol^{-2}}$ and $b$ of $\\mathrm{m^{3}\\,mol^{-1}}$, so $a/Rb$ has units of temperature while $a/Rb^{2}$ does not - checking dimensions disposes of options A, B and C without any physics. Below $T_B$ the attractive term $-a/RT$ dominates, $B<0$, and the gas is more compressible than ideal; above it the excluded-volume term $b$ wins and $B>0$. For nitrogen $T_B\\approx327\\,\\mathrm{K}$, which is why room-temperature nitrogen is very nearly ideal. Note $T_B$ is roughly three times the critical temperature $T_c=8a/27Rb$, another quick consistency check.",
      "tags": [
        "virial expansion",
        "Boyle temperature",
        "dimensional analysis"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN19-08",
      "lane": "classical",
      "sub": "cyclic-coordinates",
      "type": "MSQ",
      "stem": "A Lagrangian $L(q,\\dot{q},t)$ describes a mechanical system. Which statement(s) is/are CORRECT?",
      "opts": [
        "If a coordinate $q_k$ does not appear in $L$, its conjugate momentum $p_k=\\partial L/\\partial\\dot{q}_k$ is conserved",
        "If $L$ has no explicit time dependence, the Jacobi integral is conserved",
        "Adding a total time derivative $\\dfrac{dF(q,t)}{dt}$ to $L$ changes the equations of motion and hence the conserved quantities",
        "Rotational invariance about an axis implies conservation of the corresponding component of angular momentum"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "A defines a cyclic coordinate, and follows immediately from the Euler-Lagrange equation with $\\partial L/\\partial q_k=0$. B is the energy-like Jacobi integral, and D is Noether's theorem applied to rotations. C is the trap and is false in a subtle way. Adding a total time derivative leaves the equations of motion COMPLETELY unchanged, because the extra contribution to the action is a pure boundary term that vanishes under variation with fixed endpoints. This gauge freedom is not idle: it is what allows the electromagnetic Lagrangian to be written in different gauges, and it does shift the canonical momenta and the numerical value of $L$ while leaving all physical predictions intact.",
      "tags": [
        "cyclic coordinates",
        "Noether's theorem",
        "total derivative gauge"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN19-09",
      "lane": "em",
      "sub": "magnetic-force-work",
      "type": "MCQ",
      "stem": "A permanent magnet lifts an iron nail against gravity, evidently doing work on it. Yet the magnetic part of the Lorentz force, $q\\mathbf{v}\\times\\mathbf{B}$, can do no work at all. The resolution is that",
      "opts": [
        "the work is done by internal forces within the magnetised material, with the magnetic field acting only as an intermediary that redirects energy",
        "the Lorentz force does do work when the charges are bound rather than free",
        "the magnet loses mass equivalent to the work performed",
        "gravity, not magnetism, supplies the energy, since the nail falls toward the magnet"
      ],
      "ans": 0,
      "sol": "The statement $\\mathbf{F}\\cdot\\mathbf{v}=q\\left(\\mathbf{v}\\times\\mathbf{B}\\right)\\cdot\\mathbf{v}=0$ is an exact identity - the force is always perpendicular to the velocity, so B cannot be right regardless of whether charges are bound. What actually happens is that the field exerts torques on the magnetic dipoles in the iron, and the energy is delivered through the INTERNAL electromagnetic and quantum-mechanical interactions of the material, ultimately traceable to the exchange energy that aligns the electron spins. Equivalently, energy flows through the field itself as described by the Poynting vector, and the magnetic force merely steers it. Option C invokes a mass defect that is real in principle but utterly negligible and not the mechanism. Option D reverses the energy bookkeeping - the nail rises, gaining gravitational potential energy, so gravity is the energy SINK here, not the source.",
      "tags": [
        "magnetic force does no work",
        "energy bookkeeping",
        "dipole torque"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN19-10",
      "lane": "solid",
      "sub": "bloch-oscillations",
      "type": "MCQ",
      "stem": "An electron in a perfect crystal band is subjected to a constant uniform electric field, with no scattering. Semiclassically $\\hbar\\dot{k}=-eE$. The resulting motion in real space is",
      "opts": [
        "uniform acceleration, exactly as for a free electron",
        "a constant drift velocity set by the mobility",
        "an OSCILLATION of period $T=h/eEa$, the electron traversing the Brillouin zone and Bragg reflecting at the boundary",
        "an exponential runaway as the electron gains energy without limit"
      ],
      "ans": 2,
      "sol": "The field sweeps $k$ linearly in time, so the electron traverses the Brillouin zone of width $2\\pi/a$ in a time $T=\\dfrac{2\\pi\\hbar}{eEa}=\\dfrac{h}{eEa}$. But the band velocity $v=\\dfrac{1}{\\hbar}\\dfrac{\\partial\\varepsilon}{\\partial k}$ changes SIGN in the upper half of the band, where the effective mass is negative, so the electron decelerates, Bragg reflects at the zone boundary and returns - executing a real-space oscillation rather than drifting. Option A ignores the lattice entirely, and option B describes what actually happens in a real crystal, where scattering every $\\sim10^{-14}\\,\\mathrm{s}$ randomises $k$ long before a Bloch period of $\\sim10^{-10}\\,\\mathrm{s}$ elapses - which is why Ohm's law holds and Bloch oscillations were observed only in semiconductor superlattices, where a large artificial $a$ shortens $T$ dramatically.",
      "tags": [
        "Bloch oscillations",
        "Brillouin zone",
        "negative effective mass"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN19-11",
      "lane": "nuclear",
      "sub": "beta-decay-neutrino",
      "type": "MCQ",
      "stem": "The continuous energy spectrum of electrons emitted in beta decay was historically puzzling, since a two-body decay would give a sharp line. Pauli's resolution and its testable consequence were that",
      "opts": [
        "the nucleus recoils with a variable energy that broadens the line",
        "energy is not conserved in individual nuclear events, only statistically",
        "the electrons lose variable energy escaping the atomic electron cloud",
        "a third, nearly massless neutral particle shares the energy, so the electron spectrum is continuous up to an ENDPOINT equal to the $Q$-value"
      ],
      "ans": 3,
      "sol": "A three-body final state - daughter, electron and antineutrino - allows the available energy to be shared continuously, so the electron spectrum runs from zero up to a sharp endpoint at the full $Q$-value, reached when the neutrino takes essentially nothing. That endpoint is the testable prediction, and its precise shape is still the most sensitive laboratory probe of the neutrino mass, pursued in tritium experiments such as KATRIN. Option B was Bohr's rival proposal, abandoned once the neutrino was detected by Cowan and Reines in 1956. Option A fails quantitatively: in a genuine two-body decay the recoil energy is FIXED by kinematics, not variable, and in any case is tiny for a heavy daughter. Option C would produce a small low-energy distortion, not a spectrum extending smoothly to zero. Pauli's neutrino also rescued angular momentum conservation, since without it beta decay would change the nuclear spin by a half-integer amount.",
      "tags": [
        "beta spectrum",
        "neutrino hypothesis",
        "endpoint energy"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN19-12",
      "lane": "mathphys",
      "sub": "fourier-width-product",
      "type": "NAT",
      "stem": "A Gaussian $f(x)=e^{-ax^{2}}$ has Fourier transform proportional to $e^{-k^{2}/4a}$. Defining the widths as the standard deviations of $|f|^{2}$ and $|\\tilde{f}|^{2}$, namely $\\sigma_x=1/2\\sqrt{a}$ and $\\sigma_k=\\sqrt{a}$, the product $\\sigma_x\\sigma_k$ is",
      "opts": [],
      "ans": "0.45 to 0.55",
      "sol": "Squaring the position function gives $e^{-2ax^{2}}$, a Gaussian of variance $\\sigma_x^{2}=\\dfrac{1}{4a}$, so $\\sigma_x=\\dfrac{1}{2\\sqrt{a}}$. Squaring the transform gives $e^{-k^{2}/2a}$, of variance $\\sigma_k^{2}=a$, so $\\sigma_k=\\sqrt{a}$. The product is $\\sigma_x\\sigma_k=\\dfrac{1}{2\\sqrt{a}}\\times\\sqrt{a}=\\dfrac{1}{2}$, INDEPENDENT of $a$. This is the classical bandwidth theorem, and multiplying by $\\hbar$ converts it directly into $\\Delta x\\,\\Delta p=\\hbar/2$ - the Gaussian saturates the Heisenberg bound precisely because it is its own Fourier transform in shape. Squeezing $a$ narrows the packet in $x$ and broadens it in $k$ by exactly the compensating amount. Any other profile gives a product strictly greater than $\\tfrac12$; a square pulse, for instance, has a sinc transform with divergent second moment.",
      "tags": [
        "bandwidth theorem",
        "Gaussian self-transform",
        "uncertainty saturation"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    }
  ]
};
