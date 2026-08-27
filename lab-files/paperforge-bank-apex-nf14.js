window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-14"] = {
  "id": "pf-apex-nf-14",
  "label": "APEX TEXT XIV — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N14",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Third exam-weighted text set: quantum x4, EM x3, mathematical physics x2, plus one each of solid state, atomic and nuclear. Sudden approximation overlap, the adiabatic theorem and its gap condition, one-dimensional node and parity theorems, s-wave dominance, charge relaxation in copper, Lienard-Wiechert subtleties, the dielectric sphere, a double-pole contour integral, the Frobenius indicial equation, density of states by dimensionality, helium exchange splitting and alpha-decay recoil. AI-generated practice, not a past paper.",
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
      "id": "AN14-01",
      "lane": "quantum",
      "sub": "sudden-approximation",
      "type": "NAT",
      "stem": "A particle sits in the ground state of an infinite square well of width $L$. The right-hand wall is SUDDENLY moved to $x=2L$, doubling the width. The probability that a subsequent energy measurement finds the particle in the ground state of the NEW well is",
      "opts": [],
      "ans": "0.34 to 0.38",
      "sol": "In the sudden approximation the wavefunction has no time to change, so the probability is the squared overlap of the old state with the new eigenstate. With $\\psi_i=\\sqrt{\\tfrac{2}{L}}\\sin\\dfrac{\\pi x}{L}$ on $[0,L]$ and $\\phi_1=\\sqrt{\\tfrac{1}{L}}\\sin\\dfrac{\\pi x}{2L}$ on $[0,2L]$, the integral runs only over $[0,L]$ because $\\psi_i$ vanishes beyond: $\\langle\\phi_1|\\psi_i\\rangle=\\dfrac{\\sqrt{2}}{L}\\displaystyle\\int_0^{L}\\sin\\dfrac{\\pi x}{L}\\sin\\dfrac{\\pi x}{2L}\\,dx=\\dfrac{\\sqrt{2}}{L}\\cdot\\dfrac{4L}{3\\pi}=\\dfrac{4\\sqrt{2}}{3\\pi}$. Squaring gives $P=\\dfrac{32}{9\\pi^{2}}=0.360$. Traps: answering $0.5$ by guessing that a doubled well splits the probability evenly, or $1$ by assuming the ground state maps to the ground state. Note the expansion also has weight in $\\phi_2$, which is in fact the LARGEST single component at $0.5$, since $\\phi_2$ on $[0,2L]$ matches the original half-sine exactly.",
      "tags": [
        "sudden approximation",
        "overlap integral",
        "infinite well"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-02",
      "lane": "quantum",
      "sub": "adiabatic-theorem",
      "type": "MCQ",
      "stem": "A quantum system is prepared in the ground state of $\\hat{H}(0)$, and the Hamiltonian is then deformed VERY SLOWLY to $\\hat{H}(T)$. According to the adiabatic theorem, the final state is",
      "opts": [
        "an equal superposition of all eigenstates of $\\hat{H}(T)$, since slow driving distributes the population",
        "the instantaneous ground state of $\\hat{H}(T)$, up to phase, provided the gap to the first excited state never closes",
        "the ground state of $\\hat{H}(0)$ still, because slow evolution cannot alter the state",
        "unchanged, since a slow perturbation transfers no energy at all"
      ],
      "ans": 1,
      "sol": "The adiabatic theorem says a system stays in the instantaneous $n$th eigenstate if the Hamiltonian changes slowly compared with $\\hbar/\\Delta E$, where $\\Delta E$ is the gap to neighbouring levels. The STATE therefore follows the deformation - it is the quantum NUMBER, not the state vector, that is preserved. Option C confuses the two, and option D compounds the error: the energy does change, because the eigenvalue itself moves, which is precisely how adiabatic quantum computation and slow magnetic-field sweeps work. The gap condition in D is essential; at a level crossing the theorem fails and transitions occur, which is the content of the Landau-Zener formula. Option A describes the opposite, SUDDEN, limit - and even then the distribution is set by overlap integrals, never equal.",
      "tags": [
        "adiabatic theorem",
        "energy gap",
        "Landau-Zener"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN14-03",
      "lane": "quantum",
      "sub": "one-dim-bound-states",
      "type": "MSQ",
      "stem": "Consider the bound states of a particle in an arbitrary one-dimensional potential $V(x)$. Which statement(s) is/are CORRECT?",
      "opts": [
        "Bound-state energy levels in one dimension are always non-degenerate",
        "If $V(x)$ is symmetric, $V(-x)=V(x)$, then the GROUND state may be either even or odd depending on the depth of the well",
        "The $n$th bound state, counting the ground state as $n=1$, has exactly $n-1$ nodes in the classically allowed region",
        "If $V(x)$ is symmetric, every non-degenerate bound state is an eigenstate of parity"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A is the standard one-dimensional non-degeneracy theorem, proved from the Wronskian of two supposed solutions with the same energy. C is the oscillation theorem, which orders the spectrum by node count. D follows because $[\\hat{H},\\hat{P}]=0$ for symmetric $V$, so a non-degenerate eigenstate must also be a parity eigenstate. B is the trap. The ground state of a symmetric potential is ALWAYS even, without exception and regardless of depth. An odd state must vanish at the origin, which forces at least one node, and by the oscillation theorem a state with a node cannot be the lowest. This is why even the shallowest symmetric well in one dimension binds at least one even state, while an odd state may not exist at all.",
      "tags": [
        "non-degeneracy",
        "oscillation theorem",
        "parity"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-04",
      "lane": "quantum",
      "sub": "partial-waves",
      "type": "MCQ",
      "stem": "A particle of wavenumber $k$ scatters from a short-range potential of range $R$. In the low-energy limit $kR\\ll1$, the scattering is",
      "opts": [
        "strongly forward-peaked, because the de Broglie wavelength is much smaller than $R$",
        "dominated by large $l$, since many partial waves fit within the range $R$",
        "zero, because a slow particle cannot penetrate the centrifugal barrier",
        "dominated by the $l=0$ partial wave, giving an isotropic cross-section $\\sigma\\to4\\pi a^{2}$ with $a$ the scattering length"
      ],
      "ans": 3,
      "sol": "Semiclassically a partial wave of angular momentum $l$ corresponds to an impact parameter $b\\approx l/k$, so only waves with $l\\lesssim kR$ reach the potential at all. When $kR\\ll1$ that admits $l=0$ alone: higher waves are shut out by the centrifugal barrier $l(l+1)\\hbar^{2}/2mr^{2}$, and their phase shifts vanish as $\\delta_l\\sim(kR)^{2l+1}$. A pure $s$-wave has no angular dependence, so the differential cross-section is isotropic and $\\sigma=\\dfrac{4\\pi}{k^{2}}\\sin^{2}\\delta_0\\to4\\pi a^{2}$ as $k\\to0$. Options B and C both describe the HIGH-energy limit, where $kR\\gg1$ and forward diffraction dominates. Option C over-applies the barrier argument: it suppresses $l\\geq1$, but the $s$-wave feels no centrifugal term whatsoever, and low-energy cross-sections are typically LARGE, not zero.",
      "tags": [
        "partial-wave expansion",
        "s-wave dominance",
        "scattering length"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN14-05",
      "lane": "em",
      "sub": "charge-relaxation",
      "type": "NAT",
      "stem": "Excess free charge placed inside a conductor decays as $\\rho(t)=\\rho_0e^{-t/\\tau}$ with $\\tau=\\varepsilon/\\sigma$. For copper, $\\sigma=5.9\\times10^{7}\\,\\mathrm{S\\,m^{-1}}$ and $\\varepsilon\\approx\\varepsilon_0=8.85\\times10^{-12}\\,\\mathrm{F\\,m^{-1}}$. The relaxation time $\\tau$, in units of $10^{-19}\\,\\mathrm{s}$, is",
      "opts": [],
      "ans": "1.40 to 1.60",
      "sol": "Combining the continuity equation with Ohm's law and Gauss's law gives $\\dfrac{\\partial\\rho}{\\partial t}+\\dfrac{\\sigma}{\\varepsilon}\\rho=0$, hence the stated exponential. Substituting, $\\tau=\\dfrac{8.85\\times10^{-12}}{5.9\\times10^{7}}=1.50\\times10^{-19}\\,\\mathrm{s}$, so the answer is $1.50$ in the requested units. This is an absurdly short time - shorter than any meaningful electromagnetic response, and in fact shorter than the Drude collision time, so the Drude derivation is not really valid here. What survives is the qualitative conclusion that free charge reaches the SURFACE essentially instantaneously, which is exactly the assumption behind electrostatics of conductors. Traps: inverting the ratio gives $6.7\\times10^{18}$, and multiplying rather than dividing gives $5.2\\times10^{-4}$.",
      "tags": [
        "charge relaxation",
        "continuity equation",
        "conductor electrostatics"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-06",
      "lane": "em",
      "sub": "retarded-potentials",
      "type": "MSQ",
      "stem": "Concerning retarded potentials and the fields of a moving point charge, which statement(s) is/are CORRECT?",
      "opts": [
        "The retarded FIELDS may be obtained simply by replacing $t$ with $t-r/c$ in the corresponding electrostatic and magnetostatic field formulae",
        "The Lienard-Wiechert potentials contain an extra factor $\\left(1-\\hat{r}\\cdot\\boldsymbol{\\beta}\\right)^{-1}$ beyond naive retardation",
        "In the Coulomb gauge the scalar potential responds instantaneously to charge motion, yet the physical fields remain causal",
        "The field of an accelerating charge contains a term falling as $1/r$, which is what carries energy to infinity"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B is the essential subtlety: the retarded integral picks up a Jacobian from the fact that the source moves while the signal propagates, producing the beaming denominator $(1-\\hat{r}\\cdot\\boldsymbol{\\beta})$ that concentrates synchrotron radiation into a forward cone. C is the classic gauge paradox - the Coulomb-gauge scalar potential is genuinely instantaneous, but the vector potential compensates exactly so that $\\mathbf{E}$ and $\\mathbf{B}$ never outrun light. D is the radiation field, distinguished from the $1/r^{2}$ velocity field precisely because only $1/r$ survives the $r^{2}$ of the surface integral. A is the trap. Naive retardation works for the POTENTIALS, giving the Lienard-Wiechert forms, but not for the fields: $\\mathbf{E}$ and $\\mathbf{B}$ involve derivatives of the potentials, and differentiating the retarded time itself generates the acceleration-dependent radiation terms that a simple substitution would miss entirely.",
      "tags": [
        "Lienard-Wiechert",
        "retardation",
        "radiation field"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-07",
      "lane": "em",
      "sub": "dielectric-sphere",
      "type": "MCQ",
      "stem": "A uniform dielectric sphere of relative permittivity $\\varepsilon_r=4$ is placed in a previously uniform electric field $E_0$. The field INSIDE the sphere is uniform and equal to",
      "opts": [
        "$E_0/2$",
        "$E_0/4$, the applied field divided by the relative permittivity",
        "$3E_0/4$",
        "$E_0$, unchanged, since the sphere carries no free charge"
      ],
      "ans": 0,
      "sol": "Solving Laplace's equation with the standard boundary conditions gives the classic result $E_{\\mathrm{in}}=\\dfrac{3E_0}{\\varepsilon_r+2}$, so with $\\varepsilon_r=4$ the interior field is $\\dfrac{3E_0}{6}=\\dfrac{E_0}{2}$. The reduction comes from the depolarising field of the bound surface charge, which for a SPHERE carries the geometrical factor $1/3$; that is why the answer is not simply $E_0/\\varepsilon_r$. Option B is the correct answer for a different geometry - an infinite slab perpendicular to the field - and is the trap for anyone who memorises one boundary-value problem and applies it everywhere. Option D ignores polarisation entirely. As a check, $\\varepsilon_r\\to1$ gives $E_{\\mathrm{in}}\\to E_0$ as it must, and $\\varepsilon_r\\to\\infty$ gives zero, reproducing a conductor.",
      "tags": [
        "boundary-value problem",
        "depolarising factor",
        "polarised sphere"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN14-08",
      "lane": "mathphys",
      "sub": "contour-double-pole",
      "type": "NAT",
      "stem": "Evaluate $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{\\left(x^{2}+1\\right)^{2}}$ using the residue theorem.",
      "opts": [],
      "ans": "1.53 to 1.61",
      "sol": "Close the contour in the upper half plane, where the only singularity is a DOUBLE pole at $z=i$. For a pole of order two the residue requires a derivative: $\\mathrm{Res}=\\displaystyle\\lim_{z\\to i}\\frac{d}{dz}\\left[\\frac{(z-i)^{2}}{(z-i)^{2}(z+i)^{2}}\\right]=\\lim_{z\\to i}\\frac{d}{dz}(z+i)^{-2}=\\lim_{z\\to i}\\frac{-2}{(z+i)^{3}}$. With $(2i)^{3}=-8i$ this is $\\dfrac{-2}{-8i}=\\dfrac{1}{4i}$, and the integral equals $2\\pi i\\times\\dfrac{1}{4i}=\\dfrac{\\pi}{2}=1.571$. Traps: treating the pole as simple gives $\\pi=3.14$; forgetting that the contour encloses only ONE of the two poles gives $0$; and omitting the factor $2\\pi i$ leaves $0.25$. A quick sanity check is that this integrand is strictly smaller than $1/(x^{2}+1)$, whose integral is $\\pi$, so any answer at or above $\\pi$ must be wrong.",
      "tags": [
        "residue theorem",
        "higher-order pole",
        "contour integration"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-09",
      "lane": "mathphys",
      "sub": "frobenius-method",
      "type": "MCQ",
      "stem": "For the equation $x^{2}y''+xy'-y=0$, a Frobenius solution $y=\\sum_k a_kx^{k+r}$ is sought about $x=0$. The indicial equation and its roots are",
      "opts": [
        "$r^{2}-r-1=0$, giving $r=\\dfrac{1\\pm\\sqrt{5}}{2}$",
        "$r^{2}+1=0$, giving $r=\\pm i$",
        "$r^{2}-1=0$, giving $r=\\pm1$",
        "$r(r-1)=0$, giving $r=0,1$"
      ],
      "ans": 2,
      "sol": "Substituting the lowest-order term $a_0x^{r}$ and collecting the coefficient of $x^{r}$: the first term contributes $r(r-1)a_0$, the second $ra_0$, and the third $-a_0$. Setting the sum to zero gives $r(r-1)+r-1=r^{2}-1=0$, so $r=+1$ and $r=-1$. This is a Cauchy-Euler equation, and indeed $y=x$ and $y=1/x$ are exact solutions, which is a quick way to confirm the roots. Note the roots differ by the INTEGER $2$, the awkward case in which the smaller root may fail to generate an independent series and a logarithmic term can be required - though here it happens not to be. Option D forgets the $xy'$ and $-y$ contributions entirely, keeping only $r(r-1)$ from the leading term, which is the most common slip.",
      "tags": [
        "Frobenius method",
        "indicial equation",
        "Cauchy-Euler"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN14-10",
      "lane": "solid",
      "sub": "dos-dimensionality",
      "type": "MSQ",
      "stem": "For free electrons with the parabolic dispersion $E=\\hbar^{2}k^{2}/2m$, which statement(s) about the density of states $g(E)$ is/are CORRECT?",
      "opts": [
        "In three dimensions $g(E)\\propto\\sqrt{E}$",
        "In two dimensions $g(E)\\propto E$, rising linearly from the band edge",
        "In one dimension $g(E)\\propto E^{-1/2}$, which DIVERGES at the band edge",
        "The dimensionality enters through the $k$-space volume element, giving $g(E)\\propto E^{(d-2)/2}$ in $d$ dimensions"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "Counting states in $k$-space, the shell volume in $d$ dimensions goes as $k^{d-1}dk$, and with $k\\propto\\sqrt{E}$ and $dk\\propto E^{-1/2}dE$ one gets the general result $g(E)\\propto E^{(d-2)/2}$, which is D. Setting $d=3$ gives $\\sqrt{E}$, giving A, and $d=1$ gives $E^{-1/2}$ with its van Hove divergence at the band edge, giving C. B is the trap. Putting $d=2$ into the same formula gives $E^{0}$ - the two-dimensional density of states is CONSTANT, independent of energy. This flatness is not a curiosity: it is why the quantum Hall effect has such clean plateaux, and why a two-dimensional electron gas has a Fermi energy strictly proportional to areal density. Guessing a linear rise mistakes the $k$-space circumference for the answer, forgetting the $dk/dE$ factor.",
      "tags": [
        "density of states",
        "dimensionality",
        "van Hove singularity"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN14-11",
      "lane": "atomic",
      "sub": "exchange-splitting",
      "type": "MCQ",
      "stem": "In helium, the $1s2s$ configuration gives rise to a spin singlet (parahelium) and a spin triplet (orthohelium). The observed ordering and its cause are",
      "opts": [
        "the singlet lies lower, because paired spins have lower magnetic energy",
        "the triplet is forbidden by the Pauli principle and does not occur",
        "the two are degenerate, since the Coulomb interaction does not involve spin",
        "the triplet lies lower, because its ANTISYMMETRIC spatial wavefunction keeps the electrons apart and reduces their Coulomb repulsion"
      ],
      "ans": 3,
      "sol": "The Hamiltonian contains no spin term, so option C's premise is right but its conclusion is wrong: the total wavefunction must be antisymmetric, which CORRELATES spin with spatial symmetry. A symmetric triplet spin state forces an antisymmetric spatial state, which vanishes when $\\mathbf{r}_1=\\mathbf{r}_2$ and so keeps the electrons apart, lowering the electrostatic repulsion by the exchange integral $K$. The triplet therefore lies BELOW the singlet by $2K$ - typically around $0.8\\,\\mathrm{eV}$ in helium, which is enormous compared with any magnetic effect, disposing of option A. The same mechanism is Hund's first rule and, in solids, the origin of ferromagnetism. Option B misapplies the Pauli principle: it forbids only the triplet of the $1s^{2}$ GROUND configuration, where both electrons share identical spatial quantum numbers, not the excited $1s2s$.",
      "tags": [
        "exchange interaction",
        "ortho versus para helium",
        "Hund's first rule"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN14-12",
      "lane": "nuclear",
      "sub": "alpha-recoil",
      "type": "NAT",
      "stem": "The alpha decay ${}^{226}\\mathrm{Ra}\\to{}^{222}\\mathrm{Rn}+\\alpha$ has a $Q$-value of $4.87\\,\\mathrm{MeV}$. Treating the parent as being at rest and using mass numbers for the masses, the kinetic energy of the emitted alpha particle, in MeV, is",
      "opts": [],
      "ans": "4.74 to 4.82",
      "sol": "Momentum conservation makes the two fragments recoil back-to-back with equal momenta, so the kinetic energy divides inversely as the masses and the alpha takes the fraction $\\dfrac{A_D}{A_D+4}$ of $Q$: $E_\\alpha=4.87\\times\\dfrac{222}{226}=4.784\\,\\mathrm{MeV}$. The daughter carries the remaining $4.87\\times\\dfrac{4}{226}=0.086\\,\\mathrm{MeV}$ - small, but far above any chemical bond energy, which is why alpha decay shatters the host lattice and causes radiation damage in minerals. Traps: quoting the full $4.87$ as though the heavy daughter absorbed no recoil, which is the error the question is built to catch; and inverting the mass ratio to give $4.87\\times\\dfrac{4}{226}=0.086$, the DAUGHTER's energy rather than the alpha's.",
      "tags": [
        "alpha decay",
        "recoil energy",
        "momentum conservation"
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
