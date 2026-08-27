window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-4"] = {
  "id": "pf-apex-fig-4",
  "label": "APEX FIGURES IV — GATE sting (AC · polarizers · 2D well · B-fields · 12 Q)",
  "series": "APEX-FIG",
  "stage": "F4",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level FIGURE set 4.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 12,
  "partCounts": {
    "FIG": 12
  },
  "typeTally": {
    "MCQ": 7,
    "MSQ": 3,
    "NAT": 2
  },
  "questions": [
    {
      "id": "AF4-01",
      "n": 1,
      "lane": "electronics",
      "sub": "phasor",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The phasor diagram is for a series $RL$ circuit on a sinusoidal source. The voltage $V_L$ leads $I$ by",
      "figSvg": "<svg viewBox=\"0 0 400 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"60\" y1=\"200\" x2=\"360\" y2=\"200\" stroke=\"#8aa0b5\"/>\n        <line x1=\"60\" y1=\"200\" x2=\"60\" y2=\"30\" stroke=\"#8aa0b5\"/>\n        <line x1=\"60\" y1=\"200\" x2=\"240\" y2=\"200\" stroke=\"#7ec8ff\" stroke-width=\"3\"/>\n        <polygon points=\"232,194 248,200 232,206\" fill=\"#7ec8ff\"/>\n        <text x=\"130\" y=\"192\" fill=\"#7ec8ff\" font-size=\"12\">I and V_R</text>\n        <line x1=\"240\" y1=\"200\" x2=\"240\" y2=\"70\" stroke=\"#e3bd6e\" stroke-width=\"3\"/>\n        <polygon points=\"234,82 240,66 246,82\" fill=\"#e3bd6e\"/>\n        <text x=\"248\" y=\"120\" fill=\"#e3bd6e\" font-size=\"12\">V_L</text>\n        <line x1=\"60\" y1=\"200\" x2=\"240\" y2=\"70\" stroke=\"#ff8aa0\" stroke-width=\"2\"/>\n        <polygon points=\"228,82 244,68 232,88\" fill=\"#ff8aa0\"/>\n        <text x=\"160\" y=\"120\" fill=\"#ff8aa0\" font-size=\"12\">V_s</text>\n        <path d=\"M120,200 A40,40 0 0 0 108,168\" fill=\"none\" stroke=\"#c5d4e4\"/>\n        <text x=\"128\" y=\"176\" fill=\"#c5d4e4\" font-size=\"12\">φ</text>\n      </svg>",
      "figCaption": "Current in phase with V_R; V_L is 90° ahead of I.",
      "opts": [
        "$0^{\\circ}$",
        "$45^{\\circ}$",
        "$90^{\\circ}$",
        "$180^{\\circ}$"
      ],
      "ans": 2,
      "sol": "Inductor: $v_L=L\\,di/dt$, so $V_L$ leads $I$ by $90^{\\circ}$. $\\varphi=\\arctan(\\omega L/R)$ is the source-to-current angle, not $V_L$ vs $I$.",
      "tags": [
        "phasor",
        "rl"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-02",
      "n": 2,
      "lane": "electronics",
      "sub": "rc-phase",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "From the phasor triangle, $V_R=3.0\\,\\mathrm{V}$ and $V_C=4.0\\,\\mathrm{V}$. The source amplitude $|V_s|$ in volts (one decimal) is",
      "figSvg": "<svg viewBox=\"0 0 380 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"380\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"50\" y1=\"40\" x2=\"50\" y2=\"190\" stroke=\"#8aa0b5\"/>\n        <line x1=\"50\" y1=\"190\" x2=\"330\" y2=\"190\" stroke=\"#8aa0b5\"/>\n        <line x1=\"50\" y1=\"190\" x2=\"230\" y2=\"190\" stroke=\"#7ec8ff\" stroke-width=\"3\"/>\n        <text x=\"120\" y=\"212\" fill=\"#7ec8ff\" font-size=\"12\">V_R = 3 V</text>\n        <line x1=\"230\" y1=\"190\" x2=\"230\" y2=\"70\" stroke=\"#e3bd6e\" stroke-width=\"3\"/>\n        <text x=\"238\" y=\"130\" fill=\"#e3bd6e\" font-size=\"12\">V_C = 4 V</text>\n        <line x1=\"50\" y1=\"190\" x2=\"230\" y2=\"70\" stroke=\"#ff8aa0\" stroke-width=\"2.2\"/>\n        <text x=\"100\" y=\"120\" fill=\"#ff8aa0\" font-size=\"12\">V_s</text>\n      </svg>",
      "figCaption": "Series RC: V_R and V_C are perpendicular.",
      "opts": [],
      "ans": "4.9 to 5.1",
      "sol": "$|V_s|=\\sqrt{V_R^2+V_C^2}=\\sqrt{9+16}=5.0\\,\\mathrm{V}$.",
      "tags": [
        "rc-phasor"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF4-03",
      "n": 3,
      "lane": "optics",
      "sub": "malus",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Unpolarised intensity $I_0$ hits two linear polarizers. The second is rotated by $60^{\\circ}$ relative to the first. The transmitted intensity is",
      "figSvg": "<svg viewBox=\"0 0 460 220\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"220\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"30\" y1=\"110\" x2=\"140\" y2=\"110\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"40\" y=\"100\" fill=\"#7ec8ff\" font-size=\"11\">I₀ unpol.</text>\n        <rect x=\"140\" y=\"50\" width=\"16\" height=\"120\" fill=\"#1a2836\" stroke=\"#e3bd6e\"/>\n        <line x1=\"148\" y1=\"60\" x2=\"148\" y2=\"160\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        <text x=\"122\" y=\"44\" fill=\"#e3bd6e\" font-size=\"10\">P1</text>\n        <rect x=\"280\" y=\"50\" width=\"16\" height=\"120\" fill=\"#1a2836\" stroke=\"#9ad7a8\" transform=\"rotate(60 288 110)\"/>\n        <text x=\"300\" y=\"44\" fill=\"#9ad7a8\" font-size=\"10\">P2 at 60°</text>\n        <line x1=\"296\" y1=\"110\" x2=\"430\" y2=\"110\" stroke=\"#ff8aa0\" stroke-width=\"2\"/>\n        <text x=\"340\" y=\"100\" fill=\"#ff8aa0\" font-size=\"11\">I</text>\n      </svg>",
      "figCaption": "Malus after the first polarizer has already cut I₀ to I₀/2.",
      "opts": [
        "$I_0/8$",
        "$I_0/4$",
        "$I_0/2$",
        "$3I_0/8$"
      ],
      "ans": 0,
      "sol": "After P1: $I_0/2$, linearly polarised. P2: $\\times\\cos^2 60^{\\circ}=1/4$, so $I=I_0/8$. $I_0/4$ forgets the first $1/2$; $3I_0/8$ used $\\cos^2 30^{\\circ}$.",
      "tags": [
        "malus"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-04",
      "n": 4,
      "lane": "optics",
      "sub": "waveplate",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Linearly polarised light, E along $x$, hits a quarter-wave plate whose fast axis is at $45^{\\circ}$ to $x$ (figure). Which statement(s) is/are CORRECT about the light just after the plate?",
      "figSvg": "<svg viewBox=\"0 0 420 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"420\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"40\" y1=\"120\" x2=\"200\" y2=\"120\" stroke=\"#7ec8ff\" stroke-width=\"2.2\"/>\n        <polygon points=\"70,112 70,128 55,120\" fill=\"#7ec8ff\"/>\n        <text x=\"80\" y=\"108\" fill=\"#7ec8ff\" font-size=\"11\">E ∥ x</text>\n        <rect x=\"200\" y=\"50\" width=\"28\" height=\"140\" fill=\"#152028\" stroke=\"#e3bd6e\" stroke-width=\"1.8\"/>\n        <line x1=\"214\" y1=\"70\" x2=\"214\" y2=\"170\" stroke=\"#e3bd6e\" transform=\"rotate(-45 214 120)\"/>\n        <text x=\"196\" y=\"40\" fill=\"#e3bd6e\" font-size=\"11\">λ/4</text>\n        <ellipse cx=\"330\" cy=\"120\" rx=\"28\" ry=\"28\" fill=\"none\" stroke=\"#ff8aa0\" stroke-width=\"2\"/>\n        <polygon points=\"330,92 336,104 324,104\" fill=\"#ff8aa0\"/>\n        <text x=\"300\" y=\"84\" fill=\"#ff8aa0\" font-size=\"11\">circular</text>\n      </svg>",
      "figCaption": "Equal projections on fast/slow; π/2 relative phase → circular.",
      "opts": [
        "The outgoing field is circularly polarised",
        "A second identical QWP, aligned the same way, restores linear polarisation along $y$",
        "If the QWP is replaced by a half-wave plate at $45^{\\circ}$, the output is linear along $y$",
        "Intensity is reduced by $\\cos^2 45^{\\circ}$ (Malus) in the QWP itself"
      ],
      "ans": [
        0,
        2
      ],
      "sol": "QWP at 45° converts linear to circular (A). A HWP at 45° rotates linear by 90° → $y$ (C). Two QWPs = HWP, so linear along $y$ not automatically “same way restores $x$” (B overstated/wrong axis). A wave plate is not a polarizer; Malus does not apply (D false).",
      "tags": [
        "qwp"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF4-05",
      "n": 5,
      "lane": "quantum",
      "sub": "2d-box",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A particle is in a 2D infinite square well $0\\le x,y\\le L$. The figure labels states by $(n_x,n_y)$. The degeneracy of the level with energy $5E_1$ ($E_1=\\pi^2\\hbar^2/(2mL^2)$) is",
      "figSvg": "<svg viewBox=\"0 0 400 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <rect x=\"70\" y=\"40\" width=\"260\" height=\"180\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"60\" y=\"36\" fill=\"#b6c2cf\" font-size=\"11\">(1,2)</text>\n        <text x=\"300\" y=\"36\" fill=\"#b6c2cf\" font-size=\"11\">(2,1)</text>\n        <text x=\"180\" y=\"28\" fill=\"#e6edf3\" font-size=\"12\">n_x²+n_y²=5</text>\n        <path d=\"M70,130 C120,70 180,70 200,130 C220,190 280,190 330,130\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.5\" opacity=\"0.8\"/>\n        <path d=\"M70,130 C120,190 180,190 200,130 C220,70 280,70 330,130\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"1.5\" opacity=\"0.8\"/>\n        <text x=\"90\" y=\"80\" fill=\"#e3bd6e\" font-size=\"10\">ψ₁₂</text>\n        <text x=\"90\" y=\"180\" fill=\"#7ec8ff\" font-size=\"10\">ψ₂₁</text>\n      </svg>",
      "figCaption": "(2,1) and (1,2) only. (0,√5) is not a quantum number.",
      "opts": [
        "$1$",
        "$2$",
        "$3$",
        "$4$"
      ],
      "ans": 1,
      "sol": "$E/E_1=n_x^2+n_y^2=5\\Rightarrow (1,2)$ and $(2,1)$ only. Degeneracy 2. (No (0,√5); (1,1) is 2$E_1$.)",
      "tags": [
        "2d-box"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-06",
      "n": 6,
      "lane": "em",
      "sub": "b-wire",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Two long parallel wires carry equal currents $I$ in opposite directions (figure, × into page, · out). The magnetic field at the midpoint $P$ has magnitude",
      "figSvg": "<svg viewBox=\"0 0 400 220\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"220\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <circle cx=\"120\" cy=\"110\" r=\"16\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"114\" y=\"116\" fill=\"#7ec8ff\" font-size=\"16\">×</text>\n        <text x=\"100\" y=\"80\" fill=\"#7ec8ff\" font-size=\"11\">I in</text>\n        <circle cx=\"280\" cy=\"110\" r=\"16\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        <text x=\"274\" y=\"116\" fill=\"#e3bd6e\" font-size=\"16\">·</text>\n        <text x=\"258\" y=\"80\" fill=\"#e3bd6e\" font-size=\"11\">I out</text>\n        <circle cx=\"200\" cy=\"110\" r=\"5\" fill=\"#ff8aa0\"/>\n        <text x=\"192\" y=\"98\" fill=\"#ff8aa0\" font-size=\"12\">P</text>\n        <line x1=\"136\" y1=\"200\" x2=\"264\" y2=\"200\" stroke=\"#9ad7a8\"/>\n        <text x=\"180\" y=\"216\" fill=\"#9ad7a8\" font-size=\"11\">2a</text>\n      </svg>",
      "figCaption": "Separation 2a; P is the midpoint. Fields from both wires point the same way at P.",
      "opts": [
        "$0$",
        "$\\mu_0 I/(2\\pi a)$",
        "$\\mu_0 I/(4\\pi a)$",
        "$\\mu_0 I/(\\pi a)$"
      ],
      "ans": 3,
      "sol": "Each wire: $B=\\mu_0 I/(2\\pi a)$ at distance $a$. Opposite currents: at the midpoint the two $B$ vectors are parallel (both, say, up). Total $\\mu_0 I/(\\pi a)$. Same-direction currents would cancel.",
      "tags": [
        "biot-savart"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-07",
      "n": 7,
      "lane": "em",
      "sub": "loop",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A circular loop in the $xy$-plane carries current $I$ as marked. $\\mathbf{B}$ at the centre $O$ is along $+z$. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 400 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <ellipse cx=\"200\" cy=\"120\" rx=\"110\" ry=\"70\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.2\"/>\n        <polygon points=\"300,90 312,84 304,100\" fill=\"#7ec8ff\"/>\n        <text x=\"316\" y=\"88\" fill=\"#7ec8ff\" font-size=\"12\">I</text>\n        <circle cx=\"200\" cy=\"120\" r=\"5\" fill=\"#e3bd6e\"/>\n        <text x=\"208\" y=\"116\" fill=\"#e3bd6e\" font-size=\"12\">O</text>\n        <text x=\"188\" y=\"108\" fill=\"#ff8aa0\" font-size=\"18\">⊙</text>\n        <text x=\"210\" y=\"100\" fill=\"#ff8aa0\" font-size=\"11\">B</text>\n        <text x=\"200\" y=\"24\" fill=\"#e6edf3\" font-size=\"12\" text-anchor=\"middle\">loop in xy-plane</text>\n      </svg>",
      "figCaption": "Right-hand rule: fingers along I, thumb = B.",
      "opts": [
        "The current, as drawn, is anticlockwise when viewed from $+z$",
        "$B_{\\mathrm{centre}}=\\mu_0 I/(2R)$",
        "If the loop is the boundary of a disk, the flux of this $B$ through the disk is $\\mu_0 I$",
        "Reversing $I$ reverses $\\mathbf{B}$ at $O$"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "RH rule + ⊙ $B$ ⇒ anticlockwise from $+z$ (A). Centre field $\\mu_0 I/(2R)$ (B). Flux through the disk is not $\\mu_0 I$ (that is $B\\cdot$area of an Amperian fiction); $B$ is nonuniform, $\\Phi\\neq \\mu_0 I$ (C false). (D) true.",
      "tags": [
        "loop"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF4-08",
      "n": 8,
      "lane": "em",
      "sub": "faraday",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A conducting bar slides on rails in uniform $B$ into the page at speed $v$ (figure). The induced emf polarity is such that the current in the resistor $R$ is",
      "figSvg": "<svg viewBox=\"0 0 440 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"440\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"60\" y1=\"70\" x2=\"380\" y2=\"70\" stroke=\"#8aa0b5\" stroke-width=\"3\"/>\n        <line x1=\"60\" y1=\"170\" x2=\"380\" y2=\"170\" stroke=\"#8aa0b5\" stroke-width=\"3\"/>\n        <line x1=\"60\" y1=\"70\" x2=\"60\" y2=\"170\" stroke=\"#e3bd6e\" stroke-width=\"3\"/>\n        <rect x=\"48\" y=\"108\" width=\"24\" height=\"24\" fill=\"#0b1118\" stroke=\"#e3bd6e\"/>\n        <text x=\"52\" y=\"124\" fill=\"#e3bd6e\" font-size=\"11\">R</text>\n        <line x1=\"260\" y1=\"70\" x2=\"260\" y2=\"170\" stroke=\"#7ec8ff\" stroke-width=\"4\"/>\n        <polygon points=\"300,110 322,120 300,130\" fill=\"#ff8aa0\"/>\n        <text x=\"328\" y=\"124\" fill=\"#ff8aa0\" font-size=\"12\">v</text>\n        <text x=\"200\" y=\"40\" fill=\"#c5d4e4\" font-size=\"14\">× × ×  B in</text>\n        <text x=\"200\" y=\"210\" fill=\"#c5d4e4\" font-size=\"12\">area of loop increasing</text>\n      </svg>",
      "figCaption": "Flux of B_in increases as the loop grows. Lenz: induced current fights the increase.",
      "opts": [
        "up through $R$ (bottom rail → top through $R$)",
        "down through $R$ (top rail → bottom through $R$)",
        "zero because $B$ is constant in time",
        "alternating at frequency $v/\\ell$"
      ],
      "ans": 0,
      "sol": "Flux into the page increases. Induced current produces $B$ out of the page: anticlockwise, so through $R$ from bottom to top. $B$ static is irrelevant; area is changing (C false).",
      "tags": [
        "lenz"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-09",
      "n": 9,
      "lane": "quantum",
      "sub": "delta",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Bound state of the attractive 1D delta well $V=-\\alpha\\delta(x)$: $\\psi$ is shown. The discontinuity in $\\psi'$ at $x=0$ equals",
      "figSvg": "<svg viewBox=\"0 0 440 220\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"440\" height=\"220\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"30\" y1=\"180\" x2=\"410\" y2=\"180\" stroke=\"#5a6a7a\"/>\n        <line x1=\"220\" y1=\"30\" x2=\"220\" y2=\"200\" stroke=\"#e3bd6e\" stroke-dasharray=\"4 3\"/>\n        <path d=\"M40,170 C100,160 180,50 220,50 C260,50 340,160 400,170\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.3\"/>\n        <text x=\"226\" y=\"44\" fill=\"#e3bd6e\" font-size=\"11\">x=0</text>\n        <text x=\"170\" y=\"40\" fill=\"#7ec8ff\" font-size=\"11\">ψ ∝ e^{−κ|x|}</text>\n      </svg>",
      "figCaption": "Cusp: ψ even, ψ′ jumps. Integrate Schrödinger across 0.",
      "opts": [
        "$0$ (ψ′ is continuous)",
        "$-(m\\alpha/\\hbar^2)\\psi(0)$",
        "$(2m\\alpha/\\hbar^2)\\psi(0)$",
        "$-(2m\\alpha/\\hbar^2)\\psi(0)$"
      ],
      "ans": 3,
      "sol": "Integrate $-(\\hbar^2/2m)\\psi''-\\alpha\\delta\\psi=E\\psi$ across $0$: $\\psi'(0^+)-\\psi'(0^-)=-(2m\\alpha/\\hbar^2)\\psi(0)$. The cusp is downward for a bound (even, peaked) state.",
      "tags": [
        "delta-well"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF4-10",
      "n": 10,
      "lane": "electronics",
      "sub": "thevenin",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "Thevenin resistance $R_{Th}$ seen from terminals $a,b$ (independent sources killed) is, in kΩ (one decimal),",
      "figSvg": "<svg viewBox=\"0 0 420 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"420\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"40\" y1=\"60\" x2=\"200\" y2=\"60\" stroke=\"#c5d4e4\"/>\n        <rect x=\"80\" y=\"48\" width=\"50\" height=\"24\" fill=\"#0b1118\" stroke=\"#7ec8ff\"/>\n        <text x=\"90\" y=\"65\" fill=\"#7ec8ff\" font-size=\"11\">6 kΩ</text>\n        <line x1=\"200\" y1=\"60\" x2=\"200\" y2=\"180\" stroke=\"#c5d4e4\"/>\n        <rect x=\"188\" y=\"100\" width=\"24\" height=\"50\" fill=\"#0b1118\" stroke=\"#7ec8ff\"/>\n        <text x=\"216\" y=\"128\" fill=\"#7ec8ff\" font-size=\"11\">3 kΩ</text>\n        <line x1=\"40\" y1=\"180\" x2=\"200\" y2=\"180\" stroke=\"#c5d4e4\"/>\n        <circle cx=\"40\" cy=\"60\" r=\"10\" fill=\"none\" stroke=\"#e3bd6e\"/>\n        <text x=\"28\" y=\"50\" fill=\"#e3bd6e\" font-size=\"9\">V</text>\n        <line x1=\"200\" y1=\"60\" x2=\"340\" y2=\"60\" stroke=\"#c5d4e4\"/>\n        <line x1=\"200\" y1=\"180\" x2=\"340\" y2=\"180\" stroke=\"#c5d4e4\"/>\n        <circle cx=\"340\" cy=\"60\" r=\"4\" fill=\"#ff8aa0\"/><text x=\"350\" y=\"64\" fill=\"#ff8aa0\" font-size=\"12\">a</text>\n        <circle cx=\"340\" cy=\"180\" r=\"4\" fill=\"#ff8aa0\"/><text x=\"350\" y=\"184\" fill=\"#ff8aa0\" font-size=\"12\">b</text>\n        <text x=\"80\" y=\"210\" fill=\"#b6c2cf\" font-size=\"10\">independent V-source → short for R_Th</text>\n      </svg>",
      "figCaption": "Kill V: left 6 kΩ is shorted at the source, leaving 3 kΩ across a–b.",
      "opts": [],
      "ans": "2.9 to 3.1",
      "sol": "Independent voltage source → short. The 6 kΩ is then paralleled with a short, so it drops out. $R_{Th}=3\\,\\mathrm{k}\\Omega$.",
      "tags": [
        "thevenin"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF4-11",
      "n": 11,
      "lane": "em",
      "sub": "solenoid",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A long solenoid (n turns per metre, current I) and an Amperian rectangle are shown. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 460 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <ellipse cx=\"80\" cy=\"115\" rx=\"22\" ry=\"70\" fill=\"none\" stroke=\"#8aa0b5\"/>\n        <ellipse cx=\"360\" cy=\"115\" rx=\"22\" ry=\"70\" fill=\"none\" stroke=\"#8aa0b5\"/>\n        <line x1=\"80\" y1=\"45\" x2=\"360\" y2=\"45\" stroke=\"#8aa0b5\"/>\n        <line x1=\"80\" y1=\"185\" x2=\"360\" y2=\"185\" stroke=\"#8aa0b5\"/>\n        <text x=\"190\" y=\"36\" fill=\"#c5d4e4\" font-size=\"11\">solenoid</text>\n        <rect x=\"160\" y=\"80\" width=\"140\" height=\"70\" fill=\"none\" stroke=\"#e3bd6e\" stroke-dasharray=\"5 3\"/>\n        <text x=\"190\" y=\"76\" fill=\"#e3bd6e\" font-size=\"10\">Amperian loop</text>\n        <line x1=\"170\" y1=\"115\" x2=\"290\" y2=\"115\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"210\" y=\"108\" fill=\"#7ec8ff\" font-size=\"11\">B=μ₀ n I</text>\n      </svg>",
      "figCaption": "Ideal long solenoid: B uniform inside, ≈0 outside, along the axis.",
      "opts": [
        "Inside, $B=\\mu_0 n I$ (SI, infinite-length idealisation)",
        "Just outside, $B\\approx 0$ compared with the interior",
        "Ampère’s law on the dashed loop gives $\\oint B\\cdot dl = \\mu_0 n I \\times$ (length inside)",
        "Just outside, $B=\\mu_0 I/(2\\pi r)$ as for a long straight wire"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "Interior $B=\\mu_0 n I$, exterior $\\approx 0$ (not the wire formula). Ampère rectangle encloses $n\\ell I$. D is false.",
      "tags": [
        "solenoid"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF4-12",
      "n": 12,
      "lane": "optics",
      "sub": "michelson",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "In a Michelson interferometer, one mirror is moved by $\\Delta L$. The fringe pattern shifts by $N$ fringes. Then $\\Delta L$ is",
      "figSvg": "<svg viewBox=\"0 0 460 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"40\" y1=\"120\" x2=\"200\" y2=\"120\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"50\" y=\"110\" fill=\"#7ec8ff\" font-size=\"10\">source</text>\n        <rect x=\"198\" y=\"100\" width=\"28\" height=\"40\" fill=\"#152028\" stroke=\"#e3bd6e\"/>\n        <text x=\"200\" y=\"94\" fill=\"#e3bd6e\" font-size=\"9\">BS</text>\n        <line x1=\"212\" y1=\"100\" x2=\"212\" y2=\"50\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <rect x=\"198\" y=\"32\" width=\"28\" height=\"18\" fill=\"none\" stroke=\"#9ad7a8\"/>\n        <text x=\"232\" y=\"46\" fill=\"#9ad7a8\" font-size=\"10\">M1</text>\n        <line x1=\"226\" y1=\"120\" x2=\"340\" y2=\"120\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <rect x=\"340\" y=\"108\" width=\"18\" height=\"28\" fill=\"none\" stroke=\"#ff8aa0\"/>\n        <text x=\"362\" y=\"128\" fill=\"#ff8aa0\" font-size=\"10\">M2 ΔL</text>\n        <line x1=\"212\" y1=\"140\" x2=\"212\" y2=\"200\" stroke=\"#c5d4e4\" stroke-width=\"2\"/>\n        <text x=\"220\" y=\"214\" fill=\"#c5d4e4\" font-size=\"10\">detector</text>\n      </svg>",
      "figCaption": "Path in one arm changes by 2ΔL (out and back).",
      "opts": [
        "$N\\lambda$",
        "$2N\\lambda$",
        "$N\\lambda/2$",
        "$N\\lambda/4$"
      ],
      "ans": 2,
      "sol": "Round trip: optical path $2\\Delta L=N\\lambda\\Rightarrow \\Delta L=N\\lambda/2$.",
      "tags": [
        "michelson"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
