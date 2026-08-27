#!/usr/bin/env python3
# APEX TEXT XVIII  (pf-apex-nf-18, stage N18) - 12 non-figure GATE-level questions.
# Seventh exam-weighted bank. Deficits after nf17: quantum +4, solid +3, nuclear +3,
# atomic +3, em +2, classical +2, mathphys +2, thermo/statmech +1.
# Lane plan: quantum x2, solid x2, nuclear x2, atomic x2, em x1, classical x1, statmech x1, mathphys x1.
# Key steering: series MCQ ledger B:42 C:40 A:37 D:35 -> use D,A,D,A (no B, no C).
# MSQ false options at A,B,C (series D:20, A/B/C all 17 - keep avoiding D).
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

# ---------------- 01  solid / fermi-energy  (NAT) ----------------
add(id="AN18-01", lane="solid", sub="fermi-energy-metal", type="NAT",
    stem=r"Copper has a free-electron density $n=8.5\times10^{28}\,\mathrm{m^{-3}}$. Using "
         r"$E_F=\dfrac{\hbar^{2}}{2m}\left(3\pi^{2}n\right)^{2/3}$ with "
         r"$\hbar=1.055\times10^{-34}\,\mathrm{J\,s}$ and $m=9.109\times10^{-31}\,\mathrm{kg}$, the Fermi "
         r"energy in eV is",
    opts=[], ans="6.80 to 7.30",
    sol=r"Evaluating the bracket, $3\pi^{2}n=2.517\times10^{30}\,\mathrm{m^{-3}}$, whose two-thirds power "
        r"is $1.851\times10^{20}\,\mathrm{m^{-2}}$. Multiplying by "
        r"$\dfrac{\hbar^{2}}{2m}=6.108\times10^{-39}$ gives "
        r"$E_F=1.13\times10^{-18}\,\mathrm{J}=7.06\,\mathrm{eV}$, in good agreement with the accepted "
        r"$7.0\,\mathrm{eV}$ for copper. "
        r"The corresponding Fermi temperature is $T_F=E_F/k_B\approx8.2\times10^{4}\,\mathrm{K}$, some "
        r"270 times room temperature. That single number explains why the electron gas in a metal is "
        r"DEGENERATE at all ordinary temperatures, why only the fraction $\sim T/T_F$ of electrons near "
        r"the surface can absorb heat, and hence why the electronic heat capacity is about a hundred times "
        r"smaller than the classical equipartition estimate. The trap is dropping the exponent to "
        r"$n^{1/3}$ or forgetting the $3\pi^{2}$ factor entirely.",
    tags=["Fermi energy", "degenerate electron gas", "Fermi temperature"])

# ---------------- 02  solid / debye-t-cubed  (MCQ, key D) ----------------
add(id="AN18-02", lane="solid", sub="debye-t-cubed", type="MCQ",
    stem=r"At temperatures well below the Debye temperature, the heat capacity of an insulating crystal "
         r"is measured at $T$ and again at $2T$. The ratio $C(2T)/C(T)$ is approximately",
    opts=[r"$2$, since the capacity is linear in $T$ at low temperature",
          r"$1$, since the Dulong-Petit value is already reached",
          r"$4$", r"$8$"],
    ans=3,
    sol=r"The Debye model gives $C\propto T^{3}$ in the low-temperature limit, so doubling the temperature "
        r"multiplies the capacity by $2^{3}=8$. The cube arises from phase-space counting: only modes with "
        r"$\hbar\omega\lesssim k_BT$ are excited, and in three dimensions the number of such modes grows "
        r"as the cube of the cut-off wavevector. "
        r"Option A is the answer for the ELECTRONIC contribution in a metal, which is linear in $T$ and "
        r"therefore dominates at the lowest temperatures - plotting $C/T$ against $T^{2}$ separates the "
        r"two terms and is a standard experimental technique. Option B describes the opposite, "
        r"high-temperature limit where $C\to3Nk_B$ and the ratio really is $1$. Option C would follow from "
        r"a $T^{2}$ law, which is what a two-dimensional crystal would give - the exponent tracks the "
        r"dimensionality.",
    tags=["Debye model", "low-temperature limit", "dimensionality"])

# ---------------- 03  quantum / harmonic-oscillator-thermal  (MSQ, false at A) ----------------
add(id="AN18-03", lane="quantum", sub="oscillator-thermal-average", type="MSQ",
    stem=r"A single quantum harmonic oscillator of frequency $\omega$ is in thermal equilibrium at "
         r"temperature $T$. Which statement(s) is/are CORRECT?",
    opts=[r"As $T\to0$ the mean energy tends to zero, since all thermal excitation is frozen out",
          r"The mean occupation number is "
          r"$\langle n\rangle=\dfrac{1}{e^{\hbar\omega/k_BT}-1}$",
          r"In the limit $k_BT\gg\hbar\omega$ the mean energy approaches $k_BT$, recovering equipartition",
          r"The partition function is $Z=\dfrac{e^{-\hbar\omega/2k_BT}}{1-e^{-\hbar\omega/k_BT}}$"],
    ans=[1, 2, 3],
    sol=r"Summing the geometric series over $E_n=\left(n+\tfrac12\right)\hbar\omega$ gives D directly, and "
        r"differentiating $-\partial\ln Z/\partial\beta$ yields "
        r"$\langle E\rangle=\tfrac{1}{2}\hbar\omega+\dfrac{\hbar\omega}{e^{\hbar\omega/k_BT}-1}$, whose "
        r"second term identifies the Bose-Einstein occupation of B. Expanding the exponential for "
        r"$k_BT\gg\hbar\omega$ gives $\langle E\rangle\to k_BT$, which is C - equipartition counts "
        r"$\tfrac12k_BT$ each for the kinetic and potential terms. "
        r"A is the trap. As $T\to0$ the mean energy tends to $\tfrac{1}{2}\hbar\omega$, NOT zero: the "
        r"zero-point energy survives at absolute zero and is a purely quantum residue. It is real enough "
        r"to measure - it keeps helium liquid at atmospheric pressure down to $0\,\mathrm{K}$, and it "
        r"produces the Casimir force between conducting plates.",
    tags=["Bose-Einstein occupation", "zero-point energy", "equipartition limit"])

# ---------------- 04  quantum / clebsch-gordan  (MCQ, key A) ----------------
add(id="AN18-04", lane="quantum", sub="clebsch-gordan", type="MCQ",
    stem=r"An electron in a $d$ orbital $(l=2)$ has its orbital and spin angular momenta coupled. The "
         r"allowed values of the total angular momentum quantum number $j$, and the total number of "
         r"states, are",
    opts=[r"$j=\tfrac{5}{2},\tfrac{3}{2}$, with $6+4=10$ states",
          r"$j=2,1$, with $5+3=8$ states",
          r"$j=\tfrac{5}{2}$ only, with $6$ states",
          r"$j=\tfrac{7}{2},\tfrac{5}{2},\tfrac{3}{2},\tfrac{1}{2}$, with $20$ states"],
    ans=0,
    sol=r"The triangle rule gives $j$ from $|l-s|$ to $l+s$ in integer steps, so with $l=2$ and "
        r"$s=\tfrac12$ only $j=\tfrac52$ and $j=\tfrac32$ occur. Their multiplicities are "
        r"$2j+1=6$ and $4$, totalling $10$ - which must equal "
        r"$(2l+1)(2s+1)=5\times2=10$, and that consistency check is the fastest way to confirm any "
        r"coupling. The two levels are the $^{2}D_{5/2}$ and $^{2}D_{3/2}$ terms whose separation is the "
        r"fine structure. Option B forgets that half-integer spin forces half-integer $j$. Option D "
        r"over-counts by allowing $j$ to run beyond $l+s$. Option C keeps only the stretched state, the "
        r"error of assuming spin must align with orbital motion.",
    tags=["angular momentum addition", "triangle rule", "state counting"])

# ---------------- 05  atomic / rotational-constant  (NAT) ----------------
add(id="AN18-05", lane="atomic", sub="rotational-constant", type="NAT",
    stem=r"The ${}^{12}\mathrm{C}{}^{16}\mathrm{O}$ molecule has bond length "
         r"$R=1.128\,\text{\AA}=1.128\times10^{-10}\,\mathrm{m}$. With "
         r"$1\,\mathrm{u}=1.6605\times10^{-27}\,\mathrm{kg}$, $h=6.626\times10^{-34}\,\mathrm{J\,s}$ and "
         r"$c=2.998\times10^{10}\,\mathrm{cm\,s^{-1}}$, the rotational constant "
         r"$B=\dfrac{h}{8\pi^{2}cI}$, in $\mathrm{cm^{-1}}$, is",
    opts=[], ans="1.85 to 2.00",
    sol=r"The reduced mass is $\mu=\dfrac{12\times16}{28}=6.857\,\mathrm{u}"
        r"=1.1386\times10^{-26}\,\mathrm{kg}$, giving a moment of inertia "
        r"$I=\mu R^{2}=1.449\times10^{-46}\,\mathrm{kg\,m^{2}}$. Then "
        r"$B=\dfrac{6.626\times10^{-34}}{8\pi^{2}(2.998\times10^{10})(1.449\times10^{-46})}"
        r"=1.93\,\mathrm{cm^{-1}}$, matching the spectroscopic value of $1.931\,\mathrm{cm^{-1}}$. "
        r"Rotational lines appear at $2B$ spacing, about $3.86\,\mathrm{cm^{-1}}$, placing pure rotational "
        r"spectra in the far infrared and microwave. Traps: using the total mass $28\,\mathrm{u}$ instead "
        r"of the reduced mass underestimates $B$ by a factor of four; and omitting $c$ leaves the answer "
        r"in hertz rather than wavenumbers.",
    tags=["rotational spectroscopy", "reduced mass", "moment of inertia"])

# ---------------- 06  atomic / selection-rules-em  (MSQ, false at B) ----------------
add(id="AN18-06", lane="atomic", sub="multipole-selection", type="MSQ",
    stem=r"Concerning electric dipole (E1) radiative transitions in a one-electron atom, which "
         r"statement(s) is/are CORRECT?",
    opts=[r"The parity of the initial and final states must DIFFER",
          r"Transitions with $\Delta l=0$ are allowed provided $\Delta j=\pm1$",
          r"$\Delta j=0$ is allowed, except that $j=0\to j=0$ is strictly forbidden",
          r"A transition forbidden for E1 may still proceed by magnetic dipole or electric quadrupole "
          r"radiation, though far more slowly"],
    ans=[0, 2, 3],
    sol=r"The E1 operator is the position vector, which is odd, so a non-zero matrix element requires "
        r"opposite parities - that is A, Laporte's rule. Since the photon carries one unit of angular "
        r"momentum, $\Delta j=0,\pm1$ is allowed, but $0\to0$ cannot conserve it, giving C. D is the "
        r"reason 'forbidden' lines are seen at all: the $21\,\mathrm{cm}$ hydrogen line and nebular "
        r"[O III] lines are magnetic dipole and quadrupole transitions with lifetimes of millions of "
        r"years, visible only because interstellar densities are too low for collisional de-excitation. "
        r"B is the trap. For a single electron, parity is $(-1)^{l}$, so $\Delta l=0$ means NO parity "
        r"change and the E1 matrix element vanishes identically - regardless of what $j$ does. The rule is "
        r"$\Delta l=\pm1$ strictly; $\Delta j=0$ is permitted only when $l$ still changes, as in "
        r"$p_{1/2}\to s_{1/2}$.",
    tags=["Laporte rule", "E1 selection rules", "forbidden transitions"])

# ---------------- 07  nuclear / binding-energy-per-nucleon  (MCQ, key D) ----------------
add(id="AN18-07", lane="nuclear", sub="binding-curve", type="MCQ",
    stem=r"The binding energy per nucleon curve peaks near $A=56$ at about $8.8\,\mathrm{MeV}$ and falls "
         r"off on both sides. The fall-off at LOW $A$ and at HIGH $A$ are caused respectively by",
    opts=[r"the asymmetry term at low $A$ and the pairing term at high $A$",
          r"the Coulomb term at low $A$ and the volume term at high $A$",
          r"shell effects at low $A$ and the asymmetry term at high $A$",
          r"the SURFACE term at low $A$, and the COULOMB term at high $A$"],
    ans=3,
    sol=r"In the semi-empirical mass formula the volume term $a_VA$ gives a constant binding per nucleon; "
        r"everything else is a correction. At small $A$ a large fraction of nucleons sit on the surface "
        r"with fewer neighbours, and the surface term $-a_SA^{2/3}$ divided by $A$ scales as "
        r"$A^{-1/3}$ - a penalty that shrinks as the nucleus grows, producing the steep initial rise. At "
        r"large $A$ the Coulomb term $-a_CZ^{2}/A^{1/3}$ divided by $A$ grows roughly as $A^{2/3}$, "
        r"because the repulsion is long-ranged and every proton repels every other, whereas the strong "
        r"force saturates. That competition sets the peak near iron and makes fusion exothermic below it "
        r"and fission exothermic above. Option B has it backwards - the volume term cannot cause any "
        r"fall-off, being constant per nucleon. The asymmetry and pairing terms modulate the curve but do "
        r"not produce its overall shape.",
    tags=["semi-empirical mass formula", "surface term", "Coulomb term"])

# ---------------- 08  nuclear / cross-section-barn  (NAT) ----------------
add(id="AN18-08", lane="nuclear", sub="reaction-rate", type="NAT",
    stem=r"A beam of $10^{12}$ neutrons per second strikes a thin foil containing "
         r"$N=5.0\times10^{22}$ target nuclei per $\mathrm{cm^{2}}$ of beam area. The reaction cross "
         r"section is $\sigma=2.0\,\mathrm{barn}$, where $1\,\mathrm{barn}=10^{-24}\,\mathrm{cm^{2}}$. "
         r"The reaction rate, in units of $10^{11}$ reactions per second, is",
    opts=[], ans="0.95 to 1.05",
    sol=r"The rate is $R=\Phi N\sigma$, where $N$ is the areal density of targets. Substituting, "
        r"$R=\left(10^{12}\right)\left(5.0\times10^{22}\right)\left(2.0\times10^{-24}\right)"
        r"=\left(10^{12}\right)\left(0.10\right)=1.0\times10^{11}$ reactions per second, "
        r"that is $1.0$ in the requested units. "
        r"Equivalently the interaction probability per incident neutron is "
        r"$N\sigma=0.10$, so one neutron in ten reacts - a thin-target approximation that is valid "
        r"precisely because that fraction is small. The barn is defined as $10^{-24}\,\mathrm{cm^{2}}$ "
        r"because it is roughly the geometric cross-section of a medium-mass nucleus, so cross-sections "
        r"quoted in barns are near unity in nuclear terms - the name is a joke about hitting the broad "
        r"side of one. The dominant trap is mixing centimetre and metre units, which shifts the answer by "
        r"$10^{4}$.",
    tags=["cross section", "reaction rate", "barn units"])

# ---------------- 09  em / larmor-power  (NAT) ----------------
add(id="AN18-09", lane="em", sub="cyclotron-radiation", type="NAT",
    stem=r"An electron moves in a circle of radius $r=0.10\,\mathrm{m}$ at a speed such that its "
         r"centripetal acceleration is $a=1.0\times10^{18}\,\mathrm{m\,s^{-2}}$. Using the Larmor formula "
         r"$P=\dfrac{q^{2}a^{2}}{6\pi\varepsilon_0c^{3}}$ with "
         r"$q=1.602\times10^{-19}\,\mathrm{C}$, $\varepsilon_0=8.854\times10^{-12}\,\mathrm{F\,m^{-1}}$ "
         r"and $c=2.998\times10^{8}\,\mathrm{m\,s^{-1}}$, the radiated power, in units of "
         r"$10^{-19}\,\mathrm{W}$, is",
    opts=[], ans="55.0 to 59.0",
    sol=r"The numerator is $q^{2}a^{2}=\left(1.602\times10^{-19}\right)^{2}\left(10^{18}\right)^{2}"
        r"=2.566\times10^{-38}\times10^{36}=2.566\times10^{-2}$. The denominator is "
        r"$6\pi\varepsilon_0c^{3}=6\pi\left(8.854\times10^{-12}\right)\left(2.694\times10^{25}\right)"
        r"=4.497\times10^{15}$. Dividing, "
        r"$P=\dfrac{2.566\times10^{-2}}{4.497\times10^{15}}=5.71\times10^{-18}\,\mathrm{W}$, "
        r"which is $57.1$ in the requested units of $10^{-19}\,\mathrm{W}$. "
        r"The radius is deliberately irrelevant - Larmor's formula depends only on the ACCELERATION, and "
        r"quoting $r$ invites the error of computing a centripetal force instead.",
    tags=["Larmor formula", "radiated power", "irrelevant data"])

# ---------------- 10  classical / effective-potential-kepler  (MCQ, key A) ----------------
add(id="AN18-10", lane="classical", sub="orbit-eccentricity", type="MCQ",
    stem=r"A satellite of mass $m$ moves under an inverse-square attraction with total energy $E$ and "
         r"angular momentum $L$. The orbit is a CIRCLE precisely when",
    opts=[r"$E$ equals the minimum of the effective potential, so that $r$ cannot vary",
          r"$E=0$, the boundary between bound and unbound motion",
          r"$L=0$, so there is no angular variation", r"$E<0$, which is the condition for any bound orbit"],
    ans=0,
    sol=r"The radial motion is governed by "
        r"$E=\tfrac{1}{2}m\dot{r}^{2}+V_{\mathrm{eff}}(r)$ with "
        r"$V_{\mathrm{eff}}=-\dfrac{k}{r}+\dfrac{L^{2}}{2mr^{2}}$. A circular orbit means $\dot{r}=0$ "
        r"for all time, which requires $E=V_{\mathrm{eff}}^{\min}$ exactly - the particle sits at the "
        r"bottom of the radial well. The eccentricity satisfies "
        r"$e=\sqrt{1+\dfrac{2EL^{2}}{mk^{2}}}$, and setting $E$ to the minimum value "
        r"$-\dfrac{mk^{2}}{2L^{2}}$ gives $e=0$, confirming the circle. Option D is necessary but not "
        r"sufficient: any $E<0$ gives a bound ELLIPSE, and only the extreme value gives a circle. Option B "
        r"gives a parabolic escape trajectory with $e=1$. Option C is the degenerate case of purely radial "
        r"infall along a straight line - the opposite of circular motion.",
    tags=["effective potential", "eccentricity", "circular orbit condition"])

# ---------------- 11  statmech / entropy-mixing  (MSQ, false at C) ----------------
add(id="AN18-11", lane="statmech", sub="gibbs-paradox", type="MSQ",
    stem=r"Two equal volumes of ideal gas at the same temperature and pressure are allowed to mix by "
         r"removing a partition. Which statement(s) is/are CORRECT?",
    opts=[r"If the gases are DIFFERENT species, the entropy increases by $2Nk_B\ln2$ for $N$ molecules of "
          r"each",
          r"If the gases are IDENTICAL, the entropy change is zero",
          r"The classical Sackur-Tetrode expression without the $1/N!$ factor correctly predicts zero "
          r"entropy change for identical gases",
          r"Resolving the paradox requires treating identical particles as INDISTINGUISHABLE, which "
          r"quantum mechanics supplies naturally"],
    ans=[0, 1, 3],
    sol=r"For distinct species each gas doubles its accessible volume, giving "
        r"$\Delta S=2Nk_B\ln2$, which is A. For identical gases removing the partition changes nothing "
        r"observable and the entropy must be unchanged, which is B. "
        r"C is the trap and states the paradox backwards. The naive classical calculation WITHOUT the "
        r"Gibbs factor $1/N!$ predicts the same $2Nk_B\ln2$ increase even for identical gases - a "
        r"nonsensical result, since the process is reversible by simply reinserting the partition. It is "
        r"only after dividing the partition function by $N!$ that the entropy becomes properly extensive "
        r"and the spurious mixing term disappears, which is D. Gibbs inserted the factor by hand in 1875; "
        r"quantum indistinguishability later explained why it belongs there.",
    tags=["Gibbs paradox", "entropy of mixing", "indistinguishability"])

# ---------------- 12  mathphys / greens-function-poisson  (MCQ, key D) ----------------
add(id="AN18-12", lane="mathphys", sub="greens-function-boundary", type="MCQ",
    stem=r"To solve Poisson's equation $\nabla^{2}\phi=-\rho/\varepsilon_0$ in a region bounded by a "
         r"grounded conductor, one uses a Green function $G(\mathbf{r},\mathbf{r}')$ satisfying "
         r"$\nabla^{2}G=-\delta^{3}(\mathbf{r}-\mathbf{r}')$. The appropriate boundary condition and its "
         r"physical meaning are",
    opts=[r"$\partial G/\partial n=0$ on the boundary, corresponding to a fixed surface charge",
          r"$G$ periodic on the boundary, corresponding to a repeating lattice",
          r"$G\to0$ at infinity only, the conductor being irrelevant to the Green function",
          r"$G=0$ on the boundary, so that $G$ is the potential of a unit point charge in the presence of "
          r"the grounded conductor - precisely the image-charge construction"],
    ans=3,
    sol=r"With Dirichlet data - the potential specified on the conductor - one chooses $G$ to VANISH "
        r"there, so the boundary term in Green's identity drops out and the solution reduces to a clean "
        r"integral over the source. Such a $G$ is exactly the potential of a unit point charge sitting "
        r"near a grounded conductor, which is why the method of images and the Dirichlet Green function "
        r"are the same construction: for a grounded plane, "
        r"$G=\dfrac{1}{4\pi}\left(\dfrac{1}{|\mathbf{r}-\mathbf{r}'|}-\dfrac{1}{|\mathbf{r}-\mathbf{r}''|}\right)$ "
        r"with $\mathbf{r}''$ the mirror point. Option A is the NEUMANN condition, appropriate when the "
        r"normal derivative is specified instead. Option C abandons the boundary altogether and returns "
        r"the free-space Coulomb Green function, which cannot satisfy the conductor's constraint. A useful "
        r"property is the symmetry $G(\mathbf{r},\mathbf{r}')=G(\mathbf{r}',\mathbf{r})$, the "
        r"mathematical statement of reciprocity.",
    tags=["Dirichlet Green function", "method of images", "boundary conditions"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-18",
    "label": "APEX TEXT XVIII \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N18",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Seventh exam-weighted text set, closing the last lane gaps: quantum x2, solid state x2, "
            "nuclear x2, atomic x2, EM x1, classical x1, statistical mechanics x1, mathematical physics "
            "x1. Copper's Fermi energy and temperature, the Debye cube, oscillator zero-point survival, "
            "d-electron coupling, the CO rotational constant, Laporte's rule, why the binding curve "
            "peaks at iron, thin-target reaction rates, Larmor power with deliberately irrelevant data, "
            "the circular-orbit condition, the Gibbs paradox and Dirichlet Green functions. "
            "AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-18\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf18.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
