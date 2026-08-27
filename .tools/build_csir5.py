#!/usr/bin/env python3
# APEX CSIR V  -  pf-apex-csir-5  -  stage C5
# CSIR-NET native: 5 x Part B (+3.5/-0.875), 7 x Part C (+5/-1.25)
# Every item 4-option single-correct MCQ.
# Key pattern pre-planned NON-CYCLIC: C,A,D,B,C,B,D,A,C,D,B,A
# All numbers verified in sympy/numpy; constants cross-checked to literature.
import json
import re

Q = []


def add(part, lane, sub, stem, opts, ans, sol, tags):
    cm = 3.5 if part == "B" else 5.0
    wm = 0.875 if part == "B" else 1.25
    Q.append({
        "id": "AC5-%02d" % (len(Q) + 1),
        "n": len(Q) + 1,
        "part": part,
        "lane": lane,
        "sub": sub,
        "type": "MCQ",
        "marks": cm,
        "diff": "apex",
        "stem": stem,
        "figSvg": "",
        "opts": opts,
        "ans": ans,
        "sol": sol,
        "tags": tags,
        "correctMarks": cm,
        "wrongMarks": wm,
    })


# ----------------------------------------------------------------- PART B ---
# key C
add("B", "quantum", "raising operator acting on an angular momentum state",
    r"For an angular momentum eigenstate $|l,m\rangle$ with $l=2$ and $m=1$, the action of the raising "
    r"operator $L_{+}=L_x+iL_y$ gives",
    [r"$\sqrt{6}\,\hbar\,|2,2\rangle$", r"$\sqrt{2}\,\hbar\,|2,2\rangle$",
     r"$2\hbar\,|2,2\rangle$", r"$\sqrt{6}\,\hbar\,|2,1\rangle$"],
    2,
    r"The ladder relation is "
    r"$L_{\pm}|l,m\rangle=\hbar\sqrt{l(l+1)-m(m\pm1)}\;|l,m\pm1\rangle$. For the raising operator with "
    r"$l=2$, $m=1$: $l(l+1)=6$ and $m(m+1)=1\times2=2$, so the coefficient is "
    r"$\hbar\sqrt{6-2}=\hbar\sqrt{4}=2\hbar$, and the state is promoted to $|2,2\rangle$. Option A is the "
    r"trap of using $m(m-1)=0$, which belongs to the LOWERING operator and would give $\sqrt{6}\,\hbar$; "
    r"the sign inside the radical flips with the direction of the ladder, and mixing the two is the "
    r"standard error. Option D keeps the state unchanged, forgetting that $L_{+}$ is not diagonal. A "
    r"reliable check is the ceiling condition: applying $L_{+}$ once more to $|2,2\rangle$ must give "
    r"exactly zero, since $l(l+1)-m(m+1)=6-6=0$ - the ladder terminates at $m=l$, which is what makes the "
    r"spectrum finite. Note also that $L_{+}$ is NOT Hermitian and is not an observable; it is a "
    r"bookkeeping device whose adjoint is $L_{-}$, and only the combinations $L_x$ and $L_y$ correspond "
    r"to measurable quantities.",
    ["ladder operators", "angular momentum", "raising and lowering"])

# key A
add("B", "statmech", "characteristic speeds of the Maxwell distribution",
    r"For a gas obeying the Maxwell-Boltzmann speed distribution, the most probable speed "
    r"$v_{\mathrm{mp}}$, the mean speed $\bar{v}$ and the root-mean-square speed $v_{\mathrm{rms}}$ "
    r"satisfy",
    [r"$v_{\mathrm{mp}}<\bar{v}<v_{\mathrm{rms}}$ in the ratio $1:1.128:1.225$",
     r"$v_{\mathrm{mp}}<\bar{v}<v_{\mathrm{rms}}$ in the ratio $1:1.225:1.128$",
     r"$v_{\mathrm{rms}}<\bar{v}<v_{\mathrm{mp}}$ in the ratio $1:1.128:1.225$",
     r"all three are equal"],
    0,
    r"The three speeds follow from the distribution "
    r"$f(v)\propto v^{2}e^{-mv^{2}/2k_BT}$: maximising $f$ gives "
    r"$v_{\mathrm{mp}}=\sqrt{2k_BT/m}$, the first moment gives $\bar{v}=\sqrt{8k_BT/\pi m}$, and the "
    r"second moment gives $v_{\mathrm{rms}}=\sqrt{3k_BT/m}$. Dividing through by $v_{\mathrm{mp}}$, the "
    r"ratios are $1:\sqrt{4/\pi}:\sqrt{3/2}=1:1.128:1.225$. The ordering "
    r"$v_{\mathrm{mp}}<\bar{v}<v_{\mathrm{rms}}$ is not accidental and does not need to be memorised: the "
    r"distribution has a long high-speed tail, so the mean is pulled ABOVE the peak, and the "
    r"root-mean-square weights large speeds more heavily still, pushing it higher again. Option B "
    r"transposes the two numerical factors while keeping the correct ordering, which is the subtle trap. "
    r"Option C reverses the ordering entirely, and can be rejected on the qualitative tail argument "
    r"alone. For nitrogen at $300\,\mathrm{K}$ these evaluate to $422$, $476$ and "
    r"$517\,\mathrm{m\,s^{-1}}$ respectively - all comparable to the speed of sound in air, which is no "
    r"coincidence, since sound propagates by molecular collisions.",
    ["Maxwell distribution", "characteristic speeds", "moments"])

# key D
add("B", "em", "work done removing a charge from a grounded plane",
    r"A point charge $q=1.0\,\mathrm{nC}$ is held at a distance $d=0.10\,\mathrm{m}$ above an infinite "
    r"grounded conducting plane. The work that must be done to remove the charge to infinity is",
    [r"$4.49\times10^{-8}\,\mathrm{J}$", r"$2.25\times10^{-7}\,\mathrm{J}$",
     r"$8.99\times10^{-8}\,\mathrm{J}$", r"$2.25\times10^{-8}\,\mathrm{J}$"],
    3,
    r"The plane is replaced by an image charge $-q$ at depth $d$ below the surface, so the attractive "
    r"force at separation $2d$ is $F=\dfrac{1}{4\pi\epsilon_0}\dfrac{q^{2}}{(2d)^{2}}$. The work done "
    r"against it in withdrawing the charge is "
    r"$W=\displaystyle\int_{d}^{\infty}\frac{q^{2}}{4\pi\epsilon_0(2z)^{2}}dz"
    r"=\frac{q^{2}}{16\pi\epsilon_0 d}=\frac{1}{4\pi\epsilon_0}\frac{q^{2}}{4d}$. Numerically, "
    r"$\dfrac{8.988\times10^{9}\times10^{-18}}{0.4}=2.25\times10^{-8}\,\mathrm{J}$. Option A is the trap "
    r"and it is the classic one: it quotes the interaction energy of a genuine charge PAIR, "
    r"$-q^{2}/4\pi\epsilon_0(2d)$, which is twice too large in magnitude. The factor of two arises "
    r"because the image is not a real charge - it moves as the charge moves, and only half the naive pair "
    r"energy is recovered as work. Equivalently, the energy is stored in the field of the half-space "
    r"above the conductor only. Option B is the FORCE at the initial position in newtons, not an energy, "
    r"and a units check disposes of it immediately.",
    ["method of images", "grounded plane", "work and energy"])

# key B
add("B", "nuclear", "Q value of free neutron beta decay",
    r"Using $m_nc^{2}=939.565\,\mathrm{MeV}$, $m_pc^{2}=938.272\,\mathrm{MeV}$ and "
    r"$m_ec^{2}=0.511\,\mathrm{MeV}$, the maximum kinetic energy of the electron emitted in free neutron "
    r"decay $n\rightarrow p+e^{-}+\bar{\nu}_e$ is closest to",
    [r"$1.293\,\mathrm{MeV}$", r"$0.782\,\mathrm{MeV}$",
     r"$0.391\,\mathrm{MeV}$", r"$1.804\,\mathrm{MeV}$"],
    1,
    r"The $Q$ value is the total rest-mass energy released: "
    r"$Q=m_nc^{2}-m_pc^{2}-m_ec^{2}=939.565-938.272-0.511=0.782\,\mathrm{MeV}$, taking the antineutrino "
    r"as massless. The electron's kinetic energy spectrum is continuous from zero up to an ENDPOINT equal "
    r"to $Q$, reached when the antineutrino carries away essentially nothing; the proton recoil is "
    r"negligible because it is some two thousand times heavier than the electron. Option A is the trap of "
    r"stopping at the neutron-proton mass difference, $1.293\,\mathrm{MeV}$, and forgetting that an "
    r"electron must also be CREATED, which costs a further $0.511\,\mathrm{MeV}$ of rest energy. Option C "
    r"halves the result, as though the two light particles shared the energy equally - they do not, and "
    r"the whole point of the continuous spectrum is that the sharing varies event by event. The narrowness "
    r"of the margin matters physically: because $Q$ is only $0.78\,\mathrm{MeV}$, the free neutron lives "
    r"about $880\,\mathrm{s}$, whereas a neutron BOUND in a stable nucleus cannot decay at all, since the "
    r"final nuclear state would lie higher in energy.",
    ["beta decay", "Q value", "endpoint energy"])

# key C
add("B", "optics", "Brewster angle and the polarised reflection",
    r"Light travelling in air is incident on a glass surface of refractive index $1.50$. At the "
    r"Brewster angle, the angle of incidence and the angle between the reflected and refracted rays are",
    [r"$41.8\,{}^\circ$ and $90\,{}^\circ$", r"$56.3\,{}^\circ$ and $33.7\,{}^\circ$",
     r"$56.3\,{}^\circ$ and $90\,{}^\circ$", r"$33.7\,{}^\circ$ and $90\,{}^\circ$"],
    2,
    r"The Brewster condition is $\tan\theta_B=\dfrac{n_2}{n_1}=1.50$, giving "
    r"$\theta_B=56.3\,{}^\circ$. Snell's law then places the refracted ray at "
    r"$\theta_r=\arcsin\!\left(\dfrac{\sin56.3\,{}^\circ}{1.50}\right)=33.7\,{}^\circ$, and since "
    r"$56.3+33.7=90$, the reflected and refracted rays are exactly PERPENDICULAR. That orthogonality is "
    r"the physical content of the Brewster condition rather than a coincidence: the reflected wave is "
    r"radiated by dipoles oscillating in the medium along the refracted direction, and a dipole cannot "
    r"radiate along its own axis, so the parallel-polarised component vanishes and the reflected light is "
    r"completely polarised perpendicular to the plane of incidence. Option A quotes the CRITICAL angle "
    r"$\arcsin(1/1.5)=41.8\,{}^\circ$, which does not even exist for this direction of travel since total "
    r"internal reflection requires going from dense to rare. Option B gives the refracted angle where the "
    r"question asks for the angle BETWEEN the two rays. This is the principle behind polarising "
    r"sunglasses and the Brewster windows of gas lasers.",
    ["Brewster angle", "polarisation by reflection", "Snell law"])

# ----------------------------------------------------------------- PART C ---
# key B
add("C", "quantum", "degeneracy of the three-dimensional isotropic oscillator",
    r"For an isotropic three-dimensional harmonic oscillator with energy "
    r"$E_N=\left(N+\tfrac32\right)\hbar\omega$, the degeneracy of the level $N=3$ is",
    [r"$7$", r"$10$", r"$4$", r"$9$"],
    1,
    r"The energy depends only on $N=n_x+n_y+n_z$, so the degeneracy is the number of ways three "
    r"non-negative integers sum to $N$. That count is "
    r"$g_N=\dfrac{(N+1)(N+2)}{2}$, and for $N=3$ it gives "
    r"$\dfrac{4\times5}{2}=10$. Enumerating confirms it: the partitions $(3,0,0)$, $(0,3,0)$, $(0,0,3)$ "
    r"contribute three states, $(2,1,0)$ in all six orderings contributes six, and $(1,1,1)$ contributes "
    r"one, totalling ten. Option A, $7$, is the trap of applying the pattern $2N+1$, which is the "
    r"degeneracy of a single ORBITAL angular momentum multiplet, not of an oscillator shell. Option C is "
    r"$N+1$, the one-dimensional count. The structure is worth knowing in the angular momentum basis too: "
    r"the $N=3$ level contains $l=3$ (seven states) and $l=1$ (three states), giving ten, and in general "
    r"a shell holds $l=N,N-2,N-4,\dots$ down to $1$ or $0$. The absence of alternate parities is why "
    r"oscillator shells have definite parity $(-1)^{N}$ - a fact that underpins the nuclear shell model's "
    r"level ordering.",
    ["isotropic oscillator", "degeneracy counting", "shell structure"])

# key D
add("C", "solid", "mobility from combined Hall and conductivity data",
    r"An n-type semiconductor sample has Hall coefficient "
    r"$R_H=-7.5\times10^{-4}\,\mathrm{m^{3}\,C^{-1}}$ and conductivity "
    r"$\sigma=180\,\mathrm{S\,m^{-1}}$. The carrier concentration and the electron mobility are closest to",
    [r"$8.3\times10^{21}\,\mathrm{m^{-3}}$ and $135\,\mathrm{cm^{2}\,V^{-1}s^{-1}}$",
     r"$1.2\times10^{-22}\,\mathrm{m^{-3}}$ and $1350\,\mathrm{cm^{2}\,V^{-1}s^{-1}}$",
     r"$8.3\times10^{21}\,\mathrm{m^{-3}}$ and $7.4\,\mathrm{cm^{2}\,V^{-1}s^{-1}}$",
     r"$8.3\times10^{21}\,\mathrm{m^{-3}}$ and $1350\,\mathrm{cm^{2}\,V^{-1}s^{-1}}$"],
    3,
    r"For a single carrier type $R_H=-\dfrac{1}{ne}$, so "
    r"$n=\dfrac{1}{|R_H|e}=\dfrac{1}{7.5\times10^{-4}\times1.602\times10^{-19}}"
    r"=8.32\times10^{21}\,\mathrm{m^{-3}}$. The mobility follows from $\sigma=ne\mu$, which combines "
    r"with the Hall result into the compact and useful relation "
    r"$\mu=\sigma|R_H|=180\times7.5\times10^{-4}=0.135\,\mathrm{m^{2}\,V^{-1}s^{-1}}$. Converting, "
    r"$1\,\mathrm{m^{2}V^{-1}s^{-1}}=10^{4}\,\mathrm{cm^{2}V^{-1}s^{-1}}$, so "
    r"$\mu=1350\,\mathrm{cm^{2}\,V^{-1}s^{-1}}$ - precisely the room-temperature electron mobility of "
    r"silicon. Option A is the trap of dropping a factor of ten in that unit conversion, which is the "
    r"single most common arithmetic casualty in this calculation; note that mobilities are almost "
    r"universally tabulated in $\mathrm{cm^{2}V^{-1}s^{-1}}$ while every formula above is in SI. Option B "
    r"inverts the Hall relation to $n=|R_H|e$, giving a concentration with impossible units and an absurd "
    r"magnitude. The sign of $R_H$ carries independent information: negative here confirms electron "
    r"conduction, and it is the only part of the measurement that distinguishes n-type from p-type.",
    ["Hall coefficient", "carrier mobility", "conductivity"])

# key A
add("C", "classical", "period of a uniform rod as a physical pendulum",
    r"A uniform rod of length $L=1.0\,\mathrm{m}$ is pivoted about a horizontal axis through one end "
    r"and oscillates in a vertical plane with small amplitude. Taking $g=9.8\,\mathrm{m\,s^{-2}}$, its "
    r"period is closest to",
    [r"$1.64\,\mathrm{s}$", r"$2.01\,\mathrm{s}$",
     r"$1.42\,\mathrm{s}$", r"$2.84\,\mathrm{s}$"],
    0,
    r"For a physical pendulum $T=2\pi\sqrt{\dfrac{I}{mgd}}$, where $I$ is the moment of inertia about "
    r"the pivot and $d$ the distance from pivot to centre of mass. A uniform rod pivoted at its end has "
    r"$I=\tfrac13mL^{2}$ and $d=L/2$, so "
    r"$T=2\pi\sqrt{\dfrac{mL^{2}/3}{mgL/2}}=2\pi\sqrt{\dfrac{2L}{3g}}"
    r"=2\pi\sqrt{\dfrac{2}{29.4}}=1.64\,\mathrm{s}$. The rod therefore behaves exactly like a SIMPLE "
    r"pendulum of length $2L/3=0.67\,\mathrm{m}$, a point known as the centre of oscillation or centre of "
    r"percussion - strike the rod there and the pivot feels no reaction, which is why a cricket bat or "
    r"tennis racquet has a sweet spot. Option B is the trap of treating the rod as a point mass at its "
    r"full length, $T=2\pi\sqrt{L/g}=2.01\,\mathrm{s}$. Option C makes the more plausible-looking error of "
    r"placing all the mass at the centre of mass, $T=2\pi\sqrt{L/2g}=1.42\,\mathrm{s}$; that is wrong "
    r"because it accounts for the torque correctly but not for the distributed inertia, which is larger "
    r"than $m(L/2)^{2}$. The true answer necessarily lies between those two bracketing estimates.",
    ["physical pendulum", "moment of inertia", "centre of oscillation"])

# key C
add("C", "thermo", "adiabatic compression temperature rise",
    r"An ideal diatomic gas with $\gamma=1.4$, initially at $300\,\mathrm{K}$, is compressed "
    r"reversibly and adiabatically to one tenth of its original volume. The final temperature and the "
    r"pressure ratio $P_2/P_1$ are closest to",
    [r"$3000\,\mathrm{K}$ and $10$", r"$7536\,\mathrm{K}$ and $25.1$",
     r"$754\,\mathrm{K}$ and $25.1$", r"$754\,\mathrm{K}$ and $10$"],
    2,
    r"For a reversible adiabatic process $TV^{\gamma-1}$ is constant, so "
    r"$T_2=T_1\left(\dfrac{V_1}{V_2}\right)^{\gamma-1}=300\times10^{0.4}=300\times2.512"
    r"=754\,\mathrm{K}$. Likewise $PV^{\gamma}$ is constant, giving "
    r"$\dfrac{P_2}{P_1}=10^{1.4}=25.1$. The two exponents are easy to interchange and that is exactly "
    r"what the distractors punish: option B applies $\gamma$ rather than $\gamma-1$ to the temperature, "
    r"inflating it tenfold, while option D applies $\gamma-1$ to the pressure. A quick consistency check "
    r"links them - the ideal gas law demands "
    r"$\dfrac{P_2}{P_1}=\dfrac{T_2}{T_1}\dfrac{V_1}{V_2}=2.512\times10=25.1$, which reproduces the "
    r"pressure ratio from the temperature ratio and confirms both at once. Option A treats the "
    r"temperature as proportional to the compression ratio, which would be the ISOBARIC relation and is "
    r"inconsistent with an adiabat. Physically, the work done on the gas has nowhere to go, so it all "
    r"appears as internal energy; this is why a bicycle pump warms noticeably and why diesel engines "
    r"ignite fuel by compression alone.",
    ["adiabatic process", "compression ratio", "ideal gas"])

# key D
add("C", "mathphys", "heat equation with insulated ends",
    r"The temperature $u(x,t)$ in a rod of length $L$ obeys $u_t=\alpha u_{xx}$ with INSULATED ends, "
    r"$u_x(0,t)=u_x(L,t)=0$, and an initial distribution $u(x,0)=f(x)$. As $t\rightarrow\infty$ the "
    r"solution tends to",
    [r"$0$ everywhere",
     r"$f(0)$, the initial temperature at the left end",
     r"a linear profile joining the two end temperatures",
     r"$\dfrac{1}{L}\displaystyle\int_{0}^{L}f(x)\,dx$, the spatial average of $f$"],
    3,
    r"Separation of variables with these boundary conditions produces COSINE modes, "
    r"$u(x,t)=\dfrac{a_0}{2}+\displaystyle\sum_{n=1}^{\infty}a_n\cos\!\left(\frac{n\pi x}{L}\right)"
    r"e^{-\alpha(n\pi/L)^{2}t}$. Every term with $n\ge1$ decays exponentially, but the $n=0$ term is "
    r"CONSTANT in time because its eigenvalue is zero, and it survives. Its coefficient is "
    r"$\dfrac{a_0}{2}=\dfrac{1}{L}\int_{0}^{L}f(x)dx$, the spatial mean. Option A is the trap, and it is "
    r"the answer people give reflexively because the fixed-end problem $u(0,t)=u(L,t)=0$ does decay to "
    r"zero everywhere - there, heat escapes through the boundaries. Here the ends are INSULATED, so no "
    r"heat can leave: the total thermal energy $\int_{0}^{L}u\,dx$ is exactly conserved for all time, and "
    r"the only way a conserved quantity can be compatible with diffusive smoothing is for the rod to "
    r"settle at its own average temperature. Checking whether the zero eigenvalue is admitted by the "
    r"boundary conditions is the habit this question is designed to build.",
    ["heat equation", "Neumann boundary conditions", "conserved mean"])

# key B
add("C", "nuclear", "conservation laws in particle decays",
    r"Consider the four processes: (i) $\Lambda^{0}\rightarrow p+\pi^{-}$, "
    r"(ii) $n\rightarrow p+e^{-}$, (iii) $\pi^{0}\rightarrow\gamma+\gamma$, "
    r"(iv) $\pi^{0}\rightarrow\gamma$. Which are ALLOWED?",
    [r"(i) and (ii) only", r"(i) and (iii) only",
     r"(ii) and (iii) only", r"(i), (iii) and (iv)"],
    1,
    r"Take them in turn. Process (i) converts strangeness $-1$ into $0$, which no strong or "
    r"electromagnetic interaction permits, but the WEAK interaction violates strangeness by one unit "
    r"routinely; charge, baryon number and energy all balance, with "
    r"$Q=1115.7-938.3-139.6=37.8\,\mathrm{MeV}>0$, so it is allowed and is in fact the dominant "
    r"$\Lambda^{0}$ decay mode. Process (ii) conserves charge and baryon number but produces an electron "
    r"with no accompanying antineutrino, violating LEPTON NUMBER; the true decay is "
    r"$n\rightarrow p+e^{-}+\bar{\nu}_e$, and it was precisely the apparent failure of conservation in "
    r"beta decay that led Pauli to postulate the neutrino. Process (iii) is the standard "
    r"electromagnetic decay of the neutral pion. Process (iv) is forbidden by MOMENTUM conservation: in "
    r"the pion rest frame the total momentum is zero, but a single photon must carry momentum "
    r"$E/c\neq0$ in every frame, so no single-photon final state can exist for a massive particle at "
    r"rest. Only (i) and (iii) survive. The lesson is to test each candidate against charge, baryon and "
    r"lepton number, energy and momentum in turn, and to remember that strangeness alone does not forbid "
    r"a decay if the weak interaction can mediate it.",
    ["conservation laws", "weak decay", "lepton number"])

# key A
add("C", "atomic", "Moseley law and the K-alpha wavelength",
    r"Using Moseley's law for the $K_\alpha$ line, "
    r"$E=\dfrac{3}{4}\,(13.6\,\mathrm{eV})(Z-1)^{2}$, the $K_\alpha$ wavelength of copper "
    r"($Z=29$) is closest to",
    [r"$1.55\,\text{\AA}$", r"$1.45\,\text{\AA}$",
     r"$1.16\,\text{\AA}$", r"$0.71\,\text{\AA}$"],
    0,
    r"The $K_\alpha$ transition takes an electron from $n=2$ to $n=1$, so the Rydberg factor is "
    r"$\left(\dfrac{1}{1^{2}}-\dfrac{1}{2^{2}}\right)=\dfrac{3}{4}$, and the single remaining $K$-shell "
    r"electron screens one unit of nuclear charge, giving the effective $(Z-1)$. For copper, "
    r"$E=0.75\times13.6\times28^{2}=7997\,\mathrm{eV}$, and "
    r"$\lambda=\dfrac{12398.4}{7997}=1.55\,\text{\AA}$. The measured value is "
    r"$1.5406\,\text{\AA}$, so this simple screening model is accurate to about $0.6\%$ - good enough to "
    r"identify the element, which is exactly how Moseley established that atomic NUMBER rather than "
    r"atomic weight orders the periodic table, and how he predicted the then-undiscovered elements at "
    r"$Z=43$, $61$ and $75$. Option B is the trap of using $Z$ instead of $Z-1$ and so omitting the "
    r"screening correction, giving $1.45\,\text{\AA}$. Option C drops the factor $3/4$. Option D, "
    r"$0.71\,\text{\AA}$, is the $K_\alpha$ line of molybdenum, the other standard laboratory X-ray "
    r"source, and is included because both wavelengths are quoted so often in diffraction work that they "
    r"are easily transposed.",
    ["Moseley law", "characteristic X-rays", "screening constant"])

assert len(Q) == 12, len(Q)

# ---- key-pattern guard ----
letters = "".join("ABCD"[q["ans"]] for q in Q)
assert letters == "CADBCBDACDBA", letters
counts = {c: letters.count(c) for c in "ABCD"}
assert set(counts.values()) == {3}, counts
assert all(letters[i] != letters[i + 1] for i in range(11)), "adjacent repeat"
assert not all(letters[i] == letters[i % 4] for i in range(4, 12)), "period-4 cycle"

# ---- solutions must never call the correct letter a distractor ----
for q in Q:
    me = "ABCD"[q["ans"]]
    named = re.findall(r"Option ([A-D])", q["sol"])
    assert me not in named, (q["id"], "sol calls correct letter", me, named)

# ---- no duplicate options, all four present ----
for q in Q:
    assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, q["id"]

partC = {}
tally = {}
for q in Q:
    partC[q["part"]] = partC.get(q["part"], 0) + 1
    tally[q["type"]] = tally.get(q["type"], 0) + 1

LIMITS = {"B": {"max": 4}, "C": {"max": 5}}
PARTMK = {"B": 3.5, "C": 5.0}
maxScore = sum(LIMITS[p]["max"] * PARTMK[p] for p in LIMITS)
for p in LIMITS:
    assert LIMITS[p]["max"] <= partC[p], "cap exceeds question count in part " + p

bank = {
    "id": "pf-apex-csir-5",
    "label": "APEX CSIR V - CSIR-NET sting (Part C heavy - 12 Q)",
    "series": "APEX-CSIR",
    "stage": "C5",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": ("Fifth CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C "
             "items (+5/-1.25). Every item is a four-option single-correct MCQ, no NAT and no MSQ, with "
             "CSIR-style attempt caps. AI-generated practice, not a past paper."),
    "durationSec": 3600,
    "totalQ": 12,
    "maxScore": maxScore,
    "figCount": 0,
    "partCounts": partC,
    "limits": LIMITS,
    "typeTally": tally,
    "questions": Q,
}

out = "/home/user/paperforge-bank-apex-csir5.js"
js = ("/* APEX CSIR V - pf-apex-csir-5 - CSIR-NET sting (Part C heavy - 12 Q) */\n"
      "window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-csir-5\"] = "
      + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
with open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js), "bytes ->", out)
print("keys", letters, "| spread", counts)
print("partCounts", partC, "typeTally", tally, "maxScore", maxScore)
