/* PAPERFORGE — APEX FIG VII · quantum stats, waveguides, gratings, BJT, superconductivity, Bessel
   Original problems (not PYQ copies). Curves COMPUTED from the physics:
   Bose/Fermi/Boltzmann occupations, waveguide dispersion, N-slit grating,
   transistor output family, Hc(T) parabola, Bessel functions. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-7"] = {
  id: "pf-apex-fig-7",
  label: "APEX FIGURES VII — GATE sting (quantum stats · waveguide · grating · BJT · 12 Q)",
  series: "APEX-FIG",
  stage: "F7",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 7. Twelve subtopics not used in Fig I-VI.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF7-01", n: 1, lane: "em", sub: "lens-maker", type: "MCQ", marks: 2, diff: "apex",
      stem: "A thin lens has one convex surface of radius $R_1=+20\\,\\mathrm{cm}$ and one concave surface of radius $R_2=+60\\,\\mathrm{cm}$ (both centres of curvature to the right), and refractive index $n=1.5$, as drawn. Its focal length is",
      figSvg: `<svg viewBox="0 0 470 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">meniscus lens (n = 1.5)</text>
        <line x1="30" y1="122" x2="440" y2="122" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="M196,44 A150,150 0 0 1 196,200 A320,320 0 0 0 196,44 Z" fill="rgba(126,200,255,0.16)" stroke="#7ec8ff" stroke-width="2"/>
        <text x="120" y="70" fill="#7ec8ff" font-size="11">convex face</text>
        <text x="286" y="70" fill="#e3bd6e" font-size="11">concave face</text>
        <text x="128" y="88" fill="#7ec8ff" font-size="10">R1 = +20 cm</text>
        <text x="290" y="88" fill="#e3bd6e" font-size="10">R2 = +60 cm</text>
        <line x1="30" y1="122" x2="30" y2="122" stroke="#8aa0b5"/>
        <text x="216" y="214" fill="#c5d4e4" font-size="10">both centres of curvature lie to the RIGHT</text>
      </svg>`,
      figCaption: "Use the lens-maker equation with a consistent sign convention.",
      opts: ["$+30\\,\\mathrm{cm}$", "$+60\\,\\mathrm{cm}$", "$-30\\,\\mathrm{cm}$", "$+15\\,\\mathrm{cm}$"],
      ans: 1,
      sol: "$\\dfrac1f=(n-1)\\left(\\dfrac1{R_1}-\\dfrac1{R_2}\\right)=0.5\\left(\\dfrac1{20}-\\dfrac1{60}\\right)=0.5\\times\\dfrac{1}{30}=\\dfrac1{60}$, so $f=+60\\,\\mathrm{cm}$: still converging. Dropping the minus sign between the curvature terms gives the trap $+30\\,\\mathrm{cm}$.",
      tags: ["lens-maker","sign-convention"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-02", n: 2, lane: "statmech", sub: "quantum-statistics", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure compares the mean occupation number $\\langle n\\rangle$ for Bose-Einstein, Fermi-Dirac and Maxwell-Boltzmann statistics, plotted against $x=(E-\\mu)/k_BT>0$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">occupation number vs (E - mu)/kT</text>
        <line x1="66" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="66" y1="196" x2="66" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="66" y1="127" x2="436" y2="127" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="40" y="131" fill="#b6c2cf" font-size="10">1</text>
        <path d="M66,74 69,81 72,87 75,93 78,98 81,103 84,108 87,112 89,116 92,119 95,122 98,126 101,129 104,131 107,134 110,136 113,139 116,141 119,143 122,145 125,147 128,148 131,150 133,152 136,153 139,155 142,156 145,157 148,159 151,160 154,161 157,162 160,163 163,164 166,165 169,166 172,167 175,168 177,169 180,169 183,170 186,171 189,172 192,172 195,173 198,174 201,174 204,175 207,175 210,176 213,176 216,177 219,178 221,178 224,178 227,179 230,179 233,180 236,180 239,181 242,181 245,181 248,182 251,182 254,182 257,183 260,183 263,183 265,184 268,184 271,184 274,185 277,185 280,185 283,185 286,186 289,186 292,186 295,186 298,187 301,187 304,187 307,187 309,188 312,188 315,188 318,188 321,188 324,188 327,189 330,189 333,189 336,189 339,189 342,189 345,190 348,190 351,190 353,190 356,190 359,190 362,190 365,191 368,191 371,191 374,191 377,191 380,191 383,191 386,191 389,191 392,192 395,192 397,192 400,192 403,192 406,192 409,192 412,192 415,192 418,192" fill="none" stroke="#ff8aa0" stroke-width="2.3"/>
        <path d="M66,152 69,153 72,154 75,155 78,156 81,156 84,157 87,158 89,159 92,160 95,160 98,161 101,162 104,163 107,163 110,164 113,165 116,165 119,166 122,167 125,167 128,168 131,168 133,169 136,170 139,170 142,171 145,171 148,172 151,172 154,173 157,173 160,174 163,174 166,175 169,175 172,176 175,176 177,176 180,177 183,177 186,178 189,178 192,178 195,179 198,179 201,179 204,180 207,180 210,180 213,181 216,181 219,181 221,182 224,182 227,182 230,183 233,183 236,183 239,183 242,184 245,184 248,184 251,184 254,185 257,185 260,185 263,185 265,186 268,186 271,186 274,186 277,186 280,187 283,187 286,187 289,187 292,187 295,188 298,188 301,188 304,188 307,188 309,188 312,189 315,189 318,189 321,189 324,189 327,189 330,189 333,190 336,190 339,190 342,190 345,190 348,190 351,190 353,191 356,191 359,191 362,191 365,191 368,191 371,191 374,191 377,191 380,191 383,192 386,192 389,192 392,192 395,192 397,192 400,192 403,192 406,192 409,192 412,192 415,192 418,193" fill="none" stroke="#9ad7a8" stroke-width="2.1" stroke-dasharray="6 3"/>
        <path d="M66,169 69,169 72,170 75,170 78,170 81,171 84,171 87,171 89,172 92,172 95,172 98,173 101,173 104,173 107,174 110,174 113,174 116,175 119,175 122,175 125,176 128,176 131,176 133,177 136,177 139,177 142,177 145,178 148,178 151,178 154,179 157,179 160,179 163,179 166,180 169,180 172,180 175,180 177,181 180,181 183,181 186,181 189,182 192,182 195,182 198,182 201,183 204,183 207,183 210,183 213,184 216,184 219,184 221,184 224,184 227,185 230,185 233,185 236,185 239,185 242,186 245,186 248,186 251,186 254,186 257,186 260,187 263,187 265,187 268,187 271,187 274,187 277,188 280,188 283,188 286,188 289,188 292,188 295,189 298,189 301,189 304,189 307,189 309,189 312,189 315,189 318,190 321,190 324,190 327,190 330,190 333,190 336,190 339,190 342,190 345,191 348,191 351,191 353,191 356,191 359,191 362,191 365,191 368,191 371,191 374,192 377,192 380,192 383,192 386,192 389,192 392,192 395,192 397,192 400,192 403,192 406,192 409,193 412,193 415,193 418,193" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="112" y="62" fill="#ff8aa0" font-size="11">Bose-Einstein</text>
        <text x="246" y="153" fill="#9ad7a8" font-size="10">Maxwell-Boltzmann</text>
        <text x="246" y="179" fill="#7ec8ff" font-size="10">Fermi-Dirac</text>
        <text x="412" y="212" fill="#b6c2cf" font-size="11">x</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="10">&#10216;n&#10217;</text>
      </svg>`,
      figCaption: "All three curves merge in the dilute limit at large x.",
      opts: [
        "For $x\\gg1$ all three distributions converge to $e^{-x}$",
        "The Bose-Einstein occupation diverges as $x\\to0^{+}$",
        "The Fermi-Dirac occupation never exceeds $1$",
        "Maxwell-Boltzmann always lies BELOW Fermi-Dirac for every $x>0$"
      ],
      ans: [0, 1, 2],
      sol: "At large $x$ the $\\pm1$ in the denominator is negligible and all three tend to $e^{-x}$ (A). $\\langle n\\rangle_{BE}=1/(e^{x}-1)\\to\\infty$ as $x\\to0^{+}$, the seed of Bose condensation (B). Exclusion caps $\\langle n\\rangle_{FD}\\le1$ (C). But MB $=e^{-x}$ lies ABOVE FD $=1/(e^{x}+1)$ for all $x>0$ - the classical curve sits between BE and FD (D false).",
      tags: ["bose-einstein","fermi-dirac","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-03", n: 3, lane: "em", sub: "waveguide", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the dispersion relation $\\omega(\\beta)$ for a single mode of a hollow metallic waveguide, $\\omega=\\sqrt{\\omega_c^2+c^2\\beta^2}$, with the light line $\\omega=c\\beta$ dashed. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">waveguide dispersion</text>
        <line x1="62" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="194" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,194 414,55" fill="none" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="6 4"/>
        <path d="M62,151 65,151 68,150 72,150 75,150 78,150 81,150 84,150 88,149 91,149 94,149 97,148 100,148 104,148 107,147 110,147 113,146 116,146 120,145 123,144 126,144 129,143 132,142 136,142 139,141 142,140 145,140 148,139 152,138 155,137 158,136 161,136 164,135 168,134 171,133 174,132 177,131 180,130 184,129 187,128 190,127 193,126 196,125 200,124 203,123 206,122 209,121 212,120 216,119 219,118 222,117 225,116 228,115 232,114 235,113 238,112 241,111 244,110 248,109 251,108 254,107 257,106 260,104 264,103 267,102 270,101 273,100 276,99 280,98 283,97 286,95 289,94 292,93 296,92 299,91 302,90 305,89 308,87 312,86 315,85 318,84 321,83 324,82 328,81 331,79 334,78 337,77 340,76 344,75 347,73 350,72 353,71 356,70 360,69 363,68 366,66 369,65 372,64 376,63 379,62 382,60 385,59 388,58 392,57 395,56 398,54 401,53 404,52 408,51 411,50 414,48" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="62" y1="151" x2="436" y2="151" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="24" y="155" fill="#e3bd6e" font-size="11">&#969;c</text>
        <circle cx="62" cy="151" r="4" fill="#e3bd6e"/>
        <text x="300" y="176" fill="#5a6a7a" font-size="10">light line &#969; = c&#946;</text>
        <text x="150" y="70" fill="#7ec8ff" font-size="11">guided mode</text>
        <text x="412" y="210" fill="#b6c2cf" font-size="11">&#946;</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="11">&#969;</text>
      </svg>`,
      figCaption: "The mode curve stays ABOVE the light line and meets the axis at the cutoff.",
      opts: [
        "No propagation occurs for $\\omega<\\omega_c$; the field is evanescent there",
        "The phase velocity $\\omega/\\beta$ exceeds $c$ for every $\\beta>0$",
        "The group velocity $d\\omega/d\\beta$ is less than $c$ and tends to $c$ at large $\\beta$",
        "At cutoff the group velocity equals the phase velocity"
      ],
      ans: [0, 1, 2],
      sol: "Below cutoff $\\beta$ is imaginary and the field decays (A). Since the curve lies above the light line, $v_p=\\omega/\\beta>c$ (B), while $v_g=c^2/v_p<c$ and both approach $c$ asymptotically (C). At cutoff $v_g\\to0$ but $v_p\\to\\infty$, so they are as different as possible, not equal (D false). Note $v_pv_g=c^2$.",
      tags: ["cutoff","phase-group-velocity","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-04", n: 4, lane: "optics", sub: "diffraction-grating", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the far-field intensity of a grating with $N=5$ equally spaced slits. Between two adjacent PRINCIPAL maxima the pattern shows a number of weak secondary maxima. That number is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">N = 5 slit grating</text>
        <line x1="40" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M64,191 65,191 65,190 66,190 66,190 67,190 68,191 68,191 69,192 70,193 70,194 71,195 71,195 72,196 73,196 73,196 74,196 74,195 75,194 76,193 76,192 77,191 78,190 78,189 79,188 79,187 80,187 81,187 81,187 82,188 82,189 83,190 84,191 84,193 85,194 86,195 86,196 87,196 87,195 88,193 89,191 89,187 90,182 90,175 91,168 92,159 92,150 93,140 93,129 94,117 95,106 95,95 96,84 97,75 97,66 98,58 98,53 99,49 100,46 100,46 101,48 101,51 102,57 103,63 103,72 104,81 105,92 105,103 106,114 106,125 107,136 108,147 108,157 109,165 109,173 110,180 111,185 111,190 112,193 113,195 113,196 114,196 114,196 115,195 116,193 116,192 117,190 117,189 118,188 119,187 119,187 120,187 121,187 121,187 122,188 122,189 123,191 124,192 124,193 125,194 125,195 126,195 127,196 127,196 128,196 128,195 129,195 130,194 130,193 131,192 132,192 132,191 133,190 133,190 134,190 135,190 135,190 136,191 136,192 137,192 138,193 138,194 139,195 140,195 140,196 141,196 141,196 142,195 143,195 143,194 144,193 144,192 145,191 146,189 146,188 147,187 148,187 148,187 149,187 149,187 150,188 151,189 151,190 152,192 152,193 153,195 154,196 154,196 155,196 156,195 156,193 157,190 157,185 158,180 159,173 159,165 160,156 160,147 161,136 162,125 162,114 163,102 164,91 164,81 165,72 165,63 166,56 167,51 167,48 168,46 168,46 169,49 170,53 170,59 171,66 172,75 172,84 173,95 173,106 174,118 175,129 175,140 176,150 176,160 177,168 178,176 178,182 179,187 179,191 180,193 181,195 181,196 182,196 183,195 183,194 184,193 184,191 185,190 186,189 186,188 187,187 187,187 188,187 189,187 189,188 190,189 191,190 191,191 192,192 192,193 193,194 194,195 194,196 195,196 195,196 196,196 197,195 197,195 198,194 199,193 199,192 200,191 200,191 201,190 202,190 202,190 203,190 203,191 204,191 205,192 205,193 206,194 207,194 207,195 208,196 208,196 209,196 210,196 210,195 211,195 211,194 212,193 213,191 213,190 214,189 215,188 215,187 216,187 216,187 217,187 218,187 218,188 219,190 219,191 220,192 221,194 221,195 222,196 222,196 223,196 224,194 224,192 225,188 226,184 226,178 227,171 227,162 228,153 229,143 229,132 230,121 230,110 231,99 232,88 232,78 233,69 234,61 234,55 235,50 235,47 236,46 237,47 237,50 238,55 238,61 239,69 240,78 240,88 241,99 242,110 242,121 243,132 243,143 244,153 245,162 245,171 246,178 246,184 247,188 248,192 248,194 249,196 250,196 250,196 251,195 251,194 252,192 253,191 253,190 254,188 254,187 255,187 256,187 256,187 257,187 258,188 258,189 259,190 259,191 260,193 261,194 261,195 262,195 262,196 263,196 264,196 264,196 265,195 265,194 266,194 267,193 267,192 268,191 269,191 269,190 270,190 270,190 271,190 272,191 272,191 273,192 273,193 274,194 275,195 275,195 276,196 277,196 277,196 278,196 278,195 279,194 280,193 280,192 281,191 281,190 282,189 283,188 283,187 284,187 285,187 285,187 286,188 286,189 287,190 288,191 288,193 289,194 289,195 290,196 291,196 291,195 292,193 293,191 293,187 294,182 294,176 295,168 296,160 296,150 297,140 297,129 298,118 299,106 299,95 300,84 300,75 301,66 302,59 302,53 303,49 304,46 304,46 305,48 305,51 306,56 307,63 307,72 308,81 308,91 309,102 310,114 310,125 311,136 312,147 312,156 313,165 313,173 314,180 315,185 315,190 316,193 316,195 317,196 318,196 318,196 319,195 320,193 320,192 321,190 321,189 322,188 323,187 323,187 324,187 324,187 325,187 326,188 326,189 327,191 328,192 328,193 329,194 329,195 330,195 331,196 331,196 332,196 332,195 333,195 334,194 334,193 335,192 336,192 336,191 337,190 337,190 338,190 339,190 339,190 340,191 340,192 341,192 342,193 342,194 343,195 344,195 344,196 345,196 345,196 346,195 347,195 347,194 348,193 348,192 349,191 350,189 350,188 351,187 351,187 352,187 353,187 353,187 354,188 355,189 355,190 356,192 356,193 357,195 358,196 358,196 359,196 359,195 360,193 361,190 361,185 362,180 363,173 363,165 364,157 364,147 365,136 366,125 366,114 367,103 367,92 368,81 369,72 369,63 370,57 371,51 371,48 372,46 372,46 373,49 374,53 374,58 375,66 375,75 376,84 377,95 377,106 378,117 379,129 379,140 380,150 380,159 381,168 382,175 382,182 383,187 383,191 384,193 385,195 385,196 386,196 386,195 387,194 388,193 388,191 389,190 390,189 390,188 391,187 391,187 392,187 393,187 393,188 394,189 394,190 395,191 396,192 396,193 397,194 398,195 398,196 399,196 399,196 400,196 401,195 401,195 402,194 402,193 403,192 404,191 404,191 405,190 406,190 406,190 407,190 407,191 408,191" fill="none" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="236" y1="196" x2="236" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <line x1="304" y1="196" x2="304" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <line x1="168" y1="196" x2="168" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <text x="236" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">m = 0</text>
        <text x="304" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">m = 1</text>
        <text x="168" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">m = -1</text>
        <line x1="270" y1="184" x2="270" y2="152" stroke="#ff8aa0" stroke-width="1"/><text x="270" y="144" fill="#ff8aa0" font-size="10" text-anchor="middle">secondary maxima</text>
        <text x="412" y="212" fill="#b6c2cf" font-size="11">sin&#952;</text>
        <text x="24" y="52" fill="#b6c2cf" font-size="11">I</text>
      </svg>`,
      figCaption: "Principal maxima are tall and sharp; between them the intensity ripples weakly.",
      opts: ["$3$", "$4$", "$5$", "$6$"],
      ans: 0,
      sol: "For $N$ slits there are $N-1=4$ zeros and $N-2=3$ secondary maxima between consecutive principal maxima. Answering $4$ counts the MINIMA instead of the maxima - the classic slip.",
      tags: ["grating","multiple-slit"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-05", n: 5, lane: "quantum", sub: "wkb-turning", type: "MCQ", marks: 2, diff: "apex",
      stem: "A particle of energy $E$ moves in the smooth potential well drawn, with classical turning points at $x_1$ and $x_2$. The Bohr-Sommerfeld (WKB) quantisation condition for the bound states of this well is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">WKB turning points</text>
        <line x1="40" y1="200" x2="430" y2="200" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M74,48 C130,190 180,206 230,206 C280,206 330,190 386,48" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <line x1="120" y1="128" x2="340" y2="128" stroke="#ff8aa0" stroke-width="2"/>
        <text x="348" y="132" fill="#ff8aa0" font-size="11">E</text>
        <circle cx="120" cy="128" r="4.5" fill="#7ec8ff"/>
        <circle cx="340" cy="128" r="4.5" fill="#7ec8ff"/>
        <line x1="120" y1="128" x2="120" y2="200" stroke="#7ec8ff" stroke-dasharray="4 3" stroke-width="1"/>
        <line x1="340" y1="128" x2="340" y2="200" stroke="#7ec8ff" stroke-dasharray="4 3" stroke-width="1"/>
        <text x="120" y="216" fill="#7ec8ff" font-size="11" text-anchor="middle">x1</text>
        <text x="340" y="216" fill="#7ec8ff" font-size="11" text-anchor="middle">x2</text>
        <text x="230" y="164" fill="#9ad7a8" font-size="10" text-anchor="middle">classically allowed</text>
        <text x="66" y="70" fill="#e3bd6e" font-size="11">V(x)</text>
      </svg>`,
      figCaption: "Two smooth (linear) turning points, one at each side of the well.",
      opts: [
        "$\\displaystyle\\int_{x_1}^{x_2}p\\,dx=n\\pi\\hbar$",
        "$\\displaystyle\\int_{x_1}^{x_2}p\\,dx=\\left(n+\\tfrac12\\right)\\pi\\hbar$",
        "$\\displaystyle\\int_{x_1}^{x_2}p\\,dx=\\left(n+\\tfrac14\\right)\\pi\\hbar$",
        "$\\displaystyle\\int_{x_1}^{x_2}p\\,dx=2n\\pi\\hbar$"
      ],
      ans: 1,
      sol: "Each smooth turning point contributes a phase loss of $\\pi/4$, so two of them give the Maslov index $1/2$: $\\int_{x_1}^{x_2}p\\,dx=(n+\\tfrac12)\\pi\\hbar$. Option A is the HARD-wall (infinite well) result, where no phase correction arises; $(n+\\tfrac14)$ would apply to a well with one hard and one smooth wall.",
      tags: ["wkb","maslov"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-06", n: 6, lane: "classical", sub: "coupled-oscillators", type: "MCQ", marks: 2, diff: "apex",
      stem: "Two identical masses $m$ are joined to walls and to each other by three identical springs $k$, as shown. The figure marks the mode in which the masses move in OPPOSITE directions. The angular frequency of that mode is",
      figSvg: `<svg viewBox="0 0 470 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">two coupled oscillators</text>
        <rect x="26" y="60" width="14" height="96" fill="#152028" stroke="#8aa0b5"/>
        <rect x="430" y="60" width="14" height="96" fill="#152028" stroke="#8aa0b5"/>
        <path d="M40,108 l12,-13 l14,26 l14,-26 l14,26 l14,-26 l12,13" fill="none" stroke="#e3bd6e" stroke-width="1.8"/>
        <rect x="120" y="86" width="46" height="44" fill="#152028" stroke="#7ec8ff" stroke-width="2"/>
        <text x="143" y="114" fill="#7ec8ff" font-size="13" text-anchor="middle">m</text>
        <path d="M166,108 l14,-13 l16,26 l16,-26 l16,26 l16,-26 l14,13" fill="none" stroke="#e3bd6e" stroke-width="1.8"/>
        <rect x="304" y="86" width="46" height="44" fill="#152028" stroke="#7ec8ff" stroke-width="2"/>
        <text x="327" y="114" fill="#7ec8ff" font-size="13" text-anchor="middle">m</text>
        <path d="M350,108 l12,-13 l14,26 l14,-26 l14,26 l14,-26 l12,13" fill="none" stroke="#e3bd6e" stroke-width="1.8"/>
        <line x1="143" y1="152" x2="105" y2="152" stroke="#ff8aa0" stroke-width="2.2"/>
        <polygon points="111,146 97,152 111,158" fill="#ff8aa0"/>
        <line x1="327" y1="152" x2="365" y2="152" stroke="#ff8aa0" stroke-width="2.2"/>
        <polygon points="359,146 373,152 359,158" fill="#ff8aa0"/>
        <text x="234" y="176" fill="#ff8aa0" font-size="11" text-anchor="middle">antisymmetric mode</text>
        <text x="60" y="82" fill="#e3bd6e" font-size="10">k</text>
        <text x="230" y="82" fill="#e3bd6e" font-size="10">k</text>
        <text x="396" y="82" fill="#e3bd6e" font-size="10">k</text>
      </svg>`,
      figCaption: "Middle spring is stretched or compressed in this mode.",
      opts: [
        "$\\sqrt{k/m}$",
        "$\\sqrt{2k/m}$",
        "$\\sqrt{3k/m}$",
        "$\\sqrt{k/(2m)}$"
      ],
      ans: 2,
      sol: "In-phase (symmetric) motion leaves the middle spring unstretched: $\\omega_1=\\sqrt{k/m}$. In the ANTI-phase mode the coupling spring is deformed by twice the displacement, giving an effective constant $k+2k=3k$, so $\\omega_2=\\sqrt{3k/m}$. $\\sqrt{2k/m}$ is the answer for only TWO springs (no wall on one side).",
      tags: ["normal-modes","coupled"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-07", n: 7, lane: "electronics", sub: "bjt-loadline", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows common-emitter output characteristics of an npn transistor with a DC load line drawn from $(0,\\,5\\,\\mathrm{mA})$ to $(10\\,\\mathrm{V},\\,0)$. The collector resistance $R_C$, in kilo-ohms (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">CE output characteristics</text>
        <line x1="62" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="196" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,196 65,190 68,185 71,181 74,178 77,175 80,173 83,172 86,170 89,169 92,169 95,168 98,167 101,167 104,166 107,166 110,166 113,166 116,166 119,165 122,165 125,165 128,165 131,165 134,165 137,165 140,165 143,165 146,165 149,165 152,165 155,165 158,164 161,164 164,164 167,164 170,164 173,164 176,164 179,164 182,164 185,164 188,164 191,164 194,164 197,164 200,164 203,164 206,164 209,164 212,164 215,164 218,164 221,164 224,164 227,164 230,164 233,164 236,163 239,163 242,163 245,163 248,163 251,163 254,163 257,163 260,163 263,163 266,163 269,163 272,163 275,163 278,163 281,163 284,163 287,163 290,163 293,163 296,163 299,163 302,163 305,163 308,163 311,163 314,163 317,162 320,162 323,162 326,162 329,162 332,162 335,162 338,162 341,162 344,162 347,162 350,162 353,162 356,162 359,162 362,162 365,162 368,162 371,162 374,162 377,162 380,162 383,162 386,162 389,162 392,162 395,162 398,162 401,161 404,161 407,161 410,161 413,161 416,161 419,161 422,161" fill="none" stroke="#5aa0c8" stroke-width="1.7"/><text x="440" y="169" fill="#5aa0c8" font-size="9">10&#181;A</text><path d="M62,196 65,184 68,174 71,166 74,160 77,155 80,151 83,148 86,145 89,143 92,141 95,140 98,139 101,138 104,137 107,136 110,136 113,135 116,135 119,135 122,134 125,134 128,134 131,134 134,134 137,134 140,133 143,133 146,133 149,133 152,133 155,133 158,133 161,133 164,133 167,133 170,133 173,133 176,132 179,132 182,132 185,132 188,132 191,132 194,132 197,132 200,132 203,132 206,132 209,132 212,132 215,131 218,131 221,131 224,131 227,131 230,131 233,131 236,131 239,131 242,131 245,131 248,131 251,131 254,131 257,130 260,130 263,130 266,130 269,130 272,130 275,130 278,130 281,130 284,130 287,130 290,130 293,130 296,130 299,129 302,129 305,129 308,129 311,129 314,129 317,129 320,129 323,129 326,129 329,129 332,129 335,129 338,128 341,128 344,128 347,128 350,128 353,128 356,128 359,128 362,128 365,128 368,128 371,128 374,128 377,128 380,127 383,127 386,127 389,127 392,127 395,127 398,127 401,127 404,127 407,127 410,127 413,127 416,127 419,127 422,126" fill="none" stroke="#7ec8ff" stroke-width="1.7"/><text x="440" y="138" fill="#7ec8ff" font-size="9">20&#181;A</text><path d="M62,196 65,178 68,163 71,151 74,142 77,134 80,128 83,123 86,119 89,116 92,114 95,112 98,110 101,109 104,107 107,106 110,106 113,105 116,105 119,104 122,104 125,103 128,103 131,103 134,103 137,102 140,102 143,102 146,102 149,102 152,102 155,102 158,101 161,101 164,101 167,101 170,101 173,101 176,101 179,101 182,100 185,100 188,100 191,100 194,100 197,100 200,100 203,100 206,100 209,99 212,99 215,99 218,99 221,99 224,99 227,99 230,99 233,99 236,98 239,98 242,98 245,98 248,98 251,98 254,98 257,98 260,98 263,97 266,97 269,97 272,97 275,97 278,97 281,97 284,97 287,97 290,96 293,96 296,96 299,96 302,96 305,96 308,96 311,96 314,96 317,95 320,95 323,95 326,95 329,95 332,95 335,95 338,95 341,95 344,95 347,94 350,94 353,94 356,94 359,94 362,94 365,94 368,94 371,94 374,93 377,93 380,93 383,93 386,93 389,93 392,93 395,93 398,93 401,92 404,92 407,92 410,92 413,92 416,92 419,92 422,92" fill="none" stroke="#9ad7a8" stroke-width="1.7"/><text x="440" y="107" fill="#9ad7a8" font-size="9">30&#181;A</text><path d="M62,196 65,172 68,152 71,137 74,124 77,114 80,106 83,99 86,94 89,90 92,86 95,83 98,81 101,79 104,78 107,77 110,76 113,75 116,74 119,73 122,73 125,73 128,72 131,72 134,72 137,71 140,71 143,71 146,71 149,70 152,70 155,70 158,70 161,70 164,70 167,69 170,69 173,69 176,69 179,69 182,69 185,68 188,68 191,68 194,68 197,68 200,68 203,68 206,67 209,67 212,67 215,67 218,67 221,67 224,67 227,66 230,66 233,66 236,66 239,66 242,66 245,65 248,65 251,65 254,65 257,65 260,65 263,65 266,64 269,64 272,64 275,64 278,64 281,64 284,64 287,63 290,63 293,63 296,63 299,63 302,63 305,63 308,62 311,62 314,62 317,62 320,62 323,62 326,62 329,61 332,61 335,61 338,61 341,61 344,61 347,61 350,60 353,60 356,60 359,60 362,60 365,60 368,60 371,59 374,59 377,59 380,59 383,59 386,59 389,58 392,58 395,58 398,58 401,58 404,58 407,58 410,57 413,57 416,57 419,57 422,57" fill="none" stroke="#e3bd6e" stroke-width="1.7"/><text x="440" y="76" fill="#e3bd6e" font-size="9">40&#181;A</text>
        <path d="M62,69 362,196" fill="none" stroke="#ff8aa0" stroke-width="2" stroke-dasharray="7 4"/>
        <circle cx="218" cy="134" r="5" fill="#ff8aa0"/>
        <text x="226" y="128" fill="#ff8aa0" font-size="11">Q</text>
        <text x="116" y="92" fill="#ff8aa0" font-size="10">load line</text>
        <text x="410" y="212" fill="#b6c2cf" font-size="11">V_CE</text>
        <text x="24" y="48" fill="#b6c2cf" font-size="11">I_C</text>
        <text x="70" y="44" fill="#c5d4e4" font-size="9">5 mA</text>
        <text x="362.0" y="212" fill="#c5d4e4" font-size="9">10 V</text>
      </svg>`,
      figCaption: "Intercepts of a DC load line: V_CC on the voltage axis, V_CC/R_C on the current axis.",
      opts: [],
      ans: "1.9 to 2.1",
      sol: "The voltage intercept is $V_{CC}=10\\,\\mathrm{V}$ and the current intercept is $V_{CC}/R_C=5\\,\\mathrm{mA}$. Hence $R_C=\\dfrac{10\\,\\mathrm{V}}{5\\,\\mathrm{mA}}=2.0\\,\\mathrm{k}\\Omega$.",
      tags: ["bjt","load-line"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-08", n: 8, lane: "solid", sub: "superconductor", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the critical field boundary $H_c(T)=H_c(0)\\left[1-(T/T_c)^2\\right]$ of a type-I superconductor. At $T=T_c/2$ the critical field, as a fraction of $H_c(0)$, is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">type-I critical field</text>
        <line x1="64" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="194" x2="64" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M64,55 67,55 70,55 74,55 77,55 80,55 83,56 86,56 90,56 93,56 96,57 99,57 102,57 106,58 109,58 112,58 115,59 118,59 122,60 125,60 128,61 131,61 134,62 138,63 141,63 144,64 147,65 150,66 154,66 157,67 160,68 163,69 166,70 170,71 173,72 176,73 179,74 182,75 186,76 189,77 192,78 195,79 198,81 202,82 205,83 208,84 211,86 214,87 218,88 221,90 224,91 227,93 230,94 234,96 237,97 240,99 243,100 246,102 250,104 253,105 256,107 259,109 262,110 266,112 269,114 272,116 275,118 278,120 282,122 285,124 288,126 291,128 294,130 298,132 301,134 304,136 307,138 310,140 314,143 317,145 320,147 323,150 326,152 330,154 333,157 336,159 339,162 342,164 346,167 349,169 352,172 355,174 358,177 362,180 365,182 368,185 371,188 374,191 378,193" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="120" y="154" fill="#9ad7a8" font-size="11">SUPERCONDUCTING</text>
        <text x="290" y="86" fill="#ff8aa0" font-size="11">NORMAL</text>
        <circle cx="378" cy="194" r="4.5" fill="#e3bd6e"/>
        <text x="378" y="210" fill="#e3bd6e" font-size="11" text-anchor="middle">Tc</text>
        <line x1="64" y1="55" x2="72" y2="55" stroke="#e3bd6e" stroke-dasharray="3 3"/>
        <text x="76" y="49" fill="#e3bd6e" font-size="10">Hc(0)</text>
        <text x="412" y="210" fill="#b6c2cf" font-size="11">T</text>
        <text x="28" y="48" fill="#b6c2cf" font-size="11">H</text>
      </svg>`,
      figCaption: "Meissner phase lies UNDER the parabola.",
      opts: ["$1/4$", "$1/2$", "$3/4$", "$\\sqrt{3}/2$"],
      ans: 2,
      sol: "$H_c(T_c/2)=H_c(0)\\left[1-(1/2)^2\\right]=H_c(0)\\left[1-\\tfrac14\\right]=\\tfrac34 H_c(0)$. Answering $1/2$ treats the law as linear in $T$; $1/4$ is the value of $(T/T_c)^2$ itself, not the field.",
      tags: ["meissner","critical-field"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-09", n: 9, lane: "mathphys", sub: "bessel", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the Bessel functions $J_0(x)$ and $J_1(x)$. Reading their behaviour at the origin and their decay, the correct statement is",
      figSvg: `<svg viewBox="0 0 460 220" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="218" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Bessel functions</text>
        <line x1="62" y1="118" x2="436" y2="118" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="200" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,46 64,46 66,46 69,47 71,48 73,49 76,50 78,51 80,52 82,54 84,56 87,58 89,60 91,62 94,65 96,67 98,70 100,72 102,75 105,78 107,81 109,84 112,87 114,90 116,94 118,97 120,100 123,103 125,106 127,109 130,112 132,115 134,118 136,121 138,123 141,126 143,128 145,131 148,133 150,135 152,137 154,138 156,140 159,142 161,143 163,144 166,145 168,146 170,146 172,147 174,147 177,147 179,147 181,147 184,146 186,146 188,145 190,144 192,143 195,142 197,141 199,140 202,138 204,137 206,135 208,134 210,132 213,130 215,128 217,127 220,125 222,123 224,121 226,119 228,117 231,115 233,114 235,112 238,110 240,109 242,107 244,106 247,104 249,103 251,102 253,101 256,100 258,99 260,98 262,98 264,97 267,97 269,97 271,96 274,96 276,97 278,97 280,97 282,98 285,98 287,99 289,100 292,100 294,101 296,102 298,104 300,105 303,106 305,107 307,109 310,110 312,112 314,113 316,114 318,116 321,117 323,119 325,120 328,122 330,123 332,125 334,126 336,127 339,128 341,129 343,130 346,131 348,132 350,133 352,134 354,134 357,135 359,135 361,136 364,136 366,136 368,136 370,136 372,136 375,135 377,135 379,135 382,134 384,133 386,133 388,132 390,131 393,130 395,129 397,128 400,127 402,126 404,124 406,123 408,122 411,121 413,120 415,118 418,117 420,116 422,115" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <path d="M62,118 64,115 66,113 69,110 71,107 73,105 76,102 78,100 80,97 82,95 84,93 87,91 89,89 91,87 94,85 96,84 98,82 100,81 102,80 105,79 107,78 109,77 112,77 114,76 116,76 118,76 120,76 123,77 125,77 127,78 130,79 132,79 134,81 136,82 138,83 141,85 143,86 145,88 148,90 150,92 152,94 154,96 156,98 159,100 161,102 163,104 166,107 168,109 170,111 172,113 174,116 177,118 179,120 181,122 184,124 186,126 188,128 190,130 192,132 195,133 197,135 199,136 202,137 204,138 206,139 208,140 210,141 213,142 215,142 217,143 220,143 222,143 224,143 226,143 228,142 231,142 233,141 235,141 238,140 240,139 242,138 244,137 247,136 249,134 251,133 253,132 256,130 258,129 260,127 262,125 264,124 267,122 269,121 271,119 274,117 276,116 278,114 280,113 282,111 285,110 287,108 289,107 292,106 294,105 296,104 298,103 300,102 303,101 305,100 307,100 310,99 312,99 314,99 316,98 318,98 321,98 323,99 325,99 328,99 330,100 332,100 334,101 336,102 339,103 341,104 343,105 346,106 348,107 350,108 352,109 354,110 357,112 359,113 361,114 364,116 366,117 368,118 370,120 372,121 375,122 377,124 379,125 382,126 384,127 386,128 388,129 390,130 393,131 395,132 397,132 400,133 402,134 404,134 406,134 408,135 411,135 413,135 415,135 418,135 420,134 422,134" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <circle cx="62" cy="46" r="4" fill="#7ec8ff"/>
        <text x="72" y="38" fill="#7ec8ff" font-size="11">J0(0) = 1</text>
        <circle cx="62" cy="118" r="4" fill="#e3bd6e"/>
        <text x="150" y="84" fill="#e3bd6e" font-size="11">J1</text>
        <text x="412" y="136" fill="#b6c2cf" font-size="11">x</text>
      </svg>`,
      figCaption: "Both oscillate with slowly decreasing amplitude; their zeros interlace.",
      opts: [
        "$J_0(0)=1$ and $J_1(0)=0$, and both decay in amplitude like $x^{-1/2}$",
        "$J_0(0)=0$ and $J_1(0)=1$, and both decay like $x^{-1}$",
        "Both are periodic with period $2\\pi$ and constant amplitude",
        "$J_1$ has the same zeros as $J_0$"
      ],
      ans: 0,
      sol: "$J_0(0)=1$, $J_n(0)=0$ for $n\\ge1$. Asymptotically $J_n(x)\\simeq\\sqrt{\\dfrac{2}{\\pi x}}\\cos\\!\\left(x-\\dfrac{n\\pi}{2}-\\dfrac{\\pi}{4}\\right)$: amplitude falls as $x^{-1/2}$ and the spacing of zeros only APPROACHES $\\pi$, so the functions are not truly periodic (C false). The zeros of $J_0$ and $J_1$ interlace rather than coincide (D false); in fact $J_0'=-J_1$.",
      tags: ["bessel","special-functions"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-10", n: 10, lane: "nuclear", sub: "shell-model", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is a nuclear shell-model level scheme with the spin-orbit splitting included; the gaps that produce the magic numbers are marked. Reading the diagram, the magic number completed immediately after the $1f_{7/2}$ subshell is filled is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">shell model with spin-orbit splitting</text>
        <line x1="120" y1="212" x2="230" y2="212" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="216" fill="#7ec8ff" font-size="11">1s1/2</text>
        <text x="242" y="216" fill="#b6c2cf" font-size="10">2</text>
        <line x1="240" y1="204" x2="286" y2="204" stroke="#9ad7a8" stroke-width="1.4"/>
        <text x="292" y="208" fill="#9ad7a8" font-size="11">magic 2</text>
        <line x1="120" y1="172" x2="230" y2="172" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="176" fill="#7ec8ff" font-size="11">1p3/2</text>
        <line x1="120" y1="150" x2="230" y2="150" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="154" fill="#7ec8ff" font-size="11">1p1/2</text>
        <line x1="240" y1="146" x2="286" y2="146" stroke="#9ad7a8" stroke-width="1.4"/>
        <text x="292" y="150" fill="#9ad7a8" font-size="11">magic 8</text>
        <line x1="120" y1="118" x2="230" y2="118" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="122" fill="#7ec8ff" font-size="11">1d5/2</text>
        <line x1="120" y1="100" x2="230" y2="100" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="104" fill="#7ec8ff" font-size="11">2s1/2</text>
        <line x1="120" y1="84" x2="230" y2="84" stroke="#7ec8ff" stroke-width="2.2"/>
        <text x="60" y="88" fill="#7ec8ff" font-size="11">1d3/2</text>
        <line x1="240" y1="80" x2="286" y2="80" stroke="#9ad7a8" stroke-width="1.4"/>
        <text x="292" y="84" fill="#9ad7a8" font-size="11">magic 20</text>
        <line x1="120" y1="52" x2="230" y2="52" stroke="#e3bd6e" stroke-width="2.8"/>
        <text x="56" y="56" fill="#e3bd6e" font-size="11">1f7/2</text>
        <text x="242" y="56" fill="#e3bd6e" font-size="10">8 states</text>
        <line x1="240" y1="44" x2="300" y2="44" stroke="#ff8aa0" stroke-width="1.8"/>
        <text x="306" y="48" fill="#ff8aa0" font-size="11">next magic = ?</text>
        <text x="380" y="220" fill="#b6c2cf" font-size="9">capacity 2j+1</text>
      </svg>`,
      figCaption: "The 1f7/2 subshell holds 2j+1 = 8 nucleons and sits above the gap at 20.",
      opts: ["$26$", "$28$", "$32$", "$40$"],
      ans: 1,
      sol: "The $1f_{7/2}$ level holds $2j+1=8$ nucleons. Filling it on top of the closed shell at $20$ gives $20+8=28$, which is exactly why $28$ is magic - it is the first magic number that ONLY appears once spin-orbit coupling is included.",
      tags: ["magic-numbers","spin-orbit"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-11", n: 11, lane: "thermo", sub: "isotherms", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows van der Waals isotherms on the $P$-$V$ plane for $T<T_c$, $T=T_c$ and $T>T_c$, with the critical point $C$ marked. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">van der Waals isotherms</text>
        <line x1="58" y1="212" x2="436" y2="212" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="212" x2="58" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M84,52 C130,150 150,196 196,150 C240,106 268,168 340,186 C380,194 410,198 430,200" fill="none" stroke="#7ec8ff" stroke-width="2.1"/>
        <path d="M92,46 C150,120 196,140 240,132 C300,122 372,158 430,176" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <path d="M104,40 C170,86 240,110 310,126 C360,136 404,146 430,152" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <circle cx="240" cy="132" r="5" fill="#ff8aa0"/>
        <text x="248" y="126" fill="#ff8aa0" font-size="12">C</text>
        <text x="330" y="200" fill="#7ec8ff" font-size="10">T &lt; Tc</text>
        <text x="360" y="170" fill="#e3bd6e" font-size="10">T = Tc</text>
        <text x="380" y="142" fill="#9ad7a8" font-size="10">T &gt; Tc</text>
        <text x="150" y="186" fill="#c5d4e4" font-size="9">unphysical wiggle</text>
        <text x="418" y="230" fill="#b6c2cf" font-size="11">V</text>
        <text x="28" y="48" fill="#b6c2cf" font-size="11">P</text>
      </svg>`,
      figCaption: "The subcritical isotherm has a region where P rises with V.",
      opts: [
        "At the critical point $\\left(\\partial P/\\partial V\\right)_T=0$ and $\\left(\\partial^2P/\\partial V^2\\right)_T=0$",
        "The portion of the $T<T_c$ isotherm where $\\left(\\partial P/\\partial V\\right)_T>0$ is mechanically unstable",
        "The Maxwell equal-area construction replaces the wiggle by a horizontal coexistence line",
        "Above $T_c$ the gas can still be liquefied by isothermal compression"
      ],
      ans: [0, 1, 2],
      sol: "$C$ is an inflection with horizontal tangent, so both derivatives vanish (A). Positive $(\\partial P/\\partial V)_T$ means compressing raises volume - unstable, so that branch is never realised (B). Maxwell's construction fixes it with a flat two-phase tie line (C). Above $T_c$ no amount of isothermal compression produces a liquid-vapour interface (D false).",
      tags: ["van-der-waals","critical-point","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-12", n: 12, lane: "quantum", sub: "sho-levels", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is the parabolic potential of a 1D harmonic oscillator with its first four energy levels drawn. The level spacing corresponds to $\\hbar\\omega=1.20\\,\\mathrm{eV}$. The zero-point energy of this oscillator, in eV (two decimal places), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">harmonic oscillator levels</text>
        <line x1="40" y1="202" x2="428" y2="202" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="232" y1="202" x2="232" y2="34" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="M62,27 65,33 67,39 70,44 73,50 76,55 79,61 82,66 84,71 87,76 90,81 93,86 96,90 99,95 102,99 104,104 107,108 110,112 113,116 116,120 119,124 121,128 124,132 127,136 130,139 133,143 136,146 138,149 141,152 144,155 147,158 150,161 153,164 155,167 158,169 161,172 164,174 167,176 170,179 172,181 175,183 178,184 181,186 184,188 187,190 189,191 192,192 195,194 198,195 201,196 204,197 206,198 209,199 212,200 215,200 218,201 221,201 223,202 226,202 229,202 232,202 235,202 238,202 241,202 243,201 246,201 249,200 252,200 255,199 258,198 260,197 263,196 266,195 269,194 272,192 275,191 277,190 280,188 283,186 286,184 289,183 292,181 294,179 297,176 300,174 303,172 306,169 309,167 311,164 314,161 317,158 320,155 323,152 326,149 328,146 331,143 334,139 337,136 340,132 343,128 345,124 348,120 351,116 354,112 357,108 360,104 362,99 365,95 368,90 371,86 374,81 377,76 380,71 382,66 385,61 388,55 391,50 394,44 397,39 399,33 402,27" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <line x1="178" y1="185" x2="286" y2="185" stroke="#7ec8ff" stroke-width="2.2"/><text x="154" y="189" fill="#7ec8ff" font-size="10">n=0</text><line x1="139" y1="150" x2="325" y2="150" stroke="#7ec8ff" stroke-width="2.2"/><text x="115" y="154" fill="#7ec8ff" font-size="10">n=1</text><line x1="112" y1="116" x2="352" y2="116" stroke="#7ec8ff" stroke-width="2.2"/><text x="88" y="120" fill="#7ec8ff" font-size="10">n=2</text><line x1="90" y1="81" x2="374" y2="81" stroke="#7ec8ff" stroke-width="2.2"/><text x="66" y="85" fill="#7ec8ff" font-size="10">n=3</text>
        <text x="232" y="218" fill="#b6c2cf" font-size="10" text-anchor="middle">x = 0</text>
        <text x="60" y="52" fill="#e3bd6e" font-size="11">V(x)</text>
      </svg>`,
      figCaption: "Levels are equally spaced; the lowest one does NOT sit at the bottom of the well.",
      opts: [],
      ans: "0.59 to 0.61",
      sol: "$E_n=\\left(n+\\tfrac12\\right)\\hbar\\omega$, so the ground state is $E_0=\\tfrac12\\hbar\\omega=\\tfrac12(1.20)=0.60\\,\\mathrm{eV}$. Answering $1.20$ takes the spacing itself, and $0$ is the classical result that the uncertainty principle forbids.",
      tags: ["zero-point-energy","sho"], correctMarks: 2, wrongMarks: 0
    }
  ]
};
