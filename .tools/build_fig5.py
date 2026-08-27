import json
p = json.load(open('/home/user/.tools/fig5_paths.json'))
Q1,Q2,Q3,Q5,Q9,Q12 = p['Q1'],p['Q2'],p['Q3'],p['Q5'],p['Q9'],p['Q12']

BANK = r'''/* PAPERFORGE — APEX FIG V · classical phase space, stat-mech, atomic, relativity, math-phys
   Original problems (not PYQ copies). Every plotted curve is computed from the
   real function (pendulum separatrix, Fermi-Dirac, Planck, Franck-Hertz, damped SHM,
   Lissajous) — not sketched by hand. Inline SVG, dark cockpit palette. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-5"] = {
  id: "pf-apex-fig-5",
  label: "APEX FIGURES V — GATE/CSIR sting (phase space · stat-mech · atomic · relativity · 12 Q)",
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
      stem: "The figure is the phase portrait $(\theta,\dot{\theta})$ of a rigid simple pendulum (no damping). Curve $S$ is the separatrix. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">pendulum phase portrait</text>
        <line x1="52" y1="__CY__" x2="416" y2="__CY__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__CX__" y1="34" x2="__CX__" y2="206" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__ROTU__" fill="none" stroke="#9ad7a8" stroke-width="1.7"/>
        <path d="__ROTD__" fill="none" stroke="#9ad7a8" stroke-width="1.7"/>
        <path d="__SEPU__" fill="none" stroke="#ff8aa0" stroke-width="2.2"/>
        <path d="__SEPD__" fill="none" stroke="#ff8aa0" stroke-width="2.2"/>
        <path d="__LIB2__" fill="none" stroke="#7ec8ff" stroke-width="1.7"/>
        <path d="__LIB1__" fill="none" stroke="#7ec8ff" stroke-width="1.7"/>
        <circle cx="__CX__" cy="__CY__" r="3.5" fill="#e3bd6e"/>
        <circle cx="__XL__" cy="__CY__" r="3.5" fill="#ff8aa0"/>
        <circle cx="__XR__" cy="__CY__" r="3.5" fill="#ff8aa0"/>
        <text x="__CX__" y="__CYL__" fill="#e3bd6e" font-size="10" text-anchor="middle">O</text>
        <text x="__XL__" y="__CYL__" fill="#ff8aa0" font-size="10" text-anchor="middle">−π</text>
        <text x="__XR__" y="__CYL__" fill="#ff8aa0" font-size="10" text-anchor="middle">+π</text>
        <text x="330" y="52" fill="#ff8aa0" font-size="11">S</text>
        <text x="330" y="76" fill="#9ad7a8" font-size="11">rotation</text>
        <text x="196" y="96" fill="#7ec8ff" font-size="11">libration</text>
        <text x="424" y="__CY__" fill="#b6c2cf" font-size="11">θ</text>
        <text x="__CX2__" y="46" fill="#b6c2cf" font-size="11">dθ/dt</text>
      </svg>`,
      figCaption: "Closed loops inside S; open wavy curves outside. Dots on the th-axis are the fixed points.",
      opts: [
        "The point $O$ at $(0,0)$ is a stable centre and the points $(\pm\pi,0)$ are unstable saddles",
        "Curves inside $S$ are oscillations (libration); curves outside $S$ are full rotations over the top",
        "On the separatrix the pendulum reaches $\theta=\pm\pi$ in a finite time",
        "Every trajectory shown is a curve of constant total energy"
      ],
      ans: [0, 1, 3],
      sol: "Centre at the hanging position, saddles at the inverted position (A). Inside the separatrix the bob swings back and forth; outside it circulates (B). Phase curves of an autonomous conservative system are level sets of $E$ (D). On the separatrix the approach to the saddle is asymptotic - it takes INFINITE time, which is exactly why the separatrix is not a periodic orbit (C false).",
      tags: ["phase-space","separatrix","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-02", n: 2, lane: "statmech", sub: "fermi-dirac", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows the Fermi-Dirac occupation $f(E)$ at temperature $T>0$ (solid) against the $T=0$ step (dashed), for a fixed chemical potential $\mu$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Fermi-Dirac f(E)</text>
        <line x1="62" y1="__Y0__" x2="432" y2="__Y0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="__Y0__" x2="62" y2="40" stroke="#8aa0b5" stroke-width="1.2"/>
                <path d="__STEP__" fill="none" stroke="#c5d4e4" stroke-width="1.8" stroke-dasharray="7 4" opacity="0.85"/>
        <path d="__CURVE__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__XMU__" y1="__Y0__" x2="__XMU__" y2="__Y1__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="__XMU__" cy="__YH__" r="4" fill="#e3bd6e"/>
        <text x="__XMU__" y="__Y0L__" fill="#e3bd6e" font-size="11" text-anchor="middle">μ</text>
        <text x="34" y="__Y1B__" fill="#b6c2cf" font-size="11">1</text>
        <text x="34" y="__YHB__" fill="#e3bd6e" font-size="11">0.5</text>
        <text x="34" y="__Y0B__" fill="#b6c2cf" font-size="11">0</text>
        <text x="424" y="__Y0L__" fill="#b6c2cf" font-size="11">E</text>
        <text x="286" y="72" fill="#c5d4e4" font-size="10">T = 0 step</text>
        <text x="300" y="__YH__" fill="#7ec8ff" font-size="10">T &gt; 0</text>
      </svg>`,
      figCaption: "The T>0 curve crosses the dashed step exactly at E = mu.",
      opts: [
        "$f(\mu)=1/2$ at any temperature $T>0$",
        "The width of the smeared region is of order $k_BT$",
        "$f(E)$ can exceed $1$ for $E$ well below $\mu$",
        "For $E-\mu\gg k_BT$ the distribution reduces to the Maxwell-Boltzmann form $e^{-(E-\mu)/k_BT}$"
      ],
      ans: [0, 1, 3],
      sol: "$f=1/(e^{(E-\mu)/k_BT}+1)$ gives $f(\mu)=1/2$ exactly (A) and a thermal smearing of width $\sim k_BT$ (B). In the far tail the $+1$ is negligible and FD becomes MB (D). Fermions obey exclusion, so $0\le f\le 1$ always - $f>1$ is impossible (C false; that is the Bose-Einstein trap).",
      tags: ["fermi-dirac","occupation","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-03", n: 3, lane: "statmech", sub: "planck-wien", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows black-body spectral radiance for two temperatures. The hotter curve peaks at $\lambda_{max}=580\,\mathrm{nm}$. Using Wien's displacement constant $b=2.90\times10^{-3}\,\mathrm{m\,K}$, the temperature of the hotter body, in kelvin (nearest 10 K), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">black-body spectral radiance</text>
        <line x1="64" y1="196" x2="432" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="196" x2="64" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__COOL__" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="__HOT__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__HPX__" y1="196" x2="__HPX__" y2="__HPY__" stroke="#7ec8ff" stroke-dasharray="4 3" stroke-width="1.1"/>
        <circle cx="__HPX__" cy="__HPY__" r="4" fill="#7ec8ff"/>
        <text x="__HPX__" y="__HPYT__" fill="#7ec8ff" font-size="11" text-anchor="middle">580 nm</text>
        <line x1="__CPX__" y1="196" x2="__CPX__" y2="__CPY__" stroke="#e3bd6e" stroke-dasharray="4 3" stroke-width="1.1"/>
        <circle cx="__CPX__" cy="__CPY__" r="3.5" fill="#e3bd6e"/>
        <text x="240" y="96" fill="#7ec8ff" font-size="11">hotter</text>
        <text x="286" y="164" fill="#e3bd6e" font-size="11">cooler</text>
        <text x="418" y="214" fill="#b6c2cf" font-size="11">λ</text>
        <text x="24" y="46" fill="#b6c2cf" font-size="11">I(λ)</text>
      </svg>`,
      figCaption: "Hotter body: peak shifts to shorter wavelength AND the whole curve rises.",
      opts: [],
      ans: "4900 to 5100",
      sol: "Wien: $\lambda_{max}T=b\Rightarrow T=\dfrac{2.90\times10^{-3}}{580\times10^{-9}}=5000\,\mathrm{K}$. Note the peak moves LEFT as $T$ rises; using $\lambda_{max}\propto T$ instead of $1/T$ is the standard slip.",
      tags: ["planck","wien"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-04", n: 4, lane: "atomic", sub: "zeeman", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the splitting of a $^{1}P_{1}\to{}^{1}S_{0}$ transition in a weak magnetic field (normal Zeeman effect, singlet states, $g=1$). The number of distinct spectral lines observed is",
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
      sol: "$^{1}P_{1}$ ($J=1$) splits into $2J+1=3$ sublevels; $^{1}S_{0}$ ($J=0$) does not split. Selection rule $\Delta m=0,\pm1$ allows all three transitions, giving the classic normal Zeeman TRIPLET. $9$ would be every pair if the lower level also split into 3.",
      tags: ["zeeman","selection-rules"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-05", n: 5, lane: "atomic", sub: "franck-hertz", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is a Franck-Hertz curve for mercury vapour: collector current versus accelerating voltage. Successive current dips occur at $4.9$, $9.8$ and $14.7\,\mathrm{V}$. The first excitation energy of the atom, in eV (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Franck-Hertz: I vs accelerating V</text>
        <line x1="58" y1="196" x2="436" y2="196" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="196" x2="58" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__CURVE__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="__P1__" y1="196" x2="__P1__" y2="150" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="__P2__" y1="196" x2="__P2__" y2="120" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="__P3__" y1="196" x2="__P3__" y2="90" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="__P1__" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">4.9</text>
        <text x="__P2__" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">9.8</text>
        <text x="__P3__" y="212" fill="#e3bd6e" font-size="10" text-anchor="middle">14.7</text>
        <text x="420" y="212" fill="#b6c2cf" font-size="11">V</text>
        <text x="30" y="46" fill="#b6c2cf" font-size="11">I</text>
        <text x="250" y="60" fill="#c5d4e4" font-size="10">dips equally spaced</text>
      </svg>`,
      figCaption: "Dips are equally spaced; the SPACING between them sets the excitation quantum.",
      opts: [],
      ans: "4.8 to 5.0",
      sol: "Electrons lose a fixed quantum of energy in each inelastic collision, so the dip spacing $\Delta V=4.9\,\mathrm{V}$ gives an excitation energy $e\Delta V=4.9\,\mathrm{eV}$. Reporting $14.7$ (the last dip) or $9.8$ confuses the $n$-th dip $nV_0$ with the quantum itself.",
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
      sol: "$Q$ lies OUTSIDE the light cone, in the region where $|\Delta x|>|\Delta t|$, so $\Delta s^2=\Delta x^2-\Delta t^2>0$: spacelike, no causal link to $O$. $P$ and $R$ sit inside the cone (timelike, causally connected); $S$ is on the cone itself (lightlike/null).",
      tags: ["minkowski","causality"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-07", n: 7, lane: "mathphys", sub: "contour", type: "MCQ", marks: 2, diff: "apex",
      stem: "The contour $C$ in the figure is a positively oriented circle of radius $2$ about the origin. The poles of $f(z)=\dfrac{1}{(z-1)(z-3)}$ are marked. The value of $\displaystyle\oint_C f(z)\,dz$ is",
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
      opts: ["$-\pi i$", "$0$", "$+\pi i$", "$2\pi i$"],
      ans: 0,
      sol: "Only $z=1$ is enclosed. $\mathrm{Res}_{z=1}=\dfrac{1}{1-3}=-\dfrac12$, so the integral is $2\pi i\left(-\dfrac12\right)=-\pi i$. Getting $0$ means wrongly including BOTH poles (their residues $-1/2$ and $+1/2$ cancel) - which is the answer for $|z|=4$, not $|z|=2$.",
      tags: ["residue","contour"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-08", n: 8, lane: "em", sub: "coax", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows a coaxial cable: inner conductor of radius $a$ carrying current $I$ out of the page, outer shield of radius $b$ carrying $I$ back into the page. The magnitude of $\mathbf{B}$ at a radius $r>b$ is",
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
        "$\dfrac{\mu_0 I}{2\pi r}$",
        "$\dfrac{\mu_0 I}{2\pi r}\left(1-\dfrac{a^2}{b^2}\right)$",
        "$0$",
        "$\dfrac{\mu_0 I r}{2\pi a^2}$"
      ],
      ans: 2,
      sol: "For $r>b$ the Amperian loop encloses $I_{enc}=I-I=0$, so $\oint\mathbf{B}\cdot d\boldsymbol{\ell}=0$ and $B=0$: this is why coax does not radiate a net external field. $\mu_0I/2\pi r$ is the answer in the GAP $a<r<b$; $\mu_0Ir/2\pi a^2$ is the field INSIDE the inner conductor.",
      tags: ["ampere","coaxial"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-09", n: 9, lane: "classical", sub: "damped", type: "MCQ", marks: 2, diff: "apex",
      stem: "Three responses of a damped oscillator released from rest at $x_0$ are shown. Curve $A$ oscillates within a decaying envelope, $B$ returns to zero fastest without overshooting, and $C$ creeps back slowly. The damping of curve $B$ is",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">damped oscillator response</text>
        <line x1="56" y1="__DAX__" x2="428" y2="__DAX__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="56" y1="216" x2="56" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__ENV__" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="4 3"/>
        <path d="__ENV2__" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="4 3"/>
        <path d="__UND__" fill="none" stroke="#7ec8ff" stroke-width="2.1"/>
        <path d="__CRIT__" fill="none" stroke="#ff8aa0" stroke-width="2.3"/>
        <path d="__OVER__" fill="none" stroke="#9ad7a8" stroke-width="2.1"/>
        <text x="120" y="44" fill="#7ec8ff" font-size="11">A</text>
        <text x="120" y="__YB__" fill="#ff8aa0" font-size="11">B</text>
        <text x="300" y="82" fill="#9ad7a8" font-size="11">C</text>
        <text x="416" y="__Y0T__" fill="#b6c2cf" font-size="11">t</text>
        <text x="30" y="52" fill="#b6c2cf" font-size="11">x</text>
      </svg>`,
      figCaption: "B is the borderline case between oscillatory and non-oscillatory return.",
      opts: [
        "under-damped, $\gamma<\omega_0$",
        "critically damped, $\gamma=\omega_0$",
        "over-damped, $\gamma>\omega_0$",
        "undamped, $\gamma=0$"
      ],
      ans: 1,
      sol: "Fastest return to equilibrium with NO overshoot is the definition of critical damping, $\gamma=\omega_0$ (repeated root). Curve $A$ is under-damped (oscillates inside $e^{-\gamma t}$) and $C$ is over-damped (slower, two real roots). A common error is to assume the slowest curve is critical.",
      tags: ["damping","critical"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF5-10", n: 10, lane: "solid", sub: "hall", type: "MCQ", marks: 2, diff: "apex",
      stem: "A rectangular slab carries conventional current $I$ along $+x$ in a magnetic field $\mathbf{B}$ along $+z$, as shown. A steady Hall voltage develops across the $y$-faces. If the measured Hall coefficient $R_H=1/(nq)$ is POSITIVE, the majority charge carriers are",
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
        "electrons, because $\mathbf{B}$ is along $+z$",
        "indeterminate without knowing the slab thickness"
      ],
      ans: 1,
      sol: "$R_H=1/(nq)$ carries the SIGN of the carrier charge $q$. $R_H>0\Rightarrow q>0$: holes, i.e. a p-type semiconductor. Electron conduction ($q=-e$) gives $R_H<0$. Thickness affects the magnitude of $V_H=IB/(nqt)$, never the sign (D false).",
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
        "Along any coexistence curve the slope obeys the Clausius-Clapeyron relation $dP/dT=L/(T\Delta V)$",
        "The fusion curve must always slope forward (positive $dP/dT$) for every substance"
      ],
      ans: [0, 1, 2],
      sol: "Gibbs: $F=C-P+2=1-3+2=0$, an invariant point (A). Past $C$ the two fluid phases become one supercritical fluid (B). Clausius-Clapeyron holds on each coexistence line (C). Water is the famous counterexample to (D): ice is less dense than liquid water, $\Delta V<0$, so its fusion curve leans BACKWARD - which is why ice melts under pressure (D false).",
      tags: ["phase-rule","clausius-clapeyron","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF5-12", n: 12, lane: "classical", sub: "lissajous", type: "MCQ", marks: 2, diff: "apex",
      stem: "The Lissajous figure shown is traced by $x=A\sin(\omega_x t)$, $y=A\sin(\omega_y t+\phi)$ on an oscilloscope. Reading the tangencies against the dashed bounding box, the frequency ratio $\omega_x:\omega_y$ is",
      figSvg: `<svg viewBox="0 0 440 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="438" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="220" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">oscilloscope XY mode</text>
        <rect x="126" y="50" width="192" height="132" fill="none" stroke="#5a6a7a" stroke-width="1.1" stroke-dasharray="5 3"/>
        <line x1="60" y1="116" x2="392" y2="116" stroke="#2f3f52" stroke-width="1"/>
        <line x1="222" y1="212" x2="222" y2="40" stroke="#2f3f52" stroke-width="1"/>
        <path d="__CURVE__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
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
      sol: "The horizontal drive completes a full cycle each time the spot reaches a SIDE edge, the vertical drive each time it reaches the TOP edge, so $\dfrac{\omega_x}{\omega_y}=\dfrac{\text{touches on a vertical (side) edge}}{\text{touches on a horizontal (top) edge}}=\dfrac{2}{1}$. The figure-of-eight is exactly $x=\sin 2t,\ y=\sin t$. Inverting the count gives the trap $1:2$.",
      tags: ["lissajous","oscilloscope"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
'''

rep = {
 '__ROTU__':Q1['rotU'],'__ROTD__':Q1['rotD'],'__SEPU__':Q1['sepU'],'__SEPD__':Q1['sepD'],
 '__LIB1__':Q1['lib1'],'__LIB2__':Q1['lib2'],
 '__CX__':str(Q1['cx']),'__CX2__':str(Q1['cx']+10),'__CY__':str(Q1['cy']),'__CYL__':str(Q1['cy']+16),
 '__XL__':str(Q1['xL']),'__XR__':str(Q1['xR']),
 '__CURVE__':Q2['curve'],'__STEP__':Q2['step'],'__XMU__':str(Q2['xmu']),
 '__YH__':str(Q2['yhalf']),'__Y1__':str(Q2['y1']),'__Y0__':str(Q2['y0']),
 '__Y0L__':str(Q2['y0']+16),'__Y1B__':str(Q2['y1']+4),'__YHB__':str(Q2['yhalf']+4),'__Y0B__':str(Q2['y0']+4),
 '__COOL__':Q3['cool'],'__HOT__':Q3['hot'],
 '__HPX__':str(Q3['hot_px']),'__HPY__':str(Q3['hot_py']),'__HPYT__':str(Q3['hot_py']-10),
 '__CPX__':str(Q3['cool_px']),'__CPY__':str(Q3['cool_py']),
 '__P1__':str(Q5['p1']),'__P2__':str(Q5['p2']),'__P3__':str(Q5['p3']),
 '__UND__':Q9['und'],'__ENV__':Q9['env'],'__ENV2__':Q9['env2'],'__CRIT__':Q9['crit'],'__OVER__':Q9['over'],
 '__DAX__':str(Q9['y0']),'__YB__':str(Q9['y0']-46),'__Y0T__':str(Q9['y0']-8),
}
# Q2 curve/step and Q5 curve and Q12 curve all use __CURVE__ -> handle positionally
parts = BANK.split('__CURVE__')
assert len(parts)==4, len(parts)
BANK = parts[0] + Q2['curve'] + parts[1] + Q5['curve'] + parts[2] + Q12['curve'] + parts[3]
for k,v in rep.items():
    if k=='__CURVE__': continue
    BANK = BANK.replace(k, v)
assert '__' not in BANK.replace('__CURVE__',''), [l for l in BANK.split('\n') if '__' in l][:5]
# LaTeX lives inside JS string literals: every backslash must be escaped for JS.
# SVG path data is purely numeric, so a global doubling is safe.
BANK = BANK.replace(chr(92), chr(92)*2)
open('/home/user/paperforge-bank-apex-fig5.js','w').write(BANK)
print("written bytes:", len(BANK))
