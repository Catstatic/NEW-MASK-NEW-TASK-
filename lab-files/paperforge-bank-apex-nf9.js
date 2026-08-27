window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-9"] = {
  "id": "pf-apex-nf-9",
  "label": "APEX TEXT IX — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N9",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 9, weighted by exam weightage rather than lane balance: quantum, electromagnetism and classical mechanics x3 each. Ladder algebra, purity, plasma cutoff, the Larmor criterion, origin dependence of multipoles, the intermediate-axis theorem, Parseval and composite delta arguments. AI-generated practice, not a past paper.",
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
      "id": "AN9-01",
      "lane": "quantum",
      "sub": "ladder-operators",
      "type": "NAT",
      "stem": "For a one-dimensional harmonic oscillator the ladder operators satisfy $\\hat{a}|n\\rangle=\\sqrt{n}\\,|n-1\\rangle$ and $\\hat{a}^{\\dagger}|n\\rangle=\\sqrt{n+1}\\,|n+1\\rangle$. In the number state $|n=4\\rangle$, the expectation value $\\langle 4|\\hat{a}^{\\dagger}\\hat{a}^{\\dagger}\\hat{a}\\hat{a}|4\\rangle$ is",
      "opts": [],
      "ans": "11.5 to 12.5",
      "sol": "Work from the right. $\\hat{a}\\hat{a}|4\\rangle=\\hat{a}\\left(\\sqrt{4}\\,|3\\rangle\\right)=\\sqrt{4}\\sqrt{3}\\,|2\\rangle$, and applying the two raising operators returns the state to $|4\\rangle$ with the same pair of factors, so the expectation value is $4\\times3=12$. In general $\\langle n|\\hat{a}^{\\dagger}\\hat{a}^{\\dagger}\\hat{a}\\hat{a}|n\\rangle=n(n-1)$, which is the normally-ordered second moment $\\langle\\hat{n}(\\hat{n}-1)\\rangle$ - exactly the quantity that vanishes for $n=0$ and $n=1$ because a state with fewer than two quanta cannot have two removed. Traps: quoting $n^{2}=16$ by treating the operators as commuting, or $n(n+1)=20$ by raising before lowering. The ORDER matters, since $[\\hat{a},\\hat{a}^{\\dagger}]=1$.",
      "tags": [
        "ladder operators",
        "number states",
        "normal ordering"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-02",
      "lane": "quantum",
      "sub": "uncertainty-principle",
      "type": "MCQ",
      "stem": "The position-momentum uncertainty relation is $\\Delta x\\,\\Delta p\\ge\\dfrac{\\hbar}{2}$. Which statement is CORRECT?",
      "opts": [
        "The bound is saturated by Gaussian wave packets, so the oscillator GROUND state and the coherent states have $\\Delta x\\,\\Delta p=\\dfrac{\\hbar}{2}$ exactly",
        "It expresses a limitation of real measuring apparatus, so a sufficiently refined instrument could beat the bound",
        "The energy-time relation $\\Delta E\\,\\Delta t\\ge\\dfrac{\\hbar}{2}$ permits energy conservation to be violated for sufficiently short times",
        "Equality holds for every energy eigenstate $|n\\rangle$ of the harmonic oscillator"
      ],
      "ans": 0,
      "sol": "The relation follows from the commutator $[\\hat x,\\hat p]=i\\hbar$ through the Cauchy-Schwarz inequality: it is a property of the STATE, not of the apparatus, which disposes of A. Saturation requires a Gaussian wavefunction, so the $n=0$ oscillator state and the coherent states built from it achieve it - but excited states do not: $\\Delta x\\,\\Delta p=\\left(n+\\tfrac12\\right)\\hbar$, which is why B fails for every $n\\ge1$. C is a persistent misreading: time is a parameter in quantum mechanics, not an operator, and the energy-time relation says only that a state which changes appreciably in a time $\\Delta t$ must have an energy spread of at least $\\hbar/2\\Delta t$. Energy conservation holds exactly at every instant; the natural linewidth of an excited level, $\\Gamma\\tau\\approx\\hbar$, is the honest application.",
      "tags": [
        "uncertainty principle",
        "coherent states",
        "energy-time"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN9-03",
      "lane": "quantum",
      "sub": "density-matrix",
      "type": "MSQ",
      "stem": "A quantum system is described by a density operator $\\rho$. Which statement(s) is/are CORRECT?",
      "opts": [
        "A PURE state satisfies $\\mathrm{Tr}(\\rho^{2})<1$, which is what distinguishes it from a mixture",
        "$\\rho$ is Hermitian and positive semi-definite with $\\mathrm{Tr}\\,\\rho=1$",
        "For a maximally mixed qubit $\\rho=\\tfrac12 I$, and then $\\mathrm{Tr}(\\rho^{2})=\\tfrac12$",
        "The expectation value of an observable is $\\langle A\\rangle=\\mathrm{Tr}(\\rho A)$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B lists the defining properties, C is the standard example, and D is the trace rule that replaces $\\langle\\psi|A|\\psi\\rangle$ once the state may be mixed. A is the trap, and it has the inequality exactly backwards. A pure state is a projector, $\\rho=|\\psi\\rangle\\langle\\psi|$, so $\\rho^{2}=\\rho$ and $\\mathrm{Tr}(\\rho^{2})=1$; a MIXTURE has $\\mathrm{Tr}(\\rho^{2})<1$, with the minimum $1/d$ reached by the maximally mixed state in $d$ dimensions. The quantity $\\mathrm{Tr}(\\rho^{2})$ is called the purity, and the distinction matters physically: a superposition and a statistical mixture of the same two states give different interference, and only the density matrix formalism keeps them apart.",
      "tags": [
        "density matrix",
        "purity",
        "mixed states"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-04",
      "lane": "em",
      "sub": "plasma-frequency",
      "type": "NAT",
      "stem": "A region of the ionosphere has free-electron number density $n=1.0\\times10^{12}\\,\\mathrm{m^{-3}}$. Using $\\omega_p=\\sqrt{\\dfrac{ne^{2}}{\\varepsilon_0m_e}}$ with $e=1.602\\times10^{-19}\\,\\mathrm{C}$, $\\varepsilon_0=8.854\\times10^{-12}\\,\\mathrm{F\\,m^{-1}}$ and $m_e=9.109\\times10^{-31}\\,\\mathrm{kg}$, the plasma FREQUENCY $f_p=\\omega_p/2\\pi$, in MHz (one decimal place), is",
      "opts": [],
      "ans": "8.6 to 9.3",
      "sol": "$\\dfrac{ne^{2}}{\\varepsilon_0m_e}=\\dfrac{(1.0\\times10^{12})(1.602\\times10^{-19})^{2}}{(8.854\\times10^{-12})(9.109\\times10^{-31})}=\\dfrac{2.566\\times10^{-26}}{8.065\\times10^{-42}}=3.182\\times10^{15}$, so $\\omega_p=5.64\\times10^{7}\\,\\mathrm{rad\\,s^{-1}}$ and $f_p=\\dfrac{5.64\\times10^{7}}{2\\pi}=8.98\\times10^{6}\\,\\mathrm{Hz}\\approx9.0\\,\\mathrm{MHz}$. The trap is stopping at $\\omega_p$ and quoting $56.4$, confusing angular frequency with frequency. The physics is the basis of short-wave radio: below $f_p$ the dielectric function $\\varepsilon=1-\\omega_p^{2}/\\omega^{2}$ is negative, the wave is evanescent and is reflected back to the ground, while above $f_p$ it propagates straight through - which is why satellite links use frequencies far above $10\\,\\mathrm{MHz}$.",
      "tags": [
        "plasma frequency",
        "ionosphere",
        "cutoff"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-05",
      "lane": "em",
      "sub": "larmor-formula",
      "type": "MCQ",
      "stem": "A point charge $q$ moves through VACUUM in a straight line at constant velocity. Which statement is CORRECT?",
      "opts": [
        "It radiates because a charge in motion constitutes an electric current, and currents produce magnetic fields",
        "It does not radiate at all; radiation requires acceleration, the emitted power being $P=\\dfrac{q^{2}a^{2}}{6\\pi\\varepsilon_0c^{3}}$",
        "It radiates at a rate proportional to $v^{2}$, since a moving charge carries energy",
        "It radiates at a rate proportional to $v^{4}$, by analogy with Rayleigh scattering"
      ],
      "ans": 1,
      "sol": "The Larmor formula makes the criterion explicit: the radiated power depends on the ACCELERATION, not the velocity, so a uniformly moving charge radiates nothing. That has to be so by relativity - one can always boost to the charge's rest frame, where it is plainly a static Coulomb field, and whether energy is radiated cannot depend on the observer. Options B, C and D all wrongly tie radiation to velocity; a steady current does produce a magnetostatic field, but a static field transports no energy to infinity. One genuine caveat, excluded here by the word vacuum: in a MEDIUM a charge moving faster than the local phase velocity $c/n$ does radiate, which is Cherenkov emission - and even that is not a counterexample to Larmor, since it is a property of the medium rather than of the unaccelerated charge.",
      "tags": [
        "Larmor formula",
        "radiation criterion",
        "Cherenkov"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN9-06",
      "lane": "em",
      "sub": "multipole-expansion",
      "type": "MSQ",
      "stem": "The potential of a localised static charge distribution is expanded in multipoles, $V(\\mathbf{r})=\\dfrac{1}{4\\pi\\varepsilon_0}\\left[\\dfrac{Q}{r}+\\dfrac{\\mathbf{p}\\cdot\\hat{r}}{r^{2}}+\\dots\\right]$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The monopole term vanishes for an overall neutral distribution",
        "The dipole moment $\\mathbf{p}=\\int\\mathbf{r}'\\rho\\,d^{3}r'$ is independent of the choice of origin for any distribution whatsoever",
        "For a distribution of zero total charge, the dipole moment IS independent of the choice of origin",
        "Successive terms fall off with increasing powers of $1/r$, so the expansion is most useful far from the distribution"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A and D are immediate from the form of the expansion. B is the trap and C is its correct restriction. Shifting the origin by $\\mathbf{a}$ sends $\\mathbf{p}\\to\\int(\\mathbf{r}'-\\mathbf{a})\\rho\\,d^{3}r'=\\mathbf{p}-Q\\mathbf{a}$, so the dipole moment changes unless the total charge $Q$ vanishes. That is why it is meaningful to speak of the dipole moment of a water molecule or of a neutral antenna, but the dipole moment of a single point charge is whatever you want it to be - it depends entirely on where you put the origin. The same pattern continues up the hierarchy: each multipole moment is origin independent only when all the LOWER ones vanish.",
      "tags": [
        "multipole expansion",
        "dipole moment",
        "origin dependence"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-07",
      "lane": "classical",
      "sub": "kepler-third-law",
      "type": "NAT",
      "stem": "A hypothetical planet orbits the Sun with a period of $27$ years. Using Kepler's third law $T^{2}\\propto a^{3}$ and taking the Earth's orbit as $1\\,\\mathrm{AU}$ with a period of $1$ year, the semi-major axis of the planet's orbit, in astronomical units, is",
      "opts": [],
      "ans": "8.8 to 9.2",
      "sol": "In these units $T^{2}=a^{3}$ exactly, so $a=T^{2/3}=27^{2/3}=\\left(27^{1/3}\\right)^{2}=3^{2}=9$ astronomical units. Traps: taking the cube root alone and answering $3$, or inverting the exponent to get $27^{3/2}=140$. A useful check on the exponent is a known case - Jupiter at $5.2\\,\\mathrm{AU}$ has a period of $11.9$ years, and $5.2^{3/2}=11.9$. Note that the law in this simple form assumes the planet's mass is negligible; the exact statement is $T^{2}=\\dfrac{4\\pi^{2}a^{3}}{G(M+m)}$, so the total mass appears, which is precisely how binary star masses are weighed.",
      "tags": [
        "Kepler's third law",
        "orbital scaling",
        "astronomical units"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-08",
      "lane": "classical",
      "sub": "euler-rigid-body",
      "type": "MCQ",
      "stem": "A rigid body with three DISTINCT principal moments of inertia $I_1<I_2<I_3$ is set spinning in free space with no external torque. Regarding the stability of steady rotation about each principal axis,",
      "opts": [
        "rotation is stable about all three axes, since angular momentum is conserved",
        "rotation is stable only about the axis of largest moment, $I_3$",
        "rotation is unstable about $I_1$ and $I_3$, and stable about the intermediate axis $I_2$",
        "rotation is stable about $I_1$ and $I_3$, but UNSTABLE about the intermediate axis $I_2$"
      ],
      "ans": 3,
      "sol": "Linearising Euler's equations about steady rotation shows that small transverse disturbances grow exponentially only for the intermediate axis: the growth rate involves the product $(I_2-I_1)(I_2-I_3)$, which is NEGATIVE for the intermediate axis and positive for the other two, turning oscillatory solutions into growing ones. This is the tennis-racket theorem, demonstrated famously by the Dzhanibekov effect - a wing nut spinning in orbit flips end over end at regular intervals. Toss a book spinning about its intermediate axis and it will tumble every time, while about the other two axes it spins cleanly. Conservation of angular momentum, invoked in option A, is perfectly true and says nothing about stability: both $L$ and the kinetic energy are conserved throughout the tumble.",
      "tags": [
        "Euler equations",
        "intermediate axis theorem",
        "rotational stability"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN9-09",
      "lane": "classical",
      "sub": "small-oscillations",
      "type": "MSQ",
      "stem": "A conservative mechanical system is expanded about a stable equilibrium, giving kinetic and potential quadratic forms with matrices $M$ and $K$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The number of normal modes equals the number of PARTICLES in the system",
        "The normal-mode frequencies follow from the generalised eigenvalue problem $\\det\\!\\left(K-\\omega^{2}M\\right)=0$",
        "A mode of zero frequency corresponds to a direction in which the potential does not change, such as a rigid translation of the whole system",
        "Normal coordinates diagonalise the kinetic and potential energies SIMULTANEOUSLY, so the system becomes a set of independent oscillators"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B is the standard eigenvalue condition, C identifies the zero modes, and D states why normal coordinates are worth finding at all - the coupled problem separates completely. A is the trap: the count is set by the number of DEGREES OF FREEDOM, not the number of particles. A linear triatomic molecule constrained to one dimension has three degrees of freedom and three modes, one of them the zero-frequency translation; the same three atoms free in space have nine degrees of freedom, of which three are translations and two are rotations, leaving four genuine vibrational modes. Constraints reduce the count, so particles and modes coincide only by accident.",
      "tags": [
        "small oscillations",
        "normal modes",
        "degrees of freedom"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-10",
      "lane": "mathphys",
      "sub": "fourier-series",
      "type": "NAT",
      "stem": "A symmetric square wave alternates between $+1$ and $-1$ with zero mean. Its Fourier series is $f(t)=\\dfrac{4}{\\pi}\\left[\\sin\\omega t+\\dfrac{1}{3}\\sin3\\omega t+\\dfrac{1}{5}\\sin5\\omega t+\\dots\\right]$. Using Parseval's theorem, the percentage of the total power carried by the FUNDAMENTAL alone is (one decimal place)",
      "opts": [],
      "ans": "80.5 to 81.6",
      "sol": "The mean square of the square wave itself is $\\langle f^{2}\\rangle=1$, since $f=\\pm1$ everywhere. The fundamental has amplitude $4/\\pi$, and a sinusoid of amplitude $A$ has mean square $A^{2}/2$, so its power is $\\dfrac{1}{2}\\left(\\dfrac{4}{\\pi}\\right)^{2}=\\dfrac{8}{\\pi^{2}}=0.8106$. The fundamental therefore carries $81.1\\%$ of the total, and all the odd harmonics together supply the remaining $18.9\\%$ - the third alone contributes $8/(9\\pi^{2})=9.0\\%$. Parseval's theorem is doing the work: total power is the sum of the powers of the harmonics, with no cross terms, because distinct harmonics are orthogonal over a period. The trap is forgetting the factor $\\tfrac12$ relating amplitude to mean square, which gives an impossible $162\\%$.",
      "tags": [
        "Fourier series",
        "Parseval",
        "harmonic power"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN9-11",
      "lane": "mathphys",
      "sub": "delta-composite",
      "type": "MCQ",
      "stem": "Using $\\delta\\!\\left(g(x)\\right)=\\sum_i\\dfrac{\\delta(x-x_i)}{\\left|g'(x_i)\\right|}$, where the $x_i$ are the simple zeros of $g$, the integral $\\displaystyle\\int_{-\\infty}^{\\infty}\\delta\\!\\left(x^{2}-4\\right)x^{2}\\,dx$ equals",
      "opts": [
        "$1$",
        "$8$",
        "$2$",
        "$4$"
      ],
      "ans": 2,
      "sol": "Here $g(x)=x^{2}-4$ has two simple zeros, $x=\\pm2$, and $g'(x)=2x$ gives $\\left|g'(\\pm2)\\right|=4$ at each. Hence $\\delta(x^{2}-4)=\\dfrac{\\delta(x-2)+\\delta(x+2)}{4}$, and integrating against $x^{2}$ picks up $\\dfrac{4}{4}+\\dfrac{4}{4}=2$. Option B is the commonest error - evaluating $x^{2}=4$ at both roots and adding, while forgetting the Jacobian factor $1/|g'|$. Option D keeps the Jacobian but counts only one root, an easy slip when the quadratic is written in a form where the negative root is less visible. The scaling rule is the one-root special case: $\\delta(ax)=\\delta(x)/|a|$, which is why the delta function is properly a DENSITY rather than a function.",
      "tags": [
        "delta function",
        "composite argument",
        "Jacobian"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN9-12",
      "lane": "electronics",
      "sub": "integrator",
      "type": "MCQ",
      "stem": "An ideal inverting op-amp integrator has input resistor $R=100\\,\\mathrm{k}\\Omega$ and feedback capacitor $C=10\\,\\mathrm{nF}$, with supply rails at $\\pm12\\,\\mathrm{V}$. A steady $+1.0\\,\\mathrm{V}$ is applied at $t=0$ with the capacitor initially uncharged. The output reaches $-10\\,\\mathrm{V}$ after",
      "opts": [
        "$1.0\\,\\mathrm{ms}$",
        "$100\\,\\mathrm{ms}$",
        "$1.0\\,\\mathrm{s}$",
        "$10\\,\\mathrm{ms}$"
      ],
      "ans": 3,
      "sol": "The virtual earth at the inverting input forces a constant current $V_{in}/R$ through the capacitor, so the output ramps linearly: $\\dfrac{dV_{out}}{dt}=-\\dfrac{V_{in}}{RC}=-\\dfrac{1.0}{(10^{5})(10^{-8})}=-\\dfrac{1.0}{10^{-3}}=-1000\\,\\mathrm{V\\,s^{-1}}$. Reaching $-10\\,\\mathrm{V}$ therefore takes $t=\\dfrac{10}{1000}=10\\,\\mathrm{ms}$, comfortably inside the rails. Note the output is a RAMP, not the exponential of a passive RC network - the feedback holds the capacitor's left plate at $0\\,\\mathrm{V}$ so the charging current never decays. The trap answers come from using $RC=1\\,\\mathrm{ms}$ as the answer directly, or from an order-of-magnitude slip in the nanofarads. In practice a large resistor is placed across $C$, since with purely capacitive feedback the DC gain is infinite and the amplifier's input offset would ramp the output into a rail on its own.",
      "tags": [
        "op-amp integrator",
        "virtual earth",
        "ramp output"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
