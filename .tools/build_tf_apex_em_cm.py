#!/usr/bin/env python3
# TOPICFORGE APEX TIER  ->  emtheory + classical lanes
# Emits diff:"forge" mocks (displayed APEX, scored +5 / -1.25) in TopicForge's
# own schema {id, sub, concept, diff, q, o, a, sol, vfy}.
# Reuses the pattern proven on the quantum lane.
import json
import re

LANES = {}

# Key-spread repairs found by the pre-planned-key guard.
# perm[k] = OLD letter that moves into NEW slot k.  Options, the answer index
# and every "Option X" reference in the solution prose are remapped together,
# so the wording stays true to whichever option now sits at that letter.
PERMS = {
    ("EM", 7): "CBAD",   # 0.96 trap C,C adjacency -> key A
    ("EM", 12): "CBAD",  # keeps the A/C balance flat
    ("CM", 2): "ACBD",   # breaks the B,B adjacency -> key C
    ("CM", 4): "ABDC",   # C=4 skew -> key D
    ("CM", 9): "ACBD",   # C=4 skew -> key B
    ("CM", 8): "DBCA",   # every-4th-answer-is-D pattern -> key A
    ("CM", 10): "BCDA",  # ...and its compensating swap -> key D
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


# ============================== EM THEORY ==============================
EM = [
 ("radiation", "lienard-relativistic-power",
  r"A relativistic charge of speed $v$ and Lorentz factor $\gamma$ is accelerated with proper "
  r"magnitude $a$. Comparing LINEAR acceleration ($\mathbf{a}\parallel\mathbf{v}$) with CIRCULAR motion "
  r"($\mathbf{a}\perp\mathbf{v}$) at the same $|a|$ and same $\gamma$, the ratio of radiated powers "
  r"$P_{\parallel}/P_{\perp}$ is",
  [r"$1$", r"$\gamma$", r"$\gamma^{4}$", r"$\gamma^{2}$"],
  3,
  r"The Lienard generalisation of the Larmor formula is "
  r"$P=\dfrac{\mu_0q^{2}\gamma^{6}}{6\pi c}\left(a^{2}-\dfrac{|\mathbf{v}\times\mathbf{a}|^{2}}"
  r"{c^{2}}\right)$. When $\mathbf{a}\parallel\mathbf{v}$ the cross product vanishes and "
  r"$P_{\parallel}=\dfrac{\mu_0q^{2}\gamma^{6}a^{2}}{6\pi c}$. When $\mathbf{a}\perp\mathbf{v}$ the "
  r"cross product is $va$, so the bracket becomes $a^{2}\left(1-\beta^{2}\right)=a^{2}/\gamma^{2}$ and "
  r"$P_{\perp}=\dfrac{\mu_0q^{2}\gamma^{4}a^{2}}{6\pi c}$. The ratio is therefore $\gamma^{2}$: linear "
  r"acceleration radiates MORE at fixed proper acceleration. That sounds paradoxical next to the "
  r"well-known fact that synchrotrons radiate ruinously while linacs do not, but the two statements "
  r"answer different questions. In a linear accelerator the achievable $a$ is set by the field gradient "
  r"and is minute, whereas circular motion imposes $a=v^{2}/R$, which is enormous at relativistic "
  r"speeds. Comparing at fixed ENERGY GAIN PER UNIT LENGTH rather than fixed $a$ reverses the practical "
  r"conclusion, and that is why electron-positron colliders above roughly $100\,\mathrm{GeV}$ must be "
  r"linear.",
  r"Lienard: P = mu0 q^2 gamma^6/(6 pi c) * (a^2 - |v x a|^2/c^2). Parallel -> gamma^6 a^2; "
  r"perpendicular -> gamma^6 a^2 (1-beta^2) = gamma^4 a^2. Ratio = gamma^2."),

 ("waveguides", "waveguide-velocity-product",
  r"A hollow rectangular waveguide propagates the $\mathrm{TE}_{10}$ mode above its cutoff frequency "
  r"$f_c$. The phase velocity $v_p$ and group velocity $v_g$ satisfy",
  [r"$v_pv_g=c^{2}$, with $v_p>c$ and $v_g<c$", r"$v_p=v_g=c$",
   r"$v_pv_g=c$, with both less than $c$", r"$v_pv_g=c^{2}$, with $v_p<c$ and $v_g>c$"],
  0,
  r"The guide dispersion relation is "
  r"$\beta=\dfrac{\omega}{c}\sqrt{1-\left(\dfrac{f_c}{f}\right)^{2}}$, from which "
  r"$v_p=\dfrac{\omega}{\beta}=\dfrac{c}{\sqrt{1-(f_c/f)^{2}}}$ and "
  r"$v_g=\dfrac{d\omega}{d\beta}=c\sqrt{1-(f_c/f)^{2}}$. Their product is exactly $c^{2}$ at every "
  r"frequency, so one must exceed $c$ and the other fall below it. It is the PHASE velocity that "
  r"exceeds $c$ - for WR-90 at $10\,\mathrm{GHz}$, $v_p=1.32c$ while $v_g=0.755c$. No relativity "
  r"violation occurs, because the phase velocity describes the motion of a surface of constant phase in "
  r"an already-established infinite wave and carries no information; signals and energy travel at "
  r"$v_g$, which stays safely below $c$ and tends to zero as $f\rightarrow f_c$. The superluminal phase "
  r"velocity has a simple geometric picture: the guided wave is a plane wave zig-zagging between the "
  r"walls, and the intersection of its wavefront with the axis sweeps forward faster than the wave "
  r"itself moves.",
  r"WR-90 (a=22.86mm) fc=6.5571 GHz; at f=10 GHz vp=1.3245c, vg=0.7550c, vp*vg=1.000000 c^2."),

 ("maxwell-poynting", "radiation-pressure-on-a-conductor",
  r"A conductor carries a surface charge density $\sigma$. The outward electrostatic force per unit "
  r"area on the surface is",
  [r"$\dfrac{\sigma^{2}}{\epsilon_0}$", r"$\dfrac{\sigma}{\epsilon_0}$",
   r"$\dfrac{\sigma^{2}}{4\epsilon_0}$", r"$\dfrac{\sigma^{2}}{2\epsilon_0}$"],
  3,
  r"The field just outside a conductor is $E=\sigma/\epsilon_0$ and just inside it is zero. The force "
  r"on the surface charge cannot be found by multiplying $\sigma$ by either of these, because a charge "
  r"element does not exert force on itself. Removing the self-contribution leaves the AVERAGE of the "
  r"fields on the two sides, $E_{\mathrm{avg}}=\tfrac12\left(\sigma/\epsilon_0+0\right)$, so the force "
  r"per unit area is $\sigma E_{\mathrm{avg}}=\dfrac{\sigma^{2}}{2\epsilon_0}$. Equivalently this is the "
  r"electrostatic energy density $\tfrac12\epsilon_0E^{2}$ just outside, which is the Maxwell stress "
  r"normal to the surface - a useful cross-check, since energy density and pressure share the same "
  r"units. Using the full external field gives twice the correct answer, and that missing factor of two "
  r"is the entire content of the question. The force is always OUTWARD, whatever the sign of $\sigma$, "
  r"because it depends on $\sigma^{2}$; this is the electrostatic tension that makes a charged soap "
  r"bubble expand and that sets the Rayleigh limit beyond which a charged droplet disintegrates.",
  r"E_out = sigma/eps0 = 1.1294e5 V/m at sigma=1e-6; f = sigma^2/(2 eps0) = 0.0565 N/m^2; "
  r"naive sigma^2/eps0 = 0.1129 N/m^2 is exactly twice too large."),

 ("boundary-value", "coax-energy-partition",
  r"A coaxial cable has inner radius $a$ and outer radius $b$. The radius inside which HALF the "
  r"electrostatic energy per unit length is stored is",
  [r"$\dfrac{a+b}{2}$", r"$\sqrt{ab}$", r"$\dfrac{2ab}{a+b}$", r"$\dfrac{b}{2}$"],
  1,
  r"Between the conductors $E\propto1/r$, so the energy density is "
  r"$u=\tfrac12\epsilon_0E^{2}\propto1/r^{2}$. Integrating over an annular shell, the energy per unit "
  r"length out to radius $r$ is $\displaystyle\int_{a}^{r}\frac{1}{r'^{2}}2\pi r'\,dr'\propto"
  r"\ln\!\frac{r}{a}$, and the total is $\propto\ln\!\frac{b}{a}$. Setting the ratio to one half gives "
  r"$\ln\dfrac{r}{a}=\tfrac12\ln\dfrac{b}{a}$, hence $r=\sqrt{ab}$ - the GEOMETRIC mean, not the "
  r"arithmetic one. For $a=1$ and $b=4$ the answer is $2$, and indeed $\ln2$ is exactly half of $\ln4$. "
  r"The arithmetic mean $2.5$ would enclose $\ln2.5/\ln4=66\%$ of the energy, noticeably more than half, "
  r"which is the trap. The logarithmic measure is what makes the geometric mean natural here, and the "
  r"same structure governs the coaxial capacitance and inductance, both of which depend on $b/a$ only "
  r"through $\ln(b/a)$. It also explains why most of the stored energy sits near the INNER conductor, "
  r"where the field is strongest.",
  r"u ~ 1/r^2 -> energy(r) ~ ln(r/a). a=1,b=4: total ln4=1.3863, ln2=0.6931, fraction exactly 0.5000. "
  r"Arithmetic mean 2.5 would give ln2.5/ln4 = 0.6610."),

 ("magnetostatics", "displacement-current-interior-field",
  r"A parallel-plate capacitor with circular plates of radius $R$ is charged by a steady current $I$. "
  r"At a radius $r<R$ BETWEEN the plates, the magnetic field is",
  [r"zero, since no conduction current flows there", r"$\dfrac{\mu_0I}{2\pi r}$",
   r"$\dfrac{\mu_0Ir}{2\pi R^{2}}$", r"$\dfrac{\mu_0I}{2\pi R}$"],
  2,
  r"The Ampere-Maxwell law is "
  r"$\oint\mathbf{B}\cdot d\mathbf{l}=\mu_0\left(I_{\mathrm{enc}}+\epsilon_0\dfrac{d\Phi_E}{dt}\right)$. "
  r"Between the plates the conduction current is zero but the displacement term is not. With uniform "
  r"field $E=\dfrac{Q}{\epsilon_0\pi R^{2}}$, the flux through a loop of radius $r$ is "
  r"$\Phi_E=E\pi r^{2}$ and $\epsilon_0\dfrac{d\Phi_E}{dt}=I\dfrac{r^{2}}{R^{2}}$. Hence "
  r"$B\cdot2\pi r=\mu_0I\dfrac{r^{2}}{R^{2}}$ and $B=\dfrac{\mu_0Ir}{2\pi R^{2}}$, rising linearly from "
  r"the axis and matching $\dfrac{\mu_0I}{2\pi R}$ at the rim, where it joins continuously onto the field "
  r"of the external wire. Option A is the trap the displacement current was invented to remove: without "
  r"it, Ampere's law would give different answers for two surfaces sharing the same boundary loop - one "
  r"cutting the wire, one passing between the plates - and the law would be self-contradictory. Fixing "
  r"that inconsistency is what led Maxwell to predict electromagnetic waves.",
  r"B(r<R) = mu0 I r/(2 pi R^2). For I=1A, R=0.05m: B(0.02)=1.60e-6 T, B(R)=4.00e-6 T, "
  r"continuous with the external mu0 I/(2 pi R)."),

 ("waves-media", "gauge-choice-and-causality",
  r"In the Coulomb gauge $\nabla\cdot\mathbf{A}=0$, the scalar potential satisfies Poisson's equation "
  r"and therefore responds INSTANTANEOUSLY to a change in the charge distribution. Which statement is "
  r"correct?",
  [r"This violates relativity, so the Coulomb gauge is invalid for time-dependent problems",
   r"The instantaneous term is exactly cancelled by a term in $\partial\mathbf{A}/\partial t$, leaving "
   r"$\mathbf{E}$ and $\mathbf{B}$ causal",
   r"It is valid only in the static limit",
   r"The Lorenz gauge is the only gauge in which Maxwell's equations hold"],
  1,
  r"Potentials are not observable; only $\mathbf{E}$ and $\mathbf{B}$ are, and they are gauge "
  r"invariant. In the Coulomb gauge $V(\mathbf{r},t)$ is indeed given by an instantaneous Poisson "
  r"integral over the charge density, but the vector potential acquires a compensating piece such that "
  r"$\mathbf{E}=-\nabla V-\partial\mathbf{A}/\partial t$ still depends only on the retarded sources. The "
  r"acausal parts cancel identically. This is why the Coulomb gauge remains the workhorse of bound-state "
  r"quantum electrodynamics and of non-relativistic atomic physics, where the instantaneous Coulomb "
  r"interaction between electrons is exactly what one wants to write down. Option D is false in a more "
  r"basic way: Maxwell's equations hold in every gauge, since a gauge is a computational choice, not a "
  r"physical condition. The Lorenz gauge is preferred for radiation problems only because it is "
  r"manifestly Lorentz covariant and decouples the potentials into two symmetric wave equations, which "
  r"makes the retarded solutions transparent.",
  r"Gauge invariance: E = -grad V - dA/dt and B = curl A are unchanged under V->V-dLambda/dt, "
  r"A->A+grad Lambda. Observables identical in Coulomb and Lorenz gauges."),

 ("fresnel-polarization", "fresnel-normal-incidence-two-surfaces",
  r"Light is normally incident on a parallel-sided glass slab of refractive index $1.5$ in air. "
  r"Ignoring absorption and multiple internal reflections, the fraction of the incident intensity "
  r"transmitted through BOTH surfaces is",
  [r"$0.96$", r"$0.80$", r"$0.92$", r"$0.64$"],
  2,
  r"At normal incidence the intensity reflectance of a single interface is "
  r"$R=\left(\dfrac{n_2-n_1}{n_2+n_1}\right)^{2}=\left(\dfrac{0.5}{2.5}\right)^{2}=0.04$, so each "
  r"surface transmits $T=0.96$. Two surfaces in succession transmit "
  r"$T^{2}=0.96^{2}=0.9216\approx0.92$, a total loss of about $8\%$. Option A is the trap of counting "
  r"only ONE interface, forgetting that the beam must also exit. Option B applies the AMPLITUDE "
  r"coefficient $0.2$ instead of the intensity coefficient $0.04$; the distinction between amplitude and "
  r"intensity reflectance is the classic Fresnel pitfall, and squaring is what converts one into the "
  r"other. The four-percent-per-surface figure is worth carrying as a working number: it is why an "
  r"uncoated multi-element camera lens with a dozen air-glass surfaces would lose nearly forty percent of "
  r"the light and suffer badly from internal flare, and why anti-reflection coatings - a quarter-wave "
  r"layer of index $\sqrt{n}$ - are universal on quality optics.",
  r"R=((1.5-1)/(1.5+1))^2=0.0400 per surface; T=0.96; two surfaces T^2=0.9216. "
  r"Amplitude coefficient 0.2000 is the trap."),

 ("dielectrics", "dielectric-image-charge",
  r"A point charge $q$ sits in vacuum a distance $d$ above the flat surface of a semi-infinite "
  r"dielectric of relative permittivity $\epsilon_r=4$. The image charge that reproduces the field in "
  r"the vacuum region is",
  [r"$-q$", r"$-\dfrac{q}{4}$", r"$-\dfrac{3q}{5}$", r"$-\dfrac{4q}{5}$"],
  2,
  r"Matching the normal component of $\mathbf{D}$ and the tangential component of $\mathbf{E}$ at the "
  r"interface gives the image charge "
  r"$q'=-q\dfrac{\epsilon_r-1}{\epsilon_r+1}$, located at the mirror position a distance $d$ below the "
  r"surface. With $\epsilon_r=4$ this is $-q\dfrac{3}{5}=-0.6q$. Option A is the CONDUCTOR result, "
  r"recovered correctly in the limit $\epsilon_r\rightarrow\infty$, and it is the answer given by anyone "
  r"who reaches for the familiar plane-image formula without noticing that the half-space is a "
  r"dielectric rather than a conductor. Option B mistakes the ratio for $1/\epsilon_r$. Two features "
  r"distinguish the dielectric case from the conducting one and are worth remembering together: the "
  r"image is WEAKER than $-q$, so the attraction is reduced, and the field INSIDE the dielectric is not "
  r"zero - it is described by a different effective charge $q''=\dfrac{2q}{\epsilon_r+1}$ placed at the "
  r"original position. A conductor screens completely; a dielectric only polarises.",
  r"q' = -q(er-1)/(er+1) = -0.6q at er=4. Conductor limit er->inf gives -q. "
  r"Interior effective charge q'' = 2q/(er+1) = 0.4q."),

 ("radiation", "short-dipole-radiation-resistance",
  r"A short centre-fed dipole antenna of total length $L=0.05\lambda$ carries a uniform current. Using "
  r"$R_{\mathrm{rad}}=20\pi^{2}\left(L/\lambda\right)^{2}\,\Omega$, its radiation resistance is closest "
  r"to",
  [r"$0.49\,\Omega$", r"$73\,\Omega$", r"$9.9\,\Omega$", r"$377\,\Omega$"],
  0,
  r"Substituting directly, $R_{\mathrm{rad}}=20\pi^{2}(0.05)^{2}=20\times9.87\times0.0025="
  r"0.49\,\Omega$. The quadratic dependence on $L/\lambda$ is the crucial feature: a short antenna is a "
  r"very poor radiator, and halving its length in wavelengths quarters its radiation resistance. Because "
  r"the ohmic resistance of the conductor does not shrink correspondingly, the radiation EFFICIENCY "
  r"$R_{\mathrm{rad}}/(R_{\mathrm{rad}}+R_{\mathrm{ohmic}})$ collapses, which is precisely the "
  r"difficulty faced by electrically small antennas such as those in a mobile handset at low frequency, "
  r"or by submarine communication at kilohertz wavelengths. Option B, $73\,\Omega$, is the radiation "
  r"resistance of a resonant HALF-WAVE dipole - a standard number, and exactly the value a candidate "
  r"will reach for if they miss that this antenna is short rather than resonant. Option D is the "
  r"impedance of free space, $377\,\Omega$, which appears in the derivation but is not the answer.",
  r"R_rad = 20*pi^2*(0.05)^2 = 0.4935 ohm. Half-wave dipole 73 ohm; free-space impedance 376.7 ohm."),

 ("radiation", "directivity-of-dipole-antennas",
  r"The directivities of a Hertzian (short) dipole and of a resonant half-wave dipole are, "
  r"respectively,",
  [r"$1.0$ and $1.5$", r"$2.15$ and $1.76$", r"$1.5$ and $2.15$", r"$1.5$ and $1.64$"],
  3,
  r"The short dipole has the radiation pattern $\sin^{2}\theta$, which integrates to a directivity of "
  r"exactly $D=3/2$. The half-wave dipole has the slightly sharper pattern "
  r"$\left[\dfrac{\cos\left(\tfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]^{2}$ and gives "
  r"$D=1.64$. Option B is the trap and a subtle one: $1.76$ and $2.15$ are these same two directivities "
  r"expressed in DECIBELS, since $10\log_{10}1.5=1.76\,\mathrm{dBi}$ and "
  r"$10\log_{10}1.64=2.15\,\mathrm{dBi}$. The option additionally transposes them. Mixing linear ratios "
  r"with decibel values is one of the most common slips in antenna work, and the giveaway is that a "
  r"directivity quoted as a bare number near $2$ and one quoted in dBi near $2$ describe quite different "
  r"antennas. The physical point is how LITTLE directivity changes between the two: lengthening a dipole "
  r"from infinitesimal to a half wavelength buys only $0.4\,\mathrm{dB}$, because both patterns are "
  r"omnidirectional in azimuth. Real gain comes from arrays and apertures, not from stretching a single "
  r"element.",
  r"Short dipole D=1.5 (1.76 dBi); half-wave D=1.64 (2.15 dBi); isotropic D=1 (0 dBi). "
  r"10*log10(1.5)=1.7609, 10*log10(1.64)=2.1484."),

 ("magnetostatics", "magnetic-flux-closed-surface",
  r"A magnetic dipole of moment $\mathbf{m}$ lies entirely inside a closed surface $S$ of arbitrary "
  r"shape. The total magnetic flux through $S$ is",
  [r"$\mu_0|\mathbf{m}|$", r"$0$", r"$\dfrac{\mu_0|\mathbf{m}|}{4\pi}$",
   r"dependent on the shape of $S$"],
  1,
  r"Gauss's law for magnetism, $\nabla\cdot\mathbf{B}=0$, is one of Maxwell's equations and holds "
  r"universally. By the divergence theorem the flux through ANY closed surface is therefore exactly "
  r"zero, whatever the surface encloses and whatever its shape. There is no magnetic analogue of "
  r"enclosed charge because no magnetic monopole has ever been observed; field lines of $\mathbf{B}$ "
  r"form closed loops, so every line entering the surface must leave it. Option A imports the structure "
  r"of the electric Gauss law by analogy, replacing $q_{\mathrm{enc}}/\epsilon_0$ with "
  r"$\mu_0m$ - dimensionally plausible and physically wrong. Option D misreads the theorem as depending "
  r"on geometry when its whole force is that it does not. It is worth being precise about what remains "
  r"true if monopoles did exist: Gauss's law would acquire a source term, $\nabla\cdot\mathbf{B}="
  r"\mu_0\rho_m$, and Dirac showed that the mere existence of one monopole anywhere would explain the "
  r"observed quantisation of electric charge - which is why the search continues despite consistent null "
  r"results.",
  r"div B = 0 identically -> closed-surface flux = 0 for any S, any enclosed magnetisation. "
  r"No monopole term exists in the Standard Model."),

 ("waves-media", "circular-polarization-decomposition",
  r"A linearly polarised plane wave is written as a superposition of left- and right-circularly "
  r"polarised waves. The correct statement is",
  [r"It requires equal amplitudes of both handednesses with a fixed relative phase",
   r"It cannot be decomposed this way; circular states form no basis",
   r"It requires unequal amplitudes with zero relative phase",
   r"Only elliptical polarisation admits such a decomposition"],
  0,
  r"The two circular states $\hat{e}_{\pm}=\dfrac{1}{\sqrt2}\left(\hat{x}\pm i\hat{y}\right)$ form a "
  r"complete orthonormal basis for transverse polarisation, exactly as $\hat{x}$ and $\hat{y}$ do. "
  r"Adding them with EQUAL amplitude, $\hat{e}_{+}+\hat{e}_{-}=\sqrt2\,\hat{x}$, reproduces linear "
  r"polarisation along $x$; changing their relative phase by $\delta$ rotates that linear direction "
  r"through $\delta/2$, while making the amplitudes UNEQUAL is what produces elliptical polarisation. "
  r"Option D inverts the logic: ellipticity is the general case and both linear and circular states are "
  r"limits of it. The equal-amplitude decomposition is not a formal curiosity - it is the working "
  r"explanation of optical activity and Faraday rotation, in which a medium presents different "
  r"refractive indices to the two circular components. They accumulate a relative phase as they "
  r"propagate, and the plane of the recombined linear polarisation rotates by half that phase. The same "
  r"basis change underlies the photon spin picture, where $\hat{e}_{\pm}$ carry $\pm\hbar$ of angular "
  r"momentum along the propagation direction and linear polarisation is an equal mixture of the two.",
  r"e+ + e- = sqrt(2) xhat (linear); relative phase delta rotates the linear axis by delta/2; "
  r"unequal amplitudes -> ellipse. Circular basis is complete and orthonormal."),
]

# ============================== CLASSICAL ==============================
CM = [
 ("hamiltonian", "hamiltonian-versus-energy",
  r"For a mechanical system, which statement about the Hamiltonian $H$ and the total energy $E$ is "
  r"correct?",
  [r"$H=E$ always, and both are always conserved",
   r"$H$ is conserved whenever $L$ has no explicit time dependence, but $H=E$ requires in addition that "
   r"the constraints be time independent",
   r"$H=E$ always, but $H$ is conserved only if the constraints are time independent",
   r"$H$ is conserved only if $H=E$"],
  1,
  r"Two logically independent conditions are at work and conflating them is the standard error. "
  r"CONSERVATION follows from $\dfrac{dH}{dt}=-\dfrac{\partial L}{\partial t}$: if the Lagrangian has no "
  r"explicit time dependence then $H$ is a constant of the motion, full stop. IDENTIFICATION with the "
  r"energy is separate and requires the kinetic energy to be a homogeneous quadratic function of the "
  r"generalised velocities, which holds only when the transformation to generalised coordinates is free "
  r"of explicit time - that is, when the constraints are scleronomic. A bead on a wire rotating at "
  r"imposed constant angular velocity is the standard counterexample: the constraint is rheonomic, so "
  r"$H\neq E$, yet $\partial L/\partial t=0$ and $H$ IS conserved. Conversely one can construct systems "
  r"where $H=E$ but neither is conserved, as with an explicitly time-dependent potential. Option A and "
  r"option C both assert $H=E$ unconditionally, which is exactly the claim the rotating-wire example "
  r"refutes.",
  r"dH/dt = -dL/dt (explicit). H=E iff T is homogeneous quadratic in qdot, i.e. scleronomic "
  r"constraints. Rotating-wire bead: H conserved but H != E."),

 ("canonical-pb", "poisson-bracket-canonicality",
  r"The transformation $Q=\ln\!\left(\dfrac{\sin p}{q}\right)$, $P=q\cot p$ is",
  [r"not canonical, since $\{Q,P\}=0$", r"canonical, since $\{Q,P\}=1$",
   r"canonical only for $p=\pi/2$", r"not canonical, since $Q$ is not real for all $q$"],
  1,
  r"A transformation is canonical precisely when the fundamental Poisson bracket is preserved, "
  r"$\{Q,P\}_{q,p}=\dfrac{\partial Q}{\partial q}\dfrac{\partial P}{\partial p}-"
  r"\dfrac{\partial Q}{\partial p}\dfrac{\partial P}{\partial q}=1$. Here "
  r"$\dfrac{\partial Q}{\partial q}=-\dfrac1q$, $\dfrac{\partial Q}{\partial p}=\cot p$, "
  r"$\dfrac{\partial P}{\partial q}=\cot p$ and $\dfrac{\partial P}{\partial p}=-q\csc^{2}p$. "
  r"Substituting gives $\left(-\tfrac1q\right)\left(-q\csc^{2}p\right)-\cot^{2}p=\csc^{2}p-\cot^{2}p=1$, "
  r"using the identity $\csc^{2}-\cot^{2}=1$. The transformation is therefore canonical everywhere it is "
  r"defined. Option D raises a real but irrelevant objection: the domain restriction that keeps "
  r"$\sin p/q$ positive limits WHERE the transformation applies, but canonicality is a local statement "
  r"about the bracket and is unaffected. The deeper significance is that canonical transformations "
  r"preserve the form of Hamilton's equations and the phase-space volume element, by Liouville's "
  r"theorem; this particular one is the textbook example that converts the harmonic oscillator into "
  r"action-angle variables in a single step.",
  r"sympy: {Q,P} = dQ/dq*dP/dp - dQ/dp*dP/dq = csc^2(p) - cot^2(p) = 1 identically. Canonical."),

 ("small-oscillations", "double-pendulum-mode-ratio",
  r"A planar double pendulum has equal masses and equal lengths $l$. The ratio of its higher normal "
  r"mode frequency to its lower one is closest to",
  [r"$2.41$", r"$2.00$", r"$1.41$", r"$3.41$"],
  0,
  r"Linearising for small amplitudes and solving the generalised eigenvalue problem gives "
  r"$\omega^{2}=\left(2\mp\sqrt2\right)\dfrac{g}{l}$, so "
  r"$\omega_{\pm}=\sqrt{2\pm\sqrt2}\,\sqrt{g/l}$, numerically $0.765$ and $1.848$ in units of "
  r"$\sqrt{g/l}$. Their ratio is "
  r"$\sqrt{\dfrac{2+\sqrt2}{2-\sqrt2}}=1+\sqrt2=2.414$, an exact and rather elegant result. Option D "
  r"quotes $2+\sqrt2=3.41$, the ratio of the SQUARED frequencies, and is the answer obtained by "
  r"forgetting to take the square root at the end. Option B is a plausible round guess with no "
  r"derivation behind it. The two modes have clear physical characters: in the low-frequency mode the "
  r"bobs swing in phase, so the system behaves like a single longer pendulum, while in the "
  r"high-frequency mode they swing in antiphase with the lower bob moving farther. Because the ratio "
  r"$1+\sqrt2$ is irrational, the general motion never exactly repeats - the double pendulum is "
  r"quasiperiodic at small amplitude and famously chaotic at large amplitude.",
  r"w^2 = (2 -+ sqrt2) g/l -> 0.58579 and 3.41421; w = 0.76537, 1.84776 sqrt(g/l); "
  r"ratio = 2.41421 = 1+sqrt(2). Squared-frequency ratio 3.41421 is the trap."),

 ("central-orbits", "power-law-orbit-stability",
  r"A particle moves in a central force $F(r)=-kr^{n}$ with $k>0$. Circular orbits are STABLE against "
  r"small radial perturbations provided",
  [r"$n>-2$", r"$n<-3$", r"$n>-3$", r"$n=1$ or $n=-2$ only"],
  2,
  r"Stability requires the effective potential "
  r"$V_{\mathrm{eff}}=V(r)+\dfrac{L^{2}}{2mr^{2}}$ to have a MINIMUM at the circular radius. Evaluating "
  r"$V''_{\mathrm{eff}}>0$ at that radius yields the condition "
  r"$\dfrac{F'(r)}{F(r)}+\dfrac{3}{r}>0$, which for the power law $F\propto-r^{n}$ reduces to "
  r"$n+3>0$, i.e. $n>-3$. Both the inverse-square force ($n=-2$) and the harmonic force ($n=1$) satisfy "
  r"it comfortably, whereas an inverse-cube force sits exactly at the marginal boundary and an "
  r"inverse-fourth-power force gives orbits that spiral away. Option A applies too strict a bound and "
  r"would wrongly exclude $n=-2.5$. Option D confuses stability with CLOSURE: Bertrand's theorem states "
  r"that only $n=1$ and $n=-2$ produce orbits that close on themselves after one radial period, but a "
  r"great many other exponents give perfectly stable orbits that simply precess. Distinguishing "
  r"stability from closure is the whole point of the question, and it is why planetary perihelion "
  r"precession is a sensitive probe of any departure from an exact inverse-square law.",
  r"V_eff'' > 0 at r_c gives F'/F + 3/r > 0 -> n > -3 for F ~ -r^n. Bertrand closure: only n=1, n=-2."),

 ("rigid-body", "free-precession-of-a-symmetric-top",
  r"A torque-free symmetric top has moments of inertia $I_1=I_2$ and $I_3$. Its angular velocity "
  r"vector precesses about the SYMMETRY AXIS, as seen in the body frame, at the rate",
  [r"$\Omega=\dfrac{\left(I_3-I_1\right)\omega_3}{I_1}$", r"$\Omega=\dfrac{I_3\omega_3}{I_1}$",
   r"$\Omega=\omega_3$", r"$\Omega=\dfrac{\left(I_3-I_1\right)\omega_3}{I_3}$"],
  0,
  r"Euler's equations with no applied torque give $\dot{\omega}_3=0$, so $\omega_3$ is constant, while "
  r"the transverse components obey "
  r"$\dot{\omega}_1=-\Omega\omega_2$ and $\dot{\omega}_2=+\Omega\omega_1$ with "
  r"$\Omega=\dfrac{\left(I_3-I_1\right)\omega_3}{I_1}$. The transverse vector therefore rotates at "
  r"uniform rate $\Omega$ about the body's symmetry axis while keeping constant magnitude. Note the "
  r"structure: $\Omega$ vanishes when $I_3=I_1$, as it must, since a spherical top has every axis as a "
  r"principal axis and no precession is defined. The Earth is the classic application. Its dynamical "
  r"oblateness is $(I_3-I_1)/I_1=0.00327$, predicting a free precession period of "
  r"$1/0.00327\approx306$ sidereal days. The observed Chandler wobble is about $433$ days, and the "
  r"discrepancy is not an error but real physics - the Earth is not rigid, and its elastic yielding "
  r"lengthens the period. Option C would make the precession as fast as the spin itself, which no "
  r"nearly-spherical body exhibits.",
  r"Omega = (I3-I1)*w3/I1. Earth: (I3-I1)/I1 = 0.00327 -> 305.8 day prediction vs 433 day observed "
  r"Chandler wobble (elastic correction)."),

 ("central-orbits", "restricted-three-body-l4-stability",
  r"In the circular restricted three-body problem, the triangular Lagrange points $L_4$ and $L_5$ are "
  r"linearly stable provided the mass ratio of the two primaries satisfies",
  [r"$m_1/m_2>1$", r"$m_1/m_2>24.96$", r"any ratio; they are always stable",
   r"$m_1/m_2>100$"],
  1,
  r"Linearising the motion about the equilateral points and requiring the characteristic roots to be "
  r"purely imaginary gives the condition $\dfrac{m_1m_2}{\left(m_1+m_2\right)^{2}}<\dfrac{1}{27}$, "
  r"equivalent to $m_1/m_2>\dfrac{25+\sqrt{621}}{2}=24.96$. The Sun-Jupiter ratio is about $1047$ and "
  r"the Earth-Moon ratio about $81$, so both comfortably satisfy it - which is why the Jupiter Trojan "
  r"asteroids occupy the Sun-Jupiter $L_4$ and $L_5$ points in their thousands and have been stable "
  r"there for the age of the solar system. Option C ignores the criterion entirely. What makes these "
  r"points remarkable is that they are MAXIMA of the effective potential, so a naive energy argument "
  r"predicts instability; the stabilising agent is the Coriolis force, which curls a displaced particle "
  r"back into a tadpole orbit around the equilibrium. The collinear points $L_1$, $L_2$ and $L_3$ have "
  r"no such rescue and are unstable for every mass ratio, which is why spacecraft stationed at "
  r"Sun-Earth $L_2$ must burn fuel periodically to hold position.",
  r"Stability: m1*m2/(m1+m2)^2 < 1/27 -> m1/m2 > (25+sqrt(621))/2 = 24.9599. "
  r"Sun/Jupiter=1047, Earth/Moon=81.3, both stable."),

 ("lagrangian", "quality-factor-energy-decay",
  r"A lightly damped oscillator has quality factor $Q=100$. The number of oscillation periods over "
  r"which its stored ENERGY falls to $1/e$ of its initial value is closest to",
  [r"$100$", r"$31.8$", r"$15.9$", r"$63.7$"],
  2,
  r"By definition $Q=\dfrac{\omega_0}{\gamma}$, where the amplitude decays as $e^{-\gamma t/2}$ and the "
  r"energy, being quadratic in amplitude, decays as $e^{-\gamma t}$. The energy falls to $1/e$ after "
  r"$t=1/\gamma$, which in units of the period $T=2\pi/\omega_0$ is "
  r"$\dfrac{t}{T}=\dfrac{\omega_0}{2\pi\gamma}=\dfrac{Q}{2\pi}=\dfrac{100}{6.283}=15.9$ periods. Option "
  r"B, $31.8$, is $Q/\pi$ and is the number of periods for the AMPLITUDE to fall to $1/e$ - exactly "
  r"twice as long, since energy goes as amplitude squared. Distinguishing the two is the whole exercise. "
  r"Option A treats $Q$ itself as a period count, which is the loosest form of the same confusion. The "
  r"cleanest way to remember the definition is through the per-cycle energy budget: $Q=2\pi\times$ "
  r"(energy stored) / (energy lost per cycle), so a $Q$ of $100$ means the oscillator loses about "
  r"$2\pi/100\approx6\%$ of its energy each cycle. Quartz crystals reach $Q\sim10^{6}$ and optical "
  r"cavities far more, which is why both make excellent frequency references.",
  r"Energy ~ exp(-gamma t), tau_E = 1/gamma; periods = Q/(2 pi) = 15.9155. "
  r"Amplitude 1/e takes Q/pi = 31.8310 periods."),

 ("relativity", "relativistic-lagrangian-form",
  r"For a relativistic free particle the correct Lagrangian is",
  [r"$L=\tfrac12mv^{2}$", r"$L=\gamma mc^{2}$", r"$L=\left(\gamma-1\right)mc^{2}$",
   r"$L=-\dfrac{mc^{2}}{\gamma}$"],
  3,
  r"The relativistic Lagrangian is $L=-mc^{2}\sqrt{1-v^{2}/c^{2}}=-mc^{2}/\gamma$, which is NOT the "
  r"kinetic energy and not $T-V$ in the familiar sense. It is validated by the momentum it generates: "
  r"$p=\dfrac{\partial L}{\partial v}=\dfrac{mv}{\sqrt{1-v^{2}/c^{2}}}=\gamma mv$, the correct "
  r"relativistic momentum. The Hamiltonian then follows as "
  r"$H=pv-L=\gamma mc^{2}$, the correct total energy, so the formalism is consistent even though $L$ "
  r"itself has no simple energy interpretation. Option C is the relativistic KINETIC energy, a genuine "
  r"and useful quantity but the wrong object to place in the action. Expanding the correct form for "
  r"small $v$ gives $L\approx-mc^{2}+\tfrac12mv^{2}$, which differs from the Newtonian Lagrangian only "
  r"by the constant $-mc^{2}$ - and an additive constant changes nothing, since it contributes a pure "
  r"boundary term to the action. That is the check worth running on any proposed relativistic "
  r"Lagrangian: it must reduce to $\tfrac12mv^{2}$ up to an irrelevant constant in the non-relativistic "
  r"limit.",
  r"L = -mc^2/gamma; p = dL/dv = gamma m v (correct); H = pv - L = gamma mc^2 (correct). "
  r"Small-v expansion: -mc^2 + (1/2)mv^2."),

 ("lagrangian", "noether-invariance",
  r"A Lagrangian is invariant under the continuous transformation $q\rightarrow q+\epsilon$ for "
  r"infinitesimal constant $\epsilon$. Noether's theorem guarantees that the conserved quantity is",
  [r"the energy", r"the Hamiltonian", r"$\dfrac{\partial L}{\partial\dot{q}}$", r"$\dot{q}$"],
  2,
  r"Invariance under a constant SHIFT of $q$ means $\partial L/\partial q=0$, so $q$ is a cyclic "
  r"coordinate. The Euler-Lagrange equation "
  r"$\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot{q}}=\dfrac{\partial L}{\partial q}=0$ then makes the "
  r"conjugate momentum $p=\partial L/\partial\dot{q}$ a constant of the motion. This is Noether's "
  r"theorem in its simplest incarnation: translational symmetry gives momentum conservation, and by the "
  r"same route rotational symmetry gives angular momentum and time-translation symmetry gives energy. "
  r"Option A and option B name the invariant associated with a different symmetry, namely invariance "
  r"under time translation, which is a separate hypothesis not stated here. Option D is a common but "
  r"revealing error - the VELOCITY is not conserved in general, only the conjugate momentum. The two "
  r"coincide for a free particle, where $p=m\dot{q}$, but part company the moment a velocity-dependent "
  r"interaction appears. A charged particle in a magnetic field is the standard illustration: the "
  r"canonical momentum is $p=m\dot{q}+qA$, and it is that combination, not $m\dot{q}$, which is "
  r"conserved along a symmetry direction.",
  r"dL/dq = 0 -> d/dt(dL/dqdot) = 0 -> p = dL/dqdot conserved. In a magnetic field p = m qdot + qA, "
  r"so canonical and kinetic momentum differ."),

 ("central-orbits", "virial-theorem-time-average",
  r"For a bound system of particles interacting through a potential $V\propto r^{n}$, the time "
  r"averages of kinetic and potential energy satisfy",
  [r"$2\langle T\rangle=n\langle V\rangle$", r"$\langle T\rangle=\langle V\rangle$",
   r"$\langle T\rangle=-\langle V\rangle$", r"$2\langle T\rangle=-n\langle V\rangle$"],
  0,
  r"Starting from the virial $G=\sum_i\mathbf{p}_i\cdot\mathbf{r}_i$ and noting that "
  r"$\langle dG/dt\rangle=0$ for bounded motion, one obtains "
  r"$2\langle T\rangle=-\left\langle\sum\mathbf{F}_i\cdot\mathbf{r}_i\right\rangle$. For a homogeneous "
  r"potential $V\propto r^{n}$, Euler's theorem gives "
  r"$\mathbf{F}\cdot\mathbf{r}=-nV$, so $2\langle T\rangle=n\langle V\rangle$. Testing the two familiar "
  r"cases confirms the sign convention: gravity and the Coulomb attraction have $n=-1$, giving "
  r"$2\langle T\rangle=-\langle V\rangle$, so $\langle T\rangle=-E$ and the total energy is negative as "
  r"a bound orbit demands; the harmonic oscillator has $n=2$, giving "
  r"$\langle T\rangle=\langle V\rangle$, the familiar equipartition between kinetic and potential energy "
  r"in simple harmonic motion. Option B and option C are those two SPECIAL cases quoted as though they "
  r"were the general law, and option D carries the wrong overall sign. The theorem is the standard tool "
  r"for weighing astronomical systems, and its application to the Coma cluster in 1933 gave Zwicky the "
  r"first evidence for dark matter.",
  r"2<T> = n<V> for V ~ r^n. n=-1 (gravity): 2<T> = -<V>, <T> = -E. n=2 (SHO): <T> = <V>."),

 ("constraints", "parametric-resonance-condition",
  r"A pendulum's support is driven vertically at angular frequency $\omega_d$, so that its effective "
  r"length or gravity is modulated. Parametric resonance is STRONGEST when",
  [r"$\omega_d=\omega_0$", r"$\omega_d=\tfrac12\omega_0$",
   r"$\omega_d=2\omega_0$", r"$\omega_d=\sqrt2\,\omega_0$"],
  2,
  r"Parametric driving modulates a PARAMETER of the oscillator rather than applying an external force, "
  r"and the resulting Mathieu equation has its principal instability tongue at "
  r"$\omega_d=2\omega_0$. The reason is geometric: the restoring parameter must be pumped twice per "
  r"oscillation cycle, once at each extreme of the swing, so that energy is injected on both halves of "
  r"the motion. Anyone who has stood on a playground swing has used it - the rider squats and rises "
  r"twice per period, not once. Option A is the trap of importing ordinary DRIVEN resonance, where an "
  r"external force at $\omega_0$ pumps the system; that is a different mechanism entirely, and the "
  r"distinction between forcing a coordinate and modulating a parameter is the point of the question. "
  r"Weaker resonance tongues do exist at $\omega_d=2\omega_0/n$ for integer $n$, but they narrow rapidly "
  r"and require progressively larger modulation depth to overcome damping. A further signature separates "
  r"the two phenomena: parametric resonance grows EXPONENTIALLY from an arbitrarily small initial "
  r"amplitude, whereas ordinary resonance grows only linearly in time.",
  r"Mathieu equation principal instability at omega_d = 2*omega_0; sub-harmonic tongues at "
  r"2*omega_0/n narrow rapidly. Growth is exponential, unlike linear growth in driven resonance."),

 ("fluids", "routhian-cyclic-reduction",
  r"In a system with a cyclic coordinate $\varphi$, the Routhian "
  r"$R=L-p_\varphi\dot{\varphi}$ is used to eliminate that degree of freedom. The Routhian behaves as",
  [r"a Hamiltonian in all variables",
   r"a Lagrangian in all variables, including $\varphi$",
   r"a Hamiltonian in the non-cyclic variables and a Lagrangian in $\varphi$",
   r"a Lagrangian in the remaining non-cyclic variables and a Hamiltonian in $\varphi$"],
  3,
  r"The Routhian is a partial Legendre transform: it swaps only the cyclic velocity "
  r"$\dot{\varphi}$ for its conjugate momentum $p_\varphi$, leaving every other coordinate in "
  r"Lagrangian form. Consequently the non-cyclic coordinates continue to obey ordinary Euler-Lagrange "
  r"equations derived from $R$, while $\varphi$ obeys Hamilton-like equations in which $p_\varphi$ is "
  r"simply a conserved constant. The practical payoff is a genuine reduction in the number of degrees of "
  r"freedom, with $p_\varphi$ demoted from a dynamical variable to a fixed parameter appearing in the "
  r"reduced problem. The most familiar instance is the central-force problem: eliminating the azimuthal "
  r"angle turns a two-dimensional problem into a one-dimensional radial one, and the angular momentum "
  r"reappears inside the effective potential as the centrifugal term "
  r"$L^{2}/2mr^{2}$. Option A describes the FULL Legendre transform, which is the Hamiltonian itself and "
  r"discards the advantage of keeping the remaining coordinates in Lagrangian form. Option C reverses "
  r"which set is treated in which formalism.",
  r"R = L - p_phi*qdot_phi: partial Legendre transform. Non-cyclic coords keep Euler-Lagrange form; "
  r"p_phi is a conserved constant. Central force: centrifugal term L^2/(2mr^2) emerges."),
]

build("emtheory", "EM", "APEX FORGE I - Lienard Power, Guide Dispersion, Gauges & Fresnel",
      EM, "DADBCBACADBC")
build("classical", "CM", "APEX FORGE I - Canonicality, Virial, Parametric Resonance & Routhians",
      CM, "BCADABCABDCD")

SNIP = {"emtheory": "EM", "classical": "CM"}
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
