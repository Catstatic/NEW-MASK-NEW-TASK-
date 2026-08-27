
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
CM.meta.scheme.forge = { p: 5, n: -1.25 };
CM.mocks.push({
  "id": "TF-CM-A1",
  "lane": "classical",
  "title": "APEX FORGE I - Canonicality, Virial, Parametric Resonance & Routhians",
  "focus": [
    "canonical-pb",
    "central-orbits",
    "constraints",
    "fluids",
    "hamiltonian",
    "lagrangian",
    "relativity",
    "rigid-body",
    "small-oscillations"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-CM-A1-Q01",
      "sub": "hamiltonian",
      "concept": "hamiltonian-versus-energy",
      "diff": "forge",
      "q": "For a mechanical system, which statement about the Hamiltonian $H$ and the total energy $E$ is correct?",
      "o": [
        "$H=E$ always, and both are always conserved",
        "$H$ is conserved whenever $L$ has no explicit time dependence, but $H=E$ requires in addition that the constraints be time independent",
        "$H=E$ always, but $H$ is conserved only if the constraints are time independent",
        "$H$ is conserved only if $H=E$"
      ],
      "a": 1,
      "sol": "Two logically independent conditions are at work and conflating them is the standard error. CONSERVATION follows from $\\dfrac{dH}{dt}=-\\dfrac{\\partial L}{\\partial t}$: if the Lagrangian has no explicit time dependence then $H$ is a constant of the motion, full stop. IDENTIFICATION with the energy is separate and requires the kinetic energy to be a homogeneous quadratic function of the generalised velocities, which holds only when the transformation to generalised coordinates is free of explicit time - that is, when the constraints are scleronomic. A bead on a wire rotating at imposed constant angular velocity is the standard counterexample: the constraint is rheonomic, so $H\\neq E$, yet $\\partial L/\\partial t=0$ and $H$ IS conserved. Conversely one can construct systems where $H=E$ but neither is conserved, as with an explicitly time-dependent potential. Option A and option C both assert $H=E$ unconditionally, which is exactly the claim the rotating-wire example refutes.",
      "vfy": "dH/dt = -dL/dt (explicit). H=E iff T is homogeneous quadratic in qdot, i.e. scleronomic constraints. Rotating-wire bead: H conserved but H != E."
    },
    {
      "id": "TF-CM-A1-Q02",
      "sub": "canonical-pb",
      "concept": "poisson-bracket-canonicality",
      "diff": "forge",
      "q": "The transformation $Q=\\ln\\!\\left(\\dfrac{\\sin p}{q}\\right)$, $P=q\\cot p$ is",
      "o": [
        "not canonical, since $\\{Q,P\\}=0$",
        "canonical only for $p=\\pi/2$",
        "canonical, since $\\{Q,P\\}=1$",
        "not canonical, since $Q$ is not real for all $q$"
      ],
      "a": 2,
      "sol": "A transformation is canonical precisely when the fundamental Poisson bracket is preserved, $\\{Q,P\\}_{q,p}=\\dfrac{\\partial Q}{\\partial q}\\dfrac{\\partial P}{\\partial p}-\\dfrac{\\partial Q}{\\partial p}\\dfrac{\\partial P}{\\partial q}=1$. Here $\\dfrac{\\partial Q}{\\partial q}=-\\dfrac1q$, $\\dfrac{\\partial Q}{\\partial p}=\\cot p$, $\\dfrac{\\partial P}{\\partial q}=\\cot p$ and $\\dfrac{\\partial P}{\\partial p}=-q\\csc^{2}p$. Substituting gives $\\left(-\\tfrac1q\\right)\\left(-q\\csc^{2}p\\right)-\\cot^{2}p=\\csc^{2}p-\\cot^{2}p=1$, using the identity $\\csc^{2}-\\cot^{2}=1$. The transformation is therefore canonical everywhere it is defined. Option D raises a real but irrelevant objection: the domain restriction that keeps $\\sin p/q$ positive limits WHERE the transformation applies, but canonicality is a local statement about the bracket and is unaffected. The deeper significance is that canonical transformations preserve the form of Hamilton's equations and the phase-space volume element, by Liouville's theorem; this particular one is the textbook example that converts the harmonic oscillator into action-angle variables in a single step.",
      "vfy": "sympy: {Q,P} = dQ/dq*dP/dp - dQ/dp*dP/dq = csc^2(p) - cot^2(p) = 1 identically. Canonical."
    },
    {
      "id": "TF-CM-A1-Q03",
      "sub": "small-oscillations",
      "concept": "double-pendulum-mode-ratio",
      "diff": "forge",
      "q": "A planar double pendulum has equal masses and equal lengths $l$. The ratio of its higher normal mode frequency to its lower one is closest to",
      "o": [
        "$2.41$",
        "$2.00$",
        "$1.41$",
        "$3.41$"
      ],
      "a": 0,
      "sol": "Linearising for small amplitudes and solving the generalised eigenvalue problem gives $\\omega^{2}=\\left(2\\mp\\sqrt2\\right)\\dfrac{g}{l}$, so $\\omega_{\\pm}=\\sqrt{2\\pm\\sqrt2}\\,\\sqrt{g/l}$, numerically $0.765$ and $1.848$ in units of $\\sqrt{g/l}$. Their ratio is $\\sqrt{\\dfrac{2+\\sqrt2}{2-\\sqrt2}}=1+\\sqrt2=2.414$, an exact and rather elegant result. Option D quotes $2+\\sqrt2=3.41$, the ratio of the SQUARED frequencies, and is the answer obtained by forgetting to take the square root at the end. Option B is a plausible round guess with no derivation behind it. The two modes have clear physical characters: in the low-frequency mode the bobs swing in phase, so the system behaves like a single longer pendulum, while in the high-frequency mode they swing in antiphase with the lower bob moving farther. Because the ratio $1+\\sqrt2$ is irrational, the general motion never exactly repeats - the double pendulum is quasiperiodic at small amplitude and famously chaotic at large amplitude.",
      "vfy": "w^2 = (2 -+ sqrt2) g/l -> 0.58579 and 3.41421; w = 0.76537, 1.84776 sqrt(g/l); ratio = 2.41421 = 1+sqrt(2). Squared-frequency ratio 3.41421 is the trap."
    },
    {
      "id": "TF-CM-A1-Q04",
      "sub": "central-orbits",
      "concept": "power-law-orbit-stability",
      "diff": "forge",
      "q": "A particle moves in a central force $F(r)=-kr^{n}$ with $k>0$. Circular orbits are STABLE against small radial perturbations provided",
      "o": [
        "$n>-2$",
        "$n<-3$",
        "$n=1$ or $n=-2$ only",
        "$n>-3$"
      ],
      "a": 3,
      "sol": "Stability requires the effective potential $V_{\\mathrm{eff}}=V(r)+\\dfrac{L^{2}}{2mr^{2}}$ to have a MINIMUM at the circular radius. Evaluating $V''_{\\mathrm{eff}}>0$ at that radius yields the condition $\\dfrac{F'(r)}{F(r)}+\\dfrac{3}{r}>0$, which for the power law $F\\propto-r^{n}$ reduces to $n+3>0$, i.e. $n>-3$. Both the inverse-square force ($n=-2$) and the harmonic force ($n=1$) satisfy it comfortably, whereas an inverse-cube force sits exactly at the marginal boundary and an inverse-fourth-power force gives orbits that spiral away. Option A applies too strict a bound and would wrongly exclude $n=-2.5$. Option C confuses stability with CLOSURE: Bertrand's theorem states that only $n=1$ and $n=-2$ produce orbits that close on themselves after one radial period, but a great many other exponents give perfectly stable orbits that simply precess. Distinguishing stability from closure is the whole point of the question, and it is why planetary perihelion precession is a sensitive probe of any departure from an exact inverse-square law.",
      "vfy": "V_eff'' > 0 at r_c gives F'/F + 3/r > 0 -> n > -3 for F ~ -r^n. Bertrand closure: only n=1, n=-2."
    },
    {
      "id": "TF-CM-A1-Q05",
      "sub": "rigid-body",
      "concept": "free-precession-of-a-symmetric-top",
      "diff": "forge",
      "q": "A torque-free symmetric top has moments of inertia $I_1=I_2$ and $I_3$. Its angular velocity vector precesses about the SYMMETRY AXIS, as seen in the body frame, at the rate",
      "o": [
        "$\\Omega=\\dfrac{\\left(I_3-I_1\\right)\\omega_3}{I_1}$",
        "$\\Omega=\\dfrac{I_3\\omega_3}{I_1}$",
        "$\\Omega=\\omega_3$",
        "$\\Omega=\\dfrac{\\left(I_3-I_1\\right)\\omega_3}{I_3}$"
      ],
      "a": 0,
      "sol": "Euler's equations with no applied torque give $\\dot{\\omega}_3=0$, so $\\omega_3$ is constant, while the transverse components obey $\\dot{\\omega}_1=-\\Omega\\omega_2$ and $\\dot{\\omega}_2=+\\Omega\\omega_1$ with $\\Omega=\\dfrac{\\left(I_3-I_1\\right)\\omega_3}{I_1}$. The transverse vector therefore rotates at uniform rate $\\Omega$ about the body's symmetry axis while keeping constant magnitude. Note the structure: $\\Omega$ vanishes when $I_3=I_1$, as it must, since a spherical top has every axis as a principal axis and no precession is defined. The Earth is the classic application. Its dynamical oblateness is $(I_3-I_1)/I_1=0.00327$, predicting a free precession period of $1/0.00327\\approx306$ sidereal days. The observed Chandler wobble is about $433$ days, and the discrepancy is not an error but real physics - the Earth is not rigid, and its elastic yielding lengthens the period. Option C would make the precession as fast as the spin itself, which no nearly-spherical body exhibits.",
      "vfy": "Omega = (I3-I1)*w3/I1. Earth: (I3-I1)/I1 = 0.00327 -> 305.8 day prediction vs 433 day observed Chandler wobble (elastic correction)."
    },
    {
      "id": "TF-CM-A1-Q06",
      "sub": "central-orbits",
      "concept": "restricted-three-body-l4-stability",
      "diff": "forge",
      "q": "In the circular restricted three-body problem, the triangular Lagrange points $L_4$ and $L_5$ are linearly stable provided the mass ratio of the two primaries satisfies",
      "o": [
        "$m_1/m_2>1$",
        "$m_1/m_2>24.96$",
        "any ratio; they are always stable",
        "$m_1/m_2>100$"
      ],
      "a": 1,
      "sol": "Linearising the motion about the equilateral points and requiring the characteristic roots to be purely imaginary gives the condition $\\dfrac{m_1m_2}{\\left(m_1+m_2\\right)^{2}}<\\dfrac{1}{27}$, equivalent to $m_1/m_2>\\dfrac{25+\\sqrt{621}}{2}=24.96$. The Sun-Jupiter ratio is about $1047$ and the Earth-Moon ratio about $81$, so both comfortably satisfy it - which is why the Jupiter Trojan asteroids occupy the Sun-Jupiter $L_4$ and $L_5$ points in their thousands and have been stable there for the age of the solar system. Option C ignores the criterion entirely. What makes these points remarkable is that they are MAXIMA of the effective potential, so a naive energy argument predicts instability; the stabilising agent is the Coriolis force, which curls a displaced particle back into a tadpole orbit around the equilibrium. The collinear points $L_1$, $L_2$ and $L_3$ have no such rescue and are unstable for every mass ratio, which is why spacecraft stationed at Sun-Earth $L_2$ must burn fuel periodically to hold position.",
      "vfy": "Stability: m1*m2/(m1+m2)^2 < 1/27 -> m1/m2 > (25+sqrt(621))/2 = 24.9599. Sun/Jupiter=1047, Earth/Moon=81.3, both stable."
    },
    {
      "id": "TF-CM-A1-Q07",
      "sub": "lagrangian",
      "concept": "quality-factor-energy-decay",
      "diff": "forge",
      "q": "A lightly damped oscillator has quality factor $Q=100$. The number of oscillation periods over which its stored ENERGY falls to $1/e$ of its initial value is closest to",
      "o": [
        "$100$",
        "$31.8$",
        "$15.9$",
        "$63.7$"
      ],
      "a": 2,
      "sol": "By definition $Q=\\dfrac{\\omega_0}{\\gamma}$, where the amplitude decays as $e^{-\\gamma t/2}$ and the energy, being quadratic in amplitude, decays as $e^{-\\gamma t}$. The energy falls to $1/e$ after $t=1/\\gamma$, which in units of the period $T=2\\pi/\\omega_0$ is $\\dfrac{t}{T}=\\dfrac{\\omega_0}{2\\pi\\gamma}=\\dfrac{Q}{2\\pi}=\\dfrac{100}{6.283}=15.9$ periods. Option B, $31.8$, is $Q/\\pi$ and is the number of periods for the AMPLITUDE to fall to $1/e$ - exactly twice as long, since energy goes as amplitude squared. Distinguishing the two is the whole exercise. Option A treats $Q$ itself as a period count, which is the loosest form of the same confusion. The cleanest way to remember the definition is through the per-cycle energy budget: $Q=2\\pi\\times$ (energy stored) / (energy lost per cycle), so a $Q$ of $100$ means the oscillator loses about $2\\pi/100\\approx6\\%$ of its energy each cycle. Quartz crystals reach $Q\\sim10^{6}$ and optical cavities far more, which is why both make excellent frequency references.",
      "vfy": "Energy ~ exp(-gamma t), tau_E = 1/gamma; periods = Q/(2 pi) = 15.9155. Amplitude 1/e takes Q/pi = 31.8310 periods."
    },
    {
      "id": "TF-CM-A1-Q08",
      "sub": "relativity",
      "concept": "relativistic-lagrangian-form",
      "diff": "forge",
      "q": "For a relativistic free particle the correct Lagrangian is",
      "o": [
        "$L=-\\dfrac{mc^{2}}{\\gamma}$",
        "$L=\\gamma mc^{2}$",
        "$L=\\left(\\gamma-1\\right)mc^{2}$",
        "$L=\\tfrac12mv^{2}$"
      ],
      "a": 0,
      "sol": "The relativistic Lagrangian is $L=-mc^{2}\\sqrt{1-v^{2}/c^{2}}=-mc^{2}/\\gamma$, which is NOT the kinetic energy and not $T-V$ in the familiar sense. It is validated by the momentum it generates: $p=\\dfrac{\\partial L}{\\partial v}=\\dfrac{mv}{\\sqrt{1-v^{2}/c^{2}}}=\\gamma mv$, the correct relativistic momentum. The Hamiltonian then follows as $H=pv-L=\\gamma mc^{2}$, the correct total energy, so the formalism is consistent even though $L$ itself has no simple energy interpretation. Option C is the relativistic KINETIC energy, a genuine and useful quantity but the wrong object to place in the action. Expanding the correct form for small $v$ gives $L\\approx-mc^{2}+\\tfrac12mv^{2}$, which differs from the Newtonian Lagrangian only by the constant $-mc^{2}$ - and an additive constant changes nothing, since it contributes a pure boundary term to the action. That is the check worth running on any proposed relativistic Lagrangian: it must reduce to $\\tfrac12mv^{2}$ up to an irrelevant constant in the non-relativistic limit.",
      "vfy": "L = -mc^2/gamma; p = dL/dv = gamma m v (correct); H = pv - L = gamma mc^2 (correct). Small-v expansion: -mc^2 + (1/2)mv^2."
    },
    {
      "id": "TF-CM-A1-Q09",
      "sub": "lagrangian",
      "concept": "noether-invariance",
      "diff": "forge",
      "q": "A Lagrangian is invariant under the continuous transformation $q\\rightarrow q+\\epsilon$ for infinitesimal constant $\\epsilon$. Noether's theorem guarantees that the conserved quantity is",
      "o": [
        "the energy",
        "$\\dfrac{\\partial L}{\\partial\\dot{q}}$",
        "the Hamiltonian",
        "$\\dot{q}$"
      ],
      "a": 1,
      "sol": "Invariance under a constant SHIFT of $q$ means $\\partial L/\\partial q=0$, so $q$ is a cyclic coordinate. The Euler-Lagrange equation $\\dfrac{d}{dt}\\dfrac{\\partial L}{\\partial\\dot{q}}=\\dfrac{\\partial L}{\\partial q}=0$ then makes the conjugate momentum $p=\\partial L/\\partial\\dot{q}$ a constant of the motion. This is Noether's theorem in its simplest incarnation: translational symmetry gives momentum conservation, and by the same route rotational symmetry gives angular momentum and time-translation symmetry gives energy. Option A and option C name the invariant associated with a different symmetry, namely invariance under time translation, which is a separate hypothesis not stated here. Option D is a common but revealing error - the VELOCITY is not conserved in general, only the conjugate momentum. The two coincide for a free particle, where $p=m\\dot{q}$, but part company the moment a velocity-dependent interaction appears. A charged particle in a magnetic field is the standard illustration: the canonical momentum is $p=m\\dot{q}+qA$, and it is that combination, not $m\\dot{q}$, which is conserved along a symmetry direction.",
      "vfy": "dL/dq = 0 -> d/dt(dL/dqdot) = 0 -> p = dL/dqdot conserved. In a magnetic field p = m qdot + qA, so canonical and kinetic momentum differ."
    },
    {
      "id": "TF-CM-A1-Q10",
      "sub": "central-orbits",
      "concept": "virial-theorem-time-average",
      "diff": "forge",
      "q": "For a bound system of particles interacting through a potential $V\\propto r^{n}$, the time averages of kinetic and potential energy satisfy",
      "o": [
        "$\\langle T\\rangle=\\langle V\\rangle$",
        "$\\langle T\\rangle=-\\langle V\\rangle$",
        "$2\\langle T\\rangle=-n\\langle V\\rangle$",
        "$2\\langle T\\rangle=n\\langle V\\rangle$"
      ],
      "a": 3,
      "sol": "Starting from the virial $G=\\sum_i\\mathbf{p}_i\\cdot\\mathbf{r}_i$ and noting that $\\langle dG/dt\\rangle=0$ for bounded motion, one obtains $2\\langle T\\rangle=-\\left\\langle\\sum\\mathbf{F}_i\\cdot\\mathbf{r}_i\\right\\rangle$. For a homogeneous potential $V\\propto r^{n}$, Euler's theorem gives $\\mathbf{F}\\cdot\\mathbf{r}=-nV$, so $2\\langle T\\rangle=n\\langle V\\rangle$. Testing the two familiar cases confirms the sign convention: gravity and the Coulomb attraction have $n=-1$, giving $2\\langle T\\rangle=-\\langle V\\rangle$, so $\\langle T\\rangle=-E$ and the total energy is negative as a bound orbit demands; the harmonic oscillator has $n=2$, giving $\\langle T\\rangle=\\langle V\\rangle$, the familiar equipartition between kinetic and potential energy in simple harmonic motion. Option A and option B are those two SPECIAL cases quoted as though they were the general law, and option C carries the wrong overall sign. The theorem is the standard tool for weighing astronomical systems, and its application to the Coma cluster in 1933 gave Zwicky the first evidence for dark matter.",
      "vfy": "2<T> = n<V> for V ~ r^n. n=-1 (gravity): 2<T> = -<V>, <T> = -E. n=2 (SHO): <T> = <V>."
    },
    {
      "id": "TF-CM-A1-Q11",
      "sub": "constraints",
      "concept": "parametric-resonance-condition",
      "diff": "forge",
      "q": "A pendulum's support is driven vertically at angular frequency $\\omega_d$, so that its effective length or gravity is modulated. Parametric resonance is STRONGEST when",
      "o": [
        "$\\omega_d=\\omega_0$",
        "$\\omega_d=\\tfrac12\\omega_0$",
        "$\\omega_d=2\\omega_0$",
        "$\\omega_d=\\sqrt2\\,\\omega_0$"
      ],
      "a": 2,
      "sol": "Parametric driving modulates a PARAMETER of the oscillator rather than applying an external force, and the resulting Mathieu equation has its principal instability tongue at $\\omega_d=2\\omega_0$. The reason is geometric: the restoring parameter must be pumped twice per oscillation cycle, once at each extreme of the swing, so that energy is injected on both halves of the motion. Anyone who has stood on a playground swing has used it - the rider squats and rises twice per period, not once. Option A is the trap of importing ordinary DRIVEN resonance, where an external force at $\\omega_0$ pumps the system; that is a different mechanism entirely, and the distinction between forcing a coordinate and modulating a parameter is the point of the question. Weaker resonance tongues do exist at $\\omega_d=2\\omega_0/n$ for integer $n$, but they narrow rapidly and require progressively larger modulation depth to overcome damping. A further signature separates the two phenomena: parametric resonance grows EXPONENTIALLY from an arbitrarily small initial amplitude, whereas ordinary resonance grows only linearly in time.",
      "vfy": "Mathieu equation principal instability at omega_d = 2*omega_0; sub-harmonic tongues at 2*omega_0/n narrow rapidly. Growth is exponential, unlike linear growth in driven resonance."
    },
    {
      "id": "TF-CM-A1-Q12",
      "sub": "fluids",
      "concept": "routhian-cyclic-reduction",
      "diff": "forge",
      "q": "In a system with a cyclic coordinate $\\varphi$, the Routhian $R=L-p_\\varphi\\dot{\\varphi}$ is used to eliminate that degree of freedom. The Routhian behaves as",
      "o": [
        "a Hamiltonian in all variables",
        "a Lagrangian in all variables, including $\\varphi$",
        "a Hamiltonian in the non-cyclic variables and a Lagrangian in $\\varphi$",
        "a Lagrangian in the remaining non-cyclic variables and a Hamiltonian in $\\varphi$"
      ],
      "a": 3,
      "sol": "The Routhian is a partial Legendre transform: it swaps only the cyclic velocity $\\dot{\\varphi}$ for its conjugate momentum $p_\\varphi$, leaving every other coordinate in Lagrangian form. Consequently the non-cyclic coordinates continue to obey ordinary Euler-Lagrange equations derived from $R$, while $\\varphi$ obeys Hamilton-like equations in which $p_\\varphi$ is simply a conserved constant. The practical payoff is a genuine reduction in the number of degrees of freedom, with $p_\\varphi$ demoted from a dynamical variable to a fixed parameter appearing in the reduced problem. The most familiar instance is the central-force problem: eliminating the azimuthal angle turns a two-dimensional problem into a one-dimensional radial one, and the angular momentum reappears inside the effective potential as the centrifugal term $L^{2}/2mr^{2}$. Option A describes the FULL Legendre transform, which is the Hamiltonian itself and discards the advantage of keeping the remaining coordinates in Lagrangian form. Option C reverses which set is treated in which formalism.",
      "vfy": "R = L - p_phi*qdot_phi: partial Legendre transform. Non-cyclic coords keep Euler-Lagrange form; p_phi is a conserved constant. Central force: centrifugal term L^2/(2mr^2) emerges."
    }
  ]
});
