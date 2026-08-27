#!/usr/bin/env python3
# APEX TEXT III  (pf-apex-nf-3, stage N3) - 12 non-figure GATE/CSIR-level questions.
# Strings are emitted with json.dumps, so LaTeX backslashes are escaped correctly
# by the encoder (no manual backslash doubling, no control-char class of bugs).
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

# ---------------- 01  mathphys / green-function  (MCQ, key B) ----------------
add(id="AN3-01", lane="mathphys", sub="green-function", type="MCQ",
    stem=r"The Green's function $G(x,x')$ of the operator $\dfrac{d^2}{dx^2}$ on $0\le x\le 1$ is defined by "
         r"$\dfrac{\partial^2 G}{\partial x^2}=\delta(x-x')$ with the Dirichlet conditions $G(0,x')=G(1,x')=0$. "
         r"The value of $G\!\left(\tfrac12,\tfrac12\right)$ is",
    opts=[r"$+\dfrac14$", r"$-\dfrac14$", r"$-\dfrac12$", r"$-\dfrac18$"],
    ans=1,
    sol=r"Away from $x'$ the equation is $G''=0$, so $G=Ax$ for $x<x'$ (killing $G(0)=0$) and $G=B(x-1)$ for "
        r"$x>x'$ (killing $G(1)=0$). Continuity at $x=x'$ gives $Ax'=B(x'-1)$, and integrating the equation "
        r"across $x'$ gives the unit slope jump $B-A=1$. Solving, $A=x'-1$ and $B=x'$, i.e. "
        r"$G(x,x')=x_<\left(x_>-1\right)$, which is NEGATIVE throughout the interval. At $x=x'=\tfrac12$, "
        r"$G=\tfrac12\left(\tfrac12-1\right)=-\tfrac14$. Two traps: the sign (for $d^2/dx^2$ between Dirichlet "
        r"walls the Green's function is negative, unlike the $+$ convention used when the operator is written "
        r"$-d^2/dx^2$), and dropping the jump condition, which rescales the whole answer.",
    tags=["Green function", "Dirichlet", "jump condition"])

# ---------------- 02  thermo / clausius-clapeyron  (NAT) ----------------
add(id="AN3-02", lane="thermo", sub="clausius-clapeyron", type="NAT",
    stem=r"Water boils at $100\,{}^\circ\mathrm{C}$ under $1\,\mathrm{atm}=1.013\times10^{5}\,\mathrm{Pa}$, with molar "
         r"latent heat of vaporisation $L=40.7\,\mathrm{kJ\,mol^{-1}}$. Treating the vapour as an ideal gas and "
         r"neglecting the molar volume of the liquid, the DECREASE in the boiling point when the ambient pressure "
         r"falls to $0.90\,\mathrm{atm}$, in kelvin (two decimal places), is",
    opts=[], ans="2.70 to 3.00",
    sol=r"With $V_{\text{gas}}\gg V_{\text{liq}}$ and $V_{\text{gas}}=RT/P$, the Clausius-Clapeyron equation "
        r"$\dfrac{dP}{dT}=\dfrac{L}{T\,\Delta V}$ becomes $\dfrac{dP}{dT}=\dfrac{LP}{RT^{2}}$. Substituting "
        r"$T=373.15\,\mathrm{K}$: $\dfrac{dP}{dT}=\dfrac{(40700)(1.013\times10^{5})}{(8.314)(373.15)^{2}}"
        r"=3.56\times10^{3}\,\mathrm{Pa\,K^{-1}}$. A pressure drop of $\Delta P=0.10\times1.013\times10^{5}"
        r"=1.013\times10^{4}\,\mathrm{Pa}$ therefore lowers the boiling point by "
        r"$\Delta T=\dfrac{1.013\times10^{4}}{3.56\times10^{3}}\approx2.84\,\mathrm{K}$ (boiling at about "
        r"$97.2\,{}^\circ\mathrm{C}$, the familiar high-altitude result). The classic error is putting $T=100$ "
        r"into $T^2$ instead of $373.15\,\mathrm{K}$, which inflates $dP/dT$ by a factor $13.9$ and shrinks "
        r"the answer to $0.2\,\mathrm{K}$.",
    tags=["Clausius-Clapeyron", "latent heat", "boiling point"])

# ---------------- 03  thermo / response-functions  (MCQ, key D) ----------------
add(id="AN3-03", lane="thermo", sub="response-functions", type="MCQ",
    stem=r"For any homogeneous substance $C_P-C_V=\dfrac{TV\alpha^{2}}{\kappa_T}$, where $\alpha$ is the volume "
         r"thermal expansivity and $\kappa_T$ the isothermal compressibility. Which statement is CORRECT?",
    opts=[r"$C_P<C_V$ for a substance with negative $\alpha$, such as water between $0$ and $4\,{}^\circ\mathrm{C}$",
          r"$C_P=C_V$ holds only for an ideal gas in the low-density limit",
          r"$C_P-C_V=R$ per mole for every substance, as required by the third law",
          r"$C_P=C_V$ at any temperature where the volume expansivity vanishes"],
    ans=3,
    sol=r"The expansivity enters SQUARED, so the sign of $\alpha$ is irrelevant: with $T>0$, $V>0$ and "
        r"$\kappa_T>0$ (a stability requirement), $C_P\ge C_V$ always. Equality occurs precisely when "
        r"$\alpha=0$ - which really happens, at the $4\,{}^\circ\mathrm{C}$ density maximum of water, where "
        r"$C_P=C_V$ exactly. So option A inverts the physics and option B is too narrow. "
        r"$C_P-C_V=R$ follows from the general formula only for an ideal gas ($\alpha=1/T$, "
        r"$\kappa_T=1/P$ gives $TVP/T^{2}\cdot T=R$ per mole); it has nothing to do with the third law.",
    tags=["response functions", "Cp - Cv", "stability"])

# ---------------- 04  statmech / bose-einstein-condensation  (MCQ, key A) ----------------
add(id="AN3-04", lane="statmech", sub="bose-einstein-condensation", type="MCQ",
    stem=r"An ideal Bose gas of particles of mass $m$ and number density $n$ undergoes Bose-Einstein condensation "
         r"below $T_c\propto\dfrac{\hbar^{2}n^{2/3}}{m k_B}$. If the number density is increased EIGHTFOLD while "
         r"the particle mass is simultaneously HALVED, the condensation temperature changes by a factor",
    opts=[r"$8$", r"$4$", r"$2$", r"$16$"],
    ans=0,
    sol=r"$T_c\propto n^{2/3}/m$. The density factor contributes $8^{2/3}=(2^{3})^{2/3}=4$, and halving the mass "
        r"contributes another factor $2$, so $T_c$ rises by $4\times2=8$. Answering $4$ means the mass "
        r"dependence was dropped; answering $16$ comes from misreading the exponent as $n^{4/3}$; answering $2$ "
        r"comes from using $n^{1/3}$. Physically $T_c$ is set by the density at which the thermal de Broglie "
        r"wavelength becomes comparable to the interparticle spacing, $n\lambda_T^{3}\simeq2.612$, and lighter "
        r"particles have longer $\lambda_T$ at a given temperature - which is why condensing hydrogen is easier "
        r"than condensing rubidium.",
    tags=["BEC", "critical temperature", "scaling"])

# ---------------- 05  statmech / fluctuations  (MSQ, key [0,1,2]) ----------------
add(id="AN3-05", lane="statmech", sub="fluctuations", type="MSQ",
    stem=r"For a system in contact with a heat bath at temperature $T$, the canonical ensemble gives the "
         r"mean-square energy fluctuation $\langle(\Delta E)^{2}\rangle=k_BT^{2}C_V$. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"For an ideal monatomic gas of $N$ atoms, $\Delta E_{\mathrm{rms}}/\langle E\rangle=\sqrt{2/3N}$",
          r"The relation forces $C_V\ge0$, since the left-hand side cannot be negative",
          r"Relative fluctuations fall as $N^{-1/2}$, so the canonical and microcanonical ensembles predict the "
          r"same thermodynamics in the limit $N\to\infty$",
          r"The identical formula gives the energy fluctuation of the same system in the MICROCANONICAL ensemble"],
    ans=[0, 1, 2],
    sol=r"For the monatomic gas $\langle E\rangle=\tfrac32Nk_BT$ and $C_V=\tfrac32Nk_B$, so "
        r"$\langle(\Delta E)^{2}\rangle=\tfrac32Nk_B^{2}T^{2}$ and "
        r"$\dfrac{\Delta E_{\mathrm{rms}}}{\langle E\rangle}=\dfrac{\sqrt{3N/2}\,k_BT}{\tfrac32Nk_BT}"
        r"=\sqrt{\dfrac{2}{3N}}$, giving A. Since the mean square is non-negative, $C_V\ge0$ follows - the "
        r"statistical origin of thermal stability, so B holds. The $N^{-1/2}$ suppression is exactly the "
        r"statement of ensemble equivalence, so C holds. D is the trap: the microcanonical ensemble fixes the "
        r"energy by construction, so its energy fluctuation is ZERO. The formula is a property of the "
        r"canonical distribution, obtained as "
        r"$\langle(\Delta E)^{2}\rangle=\partial^{2}\ln Z/\partial\beta^{2}$, and cannot be carried over.",
    tags=["fluctuations", "canonical ensemble", "ensemble equivalence"])

# ---------------- 06  relativity / threshold-energy  (NAT) ----------------
add(id="AN3-06", lane="relativity", sub="threshold-energy", type="NAT",
    stem=r"A proton beam strikes a hydrogen target at rest, producing neutral pions through "
         r"$p+p\to p+p+\pi^{0}$. Taking $m_pc^{2}=938.3\,\mathrm{MeV}$ and $m_\pi c^{2}=135.0\,\mathrm{MeV}$, "
         r"the THRESHOLD KINETIC ENERGY of the incident proton, in MeV, is",
    opts=[], ans="277 to 283",
    sol=r"Work with the invariant $s$. For a projectile of energy $E$ on a target at rest, "
        r"$s=2m_p^{2}c^{4}+2m_pc^{2}E$. At threshold all three final particles are at rest in the "
        r"centre-of-momentum frame, so $\sqrt{s}=(2m_p+m_\pi)c^{2}$. Equating and subtracting the rest energy, "
        r"$T=\dfrac{(2m_p+m_\pi)^{2}c^{4}-4m_p^{2}c^{4}}{2m_pc^{2}}"
        r"=2m_\pi c^{2}\left(1+\dfrac{m_\pi}{4m_p}\right)$. Numerically "
        r"$T=270.0\left(1+\dfrac{135.0}{3753.2}\right)=270.0(1.0360)\approx279.7\,\mathrm{MeV}$. "
        r"The two traps are answering $135\,\mathrm{MeV}$ (the pion rest energy, which would be the "
        r"answer only in a collider) and answering $270\,\mathrm{MeV}$ (forgetting that the two protons must "
        r"also recoil, which costs the extra $\sim10\,\mathrm{MeV}$).",
    tags=["threshold", "invariant mass", "pion production"])

# ---------------- 07  relativity / simultaneity  (MSQ, key [0,2,3]) ----------------
add(id="AN3-07", lane="relativity", sub="simultaneity", type="MSQ",
    stem=r"Two events in flat spacetime are separated by a SPACELIKE interval, "
         r"$\Delta s^{2}=\Delta x^{2}-c^{2}\Delta t^{2}>0$. Which statement(s) is/are CORRECT?",
    opts=[r"There is an inertial frame in which the two events are simultaneous",
          r"A light signal emitted at one event can arrive at the other, so the events may be causally related",
          r"The TIME ORDER of the two events is different in different inertial frames",
          r"There is no inertial frame in which the two events happen at the same spatial point"],
    ans=[0, 2, 3],
    sol=r"Spacelike separation means $|\Delta x|>c|\Delta t|$. Boosting with $v=c^{2}\Delta t/\Delta x$ "
        r"(which is less than $c$ precisely because the interval is spacelike) makes $\Delta t'=0$, so A holds; "
        r"boosting past that value flips the sign of $\Delta t'$, so C holds. Making the events coincide in "
        r"space would require $v=\Delta x/\Delta t>c$, which is impossible, so D holds. B is the trap: light "
        r"covers only $c|\Delta t|<|\Delta x|$, so NO signal connects the events and neither can influence the "
        r"other. That is exactly why the frame-dependence of their order in C creates no causal paradox - "
        r"relativity permits the order of two events to be reversed only when they cannot communicate.",
    tags=["spacelike", "simultaneity", "causality"])

# ---------------- 08  quantum / identical-particles  (MSQ, key [1,2,3]) ----------------
add(id="AN3-08", lane="quantum", sub="identical-particles", type="MSQ",
    stem=r"Two non-interacting IDENTICAL particles are placed in a one-dimensional infinite square well whose "
         r"single-particle levels are $E_n=n^{2}E_1$. Which statement(s) is/are CORRECT?",
    opts=[r"The Pauli principle forbids two spin-$\tfrac12$ particles from sharing the same spatial quantum "
          r"number $n$",
          r"For two spin-$0$ bosons the ground-state energy is $2E_1$",
          r"For two spin-$\tfrac12$ fermions in the spin SINGLET state the ground-state energy is $2E_1$",
          r"For two spin-$\tfrac12$ fermions in a spin TRIPLET state the lowest available energy is $5E_1$"],
    ans=[1, 2, 3],
    sol=r"The total state must be symmetric for bosons and antisymmetric for fermions. Bosons may both sit in "
        r"$n=1$, giving $2E_1$, so B holds. For fermions the singlet spin state is ANTIsymmetric, so the "
        r"spatial part must be symmetric and both particles can occupy $n=1$: again $2E_1$, so C holds. The "
        r"triplet spin state is symmetric, forcing an antisymmetric spatial part "
        r"$\propto\psi_1(x_1)\psi_2(x_2)-\psi_2(x_1)\psi_1(x_2)$, which requires two DIFFERENT levels; the "
        r"cheapest choice is $n=1,2$, giving $E_1+4E_1=5E_1$, so D holds. A is the trap - the familiar "
        r"shorthand is wrong as stated. Pauli forbids two fermions from sharing the same COMPLETE set of "
        r"quantum numbers, spin included; two fermions with opposite spins share $n=1$ quite happily, which is "
        r"the whole basis of electron pairing in atomic shells.",
    tags=["exchange symmetry", "Pauli principle", "singlet-triplet"])

# ---------------- 09  quantum / variational  (MCQ, key C) ----------------
add(id="AN3-09", lane="quantum", sub="variational", type="MCQ",
    stem=r"The trial function $\psi(x)=x(L-x)$, which vanishes at both walls, is used in the variational method "
         r"for a particle of mass $m$ in a one-dimensional infinite well of width $L$. The variational estimate "
         r"of the ground-state energy exceeds the exact value by approximately",
    opts=[r"$0\%$ - the trial function is an exact eigenstate", r"$13\%$", r"$1.3\%$", r"$5\%$"],
    ans=2,
    sol=r"$\langle H\rangle=\dfrac{\hbar^{2}}{2m}\dfrac{\int_0^{L}|\psi'|^{2}dx}{\int_0^{L}|\psi|^{2}dx}$ with "
        r"$\int_0^{L}(L-2x)^{2}dx=\dfrac{L^{3}}{3}$ and $\int_0^{L}x^{2}(L-x)^{2}dx=\dfrac{L^{5}}{30}$, giving "
        r"$\langle H\rangle=\dfrac{\hbar^{2}}{2m}\cdot\dfrac{10}{L^{2}}=\dfrac{5\hbar^{2}}{mL^{2}}$. The exact "
        r"value is $E_1=\dfrac{\pi^{2}\hbar^{2}}{2mL^{2}}=\dfrac{4.9348\,\hbar^{2}}{mL^{2}}$, so the estimate is "
        r"high by $\dfrac{5-4.9348}{4.9348}=1.3\%$. Note it is high, never low: the variational theorem "
        r"guarantees an UPPER bound. The parabola is not an eigenstate (its second derivative is constant, not "
        r"proportional to itself), so A is wrong - yet a crude one-line guess with no free parameter lands "
        r"within about one percent, which is why the method is so useful.",
    tags=["variational principle", "upper bound", "infinite well"])

# ---------------- 10  solid / effective-mass  (NAT) ----------------
add(id="AN3-10", lane="solid", sub="effective-mass", type="NAT",
    stem=r"A one-dimensional tight-binding band has dispersion $E(k)=E_0-2t\cos(ka)$ with hopping integral "
         r"$t=1.0\,\mathrm{eV}$ and lattice constant $a=0.30\,\mathrm{nm}$. The effective mass at the BOTTOM of "
         r"the band, expressed as a multiple of the free-electron mass $m_e$, is",
    opts=[], ans="0.40 to 0.45",
    sol=r"$\dfrac{d^{2}E}{dk^{2}}=2ta^{2}\cos(ka)$, which at the band minimum $k=0$ equals $2ta^{2}$. Hence "
        r"$m^{*}=\dfrac{\hbar^{2}}{2ta^{2}}"
        r"=\dfrac{(1.055\times10^{-34})^{2}}{2(1.602\times10^{-19})(3.0\times10^{-10})^{2}}"
        r"=3.86\times10^{-31}\,\mathrm{kg}$, i.e. $m^{*}/m_e=0.42$. Traps: dropping the factor $2$ doubles the "
        r"answer, and evaluating at the zone boundary $k=\pi/a$ gives $\cos=-1$ and a NEGATIVE effective mass - "
        r"correct physics for the band TOP, where the state responds to a force like a positive charge, but "
        r"not what was asked. Note the inverse relation: a wider band (larger $t$) means a lighter, more "
        r"mobile carrier.",
    tags=["tight binding", "effective mass", "band curvature"])

# ---------------- 11  em / poynting  (MCQ, key C) ----------------
add(id="AN3-11", lane="em", sub="poynting", type="MCQ",
    stem=r"A cylindrical ohmic resistor of radius $a$, length $L$ and resistance $R$ carries a steady current "
         r"$I$, with a potential difference $V=IR$ across its ends. Consider the Poynting vector "
         r"$\mathbf{S}=\dfrac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$ evaluated on the curved surface.",
    opts=[r"$\mathbf{S}$ is directed along the axis, parallel to the current",
          r"$\mathbf{S}$ vanishes, because the fields are static",
          r"$\mathbf{S}$ points radially INWARD, and its total inward flux over the curved surface equals $I^{2}R$",
          r"$\mathbf{S}$ points radially OUTWARD, and its total outward flux over the curved surface equals $I^{2}R$"],
    ans=2,
    sol=r"On the surface $\mathbf{E}=\dfrac{V}{L}\hat{z}$ (parallel to the current) and "
        r"$\mathbf{B}=\dfrac{\mu_0 I}{2\pi a}\hat{\phi}$. Since $\hat{z}\times\hat{\phi}=-\hat{r}$, "
        r"$\mathbf{S}=-\dfrac{VI}{2\pi aL}\hat{r}$ - radially INWARD. Multiplying by the curved area "
        r"$2\pi aL$ gives a total inward flux $VI=I^{2}R$, exactly the Joule dissipation. This is the "
        r"standard lesson of Poynting's theorem: the energy delivered to a resistor arrives through the "
        r"surrounding FIELD, entering sideways through the curved surface, not funnelled along the wire by the "
        r"current. Option B fails because static $\mathbf{E}$ and $\mathbf{B}$ still give a non-zero cross "
        r"product; option D has the sign backwards and would describe a source rather than a load.",
    tags=["Poynting vector", "Joule heating", "energy flow"])

# ---------------- 12  nuclear / conservation-laws  (MCQ, key B) ----------------
add(id="AN3-12", lane="nuclear", sub="conservation-laws", type="MCQ",
    stem=r"Which of the following processes is FORBIDDEN by a conservation law?",
    opts=[r"$\mu^{-}\to e^{-}+\bar{\nu}_e+\nu_\mu$",
          r"$n\to p+e^{-}+\nu_e$",
          r"$\pi^{0}\to\gamma+\gamma$",
          r"$p+p\to p+p+\pi^{0}$, above threshold"],
    ans=1,
    sol=r"Check the two lepton numbers separately. Muon decay: $L_\mu$ goes $1\to0+0+1$ and $L_e$ goes "
        r"$0\to1+(-1)+0=0$, both conserved, so A is the observed decay mode. In B the emitted neutral lepton "
        r"must be an ANTIneutrino: $n\to p+e^{-}+\bar{\nu}_e$ gives $L_e=0\to1-1=0$, whereas the reaction as "
        r"written has $L_e=0\to1+1=2$ and violates electron-lepton-number conservation by two units. That single "
        r"bar is the whole question, and it is a favourite examiner trap because the reaction is otherwise "
        r"energetically fine. C conserves charge, parity and angular momentum and is the dominant "
        r"$\pi^{0}$ decay; D conserves baryon number ($2\to2$) and charge, and is precisely the pion-production "
        r"channel of the previous threshold calculation.",
    tags=["lepton number", "beta decay", "forbidden reactions"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-3",
    "label": "APEX TEXT III \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N3",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 3. Response functions, ensemble fluctuations, relativistic thresholds, "
            "exchange symmetry and variational bounds. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-3\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf3.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
