/* APEX CSIR V - pf-apex-csir-5 - CSIR-NET sting (Part C heavy - 12 Q) */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-csir-5"] = {
  "id": "pf-apex-csir-5",
  "label": "APEX CSIR V - CSIR-NET sting (Part C heavy - 12 Q)",
  "series": "APEX-CSIR",
  "stage": "C5",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Fifth CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with CSIR-style attempt caps. AI-generated practice, not a past paper.",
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
      "id": "AC5-01",
      "n": 1,
      "part": "B",
      "lane": "quantum",
      "sub": "raising operator acting on an angular momentum state",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "For an angular momentum eigenstate $|l,m\\rangle$ with $l=2$ and $m=1$, the action of the raising operator $L_{+}=L_x+iL_y$ gives",
      "figSvg": "",
      "opts": [
        "$\\sqrt{6}\\,\\hbar\\,|2,2\\rangle$",
        "$\\sqrt{2}\\,\\hbar\\,|2,2\\rangle$",
        "$2\\hbar\\,|2,2\\rangle$",
        "$\\sqrt{6}\\,\\hbar\\,|2,1\\rangle$"
      ],
      "ans": 2,
      "sol": "The ladder relation is $L_{\\pm}|l,m\\rangle=\\hbar\\sqrt{l(l+1)-m(m\\pm1)}\\;|l,m\\pm1\\rangle$. For the raising operator with $l=2$, $m=1$: $l(l+1)=6$ and $m(m+1)=1\\times2=2$, so the coefficient is $\\hbar\\sqrt{6-2}=\\hbar\\sqrt{4}=2\\hbar$, and the state is promoted to $|2,2\\rangle$. Option A is the trap of using $m(m-1)=0$, which belongs to the LOWERING operator and would give $\\sqrt{6}\\,\\hbar$; the sign inside the radical flips with the direction of the ladder, and mixing the two is the standard error. Option D keeps the state unchanged, forgetting that $L_{+}$ is not diagonal. A reliable check is the ceiling condition: applying $L_{+}$ once more to $|2,2\\rangle$ must give exactly zero, since $l(l+1)-m(m+1)=6-6=0$ - the ladder terminates at $m=l$, which is what makes the spectrum finite. Note also that $L_{+}$ is NOT Hermitian and is not an observable; it is a bookkeeping device whose adjoint is $L_{-}$, and only the combinations $L_x$ and $L_y$ correspond to measurable quantities.",
      "tags": [
        "ladder operators",
        "angular momentum",
        "raising and lowering"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC5-02",
      "n": 2,
      "part": "B",
      "lane": "statmech",
      "sub": "characteristic speeds of the Maxwell distribution",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "For a gas obeying the Maxwell-Boltzmann speed distribution, the most probable speed $v_{\\mathrm{mp}}$, the mean speed $\\bar{v}$ and the root-mean-square speed $v_{\\mathrm{rms}}$ satisfy",
      "figSvg": "",
      "opts": [
        "$v_{\\mathrm{mp}}<\\bar{v}<v_{\\mathrm{rms}}$ in the ratio $1:1.128:1.225$",
        "$v_{\\mathrm{mp}}<\\bar{v}<v_{\\mathrm{rms}}$ in the ratio $1:1.225:1.128$",
        "$v_{\\mathrm{rms}}<\\bar{v}<v_{\\mathrm{mp}}$ in the ratio $1:1.128:1.225$",
        "all three are equal"
      ],
      "ans": 0,
      "sol": "The three speeds follow from the distribution $f(v)\\propto v^{2}e^{-mv^{2}/2k_BT}$: maximising $f$ gives $v_{\\mathrm{mp}}=\\sqrt{2k_BT/m}$, the first moment gives $\\bar{v}=\\sqrt{8k_BT/\\pi m}$, and the second moment gives $v_{\\mathrm{rms}}=\\sqrt{3k_BT/m}$. Dividing through by $v_{\\mathrm{mp}}$, the ratios are $1:\\sqrt{4/\\pi}:\\sqrt{3/2}=1:1.128:1.225$. The ordering $v_{\\mathrm{mp}}<\\bar{v}<v_{\\mathrm{rms}}$ is not accidental and does not need to be memorised: the distribution has a long high-speed tail, so the mean is pulled ABOVE the peak, and the root-mean-square weights large speeds more heavily still, pushing it higher again. Option B transposes the two numerical factors while keeping the correct ordering, which is the subtle trap. Option C reverses the ordering entirely, and can be rejected on the qualitative tail argument alone. For nitrogen at $300\\,\\mathrm{K}$ these evaluate to $422$, $476$ and $517\\,\\mathrm{m\\,s^{-1}}$ respectively - all comparable to the speed of sound in air, which is no coincidence, since sound propagates by molecular collisions.",
      "tags": [
        "Maxwell distribution",
        "characteristic speeds",
        "moments"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC5-03",
      "n": 3,
      "part": "B",
      "lane": "em",
      "sub": "work done removing a charge from a grounded plane",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A point charge $q=1.0\\,\\mathrm{nC}$ is held at a distance $d=0.10\\,\\mathrm{m}$ above an infinite grounded conducting plane. The work that must be done to remove the charge to infinity is",
      "figSvg": "",
      "opts": [
        "$4.49\\times10^{-8}\\,\\mathrm{J}$",
        "$2.25\\times10^{-7}\\,\\mathrm{J}$",
        "$8.99\\times10^{-8}\\,\\mathrm{J}$",
        "$2.25\\times10^{-8}\\,\\mathrm{J}$"
      ],
      "ans": 3,
      "sol": "The plane is replaced by an image charge $-q$ at depth $d$ below the surface, so the attractive force at separation $2d$ is $F=\\dfrac{1}{4\\pi\\epsilon_0}\\dfrac{q^{2}}{(2d)^{2}}$. The work done against it in withdrawing the charge is $W=\\displaystyle\\int_{d}^{\\infty}\\frac{q^{2}}{4\\pi\\epsilon_0(2z)^{2}}dz=\\frac{q^{2}}{16\\pi\\epsilon_0 d}=\\frac{1}{4\\pi\\epsilon_0}\\frac{q^{2}}{4d}$. Numerically, $\\dfrac{8.988\\times10^{9}\\times10^{-18}}{0.4}=2.25\\times10^{-8}\\,\\mathrm{J}$. Option A is the trap and it is the classic one: it quotes the interaction energy of a genuine charge PAIR, $-q^{2}/4\\pi\\epsilon_0(2d)$, which is twice too large in magnitude. The factor of two arises because the image is not a real charge - it moves as the charge moves, and only half the naive pair energy is recovered as work. Equivalently, the energy is stored in the field of the half-space above the conductor only. Option B is the FORCE at the initial position in newtons, not an energy, and a units check disposes of it immediately.",
      "tags": [
        "method of images",
        "grounded plane",
        "work and energy"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC5-04",
      "n": 4,
      "part": "B",
      "lane": "nuclear",
      "sub": "Q value of free neutron beta decay",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Using $m_nc^{2}=939.565\\,\\mathrm{MeV}$, $m_pc^{2}=938.272\\,\\mathrm{MeV}$ and $m_ec^{2}=0.511\\,\\mathrm{MeV}$, the maximum kinetic energy of the electron emitted in free neutron decay $n\\rightarrow p+e^{-}+\\bar{\\nu}_e$ is closest to",
      "figSvg": "",
      "opts": [
        "$1.293\\,\\mathrm{MeV}$",
        "$0.782\\,\\mathrm{MeV}$",
        "$0.391\\,\\mathrm{MeV}$",
        "$1.804\\,\\mathrm{MeV}$"
      ],
      "ans": 1,
      "sol": "The $Q$ value is the total rest-mass energy released: $Q=m_nc^{2}-m_pc^{2}-m_ec^{2}=939.565-938.272-0.511=0.782\\,\\mathrm{MeV}$, taking the antineutrino as massless. The electron's kinetic energy spectrum is continuous from zero up to an ENDPOINT equal to $Q$, reached when the antineutrino carries away essentially nothing; the proton recoil is negligible because it is some two thousand times heavier than the electron. Option A is the trap of stopping at the neutron-proton mass difference, $1.293\\,\\mathrm{MeV}$, and forgetting that an electron must also be CREATED, which costs a further $0.511\\,\\mathrm{MeV}$ of rest energy. Option C halves the result, as though the two light particles shared the energy equally - they do not, and the whole point of the continuous spectrum is that the sharing varies event by event. The narrowness of the margin matters physically: because $Q$ is only $0.78\\,\\mathrm{MeV}$, the free neutron lives about $880\\,\\mathrm{s}$, whereas a neutron BOUND in a stable nucleus cannot decay at all, since the final nuclear state would lie higher in energy.",
      "tags": [
        "beta decay",
        "Q value",
        "endpoint energy"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC5-05",
      "n": 5,
      "part": "B",
      "lane": "optics",
      "sub": "Brewster angle and the polarised reflection",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Light travelling in air is incident on a glass surface of refractive index $1.50$. At the Brewster angle, the angle of incidence and the angle between the reflected and refracted rays are",
      "figSvg": "",
      "opts": [
        "$41.8\\,{}^\\circ$ and $90\\,{}^\\circ$",
        "$56.3\\,{}^\\circ$ and $33.7\\,{}^\\circ$",
        "$56.3\\,{}^\\circ$ and $90\\,{}^\\circ$",
        "$33.7\\,{}^\\circ$ and $90\\,{}^\\circ$"
      ],
      "ans": 2,
      "sol": "The Brewster condition is $\\tan\\theta_B=\\dfrac{n_2}{n_1}=1.50$, giving $\\theta_B=56.3\\,{}^\\circ$. Snell's law then places the refracted ray at $\\theta_r=\\arcsin\\!\\left(\\dfrac{\\sin56.3\\,{}^\\circ}{1.50}\\right)=33.7\\,{}^\\circ$, and since $56.3+33.7=90$, the reflected and refracted rays are exactly PERPENDICULAR. That orthogonality is the physical content of the Brewster condition rather than a coincidence: the reflected wave is radiated by dipoles oscillating in the medium along the refracted direction, and a dipole cannot radiate along its own axis, so the parallel-polarised component vanishes and the reflected light is completely polarised perpendicular to the plane of incidence. Option A quotes the CRITICAL angle $\\arcsin(1/1.5)=41.8\\,{}^\\circ$, which does not even exist for this direction of travel since total internal reflection requires going from dense to rare. Option B gives the refracted angle where the question asks for the angle BETWEEN the two rays. This is the principle behind polarising sunglasses and the Brewster windows of gas lasers.",
      "tags": [
        "Brewster angle",
        "polarisation by reflection",
        "Snell law"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC5-06",
      "n": 6,
      "part": "C",
      "lane": "quantum",
      "sub": "degeneracy of the three-dimensional isotropic oscillator",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "For an isotropic three-dimensional harmonic oscillator with energy $E_N=\\left(N+\\tfrac32\\right)\\hbar\\omega$, the degeneracy of the level $N=3$ is",
      "figSvg": "",
      "opts": [
        "$7$",
        "$10$",
        "$4$",
        "$9$"
      ],
      "ans": 1,
      "sol": "The energy depends only on $N=n_x+n_y+n_z$, so the degeneracy is the number of ways three non-negative integers sum to $N$. That count is $g_N=\\dfrac{(N+1)(N+2)}{2}$, and for $N=3$ it gives $\\dfrac{4\\times5}{2}=10$. Enumerating confirms it: the partitions $(3,0,0)$, $(0,3,0)$, $(0,0,3)$ contribute three states, $(2,1,0)$ in all six orderings contributes six, and $(1,1,1)$ contributes one, totalling ten. Option A, $7$, is the trap of applying the pattern $2N+1$, which is the degeneracy of a single ORBITAL angular momentum multiplet, not of an oscillator shell. Option C is $N+1$, the one-dimensional count. The structure is worth knowing in the angular momentum basis too: the $N=3$ level contains $l=3$ (seven states) and $l=1$ (three states), giving ten, and in general a shell holds $l=N,N-2,N-4,\\dots$ down to $1$ or $0$. The absence of alternate parities is why oscillator shells have definite parity $(-1)^{N}$ - a fact that underpins the nuclear shell model's level ordering.",
      "tags": [
        "isotropic oscillator",
        "degeneracy counting",
        "shell structure"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-07",
      "n": 7,
      "part": "C",
      "lane": "solid",
      "sub": "mobility from combined Hall and conductivity data",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "An n-type semiconductor sample has Hall coefficient $R_H=-7.5\\times10^{-4}\\,\\mathrm{m^{3}\\,C^{-1}}$ and conductivity $\\sigma=180\\,\\mathrm{S\\,m^{-1}}$. The carrier concentration and the electron mobility are closest to",
      "figSvg": "",
      "opts": [
        "$8.3\\times10^{21}\\,\\mathrm{m^{-3}}$ and $135\\,\\mathrm{cm^{2}\\,V^{-1}s^{-1}}$",
        "$1.2\\times10^{-22}\\,\\mathrm{m^{-3}}$ and $1350\\,\\mathrm{cm^{2}\\,V^{-1}s^{-1}}$",
        "$8.3\\times10^{21}\\,\\mathrm{m^{-3}}$ and $7.4\\,\\mathrm{cm^{2}\\,V^{-1}s^{-1}}$",
        "$8.3\\times10^{21}\\,\\mathrm{m^{-3}}$ and $1350\\,\\mathrm{cm^{2}\\,V^{-1}s^{-1}}$"
      ],
      "ans": 3,
      "sol": "For a single carrier type $R_H=-\\dfrac{1}{ne}$, so $n=\\dfrac{1}{|R_H|e}=\\dfrac{1}{7.5\\times10^{-4}\\times1.602\\times10^{-19}}=8.32\\times10^{21}\\,\\mathrm{m^{-3}}$. The mobility follows from $\\sigma=ne\\mu$, which combines with the Hall result into the compact and useful relation $\\mu=\\sigma|R_H|=180\\times7.5\\times10^{-4}=0.135\\,\\mathrm{m^{2}\\,V^{-1}s^{-1}}$. Converting, $1\\,\\mathrm{m^{2}V^{-1}s^{-1}}=10^{4}\\,\\mathrm{cm^{2}V^{-1}s^{-1}}$, so $\\mu=1350\\,\\mathrm{cm^{2}\\,V^{-1}s^{-1}}$ - precisely the room-temperature electron mobility of silicon. Option A is the trap of dropping a factor of ten in that unit conversion, which is the single most common arithmetic casualty in this calculation; note that mobilities are almost universally tabulated in $\\mathrm{cm^{2}V^{-1}s^{-1}}$ while every formula above is in SI. Option B inverts the Hall relation to $n=|R_H|e$, giving a concentration with impossible units and an absurd magnitude. The sign of $R_H$ carries independent information: negative here confirms electron conduction, and it is the only part of the measurement that distinguishes n-type from p-type.",
      "tags": [
        "Hall coefficient",
        "carrier mobility",
        "conductivity"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-08",
      "n": 8,
      "part": "C",
      "lane": "classical",
      "sub": "period of a uniform rod as a physical pendulum",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A uniform rod of length $L=1.0\\,\\mathrm{m}$ is pivoted about a horizontal axis through one end and oscillates in a vertical plane with small amplitude. Taking $g=9.8\\,\\mathrm{m\\,s^{-2}}$, its period is closest to",
      "figSvg": "",
      "opts": [
        "$1.64\\,\\mathrm{s}$",
        "$2.01\\,\\mathrm{s}$",
        "$1.42\\,\\mathrm{s}$",
        "$2.84\\,\\mathrm{s}$"
      ],
      "ans": 0,
      "sol": "For a physical pendulum $T=2\\pi\\sqrt{\\dfrac{I}{mgd}}$, where $I$ is the moment of inertia about the pivot and $d$ the distance from pivot to centre of mass. A uniform rod pivoted at its end has $I=\\tfrac13mL^{2}$ and $d=L/2$, so $T=2\\pi\\sqrt{\\dfrac{mL^{2}/3}{mgL/2}}=2\\pi\\sqrt{\\dfrac{2L}{3g}}=2\\pi\\sqrt{\\dfrac{2}{29.4}}=1.64\\,\\mathrm{s}$. The rod therefore behaves exactly like a SIMPLE pendulum of length $2L/3=0.67\\,\\mathrm{m}$, a point known as the centre of oscillation or centre of percussion - strike the rod there and the pivot feels no reaction, which is why a cricket bat or tennis racquet has a sweet spot. Option B is the trap of treating the rod as a point mass at its full length, $T=2\\pi\\sqrt{L/g}=2.01\\,\\mathrm{s}$. Option C makes the more plausible-looking error of placing all the mass at the centre of mass, $T=2\\pi\\sqrt{L/2g}=1.42\\,\\mathrm{s}$; that is wrong because it accounts for the torque correctly but not for the distributed inertia, which is larger than $m(L/2)^{2}$. The true answer necessarily lies between those two bracketing estimates.",
      "tags": [
        "physical pendulum",
        "moment of inertia",
        "centre of oscillation"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-09",
      "n": 9,
      "part": "C",
      "lane": "thermo",
      "sub": "adiabatic compression temperature rise",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "An ideal diatomic gas with $\\gamma=1.4$, initially at $300\\,\\mathrm{K}$, is compressed reversibly and adiabatically to one tenth of its original volume. The final temperature and the pressure ratio $P_2/P_1$ are closest to",
      "figSvg": "",
      "opts": [
        "$3000\\,\\mathrm{K}$ and $10$",
        "$7536\\,\\mathrm{K}$ and $25.1$",
        "$754\\,\\mathrm{K}$ and $25.1$",
        "$754\\,\\mathrm{K}$ and $10$"
      ],
      "ans": 2,
      "sol": "For a reversible adiabatic process $TV^{\\gamma-1}$ is constant, so $T_2=T_1\\left(\\dfrac{V_1}{V_2}\\right)^{\\gamma-1}=300\\times10^{0.4}=300\\times2.512=754\\,\\mathrm{K}$. Likewise $PV^{\\gamma}$ is constant, giving $\\dfrac{P_2}{P_1}=10^{1.4}=25.1$. The two exponents are easy to interchange and that is exactly what the distractors punish: option B applies $\\gamma$ rather than $\\gamma-1$ to the temperature, inflating it tenfold, while option D applies $\\gamma-1$ to the pressure. A quick consistency check links them - the ideal gas law demands $\\dfrac{P_2}{P_1}=\\dfrac{T_2}{T_1}\\dfrac{V_1}{V_2}=2.512\\times10=25.1$, which reproduces the pressure ratio from the temperature ratio and confirms both at once. Option A treats the temperature as proportional to the compression ratio, which would be the ISOBARIC relation and is inconsistent with an adiabat. Physically, the work done on the gas has nowhere to go, so it all appears as internal energy; this is why a bicycle pump warms noticeably and why diesel engines ignite fuel by compression alone.",
      "tags": [
        "adiabatic process",
        "compression ratio",
        "ideal gas"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-10",
      "n": 10,
      "part": "C",
      "lane": "mathphys",
      "sub": "heat equation with insulated ends",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "The temperature $u(x,t)$ in a rod of length $L$ obeys $u_t=\\alpha u_{xx}$ with INSULATED ends, $u_x(0,t)=u_x(L,t)=0$, and an initial distribution $u(x,0)=f(x)$. As $t\\rightarrow\\infty$ the solution tends to",
      "figSvg": "",
      "opts": [
        "$0$ everywhere",
        "$f(0)$, the initial temperature at the left end",
        "a linear profile joining the two end temperatures",
        "$\\dfrac{1}{L}\\displaystyle\\int_{0}^{L}f(x)\\,dx$, the spatial average of $f$"
      ],
      "ans": 3,
      "sol": "Separation of variables with these boundary conditions produces COSINE modes, $u(x,t)=\\dfrac{a_0}{2}+\\displaystyle\\sum_{n=1}^{\\infty}a_n\\cos\\!\\left(\\frac{n\\pi x}{L}\\right)e^{-\\alpha(n\\pi/L)^{2}t}$. Every term with $n\\ge1$ decays exponentially, but the $n=0$ term is CONSTANT in time because its eigenvalue is zero, and it survives. Its coefficient is $\\dfrac{a_0}{2}=\\dfrac{1}{L}\\int_{0}^{L}f(x)dx$, the spatial mean. Option A is the trap, and it is the answer people give reflexively because the fixed-end problem $u(0,t)=u(L,t)=0$ does decay to zero everywhere - there, heat escapes through the boundaries. Here the ends are INSULATED, so no heat can leave: the total thermal energy $\\int_{0}^{L}u\\,dx$ is exactly conserved for all time, and the only way a conserved quantity can be compatible with diffusive smoothing is for the rod to settle at its own average temperature. Checking whether the zero eigenvalue is admitted by the boundary conditions is the habit this question is designed to build.",
      "tags": [
        "heat equation",
        "Neumann boundary conditions",
        "conserved mean"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-11",
      "n": 11,
      "part": "C",
      "lane": "nuclear",
      "sub": "conservation laws in particle decays",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Consider the four processes: (i) $\\Lambda^{0}\\rightarrow p+\\pi^{-}$, (ii) $n\\rightarrow p+e^{-}$, (iii) $\\pi^{0}\\rightarrow\\gamma+\\gamma$, (iv) $\\pi^{0}\\rightarrow\\gamma$. Which are ALLOWED?",
      "figSvg": "",
      "opts": [
        "(i) and (ii) only",
        "(i) and (iii) only",
        "(ii) and (iii) only",
        "(i), (iii) and (iv)"
      ],
      "ans": 1,
      "sol": "Take them in turn. Process (i) converts strangeness $-1$ into $0$, which no strong or electromagnetic interaction permits, but the WEAK interaction violates strangeness by one unit routinely; charge, baryon number and energy all balance, with $Q=1115.7-938.3-139.6=37.8\\,\\mathrm{MeV}>0$, so it is allowed and is in fact the dominant $\\Lambda^{0}$ decay mode. Process (ii) conserves charge and baryon number but produces an electron with no accompanying antineutrino, violating LEPTON NUMBER; the true decay is $n\\rightarrow p+e^{-}+\\bar{\\nu}_e$, and it was precisely the apparent failure of conservation in beta decay that led Pauli to postulate the neutrino. Process (iii) is the standard electromagnetic decay of the neutral pion. Process (iv) is forbidden by MOMENTUM conservation: in the pion rest frame the total momentum is zero, but a single photon must carry momentum $E/c\\neq0$ in every frame, so no single-photon final state can exist for a massive particle at rest. Only (i) and (iii) survive. The lesson is to test each candidate against charge, baryon and lepton number, energy and momentum in turn, and to remember that strangeness alone does not forbid a decay if the weak interaction can mediate it.",
      "tags": [
        "conservation laws",
        "weak decay",
        "lepton number"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC5-12",
      "n": 12,
      "part": "C",
      "lane": "atomic",
      "sub": "Moseley law and the K-alpha wavelength",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Using Moseley's law for the $K_\\alpha$ line, $E=\\dfrac{3}{4}\\,(13.6\\,\\mathrm{eV})(Z-1)^{2}$, the $K_\\alpha$ wavelength of copper ($Z=29$) is closest to",
      "figSvg": "",
      "opts": [
        "$1.55\\,\\text{\\AA}$",
        "$1.45\\,\\text{\\AA}$",
        "$1.16\\,\\text{\\AA}$",
        "$0.71\\,\\text{\\AA}$"
      ],
      "ans": 0,
      "sol": "The $K_\\alpha$ transition takes an electron from $n=2$ to $n=1$, so the Rydberg factor is $\\left(\\dfrac{1}{1^{2}}-\\dfrac{1}{2^{2}}\\right)=\\dfrac{3}{4}$, and the single remaining $K$-shell electron screens one unit of nuclear charge, giving the effective $(Z-1)$. For copper, $E=0.75\\times13.6\\times28^{2}=7997\\,\\mathrm{eV}$, and $\\lambda=\\dfrac{12398.4}{7997}=1.55\\,\\text{\\AA}$. The measured value is $1.5406\\,\\text{\\AA}$, so this simple screening model is accurate to about $0.6\\%$ - good enough to identify the element, which is exactly how Moseley established that atomic NUMBER rather than atomic weight orders the periodic table, and how he predicted the then-undiscovered elements at $Z=43$, $61$ and $75$. Option B is the trap of using $Z$ instead of $Z-1$ and so omitting the screening correction, giving $1.45\\,\\text{\\AA}$. Option C drops the factor $3/4$. Option D, $0.71\\,\\text{\\AA}$, is the $K_\\alpha$ line of molybdenum, the other standard laboratory X-ray source, and is included because both wavelengths are quoted so often in diffraction work that they are easily transposed.",
      "tags": [
        "Moseley law",
        "characteristic X-rays",
        "screening constant"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    }
  ]
};
