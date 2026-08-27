
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
NU.meta.scheme.forge = { p: 5, n: -1.25 };
NU.mocks.push({
  "id": "TF-NU-A1",
  "lane": "nuclear",
  "title": "APEX FORGE I - Shell Structure, Decay Kinematics, Thresholds & Barriers",
  "focus": [
    "conservation-quark",
    "decay-activity",
    "decay-kinematics",
    "detectors-accelerators",
    "fission-fusion",
    "reactions-qvalue",
    "semf-binding",
    "shell-model"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-NU-A1-Q01",
      "sub": "shell-model",
      "concept": "shell-model-ground-state-spin",
      "diff": "forge",
      "q": "In the extreme single-particle shell model, the ground-state spin and parity of $^{27}_{13}\\mathrm{Al}$ is predicted to be",
      "o": [
        "$\\tfrac12^{+}$",
        "$\\tfrac32^{+}$",
        "$\\tfrac52^{+}$",
        "$\\tfrac52^{-}$"
      ],
      "a": 2,
      "sol": "With $Z=13$ the protons fill $1s_{1/2}$ (2), $1p_{3/2}$ (4), $1p_{1/2}$ (2) and $1d_{5/2}$ (6) in sequence, accounting for $2+4+2+6=14$ - one more than $13$. The last proton therefore sits alone in an unfilled $1d_{5/2}$ orbital, and since the $N=14$ neutrons pair to $J=0$, the ground state is $J^{\\pi}=\\tfrac52^{+}$. The parity is $\\left(-1\\right)^{\\ell}$ with $\\ell=2$ for a $d$ orbital, hence positive, and this measurement agrees with experiment. Option D pairs the correct $J$ with the wrong parity, a slip that follows from forgetting that parity depends on $\\ell$ alone and not on $j$; it is worth checking separately every time. The rule that even-even nuclei have $J^{\\pi}=0^{+}$ and that odd-$A$ nuclei take the $j$ of the last unpaired nucleon is the workhorse of the shell model, and its successes at magic numbers $2,8,20,28,50,82,126$ are what forced acceptance of the strong spin-orbit coupling that Goeppert-Mayer and Jensen introduced.",
      "vfy": "Z=13: 1s1/2(2)+1p3/2(4)+1p1/2(2)=8, then 1d5/2 holds 6 -> 13th proton in d5/2. J=5/2, parity=(-1)^2=+. Experimental 27Al ground state is 5/2+."
    },
    {
      "id": "TF-NU-A1-Q02",
      "sub": "shell-model",
      "concept": "schmidt-magnetic-moment",
      "diff": "forge",
      "q": "For an odd-neutron nucleus whose last neutron occupies a $j=\\ell+\\tfrac12$ orbital, the Schmidt value of the magnetic moment is $\\mu=\\tfrac12g_s^{(n)}\\mu_N$ with $g_s^{(n)}=-3.826$. For $^{17}\\mathrm{O}$ this predicts",
      "o": [
        "$+1.913\\,\\mu_N$",
        "$-1.913\\,\\mu_N$",
        "$-0.765\\,\\mu_N$",
        "$0$"
      ],
      "a": 1,
      "sol": "For a $j=\\ell+\\tfrac12$ orbital the Schmidt formula reduces to $\\mu=\\left(\\ell g_\\ell+\\tfrac12g_s\\right)\\mu_N$. A neutron is uncharged so $g_\\ell=0$, leaving $\\mu=\\tfrac12g_s^{(n)}\\mu_N=\\tfrac12\\left(-3.826\\right)=-1.913\\,\\mu_N$. The last neutron in $^{17}\\mathrm{O}$ sits in $1d_{5/2}$, which indeed has $j=\\ell+\\tfrac12$ with $\\ell=2$. The measured moment is $-1.894\\,\\mu_N$, so the single-particle estimate is right to about one percent - unusually good, and the reason $^{17}\\mathrm{O}$ is the textbook illustration. Option A loses the sign, which is not a detail: the negative moment is a direct consequence of the neutron's negative $g_s$, itself evidence of internal quark structure, since a genuinely elementary neutral Dirac particle would have no moment at all, as option D would have it. Most nuclei fall BETWEEN the two Schmidt lines for $j=\\ell\\pm\\tfrac12$ rather than on them, because configuration mixing, meson-exchange currents and core polarisation quench the free-nucleon $g_s$ by roughly ten percent.",
      "vfy": "mu = l*g_l + 0.5*g_s with g_l(neutron)=0, g_s=-3.826 -> -1.913 mu_N. Experiment for 17O: -1.894 mu_N (1.0% gap). Last neutron in 1d5/2, j=l+1/2."
    },
    {
      "id": "TF-NU-A1-Q03",
      "sub": "semf-binding",
      "concept": "semf-stability-isobar",
      "diff": "forge",
      "q": "Using the semi-empirical mass formula with Coulomb coefficient $a_C=0.711\\,\\mathrm{MeV}$ and asymmetry coefficient $a_A=23.7\\,\\mathrm{MeV}$, the most stable charge for the isobar $A=27$ is given by $Z_{\\min}=\\dfrac{A}{2+a_CA^{2/3}/2a_A}$, which evaluates to",
      "o": [
        "$13$",
        "$12.0$",
        "$13.5$",
        "$12.6$"
      ],
      "a": 3,
      "sol": "Substituting $A=27$, $A^{2/3}=9$, so the denominator is $2+\\dfrac{0.711\\times9}{2\\times23.7}=2+0.1350=2.1350$ and $Z_{\\min}=27/2.1350=12.646$. The nearest integer is $13$, and indeed $^{27}\\mathrm{Al}$ with $Z=13$ is the only stable $A=27$ isobar, while $^{27}\\mathrm{Mg}$ beta-decays to it. Option C is the trap of writing $A/2$ and rounding, that is, of ignoring the Coulomb term altogether: for light nuclei $Z\\approx A/2$ is nearly right, and the question is calibrated so that the difference between $13.5$ and $12.65$ is exactly the Coulomb correction. That correction grows as $A^{2/3}$ relative to the asymmetry term, which is why the valley of stability bends steadily away from $N=Z$ towards neutron excess, reaching $Z/A\\approx0.4$ near uranium. Option A is the integer charge of the stable nuclide this calculation POINTS to, but the stem asks for the value the formula itself returns, which is not an integer; reading which of the two is wanted matters as much as the arithmetic.",
      "vfy": "Z_min = 27/(2 + 0.711*9/(2*23.7)) = 27/2.13500 = 12.646. Nearest integer 13 = stable 27Al. A/2 = 13.5."
    },
    {
      "id": "TF-NU-A1-Q04",
      "sub": "conservation-quark",
      "concept": "weak-decay-selection-rules",
      "diff": "forge",
      "q": "The decay $\\Sigma^{-}\\rightarrow n+\\pi^{-}$ is observed with a lifetime of order $10^{-10}\\,\\mathrm{s}$. This is because the process",
      "o": [
        "changes strangeness by one unit and so can proceed only weakly",
        "violates baryon number and is therefore suppressed",
        "is electromagnetic, conserving strangeness",
        "is strong, but suppressed by the small phase space"
      ],
      "a": 0,
      "sol": "The $\\Sigma^{-}$ has strangeness $S=-1$ while the neutron and the $\\pi^{-}$ both have $S=0$, so the decay carries $\\Delta S=+1$. Strangeness is conserved by the strong and electromagnetic interactions and violated only by the weak interaction, so this channel is closed to the strong force no matter how much phase space is available. The lifetime is the fingerprint: strong decays run at $10^{-23}\\,\\mathrm{s}$, electromagnetic ones at $10^{-16}$ to $10^{-19}\\,\\mathrm{s}$, and weak ones from $10^{-13}\\,\\mathrm{s}$ upwards, so a measured $10^{-10}\\,\\mathrm{s}$ is by itself almost conclusive. Option D is the trap, because the phase space here is in fact generous, with a $Q$ value near $80\\,\\mathrm{MeV}$; invoking phase space to explain a factor of $10^{13}$ is never credible. Option B is simply wrong on the bookkeeping, since baryon number is $+1$ on both sides. The useful contrast is $\\Sigma^{0}\\rightarrow\\Lambda^{0}+\\gamma$, which conserves strangeness, proceeds electromagnetically, and lives only $7\\times10^{-20}\\,\\mathrm{s}$.",
      "vfy": "Sigma-: S=-1, B=+1. n + pi-: S=0, B=+1. dS=+1 -> weak only. Lifetime 1.48e-10 s matches weak scale. Q value ~81 MeV so phase space is not the limiter."
    },
    {
      "id": "TF-NU-A1-Q05",
      "sub": "decay-kinematics",
      "concept": "alpha-decay-recoil-energy",
      "diff": "forge",
      "q": "$^{226}\\mathrm{Ra}$ decays by alpha emission to $^{222}\\mathrm{Rn}$ with a total disintegration energy $Q=4.871\\,\\mathrm{MeV}$. The kinetic energy carried by the alpha particle is closest to",
      "o": [
        "$4.871\\,\\mathrm{MeV}$",
        "$4.784\\,\\mathrm{MeV}$",
        "$0.086\\,\\mathrm{MeV}$",
        "$2.436\\,\\mathrm{MeV}$"
      ],
      "a": 1,
      "sol": "Momentum conservation in the rest frame of the parent shares $Q$ between the alpha and the recoiling daughter in inverse proportion to their masses, $T_\\alpha=Q\\dfrac{M_D}{M_D+m_\\alpha}=4.871\\times\\dfrac{222.018}{226.020}=4.784\\,\\mathrm{MeV}$, matching the tabulated value. The daughter takes the remaining $0.086\\,\\mathrm{MeV}$, option C, which is small but far from negligible - it is enough to displace the recoiling atom from a crystal lattice site, a mechanism behind radiation damage in nuclear waste forms and behind radon's escape from mineral grains. Option A is the trap of equating $T_\\alpha$ with $Q$, which is the natural default if recoil is forgotten; here the error is $1.8\\%$, comfortably larger than modern spectroscopic resolution, so it cannot be waved away. Option D splits the energy equally, as if the two fragments shared kinetic energy rather than momentum. The two-body kinematics also guarantees that alpha spectra are sharp LINES, in stark contrast to the continuous beta spectrum whose three-body character forced Pauli to propose the neutrino.",
      "vfy": "T_alpha = Q*M_D/(M_D+m_alpha) = 4.87062*222.0176/226.0202 = 4.7844 MeV. Recoil 0.0863 MeV (1.77% of Q). Literature T_alpha(226Ra) = 4.784 MeV."
    },
    {
      "id": "TF-NU-A1-Q06",
      "sub": "detectors-accelerators",
      "concept": "mossbauer-recoil-energy",
      "diff": "forge",
      "q": "The $14.4\\,\\mathrm{keV}$ Mossbauer transition in $^{57}\\mathrm{Fe}$ has a natural linewidth of about $5\\times10^{-9}\\,\\mathrm{eV}$. The free-atom recoil energy for this gamma emission is closest to",
      "o": [
        "$2\\times10^{-6}\\,\\mathrm{eV}$",
        "$5\\times10^{-9}\\,\\mathrm{eV}$",
        "$14.4\\,\\mathrm{keV}$",
        "$2\\times10^{-3}\\,\\mathrm{eV}$"
      ],
      "a": 3,
      "sol": "The recoil energy of a free nucleus emitting a photon of energy $E_\\gamma$ is $E_R=\\dfrac{E_\\gamma^{2}}{2Mc^{2}}$. With $E_\\gamma=14.4125\\,\\mathrm{keV}$ and $Mc^{2}=56.935\\times931.494\\,\\mathrm{MeV}=5.303\\times10^{10}\\,\\mathrm{eV}$, this gives $E_R=1.96\\times10^{-3}\\,\\mathrm{eV}$, that is about $2\\,\\mathrm{meV}$. Option A is the trap, off by the factor of $10^{3}$ that separates meV from micro-eV, and unit slips of exactly this kind are what the question is testing. The comparison that matters is the ratio: the recoil is roughly $4\\times10^{5}$ times the natural linewidth, so a free emitting atom shifts its line entirely off resonance and resonant absorption by an identical nucleus becomes impossible. Mossbauer's discovery was that in a SOLID a fraction of emissions - the recoil-free fraction, governed by the Debye-Waller factor - transfer momentum to the crystal as a whole, whose enormous mass makes $E_R$ vanish. The resulting resonance is sharp to about one part in $10^{12}$, sensitive enough that Pound and Rebka measured the gravitational redshift over $22.5\\,\\mathrm{m}$.",
      "vfy": "E_R = E^2/(2Mc^2) = (14412.5 eV)^2/(2*56.9354*931.494e6 eV) = 1.958e-3 eV = 1.96 meV. Ratio to linewidth 5e-9 eV is about 3.9e5."
    },
    {
      "id": "TF-NU-A1-Q07",
      "sub": "decay-activity",
      "concept": "geiger-nuttall-systematics",
      "diff": "forge",
      "q": "Among alpha emitters, $^{212}\\mathrm{Po}$ ($Q=8.95\\,\\mathrm{MeV}$) has a half-life of $0.3\\,\\mu\\mathrm{s}$ while $^{232}\\mathrm{Th}$ ($Q=4.08\\,\\mathrm{MeV}$) lives $1.4\\times10^{10}\\,\\mathrm{y}$. This span of $24$ orders of magnitude for a factor-of-two change in $Q$ is explained by",
      "o": [
        "angular momentum selection rules forbidding the $^{232}\\mathrm{Th}$ decay",
        "the difference in nuclear radius between the two isotopes",
        "the exponential sensitivity of barrier tunnelling to $Q$",
        "the much larger phase-space volume available to $^{212}\\mathrm{Po}$"
      ],
      "a": 2,
      "sol": "The decay constant factorises into an assault frequency times a Gamow tunnelling probability, $\\lambda\\approx f\\exp\\left(-2G\\right)$ with the Gamow factor $G\\propto Z_D/\\sqrt{Q}$. Because $Q$ enters inside an exponential and under a square root, a modest increase in $Q$ produces an enormous increase in rate: this is the content of the Geiger-Nuttall relation, $\\log_{10}t_{1/2}=a Z_D/\\sqrt{Q}+b$, which plots as a straight line over more than twenty decades. Option D is the trap, and it is worth dismissing quantitatively rather than by instinct: two-body phase space scales only as a low power of $Q$, so it can account for perhaps one or two orders of magnitude, never twenty-four. Option B fails for the same reason, since the radii differ by only three percent. Gamow's 1928 explanation was the first application of quantum tunnelling to nuclear physics and resolved what had been a genuine paradox, namely that alpha particles escape with energies far below the Coulomb barrier they must cross.",
      "vfy": "Gamow: log t ~ Z/sqrt(Q). Q from 4.08 to 8.95 MeV (factor 2.19) spans 0.3us to 1.4e10y = 24 decades. Phase space alone scales as a low power of Q and cannot explain this."
    },
    {
      "id": "TF-NU-A1-Q08",
      "sub": "reactions-qvalue",
      "concept": "reaction-threshold-energy",
      "diff": "forge",
      "q": "The reaction $^{7}\\mathrm{Li}(p,n)^{7}\\mathrm{Be}$ has $Q=-1.644\\,\\mathrm{MeV}$. The minimum kinetic energy a proton must have in the laboratory, with the lithium at rest, is closest to",
      "o": [
        "$1.880\\,\\mathrm{MeV}$",
        "$1.644\\,\\mathrm{MeV}$",
        "$3.288\\,\\mathrm{MeV}$",
        "$1.408\\,\\mathrm{MeV}$"
      ],
      "a": 0,
      "sol": "An endothermic reaction needs more than $\\left|Q\\right|$ in the laboratory, because momentum conservation forces the products to keep moving forward and that centre-of-mass motion is kinetic energy unavailable for the reaction. The non-relativistic threshold is $E_{\\mathrm{th}}=\\left|Q\\right|\\left(1+\\dfrac{m_p}{M_{\\mathrm{target}}}\\right)=1.644\\times\\left(1+\\dfrac{1.008}{7.016}\\right)=1.880\\,\\mathrm{MeV}$, in agreement with the measured value. Option B is the trap, and it is the answer of anyone who equates threshold with $\\left|Q\\right|$; the $23\\%$ shortfall here would mean seeing no neutrons at all. The correction is largest for light targets and negligible for heavy ones, since a heavy target barely recoils. This particular reaction is a workhorse: just above threshold the neutrons emerge in a narrow forward cone with tunable energy, making it a standard laboratory source for neutron time-of-flight work and for boron neutron capture therapy. Option D flips the SIGN inside the bracket, giving $\\left|Q\\right|\\left(1-m_p/M\\right)$; it lies BELOW $\\left|Q\\right|$ and so cannot be a threshold at all.",
      "vfy": "E_th = |Q|(1+m_p/M_target) = 1.644*(1+1.00783/7.01600) = 1.8802 MeV. Literature 1.880 MeV. |Q| alone = 1.644."
    },
    {
      "id": "TF-NU-A1-Q09",
      "sub": "detectors-accelerators",
      "concept": "detector-energy-resolution",
      "diff": "forge",
      "q": "A high-purity germanium detector and a NaI(Tl) scintillator both record the $1.33\\,\\mathrm{MeV}$ line of $^{60}\\mathrm{Co}$. The approximate ratio of their energy resolutions (NaI FWHM divided by Ge FWHM) is",
      "o": [
        "$\\sim1$, since resolution is set by the source",
        "$\\sim3$",
        "$\\sim45$",
        "$\\sim1000$"
      ],
      "a": 2,
      "sol": "Germanium achieves about $2\\,\\mathrm{keV}$ FWHM at $1.33\\,\\mathrm{MeV}$, a relative resolution of $0.15\\%$, whereas NaI(Tl) manages roughly $90\\,\\mathrm{keV}$, about $7\\%$; the ratio is therefore near $45$. The origin is the number of information carriers. Creating one electron-hole pair in germanium costs only about $3\\,\\mathrm{eV}$, so a $1.33\\,\\mathrm{MeV}$ photon liberates some $4\\times10^{5}$ carriers, while in NaI roughly $100\\,\\mathrm{eV}$ is needed per detected photoelectron, yielding only around $10^{4}$. Statistical fluctuation goes as $\\sqrt{N}$, so the resolution ratio follows the square root of the carrier ratio, further modified by the Fano factor, which is about $0.1$ in germanium and near unity in a scintillator. Option A is the trap: the intrinsic linewidth of a nuclear gamma is many orders of magnitude narrower than either detector's response, so what is measured is entirely instrumental. The practical trade-off is that NaI is cheap, dense and runs at room temperature, while germanium must be cooled but can resolve the $1.173$ and $1.333\\,\\mathrm{MeV}$ cobalt lines cleanly.",
      "vfy": "Ge ~2 keV FWHM at 1.33 MeV (0.15%); NaI ~90 keV (7%). Ratio ~45. e-h pair energy 2.96 eV in Ge vs ~100 eV per photoelectron in NaI; Fano factor 0.1 vs ~1."
    },
    {
      "id": "TF-NU-A1-Q10",
      "sub": "fission-fusion",
      "concept": "fission-power-rate",
      "diff": "forge",
      "q": "A reactor produces $1\\,\\mathrm{W}$ of thermal power from $^{235}\\mathrm{U}$ fission, each event releasing about $200\\,\\mathrm{MeV}$. The required fission rate is closest to",
      "o": [
        "$3.1\\times10^{10}\\,\\mathrm{s^{-1}}$",
        "$6.2\\times10^{18}\\,\\mathrm{s^{-1}}$",
        "$3.1\\times10^{13}\\,\\mathrm{s^{-1}}$",
        "$200\\,\\mathrm{s^{-1}}$"
      ],
      "a": 0,
      "sol": "One fission releases $200\\,\\mathrm{MeV}=200\\times10^{6}\\times1.602\\times10^{-19}=3.204\\times10^{-11}\\,\\mathrm{J}$. Delivering one joule per second therefore requires $1/3.204\\times10^{-11}=3.12\\times10^{10}$ fissions per second. This is a number worth carrying: about $3\\times10^{10}$ fissions per second per watt, so a $3\\,\\mathrm{GW}$ thermal core sustains roughly $10^{20}$ fissions each second and consumes close to $3\\,\\mathrm{kg}$ of $^{235}\\mathrm{U}$ per day. Option C is the trap arising from treating the energy as $200\\,\\mathrm{keV}$ rather than $200\\,\\mathrm{MeV}$, that is, from dropping a factor of $10^{3}$ - a pure unit error, and the most common one in reactor arithmetic. Option B is $1/e=6.24\\times10^{18}$, the number of electron-volts in one joule, which appears if the factor $200\\times10^{6}$ is omitted from the denominator entirely. It is also worth noting that only about $190\\,\\mathrm{MeV}$ of the total is recoverable as heat, since neutrinos from fission-product beta decay carry roughly $10\\,\\mathrm{MeV}$ out of the core entirely.",
      "vfy": "200 MeV = 3.2044e-11 J. Rate = 1/3.2044e-11 = 3.1207e10 fissions/s/W. A 3 GWth core: ~9.4e19 /s."
    },
    {
      "id": "TF-NU-A1-Q11",
      "sub": "decay-activity",
      "concept": "dead-time-correction",
      "diff": "forge",
      "q": "A detector with a non-paralysable dead time of $20\\,\\mu\\mathrm{s}$ registers an observed count rate of $1.0\\times10^{4}\\,\\mathrm{s^{-1}}$. The true interaction rate is",
      "o": [
        "$1.0\\times10^{4}\\,\\mathrm{s^{-1}}$",
        "$0.83\\times10^{4}\\,\\mathrm{s^{-1}}$",
        "$5.0\\times10^{4}\\,\\mathrm{s^{-1}}$",
        "$1.25\\times10^{4}\\,\\mathrm{s^{-1}}$"
      ],
      "a": 3,
      "sol": "For a non-paralysable detector the observed rate relates to the true rate by $m=\\dfrac{n}{1+n\\tau}$, which inverts to $n=\\dfrac{m}{1-m\\tau}$. With $m=10^{4}\\,\\mathrm{s^{-1}}$ and $\\tau=20\\,\\mu\\mathrm{s}$ the product $m\\tau=0.20$, so $n=10^{4}/0.80=1.25\\times10^{4}\\,\\mathrm{s^{-1}}$: the detector is losing a full twenty percent of the events. Option B is the trap of running the relation backwards, computing $m/\\left(1+m\\tau\\right)$ as though the observed rate were the true one, and it fails a basic sanity check - the true rate must always EXCEED the observed one, so any answer below $10^{4}$ can be rejected before any arithmetic is done. That habit of checking the direction of a correction is worth more than the formula itself. The non-paralysable model assumes events during dead time are simply lost; the paralysable model, where each event re-triggers the dead period, instead gives $m=ne^{-n\\tau}$, which is double-valued and passes through a maximum, so a paralysable detector in an intense field can report a deceptively LOW rate.",
      "vfy": "Non-paralysable: n = m/(1-m*tau) = 1e4/(1-1e4*20e-6) = 1e4/0.8 = 1.25e4 /s. 20% loss. Paralysable model m = n exp(-n tau) is double-valued."
    },
    {
      "id": "TF-NU-A1-Q12",
      "sub": "fission-fusion",
      "concept": "coulomb-barrier-fusion",
      "diff": "forge",
      "q": "For deuterium-tritium fusion the Coulomb barrier, estimated as $V_C=\\dfrac{1.44\\,\\mathrm{MeV\\,fm}\\cdot Z_1Z_2}{R_1+R_2}$ with $R=1.2A^{1/3}\\,\\mathrm{fm}$, is about $0.44\\,\\mathrm{MeV}$. Yet fusion reactors aim to operate at ion temperatures near $10\\,\\mathrm{keV}$. The resolution is that",
      "o": [
        "the barrier calculation is wrong by two orders of magnitude",
        "quantum tunnelling lets the high-energy tail of the Maxwell distribution react",
        "$10\\,\\mathrm{keV}$ exceeds the barrier once relativistic corrections are applied",
        "the strong force cancels the Coulomb repulsion at all separations"
      ],
      "a": 1,
      "sol": "The barrier is $V_C=\\dfrac{1.44\\times1\\times1}{1.2\\left(2^{1/3}+3^{1/3}\\right)}=\\dfrac{1.44}{3.242}=0.44\\,\\mathrm{MeV}$, some forty times the design temperature, so on a purely classical reading no fusion could occur at all. Two effects rescue it, and both are essential. First, $10\\,\\mathrm{keV}$ is a MEAN thermal energy; the Maxwell-Boltzmann distribution has an exponential tail, so a small fraction of ions carries far more. Second and more importantly, nuclei tunnel through the barrier rather than climbing it, with a Gamow factor $\\exp\\left(-\\sqrt{E_G/E}\\right)$. The product of the falling Maxwell tail and the rising tunnelling probability peaks at the Gamow window, well above the mean energy but far below $V_C$. Option C is the trap: relativistic corrections are utterly negligible at $10\\,\\mathrm{keV}$ for an ion of GeV rest mass, and invoking relativity where $v/c\\sim0.003$ is a reliable sign of a misdiagnosed problem. Option D misstates the strong force, whose range is about $1\\,\\mathrm{fm}$, so it acts only after the barrier has been crossed.",
      "vfy": "V_C = 1.44/(1.2*(2^(1/3)+3^(1/3))) = 1.44/3.2426 = 0.4441 MeV. kT=10 keV is 44x smaller. v/c at 10 keV for deuteron ~0.0033, so relativity is irrelevant. Strong-force range ~1 fm."
    }
  ]
});
