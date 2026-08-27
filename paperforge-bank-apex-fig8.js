/* PAPERFORGE — APEX FIG VIII · atomic spectra + mathematical physics
   Original problems (not PYQ copies). Curves COMPUTED from the functions:
   Moseley line, Legendre polynomials, Gaussian/erf, sinc, delta sequence,
   energy-momentum hyperbola. Targets the two lanes most under-weight
   in the figure banks (atomic, math-phys) against GATE/CSIR weightage. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-8"] = {
  id: "pf-apex-fig-8",
  label: "APEX FIGURES VIII — GATE sting (atomic spectra · math-phys · 12 Q)",
  series: "APEX-FIG",
  stage: "F8",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 8. Twelve subtopics not used in Fig I-VII; rebalances the atomic and math-phys lanes.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF8-01", n: 1, lane: "atomic", sub: "vector-model", type: "MCQ", marks: 2, diff: "apex",
      stem: "The vector model of angular momentum is drawn for a state with $\\ell=2$. The vector $\\mathbf{L}$ precesses on a cone about the $z$ axis, and the figure marks its length and its maximum projection. The ratio $L_{z,\\mathrm{max}}/|\\mathbf{L}|$ is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">vector model, &#8467; = 2</text>
        <line x1="150" y1="222" x2="150" y2="40" stroke="#8aa0b5" stroke-width="1.4"/>
        <text x="138" y="36" fill="#b6c2cf" font-size="11">z</text>
        <line x1="150" y1="222" x2="150" y2="66" stroke="#9ad7a8" stroke-width="3"/>
        <text x="106" y="130" fill="#9ad7a8" font-size="11">L_z = 2&#8463;</text>
        <line x1="150" y1="222" x2="258" y2="66" stroke="#7ec8ff" stroke-width="2.6"/>
        <polygon points="250,74 262,60 254,80" fill="#7ec8ff"/>
        <text x="212" y="128" fill="#7ec8ff" font-size="11">|L|</text>
        <ellipse cx="204" cy="66" rx="54" ry="15" fill="none" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="M150,180 A46,46 0 0 1 178,152" fill="none" stroke="#e3bd6e" stroke-width="1.2"/>
        <text x="176" y="182" fill="#e3bd6e" font-size="11">&#952;</text>
        <text x="292" y="90" fill="#c5d4e4" font-size="10">|L| = &#8730;(&#8467;(&#8467;+1)) &#8463;</text>
        <text x="292" y="110" fill="#c5d4e4" font-size="10">L_z = m&#8463;, m = -2..+2</text>
        <text x="292" y="130" fill="#ff8aa0" font-size="10">L_z can never equal |L|</text>
        <circle cx="258" cy="66" r="3.5" fill="#7ec8ff"/>
      </svg>`,
      figCaption: "The cone never closes onto the z axis: that is space quantisation.",
      opts: [
        "$\\dfrac{2}{\\sqrt{6}}$",
        "$1$",
        "$\\dfrac{\\sqrt{6}}{2}$",
        "$\\dfrac{2}{3}$"
      ],
      ans: 0,
      sol: "$|\\mathbf{L}|=\\sqrt{\\ell(\\ell+1)}\\,\\hbar=\\sqrt{6}\\,\\hbar$ and $L_{z,\\mathrm{max}}=\\ell\\hbar=2\\hbar$, so the ratio is $2/\\sqrt6\\approx0.816<1$. It can never be $1$: if $\\mathbf{L}$ aligned exactly with $z$ then $L_x=L_y=0$ simultaneously, which the commutation relations forbid. Using $|\\mathbf{L}|=\\ell\\hbar$ is the classic error.",
      tags: ["space-quantisation","angular-momentum"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-02", n: 2, lane: "atomic", sub: "anomalous-zeeman", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows the splitting of the sodium D lines, $^{2}P_{3/2}$ and $^{2}P_{1/2}$ down to $^{2}S_{1/2}$, in a WEAK magnetic field. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 470 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">anomalous Zeeman effect (Na D lines)</text>
        <text x="76" y="40" fill="#b6c2cf" font-size="10">B = 0</text>
        <text x="300" y="40" fill="#b6c2cf" font-size="10">B &gt; 0 (weak)</text>
        <line x1="52" y1="62" x2="132" y2="62" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="12" y="66" fill="#7ec8ff" font-size="10">2P3/2</text>
        <line x1="52" y1="112" x2="132" y2="112" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="12" y="116" fill="#7ec8ff" font-size="10">2P1/2</text>
        <line x1="52" y1="204" x2="132" y2="204" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="12" y="208" fill="#7ec8ff" font-size="10">2S1/2</text>
        <g stroke="#e3bd6e" stroke-width="2">
          <line x1="212" y1="44" x2="292" y2="44"/><line x1="212" y1="56" x2="292" y2="56"/>
          <line x1="212" y1="68" x2="292" y2="68"/><line x1="212" y1="80" x2="292" y2="80"/>
        </g>
        <text x="300" y="48" fill="#e3bd6e" font-size="9">m_J = +3/2 .. -3/2  (4)</text>
        <g stroke="#9ad7a8" stroke-width="2">
          <line x1="212" y1="106" x2="292" y2="106"/><line x1="212" y1="120" x2="292" y2="120"/>
        </g>
        <text x="300" y="112" fill="#9ad7a8" font-size="9">m_J = &#177;1/2  (2)</text>
        <g stroke="#ff8aa0" stroke-width="2">
          <line x1="212" y1="196" x2="292" y2="196"/><line x1="212" y1="212" x2="292" y2="212"/>
        </g>
        <text x="300" y="204" fill="#ff8aa0" font-size="9">m_J = &#177;1/2  (2)</text>
        <line x1="132" y1="62" x2="212" y2="44" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="132" y1="62" x2="212" y2="80" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="132" y1="112" x2="212" y2="106" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="132" y1="112" x2="212" y2="120" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="132" y1="204" x2="212" y2="196" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="132" y1="204" x2="212" y2="212" stroke="#5a6a7a" stroke-dasharray="3 2"/>
      </svg>`,
      figCaption: "Each level splits into 2J+1 sublevels; the splittings of the two P levels differ.",
      opts: [
        "A level of total angular momentum $J$ splits into $2J+1$ equally spaced sublevels",
        "The splitting is governed by the Lande $g$ factor, which differs for $^{2}P_{3/2}$ and $^{2}P_{1/2}$",
        "The pattern is called anomalous because electron SPIN contributes with $g_s\\approx2$",
        "Because the ground state is $^{2}S_{1/2}$ with $L=0$, its Lande factor is $g=1$"
      ],
      ans: [0, 1, 2],
      sol: "Each $J$ gives $2J+1$ sublevels spaced by $g_J\\mu_BB$ (A). $g(^{2}P_{3/2})=4/3$ while $g(^{2}P_{1/2})=2/3$, so the two D lines split differently (B). The anomaly is precisely the spin $g$ factor of about $2$ (C). For $^{2}S_{1/2}$: $L=0$, $S=1/2$, $J=1/2$ gives $g_J=2$, NOT $1$ - a pure-spin state has $g=2$ (D false).",
      tags: ["lande-g","zeeman","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-03", n: 3, lane: "atomic", sub: "moseley", type: "MCQ", marks: 2, diff: "apex",
      stem: "The Moseley plot of $\\sqrt{\\nu}$ against atomic number $Z$ for characteristic $K_\\alpha$ X-rays is a straight line, as shown. The line extrapolates to zero not at $Z=0$ but at $Z=1$. This intercept is explained by",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Moseley plot: K&#945; X-rays</text>
        <line x1="62" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="196" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,164 66,162 71,160 75,159 80,157 84,155 88,153 93,151 97,149 102,147 106,146 110,144 115,142 119,140 124,138 128,136 132,134 137,133 141,131 146,129 150,127 154,125 159,123 163,121 168,120 172,118 176,116 181,114 185,112 190,110 194,108 198,107 203,105 207,103 212,101 216,99 220,97 225,95 229,94 234,92 238,90 242,88 247,86 251,84 256,82 260,81 264,79 269,77 273,75 278,73 282,71 286,69 291,68 295,66 300,64 304,62 308,60 313,58 317,56 322,55 326,53 330,51 335,49 339,47 344,45 348,43 352,42 357,40 361,38 366,36 370,34 374,32 379,30 383,29 388,27 392,25 396,23 401,21 405,19 410,17 414,16" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="146" cy="129" r="4.5" fill="#e3bd6e"/>
        <text x="146" y="119" fill="#e3bd6e" font-size="9" text-anchor="middle">Ca</text>
        <circle cx="230" cy="93" r="4.5" fill="#e3bd6e"/>
        <text x="230" y="83" fill="#e3bd6e" font-size="9" text-anchor="middle">Zn</text>
        <circle cx="313" cy="58" r="4.5" fill="#e3bd6e"/>
        <text x="313" y="48" fill="#e3bd6e" font-size="9" text-anchor="middle">Zr</text>
        <text x="300" y="80" fill="#ff8aa0" font-size="10">&#8730;&#957; &#8733; (Z - 1)</text>
        <text x="412" y="212" fill="#b6c2cf" font-size="11">Z</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">&#8730;&#957;</text>
      </svg>`,
      figCaption: "The straight line misses the origin: it crosses the axis near Z = 1.",
      opts: [
        "the finite mass of the nucleus",
        "screening of the nuclear charge by the one remaining $1s$ electron",
        "relativistic correction to the $K$ shell energy",
        "spin-orbit splitting of the $K_\\alpha$ line"
      ],
      ans: 1,
      sol: "For $K_\\alpha$ the transition occurs while ONE electron remains in the $1s$ shell, so the effective nuclear charge is $Z_{\\mathrm{eff}}=Z-1$ (screening constant $\\sigma=1$). Moseley's law $\\sqrt{\\nu}=a(Z-\\sigma)$ therefore intercepts at $Z=1$. Nuclear mass and relativity shift the line only slightly, and spin-orbit merely splits $K_{\\alpha 1}/K_{\\alpha 2}$.",
      tags: ["moseley","screening"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-04", n: 4, lane: "atomic", sub: "laser-levels", type: "MCQ", marks: 2, diff: "apex",
      stem: "The energy-level scheme of a laser is drawn. Level $2$ is metastable and level $1$ empties rapidly to the ground state. The essential requirement for sustained laser action indicated by this diagram is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">four-level laser scheme</text>
        <line x1="120" y1="52" x2="300" y2="52" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="308" y="56" fill="#7ec8ff" font-size="10">3 (pump band)</text>
        <line x1="120" y1="98" x2="300" y2="98" stroke="#9ad7a8" stroke-width="3"/>
        <text x="308" y="102" fill="#9ad7a8" font-size="10">2 metastable (upper)</text>
        <line x1="120" y1="168" x2="300" y2="168" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="308" y="172" fill="#e3bd6e" font-size="10">1 lower laser level</text>
        <line x1="120" y1="212" x2="300" y2="212" stroke="#c5d4e4" stroke-width="2.4"/>
        <text x="308" y="216" fill="#c5d4e4" font-size="10">0 ground</text>
        <line x1="150" y1="212" x2="150" y2="58" stroke="#ff8aa0" stroke-width="2"/>
        <polygon points="145,66 150,50 155,66" fill="#ff8aa0"/>
        <text x="98" y="140" fill="#ff8aa0" font-size="10">pump</text>
        <path d="M210,52 L210,96" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="3 2"/>
        <polygon points="206,88 210,98 214,88" fill="#5a6a7a"/>
        <text x="216" y="78" fill="#5a6a7a" font-size="9">fast decay</text>
        <line x1="256" y1="98" x2="256" y2="164" stroke="#7ec8ff" stroke-width="2.6"/>
        <polygon points="251,156 256,168 261,156" fill="#7ec8ff"/>
        <text x="262" y="136" fill="#7ec8ff" font-size="10">lasing</text>
        <path d="M180,168 L180,208" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="3 2"/>
        <polygon points="176,200 180,210 184,200" fill="#5a6a7a"/>
        <text x="120" y="192" fill="#5a6a7a" font-size="9">fast</text>
      </svg>`,
      figCaption: "Population must build up on level 2 while level 1 stays nearly empty.",
      opts: [
        "thermal equilibrium between levels $2$ and $1$",
        "equal populations of levels $2$ and $1$",
        "a level $1$ that is also metastable",
        "population inversion between levels $2$ and $1$"
      ],
      ans: 3,
      sol: "Net stimulated emission needs $N_2>N_1$: population inversion. In thermal equilibrium the Boltzmann factor guarantees $N_2<N_1$, so no gain (A false); equal populations give transparency, gain exactly zero (B false). A metastable LOWER level would bottleneck and kill the inversion (C false) - level 1 must drain fast, which is why four-level lasers outperform three-level ones.",
      tags: ["population-inversion","laser"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-05", n: 5, lane: "atomic", sub: "rotational-spectra", type: "NAT", marks: 2, diff: "apex",
      stem: "The pure rotational absorption spectrum of a rigid diatomic molecule is shown; the lines are equally spaced. Successive lines lie at $20,40,60,80,100\\,\\mathrm{cm^{-1}}$. The rotational constant $B$, in $\\mathrm{cm^{-1}}$ (integer), is",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rigid-rotor rotational spectrum</text>
        <line x1="46" y1="190" x2="436" y2="190" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="119" y1="64" x2="119" y2="190" stroke="#7ec8ff" stroke-width="2.6"/><text x="119" y="208" fill="#e3bd6e" font-size="9" text-anchor="middle">20</text><line x1="181" y1="64" x2="181" y2="190" stroke="#7ec8ff" stroke-width="2.6"/><text x="181" y="208" fill="#e3bd6e" font-size="9" text-anchor="middle">40</text><line x1="242" y1="64" x2="242" y2="190" stroke="#7ec8ff" stroke-width="2.6"/><text x="242" y="208" fill="#e3bd6e" font-size="9" text-anchor="middle">60</text><line x1="303" y1="64" x2="303" y2="190" stroke="#7ec8ff" stroke-width="2.6"/><text x="303" y="208" fill="#e3bd6e" font-size="9" text-anchor="middle">80</text><line x1="365" y1="64" x2="365" y2="190" stroke="#7ec8ff" stroke-width="2.6"/><text x="365" y="208" fill="#e3bd6e" font-size="9" text-anchor="middle">100</text>
        <line x1="119" y1="76" x2="181" y2="76" stroke="#ff8aa0" stroke-width="1.2"/>
        <text x="150" y="70" fill="#ff8aa0" font-size="10" text-anchor="middle">equal spacing</text>
        <text x="412" y="212" fill="#b6c2cf" font-size="10">cm&#8315;&#185;</text>
        <text x="26" y="52" fill="#b6c2cf" font-size="11">A</text>
      </svg>`,
      figCaption: "For a rigid rotor the line spacing is 2B, not B.",
      opts: [],
      ans: "9.5 to 10.5",
      sol: "Rigid-rotor levels are $F(J)=BJ(J+1)$ and the selection rule is $\\Delta J=+1$, so absorption lines fall at $2B(J+1)$: a comb of spacing $2B$. Here the spacing is $20\\,\\mathrm{cm^{-1}}$, hence $B=10\\,\\mathrm{cm^{-1}}$. Quoting $20$ mistakes the SPACING for $B$ itself.",
      tags: ["rigid-rotor","microwave"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-06", n: 6, lane: "atomic", sub: "fine-structure", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows how the $n=2$ level of hydrogen is progressively split: first by fine structure, then by the Lamb shift, then by hyperfine interaction. The interaction responsible for the LARGEST of these three splittings is",
      figSvg: `<svg viewBox="0 0 470 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">splitting hierarchy of hydrogen n = 2</text>
        <line x1="34" y1="130" x2="104" y2="130" stroke="#7ec8ff" stroke-width="2.6"/>
        <text x="44" y="122" fill="#7ec8ff" font-size="10">n = 2</text>
        <text x="30" y="164" fill="#b6c2cf" font-size="9">Bohr</text>
        <line x1="104" y1="130" x2="164" y2="92" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="104" y1="130" x2="164" y2="170" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="164" y1="92" x2="234" y2="92" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="176" y="84" fill="#e3bd6e" font-size="9">2p3/2</text>
        <line x1="164" y1="170" x2="234" y2="170" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="170" y="186" fill="#e3bd6e" font-size="9">2s1/2, 2p1/2</text>
        <text x="150" y="212" fill="#b6c2cf" font-size="9">fine structure</text>
        <line x1="234" y1="170" x2="296" y2="158" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="234" y1="170" x2="296" y2="180" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="296" y1="158" x2="356" y2="158" stroke="#9ad7a8" stroke-width="2.2"/>
        <text x="360" y="162" fill="#9ad7a8" font-size="9">2s1/2</text>
        <line x1="296" y1="180" x2="356" y2="180" stroke="#9ad7a8" stroke-width="2.2"/>
        <text x="360" y="184" fill="#9ad7a8" font-size="9">2p1/2</text>
        <text x="286" y="212" fill="#b6c2cf" font-size="9">Lamb shift</text>
        <line x1="356" y1="158" x2="400" y2="152" stroke="#5a6a7a" stroke-dasharray="2 2"/>
        <line x1="356" y1="158" x2="400" y2="166" stroke="#5a6a7a" stroke-dasharray="2 2"/>
        <line x1="400" y1="152" x2="438" y2="152" stroke="#ff8aa0" stroke-width="1.8"/>
        <line x1="400" y1="166" x2="438" y2="166" stroke="#ff8aa0" stroke-width="1.8"/>
        <text x="392" y="212" fill="#b6c2cf" font-size="9">hyperfine</text>
        <text x="234" y="42" fill="#c5d4e4" font-size="10" text-anchor="middle">each successive splitting is smaller</text>
      </svg>`,
      figCaption: "Splittings shrink from left to right across the diagram.",
      opts: [
        "hyperfine coupling to the proton spin",
        "the Lamb shift from vacuum fluctuations",
        "spin-orbit coupling plus the relativistic kinetic correction (fine structure)",
        "the Zeeman interaction with an external field"
      ],
      ans: 2,
      sol: "Fine structure is of order $\\alpha^2$ relative to the Bohr energy ($\\sim10^{-4}\\,\\mathrm{eV}$ at $n=2$), the Lamb shift is a QED correction roughly ten times smaller, and hyperfine structure is smaller again by the electron-to-proton mass ratio ($\\sim10^{-6}\\,\\mathrm{eV}$). No external field is applied, so the Zeeman term is absent entirely (D).",
      tags: ["fine-structure","lamb-shift"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-07", n: 7, lane: "mathphys", sub: "legendre", type: "MSQ", marks: 2, diff: "apex",
      stem: "The first four Legendre polynomials $P_0,P_1,P_2,P_3$ are plotted on $-1\\le x\\le1$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Legendre polynomials</text>
        <line x1="64" y1="120" x2="400" y2="120" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="232" y1="32" x2="232" y2="208" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M64,46 67,46 70,46 72,46 75,46 78,46 81,46 84,46 86,46 89,46 92,46 95,46 98,46 100,46 103,46 106,46 109,46 112,46 114,46 117,46 120,46 123,46 126,46 128,46 131,46 134,46 137,46 140,46 142,46 145,46 148,46 151,46 154,46 156,46 159,46 162,46 165,46 168,46 170,46 173,46 176,46 179,46 182,46 184,46 187,46 190,46 193,46 196,46 198,46 201,46 204,46 207,46 210,46 212,46 215,46 218,46 221,46 224,46 226,46 229,46 232,46 235,46 238,46 240,46 243,46 246,46 249,46 252,46 254,46 257,46 260,46 263,46 266,46 268,46 271,46 274,46 277,46 280,46 282,46 285,46 288,46 291,46 294,46 296,46 299,46 302,46 305,46 308,46 310,46 313,46 316,46 319,46 322,46 324,46 327,46 330,46 333,46 336,46 338,46 341,46 344,46 347,46 350,46 352,46 355,46 358,46 361,46 364,46 366,46 369,46 372,46 375,46 378,46 380,46 383,46 386,46 389,46 392,46 394,46 397,46 400,46" fill="none" stroke="#5a6a7a" stroke-width="2"/>
        <path d="M64,194 67,193 70,192 72,190 75,189 78,188 81,187 84,185 86,184 89,183 92,182 95,180 98,179 100,178 103,177 106,176 109,174 112,173 114,172 117,171 120,169 123,168 126,167 128,166 131,164 134,163 137,162 140,161 142,159 145,158 148,157 151,156 154,155 156,153 159,152 162,151 165,150 168,148 170,147 173,146 176,145 179,143 182,142 184,141 187,140 190,138 193,137 196,136 198,135 201,134 204,132 207,131 210,130 212,129 215,127 218,126 221,125 224,124 226,122 229,121 232,120 235,119 238,118 240,116 243,115 246,114 249,113 252,111 254,110 257,109 260,108 263,106 266,105 268,104 271,103 274,102 277,100 280,99 282,98 285,97 288,95 291,94 294,93 296,92 299,90 302,89 305,88 308,87 310,85 313,84 316,83 319,82 322,81 324,79 327,78 330,77 333,76 336,74 338,73 341,72 344,71 347,69 350,68 352,67 355,66 358,64 361,63 364,62 366,61 369,60 372,58 375,57 378,56 380,55 383,53 386,52 389,51 392,50 394,48 397,47 400,46" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <path d="M64,46 67,50 70,53 72,57 75,60 78,64 81,67 84,70 86,74 89,77 92,80 95,83 98,86 100,89 103,92 106,95 109,97 112,100 114,103 117,105 120,108 123,110 126,112 128,115 131,117 134,119 137,121 140,123 142,125 145,127 148,129 151,131 154,133 156,135 159,136 162,138 165,139 168,141 170,142 173,143 176,145 179,146 182,147 184,148 187,149 190,150 193,151 196,152 198,153 201,153 204,154 207,155 210,155 212,155 215,156 218,156 221,157 224,157 226,157 229,157 232,157 235,157 238,157 240,157 243,157 246,156 249,156 252,155 254,155 257,155 260,154 263,153 266,153 268,152 271,151 274,150 277,149 280,148 282,147 285,146 288,145 291,143 294,142 296,141 299,139 302,138 305,136 308,135 310,133 313,131 316,129 319,127 322,125 324,123 327,121 330,119 333,117 336,115 338,112 341,110 344,108 347,105 350,103 352,100 355,97 358,95 361,92 364,89 366,86 369,83 372,80 375,77 378,74 380,70 383,67 386,64 389,60 392,57 394,53 397,50 400,46" fill="none" stroke="#e3bd6e" stroke-width="2.1"/>
        <path d="M64,194 67,187 70,180 72,173 75,167 78,161 81,155 84,149 86,144 89,139 92,135 95,130 98,126 100,122 103,118 106,115 109,112 112,109 114,106 117,103 120,101 123,99 126,97 128,95 131,93 134,92 137,91 140,90 142,89 145,88 148,88 151,87 154,87 156,87 159,87 162,87 165,87 168,88 170,88 173,89 176,90 179,91 182,92 184,93 187,94 190,95 193,96 196,98 198,99 201,101 204,102 207,104 210,106 212,107 215,109 218,111 221,113 224,114 226,116 229,118 232,120 235,122 238,124 240,126 243,127 246,129 249,131 252,133 254,134 257,136 260,138 263,139 266,141 268,142 271,144 274,145 277,146 280,147 282,148 285,149 288,150 291,151 294,152 296,152 299,153 302,153 305,153 308,153 310,153 313,153 316,152 319,152 322,151 324,150 327,149 330,148 333,147 336,145 338,143 341,141 344,139 347,137 350,134 352,131 355,128 358,125 361,122 364,118 366,114 369,110 372,105 375,101 378,96 380,91 383,85 386,79 389,73 392,67 394,60 397,53 400,46" fill="none" stroke="#ff8aa0" stroke-width="2.1"/>
        <text x="140" y="38" fill="#5a6a7a" font-size="11" text-anchor="middle">P0</text>
        <text x="350" y="78" fill="#9ad7a8" font-size="11" text-anchor="middle">P1</text>
        <text x="216" y="173" fill="#e3bd6e" font-size="11" text-anchor="middle">P2</text>
        <text x="128" y="85" fill="#ff8aa0" font-size="11" text-anchor="middle">P3</text>
        <text x="64" y="138" fill="#b6c2cf" font-size="10" text-anchor="middle">-1</text>
        <text x="400" y="138" fill="#b6c2cf" font-size="10" text-anchor="middle">+1</text>
        <text x="232" y="138" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
      </svg>`,
      figCaption: "Every curve passes through the same point at x = +1.",
      opts: [
        "$P_n(1)=1$ for every $n$",
        "$P_n$ has exactly $n$ zeros in $(-1,1)$",
        "$P_n(-x)=(-1)^nP_n(x)$, so even $n$ gives even functions",
        "The set is orthonormal on $[-1,1]$, that is $\\displaystyle\\int_{-1}^{1}P_nP_m\\,dx=\\delta_{nm}$"
      ],
      ans: [0, 1, 2],
      sol: "Standard normalisation fixes $P_n(1)=1$ (A); $P_n$ is a degree-$n$ polynomial with $n$ real zeros inside the interval (B); parity alternates with $n$ (C). They are ORTHOGONAL but not orthonormal: $\\int_{-1}^{1}P_nP_m\\,dx=\\dfrac{2}{2n+1}\\delta_{nm}$, which equals $1$ only when $n=0$... and in fact equals $2$ there (D false).",
      tags: ["legendre","orthogonality","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-08", n: 8, lane: "mathphys", sub: "gaussian-erf", type: "NAT", marks: 2, diff: "apex",
      stem: "The normalised Gaussian $p(z)=\\dfrac{1}{\\sqrt{2\\pi}}e^{-z^2/2}$ is plotted, with the band $|z|\\le1$ shaded. The shaded area, expressed as a PERCENTAGE of the total area (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">standard normal distribution</text>
        <path d="M179,190 179,108 181,105 183,102 185,99 187,97 188,94 190,91 192,89 194,86 196,84 198,81 199,79 201,76 203,74 205,72 207,70 208,68 210,66 212,64 214,63 216,61 218,60 219,59 221,58 223,57 225,56 227,55 229,55 230,54 232,54 234,54 236,54 238,54 239,55 241,55 243,56 245,57 247,58 249,59 250,60 252,61 254,63 256,64 258,66 260,68 261,70 263,72 265,74 267,76 269,79 270,81 272,84 274,86 276,89 278,91 280,94 281,97 283,99 285,102 287,105 289,108 289,190 Z" fill="rgba(126,200,255,0.26)" stroke="none"/>
        <line x1="40" y1="190" x2="436" y2="190" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M48,190 50,190 53,189 55,189 57,189 60,189 62,189 64,189 67,189 69,189 71,188 74,188 76,188 78,188 81,187 83,187 85,187 88,186 90,186 92,185 94,185 97,184 99,183 101,183 104,182 106,181 108,180 111,179 113,178 115,177 118,176 120,174 122,173 125,172 127,170 129,168 132,166 134,164 136,162 139,160 141,158 143,156 146,153 148,151 150,148 153,145 155,142 157,139 160,136 162,133 164,130 167,126 169,123 171,120 174,116 176,113 178,109 181,106 183,102 185,99 188,95 190,92 192,89 194,85 197,82 199,79 201,76 204,73 206,71 208,68 211,66 213,64 215,62 218,60 220,58 222,57 225,56 227,55 229,54 232,54 234,54 236,54 239,54 241,55 243,56 246,57 248,58 250,60 253,62 255,64 257,66 260,68 262,71 264,73 267,76 269,79 271,82 274,85 276,89 278,92 280,95 283,99 285,102 287,106 290,109 292,113 294,116 297,120 299,123 301,126 304,130 306,133 308,136 311,139 313,142 315,145 318,148 320,151 322,153 325,156 327,158 329,160 332,162 334,164 336,166 339,168 341,170 343,172 346,173 348,174 350,176 353,177 355,178 357,179 360,180 362,181 364,182 367,183 369,183 371,184 374,185 376,185 378,186 380,186 383,187 385,187 387,187 390,188 392,188 394,188 397,188 399,189 401,189 404,189 406,189 408,189 411,189 413,189 415,189 418,190 420,190" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="179" y1="190" x2="179" y2="138" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="289" y1="190" x2="289" y2="138" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="234" y1="190" x2="234" y2="54" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="179" y="206" fill="#e3bd6e" font-size="11" text-anchor="middle">-&#963;</text>
        <text x="289" y="206" fill="#e3bd6e" font-size="11" text-anchor="middle">+&#963;</text>
        <text x="234" y="206" fill="#b6c2cf" font-size="11" text-anchor="middle">0</text>
        <text x="234" y="160" fill="#7ec8ff" font-size="11" text-anchor="middle">shaded</text>
        <text x="412" y="206" fill="#b6c2cf" font-size="11">z</text>
      </svg>`,
      figCaption: "Area within one standard deviation of the mean.",
      opts: [],
      ans: "68.0 to 68.5",
      sol: "The fraction is $\\mathrm{erf}\\!\\left(1/\\sqrt2\\right)=0.6827$, i.e. $68.3\\%$. The familiar sequence is $68.3\\%$ within $1\\sigma$, $95.4\\%$ within $2\\sigma$, $99.7\\%$ within $3\\sigma$. Quoting $95$ answers for $2\\sigma$ instead.",
      tags: ["gaussian","error-function"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-09", n: 9, lane: "mathphys", sub: "matrix-eigen", type: "MCQ", marks: 2, diff: "apex",
      stem: "The conic $\\mathbf{x}^{T}A\\,\\mathbf{x}=1$ for a real symmetric $2\\times2$ matrix $A$ is the ellipse drawn, whose principal axes lie along the coordinate axes with semi-axis $\\tfrac12$ along $x$ and $1$ along $y$. The eigenvalues of $A$ are",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">quadratic form x&#7488;Ax = 1</text>
        <line x1="130" y1="124" x2="326" y2="124" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="228" y1="-2" x2="228" y2="250" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M280,124 280,119 280,113 279,108 279,102 278,97 277,92 277,87 276,82 274,77 273,72 272,67 270,63 268,59 267,54 265,50 263,47 261,43 259,40 256,37 254,34 252,31 249,29 247,27 244,25 241,24 239,22 236,21 233,21 231,20 228,20 225,20 223,21 220,21 217,22 215,24 212,25 209,27 207,29 204,31 202,34 200,37 197,40 195,43 193,47 191,50 189,54 188,59 186,63 184,67 183,72 182,77 180,82 179,87 179,92 178,97 177,102 177,108 176,113 176,119 176,124 176,129 176,135 177,140 177,146 178,151 179,156 179,161 180,166 182,171 183,176 184,181 186,185 188,189 189,194 191,198 193,201 195,205 197,208 200,211 202,214 204,217 207,219 209,221 212,223 215,224 217,226 220,227 223,227 225,228 228,228 231,228 233,227 236,227 239,226 241,224 244,223 247,221 249,219 252,217 254,214 256,211 259,208 261,205 263,201 265,198 267,194 268,189 270,185 272,181 273,176 274,171 276,166 277,161 277,156 278,151 279,146 279,140 280,135 280,129 280,124 Z" fill="rgba(126,200,255,0.10)" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="228" y1="124" x2="280" y2="124" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="246" y="116" fill="#e3bd6e" font-size="11">1/2</text>
        <line x1="228" y1="124" x2="228" y2="20" stroke="#ff8aa0" stroke-width="2.4"/>
        <text x="234" y="38" fill="#ff8aa0" font-size="11">1</text>
        <text x="332" y="116" fill="#b6c2cf" font-size="11">x</text>
        <text x="236" y="-6" fill="#b6c2cf" font-size="11">y</text>
        <text x="230" y="234" fill="#c5d4e4" font-size="10" text-anchor="middle">semi-axis along an eigenvector is 1/&#8730;&#955;</text>
      </svg>`,
      figCaption: "Short axis along x, long axis along y.",
      opts: [
        "$\\lambda=2$ and $\\lambda=1$",
        "$\\lambda=4$ and $\\lambda=1$",
        "$\\lambda=\\tfrac12$ and $\\lambda=1$",
        "$\\lambda=\\tfrac14$ and $\\lambda=1$"
      ],
      ans: 1,
      sol: "In principal axes the form is $\\lambda_1x^2+\\lambda_2y^2=1$, so the semi-axis along each eigenvector is $1/\\sqrt{\\lambda}$. From $1/\\sqrt{\\lambda_1}=\\tfrac12$ we get $\\lambda_1=4$, and $1/\\sqrt{\\lambda_2}=1$ gives $\\lambda_2=1$. Reading the semi-axes directly AS the eigenvalues gives the trap $\\tfrac12,1$. Note the SHORT axis belongs to the LARGE eigenvalue.",
      tags: ["eigenvalues","quadratic-form"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-10", n: 10, lane: "mathphys", sub: "fourier-pair", type: "MCQ", marks: 2, diff: "apex",
      stem: "A rectangular pulse of duration $T$ has the sinc-shaped Fourier transform drawn, whose first zero sits at $f=1/T$. If the pulse duration is HALVED, the first zero moves to",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rect &#8596; sinc Fourier pair</text>
        <rect x="46" y="70" width="52" height="96" fill="rgba(227,189,110,0.20)" stroke="#e3bd6e" stroke-width="1.8"/>
        <text x="72" y="182" fill="#e3bd6e" font-size="10" text-anchor="middle">T</text>
        <text x="72" y="46" fill="#e3bd6e" font-size="10" text-anchor="middle">pulse</text>
        <line x1="140" y1="118" x2="436" y2="118" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M56,115 57,115 59,116 60,116 61,117 62,117 64,118 65,118 66,119 68,119 69,120 70,120 71,121 73,121 74,122 75,122 77,122 78,123 79,123 80,123 82,124 83,124 84,124 86,124 87,124 88,124 89,124 91,124 92,124 93,123 95,123 96,123 97,122 98,122 100,122 101,121 102,120 104,120 105,119 106,119 107,118 109,117 110,117 111,116 113,115 114,115 115,114 116,113 118,113 119,112 120,112 122,111 123,111 124,110 125,110 127,110 128,110 129,110 131,110 132,110 133,110 134,110 136,110 137,110 138,111 140,111 141,112 142,113 143,113 145,114 146,115 147,116 149,117 150,118 151,119 152,120 154,121 155,122 156,123 158,124 159,125 160,126 161,127 163,128 164,129 165,129 167,130 168,131 169,131 170,132 172,132 173,132 174,132 176,132 177,132 178,132 179,131 181,131 182,130 183,129 185,128 186,127 187,126 188,124 190,123 191,121 192,119 194,117 195,115 196,113 197,111 199,108 200,106 201,103 203,101 204,98 205,96 206,93 208,90 209,87 210,85 212,82 213,79 214,77 215,74 217,72 218,70 219,67 221,65 222,63 223,61 224,60 226,58 227,57 228,55 230,54 231,54 232,53 233,52 235,52 236,52 237,52 239,52 240,53 241,54 242,54 244,55 245,57 246,58 248,60 249,61 250,63 251,65 253,67 254,70 255,72 257,74 258,77 259,79 260,82 262,85 263,87 264,90 266,93 267,96 268,98 269,101 271,103 272,106 273,108 275,111 276,113 277,115 278,117 280,119 281,121 282,123 284,124 285,126 286,127 287,128 289,129 290,130 291,131 293,131 294,132 295,132 296,132 298,132 299,132 300,132 302,132 303,131 304,131 305,130 307,129 308,129 309,128 311,127 312,126 313,125 314,124 316,123 317,122 318,121 320,120 321,119 322,118 323,117 325,116 326,115 327,114 329,113 330,113 331,112 332,111 334,111 335,110 336,110 338,110 339,110 340,110 341,110 343,110 344,110 345,110 347,110 348,110 349,111 350,111 352,112 353,112 354,113 356,113 357,114 358,115 359,115 361,116 362,117 363,117 365,118 366,119 367,119 368,120 370,120 371,121 372,122 374,122 375,122 376,123 377,123 379,123 380,124 381,124 383,124 384,124 385,124 386,124 388,124 389,124 390,124 392,123 393,123 394,123 395,122 397,122 398,122 399,121 401,121 402,120 403,120 404,119 406,119 407,118 408,118 410,117 411,117 412,116 413,116 415,115 416,115" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="279" y1="118" x2="279" y2="52" stroke="#ff8aa0" stroke-dasharray="4 3"/>
        <circle cx="279" cy="118" r="4" fill="#ff8aa0"/>
        <text x="283" y="134" fill="#ff8aa0" font-size="10">1/T</text>
        <circle cx="193" cy="118" r="4" fill="#ff8aa0"/>
        <text x="169" y="134" fill="#ff8aa0" font-size="10">-1/T</text>
        <text x="236" y="44" fill="#7ec8ff" font-size="10" text-anchor="middle">sinc</text>
        <text x="416" y="134" fill="#b6c2cf" font-size="11">f</text>
      </svg>`,
      figCaption: "Time-domain width and frequency-domain width are reciprocal.",
      opts: [
        "$f=1/(2T)$",
        "$f=1/T$, unchanged",
        "$f=1/T^{2}$",
        "$f=2/T$"
      ],
      ans: 3,
      sol: "The transform of a rect of width $T$ is $T\\,\\mathrm{sinc}(fT)$, whose first zero is at $f=1/T$. Halving the duration to $T/2$ moves the zero to $f=2/T$: a SHORTER pulse has a BROADER spectrum. This reciprocity is the classical root of the uncertainty principle $\\Delta t\\,\\Delta\\omega\\gtrsim1$. Option A inverts the relation.",
      tags: ["fourier-transform","bandwidth"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-11", n: 11, lane: "mathphys", sub: "delta-sequence", type: "MSQ", marks: 2, diff: "apex",
      stem: "Three Gaussians of decreasing width $\\sigma$ are plotted, each NORMALISED to unit area. The figure illustrates a delta sequence, $\\delta_\\sigma(x)=\\dfrac{1}{\\sigma\\sqrt{2\\pi}}e^{-x^2/2\\sigma^2}$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">delta sequence: narrowing Gaussians</text>
        <line x1="46" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="230" y1="194" x2="230" y2="38" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <path d="M5,192 7,192 10,192 12,192 14,192 16,192 18,192 21,192 23,192 25,191 28,191 30,191 32,191 34,191 36,191 39,190 41,190 43,190 46,190 48,189 50,189 52,189 54,189 57,189 59,188 61,188 64,188 66,187 68,187 70,187 72,186 75,186 77,186 79,185 82,185 84,185 86,184 88,184 90,183 93,183 95,183 97,182 100,182 102,181 104,181 106,180 108,180 111,179 113,179 115,178 118,178 120,177 122,177 124,176 127,176 129,175 131,175 133,174 136,174 138,173 140,173 142,172 144,172 147,171 149,171 151,170 154,170 156,169 158,169 160,168 162,168 165,167 167,167 169,166 172,166 174,165 176,165 178,164 180,164 183,164 185,163 187,163 190,162 192,162 194,162 196,161 198,161 201,161 203,161 205,160 208,160 210,160 212,160 214,160 216,159 219,159 221,159 223,159 226,159 228,159 230,159 232,159 234,159 237,159 239,159 241,159 244,159 246,160 248,160 250,160 252,160 255,160 257,161 259,161 262,161 264,161 266,162 268,162 270,162 273,163 275,163 277,164 280,164 282,164 284,165 286,165 288,166 291,166 293,167 295,167 298,168 300,168 302,169 304,169 306,170 309,170 311,171 313,171 316,172 318,172 320,173 322,173 324,174 327,174 329,175 331,175 334,176 336,176 338,177 340,177 342,178 345,178 347,179 349,179 352,180 354,180 356,181 358,181 360,182 363,182 365,183 367,183 370,183 372,184 374,184 376,185 378,185 381,185 383,186 385,186 388,186 390,187 392,187 394,187 396,188 399,188 401,188 403,189 406,189 408,189 410,189 412,189 414,190 417,190 419,190 421,190 424,191 426,191 428,191 430,191 432,191 435,191 437,192 439,192 442,192 444,192 446,192 448,192 450,192 453,192 455,192" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <path d="M5,194 7,194 10,194 12,194 14,194 16,194 18,194 21,194 23,194 25,194 28,194 30,194 32,194 34,194 36,194 39,194 41,194 43,194 46,194 48,194 50,194 52,194 54,194 57,194 59,194 61,194 64,194 66,194 68,194 70,194 72,194 75,194 77,194 79,194 82,194 84,194 86,194 88,194 90,193 93,193 95,193 97,193 100,193 102,193 104,193 106,192 108,192 111,192 113,192 115,191 118,191 120,191 122,190 124,190 127,189 129,188 131,188 133,187 136,186 138,185 140,185 142,184 144,182 147,181 149,180 151,179 154,177 156,176 158,175 160,173 162,171 165,170 167,168 169,166 172,164 174,162 176,160 178,158 180,156 183,154 185,152 187,149 190,147 192,145 194,143 196,141 198,139 201,137 203,136 205,134 208,132 210,131 212,129 214,128 216,127 219,126 221,125 223,125 226,124 228,124 230,124 232,124 234,124 237,125 239,125 241,126 244,127 246,128 248,129 250,131 252,132 255,134 257,136 259,137 262,139 264,141 266,143 268,145 270,147 273,149 275,152 277,154 280,156 282,158 284,160 286,162 288,164 291,166 293,168 295,170 298,171 300,173 302,175 304,176 306,177 309,179 311,180 313,181 316,182 318,184 320,185 322,185 324,186 327,187 329,188 331,188 334,189 336,190 338,190 340,191 342,191 345,191 347,192 349,192 352,192 354,192 356,193 358,193 360,193 363,193 365,193 367,193 370,193 372,194 374,194 376,194 378,194 381,194 383,194 385,194 388,194 390,194 392,194 394,194 396,194 399,194 401,194 403,194 406,194 408,194 410,194 412,194 414,194 417,194 419,194 421,194 424,194 426,194 428,194 430,194 432,194 435,194 437,194 439,194 442,194 444,194 446,194 448,194 450,194 453,194 455,194" fill="none" stroke="#e3bd6e" stroke-width="2.1"/>
        <path d="M5,194 7,194 10,194 12,194 14,194 16,194 18,194 21,194 23,194 25,194 28,194 30,194 32,194 34,194 36,194 39,194 41,194 43,194 46,194 48,194 50,194 52,194 54,194 57,194 59,194 61,194 64,194 66,194 68,194 70,194 72,194 75,194 77,194 79,194 82,194 84,194 86,194 88,194 90,194 93,194 95,194 97,194 100,194 102,194 104,194 106,194 108,194 111,194 113,194 115,194 118,194 120,194 122,194 124,194 127,194 129,194 131,194 133,194 136,194 138,194 140,194 142,194 144,194 147,194 149,194 151,194 154,194 156,193 158,193 160,193 162,192 165,192 167,191 169,190 172,189 174,188 176,186 178,184 180,182 183,179 185,175 187,171 190,166 192,161 194,155 196,149 198,141 201,134 203,126 205,118 208,109 210,101 212,92 214,84 216,77 219,70 221,65 223,60 226,57 228,55 230,54 232,55 234,57 237,60 239,65 241,70 244,77 246,84 248,92 250,101 252,109 255,118 257,126 259,134 262,141 264,149 266,155 268,161 270,166 273,171 275,175 277,179 280,182 282,184 284,186 286,188 288,189 291,190 293,191 295,192 298,192 300,193 302,193 304,193 306,194 309,194 311,194 313,194 316,194 318,194 320,194 322,194 324,194 327,194 329,194 331,194 334,194 336,194 338,194 340,194 342,194 345,194 347,194 349,194 352,194 354,194 356,194 358,194 360,194 363,194 365,194 367,194 370,194 372,194 374,194 376,194 378,194 381,194 383,194 385,194 388,194 390,194 392,194 394,194 396,194 399,194 401,194 403,194 406,194 408,194 410,194 412,194 414,194 417,194 419,194 421,194 424,194 426,194 428,194 430,194 432,194 435,194 437,194 439,194 442,194 444,194 446,194 448,194 450,194 453,194 455,194" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="330" y="72" fill="#7ec8ff" font-size="10">&#963; small</text>
        <text x="330" y="90" fill="#e3bd6e" font-size="10">&#963; medium</text>
        <text x="330" y="108" fill="#9ad7a8" font-size="10">&#963; large</text>
        <text x="230" y="210" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="412" y="210" fill="#b6c2cf" font-size="11">x</text>
        <text x="126" y="102" fill="#c5d4e4" font-size="10" text-anchor="middle">all three have the SAME area</text>
      </svg>`,
      figCaption: "As sigma shrinks the peak grows without limit while the area stays fixed at 1.",
      opts: [
        "$\\displaystyle\\int_{-\\infty}^{\\infty}\\delta_\\sigma(x)\\,dx=1$ for every $\\sigma>0$",
        "As $\\sigma\\to0$ the peak height diverges like $1/\\sigma$",
        "$\\displaystyle\\lim_{\\sigma\\to0}\\int \\delta_\\sigma(x)f(x)\\,dx=f(0)$ for continuous $f$",
        "The limit $\\sigma\\to0$ is an ordinary function that is infinite at $x=0$ and zero elsewhere"
      ],
      ans: [0, 1, 2],
      sol: "Each member is normalised (A) with peak $1/(\\sigma\\sqrt{2\\pi})\\propto1/\\sigma$ (B), and the sifting property holds in the limit (C). But the limit is NOT an ordinary function: a function that vanishes except at one point has Lebesgue integral zero, contradicting unit area. The delta is a DISTRIBUTION, meaningful only under an integral (D false).",
      tags: ["dirac-delta","distributions","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-12", n: 12, lane: "relativity", sub: "energy-momentum", type: "MCQ", marks: 2, diff: "apex",
      stem: "The hyperbola $E^2=p^2c^2+m^2c^4$ is plotted with its asymptotes. The physical meaning of the asymptote that the curve approaches at large $|p|$ is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">energy-momentum relation</text>
        <line x1="40" y1="200" x2="436" y2="200" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="232" y1="200" x2="232" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M46,59 232,200 418,59" fill="none" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="6 4"/>
        <path d="M46,53 48,54 51,56 53,58 55,59 58,61 60,63 62,64 65,66 67,68 69,70 72,71 74,73 76,75 79,76 81,78 83,80 86,81 88,83 90,84 92,86 95,88 97,89 99,91 102,93 104,94 106,96 109,98 111,99 113,101 116,102 118,104 120,106 123,107 125,109 127,110 130,112 132,113 134,115 137,116 139,118 141,120 144,121 146,123 148,124 151,125 153,127 155,128 158,130 160,131 162,133 165,134 167,135 169,137 172,138 174,139 176,141 179,142 181,143 183,144 186,145 188,147 190,148 192,149 195,150 197,151 199,152 202,152 204,153 206,154 209,155 211,155 213,156 216,157 218,157 220,157 223,158 225,158 227,158 230,158 232,158 234,158 237,158 239,158 241,158 244,157 246,157 248,157 251,156 253,155 255,155 258,154 260,153 262,152 265,152 267,151 269,150 272,149 274,148 276,147 278,145 281,144 283,143 285,142 288,141 290,139 292,138 295,137 297,135 299,134 302,133 304,131 306,130 309,128 311,127 313,125 316,124 318,123 320,121 323,120 325,118 327,116 330,115 332,113 334,112 337,110 339,109 341,107 344,106 346,104 348,102 351,101 353,99 355,98 358,96 360,94 362,93 365,91 367,89 369,88 372,86 374,84 376,83 378,81 381,80 383,78 385,76 388,75 390,73 392,71 395,70 397,68 399,66 402,64 404,63 406,61 409,59 411,58 413,56 416,54 418,53" fill="none" stroke="#7ec8ff" stroke-width="2.5"/>
        <line x1="232" y1="200" x2="232" y2="158" stroke="#e3bd6e" stroke-width="2.4"/>
        <circle cx="232" cy="158" r="4.5" fill="#e3bd6e"/>
        <text x="240" y="150" fill="#e3bd6e" font-size="11">E = mc&#178;</text>
        <text x="352" y="70" fill="#5a6a7a" font-size="10">E = pc</text>
        <text x="232" y="216" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="412" y="216" fill="#b6c2cf" font-size="11">p</text>
        <text x="30" y="50" fill="#b6c2cf" font-size="11">E</text>
      </svg>`,
      figCaption: "Vertex at p = 0; the dashed lines are straight through the origin.",
      opts: [
        "the non-relativistic limit $E=p^2/2m$",
        "the rest energy of the particle",
        "the ultra-relativistic limit, where $E\\to pc$ as for a massless particle",
        "the classical limit $c\\to\\infty$"
      ],
      ans: 2,
      sol: "For $pc\\gg mc^2$ the mass term becomes negligible and $E\\to pc$, which is exactly the exact relation for a photon. The vertex at $p=0$ is the rest energy $mc^2$ (B describes the vertex, not the asymptote), and the non-relativistic regime is the parabolic behaviour NEAR the vertex, not far from it.",
      tags: ["dispersion-relation","ultra-relativistic"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
