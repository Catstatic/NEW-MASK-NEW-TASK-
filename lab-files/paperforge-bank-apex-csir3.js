/* APEX CSIR III - pf-apex-csir-3 - CSIR-NET sting (Part C heavy - 12 Q) */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-csir-3"] = {
  "id": "pf-apex-csir-3",
  "label": "APEX CSIR III - CSIR-NET sting (Part C heavy - 12 Q)",
  "series": "APEX-CSIR",
  "stage": "C3",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Third CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with CSIR-style attempt caps. AI-generated practice, not a past paper.",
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
      "id": "AC3-01",
      "n": 1,
      "part": "B",
      "lane": "quantum",
      "sub": "harmonic oscillator superposition and the oscillating dipole",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A one-dimensional harmonic oscillator of mass $m$ and angular frequency $\\omega$ is prepared in the state $|\\psi\\rangle=\\dfrac{1}{\\sqrt{2}}\\left(|0\\rangle+|1\\rangle\\right)$. The AMPLITUDE of the resulting oscillation of $\\langle x\\rangle$ and the expectation value of the energy are, respectively,",
      "figSvg": "",
      "opts": [
        "$\\sqrt{\\dfrac{\\hbar}{m\\omega}}$ and $\\hbar\\omega$",
        "$\\sqrt{\\dfrac{\\hbar}{2m\\omega}}$ and $\\dfrac{3\\hbar\\omega}{2}$",
        "$\\sqrt{\\dfrac{2\\hbar}{m\\omega}}$ and $\\dfrac{\\hbar\\omega}{2}$",
        "$\\sqrt{\\dfrac{\\hbar}{2m\\omega}}$ and $\\hbar\\omega$"
      ],
      "ans": 3,
      "sol": "Write $x=\\sqrt{\\dfrac{\\hbar}{2m\\omega}}\\left(a+a^{\\dagger}\\right)$. The only non-zero matrix element within this two-state space is $\\langle 0|x|1\\rangle=\\sqrt{\\dfrac{\\hbar}{2m\\omega}}$. Attaching the free phases $e^{-iE_nt/\\hbar}$ to each term, the cross terms give $\\langle x\\rangle(t)=\\sqrt{\\dfrac{\\hbar}{2m\\omega}}\\cos\\omega t$, so the amplitude is $\\sqrt{\\hbar/2m\\omega}$ and the oscillation occurs at exactly the classical frequency $\\omega$ - the Bohr frequency $(E_1-E_0)/\\hbar$ happens to coincide with it because the ladder is uniformly spaced. The energy is a weighted average of the two eigenvalues, $\\langle E\\rangle=\\tfrac12\\left(\\tfrac12\\hbar\\omega\\right)+\\tfrac12\\left(\\tfrac32\\hbar\\omega\\right)=\\hbar\\omega$, and it is CONSTANT in time even though $\\langle x\\rangle$ oscillates. Option B is the trap of quoting $E_1$ instead of the average, forgetting that the state is an equal superposition, not the first excited state. Option A drops the factor of two inside the square root. The structural lesson is that a single stationary state has a time-independent $\\langle x\\rangle$; motion requires a superposition of DIFFERENT energies, and here the two must differ by one quantum for the dipole matrix element to survive.",
      "tags": [
        "ladder operators",
        "expectation value",
        "superposition dynamics"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC3-02",
      "n": 2,
      "part": "B",
      "lane": "em",
      "sub": "Poynting flux delivering ohmic loss into a wire",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A long straight wire of radius $1.0\\,\\mathrm{mm}$ carries a steady current of $2.0\\,\\mathrm{A}$ and has resistance $5.0\\,\\Omega$ per metre of length. At the surface of the wire, the magnitude and direction of the Poynting vector, and the power it delivers per metre, are",
      "figSvg": "",
      "opts": [
        "$3.18\\,\\mathrm{kW\\,m^{-2}}$ radially OUTWARD, $20\\,\\mathrm{W}$",
        "$3.18\\,\\mathrm{kW\\,m^{-2}}$ radially INWARD, $20\\,\\mathrm{W}$",
        "$1.59\\,\\mathrm{kW\\,m^{-2}}$ radially INWARD, $10\\,\\mathrm{W}$",
        "$3.18\\,\\mathrm{kW\\,m^{-2}}$ radially INWARD, $40\\,\\mathrm{W}$"
      ],
      "ans": 1,
      "sol": "Inside a current-carrying conductor the electric field is parallel to the axis and equal to the potential gradient: $E=IR'=2.0\\times5.0=10\\,\\mathrm{V\\,m^{-1}}$. At the surface Ampere's law gives $H=\\dfrac{I}{2\\pi a}=\\dfrac{2.0}{2\\pi\\times10^{-3}}=318.3\\,\\mathrm{A\\,m^{-1}}$, encircling the wire. Since $\\mathbf{S}=\\mathbf{E}\\times\\mathbf{H}$ with $\\mathbf{E}$ axial and $\\mathbf{H}$ azimuthal, the cross product points RADIALLY INWARD, and $S=EH=3.18\\times10^{3}\\,\\mathrm{W\\,m^{-2}}$. Integrating over the side surface of a one-metre length, $P=S\\times2\\pi a\\ell=3183\\times2\\pi\\times10^{-3}=20.0\\,\\mathrm{W}$, which is exactly $I^{2}R=4\\times5=20\\,\\mathrm{W}$. The agreement is the whole point of the question. Option A reverses the direction, and that error is conceptually fatal: a resistor DISSIPATES energy, so the field must carry energy in, not out. The result is initially startling - the energy heating the wire does not flow ALONG the conductor with the current, it flows in through the sides from the surrounding field. The wire guides the field; the field carries the power.",
      "tags": [
        "Poynting vector",
        "ohmic dissipation",
        "energy flow"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC3-03",
      "n": 3,
      "part": "B",
      "lane": "statmech",
      "sub": "adiabatic index when the vibrational mode is fully excited",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A gas of diatomic molecules is held at a temperature high enough that translation, rotation AND vibration are all fully excited, but low enough that dissociation and electronic excitation are negligible. Assuming ideal behaviour and classical equipartition, the ratio $\\gamma=C_P/C_V$ is",
      "figSvg": "",
      "opts": [
        "$1.67$",
        "$1.40$",
        "$1.29$",
        "$1.33$"
      ],
      "ans": 2,
      "sol": "Equipartition assigns $\\tfrac12k_BT$ to every quadratic degree of freedom. A diatomic molecule has $3$ translational and $2$ rotational degrees of freedom, each contributing one quadratic term, but the vibrational mode contributes TWO - one for kinetic energy and one for the potential energy of the bond. The total is $3+2+2=7$ quadratic terms, so $C_V=\\tfrac72R$, $C_P=C_V+R=\\tfrac92R$, and $\\gamma=\\dfrac{9/2}{7/2}=\\dfrac{9}{7}=1.286$. Option B is the trap and it is very nearly automatic: $1.40$ is the familiar diatomic value, but it applies only at ordinary temperatures where the vibrational mode is FROZEN OUT and $C_V=\\tfrac52R$. The stem explicitly switches that mode on. Option A is the monatomic value $5/3$. The reason $1.40$ works so well for air at room temperature is that the vibrational quantum of $\\mathrm{N_2}$ corresponds to about $3400\\,\\mathrm{K}$, so at $300\\,\\mathrm{K}$ the mode is inaccessible - a purely quantum effect that classical equipartition cannot explain and that was one of the earliest clues that classical statistical mechanics was incomplete.",
      "tags": [
        "equipartition",
        "vibrational degrees of freedom",
        "specific heat ratio"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC3-04",
      "n": 4,
      "part": "B",
      "lane": "nuclear",
      "sub": "binding energy per nucleon from the semi-empirical mass formula",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Using the semi-empirical mass formula with volume, surface, Coulomb, asymmetry and pairing terms having coefficients $a_V=15.75$, $a_S=17.8$, $a_C=0.711$, $a_A=23.7$ and $a_P=11.18$ (all in MeV), the binding energy per nucleon of $^{56}_{26}\\mathrm{Fe}$ is closest to",
      "figSvg": "",
      "opts": [
        "$8.8\\,\\mathrm{MeV}$",
        "$7.1\\,\\mathrm{MeV}$",
        "$9.9\\,\\mathrm{MeV}$",
        "$6.4\\,\\mathrm{MeV}$"
      ],
      "ans": 0,
      "sol": "Evaluate term by term for $A=56$, $Z=26$, $N=30$. Volume: $15.75\\times56=882.0$. Surface: $-17.8\\times56^{2/3}=-17.8\\times14.65=-260.8$. Coulomb: $-0.711\\times\\dfrac{26\\times25}{56^{1/3}}=-0.711\\times\\dfrac{650}{3.826}=-120.8$. Asymmetry: $-23.7\\times\\dfrac{(56-52)^{2}}{56}=-23.7\\times0.2857=-6.77$. Iron-56 is even-even, so the pairing term is POSITIVE: $+\\dfrac{11.18}{\\sqrt{56}}=+1.49$. Summing, $B=495.1\\,\\mathrm{MeV}$ and $B/A=8.84\\,\\mathrm{MeV}$, in good agreement with the measured $8.79\\,\\mathrm{MeV}$. The two structural traps are the sign of the pairing term - it lowers the binding for odd-odd nuclei and raises it for even-even, and iron-56 is the favourable case - and the Coulomb factor $Z(Z-1)$ rather than $Z^{2}$, since a proton does not repel itself. Note that $^{56}\\mathrm{Fe}$ sits at the top of the binding-energy curve because the surface term is still falling while the Coulomb and asymmetry penalties have not yet taken over; this is why fusion releases energy below iron and fission above it. Different textbooks quote slightly different coefficient sets, which shift $B/A$ by a few hundredths of an MeV but never by a whole MeV.",
      "tags": [
        "semi-empirical mass formula",
        "pairing term",
        "iron peak"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC3-05",
      "n": 5,
      "part": "B",
      "lane": "solid",
      "sub": "highest observable Bragg order",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A crystal with interplanar spacing $d=0.282\\,\\mathrm{nm}$ is illuminated with $\\mathrm{Cu}\\,K_\\alpha$ X-rays of wavelength $\\lambda=0.154\\,\\mathrm{nm}$. The HIGHEST diffraction order that can be observed from these planes is",
      "figSvg": "",
      "opts": [
        "$n=1$",
        "$n=3$",
        "$n=5$",
        "$n=2$"
      ],
      "ans": 1,
      "sol": "Bragg's law is $n\\lambda=2d\\sin\\theta$. Since $\\sin\\theta$ can never exceed unity, the constraint is $n\\le\\dfrac{2d}{\\lambda}=\\dfrac{2\\times0.282}{0.154}=3.66$, so the highest integer order is $n=3$, occurring at $\\sin\\theta=\\dfrac{3\\times0.154}{2\\times0.282}=0.819$, i.e. $\\theta=55.0\\,{}^\\circ$. Checking the lower orders, $n=1$ gives $\\theta=15.8\\,{}^\\circ$ and $n=2$ gives $\\theta=33.1\\,{}^\\circ$, both perfectly accessible; $n=4$ would demand $\\sin\\theta=1.09$, Option D is the trap that follows from dropping the factor of two and using $n\\lambda=d\\sin\\theta$, which yields $n\\le1.83$ and hence $n=1$ - or, in the variant where the two is kept in the limit but not the law, $n=2$. The physical content of the factor of two is the extra path length travelled by a ray reflecting from the NEXT plane down, which is $2d\\sin\\theta$, not $d\\sin\\theta$. A useful corollary: diffraction is only possible at all when $\\lambda\\le2d$, which is precisely why X-rays rather than visible light are used to probe crystal structure.",
      "tags": [
        "Bragg law",
        "diffraction order",
        "X-ray crystallography"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC3-06",
      "n": 6,
      "part": "C",
      "lane": "quantum",
      "sub": "electron spin resonance frequency in a laboratory field",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A free electron ($g=2.00$) is placed in a static magnetic field of $0.100\\,\\mathrm{T}$. The frequency of the electromagnetic radiation that induces transitions between its two spin states is closest to",
      "figSvg": "",
      "opts": [
        "$1.40\\,\\mathrm{GHz}$",
        "$2.80\\,\\mathrm{GHz}$",
        "$5.60\\,\\mathrm{GHz}$",
        "$4.26\\,\\mathrm{MHz}$"
      ],
      "ans": 1,
      "sol": "The two spin states are split by the Zeeman energy $\\Delta E=g\\mu_BB=2.00\\times9.274\\times10^{-24}\\times0.100=1.855\\times10^{-24}\\,\\mathrm{J}$. Resonance occurs when $h\\nu=\\Delta E$, so $\\nu=\\dfrac{1.855\\times10^{-24}}{6.626\\times10^{-34}}=2.80\\times10^{9}\\,\\mathrm{Hz}=2.80\\,\\mathrm{GHz}$. Equivalently $\\nu=\\dfrac{eB}{2\\pi m_e}$ for $g=2$, and the standard ESR constant is $27.99\\,\\mathrm{GHz\\,T^{-1}}$, which reproduces $2.80\\,\\mathrm{GHz}$ at $0.100\\,\\mathrm{T}$ immediately. Option A halves the answer by using $\\mu_BB$ without the factor $g=2$, equivalent to the ORBITAL Larmor frequency $eB/4\\pi m$; the electron's anomalous $g$ of very nearly two is exactly what distinguishes spin from orbital magnetism, and dropping it is the central trap. Option D, $4.26\\,\\mathrm{MHz}$, is the PROTON NMR frequency at the same field - smaller by the mass ratio, roughly $1836$, because the nuclear magneton is that much smaller than the Bohr magneton. The three-orders-of-magnitude gap between ESR and NMR is why the two techniques use microwave and radiofrequency electronics respectively.",
      "tags": [
        "electron spin resonance",
        "Bohr magneton",
        "Zeeman splitting"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-07",
      "n": 7,
      "part": "C",
      "lane": "mathphys",
      "sub": "Sturm-Liouville eigenvalues with one free end",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Consider the eigenvalue problem $-\\dfrac{d^{2}y}{dx^{2}}=\\lambda y$ on $0\\le x\\le L$ with the boundary conditions $y(0)=0$ and $y'(L)=0$. The eigenvalues are",
      "figSvg": "",
      "opts": [
        "$\\lambda_n=\\left(\\dfrac{n\\pi}{L}\\right)^{2},\\quad n=1,2,3,\\dots$",
        "$\\lambda_n=\\left(\\dfrac{2n\\pi}{L}\\right)^{2},\\quad n=1,2,3,\\dots$",
        "$\\lambda_n=\\left(\\dfrac{(2n+1)\\pi}{L}\\right)^{2},\\quad n=0,1,2,\\dots$",
        "$\\lambda_n=\\left(\\dfrac{(2n-1)\\pi}{2L}\\right)^{2},\\quad n=1,2,3,\\dots$"
      ],
      "ans": 3,
      "sol": "For $\\lambda>0$ write $\\lambda=k^{2}$; the general solution is $y=A\\sin kx+B\\cos kx$. The condition $y(0)=0$ kills the cosine, leaving $y=A\\sin kx$. Then $y'(L)=Ak\\cos kL=0$ requires $\\cos kL=0$, i.e. $kL=\\dfrac{\\pi}{2},\\dfrac{3\\pi}{2},\\dfrac{5\\pi}{2},\\dots=\\dfrac{(2n-1)\\pi}{2}$. Hence $\\lambda_n=\\left(\\dfrac{(2n-1)\\pi}{2L}\\right)^{2}$, giving $\\lambda_1=2.47/L^{2}$, $\\lambda_2=22.2/L^{2}$, $\\lambda_3=61.7/L^{2}$. Option A is the trap: those are the eigenvalues for $y(0)=y(L)=0$, both ends CLAMPED, and are quoted reflexively because that is the case every textbook does first. The mixed boundary condition here is the quarter-wave problem - an organ pipe stopped at one end and open at the other, or a rod fixed at one end and free at the other. Its lowest mode fits only a QUARTER wavelength in the interval rather than a half, so its fundamental lies a factor of four lower in $\\lambda$ than the clamped case, and its overtones are the ODD harmonics only. One should also confirm that $\\lambda\\le0$ admits no non-trivial solution, which it does not for this pair of conditions.",
      "tags": [
        "Sturm-Liouville problem",
        "mixed boundary conditions",
        "quarter-wave modes"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-08",
      "n": 8,
      "part": "C",
      "lane": "classical",
      "sub": "bifurcation of a bead on a rotating hoop",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A bead slides without friction on a circular hoop of radius $R=0.20\\,\\mathrm{m}$ that rotates about its vertical diameter with angular velocity $\\omega$. Take $g=9.8\\,\\mathrm{m\\,s^{-2}}$. The critical angular velocity above which the bead's lowest position becomes unstable, and the equilibrium polar angle from the bottom when $\\omega=1.5\\,\\omega_c$, are",
      "figSvg": "",
      "opts": [
        "$7.0\\,\\mathrm{rad\\,s^{-1}}$ and $63.6\\,{}^\\circ$",
        "$7.0\\,\\mathrm{rad\\,s^{-1}}$ and $26.4\\,{}^\\circ$",
        "$1.4\\,\\mathrm{rad\\,s^{-1}}$ and $63.6\\,{}^\\circ$",
        "$49\\,\\mathrm{rad\\,s^{-1}}$ and $48.2\\,{}^\\circ$"
      ],
      "ans": 0,
      "sol": "In the frame rotating with the hoop, the Lagrangian gives the effective potential $V_{\\mathrm{eff}}(\\theta)=-mgR\\cos\\theta-\\tfrac12mR^{2}\\omega^{2}\\sin^{2}\\theta$, where $\\theta$ is measured from the lowest point. Setting $V'_{\\mathrm{eff}}=0$ yields $mR\\sin\\theta\\left(g-R\\omega^{2}\\cos\\theta\\right)=0$. One root is always $\\theta=0$; the second, $\\cos\\theta=\\dfrac{g}{R\\omega^{2}}$, exists only when $R\\omega^{2}\\ge g$. The bifurcation therefore occurs at $\\omega_c=\\sqrt{g/R}=\\sqrt{9.8/0.20}=7.0\\,\\mathrm{rad\\,s^{-1}}$. Above it, $\\theta=0$ turns from a minimum into a maximum and the bead settles at the tilted position. At $\\omega=1.5\\omega_c$, $\\cos\\theta=\\dfrac{g}{R(1.5)^{2}\\omega_c^{2}}=\\dfrac{1}{2.25}=0.444$, so $\\theta=63.6\\,{}^\\circ$. Option B gives the complement of the correct angle, the result of measuring $\\theta$ from the horizontal instead of from the bottom as the stem specifies. Option C quotes $\\sqrt{gR}=1.4$, which is a SPEED in $\\mathrm{m\\,s^{-1}}$, not an angular velocity - a dimensional check disposes of it at once. This is the textbook example of a pitchfork bifurcation in a mechanical system, with $\\omega$ as the control parameter.",
      "tags": [
        "rotating hoop",
        "effective potential",
        "pitchfork bifurcation"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-09",
      "n": 9,
      "part": "C",
      "lane": "thermo",
      "sub": "Joule-Thomson inversion temperature of a van der Waals gas",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "For a van der Waals gas the maximum inversion temperature of the Joule-Thomson coefficient is $T_{\\mathrm{inv}}=\\dfrac{2a}{Rb}$. For nitrogen, $a=0.1408\\,\\mathrm{Pa\\,m^{6}\\,mol^{-2}}$ and $b=3.913\\times10^{-5}\\,\\mathrm{m^{3}\\,mol^{-1}}$. Within this model the maximum inversion temperature is closest to",
      "figSvg": "",
      "opts": [
        "$433\\,\\mathrm{K}$",
        "$128\\,\\mathrm{K}$",
        "$1461\\,\\mathrm{K}$",
        "$866\\,\\mathrm{K}$"
      ],
      "ans": 3,
      "sol": "Direct substitution gives $T_{\\mathrm{inv}}=\\dfrac{2\\times0.1408}{8.314\\times3.913\\times10^{-5}}=\\dfrac{0.2816}{3.253\\times10^{-4}}=866\\,\\mathrm{K}$. Every distractor is a genuine characteristic temperature of the same gas, which is what makes the item difficult. Option A, $433\\,\\mathrm{K}$, is the BOYLE temperature $a/Rb$, at which the second virial coefficient vanishes; note $T_{\\mathrm{inv}}=2T_B$ exactly. Option B, $128\\,\\mathrm{K}$, is the critical temperature $8a/27Rb$, and it agrees impressively with the measured $126.2\\,\\mathrm{K}$ for nitrogen. Option C is $27a/8Rb$, an inverted form of the critical expression. Two honest caveats belong with this answer. First, the van der Waals model OVERESTIMATES the real inversion temperature, which is about $621\\,\\mathrm{K}$ for nitrogen; the model captures the physics - attraction dominates and the gas cools on expansion below $T_{\\mathrm{inv}}$ - but not the number. Second, the sign convention matters: cooling on throttling requires $T<T_{\\mathrm{inv}}$, which is why nitrogen and air liquefy readily by the Linde process at room temperature while hydrogen and helium, whose inversion temperatures are $205\\,\\mathrm{K}$ and $45\\,\\mathrm{K}$, must be pre-cooled first.",
      "tags": [
        "Joule-Thomson effect",
        "inversion temperature",
        "van der Waals equation"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-10",
      "n": 10,
      "part": "C",
      "lane": "optics",
      "sub": "grating width needed to resolve the sodium doublet",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A diffraction grating ruled with $600\\,\\mathrm{lines\\,mm^{-1}}$ is used in SECOND order to just resolve the sodium doublet at $589.0\\,\\mathrm{nm}$ and $589.6\\,\\mathrm{nm}$. The minimum illuminated width of the grating is closest to",
      "figSvg": "",
      "opts": [
        "$1.64\\,\\mathrm{mm}$",
        "$0.41\\,\\mathrm{mm}$",
        "$0.82\\,\\mathrm{mm}$",
        "$2.46\\,\\mathrm{mm}$"
      ],
      "ans": 2,
      "sol": "The chromatic resolving power required is $\\mathcal{R}=\\dfrac{\\lambda}{\\Delta\\lambda}=\\dfrac{589.3}{0.6}=982$. For a grating, $\\mathcal{R}=nN$ where $n$ is the order and $N$ the number of illuminated rulings, so in second order $N=\\dfrac{982}{2}=491$ lines. At $600\\,\\mathrm{lines\\,mm^{-1}}$ the illuminated width is $w=\\dfrac{491}{600}=0.82\\,\\mathrm{mm}$. Option A is the trap of forgetting the order and setting $\\mathcal{R}=N$, which doubles the required width to $1.64\\,\\mathrm{mm}$; working in a higher order buys resolving power for free, which is exactly why spectroscopists use it. Option B halves again. Note carefully what the resolving power does and does not depend on: it is governed by the TOTAL number of illuminated lines and the order, not by the line spacing as such - a coarse grating illuminated over a wide aperture resolves just as well as a fine one over a narrow aperture. The Rayleigh criterion underlying $\\mathcal{R}=nN$ places the principal maximum of one wavelength on the first zero of the other.",
      "tags": [
        "grating resolving power",
        "sodium doublet",
        "Rayleigh criterion"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-11",
      "n": 11,
      "part": "C",
      "lane": "atomic",
      "sub": "component count in the anomalous Zeeman pattern of the D2 line",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "The sodium $D_2$ line arises from the transition $\\,{}^{2}P_{3/2}\\rightarrow\\,{}^{2}S_{1/2}$. In a weak magnetic field, the number of distinct components into which this line splits is",
      "figSvg": "",
      "opts": [
        "$3$",
        "$4$",
        "$6$",
        "$10$"
      ],
      "ans": 2,
      "sol": "In a weak field each level splits into $2J+1$ equally spaced sublevels, so $\\,{}^{2}P_{3/2}$ gives four ($m_J=\\pm3/2,\\pm1/2$) and $\\,{}^{2}S_{1/2}$ gives two ($m_J=\\pm1/2$). The electric dipole selection rule $\\Delta m_J=0,\\pm1$ permits six of the eight conceivable pairings - the transitions from $m_J=+3/2$ to $m_J=-1/2$ and from $m_J=-3/2$ to $m_J=+1/2$ would require $\\Delta m_J=\\pm2$ and are forbidden. Because the Lande factors DIFFER ($g=4/3$ for $\\,{}^{2}P_{3/2}$ and $g=2$ for $\\,{}^{2}S_{1/2}$), the six transition energies are all distinct and the pattern is unequally spaced. Option A is the trap: three components is the NORMAL Zeeman pattern, which appears only for singlet states where $S=0$ and $g=1$ throughout, so that the shifts collapse onto $0,\\pm\\mu_BB$. Sodium has one valence electron, $S=1/2$, so the effect is necessarily anomalous. Option B is the correct count for the $D_1$ line, $\\,{}^{2}P_{1/2}\\rightarrow\\,{}^{2}S_{1/2}$, where both levels are doublets and four transitions survive - a natural confusion between the two members of the sodium doublet. The scale is $\\mu_BB/h=14.0\\,\\mathrm{GHz\\,T^{-1}}$, or $0.467\\,\\mathrm{cm^{-1}\\,T^{-1}}$.",
      "tags": [
        "anomalous Zeeman effect",
        "selection rules",
        "sodium D lines"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC3-12",
      "n": 12,
      "part": "C",
      "lane": "electronics",
      "sub": "operating point of a Zener shunt regulator",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A Zener shunt regulator uses a $10\\,\\mathrm{V}$ Zener diode fed from a $20\\,\\mathrm{V}$ supply through a series resistor of $500\\,\\Omega$. The load draws $15\\,\\mathrm{mA}$. The current through the Zener diode and the power it dissipates are",
      "figSvg": "",
      "opts": [
        "$5.0\\,\\mathrm{mA}$ and $100\\,\\mathrm{mW}$",
        "$20\\,\\mathrm{mA}$ and $200\\,\\mathrm{mW}$",
        "$15\\,\\mathrm{mA}$ and $150\\,\\mathrm{mW}$",
        "$5.0\\,\\mathrm{mA}$ and $50\\,\\mathrm{mW}$"
      ],
      "ans": 3,
      "sol": "While the diode is in breakdown it holds its terminal voltage at $V_Z=10\\,\\mathrm{V}$, so the voltage across the series resistor is fixed at $20-10=10\\,\\mathrm{V}$ and the current through it is $I_S=\\dfrac{10}{500}=20\\,\\mathrm{mA}$. That current divides at the node between the load and the diode: $I_Z=I_S-I_L=20-15=5.0\\,\\mathrm{mA}$. The Zener dissipates $P_Z=V_ZI_Z=10\\times5.0\\times10^{-3}=50\\,\\mathrm{mW}$. Option B is the trap of assigning the whole series current to the diode, i.e. forgetting that the load is drawing most of it; that is the no-load condition, and it is also the WORST CASE for diode dissipation, which is how the diode's power rating must be chosen. Option A uses the supply voltage rather than the Zener voltage in $P=VI$; only the drop across the diode itself heats the diode. The regulator's design limit follows from the same node equation: if the load ever demands more than $20\\,\\mathrm{mA}$, then $I_Z$ would have to go negative, the diode drops out of breakdown, and the output voltage collapses below $10\\,\\mathrm{V}$. Regulation therefore holds only for $0\\le I_L\\le20\\,\\mathrm{mA}$.",
      "tags": [
        "Zener regulator",
        "load line",
        "power dissipation"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    }
  ]
};
