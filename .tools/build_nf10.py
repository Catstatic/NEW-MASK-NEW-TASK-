#!/usr/bin/env python3
# APEX TEXT X  (pf-apex-nf-10, stage N10) - 12 non-figure GATE/CSIR-level questions.
# Lane plan by overall weakness: relativity x3 (was 11), thermo x3 (13), statmech x3 (13),
# atomic x1, solid x1, mathphys x1.
# Key steering: series MCQ ledger B:42 C:35 A:21 D:16 -> this bank uses D,A,D,A,C (no B).
# MSQ false options at A,B,A (ledger A:7 B:7 vs D:20).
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

# ---------------- 01  relativity / transverse-doppler  (NAT) ----------------
add(id="AN10-01", lane="relativity", sub="transverse-doppler", type="NAT",
    stem=r"A source emitting light of proper frequency $f_0$ moves at $v=0.600c$ across an observer's line of "
         r"sight, so that at the moment of reception the source is at $90\,{}^\circ$ to that line in the "
         r"OBSERVER's frame. The ratio $f_{\mathrm{obs}}/f_0$ is (two decimal places)",
    opts=[], ans="0.78 to 0.82",
    sol=r"In this geometry the radial velocity is instantaneously zero, so the entire effect is time dilation: "
        r"the moving source's clock runs slow by $\gamma$, giving "
        r"$f_{\mathrm{obs}}=\dfrac{f_0}{\gamma}$. With $\gamma=\dfrac{1}{\sqrt{1-0.36}}=\dfrac{1}{0.800}=1.25$, "
        r"the ratio is $\dfrac{1}{1.25}=0.80$ - a RED shift even though the source is neither approaching nor "
        r"receding. Classical wave theory predicts no transverse shift whatever, so this is a purely "
        r"relativistic signature and was the key test in the Ives-Stilwell experiment. Two traps: quoting "
        r"$\gamma=1.25$ itself, which inverts the shift into a blue one; and applying the longitudinal formula "
        r"$\sqrt{(1-\beta)/(1+\beta)}=0.50$, which belongs to a source receding straight away.",
    tags=["transverse Doppler", "time dilation", "Ives-Stilwell"])

# ---------------- 02  relativity / aberration  (MCQ, key D) ----------------
add(id="AN10-02", lane="relativity", sub="aberration", type="MCQ",
    stem=r"A source at rest radiates ISOTROPICALLY. The same source is now observed in a laboratory frame in "
         r"which it moves at a speed very close to $c$, with Lorentz factor $\gamma\gg1$. In the laboratory "
         r"the emitted radiation is",
    opts=[r"still isotropic, since the number of photons cannot depend on the observer",
          r"concentrated in the BACKWARD direction, opposite to the motion",
          r"unchanged in direction, but shifted uniformly in frequency",
          r"beamed into a narrow forward cone of half-angle of order $1/\gamma$"],
    ans=3,
    sol=r"Aberration transforms emission angles as "
        r"$\cos\theta_{\mathrm{lab}}=\dfrac{\cos\theta'+\beta}{1+\beta\cos\theta'}$. A photon emitted "
        r"sideways in the source frame, $\theta'=90\,{}^\circ$, appears in the laboratory at "
        r"$\cos\theta=\beta$, that is $\theta\approx1/\gamma$ for $\gamma\gg1$: HALF of all the radiation is "
        r"squeezed into a forward cone of that half-angle. This relativistic headlight effect is why "
        r"synchrotron sources are so intensely directional and why a relativistic jet pointed at us looks far "
        r"brighter than one pointed away. Option A confuses photon NUMBER, which is indeed invariant, with "
        r"their angular distribution, which is not; the same total is merely redistributed. Option C ignores "
        r"aberration altogether, and B has the beaming backwards.",
    tags=["relativistic aberration", "headlight effect", "beaming"])

# ---------------- 03  relativity / relativistic-dynamics  (MSQ, false at A) ----------------
add(id="AN10-03", lane="relativity", sub="relativistic-dynamics", type="MSQ",
    stem=r"A particle of rest mass $m$ moves at relativistic speed under an applied force. Which statement(s) "
         r"is/are CORRECT?",
    opts=[r"The acceleration is always parallel to the applied force",
          r"The momentum is $\mathbf{p}=\gamma m\mathbf{v}$, and Newton's law survives in the form "
          r"$\mathbf{F}=\dfrac{d\mathbf{p}}{dt}$",
          r"Under a constant force applied from rest the speed approaches $c$ asymptotically but never "
          r"reaches it, while the momentum grows without bound",
          r"The kinetic energy is $(\gamma-1)mc^{2}$, which reduces to $\tfrac12mv^{2}$ when $v\ll c$"],
    ans=[1, 2, 3],
    sol=r"B, C and D are the standard results: momentum and the force law keep their form provided $\gamma$ is "
        r"carried along, and expanding $(\gamma-1)mc^{2}$ to order $v^{2}/c^{2}$ recovers the Newtonian "
        r"kinetic energy. A is the trap. Differentiating $\mathbf{p}=\gamma m\mathbf{v}$ gives a term in "
        r"$\dot\gamma\mathbf{v}$ as well as one in $\dot{\mathbf{v}}$, so "
        r"$\mathbf{F}=\gamma m\mathbf{a}+\gamma^{3}m\dfrac{(\mathbf{v}\cdot\mathbf{a})}{c^{2}}\mathbf{v}$. "
        r"Force and acceleration are therefore parallel only in the two special cases $\mathbf{F}\parallel"
        r"\mathbf{v}$ and $\mathbf{F}\perp\mathbf{v}$; in general the particle accelerates in a direction "
        r"different from the push. The old device of a direction-dependent 'longitudinal' and 'transverse' "
        r"mass was invented precisely to paper over this, and is best avoided.",
    tags=["relativistic dynamics", "force and acceleration", "kinetic energy"])

# ---------------- 04  thermo / joule-thomson  (MCQ, key A) ----------------
add(id="AN10-04", lane="thermo", sub="joule-thomson", type="MCQ",
    stem=r"A real gas is forced steadily through a porous plug from high to low pressure, thermally insulated "
         r"from its surroundings. Which statement is CORRECT?",
    opts=[r"The process is ISENTHALPIC, and the gas cools only if its initial temperature lies below the "
          r"inversion temperature",
          r"The process is isentropic, and the gas always cools on expanding",
          r"An ideal gas would also cool, because it does work pushing back the downstream fluid",
          r"The gas always cools, whatever its initial temperature, which is the basis of gas liquefaction"],
    ans=0,
    sol=r"Steady flow through the plug conserves enthalpy: the work $P_1V_1$ done pushing gas in equals "
        r"$P_2V_2$ plus the change in internal energy, so $H_1=H_2$. This is emphatically NOT isentropic - "
        r"throttling is irreversible and the entropy rises - which disposes of B. The sign of the temperature "
        r"change is set by the Joule-Thomson coefficient "
        r"$\mu_{JT}=\left(\dfrac{\partial T}{\partial P}\right)_H"
        r"=\dfrac{V}{C_P}\left(T\alpha-1\right)$, which changes sign at the inversion temperature: below it "
        r"the gas cools, above it the gas WARMS. Hydrogen and helium have inversion temperatures below room "
        r"temperature and must be precooled before throttling will liquefy them, which is exactly why D is "
        r"false. For an ideal gas $H$ depends on $T$ alone, so $\mu_{JT}=0$ and there is no temperature change "
        r"at all - the effect measures departures from ideality, ruling out C.",
    tags=["Joule-Thomson", "isenthalpic", "inversion temperature"])

# ---------------- 05  thermo / free-expansion  (MSQ, false at B) ----------------
add(id="AN10-05", lane="thermo", sub="free-expansion", type="MSQ",
    stem=r"An ideal gas of $n$ moles, initially confined to volume $V$ by a partition, expands freely into an "
         r"evacuated chamber so that the final volume is $2V$. The container is rigid and thermally isolated. "
         r"Which statement(s) is/are CORRECT?",
    opts=[r"No work is done by the gas, because the external pressure it expands against is zero",
          r"The process is reversible, since no heat crosses the boundary",
          r"The internal energy and hence the temperature of the gas are unchanged",
          r"The entropy of the gas increases by $nR\ln2$"],
    ans=[0, 2, 3],
    sol=r"With $W=0$ (nothing to push against) and $Q=0$ (isolated), the first law gives $\Delta U=0$, and "
        r"for an ideal gas $U$ depends only on $T$, so the temperature is unchanged - A and C hold. Entropy "
        r"is a state function, so it may be computed along ANY convenient path between the same endpoints; "
        r"choosing a reversible isotherm gives $\Delta S=nR\ln(V_2/V_1)=nR\ln2>0$, and D holds. "
        r"B is the trap: $Q=0$ makes the process ADIABATIC, not reversible. The two are quite different, and "
        r"the positive entropy change proves it - a reversible adiabatic process is isentropic by definition. "
        r"Free expansion is the textbook irreversible process; the gas will never spontaneously crowd back "
        r"into half the vessel.",
    tags=["free expansion", "irreversibility", "entropy of mixing"])

# ---------------- 06  thermo / entropy-irreversible  (NAT) ----------------
add(id="AN10-06", lane="thermo", sub="entropy-irreversible", type="NAT",
    stem=r"A quantity of heat $Q=1200\,\mathrm{J}$ is conducted through a metal bar from a large reservoir at "
         r"$T_h=400\,\mathrm{K}$ to a large reservoir at $T_c=300\,\mathrm{K}$. Both reservoirs are big enough "
         r"that their temperatures do not change, and the bar returns to its initial state. The total entropy "
         r"generated, in $\mathrm{J\,K^{-1}}$, is",
    opts=[], ans="0.95 to 1.05",
    sol=r"The bar itself is unchanged, so all the entropy change belongs to the two reservoirs. The hot one "
        r"loses $\dfrac{Q}{T_h}=\dfrac{1200}{400}=3.00\,\mathrm{J\,K^{-1}}$ and the cold one gains "
        r"$\dfrac{Q}{T_c}=\dfrac{1200}{300}=4.00\,\mathrm{J\,K^{-1}}$, so "
        r"$\Delta S_{\mathrm{tot}}=4.00-3.00=1.00\,\mathrm{J\,K^{-1}}>0$, as the second law demands for a "
        r"spontaneous process. Note that the SAME $Q$ appears in both terms - energy is conserved - but it is "
        r"divided by different temperatures, and that asymmetry is the whole content of the calculation. "
        r"Two traps: using the temperature DIFFERENCE, $Q/(T_h-T_c)=12$, and forgetting the sign of the hot "
        r"reservoir's term to obtain $7.00$. The lost opportunity is measurable: a Carnot engine running "
        r"between these reservoirs could have extracted $Q(1-T_c/T_h)=300\,\mathrm{J}$ of work, and "
        r"$T_c\Delta S_{\mathrm{tot}}=300\,\mathrm{J}$ is exactly what conduction squandered.",
    tags=["entropy generation", "irreversible heat flow", "second law"])

# ---------------- 07  statmech / speed-averages  (NAT) ----------------
add(id="AN10-07", lane="statmech", sub="speed-averages", type="NAT",
    stem=r"For the Maxwell-Boltzmann speed distribution the most probable, mean and root-mean-square speeds "
         r"are $v_{mp}=\sqrt{2k_BT/m}$, $\bar{v}=\sqrt{8k_BT/\pi m}$ and $v_{rms}=\sqrt{3k_BT/m}$. "
         r"The ratio $v_{rms}/v_{mp}$ is (three decimal places)",
    opts=[], ans="1.215 to 1.235",
    sol=r"The temperature and mass cancel, leaving a pure number: "
        r"$\dfrac{v_{rms}}{v_{mp}}=\sqrt{\dfrac{3}{2}}=1.225$. "
        r"The full ordering is $v_{mp}<\bar{v}<v_{rms}$, in the ratios $1:1.128:1.225$, and it can be read off "
        r"without algebra - the distribution has a long high-speed tail, and successively higher moments weight "
        r"that tail more heavily. The trap is answering $1.128$, which is $\bar{v}/v_{mp}=\sqrt{4/\pi}$, or "
        r"$3/2=1.5$ by forgetting the square root. Note that it is $v_{rms}$, not $\bar{v}$, that enters the "
        r"kinetic-theory pressure and the equipartition result $\tfrac12m\overline{v^{2}}=\tfrac32k_BT$, "
        r"because pressure involves the mean of the SQUARED speed.",
    tags=["Maxwell distribution", "speed moments", "kinetic theory"])

# ---------------- 08  statmech / schottky-anomaly  (MCQ, key D) ----------------
add(id="AN10-08", lane="statmech", sub="schottky-anomaly", type="MCQ",
    stem=r"A system consists of $N$ independent, distinguishable particles, each having exactly TWO "
         r"non-degenerate energy levels separated by $\Delta$. As the temperature is raised from near zero to "
         r"far above $\Delta/k_B$, the heat capacity",
    opts=[r"increases monotonically towards the classical value $\tfrac32Nk_B$",
          r"stays constant at $Nk_B$, by equipartition",
          r"diverges at $k_BT=\Delta$, signalling a phase transition",
          r"rises from zero, passes through a maximum near $k_BT\approx0.42\Delta$, and then falls back "
          r"towards zero as $1/T^{2}$"],
    ans=3,
    sol=r"Both limits are forced to vanish, and for different reasons. At very low temperature the gap cannot "
        r"be bridged - excitations are frozen out by the factor $e^{-\Delta/k_BT}$ - so no energy can be "
        r"absorbed. At very high temperature the two levels are EQUALLY populated and the system is saturated: "
        r"further heating cannot raise the mean energy above $\Delta/2$ per particle, so again $C\to0$, falling "
        r"as $1/T^{2}$. In between there must be a maximum, the Schottky anomaly, sitting near "
        r"$k_BT\approx0.42\Delta$. Option A imports a result for translational degrees of freedom, which a "
        r"two-level system does not possess; B misapplies equipartition, which requires a quadratic, "
        r"continuously variable coordinate and fails outright for a bounded discrete spectrum. C confuses a "
        r"smooth finite hump with a genuine singularity - independent particles cannot produce a phase "
        r"transition. The bump is routinely seen in paramagnetic salts and in nuclear spin systems.",
    tags=["two-level system", "Schottky anomaly", "saturation"])

# ---------------- 09  statmech / photon-gas  (MSQ, false at A) ----------------
add(id="AN10-09", lane="statmech", sub="photon-gas", type="MSQ",
    stem=r"Black-body radiation in a cavity at temperature $T$ is treated as an ideal photon gas. Which "
         r"statement(s) is/are CORRECT?",
    opts=[r"The photon number is conserved, so the gas has a non-zero chemical potential fixed by that "
          r"constraint",
          r"The energy density obeys $u\propto T^{4}$",
          r"The equilibrium photon number density varies as $T^{3}$",
          r"The radiation pressure is $P=\dfrac{u}{3}$, one third of the energy density"],
    ans=[1, 2, 3],
    sol=r"B is the Stefan-Boltzmann law in its energy-density form, C follows from integrating the Planck "
        r"distribution over modes, and D is the standard result for an ultra-relativistic gas - note it is "
        r"$u/3$, whereas a non-relativistic ideal gas gives $2u/3$. "
        r"A is the trap, and it inverts the defining feature of the photon gas. Photons are freely created "
        r"and destroyed by the cavity walls, so their number is NOT conserved; it is instead a thermodynamic "
        r"variable that settles to whatever value minimises the free energy. Minimising with respect to $N$ "
        r"gives precisely $\mu=0$. That vanishing chemical potential is why the Bose-Einstein occupation "
        r"reduces to the Planck form $1/(e^{h\nu/k_BT}-1)$ with no fugacity factor, and why a photon gas can "
        r"never undergo Bose-Einstein condensation - it simply thins out as it cools.",
    tags=["photon gas", "zero chemical potential", "radiation pressure"])

# ---------------- 10  atomic / paschen-back  (MCQ, key A) ----------------
add(id="AN10-10", lane="atomic", sub="paschen-back", type="MCQ",
    stem=r"An atomic multiplet is observed in a magnetic field so strong that the interaction with the field "
         r"greatly exceeds the spin-orbit coupling. In this Paschen-Back regime,",
    opts=[r"$\mathbf{L}$ and $\mathbf{S}$ decouple and precess independently about $\mathbf{B}$, so the shift "
          r"is $\left(m_L+2m_S\right)\mu_BB$ and the complicated anomalous pattern collapses towards a simple "
          r"triplet",
          r"$J$ remains a good quantum number and the splitting is still governed by the Lande $g$-factor",
          r"the splitting becomes independent of the field strength once the spin-orbit coupling is exceeded",
          r"all magnetic sublevels merge back into a single unsplit line"],
    ans=0,
    sol=r"At weak field the spin-orbit interaction dominates, $\mathbf{L}$ and $\mathbf{S}$ stay locked into "
        r"$\mathbf{J}$, and the anomalous Zeeman splittings are set by $g_J$ - the situation described in "
        r"option B, which is the WEAK-field answer and therefore wrong here. Once the Zeeman energy is the "
        r"larger term the coupling is broken: $\mathbf{L}$ and $\mathbf{S}$ each precess about $\mathbf{B}$ "
        r"on their own, $m_L$ and $m_S$ become the good quantum numbers, and the energy shift is "
        r"$\left(m_L+2m_S\right)\mu_BB$, the factor $2$ being the electron spin $g$-factor. Because "
        r"$m_L+2m_S$ takes closely spaced integer values, the many anomalous components crowd together into "
        r"something resembling the normal Zeeman triplet - a simplification at high field rather than a "
        r"complication. The shift stays strictly proportional to $B$, ruling out C, and the levels remain "
        r"split, ruling out D.",
    tags=["Paschen-Back effect", "strong field", "decoupling"])

# ---------------- 11  solid / london-penetration  (NAT) ----------------
add(id="AN10-11", lane="solid", sub="london-penetration", type="NAT",
    stem=r"In the London theory of superconductivity the magnetic penetration depth is "
         r"$\lambda_L=\sqrt{\dfrac{m}{\mu_0ne^{2}}}$. For a superconducting-electron density "
         r"$n=5.0\times10^{28}\,\mathrm{m^{-3}}$, with $m=9.109\times10^{-31}\,\mathrm{kg}$, "
         r"$e=1.602\times10^{-19}\,\mathrm{C}$ and $\mu_0=4\pi\times10^{-7}\,\mathrm{H\,m^{-1}}$, the value of "
         r"$\lambda_L$ in nanometres (one decimal place) is",
    opts=[], ans="23.0 to 24.8",
    sol=r"Evaluate the denominator first: "
        r"$\mu_0ne^{2}=(1.2566\times10^{-6})(5.0\times10^{28})(1.602\times10^{-19})^{2}"
        r"=1.613\times10^{-15}$. Then "
        r"$\lambda_L=\sqrt{\dfrac{9.109\times10^{-31}}{1.613\times10^{-15}}}"
        r"=\sqrt{5.648\times10^{-16}}=2.38\times10^{-8}\,\mathrm{m}=23.8\,\mathrm{nm}$ - tens of nanometres, "
        r"the right order for a classic elemental superconductor. This is the depth over which an applied "
        r"field decays exponentially inside the sample, $B(x)=B_0e^{-x/\lambda_L}$, so the Meissner state is "
        r"not quite perfect diamagnetism: a thin surface sheath carries the screening supercurrent. Note "
        r"$\lambda_L\propto n^{-1/2}$, so as $T\to T_c$ the superfluid density collapses and the penetration "
        r"depth diverges - the field floods back in. The common slip is forgetting the square root, which "
        r"gives a meaningless $5.6\times10^{-16}$.",
    tags=["London penetration depth", "Meissner effect", "superfluid density"])

# ---------------- 12  mathphys / stirling-approximation  (MCQ, key C) ----------------
add(id="AN10-12", lane="mathphys", sub="stirling-approximation", type="MCQ",
    stem=r"Statistical mechanics routinely replaces $\ln N!$ by the Stirling form $N\ln N-N$. For "
         r"$N=100$, given that $\ln(100!)=363.739$, the fractional error committed by this approximation is "
         r"closest to",
    opts=[r"$0.09\%$", r"$3\%$", r"$0.9\%$", r"$9\%$"],
    ans=2,
    sol=r"The approximation gives $100\ln100-100=460.517-100=360.517$, so the error is "
        r"$363.739-360.517=3.222$ and the fractional error is "
        r"$\dfrac{3.222}{363.739}=0.886\%\approx0.9\%$. "
        r"The discarded piece is essentially $\tfrac12\ln(2\pi N)$, from the sharper form "
        r"$\ln N!\approx N\ln N-N+\tfrac12\ln(2\pi N)$: here that equals $3.221$, accounting for almost the "
        r"whole discrepancy. The important point for thermodynamics is that the error is not merely small but "
        r"grows only LOGARITHMICALLY while $\ln N!$ itself grows as $N\ln N$, so the fractional error "
        r"vanishes as $N\to\infty$. At $N=10^{23}$ it is around $10^{-22}$, which is why the crude form is "
        r"used without apology in the thermodynamic limit - even though at $N=100$ it is already good to "
        r"about one percent.",
    tags=["Stirling approximation", "thermodynamic limit", "logarithmic error"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-10",
    "label": "APEX TEXT X \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N10",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 10, weighted to the lightest lanes: relativity, thermodynamics and "
            "statistical mechanics x3 each. Transverse Doppler and beaming, relativistic force, "
            "Joule-Thomson inversion, free expansion, entropy generation, speed moments, the Schottky "
            "anomaly, the photon gas, Paschen-Back, London depth and Stirling. "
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
      "window.FORGE_BANKS[\"pf-apex-nf-10\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf10.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
