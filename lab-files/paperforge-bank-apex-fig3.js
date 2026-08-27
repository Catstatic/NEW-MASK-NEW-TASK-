window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-3"] = {
  "id": "pf-apex-fig-3",
  "label": "APEX FIGURES III — GATE sting (circuits · wells · crystals · 12 Q)",
  "series": "APEX-FIG",
  "stage": "F3",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level FIGURE set 3.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 12,
  "partCounts": {
    "FIG": 12
  },
  "typeTally": {
    "MCQ": 8,
    "MSQ": 2,
    "NAT": 2
  },
  "questions": [
    {
      "id": "AF3-01",
      "n": 1,
      "lane": "electronics",
      "sub": "wheatstone",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "In the Wheatstone bridge shown, the galvanometer current is zero. The unmarked resistor $R_x$ is",
      "figSvg": "<svg viewBox=\"0 0 420 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"420\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <circle cx=\"210\" cy=\"36\" r=\"12\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.6\"/>\n        <text x=\"202\" y=\"40\" fill=\"#e3bd6e\" font-size=\"10\">E</text>\n        <line x1=\"210\" y1=\"48\" x2=\"210\" y2=\"72\" stroke=\"#c5d4e4\"/>\n        <line x1=\"80\" y1=\"72\" x2=\"340\" y2=\"72\" stroke=\"#c5d4e4\"/>\n        <line x1=\"80\" y1=\"72\" x2=\"80\" y2=\"208\" stroke=\"#c5d4e4\"/>\n        <line x1=\"340\" y1=\"72\" x2=\"340\" y2=\"208\" stroke=\"#c5d4e4\"/>\n        <line x1=\"80\" y1=\"208\" x2=\"340\" y2=\"208\" stroke=\"#c5d4e4\"/>\n        <line x1=\"80\" y1=\"140\" x2=\"340\" y2=\"140\" stroke=\"#7ec8ff\" stroke-width=\"1.5\"/>\n        <rect x=\"186\" y=\"128\" width=\"48\" height=\"24\" fill=\"#0b1118\" stroke=\"#7ec8ff\"/>\n        <text x=\"194\" y=\"145\" fill=\"#7ec8ff\" font-size=\"11\">G=0</text>\n        <text x=\"90\" y=\"112\" fill=\"#e3bd6e\" font-size=\"12\">2 kΩ</text>\n        <text x=\"292\" y=\"112\" fill=\"#e3bd6e\" font-size=\"12\">6 kΩ</text>\n        <text x=\"90\" y=\"186\" fill=\"#e3bd6e\" font-size=\"12\">3 kΩ</text>\n        <text x=\"292\" y=\"186\" fill=\"#ff8aa0\" font-size=\"12\">R_x</text>\n      </svg>",
      "figCaption": "Top-left 2 kΩ, top-right 6 kΩ, bottom-left 3 kΩ, bottom-right R_x.",
      "opts": [
        "$1\\,\\mathrm{k}\\Omega$",
        "$3\\,\\mathrm{k}\\Omega$",
        "$18\\,\\mathrm{k}\\Omega$",
        "$9\\,\\mathrm{k}\\Omega$"
      ],
      "ans": 3,
      "sol": "Balance: $2/6=3/R_x\\Rightarrow R_x=9\\,\\mathrm{k}\\Omega$. Inverting the arms gives the trap $1\\,\\mathrm{k}\\Omega$.",
      "tags": [
        "wheatstone"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-02",
      "n": 2,
      "lane": "electronics",
      "sub": "rc-filter",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The RC network and its Bode sketch of $|V_{out}/V_{in}|$ are shown. The filter is a",
      "figSvg": "<svg viewBox=\"0 0 470 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"470\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"24\" y1=\"80\" x2=\"70\" y2=\"80\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <rect x=\"70\" y=\"68\" width=\"48\" height=\"24\" fill=\"none\" stroke=\"#e3bd6e\"/>\n        <text x=\"86\" y=\"85\" fill=\"#e3bd6e\" font-size=\"12\">R</text>\n        <line x1=\"118\" y1=\"80\" x2=\"168\" y2=\"80\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <line x1=\"168\" y1=\"80\" x2=\"168\" y2=\"118\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <line x1=\"156\" y1=\"118\" x2=\"180\" y2=\"118\" stroke=\"#c5d4e4\" stroke-width=\"2\"/>\n        <line x1=\"156\" y1=\"130\" x2=\"180\" y2=\"130\" stroke=\"#c5d4e4\" stroke-width=\"2\"/>\n        <text x=\"186\" y=\"128\" fill=\"#e3bd6e\" font-size=\"12\">C</text>\n        <line x1=\"168\" y1=\"130\" x2=\"168\" y2=\"168\" stroke=\"#7ec8ff\"/>\n        <line x1=\"24\" y1=\"168\" x2=\"168\" y2=\"168\" stroke=\"#7ec8ff\"/>\n        <text x=\"26\" y=\"72\" fill=\"#b6c2cf\" font-size=\"10\">v_in</text>\n        <text x=\"128\" y=\"72\" fill=\"#b6c2cf\" font-size=\"10\">v_out</text>\n        <line x1=\"250\" y1=\"210\" x2=\"450\" y2=\"210\" stroke=\"#8aa0b5\"/>\n        <line x1=\"250\" y1=\"210\" x2=\"250\" y2=\"36\" stroke=\"#8aa0b5\"/>\n        <path d=\"M250,58 L338,58 L448,188\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.2\"/>\n        <text x=\"330\" y=\"32\" fill=\"#e6edf3\" font-size=\"11\">|H| vs log ω</text>\n        <text x=\"322\" y=\"226\" fill=\"#e3bd6e\" font-size=\"10\">ω=1/RC</text>\n      </svg>",
      "figCaption": "Output taken across C. High-frequency slope −20 dB/decade.",
      "opts": [
        "high-pass, cutoff $RC$",
        "low-pass, cutoff $1/RC$",
        "band-pass centred at $1/RC$",
        "integrator with a zero at the origin"
      ],
      "ans": 1,
      "sol": "$H(\\omega)=1/(1+j\\omega RC)$. DC gain 1, pole $1/RC$: low-pass. High-pass would tap the resistor.",
      "tags": [
        "filter"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-03",
      "n": 3,
      "lane": "electronics",
      "sub": "divider",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "The source is ideal. $V_{ab}$ in volts (one decimal place) is",
      "figSvg": "<svg viewBox=\"0 0 380 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"380\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <circle cx=\"70\" cy=\"120\" r=\"18\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.8\"/>\n        <text x=\"54\" y=\"124\" fill=\"#e3bd6e\" font-size=\"11\">12 V</text>\n        <line x1=\"88\" y1=\"120\" x2=\"160\" y2=\"120\" stroke=\"#c5d4e4\"/>\n        <line x1=\"160\" y1=\"48\" x2=\"160\" y2=\"200\" stroke=\"#c5d4e4\"/>\n        <rect x=\"148\" y=\"64\" width=\"24\" height=\"44\" fill=\"#0b1118\" stroke=\"#7ec8ff\"/>\n        <text x=\"178\" y=\"90\" fill=\"#7ec8ff\" font-size=\"12\">4 kΩ</text>\n        <rect x=\"148\" y=\"132\" width=\"24\" height=\"44\" fill=\"#0b1118\" stroke=\"#7ec8ff\"/>\n        <text x=\"178\" y=\"158\" fill=\"#7ec8ff\" font-size=\"12\">8 kΩ</text>\n        <line x1=\"70\" y1=\"138\" x2=\"70\" y2=\"200\" stroke=\"#c5d4e4\"/>\n        <line x1=\"70\" y1=\"200\" x2=\"160\" y2=\"200\" stroke=\"#c5d4e4\"/>\n        <line x1=\"160\" y1=\"48\" x2=\"300\" y2=\"48\" stroke=\"#c5d4e4\"/>\n        <line x1=\"160\" y1=\"200\" x2=\"300\" y2=\"200\" stroke=\"#c5d4e4\"/>\n        <circle cx=\"300\" cy=\"48\" r=\"4\" fill=\"#ff8aa0\"/><text x=\"310\" y=\"52\" fill=\"#ff8aa0\" font-size=\"13\">a</text>\n        <circle cx=\"300\" cy=\"200\" r=\"4\" fill=\"#ff8aa0\"/><text x=\"310\" y=\"204\" fill=\"#ff8aa0\" font-size=\"13\">b</text>\n      </svg>",
      "figCaption": "4 kΩ on top, 8 kΩ at the bottom; a–b is across the 8 kΩ.",
      "opts": [],
      "ans": "7.9 to 8.1",
      "sol": "$V_{ab}=12\\times 8/(4+8)=8.0\\,\\mathrm{V}$.",
      "tags": [
        "divider"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF3-04",
      "n": 4,
      "lane": "quantum",
      "sub": "finite-well",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "An even bound state of the 1D finite well ($V=0$ for $|x|<a$, $V=V_0$ outside) is sketched. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 460 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <path d=\"M28,48 L118,48 L118,188 L342,188 L342,48 L432,48\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        <path d=\"M60,130 C110,130 140,78 230,78 C320,78 350,130 400,130\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.3\"/>\n        <line x1=\"118\" y1=\"36\" x2=\"118\" y2=\"210\" stroke=\"#5a6a7a\" stroke-dasharray=\"3 2\"/>\n        <line x1=\"342\" y1=\"36\" x2=\"342\" y2=\"210\" stroke=\"#5a6a7a\" stroke-dasharray=\"3 2\"/>\n        <text x=\"104\" y=\"32\" fill=\"#b6c2cf\" font-size=\"11\">−a</text>\n        <text x=\"332\" y=\"32\" fill=\"#b6c2cf\" font-size=\"11\">+a</text>\n        <text x=\"210\" y=\"70\" fill=\"#7ec8ff\" font-size=\"12\">ψ even</text>\n        <text x=\"188\" y=\"228\" fill=\"#e3bd6e\" font-size=\"11\">V=0 inside</text>\n      </svg>",
      "figCaption": "Even: cosine-like inside, exponential tails. Continuity of ψ and ψ′ at x=a.",
      "opts": [
        "Inside, $k=\\sqrt{2mE}/\\hbar$ and even states have $\\psi\\propto\\cos(kx)$",
        "Outside, $\\kappa=\\sqrt{2m(V_0-E)}/\\hbar$ and $\\psi\\propto e^{-\\kappa|x|}$",
        "Even matching at $x=a$ is $k\\cot(ka)=\\kappa$",
        "A 1D well with $V_0>0$, $a>0$ always binds at least one even state"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "Even: $\\psi\\propto\\cos(kx)$ inside, $\\psi'/\\psi=-k\\tan(ka)=-\\kappa\\Rightarrow k\\tan(ka)=\\kappa$. Option C wrote $k\\cot(ka)=\\kappa$, which is the odd-state condition (false). 1D always has an even ground state (D).",
      "tags": [
        "finite-well"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF3-05",
      "n": 5,
      "lane": "quantum",
      "sub": "step",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A beam of energy $E$ is incident from the left on a step $V=V_0$ with $E>V_0$ (figure). The transmitted wave number $k'$ equals",
      "figSvg": "<svg viewBox=\"0 0 460 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <path d=\"M30,170 L220,170 L220,70 L430,70\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/>\n        <text x=\"100\" y=\"188\" fill=\"#e3bd6e\" font-size=\"11\">V=0</text>\n        <text x=\"300\" y=\"62\" fill=\"#e3bd6e\" font-size=\"11\">V=V₀</text>\n        <line x1=\"40\" y1=\"120\" x2=\"200\" y2=\"120\" stroke=\"#7ec8ff\" stroke-width=\"1.6\"/>\n        <text x=\"80\" y=\"112\" fill=\"#7ec8ff\" font-size=\"11\">k</text>\n        <line x1=\"240\" y1=\"100\" x2=\"400\" y2=\"100\" stroke=\"#9ad7a8\" stroke-width=\"1.6\"/>\n        <text x=\"300\" y=\"92\" fill=\"#9ad7a8\" font-size=\"11\">k′</text>\n        <line x1=\"220\" y1=\"40\" x2=\"220\" y2=\"200\" stroke=\"#5a6a7a\" stroke-dasharray=\"3 2\"/>\n        <text x=\"200\" y=\"28\" fill=\"#b6c2cf\" font-size=\"11\">x=0</text>\n      </svg>",
      "figCaption": "Oscillatory on both sides; wavelength longer on the right.",
      "opts": [
        "$\\sqrt{2m(E-V_0)}/\\hbar$",
        "$\\sqrt{2mE}/\\hbar$",
        "$\\sqrt{2m(V_0-E)}/\\hbar$",
        "$\\sqrt{2mE}/\\hbar-\\sqrt{2mV_0}/\\hbar$"
      ],
      "ans": 0,
      "sol": "For $E>V_0$, $k'=\\sqrt{2m(E-V_0)}/\\hbar$. Option C is the decay constant of a barrier with $E<V_0$.",
      "tags": [
        "step"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-06",
      "n": 6,
      "lane": "quantum",
      "sub": "sho-wf",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure is $\\psi_n(x)$ for a 1D harmonic oscillator. The quantum number $n$ is",
      "figSvg": "<svg viewBox=\"0 0 460 220\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"220\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"30\" y1=\"110\" x2=\"430\" y2=\"110\" stroke=\"#5a6a7a\"/>\n        <line x1=\"230\" y1=\"24\" x2=\"230\" y2=\"200\" stroke=\"#5a6a7a\"/>\n        <path d=\"M60,110 C100,40 140,40 180,110 C220,180 260,180 300,110 C340,40 380,40 420,110\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.3\"/>\n        <text x=\"230\" y=\"18\" fill=\"#e6edf3\" font-size=\"12\" text-anchor=\"middle\">ψ(x)  harmonic oscillator</text>\n      </svg>",
      "figCaption": "Count nodes. SHO: n nodes ⇒ state n.",
      "opts": [
        "$n=2$",
        "$n=4$",
        "$n=3$",
        "$n=5$"
      ],
      "ans": 2,
      "sol": "Three nodes (zeros of ψ, not counting ∞). For the oscillator, the $n$th eigenfunction has $n$ nodes, so $n=3$.",
      "tags": [
        "sho",
        "nodes"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-07",
      "n": 7,
      "lane": "solid",
      "sub": "fcc",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The conventional cubic cell of an FCC lattice (side $a$) is shown. The number of atoms per conventional cell and the nearest-neighbour distance are",
      "figSvg": "<svg viewBox=\"0 0 400 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <g transform=\"translate(70,40)\" fill=\"#7ec8ff\" stroke=\"#8aa0b5\">\n          <rect x=\"0\" y=\"40\" width=\"140\" height=\"140\" fill=\"none\" stroke-width=\"1.5\"/>\n          <rect x=\"50\" y=\"0\" width=\"140\" height=\"140\" fill=\"none\" stroke-width=\"1.5\"/>\n          <line x1=\"0\" y1=\"40\" x2=\"50\" y2=\"0\" stroke-width=\"1.5\" fill=\"none\"/>\n          <line x1=\"140\" y1=\"40\" x2=\"190\" y2=\"0\" stroke-width=\"1.5\" fill=\"none\"/>\n          <line x1=\"0\" y1=\"180\" x2=\"50\" y2=\"140\" stroke-width=\"1.5\" fill=\"none\"/>\n          <line x1=\"140\" y1=\"180\" x2=\"190\" y2=\"140\" stroke-width=\"1.5\" fill=\"none\"/>\n          <circle cx=\"0\" cy=\"40\" r=\"6\"/><circle cx=\"140\" cy=\"40\" r=\"6\"/>\n          <circle cx=\"0\" cy=\"180\" r=\"6\"/><circle cx=\"140\" cy=\"180\" r=\"6\"/>\n          <circle cx=\"50\" cy=\"0\" r=\"6\"/><circle cx=\"190\" cy=\"0\" r=\"6\"/>\n          <circle cx=\"50\" cy=\"140\" r=\"6\"/><circle cx=\"190\" cy=\"140\" r=\"6\"/>\n          <circle cx=\"70\" cy=\"40\" r=\"6\" fill=\"#e3bd6e\"/>\n          <circle cx=\"0\" cy=\"110\" r=\"6\" fill=\"#e3bd6e\"/>\n          <circle cx=\"95\" cy=\"20\" r=\"6\" fill=\"#e3bd6e\"/>\n        </g>\n        <text x=\"200\" y=\"24\" fill=\"#e6edf3\" font-size=\"12\" text-anchor=\"middle\">FCC conventional cube</text>\n        <text x=\"240\" y=\"130\" fill=\"#e3bd6e\" font-size=\"11\">face-centre atoms</text>\n      </svg>",
      "figCaption": "8 corners × 1/8 + 6 faces × 1/2 = 4 atoms. NN along a face diagonal.",
      "opts": [
        "$4$ atoms, $a/\\sqrt{2}$",
        "$2$ atoms, $a/\\sqrt{2}$",
        "$4$ atoms, $a\\sqrt{3}/2$",
        "$4$ atoms, $a$"
      ],
      "ans": 0,
      "sol": "FCC: 4 atoms/cell. Nearest neighbours are along the face diagonal $a\\sqrt{2}$, so $d_{NN}=a/\\sqrt{2}$. $a\\sqrt{3}/2$ is BCC nearest neighbour.",
      "tags": [
        "fcc"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-08",
      "n": 8,
      "lane": "solid",
      "sub": "bcc-bragg",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "X-rays of wavelength $\\lambda$ strike a cubic crystal as in Bragg’s construction. For the $(100)$ family of a BCC lattice of constant $a$, the first observed reflection occurs when",
      "figSvg": "<svg viewBox=\"0 0 460 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"40\" y1=\"80\" x2=\"420\" y2=\"80\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <line x1=\"40\" y1=\"150\" x2=\"420\" y2=\"150\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"428\" y=\"84\" fill=\"#7ec8ff\" font-size=\"11\">planes</text>\n        <path d=\"M80,20 L200,80 L320,20\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        <path d=\"M80,210 L200,150 L320,210\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        <text x=\"90\" y=\"36\" fill=\"#e3bd6e\" font-size=\"11\">incident</text>\n        <text x=\"300\" y=\"36\" fill=\"#e3bd6e\" font-size=\"11\">reflected</text>\n        <line x1=\"200\" y1=\"80\" x2=\"200\" y2=\"150\" stroke=\"#ff8aa0\" stroke-dasharray=\"4 3\"/>\n        <text x=\"206\" y=\"120\" fill=\"#ff8aa0\" font-size=\"12\">d</text>\n        <text x=\"160\" y=\"78\" fill=\"#c5d4e4\" font-size=\"11\">θ</text>\n      </svg>",
      "figCaption": "Bragg: 2d sinθ = nλ. BCC: (100) is forbidden; first cubic peak is (110).",
      "opts": [
        "$2a\\sin\\theta=\\lambda$  [as if $d_{100}=a$, $n=1$ allowed]",
        "No Bragg peak exists for any $\\theta$",
        "$2(a/\\sqrt{3})\\sin\\theta=\\lambda$",
        "$2(a/\\sqrt{2})\\sin\\theta=\\lambda$  [$(110)$, $n=1$]"
      ],
      "ans": 3,
      "sol": "BCC structure factor kills mixed-parity $(hkl)$ with $h+k+l$ odd, so $(100)$ is absent. First reflection is $(110)$, $d=a/\\sqrt{2}$, $2d\\sin\\theta=\\lambda$.",
      "tags": [
        "bragg",
        "bcc"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-09",
      "n": 9,
      "lane": "solid",
      "sub": "hex",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "A 2D hexagonal lattice is drawn. If the primitive vectors have length $a$, the area of the primitive cell, in units of $a^2$ (three decimals), is",
      "figSvg": "<svg viewBox=\"0 0 420 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"420\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <g transform=\"translate(80,50)\" fill=\"#7ec8ff\">\n          <circle cx=\"0\" cy=\"70\" r=\"6\"/><circle cx=\"90\" cy=\"70\" r=\"6\"/>\n          <circle cx=\"180\" cy=\"70\" r=\"6\"/><circle cx=\"270\" cy=\"70\" r=\"6\"/>\n          <circle cx=\"45\" cy=\"0\" r=\"6\"/><circle cx=\"135\" cy=\"0\" r=\"6\"/><circle cx=\"225\" cy=\"0\" r=\"6\"/>\n          <circle cx=\"45\" cy=\"140\" r=\"6\"/><circle cx=\"135\" cy=\"140\" r=\"6\"/><circle cx=\"225\" cy=\"140\" r=\"6\"/>\n          <line x1=\"0\" y1=\"70\" x2=\"90\" y2=\"70\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n          <line x1=\"0\" y1=\"70\" x2=\"45\" y2=\"0\" stroke=\"#e3bd6e\" stroke-width=\"2\"/>\n        </g>\n        <text x=\"168\" y=\"132\" fill=\"#e3bd6e\" font-size=\"12\">a</text>\n        <text x=\"118\" y=\"88\" fill=\"#e3bd6e\" font-size=\"12\">a</text>\n        <text x=\"210\" y=\"28\" fill=\"#e6edf3\" font-size=\"12\" text-anchor=\"middle\">2D hexagonal · 60°</text>\n      </svg>",
      "figCaption": "Primitive vectors of equal length at 60°.",
      "opts": [],
      "ans": "0.860 to 0.872",
      "sol": "Area $=|\\mathbf{a}_1\\times\\mathbf{a}_2|=a^2\\sin 60^{\\circ}=a^2\\sqrt{3}/2\\approx 0.866\\,a^2$.",
      "tags": [
        "2d-lattice"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF3-10",
      "n": 10,
      "lane": "electronics",
      "sub": "diode-clip",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "An ideal diode clipper is shown ($V_B=2\\,\\mathrm{V}$). For a sinusoidal $v_{in}$ of amplitude $5\\,\\mathrm{V}$, $v_{out}$ looks like",
      "figSvg": "<svg viewBox=\"0 0 460 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <line x1=\"30\" y1=\"80\" x2=\"90\" y2=\"80\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <text x=\"32\" y=\"72\" fill=\"#b6c2cf\" font-size=\"10\">vin</text>\n        <rect x=\"90\" y=\"68\" width=\"40\" height=\"24\" fill=\"none\" stroke=\"#e3bd6e\"/>\n        <text x=\"100\" y=\"85\" fill=\"#e3bd6e\" font-size=\"11\">R</text>\n        <line x1=\"130\" y1=\"80\" x2=\"200\" y2=\"80\" stroke=\"#7ec8ff\" stroke-width=\"2\"/>\n        <polygon points=\"200,68 200,92 228,80\" fill=\"none\" stroke=\"#9ad7a8\" stroke-width=\"1.8\"/>\n        <line x1=\"228\" y1=\"68\" x2=\"228\" y2=\"92\" stroke=\"#9ad7a8\" stroke-width=\"1.8\"/>\n        <line x1=\"228\" y1=\"80\" x2=\"228\" y2=\"130\" stroke=\"#c5d4e4\"/>\n        <rect x=\"208\" y=\"130\" width=\"40\" height=\"22\" fill=\"none\" stroke=\"#e3bd6e\"/>\n        <text x=\"214\" y=\"146\" fill=\"#e3bd6e\" font-size=\"10\">2 V</text>\n        <line x1=\"228\" y1=\"152\" x2=\"228\" y2=\"180\" stroke=\"#c5d4e4\"/>\n        <line x1=\"30\" y1=\"180\" x2=\"228\" y2=\"180\" stroke=\"#c5d4e4\"/>\n        <line x1=\"200\" y1=\"80\" x2=\"200\" y2=\"40\" stroke=\"#7ec8ff\"/>\n        <text x=\"206\" y=\"36\" fill=\"#b6c2cf\" font-size=\"10\">vout</text>\n        <path d=\"M280,200 C300,80 320,80 340,200 C360,80 380,80 400,200\" fill=\"none\" stroke=\"#5a6a7a\" stroke-width=\"1.2\"/>\n        <path d=\"M280,200 C300,80 320,80 340,140 L340,140 C360,80 380,80 400,200\" fill=\"none\" stroke=\"#ff8aa0\" stroke-width=\"2\"/>\n        <line x1=\"270\" y1=\"140\" x2=\"430\" y2=\"140\" stroke=\"#e3bd6e\" stroke-dasharray=\"3 2\"/>\n        <text x=\"408\" y=\"136\" fill=\"#e3bd6e\" font-size=\"10\">2 V</text>\n        <text x=\"330\" y=\"28\" fill=\"#e6edf3\" font-size=\"11\">vout (red) vs vin (grey)</text>\n      </svg>",
      "figCaption": "Diode + battery shunt: output cannot exceed +2 V when the diode conducts.",
      "opts": [
        "symmetric $\\pm 5\\,\\mathrm{V}$ sinusoid",
        "positive peaks clipped at $+2\\,\\mathrm{V}$, negative half intact",
        "negative peaks clipped at $-2\\,\\mathrm{V}$",
        "square wave of amplitude $2\\,\\mathrm{V}$"
      ],
      "ans": 1,
      "sol": "When $v_{in}>2\\,\\mathrm{V}$ the ideal diode conducts and $v_{out}=2\\,\\mathrm{V}$. Below that the diode is off, $v_{out}=v_{in}$. Negative half is unchanged.",
      "tags": [
        "clipper"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF3-11",
      "n": 11,
      "lane": "quantum",
      "sub": "barrier",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A rectangular barrier of height $V_0$ and width $L$ is shown, with $E<V_0$. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 460 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"460\" height=\"230\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <path d=\"M30,170 L160,170 L160,50 L300,50 L300,170 L430,170\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/>\n        <text x=\"210\" y=\"42\" fill=\"#e3bd6e\" font-size=\"12\">V₀</text>\n        <text x=\"210\" y=\"188\" fill=\"#b6c2cf\" font-size=\"11\">L</text>\n        <path d=\"M40,140 C80,140 120,140 155,140\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/>\n        <path d=\"M165,90 C200,110 240,130 295,150\" fill=\"none\" stroke=\"#ff8aa0\" stroke-width=\"1.8\"/>\n        <path d=\"M305,150 C350,150 390,150 420,150\" fill=\"none\" stroke=\"#9ad7a8\" stroke-width=\"1.8\"/>\n        <text x=\"70\" y=\"132\" fill=\"#7ec8ff\" font-size=\"10\">incident</text>\n        <text x=\"200\" y=\"128\" fill=\"#ff8aa0\" font-size=\"10\">evanescent</text>\n        <text x=\"330\" y=\"142\" fill=\"#9ad7a8\" font-size=\"10\">transmitted</text>\n      </svg>",
      "figCaption": "Tunneling: exponential in the classically forbidden region.",
      "opts": [
        "Inside the barrier, $k$ is replaced by $\\kappa=\\sqrt{2m(V_0-E)}/\\hbar$",
        "For a thick barrier, $T\\sim e^{-2\\kappa L}$",
        "$T=0$ exactly for all $E<V_0$ (classical turning)",
        "Increasing $L$ at fixed $E,V_0$ decreases $T$ exponentially"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "QM tunneling: $T\\neq 0$ for $E<V_0$ (C false). WKB/thick-barrier $T\\propto e^{-2\\kappa L}$.",
      "tags": [
        "tunnel"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF3-12",
      "n": 12,
      "lane": "solid",
      "sub": "diamond",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The diamond structure may be viewed as two interpenetrating FCC lattices offset by $(a/4)(1,1,1)$. The number of atoms in the conventional cubic cell is",
      "figSvg": "<svg viewBox=\"0 0 400 240\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\">\n        <rect width=\"400\" height=\"240\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/>\n        <g transform=\"translate(80,35)\" stroke=\"#8aa0b5\" fill=\"none\">\n          <rect x=\"0\" y=\"50\" width=\"130\" height=\"130\"/>\n          <rect x=\"40\" y=\"10\" width=\"130\" height=\"130\"/>\n          <line x1=\"0\" y1=\"50\" x2=\"40\" y2=\"10\"/>\n          <line x1=\"130\" y1=\"50\" x2=\"170\" y2=\"10\"/>\n          <line x1=\"0\" y1=\"180\" x2=\"40\" y2=\"140\"/>\n          <line x1=\"130\" y1=\"180\" x2=\"170\" y2=\"140\"/>\n        </g>\n        <circle cx=\"80\" cy=\"85\" r=\"5\" fill=\"#7ec8ff\"/>\n        <circle cx=\"210\" cy=\"85\" r=\"5\" fill=\"#7ec8ff\"/>\n        <circle cx=\"80\" cy=\"215\" r=\"5\" fill=\"#7ec8ff\"/>\n        <circle cx=\"120\" cy=\"45\" r=\"5\" fill=\"#e3bd6e\"/>\n        <circle cx=\"155\" cy=\"118\" r=\"5\" fill=\"#ff8aa0\"/>\n        <text x=\"200\" y=\"24\" fill=\"#e6edf3\" font-size=\"12\" text-anchor=\"middle\">diamond = FCC + basis</text>\n        <text x=\"230\" y=\"130\" fill=\"#7ec8ff\" font-size=\"11\">FCC sites</text>\n        <text x=\"230\" y=\"150\" fill=\"#ff8aa0\" font-size=\"11\">+ a/4(111) partner</text>\n      </svg>",
      "figCaption": "Each FCC contributes 4 atoms; two FCC copies ⇒ 8 atoms/cell.",
      "opts": [
        "$4$",
        "$6$",
        "$8$",
        "$16$"
      ],
      "ans": 2,
      "sol": "FCC has 4 atoms/conventional cell. Diamond basis of 2 gives $8$ atoms (C, Si, Ge). $16$ would double-count; $4$ is FCC or zincblende primitive counting confusion.",
      "tags": [
        "diamond"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
