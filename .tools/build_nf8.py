#!/usr/bin/env python3
# APEX TEXT VIII  (pf-apex-nf-8, stage N8) - 12 non-figure GATE/CSIR-level questions.
# Lane plan: optics x2 (the lone lane at 6) plus one each into the ten lanes at 7,
# so every text lane finishes level at 8.
# Key steering: series MCQ ledger is B-heavy (B:42) and D-light (D:12), so this bank's
# MCQ keys are D,A,D,A; MSQ false options are placed at A,B,B (both under-used).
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

# ---------------- 01  optics / prism-minimum-deviation  (NAT) ----------------
add(id="AN8-01", lane="optics", sub="prism-minimum-deviation", type="NAT",
    stem=r"An equilateral glass prism (apex angle $A=60\,{}^\circ$) has refractive index $n=1.50$. "
         r"At minimum deviation "
         r"$n=\dfrac{\sin\!\left(\dfrac{A+\delta_{\min}}{2}\right)}{\sin\!\left(\dfrac{A}{2}\right)}$. "
         r"The angle of minimum deviation $\delta_{\min}$, in degrees (one decimal place), is",
    opts=[], ans="36.8 to 37.6",
    sol=r"Substituting, $\sin\!\left(\dfrac{60+\delta_{\min}}{2}\right)=1.50\sin30\,{}^\circ=0.750$, so "
        r"$\dfrac{60+\delta_{\min}}{2}=\arcsin(0.750)=48.59\,{}^\circ$ and "
        r"$\delta_{\min}=2(48.59)-60=37.2\,{}^\circ$. "
        r"At minimum deviation the ray passes symmetrically, so the internal refraction angle is "
        r"$A/2=30\,{}^\circ$ at each face and the angle of incidence equals the angle of emergence, "
        r"$i=\dfrac{A+\delta_{\min}}{2}=48.6\,{}^\circ$. Traps: forgetting the halving and computing "
        r"$\arcsin(0.75)-60$, which gives a negative angle; and quoting $48.6\,{}^\circ$, which is the angle "
        r"of INCIDENCE at minimum deviation, not the deviation itself.",
    tags=["prism", "minimum deviation", "refraction"])

# ---------------- 02  optics / fermat-principle  (MCQ, key D) ----------------
add(id="AN8-02", lane="optics", sub="fermat-principle", type="MCQ",
    stem=r"Fermat's principle governs the path taken by a light ray between two fixed points. "
         r"The correct statement of the principle is that the ray follows a path for which the optical path "
         r"length is",
    opts=[r"an absolute minimum, so light always takes the quickest route",
          r"a minimum of the GEOMETRIC path length in space",
          r"a minimum, but only for reflection; refraction instead obeys a maximum principle",
          r"STATIONARY with respect to small variations of the path, which may be a minimum, a maximum or a "
          r"saddle"],
    ans=3,
    sol=r"The principle is a stationarity condition, $\delta\!\int n\,ds=0$, not a minimum condition. The "
        r"minimum case is merely the most familiar one. A clean counterexample: for two points at the foci "
        r"of a concave ELLIPSOIDAL mirror every reflected path has exactly the same length, so the path is "
        r"stationary but not a strict minimum; deform the mirror to lie inside the ellipse and the actual ray "
        r"path becomes a local MAXIMUM among neighbouring paths. Option B fails because the quantity that is "
        r"stationary is the OPTICAL path $\int n\,ds$, weighted by refractive index - which is exactly why "
        r"light bends at an interface instead of running straight. Option C is invented. Written as "
        r"stationarity, Fermat's principle is the optical counterpart of the principle of least action, and "
        r"the same caveat applies there.",
    tags=["Fermat principle", "stationary path", "optical path length"])

# ---------------- 03  em / radiation-pressure  (NAT) ----------------
add(id="AN8-03", lane="em", sub="radiation-pressure", type="NAT",
    stem=r"Sunlight of intensity $S=1361\,\mathrm{W\,m^{-2}}$ falls at normal incidence on a PERFECTLY "
         r"REFLECTING solar sail. Taking $c=3.00\times10^{8}\,\mathrm{m\,s^{-1}}$, the radiation pressure on "
         r"the sail, in micropascals (two decimal places), is",
    opts=[], ans="8.90 to 9.20",
    sol=r"For a perfect absorber the momentum delivered per unit time per unit area is $S/c$. A perfect "
        r"reflector REVERSES the photon momentum, so the impulse is doubled: "
        r"$P=\dfrac{2S}{c}=\dfrac{2(1361)}{3.00\times10^{8}}=9.07\times10^{-6}\,\mathrm{Pa}"
        r"=9.07\,\mu\mathrm{Pa}$. "
        r"The trap is dropping the factor $2$ and quoting $4.54\,\mu\mathrm{Pa}$, the absorbing case. "
        r"For scale, this pressure is about ten orders of magnitude below atmospheric, so a useful sail must "
        r"be enormous and extremely light - but the thrust never runs out, which is what makes the concept "
        r"attractive for long missions. Note also that a reflective sail feels twice the force of a black "
        r"one, so a shiny sail is worth building.",
    tags=["radiation pressure", "photon momentum", "solar sail"])

# ---------------- 04  solid / pauli-paramagnetism  (MCQ, key A) ----------------
add(id="AN8-04", lane="solid", sub="pauli-paramagnetism", type="MCQ",
    stem=r"The conduction electrons of a simple metal give rise to Pauli spin paramagnetism. Compared with "
         r"the Curie paramagnetism of a dilute set of localised moments, the Pauli susceptibility is",
    opts=[r"much smaller and nearly INDEPENDENT of temperature, because only the electrons within about "
          r"$k_BT$ of the Fermi energy can reorient their spins",
          r"much larger, and follows a Curie law $\chi\propto1/T$",
          r"negative, since the conduction electrons are degenerate",
          r"of the same order, because each conduction electron carries one Bohr magneton"],
    ans=0,
    sol=r"A localised moment gains the full Curie response $\chi\propto\mu_B^{2}/k_BT$ because every moment "
        r"is free to align. In a degenerate electron gas the Pauli principle blocks almost all of them: "
        r"flipping a spin deep in the Fermi sea would require an empty state of opposite spin, and there is "
        r"none. Only the fraction $\sim k_BT/E_F$ of electrons near the Fermi surface can respond, so the "
        r"Curie result is suppressed by that factor, giving "
        r"$\chi_{\text{Pauli}}\approx\mu_B^{2}g(E_F)$ - a quantity fixed by the density of states and "
        r"therefore essentially temperature independent. This is precisely why simple metals show weak, "
        r"flat susceptibilities rather than a $1/T$ divergence, ruling out B and D. The response is "
        r"paramagnetic (positive); the smaller Landau diamagnetism of the orbital motion is a separate effect "
        r"of opposite sign and one third the magnitude for free electrons.",
    tags=["Pauli paramagnetism", "density of states", "degeneracy"])

# ---------------- 05  thermo / stefan-boltzmann  (NAT) ----------------
add(id="AN8-05", lane="thermo", sub="stefan-boltzmann", type="NAT",
    stem=r"A tungsten filament of total surface area $1.00\,\mathrm{cm}^{2}$ and emissivity $0.35$ operates "
         r"at $2500\,\mathrm{K}$. Taking "
         r"$\sigma=5.67\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$ and neglecting the power absorbed from the "
         r"surroundings, the radiated power in watts is",
    opts=[], ans="75.5 to 79.5",
    sol=r"$P=\varepsilon\sigma AT^{4}$ with $A=1.00\,\mathrm{cm}^{2}=1.00\times10^{-4}\,\mathrm{m}^{2}$ and "
        r"$T^{4}=(2500)^{4}=3.906\times10^{13}\,\mathrm{K^{4}}$. Then "
        r"$\sigma T^{4}=(5.67\times10^{-8})(3.906\times10^{13})=2.215\times10^{6}\,\mathrm{W\,m^{-2}}$, so "
        r"$P=(0.35)(2.215\times10^{6})(1.00\times10^{-4})=77.5\,\mathrm{W}$ - the right order for a lamp "
        r"filament. Two traps: leaving the area in $\mathrm{cm}^{2}$ inflates the answer by $10^{4}$, and "
        r"omitting the emissivity overstates it by a factor $2.9$. Note the ferocious temperature sensitivity: "
        r"the fourth power means a $10\%$ rise in $T$ lifts the radiated power by $46\%$, which is why "
        r"filament lamps fail by burning out rather than fading.",
    tags=["Stefan-Boltzmann", "emissivity", "grey body"])

# ---------------- 06  relativity / field-transformation  (MSQ, false at A) ----------------
add(id="AN8-06", lane="relativity", sub="field-transformation", type="MSQ",
    stem=r"The electric and magnetic fields mix under a Lorentz boost. Which statement(s) is/are CORRECT?",
    opts=[r"A field that is purely ELECTRIC in one inertial frame can always be made purely MAGNETIC by "
          r"choosing a suitable boost",
          r"The quantity $\mathbf{E}\cdot\mathbf{B}$ has the same value in every inertial frame",
          r"The quantity $E^{2}-c^{2}B^{2}$ has the same value in every inertial frame",
          r"For a plane electromagnetic wave in vacuum, $\mathbf{E}\perp\mathbf{B}$ and $E=cB$ hold in every "
          r"inertial frame"],
    ans=[1, 2, 3],
    sol=r"$\mathbf{E}\cdot\mathbf{B}$ and $E^{2}-c^{2}B^{2}$ are the two independent invariants built from "
        r"the field tensor, so B and C hold. They immediately give D: a plane wave has both invariants equal "
        r"to zero, and since zero is frame independent the perpendicularity and the ratio $E=cB$ survive every "
        r"boost - a light wave looks like a light wave to everyone, though Doppler shifted. "
        r"A is the trap, and the invariants themselves refute it: a purely electric field has "
        r"$E^{2}-c^{2}B^{2}>0$, whereas a purely magnetic field has it negative. No boost can change the sign "
        r"of an invariant, so the two cases are permanently distinct. What IS possible, when "
        r"$\mathbf{E}\cdot\mathbf{B}=0$ and $E<cB$, is transforming a mixed field into a purely magnetic one.",
    tags=["field transformation", "Lorentz invariants", "plane wave"])

# ---------------- 07  atomic / raman-scattering  (MCQ, key D) ----------------
add(id="AN8-07", lane="atomic", sub="raman-scattering", type="MCQ",
    stem=r"Vibrational Raman scattering is compared with infrared absorption for small molecules. "
         r"Which statement is CORRECT?",
    opts=[r"At room temperature the anti-Stokes lines are more intense than the Stokes lines",
          r"A vibration is Raman active only if it changes the permanent electric dipole moment, the same "
          r"requirement as for infrared absorption",
          r"The Raman SHIFT of a given line depends on the wavelength of the exciting laser",
          r"A vibration is Raman active if it changes the POLARIZABILITY, so the homonuclear molecule "
          r"$\mathrm{N}_2$ is Raman active although it is infrared inactive"],
    ans=3,
    sol=r"The two techniques obey different selection rules: infrared absorption needs an oscillating "
        r"DIPOLE, whereas Raman needs an oscillating POLARIZABILITY. A homonuclear diatomic such as "
        r"$\mathrm{N}_2$ or $\mathrm{O}_2$ has no dipole moment at any bond length and is infrared silent, "
        r"yet stretching it certainly changes how easily the electron cloud distorts, so it scatters Raman "
        r"light - which is how atmospheric nitrogen is detected by lidar. This makes B wrong and D right; for "
        r"molecules with a centre of symmetry the two techniques are in fact mutually exclusive, the rule of "
        r"mutual exclusion. A is inverted: anti-Stokes scattering starts from a thermally EXCITED vibrational "
        r"level, whose population is smaller by $e^{-h\nu/k_BT}$, so anti-Stokes lines are the weaker ones - "
        r"and their intensity ratio is a genuine optical thermometer. C confuses shift with wavelength: the "
        r"shift is a fixed molecular frequency, so the scattered line moves with the laser while the "
        r"DIFFERENCE stays put.",
    tags=["Raman scattering", "polarizability", "Stokes and anti-Stokes"])

# ---------------- 08  classical / adiabatic-invariant  (MCQ, key A) ----------------
add(id="AN8-08", lane="classical", sub="adiabatic-invariant", type="MCQ",
    stem=r"A simple pendulum of length $L$ swings with small amplitude and total energy $E$. The string is "
         r"threaded through a small hole in the ceiling and pulled up VERY slowly - slowly compared with the "
         r"oscillation period - until the length is $L/4$. The final energy of the oscillation is",
    opts=[r"$2E$", r"$4E$", r"$E/2$", r"$E$, since the process is slow and no heat is supplied"],
    ans=0,
    sol=r"For a slowly varying oscillator the ACTION $J=E/\omega$ is an adiabatic invariant, so "
        r"$E\propto\omega$. Since $\omega=\sqrt{g/L}$, shortening the string to $L/4$ doubles the frequency "
        r"and therefore doubles the oscillation energy: $E_f=2E$. "
        r"Option D is the trap and it is a genuinely tempting one - 'adiabatic' suggests nothing is added. "
        r"But the hand pulling the string does work: the tension has to overcome not just gravity but also "
        r"the centripetal requirement of the swinging bob, and averaged over a cycle that extra work is "
        r"exactly what feeds the oscillation. Option B comes from assuming $E\propto\omega^{2}$. The same "
        r"invariant explains why the magnetic moment of a charged particle is conserved in a slowly varying "
        r"field, the basis of magnetic mirror confinement.",
    tags=["adiabatic invariant", "action", "slow variation"])

# ---------------- 09  statmech / grand-canonical  (MSQ, false at B) ----------------
add(id="AN8-09", lane="statmech", sub="grand-canonical", type="MSQ",
    stem=r"A system is described by the grand canonical ensemble at temperature $T$ and chemical potential "
         r"$\mu$, with grand partition function "
         r"$\Xi=\sum_N e^{\beta\mu N}Z_N$. Which statement(s) is/are CORRECT?",
    opts=[r"The mean particle number follows from "
          r"$\langle N\rangle=k_BT\dfrac{\partial\ln\Xi}{\partial\mu}$",
          r"The particle number of the system is held FIXED at its mean value, only the energy fluctuating",
          r"The mean occupation of a single-particle level of energy $\varepsilon$ for fermions is "
          r"$\dfrac{1}{e^{\beta(\varepsilon-\mu)}+1}$",
          r"The grand potential is $\Omega=-k_BT\ln\Xi$, and equals $-PV$ for a homogeneous system"],
    ans=[0, 2, 3],
    sol=r"A is the standard identity obtained by differentiating $\ln\Xi$ with respect to $\mu$; C is the "
        r"Fermi-Dirac distribution, which drops out of the grand ensemble in one line because each level can "
        r"be treated as an independent subsystem exchanging particles with the reservoir - that "
        r"factorisation is the main reason the ensemble is used at all. D is the definition of the grand "
        r"potential together with the Euler relation. B is the trap: the whole point of the grand canonical "
        r"ensemble is that the system exchanges PARTICLES as well as energy with the reservoir, so $N$ "
        r"fluctuates, with $\langle(\Delta N)^{2}\rangle=k_BT\,\partial\langle N\rangle/\partial\mu$. Those "
        r"fluctuations are relatively negligible as $N\to\infty$, which is why the three ensembles agree in "
        r"the thermodynamic limit - but 'negligible' is not 'fixed'.",
    tags=["grand canonical", "chemical potential", "number fluctuations"])

# ---------------- 10  mathphys / error-propagation  (NAT) ----------------
add(id="AN8-10", lane="mathphys", sub="error-propagation", type="NAT",
    stem=r"The acceleration due to gravity is obtained from a pendulum using $g=\dfrac{4\pi^{2}L}{T^{2}}$. "
         r"The measurements are $L=1.00\,\mathrm{m}$ with an uncertainty of $0.01\,\mathrm{m}$, and "
         r"$T=2.00\,\mathrm{s}$ with an uncertainty of $0.02\,\mathrm{s}$. Treating the two errors as "
         r"INDEPENDENT and combining them in quadrature, the percentage uncertainty in $g$ is",
    opts=[], ans="2.15 to 2.35",
    sol=r"For a product of powers the fractional errors combine as "
        r"$\left(\dfrac{\sigma_g}{g}\right)^{2}=\left(\dfrac{\sigma_L}{L}\right)^{2}"
        r"+\left(2\dfrac{\sigma_T}{T}\right)^{2}$, the exponent $2$ on $T$ appearing as a MULTIPLIER on its "
        r"fractional error. Here $\sigma_L/L=1.0\%$ and $\sigma_T/T=1.0\%$, so the period contributes "
        r"$2.0\%$ and $\sigma_g/g=\sqrt{1.0^{2}+2.0^{2}}=\sqrt{5}=2.24\%$. "
        r"Two traps: adding linearly to get $3.0\%$, which is the correct answer only for a worst-case bound "
        r"rather than independent random errors; and forgetting the factor $2$ to get "
        r"$\sqrt{2}=1.41\%$. The lesson for the experiment is that timing dominates the error budget, so it "
        r"pays to time many swings at once rather than to measure the length more carefully.",
    tags=["error propagation", "quadrature", "fractional uncertainty"])

# ---------------- 11  nuclear / beta-spectrum  (MSQ, false at B) ----------------
add(id="AN8-11", lane="nuclear", sub="beta-spectrum", type="MSQ",
    stem=r"The electrons emitted in nuclear $\beta^{-}$ decay are observed to have a CONTINUOUS energy "
         r"spectrum, unlike the discrete lines of $\alpha$ and $\gamma$ emission. Which statement(s) is/are "
         r"CORRECT?",
    opts=[r"The spectrum extends from zero up to a sharp endpoint energy",
          r"The continuous spectrum shows that energy is not conserved in an individual $\beta$ decay, only "
          r"on average",
          r"The endpoint energy equals the $Q$-value of the decay, once the negligible nuclear recoil is "
          r"ignored",
          r"The decay is a three-body process, the antineutrino sharing the released energy with the "
          r"electron"],
    ans=[0, 2, 3],
    sol=r"A and C describe the observation and its interpretation: the endpoint is reached in the rare "
        r"configuration where the antineutrino carries away essentially nothing, so the electron takes the "
        r"full $Q$. D is Pauli's resolution - a third, nearly massless neutral particle shares the energy "
        r"continuously, which also rescues angular momentum conservation, since a two-body decay of a "
        r"spin-$\tfrac12$ nucleus into a nucleus plus an electron cannot balance the spin. "
        r"B is the trap. It was a serious proposal - Bohr suggested exactly this - but it is WRONG, and the "
        r"experimental confirmation of the neutrino settled the matter. Precision measurement of the spectrum "
        r"shape right at the endpoint remains the leading laboratory probe of the neutrino mass, since a "
        r"non-zero mass would round off the very tip.",
    tags=["beta decay", "neutrino", "endpoint energy"])

# ---------------- 12  electronics / slew-rate  (NAT) ----------------
add(id="AN8-12", lane="electronics", sub="slew-rate", type="NAT",
    stem=r"An operational amplifier has a slew rate of $0.50\,\mathrm{V\,\mu s^{-1}}$. It is required to "
         r"deliver an undistorted sinusoidal output of AMPLITUDE $10\,\mathrm{V}$ (that is, "
         r"$20\,\mathrm{V}$ peak to peak). The full-power bandwidth, in kHz (one decimal place), is",
    opts=[], ans="7.7 to 8.2",
    sol=r"For $v(t)=V_p\sin(2\pi ft)$ the steepest slope is $\left|dv/dt\right|_{\max}=2\pi fV_p$, occurring "
        r"at the zero crossing. Undistorted output requires this to stay within the slew rate, so "
        r"$f_{\max}=\dfrac{\mathrm{SR}}{2\pi V_p}"
        r"=\dfrac{0.50\times10^{6}}{2\pi(10)}=7.96\times10^{3}\,\mathrm{Hz}=8.0\,\mathrm{kHz}$. "
        r"Traps: using the peak-to-peak value $20\,\mathrm{V}$ halves the answer to $4.0\,\mathrm{kHz}$, and "
        r"omitting the $2\pi$ inflates it to $50\,\mathrm{kHz}$. Note that slew-rate limiting is a "
        r"LARGE-SIGNAL, nonlinear effect and is quite distinct from the small-signal gain-bandwidth product: "
        r"the same amplifier can be perfectly linear at $100\,\mathrm{kHz}$ provided the amplitude is small "
        r"enough. Exceeding the limit turns the sine into a triangle wave.",
    tags=["slew rate", "full-power bandwidth", "large-signal limit"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-8",
    "label": "APEX TEXT VIII \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N8",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 8. Minimum deviation and Fermat stationarity, radiation pressure, Pauli "
            "paramagnetism, Stefan-Boltzmann, Lorentz field invariants, Raman selection rules, adiabatic "
            "invariants, the grand ensemble, error propagation, the beta spectrum and slew-rate limiting. "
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
      "window.FORGE_BANKS[\"pf-apex-nf-8\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf8.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
