/* APEX CSIR IV - pf-apex-csir-4 - CSIR-NET sting (Part C heavy - 12 Q) */
window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-csir-4"] = {
  "id": "pf-apex-csir-4",
  "label": "APEX CSIR IV - CSIR-NET sting (Part C heavy - 12 Q)",
  "series": "APEX-CSIR",
  "stage": "C4",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Fourth CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with CSIR-style attempt caps. AI-generated practice, not a past paper.",
  "durationSec": 3600,
  "totalQ": 12,
  "maxScore": 39.0,
  "figCount": 0,
  "partCounts": {
    "B": 5,
    "C": 7
  },
  "limits": {
    "B": {
      "max": 4
    },
    "C": {
      "max": 5
    }
  },
  "typeTally": {
    "MCQ": 12
  },
  "questions": [
    {
      "id": "AC4-01",
      "n": 1,
      "part": "B",
      "lane": "quantum",
      "sub": "measurement probability in an infinite well",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A particle in an infinite square well is prepared in the normalised state $|\\psi\\rangle=\\sqrt{\\tfrac{1}{5}}\\,|1\\rangle+\\sqrt{\\tfrac{4}{5}}\\,|3\\rangle$, where $|n\\rangle$ are the energy eigenstates with $E_n=n^{2}E_1$. The probability of measuring the ground-state energy and the expectation value of the energy are, respectively,",
      "figSvg": "",
      "opts": [
        "$\\dfrac{1}{\\sqrt{5}}$ and $7.4E_1$",
        "$\\dfrac{1}{5}$ and $7.4E_1$",
        "$\\dfrac{1}{5}$ and $5.0E_1$",
        "$\\dfrac{1}{5}$ and $9.0E_1$"
      ],
      "ans": 1,
      "sol": "The Born rule gives the probability as the SQUARED modulus of the amplitude: $P(E_1)=\\left|\\sqrt{1/5}\\right|^{2}=\\dfrac{1}{5}=0.20$, and likewise $P(E_3)=4/5$. The two probabilities sum to unity, confirming the state is normalised. The expectation value is the probability-weighted average of the EIGENVALUES, $\\langle E\\rangle=\\tfrac15E_1+\\tfrac45(9E_1)=\\tfrac{1+36}{5}E_1=7.4E_1$. Option A is the trap of quoting the amplitude itself as the probability - a slip that also violates normalisation, since $1/\\sqrt5+2/\\sqrt5\\neq1$. Option C averages the two energies without weighting, giving $5E_1$; that would be correct only for an equal superposition. Option D returns $9E_1$, the value for the dominant component alone, ignoring the ground-state admixture entirely. Note that $\\langle E\\rangle$ is NOT an attainable measurement outcome here: a single measurement always yields $E_1$ or $9E_1$, never $7.4E_1$. The expectation value is the mean over many identically prepared systems, and because the state is a superposition of energy eigenstates with different eigenvalues, it is conserved in time even though the state itself is not stationary.",
      "tags": [
        "Born rule",
        "expectation value",
        "superposition"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC4-02",
      "n": 2,
      "part": "B",
      "lane": "mathphys",
      "sub": "residue at an essential singularity",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "The residue of $f(z)=e^{2/z}$ at $z=0$ is",
      "figSvg": "",
      "opts": [
        "$0$",
        "$1$",
        "$\\dfrac{1}{2}$",
        "$2$"
      ],
      "ans": 3,
      "sol": "Expand in a Laurent series about the origin: $e^{2/z}=\\displaystyle\\sum_{n=0}^{\\infty}\\frac{1}{n!}\\left(\\frac{2}{z}\\right)^{n}=1+\\frac{2}{z}+\\frac{4}{2!z^{2}}+\\frac{8}{3!z^{3}}+\\cdots$. The residue is by definition the coefficient of $z^{-1}$, which is $2$. More generally the residue of $e^{a/z}$ at the origin is simply $a$. Option A is the conceptual trap: the singularity at $z=0$ is ESSENTIAL, not a pole, and many candidates assume that the standard residue machinery fails there or that the residue must vanish. Neither is true - the Laurent expansion exists in the punctured disc and the residue is perfectly well defined; it is only the LIMIT formulas for poles of finite order that no longer apply, because there is no finite $m$ with $(z-0)^{m}f(z)$ analytic. Option B is the residue of $e^{1/z}$, obtained by overlooking the factor of two in the exponent. It is worth recalling that an essential singularity is genuinely wild - by the Casorati-Weierstrass theorem, $e^{2/z}$ comes arbitrarily close to EVERY complex value in any neighbourhood of the origin - yet the contour integral around it is still just $2\\pi i$ times this one coefficient.",
      "tags": [
        "Laurent series",
        "essential singularity",
        "residue"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC4-03",
      "n": 3,
      "part": "B",
      "lane": "em",
      "sub": "dipole field on the axis versus the equator",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "For a magnetic dipole of moment $m$, the ratio of the field magnitude at a point on the dipole AXIS to that at a point on the EQUATORIAL plane, both at the same distance $r\\gg$ the dipole size, is",
      "figSvg": "",
      "opts": [
        "$2$",
        "$\\dfrac{1}{2}$",
        "$4$",
        "$1$"
      ],
      "ans": 0,
      "sol": "The dipole field is $\\mathbf{B}=\\dfrac{\\mu_0}{4\\pi r^{3}}\\left[3(\\mathbf{m}\\cdot\\hat{r})\\hat{r}-\\mathbf{m}\\right]$. On the axis $\\hat{r}\\parallel\\mathbf{m}$, so the bracket becomes $3\\mathbf{m}-\\mathbf{m}=2\\mathbf{m}$ and $B_{\\mathrm{axis}}=\\dfrac{\\mu_0}{4\\pi}\\dfrac{2m}{r^{3}}$. On the equator $\\mathbf{m}\\cdot\\hat{r}=0$, the first term dies and $B_{\\mathrm{eq}}=\\dfrac{\\mu_0}{4\\pi}\\dfrac{m}{r^{3}}$, pointing ANTIPARALLEL to $\\mathbf{m}$. The ratio of magnitudes is therefore exactly $2$, independent of $r$ and of $m$. Option B inverts it, which is the error of misremembering which configuration carries the factor of three. The directions matter as much as the magnitudes: along the axis the field points ALONG the moment, while on the equator it points OPPOSITE to it - which is why field lines emerging from the north pole of a bar magnet curve back and run antiparallel to the moment as they cross the equatorial plane. The identical $2:1$ ratio holds for the electric field of an electric dipole, since the two fields share the same angular structure away from the sources.",
      "tags": [
        "magnetic dipole",
        "angular dependence",
        "field ratio"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC4-04",
      "n": 4,
      "part": "B",
      "lane": "classical",
      "sub": "virial theorem for a circular orbit",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A satellite is in a circular orbit about the Earth with kinetic energy $T$ and gravitational potential energy $U$ (taken as zero at infinity). The ratio $T/|U|$, and the factor by which the satellite's SPEED must be multiplied for it to just escape, are respectively",
      "figSvg": "",
      "opts": [
        "$1$ and $2$",
        "$\\dfrac{1}{2}$ and $2$",
        "$\\dfrac{1}{2}$ and $\\sqrt{2}$",
        "$2$ and $\\sqrt{2}$"
      ],
      "ans": 2,
      "sol": "For a circular orbit, equating the gravitational force to the centripetal requirement gives $\\dfrac{GMm}{r^{2}}=\\dfrac{mv^{2}}{r}$, hence $mv^{2}=\\dfrac{GMm}{r}$ and $T=\\tfrac12mv^{2}=\\dfrac{GMm}{2r}=\\dfrac{|U|}{2}$. So $T/|U|=1/2$, the virial theorem for an inverse-square force, and the total energy is $E=T+U=-T$, negative as any bound orbit must be. Escape requires $E\\ge0$, i.e. kinetic energy at least $|U|=2T$, so the SPEED must increase by $\\sqrt{2}$ - about $41\\%$, not $100\\%$. Option B is the dominant trap: it pairs the correct energy ratio with a doubling of speed, confusing the factor of two in the ENERGY with a factor of two in the velocity. Option A asserts $T=|U|$, which would make $E=0$ and the orbit unbound - a contradiction with the premise that the satellite is in orbit at all. This is why low Earth orbit requires about $7.9\\,\\mathrm{km\\,s^{-1}}$ while escape needs $11.2\\,\\mathrm{km\\,s^{-1}}$, and the ratio of those two figures is indeed $\\sqrt{2}$.",
      "tags": [
        "virial theorem",
        "escape velocity",
        "circular orbit"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC4-05",
      "n": 5,
      "part": "B",
      "lane": "statmech",
      "sub": "random walk root-mean-square displacement",
      "type": "MCQ",
      "marks": 3.5,
      "diff": "apex",
      "stem": "A molecule undergoes a three-dimensional random walk with diffusion coefficient $D=1.0\\times10^{-9}\\,\\mathrm{m^{2}\\,s^{-1}}$. After $100\\,\\mathrm{s}$, its root-mean-square displacement from the starting point is closest to",
      "figSvg": "",
      "opts": [
        "$0.45\\,\\mathrm{mm}$",
        "$0.32\\,\\mathrm{mm}$",
        "$1.34\\,\\mathrm{mm}$",
        "$0.77\\,\\mathrm{mm}$"
      ],
      "ans": 3,
      "sol": "In three dimensions the Einstein relation reads $\\langle r^{2}\\rangle=6Dt$, one factor of $2Dt$ for each independent Cartesian direction. Hence $r_{\\mathrm{rms}}=\\sqrt{6\\times1.0\\times10^{-9}\\times100}=\\sqrt{6.0\\times10^{-7}}=7.75\\times10^{-4}\\,\\mathrm{m}=0.77\\,\\mathrm{mm}$. Option A is the trap of applying the ONE-dimensional formula $\\langle x^{2}\\rangle=2Dt$, which gives $0.45\\,\\mathrm{mm}$; the dimensionality enters only through that numerical factor, but the factor is $\\sqrt{3}$ in the displacement and is exactly what the question tests. Option B corresponds to $4Dt$, the two-dimensional case. The structural point is the square-root scaling: to travel twice as far by diffusion alone takes FOUR times as long, which is why diffusion is effective over cellular distances of micrometres but hopeless over metres, and why organisms rely on convection and circulation instead. Equivalently, for a walk of $N$ steps of length $\\ell$ the displacement grows as $\\sqrt{N}\\,\\ell$ while the total path length grows as $N\\ell$ - the ratio of the two is the measure of how badly a random walk wanders.",
      "tags": [
        "random walk",
        "Einstein relation",
        "diffusion length"
      ],
      "correctMarks": 3.5,
      "wrongMarks": 0.875
    },
    {
      "id": "AC4-06",
      "n": 6,
      "part": "C",
      "lane": "quantum",
      "sub": "virial theorem applied to the hydrogen atom",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "For the hydrogen atom in its $n=2$ level, the expectation values of the kinetic and potential energies are",
      "figSvg": "",
      "opts": [
        "$\\langle T\\rangle=+3.4\\,\\mathrm{eV}$ and $\\langle V\\rangle=-6.8\\,\\mathrm{eV}$",
        "$\\langle T\\rangle=-3.4\\,\\mathrm{eV}$ and $\\langle V\\rangle=-6.8\\,\\mathrm{eV}$",
        "$\\langle T\\rangle=+3.4\\,\\mathrm{eV}$ and $\\langle V\\rangle=-3.4\\,\\mathrm{eV}$",
        "$\\langle T\\rangle=+6.8\\,\\mathrm{eV}$ and $\\langle V\\rangle=-13.6\\,\\mathrm{eV}$"
      ],
      "ans": 0,
      "sol": "The quantum virial theorem for a potential $V\\propto r^{-1}$ gives $2\\langle T\\rangle=-\\langle V\\rangle$, and the total energy is $E_n=\\langle T\\rangle+\\langle V\\rangle=-\\dfrac{13.6}{n^{2}}\\,\\mathrm{eV}$. Combining these, $\\langle T\\rangle=-E_n$ and $\\langle V\\rangle=2E_n$. For $n=2$, $E_2=-3.4\\,\\mathrm{eV}$, so $\\langle T\\rangle=+3.4\\,\\mathrm{eV}$ and $\\langle V\\rangle=-6.8\\,\\mathrm{eV}$; their sum returns $-3.4\\,\\mathrm{eV}$, which is the consistency check to run. Option B carries a negative kinetic energy, which is impossible - $T=p^{2}/2m$ is a positive-definite operator and its expectation value can never be negative in any state. That single observation eliminates it without any calculation. Option C sets $\\langle V\\rangle=E_2$, forgetting the factor of two demanded by the virial relation. Option D uses $n=1$ values scaled incorrectly. The result also delivers $\\langle 1/r\\rangle=1/(n^{2}a_0)$, and it explains why the ionisation energy of the ground state, $13.6\\,\\mathrm{eV}$, equals the electron's mean kinetic energy there rather than the depth of the potential well, which is twice as large.",
      "tags": [
        "virial theorem",
        "hydrogen energy levels",
        "expectation values"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-07",
      "n": 7,
      "part": "C",
      "lane": "nuclear",
      "sub": "Coulomb barrier for alpha emission",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "For the $\\alpha$-decay $^{238}\\mathrm{U}\\rightarrow{}^{234}\\mathrm{Th}+\\alpha$, take the nuclear radius as $R=1.2\\,A^{1/3}\\,\\mathrm{fm}$ and use $\\dfrac{e^{2}}{4\\pi\\epsilon_0}=1.44\\,\\mathrm{MeV\\,fm}$. The height of the Coulomb barrier seen by the emitted $\\alpha$ particle at the point of separation is closest to",
      "figSvg": "",
      "opts": [
        "$34.9\\,\\mathrm{MeV}$",
        "$27.9\\,\\mathrm{MeV}$",
        "$4.3\\,\\mathrm{MeV}$",
        "$17.4\\,\\mathrm{MeV}$"
      ],
      "ans": 1,
      "sol": "At the moment of separation the two fragments touch, so the centre-to-centre distance is the SUM of the two radii: $R_{\\mathrm{Th}}=1.2\\times234^{1/3}=7.40\\,\\mathrm{fm}$ and $R_\\alpha=1.2\\times4^{1/3}=1.90\\,\\mathrm{fm}$, giving $R_{\\mathrm{tot}}=9.30\\,\\mathrm{fm}$. The barrier height is then $V_C=\\dfrac{Z_1Z_2e^{2}}{4\\pi\\epsilon_0R_{\\mathrm{tot}}}=\\dfrac{1.44\\times2\\times90}{9.30}=27.9\\,\\mathrm{MeV}$. Option A is the trap of using the radius of the PARENT nucleus, $1.2\\times238^{1/3}=7.44\\,\\mathrm{fm}$, which is too small a separation and inflates the barrier to $34.9\\,\\mathrm{MeV}$; the $\\alpha$ particle has its own finite size and the relevant distance is where the two surfaces meet. Option C, $4.3\\,\\mathrm{MeV}$, is the actual $Q$ value of the decay, and its presence is the point of the question. The $\\alpha$ emerges with only about $4.3\\,\\mathrm{MeV}$, far below the $27.9\\,\\mathrm{MeV}$ barrier it must cross, so the decay is CLASSICALLY FORBIDDEN and proceeds only by quantum tunnelling. The exponential sensitivity of the tunnelling probability to $Q$ is what produces the Geiger-Nuttall law, in which a factor of two in decay energy spans more than twenty orders of magnitude in half-life.",
      "tags": [
        "Coulomb barrier",
        "alpha tunnelling",
        "nuclear radius"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-08",
      "n": 8,
      "part": "C",
      "lane": "solid",
      "sub": "intrinsic carrier concentration versus temperature",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Silicon has a band gap of $1.12\\,\\mathrm{eV}$, assumed temperature independent. Taking $k_B=8.62\\times10^{-5}\\,\\mathrm{eV\\,K^{-1}}$ and including the $T^{3/2}$ prefactor, the ratio of the intrinsic carrier concentration at $600\\,\\mathrm{K}$ to that at $300\\,\\mathrm{K}$ is closest to",
      "figSvg": "",
      "opts": [
        "$5.1\\times10^{4}$",
        "$2.6\\times10^{9}$",
        "$2.8$",
        "$1.4\\times10^{5}$"
      ],
      "ans": 3,
      "sol": "The intrinsic concentration is $n_i\\propto T^{3/2}\\exp\\!\\left(-\\dfrac{E_g}{2k_BT}\\right)$; the factor of TWO in the denominator appears because the Fermi level sits near mid-gap, so an electron-hole pair costs $E_g$ but each carrier is thermally activated across only half of it. The exponential ratio is $\\exp\\!\\left[-\\dfrac{1.12}{2\\times8.62\\times10^{-5}}\\left(\\dfrac{1}{600}-\\dfrac{1}{300}\\right)\\right]=\\exp(10.83)=5.06\\times10^{4}$, and the prefactor contributes $2^{3/2}=2.83$. The product is $1.43\\times10^{5}$. Option A omits the prefactor, and option C keeps ONLY the prefactor; both are partial answers, and A in particular is the one most often selected because the exponential so obviously dominates. Option B, $2.6\\times10^{9}$, drops the factor of two from the exponent - the single most damaging error here, since it squares the exponential and inflates the answer by four orders of magnitude. The physical message is the extreme temperature sensitivity of intrinsic conduction: doubling the absolute temperature raises the carrier density by five orders, which is precisely why useful semiconductor devices are DOPED, so that the carrier concentration is set by impurity content rather than by this runaway exponential.",
      "tags": [
        "intrinsic semiconductor",
        "band gap",
        "thermal activation"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-09",
      "n": 9,
      "part": "C",
      "lane": "thermo",
      "sub": "entropy of mixing of distinguishable gases",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Two equal volumes, each containing one mole of an ideal gas at the same temperature and pressure, are separated by a partition which is then removed. If the two gases are DIFFERENT species, the total entropy change is",
      "figSvg": "",
      "opts": [
        "$0$",
        "$R\\ln 2=5.76\\,\\mathrm{J\\,K^{-1}}$",
        "$2R\\ln 2=11.53\\,\\mathrm{J\\,K^{-1}}$",
        "$4R\\ln 2=23.05\\,\\mathrm{J\\,K^{-1}}$"
      ],
      "ans": 2,
      "sol": "Each gas expands irreversibly from volume $V$ into the total volume $2V$, and for an ideal gas at constant temperature that free expansion carries an entropy increase $\\Delta S=nR\\ln\\dfrac{V_f}{V_i}=R\\ln 2$ per mole. Since the two species expand independently and entropy is extensive, the total is $\\Delta S=2R\\ln 2=2\\times8.314\\times0.693=11.53\\,\\mathrm{J\\,K^{-1}}$. Option B counts only one of the two gases. Option A is the answer for the case the question deliberately excludes: if the two gases were IDENTICAL, removing the partition would change nothing observable and the entropy change would be exactly zero. That discontinuity - a fixed $2R\\ln 2$ for any two distinct species, however chemically similar, dropping abruptly to zero when they become the same - is the Gibbs paradox. Its resolution lies in the indistinguishability of identical particles, which requires the $1/N!$ factor in the classical partition function and is ultimately a quantum-mechanical statement. Note also that the result depends only on the VOLUME ratio, not on the masses or on the temperature.",
      "tags": [
        "entropy of mixing",
        "Gibbs paradox",
        "free expansion"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-10",
      "n": 10,
      "part": "C",
      "lane": "relativity",
      "sub": "two-body decay of a pion at rest",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "A charged pion at rest decays via $\\pi^{+}\\rightarrow\\mu^{+}+\\nu_\\mu$. Taking $m_\\pi c^{2}=139.6\\,\\mathrm{MeV}$, $m_\\mu c^{2}=105.7\\,\\mathrm{MeV}$ and a massless neutrino, the KINETIC energy of the muon is closest to",
      "figSvg": "",
      "opts": [
        "$33.9\\,\\mathrm{MeV}$",
        "$4.1\\,\\mathrm{MeV}$",
        "$29.8\\,\\mathrm{MeV}$",
        "$17.0\\,\\mathrm{MeV}$"
      ],
      "ans": 1,
      "sol": "Momentum conservation with the pion at rest requires the muon and neutrino to fly apart with equal and opposite momenta $p$. Energy conservation then reads $m_\\pi c^{2}=\\sqrt{p^{2}c^{2}+m_\\mu^{2}c^{4}}+pc$. Isolating the radical and squaring gives $pc=\\dfrac{m_\\pi^{2}-m_\\mu^{2}}{2m_\\pi}c^{2}=\\dfrac{139.6^{2}-105.7^{2}}{2\\times139.6}=29.8\\,\\mathrm{MeV}$, which is the neutrino energy. The muon energy is $E_\\mu=\\dfrac{m_\\pi^{2}+m_\\mu^{2}}{2m_\\pi}c^{2}=109.8\\,\\mathrm{MeV}$, so its KINETIC energy is $T_\\mu=109.8-105.7=4.1\\,\\mathrm{MeV}$. Option A, $33.9\\,\\mathrm{MeV}$, is the mass difference $m_\\pi-m_\\mu$ and is the answer obtained by ignoring the neutrino's share entirely; it is the most tempting choice and it is wrong by a factor of eight. Option C is the neutrino energy, the answer to the companion question. The lesson is that in a two-body decay the massless partner carries away most of the released energy while the heavy partner takes most of the MOMENTUM-matched but kinetically modest share - and because the kinematics are completely fixed, the muon from a stopped pion is always monoenergetic at $4.1\\,\\mathrm{MeV}$, a fact used to calibrate detectors.",
      "tags": [
        "two-body decay",
        "relativistic kinematics",
        "monoenergetic muon"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-11",
      "n": 11,
      "part": "C",
      "lane": "em",
      "sub": "skin depth in a good conductor",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "Copper has conductivity $\\sigma=5.96\\times10^{7}\\,\\mathrm{S\\,m^{-1}}$ and $\\mu\\approx\\mu_0$. The skin depth at $1.0\\,\\mathrm{MHz}$, and the factor by which it changes when the frequency is raised to $100\\,\\mathrm{MHz}$, are",
      "figSvg": "",
      "opts": [
        "$65\\,\\mathrm{\\mu m}$ and a decrease by $10$",
        "$65\\,\\mathrm{\\mu m}$ and a decrease by $100$",
        "$9.2\\,\\mathrm{mm}$ and a decrease by $10$",
        "$6.5\\,\\mathrm{\\mu m}$ and a decrease by $10$"
      ],
      "ans": 0,
      "sol": "For a good conductor the skin depth is $\\delta=\\sqrt{\\dfrac{2}{\\omega\\mu\\sigma}}=\\dfrac{1}{\\sqrt{\\pi f\\mu_0\\sigma}}$. Substituting $f=10^{6}\\,\\mathrm{Hz}$, $\\mu_0=4\\pi\\times10^{-7}$ and $\\sigma=5.96\\times10^{7}$ gives $\\pi f\\mu_0\\sigma=2.353\\times10^{8}$ and $\\delta=6.52\\times10^{-5}\\,\\mathrm{m}=65\\,\\mathrm{\\mu m}$, matching the standard tabulated value for copper at $1\\,\\mathrm{MHz}$. Because $\\delta\\propto f^{-1/2}$, a hundredfold increase in frequency reduces it by $\\sqrt{100}=10$, to about $6.5\\,\\mathrm{\\mu m}$. Option B is the trap of assuming $\\delta\\propto1/f$; the square root is the whole content of the frequency scaling and is easy to lose. Option C is the skin depth at mains frequency, $9.2\\,\\mathrm{mm}$ at $50\\,\\mathrm{Hz}$, which is why solid copper busbars are perfectly efficient at power frequencies but useless at radio frequencies, where current crowds into a surface layer thinner than a human hair. This is the reason for Litz wire, for silver plating on microwave cavities, and for the fact that hollow waveguides conduct just as well as solid ones.",
      "tags": [
        "skin depth",
        "good conductor",
        "frequency scaling"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    },
    {
      "id": "AC4-12",
      "n": 12,
      "part": "C",
      "lane": "atomic",
      "sub": "fine-structure splitting of the hydrogen n=2 level",
      "type": "MCQ",
      "marks": 5.0,
      "diff": "apex",
      "stem": "In hydrogen, the fine-structure splitting between the $2P_{3/2}$ and $2P_{1/2}$ levels corresponds to a frequency closest to",
      "figSvg": "",
      "opts": [
        "$1.06\\,\\mathrm{GHz}$",
        "$1420\\,\\mathrm{MHz}$",
        "$10.9\\,\\mathrm{GHz}$",
        "$2.47\\times10^{15}\\,\\mathrm{Hz}$"
      ],
      "ans": 2,
      "sol": "Fine structure arises from the spin-orbit interaction together with the relativistic kinetic correction, and scales as $\\alpha^{2}$ relative to the gross structure: $\\Delta E_{\\mathrm{fs}}\\sim\\dfrac{13.6\\,\\mathrm{eV}\\,\\alpha^{2}}{n^{3}}\\times$ a factor of order unity, with $\\alpha^{2}=5.33\\times10^{-5}$. Evaluating for $n=2$ gives $\\Delta E=4.5\\times10^{-5}\\,\\mathrm{eV}$, and dividing by Planck's constant, $\\nu=\\dfrac{4.5\\times10^{-5}}{4.136\\times10^{-15}}=1.09\\times10^{10}\\,\\mathrm{Hz}=10.9\\,\\mathrm{GHz}$. Every distractor is a real and famous hydrogen splitting, which is what makes the question discriminating. Option A, $1.06\\,\\mathrm{GHz}$, is the LAMB SHIFT between $2S_{1/2}$ and $2P_{1/2}$ - two levels that Dirac theory predicts to be exactly degenerate, and whose measured separation launched quantum electrodynamics. Option B, $1420\\,\\mathrm{MHz}$, is the $21\\,\\mathrm{cm}$ HYPERFINE line of the ground state, arising from proton spin and smaller by a further factor of the electron-proton mass ratio; it is the workhorse of radio astronomy. Option D is the gross Lyman-alpha transition frequency. The hierarchy gross $\\gg$ fine $\\gg$ Lamb $\\gg$ hyperfine, each step down by roughly $\\alpha$ or by the mass ratio, is the structure worth carrying.",
      "tags": [
        "fine structure",
        "spin-orbit coupling",
        "Lamb shift"
      ],
      "correctMarks": 5.0,
      "wrongMarks": 1.25
    }
  ]
};
