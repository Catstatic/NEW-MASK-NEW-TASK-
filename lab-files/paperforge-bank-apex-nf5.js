window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-5"] = {
  "id": "pf-apex-nf-5",
  "label": "APEX TEXT V — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N5",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 5. Nuclear and solid-state depth: SEMF competition, moderation, deuteron, Wiedemann-Franz, Curie-Weiss sign, carrier statistics, plus skin depth, gauge freedom, third law and group velocity. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "MCQ": 6,
    "NAT": 3,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN5-01",
      "lane": "nuclear",
      "sub": "semi-empirical-mass",
      "type": "MCQ",
      "stem": "In the semi-empirical mass formula the binding energy contains a symmetry term $-a_{\\mathrm{sym}}\\dfrac{(N-Z)^{2}}{A}$ and a Coulomb term $-a_C\\dfrac{Z(Z-1)}{A^{1/3}}$. Light stable nuclei have $N\\approx Z$, whereas heavy stable nuclei have $N$ substantially larger than $Z$. The reason is that",
      "opts": [
        "the symmetry term changes sign above $A\\approx40$, and then favours a neutron excess",
        "the pairing term dominates in heavy nuclei and forces neutrons to outnumber protons",
        "the Coulomb term grows roughly as $Z^{2}/A^{1/3}$, faster than the symmetry term's penalty for $N\\neq Z$, so extra neutrons dilute the proton repulsion at modest symmetry cost",
        "the surface term becomes negligible in heavy nuclei, removing the constraint $N=Z$"
      ],
      "ans": 2,
      "sol": "The symmetry term always penalises $N\\neq Z$ - it never changes sign, so option A is wrong - and it does so with a cost that falls off as $1/A$. The Coulomb term, by contrast, rises steeply with proton number. Adding a neutron costs a little symmetry energy but adds no charge, so beyond $A\\approx40$ the trade-off tips and the valley of stability bends away from the $N=Z$ line, reaching $N/Z\\approx1.5$ near uranium. The pairing term is a small even-odd correction of order $A^{-1/2}$ and cannot drive a systematic trend, so B fails; the surface term is a charge-independent $A^{2/3}$ correction that has nothing to say about the $N/Z$ ratio, so D fails. The same competition sets the fission limit through $Z^{2}/A$.",
      "tags": [
        "SEMF",
        "valley of stability",
        "Coulomb vs symmetry"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN5-02",
      "lane": "nuclear",
      "sub": "neutron-moderation",
      "type": "NAT",
      "stem": "In a graphite-moderated reactor the average logarithmic energy decrement per elastic collision is $\\xi=0.158$ for carbon. The number of collisions needed to slow a fission neutron from $2.0\\,\\mathrm{MeV}$ to a thermal energy of $0.025\\,\\mathrm{eV}$ is closest to (give an integer)",
      "opts": [],
      "ans": "112 to 119",
      "sol": "By definition $\\xi=\\left\\langle\\ln\\dfrac{E_{\\text{before}}}{E_{\\text{after}}}\\right\\rangle$ per collision, so the collisions add logarithmically: $n=\\dfrac{1}{\\xi}\\ln\\dfrac{E_0}{E_{\\mathrm{th}}}=\\dfrac{1}{0.158}\\ln\\!\\left(\\dfrac{2.0\\times10^{6}}{0.025}\\right)=\\dfrac{\\ln(8.0\\times10^{7})}{0.158}=\\dfrac{18.20}{0.158}\\approx115$. The value $\\xi=0.158$ follows from $\\xi=1+\\dfrac{(A-1)^{2}}{2A}\\ln\\dfrac{A-1}{A+1}$ with $A=12$. The comparison that matters: hydrogen has $\\xi=1$ and needs only about $18$ collisions, which is why water is a far more effective moderator per collision than graphite - though hydrogen's neutron absorption cross-section is the price paid, and it is why graphite or heavy water permits a natural-uranium reactor while ordinary water does not.",
      "tags": [
        "moderation",
        "logarithmic energy decrement",
        "reactor physics"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-03",
      "lane": "nuclear",
      "sub": "deuteron",
      "type": "MSQ",
      "stem": "The deuteron is the only bound two-nucleon system, with a binding energy of $2.22\\,\\mathrm{MeV}$. Which statement(s) about it is/are CORRECT?",
      "opts": [
        "The spin-singlet $^{1}S_{0}$ neutron-proton state is also bound, though less deeply than the triplet",
        "Its ground state has $J^{\\pi}=1^{+}$, a spin triplet",
        "It has no bound excited state",
        "Its small but non-zero electric quadrupole moment shows the ground state is not a pure $^{3}S_{1}$ state, requiring a non-central tensor force"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B, C and D are the three textbook facts. The ground state is $^{3}S_{1}$ with a small $^{3}D_{1}$ admixture (about $4\\%$), giving $J^{\\pi}=1^{+}$; the well is so shallow that it supports exactly one bound level and no excited state; and a pure $S$ state would be spherical with zero quadrupole moment, so the measured $Q=+0.286\\,\\mathrm{fm}^{2}$ is direct evidence for the tensor component of the nuclear force. A is the trap and the physics is sharp: the singlet $^{1}S_{0}$ state is NOT bound. It sits just barely above threshold as a virtual state, which is precisely why the nucleon-nucleon force must be spin dependent - a spin-independent force would bind both channels or neither. That near-miss also produces the enormous low-energy $n$-$p$ scattering length.",
      "tags": [
        "deuteron",
        "tensor force",
        "spin dependence"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-04",
      "lane": "solid",
      "sub": "wiedemann-franz",
      "type": "NAT",
      "stem": "The Wiedemann-Franz law states $\\dfrac{\\kappa}{\\sigma T}=L$ with the Sommerfeld value $L=2.44\\times10^{-8}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$. Copper has electrical conductivity $\\sigma=5.9\\times10^{7}\\,\\mathrm{S\\,m^{-1}}$ at $T=300\\,\\mathrm{K}$. Its predicted electronic thermal conductivity, in $\\mathrm{W\\,m^{-1}\\,K^{-1}}$, is",
      "opts": [],
      "ans": "420 to 445",
      "sol": "$\\kappa=L\\sigma T=(2.44\\times10^{-8})(5.9\\times10^{7})(300)=(1.4396)(300)\\approx432\\,\\mathrm{W\\,m^{-1}\\,K^{-1}}$. Measured copper is about $400\\,\\mathrm{W\\,m^{-1}\\,K^{-1}}$, so the free-electron estimate is good to roughly $8\\%$ - impressive for a one-line formula, and the reason both conduction channels are dominated by the same carriers. The Lorenz number itself is $L=\\dfrac{\\pi^{2}}{3}\\left(\\dfrac{k_B}{e}\\right)^{2}$, containing no material parameter at all, which is the striking content of the law. The common error is omitting the factor $T$, which gives $1.44\\,\\mathrm{W\\,m^{-1}\\,K^{-1}}$ - three orders of magnitude too small.",
      "tags": [
        "Wiedemann-Franz",
        "Lorenz number",
        "thermal conductivity"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-05",
      "lane": "solid",
      "sub": "curie-weiss",
      "type": "MCQ",
      "stem": "The magnetic susceptibility of a certain material follows the Curie-Weiss law $\\chi=\\dfrac{C}{T-\\theta}$ with $\\theta=-50\\,\\mathrm{K}$. Which statement is CORRECT?",
      "opts": [
        "The dominant exchange interaction is antiferromagnetic, and $\\chi$ stays finite at every $T>0$",
        "The susceptibility diverges at $T=-50\\,\\mathrm{K}$, where the material orders",
        "The material is ferromagnetic with a Curie temperature of $50\\,\\mathrm{K}$",
        "A negative $\\theta$ means the material is diamagnetic"
      ],
      "ans": 0,
      "sol": "The sign of $\\theta$ reports the sign of the exchange coupling. A POSITIVE $\\theta$ signals ferromagnetic exchange, with $\\chi$ diverging at $T=\\theta$ where spontaneous order sets in. A NEGATIVE $\\theta$, as here, signals antiferromagnetic exchange: the denominator $T+50$ never vanishes for $T>0$, so $\\chi$ remains finite everywhere and instead passes through a maximum at the Neel temperature, below which the law fails altogether. Option B is unphysical - it locates the divergence at a negative absolute temperature. Option D confuses two distinct effects: Curie-Weiss behaviour describes PARAMAGNETIC moments (here $\\chi>0$), whereas diamagnetism is a small negative $\\chi$ that is nearly temperature independent.",
      "tags": [
        "Curie-Weiss",
        "antiferromagnetism",
        "susceptibility"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN5-06",
      "lane": "solid",
      "sub": "semiconductor-carriers",
      "type": "MSQ",
      "stem": "A silicon crystal is doped with donors of concentration $N_d$. Let $n$ and $p$ be the electron and hole concentrations and $n_i$ the intrinsic carrier concentration at the same temperature. Which statement(s) is/are CORRECT?",
      "opts": [
        "In thermal equilibrium $np=n_i^{2}$, whatever the doping level",
        "For $N_d\\gg n_i$ the material has $n\\approx N_d$ and $p\\approx n_i^{2}/N_d$, so the hole concentration is SUPPRESSED by doping",
        "Doubling $N_d$ doubles $n_i$",
        "$n_i$ varies with temperature as $T^{3/2}\\exp\\!\\left(-E_g/2k_BT\\right)$"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "The law of mass action $np=n_i^{2}$ holds in equilibrium at fixed temperature regardless of doping, because adding donors shifts the Fermi level without changing the product - so A holds, and B is its immediate consequence: majority carriers rise, MINORITY carriers fall by the same factor. That suppression is what makes a $p$-$n$ junction rectify. D is the standard result from integrating the band-edge densities of states with Boltzmann tails, the exponential half-gap factor dominating. C is the trap and it is a definitional error: $n_i$ is the INTRINSIC concentration, a property of the host material and temperature alone ($E_g$, effective masses, $T$). It is completely independent of how much dopant is added - doping changes $n$ and $p$ individually while leaving $n_i$ untouched.",
      "tags": [
        "law of mass action",
        "doping",
        "intrinsic carriers"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-07",
      "lane": "em",
      "sub": "skin-depth",
      "type": "NAT",
      "stem": "A good conductor has skin depth $\\delta=\\sqrt{\\dfrac{2}{\\omega\\mu\\sigma}}$. For copper ($\\sigma=5.9\\times10^{7}\\,\\mathrm{S\\,m^{-1}}$, $\\mu=\\mu_0=4\\pi\\times10^{-7}\\,\\mathrm{H\\,m^{-1}}$) at the mains frequency $f=50\\,\\mathrm{Hz}$, the skin depth in millimetres (one decimal place) is",
      "opts": [],
      "ans": "9.0 to 9.5",
      "sol": "With $\\omega=2\\pi f=314.16\\,\\mathrm{rad\\,s^{-1}}$, $\\omega\\mu\\sigma=(314.16)(1.2566\\times10^{-6})(5.9\\times10^{7})=2.329\\times10^{4}$, so $\\delta=\\sqrt{\\dfrac{2}{2.329\\times10^{4}}}=9.27\\times10^{-3}\\,\\mathrm{m}=9.3\\,\\mathrm{mm}$. Two traps: writing $f$ where $\\omega$ belongs inflates the answer by $\\sqrt{2\\pi}=2.5$, and dropping the factor $2$ shrinks it by $\\sqrt{2}$. The physical reading is that at $50\\,\\mathrm{Hz}$ the current in a thick busbar flows in roughly the outer centimetre, so conductors much fatter than that waste copper - and since $\\delta\\propto f^{-1/2}$, at $1\\,\\mathrm{GHz}$ the same metal confines the current to about $2\\,\\mu\\mathrm{m}$, which is why microwave components are merely silver plated.",
      "tags": [
        "skin depth",
        "good conductor",
        "frequency scaling"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-08",
      "lane": "em",
      "sub": "gauge-transformation",
      "type": "MCQ",
      "stem": "The electromagnetic potentials may be changed by $\\mathbf{A}\\to\\mathbf{A}+\\nabla\\chi$ and $V\\to V-\\dfrac{\\partial\\chi}{\\partial t}$ for any scalar function $\\chi(\\mathbf{r},t)$. Which statement is CORRECT?",
      "opts": [
        "The transformation leaves $\\mathbf{B}$ unchanged but alters $\\mathbf{E}$",
        "The Lorenz condition $\\nabla\\cdot\\mathbf{A}+\\mu_0\\varepsilon_0\\dfrac{\\partial V}{\\partial t}=0$ fixes $\\mathbf{A}$ uniquely",
        "Gauge freedom exists only in magnetostatics, where $V$ plays no role",
        "Both $\\mathbf{E}$ and $\\mathbf{B}$ are unchanged, yet $\\mathbf{A}$ still has observable consequences, as in the Aharonov-Bohm effect"
      ],
      "ans": 3,
      "sol": "$\\mathbf{B}=\\nabla\\times\\mathbf{A}$ is unchanged because $\\nabla\\times\\nabla\\chi=0$, and $\\mathbf{E}=-\\nabla V-\\dfrac{\\partial\\mathbf{A}}{\\partial t}$ is unchanged because the two added pieces $+\\nabla\\dfrac{\\partial\\chi}{\\partial t}$ and $-\\nabla\\dfrac{\\partial\\chi}{\\partial t}$ cancel exactly - so A fails. The subtlety in D is the genuinely quantum part: an electron passing either side of a confined flux acquires a phase $\\dfrac{q}{\\hbar}\\oint\\mathbf{A}\\cdot d\\boldsymbol{l}$ and the interference pattern shifts, even though it travels only where $\\mathbf{B}=0$. The potential is therefore more than bookkeeping, though only its gauge-invariant loop integral - the enclosed flux - is measurable. B fails because the Lorenz condition still permits any $\\chi$ obeying the wave equation $\\Box\\chi=0$; C fails because the freedom is fully general.",
      "tags": [
        "gauge invariance",
        "Aharonov-Bohm",
        "Lorenz gauge"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN5-09",
      "lane": "thermo",
      "sub": "third-law",
      "type": "MSQ",
      "stem": "Which statement(s) about the third law of thermodynamics is/are CORRECT?",
      "opts": [
        "The entropy of a perfect crystalline solid tends to zero as $T\\to0$",
        "All heat capacities must vanish as $T\\to0$",
        "The thermal expansivity $\\alpha=\\dfrac{1}{V}\\left(\\dfrac{\\partial V}{\\partial T}\\right)_P$ tends to zero as $T\\to0$",
        "Absolute zero can be reached in a finite number of steps provided the working substance is ideal"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "A is the Nernst statement. B follows: if $S\\to0$ then $S(T)=\\displaystyle\\int_0^{T}\\dfrac{C}{T'}dT'$ can only converge if $C\\to0$, which is why the classical Dulong-Petit value $3Nk_B$ must fail at low temperature and why the Debye $T^{3}$ law exists. C follows from the Maxwell relation $\\left(\\dfrac{\\partial S}{\\partial P}\\right)_T=-V\\alpha$: if $S\\to0$ for every pressure, its pressure derivative vanishes too, so $\\alpha\\to0$. D is the trap - it states the exact OPPOSITE of the unattainability principle. Each halving of the temperature yields a smaller entropy reduction as the isentropes converge, so absolute zero needs infinitely many steps. Experiments reach nanokelvins, never zero.",
      "tags": [
        "third law",
        "Nernst",
        "unattainability"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN5-10",
      "lane": "thermo",
      "sub": "heat-pump-cop",
      "type": "MCQ",
      "stem": "A reversible heat pump keeps a room at $22\\,{}^\\circ\\mathrm{C}$ while the outside air is at $2\\,{}^\\circ\\mathrm{C}$. Its coefficient of performance for HEATING is closest to",
      "opts": [
        "$13.8$",
        "$14.8$",
        "$0.068$",
        "$1.10$"
      ],
      "ans": 1,
      "sol": "Work in kelvin: $T_h=295\\,\\mathrm{K}$, $T_c=275\\,\\mathrm{K}$, $T_h-T_c=20\\,\\mathrm{K}$. For heating, $\\mathrm{COP}_{\\mathrm{heat}}=\\dfrac{Q_h}{W}=\\dfrac{T_h}{T_h-T_c}=\\dfrac{295}{20}=14.8$. Option A is the deliberate trap: $\\dfrac{T_c}{T_h-T_c}=\\dfrac{275}{20}=13.8$ is the COP for COOLING, and the two differ by exactly $1$ since $Q_h=Q_c+W$. Option C is the Carnot EFFICIENCY $1-T_c/T_h=0.068$, the reciprocal-style trap of treating the pump as an engine. The headline point: the device delivers about fifteen joules of heat per joule of work, because it MOVES heat rather than generating it - a resistive heater is stuck at $\\mathrm{COP}=1$. Using Celsius would give the absurd $22/20=1.1$, option D.",
      "tags": [
        "heat pump",
        "COP",
        "Carnot"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN5-11",
      "lane": "quantum",
      "sub": "ehrenfest",
      "type": "MCQ",
      "stem": "Ehrenfest's theorem gives $\\dfrac{d\\langle p\\rangle}{dt}=-\\left\\langle\\dfrac{dV}{dx}\\right\\rangle$ for a particle in a potential $V(x)$. Which statement is CORRECT?",
      "opts": [
        "It shows that $\\langle x\\rangle$ follows the classical trajectory exactly, for any potential",
        "It holds only for stationary states, where expectation values are time independent",
        "The classical equation $m\\ddot{\\langle x\\rangle}=-V'(\\langle x\\rangle)$ is recovered exactly only when $V$ is at most quadratic in $x$",
        "It requires the explicit limit $\\hbar\\to0$ to be taken before it is valid"
      ],
      "ans": 2,
      "sol": "The theorem is exact for any state and any potential, so B and D are wrong - it is a straight consequence of the Schrodinger equation, with no classical limit assumed. The subtlety is the ORDER of averaging: the theorem gives $\\langle V'(x)\\rangle$, whereas Newton's law would need $V'(\\langle x\\rangle)$. Expanding about $\\langle x\\rangle$, $\\langle V'(x)\\rangle=V'(\\langle x\\rangle)+\\tfrac12V'''(\\langle x\\rangle)\\langle(\\Delta x)^{2}\\rangle+\\dots$, so the two agree exactly only when $V'''=0$, i.e. $V$ at most quadratic - free particle, uniform field, harmonic oscillator. That is why a coherent state of the oscillator tracks the classical orbit forever without spreading, while a wave packet in an anharmonic well does not, which rules out A.",
      "tags": [
        "Ehrenfest theorem",
        "classical limit",
        "wave packet"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN5-12",
      "lane": "optics",
      "sub": "group-velocity",
      "type": "MCQ",
      "stem": "A transparent glass has refractive index $n=1.500$ at $\\lambda=600\\,\\mathrm{nm}$, where the dispersion is $\\dfrac{dn}{d\\lambda}=-4.0\\times10^{4}\\,\\mathrm{m^{-1}}$. Using the group index $n_g=n-\\lambda\\dfrac{dn}{d\\lambda}$, the group velocity of a pulse is closest to",
      "opts": [
        "$1.97\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$",
        "$2.03\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$",
        "$2.00\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$",
        "$3.00\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$"
      ],
      "ans": 0,
      "sol": "$n_g=1.500-(600\\times10^{-9})(-4.0\\times10^{4})=1.500+0.024=1.524$, so $v_g=\\dfrac{c}{n_g}=\\dfrac{3.00\\times10^{8}}{1.524}=1.97\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$. Compare the PHASE velocity $c/n=2.00\\times10^{8}$, option C: in a normally dispersive medium ($dn/d\\lambda<0$) the group index exceeds $n$, so the pulse ENVELOPE travels slower than its carrier. Option B comes from a sign slip that gives $n_g=1.476$ and would place the pulse ahead of its own wavefronts. The difference looks tiny, but over a kilometre of fibre the resulting group-velocity dispersion is what broadens pulses and caps the data rate.",
      "tags": [
        "group velocity",
        "dispersion",
        "group index"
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
