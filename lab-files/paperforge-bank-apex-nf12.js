window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-12"] = {
  "id": "pf-apex-nf-12",
  "label": "APEX TEXT XII — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N12",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "First EXAM-WEIGHTED text set: lanes chosen by GATE PH weightage rather than by flat balancing, so quantum x4 and EM x3 lead, with classical x2 and one each of math-physics, nuclear and atomic. Virial theorem, Larmor precession, degenerate perturbation theory, STM tunnelling, displacement current, the vector potential and Aharonov-Bohm, dielectric boundary matching, the scattering Jacobian, a rheonomic bead-on-hoop, the delta derivative, D-T energy sharing and line-broadening mechanisms. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 3,
    "MCQ": 6,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN12-01",
      "lane": "quantum",
      "sub": "virial-theorem",
      "type": "NAT",
      "stem": "For the ground state of the hydrogen atom the total energy is $-13.6\\,\\mathrm{eV}$. Using the quantum virial theorem for a Coulomb potential, the expectation value of the KINETIC energy $\\langle T\\rangle$, in eV, is",
      "opts": [],
      "ans": "13.3 to 13.9",
      "sol": "For a potential homogeneous of degree $n$ the virial theorem gives $2\\langle T\\rangle=n\\langle V\\rangle$. The Coulomb potential has $n=-1$, so $2\\langle T\\rangle=-\\langle V\\rangle$, i.e. $\\langle V\\rangle=-2\\langle T\\rangle$. Substituting into $E=\\langle T\\rangle+\\langle V\\rangle$ gives $E=\\langle T\\rangle-2\\langle T\\rangle=-\\langle T\\rangle$, hence $\\langle T\\rangle=-E=+13.6\\,\\mathrm{eV}$ and $\\langle V\\rangle=-27.2\\,\\mathrm{eV}$. The kinetic energy is POSITIVE even though the total energy is negative - binding comes from the potential term outrunning it. Traps: answering $-13.6$ by copying the total energy's sign, or $6.8$ by halving. A useful cross-check is that $\\langle V\\rangle=-27.2\\,\\mathrm{eV}$ equals $-e^{2}/4\\pi\\varepsilon_0a_0$ evaluated at the Bohr radius, exactly as the theorem demands.",
      "tags": [
        "virial theorem",
        "Coulomb potential",
        "expectation values"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-02",
      "lane": "quantum",
      "sub": "spin-precession",
      "type": "MCQ",
      "stem": "A spin-$\\tfrac{1}{2}$ particle is prepared in the eigenstate of $\\hat{S}_x$ with eigenvalue $+\\hbar/2$ and placed in a uniform field $\\mathbf{B}=B\\hat{z}$. With $\\omega=\\gamma B$, the expectation value $\\langle S_x\\rangle(t)$ is",
      "opts": [
        "$\\dfrac{\\hbar}{2}$, constant in time, since $\\hat{S}_x$ commutes with the Hamiltonian",
        "$\\dfrac{\\hbar}{2}e^{-\\omega t}$, decaying as the spin relaxes into the field direction",
        "$\\dfrac{\\hbar}{2}\\cos\\omega t$, the spin precessing in the $xy$ plane",
        "$0$ for all $t>0$, because the initial state is not an energy eigenstate"
      ],
      "ans": 2,
      "sol": "The Hamiltonian is $\\hat{H}=-\\gamma B\\hat{S}_z$, so $\\hat{S}_z$ is conserved but $\\hat{S}_x$ is not: $[\\hat{S}_x,\\hat{S}_z]\\neq0$, which kills A immediately. Ehrenfest's theorem gives $\\dfrac{d\\langle\\mathbf{S}\\rangle}{dt}=\\gamma\\langle\\mathbf{S}\\rangle\\times\\mathbf{B}$, the classical precession equation, so the vector sweeps around $\\hat{z}$ at the Larmor frequency with $\\langle S_x\\rangle=\\dfrac{\\hbar}{2}\\cos\\omega t$ and $\\langle S_y\\rangle=-\\dfrac{\\hbar}{2}\\sin\\omega t$, while $\\langle S_z\\rangle=0$ throughout. Option B invents dissipation - Schrodinger evolution is unitary, and a closed spin in a static field never relaxes; that requires coupling to a bath. Option D confuses 'not stationary' with 'zero', but a superposition of the two $\\hat{S}_z$ eigenstates keeps a definite phase relationship whose interference is precisely the precession.",
      "tags": [
        "Larmor precession",
        "Ehrenfest theorem",
        "unitary evolution"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN12-03",
      "lane": "quantum",
      "sub": "degenerate-perturbation",
      "type": "MSQ",
      "stem": "A perturbation $\\hat{H}'$ acts on a set of degenerate unperturbed states. Which statement(s) is/are CORRECT?",
      "opts": [
        "The first-order shifts are the DIAGONAL elements $\\langle n|\\hat{H}'|n\\rangle$ evaluated in any convenient basis of the degenerate subspace",
        "The correct zeroth-order states are the eigenvectors of $\\hat{H}'$ restricted to the degenerate subspace",
        "If $\\hat{H}'$ is already diagonal in the chosen basis, ordinary non-degenerate perturbation theory may be used directly",
        "A symmetry operator commuting with both $\\hat{H}_0$ and $\\hat{H}'$ can be used to pre-select a basis in which the perturbation is block-diagonal"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "The whole point of degenerate perturbation theory is that the naive formula fails. One must DIAGONALISE the matrix of $\\hat{H}'$ within the degenerate subspace; its eigenvalues are the first-order shifts and its eigenvectors are the correct zeroth-order states, giving B. If the matrix happens to be diagonal already, those conditions are met trivially and the ordinary formula applies, giving C. D is standard practice - choosing simultaneous eigenstates of a good symmetry (parity, $\\hat{L}_z$, and so on) blocks the matrix and often makes it diagonal without any work, which is why the linear Stark effect is set up in the parabolic basis. A is the trap. It quietly says 'any convenient basis', but off-diagonal elements within the degenerate subspace are generally non-zero, and ignoring them gives wrong shifts and a divergent second order from the vanishing energy denominator.",
      "tags": [
        "degenerate perturbation theory",
        "secular matrix",
        "good quantum numbers"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-04",
      "lane": "quantum",
      "sub": "tunnelling-current",
      "type": "MCQ",
      "stem": "In a scanning tunnelling microscope the tunnelling current through the vacuum gap varies as $I\\propto e^{-2\\kappa d}$ with $\\kappa=\\sqrt{2m\\phi}/\\hbar$. For a work function $\\phi\\approx4\\,\\mathrm{eV}$, $\\kappa\\approx10^{10}\\,\\mathrm{m^{-1}}$. Increasing the gap by $0.1\\,\\mathrm{nm}$ - about one atomic diameter - changes the current by roughly a factor",
      "opts": [
        "$e^{-2}\\approx0.14$, a drop of nearly an order of magnitude",
        "$e^{-0.2}\\approx0.82$, a drop of under a fifth",
        "$0.5$, since the current simply halves per atomic step",
        "$e^{-20}\\approx2\\times10^{-9}$, so the current vanishes entirely"
      ],
      "ans": 0,
      "sol": "The exponent changes by $2\\kappa\\,\\Delta d=2(10^{10})(10^{-10})=2$, so the current falls by $e^{-2}\\approx0.135$ - very nearly one order of magnitude for ONE atomic diameter. This ferocious sensitivity is exactly why the STM achieves atomic resolution: essentially all the current flows through the single foremost atom of the tip, since any atom set back by one diameter contributes roughly a tenth as much. Option B drops the factor $2$ AND misplaces a decade, using $\\kappa\\Delta d=0.1$. Option D overshoots by a factor of ten in the exponent, $\\Delta d=1\\,\\mathrm{nm}$ rather than $0.1\\,\\mathrm{nm}$. Option C invents a linear rule of thumb where the physics is exponential.",
      "tags": [
        "quantum tunnelling",
        "STM",
        "exponential sensitivity"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN12-05",
      "lane": "em",
      "sub": "displacement-current",
      "type": "NAT",
      "stem": "A parallel-plate capacitor with circular plates of radius $R=5.0\\,\\mathrm{cm}$ is being charged so that the conduction current in the leads is $2.0\\,\\mathrm{A}$. Between the plates, at a radial distance $r=2.5\\,\\mathrm{cm}$ from the axis, the magnitude of the magnetic field, in microtesla, is",
      "opts": [],
      "ans": "3.8 to 4.2",
      "sol": "Inside the gap there is no conduction current, but the changing electric flux supplies a displacement current with the SAME total value, $2.0\\,\\mathrm{A}$, spread uniformly over the plate area. The fraction enclosed by an Amperian loop of radius $r$ is $I_{\\mathrm{enc}}=I\\dfrac{r^{2}}{R^{2}}=2.0\\times\\dfrac{(0.025)^{2}}{(0.050)^{2}}=0.50\\,\\mathrm{A}$. Then $B=\\dfrac{\\mu_0I_{\\mathrm{enc}}}{2\\pi r}=\\dfrac{(4\\pi\\times10^{-7})(0.50)}{2\\pi(0.025)}=4.0\\times10^{-6}\\,\\mathrm{T}$. Equivalently $B=\\dfrac{\\mu_0Ir}{2\\pi R^{2}}$, linear in $r$ inside, matching the field of a uniform current-carrying wire. Traps: using the full $2.0\\,\\mathrm{A}$ gives $16\\,\\mu\\mathrm{T}$, and scaling as $r/R$ rather than $r^{2}/R^{2}$ gives $8.0\\,\\mu\\mathrm{T}$.",
      "tags": [
        "displacement current",
        "Ampere-Maxwell law",
        "enclosed fraction"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-06",
      "lane": "em",
      "sub": "magnetic-vector-potential",
      "type": "MSQ",
      "stem": "Concerning the magnetic vector potential $\\mathbf{A}$ defined by $\\mathbf{B}=\\nabla\\times\\mathbf{A}$, which statement(s) is/are CORRECT?",
      "opts": [
        "$\\mathbf{A}$ is not unique: adding the gradient of any scalar function leaves $\\mathbf{B}$ unchanged",
        "Because only $\\mathbf{B}$ is measurable, $\\mathbf{A}$ can have no observable consequences whatsoever",
        "In the Coulomb gauge $\\nabla\\cdot\\mathbf{A}=0$, and for magnetostatics each Cartesian component obeys a Poisson equation",
        "The canonical momentum of a charge in a field is $\\mathbf{p}=m\\mathbf{v}+q\\mathbf{A}$, which is itself gauge dependent"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A is the gauge freedom: $\\nabla\\times(\\nabla\\chi)=0$ identically, so $\\mathbf{A}\\to\\mathbf{A}+\\nabla\\chi$ changes nothing physical. Imposing $\\nabla\\cdot\\mathbf{A}=0$ reduces Ampere's law to $\\nabla^{2}\\mathbf{A}=-\\mu_0\\mathbf{J}$, three Poisson equations, giving C. D is the standard minimal-coupling result, and the canonical momentum genuinely does shift under a gauge change - which is fine, because it is not the measured momentum. B is the trap, and it is the interesting one. The Aharonov-Bohm effect shows that a charged particle travelling through a region of ZERO field can still pick up a measurable phase $\\dfrac{q}{\\hbar}\\oint\\mathbf{A}\\cdot d\\boldsymbol{\\ell}$, set by the enclosed flux. What is observable is the gauge-invariant loop integral, not $\\mathbf{A}$ pointwise - so $\\mathbf{A}$ is more than mere bookkeeping.",
      "tags": [
        "gauge freedom",
        "Coulomb gauge",
        "Aharonov-Bohm"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-07",
      "lane": "em",
      "sub": "dielectric-boundary",
      "type": "MCQ",
      "stem": "A parallel-plate capacitor is filled with a dielectric slab of permittivity $\\varepsilon_r=4$ occupying HALF the gap, the interface being parallel to the plates. With a free charge density $\\sigma_f$ on the plates, the ratio of the electric field in the vacuum half to that in the dielectric half is",
      "opts": [
        "$1:1$, since the field between capacitor plates is uniform",
        "$1:4$, the field being larger inside the dielectric",
        "$2:1$, following the square root of the permittivity ratio",
        "$4:1$, the field being reduced inside the dielectric by the factor $\\varepsilon_r$"
      ],
      "ans": 3,
      "sol": "The interface is perpendicular to the field, so the relevant matching condition is on the NORMAL component of $\\mathbf{D}$: with no free charge at the interface, $D$ is continuous and equals $\\sigma_f$ in both media. Since $D=\\varepsilon_0\\varepsilon_rE$, $E_{\\mathrm{vac}}=\\dfrac{\\sigma_f}{\\varepsilon_0}$ while $E_{\\mathrm{diel}}=\\dfrac{\\sigma_f}{4\\varepsilon_0}$, a ratio of $4:1$. The field is SMALLER in the dielectric because bound surface charge partially cancels the free charge - which is the whole mechanism by which a dielectric raises capacitance. Option A would hold only for a single uniform medium; option B inverts the effect, and would have the dielectric concentrating the field; option C misremembers the rule as involving $\\sqrt{\\varepsilon_r}$, which belongs to the refractive index, not the electrostatic boundary condition.",
      "tags": [
        "boundary conditions",
        "normal D continuity",
        "bound charge"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN12-08",
      "lane": "classical",
      "sub": "scattering-cross-section",
      "type": "MCQ",
      "stem": "In a central-force scattering experiment the impact parameter and deflection angle are related by $b(\\theta)$. The differential cross-section is $\\dfrac{d\\sigma}{d\\Omega}=\\dfrac{b}{\\sin\\theta}\\left|\\dfrac{db}{d\\theta}\\right|$. The absolute value is required because",
      "opts": [
        "$b$ usually DECREASES as $\\theta$ increases, making the derivative negative, while an area must be positive",
        "$\\theta$ can exceed $\\pi$ for strongly attractive potentials",
        "the cross-section is defined only up to a sign convention",
        "the solid angle $d\\Omega=2\\pi\\sin\\theta\\,d\\theta$ changes sign at $\\theta=\\pi$"
      ],
      "ans": 0,
      "sol": "Physically, a particle aimed nearly head-on ($b$ small) is deflected strongly, while a distant one ($b$ large) barely deviates, so $\\theta$ is a DECREASING function of $b$ and $db/d\\theta<0$. The cross-section counts an annular area of beam, $d\\sigma=2\\pi b\\,|db|$, mapped onto the solid angle $d\\Omega=2\\pi\\sin\\theta\\,|d\\theta|$; areas are intrinsically positive, so the modulus is mandatory. Option C treats a measurable area as a convention. Option B is false for the usual definition, where $\\theta$ is confined to $[0,\\pi]$. Option D misreads the geometry: $\\sin\\theta\\geq0$ on that whole range, and the genuine issue at $\\theta=\\pi$ is the backward-glory divergence of $1/\\sin\\theta$, not a sign change.",
      "tags": [
        "differential cross-section",
        "impact parameter",
        "Jacobian"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN12-09",
      "lane": "classical",
      "sub": "constrained-lagrangian",
      "type": "MSQ",
      "stem": "A bead slides without friction on a rigid wire hoop that is forced to rotate about a vertical diameter at CONSTANT angular velocity $\\Omega$. Taking the polar angle $\\theta$ as the single generalised coordinate, which statement(s) is/are CORRECT?",
      "opts": [
        "The total mechanical energy $T+V$ of the bead is conserved, since the constraint is frictionless",
        "The Lagrangian has no explicit time dependence, so the Jacobi integral $h$ is conserved",
        "The conserved $h$ is NOT equal to $T+V$, because the constraint is rheonomic",
        "For $\\Omega$ above a critical value the equilibrium at the bottom becomes unstable and off-axis equilibria appear"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "With $\\Omega$ imposed, the kinetic energy is $T=\\tfrac{1}{2}mR^{2}\\dot{\\theta}^{2}+\\tfrac{1}{2}mR^{2}\\Omega^{2}\\sin^{2}\\theta$ and $t$ does not appear explicitly, so the Jacobi integral $h=\\dot{\\theta}\\dfrac{\\partial L}{\\partial\\dot{\\theta}}-L$ is conserved, giving B. But the constraint is RHEONOMIC - the hoop is driven - so $T$ is not homogeneous of degree two in $\\dot{\\theta}$ and $h=\\tfrac{1}{2}mR^{2}\\dot{\\theta}^{2}-\\tfrac{1}{2}mR^{2}\\Omega^{2}\\sin^{2}\\theta+mgR(1-\\cos\\theta)\\neq T+V$, giving C. Setting $\\partial h/\\partial\\theta=0$ yields $\\cos\\theta_0=g/R\\Omega^{2}$, real once $\\Omega^{2}>g/R$ - a pitchfork bifurcation, giving D. A is the trap: the external agency holding $\\Omega$ fixed must do work on the bead, so $T+V$ genuinely is NOT conserved even though nothing dissipates.",
      "tags": [
        "rheonomic constraint",
        "Jacobi integral",
        "bifurcation"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-10",
      "lane": "mathphys",
      "sub": "delta-derivative",
      "type": "NAT",
      "stem": "Evaluate the integral $\\displaystyle\\int_{-\\infty}^{\\infty}\\delta'(x-2)\\,\\left(x^{3}+x\\right)dx$, where $\\delta'$ denotes the derivative of the Dirac delta.",
      "opts": [],
      "ans": "-13.5 to -12.5",
      "sol": "The defining property of the delta derivative follows from integrating by parts and discarding the boundary term: $\\displaystyle\\int\\delta'(x-a)f(x)\\,dx=-f'(a)$. Note the MINUS sign - it is the single most common slip here. With $f(x)=x^{3}+x$ we get $f'(x)=3x^{2}+1$, so $f'(2)=13$ and the integral equals $-13$. Traps: $+13$ from forgetting the sign; $10$ from evaluating $f(2)=8+2$ as if the delta had no derivative; and $12$ from differentiating but dropping the constant term. The generalisation $\\int\\delta^{(n)}(x-a)f(x)dx=(-1)^{n}f^{(n)}(a)$ is worth remembering, since the alternating sign is exactly what makes distributions consistent under repeated integration by parts.",
      "tags": [
        "distributions",
        "delta derivative",
        "integration by parts"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN12-11",
      "lane": "nuclear",
      "sub": "fusion-energetics",
      "type": "MCQ",
      "stem": "The deuterium-tritium fusion reaction ${}^{2}\\mathrm{H}+{}^{3}\\mathrm{H}\\to{}^{4}\\mathrm{He}+n$ releases $17.6\\,\\mathrm{MeV}$. Almost exactly $80\\%$ of this energy is carried by the neutron because",
      "opts": [
        "the neutron is uncharged and so escapes the Coulomb barrier without loss",
        "the neutron is emitted first and takes whatever energy it needs",
        "the alpha particle is left in an excited state that retains most of the energy",
        "momentum conservation splits the energy inversely as the masses, and the neutron is about four times lighter than the alpha"
      ],
      "ans": 3,
      "sol": "The products separate back-to-back from an effectively stationary compound system, so their momenta are equal and opposite: $p_n=p_\\alpha$. Non-relativistically $E=\\dfrac{p^{2}}{2m}$, so the kinetic energy divides INVERSELY as the mass, $\\dfrac{E_n}{E_\\alpha}=\\dfrac{m_\\alpha}{m_n}\\approx\\dfrac{4}{1}$. The neutron therefore takes $\\dfrac{4}{5}$ of $17.6\\,\\mathrm{MeV}\\approx14.1\\,\\mathrm{MeV}$ and the alpha $3.5\\,\\mathrm{MeV}$ - the two numbers quoted in every fusion-reactor design, where the alpha stays behind to heat the plasma while the neutron escapes to breed tritium. Option A confuses the ENTRANCE channel barrier with the energy split. Option C contradicts the given $Q$-value, which already refers to ground states. Option B is not a physical argument at all.",
      "tags": [
        "Q-value sharing",
        "momentum conservation",
        "D-T fusion"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN12-12",
      "lane": "atomic",
      "sub": "line-broadening",
      "type": "MCQ",
      "stem": "A spectral line from a gas of atoms shows both natural and Doppler broadening. Which statement correctly contrasts the two mechanisms?",
      "opts": [
        "Natural broadening is Gaussian from the spread of excited-state lifetimes; Doppler broadening is Lorentzian from the velocity distribution",
        "Natural broadening is homogeneous and Lorentzian, set by the excited-state lifetime through $\\Delta\\nu\\approx1/2\\pi\\tau$; Doppler broadening is inhomogeneous and Gaussian, scaling as $\\sqrt{T/M}$",
        "Both are homogeneous and both give Lorentzian profiles, differing only in width",
        "Doppler broadening can be removed by cooling, whereas natural broadening can be removed by reducing the gas pressure"
      ],
      "ans": 1,
      "sol": "Natural broadening is the uncertainty-principle width of the excited level: every atom in the sample has the SAME Lorentzian response, so the broadening is homogeneous and $\\Delta\\nu\\approx\\dfrac{1}{2\\pi\\tau}$. Doppler broadening instead assigns each atom a different centre frequency according to its velocity along the line of sight; the Maxwell-Boltzmann distribution is Gaussian, so the envelope is Gaussian with width proportional to $\\sqrt{T/M}$, and it is inhomogeneous - the sample is a mixture of distinguishable subgroups, which is what makes Lamb-dip and saturated-absorption spectroscopy possible. The convolution of the two is the Voigt profile. Option A swaps the two line shapes outright. Option C ignores the homogeneous/inhomogeneous distinction entirely. Option D is half right - cooling does narrow the Doppler width - but natural broadening is fixed by $\\tau$ and no amount of pressure reduction removes it; pressure broadening is a THIRD, separate mechanism.",
      "tags": [
        "natural linewidth",
        "Doppler width",
        "homogeneous vs inhomogeneous"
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
