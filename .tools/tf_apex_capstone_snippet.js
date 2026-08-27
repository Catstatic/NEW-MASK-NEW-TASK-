
/* ---------------------------------------------------------------------
   APEX CAPSTONE (stage T6) - appended 2026-08-26.
   Cross-lane mixed paper: 18 problems, two from each of the nine
   subject lanes.  diff:"forge" is displayed APEX and scored +5 / -1.25.
   The 28 pre-existing 25-problem drills are untouched.
   --------------------------------------------------------------------- */
DR.meta.scheme.forge = { p: 5, n: -1.25 };
DR.mocks.push({
  "id": "TF-CAP-A1",
  "lane": "drills",
  "title": "APEX CAPSTONE - Cross-Lane Mixed Paper (all nine subjects)",
  "focus": [
    "atomic",
    "classical",
    "electronics",
    "emtheory",
    "mathphys",
    "nuclear",
    "quantum",
    "solidstate",
    "thermo"
  ],
  "minutes": 60,
  "maxScore": 90.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-CAP-A1-Q01",
      "sub": "quantum",
      "concept": "infinite-well-position-variance",
      "diff": "forge",
      "q": "For the ground state of a particle in an infinite square well of width $a$, the expectation value $\\left\\langle x^{2}\\right\\rangle$ is",
      "o": [
        "$\\dfrac{a^{2}}{3}$",
        "$\\dfrac{a^{2}}{4}$",
        "$\\dfrac{a^{2}}{12}$",
        "$a^{2}\\left(\\dfrac{1}{3}-\\dfrac{1}{2\\pi^{2}}\\right)$"
      ],
      "a": 3,
      "sol": "With $\\psi_1=\\sqrt{2/a}\\sin\\left(\\pi x/a\\right)$, direct integration gives $\\left\\langle x^{2}\\right\\rangle=a^{2}\\left(\\tfrac13-\\dfrac{1}{2\\pi^{2}n^{2}}\\right)$, which sympy confirms; for $n=1$ this is $0.2827a^{2}$. Option A is the trap and it is the CLASSICAL result: a particle bouncing uniformly between the walls has probability density $1/a$, giving $\\left\\langle x^{2}\\right\\rangle=a^{2}/3$. The quantum ground state sits slightly below that because the sine profile concentrates probability near the centre and suppresses it at the walls, and the correspondence principle is visible in the formula - as $n\\rightarrow\\infty$ the correction term dies and the classical value is recovered exactly. Option B is $\\left\\langle x\\right\\rangle^{2}=\\left(a/2\\right)^{2}$, which is a different quantity; subtracting it gives the variance $\\sigma_x^{2}=a^{2}\\left(\\tfrac{1}{12}-\\dfrac{1}{2\\pi^{2}}\\right)=0.0327a^{2}$, and that positive value is a useful check that the two have not been transposed.",
      "vfy": "<x^2> = a^2(1/3 - 1/(2 pi^2 n^2)); n=1 -> 0.282673 a^2, verified in sympy. Classical uniform density gives a^2/3 = 0.3333. <x>^2 = a^2/4. Variance = 0.03267 a^2 > 0."
    },
    {
      "id": "TF-CAP-A1-Q02",
      "sub": "quantum",
      "concept": "virial-hydrogen-kinetic-energy",
      "diff": "forge",
      "q": "A hydrogen atom is in the $n=2$ level, where the total energy is $-3.40\\,\\mathrm{eV}$. The expectation value of the KINETIC energy is",
      "o": [
        "$-3.40\\,\\mathrm{eV}$",
        "$+3.40\\,\\mathrm{eV}$",
        "$+6.80\\,\\mathrm{eV}$",
        "$-6.80\\,\\mathrm{eV}$"
      ],
      "a": 1,
      "sol": "The virial theorem for a Coulomb potential, where $V\\propto r^{-1}$, gives $2\\left\\langle T\\right\\rangle=-\\left\\langle V\\right\\rangle$, and combining this with $E=\\left\\langle T\\right\\rangle+\\left\\langle V\\right\\rangle$ yields $\\left\\langle T\\right\\rangle=-E$ and $\\left\\langle V\\right\\rangle=2E$. So $\\left\\langle T\\right\\rangle=+3.40\\,\\mathrm{eV}$ and $\\left\\langle V\\right\\rangle=-6.80\\,\\mathrm{eV}$. Option A is the trap of copying the total energy's sign, but kinetic energy is a positive-definite quantity and can never be negative - that alone eliminates two of the four options before any theorem is invoked. Option C is the magnitude of $\\left\\langle V\\right\\rangle$, the right number attached to the wrong quantity. The relation $\\left\\langle T\\right\\rangle=-E$ is worth carrying because it converts any bound-state energy directly into a kinetic energy and hence an rms speed, and it is the basis of the estimate that the ground-state electron moves at roughly $\\alpha c$, about $1/137$ of light speed, which is precisely why relativistic corrections to hydrogen enter at order $\\alpha^{2}$.",
      "vfy": "Virial for V ~ 1/r: 2<T> = -<V>, E = <T>+<V> -> <T> = -E = +3.40 eV, <V> = 2E = -6.80 eV. <T> is positive-definite. v/c ~ alpha = 1/137 in ground state."
    },
    {
      "id": "TF-CAP-A1-Q03",
      "sub": "emtheory",
      "concept": "poynting-flux-into-resistor",
      "diff": "forge",
      "q": "A cylindrical resistor of radius $A$ and length $L$ carries a steady current $I$ and has resistance $R$. Integrating the Poynting vector over its curved surface gives a net power flow",
      "o": [
        "of $I^{2}R$ radially OUTWARD",
        "of zero, since the fields are static",
        "of $I^{2}R$ radially INWARD",
        "of $IV/2$ inward"
      ],
      "a": 2,
      "sol": "Just outside the surface the electric field is axial with magnitude $E=IR/L$, and the magnetic field is azimuthal with $H=I/2\\pi A$. The Poynting vector $\\mathbf{S}=\\mathbf{E}\\times\\mathbf{H}$ therefore points radially INWARD, and its magnitude times the curved area $2\\pi AL$ gives exactly $I^{2}R$, as sympy confirms symbolically. Option A is the trap of assigning the wrong sign to the cross product, and the physical reading settles it: the resistor DISSIPATES energy, so energy must flow into it, not out. Option B misapplies the idea that static fields carry no energy flow - the fields here are indeed time-independent, but $\\mathbf{S}$ is non-zero whenever $\\mathbf{E}$ and $\\mathbf{H}$ are simultaneously present and non-parallel. The result is conceptually striking and worth internalising: in the field picture the energy dissipated as heat does NOT travel along the wire with the current, it flows in radially through the sides from the surrounding field. The same analysis applied to a capacitor shows energy entering through the rim as it charges.",
      "vfy": "E = IR/L (axial), H = I/(2 pi A) (azimuthal), S = EH inward. S * 2 pi A L = I^2 R exactly (sympy). Energy enters radially, not along the wire."
    },
    {
      "id": "TF-CAP-A1-Q04",
      "sub": "emtheory",
      "concept": "plane-wave-intensity-amplitude",
      "diff": "forge",
      "q": "A plane electromagnetic wave in vacuum has peak electric field $E_0=1000\\,\\mathrm{V\\,m^{-1}}$. Its time-averaged intensity is closest to",
      "o": [
        "$2654\\,\\mathrm{W\\,m^{-2}}$",
        "$663\\,\\mathrm{W\\,m^{-2}}$",
        "$3.34\\,\\mathrm{W\\,m^{-2}}$",
        "$1327\\,\\mathrm{W\\,m^{-2}}$"
      ],
      "a": 3,
      "sol": "The time-averaged Poynting magnitude is $\\left\\langle S\\right\\rangle=\\tfrac12\\epsilon_0cE_0^{2}=\\tfrac12\\times8.854\\times10^{-12}\\times3\\times10^{8}\\times10^{6}=1327\\,\\mathrm{W\\,m^{-2}}$. Option A is the trap of omitting the factor $\\tfrac12$ that comes from time-averaging $\\cos^{2}$ over a cycle, and it is the single most common slip in radiometry; equivalently one may use RMS fields, $\\left\\langle S\\right\\rangle=\\epsilon_0cE_{\\mathrm{rms}}^{2}$, but mixing peak values into the RMS formula double-counts the factor. Option B halves the correct answer again. The magnitude is worth a sanity check against a familiar benchmark: the solar constant is about $1361\\,\\mathrm{W\\,m^{-2}}$, so a peak field of one kilovolt per metre is very nearly the field strength of full sunlight at the top of the atmosphere - a coincidence worth remembering, since it anchors the otherwise abstract conversion between field amplitude and irradiance. The corresponding magnetic amplitude is $B_0=E_0/c=3.34\\,\\mathrm{\\mu T}$, which option C quotes with the wrong units entirely.",
      "vfy": "<S> = 0.5 eps0 c E0^2 = 0.5*8.8542e-12*2.998e8*1e6 = 1327.2 W/m^2. Without the 1/2: 2654. B0 = E0/c = 3.336 uT. Solar constant 1361 W/m^2."
    },
    {
      "id": "TF-CAP-A1-Q05",
      "sub": "classical",
      "concept": "foucault-pendulum-latitude",
      "diff": "forge",
      "q": "A Foucault pendulum precesses with period $T=24/\\sin\\lambda$ hours at latitude $\\lambda$. At $45^\\circ$ latitude the plane of oscillation completes one full rotation in about",
      "o": [
        "$24\\,\\mathrm{h}$",
        "$12\\,\\mathrm{h}$",
        "$33.94\\,\\mathrm{h}$",
        "$16.97\\,\\mathrm{h}$"
      ],
      "a": 2,
      "sol": "Substituting, $T=24/\\sin45^\\circ=24/0.7071=33.94\\,\\mathrm{h}$, so the precession takes about a day and a half. Option A is the trap of assuming the pendulum simply tracks the Earth's rotation; that is true only at the POLES, where $\\sin\\lambda=1$ and the plane stays fixed relative to the stars while the Earth turns beneath it in $24$ hours. At intermediate latitudes only the component of the Earth's angular velocity along the LOCAL VERTICAL, namely $\\Omega\\sin\\lambda$, drives the precession, which is why the period lengthens away from the pole and diverges at the equator, where a Foucault pendulum does not precess at all. Option D is the result of using $24\\sin\\lambda$ instead of dividing, an inversion that would wrongly make the precession FASTER at lower latitude. The effect is a direct manifestation of the Coriolis force in a rotating frame and was the first laboratory demonstration of the Earth's rotation, performed by Foucault in the Paris Pantheon in 1851.",
      "vfy": "T = 24/sin(45) = 24/0.70711 = 33.941 h. At poles 24 h; at equator infinite (no precession). 24*sin(45) = 16.97 is the inverted trap."
    },
    {
      "id": "TF-CAP-A1-Q06",
      "sub": "classical",
      "concept": "reduced-mass-two-body",
      "diff": "forge",
      "q": "For the HCl molecule with $m_{\\mathrm{H}}=1.008\\,\\mathrm{u}$ and $m_{\\mathrm{Cl}}=34.969\\,\\mathrm{u}$, the reduced mass is closest to",
      "o": [
        "$35.98\\,\\mathrm{u}$",
        "$17.99\\,\\mathrm{u}$",
        "$1.008\\,\\mathrm{u}$",
        "$0.980\\,\\mathrm{u}$"
      ],
      "a": 3,
      "sol": "The reduced mass is $\\mu=\\dfrac{m_1m_2}{m_1+m_2}=\\dfrac{1.008\\times34.969}{35.977}=0.9798\\,\\mathrm{u}$. Option C is the trap and it is a very close call numerically, differing from the true answer by under three percent - but $\\mu\\approx m_{\\mathrm{light}}$ is only an approximation, and in vibrational spectroscopy that near-three-percent gap shifts a computed frequency by about $1.4\\%$, since $\\nu\\propto\\mu^{-1/2}$, far larger than experimental resolution. The general lesson is that $\\mu$ is always slightly SMALLER than the lighter mass, approaching it only when the mass ratio becomes extreme, as for a hydrogen atom where the electron-proton reduced mass differs from the electron mass by one part in $1836$ - a shift nonetheless large enough to be visible in the hydrogen-deuterium isotope splitting. Option B is the ARITHMETIC mean, and option A the sum. The reduced mass is what converts any two-body central-force problem into an equivalent one-body problem, and it is the mass that appears in both the rotational constant and the vibrational frequency of a diatomic.",
      "vfy": "mu = 1.008*34.969/35.977 = 0.97976 u. Always less than the lighter mass (1.008). Arithmetic mean 17.99; sum 35.98. H-atom: mu/m_e differs by 1/1836."
    },
    {
      "id": "TF-CAP-A1-Q07",
      "sub": "thermo",
      "concept": "entropy-of-universe-real-engine",
      "diff": "forge",
      "q": "An engine absorbs $200\\,\\mathrm{J}$ from a reservoir at $500\\,\\mathrm{K}$, rejects $140\\,\\mathrm{J}$ to one at $300\\,\\mathrm{K}$, and does $60\\,\\mathrm{J}$ of work. The entropy change of the UNIVERSE per cycle is",
      "o": [
        "$0.067\\,\\mathrm{J\\,K^{-1}}$",
        "$-0.067\\,\\mathrm{J\\,K^{-1}}$",
        "$0$",
        "$0.867\\,\\mathrm{J\\,K^{-1}}$"
      ],
      "a": 0,
      "sol": "The engine returns to its initial state each cycle, so its own entropy change is zero and only the reservoirs matter: $\\Delta S=-\\dfrac{200}{500}+\\dfrac{140}{300}=-0.400+0.467=+0.067\\,\\mathrm{J\\,K^{-1}}$. The positive sign confirms an irreversible engine, consistent with its efficiency of $60/200=30\\%$ falling short of the Carnot limit $1-300/500=40\\%$. Option C is the trap of assuming that any cyclic process conserves entropy overall; that holds only for a REVERSIBLE cycle, and it is worth checking which case applies before writing zero. Option B gets the magnitude right with the sign reversed, which would violate the second law outright - a negative entropy change for the universe is impossible, so that option can be discarded on principle without any arithmetic. A useful cross-check is that a reversible engine between these reservoirs absorbing $200\\,\\mathrm{J}$ would reject exactly $120\\,\\mathrm{J}$, and substituting that value indeed returns $\\Delta S=0$.",
      "vfy": "dS = -200/500 + 140/300 = -0.4 + 0.46667 = +0.06667 J/K > 0 (irreversible). eta = 60/200 = 0.30 < Carnot 0.40. Reversible would reject 120 J and give dS = 0."
    },
    {
      "id": "TF-CAP-A1-Q08",
      "sub": "thermo",
      "concept": "carnot-limit-consistency-check",
      "diff": "forge",
      "q": "A claim is made for an engine operating between $500\\,\\mathrm{K}$ and $300\\,\\mathrm{K}$ with an efficiency of $45\\%$. This engine is",
      "o": [
        "possible, but only with an ideal gas as working substance",
        "impossible, since it exceeds the Carnot efficiency of $40\\%$",
        "possible, since $45\\%<100\\%$",
        "possible only if it runs irreversibly"
      ],
      "a": 1,
      "sol": "The Carnot efficiency is $\\eta_{\\max}=1-T_C/T_H=1-300/500=0.40$, an absolute ceiling for ANY engine operating between these two reservoirs regardless of working substance or design. A claimed $45\\%$ therefore violates the second law. Option A is the trap of supposing the limit depends on the working fluid - the whole force of Carnot's theorem is that it does not, since any substance-dependent advantage could be exploited by running one engine forward and another backward to extract work from a single reservoir. Option D inverts the logic: irreversibility only ever LOWERS efficiency, never raises it, and the Carnot bound is attained solely in the reversible limit. This kind of consistency check is the single most valuable habit in thermodynamics, because it takes one subtraction and immediately settles claims that would otherwise demand a detailed cycle analysis. Note the temperatures must be ABSOLUTE for the formula to hold; using Celsius here would give a meaningless answer.",
      "vfy": "eta_Carnot = 1 - 300/500 = 0.40. Claimed 0.45 > 0.40 -> violates second law. Independent of working substance (Carnot's theorem). Irreversibility only reduces efficiency."
    },
    {
      "id": "TF-CAP-A1-Q09",
      "sub": "solidstate",
      "concept": "wiedemann-franz-lorenz-number",
      "diff": "forge",
      "q": "The Wiedemann-Franz law states that $\\kappa/\\sigma T$ is a universal constant $L$ for metals. Its theoretical value is closest to",
      "o": [
        "$1.38\\times10^{-23}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$",
        "$7.43\\times10^{-9}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$",
        "$2.44\\times10^{-4}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$",
        "$2.44\\times10^{-8}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$"
      ],
      "a": 3,
      "sol": "The Sommerfeld result is $L=\\dfrac{\\pi^{2}}{3}\\left(\\dfrac{k_B}{e}\\right)^{2}=2.44\\times10^{-8}\\,\\mathrm{W\\,\\Omega\\,K^{-2}}$, which numerical evaluation confirms. The law holds because the SAME degenerate electron gas carries both charge and heat, so the scattering time cancels between the two conductivities and the ratio depends only on fundamental constants. Option A is the trap of quoting Boltzmann's constant itself, which appears in the formula but is not the answer and carries entirely different units. The law works remarkably well for good metals near room temperature, typically within a few percent for copper, silver and gold, and its FAILURES are equally informative: at intermediate temperatures inelastic small-angle phonon scattering degrades thermal current more effectively than electrical current, pushing $L$ below the Sommerfeld value, while in strongly correlated systems large violations signal that charge and heat are not carried by the same quasiparticles at all. Option B drops the prefactor $\\pi^{2}/3\\approx3.29$ and quotes the bare square $\\left(k_B/e\\right)^{2}=7.43\\times10^{-9}$.",
      "vfy": "L = (pi^2/3)(k/e)^2 = (pi^2/3)(8.617e-5)^2 = 2.443e-8 W ohm/K^2. k_B = 1.381e-23 J/K (different quantity). Bare (k/e)^2 = 7.425e-9 (pi^2/3 dropped). Mantissa-right/exponent-wrong 2.44e-4."
    },
    {
      "id": "TF-CAP-A1-Q10",
      "sub": "solidstate",
      "concept": "binding-energy-curve-fission-fusion",
      "diff": "forge",
      "q": "The binding energy per nucleon curve peaks near $A\\approx56$ at about $8.8\\,\\mathrm{MeV/nucleon}$. It follows that energy is released by",
      "o": [
        "fusion for $A<56$ and fission for $A>56$",
        "fission only, at any $A$",
        "fusion only, at any $A$",
        "fusion for $A>56$ and fission for $A<56$"
      ],
      "a": 0,
      "sol": "Energy is released whenever a reaction moves nucleons to a HIGHER binding energy per nucleon, that is, closer to the peak. Light nuclei therefore gain by fusing together and heavy nuclei gain by splitting apart, with iron and nickel sitting at the maximum and yielding energy by neither route. Option D is the trap of reversing the two, and the fastest guard against it is a concrete example rather than the rule itself: the Sun fuses hydrogen, $A=1$, and reactors fission uranium, $A=235$, so light means fusion and heavy means fission. This single curve explains why stellar nucleosynthesis halts at iron, why an iron core cannot support a massive star and collapses into a supernova, and why elements heavier than iron must be built by neutron capture rather than fusion. Quantitatively, fission of uranium releases about $200\\,\\mathrm{MeV}$ per event but only $0.9\\,\\mathrm{MeV}$ per nucleon, whereas deuterium-tritium fusion releases $17.6\\,\\mathrm{MeV}$ per event yet $3.5\\,\\mathrm{MeV}$ per nucleon - which is why fusion is the more energetic process per unit mass by roughly a factor of four.",
      "vfy": "B/A peak at Fe-56 (8.790) / Ni-62 (8.795). Fusion releases energy for A<56, fission for A>56. U-235 fission ~200 MeV = 0.85 MeV/nucleon; D-T fusion 17.6 MeV = 3.5 MeV/nucleon."
    },
    {
      "id": "TF-CAP-A1-Q11",
      "sub": "nuclear",
      "concept": "carbon-dating-two-half-lives",
      "diff": "forge",
      "q": "A wooden artefact shows a $^{14}\\mathrm{C}$ activity that is one quarter of the value for living wood. Given a half-life of $5730$ years, its age is",
      "o": [
        "$2865$ years",
        "$5730$ years",
        "$11\\,460$ years",
        "$22\\,920$ years"
      ],
      "a": 2,
      "sol": "An activity reduced to one quarter corresponds to exactly TWO half-lives, since $\\left(\\tfrac12\\right)^{2}=\\tfrac14$, giving $2\\times5730=11\\,460$ years. Formally $t=\\dfrac{\\ln4}{\\lambda}$ with $\\lambda=\\ln2/5730$, which returns the same figure. Option D is the trap of reading 'one quarter' as four half-lives, confusing the FRACTION remaining with the NUMBER of halvings - a slip worth guarding against by writing the fraction as a power of one half before doing anything else. Option A halves the half-life instead of doubling it. Two practical caveats are worth carrying with this technique: radiocarbon dating is useful only out to roughly $50\\,000$ years, about ten half-lives, beyond which too little $^{14}\\mathrm{C}$ remains to measure reliably; and the method assumes a constant atmospheric $^{14}\\mathrm{C}$ fraction, an assumption known to fail at the few-percent level, which is why real dates are calibrated against dendrochronology.",
      "vfy": "N/N0 = 1/4 = (1/2)^2 -> 2 half-lives -> t = 2*5730 = 11460 y. Check: exp(-ln2/5730 * 11460) = 0.25 exactly. Useful range ~50,000 y (about 10 half-lives)."
    },
    {
      "id": "TF-CAP-A1-Q12",
      "sub": "nuclear",
      "concept": "beta-spectrum-continuous",
      "diff": "forge",
      "q": "The energy spectrum of electrons emitted in nuclear beta decay is CONTINUOUS, unlike the discrete lines of alpha and gamma emission. This is because",
      "o": [
        "beta decay is a three-body process sharing energy with a neutrino",
        "the electrons lose variable energy escaping the nucleus",
        "the nuclear energy levels are broadened by the uncertainty principle",
        "electrons are relativistic while alpha particles are not"
      ],
      "a": 0,
      "sol": "In a two-body decay, momentum and energy conservation fix each product's energy uniquely, which is why alpha particles emerge as sharp lines. Beta decay produces THREE bodies - the daughter nucleus, the electron and an antineutrino - so the available energy can be shared in a continuum of ways, and the electron spectrum runs from zero up to an endpoint equal to the $Q$ value. Option B is the trap and it was a serious historical hypothesis, since energy loss in the surrounding material could in principle smear a line; it was decisively excluded by calorimetric experiments in 1927 which showed the average energy really was less than $Q$, with the balance simply missing. That missing energy led Pauli in 1930 to propose the neutrino rather than abandon energy conservation, as Bohr was prepared to do. Option C fails on magnitude: lifetime broadening for a state living milliseconds is of order $10^{-12}\\,\\mathrm{eV}$, utterly negligible against an MeV spectrum. The shape near the endpoint is what modern experiments use to bound the neutrino mass.",
      "vfy": "Three-body final state (daughter + e + antineutrino) -> continuous spectrum, endpoint = Q. Two-body alpha decay gives sharp lines. Lifetime broadening ~1e-12 eV, negligible vs MeV. Pauli proposed the neutrino in 1930."
    },
    {
      "id": "TF-CAP-A1-Q13",
      "sub": "atomic",
      "concept": "balmer-h-alpha-wavelength",
      "diff": "forge",
      "q": "The $\\mathrm{H}\\alpha$ line of the Balmer series arises from the $n=3\\rightarrow n=2$ transition in hydrogen. Its wavelength is closest to",
      "o": [
        "$486\\,\\mathrm{nm}$",
        "$656\\,\\mathrm{nm}$",
        "$121\\,\\mathrm{nm}$",
        "$364\\,\\mathrm{nm}$"
      ],
      "a": 1,
      "sol": "The Rydberg formula gives $\\dfrac{1}{\\lambda}=R\\left(\\dfrac{1}{4}-\\dfrac{1}{9}\\right)=R\\times\\dfrac{5}{36}$, and with $R=1.097\\times10^{7}\\,\\mathrm{m^{-1}}$ this yields $\\lambda=656.1\\,\\mathrm{nm}$, the deep red line that gives emission nebulae and solar prominences their characteristic colour. Option A is the trap: $486\\,\\mathrm{nm}$ is $\\mathrm{H}\\beta$, the $n=4\\rightarrow2$ transition, and confusing adjacent members of the same series is the intended error - the quickest guard is that higher transitions mean larger energy and hence SHORTER wavelength, so $\\mathrm{H}\\alpha$ must be the longest line in the series. Option C is Lyman-$\\alpha$ at $121.5\\,\\mathrm{nm}$, which belongs to the ultraviolet series terminating on $n=1$. Option D is the Balmer series LIMIT, the $n=\\infty\\rightarrow2$ ionisation edge at $364.6\\,\\mathrm{nm}$, beyond which the spectrum becomes continuous. Balmer lines are prominent in stellar spectra because at photospheric temperatures a useful population already sits in $n=2$.",
      "vfy": "1/lambda = R(1/4 - 1/9) = R*5/36 -> 656.11 nm (H-alpha). H-beta (4->2) 486.0 nm; Lyman-alpha 121.50 nm; Balmer limit 364.6 nm."
    },
    {
      "id": "TF-CAP-A1-Q14",
      "sub": "atomic",
      "concept": "pauli-shell-capacity",
      "diff": "forge",
      "q": "The maximum number of electrons that can occupy a shell with principal quantum number $n$ is",
      "o": [
        "$2n^{2}$",
        "$2n$",
        "$n^{2}$",
        "$2\\left(2\\ell+1\\right)$"
      ],
      "a": 0,
      "sol": "For a given $n$ the orbital quantum number runs $\\ell=0,1,\\ldots,n-1$, each $\\ell$ supplying $2\\ell+1$ values of $m_\\ell$, and each of those holding two electrons of opposite spin. Summing, $2\\sum_{\\ell=0}^{n-1}\\left(2\\ell+1\\right)=2n^{2}$, since the sum of the first $n$ odd numbers is $n^{2}$. This gives the familiar capacities $2$, $8$, $18$ and $32$. Option D is the trap of quoting the capacity of a single SUBSHELL rather than the whole shell, and it is the more tempting because it is a correct formula for a different question. Option C forgets the spin factor of two. It is worth being clear that $2n^{2}$ counts shell CAPACITY, not the length of the periodic table's rows, which run $2,8,8,18,18,32,32$ - the discrepancy arises because the Madelung $n+\\ell$ ordering fills $4s$ before $3d$, so shells do not fill consecutively. Confusing the two is a standard error, and the resolution is that hydrogenic degeneracy in $\\ell$ is broken in multi-electron atoms by screening.",
      "vfy": "Capacity = 2 * sum_{l=0}^{n-1} (2l+1) = 2n^2. Gives 2, 8, 18, 32. Subshell capacity = 2(2l+1). Periodic rows 2,8,8,18,18,32,32 differ due to Madelung n+l filling order."
    },
    {
      "id": "TF-CAP-A1-Q15",
      "sub": "mathphys",
      "concept": "solid-angle-inverse-square-flux",
      "diff": "forge",
      "q": "The flux of the vector field $\\mathbf{F}=\\hat{r}/r^{2}$ through ANY closed surface enclosing the origin equals",
      "o": [
        "$0$",
        "$4\\pi$",
        "$\\pi$",
        "depends on the shape of the surface"
      ],
      "a": 1,
      "sol": "Away from the origin $\\nabla\\cdot\\mathbf{F}=0$, so the divergence theorem would naively suggest zero flux - option A, the trap. The field is SINGULAR at the origin, however, and the correct statement is $\\nabla\\cdot\\left(\\hat{r}/r^{2}\\right)=4\\pi\\delta^{3}\\left(\\mathbf{r}\\right)$. Integrating that delta over any volume containing the origin returns $4\\pi$ regardless of the surface's shape, which is why option D is wrong: the flux counts the enclosed SOLID ANGLE, and a closed surface around a point subtends the full $4\\pi$ steradians however it is deformed. The quickest verification is a sphere of radius $R$, where $\\left|\\mathbf{F}\\right|=1/R^{2}$ is constant over an area $4\\pi R^{2}$, giving $4\\pi$ with the radius cancelling exactly. This is precisely the mathematical content of Gauss's law, and the cancellation of $R$ is the reason an inverse-square law - and only an inverse-square law - admits a flux formulation at all.",
      "vfy": "div(rhat/r^2) = 4 pi delta^3(r). Sphere check: (1/R^2)(4 pi R^2) = 4 pi, R cancels. Flux = enclosed solid angle = 4 pi, shape-independent. Basis of Gauss's law."
    },
    {
      "id": "TF-CAP-A1-Q16",
      "sub": "mathphys",
      "concept": "pauli-matrix-eigenvalues",
      "diff": "forge",
      "q": "The eigenvalues of the Pauli matrix $\\sigma_y=\\begin{pmatrix}0&-i\\\\i&0\\end{pmatrix}$ are",
      "o": [
        "$\\pm i$",
        "$0$ and $1$",
        "$\\pm1$",
        "$\\pm\\tfrac12$"
      ],
      "a": 2,
      "sol": "The characteristic equation is $\\lambda^{2}-\\left(\\mathrm{tr}\\,\\sigma_y\\right)\\lambda+\\det\\sigma_y=\\lambda^{2}-1=0$, since the trace is zero and the determinant is $-1$, giving $\\lambda=\\pm1$; sympy confirms it. Option A is the trap of being distracted by the explicit factors of $i$ in the matrix, but $\\sigma_y$ is HERMITIAN and a Hermitian matrix necessarily has REAL eigenvalues - a check that settles the question with no calculation at all. Option D confuses the eigenvalues of $\\sigma_y$ with those of the spin operator itself, $S_y=\\tfrac{\\hbar}{2}\\sigma_y$, whose eigenvalues are $\\pm\\hbar/2$; the factor of $\\hbar/2$ is carried by the operator, not by the Pauli matrix, and keeping them distinct matters whenever commutation relations are written. All three Pauli matrices share the same spectrum $\\pm1$, as they must by rotational symmetry, since no direction in space is preferred. They also satisfy $\\sigma_i^{2}=I$, which forces the eigenvalues to square to one and provides a second independent route to the answer.",
      "vfy": "tr = 0, det = -1 -> lambda^2 = 1 -> lambda = +-1. sympy eigenvals {-1:1, 1:1}. Hermitian -> real. S_y = (hbar/2) sigma_y has eigenvalues +-hbar/2. sigma_i^2 = I."
    },
    {
      "id": "TF-CAP-A1-Q17",
      "sub": "electronics",
      "concept": "thevenin-equivalent-divider",
      "diff": "forge",
      "q": "A $12\\,\\mathrm{V}$ source drives a divider of $4\\,\\mathrm{k\\Omega}$ and $2\\,\\mathrm{k\\Omega}$ in series, with the output taken across the $2\\,\\mathrm{k\\Omega}$. The Thevenin equivalent seen at the output is",
      "o": [
        "$4\\,\\mathrm{V}$ with $1.33\\,\\mathrm{k\\Omega}$",
        "$8\\,\\mathrm{V}$ with $1.33\\,\\mathrm{k\\Omega}$",
        "$12\\,\\mathrm{V}$ with $2\\,\\mathrm{k\\Omega}$",
        "$4\\,\\mathrm{V}$ with $6\\,\\mathrm{k\\Omega}$"
      ],
      "a": 0,
      "sol": "The open-circuit voltage is the divider output, $12\\times\\dfrac{2}{4+2}=4\\,\\mathrm{V}$. The Thevenin resistance is found by SUPPRESSING the independent source, replacing the ideal voltage source with a short, which places the two resistors in PARALLEL: $4\\parallel2=\\dfrac{8}{6}=1.33\\,\\mathrm{k\\Omega}$. Option D is the trap of adding the resistors in series instead, which is what one gets by leaving the source in place or by confusing the Thevenin resistance with the loop resistance; the correct rule is that a voltage source becomes a short and a current source an open circuit. Option B transposes the divider ratio. The practical significance is loading: because $R_{\\mathrm{th}}=1.33\\,\\mathrm{k\\Omega}$ is not small, attaching a load comparable to it will pull the output well below $4\\,\\mathrm{V}$ - a $1.33\\,\\mathrm{k\\Omega}$ load halves it exactly. That is why a bare divider makes a poor voltage reference and is normally buffered by an op-amp follower.",
      "vfy": "Vth = 12*2/(4+2) = 4 V. Rth = 4k || 2k = 8/6 = 1.333k (source shorted). Series sum 6k is the trap. A 1.33k load halves the output."
    },
    {
      "id": "TF-CAP-A1-Q18",
      "sub": "electronics",
      "concept": "rc-lowpass-corner-phase",
      "diff": "forge",
      "q": "A passive RC low-pass filter has $R=1\\,\\mathrm{k\\Omega}$ and $C=1\\,\\mathrm{\\mu F}$. At its $-3\\,\\mathrm{dB}$ corner frequency, the output amplitude and phase relative to the input are",
      "o": [
        "$0.5$ and $-45^\\circ$",
        "$0.707$ and $-45^\\circ$",
        "$0.707$ and $-90^\\circ$",
        "$0.707$ and $0^\\circ$"
      ],
      "a": 1,
      "sol": "The corner is at $f_c=\\dfrac{1}{2\\pi RC}=159\\,\\mathrm{Hz}$. There the capacitive reactance equals the resistance, so the transfer function is $H=\\dfrac{1}{1+j}$, whose magnitude is $1/\\sqrt2=0.707$ and whose phase is $-45^\\circ$. Option A is the trap of equating $-3\\,\\mathrm{dB}$ with half amplitude; it is half POWER, and since power goes as amplitude squared the amplitude ratio is $1/\\sqrt2$, not $1/2$. That distinction between the $20\\log_{10}$ used for amplitudes and the $10\\log_{10}$ used for powers is one of the most persistent sources of factor-of-two error in circuit work. Option C quotes the ASYMPTOTIC phase reached far above the corner, where the response rolls off at $-20\\,\\mathrm{dB}$ per decade and the phase approaches $-90^\\circ$; at the corner itself it is exactly halfway there. A single-pole filter can never exceed $-90^\\circ$, which is why at least two poles are needed before a feedback loop can become unstable.",
      "vfy": "fc = 1/(2 pi RC) = 159.15 Hz. H(fc) = 1/(1+j): |H| = 0.7071, phase = -45 deg. -3 dB is half POWER; amplitude ratio 1/sqrt2. Asymptotic phase -90 deg, roll-off -20 dB/decade."
    }
  ]
});
