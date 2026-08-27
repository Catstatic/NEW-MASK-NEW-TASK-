#!/usr/bin/env python3
# TOPICFORGE APEX TIER  ->  solidstate + atomic lanes
# Emits diff:"forge" mocks (displayed APEX, scored +5 / -1.25) in TopicForge's
# own schema {id, sub, concept, diff, q, o, a, sol, vfy}.
# Same harness as the quantum / emtheory / classical / thermo / nuclear builders.
import json
import re

LANES = {}

# Key-spread repairs found by the pre-planned-key guard.
# perm[k] = OLD letter that moves into NEW slot k.  Options, the answer index
# and every "Option X" reference in the solution prose are remapped together.
PERMS = {
    ("SS", 1): "CBAD",   # key C -> A
    ("SS", 2): "ACBD",   # key B -> C
    ("SS", 3): "BACD",   # key A -> B
    ("SS", 4): "CBAD",   # key C -> A
    ("SS", 5): "DBCA",   # key A -> D
    ("SS", 6): "ACBD",   # key C -> B
    ("SS", 7): "ACBD",   # key B -> C
    ("SS", 8): "ADCB",   # key D -> B
    ("SS", 9): "ABDC",   # key C -> D
    ("SS", 10): "CBAD",  # key A -> C
    ("SS", 12): "CBAD",  # key C -> A
    ("AM", 1): "ABDC",   # key C -> D
    ("AM", 3): "ABDC",   # key C -> D
    ("AM", 4): "ABDC",   # key D -> C
    ("AM", 5): "CBAD",   # key C -> A
    ("AM", 6): "ACBD",   # key B -> C
    ("AM", 8): "ADCB",   # key B -> D
    ("AM", 9): "ACBD",   # key C -> B
    ("AM", 10): "ABDC",  # key D -> C
    ("AM", 12): "ACBD",  # key C -> B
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


# ============================== SOLID STATE ==============================
SS = [
 ("reciprocal-diffraction", "fcc-systematic-absences",
  r"In a powder X-ray diffraction pattern from a face-centred cubic crystal, the FIRST reflection to "
  r"appear (smallest scattering angle) has Miller indices",
  [r"$\left(100\right)$", r"$\left(110\right)$", r"$\left(111\right)$", r"$\left(200\right)$"],
  2,
  r"The fcc structure factor vanishes unless $h$, $k$ and $l$ are ALL odd or ALL even, because the "
  r"four-atom basis at $\left(0,0,0\right)$, $\left(\tfrac12,\tfrac12,0\right)$, "
  r"$\left(\tfrac12,0,\tfrac12\right)$ and $\left(0,\tfrac12,\tfrac12\right)$ produces destructive "
  r"interference for mixed-parity indices. Ordering the allowed reflections by "
  r"$\sqrt{h^{2}+k^{2}+l^{2}}$ gives $\left(111\right)$ with $\sqrt3$, then $\left(200\right)$ with "
  r"$2$, then $\left(220\right)$ with $\sqrt8$. Since Bragg's law puts the smallest angle at the "
  r"LARGEST $d$-spacing, and $d=a/\sqrt{h^{2}+k^{2}+l^{2}}$, the $\left(111\right)$ reflection comes "
  r"first. Option A is the trap: $\left(100\right)$ has the largest spacing of any plane and would "
  r"indeed be first for a SIMPLE cubic lattice, but it is systematically absent here because $1$, $0$, "
  r"$0$ are of mixed parity. Option B is the first allowed reflection for a BODY-centred lattice, "
  r"where the rule is instead $h+k+l$ even. Reading the absences backwards is how the lattice type is "
  r"identified in practice: the sequence of observed ratios $\sqrt3:2:\sqrt8$ is the fingerprint of "
  r"fcc, and it is what distinguishes copper from iron in a powder pattern.",
  r"fcc allowed iff h,k,l all odd or all even. Ordering by sqrt(h^2+k^2+l^2): (111)=1.732, (200)=2, "
  r"(220)=2.828. d111/d200 = 2/sqrt(3) = 1.1547. sc first = (100); bcc first = (110)."),

 ("crystal-structure", "bcc-structure-factor",
  r"For a body-centred cubic lattice with identical atoms, the structure factor for the "
  r"$\left(111\right)$ reflection is",
  [r"$2f$", r"$0$", r"$f$", r"$4f$"],
  1,
  r"With the two-atom basis at $\left(0,0,0\right)$ and "
  r"$\left(\tfrac12,\tfrac12,\tfrac12\right)$, the structure factor is "
  r"$F_{hkl}=f\left[1+e^{i\pi\left(h+k+l\right)}\right]$. This equals $2f$ when $h+k+l$ is even and "
  r"exactly ZERO when $h+k+l$ is odd. For $\left(111\right)$ the sum is $3$, which is odd, so the "
  r"reflection is systematically absent. Option A is the trap: it is the correct value for the ALLOWED "
  r"bcc reflections such as $\left(110\right)$ or $\left(200\right)$, and it is what a candidate "
  r"writes who recalls the formula but does not evaluate the parity. The physical picture is worth "
  r"holding onto: for $h+k+l$ odd, the body-centre atom sits exactly halfway between successive "
  r"$\left(hkl\right)$ planes of corner atoms, so it scatters exactly out of phase and cancels their "
  r"contribution completely. A systematic absence is therefore not a weak reflection but a rigorously "
  r"forbidden one, and its disappearance is a statement about the BASIS rather than about the "
  r"underlying Bravais lattice.",
  r"F = f[1 + exp(i*pi*(h+k+l))]; h+k+l=3 odd -> F=0. Even sums give 2f. Body-centre atom scatters "
  r"exactly out of phase for odd h+k+l."),

 ("phonons-specheat", "debye-t3-dulong-petit",
  r"In the Debye model the low-temperature lattice heat capacity is "
  r"$C=\dfrac{12\pi^{4}}{5}Nk_B\left(T/\Theta_D\right)^{3}$. If a crystal is cooled from "
  r"$\Theta_D/10$ to $\Theta_D/20$, its lattice heat capacity falls by a factor of",
  [r"$8$", r"$2$", r"$16$", r"$4$"],
  0,
  r"In the $T^{3}$ regime the heat capacity scales as the cube of the temperature, so halving $T$ "
  r"reduces $C$ by $2^{3}=8$. The arithmetic is trivial; the physics being tested is whether the "
  r"stated temperatures actually lie in the $T^{3}$ regime. They do, since the Debye law holds for "
  r"$T\lesssim\Theta_D/10$ and both temperatures satisfy that. Option B is the trap of reading the "
  r"scaling as linear, which is the behaviour of the ELECTRONIC heat capacity $C_e=\gamma T$; in a "
  r"real metal the total is $C=\gamma T+AT^{3}$, and at sufficiently low temperature the linear "
  r"electronic term actually DOMINATES the cubic lattice term. That crossover is the basis of the "
  r"standard experiment in which $C/T$ is plotted against $T^{2}$ to give a straight line whose "
  r"intercept yields $\gamma$ and whose slope yields $\Theta_D$. Option C is the factor for a $T^{4}$ "
  r"law, which describes the energy rather than the heat capacity of a phonon gas. At the opposite "
  r"limit, $T\gg\Theta_D$, all modes are classically excited and $C$ saturates at the Dulong-Petit "
  r"value $3Nk_B$.",
  r"C ~ T^3 so halving T divides C by 8. Prefactor 12 pi^4/5 = 233.78. Electronic term is linear in T; "
  r"C/T vs T^2 plot separates them. High-T limit 3Nk (Dulong-Petit)."),

 ("phonons-specheat", "phonon-zone-boundary-velocity",
  r"For a one-dimensional monatomic chain with dispersion "
  r"$\omega\left(k\right)=2\sqrt{C/m}\,\left|\sin\left(ka/2\right)\right|$, the GROUP velocity at the "
  r"Brillouin zone boundary $k=\pi/a$ is",
  [r"$a\sqrt{C/m}$", r"$\sqrt{C/m}$", r"$0$", r"$\infty$"],
  2,
  r"The group velocity is $v_g=d\omega/dk=a\sqrt{C/m}\,\cos\left(ka/2\right)$, which sympy confirms. "
  r"At $k=\pi/a$ the cosine vanishes, so $v_g=0$: the mode at the zone boundary is a STANDING wave "
  r"that transports no energy. This is the direct lattice analogue of Bragg reflection, since a wave "
  r"with $k=\pi/a$ has wavelength exactly $2a$ and is reflected by the periodic array, and the same "
  r"mechanism opens electronic band gaps at zone boundaries. Option A is the trap: it is the group "
  r"velocity at the ZONE CENTRE, where $\cos\rightarrow1$ and the dispersion becomes linear, "
  r"$\omega\approx a\sqrt{C/m}\,k$, recovering ordinary sound propagation with $v_g$ equal to the "
  r"phase velocity. Confusing the two limits is the intended error, and it is worth noting how "
  r"differently the chain behaves at each: near $k=0$ it is an elastic continuum, while at the "
  r"boundary neighbouring atoms move exactly out of phase and the group and phase velocities part "
  r"company completely.",
  r"v_g = d/dk[2 sqrt(C/m) sin(ka/2)] = a sqrt(C/m) cos(ka/2). At k=pi/a: cos(pi/2)=0 -> v_g=0. "
  r"At k=0: v_g = a sqrt(C/m) (sound speed). Verified with sympy."),

 ("free-electron", "free-electron-fermi-temperature",
  r"Copper has a conduction electron density $n=8.5\times10^{28}\,\mathrm{m^{-3}}$, giving a Fermi "
  r"energy of $7.0\,\mathrm{eV}$. The corresponding Fermi temperature is closest to",
  [r"$8\times10^{4}\,\mathrm{K}$", r"$300\,\mathrm{K}$", r"$7\,\mathrm{K}$",
   r"$1356\,\mathrm{K}$"],
  0,
  r"The Fermi temperature is $T_F=E_F/k_B=\dfrac{7.0\times1.602\times10^{-19}}"
  r"{1.381\times10^{-23}}=8.1\times10^{4}\,\mathrm{K}$. This enormous value is the single most "
  r"important number in the free-electron theory of metals, because it means that at room temperature "
  r"$T/T_F\approx0.004$: the electron gas is DEGENERATE, and only the small fraction of electrons "
  r"within about $k_BT$ of the Fermi surface can be thermally excited at all. That is the resolution "
  r"of the classical paradox in which equipartition predicted an electronic heat capacity of "
  r"$\tfrac32Nk_B$ that was never observed; the measured value is smaller by roughly $T/T_F$, giving "
  r"the linear law $C_e=\tfrac{\pi^{2}}{2}Nk_B\left(T/T_F\right)$. Option C is the trap of quoting "
  r"the NUMBER $7$ from the Fermi energy in electron-volts as though it were already a temperature, "
  r"omitting the conversion entirely, and option D is copper's MELTING point, a physically "
  r"meaningful temperature for the metal but an entirely different quantity. The "
  r"contrast is instructive: copper melts long before its electron gas becomes classical.",
  r"T_F = 7.0*1.602e-19/1.381e-23 = 8.12e4 K. E_F from hbar^2/2m (3 pi^2 n)^(2/3) = 7.05 eV at n=8.5e28. "
  r"Room T/T_F = 0.0037. Copper melting point 1358 K."),

 ("semiconductors", "hall-coefficient-sign",
  r"A Hall measurement on a semiconductor sample returns a POSITIVE Hall coefficient "
  r"$R_H=+6.25\times10^{-4}\,\mathrm{m^{3}C^{-1}}$. The majority carrier density is",
  [r"$10^{22}\,\mathrm{m^{-3}}$ electrons", r"$10^{28}\,\mathrm{m^{-3}}$ holes",
   r"$10^{22}\,\mathrm{m^{-3}}$ holes", r"$6.25\times10^{-4}\,\mathrm{m^{-3}}$ holes"],
  2,
  r"For a single carrier type $R_H=1/\left(pe\right)$ for holes and $-1/\left(ne\right)$ for "
  r"electrons, so a POSITIVE coefficient identifies holes as the majority carrier - the sample is "
  r"p-type. The magnitude then gives $p=\dfrac{1}{R_He}=\dfrac{1}{6.25\times10^{-4}\times1.602\times"
  r"10^{-19}}=1.0\times10^{22}\,\mathrm{m^{-3}}$. Option A is the trap, getting the arithmetic right "
  r"while ignoring the sign, and the sign is the entire diagnostic value of the measurement: it was "
  r"the Hall effect that first demonstrated positive charge carriers in solids, a result that "
  r"classical free-electron theory could not accommodate and that only band theory explains, through "
  r"the concept of a nearly filled band whose vacancies behave as positive particles. Option B is a "
  r"metallic density, some six orders of magnitude too high for a doped semiconductor, and should be "
  r"rejected on physical grounds before any calculation. A useful cross-check is that $R_H$ for a "
  r"metal like copper is of order $10^{-11}\,\mathrm{m^{3}C^{-1}}$, seven orders smaller than the "
  r"value quoted here.",
  r"R_H = +1/(pe) -> p = 1/(6.25e-4 * 1.602e-19) = 9.99e21 ~ 1e22 /m^3, holes (p-type). "
  r"Cu R_H = -7.34e-11 m^3/C at n=8.5e28."),

 ("semiconductors", "intrinsic-carrier-activation",
  r"The intrinsic carrier concentration of a semiconductor varies as "
  r"$n_i\propto T^{3/2}\exp\left(-E_g/2k_BT\right)$. In an Arrhenius plot of $\ln n_i$ against $1/T$, "
  r"the slope of the (nearly) straight line gives",
  [r"$-E_g/k_B$", r"$-E_g/2k_B$", r"$-2E_g/k_B$", r"$-E_g/3k_B$"],
  1,
  r"Taking logarithms, $\ln n_i=\mathrm{const}+\tfrac32\ln T-\dfrac{E_g}{2k_B}\cdot\dfrac{1}{T}$, so "
  r"the slope against $1/T$ is $-E_g/2k_B$; the $\tfrac32\ln T$ term varies far more slowly and merely "
  r"introduces a slight curvature. Option A is the trap and it is the single most common error in "
  r"semiconductor characterisation, since it yields a band gap exactly TWICE the true value. The "
  r"factor of two has a clear physical origin: exciting one electron across the gap creates TWO "
  r"carriers, an electron and a hole, and the mass-action law $n_ip_i=n_i^{2}$ distributes the "
  r"Boltzmann factor $\exp\left(-E_g/k_BT\right)$ between them. For silicon at room temperature the "
  r"difference is not academic - $\exp\left(-E_g/2k_BT\right)=3.9\times10^{-10}$ while "
  r"$\exp\left(-E_g/k_BT\right)=1.5\times10^{-19}$, a discrepancy of nine orders of magnitude. Note "
  r"also that this analysis applies to the INTRINSIC regime; in an extrinsic sample the slope instead "
  r"measures the dopant ionisation energy, which is smaller by roughly a factor of a hundred.",
  r"ln n_i = const + 1.5 ln T - (Eg/2k)(1/T) -> slope = -Eg/(2k). Si Eg=1.12 eV: exp(-Eg/2kT)=3.91e-10 vs "
  r"exp(-Eg/kT)=1.53e-19 at 300 K."),

 ("free-electron", "cyclotron-resonance-frequency",
  r"In a cyclotron resonance experiment on a semiconductor at $B=1.0\,\mathrm{T}$, absorption is "
  r"observed at $112\,\mathrm{GHz}$. The effective mass of the carriers, in units of the free electron "
  r"mass, is closest to",
  [r"$4.0$", r"$1.0$", r"$0.5$", r"$0.25$"],
  3,
  r"Cyclotron resonance occurs at $\omega_c=eB/m^{*}$, so "
  r"$m^{*}=\dfrac{eB}{2\pi f}=\dfrac{1.602\times10^{-19}\times1.0}{2\pi\times112\times10^{9}}"
  r"=2.28\times10^{-31}\,\mathrm{kg}$, which is $0.25\,m_e$. The quick route is to remember that a "
  r"FREE electron resonates at $28.0\,\mathrm{GHz}$ per tesla; observing resonance at four times that "
  r"frequency means the carriers are four times LIGHTER, hence $m^{*}=m_e/4$. Option A is the trap and "
  r"it is the inverse error, treating the frequency ratio as directly rather than inversely "
  r"proportional to mass - a heavier carrier resonates more SLOWLY. Effective masses well below $m_e$ "
  r"are entirely ordinary in narrow-gap semiconductors, since $m^{*}$ measures band curvature "
  r"$\left(\partial^{2}E/\partial k^{2}\right)^{-1}$ rather than any intrinsic property of the "
  r"electron: gallium arsenide has $m^{*}=0.067\,m_e$ and indium antimonide $0.014\,m_e$. The "
  r"experiment requires $\omega_c\tau>1$, which is why such measurements are made on pure samples at "
  r"low temperature.",
  r"m* = eB/(2 pi f) = 1.602e-19/(2 pi 1.12e11) = 2.277e-31 kg = 0.250 m_e. Free electron: 27.99 GHz/T. "
  r"GaAs m*=0.067 m_e, InSb 0.014 m_e."),

 ("superconductivity", "bcs-gap-ratio",
  r"BCS theory predicts a universal ratio between the zero-temperature energy gap and the critical "
  r"temperature. For a weak-coupling superconductor with $T_c=9.2\,\mathrm{K}$ (niobium), the "
  r"predicted gap $\Delta\left(0\right)$ is closest to",
  [r"$2.80\,\mathrm{meV}$", r"$0.79\,\mathrm{meV}$", r"$1.40\,\mathrm{meV}$", r"$3.53\,\mathrm{meV}$"],
  2,
  r"The BCS weak-coupling result is $2\Delta\left(0\right)=3.528\,k_BT_c$, so "
  r"$\Delta\left(0\right)=1.764\,k_BT_c=1.764\times1.381\times10^{-23}\times9.2/1.602\times10^{-19}"
  r"=1.40\,\mathrm{meV}$. Option A is the trap and it is the FULL gap $2\Delta\left(0\right)$ rather "
  r"than $\Delta\left(0\right)$; the factor of two is a persistent source of confusion because "
  r"tunnelling spectroscopy measures the full gap $2\Delta$ directly, as the separation between the "
  r"two conductance peaks, while the pair-breaking energy quoted in theory is usually $\Delta$. "
  r"Reading which one a question asks for matters as much as the arithmetic. Option D is the "
  r"dimensionless ratio $3.528$ carried across as though it were an energy in meV, a unit error. The "
  r"ratio itself is the real content: it is INDEPENDENT of the material, of the Debye frequency and "
  r"of the coupling strength, which is why its experimental confirmation across many elements was such "
  r"strong evidence for BCS. Strong-coupling superconductors such as lead and mercury exceed it, "
  r"reaching about $4.3$.",
  r"Delta(0) = 1.764 k Tc = 1.764*1.381e-23*9.2/1.602e-19 = 1.399 meV. Full gap 2Delta = 2.80 meV. "
  r"BCS ratio 2Delta/kTc = 3.528 universal; Pb/Hg strong coupling ~4.3."),

 ("superconductivity", "ginzburg-landau-kappa",
  r"A superconductor has penetration depth $\lambda=90\,\mathrm{nm}$ and coherence length "
  r"$\xi=40\,\mathrm{nm}$. It is",
  [r"type II, since $\kappa>1/\sqrt2$", r"type I, since $\lambda>\xi$",
   r"type I, since $\kappa<1$", r"type II, since $\lambda+\xi>100\,\mathrm{nm}$"],
  0,
  r"The Ginzburg-Landau parameter is $\kappa=\lambda/\xi=90/40=2.25$, which exceeds the critical "
  r"value $1/\sqrt2=0.707$, so the material is type II. The criterion is not arbitrary: it is exactly "
  r"the point at which the surface energy of a normal-superconducting interface changes sign. When "
  r"$\kappa>1/\sqrt2$ that energy is NEGATIVE, so the system gains energy by creating as much "
  r"interface as possible, and the field enters as a lattice of quantised vortices each carrying one "
  r"flux quantum $\Phi_0=h/2e=2.07\times10^{-15}\,\mathrm{Wb}$, producing the mixed state between "
  r"$H_{c1}$ and $H_{c2}$. Option B states a true fact about this material but attaches the wrong "
  r"conclusion, which makes it the most tempting distractor: $\lambda>\xi$ is indeed necessary, but "
  r"the threshold is $\lambda/\xi>0.707$ rather than simply $\lambda>\xi$, and a material with "
  r"$\kappa=0.8$ would be type II while failing a naive reading. Option D invents a criterion with no "
  r"basis, since only the RATIO is physically meaningful and no absolute length can determine the "
  r"type.",
  r"kappa = 90/40 = 2.25 > 1/sqrt2 = 0.7071 -> type II. Flux quantum h/2e = 2.068e-15 Wb. "
  r"Surface energy changes sign at kappa = 1/sqrt(2)."),

 ("magnetism", "curie-weiss-theta-sign",
  r"A magnetic material obeys the Curie-Weiss law $\chi=C/\left(T-\theta\right)$ with "
  r"$\theta=-150\,\mathrm{K}$. This indicates",
  [r"a ferromagnet with $T_c=150\,\mathrm{K}$", r"a diamagnet",
   r"an ideal paramagnet with no interactions",
   r"predominantly antiferromagnetic exchange interactions"],
  3,
  r"The sign of the Weiss constant $\theta$ reports the sign of the exchange interaction. A POSITIVE "
  r"$\theta$ indicates ferromagnetic coupling with $\theta\approx T_c$, while a NEGATIVE $\theta$ "
  r"indicates antiferromagnetic coupling, and $\theta=0$ recovers the ideal Curie law for "
  r"non-interacting moments, option C. Here $\theta=-150\,\mathrm{K}$ therefore signals "
  r"antiferromagnetic exchange. Option A is the trap of reading only the magnitude and ignoring the "
  r"minus sign - a single character that inverts the physics. Two refinements are worth carrying. "
  r"First, $\left|\theta\right|$ is NOT the Neel temperature: for an antiferromagnet the mean-field "
  r"relation is $\theta=-T_N$ only for the simplest two-sublattice case, and the measured ratio "
  r"$\left|\theta\right|/T_N$ commonly reaches five or more, with large values taken as a signature of "
  r"magnetic frustration. Second, the law describes the PARAMAGNETIC phase above the ordering "
  r"temperature; below it, $\chi$ no longer follows this form at all. A diamagnet, by contrast, has a "
  r"small negative and nearly temperature-independent susceptibility.",
  r"chi = C/(T-theta): theta>0 ferro (theta ~ Tc), theta<0 antiferro, theta=0 ideal Curie paramagnet. "
  r"|theta|/T_N > 1 indicates frustration. Diamagnetic chi < 0 and T-independent."),

 ("magnetism", "bloch-magnetization-law",
  r"The spontaneous magnetisation of a ferromagnet at low temperature falls off as",
  [r"$M\left(T\right)=M_0\left[1-aT^{2}\right]$", r"$M\left(T\right)=M_0\left[1-aT^{3}\right]$",
   r"$M\left(T\right)=M_0\left[1-aT^{3/2}\right]$",
   r"$M\left(T\right)=M_0\exp\left(-aT\right)$"],
  2,
  r"Thermal excitation of long-wavelength spin waves, or magnons, reduces the magnetisation. Magnons "
  r"in a ferromagnet have a QUADRATIC dispersion $\hbar\omega=Dk^{2}$, quite unlike the linear "
  r"dispersion of acoustic phonons, and counting thermally excited bosons with that dispersion in "
  r"three dimensions gives $\Delta M\propto T^{3/2}$ - the Bloch law, confirmed experimentally in iron, "
  r"nickel and cobalt. Option B is the trap: $T^{3}$ is the DEBYE phonon result, and it arises "
  r"precisely because phonons disperse linearly. Comparing the two exponents is the cleanest way to "
  r"see that the power law encodes the dispersion relation rather than the statistics, since both are "
  r"bosons obeying the same Bose-Einstein distribution. Option A, a $T^{2}$ law, describes the "
  r"magnetisation of a two-dimensional antiferromagnet and also appears in the electronic "
  r"contribution to resistivity from electron-electron scattering. Near $T_c$ the Bloch law fails "
  r"entirely and $M$ instead follows the critical form $\left(T_c-T\right)^{\beta}$ with "
  r"$\beta\approx0.36$ for the three-dimensional Heisenberg model.",
  r"Ferromagnetic magnon dispersion hbar*w = D k^2 (quadratic) -> Bloch T^(3/2) law. Phonons linear -> "
  r"Debye T^3. Near Tc: M ~ (Tc-T)^beta, beta = 0.36 (3D Heisenberg)."),
]

# ============================== ATOMIC & MOLECULAR ==============================
AM = [
 ("coupling-terms", "p2-term-symbols-hund",
  r"For the ground configuration $np^{2}$ (as in carbon), the Pauli-allowed terms are "
  r"${}^{1}S$, ${}^{1}D$ and ${}^{3}P$. Hund's rules place the ground state at",
  [r"${}^{3}P_{2}$", r"${}^{1}S_{0}$", r"${}^{3}P_{0}$", r"${}^{1}D_{2}$"],
  2,
  r"Hund's first rule selects maximum spin multiplicity, which picks ${}^{3}P$ over the two singlets. "
  r"The second rule selects maximum $L$ among terms of that multiplicity, but ${}^{3}P$ is the only "
  r"triplet here, so it is unopposed. The third rule fixes $J$: for a shell LESS than half filled the "
  r"lowest $J$ lies lowest, and $p^{2}$ holds two electrons in a shell of capacity six, so "
  r"$J_{\min}=\left|L-S\right|=0$ and the ground state is ${}^{3}P_{0}$. Option A is the trap, taking "
  r"the HIGHEST $J$ of the correct term; that would be right for a MORE than half-filled shell such as "
  r"oxygen's $p^{4}$, whose ground state is indeed ${}^{3}P_{2}$. The reversal happens because a "
  r"more-than-half-filled shell is better described by holes, which reverse the sign of the spin-orbit "
  r"coupling constant. A useful consistency check is the microstate count: the three terms carry "
  r"$1+5+9=15$ states, exactly $\binom{6}{2}=15$, confirming that no Pauli-allowed combination has "
  r"been missed and that the excluded terms such as ${}^{3}D$ are genuinely forbidden.",
  r"p^2 terms 1S,1D,3P; degeneracies 1+5+9 = 15 = C(6,2). Hund: max S -> 3P; less than half filled -> "
  r"J = |L-S| = 0 -> 3P0. Oxygen p^4 (more than half) -> 3P2."),

 ("fine-hyperfine", "hydrogen-fine-structure-scale",
  r"In hydrogen, the fine-structure splitting of a level scales with principal quantum number and "
  r"with nuclear charge as",
  [r"$Z^{2}/n^{2}$", r"$Z^{4}/n^{3}$", r"$Z^{2}/n^{3}$", r"$Z^{4}/n^{2}$"],
  1,
  r"The fine-structure correction is of order $\alpha^{2}$ relative to the gross structure, and "
  r"carrying the $Z$ and $n$ dependence through gives "
  r"$\Delta E_{\mathrm{fs}}\propto\dfrac{Z^{4}\alpha^{2}}{n^{3}}\,\mathrm{Ry}$. The $Z^{4}$ makes fine "
  r"structure a dramatically larger effect in heavy hydrogen-like ions, which is why it is barely "
  r"visible in hydrogen but dominant in highly charged ions, and the $n^{-3}$ makes it collapse "
  r"rapidly for excited states. Option A is the trap: $Z^{2}/n^{2}$ is the scaling of the GROSS "
  r"structure, the Bohr energy itself, and it is what a candidate reproduces who recalls the "
  r"hydrogenic energy formula rather than its relativistic correction. For hydrogen the numbers are "
  r"worth carrying: the $n=2$ splitting between $2P_{3/2}$ and $2P_{1/2}$ is $4.5\times10^{-5}\,"
  r"\mathrm{eV}$, about $10\,969\,\mathrm{MHz}$ or $0.365\,\mathrm{cm^{-1}}$. It should not be "
  r"confused with the Lamb shift, a QED effect of $1057\,\mathrm{MHz}$ that separates $2S_{1/2}$ from "
  r"$2P_{1/2}$, two states that fine structure alone leaves exactly degenerate.",
  r"E_fs ~ Z^4 alpha^2 / n^3 Ry. H n=2: 2P3/2-2P1/2 = 4.53e-5 eV = 10969 MHz = 0.365 cm^-1. "
  r"Gross structure Z^2/n^2. Lamb shift 1057 MHz is separate (QED)."),

 ("fine-hyperfine", "lande-g-anomalous-zeeman",
  r"The Lande $g$-factor for the ${}^{2}P_{3/2}$ level of an alkali atom is",
  [r"$2$", r"$1$", r"$4/3$", r"$2/3$"],
  2,
  r"The Lande formula is "
  r"$g_J=1+\dfrac{J\left(J+1\right)+S\left(S+1\right)-L\left(L+1\right)}{2J\left(J+1\right)}$. For "
  r"${}^{2}P_{3/2}$ we have $S=\tfrac12$, $L=1$, $J=\tfrac32$, giving "
  r"$g_J=1+\dfrac{3.75+0.75-2}{7.5}=1+\dfrac{2.5}{7.5}=\dfrac43$. Option A is the trap in two "
  r"different ways: it is the free-ELECTRON $g$-factor, and it is also the correct Lande value for any "
  r"${}^{2}S_{1/2}$ level, where $L=0$ and the moment is pure spin. Option D is the value for "
  r"${}^{2}P_{1/2}$, the other member of the same fine-structure doublet, so a candidate who computes "
  r"correctly but for the wrong $J$ lands there. These three numbers - $2$, $4/3$ and $2/3$ - govern "
  r"the sodium D lines and are worth memorising together: because the upper and lower levels have "
  r"DIFFERENT $g$ values, the Zeeman pattern is not the simple normal triplet but the anomalous "
  r"structure of four components for $D_1$ and six for $D_2$. It was precisely this failure of the "
  r"classical Lorentz picture that pointed to electron spin.",
  r"g(2P3/2) = 1 + (3.75+0.75-2)/7.5 = 4/3. g(2P1/2) = 2/3, g(2S1/2) = 2. Na D1 -> 4 components, "
  r"D2 -> 6 components (anomalous Zeeman)."),

 ("selection-rules", "e1-selection-parity",
  r"Which of the following electric-dipole transitions is STRICTLY forbidden?",
  [r"${}^{2}P_{1/2}\rightarrow{}^{2}S_{1/2}$", r"${}^{1}P_{1}\rightarrow{}^{1}S_{0}$",
   r"${}^{3}P_{1}\rightarrow{}^{3}S_{1}$", r"${}^{2}S_{1/2}\rightarrow{}^{2}S_{1/2}$"],
  3,
  r"Electric-dipole radiation requires a change of PARITY, and parity is $\left(-1\right)^{\ell}$ for "
  r"the active electron. A transition between two $S$ states leaves $\ell$ unchanged at zero, so "
  r"parity is unchanged and the matrix element vanishes identically; the rule $\Delta\ell=\pm1$ is "
  r"violated. Option A satisfies every rule, with $\Delta\ell=-1$, $\Delta J=0$ permitted because "
  r"$J\neq0$, and $\Delta S=0$. Option B likewise, with $\Delta J=-1$ and a parity change. Option C is "
  r"the most tempting distractor, since $\Delta J=0$ looks suspicious, but $\Delta J=0$ is forbidden "
  r"ONLY for $J=0\rightarrow J=0$; here $J=1\rightarrow1$ with $\Delta\ell=-1$, so the transition is "
  r"perfectly allowed and is in fact a common laser line. The distinction between 'this particular "
  r"$\Delta J=0$ is forbidden' and 'all $\Delta J=0$ are forbidden' is exactly what the question "
  r"tests. Note that an $S\rightarrow S$ transition is forbidden only for E1; it can proceed weakly by "
  r"two-photon emission, which is what makes the hydrogen $2S$ state metastable for about "
  r"$0.12\,\mathrm{s}$.",
  r"E1 rules: dl = +-1 (parity MUST change), dJ = 0,+-1 but NOT 0->0, dS = 0. S->S has dl=0 -> strictly "
  r"forbidden. 3P1->3S1 has dJ=0 with J=1 != 0 -> allowed. H 2S metastable lifetime 0.12 s (2-photon)."),

 ("fine-hyperfine", "hyperfine-splitting-scaling",
  r"Hyperfine splitting is smaller than fine structure by a factor of order",
  [r"$\alpha^{2}\approx5\times10^{-5}$", r"$\alpha\approx1/137$",
   r"$m_e/M_p\approx1/1836$", r"$\left(m_e/M_p\right)^{2}$"],
  2,
  r"Fine structure arises from the coupling of the electron's spin to its own orbital motion, so it "
  r"scales with the electron magnetic moment $\mu_B=e\hbar/2m_e$. Hyperfine structure comes from the "
  r"coupling to the NUCLEAR moment, which scales with the nuclear magneton "
  r"$\mu_N=e\hbar/2M_p$. The ratio of the two moments, and hence of the two splittings, is therefore "
  r"$m_e/M_p\approx1/1836$. Option A is the trap: $\alpha^{2}$ is the factor by which FINE structure "
  r"is smaller than the GROSS structure, a different step in the same hierarchy, and the question is "
  r"testing whether the ladder is understood rather than memorised piecemeal. The hierarchy runs "
  r"gross structure of order $10\,\mathrm{eV}$, fine structure smaller by $\alpha^{2}$ at "
  r"$10^{-4}\,\mathrm{eV}$, and hyperfine smaller again by $m_e/M_p$ at $10^{-7}\,\mathrm{eV}$. The "
  r"most celebrated consequence is the ground-state hyperfine transition of hydrogen at "
  r"$1420.4\,\mathrm{MHz}$, the $21\,\mathrm{cm}$ line, whose $5.9\times10^{-6}\,\mathrm{eV}$ energy "
  r"maps neutral hydrogen throughout the galaxy and reveals the flat rotation curves that argued for "
  r"dark matter.",
  r"Fine/gross ~ alpha^2 = 5.3e-5. Hyperfine/fine ~ mu_N/mu_B = m_e/M_p = 1/1836. "
  r"21 cm: 1420.4058 MHz = 5.87e-6 eV, wavelength 21.106 cm."),

 ("mol-spectra", "rigid-rotor-line-spacing",
  r"The pure rotational spectrum of a rigid diatomic molecule consists of lines at "
  r"$\tilde{\nu}=2B\left(J+1\right)$. Carbon monoxide shows adjacent lines separated by "
  r"$3.845\,\mathrm{cm^{-1}}$. Its rotational constant $B$ is",
  [r"$3.845\,\mathrm{cm^{-1}}$", r"$1.922\,\mathrm{cm^{-1}}$", r"$7.690\,\mathrm{cm^{-1}}$",
   r"$0.961\,\mathrm{cm^{-1}}$"],
  1,
  r"Successive transitions $J\rightarrow J+1$ occur at $2B$, $4B$, $6B$ and so on, so the SPACING "
  r"between adjacent lines is $2B$, not $B$. Hence $B=3.845/2=1.922\,\mathrm{cm^{-1}}$, the accepted "
  r"value for carbon monoxide. Option A is the trap of identifying the observed spacing directly with "
  r"$B$, and it is the most common error in rotational spectroscopy precisely because the spectrum "
  r"looks like a uniform comb whose period invites that reading. From $B$ one extracts real structural "
  r"information: $B=\dfrac{h}{8\pi^{2}cI}$ gives the moment of inertia and hence the bond length, "
  r"$113\,\mathrm{pm}$ for carbon monoxide, which is how microwave spectroscopy became the most "
  r"precise method for determining molecular geometry. Two refinements matter in practice. "
  r"Centrifugal distortion adds a small $-4D_JJ^{3}$ term that makes the spacing shrink slowly at high "
  r"$J$, and a homonuclear molecule such as $\mathrm{N_2}$ has no permanent dipole and therefore no "
  r"pure rotational spectrum at all.",
  r"Lines at 2B(J+1) -> spacing 2B = 3.845 cm^-1 -> B = 1.9225 cm^-1 (CO literature value). "
  r"Bond length 112.8 pm. Homonuclear molecules: no pure rotational spectrum."),

 ("mol-spectra", "anharmonic-zero-point",
  r"For an anharmonic diatomic oscillator with "
  r"$G\left(v\right)=\omega_e\left(v+\tfrac12\right)-\omega_ex_e\left(v+\tfrac12\right)^{2}$, the "
  r"observed fundamental transition $v=0\rightarrow1$ occurs at",
  [r"$\omega_e-2\omega_ex_e$", r"$\omega_e$", r"$\omega_e-\omega_ex_e$",
   r"$\omega_e+2\omega_ex_e$"],
  0,
  r"Evaluating the term values, $G\left(0\right)=\tfrac12\omega_e-\tfrac14\omega_ex_e$ and "
  r"$G\left(1\right)=\tfrac32\omega_e-\tfrac94\omega_ex_e$. Subtracting gives "
  r"$\Delta G=\omega_e-2\omega_ex_e$. Option B is the trap: $\omega_e$ is the HARMONIC frequency, a "
  r"parameter of the fitted potential that is never directly observed, since every real transition "
  r"carries an anharmonic correction. The distinction matters because $\omega_e$ is what appears in "
  r"$\sqrt{k/\mu}$ and therefore what yields the force constant. The general expression for the "
  r"$v\rightarrow v+1$ interval is $\omega_e-2\omega_ex_e\left(v+1\right)$, so successive intervals "
  r"CONVERGE as $v$ rises; extrapolating them to zero is the Birge-Sponer method for estimating the "
  r"dissociation energy. Anharmonicity is also what makes overtones weakly allowed: for a strictly "
  r"harmonic oscillator only $\Delta v=\pm1$ is permitted, whereas real molecules show "
  r"$\Delta v=2,3,\ldots$ at rapidly decreasing intensity. Note too that $D_0=D_e-G\left(0\right)$, "
  r"since the zero-point energy is never available for dissociation.",
  r"G(0) = we/2 - wexe/4; G(1) = 3we/2 - 9wexe/4; difference = we - 2wexe. General v->v+1: "
  r"we - 2wexe(v+1). ZPE = we/2 - wexe/4. D0 = De - G(0)."),

 ("laser", "laser-three-vs-four-level",
  r"A four-level laser reaches threshold at a much lower pump rate than a three-level laser "
  r"principally because",
  [r"its upper laser level has a longer lifetime",
   r"its lower laser level is essentially empty at thermal equilibrium",
   r"it emits at a longer wavelength", r"it requires no population inversion at all"],
  1,
  r"In a three-level laser the lower laser level IS the ground state, so more than half of all the "
  r"active ions must be pumped out of it before inversion is achieved - a very costly requirement, "
  r"which is why ruby needs intense flash pumping. In a four-level scheme the lower laser level sits "
  r"well above the ground state, typically by many times $k_BT$, so its thermal population is "
  r"negligible and ANY population placed in the upper level constitutes an inversion. Threshold is "
  r"correspondingly small. Option D is the trap and is simply false: a four-level laser still requires "
  r"inversion, it merely achieves it far more easily; genuine inversionless lasing is an exotic "
  r"coherence phenomenon and not what distinguishes these two designs. Option A confuses a helpful "
  r"secondary condition with the defining one - a metastable upper level is needed in BOTH schemes, "
  r"and ruby's upper level is in fact long-lived at about $3\,\mathrm{ms}$. The four-level design also "
  r"requires the lower level to depopulate rapidly to the ground state, otherwise it bottlenecks. "
  r"Neodymium-YAG is the standard example, with its lower level roughly $2000\,\mathrm{cm^{-1}}$ above "
  r"the ground state.",
  r"3-level: lower laser level = ground state -> need >50% pumped. 4-level: lower level >> kT above "
  r"ground (Nd:YAG ~2000 cm^-1 vs kT=208 cm^-1 at 300K) -> thermal population negligible. "
  r"Inversion still required."),

 ("laser", "einstein-coefficient-ratio",
  r"The ratio of Einstein coefficients is $A/B=8\pi h\nu^{3}/c^{3}$. This explains why",
  [r"stimulated emission dominates spontaneous emission at optical frequencies",
   r"population inversion is impossible at microwave frequencies",
   r"spontaneous emission is negligible at microwave frequencies but dominant in the optical",
   r"the ratio is independent of frequency for blackbody radiation"],
  2,
  r"Because $A/B$ grows as $\nu^{3}$, spontaneous emission becomes overwhelmingly more probable "
  r"relative to stimulated emission as frequency rises. In the microwave region it is utterly "
  r"negligible, which is why the MASER was demonstrated in 1954, seven years before the laser: "
  r"maintaining an inversion is far easier when the upper level does not spontaneously empty itself. "
  r"At optical frequencies, some $10^{15}$ times higher, the ratio is larger by roughly $10^{15}$, so "
  r"spontaneous emission dominates and an optical laser must overcome it with a resonant cavity and "
  r"strong pumping. Option A inverts the conclusion, and its plausibility rests on the fact that "
  r"inside an operating laser stimulated emission does prevail - but only because the cavity photon "
  r"density is enormous, not because of the $A/B$ ratio itself. Option B is false, since masers work "
  r"precisely by inverting a microwave transition. The same $\nu^{3}$ factor sets the fundamental "
  r"linewidth floor of a laser, through spontaneous emission into the lasing mode, and it is why "
  r"X-ray lasers are so difficult to build.",
  r"A/B = 8 pi h nu^3/c^3 = 7.73e-14 J s /m^3 at 500 THz. Scales as nu^3, so 1e15 larger in optical than "
  r"microwave. Maser (1954) preceded laser (1960) for this reason."),

 ("nmr-esr", "nmr-larmor-frequency",
  r"The proton gyromagnetic ratio is $\gamma/2\pi=42.58\,\mathrm{MHz\,T^{-1}}$. A spectrometer "
  r"described as a '$500\,\mathrm{MHz}$ instrument' has a magnetic field of about",
  [r"$0.085\,\mathrm{T}$", r"$1.5\,\mathrm{T}$", r"$500\,\mathrm{T}$", r"$11.7\,\mathrm{T}$"],
  3,
  r"NMR spectrometers are named by their PROTON resonance frequency, so "
  r"$B=\dfrac{500}{42.58}=11.7\,\mathrm{T}$. This is a large but entirely achievable "
  r"superconducting-magnet field; the highest commercial instruments today reach around "
  r"$28\,\mathrm{T}$, corresponding to $1.2\,\mathrm{GHz}$. Option A is the trap of inverting the "
  r"relation, computing $42.58/500$ instead of $500/42.58$, and it can be rejected immediately by the "
  r"sanity check that $42.58\,\mathrm{MHz}$ corresponds to $1\,\mathrm{T}$, so $500\,\mathrm{MHz}$ "
  r"must need somewhat more than ten tesla. Option B is the field of a typical clinical MRI scanner, "
  r"which resonates protons at $63.9\,\mathrm{MHz}$ - a useful benchmark, and a reminder that MRI and "
  r"NMR are the same physics at different field strengths. Higher fields are pursued because both "
  r"sensitivity and chemical-shift dispersion improve with $B$: the shift in hertz is proportional to "
  r"the field, so crowded spectra separate. The nuclear moment is small, which is why the fields must "
  r"be so large and why NMR is an intrinsically insensitive technique.",
  r"B = 500/42.577 = 11.74 T. At 1.5 T (MRI) proton resonates at 63.87 MHz. Highest commercial "
  r"1.2 GHz = 28.2 T."),

 ("nmr-esr", "esr-nmr-ratio",
  r"In the same magnetic field, the ESR resonance frequency of a free electron exceeds the NMR "
  r"frequency of a proton by a factor of about",
  [r"$658$", r"$1836$", r"$2$", r"$137$"],
  0,
  r"Both resonances occur at $\nu=g\mu B/h$, so the ratio is set by the magnetic moments. The "
  r"electron's gyromagnetic ratio is $28.02\,\mathrm{GHz\,T^{-1}}$ and the proton's is "
  r"$42.58\,\mathrm{MHz\,T^{-1}}$, giving a ratio of $658$. Option B is the trap and a very tempting "
  r"one: $1836$ is the proton-to-electron MASS ratio, and one might expect the moments to scale "
  r"exactly inversely with mass. They nearly do - but not quite, because the proton's $g$-factor is "
  r"$5.586$ rather than the Dirac value of $2$, reflecting its composite quark structure. The correct "
  r"ratio is $\dfrac{1836\times2}{5.586}=658$, so the discrepancy from $1836$ is itself evidence that "
  r"the proton is not elementary. In practice this means ESR is performed in the microwave region, "
  r"typically $9.5\,\mathrm{GHz}$ at $0.34\,\mathrm{T}$ for X-band, while NMR at the same field sits "
  r"at radio frequencies near $14\,\mathrm{MHz}$. ESR is also far more sensitive, by roughly this same "
  r"factor cubed in favourable circumstances, since both the Boltzmann population difference and the "
  r"induced signal grow with the moment.",
  r"gamma_e/2pi = 28.0250 GHz/T; gamma_p/2pi = 42.5775 MHz/T; ratio = 658.2. Not 1836 because g_p = 5.586 "
  r"not 2: (1836*2)/5.586 = 657.2. X-band ESR 9.5 GHz at 0.34 T."),

 ("selection-rules", "stern-gerlach-spin-evidence",
  r"The Stern-Gerlach experiment sent silver atoms through an inhomogeneous field and observed TWO "
  r"beams. The significance of the number two is that",
  [r"it confirmed the orbital angular momentum $\ell=1$ of the valence electron",
   r"it showed that the silver atom has two valence electrons",
   r"it demonstrated an angular momentum with half-integer quantum number",
   r"it verified the Bohr model's prediction of quantised orbits"],
  2,
  r"Space quantisation of an orbital angular momentum $\ell$ always yields $2\ell+1$ components, "
  r"which is an ODD number for any integer $\ell$. Observing exactly two beams is therefore impossible "
  r"for any purely orbital moment and requires $2j+1=2$, that is $j=\tfrac12$: a half-integer angular "
  r"momentum, which is spin. Silver's ground configuration ends in a single $5s$ electron, so "
  r"$L=0$ and the entire moment is that electron's spin, making the result especially clean. Option A "
  r"is the trap, and it fails on its own terms since $\ell=1$ would give THREE beams; it also "
  r"misidentifies the silver ground state, which is ${}^{2}S_{1/2}$. There is a genuine historical "
  r"irony worth knowing: the 1922 experiment was designed to test the Bohr-Sommerfeld model, option D, "
  r"and its two beams were initially read as confirming that theory, since Bohr's model also "
  r"predicted two orientations for $\ell=1$ by excluding $m=0$. Electron spin was not proposed until "
  r"1925, so the experiment gave the right answer for what turned out to be the wrong reason.",
  r"Orbital gives 2l+1 = odd number of beams. Two beams -> 2j+1 = 2 -> j = 1/2 (half-integer, spin). "
  r"Ag ground state 5s^1 -> 2S1/2, L=0. Experiment 1922; spin proposed 1925."),
]

build("solidstate", "SS", "APEX FORGE I - Absences, Zone Boundaries, Degeneracy & Order Parameters",
      SS, "ACBADBCBDCDA")
build("atomic", "AM", "APEX FORGE I - Term Symbols, Selection Rules, Anharmonicity & Resonance",
      AM, "DBDCACADBCAB")

SNIP = {"solidstate": "SS", "atomic": "AM"}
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
    print("%-11s %-4s snippet %6d bytes | keys %s | spread %s | subs %d"
          % (lane, code, n, letters, counts, nsub))
