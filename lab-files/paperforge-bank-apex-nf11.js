window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-11"] = {
  "id": "pf-apex-nf-11",
  "label": "APEX TEXT XI — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N11",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 11, weighted to the lightest lanes: relativity x3, thermodynamics and statistical mechanics x2 each, atomic x2. Inelastic mass creation, rapidity, adiabatic compression, a second-law audit, negative temperature, degeneracy weighting, the normal Zeeman condition, Duane-Hunt, Hall density, the Abbe limit and Laplace pairs. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 4,
    "MCQ": 5,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN11-01",
      "lane": "relativity",
      "sub": "relativistic-collision",
      "type": "NAT",
      "stem": "Two identical particles, each of rest energy $mc^{2}=500\\,\\mathrm{MeV}$, approach each other with equal and opposite speeds $0.600c$ in the laboratory. They collide and stick together, forming a single composite particle. The rest energy of that composite, in MeV, is",
      "opts": [],
      "ans": "1240 to 1260",
      "sol": "The laboratory is already the centre-of-momentum frame, so the composite is created at REST and its rest energy equals the total energy available. Each incoming particle has $\\gamma=\\dfrac{1}{\\sqrt{1-0.36}}=1.25$, hence energy $\\gamma mc^{2}=625\\,\\mathrm{MeV}$, and the total is $1250\\,\\mathrm{MeV}$. The instructive part is the bookkeeping: the composite's rest mass is $1250$ rather than $2\\times500=1000$, so $250\\,\\mathrm{MeV}$ of kinetic energy has been converted into REST MASS. Mass is not conserved in relativity; energy and momentum are. The trap is answering $1000\\,\\mathrm{MeV}$ by adding rest masses, which would be the Newtonian bookkeeping and would violate energy conservation outright.",
      "tags": [
        "inelastic collision",
        "invariant mass",
        "mass-energy conversion"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-02",
      "lane": "relativity",
      "sub": "relativistic-momentum",
      "type": "MCQ",
      "stem": "A particle of rest mass $m$ has momentum $p=mc$. Its total energy and speed are",
      "opts": [
        "$E=mc^{2}$ and $v=c$",
        "$E=\\sqrt{2}\\,mc^{2}$ and $v=c/\\sqrt{2}$",
        "$E=\\sqrt{2}\\,mc^{2}$ and $v=c/2$",
        "$E=2mc^{2}$ and $v=c/2$"
      ],
      "ans": 1,
      "sol": "From $E^{2}=p^{2}c^{2}+m^{2}c^{4}$ with $p=mc$, $E^{2}=m^{2}c^{4}+m^{2}c^{4}=2m^{2}c^{4}$, so $E=\\sqrt{2}\\,mc^{2}$ and therefore $\\gamma=\\sqrt{2}$. The speed follows from $\\dfrac{v}{c}=\\dfrac{pc}{E}=\\dfrac{mc^{2}}{\\sqrt{2}\\,mc^{2}}=\\dfrac{1}{\\sqrt{2}}=0.707$. The relation $v/c=pc/E$ is worth committing to memory - it is the quickest route from the energy-momentum pair to the speed, and it makes the ultra-relativistic limit $v\\to c$ as $E\\to pc$ obvious. Option D applies the Newtonian $p=mv$, which would give $v=c$ here and is exactly the error the relativistic formula exists to prevent; option C pairs the right energy with that wrong speed.",
      "tags": [
        "energy-momentum relation",
        "relativistic speed",
        "invariant"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN11-03",
      "lane": "relativity",
      "sub": "rapidity",
      "type": "MSQ",
      "stem": "The rapidity $\\phi$ of a boost is defined by $\\tanh\\phi=v/c$. Which statement(s) is/are CORRECT?",
      "opts": [
        "Rapidities of collinear boosts ADD, unlike velocities",
        "For small speeds $\\phi\\approx v/c$, and the maximum possible rapidity is $\\phi=1$, corresponding to $v=c$",
        "A Lorentz boost written in terms of $\\phi$ has the form of a hyperbolic rotation, with $\\gamma=\\cosh\\phi$ and $\\gamma\\beta=\\sinh\\phi$",
        "The relativistic velocity-addition formula follows from the identity for $\\tanh(\\phi_1+\\phi_2)$"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A, C and D are the point of the variable: because $\\gamma=\\cosh\\phi$ and $\\gamma\\beta=\\sinh\\phi$, the boost matrix is literally a rotation through an imaginary angle, and successive collinear boosts compose by simple addition of $\\phi$. Expanding $\\tanh(\\phi_1+\\phi_2)=\\dfrac{\\tanh\\phi_1+\\tanh\\phi_2}{1+\\tanh\\phi_1\\tanh\\phi_2}$ reproduces $\\dfrac{v_1+v_2}{1+v_1v_2/c^{2}}$ immediately, giving D. B is the trap. The small-speed limit is right, but the bound is wrong: $\\tanh\\phi\\to1$ only as $\\phi\\to\\infty$, so rapidity is UNBOUNDED. That is precisely why it adds without limit while velocity saturates at $c$ - a particle accelerated at a constant proper rate gains rapidity linearly with its own proper time, forever.",
      "tags": [
        "rapidity",
        "velocity addition",
        "hyperbolic rotation"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-04",
      "lane": "thermo",
      "sub": "adiabatic-process",
      "type": "NAT",
      "stem": "A fixed quantity of ideal monatomic gas ($\\gamma=5/3$) initially at $T_1=300\\,\\mathrm{K}$ is compressed REVERSIBLY and adiabatically to one eighth of its original volume. The final temperature, in kelvin, is",
      "opts": [],
      "ans": "1180 to 1220",
      "sol": "For a reversible adiabat $TV^{\\gamma-1}$ is constant, so $T_2=T_1\\left(\\dfrac{V_1}{V_2}\\right)^{\\gamma-1}=300\\times8^{2/3}$. Since $8^{2/3}=\\left(8^{1/3}\\right)^{2}=2^{2}=4$, the final temperature is $T_2=1200\\,\\mathrm{K}$. Two traps: using $\\gamma$ instead of $\\gamma-1$ in the exponent gives $300\\times8^{5/3}=9600\\,\\mathrm{K}$; and applying $PV^{\\gamma}$ directly to temperatures confuses the two adiabatic relations. Remember they are not independent - $PV^{\\gamma}=\\mathrm{const}$ and $TV^{\\gamma-1}=\\mathrm{const}$ differ only by the ideal gas law. Physically the compression does work on the gas with no heat escaping, so all of it goes into internal energy; this is the same effect that heats a bicycle pump and ignites the charge in a diesel engine.",
      "tags": [
        "adiabatic compression",
        "gamma exponent",
        "ideal gas"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-05",
      "lane": "thermo",
      "sub": "heat-engine-efficiency",
      "type": "MCQ",
      "stem": "An inventor claims a heat engine that takes in $1000\\,\\mathrm{J}$ per cycle from a reservoir at $500\\,\\mathrm{K}$, rejects $550\\,\\mathrm{J}$ to a reservoir at $300\\,\\mathrm{K}$, and returns to its initial state. The claim is",
      "opts": [
        "valid, since energy is conserved and the efficiency is below $100\\%$",
        "invalid, because it violates the first law of thermodynamics",
        "valid, and the engine is in fact reversible",
        "invalid, because the claimed efficiency of $45\\%$ exceeds the Carnot limit of $40\\%$"
      ],
      "ans": 3,
      "sol": "Energy is conserved - the engine delivers $W=1000-550=450\\,\\mathrm{J}$ - so the first law is satisfied and B fails. The claimed efficiency is $\\eta=\\dfrac{450}{1000}=45\\%$, but the Carnot bound for these reservoirs is $\\eta_{\\max}=1-\\dfrac{300}{500}=40\\%$. Exceeding it violates the SECOND law. The entropy audit makes the failure explicit: the hot reservoir loses $\\dfrac{1000}{500}=2.00\\,\\mathrm{J\\,K^{-1}}$ while the cold one gains only $\\dfrac{550}{300}=1.83\\,\\mathrm{J\\,K^{-1}}$, and since the engine itself is unchanged over a cycle the total entropy would DECREASE by $0.17\\,\\mathrm{J\\,K^{-1}}$ - impossible. A reversible engine would have to reject exactly $600\\,\\mathrm{J}$, which is why C is wrong too.",
      "tags": [
        "Carnot limit",
        "second law",
        "entropy audit"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN11-06",
      "lane": "statmech",
      "sub": "negative-temperature",
      "type": "MSQ",
      "stem": "A system of $N$ non-interacting spins in a magnetic field has a bounded energy spectrum, and can be prepared with population inversion. Which statement(s) about the resulting NEGATIVE absolute temperature is/are CORRECT?",
      "opts": [
        "A negative temperature is colder than absolute zero, being below $0\\,\\mathrm{K}$ on the thermodynamic scale",
        "Negative temperatures are possible only for systems whose energy spectrum is bounded ABOVE",
        "$1/T=\\partial S/\\partial E$ becomes negative when the entropy DECREASES with increasing energy, which happens past half inversion",
        "A system at negative temperature will give up heat to any system at a positive temperature when the two are placed in contact"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "The correct definition is $\\dfrac{1}{T}=\\dfrac{\\partial S}{\\partial E}$. Adding energy to an ordinary system raises its entropy, so $T>0$; but a spin system saturates, and beyond half inversion further energy REDUCES the number of accessible arrangements, making the derivative negative, so C holds. That requires a ceiling on the energy, which is why B holds - a free particle with unbounded kinetic energy can never reach it. D follows from the same definition: heat flows from the system with the smaller $\\partial S/\\partial E$, and a negative value is smaller than any positive one. A is the trap, and it inverts the ordering. Negative temperatures are HOTTER than any positive temperature, not colder; the natural monotonic variable is $-1/T$, which runs smoothly from cold through $+\\infty$, past the discontinuity, to negative $T$ at the hot extreme.",
      "tags": [
        "negative temperature",
        "population inversion",
        "bounded spectrum"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-07",
      "lane": "statmech",
      "sub": "gibbs-distribution",
      "type": "NAT",
      "stem": "A two-level system has a ground state of energy $0$ with degeneracy $1$ and an excited state of energy $\\varepsilon$ with degeneracy $3$. At a temperature such that $k_BT=\\varepsilon$, the probability of finding the system in the EXCITED state (three decimal places) is",
      "opts": [],
      "ans": "0.500 to 0.560",
      "sol": "Degeneracies enter the Boltzmann weights as multiplicities: $Z=1+3e^{-\\varepsilon/k_BT}$. At $k_BT=\\varepsilon$ this is $Z=1+3e^{-1}=1+3(0.3679)=2.1036$, and the excited-state probability is $P=\\dfrac{3e^{-1}}{Z}=\\dfrac{1.1036}{2.1036}=0.525$. Note the excited state is MORE likely than the ground state despite costing energy, because it offers three times as many microstates - entropy beating energy, the same competition that underlies free-energy minimisation. Traps: omitting the degeneracy gives $e^{-1}/(1+e^{-1})=0.269$, and inverting the ratio gives the ground-state probability $0.475$.",
      "tags": [
        "Boltzmann factor",
        "degeneracy",
        "partition function"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-08",
      "lane": "atomic",
      "sub": "zeeman-splitting",
      "type": "MCQ",
      "stem": "The NORMAL Zeeman effect is observed as a three-line pattern. It occurs for transitions between terms in which",
      "opts": [
        "the total spin is zero, $S=0$, so that $g_J=1$ for every level involved",
        "the orbital angular momentum vanishes, $L=0$, leaving only spin magnetism",
        "the magnetic field is strong enough to decouple $\\mathbf{L}$ from $\\mathbf{S}$",
        "the nuclear magnetic moment is negligible compared with the electronic one"
      ],
      "ans": 0,
      "sol": "With $S=0$ the total angular momentum is purely orbital, $J=L$, and the Lande factor collapses to $g_J=1$ for every level. All sublevels of every term then shift by the same unit $\\mu_BB$ per unit $m$, so the many possible transitions pile up into just three observed frequencies - $\\nu_0$ and $\\nu_0\\pm\\mu_BB/h$ - as in the singlet lines of calcium or cadmium. Any level with $S\\neq0$ has $g_J\\neq1$, the shifts no longer coincide and the pattern becomes ANOMALOUS, which is the general case. Option B is the opposite condition and would give a pure spin doublet, not a triplet. Option C describes the Paschen-Back regime, which mimics the normal pattern but only at very high field. Option D is true of ordinary atoms but is about HYPERFINE structure, three orders of magnitude smaller, and has nothing to do with the Zeeman pattern.",
      "tags": [
        "normal Zeeman effect",
        "singlet terms",
        "Lande factor"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN11-09",
      "lane": "atomic",
      "sub": "x-ray-spectra",
      "type": "MSQ",
      "stem": "An X-ray tube accelerates electrons through a potential difference $V$ onto a metal target. Which statement(s) about the emitted spectrum is/are CORRECT?",
      "opts": [
        "The continuous bremsstrahlung has a sharp SHORT-wavelength cutoff at $\\lambda_{\\min}=hc/eV$, independent of the target material",
        "The characteristic line energies depend on the target element, not on the accelerating voltage",
        "Raising $V$ shifts the characteristic lines to higher energy",
        "Characteristic lines appear only once $eV$ exceeds the binding energy of the relevant inner shell"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "A is the Duane-Hunt limit: the most energetic photon possible is produced when a single electron gives up ALL its kinetic energy in one braking event, so $h\\nu_{\\max}=eV$ regardless of what the target is made of - which is how $h/e$ can be measured with an X-ray tube. B and D describe the characteristic lines, which come from an inner-shell vacancy being filled: their energies are set by the target's level structure through Moseley's law, and they cannot appear at all until the beam can create the vacancy in the first place. C is the trap, and it confuses the two components. Increasing $V$ extends the continuum to shorter wavelengths and makes the lines more intense, but their POSITIONS are fixed by the atom - a copper target emits $K_\\alpha$ at $8.05\\,\\mathrm{keV}$ whether the tube runs at $20$ or $50\\,\\mathrm{kV}$.",
      "tags": [
        "bremsstrahlung",
        "Duane-Hunt limit",
        "characteristic X-rays"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-10",
      "lane": "solid",
      "sub": "hall-coefficient",
      "type": "NAT",
      "stem": "A metal slab of thickness $t=0.50\\,\\mathrm{mm}$ carries a current $I=5.0\\,\\mathrm{A}$ in a perpendicular magnetic field $B=0.40\\,\\mathrm{T}$. The measured Hall voltage is $V_H=1.2\\,\\mu\\mathrm{V}$. Using $V_H=\\dfrac{IB}{nqt}$ with $q=1.602\\times10^{-19}\\,\\mathrm{C}$, the carrier density $n$, in units of $10^{28}\\,\\mathrm{m^{-3}}$, is",
      "opts": [],
      "ans": "2.00 to 2.16",
      "sol": "Rearranging, $n=\\dfrac{IB}{qtV_H}=\\dfrac{(5.0)(0.40)}{(1.602\\times10^{-19})(0.50\\times10^{-3})(1.2\\times10^{-6})}$. The numerator is $IB=(5.0)(0.40)=2.0$. The denominator is $qtV_H=(1.602\\times10^{-19})(0.50\\times10^{-3})(1.2\\times10^{-6})=9.612\\times10^{-29}$. Hence $n=\\dfrac{2.0}{9.612\\times10^{-29}}=2.08\\times10^{28}\\,\\mathrm{m^{-3}}$, that is $2.08$ in the requested units of $10^{28}\\,\\mathrm{m^{-3}}$ - a typical metallic carrier density of roughly one electron per atom. Traps: leaving $t$ in millimetres inflates $n$ by $10^{3}$, and forgetting to convert microvolts costs a factor $10^{6}$. The sign of $V_H$ carries real physics - it reveals whether the carriers are electrons or holes, and a POSITIVE Hall coefficient in metals such as beryllium and aluminium was an early puzzle resolved only by band theory.",
      "tags": [
        "Hall effect",
        "carrier density",
        "unit conversion"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN11-11",
      "lane": "optics",
      "sub": "abbe-limit",
      "type": "MCQ",
      "stem": "The resolving power of an optical microscope is governed by the Abbe limit $d=\\dfrac{\\lambda}{2\\,\\mathrm{NA}}$, where the numerical aperture is $\\mathrm{NA}=n\\sin\\theta$. To improve the resolution of a given objective one should",
      "opts": [
        "use a longer wavelength, since longer waves penetrate the specimen more effectively",
        "increase the working distance, which increases the collected solid angle",
        "immerse the objective in oil of high refractive index, raising $n$ and hence the numerical aperture",
        "increase the magnification of the eyepiece, since resolution scales with total magnification"
      ],
      "ans": 2,
      "sol": "Only $\\lambda$ and $\\mathrm{NA}$ appear in the limit. Since $\\sin\\theta$ cannot exceed $1$, the only way to push $\\mathrm{NA}$ beyond unity is to raise the refractive index of the medium between specimen and lens - hence oil immersion, with $n\\approx1.5$ giving $\\mathrm{NA}$ up to about $1.4$ and a resolution near $200\\,\\mathrm{nm}$ in visible light. Option D is the classic confusion of magnification with resolution: enlarging an unresolved blur produces a bigger blur, which is called empty magnification. Option B has it backwards - a longer working distance means a smaller collection angle and a WORSE numerical aperture. Option A also moves the wrong way, since $d$ is proportional to $\\lambda$; that is exactly why ultraviolet and, far more dramatically, electron microscopy achieve finer detail.",
      "tags": [
        "Abbe limit",
        "numerical aperture",
        "oil immersion"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN11-12",
      "lane": "mathphys",
      "sub": "laplace-transform",
      "type": "MCQ",
      "stem": "Using the Laplace transform to solve $\\ddot{x}+4x=0$ with the initial conditions $x(0)=2$ and $\\dot{x}(0)=0$, the transform $X(s)$ and the solution $x(t)$ are",
      "opts": [
        "$X=\\dfrac{2s}{s^{2}+4}$ and $x(t)=2\\cos2t$",
        "$X=\\dfrac{2s}{s^{2}+4}$ and $x(t)=2\\sin2t$",
        "$X=\\dfrac{2}{s^{2}+2}$ and $x(t)=2\\cos\\sqrt{2}\\,t$",
        "$X=\\dfrac{2}{s^{2}+4}$ and $x(t)=\\sin2t$"
      ],
      "ans": 0,
      "sol": "The transform of the second derivative carries the initial data: $\\mathcal{L}\\{\\ddot{x}\\}=s^{2}X-sx(0)-\\dot{x}(0)=s^{2}X-2s$. The equation becomes $s^{2}X-2s+4X=0$, so $X(s)=\\dfrac{2s}{s^{2}+4}$. Recognising the standard pair $\\dfrac{s}{s^{2}+\\omega^{2}}\\leftrightarrow\\cos\\omega t$ with $\\omega=2$ gives $x(t)=2\\cos2t$, which correctly satisfies both initial conditions. Option D drops the initial-condition terms altogether and produces a sine, which has $x(0)=0$ and is therefore inconsistent with the data. Option B pairs the right transform with the wrong inversion - $\\dfrac{\\omega}{s^{2}+\\omega^{2}}$ is the sine, and confusing the two is the commonest error in the table. Option C mistakes the natural frequency, reading $\\omega^{2}=4$ as $\\omega=\\sqrt{2}$.",
      "tags": [
        "Laplace transform",
        "initial value problem",
        "transform pairs"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
