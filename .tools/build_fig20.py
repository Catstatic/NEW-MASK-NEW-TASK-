#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig20.js (APEX FIGURES XX).
em 6 + thermo 6 -- the two largest lane deficits under exam weighting.
Figures from /tmp/fig20_svg.json (gen_fig20.py -> svg_fig20.py).
"""
import io, json, re
SVG=json.load(open("/tmp/fig20_svg.json")); GEO=json.load(open("/tmp/fig20_geom.json"))
BANK_ID="pf-apex-fig-20"; Q=[]
def add(qid,lane,sub,qtype,stem,opts,ans,sol,tags,fig="",cap=""):
    Q.append({"id":qid,"n":len(Q)+1,"lane":lane,"sub":sub,"type":qtype,"marks":2,"diff":"apex",
      "stem":stem,"figSvg":fig,"figCaption":cap,"opts":opts,"ans":ans,"sol":sol,"tags":tags,
      "correctMarks":2,"wrongMarks":0.66 if qtype=="MCQ" else 0})
G1,G2,G3,G4,G5,G6=(SVG["G1"],SVG["G2"],SVG["G3"],SVG["G4"],SVG["G5"],SVG["G6"])
C1="Voltage envelope along a mismatched line, with the maximum and minimum marked."
C2="Skin depth of copper against frequency on logarithmic axes."
C3="A full hysteresis loop with the remanence and coercivity marked."
C4="Two cycles between the same reservoirs on the temperature-entropy plane."
C5="Net radiant flux against surface temperature for a grey surface."
C6="Vapour pressure as ln P against reciprocal temperature, with two states marked."

add("AF20-01","em","standing-waves","MCQ",
 r"""The figure shows the voltage envelope on a lossless line of characteristic impedance $Z_0=50\ \Omega$ terminated by a mismatched load. Which statement is CORRECT?""",
 [r"""Successive maxima are half a wavelength apart, and the ratio of the maximum to the minimum is the standing wave ratio""",
  r"""Successive maxima are a full wavelength apart, and the ratio of the maximum to the minimum is the reflection coefficient""",
  r"""The envelope would be flat for any purely reactive load, since such a load absorbs no power""",
  r"""The minima reach zero whenever the load is complex"""],
 0,
 r"""The forward and reflected waves accumulate a relative phase $2\beta z$, so the envelope $|1+\Gamma e^{-2i\beta z}|$ repeats when $2\beta z$ advances by $2\pi$, that is every half wavelength — exactly the spacing drawn. Its extremes are $1+|\Gamma|$ and $1-|\Gamma|$, whose ratio defines $\mathrm{VSWR}=(1+|\Gamma|)/(1-|\Gamma|)$; that ratio is not $|\Gamma|$ itself. A purely reactive load is the worst case rather than the flat one: it reflects everything, $|\Gamma|=1$, and the envelope swings between $2$ and $0$ with infinite standing wave ratio. Minima reach zero only in that total-reflection case, not merely because the load is complex — here the minimum is clearly non-zero.""",
 ["em","transmission-line","standing-wave","impedance-matching"],G1,C1)

add("AF20-02","em","vswr","NAT",
 r"""The line in the figure has $Z_0=50\ \Omega$ and is terminated by $Z_L=(25+j75)\ \Omega$. The voltage standing wave ratio is ................ (three decimal places).""",
 [],"6.700 to 7.010",
 r"""The reflection coefficient is $\Gamma=\dfrac{Z_L-Z_0}{Z_L+Z_0}=\dfrac{-25+j75}{75+j75}$. Multiplying by the conjugate of the denominator gives $\Gamma=\dfrac{1}{3}+\dfrac{2}{3}j$, so $|\Gamma|=\sqrt{1/9+4/9}=\sqrt{5}/3=0.74536$. Then $\mathrm{VSWR}=\dfrac{1+|\Gamma|}{1-|\Gamma|}=\dfrac{1.74536}{0.25464}=6.854$. The modulus must be taken before forming the ratio: using the real part alone, or forgetting that $\Gamma$ is complex for a reactive load, collapses the answer to a much smaller value. As a check, the fraction of incident power delivered is $1-|\Gamma|^{2}=0.444$, so more than half the power is reflected — consistent with the deep minima drawn.""",
 ["em","transmission-line","reflection-coefficient","vswr"],G1,C1)

add("AF20-03","em","skin-effect","MSQ",
 r"""The figure plots the skin depth of copper against frequency on logarithmic axes. Which statement(s) is/are CORRECT?""",
 [r"""The straight line has slope $-\tfrac12$, since $\delta=\sqrt{2/\omega\mu\sigma}\propto f^{-1/2}$""",
  r"""Raising the frequency by a factor of $100$ reduces the skin depth by a factor of $10$""",
  r"""At high frequency the resistance of a round wire rises faster than the direct-current value, because the current is confined to a thin annulus near the surface""",
  r"""A better conductor has a larger skin depth at a given frequency"""],
 [0,1,2],
 r"""The skin depth is $\delta=\sqrt{2/\omega\mu\sigma}$, so on logarithmic axes $\log\delta=-\tfrac12\log f+\text{const}$: a straight line of slope $-\tfrac12$, exactly as drawn. A hundredfold rise in frequency therefore divides $\delta$ by $\sqrt{100}=10$, which the figure shows as one decade of fall for two decades of frequency. Because the current crowds into a surface layer of thickness $\delta$, the effective cross section shrinks and the resistance grows roughly as $\sqrt{f}$ once $\delta$ is much smaller than the wire radius — the reason for litz wire and hollow conductors. The false statement inverts the dependence on conductivity: $\delta\propto1/\sqrt{\sigma}$, so a better conductor confines the current to a *thinner* layer, which is why copper has a smaller skin depth than a poorer metal.""",
 ["em","skin-effect","conductors","high-frequency"],G2,C2)

add("AF20-04","em","skin-depth","NAT",
 r"""For copper take $\sigma=5.96\times10^{7}\ \mathrm{S\,m^{-1}}$ and $\mu=\mu_0=4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$. At the marked frequency of $1\ \mathrm{MHz}$ the skin depth is ................ $\mu\mathrm{m}$ (two decimal places).""",
 [],"64.20 to 66.20",
 r"""Use $\delta=\sqrt{\dfrac{2}{\omega\mu\sigma}}$ with $\omega=2\pi\times10^{6}=6.2832\times10^{6}\ \mathrm{s^{-1}}$. The product is $\omega\mu\sigma=6.2832\times10^{6}\times4\pi\times10^{-7}\times5.96\times10^{7}=4.7062\times10^{8}$, so $\delta=\sqrt{2/4.7062\times10^{8}}=\sqrt{4.2497\times10^{-9}}=6.519\times10^{-5}\ \mathrm{m}=65.19\ \mu\mathrm{m}$. The equivalent form $\delta=1/\sqrt{\pi f\mu\sigma}$ gives the same number and avoids one factor of two. The usual slip is to insert $f$ where $\omega$ belongs, which inflates the result by $\sqrt{2\pi}=2.51$ to about $163\ \mu\mathrm{m}$.""",
 ["em","skin-effect","conductivity","penetration-depth"],G2,C2)

add("AF20-05","em","hysteresis","MCQ",
 r"""The figure is one full traverse of the hysteresis loop of a ferromagnet, with the remanence and coercivity marked. The energy interpretation of the loop is""",
 [r"""the area enclosed is the energy dissipated per unit volume per cycle, so a narrow loop suits a transformer core and a wide one suits a permanent magnet""",
  r"""the area enclosed is the energy stored per unit volume, recovered in full each cycle""",
  r"""the area enclosed is proportional to the remanence alone, the coercivity affecting only the switching speed""",
  r"""the area enclosed vanishes for a soft ferromagnet, which is why soft materials show no hysteresis at all"""],
 0,
 r"""The work done per unit volume by the magnetising field over a cycle is $\oint H\,dB$, which is the area enclosed by the loop and is dissipated as heat. That single fact settles the engineering choice: a transformer core is cycled fifty times a second and must waste as little as possible, so it is made of a soft material with a narrow loop, whereas a permanent magnet must resist demagnetisation and therefore needs a large coercivity and a wide loop. The area is not recoverable stored energy — if it were, there would be no hysteresis loss at all. Nor does it depend on the remanence alone; both the height and the width of the loop matter. And a soft ferromagnet has a narrow loop, not a vanishing one, so its loss is small but finite.""",
 ["em","ferromagnetism","hysteresis","core-loss"],G3,C3)

add("AF20-06","thermo","hysteresis-loss","NAT",
 r"""A transformer core of volume $2.0\times10^{-3}\ \mathrm{m^{3}}$ is built from a material whose loop, idealised as a rectangle, has saturation $B_s=1.2\ \mathrm{T}$ and coercivity $H_c=80\ \mathrm{A\,m^{-1}}$, so that the enclosed area is $4B_sH_c$. Operating at $50\ \mathrm{Hz}$, the power dissipated as hysteresis loss is ................ W (two decimal places).""",
 [],"37.60 to 39.20",
 r"""The area of the idealised rectangular loop is $4B_sH_c=4\times1.2\times80=384\ \mathrm{J\,m^{-3}}$ per cycle. Multiplying by the volume gives $384\times2.0\times10^{-3}=0.768\ \mathrm{J}$ per cycle, and at $50$ cycles per second the power is $0.768\times50=38.40\ \mathrm{W}$. The factor of four is the trap: the loop spans $B$ from $-B_s$ to $+B_s$ and $H$ from $-H_c$ to $+H_c$, so its area is $2B_s\times2H_c$, not $B_sH_c$. Using the smaller figure gives a quarter of the answer, $9.6\ \mathrm{W}$. Note also that this is only the hysteresis part of the core loss; eddy currents add a further contribution that grows as the square of the frequency.""",
 ["thermo","hysteresis","energy-dissipation","transformer"],G3,C3)

add("AF20-07","thermo","entropy-generation","MSQ",
 r"""The figure shows a reversible cycle and an irreversible one operating between reservoirs at $600\ \mathrm{K}$ and $300\ \mathrm{K}$, drawn on the temperature-entropy plane. Which statement(s) is/are CORRECT?""",
 [r"""The reversible cycle is the rectangle whose corners touch both reservoir temperatures, and its efficiency is $1-300/600=0.500$""",
  r"""The irreversible cycle transfers heat across a finite temperature difference, so its working fluid never reaches either reservoir temperature""",
  r"""For any engine between these reservoirs the efficiency cannot exceed $0.500$, whatever the working substance""",
  r"""The irreversible cycle can be made to match the reversible efficiency by enlarging its area on the diagram"""],
 [0,1,2],
 r"""On a temperature-entropy diagram a Carnot cycle is a rectangle, since its two isothermal legs are horizontal and its two adiabatic legs are vertical; touching both reservoir temperatures gives $\eta=1-T_C/T_H=1-300/600=0.500$. The second cycle is drawn inside those limits precisely because real heat transfer needs a temperature difference to drive it: the fluid must be cooler than the hot reservoir while absorbing heat and warmer than the cold one while rejecting it. Carnot's theorem then caps every engine between the same reservoirs at $0.500$, independently of the working substance. The false statement is the last: enlarging the area of the irreversible cycle increases the work but also the heat absorbed and the entropy generated, and no such rearrangement can beat the reversible bound.""",
 ["thermo","carnot-cycle","entropy","second-law"],G4,C4)

add("AF20-08","thermo","irreversibility","NAT",
 r"""An engine between the same two reservoirs absorbs $Q_H=1000\ \mathrm{J}$ from the hot reservoir at $600\ \mathrm{K}$, delivers $W=350\ \mathrm{J}$ of work, and rejects the rest to the cold reservoir at $300\ \mathrm{K}$. The entropy generated in the universe per cycle is ................ $\mathrm{J\,K^{-1}}$ (three decimal places).""",
 [],"0.480 to 0.520",
 r"""Energy conservation fixes the heat rejected: $Q_C=Q_H-W=1000-350=650\ \mathrm{J}$. Over a cycle the engine itself returns to its initial state, so all the entropy change is in the reservoirs: $\Delta S=\dfrac{Q_C}{T_C}-\dfrac{Q_H}{T_H}=\dfrac{650}{300}-\dfrac{1000}{600}=2.1667-1.6667=0.500\ \mathrm{J\,K^{-1}}$. It is positive, as the second law requires for an irreversible engine; a Carnot engine would deliver $500\ \mathrm{J}$ and generate exactly zero. The lost work is $T_C\Delta S=300\times0.500=150\ \mathrm{J}$, precisely the shortfall between $500$ and $350\ \mathrm{J}$ — a useful consistency check, and a reminder that the sign convention must place the rejected heat as a gain for the cold reservoir.""",
 ["thermo","entropy-generation","second-law","lost-work"],G4,C4)

add("AF20-09","thermo","radiation","NAT",
 r"""The figure gives the net radiant flux from a grey surface of emissivity $\varepsilon=0.85$ to large surroundings at $300\ \mathrm{K}$. At the marked surface temperature of $800\ \mathrm{K}$, the net flux is ................ $\mathrm{kW\,m^{-2}}$ (two decimal places). Take $\sigma=5.670\times10^{-8}\ \mathrm{W\,m^{-2}K^{-4}}$.""",
 [],"18.90 to 19.80",
 r"""For a grey surface exchanging with large surroundings, $q=\varepsilon\sigma\left(T_1^{4}-T_2^{4}\right)$. Here $T_1^{4}=800^{4}=4.0960\times10^{11}$ and $T_2^{4}=300^{4}=8.100\times10^{9}$, whose difference is $4.0150\times10^{11}$. Then $q=0.85\times5.670\times10^{-8}\times4.0150\times10^{11}=1.935\times10^{4}\ \mathrm{W\,m^{-2}}=19.35\ \mathrm{kW\,m^{-2}}$. Two traps are common. Omitting the surroundings term gives $19.74\ \mathrm{kW\,m^{-2}}$ — only two per cent high here because of the fourth power, but badly wrong when the two temperatures are close, as the figure shows by the flux vanishing at $300\ \mathrm{K}$. Subtracting the temperatures before raising to the fourth power is far worse, since $\left(T_1-T_2\right)^{4}\neq T_1^{4}-T_2^{4}$.""",
 ["thermo","stefan-boltzmann","radiation","emissivity"],G5,C5)

add("AF20-10","thermo","radiative-transfer","MCQ",
 r"""Still with the figure, the curve rises steeply and meets zero at $300\ \mathrm{K}$. The correct statement about this behaviour is""",
 [r"""the net flux vanishes at $300\ \mathrm{K}$ because emission and absorption balance in thermal equilibrium, and the steep rise reflects the fourth power of temperature""",
  r"""the net flux vanishes at $300\ \mathrm{K}$ because a grey surface stops emitting once it reaches the temperature of its surroundings""",
  r"""the curve is a straight line at high temperature, since $q$ becomes proportional to $T_1$ once $T_1\gg T_2$""",
  r"""doubling the emissivity would double the temperature at which the flux vanishes"""],
 0,
 r"""At $300\ \mathrm{K}$ the surface and the surroundings are at the same temperature, so the surface still radiates vigorously but absorbs exactly as much as it emits, and the *net* exchange is zero — detailed balance, not silence. The steepness comes from the $T^{4}$ law: raising the surface from $300$ to $800\ \mathrm{K}$ multiplies the emitted flux by $(800/300)^{4}\approx50$. That same fourth power rules out the straight-line claim, since for $T_1\gg T_2$ the flux tends to $\varepsilon\sigma T_1^{4}$, which is a quartic and not a linear function. And the emissivity scales the whole curve without moving its zero: the balance point is fixed by the surroundings at $300\ \mathrm{K}$, whatever the value of $\varepsilon$.""",
 ["thermo","radiation","detailed-balance","stefan-boltzmann"],G5,C5)

add("AF20-11","thermo","clausius-clapeyron","NAT",
 r"""The figure plots $\ln P$ against $1/T$ for water, a straight line whose slope is $-L_v/R$. Taking $L_v=40.66\ \mathrm{kJ\,mol^{-1}}$, $R=8.314\ \mathrm{J\,mol^{-1}K^{-1}}$ and the normal boiling point $373.15\ \mathrm{K}$ at $101.3\ \mathrm{kPa}$, the boiling temperature at the marked pressure of $80\ \mathrm{kPa}$ is ................ degrees Celsius (two decimal places).""",
 [],"92.60 to 94.20",
 r"""Integrating the Clausius–Clapeyron equation with a constant latent heat gives $\ln\dfrac{P_1}{P_0}=-\dfrac{L_v}{R}\left(\dfrac{1}{T_1}-\dfrac{1}{T_0}\right)$. Here $\ln(80/101.3)=-0.23621$ and $R/L_v=8.314/40660=2.0448\times10^{-4}$, so $\dfrac{1}{T_1}=\dfrac{1}{373.15}+2.0448\times10^{-4}\times0.23621=2.6799\times10^{-3}+4.8300\times10^{-5}=2.7282\times10^{-3}$. Hence $T_1=366.54\ \mathrm{K}=93.39\ ^\circ\mathrm{C}$. The sign is where marks are lost: a lower pressure must give a lower boiling point, so $1/T$ must increase. Getting the sign backwards yields about $107\ ^\circ\mathrm{C}$, which the figure immediately contradicts — the $80\ \mathrm{kPa}$ point lies to the right of the $101.3\ \mathrm{kPa}$ point, at larger $1/T$.""",
 ["thermo","clausius-clapeyron","phase-equilibrium","vapour-pressure"],G6,C6)

add("AF20-12","thermo","phase-transitions","MSQ",
 r"""Concerning the straight line drawn in the figure and the approximations behind it, which statement(s) is/are CORRECT?""",
 [r"""The slope is $-L_v/R$, so measuring it yields the latent heat of vaporisation""",
  r"""The line is straight only if $L_v$ is treated as independent of temperature and the vapour as ideal""",
  r"""The derivation also neglects the molar volume of the liquid beside that of the vapour""",
  r"""The same straight line continues through the critical point, where the latent heat is largest"""],
 [0,1,2],
 r"""Starting from $\dfrac{dP}{dT}=\dfrac{L_v}{T\Delta V}$ and replacing $\Delta V$ by the vapour volume alone — legitimate because the vapour is some three orders of magnitude larger than the liquid — and then using $V=RT/P$ for an ideal vapour, one obtains $\dfrac{d\ln P}{d(1/T)}=-\dfrac{L_v}{R}$. Every step is an approximation: the plot is straight only while $L_v$ is roughly constant and the vapour roughly ideal. The false statement concerns the critical point, and it fails twice over. The latent heat does not grow towards $T_c$ — it falls, vanishing exactly at the critical point where the liquid and vapour become indistinguishable — and the vaporisation curve terminates there rather than continuing, so no straight line can pass through it.""",
 ["thermo","clausius-clapeyron","latent-heat","critical-point"],G6,C6)

PERMS={"AF20-01":[3,0,1,2],"AF20-03":[0,1,3,2],"AF20-05":[1,2,0,3],
       "AF20-07":[0,3,1,2],"AF20-10":[1,2,3,0],"AF20-12":[3,0,1,2]}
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
keys=[q["ans"] for q in Q if q["type"]=="MCQ"]
assert len(set(keys))==3, "MCQ keys clustered: "+str(keys)
slots=[next(i for i in range(4) if i not in set(q["ans"])) for q in Q if q["type"]=="MSQ"]
assert len(set(slots))==3, "MSQ traps clustered: "+str(slots)
assert len(Q)==12 and sum(1 for q in Q if q["figSvg"])==12
tally={};parts={}
for q in Q:
    tally[q["type"]]=tally.get(q["type"],0)+1; parts[q["lane"]]=parts.get(q["lane"],0)+1
assert tally=={"MCQ":3,"NAT":6,"MSQ":3}, tally
assert parts=={"em":5,"thermo":7}, parts
BANK={"id":BANK_ID,
 "label":"APEX FIGURES XX - electromagnetism and thermal physics: lines, loops, cycles",
 "series":"APEX-GATE","stage":"apex","minted":"2026-08-27","aiGenerated":True,
 "note":("AI-generated GATE-level practice. Twelve figure-based questions built on six verified "
   "diagrams - a standing-wave envelope, the skin depth of copper, a hysteresis loop, two cycles "
   "on the temperature-entropy plane, radiant exchange with surroundings, and a "
   "Clausius-Clapeyron plot. Not a past paper."),
 "durationSec":2400,"totalQ":12,"maxScore":24,
 "figCount":sum(1 for q in Q if q["figSvg"]),"partCounts":parts,"typeTally":tally,"questions":Q}
js=("window.FORGE_BANKS = Object.assign(window.FORGE_BANKS || {}, "
    +json.dumps({BANK_ID:BANK},ensure_ascii=False,indent=1)+");\n")
io.open("/home/user/paperforge-bank-apex-fig20.js","w",encoding="utf-8").write(js)
print("wrote paperforge-bank-apex-fig20.js %d B"%len(js))
print("  types",tally,"lanes",parts,"keys",''.join('ABCD'[k] for k in keys),"traps",slots)
