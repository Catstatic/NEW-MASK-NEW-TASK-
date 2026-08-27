#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig21.js (APEX FIGURES XXI).
em 6 + electronics 6 -- the two largest lane deficits under GATE weighting.
NAT-weighted (9 NAT / 2 MSQ / 1 MCQ) to lift the fleet NAT share toward the GATE mix.
"""
import io, json, re
SVG=json.load(open("/tmp/fig21_svg.json")); GEO=json.load(open("/tmp/fig21_geom.json"))
BANK_ID="pf-apex-fig-21"; Q=[]
def add(qid,lane,sub,qtype,stem,opts,ans,sol,tags,fig="",cap=""):
    Q.append({"id":qid,"n":len(Q)+1,"lane":lane,"sub":sub,"type":qtype,"marks":2,"diff":"apex",
      "stem":stem,"figSvg":fig,"figCaption":cap,"opts":opts,"ans":ans,"sol":sol,"tags":tags,
      "correctMarks":2,"wrongMarks":0.66 if qtype=="MCQ" else 0})
H1,H2,H3,H4=SVG["H1"],SVG["H2"],SVG["H3"],SVG["H4"]
CA="Magnitude response of a single-pole low-pass filter on a logarithmic frequency axis."
CB="Input step and the resulting output ramp of an integrator."
CC="Transfer characteristic showing two distinct switching thresholds."
CD="DC load line with the operating point marked."

add("AF21-01","electronics","rc-filter","NAT",
 r"""The figure is the magnitude response of a single-pole RC low-pass filter built from $R=4.7\ \mathrm{k\Omega}$ and $C=10\ \mathrm{nF}$. Its corner frequency, where the response has fallen by $3\ \mathrm{dB}$, is ................ Hz (nearest hertz).""",
 [],"3320 to 3450",
 r"""The corner is at $f_c=\dfrac{1}{2\pi RC}$. With $RC=4.7\times10^{3}\times10\times10^{-9}=4.7\times10^{-5}\ \mathrm{s}$, $f_c=\dfrac{1}{2\pi\times4.7\times10^{-5}}=3386\ \mathrm{Hz}$. At this frequency the reactance of the capacitor equals the resistance, the output is $1/\sqrt2$ of the input, and the phase lag is exactly $45^{\circ}$. The usual slip is to omit the factor $2\pi$ and quote $1/RC=21277\ \mathrm{rad\,s^{-1}}$, which is the angular corner frequency, not the frequency in hertz; the two differ by a factor of $6.28$.""",
 ["electronics","filters","rc-network","cutoff-frequency"],H1,CA)

add("AF21-02","electronics","filter-rolloff","MSQ",
 r"""Concerning the response drawn in the figure, which statement(s) is/are CORRECT?""",
 [r"""Far above the corner the response falls at $20\ \mathrm{dB}$ per decade, which is $6\ \mathrm{dB}$ per octave""",
  r"""At the corner frequency the output amplitude is $1/\sqrt{2}$ of the input and the phase lag is $45^{\circ}$""",
  r"""Cascading two such stages through a buffer would double the asymptotic slope to $40\ \mathrm{dB}$ per decade""",
  r"""At ten times the corner frequency the output is one hundredth of the input in amplitude"""],
 [0,1,2],
 r"""A single pole contributes one factor of $f$ in the denominator at high frequency, so $|H|\propto1/f$: a fall of a factor of ten in amplitude per decade, which is $20\ \mathrm{dB}$ per decade, and since an octave is a factor of two, $20\log_{10}2=6\ \mathrm{dB}$ per octave. At the corner itself $|H|=1/\sqrt2$, the $-3\ \mathrm{dB}$ point, with $45^{\circ}$ of lag. Two buffered stages multiply their transfer functions, doubling the asymptotic slope to $40\ \mathrm{dB}$ per decade. The false statement misreads the decade: at $f=10f_c$ the amplitude ratio is $1/\sqrt{1+100}\approx1/10$, one tenth and not one hundredth. One hundredth would be $-40\ \mathrm{dB}$, which this single-pole filter reaches only at a hundred times the corner.""",
 ["electronics","filters","bode-plot","roll-off"],H1,CA)

add("AF21-03","electronics","integrator","NAT",
 r"""The figure shows an op-amp integrator with $R=100\ \mathrm{k\Omega}$ and $C=10\ \mathrm{nF}$, initially at zero output. A constant input of $-0.50\ \mathrm{V}$ is applied for $2.0\ \mathrm{ms}$ and then removed. The output voltage at the end of that interval is ................ V (two decimal places).""",
 [],"0.94 to 1.06",
 r"""The ideal inverting integrator obeys $V_{out}(t)=-\dfrac{1}{RC}\displaystyle\int_0^{t}V_{in}\,dt'$. Here $RC=100\times10^{3}\times10\times10^{-9}=1.0\ \mathrm{ms}$, so for a constant input the output is a straight ramp of slope $-V_{in}/RC=+0.5/1.0\ \mathrm{ms^{-1}}=500\ \mathrm{V\,s^{-1}}$. After $2.0\ \mathrm{ms}$ the output has reached $500\times2.0\times10^{-3}=1.00\ \mathrm{V}$. The sign follows from the inverting configuration: a negative input drives the output positive, which is what the rising trace shows. Once the input returns to zero the ramp stops and the output holds, since an ideal integrator with no input current has nothing to charge the capacitor further.""",
 ["electronics","op-amp","integrator","time-domain"],H2,CB)

add("AF21-04","electronics","schmitt-trigger","NAT",
 r"""The transfer characteristic in the figure belongs to a non-inverting Schmitt trigger whose output saturates at $\pm12\ \mathrm{V}$, with feedback resistors $R_1=10\ \mathrm{k\Omega}$ (input side) and $R_2=47\ \mathrm{k\Omega}$ (feedback). The width of the hysteresis, that is the separation of the two switching thresholds, is ................ V (three decimal places).""",
 [],"5.02 to 5.20",
 r"""For the non-inverting arrangement the input at which the comparator flips is found by setting the voltage at the non-inverting terminal to zero: $\dfrac{V_{in}}{R_1}+\dfrac{V_{sat}}{R_2}=0$, giving thresholds at $V_{in}=\mp V_{sat}R_1/R_2$. With $V_{sat}=12\ \mathrm{V}$ these are $\pm12\times10/47=\pm2.553\ \mathrm{V}$, so the hysteresis width is $2\times2.553=5.106\ \mathrm{V}$. The point of the circuit is that this gap is deliberate: a noisy input crossing one threshold cannot chatter back across the other until it has moved by the full $5.1\ \mathrm{V}$. Quoting a single threshold, $2.553\ \mathrm{V}$, answers half the question, and inverting the resistor ratio gives the far larger and wrong $56.4\ \mathrm{V}$, which exceeds the supply and should be rejected on inspection.""",
 ["electronics","schmitt-trigger","hysteresis","comparator"],H3,CC)

add("AF21-05","electronics","bjt-biasing","NAT",
 r"""The load line in the figure is that of a voltage-divider-biased common-emitter stage with $V_{CC}=12\ \mathrm{V}$, $R_C=2.2\ \mathrm{k\Omega}$ and $R_E=1.0\ \mathrm{k\Omega}$. If the collector current at the operating point is $1.32\ \mathrm{mA}$, the collector-emitter voltage there is ................ V (two decimal places).""",
 [],"7.60 to 7.90",
 r"""Walking the DC loop from supply to ground, $V_{CE}=V_{CC}-I_C R_C-I_E R_E$. Since $I_E\simeq I_C$ for a transistor of reasonable gain, this is the load line $V_{CE}=V_{CC}-I_C\left(R_C+R_E\right)$. With $I_C=1.32\ \mathrm{mA}$ and $R_C+R_E=3.2\ \mathrm{k\Omega}$, the drop is $1.32\times10^{-3}\times3200=4.22\ \mathrm{V}$, leaving $V_{CE}=12-4.22=7.78\ \mathrm{V}$. The emitter resistor must be included: using $R_C$ alone gives $9.10\ \mathrm{V}$ and places the operating point off the drawn line entirely. The value sits comfortably between saturation and cut-off, which is what a well-designed bias network is for.""",
 ["electronics","bjt","load-line","biasing"],H4,CD)

add("AF21-06","electronics","operating-point","MCQ",
 r"""Still referring to the load line, which statement about the operating point is CORRECT?""",
 [r"""It must lie on the load line, whose ends are set by the supply and the resistors, while its position along that line is set by the base bias""",
  r"""It must lie on the load line, whose position along the line is fixed by the supply voltage alone""",
  r"""It lies off the load line whenever the transistor gain differs from the design value""",
  r"""Placing it at the cut-off end maximises the undistorted output swing"""],
 0,
 r"""The load line is a statement about the external circuit: it is the locus of all $(V_{CE},I_C)$ pairs consistent with $V_{CE}=V_{CC}-I_C(R_C+R_E)$, and its two ends are the saturation and cut-off limits. Where the transistor actually sits along that line is decided by the base bias network, which fixes $I_C$. Changing the gain moves the point along the line rather than off it, because the line is a constraint imposed by the resistors regardless of the device. And the cut-off end is the worst place for a linear amplifier: with almost no quiescent current the negative half of the signal clips immediately. Maximum symmetric swing comes from sitting near the middle, which is where the marked point lies.""",
 ["electronics","bjt","load-line","quiescent-point"],H4,CD)

add("AF21-07","em","magnetic-energy","NAT",
 r"""A toroid of $N=800$ turns is wound on a non-magnetic core of mean radius $R=12\ \mathrm{cm}$ and circular cross-section of radius $a=2.0\ \mathrm{cm}$, and carries $I=2.5\ \mathrm{A}$. Using $L=\dfrac{\mu_0N^{2}a^{2}}{2R}$ with $\mu_0=4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$, the energy stored in the field is ................ mJ (two decimal places).""",
 [],"4.05 to 4.35",
 r"""First the inductance: $L=\dfrac{4\pi\times10^{-7}\times800^{2}\times\left(0.02\right)^{2}}{2\times0.12}=\dfrac{4\pi\times10^{-7}\times640000\times4\times10^{-4}}{0.24}=1.340\ \mathrm{mH}$. Then $U=\tfrac12LI^{2}=0.5\times1.340\times10^{-3}\times6.25=4.19\ \mathrm{mJ}$. The result can be checked independently from the field itself: the mean field is $B=\mu_0NI/2\pi R=3.33\ \mathrm{mT}$, the energy density is $B^{2}/2\mu_0=4.42\ \mathrm{J\,m^{-3}}$, and multiplying by the core volume $2\pi R\times\pi a^{2}=9.48\times10^{-4}\ \mathrm{m^{3}}$ gives the same $4.19\ \mathrm{mJ}$. Forgetting the factor of one half in $\tfrac12LI^{2}$ doubles the answer.""",
 ["em","inductance","magnetic-energy","toroid"],"","")

add("AF21-08","em","dielectric-force","NAT",
 r"""A parallel-plate capacitor has plates of width $w=10\ \mathrm{cm}$ separated by $d=2.0\ \mathrm{mm}$ and is held at a constant $V=200\ \mathrm{V}$. A slab of dielectric constant $\varepsilon_r=4.0$ is partly inserted. The force pulling the slab further in is $F=\dfrac{\varepsilon_0\left(\varepsilon_r-1\right)wV^{2}}{2d}$; its magnitude is ................ $\mu\mathrm{N}$ (two decimal places). Take $\varepsilon_0=8.854\times10^{-12}\ \mathrm{F\,m^{-1}}$.""",
 [],"25.20 to 28.00",
 r"""Substituting directly, $F=\dfrac{8.854\times10^{-12}\times3.0\times0.10\times\left(200\right)^{2}}{2\times2.0\times10^{-3}}$. The numerator is $8.854\times10^{-12}\times3.0\times0.10\times4.0\times10^{4}=1.0625\times10^{-8}$, and dividing by $4.0\times10^{-3}$ gives $F=2.656\times10^{-5}\ \mathrm{N}=26.56\ \mu\mathrm{N}$. Two features are worth noting. The force does not depend on how far the slab is already inserted, because the capacitance varies linearly with insertion depth and the force is its derivative. And the force always pulls the slab inward, since inserting it raises the capacitance and the battery supplies twice the energy the field gains, the surplus appearing as mechanical work.""",
 ["em","dielectrics","capacitor","electrostatic-force"],"","")

add("AF21-09","em","induced-charge","NAT",
 r"""A circular loop of area $25\ \mathrm{cm^{2}}$ and total resistance $0.50\ \Omega$ sits in a uniform field of $0.80\ \mathrm{T}$ perpendicular to its plane. The field is switched off. The total charge that circulates in the loop is ................ mC (two decimal places).""",
 [],"3.80 to 4.20",
 r"""The induced current is $I=-\dfrac{1}{R}\dfrac{d\Phi}{dt}$, so integrating over the whole event gives $q=\displaystyle\int I\,dt=\dfrac{\left|\Delta\Phi\right|}{R}$. The flux change is $\Delta\Phi=BA=0.80\times25\times10^{-4}=2.0\times10^{-3}\ \mathrm{Wb}$, hence $q=2.0\times10^{-3}/0.50=4.0\times10^{-3}\ \mathrm{C}=4.00\ \mathrm{mC}$. The instructive point is what is absent from the answer: the time taken. Switching the field off quickly produces a large brief current and slowly a small prolonged one, but the integral is the same. This is exactly why a ballistic galvanometer, which responds to charge rather than current, measures flux changes so reliably.""",
 ["em","faraday-law","induced-charge","flux"],"","")

add("AF21-10","em","spherical-capacitor","NAT",
 r"""A spherical capacitor has inner radius $a=2.0\ \mathrm{cm}$, outer radius $b=4.0\ \mathrm{cm}$, and the gap is filled with a dielectric of $\varepsilon_r=2.5$. Its capacitance is ................ pF (two decimal places). Take $\varepsilon_0=8.854\times10^{-12}\ \mathrm{F\,m^{-1}}$.""",
 [],"10.60 to 11.60",
 r"""For concentric spheres $C=\dfrac{4\pi\varepsilon_0\varepsilon_r ab}{b-a}$. Here $ab=8.0\times10^{-4}\ \mathrm{m^{2}}$ and $b-a=0.02\ \mathrm{m}$, so $\dfrac{ab}{b-a}=0.04\ \mathrm{m}$. Then $C=4\pi\times8.854\times10^{-12}\times2.5\times0.04=1.113\times10^{-11}\ \mathrm{F}=11.13\ \mathrm{pF}$. A useful sanity check is the isolated-sphere limit: as $b\to\infty$ the expression tends to $4\pi\varepsilon_0\varepsilon_r a$, which for these numbers is $5.6\ \mathrm{pF}$, correctly smaller than the answer since bringing the outer shell closer always increases the capacitance.""",
 ["em","capacitance","dielectrics","spherical-symmetry"],"","")

add("AF21-11","em","zener-regulator","NAT",
 r"""A $5.1\ \mathrm{V}$ Zener diode regulates a $12\ \mathrm{V}$ supply through a series resistor $R_s=220\ \Omega$, feeding a load of $1.0\ \mathrm{k\Omega}$. Assuming the Zener holds exactly $5.1\ \mathrm{V}$, the current through the Zener itself is ................ mA (two decimal places).""",
 [],"25.30 to 27.30",
 r"""The series resistor carries the whole supply current: $I_s=\dfrac{12-5.1}{220}=\dfrac{6.9}{220}=31.36\ \mathrm{mA}$. The load draws $I_L=\dfrac{5.1}{1000}=5.10\ \mathrm{mA}$. Kirchhoff's current law at the junction gives the Zener the remainder, $I_Z=31.36-5.10=26.26\ \mathrm{mA}$. The Zener is therefore the shock absorber of the circuit: if the load were disconnected it would have to swallow the full $31.36\ \mathrm{mA}$, dissipating $5.1\times31.36=160\ \mathrm{mW}$, which is why the power rating must be chosen for the no-load case rather than the nominal one.""",
 ["em","zener-diode","voltage-regulation","kirchhoff"],"","")

add("AF21-12","em","energy-methods","MSQ",
 r"""Concerning the dielectric slab being drawn into the charged capacitor described earlier, which statement(s) is/are CORRECT?""",
 [r"""At constant voltage the battery does work equal to twice the increase in stored field energy, the surplus appearing as mechanical work on the slab""",
  r"""The force is independent of how far the slab has already been inserted, because the capacitance grows linearly with insertion depth""",
  r"""If the capacitor were isolated after charging instead, the slab would still be pulled in, though the stored energy would then decrease""",
  r"""Because the dielectric is unpolarised before insertion, the force arises from the uniform field between the plates rather than from the fringing field at its edge"""],
 [0,1,2],
 r"""With the battery attached, inserting the slab raises $C$ at fixed $V$, so the stored energy $\tfrac12CV^{2}$ rises by $\tfrac12V^{2}\Delta C$ while the battery delivers $V\Delta Q=V^{2}\Delta C$; the difference, another $\tfrac12V^{2}\Delta C$, is the mechanical work. Since $C$ is linear in the insertion depth, its derivative and hence the force are constant. An isolated capacitor also pulls the slab in, but there the stored energy $Q^{2}/2C$ falls as $C$ rises, and that decrease supplies the work. The false statement misplaces the origin of the force: a strictly uniform field exerts no net axial force on the slab, and the attraction comes entirely from the non-uniform fringing field at the edge of the plates acting on the induced polarisation charge.""",
 ["em","dielectrics","energy-methods","fringing-field"],"","")

PERMS={"AF21-02":[0,1,3,2],"AF21-06":[1,2,3,0],"AF21-12":[3,0,1,2]}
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
slots=[next(i for i in range(4) if i not in set(q["ans"])) for q in Q if q["type"]=="MSQ"]
assert len(set(slots))==len(slots), "MSQ traps must not share a slot: "+str(slots)
assert len(Q)==12
tally={};parts={}
for q in Q:
    tally[q["type"]]=tally.get(q["type"],0)+1; parts[q["lane"]]=parts.get(q["lane"],0)+1
assert tally=={"NAT":9,"MSQ":2,"MCQ":1}, tally
assert parts=={"electronics":6,"em":6}, parts
BANK={"id":BANK_ID,
 "label":"APEX FIGURES XXI - electromagnetism and electronics: filters, bias, fields",
 "series":"APEX-GATE","stage":"apex","minted":"2026-08-27","aiGenerated":True,
 "note":("AI-generated GATE-level practice. Numerical-answer weighted set on four verified "
  "diagrams - a single-pole filter response, an integrator waveform, a Schmitt trigger "
  "characteristic and a DC load line - plus field energy, dielectric force, induced charge "
  "and regulation. Not a past paper."),
 "durationSec":2400,"totalQ":12,"maxScore":24,
 "figCount":sum(1 for q in Q if q["figSvg"]),"partCounts":parts,"typeTally":tally,"questions":Q}
js=("window.FORGE_BANKS = Object.assign(window.FORGE_BANKS || {}, "
    +json.dumps({BANK_ID:BANK},ensure_ascii=False,indent=1)+");\n")
io.open("/home/user/paperforge-bank-apex-fig21.js","w",encoding="utf-8").write(js)
print("wrote fig21 %d B  types %s lanes %s figs %d traps %s"%(len(js),tally,parts,BANK["figCount"],slots))
