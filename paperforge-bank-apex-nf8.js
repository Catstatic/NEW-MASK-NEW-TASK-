window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-8"] = {
  "id": "pf-apex-nf-8",
  "label": "APEX TEXT VIII — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N8",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 8. Minimum deviation and Fermat stationarity, radiation pressure, Pauli paramagnetism, Stefan-Boltzmann, Lorentz field invariants, Raman selection rules, adiabatic invariants, the grand ensemble, error propagation, the beta spectrum and slew-rate limiting. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 5,
    "MCQ": 4,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN8-01",
      "lane": "optics",
      "sub": "prism-minimum-deviation",
      "type": "NAT",
      "stem": "An equilateral glass prism (apex angle $A=60\\,{}^\\circ$) has refractive index $n=1.50$. At minimum deviation $n=\\dfrac{\\sin\\!\\left(\\dfrac{A+\\delta_{\\min}}{2}\\right)}{\\sin\\!\\left(\\dfrac{A}{2}\\right)}$. The angle of minimum deviation $\\delta_{\\min}$, in degrees (one decimal place), is",
      "opts": [],
      "ans": "36.8 to 37.6",
      "sol": "Substituting, $\\sin\\!\\left(\\dfrac{60+\\delta_{\\min}}{2}\\right)=1.50\\sin30\\,{}^\\circ=0.750$, so $\\dfrac{60+\\delta_{\\min}}{2}=\\arcsin(0.750)=48.59\\,{}^\\circ$ and $\\delta_{\\min}=2(48.59)-60=37.2\\,{}^\\circ$. At minimum deviation the ray passes symmetrically, so the internal refraction angle is $A/2=30\\,{}^\\circ$ at each face and the angle of incidence equals the angle of emergence, $i=\\dfrac{A+\\delta_{\\min}}{2}=48.6\\,{}^\\circ$. Traps: forgetting the halving and computing $\\arcsin(0.75)-60$, which gives a negative angle; and quoting $48.6\\,{}^\\circ$, which is the angle of INCIDENCE at minimum deviation, not the deviation itself.",
      "tags": [
        "prism",
        "minimum deviation",
        "refraction"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-02",
      "lane": "optics",
      "sub": "fermat-principle",
      "type": "MCQ",
      "stem": "Fermat's principle governs the path taken by a light ray between two fixed points. The correct statement of the principle is that the ray follows a path for which the optical path length is",
      "opts": [
        "an absolute minimum, so light always takes the quickest route",
        "a minimum of the GEOMETRIC path length in space",
        "a minimum, but only for reflection; refraction instead obeys a maximum principle",
        "STATIONARY with respect to small variations of the path, which may be a minimum, a maximum or a saddle"
      ],
      "ans": 3,
      "sol": "The principle is a stationarity condition, $\\delta\\!\\int n\\,ds=0$, not a minimum condition. The minimum case is merely the most familiar one. A clean counterexample: for two points at the foci of a concave ELLIPSOIDAL mirror every reflected path has exactly the same length, so the path is stationary but not a strict minimum; deform the mirror to lie inside the ellipse and the actual ray path becomes a local MAXIMUM among neighbouring paths. Option B fails because the quantity that is stationary is the OPTICAL path $\\int n\\,ds$, weighted by refractive index - which is exactly why light bends at an interface instead of running straight. Option C is invented. Written as stationarity, Fermat's principle is the optical counterpart of the principle of least action, and the same caveat applies there.",
      "tags": [
        "Fermat principle",
        "stationary path",
        "optical path length"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN8-03",
      "lane": "em",
      "sub": "radiation-pressure",
      "type": "NAT",
      "stem": "Sunlight of intensity $S=1361\\,\\mathrm{W\\,m^{-2}}$ falls at normal incidence on a PERFECTLY REFLECTING solar sail. Taking $c=3.00\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$, the radiation pressure on the sail, in micropascals (two decimal places), is",
      "opts": [],
      "ans": "8.90 to 9.20",
      "sol": "For a perfect absorber the momentum delivered per unit time per unit area is $S/c$. A perfect reflector REVERSES the photon momentum, so the impulse is doubled: $P=\\dfrac{2S}{c}=\\dfrac{2(1361)}{3.00\\times10^{8}}=9.07\\times10^{-6}\\,\\mathrm{Pa}=9.07\\,\\mu\\mathrm{Pa}$. The trap is dropping the factor $2$ and quoting $4.54\\,\\mu\\mathrm{Pa}$, the absorbing case. For scale, this pressure is about ten orders of magnitude below atmospheric, so a useful sail must be enormous and extremely light - but the thrust never runs out, which is what makes the concept attractive for long missions. Note also that a reflective sail feels twice the force of a black one, so a shiny sail is worth building.",
      "tags": [
        "radiation pressure",
        "photon momentum",
        "solar sail"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-04",
      "lane": "solid",
      "sub": "pauli-paramagnetism",
      "type": "MCQ",
      "stem": "The conduction electrons of a simple metal give rise to Pauli spin paramagnetism. Compared with the Curie paramagnetism of a dilute set of localised moments, the Pauli susceptibility is",
      "opts": [
        "much smaller and nearly INDEPENDENT of temperature, because only the electrons within about $k_BT$ of the Fermi energy can reorient their spins",
        "much larger, and follows a Curie law $\\chi\\propto1/T$",
        "negative, since the conduction electrons are degenerate",
        "of the same order, because each conduction electron carries one Bohr magneton"
      ],
      "ans": 0,
      "sol": "A localised moment gains the full Curie response $\\chi\\propto\\mu_B^{2}/k_BT$ because every moment is free to align. In a degenerate electron gas the Pauli principle blocks almost all of them: flipping a spin deep in the Fermi sea would require an empty state of opposite spin, and there is none. Only the fraction $\\sim k_BT/E_F$ of electrons near the Fermi surface can respond, so the Curie result is suppressed by that factor, giving $\\chi_{\\text{Pauli}}\\approx\\mu_B^{2}g(E_F)$ - a quantity fixed by the density of states and therefore essentially temperature independent. This is precisely why simple metals show weak, flat susceptibilities rather than a $1/T$ divergence, ruling out B and D. The response is paramagnetic (positive); the smaller Landau diamagnetism of the orbital motion is a separate effect of opposite sign and one third the magnitude for free electrons.",
      "tags": [
        "Pauli paramagnetism",
        "density of states",
        "degeneracy"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN8-05",
      "lane": "thermo",
      "sub": "stefan-boltzmann",
      "type": "NAT",
      "stem": "A tungsten filament of total surface area $1.00\\,\\mathrm{cm}^{2}$ and emissivity $0.35$ operates at $2500\\,\\mathrm{K}$. Taking $\\sigma=5.67\\times10^{-8}\\,\\mathrm{W\\,m^{-2}\\,K^{-4}}$ and neglecting the power absorbed from the surroundings, the radiated power in watts is",
      "opts": [],
      "ans": "75.5 to 79.5",
      "sol": "$P=\\varepsilon\\sigma AT^{4}$ with $A=1.00\\,\\mathrm{cm}^{2}=1.00\\times10^{-4}\\,\\mathrm{m}^{2}$ and $T^{4}=(2500)^{4}=3.906\\times10^{13}\\,\\mathrm{K^{4}}$. Then $\\sigma T^{4}=(5.67\\times10^{-8})(3.906\\times10^{13})=2.215\\times10^{6}\\,\\mathrm{W\\,m^{-2}}$, so $P=(0.35)(2.215\\times10^{6})(1.00\\times10^{-4})=77.5\\,\\mathrm{W}$ - the right order for a lamp filament. Two traps: leaving the area in $\\mathrm{cm}^{2}$ inflates the answer by $10^{4}$, and omitting the emissivity overstates it by a factor $2.9$. Note the ferocious temperature sensitivity: the fourth power means a $10\\%$ rise in $T$ lifts the radiated power by $46\\%$, which is why filament lamps fail by burning out rather than fading.",
      "tags": [
        "Stefan-Boltzmann",
        "emissivity",
        "grey body"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-06",
      "lane": "relativity",
      "sub": "field-transformation",
      "type": "MSQ",
      "stem": "The electric and magnetic fields mix under a Lorentz boost. Which statement(s) is/are CORRECT?",
      "opts": [
        "A field that is purely ELECTRIC in one inertial frame can always be made purely MAGNETIC by choosing a suitable boost",
        "The quantity $\\mathbf{E}\\cdot\\mathbf{B}$ has the same value in every inertial frame",
        "The quantity $E^{2}-c^{2}B^{2}$ has the same value in every inertial frame",
        "For a plane electromagnetic wave in vacuum, $\\mathbf{E}\\perp\\mathbf{B}$ and $E=cB$ hold in every inertial frame"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "$\\mathbf{E}\\cdot\\mathbf{B}$ and $E^{2}-c^{2}B^{2}$ are the two independent invariants built from the field tensor, so B and C hold. They immediately give D: a plane wave has both invariants equal to zero, and since zero is frame independent the perpendicularity and the ratio $E=cB$ survive every boost - a light wave looks like a light wave to everyone, though Doppler shifted. A is the trap, and the invariants themselves refute it: a purely electric field has $E^{2}-c^{2}B^{2}>0$, whereas a purely magnetic field has it negative. No boost can change the sign of an invariant, so the two cases are permanently distinct. What IS possible, when $\\mathbf{E}\\cdot\\mathbf{B}=0$ and $E<cB$, is transforming a mixed field into a purely magnetic one.",
      "tags": [
        "field transformation",
        "Lorentz invariants",
        "plane wave"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-07",
      "lane": "atomic",
      "sub": "raman-scattering",
      "type": "MCQ",
      "stem": "Vibrational Raman scattering is compared with infrared absorption for small molecules. Which statement is CORRECT?",
      "opts": [
        "A vibration is Raman active only if it changes the permanent electric dipole moment, the same requirement as for infrared absorption",
        "A vibration is Raman active if it changes the POLARIZABILITY, so the homonuclear molecule $\\mathrm{N}_2$ is Raman active although it is infrared inactive",
        "The Raman SHIFT of a given line depends on the wavelength of the exciting laser",
        "At room temperature the anti-Stokes lines are more intense than the Stokes lines"
      ],
      "ans": 1,
      "sol": "The two techniques obey different selection rules: infrared absorption needs an oscillating DIPOLE, whereas Raman needs an oscillating POLARIZABILITY. A homonuclear diatomic such as $\\mathrm{N}_2$ or $\\mathrm{O}_2$ has no dipole moment at any bond length and is infrared silent, yet stretching it certainly changes how easily the electron cloud distorts, so it scatters Raman light - which is how atmospheric nitrogen is detected by lidar. This makes B wrong and D right; for molecules with a centre of symmetry the two techniques are in fact mutually exclusive, the rule of mutual exclusion. A is inverted: anti-Stokes scattering starts from a thermally EXCITED vibrational level, whose population is smaller by $e^{-h\\nu/k_BT}$, so anti-Stokes lines are the weaker ones - and their intensity ratio is a genuine optical thermometer. C confuses shift with wavelength: the shift is a fixed molecular frequency, so the scattered line moves with the laser while the DIFFERENCE stays put.",
      "tags": [
        "Raman scattering",
        "polarizability",
        "Stokes and anti-Stokes"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN8-08",
      "lane": "classical",
      "sub": "adiabatic-invariant",
      "type": "MCQ",
      "stem": "A simple pendulum of length $L$ swings with small amplitude and total energy $E$. The string is threaded through a small hole in the ceiling and pulled up VERY slowly - slowly compared with the oscillation period - until the length is $L/4$. The final energy of the oscillation is",
      "opts": [
        "$4E$",
        "$E/2$",
        "$2E$",
        "$E$, since the process is slow and no heat is supplied"
      ],
      "ans": 2,
      "sol": "For a slowly varying oscillator the ACTION $J=E/\\omega$ is an adiabatic invariant, so $E\\propto\\omega$. Since $\\omega=\\sqrt{g/L}$, shortening the string to $L/4$ doubles the frequency and therefore doubles the oscillation energy: $E_f=2E$. Option D is the trap and it is a genuinely tempting one - 'adiabatic' suggests nothing is added. But the hand pulling the string does work: the tension has to overcome not just gravity but also the centripetal requirement of the swinging bob, and averaged over a cycle that extra work is exactly what feeds the oscillation. Option A comes from assuming $E\\propto\\omega^{2}$. The same invariant explains why the magnetic moment of a charged particle is conserved in a slowly varying field, the basis of magnetic mirror confinement.",
      "tags": [
        "adiabatic invariant",
        "action",
        "slow variation"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN8-09",
      "lane": "statmech",
      "sub": "grand-canonical",
      "type": "MSQ",
      "stem": "A system is described by the grand canonical ensemble at temperature $T$ and chemical potential $\\mu$, with grand partition function $\\Xi=\\sum_N e^{\\beta\\mu N}Z_N$. Which statement(s) is/are CORRECT?",
      "opts": [
        "The mean particle number follows from $\\langle N\\rangle=k_BT\\dfrac{\\partial\\ln\\Xi}{\\partial\\mu}$",
        "The particle number of the system is held FIXED at its mean value, only the energy fluctuating",
        "The mean occupation of a single-particle level of energy $\\varepsilon$ for fermions is $\\dfrac{1}{e^{\\beta(\\varepsilon-\\mu)}+1}$",
        "The grand potential is $\\Omega=-k_BT\\ln\\Xi$, and equals $-PV$ for a homogeneous system"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A is the standard identity obtained by differentiating $\\ln\\Xi$ with respect to $\\mu$; C is the Fermi-Dirac distribution, which drops out of the grand ensemble in one line because each level can be treated as an independent subsystem exchanging particles with the reservoir - that factorisation is the main reason the ensemble is used at all. D is the definition of the grand potential together with the Euler relation. B is the trap: the whole point of the grand canonical ensemble is that the system exchanges PARTICLES as well as energy with the reservoir, so $N$ fluctuates, with $\\langle(\\Delta N)^{2}\\rangle=k_BT\\,\\partial\\langle N\\rangle/\\partial\\mu$. Those fluctuations are relatively negligible as $N\\to\\infty$, which is why the three ensembles agree in the thermodynamic limit - but 'negligible' is not 'fixed'.",
      "tags": [
        "grand canonical",
        "chemical potential",
        "number fluctuations"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-10",
      "lane": "mathphys",
      "sub": "error-propagation",
      "type": "NAT",
      "stem": "The acceleration due to gravity is obtained from a pendulum using $g=\\dfrac{4\\pi^{2}L}{T^{2}}$. The measurements are $L=1.00\\,\\mathrm{m}$ with an uncertainty of $0.01\\,\\mathrm{m}$, and $T=2.00\\,\\mathrm{s}$ with an uncertainty of $0.02\\,\\mathrm{s}$. Treating the two errors as INDEPENDENT and combining them in quadrature, the percentage uncertainty in $g$ is",
      "opts": [],
      "ans": "2.15 to 2.35",
      "sol": "For a product of powers the fractional errors combine as $\\left(\\dfrac{\\sigma_g}{g}\\right)^{2}=\\left(\\dfrac{\\sigma_L}{L}\\right)^{2}+\\left(2\\dfrac{\\sigma_T}{T}\\right)^{2}$, the exponent $2$ on $T$ appearing as a MULTIPLIER on its fractional error. Here $\\sigma_L/L=1.0\\%$ and $\\sigma_T/T=1.0\\%$, so the period contributes $2.0\\%$ and $\\sigma_g/g=\\sqrt{1.0^{2}+2.0^{2}}=\\sqrt{5}=2.24\\%$. Two traps: adding linearly to get $3.0\\%$, which is the correct answer only for a worst-case bound rather than independent random errors; and forgetting the factor $2$ to get $\\sqrt{2}=1.41\\%$. The lesson for the experiment is that timing dominates the error budget, so it pays to time many swings at once rather than to measure the length more carefully.",
      "tags": [
        "error propagation",
        "quadrature",
        "fractional uncertainty"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-11",
      "lane": "nuclear",
      "sub": "beta-spectrum",
      "type": "MSQ",
      "stem": "The electrons emitted in nuclear $\\beta^{-}$ decay are observed to have a CONTINUOUS energy spectrum, unlike the discrete lines of $\\alpha$ and $\\gamma$ emission. Which statement(s) is/are CORRECT?",
      "opts": [
        "The spectrum extends from zero up to a sharp endpoint energy",
        "The continuous spectrum shows that energy is not conserved in an individual $\\beta$ decay, only on average",
        "The endpoint energy equals the $Q$-value of the decay, once the negligible nuclear recoil is ignored",
        "The decay is a three-body process, the antineutrino sharing the released energy with the electron"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "A and C describe the observation and its interpretation: the endpoint is reached in the rare configuration where the antineutrino carries away essentially nothing, so the electron takes the full $Q$. D is Pauli's resolution - a third, nearly massless neutral particle shares the energy continuously, which also rescues angular momentum conservation, since a two-body decay of a spin-$\\tfrac12$ nucleus into a nucleus plus an electron cannot balance the spin. B is the trap. It was a serious proposal - Bohr suggested exactly this - but it is WRONG, and the experimental confirmation of the neutrino settled the matter. Precision measurement of the spectrum shape right at the endpoint remains the leading laboratory probe of the neutrino mass, since a non-zero mass would round off the very tip.",
      "tags": [
        "beta decay",
        "neutrino",
        "endpoint energy"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN8-12",
      "lane": "electronics",
      "sub": "slew-rate",
      "type": "NAT",
      "stem": "An operational amplifier has a slew rate of $0.50\\,\\mathrm{V\\,\\mu s^{-1}}$. It is required to deliver an undistorted sinusoidal output of AMPLITUDE $10\\,\\mathrm{V}$ (that is, $20\\,\\mathrm{V}$ peak to peak). The full-power bandwidth, in kHz (one decimal place), is",
      "opts": [],
      "ans": "7.7 to 8.2",
      "sol": "For $v(t)=V_p\\sin(2\\pi ft)$ the steepest slope is $\\left|dv/dt\\right|_{\\max}=2\\pi fV_p$, occurring at the zero crossing. Undistorted output requires this to stay within the slew rate, so $f_{\\max}=\\dfrac{\\mathrm{SR}}{2\\pi V_p}=\\dfrac{0.50\\times10^{6}}{2\\pi(10)}=7.96\\times10^{3}\\,\\mathrm{Hz}=8.0\\,\\mathrm{kHz}$. Traps: using the peak-to-peak value $20\\,\\mathrm{V}$ halves the answer to $4.0\\,\\mathrm{kHz}$, and omitting the $2\\pi$ inflates it to $50\\,\\mathrm{kHz}$. Note that slew-rate limiting is a LARGE-SIGNAL, nonlinear effect and is quite distinct from the small-signal gain-bandwidth product: the same amplifier can be perfectly linear at $100\\,\\mathrm{kHz}$ provided the amplitude is small enough. Exceeding the limit turns the sine into a triangle wave.",
      "tags": [
        "slew rate",
        "full-power bandwidth",
        "large-signal limit"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    }
  ]
};
