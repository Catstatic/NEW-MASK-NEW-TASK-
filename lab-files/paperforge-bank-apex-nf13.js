window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-13"] = {
  "id": "pf-apex-nf-13",
  "label": "APEX TEXT XIII — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N13",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Second exam-weighted text set: quantum x4, EM x3, classical x2, plus one each of solid state, nuclear and mathematical physics. Hellmann-Feynman, coherent states, the angular-momentum cone, the Born rule and collapse, solenoid energy density, the demagnetising field of a magnetised sphere, the rotating-rod emf, action-angle variables, Q-factor energy decay, the Drude model's one real failure, mirror-nuclei Coulomb energy and the delta function hiding in a divergence. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 4,
    "MSQ": 3,
    "MCQ": 5
  },
  "questions": [
    {
      "id": "AN13-01",
      "lane": "quantum",
      "sub": "hellmann-feynman",
      "type": "NAT",
      "stem": "A one-dimensional harmonic oscillator has $\\hbar\\omega=1.00\\,\\mathrm{eV}$. Using the Hellmann-Feynman theorem with $\\omega$ as the parameter, the expectation value of the POTENTIAL energy $\\langle V\\rangle$ in the $n=2$ state, in eV, is",
      "opts": [],
      "ans": "1.20 to 1.30",
      "sol": "The theorem states $\\dfrac{\\partial E_n}{\\partial\\lambda}=\\left\\langle\\dfrac{\\partial\\hat{H}}{\\partial\\lambda}\\right\\rangle$. Taking $\\lambda=\\omega$ with $E_n=\\left(n+\\tfrac{1}{2}\\right)\\hbar\\omega$ gives $\\dfrac{\\partial E_n}{\\partial\\omega}=\\left(n+\\tfrac{1}{2}\\right)\\hbar$, while $\\hat{H}=\\dfrac{\\hat{p}^{2}}{2m}+\\tfrac{1}{2}m\\omega^{2}\\hat{x}^{2}$ gives $\\dfrac{\\partial\\hat{H}}{\\partial\\omega}=m\\omega\\hat{x}^{2}$. Hence $\\langle m\\omega\\hat{x}^{2}\\rangle=\\left(n+\\tfrac{1}{2}\\right)\\hbar$, and multiplying by $\\omega/2$ gives $\\langle V\\rangle=\\tfrac{1}{2}\\left(n+\\tfrac{1}{2}\\right)\\hbar\\omega=\\tfrac{1}{2}E_n$. For $n=2$, $E_2=2.5\\,\\mathrm{eV}$ so $\\langle V\\rangle=1.25\\,\\mathrm{eV}$. This reproduces the virial result $\\langle T\\rangle=\\langle V\\rangle$ for a quadratic potential. Traps: quoting the full $E_2=2.5$, or $0.25$ from using the ground state $n=0$.",
      "tags": [
        "Hellmann-Feynman theorem",
        "harmonic oscillator",
        "virial equality"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-02",
      "lane": "quantum",
      "sub": "coherent-states",
      "type": "MSQ",
      "stem": "A coherent state $|\\alpha\\rangle$ of a harmonic oscillator is defined by $\\hat{a}|\\alpha\\rangle=\\alpha|\\alpha\\rangle$. Which statement(s) is/are CORRECT?",
      "opts": [
        "It is an eigenstate of the non-Hermitian annihilation operator, so $\\alpha$ may be any complex number",
        "Coherent states with different $\\alpha$ are mutually orthogonal and form a complete ORTHONORMAL basis",
        "The photon-number distribution is Poissonian with mean $|\\alpha|^{2}$ and variance also $|\\alpha|^{2}$",
        "It saturates the uncertainty product at $\\Delta x\\,\\Delta p=\\hbar/2$, and the wave packet keeps its shape while its centre follows the classical trajectory"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A holds because $\\hat{a}$ is not Hermitian, so its eigenvalues need not be real - which is what lets $\\alpha$ encode both amplitude and phase. Expanding in number states gives $|\\langle n|\\alpha\\rangle|^{2}=e^{-|\\alpha|^{2}}\\dfrac{|\\alpha|^{2n}}{n!}$, a Poisson distribution whose mean and variance are both $|\\alpha|^{2}$, giving C; this is why the shot noise of a laser scales as $\\sqrt{N}$. D is the sense in which coherent states are the most classical: they are minimum-uncertainty packets that do not spread in a harmonic potential. B is the trap. Coherent states are NOT orthogonal - $|\\langle\\beta|\\alpha\\rangle|^{2}=e^{-|\\alpha-\\beta|^{2}}$, which is small for well-separated states but never zero. They form an OVERCOMPLETE set, and the resolution of the identity carries a factor $1/\\pi$ over the complex plane.",
      "tags": [
        "coherent states",
        "Poisson statistics",
        "overcompleteness"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-03",
      "lane": "quantum",
      "sub": "angular-momentum-cone",
      "type": "MCQ",
      "stem": "For an orbital angular momentum state with $l=1$ and $m=+1$, the angle between the angular momentum vector and the $z$ axis is",
      "opts": [
        "$60^\\circ$",
        "$45^\\circ$",
        "$90^\\circ$",
        "$0^\\circ$"
      ],
      "ans": 1,
      "sol": "The magnitude is $|\\mathbf{L}|=\\sqrt{l(l+1)}\\,\\hbar=\\sqrt{2}\\,\\hbar$, while the projection is $L_z=m\\hbar=\\hbar$. Therefore $\\cos\\theta=\\dfrac{L_z}{|\\mathbf{L}|}=\\dfrac{1}{\\sqrt{2}}$, giving $\\theta=45^\\circ$. The angle can never be zero for any finite $l$, because $\\sqrt{l(l+1)}>l$ always - the vector cannot align with $z$ without making $L_x$ and $L_y$ simultaneously zero, which the commutation relations forbid. That is exactly the content of option D, the most tempting distractor: $m=l$ is the maximal projection, not a full alignment. Option A comes from using $|\\mathbf{L}|=(l+1)\\hbar=2\\hbar$ instead of $\\sqrt{l(l+1)}\\,\\hbar$, and option C would require $m=0$.",
      "tags": [
        "angular momentum",
        "vector model",
        "maximal projection"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN13-04",
      "lane": "quantum",
      "sub": "measurement-postulate",
      "type": "MCQ",
      "stem": "A particle in an infinite square well is prepared in the state $\\psi=\\dfrac{1}{\\sqrt{5}}\\left(\\psi_1+2\\psi_2\\right)$, where $\\psi_n$ are normalised energy eigenstates. An energy measurement is made, followed IMMEDIATELY by a second one. The correct description is",
      "opts": [
        "the first gives $E_2$ with probability $4/5$, and the second then gives $E_2$ with certainty",
        "the first measurement gives $E_2$ with probability $2/\\sqrt{5}$, and the state continues to evolve as a superposition",
        "the first gives $E_2$ with probability $4/5$, and the second again gives $E_2$ with probability $4/5$",
        "the first measurement gives $E_2$ with probability $1/2$, since there are two terms in the superposition"
      ],
      "ans": 0,
      "sol": "Probabilities are the SQUARED moduli of the amplitudes: $P(E_2)=\\left|\\dfrac{2}{\\sqrt{5}}\\right|^{2}=\\dfrac{4}{5}$ and $P(E_1)=\\dfrac{1}{5}$, which correctly sum to one. Option B quotes the bare amplitude $2/\\sqrt{5}=0.894$ as a probability - a value that is at least less than one, which is why the error survives careless checking. Option D ignores the unequal weights entirely. After a result $E_2$ the state COLLAPSES to $\\psi_2$, an energy eigenstate, which thereafter evolves only by the phase $e^{-iE_2t/\\hbar}$. A repeated measurement therefore returns $E_2$ with certainty, making D correct and C wrong. C treats the two measurements as independent draws from the original distribution, forgetting that the first one changed the state.",
      "tags": [
        "Born rule",
        "wavefunction collapse",
        "repeated measurement"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN13-05",
      "lane": "em",
      "sub": "magnetic-energy-density",
      "type": "NAT",
      "stem": "A long solenoid has $n=1000$ turns per metre and carries a current of $2.0\\,\\mathrm{A}$. The magnetic energy density stored inside it, in $\\mathrm{J\\,m^{-3}}$, is",
      "opts": [],
      "ans": "2.40 to 2.60",
      "sol": "Inside a long solenoid the field is $B=\\mu_0nI=(4\\pi\\times10^{-7})(1000)(2.0)=2.51\\times10^{-3}\\,\\mathrm{T}$. The magnetic energy density is $u=\\dfrac{B^{2}}{2\\mu_0}=\\dfrac{(2.51\\times10^{-3})^{2}}{2(4\\pi\\times10^{-7})}=2.51\\,\\mathrm{J\\,m^{-3}}$. Algebraically $u=\\tfrac{1}{2}\\mu_0n^{2}I^{2}$, which is quicker and shows the quadratic dependence on both $n$ and $I$. The commonest trap is omitting the factor of two and quoting $B^{2}/\\mu_0=5.03$; a second is using $\\mu_0B^{2}/2$, which is dimensionally wrong by $\\mu_0^{2}$. For comparison, the electric energy density in air at the breakdown field is of the same order, around $40\\,\\mathrm{J\\,m^{-3}}$, which is why magnetic energy storage is not dramatically denser than electrostatic at laboratory field strengths.",
      "tags": [
        "solenoid field",
        "energy density",
        "factor of two"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-06",
      "lane": "em",
      "sub": "magnetization-h-field",
      "type": "MSQ",
      "stem": "A sphere is uniformly magnetised with magnetisation $\\mathbf{M}$ and carries no free current. Which statement(s) is/are CORRECT?",
      "opts": [
        "Inside the sphere $\\mathbf{H}$ and $\\mathbf{B}$ are parallel and point in the SAME direction",
        "The bound surface current density is $\\mathbf{K}_b=\\mathbf{M}\\times\\hat{n}$",
        "Since $\\nabla\\times\\mathbf{H}=\\mathbf{J}_{\\mathrm{free}}$, here $\\mathbf{H}$ is curl-free and can be written as the gradient of a scalar potential",
        "In a LINEAR medium $\\mathbf{M}=\\chi_m\\mathbf{H}$ and the permeability is $\\mu=\\mu_0(1+\\chi_m)$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B is the standard bound-current result, and it is the surface current that generates the whole external dipole field. With no free current, $\\nabla\\times\\mathbf{H}=0$, so $\\mathbf{H}$ derives from a magnetic scalar potential - the technique used to solve exactly this problem - giving C. D is the definition of a linear magnetic medium. A is the trap, and the uniformly magnetised sphere is the classic counterexample. The interior fields are $\\mathbf{B}=\\tfrac{2}{3}\\mu_0\\mathbf{M}$ but $\\mathbf{H}=-\\tfrac{1}{3}\\mathbf{M}$: they are ANTIPARALLEL. The demagnetising field opposes $\\mathbf{M}$, and $\\mathbf{H}$ is not merely a rescaled $\\mathbf{B}$. Checking $\\mathbf{B}=\\mu_0(\\mathbf{H}+\\mathbf{M})=\\mu_0(-\\tfrac{1}{3}+1)\\mathbf{M}=\\tfrac{2}{3}\\mu_0\\mathbf{M}$ confirms the pair is consistent.",
      "tags": [
        "demagnetising field",
        "bound currents",
        "H versus B"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-07",
      "lane": "em",
      "sub": "motional-emf",
      "type": "MCQ",
      "stem": "A straight conducting bar of length $L$ rotates in a plane at constant angular velocity $\\omega$ about one of its ends, in a uniform magnetic field $B$ perpendicular to that plane. The emf between the ends of the bar is",
      "opts": [
        "$B\\omega L$",
        "$B\\omega L^{2}$",
        "$\\tfrac{1}{2}B\\omega L^{2}$",
        "zero, because the bar encloses no area and so no flux changes"
      ],
      "ans": 2,
      "sol": "An element at radius $r$ moves with speed $v=\\omega r$, so the motional force per unit charge is $vB=\\omega rB$ directed along the bar. Integrating from the pivot to the tip, $\\mathcal{E}=\\displaystyle\\int_0^{L}\\omega Br\\,dr=\\tfrac{1}{2}B\\omega L^{2}$. Equivalently, the bar sweeps area at the rate $\\tfrac{1}{2}L^{2}\\omega$, and multiplying by $B$ gives the same result - this is the Faraday-disc or homopolar generator. Option B forgets the integration and multiplies by the tip speed as though the whole bar moved at $\\omega L$. Option A is dimensionally inconsistent with an emf. Option D is the conceptual trap: no closed circuit is drawn, but the magnetic force still separates charge until the electrostatic field balances it, so a potential difference genuinely appears across an isolated bar.",
      "tags": [
        "motional emf",
        "rotating rod",
        "homopolar generator"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN13-08",
      "lane": "classical",
      "sub": "action-angle-variables",
      "type": "MCQ",
      "stem": "For a one-dimensional harmonic oscillator of angular frequency $\\omega$ and energy $E$, the action variable is $J=\\oint p\\,dq$ taken over one full cycle. The correct pair of results is",
      "opts": [
        "$J=E/\\omega$, and $\\partial H/\\partial J=\\omega$",
        "$J=2\\pi E\\omega$, and $\\partial H/\\partial J=1/2\\pi\\omega$",
        "$J=E/2\\pi\\omega$, and $\\partial H/\\partial J=2\\pi\\omega$",
        "$J=2\\pi E/\\omega$, and $\\partial H/\\partial J=\\omega/2\\pi$, which is the frequency $\\nu$"
      ],
      "ans": 3,
      "sol": "The phase-space orbit is the ellipse $\\dfrac{p^{2}}{2m}+\\dfrac{m\\omega^{2}q^{2}}{2}=E$, with semi-axes $p_{\\max}=\\sqrt{2mE}$ and $q_{\\max}=\\sqrt{2E/m\\omega^{2}}$. Its enclosed area is $\\pi p_{\\max}q_{\\max}=\\dfrac{2\\pi E}{\\omega}$, so $J=\\dfrac{2\\pi E}{\\omega}$ and hence $H=\\dfrac{J\\omega}{2\\pi}$. Differentiating, $\\dfrac{\\partial H}{\\partial J}=\\dfrac{\\omega}{2\\pi}=\\nu$ - the defining property of action-angle variables, that the derivative of the Hamiltonian with respect to the action returns the orbital FREQUENCY, not the angular frequency. Option A is what one gets by using the convention $J=\\oint p\\,dq/2\\pi$ and then quoting the answer for the other convention; the two differ by exactly $2\\pi$, and mixing them is the standard error here.",
      "tags": [
        "action-angle variables",
        "phase-space area",
        "frequency"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN13-09",
      "lane": "classical",
      "sub": "quality-factor",
      "type": "NAT",
      "stem": "A lightly damped oscillator has quality factor $Q=50$. After the drive is removed, the number of complete oscillations it performs before its stored ENERGY falls to $1/e$ of the initial value is approximately",
      "opts": [],
      "ans": "7.6 to 8.3",
      "sol": "For light damping the stored energy decays as $E(t)=E_0e^{-\\omega_0t/Q}$, so the energy time constant is $\\tau=Q/\\omega_0$. The period is $T=2\\pi/\\omega_0$, and the number of cycles in one time constant is $N=\\dfrac{\\tau}{T}=\\dfrac{Q/\\omega_0}{2\\pi/\\omega_0}=\\dfrac{Q}{2\\pi}=\\dfrac{50}{6.283}=7.96$. Note that $\\omega_0$ cancels - the answer depends only on $Q$, which is the point of defining it. The trap is answering $50$, treating $Q$ itself as a cycle count; it is $2\\pi$ times too large because $Q=2\\pi\\times$(energy stored)/(energy lost per cycle). A second trap is using the AMPLITUDE decay time $2Q/\\omega_0$, which is twice as long and gives $15.9$ cycles, since energy goes as amplitude squared.",
      "tags": [
        "quality factor",
        "energy decay",
        "damped oscillator"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-10",
      "lane": "solid",
      "sub": "drude-model",
      "type": "MSQ",
      "stem": "Concerning the Drude free-electron model of a metal, which statement(s) is/are CORRECT?",
      "opts": [
        "The DC conductivity is $\\sigma=ne^{2}\\tau/m$, with $\\tau$ the mean free time between collisions",
        "It correctly predicts the MAGNITUDE of the electronic contribution to the heat capacity at room temperature",
        "At finite frequency the conductivity becomes complex, $\\sigma(\\omega)=\\dfrac{\\sigma_0}{1+i\\omega\\tau}$",
        "It gives roughly the right Wiedemann-Franz ratio, but partly because two large errors cancel"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A is the central Drude result and C its straightforward AC generalisation, which also yields the plasma edge that makes metals reflective below $\\omega_p$. D is the celebrated near-miss: Drude overestimates the electronic heat capacity by about a hundred and underestimates the mean square velocity by a comparable factor, and in the Lorenz number the two errors largely cancel, giving agreement that looked far more convincing in 1900 than it deserved. B is the trap and is the model's outright failure. Applying equipartition gives $c_v=\\tfrac{3}{2}nk_B$ per electron, roughly a hundred times the observed value, because electrons obey Fermi-Dirac statistics: only the fraction $\\sim k_BT/E_F$ near the Fermi surface can absorb thermal energy, so the true result is linear in $T$ and far smaller.",
      "tags": [
        "Drude model",
        "Wiedemann-Franz",
        "electronic heat capacity"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-11",
      "lane": "nuclear",
      "sub": "mirror-nuclei",
      "type": "NAT",
      "stem": "Treating a nucleus as a uniformly charged sphere of radius $R=1.2\\,A^{1/3}\\,\\mathrm{fm}$, with $e^{2}/4\\pi\\varepsilon_0=1.44\\,\\mathrm{MeV\\,fm}$, the Coulomb energy difference between the mirror nuclei ${}^{15}\\mathrm{O}$ $(Z=8)$ and ${}^{15}\\mathrm{N}$ $(Z=7)$, in MeV, is",
      "opts": [],
      "ans": "4.00 to 4.20",
      "sol": "The Coulomb energy of a uniformly charged sphere is $E_C=\\dfrac{3}{5}\\dfrac{Z(Z-1)e^{2}}{4\\pi\\varepsilon_0R}$. For mirror nuclei of the same $A$ the radius is common, so the difference involves $Z_1(Z_1-1)-Z_2(Z_2-1)=8(7)-7(6)=56-42=14$. With $A^{1/3}=15^{1/3}=2.466$, the radius is $R=2.96\\,\\mathrm{fm}$, so $\\Delta E_C=\\dfrac{3}{5}\\times\\dfrac{1.44}{2.96}\\times14=0.6\\times0.4865\\times14=4.09\\,\\mathrm{MeV}$. Because the strong interaction is charge symmetric, essentially this whole difference shows up as the beta-decay energy of ${}^{15}\\mathrm{O}$ - which is how nuclear radii were first extracted from mirror pairs. Traps: dropping the $3/5$ gives $6.8$, and using $Z^{2}$ rather than $Z(Z-1)$ gives $15$ in place of $14$ and hence $4.38$.",
      "tags": [
        "mirror nuclei",
        "Coulomb energy",
        "charge symmetry"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN13-12",
      "lane": "mathphys",
      "sub": "curvilinear-divergence",
      "type": "MCQ",
      "stem": "Consider the vector field $\\mathbf{F}=\\dfrac{\\hat{r}}{r^{2}}$ in three dimensions. Its divergence is",
      "opts": [
        "zero for $r\\neq0$, together with a delta-function contribution $4\\pi\\delta^{3}(\\mathbf{r})$ at the origin",
        "$\\dfrac{2}{r^{3}}$, obtained by differentiating the radial component",
        "zero everywhere including the origin, since the $r^{2}$ factors cancel exactly",
        "$\\dfrac{1}{r^{2}}$, decreasing radially outward"
      ],
      "ans": 0,
      "sol": "In spherical coordinates $\\nabla\\cdot\\mathbf{F}=\\dfrac{1}{r^{2}}\\dfrac{\\partial}{\\partial r}\\left(r^{2}F_r\\right)$. With $F_r=1/r^{2}$ the bracket is the constant $1$, whose derivative vanishes, so the divergence is zero for every $r\\neq0$. But the divergence theorem gives $\\oint\\mathbf{F}\\cdot d\\mathbf{a}=\\dfrac{1}{R^{2}}\\left(4\\pi R^{2}\\right)=4\\pi$ for a sphere of ANY radius, which cannot be reproduced by an integrand that vanishes everywhere. The resolution is a delta function at the origin, where the field is singular and the naive differentiation is invalid. Option C draws the wrong conclusion from the correct algebra and is the standard trap; option B forgets the $1/r^{2}$ prefactor of the curvilinear divergence and differentiates $F_r$ alone. This field is $-\\nabla(1/r)$ up to sign, so the result is equivalent to $\\nabla^{2}(1/r)=-4\\pi\\delta^{3}(\\mathbf{r})$, the Green function of the Laplacian.",
      "tags": [
        "divergence in spherical coordinates",
        "delta function",
        "Green function"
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
