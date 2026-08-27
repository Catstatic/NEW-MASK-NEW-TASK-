window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-3"] = {
  "id": "pf-apex-nf-3",
  "label": "APEX TEXT III — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N3",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 3. Response functions, ensemble fluctuations, relativistic thresholds, exchange symmetry and variational bounds. AI-generated practice, not a past paper.",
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
      "id": "AN3-01",
      "lane": "mathphys",
      "sub": "green-function",
      "type": "MCQ",
      "stem": "The Green's function $G(x,x')$ of the operator $\\dfrac{d^2}{dx^2}$ on $0\\le x\\le 1$ is defined by $\\dfrac{\\partial^2 G}{\\partial x^2}=\\delta(x-x')$ with the Dirichlet conditions $G(0,x')=G(1,x')=0$. The value of $G\\!\\left(\\tfrac12,\\tfrac12\\right)$ is",
      "opts": [
        "$+\\dfrac14$",
        "$-\\dfrac14$",
        "$-\\dfrac12$",
        "$-\\dfrac18$"
      ],
      "ans": 1,
      "sol": "Away from $x'$ the equation is $G''=0$, so $G=Ax$ for $x<x'$ (killing $G(0)=0$) and $G=B(x-1)$ for $x>x'$ (killing $G(1)=0$). Continuity at $x=x'$ gives $Ax'=B(x'-1)$, and integrating the equation across $x'$ gives the unit slope jump $B-A=1$. Solving, $A=x'-1$ and $B=x'$, i.e. $G(x,x')=x_<\\left(x_>-1\\right)$, which is NEGATIVE throughout the interval. At $x=x'=\\tfrac12$, $G=\\tfrac12\\left(\\tfrac12-1\\right)=-\\tfrac14$. Two traps: the sign (for $d^2/dx^2$ between Dirichlet walls the Green's function is negative, unlike the $+$ convention used when the operator is written $-d^2/dx^2$), and dropping the jump condition, which rescales the whole answer.",
      "tags": [
        "Green function",
        "Dirichlet",
        "jump condition"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN3-02",
      "lane": "thermo",
      "sub": "clausius-clapeyron",
      "type": "NAT",
      "stem": "Water boils at $100\\,{}^\\circ\\mathrm{C}$ under $1\\,\\mathrm{atm}=1.013\\times10^{5}\\,\\mathrm{Pa}$, with molar latent heat of vaporisation $L=40.7\\,\\mathrm{kJ\\,mol^{-1}}$. Treating the vapour as an ideal gas and neglecting the molar volume of the liquid, the DECREASE in the boiling point when the ambient pressure falls to $0.90\\,\\mathrm{atm}$, in kelvin (two decimal places), is",
      "opts": [],
      "ans": "2.70 to 3.00",
      "sol": "With $V_{\\text{gas}}\\gg V_{\\text{liq}}$ and $V_{\\text{gas}}=RT/P$, the Clausius-Clapeyron equation $\\dfrac{dP}{dT}=\\dfrac{L}{T\\,\\Delta V}$ becomes $\\dfrac{dP}{dT}=\\dfrac{LP}{RT^{2}}$. Substituting $T=373.15\\,\\mathrm{K}$: $\\dfrac{dP}{dT}=\\dfrac{(40700)(1.013\\times10^{5})}{(8.314)(373.15)^{2}}=3.56\\times10^{3}\\,\\mathrm{Pa\\,K^{-1}}$. A pressure drop of $\\Delta P=0.10\\times1.013\\times10^{5}=1.013\\times10^{4}\\,\\mathrm{Pa}$ therefore lowers the boiling point by $\\Delta T=\\dfrac{1.013\\times10^{4}}{3.56\\times10^{3}}\\approx2.84\\,\\mathrm{K}$ (boiling at about $97.2\\,{}^\\circ\\mathrm{C}$, the familiar high-altitude result). The classic error is putting $T=100$ into $T^2$ instead of $373.15\\,\\mathrm{K}$, which inflates $dP/dT$ by a factor $13.9$ and shrinks the answer to $0.2\\,\\mathrm{K}$.",
      "tags": [
        "Clausius-Clapeyron",
        "latent heat",
        "boiling point"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-03",
      "lane": "thermo",
      "sub": "response-functions",
      "type": "MCQ",
      "stem": "For any homogeneous substance $C_P-C_V=\\dfrac{TV\\alpha^{2}}{\\kappa_T}$, where $\\alpha$ is the volume thermal expansivity and $\\kappa_T$ the isothermal compressibility. Which statement is CORRECT?",
      "opts": [
        "$C_P<C_V$ for a substance with negative $\\alpha$, such as water between $0$ and $4\\,{}^\\circ\\mathrm{C}$",
        "$C_P=C_V$ holds only for an ideal gas in the low-density limit",
        "$C_P-C_V=R$ per mole for every substance, as required by the third law",
        "$C_P=C_V$ at any temperature where the volume expansivity vanishes"
      ],
      "ans": 3,
      "sol": "The expansivity enters SQUARED, so the sign of $\\alpha$ is irrelevant: with $T>0$, $V>0$ and $\\kappa_T>0$ (a stability requirement), $C_P\\ge C_V$ always. Equality occurs precisely when $\\alpha=0$ - which really happens, at the $4\\,{}^\\circ\\mathrm{C}$ density maximum of water, where $C_P=C_V$ exactly. So option A inverts the physics and option B is too narrow. $C_P-C_V=R$ follows from the general formula only for an ideal gas ($\\alpha=1/T$, $\\kappa_T=1/P$ gives $TVP/T^{2}\\cdot T=R$ per mole); it has nothing to do with the third law.",
      "tags": [
        "response functions",
        "Cp - Cv",
        "stability"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN3-04",
      "lane": "statmech",
      "sub": "bose-einstein-condensation",
      "type": "MCQ",
      "stem": "An ideal Bose gas of particles of mass $m$ and number density $n$ undergoes Bose-Einstein condensation below $T_c\\propto\\dfrac{\\hbar^{2}n^{2/3}}{m k_B}$. If the number density is increased EIGHTFOLD while the particle mass is simultaneously HALVED, the condensation temperature changes by a factor",
      "opts": [
        "$8$",
        "$4$",
        "$2$",
        "$16$"
      ],
      "ans": 0,
      "sol": "$T_c\\propto n^{2/3}/m$. The density factor contributes $8^{2/3}=(2^{3})^{2/3}=4$, and halving the mass contributes another factor $2$, so $T_c$ rises by $4\\times2=8$. Answering $4$ means the mass dependence was dropped; answering $16$ comes from misreading the exponent as $n^{4/3}$; answering $2$ comes from using $n^{1/3}$. Physically $T_c$ is set by the density at which the thermal de Broglie wavelength becomes comparable to the interparticle spacing, $n\\lambda_T^{3}\\simeq2.612$, and lighter particles have longer $\\lambda_T$ at a given temperature - which is why condensing hydrogen is easier than condensing rubidium.",
      "tags": [
        "BEC",
        "critical temperature",
        "scaling"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN3-05",
      "lane": "statmech",
      "sub": "fluctuations",
      "type": "MSQ",
      "stem": "For a system in contact with a heat bath at temperature $T$, the canonical ensemble gives the mean-square energy fluctuation $\\langle(\\Delta E)^{2}\\rangle=k_BT^{2}C_V$. Which statement(s) is/are CORRECT?",
      "opts": [
        "For an ideal monatomic gas of $N$ atoms, $\\Delta E_{\\mathrm{rms}}/\\langle E\\rangle=\\sqrt{2/3N}$",
        "The relation forces $C_V\\ge0$, since the left-hand side cannot be negative",
        "Relative fluctuations fall as $N^{-1/2}$, so the canonical and microcanonical ensembles predict the same thermodynamics in the limit $N\\to\\infty$",
        "The identical formula gives the energy fluctuation of the same system in the MICROCANONICAL ensemble"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "For the monatomic gas $\\langle E\\rangle=\\tfrac32Nk_BT$ and $C_V=\\tfrac32Nk_B$, so $\\langle(\\Delta E)^{2}\\rangle=\\tfrac32Nk_B^{2}T^{2}$ and $\\dfrac{\\Delta E_{\\mathrm{rms}}}{\\langle E\\rangle}=\\dfrac{\\sqrt{3N/2}\\,k_BT}{\\tfrac32Nk_BT}=\\sqrt{\\dfrac{2}{3N}}$, giving A. Since the mean square is non-negative, $C_V\\ge0$ follows - the statistical origin of thermal stability, so B holds. The $N^{-1/2}$ suppression is exactly the statement of ensemble equivalence, so C holds. D is the trap: the microcanonical ensemble fixes the energy by construction, so its energy fluctuation is ZERO. The formula is a property of the canonical distribution, obtained as $\\langle(\\Delta E)^{2}\\rangle=\\partial^{2}\\ln Z/\\partial\\beta^{2}$, and cannot be carried over.",
      "tags": [
        "fluctuations",
        "canonical ensemble",
        "ensemble equivalence"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-06",
      "lane": "relativity",
      "sub": "threshold-energy",
      "type": "NAT",
      "stem": "A proton beam strikes a hydrogen target at rest, producing neutral pions through $p+p\\to p+p+\\pi^{0}$. Taking $m_pc^{2}=938.3\\,\\mathrm{MeV}$ and $m_\\pi c^{2}=135.0\\,\\mathrm{MeV}$, the THRESHOLD KINETIC ENERGY of the incident proton, in MeV, is",
      "opts": [],
      "ans": "277 to 283",
      "sol": "Work with the invariant $s$. For a projectile of energy $E$ on a target at rest, $s=2m_p^{2}c^{4}+2m_pc^{2}E$. At threshold all three final particles are at rest in the centre-of-momentum frame, so $\\sqrt{s}=(2m_p+m_\\pi)c^{2}$. Equating and subtracting the rest energy, $T=\\dfrac{(2m_p+m_\\pi)^{2}c^{4}-4m_p^{2}c^{4}}{2m_pc^{2}}=2m_\\pi c^{2}\\left(1+\\dfrac{m_\\pi}{4m_p}\\right)$. Numerically $T=270.0\\left(1+\\dfrac{135.0}{3753.2}\\right)=270.0(1.0360)\\approx279.7\\,\\mathrm{MeV}$. The two traps are answering $135\\,\\mathrm{MeV}$ (the pion rest energy, which would be the answer only in a collider) and answering $270\\,\\mathrm{MeV}$ (forgetting that the two protons must also recoil, which costs the extra $\\sim10\\,\\mathrm{MeV}$).",
      "tags": [
        "threshold",
        "invariant mass",
        "pion production"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-07",
      "lane": "relativity",
      "sub": "simultaneity",
      "type": "MSQ",
      "stem": "Two events in flat spacetime are separated by a SPACELIKE interval, $\\Delta s^{2}=\\Delta x^{2}-c^{2}\\Delta t^{2}>0$. Which statement(s) is/are CORRECT?",
      "opts": [
        "There is an inertial frame in which the two events are simultaneous",
        "A light signal emitted at one event can arrive at the other, so the events may be causally related",
        "The TIME ORDER of the two events is different in different inertial frames",
        "There is no inertial frame in which the two events happen at the same spatial point"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "Spacelike separation means $|\\Delta x|>c|\\Delta t|$. Boosting with $v=c^{2}\\Delta t/\\Delta x$ (which is less than $c$ precisely because the interval is spacelike) makes $\\Delta t'=0$, so A holds; boosting past that value flips the sign of $\\Delta t'$, so C holds. Making the events coincide in space would require $v=\\Delta x/\\Delta t>c$, which is impossible, so D holds. B is the trap: light covers only $c|\\Delta t|<|\\Delta x|$, so NO signal connects the events and neither can influence the other. That is exactly why the frame-dependence of their order in C creates no causal paradox - relativity permits the order of two events to be reversed only when they cannot communicate.",
      "tags": [
        "spacelike",
        "simultaneity",
        "causality"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-08",
      "lane": "quantum",
      "sub": "identical-particles",
      "type": "MSQ",
      "stem": "Two non-interacting IDENTICAL particles are placed in a one-dimensional infinite square well whose single-particle levels are $E_n=n^{2}E_1$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The Pauli principle forbids two spin-$\\tfrac12$ particles from sharing the same spatial quantum number $n$",
        "For two spin-$0$ bosons the ground-state energy is $2E_1$",
        "For two spin-$\\tfrac12$ fermions in the spin SINGLET state the ground-state energy is $2E_1$",
        "For two spin-$\\tfrac12$ fermions in a spin TRIPLET state the lowest available energy is $5E_1$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "The total state must be symmetric for bosons and antisymmetric for fermions. Bosons may both sit in $n=1$, giving $2E_1$, so B holds. For fermions the singlet spin state is ANTIsymmetric, so the spatial part must be symmetric and both particles can occupy $n=1$: again $2E_1$, so C holds. The triplet spin state is symmetric, forcing an antisymmetric spatial part $\\propto\\psi_1(x_1)\\psi_2(x_2)-\\psi_2(x_1)\\psi_1(x_2)$, which requires two DIFFERENT levels; the cheapest choice is $n=1,2$, giving $E_1+4E_1=5E_1$, so D holds. A is the trap - the familiar shorthand is wrong as stated. Pauli forbids two fermions from sharing the same COMPLETE set of quantum numbers, spin included; two fermions with opposite spins share $n=1$ quite happily, which is the whole basis of electron pairing in atomic shells.",
      "tags": [
        "exchange symmetry",
        "Pauli principle",
        "singlet-triplet"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-09",
      "lane": "quantum",
      "sub": "variational",
      "type": "MCQ",
      "stem": "The trial function $\\psi(x)=x(L-x)$, which vanishes at both walls, is used in the variational method for a particle of mass $m$ in a one-dimensional infinite well of width $L$. The variational estimate of the ground-state energy exceeds the exact value by approximately",
      "opts": [
        "$0\\%$ - the trial function is an exact eigenstate",
        "$13\\%$",
        "$1.3\\%$",
        "$5\\%$"
      ],
      "ans": 2,
      "sol": "$\\langle H\\rangle=\\dfrac{\\hbar^{2}}{2m}\\dfrac{\\int_0^{L}|\\psi'|^{2}dx}{\\int_0^{L}|\\psi|^{2}dx}$ with $\\int_0^{L}(L-2x)^{2}dx=\\dfrac{L^{3}}{3}$ and $\\int_0^{L}x^{2}(L-x)^{2}dx=\\dfrac{L^{5}}{30}$, giving $\\langle H\\rangle=\\dfrac{\\hbar^{2}}{2m}\\cdot\\dfrac{10}{L^{2}}=\\dfrac{5\\hbar^{2}}{mL^{2}}$. The exact value is $E_1=\\dfrac{\\pi^{2}\\hbar^{2}}{2mL^{2}}=\\dfrac{4.9348\\,\\hbar^{2}}{mL^{2}}$, so the estimate is high by $\\dfrac{5-4.9348}{4.9348}=1.3\\%$. Note it is high, never low: the variational theorem guarantees an UPPER bound. The parabola is not an eigenstate (its second derivative is constant, not proportional to itself), so A is wrong - yet a crude one-line guess with no free parameter lands within about one percent, which is why the method is so useful.",
      "tags": [
        "variational principle",
        "upper bound",
        "infinite well"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN3-10",
      "lane": "solid",
      "sub": "effective-mass",
      "type": "NAT",
      "stem": "A one-dimensional tight-binding band has dispersion $E(k)=E_0-2t\\cos(ka)$ with hopping integral $t=1.0\\,\\mathrm{eV}$ and lattice constant $a=0.30\\,\\mathrm{nm}$. The effective mass at the BOTTOM of the band, expressed as a multiple of the free-electron mass $m_e$, is",
      "opts": [],
      "ans": "0.40 to 0.45",
      "sol": "$\\dfrac{d^{2}E}{dk^{2}}=2ta^{2}\\cos(ka)$, which at the band minimum $k=0$ equals $2ta^{2}$. Hence $m^{*}=\\dfrac{\\hbar^{2}}{2ta^{2}}=\\dfrac{(1.055\\times10^{-34})^{2}}{2(1.602\\times10^{-19})(3.0\\times10^{-10})^{2}}=3.86\\times10^{-31}\\,\\mathrm{kg}$, i.e. $m^{*}/m_e=0.42$. Traps: dropping the factor $2$ doubles the answer, and evaluating at the zone boundary $k=\\pi/a$ gives $\\cos=-1$ and a NEGATIVE effective mass - correct physics for the band TOP, where the state responds to a force like a positive charge, but not what was asked. Note the inverse relation: a wider band (larger $t$) means a lighter, more mobile carrier.",
      "tags": [
        "tight binding",
        "effective mass",
        "band curvature"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN3-11",
      "lane": "em",
      "sub": "poynting",
      "type": "MCQ",
      "stem": "A cylindrical ohmic resistor of radius $a$, length $L$ and resistance $R$ carries a steady current $I$, with a potential difference $V=IR$ across its ends. Consider the Poynting vector $\\mathbf{S}=\\dfrac{1}{\\mu_0}\\mathbf{E}\\times\\mathbf{B}$ evaluated on the curved surface.",
      "opts": [
        "$\\mathbf{S}$ is directed along the axis, parallel to the current",
        "$\\mathbf{S}$ vanishes, because the fields are static",
        "$\\mathbf{S}$ points radially INWARD, and its total inward flux over the curved surface equals $I^{2}R$",
        "$\\mathbf{S}$ points radially OUTWARD, and its total outward flux over the curved surface equals $I^{2}R$"
      ],
      "ans": 2,
      "sol": "On the surface $\\mathbf{E}=\\dfrac{V}{L}\\hat{z}$ (parallel to the current) and $\\mathbf{B}=\\dfrac{\\mu_0 I}{2\\pi a}\\hat{\\phi}$. Since $\\hat{z}\\times\\hat{\\phi}=-\\hat{r}$, $\\mathbf{S}=-\\dfrac{VI}{2\\pi aL}\\hat{r}$ - radially INWARD. Multiplying by the curved area $2\\pi aL$ gives a total inward flux $VI=I^{2}R$, exactly the Joule dissipation. This is the standard lesson of Poynting's theorem: the energy delivered to a resistor arrives through the surrounding FIELD, entering sideways through the curved surface, not funnelled along the wire by the current. Option B fails because static $\\mathbf{E}$ and $\\mathbf{B}$ still give a non-zero cross product; option D has the sign backwards and would describe a source rather than a load.",
      "tags": [
        "Poynting vector",
        "Joule heating",
        "energy flow"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN3-12",
      "lane": "nuclear",
      "sub": "conservation-laws",
      "type": "MCQ",
      "stem": "Which of the following processes is FORBIDDEN by a conservation law?",
      "opts": [
        "$\\mu^{-}\\to e^{-}+\\bar{\\nu}_e+\\nu_\\mu$",
        "$n\\to p+e^{-}+\\nu_e$",
        "$\\pi^{0}\\to\\gamma+\\gamma$",
        "$p+p\\to p+p+\\pi^{0}$, above threshold"
      ],
      "ans": 1,
      "sol": "Check the two lepton numbers separately. Muon decay: $L_\\mu$ goes $1\\to0+0+1$ and $L_e$ goes $0\\to1+(-1)+0=0$, both conserved, so A is the observed decay mode. In B the emitted neutral lepton must be an ANTIneutrino: $n\\to p+e^{-}+\\bar{\\nu}_e$ gives $L_e=0\\to1-1=0$, whereas the reaction as written has $L_e=0\\to1+1=2$ and violates electron-lepton-number conservation by two units. That single bar is the whole question, and it is a favourite examiner trap because the reaction is otherwise energetically fine. C conserves charge, parity and angular momentum and is the dominant $\\pi^{0}$ decay; D conserves baryon number ($2\\to2$) and charge, and is precisely the pion-production channel of the previous threshold calculation.",
      "tags": [
        "lepton number",
        "beta decay",
        "forbidden reactions"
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
