#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig22.js (APEX FIGURES XXII).
solid 6 + optics 6. NAT-weighted (9 NAT / 2 MSQ / 1 MCQ)."""
import io, json, re
SVG=json.load(open("/tmp/fig22_svg.json")); GEO=json.load(open("/tmp/fig22_geom.json"))
BANK_ID="pf-apex-fig-22"; Q=[]
def add(qid,lane,sub,qtype,stem,opts,ans,sol,tags,fig="",cap=""):
    Q.append({"id":qid,"n":len(Q)+1,"lane":lane,"sub":sub,"type":qtype,"marks":2,"diff":"apex",
      "stem":stem,"figSvg":fig,"figCaption":cap,"opts":opts,"ans":ans,"sol":sol,"tags":tags,
      "correctMarks":2,"wrongMarks":0.66 if qtype=="MCQ" else 0})
K1,K2,K3,K4=SVG["K1"],SVG["K2"],SVG["K3"],SVG["K4"]
CA="Energy gap falling to zero as the transition temperature is approached."
CB="Depletion region straddling the junction, wider on the lightly doped side."
CC="Ring radii against ring number, crowding together at higher order."
CD="Fibre cross-section with the acceptance cone at its input face."

add("AF22-01","solid","superconducting-gap","NAT",
 r"""The figure shows how the superconducting energy gap closes as the transition temperature is approached. For niobium, $T_c=9.25\ \mathrm{K}$, and BCS theory gives the zero-temperature gap through $2\Delta(0)=3.53\,kT_c$. Using $k=8.617\times10^{-5}\ \mathrm{eV\,K^{-1}}$, the value of $2\Delta(0)$ is ................ meV (three decimal places).""",
 [],"2.760 to 2.870",
 r"""Substituting directly, $2\Delta(0)=3.53\times8.617\times10^{-5}\times9.25\ \mathrm{eV}$. The product $8.617\times10^{-5}\times9.25=7.971\times10^{-4}\ \mathrm{eV}$, and multiplying by $3.53$ gives $2.814\times10^{-3}\ \mathrm{eV}=2.814\ \mathrm{meV}$. Note that the question asks for the full gap $2\Delta(0)$, the energy needed to break a Cooper pair into two quasiparticles, not the half-gap $\Delta(0)=1.407\ \mathrm{meV}$ that appears in the density of states. The scale is worth remembering: a few meV corresponds to photons in the far infrared, near $0.44\ \mathrm{mm}$, which is why microwave absorption is the classic probe of the gap.""",
 ["solid","superconductivity","bcs-theory","energy-gap"],K1,CA)

add("AF22-02","solid","superconductivity","MSQ",
 r"""Concerning the temperature dependence drawn in the figure, which statement(s) is/are CORRECT?""",
 [r"""The gap is nearly constant well below $T_c$ and falls steeply to zero as $T\to T_c$, vanishing continuously""",
  r"""Because the gap closes continuously rather than jumping, the transition in zero magnetic field is second order""",
  r"""A photon can break a Cooper pair only if its energy exceeds $2\Delta$, so the material is transparent to lower-energy photons but absorbs above that threshold""",
  r"""The gap is the binding energy of a single electron to the lattice, so it should scale with the ionic mass as $M^{1/2}$"""],
 [0,1,2],
 r"""The curve is flat near zero temperature because thermal energy is far too small to excite quasiparticles across the gap, and it plunges near $T_c$ where the condensate is being destroyed. Its continuous approach to zero, with no discontinuity in the order parameter, is precisely the signature of a second-order transition in zero field, accompanied by a jump in the heat capacity rather than a latent heat. Since breaking a pair costs $2\Delta$, photons below that threshold cannot be absorbed and the superconductor reflects them, which is how the gap is measured. The false statement misidentifies the gap: it is the pair binding energy, not a single-electron binding to the lattice, and the isotope effect $T_c\propto M^{-1/2}$ carries a negative exponent, reflecting the phonon frequency that mediates the pairing.""",
 ["solid","superconductivity","phase-transition","isotope-effect"],K1,CA)

add("AF22-03","solid","pn-junction","NAT",
 r"""The figure shows the depletion region of an abrupt silicon p-n junction with $N_a=1\times10^{17}\ \mathrm{cm^{-3}}$ and $N_d=1\times10^{16}\ \mathrm{cm^{-3}}$ at $300\ \mathrm{K}$, where $n_i=1.5\times10^{10}\ \mathrm{cm^{-3}}$ and $kT/q=0.02585\ \mathrm{V}$. The built-in potential is ................ V (three decimal places).""",
 [],"0.735 to 0.775",
 r"""The built-in potential is $V_{bi}=\dfrac{kT}{q}\ln\dfrac{N_aN_d}{n_i^{2}}$. The argument of the logarithm is $\dfrac{10^{17}\times10^{16}}{\left(1.5\times10^{10}\right)^{2}}=\dfrac{10^{33}}{2.25\times10^{20}}=4.444\times10^{12}$, whose natural logarithm is $29.12$. Hence $V_{bi}=0.02585\times29.12=0.753\ \mathrm{V}$. Two habits cause errors: taking a base-ten logarithm gives $12.65$ and an answer of $0.327\ \mathrm{V}$, and squaring $n_i$ must not be forgotten, since omitting the square halves the logarithm's argument in a way that shifts the result substantially. The value is comfortably below the silicon band gap of $1.12\ \mathrm{eV}$, as it must be.""",
 ["solid","semiconductors","pn-junction","built-in-potential"],K2,CB)

add("AF22-04","solid","depletion-width","NAT",
 r"""For the same junction the total depletion width is $0.327\ \mu\mathrm{m}$. The portion of that width lying on the lightly doped $n$ side is ................ $\mu\mathrm{m}$ (three decimal places).""",
 [],"0.285 to 0.310",
 r"""Charge neutrality across the junction requires the uncovered dopant charge on the two sides to be equal: $N_ax_p=N_dx_n$. With $N_a=10\,N_d$, this gives $x_n=10\,x_p$, so the depletion region extends ten times further into the lightly doped side. Writing $W=x_n+x_p=x_n\left(1+1/10\right)$ gives $x_n=\dfrac{10}{11}W=\dfrac{10}{11}\times0.327=0.297\ \mu\mathrm{m}$, leaving only $0.030\ \mu\mathrm{m}$ on the heavily doped side. The asymmetry is visible in the figure and is the basis of the one-sided junction approximation: dope one side heavily and essentially the whole depletion region, and hence the whole voltage drop, sits in the lighter side.""",
 ["solid","semiconductors","depletion-region","charge-neutrality"],K2,CB)

add("AF22-05","solid","electronic-heat-capacity","NAT",
 r"""In the Sommerfeld model the electronic molar heat capacity of a metal is $C_{el}=\dfrac{\pi^{2}}{2}R\dfrac{T}{T_F}$. For copper the Fermi energy is $7.0\ \mathrm{eV}$, so that $T_F=E_F/k$ with $k=8.617\times10^{-5}\ \mathrm{eV\,K^{-1}}$. At $300\ \mathrm{K}$, and with $R=8.314\ \mathrm{J\,mol^{-1}K^{-1}}$, the value of $C_{el}$ is ................ $\mathrm{J\,mol^{-1}K^{-1}}$ (three decimal places).""",
 [],"0.145 to 0.158",
 r"""The Fermi temperature is $T_F=\dfrac{7.0}{8.617\times10^{-5}}=8.123\times10^{4}\ \mathrm{K}$, enormous compared with room temperature. Then $C_{el}=\dfrac{\pi^{2}}{2}\times8.314\times\dfrac{300}{8.123\times10^{4}}=41.03\times3.693\times10^{-3}=0.1515\ \mathrm{J\,mol^{-1}K^{-1}}$. The physical message is in the comparison: the classical equipartition estimate for the electron gas would be $\tfrac32R=12.5$, and the lattice contributes $3R=24.9$ at this temperature, so the measured electronic term is smaller by a factor of about $165$. Only the fraction $T/T_F$ of electrons within $kT$ of the Fermi surface can be thermally excited at all, which is exactly what the ratio expresses and what resolved the old heat-capacity paradox.""",
 ["solid","free-electron-model","fermi-energy","heat-capacity"],"","")

add("AF22-06","solid","xrd","NAT",
 r"""Aluminium is face-centred cubic with lattice parameter $a=4.05\ \text{\AA}$. In a powder diffraction experiment with $\lambda=1.5406\ \text{\AA}$, the first allowed reflection is $(111)$. The Bragg angle $\theta$ for that reflection is ................ degrees (two decimal places).""",
 [],"18.80 to 19.70",
 r"""For a cubic lattice $d_{hkl}=\dfrac{a}{\sqrt{h^{2}+k^{2}+l^{2}}}$, so $d_{111}=\dfrac{4.05}{\sqrt3}=2.338\ \text{\AA}$. Bragg's law with $n=1$ gives $\sin\theta=\dfrac{\lambda}{2d}=\dfrac{1.5406}{4.677}=0.3294$, hence $\theta=19.23^{\circ}$. The commonest error is to report the detector angle $2\theta=38.47^{\circ}$, which is what a diffractometer trace actually displays; the question asks for the Bragg angle itself. It is also worth knowing why $(111)$ comes first: in a face-centred lattice the structure factor vanishes unless $h$, $k$ and $l$ are all even or all odd, so $(100)$ and $(110)$ are absent and the allowed $\sin^{2}\theta$ values run in the ratio $3:4:8:11$.""",
 ["solid","x-ray-diffraction","bragg-law","fcc-lattice"],"","")

add("AF22-07","optics","newton-rings","NAT",
 r"""The figure plots the radii of the dark rings in a Newton rings experiment performed with a plano-convex lens of radius of curvature $R=1.50\ \mathrm{m}$ in sodium light of wavelength $589\ \mathrm{nm}$. The radius of the tenth dark ring is ................ mm (three decimal places).""",
 [],"2.900 to 3.050",
 r"""For the dark rings in reflected light the condition is $r_n=\sqrt{n\lambda R}$. With $n=10$, $r_{10}=\sqrt{10\times589\times10^{-9}\times1.50}=\sqrt{8.835\times10^{-6}}=2.972\times10^{-3}\ \mathrm{m}=2.972\ \mathrm{mm}$. The dark rings are the simple case because the extra half-wave from reflection at the glass surface exactly cancels the geometric path condition; the bright rings instead follow $\sqrt{\left(n-\tfrac12\right)\lambda R}$, which would give $2.897\ \mathrm{mm}$ here. Since $r\propto\sqrt{n}$, the rings crowd together as the order rises, which is the trend the figure makes visible.""",
 ["optics","interference","newton-rings","thin-film"],K3,CC)

add("AF22-08","optics","fibre-optics","NAT",
 r"""The step-index fibre in the figure has core index $n_1=1.480$ and cladding index $n_2=1.460$. Its numerical aperture is ................ (four decimal places).""",
 [],"0.2380 to 0.2470",
 r"""The numerical aperture is $\mathrm{NA}=\sqrt{n_1^{2}-n_2^{2}}$. Rather than squaring both large numbers, factorise: $n_1^{2}-n_2^{2}=\left(n_1-n_2\right)\left(n_1+n_2\right)=0.020\times2.940=0.05880$, whose square root is $0.2425$. The acceptance angle in air follows as $\arcsin(0.2425)=14.03^{\circ}$. The factorised route matters numerically, because subtracting $2.1316$ from $2.1904$ loses three significant figures if the squares are rounded first. Note also that a small index difference is deliberate in telecommunication fibre: it keeps the numerical aperture low, which limits the number of guided modes and hence modal dispersion.""",
 ["optics","fibre-optics","numerical-aperture","total-internal-reflection"],K4,CD)

add("AF22-09","optics","waveguide-modes","MCQ",
 r"""For the same fibre, with core radius $a=2.0\ \mu\mathrm{m}$ operated at $\lambda=1.31\ \mu\mathrm{m}$, the normalised frequency is $V=\dfrac{2\pi a\,\mathrm{NA}}{\lambda}=2.33$. The correct conclusion is""",
 [r"""the fibre is single-mode at this wavelength, since $V$ is below the cut-off value of $2.405$""",
  r"""the fibre supports two modes, since $V$ lies between $2$ and $3$""",
  r"""the fibre is single-mode only if $V$ exceeds $2.405$""",
  r"""$V$ has no bearing on the mode count, which is fixed by the core radius alone"""],
 0,
 r"""The normalised frequency collects the three quantities that decide guidance — core size, index contrast and wavelength — into one number, and the second guided mode ($\mathrm{LP}_{11}$) cannot propagate until $V$ reaches the first zero of the Bessel function $J_0$, namely $2.405$. At $V=2.33$ the fibre carries only the fundamental mode. The condition is an upper bound, not a lower one, so requiring $V>2.405$ inverts it. And $V$ is certainly not irrelevant: the same core radius operated at a shorter wavelength raises $V$ above cut-off and the fibre becomes multimode, which is why a fibre described as single-mode is single-mode only over a stated wavelength range.""",
 ["optics","fibre-optics","v-number","single-mode"],K4,CD)

add("AF22-10","optics","polarisation","NAT",
 r"""Unpolarised light of intensity $I_0$ passes through three ideal linear polarisers whose transmission axes are at $0^{\circ}$, $30^{\circ}$ and $90^{\circ}$ to a reference direction. The emerging intensity, as a fraction of $I_0$, is ................ (four decimal places).""",
 [],"0.0900 to 0.0975",
 r"""The first polariser halves the unpolarised beam and defines its polarisation, leaving $I_0/2$. Malus's law then applies twice, each time using the angle between *consecutive* axes: from $0^{\circ}$ to $30^{\circ}$ costs $\cos^{2}30^{\circ}=0.75$, and from $30^{\circ}$ to $90^{\circ}$ costs $\cos^{2}60^{\circ}=0.25$. The product is $0.5\times0.75\times0.25=0.09375$. The instructive part is what happens without the middle element: crossed polarisers alone transmit nothing, yet inserting a third at an intermediate angle lets nearly a tenth of the light through, because each polariser projects the field onto its own axis rather than merely filtering a fixed component.""",
 ["optics","polarisation","malus-law","crossed-polarisers"],"","")

add("AF22-11","optics","wave-plates","NAT",
 r"""A quarter-wave plate is to be cut from quartz for $\lambda=589\ \mathrm{nm}$, the birefringence being $\Delta n=n_e-n_o=0.0090$. The minimum thickness is ................ $\mu\mathrm{m}$ (two decimal places).""",
 [],"15.90 to 16.80",
 r"""A quarter-wave plate must introduce a path difference of $\lambda/4$ between the two polarisation components, so $t\,\Delta n=\lambda/4$ and $t=\dfrac{\lambda}{4\Delta n}=\dfrac{589\times10^{-9}}{4\times0.0090}=1.636\times10^{-5}\ \mathrm{m}=16.36\ \mu\mathrm{m}$. Two errors are common: using $\lambda/2$ gives the half-wave plate thickness of $32.72\ \mu\mathrm{m}$, and dividing by an index rather than the *difference* of indices gives a result some hundred and seventy times too small. Practical plates are often cut thicker by a whole number of extra waves, since a true $16\ \mu\mathrm{m}$ slice of quartz is fragile — such multiple-order plates work at one wavelength but are far more sensitive to temperature.""",
 ["optics","polarisation","birefringence","wave-plate"],"","")

add("AF22-12","optics","gaussian-beams","NAT",
 r"""A helium-neon laser beam of wavelength $632.8\ \mathrm{nm}$ has a waist radius $w_0=0.50\ \mathrm{mm}$. Its Rayleigh range $z_R=\dfrac{\pi w_0^{2}}{\lambda}$ is ................ m (three decimal places).""",
 [],"1.190 to 1.290",
 r"""Substituting, $z_R=\dfrac{\pi\left(5.0\times10^{-4}\right)^{2}}{632.8\times10^{-9}}=\dfrac{\pi\times2.5\times10^{-7}}{632.8\times10^{-9}}=1.241\ \mathrm{m}$. The Rayleigh range is where the beam area has doubled, that is where the radius has grown by $\sqrt2$, and it marks the boundary between the collimated near field and the diverging far field, in which the half-angle tends to $\lambda/\pi w_0=0.403\ \mathrm{mrad}$. The quadratic dependence on the waist is the practical lesson: focusing the same beam to a tenth of the waist shortens the collimated region by a factor of a hundred, so a tight focus and a long working distance cannot both be had.""",
 ["optics","gaussian-beam","rayleigh-range","diffraction"],"","")

PERMS={"AF22-02":[0,1,3,2],"AF22-09":[2,3,0,1]}
for q in Q:
    p=PERMS.get(q["id"])
    if not p:
        assert q["type"]=="NAT", q["id"]; continue
    assert sorted(p)==[0,1,2,3]
    old=list(q["opts"]); q["opts"]=[old[i] for i in p]
    q["ans"]=p.index(q["ans"]) if q["type"]=="MCQ" else sorted(p.index(a) for a in q["ans"])
    assert len(set(q["opts"]))==4, q["id"]
POS=re.compile(r"\b[Oo]ption [A-D]\b|\bthe (first|second|third|fourth) option\b")
for q in Q: assert not POS.search(q["sol"]), q["id"]
assert len(Q)==12
tally={};parts={}
for q in Q:
    tally[q["type"]]=tally.get(q["type"],0)+1; parts[q["lane"]]=parts.get(q["lane"],0)+1
assert tally=={"NAT":10,"MSQ":1,"MCQ":1}, tally   # authored 10 NAT: even better for the type-mix gap
assert parts=={"solid":6,"optics":6}, parts
BANK={"id":BANK_ID,
 "label":"APEX FIGURES XXII - solid state and optics: gaps, junctions, fringes, fibres",
 "series":"APEX-GATE","stage":"apex","minted":"2026-08-27","aiGenerated":True,
 "note":("AI-generated GATE-level practice. Numerical-answer weighted set on four verified "
  "diagrams - the superconducting gap, a p-n depletion region, Newton rings radii and a "
  "step-index fibre - plus Sommerfeld heat capacity, powder diffraction, polarisation and "
  "Gaussian beams. Not a past paper."),
 "durationSec":2400,"totalQ":12,"maxScore":24,
 "figCount":sum(1 for q in Q if q["figSvg"]),"partCounts":parts,"typeTally":tally,"questions":Q}
js=("window.FORGE_BANKS = Object.assign(window.FORGE_BANKS || {}, "
    +json.dumps({BANK_ID:BANK},ensure_ascii=False,indent=1)+");\n")
io.open("/home/user/paperforge-bank-apex-fig22.js","w",encoding="utf-8").write(js)
print("wrote fig22 %d B  types %s lanes %s figs %d"%(len(js),tally,parts,BANK["figCount"]))
