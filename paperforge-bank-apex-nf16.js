window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-16"] = {
  "id": "pf-apex-nf-16",
  "label": "APEX TEXT XVI — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N16",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Fifth exam-weighted text set: quantum x3, mathematical physics x3, EM x2, classical x2, solid state x1, atomic x1. Landau spacing versus thermal energy, WKB power-law scaling and its limiting cases, singlet entanglement, the hidden SO(4) of hydrogen, mutual-inductance reciprocity, Poynting flow into a resistor, parametric resonance at twice the natural frequency, the rolling five-sevenths, a gamma-function Jacobian, Hermitian product algebra, the representation dimension theorem and the sodium doublet. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 5,
    "MCQ": 4,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN16-01",
      "lane": "solid",
      "sub": "landau-levels",
      "type": "NAT",
      "stem": "Free electrons in a magnetic field occupy Landau levels separated by $\\hbar\\omega_c$ with $\\omega_c=eB/m$. Using $m=9.109\\times10^{-31}\\,\\mathrm{kg}$, $e=1.602\\times10^{-19}\\,\\mathrm{C}$, $\\hbar=1.055\\times10^{-34}\\,\\mathrm{J\\,s}$ and $k_B=1.381\\times10^{-23}\\,\\mathrm{J\\,K^{-1}}$, the field at which the Landau spacing equals $k_BT$ at $T=4.2\\,\\mathrm{K}$, in tesla, is",
      "opts": [],
      "ans": "3.00 to 3.25",
      "sol": "Setting $\\hbar\\dfrac{eB}{m}=k_BT$ and solving, $B=\\dfrac{k_BTm}{\\hbar e}=\\dfrac{(1.381\\times10^{-23})(4.2)(9.109\\times10^{-31})}{(1.055\\times10^{-34})(1.602\\times10^{-19})}=3.13\\,\\mathrm{T}$. This is why quantum oscillations - de Haas-van Alphen and Shubnikov-de Haas - require both liquid-helium temperatures and superconducting magnets: the levels must be resolved against thermal smearing. Note the condition depends on $T$ and on the effective mass, so in semiconductors where $m^{*}$ may be $0.05\\,m_e$ the same resolution is reached at fields twenty times smaller. Traps: including the zero-point offset and equating $\\tfrac{1}{2}\\hbar\\omega_c$ to $k_BT$ doubles the answer to $6.25\\,\\mathrm{T}$; the SPACING carries no factor of a half.",
      "tags": [
        "Landau levels",
        "cyclotron energy",
        "quantum oscillations"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-02",
      "lane": "quantum",
      "sub": "wkb-quantization",
      "type": "MCQ",
      "stem": "The WKB quantisation condition for a potential with two smooth turning points is $\\oint p\\,dq=\\left(n+\\tfrac{1}{2}\\right)h$. Applied to the potential $V=\\alpha|x|^{\\nu}$, the energy levels scale with quantum number as",
      "opts": [
        "$E_n\\propto n^{2}$ for every $\\nu$",
        "$E_n\\propto n$ for every $\\nu$",
        "$E_n\\propto n^{\\nu}$",
        "$E_n\\propto n^{2\\nu/(\\nu+2)}$"
      ],
      "ans": 3,
      "sol": "The turning point is at $x_t=(E/\\alpha)^{1/\\nu}$, so the momentum integral $\\displaystyle\\oint\\sqrt{2m\\left(E-\\alpha|x|^{\\nu}\\right)}\\,dx$ scales as $E^{1/2}\\times E^{1/\\nu}=E^{\\frac{1}{2}+\\frac{1}{\\nu}}$ once the length is rescaled. Setting that proportional to $n$ and inverting gives $E_n\\propto n^{\\frac{1}{1/2+1/\\nu}}=n^{\\frac{2\\nu}{\\nu+2}}$. Test it against known cases: $\\nu=2$ gives $E\\propto n$, the harmonic oscillator; $\\nu\\to\\infty$ gives $E\\propto n^{2}$, the infinite square well, whose walls are the limit of a steepening power law; and $\\nu=1$ gives $E\\propto n^{2/3}$, the linear potential whose levels are the Airy zeros. Options A and B each promote one special case to a universal law, and are exactly the answers a candidate reaches by recalling the well or the oscillator alone.",
      "tags": [
        "WKB approximation",
        "power-law potential",
        "limiting cases"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN16-03",
      "lane": "quantum",
      "sub": "spin-singlet-triplet",
      "type": "MSQ",
      "stem": "Two spin-$\\tfrac{1}{2}$ particles are combined. Which statement(s) about the resulting singlet and triplet states is/are CORRECT?",
      "opts": [
        "The singlet $\\tfrac{1}{\\sqrt2}\\left(|\\uparrow\\downarrow\\rangle-|\\downarrow\\uparrow\\rangle\\right)$ is a product state, since it is built from definite single-particle spins",
        "The triplet states are symmetric under particle exchange and the singlet is antisymmetric",
        "$\\langle\\mathbf{S}_1\\cdot\\mathbf{S}_2\\rangle=+\\tfrac{\\hbar^{2}}{4}$ for the triplet and $-\\tfrac{3\\hbar^{2}}{4}$ for the singlet",
        "The singlet is rotationally invariant, having the same form along any quantisation axis"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B is the exchange symmetry that pairs with spatial antisymmetry in the Pauli principle. For C, use $\\mathbf{S}_1\\cdot\\mathbf{S}_2=\\tfrac{1}{2}\\left(S^{2}-S_1^{2}-S_2^{2}\\right)$: with $S=1$ this gives $\\tfrac{1}{2}\\left(2-\\tfrac34-\\tfrac34\\right)\\hbar^{2}=+\\tfrac{\\hbar^{2}}{4}$, and with $S=0$ it gives $-\\tfrac{3\\hbar^{2}}{4}$. D holds because the singlet carries total angular momentum zero, so it is a scalar under rotations - the reason it is the natural resource for Bell tests. A is the trap. The singlet is the canonical ENTANGLED state: it cannot be written as $|\\chi_1\\rangle\\otimes|\\chi_2\\rangle$ for any pair of single-particle spinors. Each particle alone is in a completely mixed state with no definite spin whatsoever, and measuring one instantly fixes the other along the same axis.",
      "tags": [
        "singlet and triplet",
        "entanglement",
        "spin algebra"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-04",
      "lane": "quantum",
      "sub": "hydrogen-degeneracy",
      "type": "MCQ",
      "stem": "In the non-relativistic hydrogen atom the energy depends only on $n$, so states of different $l$ are degenerate. This 'accidental' degeneracy",
      "opts": [
        "is a coincidence of the algebra with no underlying symmetry, hence the name",
        "reflects a hidden symmetry - conservation of the Laplace-Runge-Lenz vector - special to the exact $1/r$ potential",
        "holds for any spherically symmetric potential, being a consequence of rotational invariance alone",
        "is removed as soon as electron spin is included, even without relativistic corrections"
      ],
      "ans": 1,
      "sol": "Rotational invariance alone guarantees only the $(2l+1)$-fold degeneracy in $m$; the extra degeneracy in $l$ is peculiar to the Coulomb potential, which is why B is false - in an alkali atom the screened potential is still spherical yet $3s$, $3p$ and $3d$ separate clearly. The $1/r$ law additionally conserves the Laplace-Runge-Lenz vector, whose components close with the angular momentum into an $SO(4)$ algebra, and it is that larger symmetry group which forces all $n^{2}$ states to share an energy. Pauli exploited exactly this to solve hydrogen algebraically before the Schrodinger equation was written down, so option A's 'no underlying symmetry' is historically and mathematically wrong. Option D confuses degeneracy with spin multiplicity: spin doubles every level uniformly and splits nothing until spin-orbit coupling enters.",
      "tags": [
        "Runge-Lenz vector",
        "SO(4) symmetry",
        "accidental degeneracy"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN16-05",
      "lane": "em",
      "sub": "mutual-inductance",
      "type": "NAT",
      "stem": "A long solenoid of radius $2.0\\,\\mathrm{cm}$ has $n_1=1000$ turns per metre. A short coil of $N_2=50$ turns and larger radius is wound tightly around its middle. The mutual inductance of the pair, in microhenry, is",
      "opts": [],
      "ans": "76 to 82",
      "sol": "The trick is to compute the flux through the OUTER coil due to the inner solenoid, because the solenoid's field is confined to its own cross-section: outside it the field is essentially zero. So the relevant area is $\\pi r_1^{2}$, using the SOLENOID's radius, not the outer coil's. With $B=\\mu_0n_1I$, $M=\\dfrac{N_2\\Phi}{I}=\\mu_0n_1N_2\\pi r_1^{2}=(4\\pi\\times10^{-7})(1000)(50)\\pi(0.020)^{2}=7.90\\times10^{-5}\\,\\mathrm{H}=79\\,\\mu\\mathrm{H}$. Attempting the reciprocal calculation - flux through the solenoid from the outer coil - is far harder, yet must give the same answer, since $M_{12}=M_{21}$ always. That reciprocity is the real lesson: always compute the easy direction. The trap is using the outer coil's radius, which counts flux through empty space where no field exists.",
      "tags": [
        "mutual inductance",
        "reciprocity",
        "flux confinement"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-06",
      "lane": "em",
      "sub": "poynting-resistor",
      "type": "MSQ",
      "stem": "A cylindrical resistor carries a steady current $I$ with a potential difference $V$ across its ends. Consider the Poynting vector $\\mathbf{S}=\\tfrac{1}{\\mu_0}\\mathbf{E}\\times\\mathbf{B}$ at its surface. Which statement(s) is/are CORRECT?",
      "opts": [
        "$\\mathbf{S}$ points radially INWARD everywhere on the curved surface",
        "The energy delivered to the resistor flows along the wire from the battery, parallel to the current, and $\\mathbf{S}$ merely bookkeeps it",
        "The total inward flux of $\\mathbf{S}$ over the surface equals $VI$, matching the Joule dissipation",
        "Outside the wire $\\mathbf{S}$ has a component parallel to the wire, describing energy transported through the surrounding FIELD from source to load"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "At the surface $\\mathbf{E}$ is axial, of magnitude $V/L$, while $\\mathbf{B}$ is azimuthal, of magnitude $\\mu_0I/2\\pi a$. Their cross product points radially inward, giving A, with magnitude $S=\\dfrac{VI}{2\\pi aL}$. Multiplying by the curved area $2\\pi aL$ returns exactly $VI$, giving C - the field delivers precisely what is dissipated. D is the striking consequence: energy does not travel inside the copper at all but through the space AROUND it, entering sideways through the surface. B is the trap, and it is the intuition almost everyone starts with. Electrons drift at millimetres per second and carry negligible kinetic energy; the power flows in the electromagnetic field between conductors, which is why a transmission line's geometry matters and why energy reaches a load at nearly the speed of light.",
      "tags": [
        "Poynting vector",
        "energy flow",
        "Joule heating"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-07",
      "lane": "classical",
      "sub": "parametric-resonance",
      "type": "MCQ",
      "stem": "A child pumps a swing by periodically raising and lowering their centre of mass, thereby modulating the effective pendulum length. This is parametric resonance. The most effective driving frequency is approximately",
      "opts": [
        "much lower than $\\omega_0$, in the adiabatic regime",
        "$\\omega_0/2$, half the natural frequency",
        "$2\\omega_0$, twice the natural frequency",
        "equal to the natural frequency $\\omega_0$, as in ordinary forced resonance"
      ],
      "ans": 2,
      "sol": "Parametric driving modulates a PARAMETER of the system rather than applying an external force, so the equation takes the Mathieu form $\\ddot{\\theta}+\\omega_0^{2}\\left[1+h\\cos\\omega t\\right]\\theta=0$. The principal instability tongue sits at $\\omega=2\\omega_0$, because the parameter must be varied TWICE per oscillation - the child rises at each extreme of the swing and drops at each passage through the bottom, doing net positive work on both halves of the cycle. Option D is the answer for ordinary forced resonance, where a force is applied directly; the distinction is the whole point of the question. Weaker resonances do exist at $2\\omega_0/n$, so B is a genuine but sub-dominant tongue requiring larger modulation depth to overcome damping. Unlike forced resonance, parametric growth is exponential and requires a non-zero initial amplitude - a swing at perfect rest cannot be pumped.",
      "tags": [
        "parametric resonance",
        "Mathieu equation",
        "instability tongue"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN16-08",
      "lane": "classical",
      "sub": "rolling-constraint",
      "type": "NAT",
      "stem": "A uniform solid sphere is released from rest and rolls WITHOUT SLIPPING down an incline of angle $30^\\circ$. Taking $g=9.81\\,\\mathrm{m\\,s^{-2}}$, its acceleration along the incline, in $\\mathrm{m\\,s^{-2}}$, is",
      "opts": [],
      "ans": "3.40 to 3.60",
      "sol": "For rolling without slipping the acceleration is $a=\\dfrac{g\\sin\\theta}{1+I/mR^{2}}$. A uniform solid sphere has $I=\\tfrac{2}{5}mR^{2}$, so the denominator is $1+\\tfrac{2}{5}=\\tfrac{7}{5}$ and $a=\\dfrac{5}{7}g\\sin30^\\circ=\\dfrac{5}{7}(9.81)(0.5)=3.50\\,\\mathrm{m\\,s^{-2}}$. The factor $\\tfrac57$ is universal for solid spheres, independent of both mass and radius - which is why all solid spheres tie in a race, and why a hollow sphere $\\left(I=\\tfrac23mR^{2}\\right)$ at $\\tfrac35g\\sin\\theta$ always loses. Traps: ignoring rotation gives the sliding value $g\\sin\\theta=4.91$; and using the disc's $\\tfrac12mR^{2}$ gives $\\tfrac23g\\sin\\theta=3.27$. Note that friction is essential to rolling yet does NO work here, since the contact point is instantaneously at rest.",
      "tags": [
        "rolling without slipping",
        "moment of inertia",
        "constraint"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-09",
      "lane": "mathphys",
      "sub": "gamma-function",
      "type": "NAT",
      "stem": "Evaluate $\\displaystyle\\int_{0}^{\\infty}x^{4}e^{-x^{2}}\\,dx$ (three decimal places).",
      "opts": [],
      "ans": "0.650 to 0.680",
      "sol": "Substitute $t=x^{2}$, so $x=t^{1/2}$ and $dx=\\tfrac{1}{2}t^{-1/2}dt$. The integral becomes $\\displaystyle\\frac{1}{2}\\int_0^{\\infty}t^{3/2}e^{-t}\\,dt=\\frac{1}{2}\\Gamma\\!\\left(\\frac52\\right)$. Using $\\Gamma(z+1)=z\\Gamma(z)$ down to $\\Gamma\\!\\left(\\tfrac12\\right)=\\sqrt{\\pi}$: $\\Gamma\\!\\left(\\tfrac52\\right)=\\tfrac32\\cdot\\tfrac12\\cdot\\sqrt{\\pi}=\\tfrac34\\sqrt{\\pi}$, so the integral is $\\tfrac38\\sqrt{\\pi}=0.665$. The single commonest error is forgetting the Jacobian factor $\\tfrac12$ from the substitution, which gives $\\Gamma\\!\\left(\\tfrac52\\right)=1.329$ - exactly double. A useful cross-check is the general formula $\\displaystyle\\int_0^{\\infty}x^{2n}e^{-x^{2}}dx=\\frac{(2n-1)!!}{2^{n+1}}\\sqrt{\\pi}$, which for $n=2$ gives $\\dfrac{3}{8}\\sqrt{\\pi}$, confirming the result.",
      "tags": [
        "gamma function",
        "substitution Jacobian",
        "Gaussian moments"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-10",
      "lane": "mathphys",
      "sub": "hermitian-operators",
      "type": "MSQ",
      "stem": "Let $\\hat{A}$ and $\\hat{B}$ be Hermitian operators on a complex Hilbert space. Which statement(s) is/are CORRECT?",
      "opts": [
        "The commutator $[\\hat{A},\\hat{B}]$ is anti-Hermitian, so $i[\\hat{A},\\hat{B}]$ is Hermitian",
        "The anticommutator $\\{\\hat{A},\\hat{B}\\}=\\hat{A}\\hat{B}+\\hat{B}\\hat{A}$ is Hermitian",
        "The product $\\hat{A}\\hat{B}$ is always Hermitian, being a product of Hermitian operators",
        "Eigenvectors of $\\hat{A}$ belonging to distinct eigenvalues are orthogonal"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "Taking daggers, $\\left(\\hat{A}\\hat{B}\\right)^{\\dagger}=\\hat{B}^{\\dagger}\\hat{A}^{\\dagger}=\\hat{B}\\hat{A}$ - the ORDER reverses. Hence $[\\hat{A},\\hat{B}]^{\\dagger}=\\hat{B}\\hat{A}-\\hat{A}\\hat{B}=-[\\hat{A},\\hat{B}]$, which is anti-Hermitian, and multiplying by $i$ restores Hermiticity, giving A. The same computation leaves the anticommutator unchanged, giving B. D is the standard orthogonality theorem. C is the trap: the product is Hermitian only if $\\hat{A}$ and $\\hat{B}$ COMMUTE. The classic counterexample is $\\hat{x}\\hat{p}$, which is not Hermitian and therefore not observable, whereas the symmetrised combination $\\tfrac{1}{2}\\left(\\hat{x}\\hat{p}+\\hat{p}\\hat{x}\\right)$ is - precisely the anticommutator of B, and the reason it appears in the virial theorem.",
      "tags": [
        "Hermitian operators",
        "commutator algebra",
        "symmetrisation"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN16-11",
      "lane": "mathphys",
      "sub": "group-representations",
      "type": "MCQ",
      "stem": "For a finite group of order $g$ with irreducible representations of dimensions $d_i$, the fundamental constraint is $\\sum_i d_i^{2}=g$. A group of order $6$ therefore has",
      "opts": [
        "either six one-dimensional representations, or two one-dimensional and one two-dimensional",
        "one one-dimensional and one two-dimensional representation only",
        "three two-dimensional representations",
        "six one-dimensional irreducible representations"
      ],
      "ans": 0,
      "sol": "The constraint admits exactly two partitions of $6$ into squares: $1+1+1+1+1+1$ and $1+1+4$. The first is realised by the cyclic group $C_6$, which is abelian, and indeed every irreducible representation of an abelian group is one-dimensional. The second is realised by $S_3$, the symmetric group on three objects - equivalently $C_{3v}$, the symmetry group of an equilateral triangle - whose two-dimensional representation describes the degenerate $E$ modes familiar from molecular vibrations. Option C fails the count, since $3\\times4=12\\neq6$. Option B omits representations entirely and gives $1+4=5$. The number of irreducible representations also equals the number of CONJUGACY CLASSES, which is six for $C_6$ and three for $S_3$ - a second check that both options in C are consistent.",
      "tags": [
        "representation theory",
        "dimension theorem",
        "conjugacy classes"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN16-12",
      "lane": "atomic",
      "sub": "sodium-d-doublet",
      "type": "NAT",
      "stem": "The sodium D lines lie at $589.0\\,\\mathrm{nm}$ and $589.6\\,\\mathrm{nm}$. Using $hc=1240\\,\\mathrm{eV\\,nm}$, the spin-orbit splitting of the $3p$ level, in milli-electron-volts, is",
      "opts": [],
      "ans": "2.05 to 2.25",
      "sol": "For a small wavelength difference it is cleanest to differentiate $E=hc/\\lambda$, giving $|\\Delta E|=\\dfrac{hc\\,\\Delta\\lambda}{\\lambda^{2}}=\\dfrac{(1240)(0.6)}{(589.3)^{2}}=2.14\\times10^{-3}\\,\\mathrm{eV}=2.14\\,\\mathrm{meV}$. Computing the two energies separately and subtracting gives the same value, but demands five significant figures throughout to avoid catastrophic cancellation - the differential form is safer. The splitting arises because the $3p$ level divides into $^{2}P_{3/2}$ and $^{2}P_{1/2}$, while the $3s$ ground state has $l=0$ and cannot split. The trap is computing $hc/\\Delta\\lambda=2067\\,\\mathrm{eV}$, treating the wavelength DIFFERENCE as if it were a wavelength - an answer six orders of magnitude too large, which dimensional intuition alone should reject.",
      "tags": [
        "spin-orbit splitting",
        "sodium D lines",
        "differential approximation"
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
