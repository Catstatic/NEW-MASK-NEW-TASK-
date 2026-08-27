/* PAPERFORGE — APEX FIG IX · classical mechanics + nuclear physics
   Final figure set. Original problems (not PYQ copies). Curves COMPUTED:
   central-force conics, rocket log law, Rutherford b(theta), Cs-137 gamma
   spectrum with true Compton edge, R = R0 A^(1/3), fission barrier,
   exponential attenuation. Closes the last two syllabus gaps. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-9"] = {
  id: "pf-apex-fig-9",
  label: "APEX FIGURES IX — GATE sting (classical mechanics · nuclear · 12 Q)",
  series: "APEX-FIG",
  stage: "F9",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level FIGURE set 9. Final figure bank: six classical + six nuclear, closing the last weightage gaps.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 12,
  partCounts: { FIG: 12 },
  typeTally: { MCQ: 7, MSQ: 3, NAT: 2 },
  questions: [
    {
      id: "AF9-01", n: 1, lane: "classical", sub: "inertia-tensor", type: "MCQ", marks: 2, diff: "apex",
      stem: "A uniform solid CUBE of mass $M$ and side $a$ is shown with two axes through its centre of mass: axis $1$ normal to a face, and axis $2$ along a body diagonal. Comparing the moments of inertia $I_1$ and $I_2$,",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">uniform cube, two axes through the centre</text>
        <g stroke="#8aa0b5" stroke-width="1.6" fill="none">
          <rect x="140" y="82" width="120" height="120"/>
          <path d="M140,82 L188,44 L308,44 L260,82"/>
          <path d="M308,44 L308,164 L260,202"/>
          <path d="M140,202 L188,164 L308,164" stroke-dasharray="4 3"/>
          <path d="M188,44 L188,164" stroke-dasharray="4 3"/>
        </g>
        <line x1="224" y1="212" x2="224" y2="40" stroke="#7ec8ff" stroke-width="2.2" stroke-dasharray="7 4"/>
        <text x="224" y="34" fill="#7ec8ff" font-size="11" text-anchor="middle">axis 1</text>
        <text x="224" y="232" fill="#7ec8ff" font-size="9" text-anchor="middle">normal to a face</text>
        <line x1="128" y1="214" x2="320" y2="34" stroke="#e3bd6e" stroke-width="2.2" stroke-dasharray="7 4"/>
        <text x="326" y="40" fill="#e3bd6e" font-size="11">axis 2</text>
        <text x="316" y="230" fill="#e3bd6e" font-size="9">body diagonal</text>
        <circle cx="224" cy="123" r="4" fill="#ff8aa0"/>
        <text x="234" y="140" fill="#ff8aa0" font-size="10">CM</text>
        <line x1="112" y1="142" x2="137" y2="142" stroke="#5a6a7a" stroke-width="1"/><text x="108" y="146" fill="#c5d4e4" font-size="10" text-anchor="end">side a</text>
      </svg>`,
      figCaption: "Both axes pass through the centre of mass of the same cube.",
      opts: [
        "$I_2=\\tfrac12 I_1$",
        "$I_2=\\sqrt{3}\\,I_1$",
        "$I_1=I_2$",
        "$I_2=\\tfrac{1}{3}I_1$"
      ],
      ans: 2,
      sol: "For a cube the inertia tensor about the centre of mass is ISOTROPIC: $I_{ij}=\\tfrac16Ma^2\\delta_{ij}$, because the three principal moments are equal. When all three principal moments coincide, EVERY axis through the CM is a principal axis with the same moment, so $I_1=I_2=\\tfrac16Ma^2$. The instinct that a diagonal axis must differ is the trap - it holds for a rectangular block, not for a cube.",
      tags: ["inertia-tensor","principal-axes"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-02", n: 2, lane: "classical", sub: "coriolis", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows a body moving with velocity $\\mathbf{v}'$ as seen in a frame rotating with angular velocity $\\boldsymbol{\\omega}$, together with the fictitious forces acting on it. Which statement(s) about the Coriolis force $\\mathbf{F}_{\\mathrm{cor}}=-2m\\,\\boldsymbol{\\omega}\\times\\mathbf{v}'$ is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rotating frame</text>
        <circle cx="186" cy="134" r="96" fill="rgba(126,200,255,0.05)" stroke="#5a6a7a" stroke-dasharray="5 4"/>
        <circle cx="186" cy="134" r="4" fill="#c5d4e4"/>
        <path d="M186,38 A96,96 0 0 1 258,70" fill="none" stroke="#9ad7a8" stroke-width="2"/>
        <polygon points="250,62 266,76 246,78" fill="#9ad7a8"/>
        <text x="262" y="50" fill="#9ad7a8" font-size="12">&#969;</text>
        <circle cx="186" cy="134" r="3" fill="#9ad7a8"/>
        <circle cx="150" cy="160" r="7" fill="#152028" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="158" y1="154" x2="228" y2="106" stroke="#7ec8ff" stroke-width="2.4"/>
        <polygon points="220,100 236,100 224,114" fill="#7ec8ff"/>
        <text x="234" y="122" fill="#7ec8ff" font-size="12">v&#8242;</text>
        <line x1="150" y1="160" x2="106" y2="196" stroke="#ff8aa0" stroke-width="2.2"/>
        <polygon points="112,190 98,202 110,204" fill="#ff8aa0"/>
        <text x="60" y="214" fill="#ff8aa0" font-size="11">F_cor</text>
        <line x1="150" y1="160" x2="112" y2="126" stroke="#e3bd6e" stroke-width="2"/>
        <polygon points="118,132 104,120 116,118" fill="#e3bd6e"/>
        <text x="52" y="118" fill="#e3bd6e" font-size="11">F_cent</text>
        <text x="300" y="196" fill="#c5d4e4" font-size="10">F_cor &#8869; v&#8242;</text>
      </svg>`,
      figCaption: "The Coriolis force is drawn perpendicular to the velocity in the rotating frame.",
      opts: [
        "It does NO work on the body, since it is always perpendicular to $\\mathbf{v}'$",
        "It vanishes for a body at rest in the rotating frame",
        "In the northern hemisphere it deflects horizontal motion to the right",
        "It is a real interaction force and therefore obeys Newton's third law"
      ],
      ans: [0, 1, 2],
      sol: "A cross product with $\\mathbf{v}'$ is perpendicular to $\\mathbf{v}'$, so $\\mathbf{F}\\cdot\\mathbf{v}'=0$ and no work is done (A). It is proportional to $\\mathbf{v}'$, hence zero for a stationary body - unlike the CENTRIFUGAL force, which survives at rest (B). The right-deflection in the northern hemisphere drives cyclonic circulation (C). But it is a FICTITIOUS force arising from the non-inertial frame: there is no reaction partner and Newton's third law does not apply (D false).",
      tags: ["coriolis","non-inertial","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-03", n: 3, lane: "classical", sub: "central-force-orbit", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the family of orbits $r=\\dfrac{p}{1+e\\cos\\theta}$ in an attractive inverse-square field, for eccentricities $e=0$, $e=0.55$, $e=1$ and $e=1.6$. The orbit drawn for $e=1$ corresponds to a total mechanical energy",
      figSvg: `<svg viewBox="0 0 500 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="498" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="250" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">central-force orbits</text>
        <path d="M195,225 203,215 210,207 215,200 220,194 223,189 227,185 230,181 232,178 234,175 236,172 238,170 239,168 241,166 242,164 243,162 244,161 245,160 246,158 247,157 247,156 248,155 249,154 249,153 250,152 251,151 251,150 251,150 252,149 252,148 253,147 253,147 253,146 254,146 254,145 254,145 255,144 255,144 255,143 255,143 256,142 256,142 256,141 256,141 256,140 257,140 257,140 257,139 257,139 257,139 257,138 258,138 258,137 258,137 258,137 258,137 258,136 258,136 258,136 258,135 258,135 259,135 259,134 259,134 259,134 259,134 259,133 259,133 259,133 259,133 259,132 259,132 259,132 259,132 259,131 259,131 260,131 260,131 260,131 260,130 260,130 260,130 260,130 260,129 260,129 260,129 260,129 260,129 260,128 260,128 260,128 260,128 260,127 260,127 260,127 260,127 260,127 260,126 260,126 260,126 260,126 260,126 260,125 260,125 260,125 260,125 260,125 260,124 260,124 260,124 260,124 260,123 260,123 260,123 260,123 260,123 260,122 260,122 260,122 260,122 260,121 260,121 260,121 259,121 259,121 259,120 259,120 259,120 259,120 259,119 259,119 259,119 259,119 259,118 259,118 259,118 259,118 259,117 258,117 258,117 258,116 258,116 258,116 258,115 258,115 258,115 258,115 258,114 257,114 257,113 257,113 257,113 257,112 257,112 256,112 256,111 256,111 256,110 256,110 255,109 255,109 255,108 255,108 254,107 254,107 254,106 253,106 253,105 253,105 252,104 252,103 251,102 251,102 251,101 250,100 249,99 249,98 248,97 247,96 247,95 246,94 245,92 244,91 243,90 242,88 241,86 239,84 238,82 236,80 234,77 232,74 230,71 227,67 223,63 220,58 215,52 210,45 203,37" fill="none" stroke="#ff8aa0" stroke-width="2"/>
        <path d="M163,198 169,196 175,194 180,192 185,190 189,188 194,186 197,184 201,183 204,181 207,180 210,178 213,177 215,176 218,174 220,173 222,172 224,171 226,170 228,169 229,168 231,167 232,166 234,165 235,164 236,163 237,163 238,162 239,161 240,160 241,160 242,159 243,158 244,157 245,157 246,156 246,155 247,155 248,154 248,154 249,153 249,153 250,152 251,151 251,151 252,150 252,150 252,149 253,149 253,148 254,148 254,148 254,147 255,147 255,146 256,146 256,145 256,145 256,144 257,144 257,144 257,143 258,143 258,143 258,142 258,142 258,141 259,141 259,141 259,140 259,140 259,140 260,139 260,139 260,139 260,138 260,138 260,138 261,137 261,137 261,137 261,136 261,136 261,136 261,135 261,135 262,135 262,134 262,134 262,134 262,134 262,133 262,133 262,133 262,132 262,132 262,132 262,132 262,131 263,131 263,131 263,130 263,130 263,130 263,130 263,129 263,129 263,129 263,128 263,128 263,128 263,128 263,127 263,127 263,127 263,127 263,126 263,126 263,126 263,125 263,125 263,125 263,125 263,124 263,124 263,124 263,124 263,123 263,123 263,123 263,122 263,122 263,122 263,122 263,121 263,121 262,121 262,120 262,120 262,120 262,120 262,119 262,119 262,119 262,118 262,118 262,118 262,118 262,117 261,117 261,117 261,116 261,116 261,116 261,115 261,115 261,115 260,114 260,114 260,114 260,113 260,113 260,113 259,112 259,112 259,112 259,111 259,111 258,111 258,110 258,110 258,109 258,109 257,109 257,108 257,108 256,108 256,107 256,107 256,106 255,106 255,105 254,105 254,104 254,104 253,104 253,103 252,103 252,102 252,102 251,101 251,101 250,100 249,99 249,99 248,98 248,98 247,97 246,97 246,96 245,95 244,95 243,94 242,93 241,92 240,92 239,91 238,90 237,89 236,89 235,88 234,87 232,86 231,85 229,84 228,83 226,82 224,81 222,80 220,79 218,78 215,76 213,75 210,74 207,72 204,71 201,69 197,68 194,66 189,64 185,62 180,60 175,58 169,56 163,54" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="M192,126 192,127 192,128 192,130 193,131 193,132 193,133 194,134 194,135 194,137 195,138 196,139 196,140 197,141 197,142 198,143 199,144 200,145 201,146 201,146 202,147 203,148 204,149 205,149 206,150 207,151 208,151 209,152 210,153 211,153 212,154 213,154 214,154 215,155 216,155 217,155 218,156 219,156 220,156 221,156 222,157 223,157 224,157 225,157 226,157 227,157 228,157 229,157 230,157 231,157 232,157 233,157 234,157 235,157 236,157 236,157 237,156 238,156 239,156 240,156 240,156 241,156 242,155 243,155 243,155 244,155 245,154 245,154 246,154 247,154 247,153 248,153 248,153 249,153 249,152 250,152 251,152 251,151 252,151 252,151 253,150 253,150 254,150 254,149 254,149 255,149 255,148 256,148 256,148 256,147 257,147 257,147 258,146 258,146 258,146 259,145 259,145 259,145 260,144 260,144 260,144 260,143 261,143 261,143 261,142 262,142 262,142 262,141 262,141 262,140 263,140 263,140 263,139 263,139 264,139 264,138 264,138 264,138 264,137 264,137 265,137 265,136 265,136 265,136 265,135 265,135 265,134 265,134 266,134 266,133 266,133 266,133 266,132 266,132 266,132 266,131 266,131 266,131 266,130 266,130 267,130 267,129 267,129 267,128 267,128 267,128 267,127 267,127 267,127 267,126 267,126 267,126 267,125 267,125 267,125 267,124 267,124 267,124 267,123 267,123 267,122 266,122 266,122 266,121 266,121 266,121 266,120 266,120 266,120 266,119 266,119 266,119 266,118 265,118 265,118 265,117 265,117 265,116 265,116 265,116 265,115 264,115 264,115 264,114 264,114 264,114 264,113 263,113 263,113 263,112 263,112 262,112 262,111 262,111 262,110 262,110 261,110 261,109 261,109 260,109 260,108 260,108 260,108 259,107 259,107 259,107 258,106 258,106 258,106 257,105 257,105 256,105 256,104 256,104 255,104 255,103 254,103 254,103 254,102 253,102 253,102 252,101 252,101 251,101 251,100 250,100 249,100 249,99 248,99 248,99 247,99 247,98 246,98 245,98 245,98 244,97 243,97 243,97 242,97 241,96 240,96 240,96 239,96 238,96 237,96 236,95 236,95 235,95 234,95 233,95 232,95 231,95 230,95 229,95 228,95 227,95 226,95 225,95 224,95 223,95 222,95 221,96 220,96 219,96 218,96 217,97 216,97 215,97 214,98 213,98 212,98 211,99 210,99 209,100 208,101 207,101 206,102 205,103 204,103 203,104 202,105 201,106 201,106 200,107 199,108 198,109 197,110 197,111 196,112 196,113 195,114 194,115 194,117 194,118 193,119 193,120 193,121 192,122 192,124 192,125 192,126" fill="none" stroke="#9ad7a8" stroke-width="2"/>
        <path d="M234,126 234,126 234,127 234,127 234,127 234,128 234,128 234,128 234,129 234,129 234,129 234,130 234,130 234,130 235,131 235,131 235,131 235,132 235,132 235,132 235,133 235,133 236,133 236,133 236,134 236,134 236,134 236,135 237,135 237,135 237,135 237,136 237,136 238,136 238,137 238,137 238,137 238,137 239,138 239,138 239,138 239,138 240,138 240,139 240,139 241,139 241,139 241,139 241,140 242,140 242,140 242,140 243,140 243,140 243,141 243,141 244,141 244,141 244,141 245,141 245,141 245,141 246,142 246,142 246,142 247,142 247,142 247,142 248,142 248,142 248,142 249,142 249,142 249,142 250,142 250,142 250,142 251,142 251,142 251,142 252,142 252,142 252,142 253,142 253,142 253,142 254,142 254,142 254,142 255,141 255,141 255,141 256,141 256,141 256,141 257,141 257,141 257,140 257,140 258,140 258,140 258,140 259,140 259,139 259,139 259,139 260,139 260,139 260,138 261,138 261,138 261,138 261,138 262,137 262,137 262,137 262,137 262,136 263,136 263,136 263,135 263,135 263,135 264,135 264,134 264,134 264,134 264,133 264,133 265,133 265,133 265,132 265,132 265,132 265,131 265,131 265,131 266,130 266,130 266,130 266,129 266,129 266,129 266,128 266,128 266,128 266,127 266,127 266,127 266,126 266,126 266,126 266,125 266,125 266,125 266,124 266,124 266,124 266,123 266,123 266,123 266,122 266,122 266,122 265,121 265,121 265,121 265,120 265,120 265,120 265,119 265,119 264,119 264,119 264,118 264,118 264,118 264,117 263,117 263,117 263,117 263,116 263,116 262,116 262,115 262,115 262,115 262,115 261,114 261,114 261,114 261,114 260,114 260,113 260,113 259,113 259,113 259,113 259,112 258,112 258,112 258,112 257,112 257,112 257,111 257,111 256,111 256,111 256,111 255,111 255,111 255,111 254,110 254,110 254,110 253,110 253,110 253,110 252,110 252,110 252,110 251,110 251,110 251,110 250,110 250,110 250,110 249,110 249,110 249,110 248,110 248,110 248,110 247,110 247,110 247,110 246,110 246,110 246,110 245,111 245,111 245,111 244,111 244,111 244,111 243,111 243,111 243,112 243,112 242,112 242,112 242,112 241,112 241,113 241,113 241,113 240,113 240,113 240,114 239,114 239,114 239,114 239,114 238,115 238,115 238,115 238,115 238,116 237,116 237,116 237,117 237,117 237,117 236,117 236,118 236,118 236,118 236,119 236,119 235,119 235,119 235,120 235,120 235,120 235,121 235,121 235,121 234,122 234,122 234,122 234,123 234,123 234,123 234,124 234,124 234,124 234,125 234,125 234,125 234,126 234,126" fill="none" stroke="#7ec8ff" stroke-width="2"/>
        <circle cx="250" cy="126" r="5" fill="#e3bd6e"/>
        <line x1="154" y1="126" x2="250" y2="126" stroke="#e3bd6e" stroke-width="1"/><text x="150" y="130" fill="#e3bd6e" font-size="9" text-anchor="end">focus</text>
        <text x="392" y="52" fill="#ff8aa0" font-size="11">e = 1.6</text>
        <text x="392" y="72" fill="#e3bd6e" font-size="11">e = 1</text>
        <text x="392" y="92" fill="#9ad7a8" font-size="11">e = 0.55</text>
        <text x="392" y="112" fill="#7ec8ff" font-size="11">e = 0</text>
        <text x="392" y="146" fill="#c5d4e4" font-size="9">bound orbits close;</text>
        <text x="392" y="162" fill="#c5d4e4" font-size="9">open ones escape</text>
      </svg>`,
      figCaption: "The e = 1 curve is the borderline between the closed and the open orbits.",
      opts: [
        "$E=0$ exactly",
        "$E<0$",
        "$E>0$",
        "$E=-\\dfrac{k}{2p}$"
      ],
      ans: 0,
      sol: "Eccentricity and energy are linked by $e=\\sqrt{1+\\dfrac{2EL^2}{mk^2}}$. Setting $e=1$ forces $E=0$: the parabolic orbit is exactly the escape trajectory, reaching infinity with zero speed. $E<0$ gives $e<1$ (bound ellipses) and $E>0$ gives $e>1$ (hyperbolic flyby).",
      tags: ["kepler","eccentricity"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-04", n: 4, lane: "classical", sub: "gyroscope", type: "MCQ", marks: 2, diff: "apex",
      stem: "A spinning gyroscope supported at one end precesses about the vertical, as drawn. Its precession rate is $\\Omega=\\dfrac{Mgr}{I\\omega}$. If the SPIN rate $\\omega$ is doubled while everything else is unchanged, the precession rate",
      figSvg: `<svg viewBox="0 0 460 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">precessing gyroscope</text>
        <line x1="96" y1="220" x2="96" y2="60" stroke="#8aa0b5" stroke-width="2.4"/>
        <line x1="66" y1="220" x2="126" y2="220" stroke="#8aa0b5" stroke-width="3"/>
        <line x1="96" y1="96" x2="300" y2="96" stroke="#c5d4e4" stroke-width="3"/>
        <circle cx="96" cy="96" r="5" fill="#c5d4e4"/>
        <ellipse cx="306" cy="96" rx="12" ry="42" fill="rgba(126,200,255,0.20)" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="330" y="60" fill="#7ec8ff" font-size="11">flywheel I</text>
        <path d="M306,54 A34,34 0 0 1 330,80" fill="none" stroke="#7ec8ff" stroke-width="2"/>
        <polygon points="322,72 336,84 318,86" fill="#7ec8ff"/>
        <text x="344" y="104" fill="#7ec8ff" font-size="12">&#969; spin</text>
        <line x1="200" y1="96" x2="200" y2="176" stroke="#ff8aa0" stroke-width="2.2"/>
        <polygon points="194,168 200,182 206,168" fill="#ff8aa0"/>
        <text x="176" y="196" fill="#ff8aa0" font-size="11">Mg</text>
        <line x1="96" y1="96" x2="200" y2="96" stroke="#9ad7a8" stroke-width="1.6"/>
        <text x="132" y="88" fill="#9ad7a8" font-size="10">r</text>
        <ellipse cx="200" cy="96" rx="106" ry="22" fill="none" stroke="#e3bd6e" stroke-dasharray="5 4"/>
        <polygon points="296,110 310,102 302,120" fill="#e3bd6e"/>
        <text x="212" y="140" fill="#e3bd6e" font-size="12">&#937; precession</text>
      </svg>`,
      figCaption: "Torque from gravity is horizontal, so it turns L rather than tipping it over.",
      opts: [
        "doubles",
        "is unchanged",
        "increases by $\\sqrt{2}$",
        "is halved"
      ],
      ans: 3,
      sol: "$\\Omega=\\dfrac{Mgr}{I\\omega}\\propto\\dfrac{1}{\\omega}$, so doubling the spin HALVES the precession rate. This is the everyday observation that a fast top precesses slowly and creeps faster as friction slows the spin. Note $\\Omega$ is independent of the tilt angle for a symmetric top in this approximation.",
      tags: ["precession","rigid-body"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-05", n: 5, lane: "classical", sub: "rocket", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure plots the Tsiolkovsky rocket equation, $\\Delta v=v_e\\ln\\!\\left(m_0/m\\right)$, as $\\Delta v/v_e$ against the mass ratio $m_0/m$. To achieve $\\Delta v=2v_e$ the required mass ratio $m_0/m$ is (two decimal places)",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Tsiolkovsky rocket equation</text>
        <line x1="64" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="194" x2="64" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M64,194 67,190 70,187 73,183 76,180 79,177 82,174 84,171 87,168 90,166 93,163 96,161 99,158 102,156 105,154 108,151 111,149 114,147 116,145 119,143 122,141 125,139 128,138 131,136 134,134 137,132 140,131 143,129 146,127 149,126 152,124 154,123 157,121 160,120 163,119 166,117 169,116 172,114 175,113 178,112 181,111 184,109 186,108 189,107 192,106 195,104 198,103 201,102 204,101 207,100 210,99 213,98 216,97 219,96 222,95 224,94 227,93 230,92 233,91 236,90 239,89 242,88 245,87 248,86 251,85 254,84 256,83 259,82 262,81 265,81 268,80 271,79 274,78 277,77 280,76 283,76 286,75 289,74 292,73 294,72 297,72 300,71 303,70 306,69 309,69 312,68 315,67 318,67 321,66 324,65 326,64 329,64 332,63 335,62 338,62 341,61 344,60 347,60 350,59 353,58 356,58 359,57 362,57 364,56 367,55 370,55 373,54 376,54 379,53 382,52 385,52 388,51 391,51 394,50 396,49 399,49 402,48 405,48 408,47 411,47 414,46" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="64" y1="118" x2="436" y2="118" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="30" y="122" fill="#b6c2cf" font-size="10">1</text>
        <line x1="164" y1="194" x2="164" y2="118" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="164" cy="118" r="4" fill="#e3bd6e"/>
        <text x="164" y="210" fill="#e3bd6e" font-size="10">e</text>
        <text x="436" y="70" fill="#ff8aa0" font-size="10" text-anchor="end">logarithmic: diminishing returns</text>
        <text x="404" y="210" fill="#b6c2cf" font-size="10">m&#8320;/m</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="10">&#916;v / v_e</text>
      </svg>`,
      figCaption: "Mass ratio e gives exactly one exhaust velocity of delta-v.",
      opts: [],
      ans: "7.20 to 7.60",
      sol: "$\\dfrac{\\Delta v}{v_e}=\\ln\\!\\left(\\dfrac{m_0}{m}\\right)=2\\Rightarrow\\dfrac{m_0}{m}=e^{2}=7.39$. Because the law is logarithmic, doubling $\\Delta v$ SQUARES the mass ratio rather than doubling it - the reason multi-stage rockets exist. Answering $2e=5.44$ treats the relation as linear.",
      tags: ["rocket-equation","variable-mass"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-06", n: 6, lane: "classical", sub: "elastic-collision", type: "MCQ", marks: 2, diff: "apex",
      stem: "A particle makes a non-head-on ELASTIC collision with a second particle of EQUAL mass initially at rest. The laboratory-frame tracks after the collision are shown. The angle $\\phi$ between the two outgoing velocities is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">equal-mass elastic collision (lab frame)</text>
        <line x1="40" y1="132" x2="196" y2="132" stroke="#7ec8ff" stroke-width="2.6"/>
        <polygon points="188,126 202,132 188,138" fill="#7ec8ff"/>
        <text x="92" y="122" fill="#7ec8ff" font-size="11">m, u</text>
        <circle cx="204" cy="132" r="9" fill="#152028" stroke="#e3bd6e" stroke-width="2"/>
        <text x="196" y="160" fill="#e3bd6e" font-size="10">m at rest</text>
        <line x1="204" y1="132" x2="352" y2="70" stroke="#9ad7a8" stroke-width="2.4"/>
        <polygon points="344,64 358,68 346,80" fill="#9ad7a8"/>
        <text x="360" y="66" fill="#9ad7a8" font-size="11">v&#8321;</text>
        <line x1="204" y1="132" x2="292" y2="212" stroke="#ff8aa0" stroke-width="2.4"/>
        <polygon points="284,208 298,216 282,220" fill="#ff8aa0"/>
        <text x="302" y="216" fill="#ff8aa0" font-size="11">v&#8322;</text>
        <path d="M254,110 A56,56 0 0 0 250,174" fill="none" stroke="#c5d4e4" stroke-width="1.3"/>
        <text x="264" y="146" fill="#c5d4e4" font-size="12">&#966;</text>
        <text x="60" y="212" fill="#c5d4e4" font-size="10">both particles have the same mass</text>
      </svg>`,
      figCaption: "Neither outgoing track lies along the original line of motion.",
      opts: [
        "$45^{\\circ}$",
        "$90^{\\circ}$",
        "$120^{\\circ}$",
        "it depends on the impact parameter"
      ],
      ans: 1,
      sol: "Momentum gives $\\mathbf{u}=\\mathbf{v}_1+\\mathbf{v}_2$ and elastic energy conservation gives $u^2=v_1^2+v_2^2$. Squaring the first, $u^2=v_1^2+v_2^2+2\\mathbf{v}_1\\cdot\\mathbf{v}_2$, so $\\mathbf{v}_1\\cdot\\mathbf{v}_2=0$: the tracks are always at $90^{\\circ}$, independent of the impact parameter. This is the familiar billiard-ball result, and it fails if the masses are unequal or the collision is inelastic.",
      tags: ["elastic-collision","kinematics"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-07", n: 7, lane: "nuclear", sub: "rutherford", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure plots the impact parameter $b$ against scattering angle $\\theta$ for Rutherford scattering, $b=\\dfrac{D}{2}\\cot\\!\\left(\\theta/2\\right)$. An alpha particle that is back-scattered through nearly $180^{\\circ}$ must have had",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Rutherford scattering: b vs &#952;</text>
        <line x1="62" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="196" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M101,51 103,57 105,63 106,69 108,74 110,78 112,83 114,87 115,90 117,94 119,97 121,100 123,103 124,106 126,109 128,111 130,114 131,116 133,118 135,120 137,122 139,124 140,126 142,127 144,129 146,131 147,132 149,133 151,135 153,136 155,137 156,139 158,140 160,141 162,142 163,143 165,144 167,145 169,146 171,147 172,148 174,149 176,150 178,151 179,152 181,152 183,153 185,154 187,155 188,155 190,156 192,157 194,157 196,158 197,159 199,159 201,160 203,161 204,161 206,162 208,162 210,163 212,163 213,164 215,164 217,165 219,165 220,166 222,166 224,167 226,167 228,168 229,168 231,169 233,169 235,169 236,170 238,170 240,171 242,171 244,171 245,172 247,172 249,173 251,173 252,173 254,174 256,174 258,174 260,175 261,175 263,175 265,176 267,176 268,176 270,177 272,177 274,177 276,178 277,178 279,178 281,178 283,179 284,179 286,179 288,180 290,180 292,180 293,180 295,181 297,181 299,181 301,182 302,182 304,182 306,182 308,183 309,183 311,183 313,183 315,184 317,184 318,184 320,184 322,185 324,185 325,185 327,185 329,186 331,186 333,186 334,186 336,186 338,187 340,187 341,187 343,187 345,188 347,188 349,188 350,188 352,188 354,189 356,189 357,189 359,189 361,189 363,190 365,190 366,190 368,190 370,191 372,191 374,191 375,191 377,191 379,192 381,192 382,192 384,192 386,192 388,193 390,193 391,193 393,193 395,193 397,194 398,194 400,194 402,194 404,194 406,195 407,195 409,195 411,195 413,195 414,196 416,196 418,196" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="240" y1="196" x2="240" y2="171" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="240" cy="171" r="4" fill="#e3bd6e"/>
        <text x="240" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">90&#176;</text>
        <text x="418" y="212" fill="#ff8aa0" font-size="10" text-anchor="middle">180&#176;</text>
        <text x="62" y="212" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="124" y="56" fill="#c5d4e4" font-size="10">b &#8594; &#8734; : grazing, undeflected</text>
        <text x="286" y="172" fill="#ff8aa0" font-size="10">b &#8594; 0 : head-on</text>
        <text x="24" y="48" fill="#b6c2cf" font-size="11">b</text>
        <text x="430" y="188" fill="#b6c2cf" font-size="11">&#952;</text>
      </svg>`,
      figCaption: "The curve falls steeply: large angles come only from very small impact parameters.",
      opts: [
        "a very large impact parameter",
        "an impact parameter equal to the nuclear radius",
        "a very small impact parameter, close to a head-on approach",
        "zero kinetic energy at the moment of closest approach"
      ],
      ans: 2,
      sol: "$\\cot(\\theta/2)\\to0$ as $\\theta\\to180^{\\circ}$, so back-scattering requires $b\\to0$: an almost head-on hit. Large $b$ gives a distant, barely deflected pass. Rutherford's observation that a FEW alphas came straight back is exactly what forced the compact-nucleus model. At closest approach the particle still retains angular momentum unless $b$ is strictly zero, and its kinetic energy is not zero in general (D false).",
      tags: ["rutherford","impact-parameter"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-08", n: 8, lane: "nuclear", sub: "compton-edge", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is a scintillation-detector pulse-height spectrum for the $0.662\\,\\mathrm{MeV}$ gamma ray of $^{137}\\mathrm{Cs}$. Feature $X$ is a broad continuum that terminates in a sharp step at $0.478\\,\\mathrm{MeV}$, well below the full-energy peak $P$. Feature $X$ arises from",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Cs-137 gamma spectrum</text>
        <line x1="58" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="196" x2="58" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M58,152 59,152 60,152 61,152 62,152 63,152 63,152 64,152 65,152 66,152 67,152 68,152 69,152 70,152 71,152 72,152 73,152 74,152 74,152 75,152 76,152 77,152 78,152 79,152 80,152 81,152 82,152 83,152 84,152 85,152 85,152 86,152 87,152 88,152 89,152 90,152 91,152 92,152 93,152 94,152 95,152 96,151 96,151 97,151 98,151 99,151 100,151 101,151 102,151 103,151 104,151 105,151 106,151 106,151 107,151 108,151 109,151 110,151 111,151 112,150 113,150 114,150 115,150 116,150 117,150 117,150 118,150 119,149 120,149 121,149 122,148 123,148 124,147 125,146 126,145 127,143 128,141 128,139 129,136 130,133 131,129 132,125 133,121 134,117 135,112 136,107 137,102 138,98 139,94 139,91 140,88 141,87 142,86 143,86 144,87 145,89 146,92 147,95 148,99 149,104 150,108 150,113 151,117 152,121 153,125 154,128 155,131 156,134 157,136 158,138 159,139 160,140 160,141 161,142 162,142 163,143 164,143 165,143 166,143 167,143 168,143 169,142 170,142 171,142 171,142 172,142 173,141 174,141 175,141 176,141 177,141 178,140 179,140 180,140 181,140 182,140 182,139 183,139 184,139 185,139 186,138 187,138 188,138 189,138 190,137 191,137 192,137 193,137 193,136 194,136 195,136 196,136 197,135 198,135 199,135 200,135 201,134 202,134 203,134 203,134 204,133 205,133 206,133 207,132 208,132 209,132 210,131 211,131 212,131 213,131 214,130 214,130 215,130 216,129 217,129 218,129 219,128 220,128 221,128 222,127 223,127 224,127 225,126 225,126 226,126 227,125 228,125 229,125 230,124 231,124 232,124 233,123 234,123 235,122 236,122 236,122 237,121 238,121 239,121 240,120 241,120 242,119 243,119 244,119 245,118 246,118 246,117 247,117 248,117 249,116 250,116 251,115 252,115 253,114 254,114 255,114 256,113 257,113 257,112 258,112 259,111 260,111 261,111 262,110 263,110 264,109 265,109 266,108 267,108 268,108 268,108 269,108 270,109 271,110 272,112 273,116 274,122 275,130 276,140 277,196 278,196 279,196 279,196 280,196 281,196 282,196 283,196 284,196 285,196 286,196 287,196 288,196 289,196 289,196 290,196 291,196 292,196 293,196 294,196 295,196 296,196 297,196 298,196 299,196 300,196 300,196 301,196 302,196 303,196 304,196 305,196 306,196 307,196 308,196 309,196 310,196 311,196 311,196 312,196 313,196 314,196 315,196 316,196 317,196 318,196 319,196 320,196 321,196 322,196 322,196 323,196 324,196 325,196 326,196 327,196 328,196 329,195 330,195 331,195 332,195 332,194 333,194 334,193 335,192 336,191 337,190 338,188 339,186 340,184 341,181 342,178 343,174 343,170 344,165 345,160 346,154 347,148 348,141 349,134 350,126 351,118 352,111 353,103 354,96 354,88 355,82 356,76 357,71 358,67 359,64 360,62 361,62 362,62 363,64 364,67 365,71 365,76 366,82 367,88 368,96 369,103 370,111 371,118 372,126 373,134 374,141 375,148 376,154 376,160 377,165 378,170 379,174 380,178 381,181 382,184 383,186 384,188 385,190 386,191 386,192 387,193 388,194 389,194 390,195 391,195 392,195 393,195 394,196 395,196 396,196 397,196 397,196 398,196 399,196 400,196 401,196 402,196 403,196 404,196 405,196 406,196 407,196 408,196 408,196 409,196 410,196 411,196 412,196 413,196 414,196 415,196 416,196 417,196 418,196 419,196 419,196 420,196 421,196 422,196 423,196 424,196" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <line x1="277" y1="196" x2="277" y2="72" stroke="#ff8aa0" stroke-dasharray="4 3"/>
        <text x="247" y="66" fill="#ff8aa0" font-size="10">0.478</text>
        <text x="231" y="144" fill="#ff8aa0" font-size="12">X</text>
        <line x1="361" y1="196" x2="361" y2="52" stroke="#9ad7a8" stroke-dasharray="4 3"/>
        <text x="347" y="46" fill="#9ad7a8" font-size="10">0.662</text>
        <text x="373" y="92" fill="#9ad7a8" font-size="12">P</text>
        <text x="138" y="144" fill="#e3bd6e" font-size="11">B</text>
        <text x="410" y="212" fill="#b6c2cf" font-size="10">MeV</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="10">counts</text>
      </svg>`,
      figCaption: "The step at 0.478 MeV is the maximum energy the gamma can transfer in one scatter.",
      opts: [
        "Compton scattering in which the photon transfers only part of its energy and then escapes the detector",
        "photoelectric absorption of the full gamma energy",
        "pair production followed by annihilation",
        "beta particles emitted by the source reaching the detector"
      ],
      ans: 0,
      sol: "In Compton scattering the recoil electron takes at most the energy corresponding to a $180^{\\circ}$ photon back-scatter, $T_{\\max}=\\dfrac{2E_\\gamma^2}{m_ec^2+2E_\\gamma}=0.478\\,\\mathrm{MeV}$ for $E_\\gamma=0.662\\,\\mathrm{MeV}$ - the sharp Compton EDGE. Full absorption gives the photopeak $P$ at $0.662$; pair production is impossible below $1.022\\,\\mathrm{MeV}$ (C false). Peak $B$ near $0.184\\,\\mathrm{MeV}$ is the complementary backscatter peak, since $0.662-0.478=0.184$.",
      tags: ["compton-edge","gamma-spectroscopy"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-09", n: 9, lane: "nuclear", sub: "nuclear-radius", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows the empirical nuclear radius law $R=R_0A^{1/3}$ with $R_0=1.2\\,\\mathrm{fm}$, plotted against $A^{1/3}$. The radius of a nucleus with mass number $A=125$, in femtometres (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">nuclear radius R = R&#8320;A^(1/3)</text>
        <line x1="64" y1="194" x2="436" y2="194" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="194" x2="64" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M64,162 68,160 73,159 77,158 82,156 86,155 90,154 95,152 99,151 104,149 108,148 112,147 117,145 121,144 126,142 130,141 134,140 139,138 143,137 148,135 152,134 156,133 161,131 165,130 170,128 174,127 178,126 183,124 187,123 192,121 196,120 200,119 205,117 209,116 214,114 218,113 222,112 227,110 231,109 236,108 240,106 244,105 249,103 253,102 258,101 262,99 266,98 271,96 275,95 280,94 284,92 288,91 293,89 297,88 302,87 306,85 310,84 315,82 319,81 324,80 328,78 332,77 337,76 341,74 346,73 350,71 354,70 359,69 363,67 368,66 372,64 376,63 381,62 385,60 390,59 394,57 398,56 403,55 407,53 412,52 416,50" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="166" cy="130" r="4.5" fill="#e3bd6e"/>
        <text x="166" y="148" fill="#e3bd6e" font-size="9" text-anchor="middle">A=27</text>
        <circle cx="301" cy="87" r="5" fill="#ff8aa0"/>
        <text x="301" y="105" fill="#ff8aa0" font-size="9" text-anchor="middle">A=125</text>
        <circle cx="369" cy="65" r="4.5" fill="#e3bd6e"/>
        <text x="369" y="55" fill="#e3bd6e" font-size="9" text-anchor="middle">A=216</text>
        <text x="126" y="62" fill="#c5d4e4" font-size="10">slope = R&#8320; = 1.2 fm</text>
        <text x="404" y="210" fill="#b6c2cf" font-size="10">A^(1/3)</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="10">R (fm)</text>
      </svg>`,
      figCaption: "Plotted against the cube root of A the law is a straight line through the origin.",
      opts: [],
      ans: "5.9 to 6.1",
      sol: "$A^{1/3}=125^{1/3}=5$, so $R=1.2\\times5=6.0\\,\\mathrm{fm}$. Since $R\\propto A^{1/3}$, nuclear VOLUME is proportional to $A$ and nuclear density is therefore roughly constant across the chart of nuclides.",
      tags: ["nuclear-radius","saturation"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-10", n: 10, lane: "nuclear", sub: "fission-barrier", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the liquid-drop potential energy of a heavy nucleus plotted against deformation, showing a fission barrier with a saddle point and a scission region beyond. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">fission barrier (liquid-drop model)</text>
        <line x1="62" y1="176" x2="436" y2="176" stroke="#5a6a7a" stroke-width="1"/>
        <line x1="62" y1="212" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,163 64,162 66,161 67,160 69,159 71,158 73,157 74,156 76,155 78,153 80,152 82,151 83,149 85,148 87,146 89,145 90,143 92,142 94,140 96,138 98,137 99,135 101,133 103,131 105,129 106,127 108,125 110,123 112,121 114,119 115,117 117,115 119,113 121,111 123,109 124,107 126,105 128,103 130,101 131,99 133,97 135,95 137,93 139,92 140,90 142,88 144,87 146,85 147,84 149,82 151,81 153,80 155,79 156,78 158,77 160,76 162,76 163,75 165,75 167,75 169,75 171,75 172,75 174,75 176,75 178,76 179,76 181,77 183,78 185,79 187,80 188,81 190,83 192,84 194,85 196,87 197,89 199,91 201,93 203,95 204,97 206,99 208,101 210,103 212,106 213,108 215,111 217,113 219,116 220,118 222,121 224,123 226,126 228,129 229,131 231,134 233,137 235,140 236,142 238,145 240,147 242,150 244,153 245,155 247,158 249,160 251,163 252,165 254,168 256,170 258,173 260,175 261,177 263,179 265,181 267,183 268,186 270,188 272,189 274,191 276,193 277,195 279,197 281,198 283,200 284,202 286,203 288,205 290,206 292,207 293,209 295,210 297,211 299,212 301,214 302,215 304,216 306,217 308,218 309,219 311,219 313,220 315,221 317,222 318,222 320,223 322,224 324,224 325,225 327,226 329,226 331,227 333,227 334,228 336,228 338,229 340,229 341,229 343,230 345,230 347,230 349,231 350,231 352,231 354,232 356,232 357,232 359,232 361,232 363,233 365,233 366,233 368,233 370,233 372,234 374,234 375,234 377,234 379,234 381,234 382,234 384,234 386,235 388,235 390,235 391,235 393,235 395,235 397,235 398,235 400,235 402,235 404,235 406,235 407,235 409,235 411,236 413,236 414,236 416,236 418,236" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="172" cy="71" r="5" fill="#ff8aa0"/>
        <text x="172" y="57" fill="#ff8aa0" font-size="10" text-anchor="middle">saddle point</text>
        <text x="374" y="252" fill="#9ad7a8" font-size="10">scission</text>
        <text x="48" y="180" fill="#b6c2cf" font-size="10">0</text>
        <text x="360" y="198" fill="#b6c2cf" font-size="10">deformation</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="11">V</text>
        <text x="58" y="126" fill="#e3bd6e" font-size="9">surface term resists</text>
        <text x="300" y="70" fill="#e3bd6e" font-size="9">Coulomb term drives apart</text>
      </svg>`,
      figCaption: "Height of the hump is the activation energy for fission.",
      opts: [
        "The barrier arises from competition between the SURFACE energy, which opposes deformation, and the COULOMB energy, which favours it",
        "Spontaneous fission proceeds by quantum tunnelling through this barrier",
        "Neutron capture can supply enough excitation energy to carry the nucleus over the barrier",
        "The barrier height grows steadily with $Z^2/A$, making the heaviest nuclei the most stable against fission"
      ],
      ans: [0, 1, 2],
      sol: "Deforming a drop increases its surface area (costly) but reduces Coulomb repulsion (favourable); their competition creates the hump (A). Tunnelling through it is spontaneous fission (B), while neutron capture adds excitation to go over the top - the basis of induced fission (C). The fissility parameter $Z^2/A$ works the OPPOSITE way: as it rises the barrier SHRINKS, so the heaviest nuclei are the least stable against fission (D false).",
      tags: ["liquid-drop","fissility","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-11", n: 11, lane: "nuclear", sub: "q-value", type: "MSQ", marks: 2, diff: "apex",
      stem: "The energy-level diagram compares the total rest mass of the reactants and products of a nuclear reaction $a+X\\to Y+b$, with the released energy $Q$ marked. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">reaction energetics</text>
        <line x1="76" y1="74" x2="212" y2="74" stroke="#7ec8ff" stroke-width="2.8"/>
        <text x="86" y="66" fill="#7ec8ff" font-size="11">a + X  (reactants)</text>
        <line x1="252" y1="152" x2="388" y2="152" stroke="#9ad7a8" stroke-width="2.8"/>
        <text x="262" y="172" fill="#9ad7a8" font-size="11">Y + b  (products)</text>
        <line x1="212" y1="74" x2="252" y2="74" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <line x1="232" y1="74" x2="232" y2="152" stroke="#ff8aa0" stroke-width="2.4"/>
        <polygon points="226,144 232,156 238,144" fill="#ff8aa0"/>
        <text x="240" y="116" fill="#ff8aa0" font-size="12">Q &gt; 0</text>
        <line x1="252" y1="152" x2="212" y2="152" stroke="#5a6a7a" stroke-dasharray="3 2"/>
        <text x="60" y="204" fill="#c5d4e4" font-size="10">products lighter &#8658; mass converted to kinetic energy</text>
        <text x="26" y="82" fill="#b6c2cf" font-size="10">Mc&#178;</text>
      </svg>`,
      figCaption: "The products lie LOWER: total rest mass has decreased.",
      opts: [
        "$Q=\\left(m_a+m_X-m_Y-m_b\\right)c^2$ and the reaction is exothermic",
        "The kinetic energy of the products exceeds that of the reactants by $Q$",
        "Such a reaction can proceed even when the incident particle has negligible kinetic energy",
        "Since $Q>0$, the total number of nucleons decreases in the reaction"
      ],
      ans: [0, 1, 2],
      sol: "$Q$ is the rest-mass deficit converted to kinetic energy, positive here so the reaction is exothermic (A) and the products carry off $Q$ more kinetic energy than went in (B). With $Q>0$ there is no threshold from energetics, so even slow particles can react - thermal-neutron capture is the standard example (C). Nucleon number is conserved throughout; what changes is BINDING energy, not the count of nucleons (D false).",
      tags: ["q-value","mass-energy","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-12", n: 12, lane: "nuclear", sub: "attenuation", type: "MCQ", marks: 2, diff: "apex",
      stem: "A collimated gamma beam is attenuated by an absorber according to $I=I_0e^{-\\mu x}$, as plotted. The thickness marked on the figure at which the intensity falls to HALF its initial value is the half-value layer $x_{1/2}$. It is given by",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">exponential attenuation</text>
        <line x1="62" y1="192" x2="436" y2="192" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="192" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="M62,44 65,47 67,50 70,52 72,55 75,58 77,60 80,63 82,66 85,68 87,70 90,73 93,75 95,77 98,80 100,82 103,84 105,86 108,88 110,90 113,92 115,94 118,96 120,98 123,100 126,101 128,103 131,105 133,107 136,108 138,110 141,111 143,113 146,115 148,116 151,118 154,119 156,120 159,122 161,123 164,125 166,126 169,127 171,128 174,130 176,131 179,132 182,133 184,134 187,135 189,137 192,138 194,139 197,140 199,141 202,142 204,143 207,144 209,145 212,146 215,146 217,147 220,148 222,149 225,150 227,151 230,152 232,152 235,153 237,154 240,155 243,155 245,156 248,157 250,157 253,158 255,159 258,159 260,160 263,161 265,161 268,162 271,162 273,163 276,164 278,164 281,165 283,165 286,166 288,166 291,167 293,167 296,168 298,168 301,169 304,169 306,170 309,170 311,170 314,171 316,171 319,172 321,172 324,172 326,173 329,173 332,174 334,174 337,174 339,175 342,175 344,175 347,176 349,176 352,176 354,177 357,177 360,177 362,177 365,178 367,178 370,178 372,179 375,179 377,179 380,179 382,180 385,180 387,180 390,180 393,180 395,181 398,181 400,181 403,181 405,182 408,182 410,182 413,182 415,182 418,183" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="62" y1="44" x2="436" y2="44" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="28" y="48" fill="#b6c2cf" font-size="10">I&#8320;</text>
        <line x1="62" y1="118" x2="152" y2="118" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="152" y1="118" x2="152" y2="192" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="152" cy="118" r="4.5" fill="#e3bd6e"/>
        <text x="20" y="122" fill="#e3bd6e" font-size="10">I&#8320;/2</text>
        <text x="152" y="208" fill="#e3bd6e" font-size="10" text-anchor="middle">x&#189;</text>
        <text x="404" y="208" fill="#b6c2cf" font-size="11">x</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">I</text>
        <text x="286" y="80" fill="#c5d4e4" font-size="9">never reaches zero</text>
      </svg>`,
      figCaption: "Each additional half-value layer removes half of what remains.",
      opts: [
        "$x_{1/2}=\\dfrac{1}{\\mu}$",
        "$x_{1/2}=\\dfrac{\\mu}{2}$",
        "$x_{1/2}=\\dfrac{2}{\\mu}$",
        "$x_{1/2}=\\dfrac{\\ln 2}{\\mu}$"
      ],
      ans: 3,
      sol: "Set $I/I_0=\\tfrac12=e^{-\\mu x_{1/2}}$, take logarithms: $x_{1/2}=\\dfrac{\\ln2}{\\mu}=\\dfrac{0.693}{\\mu}$. The trap $1/\\mu$ is the MEAN FREE PATH, the thickness at which the intensity falls to $1/e\\approx0.37$, not to one half. Note the exponential never reaches zero, so there is no thickness that stops the beam completely.",
      tags: ["attenuation","half-value-layer"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
