/* PAPERFORGE — APEX FIG V · classical phase space, stat-mech, atomic, relativity, math-phys
   Original problems (not PYQ copies). Every plotted curve is computed from the
   real function (pendulum separatrix, Fermi-Dirac, Planck, Franck-Hertz, damped SHM,
   Lissajous) — not sketched by hand. Inline SVG, dark cockpit palette. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-5"] = {
  id: "pf-apex-fig-5",
  label: "APEX FIGURES V — GATE sting (phase space · stat-mech · atomic · relativity · 12 Q)",
  series: "APEX-FIG",
  stage: "F5",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 5. Fills the lanes Fig I-IV left thin: classical phase space, statistical mechanics, atomic spectra, relativity, math-phys.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF5-01", n: 1, lane: "classical", sub: "phase-portrait", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the phase portrait $(\\theta,\\dot{\\theta})$ of a rigid simple pendulum (no damping). Curve $S$ is the separatrix. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">pendulum phase portrait</text>
        <line x1="52" y1="118" x2="416" y2="118" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="230" y1="34" x2="230" y2="206" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M52,83 59,82 67,82 74,81 82,79 89,78 96,76 104,74 111,72 119,69 126,67 134,65 141,63 148,61 156,59 163,57 171,55 178,54 186,52 193,51 200,50 208,49 215,49 223,48 230,48 237,48 245,49 252,49 260,50 267,51 274,52 282,54 289,55 297,57 304,59 312,61 319,63 326,65 334,67 341,69 349,72 356,74 364,76 371,78 378,79 386,81 393,82 401,82 408,83" fill="none" stroke="#9ad7a8" stroke-width="1.7"/>
        <path d="M52,153 59,154 67,154 74,155 82,157 89,158 96,160 104,162 111,164 119,167 126,169 134,171 141,173 148,175 156,177 163,179 171,181 178,182 186,184 193,185 200,186 208,187 215,187 223,188 230,188 237,188 245,187 252,187 260,186 267,185 274,184 282,182 289,181 297,179 304,177 312,175 319,173 326,171 334,169 341,167 349,164 356,162 364,160 371,158 378,157 386,155 393,154 401,154 408,153" fill="none" stroke="#9ad7a8" stroke-width="1.7"/>
        <path d="M52,118 58,115 65,111 71,108 77,105 84,101 90,98 96,95 103,92 109,89 116,86 122,83 128,81 135,78 141,76 147,73 154,71 160,69 166,67 173,65 179,64 186,63 192,61 198,60 205,60 211,59 217,58 224,58 230,58 236,58 243,58 249,59 255,60 262,60 268,61 274,63 281,64 287,65 294,67 300,69 306,71 313,73 319,76 325,78 332,81 338,83 344,86 351,89 357,92 364,95 370,98 376,101 383,105 389,108 395,111 402,115 408,118" fill="none" stroke="#ff8aa0" stroke-width="2.2"/>
        <path d="M52,118 58,121 65,125 71,128 77,131 84,135 90,138 96,141 103,144 109,147 116,150 122,153 128,155 135,158 141,160 147,163 154,165 160,167 166,169 173,171 179,172 186,173 192,175 198,176 205,176 211,177 217,178 224,178 230,178 236,178 243,178 249,177 255,176 262,176 268,175 274,173 281,172 287,171 294,169 300,167 306,165 313,163 319,160 325,158 332,155 338,153 344,150 351,147 357,144 364,141 370,138 376,135 383,131 389,128 395,125 402,121 408,118" fill="none" stroke="#ff8aa0" stroke-width="2.2"/>
        <path d="M128,118 133,106 137,101 142,97 147,94 151,91 156,88 160,86 165,84 170,82 174,80 179,79 184,78 188,76 193,75 198,74 202,73 207,73 211,72 216,72 221,71 225,71 230,71 235,71 239,71 244,72 249,72 253,73 258,73 262,74 267,75 272,76 276,78 281,79 286,80 290,82 295,84 300,86 304,88 309,91 313,94 318,97 323,101 327,106 332,118 M332,118 327,130 323,135 318,139 313,142 309,145 304,148 300,150 295,152 290,154 286,156 281,157 276,158 272,160 267,161 262,162 258,163 253,163 249,164 244,164 239,165 235,165 230,165 225,165 221,165 216,164 211,164 207,163 202,163 198,162 193,161 188,160 184,158 179,157 174,156 170,154 165,152 160,150 156,148 151,145 147,142 142,139 137,135 133,130 128,118 Z" fill="none" stroke="#7ec8ff" stroke-width="1.7"/>
        <path d="M182,118 184,111 186,108 188,106 191,104 193,103 195,101 197,100 199,99 202,98 204,97 206,97 208,96 210,96 212,95 215,95 217,94 219,94 221,94 223,94 226,93 228,93 230,93 232,93 234,93 237,94 239,94 241,94 243,94 245,95 248,95 250,96 252,96 254,97 256,97 258,98 261,99 263,100 265,101 267,103 269,104 272,106 274,108 276,111 278,118 M278,118 276,125 274,128 272,130 269,132 267,133 265,135 263,136 261,137 258,138 256,139 254,139 252,140 250,140 248,141 245,141 243,142 241,142 239,142 237,142 234,143 232,143 230,143 228,143 226,143 223,142 221,142 219,142 217,142 215,141 212,141 210,140 208,140 206,139 204,139 202,138 199,137 197,136 195,135 193,133 191,132 188,130 186,128 184,125 182,118 Z" fill="none" stroke="#7ec8ff" stroke-width="1.7"/>
        <circle cx="230" cy="118" r="3.5" fill="#e3bd6e"/>
        <circle cx="52" cy="118" r="3.5" fill="#ff8aa0"/>
        <circle cx="408" cy="118" r="3.5" fill="#ff8aa0"/>
        <text x="230" y="134" fill="#e3bd6e" font-size="10" text-anchor="middle">O</text>
        <text x="52" y="134" fill="#ff8aa0" font-size="10" text-anchor="middle">−π</text>
        <text x="408" y="134" fill="#ff8aa0" font-size="10" text-anchor="middle">+π</text>
        <text x="330" y="52" fill="#ff8aa0" font-size="11">S</text>
        <text x="330" y="76" fill="#9ad7a8" font-size="11">rotation</text>
        <text x="196" y="96" fill="#7ec8ff" font-size="11">libration</text>
        <text x="424" y="118" fill="#b6c2cf" font-size="11">θ</text>
        <text x="240" y="46" fill="#b6c2cf" font-size="11">dθ/dt</text>
      </svg>`,
      figCaption: "Closed loops inside S; open wavy curves outside. Dots on the th-axis are the fixed points.",
      opts: [
        "The point $O$ at $(0,0)$ is a stable centre and the points $(\\pm\\pi,0)$ are unstable saddles",
        "Curves inside $S$ are oscillations (libration); curves outside $S$ are full rotations over the top",
        "On the separatrix the pendulum reaches $\\theta=\\pm\\pi$ in a finite time",
        "Every trajectory shown is a curve of constant total energy"
      ],
      ans: [0, 1, 3],
      sol: "Centre at the hanging position, saddles at the inverted position (A). Inside the separatrix the bob swings back and forth; outside it circulates (B). Phase curves of an autonomous conservative system are level sets of $E$ (D). On the separatrix the approach to the saddle is asymptotic - it takes INFINITE time, which is exactly why the separatrix is not a periodic orbit (C false).",
      tags: ["phase-space","separatrix","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-02", n: 2, lane: "statmech", sub: "fermi-dirac", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows the Fermi-Dirac occupation $f(E)$ at temperature $T>0$ (solid) against the $T=0$ step (dashed), for a fixed chemical potential $\\mu$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Fermi-Dirac f(E)</text>
        <line x1="62" y1="188" x2="432" y2="188" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="188" x2="62" y2="40" stroke="#8aa0b5" stroke-width="1.2"/>
                <path d="M62,54 L242,54 L242,188 L422,188" fill="none" stroke="#c5d4e4" stroke-width="1.8" stroke-dasharray="7 4" opacity="0.85"/>
        <path d="M62,54 65,54 68,54 71,54 74,54 77,54 80,54 83,54 86,54 89,54 92,54 95,54 98,54 101,54 104,54 107,54 110,54 113,54 116,54 119,54 122,54 125,54 128,54 131,54 134,54 137,54 140,54 143,54 146,54 149,54 152,54 155,54 158,54 161,54 164,54 167,55 170,55 173,55 176,55 179,55 182,56 185,56 188,56 191,57 194,58 197,59 200,60 203,61 206,63 209,65 212,67 215,70 218,73 221,77 224,82 227,87 230,93 233,99 236,106 239,114 242,121 245,128 248,136 251,143 254,149 257,155 260,160 263,165 266,169 269,172 272,175 275,177 278,179 281,181 284,182 287,183 290,184 293,185 296,186 299,186 302,186 305,187 308,187 311,187 314,187 317,187 320,188 323,188 326,188 329,188 332,188 335,188 338,188 341,188 344,188 347,188 350,188 353,188 356,188 359,188 362,188 365,188 368,188 371,188 374,188 377,188 380,188 383,188 386,188 389,188 392,188 395,188 398,188 401,188 404,188 407,188 410,188 413,188 416,188 419,188 422,188" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="242" y1="188" x2="242" y2="54" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="242" cy="121" r="4" fill="#e3bd6e"/>
        <text x="242" y="204" fill="#e3bd6e" font-size="11" text-anchor="middle">μ</text>
        <text x="34" y="58" fill="#b6c2cf" font-size="11">1</text>
        <text x="34" y="125" fill="#e3bd6e" font-size="11">0.5</text>
        <text x="34" y="192" fill="#b6c2cf" font-size="11">0</text>
        <text x="424" y="204" fill="#b6c2cf" font-size="11">E</text>
        <text x="286" y="72" fill="#c5d4e4" font-size="10">T = 0 step</text>
        <text x="300" y="121" fill="#7ec8ff" font-size="10">T &gt; 0</text>
      </svg>`,
      figCaption: "The T>0 curve crosses the dashed step exactly at E = mu.",
      opts: [
        "$f(\\mu)=1/2$ at any temperature $T>0$",
        "The width of the smeared region is of order $k_BT$",
        "$f(E)$ can exceed $1$ for $E$ well below $\\mu$",
        "For $E-\\mu\\gg k_BT$ the distribution reduces to the Maxwell-Boltzmann form $e^{-(E-\\mu)/k_BT}$"
      ],
      ans: [0, 1, 3],
      sol: "$f=1/(e^{(E-\\mu)/k_BT}+1)$ gives $f(\\mu)=1/2$ exactly (A) and a thermal smearing of width $\\sim k_BT$ (B). In the far tail the $+1$ is negligible and FD becomes MB (D). Fermions obey exclusion, so $0\\le f\\le 1$ always - $f>1$ is impossible (C false; that is the Bose-Einstein trap).",
      tags: ["fermi-dirac","occupation","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-03", n: 3, lane: "statmech", sub: "planck-wien", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows black-body spectral radiance for two temperatures. The hotter curve peaks at $\\lambda_{max}=580\\,\\mathrm{nm}$. Using Wien's displacement constant $b=2.90\\times10^{-3}\\,\\mathrm{m\\,K}$, the temperature of the hotter body, in kelvin (nearest 10 K), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">black-body spectral radiance</text>
        <line x1="64" y1="196" x2="432" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="196" x2="64" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M68,196 72,196 76,196 80,196 84,196 88,196 91,196 95,196 99,196 103,196 107,196 111,196 115,196 119,195 123,195 126,194 130,193 134,193 138,192 142,191 146,190 150,190 154,189 158,188 161,187 165,187 169,186 173,186 177,186 181,185 185,185 189,185 192,185 196,185 200,185 204,185 208,185 212,185 216,186 220,186 224,186 227,186 231,186 235,187 239,187 243,187 247,187 251,188 255,188 259,188 262,188 266,189 270,189 274,189 278,189 282,189 286,190 290,190 294,190 297,190 301,190 305,191 309,191 313,191 317,191 321,191 325,191 329,192 332,192 336,192 340,192 344,192 348,192 352,192 356,193 360,193 364,193 367,193 371,193 375,193 379,193 383,193 387,193 391,193 395,194 399,194 402,194 406,194 410,194 414,194 418,194" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="M68,196 72,196 76,196 80,196 84,196 88,196 91,194 95,189 99,179 103,166 107,150 111,133 115,116 119,100 123,86 126,75 130,67 134,61 138,57 142,56 146,56 150,58 154,61 158,65 161,69 165,74 169,79 173,84 177,89 181,95 185,100 189,105 192,109 196,114 200,118 204,123 208,127 212,130 216,134 220,137 224,141 227,144 231,147 235,149 239,152 243,154 247,156 251,158 255,160 259,162 262,164 266,166 270,167 274,169 278,170 282,171 286,173 290,174 294,175 297,176 301,177 305,178 309,179 313,179 317,180 321,181 325,182 329,182 332,183 336,183 340,184 344,184 348,185 352,185 356,186 360,186 364,187 367,187 371,187 375,188 379,188 383,188 387,189 391,189 395,189 399,189 402,190 406,190 410,190 414,190 418,191" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="143" y1="196" x2="143" y2="56" stroke="#7ec8ff" stroke-dasharray="4 3" stroke-width="1.1"/>
        <circle cx="143" cy="56" r="4" fill="#7ec8ff"/>
        <text x="143" y="46" fill="#7ec8ff" font-size="11" text-anchor="middle">580 nm</text>
        <line x1="196" y1="196" x2="196" y2="185" stroke="#e3bd6e" stroke-dasharray="4 3" stroke-width="1.1"/>
        <circle cx="196" cy="185" r="3.5" fill="#e3bd6e"/>
        <text x="240" y="96" fill="#7ec8ff" font-size="11">hotter</text>
        <text x="286" y="164" fill="#e3bd6e" font-size="11">cooler</text>
        <text x="418" y="214" fill="#b6c2cf" font-size="11">λ</text>
        <text x="24" y="46" fill="#b6c2cf" font-size="11">I(λ)</text>
      </svg>`,
      figCaption: "Hotter body: peak shifts to shorter wavelength AND the whole curve rises.",
      opts: [],
      ans: "4900 to 5100",
      sol: "Wien: $\\lambda_{max}T=b\\Rightarrow T=\\dfrac{2.90\\times10^{-3}}{580\\times10^{-9}}=5000\\,\\mathrm{K}$. Note the peak moves LEFT as $T$ rises; using $\\lambda_{max}\\propto T$ instead of $1/T$ is the standard slip.",
      tags: ["planck","wien"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-04", n: 4, lane: "atomic", sub: "zeeman", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the splitting of a $^{1}P_{1}\\to{}^{1}S_{0}$ transition in a weak magnetic field (normal Zeeman effect, singlet states, $g=1$). The number of distinct spectral lines observed is",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">normal Zeeman splitting</text>
        <text x="96" y="40" fill="#b6c2cf" font-size="11">B = 0</text>
        <text x="316" y="40" fill="#b6c2cf" font-size="11">B &gt; 0</text>
        <line x1="60" y1="70" x2="150" y2="70" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="24" y="74" fill="#7ec8ff" font-size="11">1P1</text>
        <line x1="60" y1="200" x2="150" y2="200" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="24" y="204" fill="#7ec8ff" font-size="11">1S0</text>
        <line x1="150" y1="70" x2="250" y2="52" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="150" y1="70" x2="250" y2="70" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="150" y1="70" x2="250" y2="88" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="250" y1="52" x2="360" y2="52" stroke="#e3bd6e" stroke-width="2.2"/>
        <line x1="250" y1="70" x2="360" y2="70" stroke="#e3bd6e" stroke-width="2.2"/>
        <line x1="250" y1="88" x2="360" y2="88" stroke="#e3bd6e" stroke-width="2.2"/>
        <text x="368" y="56" fill="#e3bd6e" font-size="10">m = +1</text>
        <text x="368" y="74" fill="#e3bd6e" font-size="10">m = 0</text>
        <text x="368" y="92" fill="#e3bd6e" font-size="10">m = -1</text>
        <line x1="150" y1="200" x2="360" y2="200" stroke="#e3bd6e" stroke-width="2.2"/>
        <text x="368" y="204" fill="#e3bd6e" font-size="10">m = 0</text>
        <line x1="280" y1="52" x2="280" y2="200" stroke="#9ad7a8" stroke-width="1.6"/>
        <line x1="305" y1="70" x2="305" y2="200" stroke="#9ad7a8" stroke-width="1.6"/>
        <line x1="330" y1="88" x2="330" y2="200" stroke="#9ad7a8" stroke-width="1.6"/>
        <polygon points="276,192 280,202 284,192" fill="#9ad7a8"/>
        <polygon points="301,192 305,202 309,192" fill="#9ad7a8"/>
        <polygon points="326,192 330,202 334,192" fill="#9ad7a8"/>
        <text x="120" y="140" fill="#c5d4e4" font-size="11">one line</text>
      </svg>`,
      figCaption: "Upper level splits into 3; lower level (J=0) does not split.",
      opts: ["$1$", "$2$", "$3$", "$9$"],
      ans: 2,
      sol: "$^{1}P_{1}$ ($J=1$) splits into $2J+1=3$ sublevels; $^{1}S_{0}$ ($J=0$) does not split. Selection rule $\\Delta m=0,\\pm1$ allows all three transitions, giving the classic normal Zeeman TRIPLET. $9$ would be every pair if the lower level also split into 3.",
      tags: ["zeeman","selection-rules"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-05", n: 5, lane: "atomic", sub: "franck-hertz", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is a Franck-Hertz curve for mercury vapour: collector current versus accelerating voltage. Successive current dips occur at $4.9$, $9.8$ and $14.7\\,\\mathrm{V}$. The first excitation energy of the atom, in eV (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Franck-Hertz: I vs accelerating V</text>
        <line x1="58" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="196" x2="58" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M58,185 59,185 60,184 61,184 63,184 64,183 65,183 66,183 67,182 68,182 69,181 71,181 72,181 73,180 74,180 75,180 76,179 77,179 79,178 80,178 81,178 82,177 83,177 84,177 85,176 87,176 88,175 89,175 90,175 91,174 92,174 93,174 95,173 96,173 97,172 98,172 99,172 100,171 101,171 103,171 104,170 105,170 106,169 107,169 108,169 109,168 111,168 112,168 113,167 114,167 115,166 116,166 117,166 119,165 120,165 121,165 122,164 123,164 124,163 125,163 127,163 128,162 129,162 130,162 131,161 132,161 133,160 135,160 136,160 137,159 138,159 139,159 140,159 141,158 143,158 144,158 145,158 146,158 147,158 148,158 150,159 151,159 152,160 153,161 154,162 155,163 156,164 158,166 159,168 160,169 161,171 162,173 163,175 164,177 166,178 167,179 168,180 169,181 170,181 171,180 172,180 174,179 175,177 176,175 177,173 178,171 179,168 180,166 182,163 183,160 184,158 185,156 186,153 187,151 188,149 190,148 191,146 192,145 193,144 194,143 195,142 196,141 198,140 199,140 200,139 201,139 202,138 203,138 204,137 206,137 207,137 208,136 209,136 210,135 211,135 212,135 214,134 215,134 216,134 217,133 218,133 219,132 220,132 222,132 223,131 224,131 225,131 226,130 227,130 228,129 230,129 231,129 232,128 233,128 234,128 235,127 236,127 238,126 239,126 240,126 241,125 242,125 243,125 244,124 246,124 247,124 248,123 249,123 250,123 251,122 252,122 254,122 255,122 256,122 257,122 258,123 259,123 260,124 262,125 263,126 264,128 265,130 266,132 267,135 268,138 270,141 271,145 272,148 273,152 274,156 275,159 276,162 278,165 279,167 280,169 281,170 282,170 283,170 284,169 286,167 287,164 288,161 289,157 290,153 291,149 292,145 294,140 295,136 296,132 297,128 298,124 299,121 300,118 302,115 303,113 304,111 305,109 306,108 307,106 308,105 310,104 311,104 312,103 313,102 314,102 315,101 316,101 318,100 319,100 320,100 321,99 322,99 323,98 324,98 326,98 327,97 328,97 329,96 330,96 331,96 332,95 334,95 335,95 336,94 337,94 338,93 339,93 341,93 342,92 343,92 344,92 345,91 346,91 347,90 349,90 350,90 351,89 352,89 353,89 354,88 355,88 357,88 358,87 359,87 360,87 361,86 362,86 363,86 365,86 366,86 367,86 368,86 369,87 370,88 371,89 373,90 374,92 375,94 376,96 377,100 378,103 379,107 381,112 382,117 383,122 384,127 385,133 386,138 387,143 389,148 390,152 391,156 392,158 393,160 394,160 395,160 397,158 398,155 399,151 400,147 401,141 402,136 403,130 405,123 406,117 407,111 408,105 409,100 410,95 411,90 413,86 414,82 415,79 416,77 417,74 418,72 419,71 421,69 422,68 423,67 424,67" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="170" y1="196" x2="170" y2="150" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="282" y1="196" x2="282" y2="120" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="394" y1="196" x2="394" y2="90" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="170" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">4.9</text>
        <text x="282" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">9.8</text>
        <text x="394" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">14.7</text>
        <text x="420" y="212" fill="#b6c2cf" font-size="11">V</text>
        <text x="30" y="46" fill="#b6c2cf" font-size="11">I</text>
        <text x="250" y="60" fill="#c5d4e4" font-size="10">dips equally spaced</text>
      </svg>`,
      figCaption: "Dips are equally spaced; the SPACING between them sets the excitation quantum.",
      opts: [],
      ans: "4.8 to 5.0",
      sol: "Electrons lose a fixed quantum of energy in each inelastic collision, so the dip spacing $\\Delta V=4.9\\,\\mathrm{V}$ gives an excitation energy $e\\Delta V=4.9\\,\\mathrm{eV}$. Reporting $14.7$ (the last dip) or $9.8$ confuses the $n$-th dip $nV_0$ with the quantum itself.",
      tags: ["franck-hertz","quantisation"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-06", n: 6, lane: "relativity", sub: "minkowski", type: "MCQ", marks: 2, diff: "apex",
      stem: "The spacetime diagram (units $c=1$) shows the light cone through the origin $O$ and four events. The event that is SPACELIKE separated from $O$ is",
      figSvg: `<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">spacetime diagram (c = 1)</text>
        <line x1="40" y1="130" x2="400" y2="130" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="220" y1="234" x2="220" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="124" y1="34" x2="316" y2="226" stroke="#e3bd6e" stroke-width="1.8"/>
        <line x1="316" y1="34" x2="124" y2="226" stroke="#e3bd6e" stroke-width="1.8"/>
        <path d="M220,130 L316,34 L124,34 Z" fill="rgba(126,200,255,0.10)"/>
        <path d="M220,130 L316,226 L124,226 Z" fill="rgba(126,200,255,0.10)"/>
        <text x="238" y="52" fill="#7ec8ff" font-size="10">future</text>
        <text x="238" y="216" fill="#7ec8ff" font-size="10">past</text>
        <circle cx="220" cy="130" r="4" fill="#c5d4e4"/>
        <text x="200" y="146" fill="#c5d4e4" font-size="12">O</text>
        <circle cx="252" cy="70" r="5" fill="#9ad7a8"/>
        <text x="260" y="66" fill="#9ad7a8" font-size="12">P</text>
        <circle cx="360" cy="110" r="5" fill="#ff8aa0"/>
        <text x="368" y="106" fill="#ff8aa0" font-size="12">Q</text>
        <circle cx="188" cy="196" r="5" fill="#9ad7a8"/>
        <text x="166" y="200" fill="#9ad7a8" font-size="12">R</text>
        <circle cx="268" cy="82" r="5" fill="#e3bd6e"/>
        <text x="276" y="94" fill="#e3bd6e" font-size="12">S</text>
        <text x="386" y="146" fill="#b6c2cf" font-size="11">x</text>
        <text x="228" y="44" fill="#b6c2cf" font-size="11">t</text>
      </svg>`,
      figCaption: "Shaded wedges are the timelike future and past. S lies on the 45 degree line.",
      opts: ["$P$", "$Q$", "$R$", "$S$"],
      ans: 1,
      sol: "$Q$ lies OUTSIDE the light cone, in the region where $|\\Delta x|>|\\Delta t|$, so $\\Delta s^2=\\Delta x^2-\\Delta t^2>0$: spacelike, no causal link to $O$. $P$ and $R$ sit inside the cone (timelike, causally connected); $S$ is on the cone itself (lightlike/null).",
      tags: ["minkowski","causality"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-07", n: 7, lane: "mathphys", sub: "contour", type: "MCQ", marks: 2, diff: "apex",
      stem: "The contour $C$ in the figure is a positively oriented circle of radius $2$ about the origin. The poles of $f(z)=\\dfrac{1}{(z-1)(z-3)}$ are marked. The value of $\\displaystyle\\oint_C f(z)\\,dz$ is",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">complex z-plane</text>
        <line x1="40" y1="130" x2="410" y2="130" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="110" y1="220" x2="110" y2="42" stroke="#8aa0b5" stroke-width="1.2"/>
        <circle cx="110" cy="130" r="76" fill="rgba(126,200,255,0.07)" stroke="#7ec8ff" stroke-width="2.2"/>
        <path d="M110,54 A76,76 0 0 1 158,74" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <polygon points="152,66 166,78 148,80" fill="#7ec8ff"/>
        <text x="150" y="48" fill="#7ec8ff" font-size="11">C</text>
        <circle cx="148" cy="130" r="5" fill="#ff8aa0"/>
        <text x="140" y="152" fill="#ff8aa0" font-size="11">z = 1</text>
        <circle cx="224" cy="130" r="5" fill="#e3bd6e"/>
        <text x="212" y="152" fill="#e3bd6e" font-size="11">z = 3</text>
        <circle cx="110" cy="130" r="3" fill="#c5d4e4"/>
        <text x="92" y="150" fill="#c5d4e4" font-size="11">0</text>
        <text x="396" y="150" fill="#b6c2cf" font-size="11">Re</text>
        <text x="118" y="54" fill="#b6c2cf" font-size="11">Im</text>
        <text x="250" y="196" fill="#c5d4e4" font-size="10">radius 2: encloses z = 1 only</text>
      </svg>`,
      figCaption: "Only the pole at z = 1 lies inside C; z = 3 is outside.",
      opts: ["$-\\pi i$", "$0$", "$+\\pi i$", "$2\\pi i$"],
      ans: 0,
      sol: "Only $z=1$ is enclosed. $\\mathrm{Res}_{z=1}=\\dfrac{1}{1-3}=-\\dfrac12$, so the integral is $2\\pi i\\left(-\\dfrac12\\right)=-\\pi i$. Getting $0$ means wrongly including BOTH poles (their residues $-1/2$ and $+1/2$ cancel) - which is the answer for $|z|=4$, not $|z|=2$.",
      tags: ["residue","contour"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-08", n: 8, lane: "em", sub: "coax", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows a coaxial cable: inner conductor of radius $a$ carrying current $I$ out of the page, outer shield of radius $b$ carrying $I$ back into the page. The magnitude of $\\mathbf{B}$ at a radius $r>b$ is",
      figSvg: `<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">coaxial cable (cross-section)</text>
        <circle cx="180" cy="132" r="92" fill="none" stroke="#5a6a7a" stroke-width="1.2" stroke-dasharray="4 3"/>
        <circle cx="180" cy="132" r="66" fill="rgba(227,189,110,0.16)" stroke="#e3bd6e" stroke-width="2.4"/>
        <circle cx="180" cy="132" r="26" fill="rgba(126,200,255,0.22)" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="174" y="138" fill="#7ec8ff" font-size="16">.</text>
        <text x="152" y="118" fill="#7ec8ff" font-size="11">I out</text>
        <text x="180" y="80" fill="#e3bd6e" font-size="14" text-anchor="middle">x</text>
        <text x="196" y="66" fill="#e3bd6e" font-size="11">I in</text>
        <line x1="180" y1="132" x2="206" y2="132" stroke="#7ec8ff" stroke-width="1.4"/>
        <text x="186" y="146" fill="#7ec8ff" font-size="10">a</text>
        <line x1="180" y1="132" x2="180" y2="198" stroke="#e3bd6e" stroke-width="1.4"/>
        <text x="186" y="180" fill="#e3bd6e" font-size="10">b</text>
        <line x1="180" y1="132" x2="252" y2="75" stroke="#9ad7a8" stroke-width="1.4" stroke-dasharray="3 2"/>
        <text x="236" y="94" fill="#9ad7a8" font-size="10">r</text>
        <text x="290" y="200" fill="#9ad7a8" font-size="10">Amperian loop r &gt; b</text>
      </svg>`,
      figCaption: "The dashed Amperian circle of radius r encloses BOTH conductors.",
      opts: [
        "$\\dfrac{\\mu_0 I}{2\\pi r}$",
        "$\\dfrac{\\mu_0 I}{2\\pi r}\\left(1-\\dfrac{a^2}{b^2}\\right)$",
        "$0$",
        "$\\dfrac{\\mu_0 I r}{2\\pi a^2}$"
      ],
      ans: 2,
      sol: "For $r>b$ the Amperian loop encloses $I_{enc}=I-I=0$, so $\\oint\\mathbf{B}\\cdot d\\boldsymbol{\\ell}=0$ and $B=0$: this is why coax does not radiate a net external field. $\\mu_0I/2\\pi r$ is the answer in the GAP $a<r<b$; $\\mu_0Ir/2\\pi a^2$ is the field INSIDE the inner conductor.",
      tags: ["ampere","coaxial"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-09", n: 9, lane: "classical", sub: "damped", type: "MCQ", marks: 2, diff: "apex",
      stem: "Three responses of a damped oscillator released from rest at $x_0$ are shown. Curve $A$ oscillates within a decaying envelope, $B$ returns to zero fastest without overshooting, and $C$ creeps back slowly. The damping of curve $B$ is",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">damped oscillator response</text>
        <line x1="56" y1="120" x2="428" y2="120" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="56" y1="216" x2="56" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M56,50 59,52 62,53 65,54 68,56 71,57 74,59 77,60 80,61 83,63 86,64 90,65 93,66 96,67 99,69 102,70 105,71 108,72 111,73 114,74 117,75 120,76 123,77 126,78 129,79 132,80 135,80 138,81 141,82 144,83 148,84 151,85 154,85 157,86 160,87 163,88 166,88 169,89 172,90 175,90 178,91 181,92 184,92 187,93 190,93 193,94 196,95 199,95 202,96 205,96 208,97 212,97 215,98 218,98 221,99 224,99 227,100 230,100 233,100 236,101 239,101 242,102 245,102 248,102 251,103 254,103 257,104 260,104 263,104 266,105 270,105 273,105 276,106 279,106 282,106 285,107 288,107 291,107 294,107 297,108 300,108 303,108 306,108 309,109 312,109 315,109 318,109 321,110 324,110 327,110 330,110 334,111 337,111 340,111 343,111 346,111 349,112 352,112 355,112 358,112 361,112 364,112 367,113 370,113 373,113 376,113 379,113 382,113 385,113 388,114 392,114 395,114 398,114 401,114 404,114 407,114 410,115 413,115 416,115 419,115 422,115" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="4 3"/>
        <path d="M56,190 59,188 62,187 65,186 68,184 71,183 74,181 77,180 80,179 83,177 86,176 90,175 93,174 96,173 99,171 102,170 105,169 108,168 111,167 114,166 117,165 120,164 123,163 126,162 129,161 132,160 135,160 138,159 141,158 144,157 148,156 151,155 154,155 157,154 160,153 163,152 166,152 169,151 172,150 175,150 178,149 181,148 184,148 187,147 190,147 193,146 196,145 199,145 202,144 205,144 208,143 212,143 215,142 218,142 221,141 224,141 227,140 230,140 233,140 236,139 239,139 242,138 245,138 248,138 251,137 254,137 257,136 260,136 263,136 266,135 270,135 273,135 276,134 279,134 282,134 285,133 288,133 291,133 294,133 297,132 300,132 303,132 306,132 309,131 312,131 315,131 318,131 321,130 324,130 327,130 330,130 334,129 337,129 340,129 343,129 346,129 349,128 352,128 355,128 358,128 361,128 364,128 367,127 370,127 373,127 376,127 379,127 382,127 385,127 388,126 392,126 395,126 398,126 401,126 404,126 407,126 410,125 413,125 416,125 419,125 422,125" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="4 3"/>
        <path d="M56,50 57,51 58,52 60,55 61,57 62,61 63,64 65,68 66,73 67,78 68,83 69,89 71,94 72,100 73,106 74,112 76,118 77,124 78,129 79,135 80,140 82,145 83,150 84,154 85,158 86,161 88,164 89,167 90,169 91,171 93,172 94,173 95,173 96,172 97,172 99,170 100,168 101,166 102,164 104,161 105,158 106,154 107,150 108,146 110,142 111,138 112,134 113,129 115,125 116,120 117,116 118,112 119,108 121,104 122,100 123,97 124,94 126,91 127,88 128,86 129,84 130,83 132,82 133,81 134,81 135,81 137,81 138,82 139,83 140,84 141,86 143,88 144,90 145,92 146,95 148,98 149,101 150,104 151,107 152,111 154,114 155,117 156,121 157,124 158,127 160,130 161,133 162,136 163,138 165,140 166,142 167,144 168,146 169,147 171,148 172,149 173,149 174,150 176,150 177,149 178,149 179,148 180,147 182,145 183,144 184,142 185,140 187,138 188,136 189,134 190,131 191,129 193,126 194,124 195,121 196,119 198,116 199,114 200,112 201,110 202,108 204,106 205,104 206,103 207,101 208,100 210,99 211,99 212,98 213,98 215,98 216,98 217,98 218,99 219,99 221,100 222,101 223,103 224,104 226,105 227,107 228,109 229,110 230,112 232,114 233,116 234,118 235,120 237,121 238,123 239,125 240,127 241,128 243,130 244,131 245,132 246,133 248,134 249,135 250,136 251,136 252,136 254,137 255,137 256,137 257,136 259,136 260,135 261,135 262,134 263,133 265,132 266,131 267,129 268,128 270,127 271,126 272,124 273,123 274,121 276,120 277,119 278,117 279,116 280,115 282,114 283,113 284,112 285,111 287,110 288,109 289,109 290,108 291,108 293,108 294,108 295,108 296,108 298,108 299,108 300,109 301,109 302,110 304,111 305,111 306,112 307,113 309,114 310,115 311,116 312,117 313,118 315,119 316,120 317,121 318,122 320,123 321,124 322,125 323,126 324,127 326,127 327,128 328,128 329,129 330,129 332,129 333,129 334,129 335,129 337,129 338,129 339,129 340,128 341,128 343,127 344,127 345,126 346,126 348,125 349,124 350,123 351,123 352,122 354,121 355,120 356,120 357,119 359,118 360,117 361,117 362,116 363,116 365,115 366,115 367,114 368,114 370,113 371,113 372,113 373,113 374,113 376,113 377,113 378,113 379,114 381,114 382,114 383,115 384,115 385,115 387,116 388,116 389,117 390,118 392,118 393,119 394,119 395,120 396,120 398,121 399,122 400,122 401,123 402,123 404,123 405,124 406,124 407,124 409,125 410,125 411,125 412,125 413,125 415,125 416,125 417,125 418,125 420,125 421,125 422,124" fill="none" stroke="#7ec8ff" stroke-width="2.1"/>
        <path d="M56,50 59,51 62,54 65,58 68,62 71,67 74,72 77,77 80,81 83,86 86,90 90,93 93,97 96,99 99,102 102,104 105,106 108,108 111,110 114,111 117,112 120,114 123,114 126,115 129,116 132,117 135,117 138,117 141,118 144,118 148,118 151,119 154,119 157,119 160,119 163,119 166,119 169,120 172,120 175,120 178,120 181,120 184,120 187,120 190,120 193,120 196,120 199,120 202,120 205,120 208,120 212,120 215,120 218,120 221,120 224,120 227,120 230,120 233,120 236,120 239,120 242,120 245,120 248,120 251,120 254,120 257,120 260,120 263,120 266,120 270,120 273,120 276,120 279,120 282,120 285,120 288,120 291,120 294,120 297,120 300,120 303,120 306,120 309,120 312,120 315,120 318,120 321,120 324,120 327,120 330,120 334,120 337,120 340,120 343,120 346,120 349,120 352,120 355,120 358,120 361,120 364,120 367,120 370,120 373,120 376,120 379,120 382,120 385,120 388,120 392,120 395,120 398,120 401,120 404,120 407,120 410,120 413,120 416,120 419,120 422,120" fill="none" stroke="#ff8aa0" stroke-width="2.3"/>
        <path d="M56,50 59,54 62,57 65,61 68,64 71,67 74,70 77,72 80,75 83,77 86,80 90,82 93,84 96,86 99,88 102,89 105,91 108,93 111,94 114,95 117,97 120,98 123,99 126,100 129,101 132,102 135,103 138,104 141,105 144,106 148,107 151,107 154,108 157,109 160,109 163,110 166,110 169,111 172,111 175,112 178,112 181,113 184,113 187,113 190,114 193,114 196,114 199,115 202,115 205,115 208,116 212,116 215,116 218,116 221,116 224,117 227,117 230,117 233,117 236,117 239,117 242,118 245,118 248,118 251,118 254,118 257,118 260,118 263,118 266,118 270,119 273,119 276,119 279,119 282,119 285,119 288,119 291,119 294,119 297,119 300,119 303,119 306,119 309,119 312,119 315,119 318,119 321,119 324,119 327,119 330,120 334,120 337,120 340,120 343,120 346,120 349,120 352,120 355,120 358,120 361,120 364,120 367,120 370,120 373,120 376,120 379,120 382,120 385,120 388,120 392,120 395,120 398,120 401,120 404,120 407,120 410,120 413,120 416,120 419,120 422,120" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <text x="120" y="44" fill="#7ec8ff" font-size="11">A</text>
        <text x="120" y="74" fill="#ff8aa0" font-size="11">B</text>
        <text x="300" y="82" fill="#9ad7a8" font-size="11">C</text>
        <text x="416" y="112" fill="#b6c2cf" font-size="11">t</text>
        <text x="30" y="52" fill="#b6c2cf" font-size="11">x</text>
      </svg>`,
      figCaption: "B is the borderline case between oscillatory and non-oscillatory return.",
      opts: [
        "under-damped, $\\gamma<\\omega_0$",
        "critically damped, $\\gamma=\\omega_0$",
        "over-damped, $\\gamma>\\omega_0$",
        "undamped, $\\gamma=0$"
      ],
      ans: 1,
      sol: "Fastest return to equilibrium with NO overshoot is the definition of critical damping, $\\gamma=\\omega_0$ (repeated root). Curve $A$ is under-damped (oscillates inside $e^{-\\gamma t}$) and $C$ is over-damped (slower, two real roots). A common error is to assume the slowest curve is critical.",
      tags: ["damping","critical"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-10", n: 10, lane: "solid", sub: "hall", type: "MCQ", marks: 2, diff: "apex",
      stem: "A rectangular slab carries conventional current $I$ along $+x$ in a magnetic field $\\mathbf{B}$ along $+z$, as shown. A steady Hall voltage develops across the $y$-faces. If the measured Hall coefficient $R_H=1/(nq)$ is POSITIVE, the majority charge carriers are",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Hall effect geometry</text>
        <polygon points="90,150 300,150 350,112 140,112" fill="rgba(126,200,255,0.10)" stroke="#7ec8ff" stroke-width="1.8"/>
        <polygon points="90,150 300,150 300,186 90,186" fill="rgba(126,200,255,0.18)" stroke="#7ec8ff" stroke-width="1.8"/>
        <polygon points="300,150 350,112 350,148 300,186" fill="rgba(126,200,255,0.06)" stroke="#7ec8ff" stroke-width="1.8"/>
        <line x1="40" y1="168" x2="88" y2="168" stroke="#e3bd6e" stroke-width="2.4"/>
        <polygon points="80,162 94,168 80,174" fill="#e3bd6e"/>
        <text x="44" y="158" fill="#e3bd6e" font-size="11">I</text>
        <line x1="200" y1="104" x2="200" y2="56" stroke="#ff8aa0" stroke-width="2.2"/>
        <polygon points="194,64 200,50 206,64" fill="#ff8aa0"/>
        <text x="208" y="60" fill="#ff8aa0" font-size="12">B (+z)</text>
        <circle cx="196" cy="150" r="4" fill="#9ad7a8"/>
        <text x="150" y="212" fill="#9ad7a8" font-size="11">V_H measured across y-faces</text>
        <line x1="196" y1="186" x2="196" y2="204" stroke="#9ad7a8" stroke-width="1.2"/>
        <text x="330" y="176" fill="#b6c2cf" font-size="11">x</text>
        <text x="360" y="120" fill="#b6c2cf" font-size="11">y</text>
      </svg>`,
      figCaption: "Sign of R_H, not its magnitude, identifies the carrier.",
      opts: [
        "electrons, since current is carried by electrons in every solid",
        "holes (positive carriers)",
        "electrons, because $\\mathbf{B}$ is along $+z$",
        "indeterminate without knowing the slab thickness"
      ],
      ans: 1,
      sol: "$R_H=1/(nq)$ carries the SIGN of the carrier charge $q$. $R_H>0\\Rightarrow q>0$: holes, i.e. a p-type semiconductor. Electron conduction ($q=-e$) gives $R_H<0$. Thickness affects the magnitude of $V_H=IB/(nqt)$, never the sign (D false).",
      tags: ["hall","semiconductor"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-11", n: 11, lane: "thermo", sub: "phase-diagram", type: "MSQ", marks: 2, diff: "apex",
      stem: "A $P$-$T$ phase diagram of a normal substance is shown, with triple point $T_p$ and critical point $C$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">P-T phase diagram</text>
        <line x1="58" y1="206" x2="430" y2="206" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="206" x2="58" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M58,196 C110,178 158,160 186,140" fill="none" stroke="#9ad7a8" stroke-width="2.2"/>
        <path d="M186,140 C196,104 202,72 206,44" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <path d="M186,140 C240,122 300,98 348,74" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <circle cx="186" cy="140" r="4.5" fill="#ff8aa0"/>
        <text x="140" y="152" fill="#ff8aa0" font-size="11">Tp</text>
        <circle cx="348" cy="74" r="5" fill="#ff8aa0"/>
        <text x="356" y="68" fill="#ff8aa0" font-size="11">C</text>
        <text x="104" y="96" fill="#c5d4e4" font-size="12">SOLID</text>
        <text x="250" y="150" fill="#c5d4e4" font-size="12">LIQUID</text>
        <text x="286" y="192" fill="#c5d4e4" font-size="12">VAPOUR</text>
        <text x="196" y="60" fill="#7ec8ff" font-size="9">fusion</text>
        <text x="292" y="98" fill="#e3bd6e" font-size="9">vaporisation</text>
        <text x="72" y="182" fill="#9ad7a8" font-size="9">sublimation</text>
        <text x="418" y="222" fill="#b6c2cf" font-size="11">T</text>
        <text x="30" y="46" fill="#b6c2cf" font-size="11">P</text>
      </svg>`,
      figCaption: "Three coexistence curves meet at Tp. The vaporisation curve TERMINATES at C.",
      opts: [
        "At the triple point all three phases coexist and, by Gibbs' phase rule, the number of degrees of freedom is zero",
        "Beyond the critical point $C$ there is no distinction between liquid and vapour",
        "Along any coexistence curve the slope obeys the Clausius-Clapeyron relation $dP/dT=L/(T\\Delta V)$",
        "The fusion curve must always slope forward (positive $dP/dT$) for every substance"
      ],
      ans: [0, 1, 2],
      sol: "Gibbs: $F=C-P+2=1-3+2=0$, an invariant point (A). Past $C$ the two fluid phases become one supercritical fluid (B). Clausius-Clapeyron holds on each coexistence line (C). Water is the famous counterexample to (D): ice is less dense than liquid water, $\\Delta V<0$, so its fusion curve leans BACKWARD - which is why ice melts under pressure (D false).",
      tags: ["phase-rule","clausius-clapeyron","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-12", n: 12, lane: "classical", sub: "lissajous", type: "MCQ", marks: 2, diff: "apex",
      stem: "The Lissajous figure shown is traced by $x=A\\sin(\\omega_x t)$, $y=A\\sin(\\omega_y t+\\phi)$ on an oscilloscope. Reading the tangencies against the dashed bounding box, the frequency ratio $\\omega_x:\\omega_y$ is",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">oscilloscope XY mode</text>
        <rect x="126" y="50" width="192" height="132" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="5 3"/>
        <line x1="60" y1="116" x2="392" y2="116" stroke="#2f3f52" stroke-width="1"/>
        <line x1="222" y1="212" x2="222" y2="40" stroke="#2f3f52" stroke-width="1"/>
        <path d="M222,116 228,114 234,112 240,110 246,108 252,106 257,104 263,102 268,100 273,98 278,96 283,94 288,92 292,90 296,88 300,86 303,84 306,82 309,81 311,79 313,77 315,76 316,74 317,72 318,71 318,69 318,68 317,66 316,65 315,64 313,63 311,61 309,60 306,59 303,58 300,57 296,56 292,55 288,55 283,54 278,53 273,53 268,52 263,52 257,51 252,51 246,51 240,50 234,50 228,50 222,50 216,50 210,50 204,50 198,51 192,51 187,51 181,52 176,52 171,53 166,53 161,54 156,55 152,55 148,56 144,57 141,58 138,59 135,60 133,61 131,63 129,64 128,65 127,66 126,68 126,69 126,71 127,72 128,74 129,76 131,77 133,79 135,81 138,82 141,84 144,86 148,88 152,90 156,92 161,94 166,96 171,98 176,100 181,102 187,104 192,106 198,108 204,110 210,112 216,114 222,116 228,118 234,120 240,122 246,124 252,126 257,128 263,130 268,132 273,134 278,136 283,138 288,140 292,142 296,144 300,146 303,148 306,150 309,151 311,153 313,155 315,156 316,158 317,160 318,161 318,163 318,164 317,166 316,167 315,168 313,169 311,171 309,172 306,173 303,174 300,175 296,176 292,177 288,177 283,178 278,179 273,179 268,180 263,180 257,181 252,181 246,181 240,182 234,182 228,182 222,182 216,182 210,182 204,182 198,181 192,181 187,181 181,180 176,180 171,179 166,179 161,178 156,177 152,177 148,176 144,175 141,174 138,173 135,172 133,171 131,169 129,168 128,167 127,166 126,164 126,163 126,161 127,160 128,158 129,156 131,155 133,153 135,151 138,150 141,148 144,146 148,144 152,142 156,140 161,138 166,136 171,134 176,132 181,130 187,128 192,126 198,124 204,122 210,120 216,118 222,116 Z" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <circle cx="222" cy="50" r="3" fill="#e3bd6e"/>
        <circle cx="222" cy="182" r="3" fill="#e3bd6e"/>
        <text x="230" y="46" fill="#e3bd6e" font-size="10">top: 1 touch</text>
        <text x="126" y="200" fill="#9ad7a8" font-size="10">side: 2 touches each</text>
        <circle cx="126" cy="83" r="3" fill="#9ad7a8"/>
        <circle cx="126" cy="149" r="3" fill="#9ad7a8"/>
        <circle cx="318" cy="83" r="3" fill="#9ad7a8"/>
        <circle cx="318" cy="149" r="3" fill="#9ad7a8"/>
        <text x="384" y="132" fill="#b6c2cf" font-size="11">x</text>
        <text x="230" y="52" fill="#b6c2cf" font-size="11"></text>
      </svg>`,
      figCaption: "Tangency count: 1 touch on the top edge, 2 touches on each side edge.",
      opts: ["$1:1$", "$1:2$", "$2:1$", "$3:2$"],
      ans: 2,
      sol: "The horizontal drive completes a full cycle each time the spot reaches a SIDE edge, the vertical drive each time it reaches the TOP edge, so $\\dfrac{\\omega_x}{\\omega_y}=\\dfrac{\\text{touches on a vertical (side) edge}}{\\text{touches on a horizontal (top) edge}}=\\dfrac{2}{1}$. The figure-of-eight is exactly $x=\\sin 2t,\\ y=\\sin t$. Inverting the count gives the trap $1:2$.",
      tags: ["lissajous","oscilloscope"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
