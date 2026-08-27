window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-15"] = {
  "id": "pf-apex-nf-15",
  "label": "APEX TEXT XV — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N15",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Fourth exam-weighted text set: quantum x3, EM x2, classical x2, solid state x2, atomic x2 and nuclear x1. Berry phase geometry, the path integral over all histories, the Lorentzian momentum tail of a cusped state, shielding that only works one way, toroid flux linkage, Hamilton-Jacobi as the bridge to WKB, muonic reduced mass, bcc versus fcc absences, the fcc-bcc reciprocal duality, the Lamb shift as QED, the HCl force constant and the 1.022 MeV capture window. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "MCQ": 5,
    "MSQ": 3,
    "NAT": 4
  },
  "questions": [
    {
      "id": "AN15-01",
      "lane": "quantum",
      "sub": "berry-phase",
      "type": "MCQ",
      "stem": "A quantum system is carried adiabatically around a CLOSED loop in parameter space, returning to its starting Hamiltonian. Beyond the usual dynamical phase $-\\tfrac{1}{\\hbar}\\int E\\,dt$, the state acquires a Berry phase. This geometric phase",
      "opts": [
        "can always be removed by a suitable choice of the phase of the basis states, and so has no physical content",
        "is simply the dynamical phase re-expressed in different variables",
        "vanishes for any closed loop, since the Hamiltonian returns to its initial form",
        "depends only on the GEOMETRY of the circuit traced in parameter space, not on how quickly it is traversed"
      ],
      "ans": 3,
      "sol": "The Berry phase is $\\gamma=i\\oint\\langle n|\\nabla_{\\mathbf{R}}n\\rangle\\cdot d\\mathbf{R}$, an integral over the PATH in parameter space with no reference to the elapsed time. That is exactly what distinguishes it from the dynamical phase, which does depend on duration - so B is wrong, and C mistakes the Hamiltonian returning to itself for the STATE returning to itself. Option A is the subtle one and was the reason the effect went unnoticed for decades: the integrand is indeed gauge dependent, and for an OPEN path the phase can be redefined away. But around a closed loop the total is gauge invariant modulo $2\\pi$ and genuinely observable - as an interference fringe shift, in the Aharonov-Bohm effect, or as the $\\pi$ phase a spin-$\\tfrac12$ picks up under a $2\\pi$ rotation. For a spin in a slowly rotating field the phase equals minus half the SOLID ANGLE subtended at the origin, a purely geometric quantity.",
      "tags": [
        "Berry phase",
        "adiabatic transport",
        "gauge invariance"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN15-02",
      "lane": "quantum",
      "sub": "path-integral",
      "type": "MSQ",
      "stem": "In Feynman's path-integral formulation the propagator is written as a sum over histories. Which statement(s) is/are CORRECT?",
      "opts": [
        "Only paths satisfying the classical equations of motion contribute to the sum",
        "Every path contributes a factor $e^{iS/\\hbar}$, all with the SAME magnitude and differing only in phase",
        "The classical limit emerges by stationary phase: as $\\hbar\\to0$ the dominant contribution comes from paths near the extremum of $S$",
        "The propagator is equivalent to the matrix element $\\langle x_f|e^{-i\\hat{H}T/\\hbar}|x_i\\rangle$ of the evolution operator"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B states the defining rule - amplitudes of unit modulus, so no path is preferred by weight, only by interference. C is how classical mechanics is recovered: away from the extremum, $S$ varies rapidly on the scale of $\\hbar$ and neighbouring paths cancel in pairs, while near the stationary point they add coherently, which is why the principle of least action holds at all. D is the equivalence to the Schrodinger picture. A is the trap, and it inverts the entire idea. ALL paths contribute, including wildly non-differentiable ones that zig-zag faster than light; the classical trajectory is distinguished only by the fact that its neighbours interfere constructively. If the sum were restricted to classical paths there would be no interference, no tunnelling and no quantum mechanics left in the formulation.",
      "tags": [
        "path integral",
        "stationary phase",
        "classical limit"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-03",
      "lane": "quantum",
      "sub": "momentum-space-wavefunction",
      "type": "NAT",
      "stem": "The single bound state of the attractive delta-function potential has the position-space wavefunction $\\psi(x)=\\sqrt{\\kappa}\\,e^{-\\kappa|x|}$. If the momentum of the particle is measured, the probability that the result satisfies $|p|<\\hbar\\kappa$ is (three decimal places)",
      "opts": [],
      "ans": "0.800 to 0.835",
      "sol": "Fourier transforming the two-sided exponential gives a Lorentzian amplitude, $\\phi(p)\\propto\\dfrac{1}{p^{2}+\\hbar^{2}\\kappa^{2}}$, so the momentum density is $|\\phi(p)|^{2}\\propto\\dfrac{1}{\\left(p^{2}+a^{2}\\right)^{2}}$ with $a=\\hbar\\kappa$. Using $\\displaystyle\\int\\frac{dp}{(p^{2}+a^{2})^{2}}=\\frac{p}{2a^{2}(p^{2}+a^{2})}+\\frac{1}{2a^{3}}\\arctan\\frac{p}{a}$, the total over all $p$ is $\\dfrac{\\pi}{2a^{3}}$, while the portion with $|p|<a$ is $\\dfrac{1}{2a^{3}}+\\dfrac{\\pi}{4a^{3}}$. The ratio simplifies beautifully to $P=\\dfrac{2+\\pi}{2\\pi}=\\dfrac{1}{2}+\\dfrac{1}{\\pi}=0.818$. The wide momentum tail is the price of the cusp at the origin: a kink in $\\psi$ means slowly decaying Fourier components. Traps: answering $0.5$ by assuming the median sits at $\\hbar\\kappa$, or $0.683$ by importing the Gaussian one-sigma figure, which does not apply to a Lorentzian.",
      "tags": [
        "Fourier transform",
        "momentum distribution",
        "delta-function well"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-04",
      "lane": "em",
      "sub": "electrostatic-shielding",
      "type": "MSQ",
      "stem": "A point charge $+q$ sits inside a cavity within a NEUTRAL, isolated conductor. Which statement(s) is/are CORRECT?",
      "opts": [
        "A charge $-q$ is induced on the cavity wall and $+q$ appears on the outer surface",
        "The conductor shields the exterior from the interior charge, so no field exists outside",
        "The field within the conducting material itself is zero in electrostatic equilibrium, however the interior charge is placed",
        "If the outer surface is spherical, the charge on it is distributed UNIFORMLY regardless of where the charge sits within the cavity"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A follows from a Gaussian surface drawn inside the metal, where $\\mathbf{E}=0$ forces the enclosed charge to vanish; charge conservation on a neutral conductor then puts $+q$ outside. C is the definition of equilibrium - any residual field would drive currents. D is the elegant consequence: the cavity's details are screened by the induced wall charge, so the outer surface knows only the TOTAL enclosed charge and arranges itself symmetrically. B is the trap, and it gets the direction of shielding backwards. A conductor shields its INTERIOR from outside fields, but an isolated one does not hide an interior charge: the $+q$ on the outer surface produces a perfectly ordinary external field, indistinguishable from a point charge at the centre. Only GROUNDING the conductor removes it, by letting that $+q$ flow away.",
      "tags": [
        "electrostatic shielding",
        "induced charge",
        "Faraday cage"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-05",
      "lane": "em",
      "sub": "toroid-inductance",
      "type": "NAT",
      "stem": "A toroid of rectangular cross-section has $N=500$ turns, inner radius $a=4.0\\,\\mathrm{cm}$, outer radius $b=6.0\\,\\mathrm{cm}$ and height $h=2.0\\,\\mathrm{cm}$. Its self-inductance $L=\\dfrac{\\mu_0N^{2}h}{2\\pi}\\ln\\dfrac{b}{a}$, in millihenry, is",
      "opts": [],
      "ans": "0.39 to 0.42",
      "sol": "The field inside a toroid is $B=\\dfrac{\\mu_0NI}{2\\pi r}$, which is NOT uniform across the cross-section, so the flux must be integrated over $r$ - that integration is what produces the logarithm. Evaluating the prefactor, $\\dfrac{\\mu_0N^{2}h}{2\\pi}=\\dfrac{(4\\pi\\times10^{-7})(500)^{2}(0.020)}{2\\pi}=2\\times10^{-7}\\times250000\\times0.020=1.00\\times10^{-3}$. With $\\ln\\dfrac{6}{4}=\\ln1.5=0.4055$, the inductance is $L=4.05\\times10^{-4}\\,\\mathrm{H}=0.41\\,\\mathrm{mH}$. Traps: replacing the logarithm by the naive uniform-field estimate $(b-a)/a=0.5$ gives $0.50\\,\\mathrm{mH}$; and using $N$ rather than $N^{2}$ - forgetting that the flux is linked $N$ times AND generated by $N$ turns - is off by a factor of $500$.",
      "tags": [
        "toroid",
        "self-inductance",
        "flux linkage"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-06",
      "lane": "classical",
      "sub": "hamilton-jacobi",
      "type": "MCQ",
      "stem": "Hamilton's principal function $S(q,\\alpha,t)$ satisfies the Hamilton-Jacobi equation. The correct statement of that equation and of what it accomplishes is",
      "opts": [
        "$\\dfrac{\\partial S}{\\partial q}=-H$; it expresses conservation of energy along each trajectory",
        "$\\dfrac{\\partial S}{\\partial t}+H\\!\\left(q,\\dfrac{\\partial S}{\\partial q},t\\right)=0$; it generates a canonical transformation to variables that are all CONSTANTS of the motion",
        "$\\dfrac{\\partial^{2}S}{\\partial t^{2}}+H=0$; it is a second-order wave equation whose characteristics are the classical trajectories",
        "$\\dfrac{\\partial S}{\\partial t}=L$; it converts the Lagrangian into the Hamiltonian by a Legendre transformation"
      ],
      "ans": 1,
      "sol": "One seeks a canonical transformation whose new Hamiltonian $K$ vanishes identically. Then every new coordinate and momentum is constant, and the dynamics is solved. Demanding $K=H+\\partial S/\\partial t=0$ with $p=\\partial S/\\partial q$ gives precisely the equation in A, a FIRST-order nonlinear partial differential equation in the $q$'s and $t$. Option C wrongly promotes it to second order. Option D confuses $S$ with the action integral of the Lagrangian - related, since $dS/dt=L$ along the actual path, but that is a total derivative and not the Hamilton-Jacobi equation. Option A is dimensionally inconsistent, since $\\partial S/\\partial q$ is a momentum. The formulation is worth knowing because substituting $\\psi\\sim e^{iS/\\hbar}$ into the Schrodinger equation returns the Hamilton-Jacobi equation to leading order in $\\hbar$ - the bridge to the WKB approximation.",
      "tags": [
        "Hamilton-Jacobi equation",
        "canonical transformation",
        "WKB connection"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN15-07",
      "lane": "classical",
      "sub": "reduced-mass",
      "type": "NAT",
      "stem": "In muonic hydrogen a muon of mass $207\\,m_e$ replaces the electron, orbiting a proton of mass $1836\\,m_e$. Using the reduced mass and scaling the ordinary hydrogen ground-state energy of $13.6\\,\\mathrm{eV}$, the binding energy of muonic hydrogen, in keV, is",
      "opts": [],
      "ans": "2.45 to 2.60",
      "sol": "The two-body problem reduces to a single particle of mass $\\mu=\\dfrac{m_1m_2}{m_1+m_2}=\\dfrac{(207)(1836)}{207+1836}m_e=\\dfrac{380052}{2043}m_e=186.0\\,m_e$. Since the Rydberg energy is directly proportional to the reduced mass, $E=13.6\\times186.0=2530\\,\\mathrm{eV}=2.53\\,\\mathrm{keV}$. The nuclear recoil correction matters far more here than in ordinary hydrogen: for the electron $\\mu$ differs from $m_e$ by only $0.05\\%$, whereas the muon is heavy enough that $\\mu$ is fully $10\\%$ below $207\\,m_e$. The trap is exactly that - using $207\\,m_e$ directly gives $2.82\\,\\mathrm{keV}$, an error far larger than the experimental precision. The orbit also shrinks by the same factor $186$, which is why muonic atoms probe the proton's charge radius.",
      "tags": [
        "reduced mass",
        "muonic atom",
        "Rydberg scaling"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-08",
      "lane": "solid",
      "sub": "structure-factor",
      "type": "MSQ",
      "stem": "X-ray diffraction from a crystal with a basis shows systematic absences governed by the geometrical structure factor $F_{hkl}$. Which statement(s) is/are CORRECT?",
      "opts": [
        "For a body-centred cubic lattice, reflections with $h+k+l$ ODD are absent",
        "$F_{hkl}$ is the Fourier transform of the electron density of the BASIS, evaluated at the reciprocal lattice vector",
        "For a face-centred cubic lattice, reflections are absent whenever $h+k+l$ is odd",
        "The measured intensity is proportional to $|F_{hkl}|^{2}$, so the phase of $F_{hkl}$ is not directly observable"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "For bcc the basis is at $(0,0,0)$ and $\\left(\\tfrac12,\\tfrac12,\\tfrac12\\right)$, giving $F=f\\left[1+e^{i\\pi(h+k+l)}\\right]$, which vanishes when $h+k+l$ is odd - so A holds, and the first bcc line is $(110)$. B is the definition, and D is the phase problem that makes crystallography hard. C is the trap: it applies the bcc rule to fcc. The fcc basis has four atoms, and $F=f\\left[1+e^{i\\pi(h+k)}+e^{i\\pi(k+l)}+e^{i\\pi(h+l)}\\right]$, which is $4f$ when $h,k,l$ are ALL EVEN or ALL ODD and zero otherwise. The condition is on MIXED parity, not on the sum: $(111)$ has $h+k+l=3$, odd, yet is the strongest fcc reflection - the immediate counterexample.",
      "tags": [
        "structure factor",
        "systematic absences",
        "bcc versus fcc"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-09",
      "lane": "solid",
      "sub": "reciprocal-lattice",
      "type": "MCQ",
      "stem": "The reciprocal lattice of a face-centred cubic direct lattice with conventional cube edge $a$ is",
      "opts": [
        "also face-centred cubic, with conventional cube edge $2\\pi/a$",
        "simple cubic, with cube edge $2\\pi/a$",
        "hexagonal close packed",
        "body-centred cubic, with conventional cube edge $4\\pi/a$"
      ],
      "ans": 3,
      "sol": "Applying $\\mathbf{b}_1=2\\pi\\dfrac{\\mathbf{a}_2\\times\\mathbf{a}_3}{\\mathbf{a}_1\\cdot(\\mathbf{a}_2\\times\\mathbf{a}_3)}$ to the fcc primitive vectors returns the primitive vectors of a BODY-CENTRED cubic lattice whose conventional cube has edge $4\\pi/a$. The pairing is reciprocal in both senses: the reciprocal of bcc is fcc, and applying the construction twice returns the original lattice. This is why the fcc Brillouin zone - the truncated octahedron, the Wigner-Seitz cell of a bcc lattice - carries the familiar labels $\\Gamma$, $X$, $L$ and $W$ used in every band structure of silicon, copper or aluminium. Option A is the common wrong guess by false symmetry; only the SIMPLE cubic lattice is its own reciprocal, which is what option B half-remembers.",
      "tags": [
        "reciprocal lattice",
        "Brillouin zone",
        "fcc-bcc duality"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN15-10",
      "lane": "atomic",
      "sub": "lamb-shift",
      "type": "MCQ",
      "stem": "In hydrogen the $2S_{1/2}$ and $2P_{1/2}$ levels are exactly degenerate according to the Dirac equation, yet they are observed to be split by about $1057\\,\\mathrm{MHz}$. This Lamb shift arises from",
      "opts": [
        "the relativistic correction to the electron's kinetic energy",
        "the spin-orbit coupling, which was omitted from the Dirac treatment",
        "quantum-electrodynamic radiative corrections - vacuum fluctuations smearing the electron's position, together with vacuum polarisation",
        "the magnetic interaction between the electron and the proton spin"
      ],
      "ans": 2,
      "sol": "Fine structure - the relativistic kinetic correction, spin-orbit coupling and the Darwin term - is already contained in the Dirac equation, and it is precisely their combination that leaves $2S_{1/2}$ and $2P_{1/2}$ degenerate, depending on $j$ but not on $l$. Options B and C are therefore already accounted for and cannot explain the splitting. Option D describes HYPERFINE structure, which is smaller still and splits each level rather than separating these two. The resolution is field-theoretic: the electron interacts with its own radiation field, and zero-point fluctuations jitter its position over a region small compared with the Bohr radius. That smearing weakens the Coulomb attraction only where the potential is sharply curved - at the origin - so it raises the $S$ state, which alone has non-zero density there. Measured by Lamb and Retherford in 1947, it forced the development of renormalised QED.",
      "tags": [
        "Lamb shift",
        "QED radiative correction",
        "Dirac degeneracy"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN15-11",
      "lane": "atomic",
      "sub": "vibrational-spectra",
      "type": "NAT",
      "stem": "The fundamental vibrational band of ${}^{1}\\mathrm{H}{}^{35}\\mathrm{Cl}$ lies at $2886\\,\\mathrm{cm^{-1}}$. Treating the molecule as a harmonic oscillator with $1\\,\\mathrm{u}=1.6605\\times10^{-27}\\,\\mathrm{kg}$ and $c=2.998\\times10^{10}\\,\\mathrm{cm\\,s^{-1}}$, the force constant, in $\\mathrm{N\\,m^{-1}}$, is",
      "opts": [],
      "ans": "470 to 485",
      "sol": "The reduced mass dominates the calculation: $\\mu=\\dfrac{(1)(35)}{36}=0.9722\\,\\mathrm{u}=1.614\\times10^{-27}\\,\\mathrm{kg}$ - close to the hydrogen mass, because the chlorine barely moves. The wavenumber converts to an angular frequency by $\\omega=2\\pi c\\tilde{\\nu}=2\\pi(2.998\\times10^{10})(2886)=5.436\\times10^{14}\\,\\mathrm{rad\\,s^{-1}}$. Then $k=\\mu\\omega^{2}=(1.614\\times10^{-27})(5.436\\times10^{14})^{2}=477\\,\\mathrm{N\\,m^{-1}}$. Traps: omitting the $2\\pi$ in $\\omega=2\\pi c\\tilde{\\nu}$ divides $k$ by $4\\pi^{2}$, giving about $12$; and using the hydrogen mass alone instead of $\\mu$ overestimates $k$ by roughly $3\\%$, which is small here but becomes serious for a molecule such as CO where both atoms are comparable.",
      "tags": [
        "force constant",
        "reduced mass",
        "wavenumber conversion"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN15-12",
      "lane": "nuclear",
      "sub": "electron-capture",
      "type": "MCQ",
      "stem": "A proton-rich nucleus may decay either by positron emission or by orbital electron capture. The essential distinction is that",
      "opts": [
        "positron emission requires a nuclear mass difference of at least $2m_ec^{2}=1.022\\,\\mathrm{MeV}$, whereas electron capture has no such threshold, so a window exists in which ONLY capture can occur",
        "electron capture emits a positron as well, and so is always the more energetic channel",
        "electron capture increases the atomic number by one, while positron emission decreases it",
        "electron capture is forbidden for nuclei with an odd number of protons"
      ],
      "ans": 0,
      "sol": "Both channels convert a proton into a neutron, so BOTH decrease $Z$ by one at fixed $A$ - which disposes of C. Writing the energetics in terms of ATOMIC masses, capture requires only $M(Z)>M(Z-1)$, whereas positron emission requires $M(Z)>M(Z-1)+2m_ec^{2}$: the extra $1.022\\,\\mathrm{MeV}$ pays for creating the positron and for the electron the daughter atom must shed. When the mass difference falls in between, electron capture proceeds alone - as in ${}^{7}\\mathrm{Be}$, which captures with a half-life of $53$ days and cannot emit a positron at all. Option B is simply wrong about the products: capture emits a neutrino and characteristic X-rays as the vacancy refills, no positron. Option D invents a selection rule. Capture also depends on electron density at the nucleus, so its rate can be shifted slightly by the chemical environment - almost unique among nuclear processes.",
      "tags": [
        "electron capture",
        "positron emission",
        "1.022 MeV threshold"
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
