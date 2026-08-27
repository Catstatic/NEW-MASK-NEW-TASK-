#!/usr/bin/env python3
# TOPICFORGE APEX TIER  ->  drills lane: CROSS-LANE CAPSTONE
# 18 questions, 2 from each of the 9 subject lanes, 60 min, max 90.
# Emits diff:"forge" (displayed APEX, scored +5 / -1.25).
# Harness generalised from the 12-Q single-lane builders: variable length,
# tolerant key spread (max-min <= 1), plus a lane-coverage assertion.
import json
import re

LANES = {}
PERMS = {}
PERMS[("CAP", 2)] = "BACD"
PERMS[("CAP", 4)] = "ADCB"
PERMS[("CAP", 5)] = "ABDC"
PERMS[("CAP", 6)] = "DBCA"
PERMS[("CAP", 7)] = "BACD"
PERMS[("CAP", 8)] = "ACBD"
PERMS[("CAP", 9)] = "ADCB"
PERMS[("CAP", 10)] = "DBCA"
PERMS[("CAP", 12)] = "BACD"
PERMS[("CAP", 13)] = "ACBD"
PERMS[("CAP", 14)] = "BACD"
PERMS[("CAP", 15)] = "BACD"
PERMS[("CAP", 17)] = "DBCA"
PERMS[("CAP", 18)] = "BACD"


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


def build(lane, code, title, items, keyplan, minutes, expect_lanes):
    P = []
    for (sub, concept, q, o, a, sol, vfy) in items:
        o, a, sol = permute(code, len(P) + 1, o, a, sol)
        P.append({
            "id": "TF-%s-A1-Q%02d" % (code, len(P) + 1),
            "sub": sub, "concept": concept, "diff": "forge",
            "q": q, "o": o, "a": a, "sol": sol, "vfy": vfy,
        })
    N = len(P)
    assert N == len(keyplan), (lane, N, len(keyplan))
    letters = "".join("ABCD"[p["a"]] for p in P)
    assert letters == keyplan, (lane, letters, keyplan)
    counts = {c: letters.count(c) for c in "ABCD"}
    # spread: as flat as the length allows
    assert max(counts.values()) - min(counts.values()) <= 1, (lane, counts)
    assert all(letters[i] != letters[i + 1] for i in range(N - 1)), lane + " adjacent repeat"
    for p_ in (2, 3, 4):
        assert not all(letters[i] == letters[i % p_] for i in range(p_, N)), \
            "%s period-%d cycle" % (lane, p_)
    for c in "ABCD":
        pos = [i for i, ch in enumerate(letters) if ch == c]
        assert len(set(i % 4 for i in pos)) > 1, (lane, c, "single residue class")
        d = [pos[k + 1] - pos[k] for k in range(len(pos) - 1)]
        assert len(set(d)) > 1, (lane, c, "arithmetic spacing")
    assert letters[:N // 2] != letters[N // 2:], lane + " half repeat"
    # every subject lane represented, evenly
    seen = {}
    for p in P:
        seen[p["sub"]] = seen.get(p["sub"], 0) + 1
    assert set(seen) == set(expect_lanes), (lane, sorted(seen), sorted(expect_lanes))
    assert set(seen.values()) == {N // len(expect_lanes)}, (lane, seen)
    concepts = [p["concept"] for p in P]
    assert len(set(concepts)) == N, (lane, "duplicate concept slug")
    for p in P:
        assert len(p["o"]) == 4 and len(set(p["o"])) == 4, p["id"]
        assert 0 <= p["a"] <= 3
        assert len(p["sol"]) >= 400, (p["id"], len(p["sol"]))
        assert p["vfy"] and "PLACEHOLDER" not in p["vfy"], p["id"]
        blob = p["q"] + p["sol"] + "".join(p["o"])
        assert blob.count("$") % 2 == 0, p["id"]
        assert not re.search(r"[\t\b\f\v\r]", blob), p["id"]
        me = "ABCD"[p["a"]]
        for m in re.findall(r"[Oo]ption ([A-D])", p["sol"]):
            assert m != me, (p["id"], "sol names correct letter", me)
    mock = {
        "id": "TF-%s-A1" % code, "lane": lane, "title": title,
        "focus": sorted({p["sub"] for p in P}), "minutes": minutes,
        "maxScore": N * 5.0, "tier": "forge", "problems": P,
    }
    LANES[lane] = (code, mock, letters, counts)
    return mock


CAP = [
 # ---------------- QUANTUM ----------------
 ("quantum", "infinite-well-position-variance",
  r"For the ground state of a particle in an infinite square well of width $a$, the expectation value "
  r"$\left\langle x^{2}\right\rangle$ is",
  [r"$\dfrac{a^{2}}{3}$", r"$\dfrac{a^{2}}{4}$", r"$\dfrac{a^{2}}{12}$",
   r"$a^{2}\left(\dfrac{1}{3}-\dfrac{1}{2\pi^{2}}\right)$"],
  3,
  r"With $\psi_1=\sqrt{2/a}\sin\left(\pi x/a\right)$, direct integration gives "
  r"$\left\langle x^{2}\right\rangle=a^{2}\left(\tfrac13-\dfrac{1}{2\pi^{2}n^{2}}\right)$, which "
  r"sympy confirms; for $n=1$ this is $0.2827a^{2}$. Option A is the trap and it is the CLASSICAL "
  r"result: a particle bouncing uniformly between the walls has probability density $1/a$, giving "
  r"$\left\langle x^{2}\right\rangle=a^{2}/3$. The quantum ground state sits slightly below that "
  r"because the sine profile concentrates probability near the centre and suppresses it at the walls, "
  r"and the correspondence principle is visible in the formula - as $n\rightarrow\infty$ the "
  r"correction term dies and the classical value is recovered exactly. Option B is "
  r"$\left\langle x\right\rangle^{2}=\left(a/2\right)^{2}$, which is a different quantity; "
  r"subtracting it gives the variance $\sigma_x^{2}=a^{2}\left(\tfrac{1}{12}-\dfrac{1}{2\pi^{2}}"
  r"\right)=0.0327a^{2}$, and that positive value is a useful check that the two have not been "
  r"transposed.",
  r"<x^2> = a^2(1/3 - 1/(2 pi^2 n^2)); n=1 -> 0.282673 a^2, verified in sympy. Classical uniform "
  r"density gives a^2/3 = 0.3333. <x>^2 = a^2/4. Variance = 0.03267 a^2 > 0."),

 ("quantum", "virial-hydrogen-kinetic-energy",
  r"A hydrogen atom is in the $n=2$ level, where the total energy is $-3.40\,\mathrm{eV}$. The "
  r"expectation value of the KINETIC energy is",
  [r"$+3.40\,\mathrm{eV}$", r"$-3.40\,\mathrm{eV}$", r"$+6.80\,\mathrm{eV}$", r"$-6.80\,\mathrm{eV}$"],
  0,
  r"The virial theorem for a Coulomb potential, where $V\propto r^{-1}$, gives "
  r"$2\left\langle T\right\rangle=-\left\langle V\right\rangle$, and combining this with "
  r"$E=\left\langle T\right\rangle+\left\langle V\right\rangle$ yields "
  r"$\left\langle T\right\rangle=-E$ and $\left\langle V\right\rangle=2E$. So "
  r"$\left\langle T\right\rangle=+3.40\,\mathrm{eV}$ and "
  r"$\left\langle V\right\rangle=-6.80\,\mathrm{eV}$. Option B is the trap of copying the total "
  r"energy's sign, but kinetic energy is a positive-definite quantity and can never be negative - "
  r"that alone eliminates two of the four options before any theorem is invoked. Option C is the "
  r"magnitude of $\left\langle V\right\rangle$, the right number attached to the wrong quantity. The "
  r"relation $\left\langle T\right\rangle=-E$ is worth carrying because it converts any bound-state "
  r"energy directly into a kinetic energy and hence an rms speed, and it is the basis of the estimate "
  r"that the ground-state electron moves at roughly $\alpha c$, about $1/137$ of light speed, which "
  r"is precisely why relativistic corrections to hydrogen enter at order $\alpha^{2}$.",
  r"Virial for V ~ 1/r: 2<T> = -<V>, E = <T>+<V> -> <T> = -E = +3.40 eV, <V> = 2E = -6.80 eV. "
  r"<T> is positive-definite. v/c ~ alpha = 1/137 in ground state."),

 # ---------------- EM THEORY ----------------
 ("emtheory", "poynting-flux-into-resistor",
  r"A cylindrical resistor of radius $A$ and length $L$ carries a steady current $I$ and has "
  r"resistance $R$. Integrating the Poynting vector over its curved surface gives a net power flow",
  [r"of $I^{2}R$ radially OUTWARD", r"of zero, since the fields are static",
   r"of $I^{2}R$ radially INWARD", r"of $IV/2$ inward"],
  2,
  r"Just outside the surface the electric field is axial with magnitude $E=IR/L$, and the magnetic "
  r"field is azimuthal with $H=I/2\pi A$. The Poynting vector $\mathbf{S}=\mathbf{E}\times\mathbf{H}$ "
  r"therefore points radially INWARD, and its magnitude times the curved area "
  r"$2\pi AL$ gives exactly $I^{2}R$, as sympy confirms symbolically. Option A is the trap of "
  r"assigning the wrong sign to the cross product, and the physical reading settles it: the resistor "
  r"DISSIPATES energy, so energy must flow into it, not out. Option B misapplies the idea that static "
  r"fields carry no energy flow - the fields here are indeed time-independent, but $\mathbf{S}$ is "
  r"non-zero whenever $\mathbf{E}$ and $\mathbf{H}$ are simultaneously present and non-parallel. The "
  r"result is conceptually striking and worth internalising: in the field picture the energy "
  r"dissipated as heat does NOT travel along the wire with the current, it flows in radially through "
  r"the sides from the surrounding field. The same analysis applied to a capacitor shows energy "
  r"entering through the rim as it charges.",
  r"E = IR/L (axial), H = I/(2 pi A) (azimuthal), S = EH inward. S * 2 pi A L = I^2 R exactly "
  r"(sympy). Energy enters radially, not along the wire."),

 ("emtheory", "plane-wave-intensity-amplitude",
  r"A plane electromagnetic wave in vacuum has peak electric field "
  r"$E_0=1000\,\mathrm{V\,m^{-1}}$. Its time-averaged intensity is closest to",
  [r"$2654\,\mathrm{W\,m^{-2}}$", r"$1327\,\mathrm{W\,m^{-2}}$", r"$3.34\,\mathrm{W\,m^{-2}}$",
   r"$663\,\mathrm{W\,m^{-2}}$"],
  1,
  r"The time-averaged Poynting magnitude is "
  r"$\left\langle S\right\rangle=\tfrac12\epsilon_0cE_0^{2}=\tfrac12\times8.854\times10^{-12}"
  r"\times3\times10^{8}\times10^{6}=1327\,\mathrm{W\,m^{-2}}$. Option A is the trap of omitting the "
  r"factor $\tfrac12$ that comes from time-averaging $\cos^{2}$ over a cycle, and it is the single "
  r"most common slip in radiometry; equivalently one may use RMS fields, "
  r"$\left\langle S\right\rangle=\epsilon_0cE_{\mathrm{rms}}^{2}$, but mixing peak values into the "
  r"RMS formula double-counts the factor. Option D halves the correct answer again. The magnitude is "
  r"worth a sanity check against a familiar benchmark: the solar constant is about "
  r"$1361\,\mathrm{W\,m^{-2}}$, so a peak field of one kilovolt per metre is very nearly the field "
  r"strength of full sunlight at the top of the atmosphere - a coincidence worth remembering, since "
  r"it anchors the otherwise abstract conversion between field amplitude and irradiance. The "
  r"corresponding magnetic amplitude is $B_0=E_0/c=3.34\,\mathrm{\mu T}$, which option C quotes with "
  r"the wrong units entirely.",
  r"<S> = 0.5 eps0 c E0^2 = 0.5*8.8542e-12*2.998e8*1e6 = 1327.2 W/m^2. Without the 1/2: 2654. "
  r"B0 = E0/c = 3.336 uT. Solar constant 1361 W/m^2."),

 # ---------------- CLASSICAL ----------------
 ("classical", "foucault-pendulum-latitude",
  r"A Foucault pendulum precesses with period $T=24/\sin\lambda$ hours at latitude $\lambda$. At "
  r"$45^\circ$ latitude the plane of oscillation completes one full rotation in about",
  [r"$24\,\mathrm{h}$", r"$12\,\mathrm{h}$", r"$16.97\,\mathrm{h}$", r"$33.94\,\mathrm{h}$"],
  3,
  r"Substituting, $T=24/\sin45^\circ=24/0.7071=33.94\,\mathrm{h}$, so the precession takes about a "
  r"day and a half. Option A is the trap of assuming the pendulum simply tracks the Earth's rotation; "
  r"that is true only at the POLES, where $\sin\lambda=1$ and the plane stays fixed relative to the "
  r"stars while the Earth turns beneath it in $24$ hours. At intermediate latitudes only the "
  r"component of the Earth's angular velocity along the LOCAL VERTICAL, namely $\Omega\sin\lambda$, "
  r"drives the precession, which is why the period lengthens away from the pole and diverges at the "
  r"equator, where a Foucault pendulum does not precess at all. Option C is the result of using "
  r"$24\sin\lambda$ instead of dividing, an inversion that would wrongly make the precession FASTER "
  r"at lower latitude. The effect is a direct manifestation of the Coriolis force in a rotating frame "
  r"and was the first laboratory demonstration of the Earth's rotation, performed by Foucault in the "
  r"Paris Pantheon in 1851.",
  r"T = 24/sin(45) = 24/0.70711 = 33.941 h. At poles 24 h; at equator infinite (no precession). "
  r"24*sin(45) = 16.97 is the inverted trap."),

 ("classical", "reduced-mass-two-body",
  r"For the HCl molecule with $m_{\mathrm{H}}=1.008\,\mathrm{u}$ and "
  r"$m_{\mathrm{Cl}}=34.969\,\mathrm{u}$, the reduced mass is closest to",
  [r"$0.980\,\mathrm{u}$", r"$17.99\,\mathrm{u}$", r"$1.008\,\mathrm{u}$", r"$35.98\,\mathrm{u}$"],
  0,
  r"The reduced mass is $\mu=\dfrac{m_1m_2}{m_1+m_2}=\dfrac{1.008\times34.969}{35.977}"
  r"=0.9798\,\mathrm{u}$. Option C is the trap and it is a very close call numerically, differing "
  r"from the true answer by under three percent - but $\mu\approx m_{\mathrm{light}}$ is only an "
  r"approximation, and in vibrational spectroscopy that near-three-percent gap shifts a computed "
  r"frequency by about $1.4\%$, since $\nu\propto\mu^{-1/2}$, far larger than experimental "
  r"resolution. The general lesson is that "
  r"$\mu$ is always slightly SMALLER than the lighter mass, approaching it only when the mass ratio "
  r"becomes extreme, as for a hydrogen atom where the electron-proton reduced mass differs from the "
  r"electron mass by one part in $1836$ - a shift nonetheless large enough to be visible in the "
  r"hydrogen-deuterium isotope splitting. Option B is the ARITHMETIC mean, and option D the sum. The "
  r"reduced mass is what converts any two-body central-force problem into an equivalent one-body "
  r"problem, and it is the mass that appears in both the rotational constant and the vibrational "
  r"frequency of a diatomic.",
  r"mu = 1.008*34.969/35.977 = 0.97976 u. Always less than the lighter mass (1.008). "
  r"Arithmetic mean 17.99; sum 35.98. H-atom: mu/m_e differs by 1/1836."),

 # ---------------- THERMO ----------------
 ("thermo", "entropy-of-universe-real-engine",
  r"An engine absorbs $200\,\mathrm{J}$ from a reservoir at $500\,\mathrm{K}$, rejects "
  r"$140\,\mathrm{J}$ to one at $300\,\mathrm{K}$, and does $60\,\mathrm{J}$ of work. The entropy "
  r"change of the UNIVERSE per cycle is",
  [r"$-0.067\,\mathrm{J\,K^{-1}}$", r"$0.067\,\mathrm{J\,K^{-1}}$", r"$0$",
   r"$0.867\,\mathrm{J\,K^{-1}}$"],
  1,
  r"The engine returns to its initial state each cycle, so its own entropy change is zero and only "
  r"the reservoirs matter: $\Delta S=-\dfrac{200}{500}+\dfrac{140}{300}=-0.400+0.467"
  r"=+0.067\,\mathrm{J\,K^{-1}}$. The positive sign confirms an irreversible engine, consistent with "
  r"its efficiency of $60/200=30\%$ falling short of the Carnot limit $1-300/500=40\%$. Option C is "
  r"the trap of assuming that any cyclic process conserves entropy overall; that holds only for a "
  r"REVERSIBLE cycle, and it is worth checking which case applies before writing zero. Option A gets "
  r"the magnitude right with the sign reversed, which would violate the second law outright - a "
  r"negative entropy change for the universe is impossible, so that option can be discarded on "
  r"principle without any arithmetic. A useful cross-check is that a reversible engine between these "
  r"reservoirs absorbing $200\,\mathrm{J}$ would reject exactly $120\,\mathrm{J}$, and substituting "
  r"that value indeed returns $\Delta S=0$.",
  r"dS = -200/500 + 140/300 = -0.4 + 0.46667 = +0.06667 J/K > 0 (irreversible). "
  r"eta = 60/200 = 0.30 < Carnot 0.40. Reversible would reject 120 J and give dS = 0."),

 ("thermo", "carnot-limit-consistency-check",
  r"A claim is made for an engine operating between $500\,\mathrm{K}$ and $300\,\mathrm{K}$ with an "
  r"efficiency of $45\%$. This engine is",
  [r"possible, but only with an ideal gas as working substance",
   r"possible, since $45\%<100\%$",
   r"impossible, since it exceeds the Carnot efficiency of $40\%$",
   r"possible only if it runs irreversibly"],
  2,
  r"The Carnot efficiency is $\eta_{\max}=1-T_C/T_H=1-300/500=0.40$, an absolute ceiling for ANY "
  r"engine operating between these two reservoirs regardless of working substance or design. A "
  r"claimed $45\%$ therefore violates the second law. Option A is the trap of supposing the limit "
  r"depends on the working fluid - the whole force of Carnot's theorem is that it does not, since any "
  r"substance-dependent advantage could be exploited by running one engine forward and another "
  r"backward to extract work from a single reservoir. Option D inverts the logic: irreversibility "
  r"only ever LOWERS efficiency, never raises it, and the Carnot bound is attained solely in the "
  r"reversible limit. This kind of consistency check is the single most valuable habit in "
  r"thermodynamics, because it takes one subtraction and immediately settles claims that would "
  r"otherwise demand a detailed cycle analysis. Note the temperatures must be ABSOLUTE for the "
  r"formula to hold; using Celsius here would give a meaningless answer.",
  r"eta_Carnot = 1 - 300/500 = 0.40. Claimed 0.45 > 0.40 -> violates second law. Independent of "
  r"working substance (Carnot's theorem). Irreversibility only reduces efficiency."),

 # ---------------- SOLID STATE ----------------
 ("solidstate", "wiedemann-franz-lorenz-number",
  r"The Wiedemann-Franz law states that $\kappa/\sigma T$ is a universal constant $L$ for metals. "
  r"Its theoretical value is closest to",
  [r"$1.38\times10^{-23}\,\mathrm{W\,\Omega\,K^{-2}}$",
   r"$2.44\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}}$",
   r"$2.44\times10^{-4}\,\mathrm{W\,\Omega\,K^{-2}}$",
   r"$7.43\times10^{-9}\,\mathrm{W\,\Omega\,K^{-2}}$"],
  1,
  r"The Sommerfeld result is $L=\dfrac{\pi^{2}}{3}\left(\dfrac{k_B}{e}\right)^{2}"
  r"=2.44\times10^{-8}\,\mathrm{W\,\Omega\,K^{-2}}$, which numerical evaluation confirms. The law "
  r"holds because the SAME degenerate electron gas carries both charge and heat, so the scattering "
  r"time cancels between the two conductivities and the ratio depends only on fundamental constants. "
  r"Option A is the trap of quoting Boltzmann's constant itself, which appears in the formula but is "
  r"not the answer and carries entirely different units. The law works remarkably well for good "
  r"metals near room temperature, typically within a few percent for copper, silver and gold, and its "
  r"FAILURES are equally informative: at intermediate temperatures inelastic small-angle phonon "
  r"scattering degrades thermal current more effectively than electrical current, pushing $L$ below "
  r"the Sommerfeld value, while in strongly correlated systems large violations signal that charge "
  r"and heat are not carried by the same quasiparticles at all. Option D drops the prefactor "
  r"$\pi^{2}/3\approx3.29$ and quotes the bare square $\left(k_B/e\right)^{2}=7.43\times10^{-9}$.",
  r"L = (pi^2/3)(k/e)^2 = (pi^2/3)(8.617e-5)^2 = 2.443e-8 W ohm/K^2. k_B = 1.381e-23 J/K (different "
  r"quantity). Bare (k/e)^2 = 7.425e-9 (pi^2/3 dropped). Mantissa-right/exponent-wrong 2.44e-4."),

 ("solidstate", "binding-energy-curve-fission-fusion",
  r"The binding energy per nucleon curve peaks near $A\approx56$ at about "
  r"$8.8\,\mathrm{MeV/nucleon}$. It follows that energy is released by",
  [r"fusion for $A>56$ and fission for $A<56$", r"fission only, at any $A$",
   r"fusion only, at any $A$", r"fusion for $A<56$ and fission for $A>56$"],
  3,
  r"Energy is released whenever a reaction moves nucleons to a HIGHER binding energy per nucleon, "
  r"that is, closer to the peak. Light nuclei therefore gain by fusing together and heavy nuclei gain "
  r"by splitting apart, with iron and nickel sitting at the maximum and yielding energy by neither "
  r"route. Option A is the trap of reversing the two, and the fastest guard against it is a concrete "
  r"example rather than the rule itself: the Sun fuses hydrogen, $A=1$, and reactors fission uranium, "
  r"$A=235$, so light means fusion and heavy means fission. This single curve explains why stellar "
  r"nucleosynthesis halts at iron, why an iron core cannot support a massive star and collapses into "
  r"a supernova, and why elements heavier than iron must be built by neutron capture rather than "
  r"fusion. Quantitatively, fission of uranium releases about $200\,\mathrm{MeV}$ per event but only "
  r"$0.9\,\mathrm{MeV}$ per nucleon, whereas deuterium-tritium fusion releases $17.6\,\mathrm{MeV}$ "
  r"per event yet $3.5\,\mathrm{MeV}$ per nucleon - which is why fusion is the more energetic process "
  r"per unit mass by roughly a factor of four.",
  r"B/A peak at Fe-56 (8.790) / Ni-62 (8.795). Fusion releases energy for A<56, fission for A>56. "
  r"U-235 fission ~200 MeV = 0.85 MeV/nucleon; D-T fusion 17.6 MeV = 3.5 MeV/nucleon."),

 # ---------------- NUCLEAR ----------------
 ("nuclear", "carbon-dating-two-half-lives",
  r"A wooden artefact shows a $^{14}\mathrm{C}$ activity that is one quarter of the value for living "
  r"wood. Given a half-life of $5730$ years, its age is",
  [r"$2865$ years", r"$5730$ years", r"$11\,460$ years", r"$22\,920$ years"],
  2,
  r"An activity reduced to one quarter corresponds to exactly TWO half-lives, since "
  r"$\left(\tfrac12\right)^{2}=\tfrac14$, giving $2\times5730=11\,460$ years. Formally "
  r"$t=\dfrac{\ln4}{\lambda}$ with $\lambda=\ln2/5730$, which returns the same figure. Option D is "
  r"the trap of reading 'one quarter' as four half-lives, confusing the FRACTION remaining with the "
  r"NUMBER of halvings - a slip worth guarding against by writing the fraction as a power of one half "
  r"before doing anything else. Option A halves the half-life instead of doubling it. Two practical "
  r"caveats are worth carrying with this technique: radiocarbon dating is useful only out to roughly "
  r"$50\,000$ years, about ten half-lives, beyond which too little $^{14}\mathrm{C}$ remains to "
  r"measure reliably; and the method assumes a constant atmospheric $^{14}\mathrm{C}$ fraction, an "
  r"assumption known to fail at the few-percent level, which is why real dates are calibrated against "
  r"dendrochronology.",
  r"N/N0 = 1/4 = (1/2)^2 -> 2 half-lives -> t = 2*5730 = 11460 y. Check: exp(-ln2/5730 * 11460) = 0.25 "
  r"exactly. Useful range ~50,000 y (about 10 half-lives)."),

 ("nuclear", "beta-spectrum-continuous",
  r"The energy spectrum of electrons emitted in nuclear beta decay is CONTINUOUS, unlike the discrete "
  r"lines of alpha and gamma emission. This is because",
  [r"the electrons lose variable energy escaping the nucleus",
   r"beta decay is a three-body process sharing energy with a neutrino",
   r"the nuclear energy levels are broadened by the uncertainty principle",
   r"electrons are relativistic while alpha particles are not"],
  1,
  r"In a two-body decay, momentum and energy conservation fix each product's energy uniquely, which "
  r"is why alpha particles emerge as sharp lines. Beta decay produces THREE bodies - the daughter "
  r"nucleus, the electron and an antineutrino - so the available energy can be shared in a continuum "
  r"of ways, and the electron spectrum runs from zero up to an endpoint equal to the $Q$ value. Option "
  r"A is the trap and it was a serious historical hypothesis, since energy loss in the surrounding "
  r"material could in principle smear a line; it was decisively excluded by calorimetric experiments "
  r"in 1927 which showed the average energy really was less than $Q$, with the balance simply missing. "
  r"That missing energy led Pauli in 1930 to propose the neutrino rather than abandon energy "
  r"conservation, as Bohr was prepared to do. Option C fails on magnitude: lifetime broadening for a "
  r"state living milliseconds is of order $10^{-12}\,\mathrm{eV}$, utterly negligible against an MeV "
  r"spectrum. The shape near the endpoint is what modern experiments use to bound the neutrino mass.",
  r"Three-body final state (daughter + e + antineutrino) -> continuous spectrum, endpoint = Q. "
  r"Two-body alpha decay gives sharp lines. Lifetime broadening ~1e-12 eV, negligible vs MeV. "
  r"Pauli proposed the neutrino in 1930."),

 # ---------------- ATOMIC ----------------
 ("atomic", "balmer-h-alpha-wavelength",
  r"The $\mathrm{H}\alpha$ line of the Balmer series arises from the $n=3\rightarrow n=2$ transition "
  r"in hydrogen. Its wavelength is closest to",
  [r"$486\,\mathrm{nm}$", r"$121\,\mathrm{nm}$", r"$656\,\mathrm{nm}$", r"$364\,\mathrm{nm}$"],
  2,
  r"The Rydberg formula gives $\dfrac{1}{\lambda}=R\left(\dfrac{1}{4}-\dfrac{1}{9}\right)"
  r"=R\times\dfrac{5}{36}$, and with $R=1.097\times10^{7}\,\mathrm{m^{-1}}$ this yields "
  r"$\lambda=656.1\,\mathrm{nm}$, the deep red line that gives emission nebulae and solar prominences "
  r"their characteristic colour. Option A is the trap: $486\,\mathrm{nm}$ is $\mathrm{H}\beta$, the "
  r"$n=4\rightarrow2$ transition, and confusing adjacent members of the same series is the intended "
  r"error - the quickest guard is that higher transitions mean larger energy and hence SHORTER "
  r"wavelength, so $\mathrm{H}\alpha$ must be the longest line in the series. Option B is "
  r"Lyman-$\alpha$ at $121.5\,\mathrm{nm}$, which belongs to the ultraviolet series terminating on "
  r"$n=1$. Option D is the Balmer series LIMIT, the $n=\infty\rightarrow2$ ionisation edge at "
  r"$364.6\,\mathrm{nm}$, beyond which the spectrum becomes continuous. Balmer lines are prominent in "
  r"stellar spectra because at photospheric temperatures a useful population already sits in $n=2$.",
  r"1/lambda = R(1/4 - 1/9) = R*5/36 -> 656.11 nm (H-alpha). H-beta (4->2) 486.0 nm; "
  r"Lyman-alpha 121.50 nm; Balmer limit 364.6 nm."),

 ("atomic", "pauli-shell-capacity",
  r"The maximum number of electrons that can occupy a shell with principal quantum number $n$ is",
  [r"$2n$", r"$2n^{2}$", r"$n^{2}$", r"$2\left(2\ell+1\right)$"],
  1,
  r"For a given $n$ the orbital quantum number runs $\ell=0,1,\ldots,n-1$, each $\ell$ supplying "
  r"$2\ell+1$ values of $m_\ell$, and each of those holding two electrons of opposite spin. Summing, "
  r"$2\sum_{\ell=0}^{n-1}\left(2\ell+1\right)=2n^{2}$, since the sum of the first $n$ odd numbers is "
  r"$n^{2}$. This gives the familiar capacities $2$, $8$, $18$ and $32$. Option D is the trap of "
  r"quoting the capacity of a single SUBSHELL rather than the whole shell, and it is the more "
  r"tempting because it is a correct formula for a different question. Option C forgets the spin "
  r"factor of two. It is worth being clear that $2n^{2}$ counts shell CAPACITY, not the length of the "
  r"periodic table's rows, which run $2,8,8,18,18,32,32$ - the discrepancy arises because the "
  r"Madelung $n+\ell$ ordering fills $4s$ before $3d$, so shells do not fill consecutively. Confusing "
  r"the two is a standard error, and the resolution is that hydrogenic degeneracy in $\ell$ is broken "
  r"in multi-electron atoms by screening.",
  r"Capacity = 2 * sum_{l=0}^{n-1} (2l+1) = 2n^2. Gives 2, 8, 18, 32. Subshell capacity = 2(2l+1). "
  r"Periodic rows 2,8,8,18,18,32,32 differ due to Madelung n+l filling order."),

 # ---------------- MATH PHYSICS ----------------
 ("mathphys", "solid-angle-inverse-square-flux",
  r"The flux of the vector field $\mathbf{F}=\hat{r}/r^{2}$ through ANY closed surface enclosing the "
  r"origin equals",
  [r"$4\pi$", r"$0$", r"$\pi$", r"depends on the shape of the surface"],
  0,
  r"Away from the origin $\nabla\cdot\mathbf{F}=0$, so the divergence theorem would naively suggest "
  r"zero flux - option B, the trap. The field is SINGULAR at the origin, however, and the correct "
  r"statement is $\nabla\cdot\left(\hat{r}/r^{2}\right)=4\pi\delta^{3}\left(\mathbf{r}\right)$. "
  r"Integrating that delta over any volume containing the origin returns $4\pi$ regardless of the "
  r"surface's shape, which is why option D is wrong: the flux counts the enclosed SOLID ANGLE, and a "
  r"closed surface around a point subtends the full $4\pi$ steradians however it is deformed. The "
  r"quickest verification is a sphere of radius $R$, where $\left|\mathbf{F}\right|=1/R^{2}$ is "
  r"constant over an area $4\pi R^{2}$, giving $4\pi$ with the radius cancelling exactly. This is "
  r"precisely the mathematical content of Gauss's law, and the cancellation of $R$ is the reason an "
  r"inverse-square law - and only an inverse-square law - admits a flux formulation at all.",
  r"div(rhat/r^2) = 4 pi delta^3(r). Sphere check: (1/R^2)(4 pi R^2) = 4 pi, R cancels. "
  r"Flux = enclosed solid angle = 4 pi, shape-independent. Basis of Gauss's law."),

 ("mathphys", "pauli-matrix-eigenvalues",
  r"The eigenvalues of the Pauli matrix "
  r"$\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ are",
  [r"$\pm i$", r"$0$ and $1$", r"$\pm1$", r"$\pm\tfrac12$"],
  2,
  r"The characteristic equation is $\lambda^{2}-\left(\mathrm{tr}\,\sigma_y\right)\lambda"
  r"+\det\sigma_y=\lambda^{2}-1=0$, since the trace is zero and the determinant is $-1$, giving "
  r"$\lambda=\pm1$; sympy confirms it. Option A is the trap of being distracted by the explicit "
  r"factors of $i$ in the matrix, but $\sigma_y$ is HERMITIAN and a Hermitian matrix necessarily has "
  r"REAL eigenvalues - a check that settles the question with no calculation at all. Option D confuses "
  r"the eigenvalues of $\sigma_y$ with those of the spin operator itself, "
  r"$S_y=\tfrac{\hbar}{2}\sigma_y$, whose eigenvalues are $\pm\hbar/2$; the factor of $\hbar/2$ is "
  r"carried by the operator, not by the Pauli matrix, and keeping them distinct matters whenever "
  r"commutation relations are written. All three Pauli matrices share the same spectrum $\pm1$, as "
  r"they must by rotational symmetry, since no direction in space is preferred. They also satisfy "
  r"$\sigma_i^{2}=I$, which forces the eigenvalues to square to one and provides a second independent "
  r"route to the answer.",
  r"tr = 0, det = -1 -> lambda^2 = 1 -> lambda = +-1. sympy eigenvals {-1:1, 1:1}. Hermitian -> real. "
  r"S_y = (hbar/2) sigma_y has eigenvalues +-hbar/2. sigma_i^2 = I."),

 # ---------------- ELECTRONICS ----------------
 ("electronics", "thevenin-equivalent-divider",
  r"A $12\,\mathrm{V}$ source drives a divider of $4\,\mathrm{k\Omega}$ and $2\,\mathrm{k\Omega}$ in "
  r"series, with the output taken across the $2\,\mathrm{k\Omega}$. The Thevenin equivalent seen at "
  r"the output is",
  [r"$4\,\mathrm{V}$ with $6\,\mathrm{k\Omega}$", r"$8\,\mathrm{V}$ with $1.33\,\mathrm{k\Omega}$",
   r"$12\,\mathrm{V}$ with $2\,\mathrm{k\Omega}$", r"$4\,\mathrm{V}$ with $1.33\,\mathrm{k\Omega}$"],
  3,
  r"The open-circuit voltage is the divider output, $12\times\dfrac{2}{4+2}=4\,\mathrm{V}$. The "
  r"Thevenin resistance is found by SUPPRESSING the independent source, replacing the ideal voltage "
  r"source with a short, which places the two resistors in PARALLEL: "
  r"$4\parallel2=\dfrac{8}{6}=1.33\,\mathrm{k\Omega}$. Option A is the trap of adding the resistors "
  r"in series instead, which is what one gets by leaving the source in place or by confusing the "
  r"Thevenin resistance with the loop resistance; the correct rule is that a voltage source becomes a "
  r"short and a current source an open circuit. Option B transposes the divider ratio. The practical "
  r"significance is loading: because $R_{\mathrm{th}}=1.33\,\mathrm{k\Omega}$ is not small, attaching "
  r"a load comparable to it will pull the output well below $4\,\mathrm{V}$ - a $1.33\,\mathrm{k\Omega}$ "
  r"load halves it exactly. That is why a bare divider makes a poor voltage reference and is normally "
  r"buffered by an op-amp follower.",
  r"Vth = 12*2/(4+2) = 4 V. Rth = 4k || 2k = 8/6 = 1.333k (source shorted). Series sum 6k is the trap. "
  r"A 1.33k load halves the output."),

 ("electronics", "rc-lowpass-corner-phase",
  r"A passive RC low-pass filter has $R=1\,\mathrm{k\Omega}$ and $C=1\,\mathrm{\mu F}$. At its "
  r"$-3\,\mathrm{dB}$ corner frequency, the output amplitude and phase relative to the input are",
  [r"$0.707$ and $-45^\circ$", r"$0.5$ and $-45^\circ$", r"$0.707$ and $-90^\circ$",
   r"$0.707$ and $0^\circ$"],
  0,
  r"The corner is at $f_c=\dfrac{1}{2\pi RC}=159\,\mathrm{Hz}$. There the capacitive reactance equals "
  r"the resistance, so the transfer function is "
  r"$H=\dfrac{1}{1+j}$, whose magnitude is $1/\sqrt2=0.707$ and whose phase is $-45^\circ$. Option B "
  r"is the trap of equating $-3\,\mathrm{dB}$ with half amplitude; it is half POWER, and since power "
  r"goes as amplitude squared the amplitude ratio is $1/\sqrt2$, not $1/2$. That distinction between "
  r"the $20\log_{10}$ used for amplitudes and the $10\log_{10}$ used for powers is one of the most "
  r"persistent sources of factor-of-two error in circuit work. Option C quotes the ASYMPTOTIC phase "
  r"reached far above the corner, where the response rolls off at $-20\,\mathrm{dB}$ per decade and "
  r"the phase approaches $-90^\circ$; at the corner itself it is exactly halfway there. A "
  r"single-pole filter can never exceed $-90^\circ$, which is why at least two poles are needed "
  r"before a feedback loop can become unstable.",
  r"fc = 1/(2 pi RC) = 159.15 Hz. H(fc) = 1/(1+j): |H| = 0.7071, phase = -45 deg. "
  r"-3 dB is half POWER; amplitude ratio 1/sqrt2. Asymptotic phase -90 deg, roll-off -20 dB/decade."),
]

SUBJECT_LANES = ["quantum", "emtheory", "classical", "thermo", "solidstate",
                 "nuclear", "atomic", "mathphys", "electronics"]

build("drills", "CAP", "APEX CAPSTONE - Cross-Lane Mixed Paper (all nine subjects)",
      CAP, "DBCDCDABDACABABCAB", 60, SUBJECT_LANES)

out = []
for lane, (code, mock, letters, counts) in LANES.items():
    js = []
    js.append("\n/* ---------------------------------------------------------------------")
    js.append("   APEX CAPSTONE (stage T6) - appended 2026-08-26.")
    js.append("   Cross-lane mixed paper: 18 problems, two from each of the nine")
    js.append("   subject lanes.  diff:\"forge\" is displayed APEX and scored +5 / -1.25.")
    js.append("   The 28 pre-existing 25-problem drills are untouched.")
    js.append("   --------------------------------------------------------------------- */")
    js.append("DR.meta.scheme.forge = { p: 5, n: -1.25 };")
    js.append("DR.mocks.push(" + json.dumps(mock, ensure_ascii=False, indent=2) + ");")
    snippet = "\n".join(js) + "\n"
    path = "/home/user/.tools/tf_apex_capstone_snippet.js"
    with open(path, "w", encoding="utf-8") as f:
        f.write(snippet)
    out.append((lane, code, len(snippet), letters, counts, len(mock["focus"]),
                mock["maxScore"], len(mock["problems"])))

for lane, code, n, letters, counts, nsub, mx, nq in out:
    print("%-8s %-4s snippet %6d bytes | %d Q | max %g | keys %s | spread %s | lanes %d"
          % (lane, code, n, nq, mx, letters, counts, nsub))
