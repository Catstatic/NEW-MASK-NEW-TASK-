
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
TH.meta.scheme.forge = { p: 5, n: -1.25 };
TH.mocks.push({
  "id": "TF-TH-A1",
  "lane": "thermo",
  "title": "APEX FORGE I - Fluctuations, Condensates, Inversion & Critical Exponents",
  "focus": [
    "bec",
    "blackbody",
    "engines-cycles",
    "fluctuations",
    "ising-critical",
    "kinetic-theory",
    "laws-maxwell",
    "phase-transitions",
    "quantum-stats"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-TH-A1-Q01",
      "sub": "fluctuations",
      "concept": "energy-fluctuation-heat-capacity",
      "diff": "forge",
      "q": "For a monatomic ideal gas of $N$ particles in the canonical ensemble, the relative root-mean-square fluctuation of the total energy, $\\dfrac{\\sqrt{\\langle\\Delta E^{2}\\rangle}}{\\langle E\\rangle}$, is",
      "o": [
        "$\\sqrt{\\dfrac{3}{2N}}$",
        "$\\dfrac{1}{N}$",
        "$\\sqrt{\\dfrac{2}{3N}}$",
        "$\\dfrac{1}{\\sqrt{N}}$"
      ],
      "a": 2,
      "sol": "The canonical ensemble gives $\\langle\\Delta E^{2}\\rangle=k_BT^{2}C_V$, an exact and very general fluctuation-response relation. For a monatomic ideal gas $\\langle E\\rangle=\\tfrac32Nk_BT$ and $C_V=\\tfrac32Nk_B$, so $\\langle\\Delta E^{2}\\rangle=\\tfrac32N\\left(k_BT\\right)^{2}$ and the ratio is $\\dfrac{\\sqrt{\\tfrac32N}\\,k_BT}{\\tfrac32Nk_BT}=\\sqrt{\\dfrac{2}{3N}}$. Option A inverts the fraction inside the root, which is the single most common slip here and is worth guarding against by checking the $N$ dependence rather than the prefactor. The physical content matters more than the number: the fluctuation falls as $N^{-1/2}$, so for a mole the relative spread is around $10^{-12}$, utterly unmeasurable. That is precisely why the canonical and microcanonical ensembles give identical predictions in the thermodynamic limit - the canonical energy is not fixed, but it is so sharply peaked that fixing it changes nothing. Option D is the correct scaling with the wrong coefficient, and it is the answer of someone who remembers the $N^{-1/2}$ law but not its origin. Ensemble equivalence fails only where $C_V$ diverges, which is exactly what happens at a critical point.",
      "vfy": "<dE^2> = kT^2 Cv; Cv=1.5Nk; <E>=1.5NkT -> ratio = sqrt(2/(3N)). Verified symbolically in sympy."
    },
    {
      "id": "TF-TH-A1-Q02",
      "sub": "quantum-stats",
      "concept": "fermi-energy-dimensionality",
      "diff": "forge",
      "q": "A degenerate ideal Fermi gas is confined to TWO dimensions. At $T=0$ the average energy per particle in terms of the Fermi energy is",
      "o": [
        "$\\dfrac{1}{3}E_F$",
        "$\\dfrac{3}{5}E_F$",
        "$\\dfrac{2}{3}E_F$",
        "$\\dfrac{1}{2}E_F$"
      ],
      "a": 3,
      "sol": "The density of states in $d$ dimensions for a non-relativistic dispersion goes as $g(E)\\propto E^{d/2-1}$. In two dimensions this is a CONSTANT, independent of energy, which is the defining peculiarity of the 2D electron gas. The average energy is then $\\langle E\\rangle=\\dfrac{\\int_0^{E_F}E\\,g\\,dE}{\\int_0^{E_F}g\\,dE}=\\dfrac{E_F}{2}$, the plain arithmetic midpoint, because every energy interval is equally weighted. Option B is the famous THREE-dimensional result $\\tfrac35E_F$, and it is the trap: it is quoted so often that candidates reproduce it reflexively without noticing the dimensionality stated in the stem. Working the general case once is the cure, since $\\langle E\\rangle/E_F=\\dfrac{d/2}{d/2+1}$ gives $\\tfrac13$ in 1D, $\\tfrac12$ in 2D and $\\tfrac35$ in 3D. The constant 2D density of states is not a curiosity: it is why the chemical potential of a 2D gas has a simple closed form at all temperatures, and it underlies the physics of inversion layers, quantum wells and the integer quantum Hall effect.",
      "vfy": "g(E) ~ E^(d/2-1); <E>/E_F = (d/2)/(d/2+1). d=1 -> 1/3, d=2 -> 1/2, d=3 -> 3/5. sympy integrated."
    },
    {
      "id": "TF-TH-A1-Q03",
      "sub": "laws-maxwell",
      "concept": "schottky-anomaly-peak",
      "diff": "forge",
      "q": "A system of $N$ non-interacting two-level units with splitting $\\epsilon$ shows a Schottky peak in its heat capacity. The temperature at which $C$ is maximum satisfies $k_BT_{\\max}\\approx$",
      "o": [
        "$\\epsilon$",
        "$2.40\\,\\epsilon$",
        "$0.417\\,\\epsilon$",
        "$0.5\\,\\epsilon$"
      ],
      "a": 2,
      "sol": "For a two-level system $C=Nk_B x^{2}\\dfrac{e^{x}}{\\left(1+e^{x}\\right)^{2}}$ with $x=\\epsilon/k_BT$. Maximising numerically gives $x_{\\max}=2.3994$, hence $k_BT_{\\max}=\\epsilon/2.3994=0.4168\\,\\epsilon$, and the peak height is $C_{\\max}=0.4393\\,Nk_B$. Option B is the trap and a well-designed one: $2.40$ is the root $x_{\\max}$ itself, so anyone who solves the maximisation correctly but forgets that $x$ is the INVERSE reduced temperature will select it. Reading off which variable was extremised is as much a part of the answer as the extremisation. The Schottky anomaly is the standard signature of a discrete level structure: the heat capacity vanishes exponentially as $e^{-\\epsilon/k_BT}$ at low temperature because the gap cannot be bridged, and falls off as $1/T^{2}$ at high temperature because both levels are equally populated and no further energy can be absorbed. A bounded spectrum can only store a bounded energy, which is also the origin of negative temperatures in nuclear spin systems.",
      "vfy": "C/Nk = x^2 e^x/(1+e^x)^2, x=eps/kT. Numerical max at x=2.39936 -> kT_max=0.41678 eps, C_max=0.43929 Nk."
    },
    {
      "id": "TF-TH-A1-Q04",
      "sub": "bec",
      "concept": "bec-condensate-fraction",
      "diff": "forge",
      "q": "An ideal Bose gas in three dimensions is cooled to $T=T_c/2$, where $T_c$ is the condensation temperature. The fraction of particles in the condensate is closest to",
      "o": [
        "$0.354$",
        "$0.875$",
        "$0.500$",
        "$0.646$"
      ],
      "a": 3,
      "sol": "Below $T_c$ the excited-state population follows $N_{\\mathrm{exc}}/N=\\left(T/T_c\\right)^{3/2}$, so the condensate fraction is $N_0/N=1-\\left(T/T_c\\right)^{3/2}$. At $T=T_c/2$ this gives $1-2^{-3/2}=1-0.3536=0.6464$. The exponent $3/2$ comes from counting excited states with the free particle density of states in 3D, and it is the whole content of the question. Option B uses an exponent of $3$ instead of $3/2$, which is the law for the ENERGY-like moments and for a harmonically trapped gas, not for the uniform-gas population; the distinction between a box and a trap changes the exponent and is a favourite examiner's hinge. Option A is $2^{-3/2}$ itself, the EXCITED fraction, and is the answer of someone who computes correctly but reports the complement. Reading which fraction is asked for is the last step of the calculation, not a formality. The abrupt macroscopic occupation of a single quantum state below $T_c$ is a purely statistical effect requiring no interaction whatsoever, which is what made Einstein's 1925 prediction so startling.",
      "vfy": "N0/N = 1-(T/Tc)^1.5 = 1-2^-1.5 = 0.646447 at T=Tc/2. Excited fraction 0.353553; exponent-3 trap 0.875."
    },
    {
      "id": "TF-TH-A1-Q05",
      "sub": "blackbody",
      "concept": "photon-gas-adiabat",
      "diff": "forge",
      "q": "A photon gas expands reversibly and adiabatically. The relation between pressure and volume along this process is",
      "o": [
        "$PV^{5/3}=\\mathrm{const}$",
        "$PV^{4/3}=\\mathrm{const}$",
        "$PV=\\mathrm{const}$",
        "$PV^{7/5}=\\mathrm{const}$"
      ],
      "a": 1,
      "sol": "For blackbody radiation $u=aT^{4}$, $P=u/3$ and $S=\\tfrac43aT^{3}V$. A reversible adiabat holds $S$ fixed, so $T^{3}V=\\mathrm{const}$, giving $T\\propto V^{-1/3}$. Substituting into $P=\\tfrac13aT^{4}$ yields $P\\propto V^{-4/3}$, that is $PV^{4/3}=\\mathrm{const}$. Sympy confirms the logarithmic derivative $d\\ln P/d\\ln V=-4/3$ exactly. Option A is the trap: $5/3$ is the adiabatic index of a monatomic IDEAL GAS, and the two systems are easy to conflate because both are 'simple' gases. They are not the same - a photon gas has $P=u/3$ rather than $P=2u/3$, because photons are ultrarelativistic, and that single factor is what changes the exponent. Option D is the diatomic value $7/5$, included for the same reason. Note that although the exponent coincides numerically with the $\\gamma$ of an ultrarelativistic ideal gas, a photon gas has no fixed particle number, so the agreement is a consequence of the equation of state rather than of any counting of degrees of freedom.",
      "vfy": "S ~ V T^3 const -> T ~ V^(-1/3); P = aT^4/3 -> P ~ V^(-4/3). sympy dlnP/dlnV = -4/3 exactly."
    },
    {
      "id": "TF-TH-A1-Q06",
      "sub": "laws-maxwell",
      "concept": "vdw-internal-pressure",
      "diff": "forge",
      "q": "For a van der Waals gas obeying $\\left(P+\\dfrac{a}{V^{2}}\\right)\\left(V-b\\right)=RT$ per mole, the internal pressure $\\left(\\partial U/\\partial V\\right)_T$ equals",
      "o": [
        "$\\dfrac{a}{V^{2}}$",
        "$-\\dfrac{a}{V^{2}}$",
        "$\\dfrac{RT}{V-b}$",
        "$0$"
      ],
      "a": 0,
      "sol": "The thermodynamic equation of state, obtained from a Maxwell relation, is $\\left(\\dfrac{\\partial U}{\\partial V}\\right)_T=T\\left(\\dfrac{\\partial P}{\\partial T}\\right)_V-P$. For the van der Waals gas $P=\\dfrac{RT}{V-b}-\\dfrac{a}{V^{2}}$, so $\\left(\\partial P/\\partial T\\right)_V=\\dfrac{R}{V-b}$ and the expression collapses to $\\dfrac{RT}{V-b}-\\dfrac{RT}{V-b}+\\dfrac{a}{V^{2}}=\\dfrac{a}{V^{2}}$, which sympy confirms. Note that the $b$ term cancels entirely: excluded volume does not contribute to the internal pressure, only the attractive $a$ term does. Option B has the right magnitude with the wrong sign, and the sign is the physics: $\\left(\\partial U/\\partial V\\right)_T>0$ means the internal energy RISES on isothermal expansion, because work must be done against the mutual attraction of the molecules. That is exactly why a real gas cools on free expansion while an ideal gas, option D, does not. This same $a/V^{2}$ is what makes the Joule coefficient non-zero and is the origin of the Joule-Thomson effect used in gas liquefaction.",
      "vfy": "(dU/dV)_T = T(dP/dT)_V - P = a/V^2 for vdW; sympy simplify gives a/V**2. b cancels; ideal gas gives 0."
    },
    {
      "id": "TF-TH-A1-Q07",
      "sub": "phase-transitions",
      "concept": "joule-thomson-inversion-vdw",
      "diff": "forge",
      "q": "Within the low-density van der Waals model, the Joule-Thomson inversion temperature is $T_{\\mathrm{inv}}=2a/Rb$. For nitrogen ($a=0.1408\\,\\mathrm{Pa\\,m^{6}mol^{-2}}$, $b=3.913\\times10^{-5}\\,\\mathrm{m^{3}mol^{-1}}$) this model predicts $T_{\\mathrm{inv}}$ closest to",
      "o": [
        "$621\\,\\mathrm{K}$",
        "$866\\,\\mathrm{K}$",
        "$433\\,\\mathrm{K}$",
        "$126\\,\\mathrm{K}$"
      ],
      "a": 1,
      "sol": "Substituting directly, $T_{\\mathrm{inv}}=\\dfrac{2\\times0.1408}{8.314\\times3.913\\times10^{-5}}=866\\,\\mathrm{K}$. Above this temperature throttling WARMS the gas and below it the gas cools, which is why nitrogen can be liquefied by simple Joule-Thomson expansion at room temperature while hydrogen and helium, whose inversion temperatures are $205\\,\\mathrm{K}$ and $45\\,\\mathrm{K}$, must be pre-cooled first. Two honest caveats belong with this number. First, the measured inversion temperature of nitrogen is about $621\\,\\mathrm{K}$, option A, so the simple van der Waals estimate overshoots by roughly forty percent - the model captures the mechanism but not the magnitude, and the stem therefore asks what THIS MODEL predicts. Second, $T_{\\mathrm{inv}}=2a/Rb$ is the low-density limit of a full inversion CURVE; the maximum inversion temperature is exactly twice the Boyle temperature $a/Rb$, a relation worth carrying. Option D is the critical temperature of nitrogen, a different quantity entirely.",
      "vfy": "2a/(Rb) = 2*0.1408/(8.3145*3.913e-5) = 865.5 K. Experimental N2 inversion ~621 K (model overestimates ~39%). Boyle T = a/Rb = 433 K; N2 critical T = 126 K."
    },
    {
      "id": "TF-TH-A1-Q08",
      "sub": "kinetic-theory",
      "concept": "mean-free-path-stp",
      "diff": "forge",
      "q": "Air at $0\\,{}^\\circ\\mathrm{C}$ and $1\\,\\mathrm{atm}$ has an effective molecular diameter $d=3.5\\times10^{-10}\\,\\mathrm{m}$. Its mean free path is closest to",
      "o": [
        "$0.68\\,\\mathrm{nm}$",
        "$97\\,\\mathrm{nm}$",
        "$6.8\\,\\mu\\mathrm{m}$",
        "$68\\,\\mathrm{nm}$"
      ],
      "a": 3,
      "sol": "The number density is $n=P/k_BT=\\dfrac{101325}{1.381\\times10^{-23}\\times273.15}=2.69\\times10^{25}\\,\\mathrm{m^{-3}}$, the Loschmidt number. The mean free path including the relative-velocity correction is $\\lambda=\\dfrac{1}{\\sqrt2\\pi d^{2}n}$, which evaluates to $68.4\\,\\mathrm{nm}$. Option B, $97\\,\\mathrm{nm}$, is the trap: it is exactly what one obtains by omitting the $\\sqrt2$, that is, by treating the target molecules as stationary rather than moving with the same Maxwell distribution as the projectile. The factor arises because the mean RELATIVE speed is $\\sqrt2$ times the mean speed, and forgetting it is the classic kinetic-theory error. The result is worth memorising as a benchmark: the mean free path in air at room conditions is a few tens of nanometres, roughly two hundred molecular diameters, which is why air behaves as a continuum in everyday flows. It also sets the Knudsen number, and it explains why a rough vacuum of $10^{-3}\\,\\mathrm{mbar}$ already pushes $\\lambda$ to centimetres, making molecular-flow pumping a different engineering problem.",
      "vfy": "n = P/kT = 2.6868e25 /m^3; lambda = 1/(sqrt(2) pi d^2 n) = 68.4 nm. Without sqrt(2): 96.7 nm."
    },
    {
      "id": "TF-TH-A1-Q09",
      "sub": "ising-critical",
      "concept": "ising-2d-exact-tc",
      "diff": "forge",
      "q": "For the two-dimensional Ising model on a square lattice with nearest-neighbour coupling $J$, Onsager's exact solution gives the critical temperature $k_BT_c/J$ equal to",
      "o": [
        "$2.269$",
        "$4$",
        "$1$",
        "$2.885$"
      ],
      "a": 0,
      "sol": "Onsager's 1944 solution gives $\\sinh\\left(2J/k_BT_c\\right)=1$, hence $k_BT_c/J=\\dfrac{2}{\\ln\\left(1+\\sqrt2\\right)}=2.269185$. Option B is the trap and it is the MEAN-FIELD prediction $k_BT_c=zJ$ with coordination number $z=4$. The comparison is the whole point of the question: mean-field theory overestimates $T_c$ by about seventy-six percent in two dimensions because it ignores the fluctuations that fight ordering, and the lower the dimensionality the worse it does. In one dimension it is catastrophically wrong, predicting $T_c=2J/k_B$ when the exact answer is that no finite-temperature transition exists at all; in three dimensions it is off by only about twenty percent; above four dimensions, the upper critical dimension, it becomes exact. Option D is the Bethe-Peierls estimate $2/\\ln2=2.885$, which corrects mean-field theory by treating one shell of neighbours exactly and lands much closer, though still high. Alongside $T_c$, the exact 2D solution delivers critical exponents $\\beta=1/8$, $\\gamma=7/4$ and a logarithmically divergent specific heat $\\alpha=0$, all of which differ sharply from the mean-field values $1/2$, $1$ and $0$ with a jump discontinuity.",
      "vfy": "sinh(2J/kTc)=1 -> kTc/J = 2/ln(1+sqrt2) = 2.269185. Mean-field zJ with z=4 gives 4. 2D exponents beta=1/8, gamma=7/4."
    },
    {
      "id": "TF-TH-A1-Q10",
      "sub": "engines-cycles",
      "concept": "otto-cycle-efficiency",
      "diff": "forge",
      "q": "An ideal Otto cycle operates with a compression ratio of $8$ using a diatomic working substance ($\\gamma=1.4$). Its thermal efficiency is closest to",
      "o": [
        "$75.0\\%$",
        "$56.5\\%$",
        "$87.5\\%$",
        "$43.5\\%$"
      ],
      "a": 1,
      "sol": "The Otto efficiency depends only on the compression ratio and the adiabatic index, $\\eta=1-r^{1-\\gamma}=1-8^{-0.4}=1-0.4353=0.5647$, so about $56.5\\%$. Option C, $87.5\\%$, is the trap: it is $1-1/r$, which is what a candidate writes who remembers that efficiency rises with compression ratio but drops the exponent $\\gamma-1$ entirely. Option A is the same formula evaluated with the MONATOMIC index $\\gamma=5/3$, and it is a reasonable-looking answer that fails only because the stem specifies a diatomic gas - a reminder that $\\gamma$ must be read from the problem rather than assumed. The physical lesson behind the algebra is that the Otto efficiency is independent of the heat added and of the load, depending only on geometry and on the gas, which is why engine designers chase compression ratio. Option D is the complement $r^{1-\\gamma}=0.435$, the fraction of the heat REJECTED rather than converted. The limit is set by pre-ignition of the fuel-air mixture, which is exactly what octane rating measures, and it is why Diesel engines, compressing air alone, can run at ratios above $20$.",
      "vfy": "eta = 1 - r^(1-gamma) = 1 - 8^-0.4 = 0.564724. Traps: 1-1/r = 0.875; gamma=5/3 gives 0.750."
    },
    {
      "id": "TF-TH-A1-Q11",
      "sub": "blackbody",
      "concept": "wien-displacement-frequency-trap",
      "diff": "forge",
      "q": "The Sun's photosphere radiates approximately as a blackbody at $5800\\,\\mathrm{K}$. Using Wien's displacement law in the WAVELENGTH form, the spectral peak lies closest to",
      "o": [
        "$500\\,\\mathrm{nm}$",
        "$1000\\,\\mathrm{nm}$",
        "$880\\,\\mathrm{nm}$",
        "$5000\\,\\mathrm{nm}$"
      ],
      "a": 0,
      "sol": "Wien's displacement law in wavelength form is $\\lambda_{\\max}T=2.898\\times10^{-3}\\,\\mathrm{m\\,K}$, giving $\\lambda_{\\max}=2.898\\times10^{-3}/5800=5.00\\times10^{-7}\\,\\mathrm{m}=500\\,\\mathrm{nm}$, in the green, near the peak of human photopic sensitivity. Option C is the trap and it is a subtle, genuinely instructive one: the FREQUENCY form of the law peaks at a different place. The transcendental equation is $xe^{x}/\\left(e^{x}-1\\right)=5$ for the wavelength form, root $x=4.9651$, but $=3$ for the frequency form, root $x=2.8214$, and converting that frequency peak to a wavelength gives $880\\,\\mathrm{nm}$, well into the infrared. Both are correct answers to different questions. The discrepancy is not a paradox but a consequence of the Jacobian $d\\nu=-\\left(c/\\lambda^{2}\\right)d\\lambda$: a spectral DENSITY depends on the variable it is measured against, so 'where the spectrum peaks' is meaningless until one says peaks per unit what. Option D is a decade slip in the displacement constant, using $2.898\\times10^{-2}$ in place of $2.898\\times10^{-3}\\,\\mathrm{m\\,K}$.",
      "vfy": "lambda_max = 2.8978e-3/5800 = 499.6 nm. Wavelength-form root x=4.96511; frequency-form root x=2.82144 -> equivalent 879 nm. Jacobian dnu = -(c/lambda^2) dlambda explains the difference."
    },
    {
      "id": "TF-TH-A1-Q12",
      "sub": "quantum-stats",
      "concept": "diatomic-heat-capacity-freezeout",
      "diff": "forge",
      "q": "For gaseous hydrogen with rotational temperature $\\Theta_r\\approx85\\,\\mathrm{K}$ and vibrational temperature $\\Theta_v\\approx6300\\,\\mathrm{K}$, the molar heat capacity $C_V/R$ at $300\\,\\mathrm{K}$ is closest to",
      "o": [
        "$3.5$",
        "$3.0$",
        "$2.5$",
        "$1.5$"
      ],
      "a": 2,
      "sol": "At $300\\,\\mathrm{K}$ the gas is well above $\\Theta_r=85\\,\\mathrm{K}$, so the two rotational degrees of freedom are fully excited, but far below $\\Theta_v=6300\\,\\mathrm{K}$, so the vibrational mode is frozen out and contributes essentially nothing. Counting three translational and two rotational quadratic degrees of freedom gives $C_V=\\tfrac52R$. Option A is the trap: it adds the vibrational contribution, which for a harmonic mode is a full $R$ rather than $\\tfrac12R$ because vibration carries BOTH kinetic and potential quadratic terms. That mode only switches on near and above $6300\\,\\mathrm{K}$, by which point hydrogen has largely dissociated. Option D is the monatomic value, appropriate only below about $85\\,\\mathrm{K}$ where rotation itself freezes out. The staircase in $C_V(T)$ for hydrogen was a genuine crisis for classical physics, since equipartition permits no temperature dependence at all; only quantised energy levels with spacings compared against $k_BT$ explain why degrees of freedom can switch off.",
      "vfy": "T=300K: 3 translational + 2 rotational active -> Cv = 2.5R. Vibration (worth 1R, not 0.5R) frozen since T << Theta_v=6300K. Below Theta_r=85K only 1.5R."
    }
  ]
});
