#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig19.js (APEX FIGURES XIX).
statmech 6 + quantum 6 -- the two worst figure-coverage lanes (33% and 34%).
Figures from /tmp/fig19_svg.json (gen_fig19.py -> svg_fig19.py).
LaTeX lives in r-strings and is emitted via json.dumps; never double backslashes.
"""
import io, json, re
SVG=json.load(open("/tmp/fig19_svg.json")); GEO=json.load(open("/tmp/fig19_geom.json"))
BANK_ID="pf-apex-fig-19"; Q=[]
def add(qid,lane,sub,qtype,stem,opts,ans,sol,tags,fig="",cap=""):
    Q.append({"id":qid,"n":len(Q)+1,"lane":lane,"sub":sub,"type":qtype,"marks":2,"diff":"apex",
      "stem":stem,"figSvg":fig,"figCaption":cap,"opts":opts,"ans":ans,"sol":sol,"tags":tags,
      "correctMarks":2,"wrongMarks":0.66 if qtype=="MCQ" else 0})
F1,F2,F3,F4,F5,F6=(SVG["F1"],SVG["F2"],SVG["F3"],SVG["F4"],SVG["F5"],SVG["F6"])
C1="Three tanh curves and the straight line y = m; intersections are the solutions."
C2="Entropy of a two-level system against upper-state fraction, peaking at half filling."
C3="Heat capacity of two lattice models on logarithmic axes at low temperature."
C4="Two energy branches against a control parameter, with the uncoupled levels dashed."
C5="s-wave phase shift rising through pi/2 at a resonance."
C6="Trial energy against the variational parameter, with the exact ground state marked."

add("AF19-01","statmech","mean-field-theory","MCQ",
 r"""The figure solves the mean-field equation $m=\tanh\!\left(mT_c/T\right)$ graphically: each curve is the right-hand side and the dashed line is $y=m$. Which reading is CORRECT?""",
 [r"""A non-zero solution exists only when the curve leaves the origin with slope greater than $1$, which happens for $T<T_c$""",
  r"""A non-zero solution exists only when the curve leaves the origin with slope less than $1$, which happens for $T>T_c$""",
  r"""All three curves give a non-zero solution; the value of $m$ simply grows as $T$ falls""",
  r"""The curve for $T=T_c$ is tangent to the dashed line at $m=1$, which is what defines the critical point"""],
 0,
 r"""Expanding the right-hand side for small $m$ gives $\tanh(mT_c/T)\approx (T_c/T)m$, so the curve leaves the origin with slope $T_c/T$. If that slope exceeds one the curve starts above the line $y=m$ and, because $\tanh$ saturates below $1$, it must cross back down and meet the line at some $m>0$: that intersection is the spontaneous magnetisation. If the slope is less than one the curve stays below the line for all $m>0$ and the only solution is $m=0$. The condition is therefore $T_c/T>1$, that is $T<T_c$. The claim that every curve gives a non-zero solution is contradicted by the figure itself, where two of the three curves meet the line only at the origin, and the tangency at $T=T_c$ occurs at the origin, not at $m=1$.""",
 ["statmech","ising-model","mean-field","phase-transition"],F1,C1)

add("AF19-02","statmech","spontaneous-magnetisation","NAT",
 r"""For the curve drawn at $T=0.5\,T_c$ in the figure, the non-zero root of $m=\tanh\!\left(mT_c/T\right)$ is $m=$ ................ (three decimal places).""",
 [],"0.940 to 0.975",
 r"""At $T=0.5\,T_c$ the equation is $m=\tanh(2m)$. This is transcendental and must be solved numerically: iterating $m_{n+1}=\tanh(2m_n)$ from $m_0=1$ gives $0.9640$, $0.9583$, $0.9576$, $0.9575$, converging to $m=0.9575$. Graphically it is the intersection marked on the steepest curve, close to but distinctly below saturation. Two traps are worth naming. Setting $m=1$ exactly is wrong — full alignment is reached only as $T\to0$, since $\tanh(2)=0.9640\neq1$. And the root of the linearised equation is $m=0$, which is the unstable solution here: below $T_c$ the ordered root is the stable one.""",
 ["statmech","ising-model","order-parameter","transcendental"],F1,C1)

add("AF19-03","statmech","negative-temperature","MSQ",
 r"""The figure is the entropy of $N$ independent two-level systems (level spacing $\varepsilon$) as a function of the fraction $x$ in the upper state. Points $P$ and $Q$ sit at $x=0.25$ and $x=0.75$. Which statement(s) is/are CORRECT?""",
 [r"""At $P$ the temperature is positive, while at $Q$ it is negative""",
  r"""The maximum entropy is $Nk\ln 2$, reached at $x=0.5$ where the temperature is infinite""",
  r"""A state at $Q$ is hotter than any state with positive temperature: heat flows from $Q$ to any normal system placed in contact with it""",
  r"""The entropy at $Q$ is smaller than at $P$, because a population inversion is a more ordered arrangement"""],
 [0,1,2],
 r"""Temperature enters through $1/T=\partial S/\partial E$, and energy increases with $x$. On the rising part of the curve ($x<0.5$) the slope is positive, so $T>0$; past the peak the slope is negative and $T<0$. The maximum sits at $x=0.5$ where every system is equally likely to be up or down, giving $S=Nk\ln2$ and an infinite temperature because the slope vanishes there. Negative-temperature states are genuinely hotter than any positive-temperature state: adding energy to them lowers their entropy, so contact with a normal system always drives energy out of them. The false statement is the one about the entropy at $Q$. The curve is symmetric about $x=0.5$, so $Q$ and $P$ have exactly the same entropy — an inversion with $75\%$ up is no more ordered than $75\%$ down.""",
 ["statmech","two-level-system","negative-temperature","entropy"],F2,C2)

add("AF19-04","statmech","thermodynamic-temperature","NAT",
 r"""For the same two-level system take $\varepsilon=0.10\ \mathrm{eV}$ and $k=8.617\times10^{-5}\ \mathrm{eV\,K^{-1}}$. At the point $Q$, where the upper-state fraction is $x=0.75$, the thermodynamic temperature is ................ K (round to the nearest kelvin; include the sign).""",
 [],"-1075 to -1038",
 r"""The Boltzmann ratio for two levels is $\dfrac{x}{1-x}=e^{-\varepsilon/kT}$, so $T=\dfrac{-\varepsilon}{k\ln\!\left(x/(1-x)\right)}$. With $x=0.75$ the ratio is $3$, giving $T=\dfrac{-0.10}{8.617\times10^{-5}\times\ln 3}=\dfrac{-0.10}{8.617\times10^{-5}\times1.0986}=-1056\ \mathrm{K}$. The negative sign is the physics, not an arithmetic slip: more systems occupy the upper level than the lower one, which no positive temperature can produce. Dropping the sign and quoting $+1056\ \mathrm{K}$ describes the mirror-image state at $x=0.25$, which is the point $P$ on the figure.""",
 ["statmech","two-level-system","boltzmann-factor","population-inversion"],F2,C2)

add("AF19-05","statmech","debye-model","MCQ",
 r"""The figure compares two models of the lattice heat capacity at low temperature on logarithmic axes. The straight curve has a slope of three decades of $C_V$ per decade of $T$. The correct conclusion is""",
 [r"""the straight curve is the Debye model, whose $C_V\propto T^{3}$ comes from long-wavelength acoustic modes that are always available however low the temperature falls""",
  r"""the straight curve is the Einstein model, since only a power law can appear as a straight line on logarithmic axes""",
  r"""the curved one is the Debye model, its curvature arising from the cutoff at the Debye frequency""",
  r"""both models agree at low temperature and differ only near and above the Debye temperature"""],
 0,
 r"""A power law $C_V\propto T^{n}$ plots as a straight line of slope $n$ on logarithmic axes, so slope three identifies $C_V\propto T^{3}$ — the Debye result. Its physical origin is that the acoustic branch has no energy gap: however low the temperature, there are still long-wavelength phonons with $\hbar\omega\lesssim kT$ available to be excited. The Einstein model gives every oscillator the same frequency $\omega_E$, so its heat capacity carries the factor $e^{-\hbar\omega_E/kT}$ and collapses exponentially — the curve that plunges off the bottom of the panel. That exponential is precisely why the Einstein model fails at low temperature, and the figure shows the two predictions differing by many orders of magnitude there, not agreeing.""",
 ["statmech","debye-model","einstein-model","phonons"],F3,C3)

add("AF19-06","statmech","heat-capacity-calculation","NAT",
 r"""Copper has a Debye temperature of $428\ \mathrm{K}$. Using the low-temperature Debye law $C_V=\dfrac{12\pi^{4}}{5}R\left(\dfrac{T}{\Theta_D}\right)^{3}$ with $R=8.314\ \mathrm{J\,mol^{-1}K^{-1}}$, the molar heat capacity at the marked temperature of $20\ \mathrm{K}$ is ................ $\mathrm{J\,mol^{-1}K^{-1}}$ (three decimal places).""",
 [],"0.190 to 0.207",
 r"""The numerical coefficient is $\dfrac{12\pi^{4}}{5}=233.78$, so $C_V=233.78\times8.314\times\left(\dfrac{20}{428}\right)^{3}$. The ratio is $T/\Theta_D=0.046729$, whose cube is $1.0205\times10^{-4}$, and $233.78\times8.314=1943.6$. Hence $C_V=1943.6\times1.0205\times10^{-4}=0.1983\ \mathrm{J\,mol^{-1}K^{-1}}$. Two traps: the cube must be applied to the ratio, not to $T$ alone, and the Dulong–Petit value $3R=24.9\ \mathrm{J\,mol^{-1}K^{-1}}$ is the high-temperature limit — more than a hundred times larger — so quoting it here mistakes which end of the temperature range the question is about.""",
 ["statmech","debye-model","heat-capacity","low-temperature"],F3,C3)

add("AF19-07","quantum","avoided-crossing","MSQ",
 r"""The figure shows the eigenvalues of $H=\begin{pmatrix}\lambda & V\\ V & -\lambda\end{pmatrix}$ as $\lambda$ is tuned, with $V$ real and fixed; the dashed lines are the levels for $V=0$. Which statement(s) is/are CORRECT?""",
 [r"""The eigenvalues are $E_\pm=\pm\sqrt{\lambda^{2}+V^{2}}$, so the branches never cross for $V\neq0$""",
  r"""The minimum separation is $2|V|$ and occurs at $\lambda=0$""",
  r"""At $\lambda=0$ the eigenstates are the equally weighted combinations $\left(|1\rangle\pm|2\rangle\right)/\sqrt{2}$, so the character of each state is exchanged as $\lambda$ sweeps through zero""",
  r"""Far from $\lambda=0$ the splitting tends to the constant $2|V|$"""],
 [0,1,2],
 r"""Diagonalising gives $E_\pm=\pm\sqrt{\lambda^{2}+V^{2}}$, an expression that can vanish only if $\lambda$ and $V$ both vanish; with $V\neq0$ the two branches are kept apart for every $\lambda$, which is the avoided crossing. The separation $2\sqrt{\lambda^{2}+V^{2}}$ is smallest at $\lambda=0$, where it equals $2|V|$, and there the Hamiltonian is purely off-diagonal so its eigenvectors are the symmetric and antisymmetric combinations — the states swap character as the parameter is swept, which is what makes a slow sweep follow one branch adiabatically. The false statement concerns the far field: as $|\lambda|$ grows the splitting tends to $2|\lambda|$, not to a constant, and each solid branch hugs a dashed line. The figure shows exactly that divergence.""",
 ["quantum","two-level-system","avoided-crossing","perturbation"],F4,C4)

add("AF19-08","quantum","level-splitting","NAT",
 r"""For the system in the figure the minimum gap is $0.70\ \mathrm{eV}$. At the setting $\lambda=0.50\ \mathrm{eV}$ the separation between the two branches is ................ eV (three decimal places).""",
 [],"1.200 to 1.240",
 r"""The minimum gap is $2|V|=0.70\ \mathrm{eV}$, so $V=0.35\ \mathrm{eV}$. The separation at general $\lambda$ is $\Delta E=2\sqrt{\lambda^{2}+V^{2}}=2\sqrt{0.25+0.1225}=2\sqrt{0.3725}=2\times0.61033=1.2207\ \mathrm{eV}$. The point of the question is that the two contributions add in quadrature. Adding them linearly gives $2(0.5+0.35)=1.70\ \mathrm{eV}$, and ignoring the coupling altogether gives the uncoupled value $2\lambda=1.00\ \mathrm{eV}$ — the dashed lines on the figure. Both are wrong, and both are larger or smaller in a way the graph makes visible.""",
 ["quantum","two-level-system","eigenvalues","level-repulsion"],F4,C4)

add("AF19-09","quantum","scattering-phase-shift","MCQ",
 r"""The figure shows an $s$-wave phase shift $\delta_0$ rising through $\pi/2$ as the energy is swept. The behaviour at the marked energy indicates""",
 [r"""a resonance, at which the elastic cross section attains its unitarity-limited maximum $4\pi/k^{2}$""",
  r"""a bound state, since a phase shift of $\pi/2$ signals a pole of the scattering amplitude on the real axis""",
  r"""the Ramsauer–Townsend effect, in which the target becomes transparent""",
  r"""nothing physical: only the value of $\delta_0$ modulo $\pi$ matters, and $\pi/2$ is not distinguished"""],
 0,
 r"""The $s$-wave elastic cross section is $\sigma=\dfrac{4\pi}{k^{2}}\sin^{2}\delta_0$. It is maximal when $\sin^{2}\delta_0=1$, that is $\delta_0=\pi/2$, where it reaches the unitarity bound $4\pi/k^{2}$; a rapid rise of the phase through $\pi/2$ is the standard signature of a resonance. Transparency is the opposite situation — $\delta_0=\pi$ makes $\sin^2\delta_0$ vanish and the cross section drop to zero, which is the Ramsauer–Townsend minimum. A bound state does not appear as a phase of $\pi/2$ at positive energy; by Levinson's theorem it shows up in the total phase change between zero and infinite energy. And $\delta_0=\pi/2$ is far from arbitrary: it is precisely where the cross section peaks.""",
 ["quantum","scattering","phase-shift","resonance"],F5,C5)

add("AF19-10","quantum","cross-section","NAT",
 r"""At an energy where the $s$-wave phase shift is $\delta_0=0.40\ \mathrm{rad}$ and the wave number is $k=1.2\ \mathrm{fm^{-1}}$, with all other partial waves negligible, the elastic cross section is ................ $\mathrm{fm^{2}}$ (three decimal places).""",
 [],"1.300 to 1.350",
 r"""With only $\ell=0$ contributing, $\sigma=\dfrac{4\pi}{k^{2}}\sin^{2}\delta_0$. Here $4\pi/k^{2}=4\pi/1.44=8.7266\ \mathrm{fm^{2}}$ and $\sin 0.40=0.38942$, whose square is $0.15165$. Hence $\sigma=8.7266\times0.15165=1.3234\ \mathrm{fm^{2}}$. The argument of the sine is already in radians, so converting $0.40$ as though it were degrees is a pure error of habit. Replacing $\sin^{2}\delta_0$ by $\delta_0^{2}$ gives $1.396\ \mathrm{fm^{2}}$, which is close here only because the phase is small, and dropping the square altogether gives the badly wrong $3.398\ \mathrm{fm^{2}}$.""",
 ["quantum","scattering","cross-section","partial-waves"],F5,C5)

add("AF19-11","quantum","variational-principle","MSQ",
 r"""The figure plots the expectation value $E(\alpha)=\langle\psi_\alpha|H|\psi_\alpha\rangle$ for a normalised one-parameter trial function, together with the exact ground-state energy. Which statement(s) is/are CORRECT?""",
 [r"""Every point of the curve lies above the exact ground-state energy, and the best estimate is the minimum of the curve""",
  r"""The curve touches the exact value only if the trial family happens to contain the true ground state""",
  r"""The estimate of the energy is more accurate than the trial function itself is, because the error in the energy is second order in the error of the state""",
  r"""Because the minimum lies close to the exact line, the trial function at the minimum must be close to the true ground state everywhere, including at large distances"""],
 [0,1,2],
 r"""Expanding a normalised trial state in exact eigenstates gives $\langle H\rangle=\sum_n|c_n|^{2}E_n\ge E_0\sum_n|c_n|^{2}=E_0$, so no point of the curve can dip below the exact line, and equality requires the trial state to be the ground state itself. Writing the trial state as the true one plus a small admixture shows the energy error is quadratic in that admixture — a mediocre wavefunction still gives a good energy, which is why the variational method is so forgiving. That same insensitivity is what makes the last statement false: a close energy does not certify a close wavefunction. A Gaussian trial function for hydrogen recovers most of the energy yet has entirely the wrong asymptotics, decaying as $e^{-\alpha r^{2}}$ instead of the correct $e^{-r}$, and its cusp at the origin is missing altogether.""",
 ["quantum","variational-method","ground-state","upper-bound"],F6,C6)

add("AF19-12","quantum","variational-energy","NAT",
 r"""For a Gaussian trial function the expectation value works out to $E(\alpha)=\dfrac{3\alpha}{2}-2\sqrt{\dfrac{2\alpha}{\pi}}$ in hartree, where $\alpha$ is the parameter plotted. Minimising over $\alpha$ gives the best Gaussian estimate of the hydrogen ground-state energy. Its value is ................ eV (two decimal places; $1\ \mathrm{hartree}=27.2114\ \mathrm{eV}$, and the answer is negative).""",
 [],"-11.75 to -11.35",
 r"""Differentiate: $\dfrac{dE}{d\alpha}=\dfrac{3}{2}-\sqrt{\dfrac{2}{\pi\alpha}}=0$, so $\alpha^{*}=\dfrac{8}{9\pi}=0.28294$. Substituting back, the two terms are $\dfrac{3\alpha^{*}}{2}=0.42441$ and $2\sqrt{2\alpha^{*}/\pi}=0.84883$, giving $E_{\min}=-0.42441\ \mathrm{hartree}$, which is the tidy closed form $-\dfrac{4}{3\pi}$. In electronvolts that is $-0.42441\times27.2114=-11.55\ \mathrm{eV}$. It sits above the exact $-13.61\ \mathrm{eV}$, as the variational theorem demands, recovering about $85\%$ of the binding energy — a good illustration that a wavefunction of the wrong shape can still capture most of the energy. Reporting $-13.61\ \mathrm{eV}$ answers a different question, and a positive value means the stationary point was mis-evaluated.""",
 ["quantum","variational-method","hydrogen-atom","gaussian-trial"],F6,C6)

# ---------------------------------------------------------------- de-pattern
PERMS={"AF19-01":[3,0,1,2],"AF19-03":[0,2,3,1],"AF19-05":[1,2,0,3],
       "AF19-07":[3,0,1,2],"AF19-09":[1,2,3,0],"AF19-11":[0,3,1,2]}
for q in Q:
    p=PERMS.get(q["id"])
    if not p:
        assert q["type"]=="NAT", q["id"]; continue
    assert sorted(p)==[0,1,2,3]
    old=list(q["opts"]); q["opts"]=[old[i] for i in p]
    q["ans"]=p.index(q["ans"]) if q["type"]=="MCQ" else sorted(p.index(a) for a in q["ans"])
    assert len(set(q["opts"]))==4, q["id"]
POS=re.compile(r"\b[Oo]ption [A-D]\b|\bthe (first|second|third|fourth) option\b")
for q in Q: assert not POS.search(q["sol"]), q["id"]+" positional prose"
keys=[q["ans"] for q in Q if q["type"]=="MCQ"]
assert len(set(keys))==3, "MCQ keys clustered: "+str(keys)
slots=[next(i for i in range(4) if i not in set(q["ans"])) for q in Q if q["type"]=="MSQ"]
assert len(set(slots))==3, "MSQ traps clustered: "+str(slots)
assert len(Q)==12 and sum(1 for q in Q if q["figSvg"])==12
tally={};parts={}
for q in Q:
    tally[q["type"]]=tally.get(q["type"],0)+1; parts[q["lane"]]=parts.get(q["lane"],0)+1
assert tally=={"MCQ":3,"NAT":6,"MSQ":3}, tally
assert parts=={"statmech":6,"quantum":6}, parts
BANK={"id":BANK_ID,
 "label":"APEX FIGURES XIX - statistical and quantum physics: transitions, models, scattering",
 "series":"APEX-GATE","stage":"apex","minted":"2026-08-27","aiGenerated":True,
 "note":("AI-generated GATE-level practice. Twelve figure-based questions built on six verified "
   "diagrams - mean-field graphical solution, two-level entropy and negative temperature, "
   "Debye against Einstein heat capacity, an avoided crossing, an s-wave resonance, and a "
   "variational energy curve. Not a past paper."),
 "durationSec":2400,"totalQ":12,"maxScore":24,
 "figCount":sum(1 for q in Q if q["figSvg"]),"partCounts":parts,"typeTally":tally,"questions":Q}
js=("window.FORGE_BANKS = Object.assign(window.FORGE_BANKS || {}, "
    +json.dumps({BANK_ID:BANK},ensure_ascii=False,indent=1)+");\n")
io.open("/home/user/paperforge-bank-apex-fig19.js","w",encoding="utf-8").write(js)
print("wrote paperforge-bank-apex-fig19.js %d B"%len(js))
print("  types",tally,"lanes",parts,"keys",''.join('ABCD'[k] for k in keys),"trap slots",slots)
