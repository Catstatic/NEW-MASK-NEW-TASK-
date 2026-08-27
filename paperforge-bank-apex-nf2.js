/* PAPERFORGE — APEX NF II · non-figure GATE sting (12 Q)
   Original problems (not PYQ copies). Sting lives in the algebra,
   the sign conventions, and MSQ options that are true-looking but wrong. */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-2"] = {
  id: "pf-apex-nf-2",
  label: "APEX TEXT II — GATE sting (no figures · 12 Q)",
  series: "APEX-NF",
  stage: "N2",
  minted: "2026-08-26",
  aiGenerated: true,
  note: "Exam-level TEXT set 2. Multi-step calculation, Gibbs/sign traps, MSQ with 2-correct patterns.",
  durationSec: 2400,
  totalQ: 12,
  maxScore: 24,
  figCount: 0,
  partCounts: { TXT: 12 },
  typeTally: { MCQ: 6, MSQ: 4, NAT: 2 },
  questions: [
    {
      id: "AN2-01", n: 1, lane: "mathphys", sub: "residues", type: "MCQ", marks: 2, diff: "apex",
      stem: "Let $C$ be the circle $|z|=2$ traversed anticlockwise. The value of $\\dfrac{1}{2\\pi i}\\oint_C \\dfrac{z^2}{(z-1)(z-3)}\\,dz$ is",
      figSvg: "",
      opts: [
        "$-\\dfrac{1}{2}$",
        "$+\\dfrac{1}{2}$",
        "$\\dfrac{9}{2}$",
        "$4$"
      ],
      ans: 0,
      sol: "Only $z=1$ lies inside $|z|=2$ ($z=3$ is outside). $\\mathrm{Res}_{z=1}=\\dfrac{z^2}{z-3}\\Big|_{z=1}=\\dfrac{1}{-2}=-\\dfrac12$. Traps: $9/2$ is the residue at the EXCLUDED pole $z=3$; $4$ is the sum of both residues (what you would get for $|z|=4$).",
      tags: ["complex","residue"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AN2-02", n: 2, lane: "statmech", sub: "partition", type: "NAT", marks: 2, diff: "apex",
      stem: "A single particle has three non-degenerate levels of energy $0$, $\\varepsilon$ and $2\\varepsilon$. At a temperature such that $k_BT=\\varepsilon$, the mean energy of the particle, in units of $\\varepsilon$ (two decimal places), is",
      figSvg: "",
      opts: [],
      ans: "0.41 to 0.44",
      sol: "Put $x=e^{-\\varepsilon/k_BT}=e^{-1}=0.3679$. $Z=1+x+x^2=1.5032$. $\\langle E\\rangle/\\varepsilon=\\dfrac{x+2x^2}{Z}=\\dfrac{0.3679+0.2707}{1.5032}=0.42$. Common slip: writing $\\langle E\\rangle=\\varepsilon$ (the equal-population high-$T$ answer is $\\varepsilon$, reached only for $k_BT\\gg\\varepsilon$).",
      tags: ["partition-function","canonical"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-03", n: 3, lane: "classical", sub: "lagrangian", type: "MSQ", marks: 2, diff: "apex",
      stem: "A one-dimensional system has $L=\\tfrac12 m\\dot{x}^2-\\tfrac12 kx^2+\\lambda x\\dot{x}$, with $\\lambda$ a real constant. Which statement(s) is/are CORRECT?",
      figSvg: "",
      opts: [
        "The canonical momentum is $p=m\\dot{x}+\\lambda x$",
        "The equation of motion is $m\\ddot{x}=-kx$, unchanged by $\\lambda$",
        "The Hamiltonian equals $\\tfrac12 m\\dot{x}^2+\\tfrac12 kx^2$",
        "The $\\lambda$ term makes the motion damped"
      ],
      ans: [0, 1, 2],
      sol: "$\\lambda x\\dot{x}=\\dfrac{d}{dt}\\!\\left(\\dfrac{\\lambda x^2}{2}\\right)$ is a total time derivative: it changes $p$ but not the Euler–Lagrange equation. Check: $\\dfrac{d}{dt}(m\\dot{x}+\\lambda x)=-kx+\\lambda\\dot{x}\\Rightarrow m\\ddot{x}=-kx$. And $H=p\\dot{x}-L=\\tfrac12 m\\dot{x}^2+\\tfrac12 kx^2$ — pure SHM, no damping (D false).",
      tags: ["total-derivative","canonical-momentum","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-04", n: 4, lane: "em", sub: "image-charge", type: "MCQ", marks: 2, diff: "apex",
      stem: "A point charge $q$ is held at a distance $d$ from an infinite grounded conducting plane. The magnitude of the force on the charge is",
      figSvg: "",
      opts: [
        "$\\dfrac{q^2}{4\\pi\\varepsilon_0 d^2}$",
        "$\\dfrac{q^2}{8\\pi\\varepsilon_0 d^2}$",
        "$\\dfrac{q^2}{16\\pi\\varepsilon_0 d^2}$",
        "zero, since the plane is grounded"
      ],
      ans: 2,
      sol: "Image charge $-q$ sits at distance $d$ behind the plane, so the separation is $2d$: $F=\\dfrac{q^2}{4\\pi\\varepsilon_0(2d)^2}=\\dfrac{q^2}{16\\pi\\varepsilon_0 d^2}$, attractive. Using $d$ instead of $2d$ gives the trap (A). Grounding fixes the potential, not the force (D false). Note the interaction ENERGY is $-q^2/(16\\pi\\varepsilon_0 d)$, not $-q^2/(8\\pi\\varepsilon_0 d)$ — the factor $\\tfrac12$ is the standard image-energy subtlety.",
      tags: ["images","conductor"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AN2-05", n: 5, lane: "quantum", sub: "perturbation", type: "NAT", marks: 2, diff: "apex",
      stem: "A particle is in the ground state of the infinite well $0\\le x\\le L$. A perturbation $H'=V_0\\sin(\\pi x/L)$ with $V_0=1.00\\,\\mathrm{eV}$ is switched on. The first-order correction to the ground-state energy, in eV (two decimal places), is",
      figSvg: "",
      opts: [],
      ans: "0.83 to 0.87",
      sol: "$E^{(1)}=\\langle\\psi_1|H'|\\psi_1\\rangle=\\dfrac{2V_0}{L}\\displaystyle\\int_0^L \\sin^3\\!\\left(\\dfrac{\\pi x}{L}\\right)dx$. Since $\\int_0^{\\pi}\\sin^3\\theta\\,d\\theta=\\dfrac43$, the integral is $\\dfrac{4L}{3\\pi}$, giving $E^{(1)}=\\dfrac{8V_0}{3\\pi}=0.849\\,\\mathrm{eV}\\approx0.85$. Guessing $V_0/2$ (the flat-step answer) gives $0.50$ and is wrong here.",
      tags: ["perturbation","infinite-well"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-06", n: 6, lane: "nuclear", sub: "decay-chain", type: "MCQ", marks: 2, diff: "apex",
      stem: "In the chain $1\\to 2\\to$ (stable) with decay constants $\\lambda_1$ and $\\lambda_2$, the parent is very long-lived, $\\lambda_1\\ll\\lambda_2$. Long after $t\\gg 1/\\lambda_2$, the ratio of activities $A_2/A_1$ tends to",
      figSvg: "",
      opts: [
        "$0$",
        "$1$",
        "$\\lambda_2/\\lambda_1$",
        "$\\lambda_1/\\lambda_2$"
      ],
      ans: 1,
      sol: "Bateman: $A_2/A_1=\\dfrac{\\lambda_2}{\\lambda_2-\\lambda_1}\\left(1-e^{-(\\lambda_2-\\lambda_1)t}\\right)\\to\\dfrac{\\lambda_2}{\\lambda_2-\\lambda_1}\\approx 1$ for $\\lambda_1\\ll\\lambda_2$ — secular equilibrium: the daughter decays as fast as it is fed. The RATIO of activities is 1, even though the number ratio $N_2/N_1=\\lambda_1/\\lambda_2$ is tiny (D is that trap).",
      tags: ["bateman","secular-equilibrium"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AN2-07", n: 7, lane: "solid", sub: "debye", type: "MCQ", marks: 2, diff: "apex",
      stem: "In the Debye model, the low-temperature lattice heat capacity of a TWO-dimensional insulating crystal varies with temperature as",
      figSvg: "",
      opts: [
        "$T$",
        "$T^{3/2}$",
        "$T^2$",
        "$T^3$"
      ],
      ans: 2,
      sol: "In $d$ dimensions the Debye phonon density of states gives $C_V\\propto T^{d}$. So 2D $\\Rightarrow T^2$. $T^3$ is the familiar 3D result and is the intended trap; linear $T$ is the ELECTRONIC term in a metal.",
      tags: ["debye","dimensionality"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AN2-08", n: 8, lane: "electronics", sub: "digital", type: "MSQ", marks: 2, diff: "apex",
      stem: "Which statement(s) about digital building blocks is/are CORRECT?",
      figSvg: "",
      opts: [
        "A JK flip-flop with $J=K=1$ toggles on every active clock edge",
        "A 4-bit ripple (asynchronous) counter divides the input clock frequency by $16$",
        "A 2-input XOR gate outputs logic $1$ when both inputs are $1$",
        "NOR is not a functionally complete (universal) gate"
      ],
      ans: [0, 1],
      sol: "$J=K=1$ is the toggle state (A). An $n$-stage ripple counter divides by $2^n=16$ (B). XOR gives $1$ only for UNEQUAL inputs, so $1\\oplus1=0$ (C false). Both NAND and NOR are universal (D false).",
      tags: ["flip-flop","counter","logic","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-09", n: 9, lane: "atomic", sub: "term-symbol", type: "MCQ", marks: 2, diff: "apex",
      stem: "The ground-state electronic configuration of carbon is $1s^2 2s^2 2p^2$. Its ground-state term symbol in $LS$ coupling is",
      figSvg: "",
      opts: [
        "$^{1}S_0$",
        "$^{1}D_2$",
        "$^{3}P_0$",
        "$^{3}P_2$"
      ],
      ans: 2,
      sol: "Hund 1: maximum $S=1$. Hund 2: maximum $L=1$ consistent with that $\\Rightarrow{}^3P$. Hund 3: the $2p$ shell is LESS than half filled, so $J=|L-S|=0$, giving $^3P_0$. $^3P_2$ ($J=L+S$) would be right only for a MORE than half-filled shell (e.g. oxygen $2p^4\\to{}^3P_2$).",
      tags: ["hund","ls-coupling"], correctMarks: 2, wrongMarks: 0.66
    },
    {
      id: "AN2-10", n: 10, lane: "mathphys", sub: "fourier-delta", type: "MSQ", marks: 2, diff: "apex",
      stem: "Which statement(s) is/are CORRECT?",
      figSvg: "",
      opts: [
        "$\\delta(ax)=\\dfrac{1}{|a|}\\delta(x)$ for real $a\\neq 0$",
        "The Fourier series of an odd periodic function contains only sine terms",
        "$\\displaystyle\\int_{-\\infty}^{\\infty}\\delta'(x)f(x)\\,dx=f'(0)$",
        "The Fourier transform of a Gaussian of width $\\sigma$ is a Gaussian of width proportional to $\\sigma$"
      ],
      ans: [0, 1],
      sol: "Scaling identity (A) and parity of the Fourier series (B) are standard. Integrating by parts, $\\int\\delta'f=-f'(0)$ — the minus sign is the whole point (C false). The transform of a Gaussian of width $\\sigma$ has width $\\propto 1/\\sigma$: narrow in $x$ means broad in $k$ (D false).",
      tags: ["delta-function","fourier","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-11", n: 11, lane: "thermo", sub: "expansion", type: "MSQ", marks: 2, diff: "apex",
      stem: "Which statement(s) is/are CORRECT?",
      figSvg: "",
      opts: [
        "For an ideal gas the Joule–Thomson coefficient $\\mu_{JT}=(\\partial T/\\partial P)_H$ is zero",
        "Mixing two samples of the SAME ideal gas at the same $T$ and $P$ gives a positive entropy of mixing",
        "In a free (Joule) expansion of an ideal gas into vacuum, $\\Delta U=0$ and the temperature is unchanged",
        "The Joule–Thomson inversion temperature of a van der Waals gas is $a/(Rb)$"
      ],
      ans: [0, 2],
      sol: "Ideal gas: $H=H(T)$ only, so $\\mu_{JT}=0$ (A). Free expansion: no work, no heat $\\Rightarrow\\Delta U=0$, and $U=U(T)$ gives $\\Delta T=0$ (C). Mixing IDENTICAL gases gives $\\Delta S_{mix}=0$ — that is the resolution of the Gibbs paradox; positive $\\Delta S$ needs DISTINGUISHABLE species (B false). The low-pressure inversion temperature is $T_i=\\dfrac{2a}{Rb}$, twice the value quoted (D false).",
      tags: ["joule-thomson","gibbs-paradox","msq"], correctMarks: 2, wrongMarks: 0
    },
    {
      id: "AN2-12", n: 12, lane: "relativity", sub: "doppler", type: "MCQ", marks: 2, diff: "apex",
      stem: "A light source recedes radially from an observer at speed $v=0.6c$. The ratio of the observed wavelength to the emitted wavelength, $\\lambda_{obs}/\\lambda_{emit}$, is",
      figSvg: "",
      opts: [
        "$0.50$",
        "$1.25$",
        "$1.60$",
        "$2.00$"
      ],
      ans: 3,
      sol: "Longitudinal relativistic Doppler for recession: $\\dfrac{\\lambda_{obs}}{\\lambda_{emit}}=\\sqrt{\\dfrac{1+\\beta}{1-\\beta}}=\\sqrt{\\dfrac{1.6}{0.4}}=2.00$. Traps: $1.25$ is $\\gamma$ (transverse Doppler only); $1.60$ is the non-relativistic $1+\\beta$; $0.50$ is the blueshift (approach) answer.",
      tags: ["doppler","special-relativity"], correctMarks: 2, wrongMarks: 0.66
    }
  ]
};
