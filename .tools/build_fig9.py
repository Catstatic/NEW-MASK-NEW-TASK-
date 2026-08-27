import json
p=json.load(open('/home/user/.tools/fig9_paths.json'))
Q3,Q5,Q7,Q8,Q9,Q10,Q12=p['Q3'],p['Q5'],p['Q7'],p['Q8'],p['Q9'],p['Q10'],p['Q12']

B = r'''/* PAPERFORGE — APEX FIG IX · classical mechanics + nuclear physics
   Final figure set. Original problems (not PYQ copies). Curves COMPUTED:
   central-force conics, rocket log law, Rutherford b(theta), Cs-137 gamma
   spectrum with true Compton edge, R = R0 A^(1/3), fission barrier,
   exponential attenuation. Closes the last two syllabus gaps. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-9"] = {
  id: "pf-apex-fig-9",
  label: "APEX FIGURES IX — GATE/CSIR sting (classical mechanics · nuclear · 12 Q)",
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
        "$I_2=\tfrac12 I_1$",
        "$I_2=\sqrt{3}\,I_1$",
        "$I_1=I_2$",
        "$I_2=\tfrac{1}{3}I_1$"
      ],
      ans: 2,
      sol: "For a cube the inertia tensor about the centre of mass is ISOTROPIC: $I_{ij}=\tfrac16Ma^2\delta_{ij}$, because the three principal moments are equal. When all three principal moments coincide, EVERY axis through the CM is a principal axis with the same moment, so $I_1=I_2=\tfrac16Ma^2$. The instinct that a diagonal axis must differ is the trap - it holds for a rectangular block, not for a cube.",
      tags: ["inertia-tensor","principal-axes"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-02", n: 2, lane: "classical", sub: "coriolis", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure shows a body moving with velocity $\mathbf{v}'$ as seen in a frame rotating with angular velocity $\boldsymbol{\omega}$, together with the fictitious forces acting on it. Which statement(s) about the Coriolis force $\mathbf{F}_{\mathrm{cor}}=-2m\,\boldsymbol{\omega}\times\mathbf{v}'$ is/are CORRECT?",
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
        "It does NO work on the body, since it is always perpendicular to $\mathbf{v}'$",
        "It vanishes for a body at rest in the rotating frame",
        "In the northern hemisphere it deflects horizontal motion to the right",
        "It is a real interaction force and therefore obeys Newton's third law"
      ],
      ans: [0, 1, 2],
      sol: "A cross product with $\mathbf{v}'$ is perpendicular to $\mathbf{v}'$, so $\mathbf{F}\cdot\mathbf{v}'=0$ and no work is done (A). It is proportional to $\mathbf{v}'$, hence zero for a stationary body - unlike the CENTRIFUGAL force, which survives at rest (B). The right-deflection in the northern hemisphere drives cyclonic circulation (C). But it is a FICTITIOUS force arising from the non-inertial frame: there is no reaction partner and Newton's third law does not apply (D false).",
      tags: ["coriolis","non-inertial","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-03", n: 3, lane: "classical", sub: "central-force-orbit", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure shows the family of orbits $r=\dfrac{p}{1+e\cos\theta}$ in an attractive inverse-square field, for eccentricities $e=0$, $e=0.55$, $e=1$ and $e=1.6$. The orbit drawn for $e=1$ corresponds to a total mechanical energy",
      figSvg: `<svg viewBox="0 0 500 250" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="498" height="248" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="250" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">central-force orbits</text>
        <path d="__CHYP__" fill="none" stroke="#ff8aa0" stroke-width="2"/>
        <path d="__CPAR__" fill="none" stroke="#e3bd6e" stroke-width="2.2"/>
        <path d="__CELL2__" fill="none" stroke="#9ad7a8" stroke-width="2"/>
        <path d="__CELL__" fill="none" stroke="#7ec8ff" stroke-width="2"/>
        <circle cx="__CCX__" cy="__CCY__" r="5" fill="#e3bd6e"/>
        <line x1="__CLX1__" y1="__CCY__" x2="__CCX__" y2="__CCY__" stroke="#e3bd6e" stroke-width="1"/><text x="__CLXT__" y="__CCYT__" fill="#e3bd6e" font-size="9" text-anchor="end">focus</text>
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
        "$E=-\dfrac{k}{2p}$"
      ],
      ans: 0,
      sol: "Eccentricity and energy are linked by $e=\sqrt{1+\dfrac{2EL^2}{mk^2}}$. Setting $e=1$ forces $E=0$: the parabolic orbit is exactly the escape trajectory, reaching infinity with zero speed. $E<0$ gives $e<1$ (bound ellipses) and $E>0$ gives $e>1$ (hyperbolic flyby).",
      tags: ["kepler","eccentricity"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-04", n: 4, lane: "classical", sub: "gyroscope", type: "MCQ", marks: 2, diff: "apex",
      stem: "A spinning gyroscope supported at one end precesses about the vertical, as drawn. Its precession rate is $\Omega=\dfrac{Mgr}{I\omega}$. If the SPIN rate $\omega$ is doubled while everything else is unchanged, the precession rate",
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
        "increases by $\sqrt{2}$",
        "is halved"
      ],
      ans: 3,
      sol: "$\Omega=\dfrac{Mgr}{I\omega}\propto\dfrac{1}{\omega}$, so doubling the spin HALVES the precession rate. This is the everyday observation that a fast top precesses slowly and creeps faster as friction slows the spin. Note $\Omega$ is independent of the tilt angle for a symmetric top in this approximation.",
      tags: ["precession","rigid-body"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-05", n: 5, lane: "classical", sub: "rocket", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure plots the Tsiolkovsky rocket equation, $\Delta v=v_e\ln\!\left(m_0/m\right)$, as $\Delta v/v_e$ against the mass ratio $m_0/m$. To achieve $\Delta v=2v_e$ the required mass ratio $m_0/m$ is (two decimal places)",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Tsiolkovsky rocket equation</text>
        <line x1="__RX0__" y1="__RY0__" x2="436" y2="__RY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__RX0__" y1="__RY0__" x2="__RX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__RCV__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__RX0__" y1="__RY1__" x2="436" y2="__RY1__" stroke="#5a6a7a" stroke-dasharray="4 3"/>
        <text x="30" y="__RY1T__" fill="#b6c2cf" font-size="10">1</text>
        <line x1="__RXE__" y1="__RY0__" x2="__RXE__" y2="__RYE__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="__RXE__" cy="__RYE__" r="4" fill="#e3bd6e"/>
        <text x="__RXET__" y="__RY0T__" fill="#e3bd6e" font-size="10">e</text>
        <text x="436" y="__RSL__" fill="#ff8aa0" font-size="10" text-anchor="end">logarithmic: diminishing returns</text>
        <text x="404" y="__RY0T__" fill="#b6c2cf" font-size="10">m&#8320;/m</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="10">&#916;v / v_e</text>
      </svg>`,
      figCaption: "Mass ratio e gives exactly one exhaust velocity of delta-v.",
      opts: [],
      ans: "7.20 to 7.60",
      sol: "$\dfrac{\Delta v}{v_e}=\ln\!\left(\dfrac{m_0}{m}\right)=2\Rightarrow\dfrac{m_0}{m}=e^{2}=7.39$. Because the law is logarithmic, doubling $\Delta v$ SQUARES the mass ratio rather than doubling it - the reason multi-stage rockets exist. Answering $2e=5.44$ treats the relation as linear.",
      tags: ["rocket-equation","variable-mass"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-06", n: 6, lane: "classical", sub: "elastic-collision", type: "MCQ", marks: 2, diff: "apex",
      stem: "A particle makes a non-head-on ELASTIC collision with a second particle of EQUAL mass initially at rest. The laboratory-frame tracks after the collision are shown. The angle $\phi$ between the two outgoing velocities is",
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
        "$45^{\circ}$",
        "$90^{\circ}$",
        "$120^{\circ}$",
        "it depends on the impact parameter"
      ],
      ans: 1,
      sol: "Momentum gives $\mathbf{u}=\mathbf{v}_1+\mathbf{v}_2$ and elastic energy conservation gives $u^2=v_1^2+v_2^2$. Squaring the first, $u^2=v_1^2+v_2^2+2\mathbf{v}_1\cdot\mathbf{v}_2$, so $\mathbf{v}_1\cdot\mathbf{v}_2=0$: the tracks are always at $90^{\circ}$, independent of the impact parameter. This is the familiar billiard-ball result, and it fails if the masses are unequal or the collision is inelastic.",
      tags: ["elastic-collision","kinematics"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-07", n: 7, lane: "nuclear", sub: "rutherford", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure plots the impact parameter $b$ against scattering angle $\theta$ for Rutherford scattering, $b=\dfrac{D}{2}\cot\!\left(\theta/2\right)$. An alpha particle that is back-scattered through nearly $180^{\circ}$ must have had",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Rutherford scattering: b vs &#952;</text>
        <line x1="__UX0__" y1="__UY0__" x2="436" y2="__UY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__UX0__" y1="__UY0__" x2="__UX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__UCV__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__U90__" y1="__UY0__" x2="__U90__" y2="__U90Y__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="__U90__" cy="__U90Y__" r="4" fill="#e3bd6e"/>
        <text x="__U90__" y="__UY0T__" fill="#e3bd6e" font-size="10" text-anchor="middle">90&#176;</text>
        <text x="__U180__" y="__UY0T__" fill="#ff8aa0" font-size="10" text-anchor="middle">180&#176;</text>
        <text x="__UX0T__" y="__UY0T__" fill="#b6c2cf" font-size="10" text-anchor="middle">0</text>
        <text x="124" y="56" fill="#c5d4e4" font-size="10">b &#8594; &#8734; : grazing, undeflected</text>
        <text x="286" y="__UBT__" fill="#ff8aa0" font-size="10">b &#8594; 0 : head-on</text>
        <text x="24" y="48" fill="#b6c2cf" font-size="11">b</text>
        <text x="430" y="__UY0TH__" fill="#b6c2cf" font-size="11">&#952;</text>
      </svg>`,
      figCaption: "The curve falls steeply: large angles come only from very small impact parameters.",
      opts: [
        "a very large impact parameter",
        "an impact parameter equal to the nuclear radius",
        "a very small impact parameter, close to a head-on approach",
        "zero kinetic energy at the moment of closest approach"
      ],
      ans: 2,
      sol: "$\cot(\theta/2)\to0$ as $\theta\to180^{\circ}$, so back-scattering requires $b\to0$: an almost head-on hit. Large $b$ gives a distant, barely deflected pass. Rutherford's observation that a FEW alphas came straight back is exactly what forced the compact-nucleus model. At closest approach the particle still retains angular momentum unless $b$ is strictly zero, and its kinetic energy is not zero in general (D false).",
      tags: ["rutherford","impact-parameter"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-08", n: 8, lane: "nuclear", sub: "compton-edge", type: "MCQ", marks: 2, diff: "apex",
      stem: "The figure is a scintillation-detector pulse-height spectrum for the $0.662\,\mathrm{MeV}$ gamma ray of $^{137}\mathrm{Cs}$. Feature $X$ is a broad continuum that terminates in a sharp step at $0.478\,\mathrm{MeV}$, well below the full-energy peak $P$. Feature $X$ arises from",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">Cs-137 gamma spectrum</text>
        <line x1="58" y1="__SY0__" x2="436" y2="__SY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="58" y1="__SY0__" x2="58" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__SCV__" fill="none" stroke="#7ec8ff" stroke-width="2.2"/>
        <line x1="__SXE__" y1="__SY0__" x2="__SXE__" y2="72" stroke="#ff8aa0" stroke-dasharray="4 3"/>
        <text x="__SXET__" y="66" fill="#ff8aa0" font-size="10">0.478</text>
        <text x="__SXE2__" y="__SXT__" fill="#ff8aa0" font-size="12">X</text>
        <line x1="__SXP__" y1="__SY0__" x2="__SXP__" y2="52" stroke="#9ad7a8" stroke-dasharray="4 3"/>
        <text x="__SXPT__" y="46" fill="#9ad7a8" font-size="10">0.662</text>
        <text x="__SXP2__" y="__SPT__" fill="#9ad7a8" font-size="12">P</text>
        <text x="__SXB__" y="__SBT__" fill="#e3bd6e" font-size="11">B</text>
        <text x="410" y="__SY0T__" fill="#b6c2cf" font-size="10">MeV</text>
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
      sol: "In Compton scattering the recoil electron takes at most the energy corresponding to a $180^{\circ}$ photon back-scatter, $T_{\max}=\dfrac{2E_\gamma^2}{m_ec^2+2E_\gamma}=0.478\,\mathrm{MeV}$ for $E_\gamma=0.662\,\mathrm{MeV}$ - the sharp Compton EDGE. Full absorption gives the photopeak $P$ at $0.662$; pair production is impossible below $1.022\,\mathrm{MeV}$ (C false). Peak $B$ near $0.184\,\mathrm{MeV}$ is the complementary backscatter peak, since $0.662-0.478=0.184$.",
      tags: ["compton-edge","gamma-spectroscopy"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AF9-09", n: 9, lane: "nuclear", sub: "nuclear-radius", type: "NAT", marks: 2, diff: "apex",
      stem: "The figure shows the empirical nuclear radius law $R=R_0A^{1/3}$ with $R_0=1.2\,\mathrm{fm}$, plotted against $A^{1/3}$. The radius of a nucleus with mass number $A=125$, in femtometres (one decimal place), is",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">nuclear radius R = R&#8320;A^(1/3)</text>
        <line x1="__NX0__" y1="__NY0__" x2="436" y2="__NY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__NX0__" y1="__NY0__" x2="__NX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__NLN__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="__N27X__" cy="__N27Y__" r="4.5" fill="#e3bd6e"/>
        <text x="__N27X__" y="__N27T__" fill="#e3bd6e" font-size="9" text-anchor="middle">A=27</text>
        <circle cx="__N125X__" cy="__N125Y__" r="5" fill="#ff8aa0"/>
        <text x="__N125X__" y="__N125T__" fill="#ff8aa0" font-size="9" text-anchor="middle">A=125</text>
        <circle cx="__N216X__" cy="__N216Y__" r="4.5" fill="#e3bd6e"/>
        <text x="__N216X__" y="__N216T__" fill="#e3bd6e" font-size="9" text-anchor="middle">A=216</text>
        <text x="126" y="__NSL__" fill="#c5d4e4" font-size="10">slope = R&#8320; = 1.2 fm</text>
        <text x="404" y="__NY0T__" fill="#b6c2cf" font-size="10">A^(1/3)</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="10">R (fm)</text>
      </svg>`,
      figCaption: "Plotted against the cube root of A the law is a straight line through the origin.",
      opts: [],
      ans: "5.9 to 6.1",
      sol: "$A^{1/3}=125^{1/3}=5$, so $R=1.2\times5=6.0\,\mathrm{fm}$. Since $R\propto A^{1/3}$, nuclear VOLUME is proportional to $A$ and nuclear density is therefore roughly constant across the chart of nuclides.",
      tags: ["nuclear-radius","saturation"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AF9-10", n: 10, lane: "nuclear", sub: "fission-barrier", type: "MSQ", marks: 2, diff: "apex",
      stem: "The figure is the liquid-drop potential energy of a heavy nucleus plotted against deformation, showing a fission barrier with a saddle point and a scission region beyond. Which statement(s) is/are CORRECT?",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">fission barrier (liquid-drop model)</text>
        <line x1="__FX0__" y1="__FY0__" x2="436" y2="__FY0__" stroke="#5a6a7a" stroke-width="1"/>
        <line x1="__FX0__" y1="212" x2="__FX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__FCV__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <circle cx="__FXT__" cy="__FYT__" r="5" fill="#ff8aa0"/>
        <text x="__FXTT__" y="__FYTT__" fill="#ff8aa0" font-size="10" text-anchor="middle">saddle point</text>
        <text x="__FXS__" y="__FYS__" fill="#9ad7a8" font-size="10">scission</text>
        <text x="__FX0T__" y="__FY0T__" fill="#b6c2cf" font-size="10">0</text>
        <text x="360" y="__FY0T2__" fill="#b6c2cf" font-size="10">deformation</text>
        <text x="22" y="48" fill="#b6c2cf" font-size="11">V</text>
        <text x="58" y="__FSU__" fill="#e3bd6e" font-size="9">surface term resists</text>
        <text x="300" y="__FCO__" fill="#e3bd6e" font-size="9">Coulomb term drives apart</text>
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
      stem: "The energy-level diagram compares the total rest mass of the reactants and products of a nuclear reaction $a+X\to Y+b$, with the released energy $Q$ marked. Which statement(s) is/are CORRECT?",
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
        "$Q=\left(m_a+m_X-m_Y-m_b\right)c^2$ and the reaction is exothermic",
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
      stem: "A collimated gamma beam is attenuated by an absorber according to $I=I_0e^{-\mu x}$, as plotted. The thickness marked on the figure at which the intensity falls to HALF its initial value is the half-value layer $x_{1/2}$. It is given by",
      figSvg: `<svg viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" font-family="ui-sans-serif,system-ui,sans-serif">
        <rect x="1" y="1" width="458" height="238" fill="#0b1118" stroke="#2a3a4c"/>
        <text x="230" y="20" fill="#e6edf3" font-size="13" text-anchor="middle">exponential attenuation</text>
        <line x1="__AX0__" y1="__AY0__" x2="436" y2="__AY0__" stroke="#8aa0b5" stroke-width="1.2"/>
        <line x1="__AX0__" y1="__AY0__" x2="__AX0__" y2="34" stroke="#8aa0b5" stroke-width="1.2"/>
        <path d="__ACV__" fill="none" stroke="#7ec8ff" stroke-width="2.4"/>
        <line x1="__AX0__" y1="__AY1__" x2="436" y2="__AY1__" stroke="#5a6a7a" stroke-dasharray="3 3"/>
        <text x="28" y="__AY1T__" fill="#b6c2cf" font-size="10">I&#8320;</text>
        <line x1="__AX0__" y1="__AYH__" x2="__AXH__" y2="__AYH__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <line x1="__AXH__" y1="__AYH__" x2="__AXH__" y2="__AY0__" stroke="#e3bd6e" stroke-dasharray="4 3"/>
        <circle cx="__AXH__" cy="__AYH__" r="4.5" fill="#e3bd6e"/>
        <text x="20" y="__AYHT__" fill="#e3bd6e" font-size="10">I&#8320;/2</text>
        <text x="__AXH__" y="__AY0T__" fill="#e3bd6e" font-size="10" text-anchor="middle">x&#189;</text>
        <text x="404" y="__AY0T__" fill="#b6c2cf" font-size="11">x</text>
        <text x="26" y="48" fill="#b6c2cf" font-size="11">I</text>
        <text x="286" y="80" fill="#c5d4e4" font-size="9">never reaches zero</text>
      </svg>`,
      figCaption: "Each additional half-value layer removes half of what remains.",
      opts: [
        "$x_{1/2}=\dfrac{1}{\mu}$",
        "$x_{1/2}=\dfrac{\mu}{2}$",
        "$x_{1/2}=\dfrac{2}{\mu}$",
        "$x_{1/2}=\dfrac{\ln 2}{\mu}$"
      ],
      ans: 3,
      sol: "Set $I/I_0=\tfrac12=e^{-\mu x_{1/2}}$, take logarithms: $x_{1/2}=\dfrac{\ln2}{\mu}=\dfrac{0.693}{\mu}$. The trap $1/\mu$ is the MEAN FREE PATH, the thickness at which the intensity falls to $1/e\approx0.37$, not to one half. Note the exponential never reaches zero, so there is no thickness that stops the beam completely.",
      tags: ["attenuation","half-value-layer"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
'''

rep={
 '__CELL__':Q3['ell'],'__CELL2__':Q3['ell2'],'__CPAR__':Q3['par'],'__CHYP__':Q3['hyp'],
 '__CCX__':str(Q3['cx']),'__CCY__':str(Q3['cy']),'__CCYT__':str(Q3['cy']+4),'__CLX1__':str(Q3['cx']-96),'__CLXT__':str(Q3['cx']-100),
 '__RCV__':Q5['curve'],'__RY0__':str(Q5['y0']),'__RX0__':str(Q5['x0']),'__RY1__':str(Q5['y1']),
 '__RY1T__':str(Q5['y1']+4),'__RXE__':str(Q5['xe']),'__RYE__':str(Q5['ye']),
 '__RXET__':str(Q5['xe']),'__RY0T__':str(Q5['y0']+16),'__RSL__':'70',
 '__UCV__':Q7['curve'],'__UY0__':str(Q7['y0']),'__UX0__':str(Q7['x0']),'__UX0T__':str(Q7['x0']),
 '__U90__':str(Q7['x90']),'__U90Y__':str(Q7['y90']),'__U180__':str(Q7['x180']),
 '__UY0T__':str(Q7['y0']+16),'__UY0TH__':str(Q7['y0']-8),'__UBT__':str(Q7['y0']-24),
 '__SCV__':Q8['curve'],'__SY0__':str(Q8['y0']),'__SXE__':str(Q8['xedge']),
 '__SXET__':str(Q8['xedge']-30),'__SXE2__':str(Q8['xedge']-46),'__SXT__':str(Q8['y0']-52),
 '__SXP__':str(Q8['xpk']),'__SXPT__':str(Q8['xpk']-14),'__SXP2__':str(Q8['xpk']+12),
 '__SPT__':str(Q8['y0']-104),'__SXB__':str(Q8['xback']-4),'__SBT__':str(Q8['y0']-52),
 '__SY0T__':str(Q8['y0']+16),
 '__NLN__':Q9['line'],'__NY0__':str(Q9['y0']),'__NX0__':str(Q9['x0']),
 '__N27X__':str(Q9['mk']['27'][0]),'__N27Y__':str(Q9['mk']['27'][1]),'__N27T__':str(Q9['mk']['27'][1]+18),
 '__N125X__':str(Q9['mk']['125'][0]),'__N125Y__':str(Q9['mk']['125'][1]),'__N125T__':str(Q9['mk']['125'][1]+18),
 '__N216X__':str(Q9['mk']['216'][0]),'__N216Y__':str(Q9['mk']['216'][1]),'__N216T__':str(Q9['mk']['216'][1]-10),
 '__NSL__':'62','__NY0T__':str(Q9['y0']+16),
 '__FCV__':Q10['curve'],'__FY0__':str(Q10['y0']),'__FX0__':str(Q10['x0']),
 '__FXT__':str(Q10['xtop']),'__FYT__':str(Q10['ytop']),'__FXTT__':str(Q10['xtop']),
 '__FYTT__':str(Q10['ytop']-14),'__FXS__':str(Q10['xsc']-16),'__FYS__':str(Q10['ysc']+18),
 '__FX0T__':str(Q10['x0']-14),'__FY0T__':str(Q10['y0']+4),'__FY0T2__':str(Q10['y0']+22),
 '__FSU__':'126','__FCO__':'70',
 '__ACV__':Q12['curve'],'__AY0__':str(Q12['y0']),'__AX0__':str(Q12['x0']),'__AY1__':str(Q12['y1']),
 '__AY1T__':str(Q12['y1']+4),'__AXH__':str(Q12['xh']),'__AYH__':str(Q12['yh']),
 '__AYHT__':str(Q12['yh']+4),'__AY0T__':str(Q12['y0']+16),
}
for k,v in rep.items(): B=B.replace(k,str(v))
left=[l for l in B.split('\n') if '__' in l]
assert not left, left[:4]
B=B.replace(chr(92),chr(92)*2)
open('/home/user/paperforge-bank-apex-fig9.js','w').write(B)
print("written",len(B),"bytes")
