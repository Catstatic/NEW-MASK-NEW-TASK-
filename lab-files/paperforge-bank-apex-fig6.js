/* PAPERFORGE — APEX FIG VI · nuclear, stat-mech, math-phys, lattice dynamics
   Original problems (not PYQ copies). Curves are COMPUTED from the physics
   (mass parabola, Coulomb barrier, Debye integral, Langevin function,
   diatomic-chain dispersion, dipole pattern) — never sketched by hand. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-6"] = {
  id: "pf-apex-fig-6",
  label: "APEX FIGURES VI — GATE sting (nuclear · stat-mech · fields · phonons · 12 Q)",
  series: "APEX-FIG",
  stage: "F6",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 6. Targets the lanes Fig I-V left thin: nuclear systematics, statistical mechanics, vector calculus, lattice dynamics.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF6-01", n: 1, lane: "nuclear", sub: "mass-parabola", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the mass parabola (atomic mass versus $Z$) for the isobaric chain $A=125$, an ODD-$A$ chain. Nuclide $X$ at $Z=50$ lies on the left arm. Its most likely mode of decay is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">mass parabola, A = 125 (odd A)</text>
        <line x1="58" y1="200" x2="436" y2="200" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="200" x2="58" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,70 66,76 71,82 75,87 80,93 84,98 89,103 93,108 98,113 102,117 107,122 111,126 115,130 120,134 124,138 129,142 133,146 138,149 142,152 147,156 151,159 155,161 160,164 164,167 169,169 173,171 178,174 182,176 187,177 191,179 195,181 200,182 204,183 209,184 213,185 218,186 222,187 227,187 231,188 236,188 240,188 244,188 249,188 253,187 258,187 262,186 267,185 271,184 276,183 280,182 284,181 289,179 293,177 298,176 302,174 307,171 311,169 316,167 320,164 325,161 329,159 333,156 338,152 342,149 347,146 351,142 356,138 360,134 365,130 369,126 374,122 378,117 382,113 387,108 391,103 396,98 400,93 405,87 409,82 414,76 418,70" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <circle cx="135" cy="147" r="5" fill="#ff8aa0"/>
        <text x="129" y="135" fill="#ff8aa0" font-size="11">X (Z=50)</text>
        <circle cx="240" cy="188" r="5" fill="#9ad7a8"/>
        <text x="240" y="174" fill="#9ad7a8" font-size="11" text-anchor="middle">stable Z=52</text>
        <circle cx="345" cy="147" r="4.5" fill="#e3bd6e"/>
        <text x="335" y="135" fill="#e3bd6e" font-size="11">Z=54</text>
        <text x="420" y="218" fill="#b6c2cf" font-size="11">Z</text>
        <text x="26" y="46" fill="#b6c2cf" font-size="11">M(Z)</text>
        <text x="300" y="60" fill="#c5d4e4" font-size="10">one parabola: odd A</text>
      </svg>`,
      figCaption: "Neutron-rich side lies to the LEFT of the minimum for this chain.",
      opts: [
        "$\\beta^{-}$ decay, moving $Z$ up towards the minimum",
        "$\\beta^{+}$ decay, moving $Z$ down towards the minimum",
        "$\\alpha$ decay, leaving the chain",
        "It is stable, since odd-$A$ chains have no unique minimum"
      ],
      ans: 0,
      sol: "$X$ sits on the LEFT arm ($Z=50<52$), so it is neutron rich and must RAISE $Z$ to reach the valley floor. That is $\\beta^{-}$: $n\\to p+e^{-}+\\bar{\\nu}_e$. $\\beta^{+}$/EC is for the right arm. Odd-$A$ chains have a SINGLE parabola and therefore normally exactly one stable nuclide (D false) - the double parabola belongs to even $A$.",
      tags: ["beta-decay","valley-of-stability"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-02", n: 2, lane: "nuclear", sub: "gamow", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the potential seen by an $\\alpha$ particle leaving a heavy nucleus: a nuclear well for $r<R$ and a Coulomb tail $\\propto 1/r$ beyond. The horizontal line is the decay energy $E_\\alpha$, which meets the barrier at $r=b$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">alpha decay: Coulomb barrier</text>
        <line x1="96" y1="118" x2="440" y2="118" stroke="#8aa0b5" stroke-width="1.1"/>
        <line x1="96" y1="216" x2="96" y2="38" stroke="#8aa0b5" stroke-width="1.1"/>
        <path d="M96,118 L96,180 L148,180 L148,56" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="M148,56 151,59 154,62 157,65 160,68 163,70 166,72 169,74 172,76 175,77 178,79 181,80 184,81 187,83 190,84 193,85 196,86 199,87 202,88 205,88 208,89 211,90 214,91 217,91 220,92 223,93 226,93 229,94 232,94 235,95 238,95 241,96 244,96 247,97 250,97 253,97 256,98 259,98 262,99 265,99 268,99 271,100 274,100 277,100 280,100 283,101 286,101 289,101 292,102 295,102 298,102 301,102 304,103 307,103 310,103 313,103 316,103 319,104 322,104 325,104 328,104 331,104 334,104 337,105 340,105 343,105 346,105 349,105 352,105 355,106 358,106 361,106 364,106 367,106 370,106 373,106 376,106 379,107 382,107 385,107 388,107 391,107 394,107 397,107 400,107 403,108 406,108 409,108 412,108 415,108 418,108" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <line x1="148" y1="97" x2="249" y2="97" stroke="#ff8aa0" stroke-width="2" stroke-dasharray="6 3"/>
        <line x1="249" y1="97" x2="436" y2="97" stroke="#ff8aa0" stroke-width="1.2" stroke-dasharray="2 3"/>
        <text x="154" y="91" fill="#ff8aa0" font-size="11">E</text>
        <text x="148" y="134" fill="#b6c2cf" font-size="11" text-anchor="middle">R</text>
        <text x="249" y="134" fill="#b6c2cf" font-size="11" text-anchor="middle">b</text>
        <circle cx="249" cy="97" r="4" fill="#ff8aa0"/>
        <text x="156" y="50" fill="#e3bd6e" font-size="10">barrier top</text>
        <text x="106" y="196" fill="#c5d4e4" font-size="10">nuclear well</text>
        <text x="198" y="81" fill="#9ad7a8" font-size="10" text-anchor="middle">tunnelling region</text>
        <text x="424" y="134" fill="#b6c2cf" font-size="11">r</text>
      </svg>`,
      figCaption: "E lies BELOW the barrier top: classically the alpha cannot escape.",
      opts: [
        "Escape occurs by quantum tunnelling through the region $R<r<b$",
        "A higher $E_\\alpha$ gives a thinner barrier and therefore a shorter half-life",
        "The half-life depends only on $E_\\alpha$ and not on the charge of the daughter nucleus",
        "Beyond $r=b$ the $\\alpha$ is accelerated by Coulomb repulsion and emerges with kinetic energy $\\approx E_\\alpha$"
      ],
      ans: [0, 1, 3],
      sol: "Classically forbidden, so escape is tunnelling (A). The Geiger-Nuttall relation follows because raising $E_\\alpha$ narrows the barrier and shortens $t_{1/2}$ enormously (B). Energy is conserved, so the emerging KE equals $E_\\alpha$ (D). The barrier height is $\\propto Z_dZ_\\alpha$, so the daughter charge matters a great deal (C false).",
      tags: ["tunnelling","geiger-nuttall","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-03", n: 3, lane: "statmech", sub: "debye-cv", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the Debye lattice heat capacity of a 3D insulator, normalised to the classical value $3Nk_B$, versus $T/\\Theta_D$. In the shaded low-temperature region the curve behaves as",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Debye heat capacity</text>
        <rect x="62" y="64" width="46" height="132" fill="rgba(255,138,160,0.12)"/>
        <line x1="62" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="196" x2="62" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="64" x2="436" y2="64" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="286" y="58" fill="#b6c2cf" font-size="10">Dulong-Petit  3Nk</text>
        <path d="M65,196 69,196 72,195 75,194 78,192 82,189 85,185 88,181 91,176 95,170 98,164 101,158 105,152 108,146 111,140 114,135 118,130 121,126 124,122 127,118 131,114 134,111 137,108 141,106 144,103 147,101 150,99 154,97 157,95 160,93 163,92 167,90 170,89 173,87 177,86 180,85 183,84 186,83 190,82 193,82 196,81 199,80 203,79 206,79 209,78 213,78 216,77 219,77 222,76 226,76 229,75 232,75 235,74 239,74 242,74 245,73 249,73 252,73 255,73 258,72 262,72 265,72 268,72 271,71 275,71 278,71 281,71 285,71 288,70 291,70 294,70 298,70 301,70 304,70 307,69 311,69 314,69 317,69 321,69 324,69 327,69 330,69 334,68 337,68 340,68 343,68 347,68 350,68 353,68 357,68 360,68 363,68 366,68 370,67 373,67 376,67 379,67 383,67 386,67 389,67 393,67 396,67 399,67 402,67 406,67 409,67 412,67 415,67 419,67 422,67" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="287" y1="196" x2="287" y2="70" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="287" y="212" fill="#e3bd6e" font-size="11" text-anchor="middle">1</text>
        <text x="76" y="186" fill="#ff8aa0" font-size="10">low T</text>
        <text x="404" y="212" fill="#b6c2cf" font-size="11">T/&#920;</text>
        <text x="20" y="46" fill="#b6c2cf" font-size="10">C/3Nk</text>
      </svg>`,
      figCaption: "Curve saturates at the classical value for T much greater than the Debye temperature.",
      opts: ["$C\\propto T$", "$C\\propto T^{2}$", "$C\\propto T^{3}$", "$C\\propto e^{-\\Theta_D/T}$"],
      ans: 2,
      sol: "In 3D the Debye model gives $C=\\dfrac{12\\pi^4}{5}Nk_B\\left(\\dfrac{T}{\\Theta_D}\\right)^3$: the famous $T^3$ law. Linear $T$ is the ELECTRONIC contribution in a metal, and the exponential is the EINSTEIN model, which wrongly freezes out too fast.",
      tags: ["debye","t-cubed"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-04", n: 4, lane: "statmech", sub: "langevin", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is the classical Langevin curve $M/M_s=L(x)=\\coth x-1/x$ against $x=\\mu B/k_BT$, with the small-$x$ tangent drawn. For $x\\ll1$ the tangent has slope $1/n$. The integer $n$ is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Langevin function L(x)</text>
        <line x1="64" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="194" x2="64" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="56" x2="436" y2="56" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="296" y="50" fill="#b6c2cf" font-size="10">saturation  M = M_s</text>
        <path d="M64,194 67,192 70,189 73,187 76,185 79,183 82,180 85,178 88,176 91,174 94,171 97,169 100,167 103,165 106,163 108,161 111,159 114,157 117,155 120,153 123,151 126,149 129,147 132,145 135,143 138,142 141,140 144,138 147,137 150,135 153,134 156,132 159,131 162,129 165,128 168,126 171,125 174,124 177,122 180,121 183,120 186,119 189,118 192,116 195,115 198,114 200,113 203,112 206,111 209,110 212,109 215,108 218,108 221,107 224,106 227,105 230,104 233,103 236,103 239,102 242,101 245,101 248,100 251,99 254,99 257,98 260,97 263,97 266,96 269,96 272,95 275,95 278,94 281,94 284,93 286,93 289,92 292,92 295,91 298,91 301,90 304,90 307,90 310,89 313,89 316,88 319,88 322,88 325,87 328,87 331,87 334,86 337,86 340,86 343,85 346,85 349,85 352,84 355,84 358,84 361,84 364,83 367,83 370,83 373,83 376,82 378,82 381,82 384,82 387,81 390,81 393,81 396,81 399,80 402,80 405,80 408,80 411,80 414,79 417,79 420,79" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <path d="M64,194 165,116" fill="none" stroke="#ff8aa0" stroke-width="1.8" stroke-dasharray="6 3"/>
        <text x="150" y="136" fill="#ff8aa0" font-size="10">small-x tangent</text>
        <text x="416" y="210" fill="#b6c2cf" font-size="11">x</text>
        <text x="20" y="48" fill="#b6c2cf" font-size="10">M/M_s</text>
      </svg>`,
      figCaption: "Curie regime is the straight part near the origin.",
      opts: [],
      ans: "2.9 to 3.1",
      sol: "Expanding $\\coth x=\\dfrac1x+\\dfrac{x}{3}-\\dfrac{x^3}{45}+\\cdots$ gives $L(x)\\approx x/3$, so the slope is $1/3$ and $n=3$. This is exactly the origin of the Curie law $\\chi=\\dfrac{n\\mu^2\\mu_0}{3k_BT}$ - the $3$ in the denominator IS this slope.",
      tags: ["langevin","curie-law"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-05", n: 5, lane: "quantum", sub: "stern-gerlach", type: "MCQ", marks: 2, diff: "apex",
      stem: "In the Stern-Gerlach setup shown, a beam of neutral silver atoms (ground state, one unpaired $5s$ electron, $L=0$) passes through an inhomogeneous magnetic field. The number of distinct spots observed on the screen is",
      figSvg: `<svg viewBox="0 0 470 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Stern-Gerlach experiment</text>
        <rect x="28" y="104" width="42" height="34" fill="#152028" stroke="#8aa0b5"/>
        <text x="30" y="154" fill="#b6c2cf" font-size="10">oven</text>
        <line x1="70" y1="121" x2="150" y2="121" stroke="#7ec8ff" stroke-width="2"/>
        <polygon points="196,64 300,64 300,96 240,96" fill="#1a2836" stroke="#e3bd6e" stroke-width="1.6"/>
        <polygon points="196,178 300,178 300,146 240,146" fill="#1a2836" stroke="#e3bd6e" stroke-width="1.6"/>
        <text x="252" y="84" fill="#e3bd6e" font-size="12">N</text>
        <text x="252" y="170" fill="#e3bd6e" font-size="12">S</text>
        <text x="306" y="60" fill="#c5d4e4" font-size="9">non-uniform B</text>
        <line x1="150" y1="121" x2="248" y2="121" stroke="#7ec8ff" stroke-width="2"/>
        <path d="M248,121 C300,121 330,100 396,88" fill="none" stroke="#9ad7a8" stroke-width="2"/>
        <path d="M248,121 C300,121 330,142 396,154" fill="none" stroke="#9ad7a8" stroke-width="2"/>
        <line x1="404" y1="46" x2="404" y2="200" stroke="#c5d4e4" stroke-width="3"/>
        <text x="380" y="216" fill="#c5d4e4" font-size="10">screen</text>
        <ellipse cx="404" cy="88" rx="5" ry="9" fill="#ff8aa0"/>
        <ellipse cx="404" cy="154" rx="5" ry="9" fill="#ff8aa0"/>
        <text x="416" y="92" fill="#ff8aa0" font-size="10">up</text>
        <text x="416" y="158" fill="#ff8aa0" font-size="10">down</text>
      </svg>`,
      figCaption: "Classically a continuous smear would be expected; quantum mechanically it is discrete.",
      opts: ["$1$", "$2$", "$3$", "a continuous band"],
      ans: 1,
      sol: "With $L=0$ the magnetic moment is pure spin, $S=1/2$, so $m_s=\\pm1/2$ gives $2S+1=2$ beams. Three spots would need $S=1$ (or $L=1$), and a continuous band is the CLASSICAL prediction that the experiment famously refuted.",
      tags: ["spin","space-quantisation"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-06", n: 6, lane: "mathphys", sub: "vector-calculus", type: "MCQ", marks: 2, diff: "apex",
      stem: "Three plane vector fields are sketched. Field $A$ points radially outward, $B$ circulates about the centre, and $C$ is the shear field $\\mathbf{F}=(y,x)$. Which field has BOTH zero divergence and zero curl everywhere?",
      figSvg: `<svg viewBox="0 0 460 210" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="208" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">three plane vector fields</text>
        <rect x="32" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        <rect x="162" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        <rect x="292" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        <line x1="50" y1="136" x2="40" y2="146" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="40,146 42,141 45,144" fill="#7ec8ff"/><line x1="50" y1="112" x2="37" y2="116" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="37,116 40,113 42,117" fill="#7ec8ff"/><line x1="50" y1="88" x2="37" y2="84" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="37,84 42,83 40,87" fill="#7ec8ff"/><line x1="50" y1="64" x2="40" y2="54" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="40,54 45,56 42,59" fill="#7ec8ff"/><line x1="74" y1="136" x2="70" y2="149" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="70,149 69,144 73,146" fill="#7ec8ff"/><line x1="74" y1="112" x2="64" y2="122" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="64,122 66,117 69,120" fill="#7ec8ff"/><line x1="74" y1="88" x2="64" y2="78" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="64,78 69,80 66,83" fill="#7ec8ff"/><line x1="74" y1="64" x2="70" y2="51" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="70,51 73,54 69,56" fill="#7ec8ff"/><line x1="98" y1="136" x2="102" y2="149" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="102,149 99,146 103,144" fill="#7ec8ff"/><line x1="98" y1="112" x2="108" y2="122" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="108,122 103,120 106,117" fill="#7ec8ff"/><line x1="98" y1="88" x2="108" y2="78" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="108,78 106,83 103,80" fill="#7ec8ff"/><line x1="98" y1="64" x2="102" y2="51" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="102,51 103,56 99,54" fill="#7ec8ff"/><line x1="122" y1="136" x2="132" y2="146" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="132,146 127,144 130,141" fill="#7ec8ff"/><line x1="122" y1="112" x2="135" y2="116" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="135,116 130,117 132,113" fill="#7ec8ff"/><line x1="122" y1="88" x2="135" y2="84" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="135,84 132,87 130,83" fill="#7ec8ff"/><line x1="122" y1="64" x2="132" y2="54" stroke="#7ec8ff" stroke-width="1.5"/><polygon points="132,54 130,59 127,56" fill="#7ec8ff"/>
        <line x1="180" y1="136" x2="190" y2="146" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="190,146 185,144 188,141" fill="#e3bd6e"/><line x1="180" y1="112" x2="184" y2="125" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="184,125 181,122 185,120" fill="#e3bd6e"/><line x1="180" y1="88" x2="176" y2="101" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="176,101 175,96 179,98" fill="#e3bd6e"/><line x1="180" y1="64" x2="170" y2="74" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="170,74 172,69 175,72" fill="#e3bd6e"/><line x1="204" y1="136" x2="217" y2="140" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="217,140 212,141 214,137" fill="#e3bd6e"/><line x1="204" y1="112" x2="214" y2="122" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="214,122 209,120 212,117" fill="#e3bd6e"/><line x1="204" y1="88" x2="194" y2="98" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="194,98 196,93 199,96" fill="#e3bd6e"/><line x1="204" y1="64" x2="191" y2="68" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="191,68 194,65 196,69" fill="#e3bd6e"/><line x1="228" y1="136" x2="241" y2="132" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="241,132 238,135 236,131" fill="#e3bd6e"/><line x1="228" y1="112" x2="238" y2="102" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="238,102 236,107 233,104" fill="#e3bd6e"/><line x1="228" y1="88" x2="218" y2="78" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="218,78 223,80 220,83" fill="#e3bd6e"/><line x1="228" y1="64" x2="215" y2="60" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="215,60 220,59 218,63" fill="#e3bd6e"/><line x1="252" y1="136" x2="262" y2="126" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="262,126 260,131 257,128" fill="#e3bd6e"/><line x1="252" y1="112" x2="256" y2="99" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="256,99 257,104 253,102" fill="#e3bd6e"/><line x1="252" y1="88" x2="248" y2="75" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="248,75 251,78 247,80" fill="#e3bd6e"/><line x1="252" y1="64" x2="242" y2="54" stroke="#e3bd6e" stroke-width="1.5"/><polygon points="242,54 247,56 244,59" fill="#e3bd6e"/>
        <line x1="310" y1="136" x2="300" y2="146" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="300,146 302,141 305,144" fill="#9ad7a8"/><line x1="310" y1="112" x2="306" y2="125" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="306,125 305,120 309,122" fill="#9ad7a8"/><line x1="310" y1="88" x2="314" y2="101" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="314,101 311,98 315,96" fill="#9ad7a8"/><line x1="310" y1="64" x2="320" y2="74" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="320,74 315,72 318,69" fill="#9ad7a8"/><line x1="334" y1="136" x2="321" y2="140" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="321,140 324,137 326,141" fill="#9ad7a8"/><line x1="334" y1="112" x2="324" y2="122" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="324,122 326,117 329,120" fill="#9ad7a8"/><line x1="334" y1="88" x2="344" y2="98" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="344,98 339,96 342,93" fill="#9ad7a8"/><line x1="334" y1="64" x2="347" y2="68" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="347,68 342,69 344,65" fill="#9ad7a8"/><line x1="358" y1="136" x2="345" y2="132" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="345,132 350,131 348,135" fill="#9ad7a8"/><line x1="358" y1="112" x2="348" y2="102" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="348,102 353,104 350,107" fill="#9ad7a8"/><line x1="358" y1="88" x2="368" y2="78" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="368,78 366,83 363,80" fill="#9ad7a8"/><line x1="358" y1="64" x2="371" y2="60" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="371,60 368,63 366,59" fill="#9ad7a8"/><line x1="382" y1="136" x2="372" y2="126" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="372,126 377,128 374,131" fill="#9ad7a8"/><line x1="382" y1="112" x2="378" y2="99" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="378,99 381,102 377,104" fill="#9ad7a8"/><line x1="382" y1="88" x2="386" y2="75" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="386,75 387,80 383,78" fill="#9ad7a8"/><line x1="382" y1="64" x2="392" y2="54" stroke="#9ad7a8" stroke-width="1.5"/><polygon points="392,54 390,59 387,56" fill="#9ad7a8"/>
        <text x="86" y="174" fill="#7ec8ff" font-size="12" text-anchor="middle">A</text>
        <text x="216" y="174" fill="#e3bd6e" font-size="12" text-anchor="middle">B</text>
        <text x="346" y="174" fill="#9ad7a8" font-size="12" text-anchor="middle">C</text>
        <text x="86" y="192" fill="#b6c2cf" font-size="9" text-anchor="middle">radial</text>
        <text x="216" y="192" fill="#b6c2cf" font-size="9" text-anchor="middle">circulating</text>
        <text x="346" y="192" fill="#b6c2cf" font-size="9" text-anchor="middle">shear (y, x)</text>
      </svg>`,
      figCaption: "Judge by the formulae, not by how swirly the arrows look.",
      opts: ["$A$", "$B$", "$C$", "none of them"],
      ans: 2,
      sol: "For $\\mathbf{F}=(y,x)$: $\\nabla\\cdot\\mathbf{F}=\\partial_x y+\\partial_y x=0$ and $(\\nabla\\times\\mathbf{F})_z=\\partial_x x-\\partial_y y=1-1=0$. Both vanish. $A=(x,y)$ has divergence $2$; $B=(-y,x)$ has curl $2$. Field $C$ LOOKS rotational, which is the trap - the eye is not a reliable curl meter.",
      tags: ["divergence","curl"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-07", n: 7, lane: "em", sub: "dipole-radiation", type: "MCQ", marks: 2, diff: "apex",
      stem: "The polar plot is the radiated power per unit solid angle of an oscillating electric dipole, $dP/d\\Omega\\propto\\sin^2\\theta$, with the dipole along the vertical axis. Relative to its maximum, the intensity radiated at $\\theta=30^{\\circ}$ is",
      figSvg: `<svg viewBox="0 0 470 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">dipole radiation pattern</text>
        <line x1="236" y1="34" x2="236" y2="222" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <line x1="120" y1="128" x2="352" y2="128" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="M236,128 236,128 236,128 236,127 236,127 236,127 236,126 237,125 237,124 237,124 237,123 238,122 238,120 239,119 240,118 241,117 242,115 243,114 244,113 245,111 246,110 248,108 250,107 251,106 253,105 255,103 257,102 259,101 261,100 263,99 266,98 268,98 270,97 273,96 275,96 278,96 280,96 283,96 286,96 288,96 291,96 293,97 295,98 298,99 300,99 302,101 304,102 306,103 308,105 310,106 312,108 313,109 315,111 316,113 317,115 318,117 319,119 319,121 320,124 320,126 320,128 320,130 320,132 319,135 319,137 318,139 317,141 316,143 315,145 313,147 312,148 310,150 308,151 306,153 304,154 302,155 300,157 298,157 295,158 293,159 291,160 288,160 286,160 283,160 280,160 278,160 275,160 273,160 270,159 268,158 266,158 263,157 261,156 259,155 257,154 255,153 253,151 251,150 250,149 248,148 246,146 245,145 244,143 243,142 242,141 241,139 240,138 239,137 238,136 238,134 237,133 237,132 237,132 237,131 236,130 236,129 236,129 236,129 236,128 236,128 236,128 236,128 236,128 236,129 236,129 236,129 236,130 235,131 235,132 235,132 235,133 234,134 234,136 233,137 232,138 231,139 230,141 229,142 228,143 227,145 226,146 224,148 222,149 221,150 219,151 217,153 215,154 213,155 211,156 209,157 206,158 204,158 202,159 199,160 197,160 194,160 192,160 189,160 186,160 184,160 181,160 179,159 177,158 174,157 172,157 170,155 168,154 166,153 164,151 162,150 160,148 159,147 157,145 156,143 155,141 154,139 153,137 153,135 152,132 152,130 152,128 152,126 152,124 153,121 153,119 154,117 155,115 156,113 157,111 159,109 160,108 162,106 164,105 166,103 168,102 170,101 172,99 174,99 177,98 179,97 181,96 184,96 186,96 189,96 192,96 194,96 197,96 199,96 202,97 204,98 206,98 209,99 211,100 213,101 215,102 217,103 219,105 221,106 222,107 224,108 226,110 227,111 228,113 229,114 230,115 231,117 232,118 233,119 234,120 234,122 235,123 235,124 235,124 235,125 236,126 236,127 236,127 236,127 236,128 236,128 236,128 Z" fill="rgba(126,200,255,0.13)" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="236" y1="128" x2="236" y2="22" stroke="#e3bd6e" stroke-width="2.4"/>
        <polygon points="231,32 236,22 241,32" fill="#e3bd6e"/>
        <text x="246" y="20" fill="#e3bd6e" font-size="11">p (dipole axis)</text>
        <line x1="236" y1="128" x2="246" y2="110" stroke="#ff8aa0" stroke-width="1.8"/>
        <text x="252" y="98" fill="#ff8aa0" font-size="11">30&#176;</text>
        <text x="328" y="128" fill="#9ad7a8" font-size="10">max at 90&#176;</text>
        <text x="236" y="240" fill="#b6c2cf" font-size="10" text-anchor="middle">no radiation along the axis</text>
      </svg>`,
      figCaption: "Doughnut pattern: zero along the dipole axis, maximum broadside.",
      opts: ["$1/4$", "$1/2$", "$\\sqrt{3}/2$", "$3/4$"],
      ans: 0,
      sol: "$\\dfrac{dP/d\\Omega(30^{\\circ})}{dP/d\\Omega(90^{\\circ})}=\\dfrac{\\sin^2 30^{\\circ}}{\\sin^2 90^{\\circ}}=\\dfrac{(1/2)^2}{1}=\\dfrac14$. Answering $1/2$ forgets to SQUARE the sine; $3/4$ is $\\cos^2 30^{\\circ}$.",
      tags: ["larmor","radiation-pattern"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-08", n: 8, lane: "quantum", sub: "bloch-sphere", type: "MSQ", marks: 2, diff: "apex",
      stem: "The Bloch sphere is shown with the north pole $|0\\rangle$, south pole $|1\\rangle$ and a state $|\\psi\\rangle$ marked on the equator along $+x$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Bloch sphere</text>
        <circle cx="212" cy="130" r="82" fill="rgba(126,200,255,0.06)" stroke="#7ec8ff" stroke-width="1.8"/>
        <ellipse cx="212" cy="130" rx="82" ry="26" fill="none" stroke="#5a6a7a" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="212" y1="212" x2="212" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="120" y1="130" x2="304" y2="130" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="158" y1="170" x2="266" y2="90" stroke="#8aa0b5" stroke-width="1" stroke-dasharray="3 2"/>
        <circle cx="212" cy="48" r="4.5" fill="#9ad7a8"/>
        <text x="222" y="44" fill="#9ad7a8" font-size="12">|0&#10217;</text>
        <circle cx="212" cy="212" r="4.5" fill="#9ad7a8"/>
        <text x="222" y="226" fill="#9ad7a8" font-size="12">|1&#10217;</text>
        <line x1="212" y1="130" x2="294" y2="130" stroke="#ff8aa0" stroke-width="2.4"/>
        <circle cx="294" cy="130" r="5" fill="#ff8aa0"/>
        <text x="300" y="122" fill="#ff8aa0" font-size="12">&#968;</text>
        <text x="300" y="150" fill="#b6c2cf" font-size="10">+x</text>
        <text x="196" y="98" fill="#e3bd6e" font-size="11">&#952;</text>
        <path d="M212,92 A38,38 0 0 1 246,116" fill="none" stroke="#e3bd6e" stroke-width="1.2"/>
      </svg>`,
      figCaption: "Polar angle theta measured from the +z axis; the marked state has theta = 90 degrees.",
      opts: [
        "$|\\psi\\rangle=\\dfrac{1}{\\sqrt{2}}\\left(|0\\rangle+|1\\rangle\\right)$",
        "A measurement in the $\\{|0\\rangle,|1\\rangle\\}$ basis yields each outcome with probability $1/2$",
        "Antipodal points on the sphere represent ORTHOGONAL states",
        "$|\\psi\\rangle$ and $|1\\rangle$ are orthogonal because they are $90^{\\circ}$ apart on the sphere"
      ],
      ans: [0, 1, 2],
      sol: "The $+x$ point is $|+\\rangle=(|0\\rangle+|1\\rangle)/\\sqrt2$ (A), giving equal probabilities $|\\langle0|\\psi\\rangle|^2=1/2$ (B). Orthogonality corresponds to ANTIPODAL points, i.e. $180^{\\circ}$ on the sphere (C) - the Bloch angle is twice the Hilbert-space angle. So states $90^{\\circ}$ apart are NOT orthogonal: $\\langle1|\\psi\\rangle=1/\\sqrt2\\neq0$ (D false).",
      tags: ["qubit","bloch","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-09", n: 9, lane: "electronics", sub: "rectifier", type: "MCQ", marks: 2, diff: "apex",
      stem: "The lower trace is the output of a rectifier fed by the sinusoid shown dashed above it, of frequency $50\\,\\mathrm{Hz}$. Reading the output waveform, the circuit and its ripple frequency are",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rectifier output</text>
        <line x1="58" y1="178" x2="436" y2="178" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="212" x2="58" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M58,178 60,172 61,166 63,160 64,153 66,147 67,142 69,136 70,130 72,124 73,119 75,114 76,109 78,104 79,99 81,95 82,90 84,86 85,83 87,79 88,76 90,73 92,70 93,68 95,66 96,64 98,63 99,61 101,61 102,60 104,60 105,60 107,61 108,61 110,63 111,64 113,66 114,68 116,70 117,73 119,76 121,79 122,83 124,86 125,90 127,95 128,99 130,104 131,109 133,114 134,119 136,124 137,130 139,136 140,142 142,147 143,153 145,160 146,166 148,172 150,178 151,184 153,190 154,196 156,203 157,209 159,214 160,220 162,226 163,232 165,237 166,242 168,247 169,252 171,257 172,261 174,266 175,270 177,273 178,277 180,280 182,283 183,286 185,288 186,290 188,292 189,293 191,295 192,295 194,296 195,296 197,296 198,295 200,295 201,293 203,292 204,290 206,288 207,286 209,283 210,280 212,277 214,273 215,270 217,266 218,261 220,257 221,252 223,247 224,242 226,237 227,232 229,226 230,220 232,214 233,209 235,203 236,196 238,190 239,184 241,178 243,172 244,166 246,160 247,153 249,147 250,142 252,136 253,130 255,124 256,119 258,114 259,109 261,104 262,99 264,95 265,90 267,86 268,83 270,79 272,76 273,73 275,70 276,68 278,66 279,64 281,63 282,61 284,61 285,60 287,60 288,60 290,61 291,61 293,63 294,64 296,66 297,68 299,70 300,73 302,76 304,79 305,83 307,86 308,90 310,95 311,99 313,104 314,109 316,114 317,119 319,124 320,130 322,136 323,142 325,147 326,153 328,160 329,166 331,172 332,178 334,184 336,190 337,196 339,203 340,209 342,214 343,220 345,226 346,232 348,237 349,242 351,247 352,252 354,257 355,261 357,266 358,270 360,273 361,277 363,280 365,283 366,286 368,288 369,290 371,292 372,293 374,295 375,295 377,296 378,296 380,296 381,295 383,295 384,293 386,292 387,290 389,288 390,286 392,283 394,280 395,277 397,273 398,270 400,266 401,261 403,257 404,252 406,247 407,242 409,237 410,232 412,226 413,220 415,214 416,209 418,203 419,196 421,190 422,184 424,178" fill="none" stroke="#5a6a7a" stroke-width="1.4" stroke-dasharray="5 3"/>
        <path d="M58,178 60,172 61,166 63,160 64,153 66,147 67,142 69,136 70,130 72,124 73,119 75,114 76,109 78,104 79,99 81,95 82,90 84,86 85,83 87,79 88,76 90,73 92,70 93,68 95,66 96,64 98,63 99,61 101,61 102,60 104,60 105,60 107,61 108,61 110,63 111,64 113,66 114,68 116,70 117,73 119,76 121,79 122,83 124,86 125,90 127,95 128,99 130,104 131,109 133,114 134,119 136,124 137,130 139,136 140,142 142,147 143,153 145,160 146,166 148,172 150,178 151,172 153,166 154,160 156,153 157,147 159,142 160,136 162,130 163,124 165,119 166,114 168,109 169,104 171,99 172,95 174,90 175,86 177,83 178,79 180,76 182,73 183,70 185,68 186,66 188,64 189,63 191,61 192,61 194,60 195,60 197,60 198,61 200,61 201,63 203,64 204,66 206,68 207,70 209,73 210,76 212,79 214,83 215,86 217,90 218,95 220,99 221,104 223,109 224,114 226,119 227,124 229,130 230,136 232,142 233,147 235,153 236,160 238,166 239,172 241,178 243,172 244,166 246,160 247,153 249,147 250,142 252,136 253,130 255,124 256,119 258,114 259,109 261,104 262,99 264,95 265,90 267,86 268,83 270,79 272,76 273,73 275,70 276,68 278,66 279,64 281,63 282,61 284,61 285,60 287,60 288,60 290,61 291,61 293,63 294,64 296,66 297,68 299,70 300,73 302,76 304,79 305,83 307,86 308,90 310,95 311,99 313,104 314,109 316,114 317,119 319,124 320,130 322,136 323,142 325,147 326,153 328,160 329,166 331,172 332,178 334,172 336,166 337,160 339,153 340,147 342,142 343,136 345,130 346,124 348,119 349,114 351,109 352,104 354,99 355,95 357,90 358,86 360,83 361,79 363,76 365,73 366,70 368,68 369,66 371,64 372,63 374,61 375,61 377,60 378,60 380,60 381,61 383,61 384,63 386,64 387,66 389,68 390,70 392,73 394,76 395,79 397,83 398,86 400,90 401,95 403,99 404,104 406,109 407,114 409,119 410,124 412,130 413,136 415,142 416,147 418,153 419,160 421,166 422,172 424,178" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="300" y="292" fill="#5a6a7a" font-size="10">input 50 Hz</text>
        <text x="300" y="52" fill="#7ec8ff" font-size="10">output</text>
        <text x="418" y="194" fill="#b6c2cf" font-size="11">t</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">V</text>
      </svg>`,
      figCaption: "Every negative half-cycle appears flipped above the axis - none are missing.",
      opts: [
        "half-wave rectifier, ripple $50\\,\\mathrm{Hz}$",
        "full-wave rectifier, ripple $50\\,\\mathrm{Hz}$",
        "full-wave rectifier, ripple $100\\,\\mathrm{Hz}$",
        "bridge rectifier, ripple $25\\,\\mathrm{Hz}$"
      ],
      ans: 2,
      sol: "Both half-cycles are conducted and inverted, so it is FULL-wave: the output completes two humps per input cycle and the ripple fundamental is $2\\times50=100\\,\\mathrm{Hz}$. A half-wave circuit would show gaps where the negative half-cycles were removed and would ripple at $50\\,\\mathrm{Hz}$.",
      tags: ["rectifier","ripple"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-10", n: 10, lane: "optics", sub: "newton-rings", type: "NAT", marks: 2, diff: "apex",
      stem: "Newton's rings are formed by reflection between a plano-convex lens of radius of curvature $R=1.00\\,\\mathrm{m}$ and a flat plate, with light of wavelength $600\\,\\mathrm{nm}$. Using $r_n^2=nR\\lambda$ for DARK rings, the radius of the 4th dark ring, in millimetres (two decimal places), is",
      figSvg: `<svg viewBox="0 0 470 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Newton's rings</text>
        <path d="M56,150 A210,210 0 0 1 300,150" fill="rgba(126,200,255,0.10)" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="56" y1="150" x2="300" y2="150" stroke="#c5d4e4" stroke-width="3"/>
        <rect x="56" y="150" width="244" height="16" fill="#152028" stroke="#8aa0b5"/>
        <text x="60" y="182" fill="#b6c2cf" font-size="10">flat plate</text>
        <text x="150" y="76" fill="#7ec8ff" font-size="10">plano-convex lens, R = 1.00 m</text>
        <line x1="178" y1="150" x2="178" y2="128" stroke="#e3bd6e" stroke-width="1.4"/>
        <text x="184" y="142" fill="#e3bd6e" font-size="10">air film</text>
        <circle cx="392" cy="126" r="54" fill="none" stroke="#5a6a7a" stroke-width="1"/>
        <circle cx="392" cy="126" r="42" fill="none" stroke="#c5d4e4" stroke-width="2.6"/>
        <circle cx="392" cy="126" r="30" fill="none" stroke="#5a6a7a" stroke-width="1"/>
        <circle cx="392" cy="126" r="17" fill="none" stroke="#c5d4e4" stroke-width="2.2"/>
        <circle cx="392" cy="126" r="3" fill="#0b1118" stroke="#c5d4e4"/>
        <text x="392" y="198" fill="#b6c2cf" font-size="10" text-anchor="middle">ring pattern</text>
        <text x="392" y="212" fill="#c5d4e4" font-size="9" text-anchor="middle">centre is DARK</text>
      </svg>`,
      figCaption: "Rings crowd together as n increases because r grows only as the square root of n.",
      opts: [],
      ans: "1.53 to 1.56",
      sol: "$r_4=\\sqrt{nR\\lambda}=\\sqrt{4\\times1.00\\times600\\times10^{-9}}=\\sqrt{2.4\\times10^{-6}}=1.549\\times10^{-3}\\,\\mathrm{m}\\approx1.55\\,\\mathrm{mm}$. Note $r\\propto\\sqrt{n}$, so the 4th ring is only twice the first - not four times.",
      tags: ["newton-rings","interference"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-11", n: 11, lane: "solid", sub: "phonon-dispersion", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the phonon dispersion $\\omega(q)$ of a one-dimensional DIATOMIC chain (masses $m$ and $M>m$) across the first Brillouin zone. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">diatomic chain dispersion</text>
        <line x1="64" y1="194" x2="408" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="236" y1="194" x2="236" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="194" x2="64" y2="40" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <line x1="408" y1="194" x2="408" y2="40" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <rect x="64" y="82" width="344" height="33" fill="rgba(255,138,160,0.13)"/>
        <path d="M64,115 67,115 70,115 73,116 75,116 78,116 81,117 84,118 87,118 90,119 93,120 96,121 98,122 101,123 104,124 107,125 110,126 113,127 116,129 118,130 121,131 124,132 127,134 130,135 133,137 136,138 139,139 141,141 144,142 147,144 150,145 153,147 156,148 159,150 161,151 164,153 167,154 170,156 173,158 176,159 179,161 182,162 184,164 187,166 190,167 193,169 196,171 199,172 202,174 204,176 207,177 210,179 213,181 216,182 219,184 222,186 225,187 227,189 230,191 233,192 236,194 239,192 242,191 245,189 247,187 250,186 253,184 256,182 259,181 262,179 265,177 268,176 270,174 273,172 276,171 279,169 282,167 285,166 288,164 290,162 293,161 296,159 299,158 302,156 305,154 308,153 311,151 313,150 316,148 319,147 322,145 325,144 328,142 331,141 333,139 336,138 339,137 342,135 345,134 348,132 351,131 354,130 356,129 359,127 362,126 365,125 368,124 371,123 374,122 376,121 379,120 382,119 385,118 388,118 391,117 394,116 397,116 399,116 402,115 405,115 408,115" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <path d="M64,82 67,82 70,82 73,82 75,82 78,81 81,81 84,81 87,80 90,80 93,79 96,79 98,78 101,77 104,77 107,76 110,75 113,75 116,74 118,73 121,73 124,72 127,71 130,71 133,70 136,69 139,69 141,68 144,67 147,67 150,66 153,66 156,65 159,65 161,64 164,64 167,63 170,63 173,62 176,62 179,61 182,61 184,61 187,60 190,60 193,60 196,59 199,59 202,59 204,59 207,58 210,58 213,58 216,58 219,58 222,58 225,57 227,57 230,57 233,57 236,57 239,57 242,57 245,57 247,57 250,58 253,58 256,58 259,58 262,58 265,58 268,59 270,59 273,59 276,59 279,60 282,60 285,60 288,61 290,61 293,61 296,62 299,62 302,63 305,63 308,64 311,64 313,65 316,65 319,66 322,66 325,67 328,67 331,68 333,69 336,69 339,70 342,71 345,71 348,72 351,73 354,73 356,74 359,75 362,75 365,76 368,77 371,77 374,78 376,79 379,79 382,80 385,80 388,81 391,81 394,81 397,82 399,82 402,82 405,82 408,82" fill="none" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="214" y="49" fill="#e3bd6e" font-size="11">optical</text>
        <text x="298" y="178" fill="#7ec8ff" font-size="11">acoustic</text>
        <text x="64" y="210" fill="#b6c2cf" font-size="10" text-anchor="middle">-&#960;/a</text>
        <text x="408" y="210" fill="#b6c2cf" font-size="10" text-anchor="middle">+&#960;/a</text>
        <text x="236" y="210" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="72" y="102" fill="#ff8aa0" font-size="10">gap</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="11">&#969;</text>
        <text x="424" y="210" fill="#b6c2cf" font-size="11">q</text>
      </svg>`,
      figCaption: "Two branches; a frequency gap opens at the zone boundary.",
      opts: [
        "The acoustic branch satisfies $\\omega\\to0$ linearly as $q\\to0$",
        "A gap opens at the zone boundary $q=\\pm\\pi/a$ because the two masses differ",
        "In the optical branch at $q\\to0$ the two atoms in a cell move in ANTIPHASE",
        "The group velocity $d\\omega/dq$ is maximum at the zone boundary"
      ],
      ans: [0, 1, 2],
      sol: "Acoustic branch is linear (sound) near $q=0$ (A). The gap at $\\pm\\pi/a$ closes only if $m=M$ (B). Optical modes at $q=0$ have the sublattices vibrating against each other, keeping the centre of mass fixed (C). Both branches FLATTEN at the zone boundary, so $d\\omega/dq\\to0$ there - the group velocity is a MINIMUM, not a maximum (D false).",
      tags: ["phonons","brillouin-zone","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-12", n: 12, lane: "relativity", sub: "velocity-addition", type: "MCQ", marks: 2, diff: "apex",
      stem: "In the frame $S$ of the figure, rocket $A$ moves right at $0.8c$ and rocket $B$ moves left at $0.8c$. The speed of $B$ as measured in the rest frame of $A$ is",
      figSvg: `<svg viewBox="0 0 460 220" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="218" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="22" fill="#e6edf3" font-size="13" text-anchor="middle">frame S (ground)</text>
        <line x1="34" y1="140" x2="428" y2="140" stroke="#8aa0b5" stroke-width="1.6"/>
        <text x="410" y="158" fill="#b6c2cf" font-size="11">x</text>
        <polygon points="150,102 196,102 210,114 196,126 150,126" fill="#152028" stroke="#7ec8ff" stroke-width="1.8"/>
        <text x="164" y="119" fill="#7ec8ff" font-size="12">A</text>
        <line x1="214" y1="114" x2="268" y2="114" stroke="#7ec8ff" stroke-width="2.2"/>
        <polygon points="262,108 278,114 262,120" fill="#7ec8ff"/>
        <text x="222" y="102" fill="#7ec8ff" font-size="11">0.8c</text>
        <polygon points="310,102 264,102 250,114 264,126 310,126" fill="#152028" stroke="#e3bd6e" stroke-width="1.8" transform="translate(46,52)"/>
        <text x="342" y="171" fill="#e3bd6e" font-size="12">B</text>
        <line x1="292" y1="166" x2="238" y2="166" stroke="#e3bd6e" stroke-width="2.2"/>
        <polygon points="244,160 228,166 244,172" fill="#e3bd6e"/>
        <text x="238" y="158" fill="#e3bd6e" font-size="11">0.8c</text>
        <text x="230" y="206" fill="#c5d4e4" font-size="10" text-anchor="middle">closing rate in S = 1.6c (a coordinate rate, not an object speed)</text>
      </svg>`,
      figCaption: "Relative velocity must be transformed, not simply added.",
      opts: [
        "$1.60c$",
        "$0.98c$",
        "$0.80c$",
        "$c$"
      ],
      ans: 1,
      sol: "Relativistic addition: $u'=\\dfrac{u-v}{1-uv/c^2}$ with $u=-0.8c$, $v=+0.8c$ gives $u'=\\dfrac{-1.6c}{1+0.64}=-0.976c$, i.e. $\\approx0.98c$. The $1.6c$ figure is only a CLOSING RATE in $S$ - a coordinate rate, not any object's speed - so it does not violate relativity.",
      tags: ["velocity-addition","special-relativity"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
