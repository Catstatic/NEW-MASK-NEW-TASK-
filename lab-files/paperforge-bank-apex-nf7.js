window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-7"] = {
  "id": "pf-apex-nf-7",
  "label": "APEX TEXT VII — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N7",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 7. Gibbs paradox and random walks, shell-model spin-parity and radiocarbon, thermodynamic potentials, field boundary conditions, Bloch's theorem, the twin paradox, the linear Stark effect, canonical transformations, Cayley-Hamilton and Schmitt hysteresis. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "MSQ": 3,
    "NAT": 4,
    "MCQ": 5
  },
  "questions": [
    {
      "id": "AN7-01",
      "lane": "statmech",
      "sub": "sackur-tetrode",
      "type": "MSQ",
      "stem": "The Sackur-Tetrode equation gives the absolute entropy of a monatomic ideal gas, $S=Nk_B\\left[\\ln\\!\\left(\\dfrac{V}{N}\\left(\\dfrac{4\\pi mU}{3Nh^{2}}\\right)^{3/2}\\right)+\\dfrac{5}{2}\\right]$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The absolute entropy of a classical ideal gas can be fixed without any reference to Planck's constant",
        "Omitting the Gibbs factor $1/N!$ from the partition function makes the resulting entropy non-extensive",
        "Removing the partition between two equal volumes of the SAME gas at the same temperature and pressure gives $\\Delta S=0$",
        "Removing the partition between two DIFFERENT ideal gases, each of $N$ particles in volume $V$ at the same $T$ and $P$, gives $\\Delta S=2Nk_B\\ln2$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "Without $1/N!$ the entropy acquires a term $Nk_B\\ln V$ rather than $Nk_B\\ln(V/N)$, so doubling the system does not double $S$ - the Gibbs paradox, giving B. For identical gases the final state is macroscopically indistinguishable from the initial one, so $\\Delta S=0$, giving C. For DIFFERENT gases each species genuinely expands from $V$ to $2V$, contributing $Nk_B\\ln2$ apiece for a total of $2Nk_B\\ln2$, giving D - and the discontinuity between C and D as the two species are made more and more alike is the paradox itself, resolved by indistinguishability being all-or-nothing. A is the trap: $h$ sits inside the logarithm precisely because a classical phase-space volume has no natural unit. Classical thermodynamics alone fixes entropy only up to an additive constant; the cell size $h^{3}$ per degree of freedom is an irreducibly quantum input.",
      "tags": [
        "Sackur-Tetrode",
        "Gibbs paradox",
        "extensivity"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-02",
      "lane": "statmech",
      "sub": "random-walk",
      "type": "NAT",
      "stem": "A freely jointed polymer chain consists of $N=1.0\\times10^{4}$ rigid segments, each of length $a=0.15\\,\\mathrm{nm}$, with the direction of every segment independent of all the others. The root-mean-square end-to-end distance of the chain, in nanometres, is",
      "opts": [],
      "ans": "14.0 to 16.0",
      "sol": "The end-to-end vector is a sum of $N$ independent steps, $\\mathbf{R}=\\sum_i\\mathbf{a}_i$. Squaring, $\\langle R^{2}\\rangle=\\sum_i\\langle a_i^{2}\\rangle+\\sum_{i\\neq j}\\langle\\mathbf{a}_i\\cdot\\mathbf{a}_j\\rangle$, and the cross terms vanish because the directions are uncorrelated. Hence $R_{\\mathrm{rms}}=a\\sqrt{N}=0.15\\times100=15\\,\\mathrm{nm}$. The trap is quoting the CONTOUR length $Na=1500\\,\\mathrm{nm}$, which is a hundred times larger: a random coil is enormously more compact than the stretched chain, and that entropic preference for the coiled state is the origin of rubber elasticity. The same $\\sqrt{N}$ law governs diffusion, where $\\langle x^{2}\\rangle=2Dt$ makes the distance grow only as $\\sqrt{t}$.",
      "tags": [
        "random walk",
        "polymer coil",
        "root-N law"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-03",
      "lane": "nuclear",
      "sub": "spin-parity",
      "type": "MCQ",
      "stem": "The single-particle shell-model levels fill in the order $1s_{1/2}\\,(2),\\,1p_{3/2}\\,(6),\\,1p_{1/2}\\,(8),\\,1d_{5/2}\\,(14),\\dots$ where the bracketed number is the cumulative occupancy. The ground-state spin and parity $J^{\\pi}$ of $^{17}\\mathrm{O}$ (that is, $Z=8$, $N=9$) is predicted to be",
      "opts": [
        "$\\tfrac12^{+}$",
        "$\\tfrac52^{-}$",
        "$\\tfrac32^{-}$",
        "$\\tfrac52^{+}$"
      ],
      "ans": 3,
      "sol": "With $Z=8$ the protons fill through $1p_{1/2}$ and form a closed, spin-zero core. Of the nine neutrons, eight also close that core, leaving ONE unpaired neutron, which occupies the next level $1d_{5/2}$. The whole ground-state angular momentum is therefore that of the single valence nucleon, $J=\\tfrac52$. Parity is fixed by its orbital angular momentum through $\\pi=(-1)^{\\ell}$, and the letter $d$ means $\\ell=2$, so $\\pi=(-1)^{2}=+$. Hence $J^{\\pi}=\\tfrac52^{+}$, which is what is measured. Option B is the trap for anyone who reads the subscript $\\tfrac52$ correctly but forgets that parity comes from $\\ell$ rather than from $j$; option A wrongly assigns the valence neutron to the filled $1p_{1/2}$ level.",
      "tags": [
        "shell model",
        "spin-parity assignment",
        "valence nucleon"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN7-04",
      "lane": "nuclear",
      "sub": "radiocarbon",
      "type": "NAT",
      "stem": "A wooden artefact shows a $^{14}\\mathrm{C}$ specific activity that is $30\\%$ of the value found in living wood. Taking the half-life of $^{14}\\mathrm{C}$ as $5730\\,\\mathrm{y}$, the age of the artefact, in years, is closest to",
      "opts": [],
      "ans": "9800 to 10100",
      "sol": "Activity tracks the surviving nuclei, so $\\dfrac{A}{A_0}=e^{-\\lambda t}=0.30$ with $\\lambda=\\dfrac{\\ln2}{t_{1/2}}$. Inverting, $t=\\dfrac{t_{1/2}}{\\ln2}\\ln\\!\\left(\\dfrac{1}{0.30}\\right)=\\dfrac{5730}{0.6931}(1.2040)=5730\\times1.737\\approx9950\\,\\mathrm{y}$. A useful sanity check: $30\\%$ lies between $50\\%$ (one half-life, $5730\\,\\mathrm{y}$) and $25\\%$ (two half-lives, $11460\\,\\mathrm{y}$), and closer to the latter - so any answer outside that window is wrong. The classic error is treating the decay as linear and computing $0.30\\times5730$ or $0.70\\times5730$; decay is exponential, and only the LOGARITHM of the activity ratio is proportional to time.",
      "tags": [
        "radiocarbon dating",
        "exponential decay",
        "half-life"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-05",
      "lane": "thermo",
      "sub": "gibbs-free-energy",
      "type": "MCQ",
      "stem": "A system exchanges heat and volume with a large reservoir. Which statement about the approach to equilibrium is CORRECT?",
      "opts": [
        "The internal energy $U$ of the system is minimised at constant $T$ and $P$",
        "The Gibbs function $G=U+PV-TS$ is minimised at constant $T$ and $P$, while the Helmholtz function $F=U-TS$ is minimised at constant $T$ and $V$",
        "The entropy of the SYSTEM alone is maximised at constant $T$ and $P$",
        "The Gibbs function is minimised at constant $T$ and $V$"
      ],
      "ans": 1,
      "sol": "The fundamental criterion is that the TOTAL entropy of system plus reservoir increases. Writing the reservoir's entropy change as $-\\left(\\Delta U+P\\Delta V\\right)/T$ and adding the system's $\\Delta S$ gives $\\Delta S_{\\mathrm{tot}}=-\\Delta G/T$ at fixed $T$ and $P$, so maximising total entropy is exactly equivalent to MINIMISING $G$. Holding $T$ and $V$ instead removes the $P\\Delta V$ term and the same argument delivers $F$, which is why B pairs each potential with its own natural variables and D mismatches them. Option C is the standard error of applying the entropy-maximum principle to the system in isolation - correct only for a system at fixed energy and volume, not one coupled to a bath. Option A has no general basis: at constant $T$ and $P$ a system will happily raise its energy if the entropy gain pays for it, which is precisely what endothermic reactions and melting do.",
      "tags": [
        "thermodynamic potentials",
        "Gibbs minimum",
        "natural variables"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN7-06",
      "lane": "em",
      "sub": "boundary-conditions",
      "type": "MSQ",
      "stem": "Two linear media meet at an interface that may carry a free surface charge density $\\sigma_f$ and a free surface current density $\\mathbf{K}_f$. Which statement(s) about the fields at the interface is/are CORRECT?",
      "opts": [
        "The normal component of $\\mathbf{B}$ is continuous",
        "The tangential component of $\\mathbf{H}$ is continuous under all circumstances",
        "The tangential component of $\\mathbf{E}$ is continuous",
        "The normal component of $\\mathbf{D}$ jumps by $\\sigma_f$"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "Each condition comes from one Maxwell equation. $\\nabla\\cdot\\mathbf{B}=0$ applied to a pillbox gives $B_{1\\perp}=B_{2\\perp}$, so A holds - there are no magnetic monopoles to create a jump. $\\nabla\\times\\mathbf{E}=-\\partial\\mathbf{B}/\\partial t$ applied to a shrinking loop gives $E_{1\\parallel}=E_{2\\parallel}$, since the enclosed flux vanishes with the loop area, so C holds. $\\nabla\\cdot\\mathbf{D}=\\rho_f$ gives $D_{1\\perp}-D_{2\\perp}=\\sigma_f$, so D holds. B is the trap: the Ampere-Maxwell law gives $\\mathbf{H}_{1\\parallel}-\\mathbf{H}_{2\\parallel}=\\mathbf{K}_f\\times\\hat{n}$, so the tangential component of $\\mathbf{H}$ is continuous only when there is NO free surface current. It is discontinuous at the surface of a perfect conductor or an idealised current sheet - which is exactly the case where the condition matters most.",
      "tags": [
        "boundary conditions",
        "Maxwell equations",
        "surface current"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-07",
      "lane": "solid",
      "sub": "bloch-theorem",
      "type": "MSQ",
      "stem": "Bloch's theorem concerns an electron in a perfectly periodic crystal potential $V(\\mathbf{r}+\\mathbf{R})=V(\\mathbf{r})$ for every lattice vector $\\mathbf{R}$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The eigenstates take the form $\\psi_{\\mathbf{k}}(\\mathbf{r})=e^{i\\mathbf{k}\\cdot\\mathbf{r}}u_{\\mathbf{k}}(\\mathbf{r})$ with $u_{\\mathbf{k}}$ having the periodicity of the lattice",
        "$\\hbar\\mathbf{k}$ is the crystal momentum, and $\\psi_{\\mathbf{k}}$ is NOT an eigenstate of the momentum operator $\\hat{\\mathbf{p}}$",
        "The theorem holds only for a weak periodic potential, and fails in the tight-binding regime",
        "States labelled $\\mathbf{k}$ and $\\mathbf{k}+\\mathbf{G}$, with $\\mathbf{G}$ a reciprocal lattice vector, describe the same physical state"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "A is the statement of the theorem, following from the commutation of the Hamiltonian with lattice translations. B is the essential caveat: acting with $\\hat{\\mathbf{p}}$ on $e^{i\\mathbf{k}\\cdot\\mathbf{r}}u_{\\mathbf{k}}$ produces an extra term in $\\nabla u_{\\mathbf{k}}$, so $\\hbar\\mathbf{k}$ is a quantum number labelling the translation eigenvalue rather than a true mechanical momentum - which is why crystal momentum is conserved only modulo $\\mathbf{G}$, the origin of Umklapp processes. C follows because $e^{i\\mathbf{G}\\cdot\\mathbf{R}}=1$, so all distinct states can be folded into a single Brillouin zone. C is the trap: Bloch's theorem is EXACT for any periodic potential of any strength - it is a symmetry result, not an approximation. Nearly-free electron and tight binding are merely two limits in which the resulting band structure is easy to compute.",
      "tags": [
        "Bloch theorem",
        "crystal momentum",
        "Brillouin zone"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-08",
      "lane": "relativity",
      "sub": "twin-paradox",
      "type": "MCQ",
      "stem": "One twin travels to a distant star at high speed and returns, while the other stays on Earth. Which statement CORRECTLY resolves the apparent paradox?",
      "opts": [
        "The situation is perfectly symmetric, so on reunion the twins are the same age",
        "The stay-at-home twin is younger, having remained in a single inertial frame throughout",
        "The travelling twin is younger; the asymmetry is that she does not remain in one inertial frame, having turned around, so the reciprocal time-dilation argument cannot be applied to her",
        "The effect cannot be described without general relativity, since the traveller accelerates"
      ],
      "ans": 2,
      "sol": "Time dilation is reciprocal only between two INERTIAL observers, and the traveller is not one - she occupies two different inertial frames joined by a turnaround, so she may not simply reverse the argument. The cleanest formulation avoids frames altogether: elapsed proper time is the invariant length $\\displaystyle\\int\\sqrt{1-v^{2}/c^{2}}\\,dt$ of a worldline, and among all worldlines joining two events the straight, unaccelerated one is a MAXIMUM. The stay-at-home twin's path is that straight line, so she ages most, ruling out A and B. D overstates the case: special relativity handles accelerated observers perfectly well, and general relativity is needed only when gravity is present. The effect is routinely confirmed - by flown atomic clocks, and by the extended laboratory lifetimes of circulating unstable particles.",
      "tags": [
        "twin paradox",
        "proper time",
        "inertial frames"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN7-09",
      "lane": "atomic",
      "sub": "stark-effect",
      "type": "MCQ",
      "stem": "A hydrogen atom is placed in a weak uniform electric field. Which statement is CORRECT?",
      "opts": [
        "The $n=2$ manifold shows a LINEAR Stark shift, because the degenerate $2s$ and $2p$ states of opposite parity are mixed by the field",
        "Every atomic level shifts quadratically, since a stationary state can never possess a permanent electric dipole moment",
        "The ground state of hydrogen shows a linear Stark shift proportional to the applied field",
        "There is no Stark effect in hydrogen, because the nucleus is a point charge"
      ],
      "ans": 0,
      "sol": "A non-degenerate level has definite parity, so $\\langle\\mathbf{d}\\rangle=0$ and the first-order shift $-\\langle\\mathbf{d}\\rangle\\cdot\\mathbf{E}$ vanishes, leaving a quadratic shift. That is exactly the situation for the hydrogen GROUND state, which rules out C. But hydrogen's $n=2$ level is four-fold degenerate and contains states of BOTH parities, $2s$ ($\\ell=0$) and $2p$ ($\\ell=1$). Degenerate perturbation theory then diagonalises the field within that manifold, mixing $2s$ with $2p_0$ into combinations carrying a permanent dipole $\\pm3ea_0$; the level splits linearly into three, with the $m=\\pm1$ states unshifted. So B is true only for non-degenerate levels and fails here - the accidental $\\ell$ degeneracy of the Coulomb potential is what makes hydrogen special.",
      "tags": [
        "Stark effect",
        "degenerate perturbation theory",
        "parity"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN7-10",
      "lane": "classical",
      "sub": "canonical-transformation",
      "type": "MCQ",
      "stem": "A transformation $(q,p)\\to(Q,P)$ for one degree of freedom is canonical if and only if the Poisson bracket $\\{Q,P\\}_{q,p}=\\dfrac{\\partial Q}{\\partial q}\\dfrac{\\partial P}{\\partial p}-\\dfrac{\\partial Q}{\\partial p}\\dfrac{\\partial P}{\\partial q}$ equals $1$. Which of the following is canonical?",
      "opts": [
        "$Q=q^{2},\\;P=2qp$",
        "$Q=\\sqrt{q},\\;P=p\\sqrt{q}$",
        "$Q=q^{2},\\;P=\\dfrac{p}{2q}$",
        "$Q=p^{2},\\;P=q^{2}$"
      ],
      "ans": 2,
      "sol": "Evaluate the bracket in each case. For C, $\\dfrac{\\partial Q}{\\partial q}=2q$ and $\\dfrac{\\partial P}{\\partial p}=\\dfrac{1}{2q}$, while $\\dfrac{\\partial Q}{\\partial p}=0$, so $\\{Q,P\\}=2q\\cdot\\dfrac{1}{2q}=1$: canonical. For A the same derivatives give $2q\\cdot 2q=4q^{2}\\neq1$. For B, $\\dfrac{1}{2\\sqrt q}\\cdot\\sqrt q=\\tfrac12\\neq1$ - a constant, so the transformation is only canonical up to a scale factor, the commonest near-miss. For D, $\\{Q,P\\}=0-2p\\cdot2q=-4pq\\neq1$. The geometric content is that a canonical transformation preserves the symplectic form, hence phase-space area - Liouville's theorem - which is why only C is an admissible change of variables in Hamiltonian mechanics.",
      "tags": [
        "canonical transformation",
        "Poisson bracket",
        "Liouville"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN7-11",
      "lane": "mathphys",
      "sub": "cayley-hamilton",
      "type": "NAT",
      "stem": "Let $A=\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}$. Using the Cayley-Hamilton theorem, the $(1,1)$ element of $A^{3}$ is",
      "opts": [],
      "ans": "13.5 to 14.5",
      "sol": "The characteristic polynomial is $\\lambda^{2}-(\\mathrm{tr}A)\\lambda+\\det A=\\lambda^{2}-4\\lambda+3$, so Cayley-Hamilton gives $A^{2}=4A-3I$. Then $A^{3}=A(4A-3I)=4A^{2}-3A=4(4A-3I)-3A=13A-12I$. Hence $A^{3}=13\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}-12I=\\begin{pmatrix}14&13\\\\13&14\\end{pmatrix}$, and the $(1,1)$ element is $14$. Check independently with eigenvalues $3$ and $1$: the symmetric combination scales by $3^{3}=27$ and the antisymmetric one by $1$, giving $\\tfrac12(27+1)=14$ on the diagonal and $\\tfrac12(27-1)=13$ off it - the same matrix. The trap is cubing the entries individually, which would give $8$; matrix powers are not elementwise.",
      "tags": [
        "Cayley-Hamilton",
        "matrix powers",
        "characteristic polynomial"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN7-12",
      "lane": "electronics",
      "sub": "schmitt-trigger",
      "type": "NAT",
      "stem": "In a NON-inverting Schmitt trigger the inverting input is grounded, the signal reaches the non-inverting input through $R_1=10\\,\\mathrm{k}\\Omega$, and feedback arrives there from the output through $R_2=100\\,\\mathrm{k}\\Omega$. The op-amp saturates at $\\pm12\\,\\mathrm{V}$. The width of the hysteresis window, in volts (one decimal place), is",
      "opts": [],
      "ans": "2.3 to 2.5",
      "sol": "Superposition at the non-inverting node gives $V_{+}=\\dfrac{R_2V_{in}+R_1V_{out}}{R_1+R_2}$, and the comparator switches when $V_{+}$ crosses the grounded reference, $V_{+}=0$. That condition is $V_{in}=-\\dfrac{R_1}{R_2}V_{out}$. With $V_{out}=+12\\,\\mathrm{V}$ the lower trip point is $-1.2\\,\\mathrm{V}$; with $V_{out}=-12\\,\\mathrm{V}$ the upper trip point is $+1.2\\,\\mathrm{V}$. The hysteresis width is the separation of the two, $V_H=2\\dfrac{R_1}{R_2}V_{sat}=2(0.1)(12)=2.4\\,\\mathrm{V}$. Traps: quoting a single threshold, $1.2\\,\\mathrm{V}$, instead of the window; and inverting the resistor ratio to get $R_2/R_1=10$ and an impossible $240\\,\\mathrm{V}$. The purpose of the window is noise immunity - once the output has flipped, the input must travel the full $2.4\\,\\mathrm{V}$ back before it can flip again, so a noisy slow-moving signal cannot cause repeated false triggering near the threshold.",
      "tags": [
        "Schmitt trigger",
        "hysteresis",
        "positive feedback"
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
