#!/usr/bin/env python3
# APEX TEXT V  (pf-apex-nf-5, stage N5) - 12 non-figure GATE/CSIR-level questions.
# Lane focus: nuclear x3 and solid x3 (thinnest text lanes at 156 Q), em x2, thermo x2,
# quantum x1, optics x1.
import json, io

Q = []

def add(**kw):
    kw['n'] = len(Q) + 1
    kw['marks'] = 2
    kw['diff'] = 'apex'
    kw['figSvg'] = ''
    kw['correctMarks'] = 2
    kw['wrongMarks'] = 0.66 if kw['type'] == 'MCQ' else 0
    Q.append(kw)

# ---------------- 01  nuclear / semi-empirical-mass  (MCQ, key C) ----------------
add(id="AN5-01", lane="nuclear", sub="semi-empirical-mass", type="MCQ",
    stem=r"In the semi-empirical mass formula the binding energy contains a symmetry term "
         r"$-a_{\mathrm{sym}}\dfrac{(N-Z)^{2}}{A}$ and a Coulomb term $-a_C\dfrac{Z(Z-1)}{A^{1/3}}$. "
         r"Light stable nuclei have $N\approx Z$, whereas heavy stable nuclei have $N$ substantially larger "
         r"than $Z$. The reason is that",
    opts=[r"the symmetry term changes sign above $A\approx40$, and then favours a neutron excess",
          r"the pairing term dominates in heavy nuclei and forces neutrons to outnumber protons",
          r"the Coulomb term grows roughly as $Z^{2}/A^{1/3}$, faster than the symmetry term's penalty for "
          r"$N\neq Z$, so extra neutrons dilute the proton repulsion at modest symmetry cost",
          r"the surface term becomes negligible in heavy nuclei, removing the constraint $N=Z$"],
    ans=2,
    sol=r"The symmetry term always penalises $N\neq Z$ - it never changes sign, so option A is wrong - and it "
        r"does so with a cost that falls off as $1/A$. The Coulomb term, by contrast, rises steeply with "
        r"proton number. Adding a neutron costs a little symmetry energy but adds no charge, so beyond "
        r"$A\approx40$ the trade-off tips and the valley of stability bends away from the $N=Z$ line, reaching "
        r"$N/Z\approx1.5$ near uranium. The pairing term is a small even-odd correction of order "
        r"$A^{-1/2}$ and cannot drive a systematic trend, so B fails; the surface term is a "
        r"charge-independent $A^{2/3}$ correction that has nothing to say about the $N/Z$ ratio, so D fails. "
        r"The same competition sets the fission limit through $Z^{2}/A$.",
    tags=["SEMF", "valley of stability", "Coulomb vs symmetry"])

# ---------------- 02  nuclear / neutron-moderation  (NAT) ----------------
add(id="AN5-02", lane="nuclear", sub="neutron-moderation", type="NAT",
    stem=r"In a graphite-moderated reactor the average logarithmic energy decrement per elastic collision is "
         r"$\xi=0.158$ for carbon. The number of collisions needed to slow a fission neutron from "
         r"$2.0\,\mathrm{MeV}$ to a thermal energy of $0.025\,\mathrm{eV}$ is closest to (give an integer)",
    opts=[], ans="112 to 119",
    sol=r"By definition $\xi=\left\langle\ln\dfrac{E_{\text{before}}}{E_{\text{after}}}\right\rangle$ per "
        r"collision, so the collisions add logarithmically: "
        r"$n=\dfrac{1}{\xi}\ln\dfrac{E_0}{E_{\mathrm{th}}}"
        r"=\dfrac{1}{0.158}\ln\!\left(\dfrac{2.0\times10^{6}}{0.025}\right)"
        r"=\dfrac{\ln(8.0\times10^{7})}{0.158}=\dfrac{18.20}{0.158}\approx115$. "
        r"The value $\xi=0.158$ follows from "
        r"$\xi=1+\dfrac{(A-1)^{2}}{2A}\ln\dfrac{A-1}{A+1}$ with $A=12$. "
        r"The comparison that matters: hydrogen has $\xi=1$ and needs only about $18$ collisions, which is why "
        r"water is a far more effective moderator per collision than graphite - though hydrogen's neutron "
        r"absorption cross-section is the price paid, and it is why graphite or heavy water permits a "
        r"natural-uranium reactor while ordinary water does not.",
    tags=["moderation", "logarithmic energy decrement", "reactor physics"])

# ---------------- 03  nuclear / deuteron  (MSQ, key [1,2,3]) ----------------
add(id="AN5-03", lane="nuclear", sub="deuteron", type="MSQ",
    stem=r"The deuteron is the only bound two-nucleon system, with a binding energy of "
         r"$2.22\,\mathrm{MeV}$. Which statement(s) about it is/are CORRECT?",
    opts=[r"The spin-singlet $^{1}S_{0}$ neutron-proton state is also bound, though less deeply than the "
          r"triplet",
          r"Its ground state has $J^{\pi}=1^{+}$, a spin triplet",
          r"It has no bound excited state",
          r"Its small but non-zero electric quadrupole moment shows the ground state is not a pure "
          r"$^{3}S_{1}$ state, requiring a non-central tensor force"],
    ans=[1, 2, 3],
    sol=r"B, C and D are the three textbook facts. The ground state is $^{3}S_{1}$ with a small $^{3}D_{1}$ "
        r"admixture (about $4\%$), giving $J^{\pi}=1^{+}$; the well is so shallow that it supports exactly one "
        r"bound level and no excited state; and a pure $S$ state would be spherical with zero quadrupole "
        r"moment, so the measured $Q=+0.286\,\mathrm{fm}^{2}$ is direct evidence for the tensor component of "
        r"the nuclear force. A is the trap and the physics is sharp: the singlet $^{1}S_{0}$ state is NOT "
        r"bound. It sits just barely above threshold as a virtual state, which is precisely why the "
        r"nucleon-nucleon force must be spin dependent - a spin-independent force would bind both channels or "
        r"neither. That near-miss also produces the enormous low-energy $n$-$p$ scattering length.",
    tags=["deuteron", "tensor force", "spin dependence"])

# ---------------- 04  solid / wiedemann-franz  (NAT) ----------------
add(id="AN5-04", lane="solid", sub="wiedemann-franz", type="NAT",
    stem=r"The Wiedemann-Franz law states $\dfrac{\kappa}{\sigma T}=L$ with the Sommerfeld value "
         r"$L=2.44\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}}$. Copper has electrical conductivity "
         r"$\sigma=5.9\times10^{7}\,\mathrm{S\,m^{-1}}$ at $T=300\,\mathrm{K}$. Its predicted electronic "
         r"thermal conductivity, in $\mathrm{W\,m^{-1}\,K^{-1}}$, is",
    opts=[], ans="420 to 445",
    sol=r"$\kappa=L\sigma T=(2.44\times10^{-8})(5.9\times10^{7})(300)=(1.4396)(300)"
        r"\approx432\,\mathrm{W\,m^{-1}\,K^{-1}}$. Measured copper is about "
        r"$400\,\mathrm{W\,m^{-1}\,K^{-1}}$, so the free-electron estimate is good to roughly $8\%$ - "
        r"impressive for a one-line formula, and the reason both conduction channels are dominated by the same "
        r"carriers. The Lorenz number itself is $L=\dfrac{\pi^{2}}{3}\left(\dfrac{k_B}{e}\right)^{2}$, "
        r"containing no material parameter at all, which is the striking content of the law. The common error "
        r"is omitting the factor $T$, which gives $1.44\,\mathrm{W\,m^{-1}\,K^{-1}}$ - three orders of "
        r"magnitude too small.",
    tags=["Wiedemann-Franz", "Lorenz number", "thermal conductivity"])

# ---------------- 05  solid / curie-weiss  (MCQ, key A) ----------------
add(id="AN5-05", lane="solid", sub="curie-weiss", type="MCQ",
    stem=r"The magnetic susceptibility of a certain material follows the Curie-Weiss law "
         r"$\chi=\dfrac{C}{T-\theta}$ with $\theta=-50\,\mathrm{K}$. Which statement is CORRECT?",
    opts=[r"The dominant exchange interaction is antiferromagnetic, and $\chi$ stays finite at every "
          r"$T>0$",
          r"The susceptibility diverges at $T=-50\,\mathrm{K}$, where the material orders",
          r"The material is ferromagnetic with a Curie temperature of $50\,\mathrm{K}$",
          r"A negative $\theta$ means the material is diamagnetic"],
    ans=0,
    sol=r"The sign of $\theta$ reports the sign of the exchange coupling. A POSITIVE $\theta$ signals "
        r"ferromagnetic exchange, with $\chi$ diverging at $T=\theta$ where spontaneous order sets in. A "
        r"NEGATIVE $\theta$, as here, signals antiferromagnetic exchange: the denominator $T+50$ never "
        r"vanishes for $T>0$, so $\chi$ remains finite everywhere and instead passes through a maximum at the "
        r"Neel temperature, below which the law fails altogether. Option B is unphysical - it locates the "
        r"divergence at a negative absolute temperature. Option D confuses two distinct effects: "
        r"Curie-Weiss behaviour describes PARAMAGNETIC moments (here $\chi>0$), whereas diamagnetism is a "
        r"small negative $\chi$ that is nearly temperature independent.",
    tags=["Curie-Weiss", "antiferromagnetism", "susceptibility"])

# ---------------- 06  solid / semiconductor-carriers  (MSQ, key [0,1,3]) ----------------
add(id="AN5-06", lane="solid", sub="semiconductor-carriers", type="MSQ",
    stem=r"A silicon crystal is doped with donors of concentration $N_d$. Let $n$ and $p$ be the electron and "
         r"hole concentrations and $n_i$ the intrinsic carrier concentration at the same temperature. Which "
         r"statement(s) is/are CORRECT?",
    opts=[r"In thermal equilibrium $np=n_i^{2}$, whatever the doping level",
          r"For $N_d\gg n_i$ the material has $n\approx N_d$ and $p\approx n_i^{2}/N_d$, so the hole "
          r"concentration is SUPPRESSED by doping",
          r"Doubling $N_d$ doubles $n_i$",
          r"$n_i$ varies with temperature as $T^{3/2}\exp\!\left(-E_g/2k_BT\right)$"],
    ans=[0, 1, 3],
    sol=r"The law of mass action $np=n_i^{2}$ holds in equilibrium at fixed temperature regardless of doping, "
        r"because adding donors shifts the Fermi level without changing the product - so A holds, and B is its "
        r"immediate consequence: majority carriers rise, MINORITY carriers fall by the same factor. That "
        r"suppression is what makes a $p$-$n$ junction rectify. D is the standard result from integrating the "
        r"band-edge densities of states with Boltzmann tails, the exponential half-gap factor dominating. "
        r"C is the trap and it is a definitional error: $n_i$ is the INTRINSIC concentration, a property of "
        r"the host material and temperature alone ($E_g$, effective masses, $T$). It is completely "
        r"independent of how much dopant is added - doping changes $n$ and $p$ individually while leaving "
        r"$n_i$ untouched.",
    tags=["law of mass action", "doping", "intrinsic carriers"])

# ---------------- 07  em / skin-depth  (NAT) ----------------
add(id="AN5-07", lane="em", sub="skin-depth", type="NAT",
    stem=r"A good conductor has skin depth $\delta=\sqrt{\dfrac{2}{\omega\mu\sigma}}$. For copper "
         r"($\sigma=5.9\times10^{7}\,\mathrm{S\,m^{-1}}$, $\mu=\mu_0=4\pi\times10^{-7}\,\mathrm{H\,m^{-1}}$) "
         r"at the mains frequency $f=50\,\mathrm{Hz}$, the skin depth in millimetres (one decimal place) is",
    opts=[], ans="9.0 to 9.5",
    sol=r"With $\omega=2\pi f=314.16\,\mathrm{rad\,s^{-1}}$, "
        r"$\omega\mu\sigma=(314.16)(1.2566\times10^{-6})(5.9\times10^{7})=2.329\times10^{4}$, so "
        r"$\delta=\sqrt{\dfrac{2}{2.329\times10^{4}}}=9.27\times10^{-3}\,\mathrm{m}=9.3\,\mathrm{mm}$. "
        r"Two traps: writing $f$ where $\omega$ belongs inflates the answer by $\sqrt{2\pi}=2.5$, and dropping "
        r"the factor $2$ shrinks it by $\sqrt{2}$. The physical reading is that at $50\,\mathrm{Hz}$ the "
        r"current in a thick busbar flows in roughly the outer centimetre, so conductors much fatter than "
        r"that waste copper - and since $\delta\propto f^{-1/2}$, at $1\,\mathrm{GHz}$ the same metal confines "
        r"the current to about $2\,\mu\mathrm{m}$, which is why microwave components are merely silver plated.",
    tags=["skin depth", "good conductor", "frequency scaling"])

# ---------------- 08  em / gauge-transformation  (MCQ, key D) ----------------
add(id="AN5-08", lane="em", sub="gauge-transformation", type="MCQ",
    stem=r"The electromagnetic potentials may be changed by "
         r"$\mathbf{A}\to\mathbf{A}+\nabla\chi$ and $V\to V-\dfrac{\partial\chi}{\partial t}$ for any scalar "
         r"function $\chi(\mathbf{r},t)$. Which statement is CORRECT?",
    opts=[r"The transformation leaves $\mathbf{B}$ unchanged but alters $\mathbf{E}$",
          r"The Lorenz condition $\nabla\cdot\mathbf{A}+\mu_0\varepsilon_0\dfrac{\partial V}{\partial t}=0$ "
          r"fixes $\mathbf{A}$ uniquely",
          r"Gauge freedom exists only in magnetostatics, where $V$ plays no role",
          r"Both $\mathbf{E}$ and $\mathbf{B}$ are unchanged, yet $\mathbf{A}$ still has observable "
          r"consequences, as in the Aharonov-Bohm effect"],
    ans=3,
    sol=r"$\mathbf{B}=\nabla\times\mathbf{A}$ is unchanged because $\nabla\times\nabla\chi=0$, and "
        r"$\mathbf{E}=-\nabla V-\dfrac{\partial\mathbf{A}}{\partial t}$ is unchanged because the two added "
        r"pieces $+\nabla\dfrac{\partial\chi}{\partial t}$ and $-\nabla\dfrac{\partial\chi}{\partial t}$ "
        r"cancel exactly - so A fails. The subtlety in D is the genuinely quantum part: an electron passing "
        r"either side of a confined flux acquires a phase $\dfrac{q}{\hbar}\oint\mathbf{A}\cdot d\boldsymbol{l}$ "
        r"and the interference pattern shifts, even though it travels only where $\mathbf{B}=0$. The potential "
        r"is therefore more than bookkeeping, though only its gauge-invariant loop integral - the enclosed "
        r"flux - is measurable. B fails because the Lorenz condition still permits any $\chi$ obeying the wave "
        r"equation $\Box\chi=0$; C fails because the freedom is fully general.",
    tags=["gauge invariance", "Aharonov-Bohm", "Lorenz gauge"])

# ---------------- 09  thermo / third-law  (MSQ, key [0,1,2]) ----------------
add(id="AN5-09", lane="thermo", sub="third-law", type="MSQ",
    stem=r"Which statement(s) about the third law of thermodynamics is/are CORRECT?",
    opts=[r"The entropy of a perfect crystalline solid tends to zero as $T\to0$",
          r"All heat capacities must vanish as $T\to0$",
          r"The thermal expansivity $\alpha=\dfrac{1}{V}\left(\dfrac{\partial V}{\partial T}\right)_P$ tends "
          r"to zero as $T\to0$",
          r"Absolute zero can be reached in a finite number of steps provided the working substance is ideal"],
    ans=[0, 1, 2],
    sol=r"A is the Nernst statement. B follows: if $S\to0$ then "
        r"$S(T)=\displaystyle\int_0^{T}\dfrac{C}{T'}dT'$ can only converge if $C\to0$, which is why the "
        r"classical Dulong-Petit value $3Nk_B$ must fail at low temperature and why the Debye $T^{3}$ law "
        r"exists. C follows from the Maxwell relation "
        r"$\left(\dfrac{\partial S}{\partial P}\right)_T=-V\alpha$: if $S\to0$ for every pressure, its "
        r"pressure derivative vanishes too, so $\alpha\to0$. D is the trap - it states the exact OPPOSITE of "
        r"the unattainability principle. Each halving of the temperature yields a smaller entropy reduction as "
        r"the isentropes converge, so absolute zero needs infinitely many steps. Experiments reach "
        r"nanokelvins, never zero.",
    tags=["third law", "Nernst", "unattainability"])

# ---------------- 10  thermo / heat-pump-cop  (MCQ, key B) ----------------
add(id="AN5-10", lane="thermo", sub="heat-pump-cop", type="MCQ",
    stem=r"A reversible heat pump keeps a room at $22\,{}^\circ\mathrm{C}$ while the outside air is at "
         r"$2\,{}^\circ\mathrm{C}$. Its coefficient of performance for HEATING is closest to",
    opts=[r"$13.8$", r"$14.8$", r"$0.068$", r"$1.10$"],
    ans=1,
    sol=r"Work in kelvin: $T_h=295\,\mathrm{K}$, $T_c=275\,\mathrm{K}$, $T_h-T_c=20\,\mathrm{K}$. For heating, "
        r"$\mathrm{COP}_{\mathrm{heat}}=\dfrac{Q_h}{W}=\dfrac{T_h}{T_h-T_c}=\dfrac{295}{20}=14.8$. "
        r"Option A is the deliberate trap: $\dfrac{T_c}{T_h-T_c}=\dfrac{275}{20}=13.8$ is the COP for "
        r"COOLING, and the two differ by exactly $1$ since $Q_h=Q_c+W$. Option C is the Carnot EFFICIENCY "
        r"$1-T_c/T_h=0.068$, the reciprocal-style trap of treating the pump as an engine. The headline point: "
        r"the device delivers about fifteen joules of heat per joule of work, because it MOVES heat rather "
        r"than generating it - a resistive heater is stuck at $\mathrm{COP}=1$. Using Celsius would give the "
        r"absurd $22/20=1.1$, option D.",
    tags=["heat pump", "COP", "Carnot"])

# ---------------- 11  quantum / ehrenfest  (MCQ, key C) ----------------
add(id="AN5-11", lane="quantum", sub="ehrenfest", type="MCQ",
    stem=r"Ehrenfest's theorem gives $\dfrac{d\langle p\rangle}{dt}=-\left\langle\dfrac{dV}{dx}\right\rangle$ "
         r"for a particle in a potential $V(x)$. Which statement is CORRECT?",
    opts=[r"It shows that $\langle x\rangle$ follows the classical trajectory exactly, for any potential",
          r"It holds only for stationary states, where expectation values are time independent",
          r"The classical equation $m\ddot{\langle x\rangle}=-V'(\langle x\rangle)$ is recovered exactly only "
          r"when $V$ is at most quadratic in $x$",
          r"It requires the explicit limit $\hbar\to0$ to be taken before it is valid"],
    ans=2,
    sol=r"The theorem is exact for any state and any potential, so B and D are wrong - it is a straight "
        r"consequence of the Schrodinger equation, with no classical limit assumed. The subtlety is the "
        r"ORDER of averaging: the theorem gives $\langle V'(x)\rangle$, whereas Newton's law would need "
        r"$V'(\langle x\rangle)$. Expanding about $\langle x\rangle$, "
        r"$\langle V'(x)\rangle=V'(\langle x\rangle)+\tfrac12V'''(\langle x\rangle)\langle(\Delta x)^{2}\rangle"
        r"+\dots$, so the two agree exactly only when $V'''=0$, i.e. $V$ at most quadratic - free particle, "
        r"uniform field, harmonic oscillator. That is why a coherent state of the oscillator tracks the "
        r"classical orbit forever without spreading, while a wave packet in an anharmonic well does not, "
        r"which rules out A.",
    tags=["Ehrenfest theorem", "classical limit", "wave packet"])

# ---------------- 12  optics / group-velocity  (MCQ, key A) ----------------
add(id="AN5-12", lane="optics", sub="group-velocity", type="MCQ",
    stem=r"A transparent glass has refractive index $n=1.500$ at $\lambda=600\,\mathrm{nm}$, where the "
         r"dispersion is $\dfrac{dn}{d\lambda}=-4.0\times10^{4}\,\mathrm{m^{-1}}$. Using the group index "
         r"$n_g=n-\lambda\dfrac{dn}{d\lambda}$, the group velocity of a pulse is closest to",
    opts=[r"$1.97\times10^{8}\,\mathrm{m\,s^{-1}}$", r"$2.03\times10^{8}\,\mathrm{m\,s^{-1}}$",
          r"$2.00\times10^{8}\,\mathrm{m\,s^{-1}}$", r"$3.00\times10^{8}\,\mathrm{m\,s^{-1}}$"],
    ans=0,
    sol=r"$n_g=1.500-(600\times10^{-9})(-4.0\times10^{4})=1.500+0.024=1.524$, so "
        r"$v_g=\dfrac{c}{n_g}=\dfrac{3.00\times10^{8}}{1.524}=1.97\times10^{8}\,\mathrm{m\,s^{-1}}$. "
        r"Compare the PHASE velocity $c/n=2.00\times10^{8}$, option C: in a normally dispersive medium "
        r"($dn/d\lambda<0$) the group index exceeds $n$, so the pulse ENVELOPE travels slower than its "
        r"carrier. Option B comes from a sign slip that gives $n_g=1.476$ and would place the pulse ahead of "
        r"its own wavefronts. The difference looks tiny, but over a kilometre of fibre the resulting "
        r"group-velocity dispersion is what broadens pulses and caps the data rate.",
    tags=["group velocity", "dispersion", "group index"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-5",
    "label": "APEX TEXT V \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N5",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 5. Nuclear and solid-state depth: SEMF competition, moderation, deuteron, "
            "Wiedemann-Franz, Curie-Weiss sign, carrier statistics, plus skin depth, gauge freedom, "
            "third law and group velocity. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-5\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf5.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
