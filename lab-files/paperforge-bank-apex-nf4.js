window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-4"] = {
  "id": "pf-apex-nf-4",
  "label": "APEX TEXT IV — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N4",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 4. Electronics and optics depth: gain-bandwidth, Barkhausen, Zener limits, Rayleigh resolution, coherence length, Fabry-Perot finesse, plus hyperfine, Einstein coefficients, Poisson brackets and Noether. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 3,
    "MCQ": 6,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN4-01",
      "lane": "electronics",
      "sub": "gain-bandwidth",
      "type": "NAT",
      "stem": "A voltage-feedback operational amplifier has a gain-bandwidth product of $4.0\\,\\mathrm{MHz}$ and a single dominant pole. It is wired as a non-inverting amplifier of closed-loop gain $26\\,\\mathrm{dB}$. The closed-loop $-3\\,\\mathrm{dB}$ bandwidth, in kHz, is",
      "opts": [],
      "ans": "195 to 205",
      "sol": "First convert the decibel figure: for a VOLTAGE gain, $26\\,\\mathrm{dB}=20\\log_{10}A_{CL}$, so $A_{CL}=10^{26/20}=10^{1.3}=19.95\\approx20$. With a single dominant pole the gain-bandwidth product is constant, so $f_{-3\\,\\mathrm{dB}}=\\dfrac{\\mathrm{GBW}}{A_{CL}}=\\dfrac{4.0\\times10^{6}}{19.95}=2.005\\times10^{5}\\,\\mathrm{Hz}\\approx200\\,\\mathrm{kHz}$. The trap is treating $26\\,\\mathrm{dB}$ as a gain of $26$, which gives $154\\,\\mathrm{kHz}$; a second trap is using the power-gain formula $10\\log_{10}$, which would give $A_{CL}=398$ and $10\\,\\mathrm{kHz}$. Note the design trade-off this expresses: more closed-loop gain is bought directly with bandwidth.",
      "tags": [
        "gain-bandwidth product",
        "decibel",
        "op-amp"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN4-02",
      "lane": "electronics",
      "sub": "barkhausen",
      "type": "MCQ",
      "stem": "An amplifier of gain $A$ is placed in a feedback loop with a frequency-selective network of transfer function $\\beta$, to build a sinusoidal oscillator. Which statement is CORRECT?",
      "opts": [
        "Sustained oscillation requires $|A\\beta|=1$ with a total loop phase shift of $180^{\\circ}$",
        "Sustained oscillation requires $|A\\beta|<1$, since $|A\\beta|\\ge1$ would make the circuit unstable",
        "Oscillation grows from circuit noise only if $|A\\beta|$ slightly EXCEEDS unity, and an amplitude-limiting nonlinearity then settles the steady state at $|A\\beta|=1$",
        "The oscillation frequency is fixed by the gain-bandwidth product of the amplifier"
      ],
      "ans": 2,
      "sol": "The Barkhausen condition for a steady sinusoid is $A\\beta=1$: unit loop MAGNITUDE and a total loop phase of $0^{\\circ}$ (or a multiple of $360^{\\circ}$). But a loop gain of exactly one is a knife edge - it would sustain whatever amplitude it happened to start with and could never build up from noise. Real oscillators are designed with $|A\\beta|$ a few percent above unity so the amplitude grows exponentially, then rely on a nonlinearity (amplifier saturation, or a thermistor in the classic Wien-bridge design) to pull the effective gain back to exactly one. Option A quotes the wrong phase: $180^{\\circ}$ is the shift contributed by the RC network in a phase-shift oscillator, which adds to the inverting amplifier's own $180^{\\circ}$ to make the required $360^{\\circ}$ round the loop. Option D confuses the amplifier's bandwidth limit with the network that actually sets the frequency, e.g. $f_0=1/2\\pi RC$ for the Wien bridge.",
      "tags": [
        "Barkhausen criterion",
        "oscillator",
        "loop gain"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-03",
      "lane": "electronics",
      "sub": "zener-regulator",
      "type": "MSQ",
      "stem": "A $6.2\\,\\mathrm{V}$ Zener diode of maximum power rating $500\\,\\mathrm{mW}$ is used as a shunt regulator: an unregulated $12.0\\,\\mathrm{V}$ supply feeds it through a series resistor $R_S=220\\,\\Omega$, and the load is connected across the diode. Which statement(s) is/are CORRECT?",
      "opts": [
        "The largest current the diode may safely carry is about $81\\,\\mathrm{mA}$",
        "With the load disconnected the diode carries about $26\\,\\mathrm{mA}$, which is within its rating",
        "Regulation is lost once the load draws more than about $26\\,\\mathrm{mA}$",
        "The diode must be FORWARD biased for the circuit to regulate at $6.2\\,\\mathrm{V}$"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "The rating fixes the current ceiling: $I_{\\max}=P/V_Z=0.500/6.2=80.6\\,\\mathrm{mA}$, so A holds. The series resistor carries $I_S=(12.0-6.2)/220=26.4\\,\\mathrm{mA}$, and this total is fixed as long as the output stays at $6.2\\,\\mathrm{V}$. With no load the diode swallows all of it - $26.4\\,\\mathrm{mA}$, comfortably under $80.6\\,\\mathrm{mA}$ - so B holds. Since $I_Z=I_S-I_L$, the diode current falls to zero when the load demands the whole $26.4\\,\\mathrm{mA}$; beyond that the diode drops out of breakdown, the circuit degenerates into a plain voltage divider and the output sags below $6.2\\,\\mathrm{V}$, so C holds. D is the trap: a Zener regulator works in REVERSE breakdown. Forward biased it is just an ordinary silicon diode clamping at about $0.7\\,\\mathrm{V}$.",
      "tags": [
        "Zener regulator",
        "power rating",
        "load regulation"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN4-04",
      "lane": "optics",
      "sub": "resolving-power",
      "type": "NAT",
      "stem": "A telescope has a circular primary mirror of diameter $D=2.4\\,\\mathrm{m}$. Using the Rayleigh criterion $\\theta=1.22\\lambda/D$, its diffraction-limited angular resolution at $\\lambda=550\\,\\mathrm{nm}$, in MICROradians (two decimal places), is",
      "opts": [],
      "ans": "0.27 to 0.29",
      "sol": "$\\theta=\\dfrac{1.22\\times550\\times10^{-9}}{2.4}=2.796\\times10^{-7}\\,\\mathrm{rad}=0.28\\,\\mu\\mathrm{rad}$. For scale, that is about $0.058$ arcseconds - roughly a hundred times finer than the atmospheric seeing limit at a good ground site, which is precisely the argument for putting the instrument above the atmosphere. Two traps: dropping the factor $1.22$ (the first zero of the Airy pattern, $J_1$, rather than the $\\lambda/a$ of a slit) gives $0.23\\,\\mu\\mathrm{rad}$, and confusing radius with diameter doubles the answer to $0.56\\,\\mu\\mathrm{rad}$.",
      "tags": [
        "Rayleigh criterion",
        "Airy disc",
        "angular resolution"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN4-05",
      "lane": "optics",
      "sub": "coherence-length",
      "type": "MCQ",
      "stem": "A helium-neon laser line at $\\lambda=632.8\\,\\mathrm{nm}$ has a spectral width $\\Delta\\lambda=0.0020\\,\\mathrm{nm}$. Its coherence length, $l_c\\approx\\lambda^{2}/\\Delta\\lambda$, is closest to",
      "opts": [
        "$0.20\\,\\mathrm{m}$",
        "$0.63\\,\\mathrm{m}$",
        "$2.0\\,\\mathrm{mm}$",
        "$3.2\\times10^{5}\\,\\mathrm{m}$"
      ],
      "ans": 0,
      "sol": "$l_c=\\dfrac{\\lambda^{2}}{\\Delta\\lambda}=\\dfrac{(632.8\\times10^{-9})^{2}}{2.0\\times10^{-12}}=\\dfrac{4.004\\times10^{-13}}{2.0\\times10^{-12}}=0.20\\,\\mathrm{m}$. This is the path difference beyond which interference fringes wash out, so it is the maximum usable arm mismatch in a Michelson interferometer fed by this source. Option D is the trap: $\\lambda/\\Delta\\lambda=3.2\\times10^{5}$ is the dimensionless quality factor - the NUMBER of wavelengths in the coherent wavetrain, not a length in metres. Multiplying it by $\\lambda$ recovers the $0.20\\,\\mathrm{m}$ answer, which is the cleanest way to see what the formula means.",
      "tags": [
        "coherence length",
        "spectral width",
        "temporal coherence"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-06",
      "lane": "optics",
      "sub": "fabry-perot",
      "type": "MSQ",
      "stem": "An air-spaced Fabry-Perot etalon has mirror separation $d=1.00\\,\\mathrm{cm}$ and mirror reflectivity $R=0.95$. Take the free spectral range as $c/2d$ and the finesse as $\\mathcal{F}=\\pi\\sqrt{R}/(1-R)$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The free spectral range increases as the mirror reflectivity $R$ is increased",
        "The free spectral range is about $15\\,\\mathrm{GHz}$",
        "The finesse is about $61$",
        "The instrumental linewidth is about $0.25\\,\\mathrm{GHz}$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "$\\mathrm{FSR}=\\dfrac{c}{2d}=\\dfrac{3.00\\times10^{8}}{0.0200}=1.5\\times10^{10}\\,\\mathrm{Hz}=15\\,\\mathrm{GHz}$, giving B. $\\mathcal{F}=\\dfrac{\\pi\\sqrt{0.95}}{0.05}=\\dfrac{\\pi(0.9747)}{0.05}=61.2$, giving C. The resolved linewidth is the free spectral range divided by the finesse, $\\dfrac{15\\times10^{9}}{61.2}=2.45\\times10^{8}\\,\\mathrm{Hz}\\approx0.25\\,\\mathrm{GHz}$, giving D. A is the trap and it is worth stating sharply: the free spectral range is set by the GEOMETRY alone, $c/2d$, and does not contain $R$ anywhere. Reflectivity controls only how SHARP each fringe is (the finesse), not how far apart the orders sit. Raising $R$ therefore narrows the linewidth while leaving the $15\\,\\mathrm{GHz}$ spacing untouched.",
      "tags": [
        "Fabry-Perot",
        "finesse",
        "free spectral range"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN4-07",
      "lane": "atomic",
      "sub": "hyperfine",
      "type": "MCQ",
      "stem": "The ground state of atomic hydrogen is $1s\\,{}^{2}S_{1/2}$, and the proton has spin $I=\\tfrac12$. Regarding the hyperfine structure of this level, which statement is CORRECT?",
      "opts": [
        "It arises from the coupling of the electron spin to its own orbital motion, exactly as fine structure does",
        "The level splits into $F=0$ and $F=1$, and the transition between them emits the $21\\,\\mathrm{cm}$ line at $1420\\,\\mathrm{MHz}$",
        "The level splits into $F=\\tfrac12$ and $F=\\tfrac32$, in direct analogy with the fine-structure doublet",
        "The hyperfine splitting is larger than the fine-structure splitting, because the proton magnetic moment is larger than the electron's"
      ],
      "ans": 1,
      "sol": "Hyperfine structure comes from the coupling of the NUCLEAR magnetic moment to the electronic one, $\\mathbf{F}=\\mathbf{I}+\\mathbf{J}$. With $I=\\tfrac12$ and $J=\\tfrac12$ the allowed totals are $F=1$ and $F=0$ - two levels, both integer, split by $5.9\\,\\mu\\mathrm{eV}$; the $F=1\\to0$ transition is the $1420\\,\\mathrm{MHz}$ ($21\\,\\mathrm{cm}$) line that maps neutral hydrogen across the Galaxy. Option A describes spin-orbit coupling, which is fine structure. Option C wrongly adds $I$ to the orbital $L=0$ instead of to $J$. Option D inverts the size AND the reason: nuclear moments scale as $e\\hbar/2m_p$, so they are smaller than the Bohr magneton by roughly $m_e/m_p\\approx1/1836$, which is exactly why hyperfine splittings sit three orders of magnitude below fine structure.",
      "tags": [
        "hyperfine structure",
        "21 cm line",
        "nuclear magneton"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-08",
      "lane": "atomic",
      "sub": "einstein-coefficients",
      "type": "MCQ",
      "stem": "The Einstein coefficients satisfy $\\dfrac{A}{B}=\\dfrac{8\\pi h\\nu^{3}}{c^{3}}$. For a microwave transition at $\\nu_1=1.0\\times10^{10}\\,\\mathrm{Hz}$ and an optical transition at $\\nu_2=5.0\\times10^{14}\\,\\mathrm{Hz}$, the ratio $(A/B)_2/(A/B)_1$ is",
      "opts": [
        "$5.0\\times10^{4}$",
        "$1.25\\times10^{5}$",
        "$2.5\\times10^{9}$",
        "$1.25\\times10^{14}$"
      ],
      "ans": 3,
      "sol": "The ratio depends only on the CUBE of the frequency: $\\left(\\dfrac{\\nu_2}{\\nu_1}\\right)^{3}=\\left(\\dfrac{5.0\\times10^{14}}{1.0\\times10^{10}}\\right)^{3}=(5.0\\times10^{4})^{3}=1.25\\times10^{14}$. Option A is the bare frequency ratio and option C is its square, the two commonest slips. The physics is important: spontaneous emission overwhelms stimulated emission at high frequency, so maintaining a population inversion becomes drastically harder as one moves from masers to lasers to X-ray lasers. In thermal equilibrium the crossover sits at $h\\nu\\approx k_BT$.",
      "tags": [
        "Einstein A and B",
        "spontaneous emission",
        "frequency scaling"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-09",
      "lane": "classical",
      "sub": "poisson-brackets",
      "type": "MCQ",
      "stem": "For a classical particle with angular momentum components $L_i=\\epsilon_{ijk}q_jp_k$, the Poisson bracket $\\{L_x,L_y\\}$ equals",
      "opts": [
        "$0$",
        "$-L_z$",
        "$L_z$",
        "$i\\hbar L_z$"
      ],
      "ans": 2,
      "sol": "Using $\\{f,g\\}=\\sum_i\\left(\\dfrac{\\partial f}{\\partial q_i}\\dfrac{\\partial g}{\\partial p_i}-\\dfrac{\\partial f}{\\partial p_i}\\dfrac{\\partial g}{\\partial q_i}\\right)$ with $L_x=q_yp_z-q_zp_y$ and $L_y=q_zp_x-q_xp_z$, the only surviving terms involve the pair $(q_z,p_z)$, and they give $\\{L_x,L_y\\}=q_xp_y-q_yp_x=L_z$. Option D is the trap: $i\\hbar L_z$ is the QUANTUM result for the commutator $[\\hat L_x,\\hat L_y]$. The two are connected by the correspondence rule $\\{f,g\\}\\to\\dfrac{1}{i\\hbar}[\\hat f,\\hat g]$, so the factor $i\\hbar$ belongs to the commutator and must NOT appear in a classical Poisson bracket - a purely classical quantity cannot carry $\\hbar$, and it cannot be imaginary either. Option B has the cyclic order reversed.",
      "tags": [
        "Poisson bracket",
        "angular momentum",
        "classical-quantum correspondence"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-10",
      "lane": "classical",
      "sub": "noether",
      "type": "MSQ",
      "stem": "A mechanical system is described by a Lagrangian $L(q,\\dot q,t)$. Which statement(s) is/are CORRECT?",
      "opts": [
        "If $L$ has no explicit time dependence, the energy function $h=\\sum_i\\dot q_i\\dfrac{\\partial L}{\\partial\\dot q_i}-L$ is conserved",
        "Invariance of $L$ under a rigid spatial translation implies conservation of total linear momentum",
        "If a coordinate $q_k$ is absent from $L$, then its conjugate momentum $p_k$ is ZERO",
        "Invariance of $L$ under rigid rotation about an axis implies conservation of the angular momentum about that axis"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "A, B and D are the three standard consequences of Noether's theorem: symmetry under time translation gives conservation of the energy function $h$ (which equals the total energy when the constraints are time-independent and the potential is velocity-independent), symmetry under spatial translation gives linear momentum, and symmetry under rotation gives angular momentum. C is the trap, and it is a single wrong word. The Euler-Lagrange equation for a CYCLIC coordinate reads $\\dfrac{d}{dt}\\dfrac{\\partial L}{\\partial\\dot q_k}=\\dfrac{\\partial L}{\\partial q_k}=0$, so $p_k$ is CONSTANT, not zero. A planet in a central potential has $\\phi$ cyclic and its conjugate momentum - the angular momentum - is emphatically non-zero; that constant is exactly what makes the orbit close rather than fall radially inward.",
      "tags": [
        "Noether theorem",
        "cyclic coordinate",
        "conservation laws"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN4-11",
      "lane": "mathphys",
      "sub": "poisson-statistics",
      "type": "MCQ",
      "stem": "A radiation detector registers counts that obey Poisson statistics. In a fixed counting interval the mean number of counts is $100$. To reduce the FRACTIONAL standard deviation of the measurement from its present value to $1\\%$, the counting time must be increased by a factor of",
      "opts": [
        "$10$",
        "$100$",
        "$1000$",
        "no increase is needed; it is already $1\\%$"
      ],
      "ans": 1,
      "sol": "For a Poisson process the variance equals the mean, so $\\sigma=\\sqrt{N}$ and the fractional uncertainty is $\\dfrac{\\sigma}{N}=\\dfrac{1}{\\sqrt{N}}$. At present $N=100$ gives $\\dfrac{1}{10}=10\\%$, so option D fails. Reaching $1\\%$ requires $\\sqrt{N}=100$, that is $N=10^{4}$ counts. Since the mean count scales linearly with the counting time, the time must go up by $10^{4}/10^{2}=100$. Answering $10$ is the classic error of scaling the time by the same factor as the uncertainty improvement rather than by its square. This inverse-square-root law is why precision counting experiments get expensive so quickly: each extra decimal digit of precision costs a hundredfold in beam time.",
      "tags": [
        "Poisson statistics",
        "counting error",
        "square-root law"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN4-12",
      "lane": "statmech",
      "sub": "ising-mean-field",
      "type": "NAT",
      "stem": "For the spin-$\\tfrac12$ Ising model on a two-dimensional SQUARE lattice (coordination number $z=4$), mean-field theory predicts a critical temperature $k_BT_c=zJ$. The exact Onsager solution gives $k_BT_c/J=2.269$. The ratio of the mean-field prediction to the exact value (two decimal places) is",
      "opts": [],
      "ans": "1.72 to 1.80",
      "sol": "Mean field gives $k_BT_c/J=z=4$, so the ratio is $\\dfrac{4}{2.269}=1.76$. Mean-field theory always OVERestimates $T_c$, and for a clear reason: it replaces the fluctuating local field of the neighbours by its average, discarding the fluctuations that fight against ordering. The lower the dimensionality the more damaging that approximation is - in one dimension mean field still predicts $k_BT_c=2J$ whereas the exact answer is $T_c=0$, no ordering at any finite temperature at all. Traps: using $z=6$ (simple cubic) gives $2.64$, and inverting the ratio gives $0.57$. Above four dimensions the fluctuations become harmless and mean-field exponents turn exact.",
      "tags": [
        "Ising model",
        "mean field",
        "Onsager"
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
