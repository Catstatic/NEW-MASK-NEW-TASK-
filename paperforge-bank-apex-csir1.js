/* APEX CSIR I - pf-apex-csir-1 - CSIR-NET sting (Part B + Part C - 12 Q) */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-csir-1"] = {
  "id": "pf-apex-csir-1",
  "label": "APEX CSIR I - CSIR-NET sting (Part B + Part C - 12 Q)",
  "series": "APEX-CSIR",
  "stage": "C1",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "First CSIR-NATIVE apex bank. Genuine CSIR-NET Physical Sciences format: every item is a four-option single-correct MCQ, no NAT and no MSQ. Part B scores +3.5/-0.875 and Part C +5/-1.25, with CSIR-style attempt caps. AI-generated practice, not a past paper.",
  "durationSec": 3300,
  "totalQ": 12,
  "maxScore": 37.5,
  "figCount": 0,
  "partCounts": {
    "B": 6,
    "C": 6
  },
  "limits": {
    "B": {
      "max": 5
    },
    "C": {
      "max": 4
    }
  },
  "typeTally": {
    "MCQ": 12
  },
  "questions": [
    {
      "id": "AC1-01",
      "n": 1,
      "part": "B",
      "lane": "quantum",
      "sub": "delta perturbation at the centre of an infinite well",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A particle is in an infinite square well of width $L$ occupying $0\\le x\\le L$. A weak perturbation $V'(x)=\\alpha\\,\\delta\\!\\left(x-\\tfrac{L}{2}\\right)$ with $\\alpha>0$ is switched on. The first-order correction to the energy of the $n$-th level is",
      "figSvg": "",
      "opts": [
        "$\\dfrac{2\\alpha}{L}$ for every $n$",
        "$\\dfrac{2\\alpha}{L}$ for odd $n$ and $0$ for even $n$",
        "$\\dfrac{\\alpha}{L}$ for every $n$",
        "$0$ for odd $n$ and $\\dfrac{2\\alpha}{L}$ for even $n$"
      ],
      "ans": 1,
      "sol": "First-order perturbation theory gives $E_n^{(1)}=\\langle n|V'|n\\rangle=\\alpha|\\psi_n(L/2)|^2$ because the delta function simply evaluates the integrand at $x=L/2$. With $\\psi_n(x)=\\sqrt{2/L}\\,\\sin(n\\pi x/L)$ we get $|\\psi_n(L/2)|^2=\\dfrac{2}{L}\\sin^2\\!\\left(\\dfrac{n\\pi}{2}\\right)$. The sine squared equals $1$ for odd $n$ and $0$ for even $n$, so the shift is $2\\alpha/L$ for odd $n$ and exactly zero for even $n$. The physics is transparent: every even state has a NODE at the centre of the well, so it has no amplitude where the perturbation lives and cannot feel it at all. Option A is the trap - it applies the odd-$n$ result blindly to all states, which is what you get if you forget to evaluate the sine and just quote the normalisation factor $2/L$. Option C drops the factor of $2$ from the normalisation. Note that this vanishing is exact only to first order; at second order even states do shift, because the perturbation mixes them with odd states.",
      "tags": [
        "perturbation theory",
        "infinite well",
        "nodes"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-02",
      "n": 2,
      "part": "B",
      "lane": "statmech",
      "sub": "two-level occupation ratio fixing the temperature",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A system consists of $N$ non-interacting particles, each having only two accessible states of energy $0$ and $\\varepsilon>0$. At temperature $T$ the FRACTION OF ALL PARTICLES found in the upper state is $1/3$. The temperature is",
      "figSvg": "",
      "opts": [
        "$T=\\dfrac{\\varepsilon}{k_B\\ln 2}$",
        "$T=\\dfrac{\\varepsilon}{k_B\\ln 3}$",
        "$T=\\dfrac{2\\varepsilon}{k_B\\ln 3}$",
        "$T=\\dfrac{\\varepsilon}{2k_B\\ln 2}$"
      ],
      "ans": 0,
      "sol": "The single-particle partition function is $Z=1+e^{-\\varepsilon/k_BT}$, so the fraction in the upper state is $p_1=\\dfrac{e^{-\\varepsilon/k_BT}}{1+e^{-\\varepsilon/k_BT}}$. Setting $p_1=1/3$ gives $3e^{-\\varepsilon/k_BT}=1+e^{-\\varepsilon/k_BT}$, hence $e^{-\\varepsilon/k_BT}=\\tfrac12$ and $\\varepsilon/k_BT=\\ln 2$, so $T=\\varepsilon/(k_B\\ln 2)$. The trap is option B, and it is the single most common error on this question type: it comes from reading the given $1/3$ as the RATIO $n_1/n_0$ of upper to lower populations rather than as the fraction of the total. That reading gives $e^{-\\varepsilon/k_BT}=1/3$ and $T=\\varepsilon/(k_B\\ln 3)$. The stem says FRACTION OF ALL PARTICLES, so the denominator is $n_0+n_1$, not $n_0$. A useful sanity check: $p_1$ can never exceed $1/2$ for a two-level system at positive temperature, and $1/3$ is comfortably below that ceiling.",
      "tags": [
        "Boltzmann factor",
        "two-level system",
        "population fraction"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-03",
      "n": 3,
      "part": "B",
      "lane": "nuclear",
      "sub": "parallel decay channels and branching ratio",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A radioactive nuclide decays through two independent channels. Its PARTIAL half-life for $\\beta$-emission alone is $10$ minutes and its partial half-life for $\\alpha$-emission alone is $20$ minutes. The observed half-life of the nuclide and the fraction of decays that proceed by $\\beta$-emission are, respectively,",
      "figSvg": "",
      "opts": [
        "$6.67$ min and $1/3$",
        "$15$ min and $2/3$",
        "$30$ min and $1/2$",
        "$6.67$ min and $2/3$"
      ],
      "ans": 3,
      "sol": "Decay constants ADD for parallel channels, half-lives do not. With $\\lambda_\\beta=\\ln 2/10$ and $\\lambda_\\alpha=\\ln 2/20$ per minute, the total is $\\lambda=\\lambda_\\beta+\\lambda_\\alpha=\\ln 2\\left(\\tfrac{1}{10}+\\tfrac{1}{20}\\right)=\\dfrac{3\\ln 2}{20}$, so $T_{1/2}=\\ln 2/\\lambda=20/3=6.67$ minutes. Note this is SHORTER than either partial half-life, which it must be - opening a second decay route can only make the nuclide die faster. The branching fraction is $\\lambda_\\beta/\\lambda=\\dfrac{1/10}{3/20}=\\dfrac{2}{3}$. Option B is the trap of averaging the two half-lives, option C of adding them; both give an answer longer than $10$ minutes and are killed instantly by the sanity check above. Option A inverts the branching ratio: the FASTER channel (shorter partial half-life, larger $\\lambda$) must carry the LARGER share of the decays, not the smaller.",
      "tags": [
        "radioactive decay",
        "branching ratio",
        "partial half-life"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-04",
      "n": 4,
      "part": "B",
      "lane": "em",
      "sub": "characteristic impedance of an air-filled coaxial line",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "An air-filled coaxial cable has inner conductor radius $a$ and outer conductor radius $b$ with $b/a=3$. Taking the impedance of free space as $\\eta_0=376.7\\,\\Omega$, the characteristic impedance of the line is closest to",
      "figSvg": "",
      "opts": [
        "$28.6\\,\\Omega$",
        "$132\\,\\Omega$",
        "$65.9\\,\\Omega$",
        "$50.0\\,\\Omega$"
      ],
      "ans": 2,
      "sol": "For a coaxial line the per-unit-length inductance and capacitance are $L'=\\dfrac{\\mu_0}{2\\pi}\\ln(b/a)$ and $C'=\\dfrac{2\\pi\\epsilon_0}{\\ln(b/a)}$, so $Z_0=\\sqrt{L'/C'}=\\dfrac{1}{2\\pi}\\sqrt{\\dfrac{\\mu_0}{\\epsilon_0}}\\,\\ln\\!\\left(\\dfrac{b}{a}\\right)=\\dfrac{\\eta_0}{2\\pi}\\ln\\!\\left(\\dfrac{b}{a}\\right)$. Numerically $\\eta_0/2\\pi=59.96\\,\\Omega$ and $\\ln 3=1.0986$, giving $Z_0=65.9\\,\\Omega$. Option A is the logarithm trap - using $\\log_{10}3=0.477$ instead of the natural logarithm scales the answer down by $\\ln 10=2.303$ and yields $28.6\\,\\Omega$. Option B drops the factor of $2$ and uses $\\eta_0/\\pi$. Option D is pure recognition bait: $50\\,\\Omega$ is the industry-standard cable impedance and is therefore the most tempting number on the page, but it corresponds to $b/a=2.30$, not $3$. Observe also that $Z_0$ depends only on the RATIO $b/a$, never on the absolute radii, and that the phase velocity $1/\\sqrt{L'C'}=c$ is independent of geometry entirely.",
      "tags": [
        "coaxial line",
        "characteristic impedance",
        "transmission line"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-05",
      "n": 5,
      "part": "B",
      "lane": "relativity",
      "sub": "relativistic Doppler shift of a receding source",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A distant galaxy recedes from the Earth at $\\beta=v/c=0.6$. A spectral line emitted with rest wavelength $\\lambda_0$ is observed on Earth at wavelength $\\lambda$. The ratio $\\lambda/\\lambda_0$ is",
      "figSvg": "",
      "opts": [
        "$2.00$",
        "$1.25$",
        "$0.50$",
        "$1.60$"
      ],
      "ans": 0,
      "sol": "The longitudinal relativistic Doppler formula for a RECEDING source is $\\dfrac{\\lambda}{\\lambda_0}=\\sqrt{\\dfrac{1+\\beta}{1-\\beta}}$. With $\\beta=0.6$ this is $\\sqrt{1.6/0.4}=\\sqrt{4}=2.00$, a redshift $z=\\lambda/\\lambda_0-1=1$. Every distractor is a specific error. Option B is $\\gamma=1/\\sqrt{1-\\beta^2}=1.25$, the answer you get by applying time dilation to the emitted period and forgetting that the source also moves further away between successive wavefronts - the classical recession factor and the dilation factor BOTH contribute. Option C is $\\sqrt{(1-\\beta)/(1+\\beta)}=0.5$, the same formula with the sign of $\\beta$ flipped, i.e. an APPROACHING source; recession must lengthen the wavelength, so any answer below $1$ is wrong on inspection. Option D is the non-relativistic result $1+\\beta=1.6$, which is the leading behaviour but misses the $\\gamma$ correction that matters at $\\beta=0.6$.",
      "tags": [
        "relativistic Doppler",
        "redshift",
        "longitudinal"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-06",
      "n": 6,
      "part": "B",
      "lane": "thermo",
      "sub": "Clausius-Clapeyron shift of a boiling point",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "Water boils at $100\\,{}^\\circ\\mathrm{C}$ under $1$ atm. Its enthalpy of vaporisation is $40.65\\,\\mathrm{kJ\\,mol^{-1}}$ and may be treated as constant; the vapour behaves ideally and the liquid volume is negligible. The boiling point at $0.5$ atm is closest to",
      "figSvg": "",
      "opts": [
        "$50.0\\,{}^\\circ\\mathrm{C}$",
        "$120.8\\,{}^\\circ\\mathrm{C}$",
        "$88.9\\,{}^\\circ\\mathrm{C}$",
        "$81.3\\,{}^\\circ\\mathrm{C}$"
      ],
      "ans": 3,
      "sol": "The integrated Clausius-Clapeyron relation is $\\ln\\!\\dfrac{P_2}{P_1}=-\\dfrac{\\Delta H_{\\mathrm{vap}}}{R}\\left(\\dfrac{1}{T_2}-\\dfrac{1}{T_1}\\right)$. Rearranging, $\\dfrac{1}{T_2}=\\dfrac{1}{T_1}+\\dfrac{R}{\\Delta H}\\ln\\!\\dfrac{P_1}{P_2}$. With $T_1=373.15\\,\\mathrm{K}$, $R/\\Delta H=8.314/40650=2.045\\times10^{-4}$ and $\\ln 2=0.6931$, $1/T_2=2.6799\\times10^{-3}+1.4175\\times10^{-4}=2.8216\\times10^{-3}$, so $T_2=354.4\\,\\mathrm{K}=81.3\\,{}^\\circ\\mathrm{C}$. Option B is the sign trap: writing $-\\ln(P_1/P_2)$ pushes the boiling point UP to $120.8\\,{}^\\circ\\mathrm{C}$, which is physically absurd - reducing the pressure must make a liquid boil at a LOWER temperature, which is why water boils below $100\\,{}^\\circ\\mathrm{C}$ on a mountain. Option A is the trap of assuming the boiling point scales linearly with pressure, halving $100\\,{}^\\circ\\mathrm{C}$; the relation is logarithmic in $P$ and reciprocal in $T$, and in any case the linear scaling would have to be applied on the KELVIN scale, never on the Celsius scale.",
      "tags": [
        "Clausius-Clapeyron",
        "phase equilibrium",
        "boiling point"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC1-07",
      "n": 7,
      "part": "C",
      "lane": "quantum",
      "sub": "attractive delta well under a doubled coupling",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A particle of mass $m$ moves in one dimension in the attractive potential $V(x)=-\\alpha\\,\\delta(x)$ with $\\alpha>0$. For a certain $\\alpha$ the binding energy of the system is measured to be $3.0\\,\\mathrm{eV}$. The strength is now doubled to $2\\alpha$, all else unchanged. The new binding energy and the total number of bound states are, respectively,",
      "figSvg": "",
      "opts": [
        "$6.0\\,\\mathrm{eV}$ and one bound state",
        "$12.0\\,\\mathrm{eV}$ and two bound states",
        "$12.0\\,\\mathrm{eV}$ and one bound state",
        "$6.0\\,\\mathrm{eV}$ and two bound states"
      ],
      "ans": 2,
      "sol": "Matching the discontinuity in $\\psi'$ across the delta function, $\\psi'(0^+)-\\psi'(0^-)=-\\dfrac{2m\\alpha}{\\hbar^2}\\psi(0)$, gives the unique bound state $\\psi(x)=\\sqrt{\\kappa}\\,e^{-\\kappa|x|}$ with $\\kappa=m\\alpha/\\hbar^2$ and energy $E=-\\dfrac{\\hbar^2\\kappa^2}{2m}=-\\dfrac{m\\alpha^2}{2\\hbar^2}$. The binding energy is therefore QUADRATIC in the coupling: doubling $\\alpha$ multiplies it by four, so $3.0\\,\\mathrm{eV}$ becomes $12.0\\,\\mathrm{eV}$. Options A and D carry the linear-scaling error, which is the dominant mistake here. The second half of the question is the deeper trap. A one-dimensional delta well supports EXACTLY ONE bound state no matter how strong it is made, because the derivation above yields a single value of $\\kappa$; deepening the well pulls that one level further down but never manufactures a second. Intuition drawn from the finite square well - where new levels appear as the well deepens - is misleading, because the delta well has zero width and so admits only one node-free solution. Note also that in one dimension ANY attractive potential, however weak, binds at least one state.",
      "tags": [
        "delta potential",
        "bound state",
        "scaling"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC1-08",
      "n": 8,
      "part": "C",
      "lane": "statmech",
      "sub": "Schottky anomaly peak temperature",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A solid contains non-interacting magnetic impurities, each behaving as a two-level system with an energy gap $\\varepsilon$ such that $\\varepsilon/k_B=100\\,\\mathrm{K}$. The impurity contribution to the heat capacity passes through a maximum (the Schottky anomaly) at a temperature closest to",
      "figSvg": "",
      "opts": [
        "$100\\,\\mathrm{K}$",
        "$41.7\\,\\mathrm{K}$",
        "$50.0\\,\\mathrm{K}$",
        "$25.0\\,\\mathrm{K}$"
      ],
      "ans": 1,
      "sol": "With $x=\\varepsilon/k_BT$ the two-level heat capacity is $C=Nk_B\\,x^2\\dfrac{e^{x}}{\\left(1+e^{x}\\right)^2}$. Maximising with respect to $x$ gives the transcendental condition $x\\tanh(x/2)=2$, whose root is $x=2.399$, i.e. $k_BT/\\varepsilon=1/2.399=0.4168$. Hence $T_{\\max}=0.4168\\times100=41.7\\,\\mathrm{K}$. Option A is the dimensional-analysis trap and by far the most attractive wrong answer: $\\varepsilon/k_B$ is the only temperature in the problem, so it looks like the natural scale, but the maximum sits at a definite NUMERICAL fraction of it, a little above $0.4$. The reason the peak falls below $\\varepsilon/k_B$ is that $C$ measures how sharply the occupation responds to temperature; once $k_BT$ approaches $\\varepsilon$ the level is already close to being equally populated, the response saturates and $C$ falls again as $1/T^2$. Both tails matter: $C$ is exponentially small as $T\\to0$ because the gap freezes the system out, and the resulting bump is the signature of ANY system with a finite level spacing and no states above it.",
      "tags": [
        "Schottky anomaly",
        "heat capacity maximum",
        "magnetic impurities"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC1-09",
      "n": 9,
      "part": "C",
      "lane": "classical",
      "sub": "amplitude resonance of a damped driven oscillator",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A damped oscillator driven by a harmonic force obeys $\\ddot{x}+\\gamma\\dot{x}+\\omega_0^2x=\\dfrac{F_0}{m}\\cos\\omega t$ with $\\omega_0=1000\\,\\mathrm{rad\\,s^{-1}}$ and $\\gamma=200\\,\\mathrm{s^{-1}}$. The driving frequency at which the STEADY-STATE AMPLITUDE is largest is closest to",
      "figSvg": "",
      "opts": [
        "$989.9\\,\\mathrm{rad\\,s^{-1}}$",
        "$1000.0\\,\\mathrm{rad\\,s^{-1}}$",
        "$995.0\\,\\mathrm{rad\\,s^{-1}}$",
        "$979.8\\,\\mathrm{rad\\,s^{-1}}$"
      ],
      "ans": 0,
      "sol": "The steady-state amplitude is $A(\\omega)=\\dfrac{F_0/m}{\\sqrt{\\left(\\omega_0^2-\\omega^2\\right)^2+\\gamma^2\\omega^2}}$. Minimising the radicand, $\\dfrac{d}{d\\omega^2}\\left[\\left(\\omega_0^2-\\omega^2\\right)^2+\\gamma^2\\omega^2\\right]=0$ gives $\\omega_r=\\sqrt{\\omega_0^2-\\gamma^2/2}=\\sqrt{10^6-2\\times10^4}=989.9\\,\\mathrm{rad\\,s^{-1}}$. This problem is built around three distinct frequencies that damping separates and that candidates routinely conflate. Option B is the undamped natural frequency $\\omega_0=1000$, the answer if damping is ignored in locating the peak. Option C is the FREE damped oscillation frequency $\\omega_d=\\sqrt{\\omega_0^2-\\gamma^2/4}=995.0$, which governs the transient ringing, not the driven response. Option D is $\\sqrt{\\omega_0^2-\\gamma^2}=979.8$, a plausible-looking but spurious combination. The ordering is always $\\omega_r<\\omega_d<\\omega_0$, and here the quality factor is $Q=\\omega_0/\\gamma=5$, high enough that all three cluster within $2\\%$ - which is exactly why the distractors are dangerous. Note that the VELOCITY amplitude peaks at $\\omega_0$ exactly, for any damping.",
      "tags": [
        "driven oscillator",
        "amplitude resonance",
        "quality factor"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC1-10",
      "n": 10,
      "part": "C",
      "lane": "solid",
      "sub": "carrier density from a Hall measurement",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A rectangular semiconductor slab of thickness $0.5\\,\\mathrm{mm}$ (measured along the magnetic field) carries a current of $5.0\\,\\mathrm{mA}$. A magnetic field of $0.4\\,\\mathrm{T}$ is applied perpendicular to the current, and a Hall voltage of $2.0\\,\\mathrm{mV}$ is measured. Assuming a single carrier type, the carrier density is closest to",
      "figSvg": "",
      "opts": [
        "$6.2\\times10^{18}\\,\\mathrm{m^{-3}}$",
        "$2.5\\times10^{22}\\,\\mathrm{m^{-3}}$",
        "$1.25\\times10^{25}\\,\\mathrm{m^{-3}}$",
        "$1.25\\times10^{22}\\,\\mathrm{m^{-3}}$"
      ],
      "ans": 3,
      "sol": "In steady state the Lorentz force on the carriers is balanced by the transverse electric field, giving the Hall voltage $V_H=\\dfrac{IB}{n\\,e\\,t}$ where $t$ is the slab dimension ALONG the field. Solving, $n=\\dfrac{IB}{e\\,t\\,V_H}=\\dfrac{(5.0\\times10^{-3})(0.4)}{(1.602\\times10^{-19})(0.5\\times10^{-3})(2.0\\times10^{-3})}=1.25\\times10^{22}\\,\\mathrm{m^{-3}}$. Option A is the trap of omitting the thickness altogether, which not only changes the number but leaves the expression with the wrong dimensions - a units check kills it immediately. Option B is a stray factor of two, the usual result of confusing the slab thickness with its width. Option C mishandles the millimetre-to-metre conversion by three orders. The structural point worth remembering is that $V_H$ is inversely proportional to $t$ but INDEPENDENT of the length and width of the sample, which is why Hall bars are made thin: a thinner slab gives a larger signal. The sign of $V_H$, not its magnitude, is what distinguishes electron from hole conduction.",
      "tags": [
        "Hall effect",
        "carrier density",
        "Hall voltage"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC1-11",
      "n": 11,
      "part": "C",
      "lane": "atomic",
      "sub": "rotational Raman versus infrared line spacing",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "The rotational constant of a diatomic molecule is $B=10.59\\,\\mathrm{cm^{-1}}$. In its PURE ROTATIONAL RAMAN spectrum, the spacing between adjacent Stokes lines and the shift of the FIRST Stokes line from the Rayleigh line are, respectively,",
      "figSvg": "",
      "opts": [
        "$21.18\\,\\mathrm{cm^{-1}}$ and $42.36\\,\\mathrm{cm^{-1}}$",
        "$42.36\\,\\mathrm{cm^{-1}}$ and $63.54\\,\\mathrm{cm^{-1}}$",
        "$42.36\\,\\mathrm{cm^{-1}}$ and $21.18\\,\\mathrm{cm^{-1}}$",
        "$21.18\\,\\mathrm{cm^{-1}}$ and $63.54\\,\\mathrm{cm^{-1}}$"
      ],
      "ans": 1,
      "sol": "Rotational Raman scattering is a TWO-PHOTON process, so its selection rule is $\\Delta J=\\pm2$, not the $\\Delta J=\\pm1$ of one-photon infrared absorption. With term values $F(J)=BJ(J+1)$, the Stokes shift for $J\\to J+2$ is $F(J+2)-F(J)=B(4J+6)$. Putting $J=0,1,2,\\dots$ gives shifts $6B,10B,14B,\\dots$: the first Stokes line sits at $6B=63.54\\,\\mathrm{cm^{-1}}$ from the Rayleigh line and successive lines are separated by $4B=42.36\\,\\mathrm{cm^{-1}}$. Option A is the central trap - it quotes the INFRARED spacing $2B=21.18\\,\\mathrm{cm^{-1}}$, correct for $\\Delta J=\\pm1$ but wrong for Raman, and is chosen by anyone who does not notice the change of selection rule. Option C gets the spacing right but places the first line at $2B$, forgetting the $6B$ gap that opens up because $J=0\\to2$ skips a level. That larger initial gap is the visual signature of a rotational Raman spectrum. Note that Raman activity requires an anisotropic POLARISABILITY, so homonuclear molecules such as $\\mathrm{N_2}$ and $\\mathrm{O_2}$ - infrared-inactive because they have no dipole moment - do show rotational Raman spectra.",
      "tags": [
        "rotational Raman",
        "selection rules",
        "Stokes lines"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC1-12",
      "n": 12,
      "part": "C",
      "lane": "mathphys",
      "sub": "contour integration with a second-order pole",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Evaluate $\\displaystyle I=\\int_0^{\\infty}\\frac{dx}{\\left(x^2+a^2\\right)^2}$ for $a=2$.",
      "figSvg": "",
      "opts": [
        "$\\dfrac{\\pi}{16}$",
        "$\\dfrac{\\pi}{8}$",
        "$\\dfrac{\\pi}{32}$",
        "$\\dfrac{\\pi}{64}$"
      ],
      "ans": 2,
      "sol": "The integrand is even, so $I=\\dfrac12\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{\\left(x^2+a^2\\right)^2}$. Close the contour in the upper half plane, where the only singularity is a DOUBLE pole at $z=ia$. For a second-order pole the residue requires a derivative: $\\mathrm{Res}=\\lim_{z\\to ia}\\dfrac{d}{dz}\\left[\\dfrac{(z-ia)^2}{(z-ia)^2(z+ia)^2}\\right]=\\lim_{z\\to ia}\\dfrac{-2}{(z+ia)^3}=\\dfrac{-2}{-8ia^3}=\\dfrac{1}{4ia^3}$. Then $\\int_{-\\infty}^{\\infty}=2\\pi i\\cdot\\dfrac{1}{4ia^3}=\\dfrac{\\pi}{2a^3}$ and $I=\\dfrac{\\pi}{4a^3}$. With $a=2$, $I=\\pi/32\\approx0.0982$. Option A is the trap of forgetting the factor of one half that converts the full line to the half line - the single most common slip in this family. Option B is $\\pi/(4a)$, the answer to the DIFFERENT integral $\\int_0^{\\infty}dx/(x^2+a^2)$, which has only a simple pole; quoting it means the squared denominator was never noticed. A fast dimensional check settles the matter: the integrand scales as $a^{-4}$ and $dx$ as $a$, so $I$ must go as $a^{-3}$, which immediately rules out any answer linear in $1/a$.",
      "tags": [
        "contour integration",
        "double pole",
        "residue theorem"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    }
  ]
};
