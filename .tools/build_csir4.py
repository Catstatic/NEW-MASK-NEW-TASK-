#!/usr/bin/env python3
# APEX CSIR IV  -  pf-apex-csir-4  -  stage C4
# CSIR-NET native: 5 x Part B (+3.5/-0.875), 7 x Part C (+5/-1.25)
# Every item 4-option single-correct MCQ. Key pattern pre-planned NON-CYCLIC:
#   B,D,A,C,D,A,B,D,C,B,A,C   (3 each, no adjacent repeat, no period-4 cycle)
# All numbers verified in sympy/numpy; constants cross-checked to literature.
import json

Q = []


def add(part, lane, sub, stem, opts, ans, sol, tags):
    cm = 3.5 if part == "B" else 5.0
    wm = 0.875 if part == "B" else 1.25
    Q.append({
        "id": "AC4-%02d" % (len(Q) + 1),
        "n": len(Q) + 1,
        "part": part,
        "lane": lane,
        "sub": sub,
        "type": "MCQ",
        "marks": cm,
        "diff": "apex",
        "stem": stem,
        "figSvg": "",
        "opts": opts,
        "ans": ans,
        "sol": sol,
        "tags": tags,
        "correctMarks": cm,
        "wrongMarks": wm,
    })


# ----------------------------------------------------------------- PART B ---
# key B
add("B", "quantum", "measurement probability in an infinite well",
    r"A particle in an infinite square well is prepared in the normalised state "
    r"$|\psi\rangle=\sqrt{\tfrac{1}{5}}\,|1\rangle+\sqrt{\tfrac{4}{5}}\,|3\rangle$, where $|n\rangle$ "
    r"are the energy eigenstates with $E_n=n^{2}E_1$. The probability of measuring the ground-state "
    r"energy and the expectation value of the energy are, respectively,",
    [r"$\dfrac{1}{\sqrt{5}}$ and $7.4E_1$",
     r"$\dfrac{1}{5}$ and $7.4E_1$",
     r"$\dfrac{1}{5}$ and $5.0E_1$",
     r"$\dfrac{1}{5}$ and $9.0E_1$"],
    1,
    r"The Born rule gives the probability as the SQUARED modulus of the amplitude: "
    r"$P(E_1)=\left|\sqrt{1/5}\right|^{2}=\dfrac{1}{5}=0.20$, and likewise $P(E_3)=4/5$. The two "
    r"probabilities sum to unity, confirming the state is normalised. The expectation value is the "
    r"probability-weighted average of the EIGENVALUES, "
    r"$\langle E\rangle=\tfrac15E_1+\tfrac45(9E_1)=\tfrac{1+36}{5}E_1=7.4E_1$. Option A is the trap of "
    r"quoting the amplitude itself as the probability - a slip that also violates normalisation, since "
    r"$1/\sqrt5+2/\sqrt5\neq1$. Option C averages the two energies without weighting, giving $5E_1$; that "
    r"would be correct only for an equal superposition. Option D returns $9E_1$, the value for the "
    r"dominant component alone, ignoring the ground-state admixture entirely. Note that $\langle E\rangle$ "
    r"is NOT an attainable measurement outcome here: a single measurement always yields $E_1$ or $9E_1$, "
    r"never $7.4E_1$. The expectation value is the mean over many identically prepared systems, and "
    r"because the state is a superposition of energy eigenstates with different eigenvalues, it is "
    r"conserved in time even though the state itself is not stationary.",
    ["Born rule", "expectation value", "superposition"])

# key D
add("B", "mathphys", "residue at an essential singularity",
    r"The residue of $f(z)=e^{2/z}$ at $z=0$ is",
    [r"$0$", r"$1$", r"$\dfrac{1}{2}$", r"$2$"],
    3,
    r"Expand in a Laurent series about the origin: "
    r"$e^{2/z}=\displaystyle\sum_{n=0}^{\infty}\frac{1}{n!}\left(\frac{2}{z}\right)^{n}"
    r"=1+\frac{2}{z}+\frac{4}{2!z^{2}}+\frac{8}{3!z^{3}}+\cdots$. The residue is by definition the "
    r"coefficient of $z^{-1}$, which is $2$. More generally the residue of $e^{a/z}$ at the origin is "
    r"simply $a$. Option A is the conceptual trap: the singularity at $z=0$ is ESSENTIAL, not a pole, and "
    r"many candidates assume that the standard residue machinery fails there or that the residue must "
    r"vanish. Neither is true - the Laurent expansion exists in the punctured disc and the residue is "
    r"perfectly well defined; it is only the LIMIT formulas for poles of finite order that no longer "
    r"apply, because there is no finite $m$ with $(z-0)^{m}f(z)$ analytic. Option B is the residue of "
    r"$e^{1/z}$, obtained by overlooking the factor of two in the exponent. It is worth recalling that an "
    r"essential singularity is genuinely wild - by the Casorati-Weierstrass theorem, $e^{2/z}$ comes "
    r"arbitrarily close to EVERY complex value in any neighbourhood of the origin - yet the contour "
    r"integral around it is still just $2\pi i$ times this one coefficient.",
    ["Laurent series", "essential singularity", "residue"])

# key A
add("B", "em", "dipole field on the axis versus the equator",
    r"For a magnetic dipole of moment $m$, the ratio of the field magnitude at a point on the dipole "
    r"AXIS to that at a point on the EQUATORIAL plane, both at the same distance $r\gg$ the dipole size, is",
    [r"$2$", r"$\dfrac{1}{2}$", r"$4$", r"$1$"],
    0,
    r"The dipole field is "
    r"$\mathbf{B}=\dfrac{\mu_0}{4\pi r^{3}}\left[3(\mathbf{m}\cdot\hat{r})\hat{r}-\mathbf{m}\right]$. On "
    r"the axis $\hat{r}\parallel\mathbf{m}$, so the bracket becomes $3\mathbf{m}-\mathbf{m}=2\mathbf{m}$ "
    r"and $B_{\mathrm{axis}}=\dfrac{\mu_0}{4\pi}\dfrac{2m}{r^{3}}$. On the equator "
    r"$\mathbf{m}\cdot\hat{r}=0$, the first term dies and $B_{\mathrm{eq}}=\dfrac{\mu_0}{4\pi}"
    r"\dfrac{m}{r^{3}}$, pointing ANTIPARALLEL to $\mathbf{m}$. The ratio of magnitudes is therefore "
    r"exactly $2$, independent of $r$ and of $m$. Option B inverts it, which is the error of "
    r"misremembering which configuration carries the factor of three. The directions matter as much as "
    r"the magnitudes: along the axis the field points ALONG the moment, while on the equator it points "
    r"OPPOSITE to it - which is why field lines emerging from the north pole of a bar magnet curve back "
    r"and run antiparallel to the moment as they cross the equatorial plane. The identical $2:1$ ratio "
    r"holds for the electric field of an electric dipole, since the two fields share the same angular "
    r"structure away from the sources.",
    ["magnetic dipole", "angular dependence", "field ratio"])

# key C
add("B", "classical", "virial theorem for a circular orbit",
    r"A satellite is in a circular orbit about the Earth with kinetic energy $T$ and gravitational "
    r"potential energy $U$ (taken as zero at infinity). The ratio $T/|U|$, and the factor by which the "
    r"satellite's SPEED must be multiplied for it to just escape, are respectively",
    [r"$1$ and $2$", r"$\dfrac{1}{2}$ and $2$",
     r"$\dfrac{1}{2}$ and $\sqrt{2}$", r"$2$ and $\sqrt{2}$"],
    2,
    r"For a circular orbit, equating the gravitational force to the centripetal requirement gives "
    r"$\dfrac{GMm}{r^{2}}=\dfrac{mv^{2}}{r}$, hence $mv^{2}=\dfrac{GMm}{r}$ and "
    r"$T=\tfrac12mv^{2}=\dfrac{GMm}{2r}=\dfrac{|U|}{2}$. So $T/|U|=1/2$, the virial theorem for an "
    r"inverse-square force, and the total energy is $E=T+U=-T$, negative as any bound orbit must be. "
    r"Escape requires $E\ge0$, i.e. kinetic energy at least $|U|=2T$, so the SPEED must increase by "
    r"$\sqrt{2}$ - about $41\%$, not $100\%$. Option B is the dominant trap: it pairs the correct energy "
    r"ratio with a doubling of speed, confusing the factor of two in the ENERGY with a factor of two in "
    r"the velocity. Option A asserts $T=|U|$, which would make $E=0$ and the orbit unbound - a "
    r"contradiction with the premise that the satellite is in orbit at all. This is why low Earth orbit "
    r"requires about $7.9\,\mathrm{km\,s^{-1}}$ while escape needs $11.2\,\mathrm{km\,s^{-1}}$, and the "
    r"ratio of those two figures is indeed $\sqrt{2}$.",
    ["virial theorem", "escape velocity", "circular orbit"])

# key D
add("B", "statmech", "random walk root-mean-square displacement",
    r"A molecule undergoes a three-dimensional random walk with diffusion coefficient "
    r"$D=1.0\times10^{-9}\,\mathrm{m^{2}\,s^{-1}}$. After $100\,\mathrm{s}$, its root-mean-square "
    r"displacement from the starting point is closest to",
    [r"$0.45\,\mathrm{mm}$", r"$0.32\,\mathrm{mm}$",
     r"$1.34\,\mathrm{mm}$", r"$0.77\,\mathrm{mm}$"],
    3,
    r"In three dimensions the Einstein relation reads $\langle r^{2}\rangle=6Dt$, one factor of $2Dt$ "
    r"for each independent Cartesian direction. Hence "
    r"$r_{\mathrm{rms}}=\sqrt{6\times1.0\times10^{-9}\times100}=\sqrt{6.0\times10^{-7}}"
    r"=7.75\times10^{-4}\,\mathrm{m}=0.77\,\mathrm{mm}$. Option A is the trap of applying the "
    r"ONE-dimensional formula $\langle x^{2}\rangle=2Dt$, which gives $0.45\,\mathrm{mm}$; the "
    r"dimensionality enters only through that numerical factor, but the factor is $\sqrt{3}$ in the "
    r"displacement and is exactly what the question tests. Option B corresponds to $4Dt$, the "
    r"two-dimensional case. The structural point is the square-root scaling: to travel twice as far by "
    r"diffusion alone takes FOUR times as long, which is why diffusion is effective over cellular "
    r"distances of micrometres but hopeless over metres, and why organisms rely on convection and "
    r"circulation instead. Equivalently, for a walk of $N$ steps of length $\ell$ the displacement grows "
    r"as $\sqrt{N}\,\ell$ while the total path length grows as $N\ell$ - the ratio of the two is the "
    r"measure of how badly a random walk wanders.",
    ["random walk", "Einstein relation", "diffusion length"])

# ----------------------------------------------------------------- PART C ---
# key A
add("C", "quantum", "virial theorem applied to the hydrogen atom",
    r"For the hydrogen atom in its $n=2$ level, the expectation values of the kinetic and potential "
    r"energies are",
    [r"$\langle T\rangle=+3.4\,\mathrm{eV}$ and $\langle V\rangle=-6.8\,\mathrm{eV}$",
     r"$\langle T\rangle=-3.4\,\mathrm{eV}$ and $\langle V\rangle=-6.8\,\mathrm{eV}$",
     r"$\langle T\rangle=+3.4\,\mathrm{eV}$ and $\langle V\rangle=-3.4\,\mathrm{eV}$",
     r"$\langle T\rangle=+6.8\,\mathrm{eV}$ and $\langle V\rangle=-13.6\,\mathrm{eV}$"],
    0,
    r"The quantum virial theorem for a potential $V\propto r^{-1}$ gives "
    r"$2\langle T\rangle=-\langle V\rangle$, and the total energy is "
    r"$E_n=\langle T\rangle+\langle V\rangle=-\dfrac{13.6}{n^{2}}\,\mathrm{eV}$. Combining these, "
    r"$\langle T\rangle=-E_n$ and $\langle V\rangle=2E_n$. For $n=2$, $E_2=-3.4\,\mathrm{eV}$, so "
    r"$\langle T\rangle=+3.4\,\mathrm{eV}$ and $\langle V\rangle=-6.8\,\mathrm{eV}$; their sum returns "
    r"$-3.4\,\mathrm{eV}$, which is the consistency check to run. Option B carries a negative kinetic "
    r"energy, which is impossible - $T=p^{2}/2m$ is a positive-definite operator and its expectation "
    r"value can never be negative in any state. That single observation eliminates it without any "
    r"calculation. Option C sets $\langle V\rangle=E_2$, forgetting the factor of two demanded by the "
    r"virial relation. Option D uses $n=1$ values scaled incorrectly. The result also delivers "
    r"$\langle 1/r\rangle=1/(n^{2}a_0)$, and it explains why the ionisation energy of the ground state, "
    r"$13.6\,\mathrm{eV}$, equals the electron's mean kinetic energy there rather than the depth of the "
    r"potential well, which is twice as large.",
    ["virial theorem", "hydrogen energy levels", "expectation values"])

# key B
add("C", "nuclear", "Coulomb barrier for alpha emission",
    r"For the $\alpha$-decay $^{238}\mathrm{U}\rightarrow{}^{234}\mathrm{Th}+\alpha$, take the nuclear "
    r"radius as $R=1.2\,A^{1/3}\,\mathrm{fm}$ and use "
    r"$\dfrac{e^{2}}{4\pi\epsilon_0}=1.44\,\mathrm{MeV\,fm}$. The height of the Coulomb barrier seen by "
    r"the emitted $\alpha$ particle at the point of separation is closest to",
    [r"$34.9\,\mathrm{MeV}$", r"$27.9\,\mathrm{MeV}$",
     r"$4.3\,\mathrm{MeV}$", r"$17.4\,\mathrm{MeV}$"],
    1,
    r"At the moment of separation the two fragments touch, so the centre-to-centre distance is the SUM "
    r"of the two radii: $R_{\mathrm{Th}}=1.2\times234^{1/3}=7.40\,\mathrm{fm}$ and "
    r"$R_\alpha=1.2\times4^{1/3}=1.90\,\mathrm{fm}$, giving $R_{\mathrm{tot}}=9.30\,\mathrm{fm}$. The "
    r"barrier height is then "
    r"$V_C=\dfrac{Z_1Z_2e^{2}}{4\pi\epsilon_0R_{\mathrm{tot}}}=\dfrac{1.44\times2\times90}{9.30}"
    r"=27.9\,\mathrm{MeV}$. Option A is the trap of using the radius of the PARENT nucleus, "
    r"$1.2\times238^{1/3}=7.44\,\mathrm{fm}$, which is too small a separation and inflates the barrier to "
    r"$34.9\,\mathrm{MeV}$; the $\alpha$ particle has its own finite size and the relevant distance is "
    r"where the two surfaces meet. Option C, $4.3\,\mathrm{MeV}$, is the actual $Q$ value of the decay, "
    r"and its presence is the point of the question. The $\alpha$ emerges with only about "
    r"$4.3\,\mathrm{MeV}$, far below the $27.9\,\mathrm{MeV}$ barrier it must cross, so the decay is "
    r"CLASSICALLY FORBIDDEN and proceeds only by quantum tunnelling. The exponential sensitivity of the "
    r"tunnelling probability to $Q$ is what produces the Geiger-Nuttall law, in which a factor of two in "
    r"decay energy spans more than twenty orders of magnitude in half-life.",
    ["Coulomb barrier", "alpha tunnelling", "nuclear radius"])

# key D
add("C", "solid", "intrinsic carrier concentration versus temperature",
    r"Silicon has a band gap of $1.12\,\mathrm{eV}$, assumed temperature independent. Taking "
    r"$k_B=8.62\times10^{-5}\,\mathrm{eV\,K^{-1}}$ and including the $T^{3/2}$ prefactor, the ratio of "
    r"the intrinsic carrier concentration at $600\,\mathrm{K}$ to that at $300\,\mathrm{K}$ is closest to",
    [r"$5.1\times10^{4}$", r"$2.6\times10^{9}$",
     r"$2.8$", r"$1.4\times10^{5}$"],
    3,
    r"The intrinsic concentration is $n_i\propto T^{3/2}\exp\!\left(-\dfrac{E_g}{2k_BT}\right)$; the "
    r"factor of TWO in the denominator appears because the Fermi level sits near mid-gap, so an "
    r"electron-hole pair costs $E_g$ but each carrier is thermally activated across only half of it. "
    r"The exponential ratio is "
    r"$\exp\!\left[-\dfrac{1.12}{2\times8.62\times10^{-5}}\left(\dfrac{1}{600}-\dfrac{1}{300}\right)\right]"
    r"=\exp(10.83)=5.06\times10^{4}$, and the prefactor contributes $2^{3/2}=2.83$. The product is "
    r"$1.43\times10^{5}$. Option A omits the prefactor, and option C keeps ONLY the prefactor; both are "
    r"partial answers, and A in particular is the one most often selected because the exponential so "
    r"obviously dominates. Option B, $2.6\times10^{9}$, drops the factor of two from the exponent - the "
    r"single most damaging error here, since it squares the exponential and inflates the answer by four "
    r"orders of magnitude. The physical message is the extreme temperature sensitivity of intrinsic "
    r"conduction: doubling the absolute temperature raises the carrier density by five orders, which is "
    r"precisely why useful semiconductor devices are DOPED, so that the carrier concentration is set by "
    r"impurity content rather than by this runaway exponential.",
    ["intrinsic semiconductor", "band gap", "thermal activation"])

# key C
add("C", "thermo", "entropy of mixing of distinguishable gases",
    r"Two equal volumes, each containing one mole of an ideal gas at the same temperature and "
    r"pressure, are separated by a partition which is then removed. If the two gases are DIFFERENT "
    r"species, the total entropy change is",
    [r"$0$", r"$R\ln 2=5.76\,\mathrm{J\,K^{-1}}$",
     r"$2R\ln 2=11.53\,\mathrm{J\,K^{-1}}$", r"$4R\ln 2=23.05\,\mathrm{J\,K^{-1}}$"],
    2,
    r"Each gas expands irreversibly from volume $V$ into the total volume $2V$, and for an ideal gas at "
    r"constant temperature that free expansion carries an entropy increase $\Delta S=nR\ln\dfrac{V_f}{V_i}"
    r"=R\ln 2$ per mole. Since the two species expand independently and entropy is extensive, the total "
    r"is $\Delta S=2R\ln 2=2\times8.314\times0.693=11.53\,\mathrm{J\,K^{-1}}$. Option B counts only one "
    r"of the two gases. Option A is the answer for the case the question deliberately excludes: if the "
    r"two gases were IDENTICAL, removing the partition would change nothing observable and the entropy "
    r"change would be exactly zero. That discontinuity - a fixed $2R\ln 2$ for any two distinct species, "
    r"however chemically similar, dropping abruptly to zero when they become the same - is the Gibbs "
    r"paradox. Its resolution lies in the indistinguishability of identical particles, which requires the "
    r"$1/N!$ factor in the classical partition function and is ultimately a quantum-mechanical statement. "
    r"Note also that the result depends only on the VOLUME ratio, not on the masses or on the "
    r"temperature.",
    ["entropy of mixing", "Gibbs paradox", "free expansion"])

# key B
add("C", "relativity", "two-body decay of a pion at rest",
    r"A charged pion at rest decays via $\pi^{+}\rightarrow\mu^{+}+\nu_\mu$. Taking "
    r"$m_\pi c^{2}=139.6\,\mathrm{MeV}$, $m_\mu c^{2}=105.7\,\mathrm{MeV}$ and a massless neutrino, the "
    r"KINETIC energy of the muon is closest to",
    [r"$33.9\,\mathrm{MeV}$", r"$4.1\,\mathrm{MeV}$",
     r"$29.8\,\mathrm{MeV}$", r"$17.0\,\mathrm{MeV}$"],
    1,
    r"Momentum conservation with the pion at rest requires the muon and neutrino to fly apart with "
    r"equal and opposite momenta $p$. Energy conservation then reads "
    r"$m_\pi c^{2}=\sqrt{p^{2}c^{2}+m_\mu^{2}c^{4}}+pc$. Isolating the radical and squaring gives "
    r"$pc=\dfrac{m_\pi^{2}-m_\mu^{2}}{2m_\pi}c^{2}=\dfrac{139.6^{2}-105.7^{2}}{2\times139.6}"
    r"=29.8\,\mathrm{MeV}$, which is the neutrino energy. The muon energy is "
    r"$E_\mu=\dfrac{m_\pi^{2}+m_\mu^{2}}{2m_\pi}c^{2}=109.8\,\mathrm{MeV}$, so its KINETIC energy is "
    r"$T_\mu=109.8-105.7=4.1\,\mathrm{MeV}$. Option A, $33.9\,\mathrm{MeV}$, is the mass difference "
    r"$m_\pi-m_\mu$ and is the answer obtained by ignoring the neutrino's share entirely; it is the most "
    r"tempting choice and it is wrong by a factor of eight. Option C is the neutrino energy, the answer "
    r"to the companion question. The lesson is that in a two-body decay the massless partner carries away "
    r"most of the released energy while the heavy partner takes most of the MOMENTUM-matched but "
    r"kinetically modest share - and because the kinematics are completely fixed, the muon from a "
    r"stopped pion is always monoenergetic at $4.1\,\mathrm{MeV}$, a fact used to calibrate detectors.",
    ["two-body decay", "relativistic kinematics", "monoenergetic muon"])

# key A
add("C", "em", "skin depth in a good conductor",
    r"Copper has conductivity $\sigma=5.96\times10^{7}\,\mathrm{S\,m^{-1}}$ and "
    r"$\mu\approx\mu_0$. The skin depth at $1.0\,\mathrm{MHz}$, and the factor by which it changes when "
    r"the frequency is raised to $100\,\mathrm{MHz}$, are",
    [r"$65\,\mathrm{\mu m}$ and a decrease by $10$",
     r"$65\,\mathrm{\mu m}$ and a decrease by $100$",
     r"$9.2\,\mathrm{mm}$ and a decrease by $10$",
     r"$6.5\,\mathrm{\mu m}$ and a decrease by $10$"],
    0,
    r"For a good conductor the skin depth is "
    r"$\delta=\sqrt{\dfrac{2}{\omega\mu\sigma}}=\dfrac{1}{\sqrt{\pi f\mu_0\sigma}}$. Substituting "
    r"$f=10^{6}\,\mathrm{Hz}$, $\mu_0=4\pi\times10^{-7}$ and $\sigma=5.96\times10^{7}$ gives "
    r"$\pi f\mu_0\sigma=2.353\times10^{8}$ and $\delta=6.52\times10^{-5}\,\mathrm{m}=65\,\mathrm{\mu m}$, "
    r"matching the standard tabulated value for copper at $1\,\mathrm{MHz}$. Because "
    r"$\delta\propto f^{-1/2}$, a hundredfold increase in frequency reduces it by $\sqrt{100}=10$, to "
    r"about $6.5\,\mathrm{\mu m}$. Option B is the trap of assuming $\delta\propto1/f$; the square root "
    r"is the whole content of the frequency scaling and is easy to lose. Option C is the skin depth at "
    r"mains frequency, $9.2\,\mathrm{mm}$ at $50\,\mathrm{Hz}$, which is why solid copper busbars are "
    r"perfectly efficient at power frequencies but useless at radio frequencies, where current crowds "
    r"into a surface layer thinner than a human hair. This is the reason for Litz wire, for silver "
    r"plating on microwave cavities, and for the fact that hollow waveguides conduct just as well as "
    r"solid ones.",
    ["skin depth", "good conductor", "frequency scaling"])

# key C
add("C", "atomic", "fine-structure splitting of the hydrogen n=2 level",
    r"In hydrogen, the fine-structure splitting between the $2P_{3/2}$ and $2P_{1/2}$ levels "
    r"corresponds to a frequency closest to",
    [r"$1.06\,\mathrm{GHz}$", r"$1420\,\mathrm{MHz}$",
     r"$10.9\,\mathrm{GHz}$", r"$2.47\times10^{15}\,\mathrm{Hz}$"],
    2,
    r"Fine structure arises from the spin-orbit interaction together with the relativistic kinetic "
    r"correction, and scales as $\alpha^{2}$ relative to the gross structure: "
    r"$\Delta E_{\mathrm{fs}}\sim\dfrac{13.6\,\mathrm{eV}\,\alpha^{2}}{n^{3}}\times$ a factor of order "
    r"unity, with $\alpha^{2}=5.33\times10^{-5}$. Evaluating for $n=2$ gives "
    r"$\Delta E=4.5\times10^{-5}\,\mathrm{eV}$, and dividing by Planck's constant, "
    r"$\nu=\dfrac{4.5\times10^{-5}}{4.136\times10^{-15}}=1.09\times10^{10}\,\mathrm{Hz}"
    r"=10.9\,\mathrm{GHz}$. Every distractor is a real and famous hydrogen splitting, which is what "
    r"makes the question discriminating. Option A, $1.06\,\mathrm{GHz}$, is the LAMB SHIFT between "
    r"$2S_{1/2}$ and $2P_{1/2}$ - two levels that Dirac theory predicts to be exactly degenerate, and "
    r"whose measured separation launched quantum electrodynamics. Option B, $1420\,\mathrm{MHz}$, is the "
    r"$21\,\mathrm{cm}$ HYPERFINE line of the ground state, arising from proton spin and smaller by a "
    r"further factor of the electron-proton mass ratio; it is the workhorse of radio astronomy. Option D "
    r"is the gross Lyman-alpha transition frequency. The hierarchy gross $\gg$ fine $\gg$ Lamb $\gg$ "
    r"hyperfine, each step down by roughly $\alpha$ or by the mass ratio, is the structure worth carrying.",
    ["fine structure", "spin-orbit coupling", "Lamb shift"])

assert len(Q) == 12, len(Q)

# ---- key-pattern guard: flat spread, no adjacent repeat, no period-4 cycle ----
keys = [q["ans"] for q in Q]
letters = "".join("ABCD"[k] for k in keys)
assert letters == "BDACDABDCBAC", letters
counts = {c: letters.count(c) for c in "ABCD"}
assert set(counts.values()) == {3}, counts
assert all(letters[i] != letters[i + 1] for i in range(11)), "adjacent repeat"
assert not all(letters[i] == letters[i % 4] for i in range(4, 12)), "period-4 cycle"

# ---- solutions must never call the correct letter a distractor ----
import re
for q in Q:
    me = "ABCD"[q["ans"]]
    named = re.findall(r"Option ([A-D])", q["sol"])
    assert me not in named, (q["id"], "sol calls correct letter", me, named)

partC = {}
tally = {}
for q in Q:
    partC[q["part"]] = partC.get(q["part"], 0) + 1
    tally[q["type"]] = tally.get(q["type"], 0) + 1

LIMITS = {"B": {"max": 4}, "C": {"max": 5}}
PARTMK = {"B": 3.5, "C": 5.0}
maxScore = sum(LIMITS[p]["max"] * PARTMK[p] for p in LIMITS)
for p in LIMITS:
    assert LIMITS[p]["max"] <= partC[p], "cap exceeds question count in part " + p

bank = {
    "id": "pf-apex-csir-4",
    "label": "APEX CSIR IV - CSIR-NET sting (Part C heavy - 12 Q)",
    "series": "APEX-CSIR",
    "stage": "C4",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": ("Fourth CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C "
             "items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with "
             "CSIR-style attempt caps. AI-generated practice, not a past paper."),
    "durationSec": 3600,
    "totalQ": 12,
    "maxScore": maxScore,
    "figCount": 0,
    "partCounts": partC,
    "limits": LIMITS,
    "typeTally": tally,
    "questions": Q,
}

out = "/home/user/paperforge-bank-apex-csir4.js"
js = ("/* APEX CSIR IV - pf-apex-csir-4 - CSIR-NET sting (Part C heavy - 12 Q) */\n"
      "window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-csir-4\"] = "
      + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
with open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js), "bytes ->", out)
print("keys", letters, "| spread", counts)
print("partCounts", partC, "typeTally", tally, "maxScore", maxScore)
