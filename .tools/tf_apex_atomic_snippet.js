
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
AM.meta.scheme.forge = { p: 5, n: -1.25 };
AM.mocks.push({
  "id": "TF-AM-A1",
  "lane": "atomic",
  "title": "APEX FORGE I - Term Symbols, Selection Rules, Anharmonicity & Resonance",
  "focus": [
    "coupling-terms",
    "fine-hyperfine",
    "laser",
    "mol-spectra",
    "nmr-esr",
    "selection-rules"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-AM-A1-Q01",
      "sub": "coupling-terms",
      "concept": "p2-term-symbols-hund",
      "diff": "forge",
      "q": "For the ground configuration $np^{2}$ (as in carbon), the Pauli-allowed terms are ${}^{1}S$, ${}^{1}D$ and ${}^{3}P$. Hund's rules place the ground state at",
      "o": [
        "${}^{3}P_{2}$",
        "${}^{1}S_{0}$",
        "${}^{1}D_{2}$",
        "${}^{3}P_{0}$"
      ],
      "a": 3,
      "sol": "Hund's first rule selects maximum spin multiplicity, which picks ${}^{3}P$ over the two singlets. The second rule selects maximum $L$ among terms of that multiplicity, but ${}^{3}P$ is the only triplet here, so it is unopposed. The third rule fixes $J$: for a shell LESS than half filled the lowest $J$ lies lowest, and $p^{2}$ holds two electrons in a shell of capacity six, so $J_{\\min}=\\left|L-S\\right|=0$ and the ground state is ${}^{3}P_{0}$. Option A is the trap, taking the HIGHEST $J$ of the correct term; that would be right for a MORE than half-filled shell such as oxygen's $p^{4}$, whose ground state is indeed ${}^{3}P_{2}$. The reversal happens because a more-than-half-filled shell is better described by holes, which reverse the sign of the spin-orbit coupling constant. A useful consistency check is the microstate count: the three terms carry $1+5+9=15$ states, exactly $\\binom{6}{2}=15$, confirming that no Pauli-allowed combination has been missed and that the excluded terms such as ${}^{3}D$ are genuinely forbidden.",
      "vfy": "p^2 terms 1S,1D,3P; degeneracies 1+5+9 = 15 = C(6,2). Hund: max S -> 3P; less than half filled -> J = |L-S| = 0 -> 3P0. Oxygen p^4 (more than half) -> 3P2."
    },
    {
      "id": "TF-AM-A1-Q02",
      "sub": "fine-hyperfine",
      "concept": "hydrogen-fine-structure-scale",
      "diff": "forge",
      "q": "In hydrogen, the fine-structure splitting of a level scales with principal quantum number and with nuclear charge as",
      "o": [
        "$Z^{2}/n^{2}$",
        "$Z^{4}/n^{3}$",
        "$Z^{2}/n^{3}$",
        "$Z^{4}/n^{2}$"
      ],
      "a": 1,
      "sol": "The fine-structure correction is of order $\\alpha^{2}$ relative to the gross structure, and carrying the $Z$ and $n$ dependence through gives $\\Delta E_{\\mathrm{fs}}\\propto\\dfrac{Z^{4}\\alpha^{2}}{n^{3}}\\,\\mathrm{Ry}$. The $Z^{4}$ makes fine structure a dramatically larger effect in heavy hydrogen-like ions, which is why it is barely visible in hydrogen but dominant in highly charged ions, and the $n^{-3}$ makes it collapse rapidly for excited states. Option A is the trap: $Z^{2}/n^{2}$ is the scaling of the GROSS structure, the Bohr energy itself, and it is what a candidate reproduces who recalls the hydrogenic energy formula rather than its relativistic correction. For hydrogen the numbers are worth carrying: the $n=2$ splitting between $2P_{3/2}$ and $2P_{1/2}$ is $4.5\\times10^{-5}\\,\\mathrm{eV}$, about $10\\,969\\,\\mathrm{MHz}$ or $0.365\\,\\mathrm{cm^{-1}}$. It should not be confused with the Lamb shift, a QED effect of $1057\\,\\mathrm{MHz}$ that separates $2S_{1/2}$ from $2P_{1/2}$, two states that fine structure alone leaves exactly degenerate.",
      "vfy": "E_fs ~ Z^4 alpha^2 / n^3 Ry. H n=2: 2P3/2-2P1/2 = 4.53e-5 eV = 10969 MHz = 0.365 cm^-1. Gross structure Z^2/n^2. Lamb shift 1057 MHz is separate (QED)."
    },
    {
      "id": "TF-AM-A1-Q03",
      "sub": "fine-hyperfine",
      "concept": "lande-g-anomalous-zeeman",
      "diff": "forge",
      "q": "The Lande $g$-factor for the ${}^{2}P_{3/2}$ level of an alkali atom is",
      "o": [
        "$2$",
        "$1$",
        "$2/3$",
        "$4/3$"
      ],
      "a": 3,
      "sol": "The Lande formula is $g_J=1+\\dfrac{J\\left(J+1\\right)+S\\left(S+1\\right)-L\\left(L+1\\right)}{2J\\left(J+1\\right)}$. For ${}^{2}P_{3/2}$ we have $S=\\tfrac12$, $L=1$, $J=\\tfrac32$, giving $g_J=1+\\dfrac{3.75+0.75-2}{7.5}=1+\\dfrac{2.5}{7.5}=\\dfrac43$. Option A is the trap in two different ways: it is the free-ELECTRON $g$-factor, and it is also the correct Lande value for any ${}^{2}S_{1/2}$ level, where $L=0$ and the moment is pure spin. Option C is the value for ${}^{2}P_{1/2}$, the other member of the same fine-structure doublet, so a candidate who computes correctly but for the wrong $J$ lands there. These three numbers - $2$, $4/3$ and $2/3$ - govern the sodium D lines and are worth memorising together: because the upper and lower levels have DIFFERENT $g$ values, the Zeeman pattern is not the simple normal triplet but the anomalous structure of four components for $D_1$ and six for $D_2$. It was precisely this failure of the classical Lorentz picture that pointed to electron spin.",
      "vfy": "g(2P3/2) = 1 + (3.75+0.75-2)/7.5 = 4/3. g(2P1/2) = 2/3, g(2S1/2) = 2. Na D1 -> 4 components, D2 -> 6 components (anomalous Zeeman)."
    },
    {
      "id": "TF-AM-A1-Q04",
      "sub": "selection-rules",
      "concept": "e1-selection-parity",
      "diff": "forge",
      "q": "Which of the following electric-dipole transitions is STRICTLY forbidden?",
      "o": [
        "${}^{2}P_{1/2}\\rightarrow{}^{2}S_{1/2}$",
        "${}^{1}P_{1}\\rightarrow{}^{1}S_{0}$",
        "${}^{2}S_{1/2}\\rightarrow{}^{2}S_{1/2}$",
        "${}^{3}P_{1}\\rightarrow{}^{3}S_{1}$"
      ],
      "a": 2,
      "sol": "Electric-dipole radiation requires a change of PARITY, and parity is $\\left(-1\\right)^{\\ell}$ for the active electron. A transition between two $S$ states leaves $\\ell$ unchanged at zero, so parity is unchanged and the matrix element vanishes identically; the rule $\\Delta\\ell=\\pm1$ is violated. Option A satisfies every rule, with $\\Delta\\ell=-1$, $\\Delta J=0$ permitted because $J\\neq0$, and $\\Delta S=0$. Option B likewise, with $\\Delta J=-1$ and a parity change. Option D is the most tempting distractor, since $\\Delta J=0$ looks suspicious, but $\\Delta J=0$ is forbidden ONLY for $J=0\\rightarrow J=0$; here $J=1\\rightarrow1$ with $\\Delta\\ell=-1$, so the transition is perfectly allowed and is in fact a common laser line. The distinction between 'this particular $\\Delta J=0$ is forbidden' and 'all $\\Delta J=0$ are forbidden' is exactly what the question tests. Note that an $S\\rightarrow S$ transition is forbidden only for E1; it can proceed weakly by two-photon emission, which is what makes the hydrogen $2S$ state metastable for about $0.12\\,\\mathrm{s}$.",
      "vfy": "E1 rules: dl = +-1 (parity MUST change), dJ = 0,+-1 but NOT 0->0, dS = 0. S->S has dl=0 -> strictly forbidden. 3P1->3S1 has dJ=0 with J=1 != 0 -> allowed. H 2S metastable lifetime 0.12 s (2-photon)."
    },
    {
      "id": "TF-AM-A1-Q05",
      "sub": "fine-hyperfine",
      "concept": "hyperfine-splitting-scaling",
      "diff": "forge",
      "q": "Hyperfine splitting is smaller than fine structure by a factor of order",
      "o": [
        "$m_e/M_p\\approx1/1836$",
        "$\\alpha\\approx1/137$",
        "$\\alpha^{2}\\approx5\\times10^{-5}$",
        "$\\left(m_e/M_p\\right)^{2}$"
      ],
      "a": 0,
      "sol": "Fine structure arises from the coupling of the electron's spin to its own orbital motion, so it scales with the electron magnetic moment $\\mu_B=e\\hbar/2m_e$. Hyperfine structure comes from the coupling to the NUCLEAR moment, which scales with the nuclear magneton $\\mu_N=e\\hbar/2M_p$. The ratio of the two moments, and hence of the two splittings, is therefore $m_e/M_p\\approx1/1836$. Option C is the trap: $\\alpha^{2}$ is the factor by which FINE structure is smaller than the GROSS structure, a different step in the same hierarchy, and the question is testing whether the ladder is understood rather than memorised piecemeal. The hierarchy runs gross structure of order $10\\,\\mathrm{eV}$, fine structure smaller by $\\alpha^{2}$ at $10^{-4}\\,\\mathrm{eV}$, and hyperfine smaller again by $m_e/M_p$ at $10^{-7}\\,\\mathrm{eV}$. The most celebrated consequence is the ground-state hyperfine transition of hydrogen at $1420.4\\,\\mathrm{MHz}$, the $21\\,\\mathrm{cm}$ line, whose $5.9\\times10^{-6}\\,\\mathrm{eV}$ energy maps neutral hydrogen throughout the galaxy and reveals the flat rotation curves that argued for dark matter.",
      "vfy": "Fine/gross ~ alpha^2 = 5.3e-5. Hyperfine/fine ~ mu_N/mu_B = m_e/M_p = 1/1836. 21 cm: 1420.4058 MHz = 5.87e-6 eV, wavelength 21.106 cm."
    },
    {
      "id": "TF-AM-A1-Q06",
      "sub": "mol-spectra",
      "concept": "rigid-rotor-line-spacing",
      "diff": "forge",
      "q": "The pure rotational spectrum of a rigid diatomic molecule consists of lines at $\\tilde{\\nu}=2B\\left(J+1\\right)$. Carbon monoxide shows adjacent lines separated by $3.845\\,\\mathrm{cm^{-1}}$. Its rotational constant $B$ is",
      "o": [
        "$3.845\\,\\mathrm{cm^{-1}}$",
        "$7.690\\,\\mathrm{cm^{-1}}$",
        "$1.922\\,\\mathrm{cm^{-1}}$",
        "$0.961\\,\\mathrm{cm^{-1}}$"
      ],
      "a": 2,
      "sol": "Successive transitions $J\\rightarrow J+1$ occur at $2B$, $4B$, $6B$ and so on, so the SPACING between adjacent lines is $2B$, not $B$. Hence $B=3.845/2=1.922\\,\\mathrm{cm^{-1}}$, the accepted value for carbon monoxide. Option A is the trap of identifying the observed spacing directly with $B$, and it is the most common error in rotational spectroscopy precisely because the spectrum looks like a uniform comb whose period invites that reading. From $B$ one extracts real structural information: $B=\\dfrac{h}{8\\pi^{2}cI}$ gives the moment of inertia and hence the bond length, $113\\,\\mathrm{pm}$ for carbon monoxide, which is how microwave spectroscopy became the most precise method for determining molecular geometry. Two refinements matter in practice. Centrifugal distortion adds a small $-4D_JJ^{3}$ term that makes the spacing shrink slowly at high $J$, and a homonuclear molecule such as $\\mathrm{N_2}$ has no permanent dipole and therefore no pure rotational spectrum at all.",
      "vfy": "Lines at 2B(J+1) -> spacing 2B = 3.845 cm^-1 -> B = 1.9225 cm^-1 (CO literature value). Bond length 112.8 pm. Homonuclear molecules: no pure rotational spectrum."
    },
    {
      "id": "TF-AM-A1-Q07",
      "sub": "mol-spectra",
      "concept": "anharmonic-zero-point",
      "diff": "forge",
      "q": "For an anharmonic diatomic oscillator with $G\\left(v\\right)=\\omega_e\\left(v+\\tfrac12\\right)-\\omega_ex_e\\left(v+\\tfrac12\\right)^{2}$, the observed fundamental transition $v=0\\rightarrow1$ occurs at",
      "o": [
        "$\\omega_e-2\\omega_ex_e$",
        "$\\omega_e$",
        "$\\omega_e-\\omega_ex_e$",
        "$\\omega_e+2\\omega_ex_e$"
      ],
      "a": 0,
      "sol": "Evaluating the term values, $G\\left(0\\right)=\\tfrac12\\omega_e-\\tfrac14\\omega_ex_e$ and $G\\left(1\\right)=\\tfrac32\\omega_e-\\tfrac94\\omega_ex_e$. Subtracting gives $\\Delta G=\\omega_e-2\\omega_ex_e$. Option B is the trap: $\\omega_e$ is the HARMONIC frequency, a parameter of the fitted potential that is never directly observed, since every real transition carries an anharmonic correction. The distinction matters because $\\omega_e$ is what appears in $\\sqrt{k/\\mu}$ and therefore what yields the force constant. The general expression for the $v\\rightarrow v+1$ interval is $\\omega_e-2\\omega_ex_e\\left(v+1\\right)$, so successive intervals CONVERGE as $v$ rises; extrapolating them to zero is the Birge-Sponer method for estimating the dissociation energy. Anharmonicity is also what makes overtones weakly allowed: for a strictly harmonic oscillator only $\\Delta v=\\pm1$ is permitted, whereas real molecules show $\\Delta v=2,3,\\ldots$ at rapidly decreasing intensity. Note too that $D_0=D_e-G\\left(0\\right)$, since the zero-point energy is never available for dissociation.",
      "vfy": "G(0) = we/2 - wexe/4; G(1) = 3we/2 - 9wexe/4; difference = we - 2wexe. General v->v+1: we - 2wexe(v+1). ZPE = we/2 - wexe/4. D0 = De - G(0)."
    },
    {
      "id": "TF-AM-A1-Q08",
      "sub": "laser",
      "concept": "laser-three-vs-four-level",
      "diff": "forge",
      "q": "A four-level laser reaches threshold at a much lower pump rate than a three-level laser principally because",
      "o": [
        "its upper laser level has a longer lifetime",
        "it requires no population inversion at all",
        "it emits at a longer wavelength",
        "its lower laser level is essentially empty at thermal equilibrium"
      ],
      "a": 3,
      "sol": "In a three-level laser the lower laser level IS the ground state, so more than half of all the active ions must be pumped out of it before inversion is achieved - a very costly requirement, which is why ruby needs intense flash pumping. In a four-level scheme the lower laser level sits well above the ground state, typically by many times $k_BT$, so its thermal population is negligible and ANY population placed in the upper level constitutes an inversion. Threshold is correspondingly small. Option B is the trap and is simply false: a four-level laser still requires inversion, it merely achieves it far more easily; genuine inversionless lasing is an exotic coherence phenomenon and not what distinguishes these two designs. Option A confuses a helpful secondary condition with the defining one - a metastable upper level is needed in BOTH schemes, and ruby's upper level is in fact long-lived at about $3\\,\\mathrm{ms}$. The four-level design also requires the lower level to depopulate rapidly to the ground state, otherwise it bottlenecks. Neodymium-YAG is the standard example, with its lower level roughly $2000\\,\\mathrm{cm^{-1}}$ above the ground state.",
      "vfy": "3-level: lower laser level = ground state -> need >50% pumped. 4-level: lower level >> kT above ground (Nd:YAG ~2000 cm^-1 vs kT=208 cm^-1 at 300K) -> thermal population negligible. Inversion still required."
    },
    {
      "id": "TF-AM-A1-Q09",
      "sub": "laser",
      "concept": "einstein-coefficient-ratio",
      "diff": "forge",
      "q": "The ratio of Einstein coefficients is $A/B=8\\pi h\\nu^{3}/c^{3}$. This explains why",
      "o": [
        "stimulated emission dominates spontaneous emission at optical frequencies",
        "spontaneous emission is negligible at microwave frequencies but dominant in the optical",
        "population inversion is impossible at microwave frequencies",
        "the ratio is independent of frequency for blackbody radiation"
      ],
      "a": 1,
      "sol": "Because $A/B$ grows as $\\nu^{3}$, spontaneous emission becomes overwhelmingly more probable relative to stimulated emission as frequency rises. In the microwave region it is utterly negligible, which is why the MASER was demonstrated in 1954, seven years before the laser: maintaining an inversion is far easier when the upper level does not spontaneously empty itself. At optical frequencies, some $10^{15}$ times higher, the ratio is larger by roughly $10^{15}$, so spontaneous emission dominates and an optical laser must overcome it with a resonant cavity and strong pumping. Option A inverts the conclusion, and its plausibility rests on the fact that inside an operating laser stimulated emission does prevail - but only because the cavity photon density is enormous, not because of the $A/B$ ratio itself. Option C is false, since masers work precisely by inverting a microwave transition. The same $\\nu^{3}$ factor sets the fundamental linewidth floor of a laser, through spontaneous emission into the lasing mode, and it is why X-ray lasers are so difficult to build.",
      "vfy": "A/B = 8 pi h nu^3/c^3 = 7.73e-14 J s /m^3 at 500 THz. Scales as nu^3, so 1e15 larger in optical than microwave. Maser (1954) preceded laser (1960) for this reason."
    },
    {
      "id": "TF-AM-A1-Q10",
      "sub": "nmr-esr",
      "concept": "nmr-larmor-frequency",
      "diff": "forge",
      "q": "The proton gyromagnetic ratio is $\\gamma/2\\pi=42.58\\,\\mathrm{MHz\\,T^{-1}}$. A spectrometer described as a '$500\\,\\mathrm{MHz}$ instrument' has a magnetic field of about",
      "o": [
        "$0.085\\,\\mathrm{T}$",
        "$1.5\\,\\mathrm{T}$",
        "$11.7\\,\\mathrm{T}$",
        "$500\\,\\mathrm{T}$"
      ],
      "a": 2,
      "sol": "NMR spectrometers are named by their PROTON resonance frequency, so $B=\\dfrac{500}{42.58}=11.7\\,\\mathrm{T}$. This is a large but entirely achievable superconducting-magnet field; the highest commercial instruments today reach around $28\\,\\mathrm{T}$, corresponding to $1.2\\,\\mathrm{GHz}$. Option A is the trap of inverting the relation, computing $42.58/500$ instead of $500/42.58$, and it can be rejected immediately by the sanity check that $42.58\\,\\mathrm{MHz}$ corresponds to $1\\,\\mathrm{T}$, so $500\\,\\mathrm{MHz}$ must need somewhat more than ten tesla. Option B is the field of a typical clinical MRI scanner, which resonates protons at $63.9\\,\\mathrm{MHz}$ - a useful benchmark, and a reminder that MRI and NMR are the same physics at different field strengths. Higher fields are pursued because both sensitivity and chemical-shift dispersion improve with $B$: the shift in hertz is proportional to the field, so crowded spectra separate. The nuclear moment is small, which is why the fields must be so large and why NMR is an intrinsically insensitive technique.",
      "vfy": "B = 500/42.577 = 11.74 T. At 1.5 T (MRI) proton resonates at 63.87 MHz. Highest commercial 1.2 GHz = 28.2 T."
    },
    {
      "id": "TF-AM-A1-Q11",
      "sub": "nmr-esr",
      "concept": "esr-nmr-ratio",
      "diff": "forge",
      "q": "In the same magnetic field, the ESR resonance frequency of a free electron exceeds the NMR frequency of a proton by a factor of about",
      "o": [
        "$658$",
        "$1836$",
        "$2$",
        "$137$"
      ],
      "a": 0,
      "sol": "Both resonances occur at $\\nu=g\\mu B/h$, so the ratio is set by the magnetic moments. The electron's gyromagnetic ratio is $28.02\\,\\mathrm{GHz\\,T^{-1}}$ and the proton's is $42.58\\,\\mathrm{MHz\\,T^{-1}}$, giving a ratio of $658$. Option B is the trap and a very tempting one: $1836$ is the proton-to-electron MASS ratio, and one might expect the moments to scale exactly inversely with mass. They nearly do - but not quite, because the proton's $g$-factor is $5.586$ rather than the Dirac value of $2$, reflecting its composite quark structure. The correct ratio is $\\dfrac{1836\\times2}{5.586}=658$, so the discrepancy from $1836$ is itself evidence that the proton is not elementary. In practice this means ESR is performed in the microwave region, typically $9.5\\,\\mathrm{GHz}$ at $0.34\\,\\mathrm{T}$ for X-band, while NMR at the same field sits at radio frequencies near $14\\,\\mathrm{MHz}$. ESR is also far more sensitive, by roughly this same factor cubed in favourable circumstances, since both the Boltzmann population difference and the induced signal grow with the moment.",
      "vfy": "gamma_e/2pi = 28.0250 GHz/T; gamma_p/2pi = 42.5775 MHz/T; ratio = 658.2. Not 1836 because g_p = 5.586 not 2: (1836*2)/5.586 = 657.2. X-band ESR 9.5 GHz at 0.34 T."
    },
    {
      "id": "TF-AM-A1-Q12",
      "sub": "selection-rules",
      "concept": "stern-gerlach-spin-evidence",
      "diff": "forge",
      "q": "The Stern-Gerlach experiment sent silver atoms through an inhomogeneous field and observed TWO beams. The significance of the number two is that",
      "o": [
        "it confirmed the orbital angular momentum $\\ell=1$ of the valence electron",
        "it demonstrated an angular momentum with half-integer quantum number",
        "it showed that the silver atom has two valence electrons",
        "it verified the Bohr model's prediction of quantised orbits"
      ],
      "a": 1,
      "sol": "Space quantisation of an orbital angular momentum $\\ell$ always yields $2\\ell+1$ components, which is an ODD number for any integer $\\ell$. Observing exactly two beams is therefore impossible for any purely orbital moment and requires $2j+1=2$, that is $j=\\tfrac12$: a half-integer angular momentum, which is spin. Silver's ground configuration ends in a single $5s$ electron, so $L=0$ and the entire moment is that electron's spin, making the result especially clean. Option A is the trap, and it fails on its own terms since $\\ell=1$ would give THREE beams; it also misidentifies the silver ground state, which is ${}^{2}S_{1/2}$. There is a genuine historical irony worth knowing: the 1922 experiment was designed to test the Bohr-Sommerfeld model, option D, and its two beams were initially read as confirming that theory, since Bohr's model also predicted two orientations for $\\ell=1$ by excluding $m=0$. Electron spin was not proposed until 1925, so the experiment gave the right answer for what turned out to be the wrong reason.",
      "vfy": "Orbital gives 2l+1 = odd number of beams. Two beams -> 2j+1 = 2 -> j = 1/2 (half-integer, spin). Ag ground state 5s^1 -> 2S1/2, L=0. Experiment 1922; spin proposed 1925."
    }
  ]
});
