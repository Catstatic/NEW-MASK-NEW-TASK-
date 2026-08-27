import json
p=json.load(open('/home/user/.tools/fig7_paths.json'))
Q2,Q3,Q4,Q7,Q8,Q9,Q12=p['Q2'],p['Q3'],p['Q4'],p['Q7'],p['Q8'],p['Q9'],p['Q12']

B = r'''/* PAPERFORGE — APEX FIG VII · quantum stats, waveguides, gratings, BJT, superconductivity, Bessel
   Original problems (not PYQ copies). Curves COMPUTED from the physics:
   Bose/Fermi/Boltzmann occupations, waveguide dispersion, N-slit grating,
   transistor output family, Hc(T) parabola, Bessel functions. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-7"] = {
  id: "pf-apex-fig-7",
  label: "APEX FIGURES VII — GATE/CSIR sting (quantum stats · waveguide · grating · BJT · 12 Q)",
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
      stem: "A thin lens has one convex surface of radius $R_1=+20\,\mathrm{cm}$ and one concave surface of radius $R_2=+60\,\mathrm{cm}$ (both centres of curvature to the right), and refractive index $n=1.5$, as drawn. Its focal length is",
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
      opts: ["$+30\,\mathrm{cm}$", "$+60\,\mathrm{cm}$", "$-30\,\mathrm{cm}$", "$+15\,\mathrm{cm}$"],
      ans: 1,
      sol: "$\dfrac1f=(n-1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)=0.5\left(\dfrac1{20}-\dfrac1{60}\right)=0.5\times\dfrac{1}{30}=\dfrac1{60}$, so $f=+60\,\mathrm{cm}$: still converging. Dropping the minus sign between the curvature terms gives the trap $+30\,\mathrm{cm}$.",
      tags: ["lens-maker","sign-convention"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-02", n: 2, lane: "statmech", sub: "quantum-statistics", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure compares the mean occupation number $\langle n\rangle$ for Bose-Einstein, Fermi-Dirac and Maxwell-Boltzmann statistics, plotted against $x=(E-\mu)/k_BT>0$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">occupation number vs (E - mu)/kT</text>
        <line x1="__QX0__" y1="__QY0__" x2="436" y2="__QY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__QX0__" y1="__QY0__" x2="__QX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__QX0__" y1="__QY1__" x2="436" y2="__QY1__" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="40" y="__QY1T__" fill="#b6c2cf" font-size="10">1</text>
        <path d="__BE__" fill="none" stroke="#ff8aa0" stroke-width="2.3"/>
        <path d="__MB__" fill="none" stroke="#9ad7a8" stroke-width="2.1" stroke-dasharray="6 3"/>
        <path d="__FD__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <text x="__QBX__" y="62" fill="#ff8aa0" font-size="11">Bose-Einstein</text>
        <text x="__QMX__" y="__QMY__" fill="#9ad7a8" font-size="10">Maxwell-Boltzmann</text>
        <text x="__QMX__" y="__QFT__" fill="#7ec8ff" font-size="10">Fermi-Dirac</text>
        <text x="412" y="__QY0T__" fill="#b6c2cf" font-size="11">x</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="10">&#10216;n&#10217;</text>
      </svg>`,
      figCaption: "All three curves merge in the dilute limit at large x.",
      opts: [
        "For $x\gg1$ all three distributions converge to $e^{-x}$",
        "The Bose-Einstein occupation diverges as $x\to0^{+}$",
        "The Fermi-Dirac occupation never exceeds $1$",
        "Maxwell-Boltzmann always lies BELOW Fermi-Dirac for every $x>0$"
      ],
      ans: [0, 1, 2],
      sol: "At large $x$ the $\pm1$ in the denominator is negligible and all three tend to $e^{-x}$ (A). $\langle n\rangle_{BE}=1/(e^{x}-1)\to\infty$ as $x\to0^{+}$, the seed of Bose condensation (B). Exclusion caps $\langle n\rangle_{FD}\le1$ (C). But MB $=e^{-x}$ lies ABOVE FD $=1/(e^{x}+1)$ for all $x>0$ - the classical curve sits between BE and FD (D false).",
      tags: ["bose-einstein","fermi-dirac","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-03", n: 3, lane: "em", sub: "waveguide", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the dispersion relation $\omega(\beta)$ for a single mode of a hollow metallic waveguide, $\omega=\sqrt{\omega_c^2+c^2\beta^2}$, with the light line $\omega=c\beta$ dashed. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">waveguide dispersion</text>
        <line x1="__WX0__" y1="__WY0__" x2="436" y2="__WY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__WX0__" y1="__WY0__" x2="__WX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__LIGHT__" fill="none" stroke="#5a6a7a" stroke-width="1.6" stroke-dasharray="6 4"/>
        <path d="__DISP__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__WX0__" y1="__WYC__" x2="436" y2="__WYC__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="24" y="__WYCT__" fill="#e3bd6e" font-size="11">&#969;c</text>
        <circle cx="__WX0__" cy="__WYC__" r="4" fill="#e3bd6e"/>
        <text x="300" y="__WLT__" fill="#5a6a7a" font-size="10">light line &#969; = c&#946;</text>
        <text x="150" y="70" fill="#7ec8ff" font-size="11">guided mode</text>
        <text x="412" y="__WY0T__" fill="#b6c2cf" font-size="11">&#946;</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="11">&#969;</text>
      </svg>`,
      figCaption: "The mode curve stays ABOVE the light line and meets the axis at the cutoff.",
      opts: [
        "No propagation occurs for $\omega<\omega_c$; the field is evanescent there",
        "The phase velocity $\omega/\beta$ exceeds $c$ for every $\beta>0$",
        "The group velocity $d\omega/d\beta$ is less than $c$ and tends to $c$ at large $\beta$",
        "At cutoff the group velocity equals the phase velocity"
      ],
      ans: [0, 1, 2],
      sol: "Below cutoff $\beta$ is imaginary and the field decays (A). Since the curve lies above the light line, $v_p=\omega/\beta>c$ (B), while $v_g=c^2/v_p<c$ and both approach $c$ asymptotically (C). At cutoff $v_g\to0$ but $v_p\to\infty$, so they are as different as possible, not equal (D false). Note $v_pv_g=c^2$.",
      tags: ["cutoff","phase-group-velocity","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-04", n: 4, lane: "optics", sub: "diffraction-grating", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the far-field intensity of a grating with $N=5$ equally spaced slits. Between two adjacent PRINCIPAL maxima the pattern shows a number of weak secondary maxima. That number is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">N = 5 slit grating</text>
        <line x1="40" y1="__GY0__" x2="436" y2="__GY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__GC__" fill="none" stroke="#7ec8ff" stroke-width="2"/>
        <line x1="__GM0__" y1="__GY0__" x2="__GM0__" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <line x1="__GM1__" y1="__GY0__" x2="__GM1__" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <line x1="__GMM1__" y1="__GY0__" x2="__GMM1__" y2="42" stroke="#e3bd6e" stroke-dasharray="3 3" stroke-width="1"/>
        <text x="__GM0__" y="__GY0T__" fill="#e3bd6e" font-size="10" text-anchor="middle">m = 0</text>
        <text x="__GM1__" y="__GY0T__" fill="#e3bd6e" font-size="10" text-anchor="middle">m = 1</text>
        <text x="__GMM1__" y="__GY0T__" fill="#e3bd6e" font-size="10" text-anchor="middle">m = -1</text>
        <line x1="__GSLX__" y1="__GSLY__" x2="__GSX__" y2="__GSY2__" stroke="#ff8aa0" stroke-width="1"/><text x="__GSX__" y="__GSY__" fill="#ff8aa0" font-size="10" text-anchor="middle">secondary maxima</text>
        <text x="412" y="__GY0T__" fill="#b6c2cf" font-size="11">sin&#952;</text>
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
        "$\displaystyle\int_{x_1}^{x_2}p\,dx=n\pi\hbar$",
        "$\displaystyle\int_{x_1}^{x_2}p\,dx=\left(n+\tfrac12\right)\pi\hbar$",
        "$\displaystyle\int_{x_1}^{x_2}p\,dx=\left(n+\tfrac14\right)\pi\hbar$",
        "$\displaystyle\int_{x_1}^{x_2}p\,dx=2n\pi\hbar$"
      ],
      ans: 1,
      sol: "Each smooth turning point contributes a phase loss of $\pi/4$, so two of them give the Maslov index $1/2$: $\int_{x_1}^{x_2}p\,dx=(n+\tfrac12)\pi\hbar$. Option A is the HARD-wall (infinite well) result, where no phase correction arises; $(n+\tfrac14)$ would apply to a well with one hard and one smooth wall.",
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
        "$\sqrt{k/m}$",
        "$\sqrt{2k/m}$",
        "$\sqrt{3k/m}$",
        "$\sqrt{k/(2m)}$"
      ],
      ans: 2,
      sol: "In-phase (symmetric) motion leaves the middle spring unstretched: $\omega_1=\sqrt{k/m}$. In the ANTI-phase mode the coupling spring is deformed by twice the displacement, giving an effective constant $k+2k=3k$, so $\omega_2=\sqrt{3k/m}$. $\sqrt{2k/m}$ is the answer for only TWO springs (no wall on one side).",
      tags: ["normal-modes","coupled"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-07", n: 7, lane: "electronics", sub: "bjt-loadline", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows common-emitter output characteristics of an npn transistor with a DC load line drawn from $(0,\,5\,\mathrm{mA})$ to $(10\,\mathrm{V},\,0)$. The collector resistance $R_C$, in kilo-ohms (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">CE output characteristics</text>
        <line x1="62" y1="__TY0__" x2="436" y2="__TY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="__TY0__" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        __TFAM__
        <path d="__TLOAD__" fill="none" stroke="#ff8aa0" stroke-width="2" stroke-dasharray="7 4"/>
        <circle cx="__TQX__" cy="__TQY__" r="5" fill="#ff8aa0"/>
        <text x="__TQXT__" y="__TQYT__" fill="#ff8aa0" font-size="11">Q</text>
        <text x="__TLX__" y="__TLY__" fill="#ff8aa0" font-size="10">load line</text>
        <text x="410" y="__TY0T__" fill="#b6c2cf" font-size="11">V_CE</text>
        <text x="24" y="48" fill="#b6c2cf" font-size="11">I_C</text>
        <text x="70" y="__TIT__" fill="#c5d4e4" font-size="9">5 mA</text>
        <text x="__TVX__" y="__TY0T__" fill="#c5d4e4" font-size="9">10 V</text>
      </svg>`,
      figCaption: "Intercepts of a DC load line: V_CC on the voltage axis, V_CC/R_C on the current axis.",
      opts: [],
      ans: "1.9 to 2.1",
      sol: "The voltage intercept is $V_{CC}=10\,\mathrm{V}$ and the current intercept is $V_{CC}/R_C=5\,\mathrm{mA}$. Hence $R_C=\dfrac{10\,\mathrm{V}}{5\,\mathrm{mA}}=2.0\,\mathrm{k}\Omega$.",
      tags: ["bjt","load-line"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-08", n: 8, lane: "solid", sub: "superconductor", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is the critical field boundary $H_c(T)=H_c(0)\left[1-(T/T_c)^2\right]$ of a type-I superconductor. At $T=T_c/2$ the critical field, as a fraction of $H_c(0)$, is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">type-I critical field</text>
        <line x1="__SX0__" y1="__SY0__" x2="436" y2="__SY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__SX0__" y1="__SY0__" x2="__SX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__SC__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="120" y="__SLT__" fill="#9ad7a8" font-size="11">SUPERCONDUCTING</text>
        <text x="290" y="86" fill="#ff8aa0" font-size="11">NORMAL</text>
        <circle cx="__SXTC__" cy="__SY0__" r="4.5" fill="#e3bd6e"/>
        <text x="__SXTC__" y="__SY0T__" fill="#e3bd6e" font-size="11" text-anchor="middle">Tc</text>
        <line x1="__SX0__" y1="__SYH__" x2="__SX0P__" y2="__SYH__" stroke="#e3bd6e" stroke-dasharray="3 3"/>
        <text x="__SHX__" y="__SYHT__" fill="#e3bd6e" font-size="10">Hc(0)</text>
        <text x="412" y="__SY0T__" fill="#b6c2cf" font-size="11">T</text>
        <text x="28" y="48" fill="#b6c2cf" font-size="11">H</text>
      </svg>`,
      figCaption: "Meissner phase lies UNDER the parabola.",
      opts: ["$1/4$", "$1/2$", "$3/4$", "$\sqrt{3}/2$"],
      ans: 2,
      sol: "$H_c(T_c/2)=H_c(0)\left[1-(1/2)^2\right]=H_c(0)\left[1-\tfrac14\right]=\tfrac34 H_c(0)$. Answering $1/2$ treats the law as linear in $T$; $1/4$ is the value of $(T/T_c)^2$ itself, not the field.",
      tags: ["meissner","critical-field"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF7-09", n: 9, lane: "mathphys", sub: "bessel", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the Bessel functions $J_0(x)$ and $J_1(x)$. Reading their behaviour at the origin and their decay, the correct statement is",
      figSvg: `<svg viewBox="0 0 460 220" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="218" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Bessel functions</text>
        <line x1="62" y1="__JY0__" x2="436" y2="__JY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="200" x2="62" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__J0__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <path d="__J1__" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        <circle cx="62" cy="__JYT__" r="4" fill="#7ec8ff"/>
        <text x="72" y="__JYTT__" fill="#7ec8ff" font-size="11">J0(0) = 1</text>
        <circle cx="62" cy="__JY0__" r="4" fill="#e3bd6e"/>
        <text x="150" y="__JY1T__" fill="#e3bd6e" font-size="11">J1</text>
        <text x="412" y="__JY0T__" fill="#b6c2cf" font-size="11">x</text>
      </svg>`,
      figCaption: "Both oscillate with slowly decreasing amplitude; their zeros interlace.",
      opts: [
        "$J_0(0)=1$ and $J_1(0)=0$, and both decay in amplitude like $x^{-1/2}$",
        "$J_0(0)=0$ and $J_1(0)=1$, and both decay like $x^{-1}$",
        "Both are periodic with period $2\pi$ and constant amplitude",
        "$J_1$ has the same zeros as $J_0$"
      ],
      ans: 0,
      sol: "$J_0(0)=1$, $J_n(0)=0$ for $n\ge1$. Asymptotically $J_n(x)\simeq\sqrt{\dfrac{2}{\pi x}}\cos\!\left(x-\dfrac{n\pi}{2}-\dfrac{\pi}{4}\right)$: amplitude falls as $x^{-1/2}$ and the spacing of zeros only APPROACHES $\pi$, so the functions are not truly periodic (C false). The zeros of $J_0$ and $J_1$ interlace rather than coincide (D false); in fact $J_0'=-J_1$.",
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
        "At the critical point $\left(\partial P/\partial V\right)_T=0$ and $\left(\partial^2P/\partial V^2\right)_T=0$",
        "The portion of the $T<T_c$ isotherm where $\left(\partial P/\partial V\right)_T>0$ is mechanically unstable",
        "The Maxwell equal-area construction replaces the wiggle by a horizontal coexistence line",
        "Above $T_c$ the gas can still be liquefied by isothermal compression"
      ],
      ans: [0, 1, 2],
      sol: "$C$ is an inflection with horizontal tangent, so both derivatives vanish (A). Positive $(\partial P/\partial V)_T$ means compressing raises volume - unstable, so that branch is never realised (B). Maxwell's construction fixes it with a flat two-phase tie line (C). Above $T_c$ no amount of isothermal compression produces a liquid-vapour interface (D false).",
      tags: ["van-der-waals","critical-point","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF7-12", n: 12, lane: "quantum", sub: "sho-levels", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is the parabolic potential of a 1D harmonic oscillator with its first four energy levels drawn. The level spacing corresponds to $\hbar\omega=1.20\,\mathrm{eV}$. The zero-point energy of this oscillator, in eV (two decimal places), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">harmonic oscillator levels</text>
        <line x1="40" y1="__HY0__" x2="428" y2="__HY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__HCX__" y1="__HY0__" x2="__HCX__" y2="34" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="__HPAR__" fill="none" stroke="#e3bd6e" stroke-width="2.3"/>
        __HLV__
        <text x="__HCX__" y="__HY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">x = 0</text>
        <text x="60" y="52" fill="#e3bd6e" font-size="11">V(x)</text>
      </svg>`,
      figCaption: "Levels are equally spaced; the lowest one does NOT sit at the bottom of the well.",
      opts: [],
      ans: "0.59 to 0.61",
      sol: "$E_n=\left(n+\tfrac12\right)\hbar\omega$, so the ground state is $E_0=\tfrac12\hbar\omega=\tfrac12(1.20)=0.60\,\mathrm{eV}$. Answering $1.20$ takes the spacing itself, and $0$ is the classical result that the uncertainty principle forbids.",
      tags: ["zero-point-energy","sho"], correctMarks: 2, wrongMarks: 0
    }
  ]
};
'''

fam="".join(f'<path d="{pt}" fill="none" stroke="{c}" stroke-width="1.7"/>'
            f'<text x="440" y="{y+4}" fill="{c}" font-size="9">{ib}&#181;A</text>'
            for (ib,pt,y),c in zip(Q7['f'],['#5aa0c8','#7ec8ff','#9ad7a8','#e3bd6e']))
lv="".join(f'<line x1="{a}" y1="{y}" x2="{b}" y2="{y}" stroke="#7ec8ff" stroke-width="2.2"/>'
           f'<text x="{a-24}" y="{y+4}" fill="#7ec8ff" font-size="10">n={n}</text>'
           for (n,a,b,y) in Q12['lv'])
zpe=Q12['lv'][0]
rep={
 '__BE__':Q2['be'],'__FD__':Q2['fd'],'__MB__':Q2['mb'],'__QY0__':str(Q2['y0']),
 '__QY1__':str(Q2['y1']),'__QY1T__':str(Q2['y1']+4),'__QX0__':str(Q2['x0']),
 '__QY0T__':str(Q2['y0']+16),'__QFT__':str(Q2['y1']+52),'__QBX__':'112','__QMX__':'246','__QMY__':str(Q2['y1']+26),
 '__DISP__':Q3['disp'],'__LIGHT__':Q3['light'],'__WY0__':str(Q3['y0']),'__WX0__':str(Q3['x0']),
 '__WYC__':str(Q3['ywc']),'__WYCT__':str(Q3['ywc']+4),'__WY0T__':str(Q3['y0']+16),'__WLT__':'176',
 '__GC__':Q4['curve'],'__GY0__':str(Q4['y0']),'__GY0T__':str(Q4['y0']+16),
 '__GM0__':str(Q4['m0']),'__GM1__':str(Q4['m1']),'__GMM1__':str(Q4['mm1']),
 '__GSX__':str((Q4['m0']+Q4['m1'])//2),'__GSY__':str(Q4['y0']-52),'__GSY2__':str(Q4['y0']-44),'__GSLX__':str((Q4['m0']+Q4['m1'])//2),'__GSLY__':str(Q4['y0']-12),
 '__TFAM__':fam,'__TY0__':str(Q7['y0']),'__TY0T__':str(Q7['y0']+16),'__TLOAD__':Q7['load'],
 '__TQX__':str(Q7['qx']),'__TQY__':str(Q7['qy']),'__TQXT__':str(Q7['qx']+8),'__TQYT__':str(Q7['qy']-6),
 '__TLX__':'116','__TLY__':'92','__TIT__':'44','__TVX__':str(62+10.0/12.0*360),
 '__SC__':Q8['curve'],'__SY0__':str(Q8['y0']),'__SX0__':str(Q8['x0']),'__SXTC__':str(Q8['xtc']),
 '__SYH__':str(Q8['yh0']),'__SY0T__':str(Q8['y0']+16),'__SX0P__':str(Q8['x0']+8),
 '__SHX__':str(Q8['x0']+12),'__SYHT__':str(Q8['yh0']-6),'__SLT__':str(Q8['y0']-40),
 '__J0__':Q9['j0'],'__J1__':Q9['j1'],'__JY0__':str(Q9['y0']),'__JYT__':str(Q9['ytop']),
 '__JYTT__':str(Q9['ytop']-8),'__JY0T__':str(Q9['y0']+18),'__JY1T__':str(Q9['y0']-34),
 '__HPAR__':Q12['par'],'__HLV__':lv,'__HY0__':str(Q12['y0']),'__HCX__':str(Q12['cx']),
 '__HY0T__':str(Q12['y0']+16),
}
for k,v in rep.items(): B=B.replace(k,str(v))
left=[l for l in B.split('\n') if '__' in l]
assert not left, left[:4]
B=B.replace(chr(92),chr(92)*2)
open('/home/user/paperforge-bank-apex-fig7.js','w').write(B)
print("written",len(B),"bytes")
