/* PAPERFORGE — APEX FIG II · GATE/CSIR-level FIGURE set 2
   Optics, P–V, FET, nuclear, diffraction. Inline SVG. Not PYQ copies. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-2"] = {
  id: "pf-apex-fig-2",
  label: "APEX FIGURES II — GATE sting (optics · P–V · FET · nuclear · 12 Q)",
  series: "APEX-FIG",
  stage: "F2",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 2. Read the diagram; traps are intentional.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF2-01", n: 1, lane: "optics", sub: "ydse", type: "NAT", marks: 2, diff: "apex",
      stem: "Young's double-slit arrangement is shown (not to scale). Light of wavelength $500\\,\\mathrm{nm}$ is used. The fringe width $\\beta$ on the screen, in millimetres (one decimal place), is",
      figSvg: `<svg viewBox="0 0 480 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="480" height="250" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="240" y="22" fill="#e6edf3" font-size="13" text-anchor="middle">YDSE</text>
        <line x1="70" y1="40" x2="70" y2="210" stroke="#8aa0b5" stroke-width="6"/>
        <line x1="68" y1="108" x2="72" y2="108" stroke="#0b1118" stroke-width="8"/>
        <line x1="68" y1="142" x2="72" y2="142" stroke="#0b1118" stroke-width="8"/>
        <circle cx="70" cy="108" r="3" fill="#7ec8ff"/>
        <circle cx="70" cy="142" r="3" fill="#7ec8ff"/>
        <text x="22" y="114" fill="#7ec8ff" font-size="11">S1</text>
        <text x="22" y="148" fill="#7ec8ff" font-size="11">S2</text>
        <line x1="78" y1="108" x2="78" y2="142" stroke="#e3bd6e" stroke-width="1.5"/>
        <text x="84" y="128" fill="#e3bd6e" font-size="12">d = 0.50 mm</text>
        <line x1="400" y1="40" x2="400" y2="210" stroke="#c5d4e4" stroke-width="3"/>
        <text x="408" y="128" fill="#c5d4e4" font-size="11">screen</text>
        <line x1="70" y1="230" x2="400" y2="230" stroke="#9ad7a8" stroke-width="1.4"/>
        <text x="200" y="246" fill="#9ad7a8" font-size="12">D = 1.00 m</text>
        <path d="M70,108 L400,90" stroke="#7ec8ff" stroke-width="1" stroke-dasharray="3 2"/>
        <path d="M70,142 L400,90" stroke="#7ec8ff" stroke-width="1" stroke-dasharray="3 2"/>
      </svg>`,
      figCaption: "Fringe width β = λD/d. λ = 500 nm.",
      opts: [],
      ans: "0.9 to 1.1",
      sol: "$\\beta=\\lambda D/d=(500\\times10^{-9})(1.00)/(0.50\\times10^{-3})=1.00\\times10^{-3}\\,\\mathrm{m}=1.0\\,\\mathrm{mm}$.",
      tags: ["ydse"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF2-02", n: 2, lane: "optics", sub: "lens", type: "MCQ", marks: 2, diff: "apex",
      stem: "A thin convex lens of focal length $f$ forms the image shown. The object distance $u$ (Cartesian: object to the left, $u<0$) satisfies",
      figSvg: `<svg viewBox="0 0 500 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="500" height="230" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="20" y1="115" x2="480" y2="115" stroke="#5a6a7a"/>
        <ellipse cx="250" cy="115" rx="14" ry="70" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="238" y="28" fill="#7ec8ff" font-size="12">lens</text>
        <text x="175" y="128" fill="#e3bd6e" font-size="11">F</text>
        <text x="100" y="128" fill="#e3bd6e" font-size="11">2F</text>
        <text x="315" y="128" fill="#e3bd6e" font-size="11">F′</text>
        <text x="390" y="128" fill="#e3bd6e" font-size="11">2F′</text>
        <line x1="185" y1="108" x2="185" y2="122" stroke="#e3bd6e"/>
        <line x1="120" y1="108" x2="120" y2="122" stroke="#e3bd6e"/>
        <line x1="315" y1="108" x2="315" y2="122" stroke="#e3bd6e"/>
        <line x1="380" y1="108" x2="380" y2="122" stroke="#e3bd6e"/>
        <line x1="70" y1="70" x2="70" y2="115" stroke="#ff8aa0" stroke-width="2"/>
        <polygon points="66,70 70,58 74,70" fill="#ff8aa0"/>
        <text x="48" y="66" fill="#ff8aa0" font-size="12">O</text>
        <line x1="350" y1="115" x2="350" y2="155" stroke="#9ad7a8" stroke-width="2"/>
        <polygon points="346,155 350,167 354,155" fill="#9ad7a8"/>
        <text x="358" y="172" fill="#9ad7a8" font-size="12">I</text>
        <path d="M70,70 L250,70 L350,155" fill="none" stroke="#c5d4e4" stroke-width="1.2"/>
        <path d="M70,70 L250,115 L350,155" fill="none" stroke="#c5d4e4" stroke-width="1.2" stroke-dasharray="3 2"/>
      </svg>`,
      figCaption: "Real, inverted image between F′ and 2F′.",
      opts: [
        "$|u|<f$ (virtual image)",
        "$f<|u|<2f$",
        "$|u|=2f$ (same size)",
        "$|u|>2f$"
      ],
      ans: 3,
      sol: "Real inverted image lying between $F'$ and $2F'$ is the standard case $|u|>2f$ (object beyond $2F$). At $|u|=2f$ the image is at $2F'$ and the same size. Between $F$ and $2F$ the image lies beyond $2F'$.",
      tags: ["lens"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-03", n: 3, lane: "thermo", sub: "carnot", type: "MSQ", marks: 2, diff: "apex",
      stem: "The $P$–$V$ diagram is a Carnot cycle for an ideal gas ($T_h>T_c$). Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="440" height="250" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="50" y1="220" x2="410" y2="220" stroke="#8aa0b5"/>
        <line x1="50" y1="220" x2="50" y2="24" stroke="#8aa0b5"/>
        <text x="18" y="30" fill="#e6edf3" font-size="12">P</text>
        <text x="400" y="244" fill="#e6edf3" font-size="12">V</text>
        <path d="M90,70 C150,55 230,52 300,70" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <path d="M90,150 C160,130 250,128 320,148" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <path d="M300,70 C330,90 340,120 320,148" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <path d="M90,70 C60,95 65,130 90,150" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="170" y="48" fill="#e3bd6e" font-size="12">T_h (isotherm)</text>
        <text x="170" y="172" fill="#e3bd6e" font-size="12">T_c (isotherm)</text>
        <text x="328" y="112" fill="#7ec8ff" font-size="11">adiabatic</text>
        <text x="52" y="112" fill="#7ec8ff" font-size="11">adiabatic</text>
        <circle cx="90" cy="70" r="3.5" fill="#ff8aa0"/><text x="72" y="64" fill="#ff8aa0" font-size="12">A</text>
        <circle cx="300" cy="70" r="3.5" fill="#ff8aa0"/><text x="306" y="64" fill="#ff8aa0" font-size="12">B</text>
        <circle cx="320" cy="148" r="3.5" fill="#ff8aa0"/><text x="326" y="164" fill="#ff8aa0" font-size="12">C</text>
        <circle cx="90" cy="150" r="3.5" fill="#ff8aa0"/><text x="70" y="168" fill="#ff8aa0" font-size="12">D</text>
      </svg>`,
      figCaption: "Adiabats are steeper than isotherms on a PV plot.",
      opts: [
        "Heat is absorbed only along $AB$",
        "Work done by the gas in one cycle equals the enclosed area",
        "Efficiency is $1-T_c/T_h$, independent of the working substance (ideal Carnot)",
        "$BC$ is isothermal compression"
      ],
      ans: [0, 1, 2],
      sol: "Carnot: $AB$ hot isotherm (heat in), $BC$ adiabatic expansion (Q=0), $CD$ cold isotherm (heat out), $DA$ adiabatic compression. $BC$ is adiabatic, not isothermal (D false). $\\eta=1-T_c/T_h$; $W=\\oint P\\,dV=$ area.",
      tags: ["carnot","pv"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF2-04", n: 4, lane: "electronics", sub: "mosfet", type: "MCQ", marks: 2, diff: "apex",
      stem: "Output characteristics of an n-channel MOSFET are shown. Point $Q$ lies in the region where $I_D$ is nearly independent of $V_{DS}$. That region is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="240" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="50" y1="210" x2="430" y2="210" stroke="#8aa0b5"/>
        <line x1="50" y1="210" x2="50" y2="24" stroke="#8aa0b5"/>
        <text x="16" y="30" fill="#e6edf3" font-size="12">I_D</text>
        <text x="400" y="234" fill="#e6edf3" font-size="12">V_DS</text>
        <path d="M50,210 C90,150 120,128 170,122 C250,118 400,116 430,116" fill="none" stroke="#5aa0c8" stroke-width="1.8"/>
        <path d="M50,210 C90,120 120,90 170,82 C250,76 400,74 430,74" fill="none" stroke="#7ec8ff" stroke-width="1.8"/>
        <path d="M50,210 C90,90 120,58 170,50 C250,44 400,42 430,42" fill="none" stroke="#e3bd6e" stroke-width="1.8"/>
        <text x="434" y="120" fill="#5aa0c8" font-size="10">V_GS=2</text>
        <text x="434" y="78" fill="#7ec8ff" font-size="10">3 V</text>
        <text x="434" y="46" fill="#e3bd6e" font-size="10">4 V</text>
        <path d="M50,210 L150,70" stroke="#9ad7a8" stroke-dasharray="4 3" stroke-width="1.2"/>
        <text x="88" y="150" fill="#9ad7a8" font-size="10">triode</text>
        <text x="250" y="100" fill="#c5d4e4" font-size="10">saturation</text>
        <circle cx="280" cy="76" r="5" fill="#ff8aa0"/>
        <text x="288" y="72" fill="#ff8aa0" font-size="12">Q</text>
      </svg>`,
      figCaption: "Dashed curve: locus V_DS = V_GS − V_th (onset of saturation).",
      opts: [
        "cut-off",
        "triode / linear",
        "saturation / active (pinch-off)",
        "breakdown"
      ],
      ans: 2,
      sol: "Beyond pinch-off, $I_D$ plateaus vs $V_{DS}$ at fixed $V_{GS}$: saturation (active) region. Triode is the rising part at small $V_{DS}$.",
      tags: ["mosfet"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-05", n: 5, lane: "nuclear", sub: "be-a", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the binding energy per nucleon $B/A$ versus mass number $A$. Fusion of two light nuclei near $A\\sim 2$ into a nucleus near $A\\sim 4$ releases energy because",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="240" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="48" y1="210" x2="430" y2="210" stroke="#8aa0b5"/>
        <line x1="48" y1="210" x2="48" y2="24" stroke="#8aa0b5"/>
        <path d="M48,200 C70,160 90,80 140,50 C200,28 260,32 320,48 C380,70 420,110 430,130" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="148" cy="48" r="4" fill="#e3bd6e"/>
        <text x="154" y="42" fill="#e3bd6e" font-size="11">⁵⁶Fe</text>
        <text x="70" y="170" fill="#ff8aa0" font-size="11">light</text>
        <text x="360" y="90" fill="#c5d4e4" font-size="11">heavy</text>
        <text x="16" y="30" fill="#e6edf3" font-size="12">B/A</text>
        <text x="400" y="234" fill="#e6edf3" font-size="12">A</text>
      </svg>`,
      figCaption: "Peak near iron; light nuclei sit on the rising slope.",
      opts: [
        "$B/A$ of the product is smaller, so mass increases",
        "$B/A$ of the product is larger, so the total rest mass drops",
        "The Coulomb barrier disappears for $A<4$",
        "Neutron number is conserved while $Z$ increases"
      ],
      ans: 1,
      sol: "Moving up the $B/A$ curve increases binding, decreases rest mass, releases $\\Delta E=(\\Delta m)c^2$. Fusion of lights and fission of heavies both climb toward Fe.",
      tags: ["binding"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-06", n: 6, lane: "optics", sub: "tir", type: "MCQ", marks: 2, diff: "apex",
      stem: "A ray in a step-index fibre core ($n_1=1.50$) hits the cladding ($n_2=1.40$) as shown. The critical angle for TIR at that interface, in degrees (closest value), is",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="230" fill="#0b1118" stroke="#2a3a4c"/>
        <rect x="40" y="70" width="380" height="90" fill="#12202c" stroke="#7ec8ff" stroke-width="1.6"/>
        <rect x="40" y="40" width="380" height="30" fill="#1a1520" stroke="#5a6a7a"/>
        <rect x="40" y="160" width="380" height="30" fill="#1a1520" stroke="#5a6a7a"/>
        <text x="50" y="60" fill="#b6c2cf" font-size="11">cladding n₂=1.40</text>
        <text x="50" y="122" fill="#7ec8ff" font-size="12">core n₁=1.50</text>
        <path d="M80,130 L220,70 L360,130" fill="none" stroke="#e3bd6e" stroke-width="2"/>
        <circle cx="220" cy="70" r="4" fill="#e3bd6e"/>
        <line x1="220" y1="40" x2="220" y2="110" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <text x="228" y="100" fill="#e3bd6e" font-size="11">i</text>
      </svg>`,
      figCaption: "TIR requires i > i_c = arcsin(n₂/n₁).",
      opts: ["$21^{\\circ}$", "$42^{\\circ}$", "$69^{\\circ}$", "$90^{\\circ}$"],
      ans: 2,
      sol: "$\\sin i_c=n_2/n_1=1.40/1.50=0.933\\Rightarrow i_c=\\arcsin(0.933)\\approx69^{\\circ}$. $21^{\\circ}$ is $90^{\\circ}-69^{\\circ}$ (complement), not $i_c$.",
      tags: ["tir","fibre"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-07", n: 7, lane: "em", sub: "compton", type: "MSQ", marks: 2, diff: "apex",
      stem: "Compton scattering of a photon from a free electron at rest is sketched. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="230" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="120" x2="220" y2="120" stroke="#7ec8ff" stroke-width="2.2"/>
        <polygon points="210,114 224,120 210,126" fill="#7ec8ff"/>
        <text x="80" y="108" fill="#7ec8ff" font-size="12">γ  (λ)</text>
        <circle cx="220" cy="120" r="10" fill="none" stroke="#e3bd6e" stroke-width="2"/>
        <text x="212" y="124" fill="#e3bd6e" font-size="11">e</text>
        <line x1="220" y1="120" x2="400" y2="70" stroke="#7ec8ff" stroke-width="2"/>
        <polygon points="388,66 402,68 392,78" fill="#7ec8ff"/>
        <text x="300" y="72" fill="#7ec8ff" font-size="12">γ′ (λ′)</text>
        <line x1="220" y1="120" x2="380" y2="180" stroke="#ff8aa0" stroke-width="2"/>
        <polygon points="370,178 384,182 368,186" fill="#ff8aa0"/>
        <text x="300" y="198" fill="#ff8aa0" font-size="12">e⁻ recoils</text>
        <path d="M300,120 A40,40 0 0 0 280,92" fill="none" stroke="#c5d4e4"/>
        <text x="304" y="108" fill="#c5d4e4" font-size="11">θ</text>
      </svg>`,
      figCaption: "Photon scatters by θ; electron takes kinetic energy.",
      opts: [
        "$\\lambda'-\\lambda=\\frac{h}{m_ec}(1-\\cos\\theta)\\ge 0$",
        "For $\\theta=180^{\\circ}$ the wavelength shift is $2h/(m_ec)$",
        "The electron can scatter at $\\theta=0$ with finite KE while the photon goes undeviated",
        "Energy and momentum are both conserved; a strictly free electron cannot absorb the photon completely"
      ],
      ans: [0, 1, 3],
      sol: "Compton formula (A,B). Complete absorption by a free electron cannot conserve both $E$ and $p$ (D). A photon that continues at $\\theta=0$ has $\\Delta\\lambda=0$, so the electron KE is 0 (C false).",
      tags: ["compton"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF2-08", n: 8, lane: "optics", sub: "single-slit", type: "MCQ", marks: 2, diff: "apex",
      stem: "Far-field intensity from a single slit of width $a$ is shown. The first minimum on either side of the centre obeys",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="230" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="200" x2="430" y2="200" stroke="#8aa0b5"/>
        <line x1="230" y1="200" x2="230" y2="24" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <path d="M40,198 C80,196 110,190 140,200 C170,40 200,40 230,40 C260,40 290,40 320,200 C350,190 380,196 430,198" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="222" y="34" fill="#e6edf3" font-size="11">I_0</text>
        <text x="140" y="216" fill="#e3bd6e" font-size="11">−θ₁</text>
        <text x="300" y="216" fill="#e3bd6e" font-size="11">+θ₁</text>
        <text x="210" y="216" fill="#b6c2cf" font-size="11">θ=0</text>
      </svg>`,
      figCaption: "Central maximum twice as wide as secondary peaks.",
      opts: [
        "$a\\sin\\theta_1=\\lambda/2$",
        "$a\\sin\\theta_1=\\lambda$",
        "$a\\sin\\theta_1=2\\lambda$",
        "$a\\sin\\theta_1=3\\lambda/2$"
      ],
      ans: 1,
      sol: "Single-slit minima: $a\\sin\\theta=m\\lambda$, $m=\\pm1,\\pm2,\\ldots$. First minimum is $m=1$, not the double-slit bright-fringe condition $\\lambda/2$.",
      tags: ["diffraction"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-09", n: 9, lane: "nuclear", sub: "decay", type: "NAT", marks: 2, diff: "apex",
      stem: "Two radioactive samples start with the same $N_0$. The figure shows $\\ln(N/N_0)$ vs $t$. The half-life of species $B$, in hours (integer), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="240" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="50" y1="40" x2="50" y2="210" stroke="#8aa0b5"/>
        <line x1="50" y1="40" x2="430" y2="40" stroke="#5a6a7a"/>
        <line x1="50" y1="40" x2="430" y2="210" stroke="#8aa0b5"/>
        <text x="8" y="48" fill="#e6edf3" font-size="11">ln(N/N₀)</text>
        <text x="400" y="230" fill="#e6edf3" font-size="12">t (h)</text>
        <line x1="50" y1="40" x2="210" y2="210" stroke="#7ec8ff" stroke-width="2.2"/>
        <line x1="50" y1="40" x2="370" y2="210" stroke="#e3bd6e" stroke-width="2.2"/>
        <text x="150" y="150" fill="#7ec8ff" font-size="12">A</text>
        <text x="280" y="130" fill="#e3bd6e" font-size="12">B</text>
        <line x1="50" y1="158" x2="430" y2="158" stroke="#ff8aa0" stroke-dasharray="4 3"/>
        <text x="400" y="154" fill="#ff8aa0" font-size="10">−ln2</text>
        <line x1="162" y1="40" x2="162" y2="210" stroke="#5a6a7a" stroke-dasharray="2 2"/>
        <line x1="258" y1="40" x2="258" y2="210" stroke="#5a6a7a" stroke-dasharray="2 2"/>
        <text x="150" y="226" fill="#b6c2cf" font-size="10">2</text>
        <text x="248" y="226" fill="#e3bd6e" font-size="10">4</text>
      </svg>`,
      figCaption: "Straight lines: exponential decay. Half-life when ln(N/N₀)=−ln2.",
      opts: [],
      ans: "3.8 to 4.2",
      sol: "At half-life, $\\ln(N/N_0)=-\\ln 2$. Line B crosses that horizontal at $t=4\\,\\mathrm{h}$. (A is steeper: $t_{1/2}(A)=2\\,\\mathrm{h}$.)",
      tags: ["decay"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF2-10", n: 10, lane: "em", sub: "cyclotron", type: "MCQ", marks: 2, diff: "apex",
      stem: "A charged particle moves in uniform $\\mathbf{B}$ directed out of the page. The trajectory in the figure is a circle of radius $R$. If $|q|$, $m$ and $B$ are fixed, the kinetic energy is proportional to",
      figSvg: `<svg viewBox="0 0 400 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="400" height="230" fill="#0b1118" stroke="#2a3a4c"/>
        <circle cx="200" cy="120" r="70" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <circle cx="200" cy="120" r="3" fill="#e3bd6e"/>
        <line x1="200" y1="120" x2="270" y2="120" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="226" y="112" fill="#e3bd6e" font-size="12">R</text>
        <polygon points="268,88 278,80 272,96" fill="#7ec8ff"/>
        <text x="282" y="86" fill="#7ec8ff" font-size="12">v</text>
        <text x="188" y="108" fill="#c5d4e4" font-size="16">⊙</text>
        <text x="210" y="108" fill="#c5d4e4" font-size="11">B</text>
        <text x="200" y="24" fill="#e6edf3" font-size="13" text-anchor="middle">uniform B (out)</text>
      </svg>`,
      figCaption: "Non-relativistic cyclotron motion in the plane perpendicular to B.",
      opts: ["$R$", "$R^2$", "$1/R$", "$1/R^2$"],
      ans: 1,
      sol: "$R=mv/(|q|B)\\Rightarrow v\\propto R$, $K=\\frac12 mv^2\\propto R^2$. (Relativistic cyclotron frequency drops; here non-rel.)",
      tags: ["cyclotron"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF2-11", n: 11, lane: "thermo", sub: "otto", type: "MSQ", marks: 2, diff: "apex",
      stem: "An ideal Otto cycle is drawn on the $P$–$V$ plane. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="440" height="250" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="50" y1="220" x2="410" y2="220" stroke="#8aa0b5"/>
        <line x1="50" y1="220" x2="50" y2="24" stroke="#8aa0b5"/>
        <text x="18" y="30" fill="#e6edf3" font-size="12">P</text>
        <text x="400" y="244" fill="#e6edf3" font-size="12">V</text>
        <path d="M280,190 C230,160 170,120 130,80" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <line x1="130" y1="80" x2="130" y2="40" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="M130,40 C190,55 240,75 280,100" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <line x1="280" y1="100" x2="280" y2="190" stroke="#e3bd6e" stroke-width="2.2"/>
        <text x="148" y="150" fill="#7ec8ff" font-size="11">adiabatic</text>
        <text x="136" y="58" fill="#e3bd6e" font-size="11">isochoric Q_in</text>
        <text x="200" y="68" fill="#7ec8ff" font-size="11">adiabatic</text>
        <text x="286" y="150" fill="#e3bd6e" font-size="11">isochoric Q_out</text>
        <circle cx="280" cy="190" r="3.5" fill="#ff8aa0"/><text x="288" y="206" fill="#ff8aa0" font-size="11">1</text>
        <circle cx="130" cy="80" r="3.5" fill="#ff8aa0"/><text x="108" y="86" fill="#ff8aa0" font-size="11">2</text>
        <circle cx="130" cy="40" r="3.5" fill="#ff8aa0"/><text x="108" y="44" fill="#ff8aa0" font-size="11">3</text>
        <circle cx="280" cy="100" r="3.5" fill="#ff8aa0"/><text x="288" y="96" fill="#ff8aa0" font-size="11">4</text>
        <text x="118" y="232" fill="#b6c2cf" font-size="10">V_min</text>
        <text x="268" y="232" fill="#b6c2cf" font-size="10">V_max</text>
      </svg>`,
      figCaption: "Otto: 1→2 adiabatic compression, 2→3 isochoric heat in, 3→4 adiabatic expansion, 4→1 isochoric heat out.",
      opts: [
        "Heat addition $2\\to3$ is at constant volume",
        "Efficiency is $1-r^{1-\\gamma}$ with compression ratio $r=V_{\\max}/V_{\\min}$",
        "The working fluid is modelled as exchanging heat with a single reservoir at one temperature",
        "Net work equals the enclosed area"
      ],
      ans: [0, 1, 3],
      sol: "Otto heat-in/out are isochores (A). $\\eta=1-r^{1-\\gamma}=1-(V_{\\min}/V_{\\max})^{\\gamma-1}$ (B). It is not a Carnot one-reservoir fantasy (C false). $W=$ area (D).",
      tags: ["otto"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF2-12", n: 12, lane: "optics", sub: "brewster", type: "MCQ", marks: 2, diff: "apex",
      stem: "Unpolarised light in air ($n=1$) hits glass ($n=1.50$) at Brewster’s angle. In the figure, the reflected ray is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect width="460" height="240" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="140" x2="420" y2="140" stroke="#8aa0b5" stroke-width="2"/>
        <text x="340" y="134" fill="#b6c2cf" font-size="11">air–glass</text>
        <line x1="220" y1="30" x2="220" y2="220" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <path d="M80,50 L220,140" stroke="#7ec8ff" stroke-width="2.2"/>
        <path d="M220,140 L360,50" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="M220,140 L280,210" stroke="#9ad7a8" stroke-width="2"/>
        <text x="90" y="48" fill="#7ec8ff" font-size="12">incident</text>
        <text x="300" y="48" fill="#e3bd6e" font-size="12">reflected</text>
        <text x="286" y="222" fill="#9ad7a8" font-size="12">refracted</text>
        <text x="228" y="100" fill="#c5d4e4" font-size="11">i_B</text>
        <text x="248" y="168" fill="#c5d4e4" font-size="11">r</text>
        <text x="40" y="24" fill="#e6edf3" font-size="12">Brewster: reflected ⊥ refracted</text>
      </svg>`,
      figCaption: "i_B + r = 90°. tan i_B = n_g/n_air.",
      opts: [
        "unpolarised",
        "polarised parallel to the plane of incidence (p)",
        "polarised perpendicular to the plane of incidence (s)",
        "circularly polarised"
      ],
      ans: 2,
      sol: "At Brewster, $i_B=\\arctan(1.50)\\approx56^{\\circ}$. The reflected beam is purely s-polarised (E perpendicular to the plane of incidence). p-component is absent in reflection.",
      tags: ["brewster"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
