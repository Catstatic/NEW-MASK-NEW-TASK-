/* APEX CSIR II - pf-apex-csir-2 - CSIR-NET sting (Part C heavy - 12 Q) */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-csir-2"] = {
  "id": "pf-apex-csir-2",
  "label": "APEX CSIR II - CSIR-NET sting (Part C heavy - 12 Q)",
  "series": "APEX-CSIR",
  "stage": "C2",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Second CSIR-NATIVE apex bank, weighted towards Part C: five Part B items (+3.5/-0.875) and seven multi-step Part C items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with CSIR-style attempt caps. AI-generated practice, not a past paper.",
  "durationSec": 3600,
  "totalQ": 12,
  "maxScore": 39.0,
  "figCount": 0,
  "partCounts": {
    "B": 5,
    "C": 7
  },
  "limits": {
    "B": {
      "max": 4
    },
    "C": {
      "max": 5
    }
  },
  "typeTally": {
    "MCQ": 12
  },
  "questions": [
    {
      "id": "AC2-01",
      "n": 1,
      "part": "B",
      "lane": "mathphys",
      "sub": "Parseval theorem applied to a sawtooth series",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "The function $f(x)=x$ on $-\\pi<x<\\pi$ has the Fourier sine series $f(x)=\\displaystyle\\sum_{n=1}^{\\infty}\\frac{2(-1)^{n+1}}{n}\\sin nx$. Applying Parseval's theorem to this series gives the value of $\\displaystyle\\sum_{n=1}^{\\infty}\\frac{1}{n^{2}}$ as",
      "figSvg": "",
      "opts": [
        "$\\dfrac{\\pi^{2}}{12}$",
        "$\\dfrac{\\pi^{2}}{8}$",
        "$\\dfrac{\\pi^{2}}{6}$",
        "$\\dfrac{\\pi^{2}}{4}$"
      ],
      "ans": 2,
      "sol": "Parseval's theorem for a series with only sine coefficients $b_n$ reads $\\dfrac{1}{\\pi}\\displaystyle\\int_{-\\pi}^{\\pi}\\left[f(x)\\right]^{2}dx=\\sum_{n=1}^{\\infty}b_n^{2}$. The left-hand side is $\\dfrac{1}{\\pi}\\int_{-\\pi}^{\\pi}x^{2}dx=\\dfrac{1}{\\pi}\\cdot\\dfrac{2\\pi^{3}}{3}=\\dfrac{2\\pi^{2}}{3}$. On the right, $b_n=\\dfrac{2(-1)^{n+1}}{n}$ so $b_n^{2}=\\dfrac{4}{n^{2}}$ and the sum is $4\\sum 1/n^{2}$. Equating, $4\\sum\\dfrac{1}{n^{2}}=\\dfrac{2\\pi^{2}}{3}$, hence $\\sum\\dfrac{1}{n^{2}}=\\dfrac{\\pi^{2}}{6}$ - the Basel value, $1.6449$. The distractors are the three neighbouring series that candidates habitually confuse with this one. Option B, $\\pi^{2}/8$, is $\\sum 1/n^{2}$ over ODD $n$ only, obtained from the square wave rather than the sawtooth. Option A, $\\pi^{2}/12$, is the ALTERNATING sum $\\sum(-1)^{n+1}/n^{2}$, which is exactly half the Basel value. A quick numerical guard settles it: the first three terms already give $1+0.25+0.111=1.361$, and the tail is positive, so any answer below $1.4$ is impossible on inspection.",
      "tags": [
        "Parseval theorem",
        "Fourier series",
        "Basel problem"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC2-02",
      "n": 2,
      "part": "B",
      "lane": "electronics",
      "sub": "hysteresis width of a non-inverting Schmitt trigger",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "In a NON-INVERTING Schmitt trigger the op-amp output swings between $\\pm12\\,\\mathrm{V}$. The input signal is applied through $R_1=10\\,\\mathrm{k\\Omega}$ to the non-inverting terminal, feedback is taken through $R_2=100\\,\\mathrm{k\\Omega}$, and the inverting terminal is grounded. The width of the hysteresis window is",
      "figSvg": "",
      "opts": [
        "$2.40\\,\\mathrm{V}$",
        "$1.20\\,\\mathrm{V}$",
        "$2.18\\,\\mathrm{V}$",
        "$1.09\\,\\mathrm{V}$"
      ],
      "ans": 0,
      "sol": "For the non-inverting configuration the switching condition is that the voltage at the non-inverting node reaches zero, the level held at the inverting input. Superposition at that node gives $\\dfrac{V_{\\mathrm{in}}}{R_1}+\\dfrac{V_{\\mathrm{sat}}}{R_2}=0$, so the trip points are $V_{\\mathrm{TH}}=\\pm V_{\\mathrm{sat}}\\dfrac{R_1}{R_2}=\\pm12\\times0.1=\\pm1.20\\,\\mathrm{V}$ and the hysteresis WIDTH - the separation between the upper and lower thresholds - is $2V_{\\mathrm{sat}}R_1/R_2=2.40\\,\\mathrm{V}$. Two traps operate together. Option B quotes a single threshold rather than the width; the stem asks for the window, which spans both. Options C and D apply the INVERTING Schmitt formula $\\pm V_{\\mathrm{sat}}R_1/(R_1+R_2)=\\pm1.09\\,\\mathrm{V}$, a genuine result but for the other topology. The two circuits differ structurally: the inverting trigger feeds back to a voltage DIVIDER and so uses $R_1/(R_1+R_2)$, whereas the non-inverting trigger drives current into a summing node and uses the bare ratio $R_1/R_2$, which can exceed unity.",
      "tags": [
        "Schmitt trigger",
        "hysteresis",
        "positive feedback"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC2-03",
      "n": 3,
      "part": "B",
      "lane": "classical",
      "sub": "normal-mode frequency ratio of two coupled masses",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Two identical masses $m=0.10\\,\\mathrm{kg}$ slide on a frictionless rail. Each is tied to a fixed wall by a spring of stiffness $k=10\\,\\mathrm{N\\,m^{-1}}$, and the two masses are joined to each other by a third spring of stiffness $k_c=15\\,\\mathrm{N\\,m^{-1}}$. The ratio of the higher normal-mode frequency to the lower one is",
      "figSvg": "",
      "opts": [
        "$1.58$",
        "$1.22$",
        "$2.50$",
        "$2.00$"
      ],
      "ans": 3,
      "sol": "The equations of motion are $m\\ddot{x}_1=-kx_1-k_c(x_1-x_2)$ and $m\\ddot{x}_2=-kx_2-k_c(x_2-x_1)$. Adding and subtracting them decouples the system into the normal coordinates $q_\\pm=x_1\\pm x_2$. The SYMMETRIC mode $q_+$ (both masses moving together) leaves the coupling spring at its natural length, so it never stretches and cannot contribute: $\\omega_-=\\sqrt{k/m}=\\sqrt{100}=10\\,\\mathrm{rad\\,s^{-1}}$. The ANTISYMMETRIC mode $q_-$ (masses moving oppositely) stretches the coupling spring by TWICE the displacement of either mass, which is where the factor of two enters: $\\omega_+=\\sqrt{(k+2k_c)/m}=\\sqrt{400}=20\\,\\mathrm{rad\\,s^{-1}}$. The ratio is therefore exactly $2.00$. Option A is the dominant trap, $\\sqrt{(k+k_c)/k}=1.58$, produced by forgetting that factor of two - the single most common error in coupled-oscillator problems. Note that the symmetric frequency is completely independent of $k_c$, which is a useful check: however stiff the coupling, the in-phase mode is unaffected.",
      "tags": [
        "normal modes",
        "coupled oscillators",
        "symmetric and antisymmetric"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC2-04",
      "n": 4,
      "part": "B",
      "lane": "thermo",
      "sub": "maximum work from two finite bodies at different temperatures",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Two identical bodies, each of constant heat capacity $C$, are initially at $400\\,\\mathrm{K}$ and $300\\,\\mathrm{K}$. A reversible heat engine operates between them until they reach a common final temperature. That final temperature is",
      "figSvg": "",
      "opts": [
        "$350.0\\,\\mathrm{K}$",
        "$346.4\\,\\mathrm{K}$",
        "$333.3\\,\\mathrm{K}$",
        "$300.0\\,\\mathrm{K}$"
      ],
      "ans": 1,
      "sol": "A reversible process generates no entropy, and the engine itself returns to its initial state each cycle, so the total entropy change of the two bodies must vanish: $\\Delta S=C\\ln\\dfrac{T_f}{T_1}+C\\ln\\dfrac{T_f}{T_2}=C\\ln\\dfrac{T_f^{2}}{T_1T_2}=0$. Hence $T_f=\\sqrt{T_1T_2}$, the GEOMETRIC mean, $=\\sqrt{400\\times300}=346.4\\,\\mathrm{K}$. The work extracted is $W=C(T_1+T_2-2T_f)=7.18\\,C$. Option A is the trap and it is a good one: the ARITHMETIC mean $350\\,\\mathrm{K}$ is what the bodies reach if they are simply placed in thermal contact, which conserves energy but creates entropy and yields no work at all. The reversible engine extracts work, so LESS heat reaches the cold body and the common temperature ends up below the arithmetic mean - the geometric mean is always the smaller of the two, which is the sanity check to carry. Option D would require the hot body to give up all its excess with no rise in the cold body, violating energy conservation outright.",
      "tags": [
        "reversible engine",
        "geometric mean temperature",
        "entropy balance"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC2-05",
      "n": 5,
      "part": "B",
      "lane": "optics",
      "sub": "finesse of a Fabry-Perot etalon",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A Fabry-Perot etalon is formed by two identical lossless mirrors, each of intensity reflectance $R=0.90$. Its finesse is closest to",
      "figSvg": "",
      "opts": [
        "$29.8$",
        "$10.0$",
        "$28.3$",
        "$59.6$"
      ],
      "ans": 0,
      "sol": "The reflectivity finesse is $\\mathcal{F}=\\dfrac{\\pi\\sqrt{R}}{1-R}$. With $R=0.90$, $\\sqrt{R}=0.9487$ and $1-R=0.10$, giving $\\mathcal{F}=\\pi\\times9.487=29.8$. Equivalently, in terms of the coefficient of finesse $F=\\dfrac{4R}{(1-R)^{2}}=360$, one has $\\mathcal{F}=\\dfrac{\\pi\\sqrt{F}}{2}=29.8$ - the same number by a different route, which is a good way to confirm the formula under exam pressure. Option C, $28.3$, drops the square root and uses $\\pi R/(1-R)$; it is deliberately close to the true value, so a candidate who misremembers the formula cannot detect the error by magnitude alone. Option D doubles the result. Option B is $1/(1-R)=10$, a plausible-looking but dimensionally naive guess that omits $\\pi$ altogether. The finesse is the ratio of the free spectral range to the fringe width, so $\\mathcal{F}\\approx30$ means roughly thirty resolvable fringes per order - note that it depends ONLY on the mirror reflectance, never on the plate separation, whereas the resolving power depends on both.",
      "tags": [
        "Fabry-Perot",
        "finesse",
        "multiple-beam interference"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC2-06",
      "n": 6,
      "part": "C",
      "lane": "quantum",
      "sub": "linear Stark splitting of the hydrogen n=2 manifold",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A hydrogen atom in the $n=2$ level is placed in a uniform electric field $\\mathbf{E}=E\\hat{z}$. Neglecting spin and fine structure, the four-fold degenerate manifold splits. Using $\\langle 2s|z|2p_0\\rangle=-3a_0$, the number of DISTINCT energy levels and the total spread between the outermost of them are",
      "figSvg": "",
      "opts": [
        "$4$ levels, spread $6eEa_0$",
        "$2$ levels, spread $3eEa_0$",
        "$3$ levels, spread $3eEa_0$",
        "$3$ levels, spread $6eEa_0$"
      ],
      "ans": 3,
      "sol": "The perturbation is $H'=eEz$. Because $z$ is odd under parity, it has zero matrix element between states of the SAME parity, and because $z$ carries $m=0$ it cannot change the magnetic quantum number. Within the $n=2$ manifold $\\{2s,\\,2p_0,\\,2p_{+1},\\,2p_{-1}\\}$ the only surviving element is therefore $\\langle 2s|H'|2p_0\\rangle=-3eEa_0$. In the $\\{2s,2p_0\\}$ subspace the matrix is off-diagonal with eigenvalues $\\pm3eEa_0$, while $2p_{\\pm1}$ are untouched and stay at the unperturbed energy. The manifold thus splits into THREE distinct levels - $+3eEa_0$, $0$ (still two-fold degenerate), and $-3eEa_0$ - with a total spread of $6eEa_0$. Option A is the trap of assuming a degenerate level always splits completely; here the $m=\\pm1$ pair remains degenerate because the field defines an axis but no sense of rotation about it. Option C halves the spread by counting only one side of the doublet. The deeper point is that a LINEAR Stark effect requires degenerate states of opposite parity, which is peculiar to hydrogen's accidental $\\ell$-degeneracy; the ground state $n=1$ has no partner and shows only a quadratic shift.",
      "tags": [
        "Stark effect",
        "degenerate perturbation theory",
        "parity selection rule"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-07",
      "n": 7,
      "part": "C",
      "lane": "statmech",
      "sub": "condensation temperature of a dilute Bose gas",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A gas of $^{87}\\mathrm{Rb}$ atoms (mass $1.44\\times10^{-25}\\,\\mathrm{kg}$) has number density $n=1.0\\times10^{20}\\,\\mathrm{m^{-3}}$. Using $T_c=\\dfrac{2\\pi\\hbar^{2}}{mk_B}\\left(\\dfrac{n}{2.612}\\right)^{2/3}$, the Bose-Einstein condensation temperature is closest to",
      "figSvg": "",
      "opts": [
        "$755\\,\\mathrm{nK}$",
        "$398\\,\\mathrm{nK}$",
        "$210\\,\\mathrm{nK}$",
        "$152\\,\\mathrm{nK}$"
      ],
      "ans": 1,
      "sol": "Evaluate in stages. The prefactor is $\\dfrac{2\\pi\\hbar^{2}}{mk_B}=\\dfrac{2\\pi(1.0546\\times10^{-34})^{2}}{(1.44\\times10^{-25})(1.3807\\times10^{-23})}=3.516\\times10^{-20}$ in SI units. The bracket is $\\left(\\dfrac{1.0\\times10^{20}}{2.612}\\right)^{2/3}=\\left(3.829\\times10^{19}\\right)^{2/3}=1.132\\times10^{13}\\,\\mathrm{m^{-2}}$. Their product is $3.98\\times10^{-7}\\,\\mathrm{K}=398\\,\\mathrm{nK}$, squarely in the range where the 1995 experiments actually found condensation. Option A is the trap of omitting the factor $\\zeta(3/2)=2.612$, which raises the answer by $2.612^{2/3}=1.897$ to $755\\,\\mathrm{nK}$; that factor is not cosmetic, it is the value of the Bose integral at fugacity one and is what makes the transition occur at a finite temperature at all. The characteristic scale is easier to remember through the thermal wavelength: condensation sets in when $n\\lambda_{\\mathrm{th}}^{3}=2.612$, i.e. when the de Broglie wavelength becomes comparable to the interparticle spacing. Note $T_c\\propto n^{2/3}/m$, so heavier atoms and dilute samples both push the transition lower.",
      "tags": [
        "Bose-Einstein condensation",
        "critical temperature",
        "zeta function"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-08",
      "n": 8,
      "part": "C",
      "lane": "solid",
      "sub": "Fermi velocity of the copper conduction electron gas",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Copper has one conduction electron per atom and a conduction electron density $n=8.5\\times10^{28}\\,\\mathrm{m^{-3}}$. Treating the electrons as a free Fermi gas, the Fermi energy and the Fermi velocity are closest to",
      "figSvg": "",
      "opts": [
        "$7.05\\,\\mathrm{eV}$ and $1.18\\times10^{6}\\,\\mathrm{m\\,s^{-1}}$",
        "$11.7\\,\\mathrm{eV}$ and $1.57\\times10^{6}\\,\\mathrm{m\\,s^{-1}}$",
        "$7.05\\,\\mathrm{eV}$ and $1.57\\times10^{6}\\,\\mathrm{m\\,s^{-1}}$",
        "$3.52\\,\\mathrm{eV}$ and $1.11\\times10^{6}\\,\\mathrm{m\\,s^{-1}}$"
      ],
      "ans": 2,
      "sol": "The Fermi wavevector follows from filling states up to $k_F$: $n=\\dfrac{k_F^{3}}{3\\pi^{2}}$, so $k_F=\\left(3\\pi^{2}n\\right)^{1/3}=\\left(3\\pi^{2}\\times8.5\\times10^{28}\\right)^{1/3}=1.36\\times10^{10}\\,\\mathrm{m^{-1}}$. Then $E_F=\\dfrac{\\hbar^{2}k_F^{2}}{2m}=\\dfrac{(1.0546\\times10^{-34})^{2}(1.36\\times10^{10})^{2}}{2\\times9.109\\times10^{-31}}=1.13\\times10^{-18}\\,\\mathrm{J}=7.05\\,\\mathrm{eV}$, matching the tabulated value of $7.0\\,\\mathrm{eV}$ for copper. The velocity is $v_F=\\hbar k_F/m=1.57\\times10^{6}\\,\\mathrm{m\\,s^{-1}}$, also the standard tabulated figure. Option A pairs the correct energy with a velocity computed as $\\sqrt{E_F/2m}$ rather than $\\sqrt{2E_F/m}$, a factor-of-two slip inside the square root. Option B uses $n^{1/3}$ without the $3\\pi^{2}$. The striking physical content is the SIZE of $v_F$: about half a percent of the speed of light, and present even at absolute zero, in flat contradiction to the classical expectation that electrons freeze out. The corresponding Fermi temperature $T_F=E_F/k_B=8.2\\times10^{4}\\,\\mathrm{K}$ is why the electron gas is strongly degenerate at every ordinary temperature.",
      "tags": [
        "Fermi gas",
        "Fermi velocity",
        "degenerate electrons"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-09",
      "n": 9,
      "part": "C",
      "lane": "nuclear",
      "sub": "recoil sharing of the Q value in alpha decay",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "The nuclide $^{226}\\mathrm{Ra}$ decays by $\\alpha$-emission with a $Q$ value of $4.87\\,\\mathrm{MeV}$ to a daughter of mass number $222$. Treating the decay non-relativistically with the parent at rest, the kinetic energy carried by the $\\alpha$ particle is closest to",
      "figSvg": "",
      "opts": [
        "$4.78\\,\\mathrm{MeV}$",
        "$4.87\\,\\mathrm{MeV}$",
        "$2.44\\,\\mathrm{MeV}$",
        "$0.086\\,\\mathrm{MeV}$"
      ],
      "ans": 0,
      "sol": "Momentum conservation with the parent at rest gives $p_\\alpha=p_D$ in magnitude. Since $T=p^{2}/2M$, the kinetic energies are inversely proportional to the masses: $\\dfrac{T_\\alpha}{T_D}=\\dfrac{M_D}{m_\\alpha}=\\dfrac{222}{4}$. With $T_\\alpha+T_D=Q$ this yields $T_\\alpha=Q\\dfrac{M_D}{M_D+m_\\alpha}=Q\\dfrac{A-4}{A}=4.87\\times\\dfrac{222}{226}=4.78\\,\\mathrm{MeV}$, the daughter retaining the remaining $0.086\\,\\mathrm{MeV}$. Option B is the trap of equating the $\\alpha$ energy with the full $Q$ value; the discrepancy is only $1.8\\%$ here, but it is precisely the size of the correction that matters when $\\alpha$ energies are used to identify nuclides, since measured spectra are quoted to keV precision. Option C splits the energy equally, which would require equal masses. Option D is the recoil energy itself, the answer to the complementary question. Note the general lesson: the LIGHTER fragment always takes the larger share of the kinetic energy, and the fraction going to the heavy recoil is roughly $4/A$ - small, but never zero, and it is what makes $\\alpha$ decay damage crystal lattices.",
      "tags": [
        "alpha decay",
        "recoil energy",
        "Q value sharing"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-10",
      "n": 10,
      "part": "C",
      "lane": "atomic",
      "sub": "Hund ground term and Lande factor of a d-cubed ion",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "For a free ion with the configuration $3d^{3}$, Hund's rules give a ground term whose Lande $g$-factor is",
      "figSvg": "",
      "opts": [
        "$2$",
        "$\\dfrac{4}{3}$",
        "$\\dfrac{6}{5}$",
        "$\\dfrac{2}{5}$"
      ],
      "ans": 3,
      "sol": "Apply Hund's rules in order. Maximum multiplicity puts all three $d$ electrons parallel, $S=3/2$, so the multiplicity is $2S+1=4$. Maximum $L$ consistent with that requires distinct $m_\\ell$ values $2,1,0$, giving $L=3$, an $F$ term. The shell holds ten electrons and only three are present, so it is LESS than half filled and the lowest level is $J=|L-S|=3-3/2=3/2$. The ground term is $^{4}F_{3/2}$. The Lande factor is $g=1+\\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}=1+\\dfrac{\\tfrac{15}{4}+\\tfrac{15}{4}-12}{2\\times\\tfrac{15}{4}}=1+\\dfrac{-4.5}{7.5}=\\dfrac{2}{5}$. Option B is the trap of using $J=L+S=9/2$, the rule for a MORE than half-filled shell, which gives $g=4/3$; the fill fraction is the step candidates skip. Option A is the spin-only value, correct only when $L=0$. The unusually small $g=0.4$ is a real and characteristic feature of light transition-metal ions, arising because the orbital and spin contributions oppose each other when $J=|L-S|$ - and note that $g$ can even vanish, as it does for $^{5}D_0$ and $^{4}D_{1/2}$.",
      "tags": [
        "Hund rules",
        "Lande g-factor",
        "term symbol"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-11",
      "n": 11,
      "part": "C",
      "lane": "em",
      "sub": "force between a point charge and a grounded conducting sphere",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A point charge $q=1.0\\,\\mathrm{nC}$ sits a distance $d=0.20\\,\\mathrm{m}$ from the centre of a GROUNDED conducting sphere of radius $R=0.10\\,\\mathrm{m}$. The magnitude of the force on the charge is closest to",
      "figSvg": "",
      "opts": [
        "$1.12\\times10^{-7}\\,\\mathrm{N}$",
        "$2.00\\times10^{-7}\\,\\mathrm{N}$",
        "$2.25\\times10^{-7}\\,\\mathrm{N}$",
        "$4.49\\times10^{-7}\\,\\mathrm{N}$"
      ],
      "ans": 1,
      "sol": "The method of images replaces the grounded sphere by a single image charge $q'=-q\\dfrac{R}{d}=-1.0\\times\\dfrac{0.10}{0.20}=-0.50\\,\\mathrm{nC}$ placed at distance $b=\\dfrac{R^{2}}{d}=\\dfrac{0.01}{0.20}=0.050\\,\\mathrm{m}$ from the centre, on the line joining the centre to $q$. The separation between the real charge and its image is therefore NOT $d$ but $d-b=0.20-0.05=0.15\\,\\mathrm{m}$. The force is $F=\\dfrac{1}{4\\pi\\epsilon_0}\\dfrac{|qq'|}{(d-b)^{2}}=\\dfrac{8.988\\times10^{9}\\times1.0\\times10^{-9}\\times0.50\\times10^{-9}}{(0.15)^{2}}=2.00\\times10^{-7}\\,\\mathrm{N}$, directed TOWARDS the sphere. Attraction is guaranteed: the induced surface charge is always of opposite sign to $q$. Option A is the trap of using the full distance $d$ in the denominator instead of $d-b$ - the image sits inside the sphere, closer to the charge than the centre is, so the true separation is smaller and the force correspondingly larger. Option C treats the image as $-q$ at the centre, which is the answer for an ISOLATED sphere carrying charge $-q$, a different boundary condition. Both the reduced magnitude $R/d$ and the offset position $R^{2}/d$ are needed; keeping one and dropping the other is the characteristic half-remembered error here.",
      "tags": [
        "method of images",
        "grounded sphere",
        "induced charge"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC2-12",
      "n": 12,
      "part": "C",
      "lane": "relativity",
      "sub": "laboratory threshold for antiproton production",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Antiprotons are produced in the reaction $p+p\\rightarrow p+p+p+\\bar{p}$, where a beam proton strikes a proton at rest. Taking $m_pc^{2}=938\\,\\mathrm{MeV}$, the minimum KINETIC energy of the beam proton is closest to",
      "figSvg": "",
      "opts": [
        "$1.88\\,\\mathrm{GeV}$",
        "$3.75\\,\\mathrm{GeV}$",
        "$5.63\\,\\mathrm{GeV}$",
        "$7.51\\,\\mathrm{GeV}$"
      ],
      "ans": 2,
      "sol": "Work with the invariant $s=(E_{\\mathrm{tot}})^{2}-(p_{\\mathrm{tot}}c)^{2}$, which has the same value in every frame. At threshold all four final particles are at rest in the centre-of-momentum frame, so $s_{\\mathrm{final}}=\\left(4m_pc^{2}\\right)^{2}$. In the laboratory, with beam energy $E$ and a stationary target, $s=\\left(E+m_pc^{2}\\right)^{2}-\\left(pc\\right)^{2}=2m_p^{2}c^{4}+2m_pc^{2}E$. Equating, $2m_pc^{2}E=16m_p^{2}c^{4}-2m_p^{2}c^{4}=14m_p^{2}c^{4}$, so $E=7m_pc^{2}$ and the KINETIC energy is $T=E-m_pc^{2}=6m_pc^{2}=6\\times938=5628\\,\\mathrm{MeV}\\approx5.63\\,\\mathrm{GeV}$. Option A is the naive answer $2m_pc^{2}$ - the rest energy of the new pair - which ignores that the products must carry momentum forward and so cannot be created at rest in the laboratory. Option B, $4m_pc^{2}$, is the increase in total rest mass and is likewise a centre-of-mass answer misapplied to a fixed target. The factor of three penalty is why the Bevatron was designed for $6.2\\,\\mathrm{GeV}$, and it is the standard argument for building COLLIDERS: with two opposing beams the threshold would be only $2m_pc^{2}$ of kinetic energy in total.",
      "tags": [
        "threshold energy",
        "invariant mass",
        "fixed target"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    }
  ]
};
