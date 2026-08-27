import json
p=json.load(open('/home/user/.tools/fig8_paths.json'))
Q3,Q5,Q7,Q8,Q9,Q10,Q11,Q12=p['Q3'],p['Q5'],p['Q7'],p['Q8'],p['Q9'],p['Q10'],p['Q11'],p['Q12']

B = r'''/* PAPERFORGE — APEX FIG VIII · atomic spectra + mathematical physics
   Original problems (not PYQ copies). Curves COMPUTED from the functions:
   Moseley line, Legendre polynomials, Gaussian/erf, sinc, delta sequence,
   energy-momentum hyperbola. Targets the two lanes most under-weight
   in the figure banks (atomic, math-phys) against GATE/CSIR weightage. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-8"] = {
  id: "pf-apex-fig-8",
  label: "APEX FIGURES VIII — GATE/CSIR sting (atomic spectra · math-phys · 12 Q)",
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
      stem: "The vector model of angular momentum is drawn for a state with $\ell=2$. The vector $\mathbf{L}$ precesses on a cone about the $z$ axis, and the figure marks its length and its maximum projection. The ratio $L_{z,\mathrm{max}}/|\mathbf{L}|$ is",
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
        "$\dfrac{2}{\sqrt{6}}$",
        "$1$",
        "$\dfrac{\sqrt{6}}{2}$",
        "$\dfrac{2}{3}$"
      ],
      ans: 0,
      sol: "$|\mathbf{L}|=\sqrt{\ell(\ell+1)}\,\hbar=\sqrt{6}\,\hbar$ and $L_{z,\mathrm{max}}=\ell\hbar=2\hbar$, so the ratio is $2/\sqrt6\approx0.816<1$. It can never be $1$: if $\mathbf{L}$ aligned exactly with $z$ then $L_x=L_y=0$ simultaneously, which the commutation relations forbid. Using $|\mathbf{L}|=\ell\hbar$ is the classic error.",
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
        "The pattern is called anomalous because electron SPIN contributes with $g_s\approx2$",
        "Because the ground state is $^{2}S_{1/2}$ with $L=0$, its Lande factor is $g=1$"
      ],
      ans: [0, 1, 2],
      sol: "Each $J$ gives $2J+1$ sublevels spaced by $g_J\mu_BB$ (A). $g(^{2}P_{3/2})=4/3$ while $g(^{2}P_{1/2})=2/3$, so the two D lines split differently (B). The anomaly is precisely the spin $g$ factor of about $2$ (C). For $^{2}S_{1/2}$: $L=0$, $S=1/2$, $J=1/2$ gives $g_J=2$, NOT $1$ - a pure-spin state has $g=2$ (D false).",
      tags: ["lande-g","zeeman","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-03", n: 3, lane: "atomic", sub: "moseley", type: "MCQ", marks: 2, diff: "apex",
      stem: "The Moseley plot of $\sqrt{\nu}$ against atomic number $Z$ for characteristic $K_\alpha$ X-rays is a straight line, as shown. The line extrapolates to zero not at $Z=0$ but at $Z=1$. This intercept is explained by",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Moseley plot: K&#945; X-rays</text>
        <line x1="__MX0__" y1="__MY0__" x2="436" y2="__MY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__MX0__" y1="__MY0__" x2="__MX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__MLINE__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="__M20X__" cy="__M20Y__" r="4.5" fill="#e3bd6e"/>
        <text x="__M20X__" y="__M20T__" fill="#e3bd6e" font-size="9" text-anchor="middle">Ca</text>
        <circle cx="__M30X__" cy="__M30Y__" r="4.5" fill="#e3bd6e"/>
        <text x="__M30X__" y="__M30T__" fill="#e3bd6e" font-size="9" text-anchor="middle">Zn</text>
        <circle cx="__M40X__" cy="__M40Y__" r="4.5" fill="#e3bd6e"/>
        <text x="__M40X__" y="__M40T__" fill="#e3bd6e" font-size="9" text-anchor="middle">Zr</text>
        <text x="300" y="__MSL__" fill="#ff8aa0" font-size="10">&#8730;&#957; &#8733; (Z - 1)</text>
        <text x="412" y="__MY0T__" fill="#b6c2cf" font-size="11">Z</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">&#8730;&#957;</text>
      </svg>`,
      figCaption: "The straight line misses the origin: it crosses the axis near Z = 1.",
      opts: [
        "the finite mass of the nucleus",
        "screening of the nuclear charge by the one remaining $1s$ electron",
        "relativistic correction to the $K$ shell energy",
        "spin-orbit splitting of the $K_\alpha$ line"
      ],
      ans: 1,
      sol: "For $K_\alpha$ the transition occurs while ONE electron remains in the $1s$ shell, so the effective nuclear charge is $Z_{\mathrm{eff}}=Z-1$ (screening constant $\sigma=1$). Moseley's law $\sqrt{\nu}=a(Z-\sigma)$ therefore intercepts at $Z=1$. Nuclear mass and relativity shift the line only slightly, and spin-orbit merely splits $K_{\alpha 1}/K_{\alpha 2}$.",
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
      stem: "The pure rotational absorption spectrum of a rigid diatomic molecule is shown; the lines are equally spaced. Successive lines lie at $20,40,60,80,100\,\mathrm{cm^{-1}}$. The rotational constant $B$, in $\mathrm{cm^{-1}}$ (integer), is",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rigid-rotor rotational spectrum</text>
        <line x1="46" y1="190" x2="436" y2="190" stroke="#8aa0b5" stroke-width="1.2"/>
        __RLINES__
        <line x1="__RA__" y1="76" x2="__RB__" y2="76" stroke="#ff8aa0" stroke-width="1.2"/>
        <text x="__RMID__" y="70" fill="#ff8aa0" font-size="10" text-anchor="middle">equal spacing</text>
        <text x="412" y="212" fill="#b6c2cf" font-size="10">cm&#8315;&#185;</text>
        <text x="26" y="52" fill="#b6c2cf" font-size="11">A</text>
      </svg>`,
      figCaption: "For a rigid rotor the line spacing is 2B, not B.",
      opts: [],
      ans: "9.5 to 10.5",
      sol: "Rigid-rotor levels are $F(J)=BJ(J+1)$ and the selection rule is $\Delta J=+1$, so absorption lines fall at $2B(J+1)$: a comb of spacing $2B$. Here the spacing is $20\,\mathrm{cm^{-1}}$, hence $B=10\,\mathrm{cm^{-1}}$. Quoting $20$ mistakes the SPACING for $B$ itself.",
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
      sol: "Fine structure is of order $\alpha^2$ relative to the Bohr energy ($\sim10^{-4}\,\mathrm{eV}$ at $n=2$), the Lamb shift is a QED correction roughly ten times smaller, and hyperfine structure is smaller again by the electron-to-proton mass ratio ($\sim10^{-6}\,\mathrm{eV}$). No external field is applied, so the Zeeman term is absent entirely (D).",
      tags: ["fine-structure","lamb-shift"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-07", n: 7, lane: "mathphys", sub: "legendre", type: "MSQ", marks: 2, diff: "apex",
      stem: "The first four Legendre polynomials $P_0,P_1,P_2,P_3$ are plotted on $-1\le x\le1$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Legendre polynomials</text>
        <line x1="__LXL__" y1="__LY0__" x2="__LXR__" y2="__LY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__LCX__" y1="__LY1__" x2="__LCX__" y2="__LYM__" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__LP0__" fill="none" stroke="#5a6a7a" stroke-width="2"/>
        <path d="__LP1__" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <path d="__LP2__" fill="none" stroke="#e3bd6e" stroke-width="2.1"/>
        <path d="__LP3__" fill="none" stroke="#ff8aa0" stroke-width="2.1"/>
        <text x="__LA0X__" y="__LA0Y__" fill="#5a6a7a" font-size="11" text-anchor="middle">P0</text>
        <text x="__LA1X__" y="__LA1Y__" fill="#9ad7a8" font-size="11" text-anchor="middle">P1</text>
        <text x="__LA2X__" y="__LA2Y__" fill="#e3bd6e" font-size="11" text-anchor="middle">P2</text>
        <text x="__LA3X__" y="__LA3Y__" fill="#ff8aa0" font-size="11" text-anchor="middle">P3</text>
        <text x="__LXL__" y="__LY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">-1</text>
        <text x="__LXR__" y="__LY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">+1</text>
        <text x="__LCX__" y="__LY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
      </svg>`,
      figCaption: "Every curve passes through the same point at x = +1.",
      opts: [
        "$P_n(1)=1$ for every $n$",
        "$P_n$ has exactly $n$ zeros in $(-1,1)$",
        "$P_n(-x)=(-1)^nP_n(x)$, so even $n$ gives even functions",
        "The set is orthonormal on $[-1,1]$, that is $\displaystyle\int_{-1}^{1}P_nP_m\,dx=\delta_{nm}$"
      ],
      ans: [0, 1, 2],
      sol: "Standard normalisation fixes $P_n(1)=1$ (A); $P_n$ is a degree-$n$ polynomial with $n$ real zeros inside the interval (B); parity alternates with $n$ (C). They are ORTHOGONAL but not orthonormal: $\int_{-1}^{1}P_nP_m\,dx=\dfrac{2}{2n+1}\delta_{nm}$, which equals $1$ only when $n=0$... and in fact equals $2$ there (D false).",
      tags: ["legendre","orthogonality","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-08", n: 8, lane: "mathphys", sub: "gaussian-erf", type: "NAT", marks: 2, diff: "apex",
      stem: "The normalised Gaussian $p(z)=\dfrac{1}{\sqrt{2\pi}}e^{-z^2/2}$ is plotted, with the band $|z|\le1$ shaded. The shaded area, expressed as a PERCENTAGE of the total area (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">standard normal distribution</text>
        <path d="__GSH__" fill="rgba(126,200,255,0.26)" stroke="none"/>
        <line x1="40" y1="__GY0__" x2="436" y2="__GY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__GCV__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__GXM__" y1="__GY0__" x2="__GXM__" y2="__GYP__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="__GXP__" y1="__GY0__" x2="__GXP__" y2="__GYP__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="__GCX__" y1="__GY0__" x2="__GCX__" y2="__GYPK__" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="__GXM__" y="__GY0T__" fill="#e3bd6e" font-size="11" text-anchor="middle">-&#963;</text>
        <text x="__GXP__" y="__GY0T__" fill="#e3bd6e" font-size="11" text-anchor="middle">+&#963;</text>
        <text x="__GCX__" y="__GY0T__" fill="#b6c2cf" font-size="11" text-anchor="middle">0</text>
        <text x="__GCX__" y="__GSHT__" fill="#7ec8ff" font-size="11" text-anchor="middle">shaded</text>
        <text x="412" y="__GY0T__" fill="#b6c2cf" font-size="11">z</text>
      </svg>`,
      figCaption: "Area within one standard deviation of the mean.",
      opts: [],
      ans: "68.0 to 68.5",
      sol: "The fraction is $\mathrm{erf}\!\left(1/\sqrt2\right)=0.6827$, i.e. $68.3\%$. The familiar sequence is $68.3\%$ within $1\sigma$, $95.4\%$ within $2\sigma$, $99.7\%$ within $3\sigma$. Quoting $95$ answers for $2\sigma$ instead.",
      tags: ["gaussian","error-function"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-09", n: 9, lane: "mathphys", sub: "matrix-eigen", type: "MCQ", marks: 2, diff: "apex",
      stem: "The conic $\mathbf{x}^{T}A\,\mathbf{x}=1$ for a real symmetric $2\times2$ matrix $A$ is the ellipse drawn, whose principal axes lie along the coordinate axes with semi-axis $\tfrac12$ along $x$ and $1$ along $y$. The eigenvalues of $A$ are",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">quadratic form x&#7488;Ax = 1</text>
        <line x1="__ECX2__" y1="__ECY__" x2="__ECX3__" y2="__ECY__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__ECX__" y1="__ECY2__" x2="__ECX__" y2="__ECY3__" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__EELL__" fill="rgba(126,200,255,0.10)" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__ECX__" y1="__ECY__" x2="__EAX__" y2="__ECY__" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="__EAXT__" y="__ECYT__" fill="#e3bd6e" font-size="11">1/2</text>
        <line x1="__ECX__" y1="__ECY__" x2="__ECX__" y2="__EBY__" stroke="#ff8aa0" stroke-width="2.4"/>
        <text x="__ECXT__" y="__EBYT__" fill="#ff8aa0" font-size="11">1</text>
        <text x="__ECX3T__" y="__ECYT__" fill="#b6c2cf" font-size="11">x</text>
        <text x="__ECXT2__" y="__ECY2T__" fill="#b6c2cf" font-size="11">y</text>
        <text x="230" y="234" fill="#c5d4e4" font-size="10" text-anchor="middle">semi-axis along an eigenvector is 1/&#8730;&#955;</text>
      </svg>`,
      figCaption: "Short axis along x, long axis along y.",
      opts: [
        "$\lambda=2$ and $\lambda=1$",
        "$\lambda=4$ and $\lambda=1$",
        "$\lambda=\tfrac12$ and $\lambda=1$",
        "$\lambda=\tfrac14$ and $\lambda=1$"
      ],
      ans: 1,
      sol: "In principal axes the form is $\lambda_1x^2+\lambda_2y^2=1$, so the semi-axis along each eigenvector is $1/\sqrt{\lambda}$. From $1/\sqrt{\lambda_1}=\tfrac12$ we get $\lambda_1=4$, and $1/\sqrt{\lambda_2}=1$ gives $\lambda_2=1$. Reading the semi-axes directly AS the eigenvalues gives the trap $\tfrac12,1$. Note the SHORT axis belongs to the LARGE eigenvalue.",
      tags: ["eigenvalues","quadratic-form"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-10", n: 10, lane: "mathphys", sub: "fourier-pair", type: "MCQ", marks: 2, diff: "apex",
      stem: "A rectangular pulse of duration $T$ has the sinc-shaped Fourier transform drawn, whose first zero sits at $f=1/T$. If the pulse duration is HALVED, the first zero moves to",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rect &#8596; sinc Fourier pair</text>
        <rect x="46" y="__FRT__" width="52" height="__FRH__" fill="rgba(227,189,110,0.20)" stroke="#e3bd6e" stroke-width="1.8"/>
        <text x="72" y="__FRL__" fill="#e3bd6e" font-size="10" text-anchor="middle">T</text>
        <text x="72" y="46" fill="#e3bd6e" font-size="10" text-anchor="middle">pulse</text>
        <line x1="140" y1="__FY0__" x2="436" y2="__FY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__FSINC__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="__FZ1__" y1="__FY0__" x2="__FZ1__" y2="__FYT__" stroke="#ff8aa0" stroke-dasharray="4 3"/>
        <circle cx="__FZ1__" cy="__FY0__" r="4" fill="#ff8aa0"/>
        <text x="__FZ1T__" y="__FY0T__" fill="#ff8aa0" font-size="10">1/T</text>
        <circle cx="__FZM1__" cy="__FY0__" r="4" fill="#ff8aa0"/>
        <text x="__FZM1T__" y="__FY0T__" fill="#ff8aa0" font-size="10">-1/T</text>
        <text x="__FCX__" y="__FYTT__" fill="#7ec8ff" font-size="10" text-anchor="middle">sinc</text>
        <text x="416" y="__FY0T__" fill="#b6c2cf" font-size="11">f</text>
      </svg>`,
      figCaption: "Time-domain width and frequency-domain width are reciprocal.",
      opts: [
        "$f=1/(2T)$",
        "$f=1/T$, unchanged",
        "$f=1/T^{2}$",
        "$f=2/T$"
      ],
      ans: 3,
      sol: "The transform of a rect of width $T$ is $T\,\mathrm{sinc}(fT)$, whose first zero is at $f=1/T$. Halving the duration to $T/2$ moves the zero to $f=2/T$: a SHORTER pulse has a BROADER spectrum. This reciprocity is the classical root of the uncertainty principle $\Delta t\,\Delta\omega\gtrsim1$. Option A inverts the relation.",
      tags: ["fourier-transform","bandwidth"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF8-11", n: 11, lane: "mathphys", sub: "delta-sequence", type: "MSQ", marks: 2, diff: "apex",
      stem: "Three Gaussians of decreasing width $\sigma$ are plotted, each NORMALISED to unit area. The figure illustrates a delta sequence, $\delta_\sigma(x)=\dfrac{1}{\sigma\sqrt{2\pi}}e^{-x^2/2\sigma^2}$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">delta sequence: narrowing Gaussians</text>
        <line x1="46" y1="__DY0__" x2="436" y2="__DY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__DCX__" y1="__DY0__" x2="__DCX__" y2="38" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <path d="__DW__" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <path d="__DM__" fill="none" stroke="#e3bd6e" stroke-width="2.1"/>
        <path d="__DN__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="330" y="72" fill="#7ec8ff" font-size="10">&#963; small</text>
        <text x="330" y="90" fill="#e3bd6e" font-size="10">&#963; medium</text>
        <text x="330" y="108" fill="#9ad7a8" font-size="10">&#963; large</text>
        <text x="__DCX__" y="__DY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="412" y="__DY0T__" fill="#b6c2cf" font-size="11">x</text>
        <text x="126" y="__DCAP__" fill="#c5d4e4" font-size="10" text-anchor="middle">all three have the SAME area</text>
      </svg>`,
      figCaption: "As sigma shrinks the peak grows without limit while the area stays fixed at 1.",
      opts: [
        "$\displaystyle\int_{-\infty}^{\infty}\delta_\sigma(x)\,dx=1$ for every $\sigma>0$",
        "As $\sigma\to0$ the peak height diverges like $1/\sigma$",
        "$\displaystyle\lim_{\sigma\to0}\int \delta_\sigma(x)f(x)\,dx=f(0)$ for continuous $f$",
        "The limit $\sigma\to0$ is an ordinary function that is infinite at $x=0$ and zero elsewhere"
      ],
      ans: [0, 1, 2],
      sol: "Each member is normalised (A) with peak $1/(\sigma\sqrt{2\pi})\propto1/\sigma$ (B), and the sifting property holds in the limit (C). But the limit is NOT an ordinary function: a function that vanishes except at one point has Lebesgue integral zero, contradicting unit area. The delta is a DISTRIBUTION, meaningful only under an integral (D false).",
      tags: ["dirac-delta","distributions","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF8-12", n: 12, lane: "relativity", sub: "energy-momentum", type: "MCQ", marks: 2, diff: "apex",
      stem: "The hyperbola $E^2=p^2c^2+m^2c^4$ is plotted with its asymptotes. The physical meaning of the asymptote that the curve approaches at large $|p|$ is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">energy-momentum relation</text>
        <line x1="40" y1="__HY0__" x2="436" y2="__HY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__HCX__" y1="__HY0__" x2="__HCX__" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__HASY__" fill="none" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="6 4"/>
        <path d="__HHYP__" fill="none" stroke="#7ec8ff" stroke-width="2.5"/>
        <line x1="__HCX__" y1="__HY0__" x2="__HCX__" y2="__HYM__" stroke="#e3bd6e" stroke-width="2.4"/>
        <circle cx="__HCX__" cy="__HYM__" r="4.5" fill="#e3bd6e"/>
        <text x="__HCXT__" y="__HYMT__" fill="#e3bd6e" font-size="11">E = mc&#178;</text>
        <text x="352" y="__HAT__" fill="#5a6a7a" font-size="10">E = pc</text>
        <text x="__HCX__" y="__HY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="412" y="__HY0T__" fill="#b6c2cf" font-size="11">p</text>
        <text x="30" y="50" fill="#b6c2cf" font-size="11">E</text>
      </svg>`,
      figCaption: "Vertex at p = 0; the dashed lines are straight through the origin.",
      opts: [
        "the non-relativistic limit $E=p^2/2m$",
        "the rest energy of the particle",
        "the ultra-relativistic limit, where $E\to pc$ as for a massless particle",
        "the classical limit $c\to\infty$"
      ],
      ans: 2,
      sol: "For $pc\gg mc^2$ the mass term becomes negligible and $E\to pc$, which is exactly the exact relation for a photon. The vertex at $p=0$ is the rest energy $mc^2$ (B describes the vertex, not the asymptote), and the non-relativistic regime is the parabolic behaviour NEAR the vertex, not far from it.",
      tags: ["dispersion-relation","ultra-relativistic"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
'''

rl="".join(f'<line x1="{x}" y1="{Q5["ytop"]}" x2="{x}" y2="{Q5["y0"]}" stroke="#7ec8ff" stroke-width="2.6"/>'
           f'<text x="{x}" y="{Q5["y0"]+18}" fill="#e3bd6e" font-size="9" text-anchor="middle">{v}</text>'
           for x,v in Q5['lines'])
rep={
 '__MLINE__':Q3['line'],'__MY0__':str(Q3['y0']),'__MX0__':str(Q3['x0']),'__MY0T__':str(Q3['y0']+16),
 '__M20X__':str(Q3['mk']['20'][0]),'__M20Y__':str(Q3['mk']['20'][1]),'__M20T__':str(Q3['mk']['20'][1]-10),
 '__M30X__':str(Q3['mk']['30'][0]),'__M30Y__':str(Q3['mk']['30'][1]),'__M30T__':str(Q3['mk']['30'][1]-10),
 '__M40X__':str(Q3['mk']['40'][0]),'__M40Y__':str(Q3['mk']['40'][1]),'__M40T__':str(Q3['mk']['40'][1]-10),
 '__MSL__':'80',
 '__RLINES__':rl,'__RA__':str(Q5['lines'][0][0]),'__RB__':str(Q5['lines'][1][0]),
 '__RMID__':str((Q5['lines'][0][0]+Q5['lines'][1][0])//2),
 '__LP0__':Q7['p0'],'__LP1__':Q7['p1'],'__LP2__':Q7['p2'],'__LP3__':Q7['p3'],
 '__LY0__':str(Q7['y0']),'__LY1__':str(Q7['y1']-14),'__LYM__':str(Q7['ym1']+14),
 '__LXL__':str(Q7['xL']),'__LXR__':str(Q7['xR']),'__LCX__':str(Q7['cx']),
 '__LA0X__':str(Q7['a0x']),'__LA0Y__':str(Q7['a0y']-8),'__LA1X__':str(Q7['a1x']+14),'__LA1Y__':str(Q7['a1y']+4),'__LA2X__':str(Q7['a2x']-16),'__LA2Y__':str(Q7['a2y']+16),'__LA3X__':str(Q7['a3x']),'__LA3Y__':str(Q7['a3y']-10),
 '__LY0T__':str(Q7['y0']+18),
 '__GCV__':Q8['curve'],'__GSH__':Q8['shade'],'__GY0__':str(Q8['y0']),'__GCX__':str(Q8['cx']),
 '__GXM__':str(Q8['xm1']),'__GXP__':str(Q8['xp1']),'__GY0T__':str(Q8['y0']+16),
 '__GYP__':str(Q8['y0']-52),'__GYPK__':str(Q8['ypk']),'__GSHT__':str(Q8['y0']-30),
 '__EELL__':Q9['ell'],'__ECX__':str(Q9['cx']),'__ECY__':str(Q9['cy']),
 '__ECX2__':str(Q9['cx']-Q9['ax']-46),'__ECX3__':str(Q9['cx']+Q9['ax']+46),
 '__ECY2__':str(Q9['cy']-Q9['by']-22),'__ECY3__':str(Q9['cy']+Q9['by']+22),
 '__EAX__':str(Q9['cx']+Q9['ax']),'__EBY__':str(Q9['cy']-Q9['by']),
 '__EAXT__':str(Q9['cx']+Q9['ax']//2-8),'__ECYT__':str(Q9['cy']-8),
 '__ECXT__':str(Q9['cx']+6),'__EBYT__':str(Q9['cy']-Q9['by']+18),
 '__ECX3T__':str(Q9['cx']+Q9['ax']+52),'__ECXT2__':str(Q9['cx']+8),
 '__ECY2T__':str(Q9['cy']-Q9['by']-26),
 '__FSINC__':Q10['sinc'],'__FY0__':str(Q10['y0']),'__FCX__':str(Q10['cx']),
 '__FZ1__':str(Q10['z1']),'__FZM1__':str(Q10['zm1']),'__FY0T__':str(Q10['y0']+16),
 '__FZ1T__':str(Q10['z1']+4),'__FZM1T__':str(Q10['zm1']-24),'__FYT__':str(Q10['ytop']),
 '__FYTT__':str(Q10['ytop']-8),'__FRT__':'70','__FRH__':'96','__FRL__':'182',
 '__DW__':Q11['w'],'__DM__':Q11['m'],'__DN__':Q11['n'],'__DY0__':str(Q11['y0']),
 '__DCX__':str(Q11['cx']),'__DY0T__':str(Q11['y0']+16),'__DCAP__':str(Q11['y0']-92),
 '__HHYP__':Q12['hyp'],'__HASY__':Q12['asy'],'__HY0__':str(Q12['y0']),'__HCX__':str(Q12['cx']),
 '__HYM__':str(Q12['ym']),'__HCXT__':str(Q12['cx']+8),'__HYMT__':str(Q12['ym']-8),
 '__HY0T__':str(Q12['y0']+16),'__HAT__':'70',
}
for k,v in rep.items(): B=B.replace(k,str(v))
left=[l for l in B.split('\n') if '__' in l]
assert not left, left[:4]
B=B.replace(chr(92),chr(92)*2)
open('/home/user/paperforge-bank-apex-fig8.js','w').write(B)
print("written",len(B),"bytes")
