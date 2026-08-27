#!/usr/bin/env python3
# TOPICFORGE APEX TIER  ->  thermo + nuclear lanes
# Emits diff:"forge" mocks (displayed APEX, scored +5 / -1.25) in TopicForge's
# own schema {id, sub, concept, diff, q, o, a, sol, vfy}.
# Same harness as the quantum / emtheory / classical builders.
import json
import re

LANES = {}

# Key-spread repairs, if the pre-planned-key guard finds any.
# perm[k] = OLD letter that moves into NEW slot k.  Options, the answer index
# and every "Option X" reference in the solution prose are remapped together.
PERMS = {
    ("TH", 2): "DBCA",   # key A -> D
    ("TH", 3): "ACBD",   # key B -> C
    ("TH", 6): "CBAD",   # key C -> A
    ("TH", 7): "ACBD",   # key C -> B
    ("TH", 8): "ABDC",   # key C -> D
    ("TH", 9): "BACD",   # key B -> A
    ("TH", 10): "BACD",  # key A -> B
    ("TH", 11): "CBAD",  # key C -> A
    ("TH", 12): "ABDC",  # key D -> C
    ("NU", 1): "ACBD",   # key B -> C
    ("NU", 2): "BACD",   # key A -> B
    ("NU", 4): "CBAD",   # key C -> A
    ("NU", 6): "DBCA",   # key A -> D
    ("NU", 7): "CBAD",   # key A -> C
    ("NU", 9): "ACBD",   # key B -> C
    ("NU", 10): "CBAD",  # key C -> A
}


def permute(code, num, o, a, sol):
    perm = PERMS.get((code, num))
    if not perm:
        return o, a, sol
    assert sorted(perm) == list("ABCD"), (code, num, perm)
    o2 = [o["ABCD".index(c)] for c in perm]
    a2 = perm.index("ABCD"[a])
    sol2 = re.sub(r"([Oo]ption )([A-D])",
                  lambda m: m.group(1) + "ABCD"[perm.index(m.group(2))], sol)
    assert o2[a2] == o[a], (code, num, "answer text moved")
    assert sorted(o2) == sorted(o), (code, num, "options lost")
    return o2, a2, sol2


def build(lane, code, title, items, keyplan):
    P = []
    for (sub, concept, q, o, a, sol, vfy) in items:
        o, a, sol = permute(code, len(P) + 1, o, a, sol)
        P.append({
            "id": "TF-%s-A1-Q%02d" % (code, len(P) + 1),
            "sub": sub, "concept": concept, "diff": "forge",
            "q": q, "o": o, "a": a, "sol": sol, "vfy": vfy,
        })
    assert len(P) == 12, (lane, len(P))
    letters = "".join("ABCD"[p["a"]] for p in P)
    assert letters == keyplan, (lane, letters, keyplan)
    counts = {c: letters.count(c) for c in "ABCD"}
    assert set(counts.values()) == {3}, (lane, counts)
    assert all(letters[i] != letters[i + 1] for i in range(11)), lane + " adjacent repeat"
    assert not all(letters[i] == letters[i % 4] for i in range(4, 12)), lane + " period-4"
    for c in "ABCD":
        pos = [i for i, ch in enumerate(letters) if ch == c]
        assert len(set(i % 4 for i in pos)) > 1, (lane, c, "single residue class")
        assert pos[1] - pos[0] != pos[2] - pos[1], (lane, c, "evenly spaced")
    for p in P:
        assert len(p["o"]) == 4 and len(set(p["o"])) == 4, p["id"]
        assert 0 <= p["a"] <= 3
        assert len(p["sol"]) >= 400, (p["id"], len(p["sol"]))
        assert p["vfy"], p["id"]
        blob = p["q"] + p["sol"] + "".join(p["o"])
        assert blob.count("$") % 2 == 0, p["id"]
        assert not re.search(r"[\t\b\f\v\r]", blob), p["id"]
        me = "ABCD"[p["a"]]
        for m in re.findall(r"[Oo]ption ([A-D])", p["sol"]):
            assert m != me, (p["id"], "sol names correct letter", me)
    mock = {
        "id": "TF-%s-A1" % code, "lane": lane, "title": title,
        "focus": sorted({p["sub"] for p in P}), "minutes": 40,
        "maxScore": len(P) * 5.0, "tier": "forge", "problems": P,
    }
    LANES[lane] = (code, mock, letters, counts)
    return mock


# ============================== THERMODYNAMICS & STAT MECH ==============================
TH = [
 ("fluctuations", "energy-fluctuation-heat-capacity",
  r"For a monatomic ideal gas of $N$ particles in the canonical ensemble, the relative root-mean-square "
  r"fluctuation of the total energy, $\dfrac{\sqrt{\langle\Delta E^{2}\rangle}}{\langle E\rangle}$, is",
  [r"$\sqrt{\dfrac{3}{2N}}$", r"$\dfrac{1}{N}$", r"$\sqrt{\dfrac{2}{3N}}$", r"$\dfrac{1}{\sqrt{N}}$"],
  2,
  r"The canonical ensemble gives $\langle\Delta E^{2}\rangle=k_BT^{2}C_V$, an exact and very general "
  r"fluctuation-response relation. For a monatomic ideal gas $\langle E\rangle=\tfrac32Nk_BT$ and "
  r"$C_V=\tfrac32Nk_B$, so $\langle\Delta E^{2}\rangle=\tfrac32N\left(k_BT\right)^{2}$ and the ratio is "
  r"$\dfrac{\sqrt{\tfrac32N}\,k_BT}{\tfrac32Nk_BT}=\sqrt{\dfrac{2}{3N}}$. Option A inverts the fraction "
  r"inside the root, which is the single most common slip here and is worth guarding against by "
  r"checking the $N$ dependence rather than the prefactor. The physical content matters more than the "
  r"number: the fluctuation falls as $N^{-1/2}$, so for a mole the relative spread is around "
  r"$10^{-12}$, utterly unmeasurable. That is precisely why the canonical and microcanonical ensembles "
  r"give identical predictions in the thermodynamic limit - the canonical energy is not fixed, but it "
  r"is so sharply peaked that fixing it changes nothing. Option D is the correct scaling with the wrong "
  r"coefficient, and it is the answer of someone who remembers the $N^{-1/2}$ law but not its origin. "
  r"Ensemble equivalence fails only where $C_V$ diverges, which is exactly what happens at a critical "
  r"point.",
  r"<dE^2> = kT^2 Cv; Cv=1.5Nk; <E>=1.5NkT -> ratio = sqrt(2/(3N)). Verified symbolically in sympy."),

 ("quantum-stats", "fermi-energy-dimensionality",
  r"A degenerate ideal Fermi gas is confined to TWO dimensions. At $T=0$ the average energy per "
  r"particle in terms of the Fermi energy is",
  [r"$\dfrac{1}{2}E_F$", r"$\dfrac{3}{5}E_F$", r"$\dfrac{2}{3}E_F$", r"$\dfrac{1}{3}E_F$"],
  0,
  r"The density of states in $d$ dimensions for a non-relativistic dispersion goes as "
  r"$g(E)\propto E^{d/2-1}$. In two dimensions this is a CONSTANT, independent of energy, which is the "
  r"defining peculiarity of the 2D electron gas. The average energy is then "
  r"$\langle E\rangle=\dfrac{\int_0^{E_F}E\,g\,dE}{\int_0^{E_F}g\,dE}=\dfrac{E_F}{2}$, the plain "
  r"arithmetic midpoint, because every energy interval is equally weighted. Option B is the famous "
  r"THREE-dimensional result $\tfrac35E_F$, and it is the trap: it is quoted so often that candidates "
  r"reproduce it reflexively without noticing the dimensionality stated in the stem. Working the "
  r"general case once is the cure, since $\langle E\rangle/E_F=\dfrac{d/2}{d/2+1}$ gives $\tfrac13$ in "
  r"1D, $\tfrac12$ in 2D and $\tfrac35$ in 3D. The constant 2D density of states is not a curiosity: it "
  r"is why the chemical potential of a 2D gas has a simple closed form at all temperatures, and it "
  r"underlies the physics of inversion layers, quantum wells and the integer quantum Hall effect.",
  r"g(E) ~ E^(d/2-1); <E>/E_F = (d/2)/(d/2+1). d=1 -> 1/3, d=2 -> 1/2, d=3 -> 3/5. sympy integrated."),

 ("laws-maxwell", "schottky-anomaly-peak",
  r"A system of $N$ non-interacting two-level units with splitting $\epsilon$ shows a Schottky peak in "
  r"its heat capacity. The temperature at which $C$ is maximum satisfies $k_BT_{\max}\approx$",
  [r"$\epsilon$", r"$0.417\,\epsilon$", r"$2.40\,\epsilon$", r"$0.5\,\epsilon$"],
  1,
  r"For a two-level system $C=Nk_B x^{2}\dfrac{e^{x}}{\left(1+e^{x}\right)^{2}}$ with "
  r"$x=\epsilon/k_BT$. Maximising numerically gives $x_{\max}=2.3994$, hence "
  r"$k_BT_{\max}=\epsilon/2.3994=0.4168\,\epsilon$, and the peak height is $C_{\max}=0.4393\,Nk_B$. "
  r"Option C is the trap and a well-designed one: $2.40$ is the root $x_{\max}$ itself, so anyone who "
  r"solves the maximisation correctly but forgets that $x$ is the INVERSE reduced temperature will "
  r"select it. Reading off which variable was extremised is as much a part of the answer as the "
  r"extremisation. The Schottky anomaly is the standard signature of a discrete level structure: the "
  r"heat capacity vanishes exponentially as $e^{-\epsilon/k_BT}$ at low temperature because the gap "
  r"cannot be bridged, and falls off as $1/T^{2}$ at high temperature because both levels are equally "
  r"populated and no further energy can be absorbed. A bounded spectrum can only store a bounded "
  r"energy, which is also the origin of negative temperatures in nuclear spin systems.",
  r"C/Nk = x^2 e^x/(1+e^x)^2, x=eps/kT. Numerical max at x=2.39936 -> kT_max=0.41678 eps, C_max=0.43929 Nk."),

 ("bec", "bec-condensate-fraction",
  r"An ideal Bose gas in three dimensions is cooled to $T=T_c/2$, where $T_c$ is the condensation "
  r"temperature. The fraction of particles in the condensate is closest to",
  [r"$0.354$", r"$0.875$", r"$0.500$", r"$0.646$"],
  3,
  r"Below $T_c$ the excited-state population follows $N_{\mathrm{exc}}/N=\left(T/T_c\right)^{3/2}$, so "
  r"the condensate fraction is $N_0/N=1-\left(T/T_c\right)^{3/2}$. At $T=T_c/2$ this gives "
  r"$1-2^{-3/2}=1-0.3536=0.6464$. The exponent $3/2$ comes from counting excited states with the free "
  r"particle density of states in 3D, and it is the whole content of the question. Option B uses an "
  r"exponent of $3$ instead of $3/2$, which is the law for the ENERGY-like moments and for a harmonically "
  r"trapped gas, not for the uniform-gas population; the distinction between a box and a trap changes "
  r"the exponent and is a favourite examiner's hinge. Option A is $2^{-3/2}$ itself, the EXCITED "
  r"fraction, and is the answer of someone who computes correctly but reports the complement. Reading "
  r"which fraction is asked for is the last step of the calculation, not a formality. The abrupt "
  r"macroscopic occupation of a single quantum state below $T_c$ is a purely statistical effect "
  r"requiring no interaction whatsoever, which is what made Einstein's 1925 prediction so startling.",
  r"N0/N = 1-(T/Tc)^1.5 = 1-2^-1.5 = 0.646447 at T=Tc/2. Excited fraction 0.353553; exponent-3 trap 0.875."),

 ("blackbody", "photon-gas-adiabat",
  r"A photon gas expands reversibly and adiabatically. The relation between pressure and volume along "
  r"this process is",
  [r"$PV^{5/3}=\mathrm{const}$", r"$PV^{4/3}=\mathrm{const}$", r"$PV=\mathrm{const}$",
   r"$PV^{7/5}=\mathrm{const}$"],
  1,
  r"For blackbody radiation $u=aT^{4}$, $P=u/3$ and $S=\tfrac43aT^{3}V$. A reversible adiabat holds $S$ "
  r"fixed, so $T^{3}V=\mathrm{const}$, giving $T\propto V^{-1/3}$. Substituting into "
  r"$P=\tfrac13aT^{4}$ yields $P\propto V^{-4/3}$, that is $PV^{4/3}=\mathrm{const}$. Sympy confirms "
  r"the logarithmic derivative $d\ln P/d\ln V=-4/3$ exactly. Option A is the trap: $5/3$ is the "
  r"adiabatic index of a monatomic IDEAL GAS, and the two systems are easy to conflate because both "
  r"are 'simple' gases. They are not the same - a photon gas has $P=u/3$ rather than $P=2u/3$, because "
  r"photons are ultrarelativistic, and that single factor is what changes the exponent. Option D is "
  r"the diatomic value $7/5$, included for the same reason. Note that although the exponent coincides "
  r"numerically with the $\gamma$ of an ultrarelativistic ideal gas, a photon gas has no fixed particle "
  r"number, so the agreement is a consequence of the equation of state rather than of any counting of "
  r"degrees of freedom.",
  r"S ~ V T^3 const -> T ~ V^(-1/3); P = aT^4/3 -> P ~ V^(-4/3). sympy dlnP/dlnV = -4/3 exactly."),

 ("laws-maxwell", "vdw-internal-pressure",
  r"For a van der Waals gas obeying $\left(P+\dfrac{a}{V^{2}}\right)\left(V-b\right)=RT$ per mole, the "
  r"internal pressure $\left(\partial U/\partial V\right)_T$ equals",
  [r"$\dfrac{RT}{V-b}$", r"$-\dfrac{a}{V^{2}}$", r"$\dfrac{a}{V^{2}}$", r"$0$"],
  2,
  r"The thermodynamic equation of state, obtained from a Maxwell relation, is "
  r"$\left(\dfrac{\partial U}{\partial V}\right)_T=T\left(\dfrac{\partial P}{\partial T}\right)_V-P$. "
  r"For the van der Waals gas $P=\dfrac{RT}{V-b}-\dfrac{a}{V^{2}}$, so "
  r"$\left(\partial P/\partial T\right)_V=\dfrac{R}{V-b}$ and the expression collapses to "
  r"$\dfrac{RT}{V-b}-\dfrac{RT}{V-b}+\dfrac{a}{V^{2}}=\dfrac{a}{V^{2}}$, which sympy confirms. Note "
  r"that the $b$ term cancels entirely: excluded volume does not contribute to the internal pressure, "
  r"only the attractive $a$ term does. Option B has the right magnitude with the wrong sign, and the "
  r"sign is the physics: $\left(\partial U/\partial V\right)_T>0$ means the internal energy RISES on "
  r"isothermal expansion, because work must be done against the mutual attraction of the molecules. "
  r"That is exactly why a real gas cools on free expansion while an ideal gas, option D, does not. "
  r"This same $a/V^{2}$ is what makes the Joule coefficient non-zero and is the origin of the "
  r"Joule-Thomson effect used in gas liquefaction.",
  r"(dU/dV)_T = T(dP/dT)_V - P = a/V^2 for vdW; sympy simplify gives a/V**2. b cancels; ideal gas gives 0."),

 ("phase-transitions", "joule-thomson-inversion-vdw",
  r"Within the low-density van der Waals model, the Joule-Thomson inversion temperature is "
  r"$T_{\mathrm{inv}}=2a/Rb$. For nitrogen ($a=0.1408\,\mathrm{Pa\,m^{6}mol^{-2}}$, "
  r"$b=3.913\times10^{-5}\,\mathrm{m^{3}mol^{-1}}$) this model predicts $T_{\mathrm{inv}}$ closest to",
  [r"$621\,\mathrm{K}$", r"$433\,\mathrm{K}$", r"$866\,\mathrm{K}$", r"$126\,\mathrm{K}$"],
  2,
  r"Substituting directly, $T_{\mathrm{inv}}=\dfrac{2\times0.1408}{8.314\times3.913\times10^{-5}}"
  r"=866\,\mathrm{K}$. Above this temperature throttling WARMS the gas and below it the gas cools, "
  r"which is why nitrogen can be liquefied by simple Joule-Thomson expansion at room temperature while "
  r"hydrogen and helium, whose inversion temperatures are $205\,\mathrm{K}$ and $45\,\mathrm{K}$, must "
  r"be pre-cooled first. Two honest caveats belong with this number. First, the measured inversion "
  r"temperature of nitrogen is about $621\,\mathrm{K}$, option A, so the simple van der Waals estimate "
  r"overshoots by roughly forty percent - the model captures the mechanism but not the magnitude, and "
  r"the stem therefore asks what THIS MODEL predicts. Second, $T_{\mathrm{inv}}=2a/Rb$ is the "
  r"low-density limit of a full inversion CURVE; the maximum inversion temperature is exactly twice "
  r"the Boyle temperature $a/Rb$, a relation worth carrying. Option D is the critical temperature of "
  r"nitrogen, a different quantity entirely.",
  r"2a/(Rb) = 2*0.1408/(8.3145*3.913e-5) = 865.5 K. Experimental N2 inversion ~621 K (model overestimates ~39%). "
  r"Boyle T = a/Rb = 433 K; N2 critical T = 126 K."),

 ("kinetic-theory", "mean-free-path-stp",
  r"Air at $0\,{}^\circ\mathrm{C}$ and $1\,\mathrm{atm}$ has an effective molecular diameter "
  r"$d=3.5\times10^{-10}\,\mathrm{m}$. Its mean free path is closest to",
  [r"$0.68\,\mathrm{nm}$", r"$97\,\mathrm{nm}$", r"$68\,\mathrm{nm}$", r"$6.8\,\mu\mathrm{m}$"],
  2,
  r"The number density is $n=P/k_BT=\dfrac{101325}{1.381\times10^{-23}\times273.15}"
  r"=2.69\times10^{25}\,\mathrm{m^{-3}}$, the Loschmidt number. The mean free path including the "
  r"relative-velocity correction is $\lambda=\dfrac{1}{\sqrt2\pi d^{2}n}$, which evaluates to "
  r"$68.4\,\mathrm{nm}$. Option B, $97\,\mathrm{nm}$, is the trap: it is exactly what one obtains by "
  r"omitting the $\sqrt2$, that is, by treating the target molecules as stationary rather than moving "
  r"with the same Maxwell distribution as the projectile. The factor arises because the mean RELATIVE "
  r"speed is $\sqrt2$ times the mean speed, and forgetting it is the classic kinetic-theory error. The "
  r"result is worth memorising as a benchmark: the mean free path in air at room conditions is a few "
  r"tens of nanometres, roughly two hundred molecular diameters, which is why air behaves as a "
  r"continuum in everyday flows. It also sets the Knudsen number, and it explains why a rough vacuum "
  r"of $10^{-3}\,\mathrm{mbar}$ already pushes $\lambda$ to centimetres, making molecular-flow pumping "
  r"a different engineering problem.",
  r"n = P/kT = 2.6868e25 /m^3; lambda = 1/(sqrt(2) pi d^2 n) = 68.4 nm. Without sqrt(2): 96.7 nm."),

 ("ising-critical", "ising-2d-exact-tc",
  r"For the two-dimensional Ising model on a square lattice with nearest-neighbour coupling $J$, "
  r"Onsager's exact solution gives the critical temperature $k_BT_c/J$ equal to",
  [r"$4$", r"$2.269$", r"$1$", r"$2.885$"],
  1,
  r"Onsager's 1944 solution gives $\sinh\left(2J/k_BT_c\right)=1$, hence "
  r"$k_BT_c/J=\dfrac{2}{\ln\left(1+\sqrt2\right)}=2.269185$. Option A is the trap and it is the "
  r"MEAN-FIELD prediction $k_BT_c=zJ$ with coordination number $z=4$. The comparison is the whole "
  r"point of the question: mean-field theory overestimates $T_c$ by about seventy-six percent in two "
  r"dimensions because it ignores the fluctuations that fight ordering, and the lower the "
  r"dimensionality the worse it does. In one dimension it is catastrophically wrong, predicting "
  r"$T_c=2J/k_B$ when the exact answer is that no finite-temperature transition exists at all; in "
  r"three dimensions it is off by only about twenty percent; above four dimensions, the upper critical "
  r"dimension, it becomes exact. Option D is the Bethe-Peierls estimate $2/\ln2=2.885$, which "
  r"corrects mean-field theory by treating one shell of neighbours exactly and lands much closer, "
  r"though still high. Alongside $T_c$, the exact 2D solution delivers critical exponents "
  r"$\beta=1/8$, $\gamma=7/4$ and a logarithmically divergent specific heat $\alpha=0$, all of which "
  r"differ sharply from the mean-field values $1/2$, $1$ and $0$ with a jump discontinuity.",
  r"sinh(2J/kTc)=1 -> kTc/J = 2/ln(1+sqrt2) = 2.269185. Mean-field zJ with z=4 gives 4. "
  r"2D exponents beta=1/8, gamma=7/4."),

 ("engines-cycles", "otto-cycle-efficiency",
  r"An ideal Otto cycle operates with a compression ratio of $8$ using a diatomic working substance "
  r"($\gamma=1.4$). Its thermal efficiency is closest to",
  [r"$56.5\%$", r"$75.0\%$", r"$87.5\%$", r"$43.5\%$"],
  0,
  r"The Otto efficiency depends only on the compression ratio and the adiabatic index, "
  r"$\eta=1-r^{1-\gamma}=1-8^{-0.4}=1-0.4353=0.5647$, so about $56.5\%$. Option C, $87.5\%$, is the "
  r"trap: it is $1-1/r$, which is what a candidate writes who remembers that efficiency rises with "
  r"compression ratio but drops the exponent $\gamma-1$ entirely. Option B is the same formula "
  r"evaluated with the MONATOMIC index $\gamma=5/3$, and it is a reasonable-looking answer that fails "
  r"only because the stem specifies a diatomic gas - a reminder that $\gamma$ must be read from the "
  r"problem rather than assumed. The physical lesson behind the algebra is that the Otto efficiency is "
  r"independent of the heat added and of the load, depending only on geometry and on the gas, which is "
  r"why engine designers chase compression ratio. Option D is the complement $r^{1-\gamma}=0.435$, "
  r"the fraction of the heat REJECTED rather than converted. The limit is set by pre-ignition of the fuel-air "
  r"mixture, which is exactly what octane rating measures, and it is why Diesel engines, compressing "
  r"air alone, can run at ratios above $20$.",
  r"eta = 1 - r^(1-gamma) = 1 - 8^-0.4 = 0.564724. Traps: 1-1/r = 0.875; gamma=5/3 gives 0.750."),

 ("blackbody", "wien-displacement-frequency-trap",
  r"The Sun's photosphere radiates approximately as a blackbody at $5800\,\mathrm{K}$. Using Wien's "
  r"displacement law in the WAVELENGTH form, the spectral peak lies closest to",
  [r"$880\,\mathrm{nm}$", r"$1000\,\mathrm{nm}$", r"$500\,\mathrm{nm}$", r"$5000\,\mathrm{nm}$"],
  2,
  r"Wien's displacement law in wavelength form is "
  r"$\lambda_{\max}T=2.898\times10^{-3}\,\mathrm{m\,K}$, giving "
  r"$\lambda_{\max}=2.898\times10^{-3}/5800=5.00\times10^{-7}\,\mathrm{m}=500\,\mathrm{nm}$, in the "
  r"green, near the peak of human photopic sensitivity. Option A is the trap and it is a subtle, "
  r"genuinely instructive one: the FREQUENCY form of the law peaks at a different place. The "
  r"transcendental equation is $xe^{x}/\left(e^{x}-1\right)=5$ for the wavelength form, root "
  r"$x=4.9651$, but $=3$ for the frequency form, root $x=2.8214$, and converting that frequency peak "
  r"to a wavelength gives $880\,\mathrm{nm}$, well into the infrared. Both are correct answers to "
  r"different questions. The discrepancy is not a paradox but a consequence of the Jacobian "
  r"$d\nu=-\left(c/\lambda^{2}\right)d\lambda$: a spectral DENSITY depends on the variable it is "
  r"measured against, so 'where the spectrum peaks' is meaningless until one says peaks per unit what. "
  r"Option D is a decade slip in the displacement constant, using $2.898\times10^{-2}$ in place of "
  r"$2.898\times10^{-3}\,\mathrm{m\,K}$.",
  r"lambda_max = 2.8978e-3/5800 = 499.6 nm. Wavelength-form root x=4.96511; frequency-form root x=2.82144 "
  r"-> equivalent 879 nm. Jacobian dnu = -(c/lambda^2) dlambda explains the difference."),

 ("quantum-stats", "diatomic-heat-capacity-freezeout",
  r"For gaseous hydrogen with rotational temperature $\Theta_r\approx85\,\mathrm{K}$ and vibrational "
  r"temperature $\Theta_v\approx6300\,\mathrm{K}$, the molar heat capacity $C_V/R$ at $300\,\mathrm{K}$ "
  r"is closest to",
  [r"$3.5$", r"$3.0$", r"$1.5$", r"$2.5$"],
  3,
  r"At $300\,\mathrm{K}$ the gas is well above $\Theta_r=85\,\mathrm{K}$, so the two rotational "
  r"degrees of freedom are fully excited, but far below $\Theta_v=6300\,\mathrm{K}$, so the "
  r"vibrational mode is frozen out and contributes essentially nothing. Counting three translational "
  r"and two rotational quadratic degrees of freedom gives $C_V=\tfrac52R$. Option A is the trap: it "
  r"adds the vibrational contribution, which for a harmonic mode is a full $R$ rather than $\tfrac12R$ "
  r"because vibration carries BOTH kinetic and potential quadratic terms. That mode only switches on "
  r"near and above $6300\,\mathrm{K}$, by which point hydrogen has largely dissociated. Option C is "
  r"the monatomic value, appropriate only below about $85\,\mathrm{K}$ where rotation itself freezes "
  r"out. The staircase in $C_V(T)$ for hydrogen was a genuine crisis for classical physics, since "
  r"equipartition permits no temperature dependence at all; only quantised energy levels with spacings "
  r"compared against $k_BT$ explain why degrees of freedom can switch off.",
  r"T=300K: 3 translational + 2 rotational active -> Cv = 2.5R. Vibration (worth 1R, not 0.5R) frozen since "
  r"T << Theta_v=6300K. Below Theta_r=85K only 1.5R."),
]

# ============================== NUCLEAR & PARTICLE ==============================
NU = [
 ("shell-model", "shell-model-ground-state-spin",
  r"In the extreme single-particle shell model, the ground-state spin and parity of "
  r"$^{27}_{13}\mathrm{Al}$ is predicted to be",
  [r"$\tfrac12^{+}$", r"$\tfrac52^{+}$", r"$\tfrac32^{+}$", r"$\tfrac52^{-}$"],
  1,
  r"With $Z=13$ the protons fill $1s_{1/2}$ (2), $1p_{3/2}$ (4), $1p_{1/2}$ (2) and $1d_{5/2}$ (6) in "
  r"sequence, accounting for $2+4+2+6=14$ - one more than $13$. The last proton therefore sits alone in "
  r"an unfilled $1d_{5/2}$ orbital, and since the $N=14$ neutrons pair to $J=0$, the ground state is "
  r"$J^{\pi}=\tfrac52^{+}$. The parity is $\left(-1\right)^{\ell}$ with $\ell=2$ for a $d$ orbital, "
  r"hence positive, and this measurement agrees with experiment. Option D pairs the correct $J$ with "
  r"the wrong parity, a slip that follows from forgetting that parity depends on $\ell$ alone and not "
  r"on $j$; it is worth checking separately every time. The rule that even-even nuclei have $J^{\pi}=0^{+}$ "
  r"and that odd-$A$ nuclei take the $j$ of the last unpaired nucleon is the workhorse of the shell "
  r"model, and its successes at magic numbers $2,8,20,28,50,82,126$ are what forced acceptance of the "
  r"strong spin-orbit coupling that Goeppert-Mayer and Jensen introduced.",
  r"Z=13: 1s1/2(2)+1p3/2(4)+1p1/2(2)=8, then 1d5/2 holds 6 -> 13th proton in d5/2. J=5/2, parity=(-1)^2=+. "
  r"Experimental 27Al ground state is 5/2+."),

 ("shell-model", "schmidt-magnetic-moment",
  r"For an odd-neutron nucleus whose last neutron occupies a $j=\ell+\tfrac12$ orbital, the Schmidt "
  r"value of the magnetic moment is $\mu=\tfrac12g_s^{(n)}\mu_N$ with $g_s^{(n)}=-3.826$. For "
  r"$^{17}\mathrm{O}$ this predicts",
  [r"$-1.913\,\mu_N$", r"$+1.913\,\mu_N$", r"$-0.765\,\mu_N$", r"$0$"],
  0,
  r"For a $j=\ell+\tfrac12$ orbital the Schmidt formula reduces to "
  r"$\mu=\left(\ell g_\ell+\tfrac12g_s\right)\mu_N$. A neutron is uncharged so $g_\ell=0$, leaving "
  r"$\mu=\tfrac12g_s^{(n)}\mu_N=\tfrac12\left(-3.826\right)=-1.913\,\mu_N$. The last neutron in "
  r"$^{17}\mathrm{O}$ sits in $1d_{5/2}$, which indeed has $j=\ell+\tfrac12$ with $\ell=2$. The "
  r"measured moment is $-1.894\,\mu_N$, so the single-particle estimate is right to about one percent "
  r"- unusually good, and the reason $^{17}\mathrm{O}$ is the textbook illustration. Option B loses "
  r"the sign, which is not a detail: the negative moment is a direct consequence of the neutron's "
  r"negative $g_s$, itself evidence of internal quark structure, since a genuinely elementary neutral "
  r"Dirac particle would have no moment at all, as option D would have it. Most nuclei fall BETWEEN "
  r"the two Schmidt lines for $j=\ell\pm\tfrac12$ rather than on them, because configuration mixing, "
  r"meson-exchange currents and core polarisation quench the free-nucleon $g_s$ by roughly ten "
  r"percent.",
  r"mu = l*g_l + 0.5*g_s with g_l(neutron)=0, g_s=-3.826 -> -1.913 mu_N. Experiment for 17O: -1.894 mu_N "
  r"(1.0% gap). Last neutron in 1d5/2, j=l+1/2."),

 ("semf-binding", "semf-stability-isobar",
  r"Using the semi-empirical mass formula with Coulomb coefficient $a_C=0.711\,\mathrm{MeV}$ and "
  r"asymmetry coefficient $a_A=23.7\,\mathrm{MeV}$, the most stable charge for the isobar $A=27$ is "
  r"given by $Z_{\min}=\dfrac{A}{2+a_CA^{2/3}/2a_A}$, which evaluates to",
  [r"$13$", r"$12.0$", r"$13.5$", r"$12.6$"],
  3,
  r"Substituting $A=27$, $A^{2/3}=9$, so the denominator is "
  r"$2+\dfrac{0.711\times9}{2\times23.7}=2+0.1350=2.1350$ and $Z_{\min}=27/2.1350=12.646$. The nearest "
  r"integer is $13$, and indeed $^{27}\mathrm{Al}$ with $Z=13$ is the only stable $A=27$ isobar, while "
  r"$^{27}\mathrm{Mg}$ beta-decays to it. Option C is the trap of writing $A/2$ and rounding, that is, "
  r"of ignoring the Coulomb term altogether: for light nuclei $Z\approx A/2$ is nearly right, and the "
  r"question is calibrated so that the difference between $13.5$ and $12.65$ is exactly the Coulomb "
  r"correction. That correction grows as $A^{2/3}$ relative to the asymmetry term, which is why the "
  r"valley of stability bends steadily away from $N=Z$ towards neutron excess, reaching $Z/A\approx0.4$ "
  r"near uranium. Option A is the integer charge of the stable nuclide this calculation POINTS "
  r"to, but the stem asks for the value the formula itself returns, which is not an integer; "
  r"reading which of the two is wanted matters as much as the arithmetic.",
  r"Z_min = 27/(2 + 0.711*9/(2*23.7)) = 27/2.13500 = 12.646. Nearest integer 13 = stable 27Al. A/2 = 13.5."),

 ("conservation-quark", "weak-decay-selection-rules",
  r"The decay $\Sigma^{-}\rightarrow n+\pi^{-}$ is observed with a lifetime of order "
  r"$10^{-10}\,\mathrm{s}$. This is because the process",
  [r"is electromagnetic, conserving strangeness", r"violates baryon number and is therefore suppressed",
   r"changes strangeness by one unit and so can proceed only weakly",
   r"is strong, but suppressed by the small phase space"],
  2,
  r"The $\Sigma^{-}$ has strangeness $S=-1$ while the neutron and the $\pi^{-}$ both have $S=0$, so the "
  r"decay carries $\Delta S=+1$. Strangeness is conserved by the strong and electromagnetic "
  r"interactions and violated only by the weak interaction, so this channel is closed to the strong "
  r"force no matter how much phase space is available. The lifetime is the fingerprint: strong decays "
  r"run at $10^{-23}\,\mathrm{s}$, electromagnetic ones at $10^{-16}$ to $10^{-19}\,\mathrm{s}$, and "
  r"weak ones from $10^{-13}\,\mathrm{s}$ upwards, so a measured $10^{-10}\,\mathrm{s}$ is by itself "
  r"almost conclusive. Option D is the trap, because the phase space here is in fact generous, with a "
  r"$Q$ value near $80\,\mathrm{MeV}$; invoking phase space to explain a factor of $10^{13}$ is never "
  r"credible. Option B is simply wrong on the bookkeeping, since baryon number is $+1$ on both sides. "
  r"The useful contrast is $\Sigma^{0}\rightarrow\Lambda^{0}+\gamma$, which conserves strangeness, "
  r"proceeds electromagnetically, and lives only $7\times10^{-20}\,\mathrm{s}$.",
  r"Sigma-: S=-1, B=+1. n + pi-: S=0, B=+1. dS=+1 -> weak only. Lifetime 1.48e-10 s matches weak scale. "
  r"Q value ~81 MeV so phase space is not the limiter."),

 ("decay-kinematics", "alpha-decay-recoil-energy",
  r"$^{226}\mathrm{Ra}$ decays by alpha emission to $^{222}\mathrm{Rn}$ with a total disintegration "
  r"energy $Q=4.871\,\mathrm{MeV}$. The kinetic energy carried by the alpha particle is closest to",
  [r"$4.871\,\mathrm{MeV}$", r"$4.784\,\mathrm{MeV}$", r"$0.086\,\mathrm{MeV}$",
   r"$2.436\,\mathrm{MeV}$"],
  1,
  r"Momentum conservation in the rest frame of the parent shares $Q$ between the alpha and the "
  r"recoiling daughter in inverse proportion to their masses, "
  r"$T_\alpha=Q\dfrac{M_D}{M_D+m_\alpha}=4.871\times\dfrac{222.018}{226.020}=4.784\,\mathrm{MeV}$, "
  r"matching the tabulated value. The daughter takes the remaining $0.086\,\mathrm{MeV}$, option C, "
  r"which is small but far from negligible - it is enough to displace the recoiling atom from a "
  r"crystal lattice site, a mechanism behind radiation damage in nuclear waste forms and behind "
  r"radon's escape from mineral grains. Option A is the trap of equating $T_\alpha$ with $Q$, which is "
  r"the natural default if recoil is forgotten; here the error is $1.8\%$, comfortably larger than "
  r"modern spectroscopic resolution, so it cannot be waved away. Option D splits the energy equally, "
  r"as if the two fragments shared kinetic energy rather than momentum. The two-body kinematics also "
  r"guarantees that alpha spectra are sharp LINES, in stark contrast to the continuous beta spectrum "
  r"whose three-body character forced Pauli to propose the neutrino.",
  r"T_alpha = Q*M_D/(M_D+m_alpha) = 4.87062*222.0176/226.0202 = 4.7844 MeV. Recoil 0.0863 MeV (1.77% of Q). "
  r"Literature T_alpha(226Ra) = 4.784 MeV."),

 ("detectors-accelerators", "mossbauer-recoil-energy",
  r"The $14.4\,\mathrm{keV}$ Mossbauer transition in $^{57}\mathrm{Fe}$ has a natural linewidth of "
  r"about $5\times10^{-9}\,\mathrm{eV}$. The free-atom recoil energy for this gamma emission is "
  r"closest to",
  [r"$2\times10^{-3}\,\mathrm{eV}$", r"$5\times10^{-9}\,\mathrm{eV}$", r"$14.4\,\mathrm{keV}$",
   r"$2\times10^{-6}\,\mathrm{eV}$"],
  0,
  r"The recoil energy of a free nucleus emitting a photon of energy $E_\gamma$ is "
  r"$E_R=\dfrac{E_\gamma^{2}}{2Mc^{2}}$. With $E_\gamma=14.4125\,\mathrm{keV}$ and "
  r"$Mc^{2}=56.935\times931.494\,\mathrm{MeV}=5.303\times10^{10}\,\mathrm{eV}$, this gives "
  r"$E_R=1.96\times10^{-3}\,\mathrm{eV}$, that is about $2\,\mathrm{meV}$. Option D is the trap, off "
  r"by the factor of $10^{3}$ that separates meV from micro-eV, and unit slips of exactly this kind "
  r"are what the question is testing. The comparison that matters is the ratio: the recoil is roughly "
  r"$4\times10^{5}$ times the natural linewidth, so a free emitting atom shifts its line entirely off "
  r"resonance and resonant absorption by an identical nucleus becomes impossible. Mossbauer's "
  r"discovery was that in a SOLID a fraction of emissions - the recoil-free fraction, governed by the "
  r"Debye-Waller factor - transfer momentum to the crystal as a whole, whose enormous mass makes $E_R$ "
  r"vanish. The resulting resonance is sharp to about one part in $10^{12}$, sensitive enough that "
  r"Pound and Rebka measured the gravitational redshift over $22.5\,\mathrm{m}$.",
  r"E_R = E^2/(2Mc^2) = (14412.5 eV)^2/(2*56.9354*931.494e6 eV) = 1.958e-3 eV = 1.96 meV. "
  r"Ratio to linewidth 5e-9 eV is about 3.9e5."),

 ("decay-activity", "geiger-nuttall-systematics",
  r"Among alpha emitters, $^{212}\mathrm{Po}$ ($Q=8.95\,\mathrm{MeV}$) has a half-life of "
  r"$0.3\,\mu\mathrm{s}$ while $^{232}\mathrm{Th}$ ($Q=4.08\,\mathrm{MeV}$) lives "
  r"$1.4\times10^{10}\,\mathrm{y}$. This span of $24$ orders of magnitude for a factor-of-two change "
  r"in $Q$ is explained by",
  [r"the exponential sensitivity of barrier tunnelling to $Q$",
   r"the difference in nuclear radius between the two isotopes",
   r"angular momentum selection rules forbidding the $^{232}\mathrm{Th}$ decay",
   r"the much larger phase-space volume available to $^{212}\mathrm{Po}$"],
  0,
  r"The decay constant factorises into an assault frequency times a Gamow tunnelling probability, "
  r"$\lambda\approx f\exp\left(-2G\right)$ with the Gamow factor $G\propto Z_D/\sqrt{Q}$. Because $Q$ "
  r"enters inside an exponential and under a square root, a modest increase in $Q$ produces an "
  r"enormous increase in rate: this is the content of the Geiger-Nuttall relation, "
  r"$\log_{10}t_{1/2}=a Z_D/\sqrt{Q}+b$, which plots as a straight line over more than twenty decades. "
  r"Option D is the trap, and it is worth dismissing quantitatively rather than by instinct: "
  r"two-body phase space scales only as a low power of $Q$, so it can account for perhaps one or two "
  r"orders of magnitude, never twenty-four. Option B fails for the same reason, since the radii differ "
  r"by only three percent. Gamow's 1928 explanation was the first application of quantum tunnelling to "
  r"nuclear physics and resolved what had been a genuine paradox, namely that alpha particles escape "
  r"with energies far below the Coulomb barrier they must cross.",
  r"Gamow: log t ~ Z/sqrt(Q). Q from 4.08 to 8.95 MeV (factor 2.19) spans 0.3us to 1.4e10y = 24 decades. "
  r"Phase space alone scales as a low power of Q and cannot explain this."),

 ("reactions-qvalue", "reaction-threshold-energy",
  r"The reaction $^{7}\mathrm{Li}(p,n)^{7}\mathrm{Be}$ has $Q=-1.644\,\mathrm{MeV}$. The minimum "
  r"kinetic energy a proton must have in the laboratory, with the lithium at rest, is closest to",
  [r"$1.880\,\mathrm{MeV}$", r"$1.644\,\mathrm{MeV}$", r"$3.288\,\mathrm{MeV}$",
   r"$1.408\,\mathrm{MeV}$"],
  0,
  r"An endothermic reaction needs more than $\left|Q\right|$ in the laboratory, because momentum "
  r"conservation forces the products to keep moving forward and that centre-of-mass motion is kinetic "
  r"energy unavailable for the reaction. The non-relativistic threshold is "
  r"$E_{\mathrm{th}}=\left|Q\right|\left(1+\dfrac{m_p}{M_{\mathrm{target}}}\right)"
  r"=1.644\times\left(1+\dfrac{1.008}{7.016}\right)=1.880\,\mathrm{MeV}$, in agreement with the "
  r"measured value. Option B is the trap, and it is the answer of anyone who equates threshold with "
  r"$\left|Q\right|$; the $23\%$ shortfall here would mean seeing no neutrons at all. The correction "
  r"is largest for light targets and negligible for heavy ones, since a heavy target barely recoils. "
  r"This particular reaction is a workhorse: just above threshold the neutrons emerge in a narrow "
  r"forward cone with tunable energy, making it a standard laboratory source for neutron time-of-flight "
  r"work and for boron neutron capture therapy. Option D flips the SIGN inside the bracket, giving "
  r"$\left|Q\right|\left(1-m_p/M\right)$; it lies BELOW $\left|Q\right|$ and so cannot be a "
  r"threshold at all.",
  r"E_th = |Q|(1+m_p/M_target) = 1.644*(1+1.00783/7.01600) = 1.8802 MeV. Literature 1.880 MeV. |Q| alone = 1.644."),

 ("detectors-accelerators", "detector-energy-resolution",
  r"A high-purity germanium detector and a NaI(Tl) scintillator both record the "
  r"$1.33\,\mathrm{MeV}$ line of $^{60}\mathrm{Co}$. The approximate ratio of their energy "
  r"resolutions (NaI FWHM divided by Ge FWHM) is",
  [r"$\sim1$, since resolution is set by the source", r"$\sim45$", r"$\sim3$", r"$\sim1000$"],
  1,
  r"Germanium achieves about $2\,\mathrm{keV}$ FWHM at $1.33\,\mathrm{MeV}$, a relative resolution of "
  r"$0.15\%$, whereas NaI(Tl) manages roughly $90\,\mathrm{keV}$, about $7\%$; the ratio is therefore "
  r"near $45$. The origin is the number of information carriers. Creating one electron-hole pair in "
  r"germanium costs only about $3\,\mathrm{eV}$, so a $1.33\,\mathrm{MeV}$ photon liberates some "
  r"$4\times10^{5}$ carriers, while in NaI roughly $100\,\mathrm{eV}$ is needed per detected "
  r"photoelectron, yielding only around $10^{4}$. Statistical fluctuation goes as $\sqrt{N}$, so the "
  r"resolution ratio follows the square root of the carrier ratio, further modified by the Fano "
  r"factor, which is about $0.1$ in germanium and near unity in a scintillator. Option A is the trap: "
  r"the intrinsic linewidth of a nuclear gamma is many orders of magnitude narrower than either "
  r"detector's response, so what is measured is entirely instrumental. The practical trade-off is that "
  r"NaI is cheap, dense and runs at room temperature, while germanium must be cooled but can resolve "
  r"the $1.173$ and $1.333\,\mathrm{MeV}$ cobalt lines cleanly.",
  r"Ge ~2 keV FWHM at 1.33 MeV (0.15%); NaI ~90 keV (7%). Ratio ~45. e-h pair energy 2.96 eV in Ge vs ~100 eV "
  r"per photoelectron in NaI; Fano factor 0.1 vs ~1."),

 ("fission-fusion", "fission-power-rate",
  r"A reactor produces $1\,\mathrm{W}$ of thermal power from $^{235}\mathrm{U}$ fission, each event "
  r"releasing about $200\,\mathrm{MeV}$. The required fission rate is closest to",
  [r"$3.1\times10^{13}\,\mathrm{s^{-1}}$", r"$6.2\times10^{18}\,\mathrm{s^{-1}}$",
   r"$3.1\times10^{10}\,\mathrm{s^{-1}}$", r"$200\,\mathrm{s^{-1}}$"],
  2,
  r"One fission releases $200\,\mathrm{MeV}=200\times10^{6}\times1.602\times10^{-19}"
  r"=3.204\times10^{-11}\,\mathrm{J}$. Delivering one joule per second therefore requires "
  r"$1/3.204\times10^{-11}=3.12\times10^{10}$ fissions per second. This is a number worth carrying: "
  r"about $3\times10^{10}$ fissions per second per watt, so a $3\,\mathrm{GW}$ thermal core sustains "
  r"roughly $10^{20}$ fissions each second and consumes close to $3\,\mathrm{kg}$ of "
  r"$^{235}\mathrm{U}$ per day. Option A is the trap arising from treating the energy as "
  r"$200\,\mathrm{keV}$ rather than $200\,\mathrm{MeV}$, that is, from dropping a factor of "
  r"$10^{3}$ - a pure unit error, and the most common one in reactor arithmetic. "
  r"Option B is $1/e=6.24\times10^{18}$, the number of electron-volts in one joule, which appears "
  r"if the factor $200\times10^{6}$ is omitted from the denominator entirely. It is also worth "
  r"noting that only about $190\,\mathrm{MeV}$ of the total is recoverable as heat, since neutrinos "
  r"from fission-product beta decay carry roughly $10\,\mathrm{MeV}$ out of the core entirely.",
  r"200 MeV = 3.2044e-11 J. Rate = 1/3.2044e-11 = 3.1207e10 fissions/s/W. A 3 GWth core: ~9.4e19 /s."),

 ("decay-activity", "dead-time-correction",
  r"A detector with a non-paralysable dead time of $20\,\mu\mathrm{s}$ registers an observed count "
  r"rate of $1.0\times10^{4}\,\mathrm{s^{-1}}$. The true interaction rate is",
  [r"$1.0\times10^{4}\,\mathrm{s^{-1}}$", r"$0.83\times10^{4}\,\mathrm{s^{-1}}$",
   r"$5.0\times10^{4}\,\mathrm{s^{-1}}$", r"$1.25\times10^{4}\,\mathrm{s^{-1}}$"],
  3,
  r"For a non-paralysable detector the observed rate relates to the true rate by "
  r"$m=\dfrac{n}{1+n\tau}$, which inverts to $n=\dfrac{m}{1-m\tau}$. With "
  r"$m=10^{4}\,\mathrm{s^{-1}}$ and $\tau=20\,\mu\mathrm{s}$ the product $m\tau=0.20$, so "
  r"$n=10^{4}/0.80=1.25\times10^{4}\,\mathrm{s^{-1}}$: the detector is losing a full twenty percent of "
  r"the events. Option B is the trap of running the relation backwards, computing "
  r"$m/\left(1+m\tau\right)$ as though the observed rate were the true one, and it "
  r"fails a basic sanity check - the true rate must always EXCEED the "
  r"observed one, so any answer below $10^{4}$ can be rejected before any arithmetic is done. That "
  r"habit of checking the direction of a correction is worth more than the formula itself. The "
  r"non-paralysable model assumes events during dead time are simply lost; the paralysable model, "
  r"where each event re-triggers the dead period, instead gives $m=ne^{-n\tau}$, which is "
  r"double-valued and passes through a maximum, so a paralysable detector in an intense field can "
  r"report a deceptively LOW rate.",
  r"Non-paralysable: n = m/(1-m*tau) = 1e4/(1-1e4*20e-6) = 1e4/0.8 = 1.25e4 /s. 20% loss. "
  r"Paralysable model m = n exp(-n tau) is double-valued."),

 ("fission-fusion", "coulomb-barrier-fusion",
  r"For deuterium-tritium fusion the Coulomb barrier, estimated as "
  r"$V_C=\dfrac{1.44\,\mathrm{MeV\,fm}\cdot Z_1Z_2}{R_1+R_2}$ with "
  r"$R=1.2A^{1/3}\,\mathrm{fm}$, is about $0.44\,\mathrm{MeV}$. Yet fusion reactors aim to operate at "
  r"ion temperatures near $10\,\mathrm{keV}$. The resolution is that",
  [r"the barrier calculation is wrong by two orders of magnitude",
   r"quantum tunnelling lets the high-energy tail of the Maxwell distribution react",
   r"$10\,\mathrm{keV}$ exceeds the barrier once relativistic corrections are applied",
   r"the strong force cancels the Coulomb repulsion at all separations"],
  1,
  r"The barrier is $V_C=\dfrac{1.44\times1\times1}{1.2\left(2^{1/3}+3^{1/3}\right)}"
  r"=\dfrac{1.44}{3.242}=0.44\,\mathrm{MeV}$, some forty times the design temperature, so on a purely "
  r"classical reading no fusion could occur at all. Two effects rescue it, and both are essential. "
  r"First, $10\,\mathrm{keV}$ is a MEAN thermal energy; the Maxwell-Boltzmann distribution has an "
  r"exponential tail, so a small fraction of ions carries far more. Second and more importantly, "
  r"nuclei tunnel through the barrier rather than climbing it, with a Gamow factor "
  r"$\exp\left(-\sqrt{E_G/E}\right)$. The product of the falling Maxwell tail and the rising "
  r"tunnelling probability peaks at the Gamow window, well above the mean energy but far below "
  r"$V_C$. Option C is the trap: relativistic corrections are utterly negligible at $10\,\mathrm{keV}$ "
  r"for an ion of GeV rest mass, and invoking relativity where $v/c\sim0.003$ is a reliable sign of a "
  r"misdiagnosed problem. Option D misstates the strong force, whose range is about $1\,\mathrm{fm}$, "
  r"so it acts only after the barrier has been crossed.",
  r"V_C = 1.44/(1.2*(2^(1/3)+3^(1/3))) = 1.44/3.2426 = 0.4441 MeV. kT=10 keV is 44x smaller. "
  r"v/c at 10 keV for deuteron ~0.0033, so relativity is irrelevant. Strong-force range ~1 fm."),
]

build("thermo", "TH", "APEX FORGE I - Fluctuations, Condensates, Inversion & Critical Exponents",
      TH, "CDCDBABDABAC")
build("nuclear", "NU", "APEX FORGE I - Shell Structure, Decay Kinematics, Thresholds & Barriers",
      NU, "CBDABDCACADB")

SNIP = {"thermo": "TH", "nuclear": "NU"}
out_report = []
for lane, (code, mock, letters, counts) in LANES.items():
    js = []
    js.append("\n/* ---------------------------------------------------------------------")
    js.append("   APEX FORGE TIER (stage T2) - appended 2026-08-26.")
    js.append("   diff:\"forge\" is a NEW tier, displayed as APEX and scored +5 / -1.25")
    js.append("   (true CSIR Part C marking, with negative). The pre-existing")
    js.append("   seed/standard/apex problems are untouched.")
    js.append("   --------------------------------------------------------------------- */")
    js.append("%s.meta.scheme.forge = { p: 5, n: -1.25 };" % SNIP[lane])
    js.append("%s.mocks.push(" % SNIP[lane] + json.dumps(mock, ensure_ascii=False, indent=2) + ");")
    snippet = "\n".join(js) + "\n"
    path = "/home/user/.tools/tf_apex_%s_snippet.js" % lane
    with open(path, "w", encoding="utf-8") as f:
        f.write(snippet)
    out_report.append((lane, code, len(snippet), letters, counts, len(mock["focus"])))

for lane, code, n, letters, counts, nsub in out_report:
    print("%-10s %-4s snippet %6d bytes | keys %s | spread %s | subs %d"
          % (lane, code, n, letters, counts, nsub))
