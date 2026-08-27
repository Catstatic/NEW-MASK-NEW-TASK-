
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
SS.meta.scheme.forge = { p: 5, n: -1.25 };
SS.mocks.push({
  "id": "TF-SS-A1",
  "lane": "solidstate",
  "title": "APEX FORGE I - Absences, Zone Boundaries, Degeneracy & Order Parameters",
  "focus": [
    "crystal-structure",
    "free-electron",
    "magnetism",
    "phonons-specheat",
    "reciprocal-diffraction",
    "semiconductors",
    "superconductivity"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-SS-A1-Q01",
      "sub": "reciprocal-diffraction",
      "concept": "fcc-systematic-absences",
      "diff": "forge",
      "q": "In a powder X-ray diffraction pattern from a face-centred cubic crystal, the FIRST reflection to appear (smallest scattering angle) has Miller indices",
      "o": [
        "$\\left(111\\right)$",
        "$\\left(110\\right)$",
        "$\\left(100\\right)$",
        "$\\left(200\\right)$"
      ],
      "a": 0,
      "sol": "The fcc structure factor vanishes unless $h$, $k$ and $l$ are ALL odd or ALL even, because the four-atom basis at $\\left(0,0,0\\right)$, $\\left(\\tfrac12,\\tfrac12,0\\right)$, $\\left(\\tfrac12,0,\\tfrac12\\right)$ and $\\left(0,\\tfrac12,\\tfrac12\\right)$ produces destructive interference for mixed-parity indices. Ordering the allowed reflections by $\\sqrt{h^{2}+k^{2}+l^{2}}$ gives $\\left(111\\right)$ with $\\sqrt3$, then $\\left(200\\right)$ with $2$, then $\\left(220\\right)$ with $\\sqrt8$. Since Bragg's law puts the smallest angle at the LARGEST $d$-spacing, and $d=a/\\sqrt{h^{2}+k^{2}+l^{2}}$, the $\\left(111\\right)$ reflection comes first. Option C is the trap: $\\left(100\\right)$ has the largest spacing of any plane and would indeed be first for a SIMPLE cubic lattice, but it is systematically absent here because $1$, $0$, $0$ are of mixed parity. Option B is the first allowed reflection for a BODY-centred lattice, where the rule is instead $h+k+l$ even. Reading the absences backwards is how the lattice type is identified in practice: the sequence of observed ratios $\\sqrt3:2:\\sqrt8$ is the fingerprint of fcc, and it is what distinguishes copper from iron in a powder pattern.",
      "vfy": "fcc allowed iff h,k,l all odd or all even. Ordering by sqrt(h^2+k^2+l^2): (111)=1.732, (200)=2, (220)=2.828. d111/d200 = 2/sqrt(3) = 1.1547. sc first = (100); bcc first = (110)."
    },
    {
      "id": "TF-SS-A1-Q02",
      "sub": "crystal-structure",
      "concept": "bcc-structure-factor",
      "diff": "forge",
      "q": "For a body-centred cubic lattice with identical atoms, the structure factor for the $\\left(111\\right)$ reflection is",
      "o": [
        "$2f$",
        "$f$",
        "$0$",
        "$4f$"
      ],
      "a": 2,
      "sol": "With the two-atom basis at $\\left(0,0,0\\right)$ and $\\left(\\tfrac12,\\tfrac12,\\tfrac12\\right)$, the structure factor is $F_{hkl}=f\\left[1+e^{i\\pi\\left(h+k+l\\right)}\\right]$. This equals $2f$ when $h+k+l$ is even and exactly ZERO when $h+k+l$ is odd. For $\\left(111\\right)$ the sum is $3$, which is odd, so the reflection is systematically absent. Option A is the trap: it is the correct value for the ALLOWED bcc reflections such as $\\left(110\\right)$ or $\\left(200\\right)$, and it is what a candidate writes who recalls the formula but does not evaluate the parity. The physical picture is worth holding onto: for $h+k+l$ odd, the body-centre atom sits exactly halfway between successive $\\left(hkl\\right)$ planes of corner atoms, so it scatters exactly out of phase and cancels their contribution completely. A systematic absence is therefore not a weak reflection but a rigorously forbidden one, and its disappearance is a statement about the BASIS rather than about the underlying Bravais lattice.",
      "vfy": "F = f[1 + exp(i*pi*(h+k+l))]; h+k+l=3 odd -> F=0. Even sums give 2f. Body-centre atom scatters exactly out of phase for odd h+k+l."
    },
    {
      "id": "TF-SS-A1-Q03",
      "sub": "phonons-specheat",
      "concept": "debye-t3-dulong-petit",
      "diff": "forge",
      "q": "In the Debye model the low-temperature lattice heat capacity is $C=\\dfrac{12\\pi^{4}}{5}Nk_B\\left(T/\\Theta_D\\right)^{3}$. If a crystal is cooled from $\\Theta_D/10$ to $\\Theta_D/20$, its lattice heat capacity falls by a factor of",
      "o": [
        "$2$",
        "$8$",
        "$16$",
        "$4$"
      ],
      "a": 1,
      "sol": "In the $T^{3}$ regime the heat capacity scales as the cube of the temperature, so halving $T$ reduces $C$ by $2^{3}=8$. The arithmetic is trivial; the physics being tested is whether the stated temperatures actually lie in the $T^{3}$ regime. They do, since the Debye law holds for $T\\lesssim\\Theta_D/10$ and both temperatures satisfy that. Option A is the trap of reading the scaling as linear, which is the behaviour of the ELECTRONIC heat capacity $C_e=\\gamma T$; in a real metal the total is $C=\\gamma T+AT^{3}$, and at sufficiently low temperature the linear electronic term actually DOMINATES the cubic lattice term. That crossover is the basis of the standard experiment in which $C/T$ is plotted against $T^{2}$ to give a straight line whose intercept yields $\\gamma$ and whose slope yields $\\Theta_D$. Option C is the factor for a $T^{4}$ law, which describes the energy rather than the heat capacity of a phonon gas. At the opposite limit, $T\\gg\\Theta_D$, all modes are classically excited and $C$ saturates at the Dulong-Petit value $3Nk_B$.",
      "vfy": "C ~ T^3 so halving T divides C by 8. Prefactor 12 pi^4/5 = 233.78. Electronic term is linear in T; C/T vs T^2 plot separates them. High-T limit 3Nk (Dulong-Petit)."
    },
    {
      "id": "TF-SS-A1-Q04",
      "sub": "phonons-specheat",
      "concept": "phonon-zone-boundary-velocity",
      "diff": "forge",
      "q": "For a one-dimensional monatomic chain with dispersion $\\omega\\left(k\\right)=2\\sqrt{C/m}\\,\\left|\\sin\\left(ka/2\\right)\\right|$, the GROUP velocity at the Brillouin zone boundary $k=\\pi/a$ is",
      "o": [
        "$0$",
        "$\\sqrt{C/m}$",
        "$a\\sqrt{C/m}$",
        "$\\infty$"
      ],
      "a": 0,
      "sol": "The group velocity is $v_g=d\\omega/dk=a\\sqrt{C/m}\\,\\cos\\left(ka/2\\right)$, which sympy confirms. At $k=\\pi/a$ the cosine vanishes, so $v_g=0$: the mode at the zone boundary is a STANDING wave that transports no energy. This is the direct lattice analogue of Bragg reflection, since a wave with $k=\\pi/a$ has wavelength exactly $2a$ and is reflected by the periodic array, and the same mechanism opens electronic band gaps at zone boundaries. Option C is the trap: it is the group velocity at the ZONE CENTRE, where $\\cos\\rightarrow1$ and the dispersion becomes linear, $\\omega\\approx a\\sqrt{C/m}\\,k$, recovering ordinary sound propagation with $v_g$ equal to the phase velocity. Confusing the two limits is the intended error, and it is worth noting how differently the chain behaves at each: near $k=0$ it is an elastic continuum, while at the boundary neighbouring atoms move exactly out of phase and the group and phase velocities part company completely.",
      "vfy": "v_g = d/dk[2 sqrt(C/m) sin(ka/2)] = a sqrt(C/m) cos(ka/2). At k=pi/a: cos(pi/2)=0 -> v_g=0. At k=0: v_g = a sqrt(C/m) (sound speed). Verified with sympy."
    },
    {
      "id": "TF-SS-A1-Q05",
      "sub": "free-electron",
      "concept": "free-electron-fermi-temperature",
      "diff": "forge",
      "q": "Copper has a conduction electron density $n=8.5\\times10^{28}\\,\\mathrm{m^{-3}}$, giving a Fermi energy of $7.0\\,\\mathrm{eV}$. The corresponding Fermi temperature is closest to",
      "o": [
        "$1356\\,\\mathrm{K}$",
        "$300\\,\\mathrm{K}$",
        "$7\\,\\mathrm{K}$",
        "$8\\times10^{4}\\,\\mathrm{K}$"
      ],
      "a": 3,
      "sol": "The Fermi temperature is $T_F=E_F/k_B=\\dfrac{7.0\\times1.602\\times10^{-19}}{1.381\\times10^{-23}}=8.1\\times10^{4}\\,\\mathrm{K}$. This enormous value is the single most important number in the free-electron theory of metals, because it means that at room temperature $T/T_F\\approx0.004$: the electron gas is DEGENERATE, and only the small fraction of electrons within about $k_BT$ of the Fermi surface can be thermally excited at all. That is the resolution of the classical paradox in which equipartition predicted an electronic heat capacity of $\\tfrac32Nk_B$ that was never observed; the measured value is smaller by roughly $T/T_F$, giving the linear law $C_e=\\tfrac{\\pi^{2}}{2}Nk_B\\left(T/T_F\\right)$. Option C is the trap of quoting the NUMBER $7$ from the Fermi energy in electron-volts as though it were already a temperature, omitting the conversion entirely, and option A is copper's MELTING point, a physically meaningful temperature for the metal but an entirely different quantity. The contrast is instructive: copper melts long before its electron gas becomes classical.",
      "vfy": "T_F = 7.0*1.602e-19/1.381e-23 = 8.12e4 K. E_F from hbar^2/2m (3 pi^2 n)^(2/3) = 7.05 eV at n=8.5e28. Room T/T_F = 0.0037. Copper melting point 1358 K."
    },
    {
      "id": "TF-SS-A1-Q06",
      "sub": "semiconductors",
      "concept": "hall-coefficient-sign",
      "diff": "forge",
      "q": "A Hall measurement on a semiconductor sample returns a POSITIVE Hall coefficient $R_H=+6.25\\times10^{-4}\\,\\mathrm{m^{3}C^{-1}}$. The majority carrier density is",
      "o": [
        "$10^{22}\\,\\mathrm{m^{-3}}$ electrons",
        "$10^{22}\\,\\mathrm{m^{-3}}$ holes",
        "$10^{28}\\,\\mathrm{m^{-3}}$ holes",
        "$6.25\\times10^{-4}\\,\\mathrm{m^{-3}}$ holes"
      ],
      "a": 1,
      "sol": "For a single carrier type $R_H=1/\\left(pe\\right)$ for holes and $-1/\\left(ne\\right)$ for electrons, so a POSITIVE coefficient identifies holes as the majority carrier - the sample is p-type. The magnitude then gives $p=\\dfrac{1}{R_He}=\\dfrac{1}{6.25\\times10^{-4}\\times1.602\\times10^{-19}}=1.0\\times10^{22}\\,\\mathrm{m^{-3}}$. Option A is the trap, getting the arithmetic right while ignoring the sign, and the sign is the entire diagnostic value of the measurement: it was the Hall effect that first demonstrated positive charge carriers in solids, a result that classical free-electron theory could not accommodate and that only band theory explains, through the concept of a nearly filled band whose vacancies behave as positive particles. Option C is a metallic density, some six orders of magnitude too high for a doped semiconductor, and should be rejected on physical grounds before any calculation. A useful cross-check is that $R_H$ for a metal like copper is of order $10^{-11}\\,\\mathrm{m^{3}C^{-1}}$, seven orders smaller than the value quoted here.",
      "vfy": "R_H = +1/(pe) -> p = 1/(6.25e-4 * 1.602e-19) = 9.99e21 ~ 1e22 /m^3, holes (p-type). Cu R_H = -7.34e-11 m^3/C at n=8.5e28."
    },
    {
      "id": "TF-SS-A1-Q07",
      "sub": "semiconductors",
      "concept": "intrinsic-carrier-activation",
      "diff": "forge",
      "q": "The intrinsic carrier concentration of a semiconductor varies as $n_i\\propto T^{3/2}\\exp\\left(-E_g/2k_BT\\right)$. In an Arrhenius plot of $\\ln n_i$ against $1/T$, the slope of the (nearly) straight line gives",
      "o": [
        "$-E_g/k_B$",
        "$-2E_g/k_B$",
        "$-E_g/2k_B$",
        "$-E_g/3k_B$"
      ],
      "a": 2,
      "sol": "Taking logarithms, $\\ln n_i=\\mathrm{const}+\\tfrac32\\ln T-\\dfrac{E_g}{2k_B}\\cdot\\dfrac{1}{T}$, so the slope against $1/T$ is $-E_g/2k_B$; the $\\tfrac32\\ln T$ term varies far more slowly and merely introduces a slight curvature. Option A is the trap and it is the single most common error in semiconductor characterisation, since it yields a band gap exactly TWICE the true value. The factor of two has a clear physical origin: exciting one electron across the gap creates TWO carriers, an electron and a hole, and the mass-action law $n_ip_i=n_i^{2}$ distributes the Boltzmann factor $\\exp\\left(-E_g/k_BT\\right)$ between them. For silicon at room temperature the difference is not academic - $\\exp\\left(-E_g/2k_BT\\right)=3.9\\times10^{-10}$ while $\\exp\\left(-E_g/k_BT\\right)=1.5\\times10^{-19}$, a discrepancy of nine orders of magnitude. Note also that this analysis applies to the INTRINSIC regime; in an extrinsic sample the slope instead measures the dopant ionisation energy, which is smaller by roughly a factor of a hundred.",
      "vfy": "ln n_i = const + 1.5 ln T - (Eg/2k)(1/T) -> slope = -Eg/(2k). Si Eg=1.12 eV: exp(-Eg/2kT)=3.91e-10 vs exp(-Eg/kT)=1.53e-19 at 300 K."
    },
    {
      "id": "TF-SS-A1-Q08",
      "sub": "free-electron",
      "concept": "cyclotron-resonance-frequency",
      "diff": "forge",
      "q": "In a cyclotron resonance experiment on a semiconductor at $B=1.0\\,\\mathrm{T}$, absorption is observed at $112\\,\\mathrm{GHz}$. The effective mass of the carriers, in units of the free electron mass, is closest to",
      "o": [
        "$4.0$",
        "$0.25$",
        "$0.5$",
        "$1.0$"
      ],
      "a": 1,
      "sol": "Cyclotron resonance occurs at $\\omega_c=eB/m^{*}$, so $m^{*}=\\dfrac{eB}{2\\pi f}=\\dfrac{1.602\\times10^{-19}\\times1.0}{2\\pi\\times112\\times10^{9}}=2.28\\times10^{-31}\\,\\mathrm{kg}$, which is $0.25\\,m_e$. The quick route is to remember that a FREE electron resonates at $28.0\\,\\mathrm{GHz}$ per tesla; observing resonance at four times that frequency means the carriers are four times LIGHTER, hence $m^{*}=m_e/4$. Option A is the trap and it is the inverse error, treating the frequency ratio as directly rather than inversely proportional to mass - a heavier carrier resonates more SLOWLY. Effective masses well below $m_e$ are entirely ordinary in narrow-gap semiconductors, since $m^{*}$ measures band curvature $\\left(\\partial^{2}E/\\partial k^{2}\\right)^{-1}$ rather than any intrinsic property of the electron: gallium arsenide has $m^{*}=0.067\\,m_e$ and indium antimonide $0.014\\,m_e$. The experiment requires $\\omega_c\\tau>1$, which is why such measurements are made on pure samples at low temperature.",
      "vfy": "m* = eB/(2 pi f) = 1.602e-19/(2 pi 1.12e11) = 2.277e-31 kg = 0.250 m_e. Free electron: 27.99 GHz/T. GaAs m*=0.067 m_e, InSb 0.014 m_e."
    },
    {
      "id": "TF-SS-A1-Q09",
      "sub": "superconductivity",
      "concept": "bcs-gap-ratio",
      "diff": "forge",
      "q": "BCS theory predicts a universal ratio between the zero-temperature energy gap and the critical temperature. For a weak-coupling superconductor with $T_c=9.2\\,\\mathrm{K}$ (niobium), the predicted gap $\\Delta\\left(0\\right)$ is closest to",
      "o": [
        "$2.80\\,\\mathrm{meV}$",
        "$0.79\\,\\mathrm{meV}$",
        "$3.53\\,\\mathrm{meV}$",
        "$1.40\\,\\mathrm{meV}$"
      ],
      "a": 3,
      "sol": "The BCS weak-coupling result is $2\\Delta\\left(0\\right)=3.528\\,k_BT_c$, so $\\Delta\\left(0\\right)=1.764\\,k_BT_c=1.764\\times1.381\\times10^{-23}\\times9.2/1.602\\times10^{-19}=1.40\\,\\mathrm{meV}$. Option A is the trap and it is the FULL gap $2\\Delta\\left(0\\right)$ rather than $\\Delta\\left(0\\right)$; the factor of two is a persistent source of confusion because tunnelling spectroscopy measures the full gap $2\\Delta$ directly, as the separation between the two conductance peaks, while the pair-breaking energy quoted in theory is usually $\\Delta$. Reading which one a question asks for matters as much as the arithmetic. Option C is the dimensionless ratio $3.528$ carried across as though it were an energy in meV, a unit error. The ratio itself is the real content: it is INDEPENDENT of the material, of the Debye frequency and of the coupling strength, which is why its experimental confirmation across many elements was such strong evidence for BCS. Strong-coupling superconductors such as lead and mercury exceed it, reaching about $4.3$.",
      "vfy": "Delta(0) = 1.764 k Tc = 1.764*1.381e-23*9.2/1.602e-19 = 1.399 meV. Full gap 2Delta = 2.80 meV. BCS ratio 2Delta/kTc = 3.528 universal; Pb/Hg strong coupling ~4.3."
    },
    {
      "id": "TF-SS-A1-Q10",
      "sub": "superconductivity",
      "concept": "ginzburg-landau-kappa",
      "diff": "forge",
      "q": "A superconductor has penetration depth $\\lambda=90\\,\\mathrm{nm}$ and coherence length $\\xi=40\\,\\mathrm{nm}$. It is",
      "o": [
        "type I, since $\\kappa<1$",
        "type I, since $\\lambda>\\xi$",
        "type II, since $\\kappa>1/\\sqrt2$",
        "type II, since $\\lambda+\\xi>100\\,\\mathrm{nm}$"
      ],
      "a": 2,
      "sol": "The Ginzburg-Landau parameter is $\\kappa=\\lambda/\\xi=90/40=2.25$, which exceeds the critical value $1/\\sqrt2=0.707$, so the material is type II. The criterion is not arbitrary: it is exactly the point at which the surface energy of a normal-superconducting interface changes sign. When $\\kappa>1/\\sqrt2$ that energy is NEGATIVE, so the system gains energy by creating as much interface as possible, and the field enters as a lattice of quantised vortices each carrying one flux quantum $\\Phi_0=h/2e=2.07\\times10^{-15}\\,\\mathrm{Wb}$, producing the mixed state between $H_{c1}$ and $H_{c2}$. Option B states a true fact about this material but attaches the wrong conclusion, which makes it the most tempting distractor: $\\lambda>\\xi$ is indeed necessary, but the threshold is $\\lambda/\\xi>0.707$ rather than simply $\\lambda>\\xi$, and a material with $\\kappa=0.8$ would be type II while failing a naive reading. Option D invents a criterion with no basis, since only the RATIO is physically meaningful and no absolute length can determine the type.",
      "vfy": "kappa = 90/40 = 2.25 > 1/sqrt2 = 0.7071 -> type II. Flux quantum h/2e = 2.068e-15 Wb. Surface energy changes sign at kappa = 1/sqrt(2)."
    },
    {
      "id": "TF-SS-A1-Q11",
      "sub": "magnetism",
      "concept": "curie-weiss-theta-sign",
      "diff": "forge",
      "q": "A magnetic material obeys the Curie-Weiss law $\\chi=C/\\left(T-\\theta\\right)$ with $\\theta=-150\\,\\mathrm{K}$. This indicates",
      "o": [
        "a ferromagnet with $T_c=150\\,\\mathrm{K}$",
        "a diamagnet",
        "an ideal paramagnet with no interactions",
        "predominantly antiferromagnetic exchange interactions"
      ],
      "a": 3,
      "sol": "The sign of the Weiss constant $\\theta$ reports the sign of the exchange interaction. A POSITIVE $\\theta$ indicates ferromagnetic coupling with $\\theta\\approx T_c$, while a NEGATIVE $\\theta$ indicates antiferromagnetic coupling, and $\\theta=0$ recovers the ideal Curie law for non-interacting moments, option C. Here $\\theta=-150\\,\\mathrm{K}$ therefore signals antiferromagnetic exchange. Option A is the trap of reading only the magnitude and ignoring the minus sign - a single character that inverts the physics. Two refinements are worth carrying. First, $\\left|\\theta\\right|$ is NOT the Neel temperature: for an antiferromagnet the mean-field relation is $\\theta=-T_N$ only for the simplest two-sublattice case, and the measured ratio $\\left|\\theta\\right|/T_N$ commonly reaches five or more, with large values taken as a signature of magnetic frustration. Second, the law describes the PARAMAGNETIC phase above the ordering temperature; below it, $\\chi$ no longer follows this form at all. A diamagnet, by contrast, has a small negative and nearly temperature-independent susceptibility.",
      "vfy": "chi = C/(T-theta): theta>0 ferro (theta ~ Tc), theta<0 antiferro, theta=0 ideal Curie paramagnet. |theta|/T_N > 1 indicates frustration. Diamagnetic chi < 0 and T-independent."
    },
    {
      "id": "TF-SS-A1-Q12",
      "sub": "magnetism",
      "concept": "bloch-magnetization-law",
      "diff": "forge",
      "q": "The spontaneous magnetisation of a ferromagnet at low temperature falls off as",
      "o": [
        "$M\\left(T\\right)=M_0\\left[1-aT^{3/2}\\right]$",
        "$M\\left(T\\right)=M_0\\left[1-aT^{3}\\right]$",
        "$M\\left(T\\right)=M_0\\left[1-aT^{2}\\right]$",
        "$M\\left(T\\right)=M_0\\exp\\left(-aT\\right)$"
      ],
      "a": 0,
      "sol": "Thermal excitation of long-wavelength spin waves, or magnons, reduces the magnetisation. Magnons in a ferromagnet have a QUADRATIC dispersion $\\hbar\\omega=Dk^{2}$, quite unlike the linear dispersion of acoustic phonons, and counting thermally excited bosons with that dispersion in three dimensions gives $\\Delta M\\propto T^{3/2}$ - the Bloch law, confirmed experimentally in iron, nickel and cobalt. Option B is the trap: $T^{3}$ is the DEBYE phonon result, and it arises precisely because phonons disperse linearly. Comparing the two exponents is the cleanest way to see that the power law encodes the dispersion relation rather than the statistics, since both are bosons obeying the same Bose-Einstein distribution. Option C, a $T^{2}$ law, describes the magnetisation of a two-dimensional antiferromagnet and also appears in the electronic contribution to resistivity from electron-electron scattering. Near $T_c$ the Bloch law fails entirely and $M$ instead follows the critical form $\\left(T_c-T\\right)^{\\beta}$ with $\\beta\\approx0.36$ for the three-dimensional Heisenberg model.",
      "vfy": "Ferromagnetic magnon dispersion hbar*w = D k^2 (quadratic) -> Bloch T^(3/2) law. Phonons linear -> Debye T^3. Near Tc: M ~ (Tc-T)^beta, beta = 0.36 (3D Heisenberg)."
    }
  ]
});
