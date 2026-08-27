import json
p = json.load(open('/home/user/.tools/fig6_paths.json'))
Q1,Q2,Q3,Q4,Q6,Q9,Q10,Q11 = (p['Q1'],p['Q2'],p['Q3'],p['Q4'],p['Q6'],p['Q9'],p['Q10'],p['Q11'])

B = r'''/* PAPERFORGE — APEX FIG VI · nuclear, stat-mech, math-phys, lattice dynamics
   Original problems (not PYQ copies). Curves are COMPUTED from the physics
   (mass parabola, Coulomb barrier, Debye integral, Langevin function,
   diatomic-chain dispersion, dipole pattern) — never sketched by hand. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-6"] = {
  id: "pf-apex-fig-6",
  label: "APEX FIGURES VI — GATE/CSIR sting (nuclear · stat-mech · fields · phonons · 12 Q)",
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
        <path d="__C1__" fill="none" stroke="#7ec8ff" stroke-width="2.3"/>
        <circle cx="__X50__" cy="__Y50__" r="5" fill="#ff8aa0"/>
        <text x="__X50T__" y="__Y50T__" fill="#ff8aa0" font-size="11">X (Z=50)</text>
        <circle cx="__X52__" cy="__Y52__" r="5" fill="#9ad7a8"/>
        <text x="__X52__" y="__Y52B__" fill="#9ad7a8" font-size="11" text-anchor="middle">stable Z=52</text>
        <circle cx="__X54__" cy="__Y54__" r="4.5" fill="#e3bd6e"/>
        <text x="__X54T__" y="__Y54T__" fill="#e3bd6e" font-size="11">Z=54</text>
        <text x="420" y="218" fill="#b6c2cf" font-size="11">Z</text>
        <text x="26" y="46" fill="#b6c2cf" font-size="11">M(Z)</text>
        <text x="300" y="60" fill="#c5d4e4" font-size="10">one parabola: odd A</text>
      </svg>`,
      figCaption: "Neutron-rich side lies to the LEFT of the minimum for this chain.",
      opts: [
        "$\beta^{-}$ decay, moving $Z$ up towards the minimum",
        "$\beta^{+}$ decay, moving $Z$ down towards the minimum",
        "$\alpha$ decay, leaving the chain",
        "It is stable, since odd-$A$ chains have no unique minimum"
      ],
      ans: 0,
      sol: "$X$ sits on the LEFT arm ($Z=50<52$), so it is neutron rich and must RAISE $Z$ to reach the valley floor. That is $\beta^{-}$: $n\to p+e^{-}+\bar{\nu}_e$. $\beta^{+}$/EC is for the right arm. Odd-$A$ chains have a SINGLE parabola and therefore normally exactly one stable nuclide (D false) - the double parabola belongs to even $A$.",
      tags: ["beta-decay","valley-of-stability"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-02", n: 2, lane: "nuclear", sub: "gamow", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the potential seen by an $\alpha$ particle leaving a heavy nucleus: a nuclear well for $r<R$ and a Coulomb tail $\propto 1/r$ beyond. The horizontal line is the decay energy $E_\alpha$, which meets the barrier at $r=b$. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">alpha decay: Coulomb barrier</text>
        <line x1="__X0__" y1="__Y0__" x2="440" y2="__Y0__" stroke="#8aa0b5" stroke-width="1.1"/>
        <line x1="__X0__" y1="216" x2="__X0__" y2="38" stroke="#8aa0b5" stroke-width="1.1"/>
        <path d="M__X0__,__Y0__ L__X0__,__YW__ L__XR__,__YW__ L__XR__,__YT__" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="__COUL__" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <line x1="__XR__" y1="__YE__" x2="__XB__" y2="__YE__" stroke="#ff8aa0" stroke-width="2" stroke-dasharray="6 3"/>
        <line x1="__XB__" y1="__YE__" x2="436" y2="__YE__" stroke="#ff8aa0" stroke-width="1.2" stroke-dasharray="2 3"/>
        <text x="__XET__" y="__YET__" fill="#ff8aa0" font-size="11">E</text>
        <text x="__XR__" y="__Y0T__" fill="#b6c2cf" font-size="11" text-anchor="middle">R</text>
        <text x="__XB__" y="__Y0T__" fill="#b6c2cf" font-size="11" text-anchor="middle">b</text>
        <circle cx="__XB__" cy="__YE__" r="4" fill="#ff8aa0"/>
        <text x="__XRT__" y="__YTT__" fill="#e3bd6e" font-size="10">barrier top</text>
        <text x="__XWT__" y="__YWT__" fill="#c5d4e4" font-size="10">nuclear well</text>
        <text x="__XTUN__" y="__YSH__" fill="#9ad7a8" font-size="10" text-anchor="middle">tunnelling region</text>
        <text x="424" y="__Y0T__" fill="#b6c2cf" font-size="11">r</text>
      </svg>`,
      figCaption: "E lies BELOW the barrier top: classically the alpha cannot escape.",
      opts: [
        "Escape occurs by quantum tunnelling through the region $R<r<b$",
        "A higher $E_\alpha$ gives a thinner barrier and therefore a shorter half-life",
        "The half-life depends only on $E_\alpha$ and not on the charge of the daughter nucleus",
        "Beyond $r=b$ the $\alpha$ is accelerated by Coulomb repulsion and emerges with kinetic energy $\approx E_\alpha$"
      ],
      ans: [0, 1, 3],
      sol: "Classically forbidden, so escape is tunnelling (A). The Geiger-Nuttall relation follows because raising $E_\alpha$ narrows the barrier and shortens $t_{1/2}$ enormously (B). Energy is conserved, so the emerging KE equals $E_\alpha$ (D). The barrier height is $\propto Z_dZ_\alpha$, so the daughter charge matters a great deal (C false).",
      tags: ["tunnelling","geiger-nuttall","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-03", n: 3, lane: "statmech", sub: "debye-cv", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the Debye lattice heat capacity of a 3D insulator, normalised to the classical value $3Nk_B$, versus $T/\Theta_D$. In the shaded low-temperature region the curve behaves as",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Debye heat capacity</text>
        <rect x="62" y="__DY1__" width="46" height="__DYH__" fill="rgba(255,138,160,0.12)"/>
        <line x1="62" y1="__DY0__" x2="436" y2="__DY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="__DY0__" x2="62" y2="38" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="62" y1="__DY1__" x2="436" y2="__DY1__" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="__DLT__" y="__DY1T__" fill="#b6c2cf" font-size="10">Dulong-Petit  3Nk</text>
        <path d="__C3__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__DXT__" y1="__DY0__" x2="__DXT__" y2="__DYT__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <text x="__DXT__" y="__DY0T__" fill="#e3bd6e" font-size="11" text-anchor="middle">1</text>
        <text x="76" y="__DSH__" fill="#ff8aa0" font-size="10">low T</text>
        <text x="404" y="__DY0T__" fill="#b6c2cf" font-size="11">T/&#920;</text>
        <text x="20" y="46" fill="#b6c2cf" font-size="10">C/3Nk</text>
      </svg>`,
      figCaption: "Curve saturates at the classical value for T much greater than the Debye temperature.",
      opts: ["$C\propto T$", "$C\propto T^{2}$", "$C\propto T^{3}$", "$C\propto e^{-\Theta_D/T}$"],
      ans: 2,
      sol: "In 3D the Debye model gives $C=\dfrac{12\pi^4}{5}Nk_B\left(\dfrac{T}{\Theta_D}\right)^3$: the famous $T^3$ law. Linear $T$ is the ELECTRONIC contribution in a metal, and the exponential is the EINSTEIN model, which wrongly freezes out too fast.",
      tags: ["debye","t-cubed"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-04", n: 4, lane: "statmech", sub: "langevin", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure is the classical Langevin curve $M/M_s=L(x)=\coth x-1/x$ against $x=\mu B/k_BT$, with the small-$x$ tangent drawn. For $x\ll1$ the tangent has slope $1/n$. The integer $n$ is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Langevin function L(x)</text>
        <line x1="64" y1="__LY0__" x2="436" y2="__LY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="__LY0__" x2="64" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="64" y1="__LY1__" x2="436" y2="__LY1__" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="__LST__" y="__LY1T__" fill="#b6c2cf" font-size="10">saturation  M = M_s</text>
        <path d="__C4__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <path d="__T4__" fill="none" stroke="#ff8aa0" stroke-width="1.8" stroke-dasharray="6 3"/>
        <text x="150" y="__LTT__" fill="#ff8aa0" font-size="10">small-x tangent</text>
        <text x="416" y="__LY0T__" fill="#b6c2cf" font-size="11">x</text>
        <text x="20" y="48" fill="#b6c2cf" font-size="10">M/M_s</text>
      </svg>`,
      figCaption: "Curie regime is the straight part near the origin.",
      opts: [],
      ans: "2.9 to 3.1",
      sol: "Expanding $\coth x=\dfrac1x+\dfrac{x}{3}-\dfrac{x^3}{45}+\cdots$ gives $L(x)\approx x/3$, so the slope is $1/3$ and $n=3$. This is exactly the origin of the Curie law $\chi=\dfrac{n\mu^2\mu_0}{3k_BT}$ - the $3$ in the denominator IS this slope.",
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
      sol: "With $L=0$ the magnetic moment is pure spin, $S=1/2$, so $m_s=\pm1/2$ gives $2S+1=2$ beams. Three spots would need $S=1$ (or $L=1$), and a continuous band is the CLASSICAL prediction that the experiment famously refuted.",
      tags: ["spin","space-quantisation"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-06", n: 6, lane: "mathphys", sub: "vector-calculus", type: "MCQ", marks: 2, diff: "apex",
      stem: "Three plane vector fields are sketched. Field $A$ points radially outward, $B$ circulates about the centre, and $C$ is the shear field $\mathbf{F}=(y,x)$. Which field has BOTH zero divergence and zero curl everywhere?",
      figSvg: `<svg viewBox="0 0 460 210" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="208" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">three plane vector fields</text>
        <rect x="32" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        <rect x="162" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        <rect x="292" y="46" width="108" height="108" fill="none" stroke="#2a3a4c"/>
        __A6__
        __B6__
        __C6__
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
      sol: "For $\mathbf{F}=(y,x)$: $\nabla\cdot\mathbf{F}=\partial_x y+\partial_y x=0$ and $(\nabla\times\mathbf{F})_z=\partial_x x-\partial_y y=1-1=0$. Both vanish. $A=(x,y)$ has divergence $2$; $B=(-y,x)$ has curl $2$. Field $C$ LOOKS rotational, which is the trap - the eye is not a reliable curl meter.",
      tags: ["divergence","curl"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-07", n: 7, lane: "em", sub: "dipole-radiation", type: "MCQ", marks: 2, diff: "apex",
      stem: "The polar plot is the radiated power per unit solid angle of an oscillating electric dipole, $dP/d\Omega\propto\sin^2\theta$, with the dipole along the vertical axis. Relative to its maximum, the intensity radiated at $\theta=30^{\circ}$ is",
      figSvg: `<svg viewBox="0 0 470 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="468" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="234" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">dipole radiation pattern</text>
        <line x1="__DPX__" y1="34" x2="__DPX__" y2="222" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <line x1="120" y1="__DPY__" x2="352" y2="__DPY__" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <path d="__C10__" fill="rgba(126,200,255,0.13)" stroke="#7ec8ff" stroke-width="2.3"/>
        <line x1="__DPX__" y1="__DPY__" x2="__DPX__" y2="__DPTOP__" stroke="#e3bd6e" stroke-width="2.4"/>
        <polygon points="__DPAX1__,__DPAY__ __DPX__,__DPTOP__ __DPAX2__,__DPAY__" fill="#e3bd6e"/>
        <text x="__DPLX__" y="__DPLY__" fill="#e3bd6e" font-size="11">p (dipole axis)</text>
        <line x1="__DPX__" y1="__DPY__" x2="__D30X__" y2="__D30Y__" stroke="#ff8aa0" stroke-width="1.8"/>
        <text x="__D30TX__" y="__D30TY__" fill="#ff8aa0" font-size="11">30&#176;</text>
        <text x="__DMX__" y="__DPY__" fill="#9ad7a8" font-size="10">max at 90&#176;</text>
        <text x="__DPX__" y="240" fill="#b6c2cf" font-size="10" text-anchor="middle">no radiation along the axis</text>
      </svg>`,
      figCaption: "Doughnut pattern: zero along the dipole axis, maximum broadside.",
      opts: ["$1/4$", "$1/2$", "$\sqrt{3}/2$", "$3/4$"],
      ans: 0,
      sol: "$\dfrac{dP/d\Omega(30^{\circ})}{dP/d\Omega(90^{\circ})}=\dfrac{\sin^2 30^{\circ}}{\sin^2 90^{\circ}}=\dfrac{(1/2)^2}{1}=\dfrac14$. Answering $1/2$ forgets to SQUARE the sine; $3/4$ is $\cos^2 30^{\circ}$.",
      tags: ["larmor","radiation-pattern"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-08", n: 8, lane: "quantum", sub: "bloch-sphere", type: "MSQ", marks: 2, diff: "apex",
      stem: "The Bloch sphere is shown with the north pole $|0\rangle$, south pole $|1\rangle$ and a state $|\psi\rangle$ marked on the equator along $+x$. Which statement(s) is/are CORRECT?",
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
        "$|\psi\rangle=\dfrac{1}{\sqrt{2}}\left(|0\rangle+|1\rangle\right)$",
        "A measurement in the $\{|0\rangle,|1\rangle\}$ basis yields each outcome with probability $1/2$",
        "Antipodal points on the sphere represent ORTHOGONAL states",
        "$|\psi\rangle$ and $|1\rangle$ are orthogonal because they are $90^{\circ}$ apart on the sphere"
      ],
      ans: [0, 1, 2],
      sol: "The $+x$ point is $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ (A), giving equal probabilities $|\langle0|\psi\rangle|^2=1/2$ (B). Orthogonality corresponds to ANTIPODAL points, i.e. $180^{\circ}$ on the sphere (C) - the Bloch angle is twice the Hilbert-space angle. So states $90^{\circ}$ apart are NOT orthogonal: $\langle1|\psi\rangle=1/\sqrt2\neq0$ (D false).",
      tags: ["qubit","bloch","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-09", n: 9, lane: "electronics", sub: "rectifier", type: "MCQ", marks: 2, diff: "apex",
      stem: "The lower trace is the output of a rectifier fed by the sinusoid shown dashed above it, of frequency $50\,\mathrm{Hz}$. Reading the output waveform, the circuit and its ripple frequency are",
      figSvg: `<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="228" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">rectifier output</text>
        <line x1="58" y1="__RY0__" x2="436" y2="__RY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="212" x2="58" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__RIN__" fill="none" stroke="#5a6a7a" stroke-width="1.4" stroke-dasharray="5 3"/>
        <path d="__RFW__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <text x="300" y="__RINT__" fill="#5a6a7a" font-size="10">input 50 Hz</text>
        <text x="300" y="__ROUTT__" fill="#7ec8ff" font-size="10">output</text>
        <text x="418" y="__RY0T__" fill="#b6c2cf" font-size="11">t</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">V</text>
      </svg>`,
      figCaption: "Every negative half-cycle appears flipped above the axis - none are missing.",
      opts: [
        "half-wave rectifier, ripple $50\,\mathrm{Hz}$",
        "full-wave rectifier, ripple $50\,\mathrm{Hz}$",
        "full-wave rectifier, ripple $100\,\mathrm{Hz}$",
        "bridge rectifier, ripple $25\,\mathrm{Hz}$"
      ],
      ans: 2,
      sol: "Both half-cycles are conducted and inverted, so it is FULL-wave: the output completes two humps per input cycle and the ripple fundamental is $2\times50=100\,\mathrm{Hz}$. A half-wave circuit would show gaps where the negative half-cycles were removed and would ripple at $50\,\mathrm{Hz}$.",
      tags: ["rectifier","ripple"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF6-10", n: 10, lane: "optics", sub: "newton-rings", type: "NAT", marks: 2, diff: "apex",
      stem: "Newton's rings are formed by reflection between a plano-convex lens of radius of curvature $R=1.00\,\mathrm{m}$ and a flat plate, with light of wavelength $600\,\mathrm{nm}$. Using $r_n^2=nR\lambda$ for DARK rings, the radius of the 4th dark ring, in millimetres (two decimal places), is",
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
      sol: "$r_4=\sqrt{nR\lambda}=\sqrt{4\times1.00\times600\times10^{-9}}=\sqrt{2.4\times10^{-6}}=1.549\times10^{-3}\,\mathrm{m}\approx1.55\,\mathrm{mm}$. Note $r\propto\sqrt{n}$, so the 4th ring is only twice the first - not four times.",
      tags: ["newton-rings","interference"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF6-11", n: 11, lane: "solid", sub: "phonon-dispersion", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the phonon dispersion $\omega(q)$ of a one-dimensional DIATOMIC chain (masses $m$ and $M>m$) across the first Brillouin zone. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">diatomic chain dispersion</text>
        <line x1="__PXL__" y1="__PY0__" x2="__PXR__" y2="__PY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__PX0__" y1="__PY0__" x2="__PX0__" y2="36" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__PXL__" y1="__PY0__" x2="__PXL__" y2="40" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <line x1="__PXR__" y1="__PY0__" x2="__PXR__" y2="40" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <rect x="__PXL__" y="__PGH__" width="__PGW__" height="__PGT__" fill="rgba(255,138,160,0.13)"/>
        <path d="__PAC__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <path d="__POP__" fill="none" stroke="#e3bd6e" stroke-width="2.4"/>
        <text x="__PXOT__" y="__POPT__" fill="#e3bd6e" font-size="11">optical</text>
        <text x="__PXAT__" y="__PACT__" fill="#7ec8ff" font-size="11">acoustic</text>
        <text x="__PXL__" y="__PY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">-&#960;/a</text>
        <text x="__PXR__" y="__PY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">+&#960;/a</text>
        <text x="__PX0__" y="__PY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="__PGX__" y="__PGLT__" fill="#ff8aa0" font-size="10">gap</text>
        <text x="30" y="48" fill="#b6c2cf" font-size="11">&#969;</text>
        <text x="__PXR2__" y="__PY0T__" fill="#b6c2cf" font-size="11">q</text>
      </svg>`,
      figCaption: "Two branches; a frequency gap opens at the zone boundary.",
      opts: [
        "The acoustic branch satisfies $\omega\to0$ linearly as $q\to0$",
        "A gap opens at the zone boundary $q=\pm\pi/a$ because the two masses differ",
        "In the optical branch at $q\to0$ the two atoms in a cell move in ANTIPHASE",
        "The group velocity $d\omega/dq$ is maximum at the zone boundary"
      ],
      ans: [0, 1, 2],
      sol: "Acoustic branch is linear (sound) near $q=0$ (A). The gap at $\pm\pi/a$ closes only if $m=M$ (B). Optical modes at $q=0$ have the sublattices vibrating against each other, keeping the centre of mass fixed (C). Both branches FLATTEN at the zone boundary, so $d\omega/dq\to0$ there - the group velocity is a MINIMUM, not a maximum (D false).",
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
      sol: "Relativistic addition: $u'=\dfrac{u-v}{1-uv/c^2}$ with $u=-0.8c$, $v=+0.8c$ gives $u'=\dfrac{-1.6c}{1+0.64}=-0.976c$, i.e. $\approx0.98c$. The $1.6c$ figure is only a CLOSING RATE in $S$ - a coordinate rate, not any object's speed - so it does not violate relativity.",
      tags: ["velocity-addition","special-relativity"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
'''

# --- Q1 point coords ---
pts=Q1['pts']
rep={
 '__C1__':Q1['curve'],
 '__X50__':str(pts['50'][0]),'__Y50__':str(pts['50'][1]),
 '__X50T__':str(pts['50'][0]-6),'__Y50T__':str(pts['50'][1]-12),
 '__X52__':str(pts['52'][0]),'__Y52__':str(pts['52'][1]),'__Y52B__':str(pts['52'][1]-14),
 '__X54__':str(pts['54'][0]),'__Y54__':str(pts['54'][1]),
 '__X54T__':str(pts['54'][0]-10),'__Y54T__':str(pts['54'][1]-12),
 # Q2
 '__COUL__':Q2['coul'],'__X0__':str(Q2['x0']),'__XR__':str(Q2['xR']),'__XB__':str(Q2['xb']),
 '__YT__':str(Q2['yTop']),'__YE__':str(Q2['yE']),'__YW__':str(Q2['yWell']),'__Y0__':str(Q2['y0']),
 '__Y0T__':str(Q2['y0']+16),'__XET__':str(Q2['xR']+6),'__YET__':str(Q2['yE']-6),
 '__XRT__':str(Q2['xR']+8),'__YTT__':str(Q2['yTop']-6),
 '__XWT__':str(Q2['x0']+10),'__YWT__':str(Q2['yWell']+16),'__YSH__':str(Q2['yE']-16),'__XTUN__':str((Q2['xR']+Q2['xb'])//2),
 # Q3
 '__C3__':Q3['curve'],'__DY0__':str(Q3['y0']),'__DY1__':str(Q3['y1']),
 '__DYH__':str(Q3['y0']-Q3['y1']),'__DY1T__':str(Q3['y1']-6),'__DLT__':'286',
 '__DXT__':str(Q3['xtheta']),'__DYT__':str(Q3['ytheta']),'__DY0T__':str(Q3['y0']+16),
 '__DSH__':str(Q3['y0']-10),
 # Q4
 '__C4__':Q4['curve'],'__T4__':Q4['tangent'],'__LY0__':str(Q4['y0']),'__LY1__':str(Q4['y1']),
 '__LY1T__':str(Q4['y1']-6),'__LST__':'296','__LY0T__':str(Q4['y0']+16),'__LTT__':str(Q4['y0']-58),
 # Q6
 '__A6__':Q6['A'],'__B6__':Q6['B'],'__C6__':Q6['C'],
 # Q9
 '__RFW__':Q9['fw'],'__RIN__':Q9['inp'],'__RY0__':str(Q9['y0']),
 '__RY0T__':str(Q9['y0']+16),'__RINT__':str(Q9['yNeg']-4),'__ROUTT__':str(Q9['yTop']-8),
 # Q10
 '__C10__':Q10['curve'],'__DPX__':str(Q10['cx']),'__DPY__':str(Q10['cy']),
 '__DPTOP__':str(Q10['cy']-Q10['sc']-22),'__DPAX1__':str(Q10['cx']-5),'__DPAX2__':str(Q10['cx']+5),
 '__DPAY__':str(Q10['cy']-Q10['sc']-12),'__DPLX__':str(Q10['cx']+10),'__DPLY__':str(Q10['cy']-Q10['sc']-24),
 '__D30X__':str(round(Q10['cx']+Q10['sc']*0.25*0.5)),'__D30Y__':str(round(Q10['cy']-Q10['sc']*0.25*0.866)),
 '__D30TX__':str(Q10['cx']+16),'__D30TY__':str(Q10['cy']-30),'__DMX__':str(Q10['cx']+Q10['sc']+8),
 # Q11
 '__PAC__':Q11['ac'],'__POP__':Q11['op'],'__PXL__':str(Q11['xL']),'__PXR__':str(Q11['xR']),
 '__PX0__':str(Q11['x0']),'__PY0__':str(Q11['y0']),'__PY0T__':str(Q11['y0']+16),
 '__PGH__':str(Q11['yGapHi']),'__PGT__':str(Q11['yGapLo']-Q11['yGapHi']),
 '__PGW__':str(Q11['xR']-Q11['xL']),'__PGX__':str(Q11['xL']+8),
 '__PGLT__':str((Q11['yGapHi']+Q11['yGapLo'])//2+4),
 '__PXOT__':str(Q11['x0']-22),'__POPT__':str(Q11['yOptMax']-8),
 '__PXAT__':str(Q11['x0']+62),'__PACT__':str(Q11['y0']-16),'__PXR2__':str(Q11['xR']+16),
}
for k,v in rep.items(): B = B.replace(k,v)
left=[l for l in B.split('\n') if '__' in l]
assert not left, left[:4]
B = B.replace(chr(92), chr(92)*2)   # escape LaTeX backslashes for JS string literals
open('/home/user/paperforge-bank-apex-fig6.js','w').write(B)
print("written", len(B), "bytes")
