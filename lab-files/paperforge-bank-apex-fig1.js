/* PAPERFORGE — APEX FIG I · GATE/CSIR-level FIGURE set 1
   Original problems (not PYQ copies). Figures are inline SVG.
   Competitive sting: graph-reading, linked concepts, MSQ traps. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-1"] = {
  id: "pf-apex-fig-1",
  label: "APEX FIGURES I — GATE sting (graphs & diagrams · 12 Q)",
  series: "APEX-FIG",
  stage: "F1",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set. Existing Legion/Oracle banks are tagged EASY PRACTICE.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF1-01", n: 1, lane: "quantum", sub: "infinite-well", type: "MCQ", marks: 2, diff: "apex",
      stem: "A particle is in the $n=2$ eigenstate of the infinite well $0\\le x\\le L$. The figure shows $|\\psi_2(x)|^2$. The probability of finding the particle in $0\\le x\\le L/2$ is",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="22" fill="#e6edf3" font-size="13" text-anchor="middle">|ψ₂(x)|²  ·  infinite well</text>
        <line x1="56" y1="190" x2="400" y2="190" stroke="#8aa0b5" stroke-width="1.4"/>
        <line x1="56" y1="190" x2="56" y2="40" stroke="#8aa0b5" stroke-width="1.4"/>
        <path d="M56,190 C90,40 130,40 164,190 C198,40 238,40 272,190" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="164" y1="190" x2="164" y2="48" stroke="#e3bd6e" stroke-dasharray="4 3" stroke-width="1.2"/>
        <text x="52" y="205" fill="#b6c2cf" font-size="11">0</text>
        <text x="158" y="205" fill="#e3bd6e" font-size="11">L/2</text>
        <text x="390" y="205" fill="#b6c2cf" font-size="11">L</text>
        <text x="64" y="52" fill="#7ec8ff" font-size="11">|ψ|²</text>
      </svg>`,
      figCaption: "Two equal lobes; a node of ψ₂ sits at x = L/2.",
      opts: ["$0$", "$1/4$", "$1/2$", "$1/\\sqrt{2}$"],
      ans: 2,
      sol: "$\\psi_2\\propto\\sin(2\\pi x/L)$ has a node at $L/2$, but $|\\psi_2|^2$ is even about $L/2$ with two identical lobes, so each half-well carries probability $1/2$. The node does not put probability $0$ on a finite interval.",
      tags: ["infinite-well","probability"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-02", n: 2, lane: "electronics", sub: "rc", type: "NAT", marks: 2, diff: "apex",
      stem: "The capacitor in a series $RC$ circuit is charging from $0$ toward $V_0=5.00\\,\\mathrm{V}$. The graph marks the instant when $V_C=3.16\\,\\mathrm{V}$. That instant is $t=2.00\\,\\mathrm{ms}$. The time constant $RC$, in milliseconds (two decimals), is",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">V_C(t)  charging</text>
        <line x1="50" y1="200" x2="410" y2="200" stroke="#8aa0b5"/>
        <line x1="50" y1="200" x2="50" y2="28" stroke="#8aa0b5"/>
        <line x1="50" y1="52" x2="410" y2="52" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="16" y="56" fill="#b6c2cf" font-size="11">5 V</text>
        <path d="M50,200 C90,120 140,80 220,62 C300,48 380,46 410,44" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="128" y1="200" x2="128" y2="108" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="128" cy="108" r="4" fill="#e3bd6e"/>
        <text x="134" y="102" fill="#e3bd6e" font-size="11">3.16 V</text>
        <text x="114" y="216" fill="#e3bd6e" font-size="11">2.00 ms</text>
        <text x="400" y="216" fill="#b6c2cf" font-size="11">t</text>
      </svg>`,
      figCaption: "1−e^{−1} ≈ 0.632, and 0.632×5.00 V = 3.16 V.",
      opts: [],
      ans: "1.98 to 2.02",
      sol: "$V_C=V_0(1-e^{-t/RC})$. $3.16/5.00=0.632=1-e^{-1}$, hence $t=RC=2.00\\,\\mathrm{ms}$.",
      tags: ["rc","graph"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF1-03", n: 3, lane: "em", sub: "series-lcr", type: "MSQ", marks: 2, diff: "apex",
      stem: "A series $LCR$ circuit is driven by a sinusoidal source of fixed amplitude. The figure is $|I|(\\omega)$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">|I|(ω)  series LCR</text>
        <line x1="48" y1="200" x2="410" y2="200" stroke="#8aa0b5"/>
        <line x1="48" y1="200" x2="48" y2="30" stroke="#8aa0b5"/>
        <path d="M48,188 C120,180 170,40 230,40 C290,40 340,180 410,190" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="230" y1="200" x2="230" y2="40" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="188" y1="120" x2="188" y2="200" stroke="#9ad7a8" stroke-dasharray="2 2"/>
        <line x1="272" y1="120" x2="272" y2="200" stroke="#9ad7a8" stroke-dasharray="2 2"/>
        <text x="218" y="216" fill="#e3bd6e" font-size="11">ω₀</text>
        <text x="168" y="216" fill="#9ad7a8" font-size="10">ω₁</text>
        <text x="268" y="216" fill="#9ad7a8" font-size="10">ω₂</text>
        <text x="54" y="44" fill="#7ec8ff" font-size="11">|I|</text>
      </svg>`,
      figCaption: "ω₁ and ω₂ are the half-power frequencies.",
      opts: [
        "Resonance occurs at $\\omega_0=1/\\sqrt{LC}$",
        "The current lags the source for all $\\omega<\\omega_0$",
        "The $3\\,\\mathrm{dB}$ bandwidth is $\\omega_2-\\omega_1=R/L$",
        "At $\\omega_0$ the impedance is purely resistive and equal to $R$"
      ],
      ans: [0, 2, 3],
      sol: "Series resonance: $\\omega_0=1/\\sqrt{LC}$, $Z=R$ (D). Bandwidth $\\Delta\\omega=R/L$ (C). Below $\\omega_0$ the circuit is capacitive, so current LEADS, not lags (B false).",
      tags: ["lcr","resonance","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF1-04", n: 4, lane: "thermo", sub: "maxwell", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows Maxwell speed distributions $f(v)$ for the same ideal gas at two temperatures. If the most probable speeds satisfy $v_{p,B}/v_{p,A}=\\sqrt{2}$, then $T_B/T_A$ is",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Maxwell f(v)</text>
        <line x1="48" y1="200" x2="410" y2="200" stroke="#8aa0b5"/>
        <line x1="48" y1="200" x2="48" y2="32" stroke="#8aa0b5"/>
        <path d="M48,200 C90,40 140,36 180,90 C230,160 300,198 400,200" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <path d="M48,200 C110,90 180,70 250,110 C320,160 370,195 410,200" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <text x="150" y="70" fill="#7ec8ff" font-size="12">A</text>
        <text x="268" y="88" fill="#e3bd6e" font-size="12">B</text>
        <text x="400" y="216" fill="#b6c2cf" font-size="11">v</text>
      </svg>`,
      figCaption: "Curve B is broader and lower — the hotter gas.",
      opts: ["$1/2$", "$1/\\sqrt{2}$", "$\\sqrt{2}$", "$2$"],
      ans: 3,
      sol: "$v_p=\\sqrt{2k_BT/m}\\propto\\sqrt{T}$. Ratio $\\sqrt{2}$ in $v_p$ means $T_B/T_A=2$. The broader, right-shifted curve is the hotter one.",
      tags: ["maxwell","graph"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-05", n: 5, lane: "electronics", sub: "opamp", type: "NAT", marks: 2, diff: "apex",
      stem: "The op-amp is ideal. Find $|V_{out}|$ in volts (one decimal place).",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <polygon points="160,40 160,190 310,115" fill="none" stroke="#c5d4e4" stroke-width="2"/>
        <line x1="40" y1="70" x2="160" y2="70" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="40" y1="160" x2="160" y2="160" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="310" y1="115" x2="430" y2="115" stroke="#7ec8ff" stroke-width="2"/>
        <path d="M210,70 L210,28 L310,28 L310,115" fill="none" stroke="#e3bd6e" stroke-width="1.8"/>
        <text x="48" y="62" fill="#e6edf3" font-size="12">v_in = 0.40 V</text>
        <text x="88" y="88" fill="#b6c2cf" font-size="11">R₁ = 2.0 kΩ</text>
        <text x="222" y="22" fill="#e3bd6e" font-size="11">R_f = 10 kΩ</text>
        <text x="148" y="66" fill="#9ad7a8" font-size="14">−</text>
        <text x="148" y="168" fill="#9ad7a8" font-size="14">+</text>
        <line x1="40" y1="160" x2="40" y2="200" stroke="#8aa0b5"/>
        <line x1="28" y1="200" x2="52" y2="200" stroke="#8aa0b5"/>
        <text x="336" y="108" fill="#e6edf3" font-size="12">v_out</text>
      </svg>`,
      figCaption: "Inverting amplifier; + input grounded.",
      opts: [],
      ans: "1.9 to 2.1",
      sol: "$v_{out}=-(R_f/R_1)v_{in}=-(10/2)\\times0.40=-2.0\\,\\mathrm{V}$, so $|v_{out}|=2.0$.",
      tags: ["opamp"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF1-06", n: 6, lane: "em", sub: "gauss", type: "MCQ", marks: 2, diff: "apex",
      stem: "An infinite thin sheet carries uniform surface charge $\\sigma>0$. The Gaussian pillbox in the figure has one cap above the sheet and one below, each of area $A$. The magnitude of $\\mathbf{E}$ just off the sheet is",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="115" x2="400" y2="115" stroke="#e3bd6e" stroke-width="3"/>
        <text x="300" y="108" fill="#e3bd6e" font-size="12">σ</text>
        <rect x="150" y="70" width="140" height="90" fill="none" stroke="#7ec8ff" stroke-dasharray="5 3" stroke-width="1.6"/>
        <text x="198" y="64" fill="#7ec8ff" font-size="11">pillbox</text>
        <path d="M220,70 L220,48" stroke="#9ad7a8" stroke-width="1.6" marker-end="url(#a)"/>
        <path d="M220,160 L220,182" stroke="#9ad7a8" stroke-width="1.6"/>
        <text x="226" y="50" fill="#9ad7a8" font-size="12">E</text>
        <text x="226" y="196" fill="#9ad7a8" font-size="12">E</text>
        <defs><marker id="a" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#9ad7a8"/></marker></defs>
      </svg>`,
      figCaption: "Symmetry: equal flux out of both caps; wall flux is zero.",
      opts: ["$0$", "$\\sigma/(2\\varepsilon_0)$", "$\\sigma/\\varepsilon_0$", "$\\sigma A/\\varepsilon_0$"],
      ans: 1,
      sol: "Flux $=2EA=Q_{enc}/\\varepsilon_0=\\sigma A/\\varepsilon_0\\Rightarrow E=\\sigma/(2\\varepsilon_0)$. Do not confuse with the conductor-surface result $\\sigma/\\varepsilon_0$.",
      tags: ["gauss","sheet"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-07", n: 7, lane: "solid", sub: "crystal", type: "MCQ", marks: 2, diff: "apex",
      stem: "A simple-cubic lattice of constant $a$ is shown with the shaded lattice plane. The Miller indices of that plane and the corresponding interplanar spacing $d$ are",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <g transform="translate(90,40)" fill="none" stroke="#8aa0b5" stroke-width="1.4">
          <path d="M0,140 L0,20 L80,0 L80,120 Z"/>
          <path d="M80,0 L200,40 L200,160 L80,120"/>
          <path d="M0,140 L120,180 L200,160"/>
          <path d="M0,20 L120,60 L200,40"/>
        </g>
        <polygon points="90,160 170,140 290,180 210,200" fill="rgba(126,200,255,0.28)" stroke="#7ec8ff" stroke-width="2"/>
        <text x="220" y="28" fill="#e6edf3" font-size="13" text-anchor="middle">simple cubic · shaded plane</text>
        <text x="40" y="168" fill="#b6c2cf" font-size="11">a</text>
      </svg>`,
      figCaption: "Plane cuts the front-left vertical face along a face diagonal: (110).",
      opts: [
        "$(100)$, $d=a$",
        "$(110)$, $d=a/\\sqrt{2}$",
        "$(111)$, $d=a/\\sqrt{3}$",
        "$(210)$, $d=a/\\sqrt{5}$"
      ],
      ans: 1,
      sol: "The shaded plane is a (110) face-diagonal plane. For cubic, $d_{hkl}=a/\\sqrt{h^2+k^2+l^2}=a/\\sqrt{2}$.",
      tags: ["miller","cubic"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-08", n: 8, lane: "electronics", sub: "diode", type: "MSQ", marks: 2, diff: "apex",
      stem: "A silicon diode is biased from a $5.0\\,\\mathrm{V}$ source through $1.0\\,\\mathrm{k}\\Omega$. The figure shows the diode $I$–$V$ curve and the load line. Which statement(s) is/are CORRECT about the operating point $Q$?",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="50" y1="200" x2="410" y2="200" stroke="#8aa0b5"/>
        <line x1="50" y1="200" x2="50" y2="28" stroke="#8aa0b5"/>
        <path d="M50,200 L140,198 C170,190 190,80 250,50 C300,32 380,28 410,26" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="50" y1="48" x2="300" y2="200" stroke="#e3bd6e" stroke-width="1.8"/>
        <circle cx="168" cy="128" r="5" fill="#ff8aa0"/>
        <text x="176" y="124" fill="#ff8aa0" font-size="12">Q</text>
        <text x="292" y="216" fill="#e3bd6e" font-size="11">5 V</text>
        <text x="16" y="52" fill="#e3bd6e" font-size="11">5 mA</text>
        <text x="400" y="216" fill="#b6c2cf" font-size="11">V</text>
        <text x="58" y="40" fill="#7ec8ff" font-size="11">I</text>
      </svg>`,
      figCaption: "Load line from (5 V, 0) to (0, 5 mA).",
      opts: [
        "The load line intercepts are consistent with $E=5\\,\\mathrm{V}$ and $R=1\\,\\mathrm{k}\\Omega$",
        "At $Q$, $I\\approx 4.3\\,\\mathrm{mA}$ if $V_D\\approx 0.7\\,\\mathrm{V}$",
        "The diode is reverse biased at $Q$",
        "Power in the resistor is $I^2 R$ using the $Q$-point current"
      ],
      ans: [0, 1, 3],
      sol: "Open-circuit intercept $E/R=5\\,\\mathrm{V}/1\\,\\mathrm{k}\\Omega=5\\,\\mathrm{mA}$ (A). $I=(5-0.7)/1000=4.3\\,\\mathrm{mA}$ (B). $Q$ is in forward bias (C false). Resistor dissipation is $I_Q^2 R$ (D).",
      tags: ["diode","load-line"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF1-09", n: 9, lane: "quantum", sub: "h-atom", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the hydrogen term diagram (spin ignored). A photon for the marked transition $n=3\\to n=2$ has energy (in eV, use $13.6\\,\\mathrm{eV}$)",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="80" y1="200" x2="360" y2="200" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="80" y1="120" x2="360" y2="120" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="80" y1="70" x2="360" y2="70" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="80" y1="40" x2="360" y2="40" stroke="#5a6a7a" stroke-width="1"/>
        <text x="368" y="204" fill="#b6c2cf" font-size="12">n=1</text>
        <text x="368" y="124" fill="#b6c2cf" font-size="12">n=2</text>
        <text x="368" y="74" fill="#e3bd6e" font-size="12">n=3</text>
        <text x="368" y="44" fill="#b6c2cf" font-size="11">∞</text>
        <path d="M220,70 L220,120" stroke="#e3bd6e" stroke-width="2"/>
        <polygon points="214,112 220,122 226,112" fill="#e3bd6e"/>
        <text x="80" y="24" fill="#e6edf3" font-size="13">H levels  (not to scale)</text>
      </svg>`,
      figCaption: "Balmer α: 3 → 2.",
      opts: ["$1.89$", "$3.40$", "$10.2$", "$12.1$"],
      ans: 0,
      sol: "$E=13.6(1/4-1/9)=13.6\\times(5/36)=1.89\\,\\mathrm{eV}$. $10.2\\,\\mathrm{eV}$ is Lyman $\\alpha$ ($2\\to1$); $12.1\\,\\mathrm{eV}$ is $3\\to1$.",
      tags: ["hydrogen","balmer"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-10", n: 10, lane: "em", sub: "waves", type: "MCQ", marks: 2, diff: "apex",
      stem: "A string of length $L$ fixed at both ends supports the standing wave in the figure. If the wave speed is $v$, the frequency of this mode is",
      figSvg: `<svg viewBox="0 0 440 200" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="198" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="20" x2="40" y2="180" stroke="#8aa0b5" stroke-width="3"/>
        <line x1="400" y1="20" x2="400" y2="180" stroke="#8aa0b5" stroke-width="3"/>
        <path d="M40,100 C100,20 160,20 220,100 C280,180 340,180 400,100" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="210" y="24" fill="#e6edf3" font-size="13" text-anchor="middle">fixed–fixed string</text>
        <text x="210" y="190" fill="#b6c2cf" font-size="11" text-anchor="middle">L</text>
      </svg>`,
      figCaption: "Two loops: the $n=2$ harmonic.",
      opts: ["$v/(2L)$", "$v/L$", "$3v/(2L)$", "$2v/L$"],
      ans: 1,
      sol: "Two loops $\\Rightarrow n=2$, $\\lambda=L$, $f=v/\\lambda=v/L$. The fundamental is $v/(2L)$.",
      tags: ["standing-wave"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF1-11", n: 11, lane: "solid", sub: "bands", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is a sketch of $E(k)$ for a 1D nearly-free-electron metal near a Brillouin-zone boundary. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="200" x2="410" y2="200" stroke="#8aa0b5"/>
        <line x1="220" y1="200" x2="220" y2="30" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <path d="M50,190 Q140,160 210,90" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <path d="M230,70 Q300,40 400,28" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="226" y="216" fill="#e3bd6e" font-size="11">π/a</text>
        <text x="48" y="40" fill="#e6edf3" font-size="12">E</text>
        <text x="200" y="84" fill="#ff8aa0" font-size="11">gap</text>
      </svg>`,
      figCaption: "Gap opens at the zone edge $k=\\pi/a$.",
      opts: [
        "The gap is of order the Fourier component $|U_G|$ of the lattice potential",
        "Group velocity $dE/\\hbar dk$ vanishes at the zone edge in this sketch",
        "The lower branch is a hole-like band only if it is completely filled",
        "Electrons at the zone-edge minimum of the upper branch have negative effective mass"
      ],
      ans: [0, 1],
      sol: "NFE: gap $\\approx 2|U_G|$ (A). The plotted $E(k)$ is flat at $\\pi/a$, so $v_g=0$ (B). Hole-like behaviour is about curvature/filling of the LOWER band near its top, not a blanket 'only if filled' (C overstated). Upper-branch minimum has $m^*>0$ (D false).",
      tags: ["solid","nfe","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF1-12", n: 12, lane: "classical", sub: "central", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the effective potential $V_{\\mathrm{eff}}(r)=L^2/(2mr^2)-k/r$ for a Kepler problem, with a circular-orbit radius $r_c$ marked. A small radial perturbation about $r_c$ oscillates at angular frequency $\\omega$. Then $\\omega/\\Omega$, where $\\Omega$ is the orbital angular speed of the circular motion, is",
      figSvg: `<svg viewBox="0 0 440 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <line x1="40" y1="120" x2="420" y2="120" stroke="#5a6a7a"/>
        <line x1="40" y1="210" x2="40" y2="20" stroke="#8aa0b5"/>
        <path d="M50,30 C70,200 120,200 180,150 C250,90 340,100 410,110" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="188" y1="210" x2="188" y2="148" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="188" cy="148" r="4" fill="#e3bd6e"/>
        <text x="196" y="144" fill="#e3bd6e" font-size="12">r_c</text>
        <text x="48" y="28" fill="#e6edf3" font-size="12">V_eff</text>
        <text x="400" y="222" fill="#b6c2cf" font-size="11">r</text>
      </svg>`,
      figCaption: "Minimum of V_eff is the circular orbit.",
      opts: ["$1/2$", "$1$", "$\\sqrt{2}$", "$2$"],
      ans: 1,
      sol: "For $V=-k/r$ the radial epicycle frequency equals the orbital frequency: closed $1:1$ ellipses (Bertrand). $\\omega=\\Omega$, so the ratio is $1$. ($\\sqrt{2}$ is the 3D isotropic oscillator / harmonic $r^2$ well.)",
      tags: ["kepler","small-oscillation"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
