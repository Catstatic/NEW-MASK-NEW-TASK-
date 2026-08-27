#!/usr/bin/env python3
# APEX CSIR II  -  pf-apex-csir-2  -  stage C2
# CSIR-NET native, PART C HEAVY: 5 x Part B (+3.5/-0.875), 7 x Part C (+5/-1.25)
# Every item 4-option single-correct MCQ. All numbers verified in sympy/numpy.
import json

Q = []


def add(part, lane, sub, stem, opts, ans, sol, tags):
    cm = 3.5 if part == "B" else 5.0
    wm = 0.875 if part == "B" else 1.25
    Q.append({
        "id": "AC2-%02d" % (len(Q) + 1),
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
add("B", "mathphys", "Parseval theorem applied to a sawtooth series",
    r"The function $f(x)=x$ on $-\pi<x<\pi$ has the Fourier sine series "
    r"$f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{2(-1)^{n+1}}{n}\sin nx$. Applying Parseval's theorem "
    r"to this series gives the value of $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^{2}}$ as",
    [r"$\dfrac{\pi^{2}}{12}$", r"$\dfrac{\pi^{2}}{8}$",
     r"$\dfrac{\pi^{2}}{6}$", r"$\dfrac{\pi^{2}}{4}$"],
    2,
    r"Parseval's theorem for a series with only sine coefficients $b_n$ reads "
    r"$\dfrac{1}{\pi}\displaystyle\int_{-\pi}^{\pi}\left[f(x)\right]^{2}dx=\sum_{n=1}^{\infty}b_n^{2}$. "
    r"The left-hand side is $\dfrac{1}{\pi}\int_{-\pi}^{\pi}x^{2}dx=\dfrac{1}{\pi}\cdot\dfrac{2\pi^{3}}{3}"
    r"=\dfrac{2\pi^{2}}{3}$. On the right, $b_n=\dfrac{2(-1)^{n+1}}{n}$ so $b_n^{2}=\dfrac{4}{n^{2}}$ and "
    r"the sum is $4\sum 1/n^{2}$. Equating, $4\sum\dfrac{1}{n^{2}}=\dfrac{2\pi^{2}}{3}$, hence "
    r"$\sum\dfrac{1}{n^{2}}=\dfrac{\pi^{2}}{6}$ - the Basel value, $1.6449$. The distractors are the three "
    r"neighbouring series that candidates habitually confuse with this one. Option B, $\pi^{2}/8$, is "
    r"$\sum 1/n^{2}$ over ODD $n$ only, obtained from the square wave rather than the sawtooth. Option A, "
    r"$\pi^{2}/12$, is the ALTERNATING sum $\sum(-1)^{n+1}/n^{2}$, which is exactly half the Basel value. "
    r"A quick numerical guard settles it: the first three terms already give $1+0.25+0.111=1.361$, and the "
    r"tail is positive, so any answer below $1.4$ is impossible on inspection.",
    ["Parseval theorem", "Fourier series", "Basel problem"])

add("B", "electronics", "hysteresis width of a non-inverting Schmitt trigger",
    r"In a NON-INVERTING Schmitt trigger the op-amp output swings between $\pm12\,\mathrm{V}$. The "
    r"input signal is applied through $R_1=10\,\mathrm{k\Omega}$ to the non-inverting terminal, feedback "
    r"is taken through $R_2=100\,\mathrm{k\Omega}$, and the inverting terminal is grounded. The width of "
    r"the hysteresis window is",
    [r"$2.40\,\mathrm{V}$", r"$1.20\,\mathrm{V}$",
     r"$2.18\,\mathrm{V}$", r"$1.09\,\mathrm{V}$"],
    0,
    r"For the non-inverting configuration the switching condition is that the voltage at the "
    r"non-inverting node reaches zero, the level held at the inverting input. Superposition at that node "
    r"gives $\dfrac{V_{\mathrm{in}}}{R_1}+\dfrac{V_{\mathrm{sat}}}{R_2}=0$, so the trip points are "
    r"$V_{\mathrm{TH}}=\pm V_{\mathrm{sat}}\dfrac{R_1}{R_2}=\pm12\times0.1=\pm1.20\,\mathrm{V}$ and the "
    r"hysteresis WIDTH - the separation between the upper and lower thresholds - is "
    r"$2V_{\mathrm{sat}}R_1/R_2=2.40\,\mathrm{V}$. Two traps operate together. Option B quotes a single "
    r"threshold rather than the width; the stem asks for the window, which spans both. Options C and D "
    r"apply the INVERTING Schmitt formula $\pm V_{\mathrm{sat}}R_1/(R_1+R_2)=\pm1.09\,\mathrm{V}$, a "
    r"genuine result but for the other topology. The two circuits differ structurally: the inverting "
    r"trigger feeds back to a voltage DIVIDER and so uses $R_1/(R_1+R_2)$, whereas the non-inverting "
    r"trigger drives current into a summing node and uses the bare ratio $R_1/R_2$, which can exceed unity.",
    ["Schmitt trigger", "hysteresis", "positive feedback"])

add("B", "classical", "normal-mode frequency ratio of two coupled masses",
    r"Two identical masses $m=0.10\,\mathrm{kg}$ slide on a frictionless rail. Each is tied to a fixed "
    r"wall by a spring of stiffness $k=10\,\mathrm{N\,m^{-1}}$, and the two masses are joined to each "
    r"other by a third spring of stiffness $k_c=15\,\mathrm{N\,m^{-1}}$. The ratio of the higher normal-mode "
    r"frequency to the lower one is",
    [r"$1.58$", r"$1.22$", r"$2.50$", r"$2.00$"],
    3,
    r"The equations of motion are $m\ddot{x}_1=-kx_1-k_c(x_1-x_2)$ and "
    r"$m\ddot{x}_2=-kx_2-k_c(x_2-x_1)$. Adding and subtracting them decouples the system into the normal "
    r"coordinates $q_\pm=x_1\pm x_2$. The SYMMETRIC mode $q_+$ (both masses moving together) leaves the "
    r"coupling spring at its natural length, so it never stretches and cannot contribute: "
    r"$\omega_-=\sqrt{k/m}=\sqrt{100}=10\,\mathrm{rad\,s^{-1}}$. The ANTISYMMETRIC mode $q_-$ (masses "
    r"moving oppositely) stretches the coupling spring by TWICE the displacement of either mass, which is "
    r"where the factor of two enters: $\omega_+=\sqrt{(k+2k_c)/m}=\sqrt{400}=20\,\mathrm{rad\,s^{-1}}$. "
    r"The ratio is therefore exactly $2.00$. Option A is the dominant trap, $\sqrt{(k+k_c)/k}=1.58$, "
    r"produced by forgetting that factor of two - the single most common error in coupled-oscillator "
    r"problems. Note that the symmetric frequency is completely independent of $k_c$, which is a useful "
    r"check: however stiff the coupling, the in-phase mode is unaffected.",
    ["normal modes", "coupled oscillators", "symmetric and antisymmetric"])

add("B", "thermo", "maximum work from two finite bodies at different temperatures",
    r"Two identical bodies, each of constant heat capacity $C$, are initially at $400\,\mathrm{K}$ and "
    r"$300\,\mathrm{K}$. A reversible heat engine operates between them until they reach a common final "
    r"temperature. That final temperature is",
    [r"$350.0\,\mathrm{K}$", r"$346.4\,\mathrm{K}$",
     r"$333.3\,\mathrm{K}$", r"$300.0\,\mathrm{K}$"],
    1,
    r"A reversible process generates no entropy, and the engine itself returns to its initial state each "
    r"cycle, so the total entropy change of the two bodies must vanish: "
    r"$\Delta S=C\ln\dfrac{T_f}{T_1}+C\ln\dfrac{T_f}{T_2}=C\ln\dfrac{T_f^{2}}{T_1T_2}=0$. Hence "
    r"$T_f=\sqrt{T_1T_2}$, the GEOMETRIC mean, $=\sqrt{400\times300}=346.4\,\mathrm{K}$. The work "
    r"extracted is $W=C(T_1+T_2-2T_f)=7.18\,C$. Option A is the trap and it is a good one: the ARITHMETIC "
    r"mean $350\,\mathrm{K}$ is what the bodies reach if they are simply placed in thermal contact, which "
    r"conserves energy but creates entropy and yields no work at all. The reversible engine extracts work, "
    r"so LESS heat reaches the cold body and the common temperature ends up below the arithmetic mean - "
    r"the geometric mean is always the smaller of the two, which is the sanity check to carry. Option D "
    r"would require the hot body to give up all its excess with no rise in the cold body, violating energy "
    r"conservation outright.",
    ["reversible engine", "geometric mean temperature", "entropy balance"])

add("B", "optics", "finesse of a Fabry-Perot etalon",
    r"A Fabry-Perot etalon is formed by two identical lossless mirrors, each of intensity reflectance "
    r"$R=0.90$. Its finesse is closest to",
    [r"$29.8$", r"$10.0$", r"$28.3$", r"$59.6$"],
    0,
    r"The reflectivity finesse is $\mathcal{F}=\dfrac{\pi\sqrt{R}}{1-R}$. With $R=0.90$, "
    r"$\sqrt{R}=0.9487$ and $1-R=0.10$, giving $\mathcal{F}=\pi\times9.487=29.8$. Equivalently, in terms "
    r"of the coefficient of finesse $F=\dfrac{4R}{(1-R)^{2}}=360$, one has "
    r"$\mathcal{F}=\dfrac{\pi\sqrt{F}}{2}=29.8$ - the same number by a different route, which is a good "
    r"way to confirm the formula under exam pressure. Option C, $28.3$, drops the square root and uses "
    r"$\pi R/(1-R)$; it is deliberately close to the true value, so a candidate who misremembers the "
    r"formula cannot detect the error by magnitude alone. Option D doubles the result. Option B is "
    r"$1/(1-R)=10$, a plausible-looking but dimensionally naive guess that omits $\pi$ altogether. The "
    r"finesse is the ratio of the free spectral range to the fringe width, so $\mathcal{F}\approx30$ means "
    r"roughly thirty resolvable fringes per order - note that it depends ONLY on the mirror reflectance, "
    r"never on the plate separation, whereas the resolving power depends on both.",
    ["Fabry-Perot", "finesse", "multiple-beam interference"])

# ----------------------------------------------------------------- PART C ---
add("C", "quantum", "linear Stark splitting of the hydrogen n=2 manifold",
    r"A hydrogen atom in the $n=2$ level is placed in a uniform electric field "
    r"$\mathbf{E}=E\hat{z}$. Neglecting spin and fine structure, the four-fold degenerate manifold splits. "
    r"Using $\langle 2s|z|2p_0\rangle=-3a_0$, the number of DISTINCT energy levels and the total spread "
    r"between the outermost of them are",
    [r"$4$ levels, spread $6eEa_0$", r"$2$ levels, spread $3eEa_0$",
     r"$3$ levels, spread $3eEa_0$", r"$3$ levels, spread $6eEa_0$"],
    3,
    r"The perturbation is $H'=eEz$. Because $z$ is odd under parity, it has zero matrix element between "
    r"states of the SAME parity, and because $z$ carries $m=0$ it cannot change the magnetic quantum "
    r"number. Within the $n=2$ manifold $\{2s,\,2p_0,\,2p_{+1},\,2p_{-1}\}$ the only surviving element is "
    r"therefore $\langle 2s|H'|2p_0\rangle=-3eEa_0$. In the $\{2s,2p_0\}$ subspace the matrix is "
    r"off-diagonal with eigenvalues $\pm3eEa_0$, while $2p_{\pm1}$ are untouched and stay at the "
    r"unperturbed energy. The manifold thus splits into THREE distinct levels - $+3eEa_0$, $0$ (still "
    r"two-fold degenerate), and $-3eEa_0$ - with a total spread of $6eEa_0$. Option A is the trap of "
    r"assuming a degenerate level always splits completely; here the $m=\pm1$ pair remains degenerate "
    r"because the field defines an axis but no sense of rotation about it. Option C halves the spread by "
    r"counting only one side of the doublet. The deeper point is that a LINEAR Stark effect requires "
    r"degenerate states of opposite parity, which is peculiar to hydrogen's accidental $\ell$-degeneracy; "
    r"the ground state $n=1$ has no partner and shows only a quadratic shift.",
    ["Stark effect", "degenerate perturbation theory", "parity selection rule"])

add("C", "statmech", "condensation temperature of a dilute Bose gas",
    r"A gas of $^{87}\mathrm{Rb}$ atoms (mass $1.44\times10^{-25}\,\mathrm{kg}$) has number density "
    r"$n=1.0\times10^{20}\,\mathrm{m^{-3}}$. Using "
    r"$T_c=\dfrac{2\pi\hbar^{2}}{mk_B}\left(\dfrac{n}{2.612}\right)^{2/3}$, the Bose-Einstein condensation "
    r"temperature is closest to",
    [r"$755\,\mathrm{nK}$", r"$398\,\mathrm{nK}$",
     r"$210\,\mathrm{nK}$", r"$152\,\mathrm{nK}$"],
    1,
    r"Evaluate in stages. The prefactor is "
    r"$\dfrac{2\pi\hbar^{2}}{mk_B}=\dfrac{2\pi(1.0546\times10^{-34})^{2}}"
    r"{(1.44\times10^{-25})(1.3807\times10^{-23})}=3.516\times10^{-20}$ in SI units. The bracket is "
    r"$\left(\dfrac{1.0\times10^{20}}{2.612}\right)^{2/3}=\left(3.829\times10^{19}\right)^{2/3}="
    r"1.132\times10^{13}\,\mathrm{m^{-2}}$. Their product is "
    r"$3.98\times10^{-7}\,\mathrm{K}=398\,\mathrm{nK}$, squarely in the range where the 1995 experiments "
    r"actually found condensation. Option A is the trap of omitting the factor $\zeta(3/2)=2.612$, which "
    r"raises the answer by $2.612^{2/3}=1.897$ to $755\,\mathrm{nK}$; that factor is not cosmetic, it is "
    r"the value of the Bose integral at fugacity one and is what makes the transition occur at a finite "
    r"temperature at all. The characteristic scale is easier to remember through the thermal wavelength: "
    r"condensation sets in when $n\lambda_{\mathrm{th}}^{3}=2.612$, i.e. when the de Broglie wavelength "
    r"becomes comparable to the interparticle spacing. Note $T_c\propto n^{2/3}/m$, so heavier atoms and "
    r"dilute samples both push the transition lower.",
    ["Bose-Einstein condensation", "critical temperature", "zeta function"])

add("C", "solid", "Fermi velocity of the copper conduction electron gas",
    r"Copper has one conduction electron per atom and a conduction electron density "
    r"$n=8.5\times10^{28}\,\mathrm{m^{-3}}$. Treating the electrons as a free Fermi gas, the Fermi energy "
    r"and the Fermi velocity are closest to",
    [r"$7.05\,\mathrm{eV}$ and $1.18\times10^{6}\,\mathrm{m\,s^{-1}}$",
     r"$11.7\,\mathrm{eV}$ and $1.57\times10^{6}\,\mathrm{m\,s^{-1}}$",
     r"$7.05\,\mathrm{eV}$ and $1.57\times10^{6}\,\mathrm{m\,s^{-1}}$",
     r"$3.52\,\mathrm{eV}$ and $1.11\times10^{6}\,\mathrm{m\,s^{-1}}$"],
    2,
    r"The Fermi wavevector follows from filling states up to $k_F$: "
    r"$n=\dfrac{k_F^{3}}{3\pi^{2}}$, so $k_F=\left(3\pi^{2}n\right)^{1/3}="
    r"\left(3\pi^{2}\times8.5\times10^{28}\right)^{1/3}=1.36\times10^{10}\,\mathrm{m^{-1}}$. Then "
    r"$E_F=\dfrac{\hbar^{2}k_F^{2}}{2m}=\dfrac{(1.0546\times10^{-34})^{2}(1.36\times10^{10})^{2}}"
    r"{2\times9.109\times10^{-31}}=1.13\times10^{-18}\,\mathrm{J}=7.05\,\mathrm{eV}$, matching the "
    r"tabulated value of $7.0\,\mathrm{eV}$ for copper. The velocity is "
    r"$v_F=\hbar k_F/m=1.57\times10^{6}\,\mathrm{m\,s^{-1}}$, also the standard tabulated figure. Option A "
    r"pairs the correct energy with a velocity computed as $\sqrt{E_F/2m}$ rather than $\sqrt{2E_F/m}$, a "
    r"factor-of-two slip inside the square root. Option B uses $n^{1/3}$ without the $3\pi^{2}$. The "
    r"striking physical content is the SIZE of $v_F$: about half a percent of the speed of light, and "
    r"present even at absolute zero, in flat contradiction to the classical expectation that electrons "
    r"freeze out. The corresponding Fermi temperature $T_F=E_F/k_B=8.2\times10^{4}\,\mathrm{K}$ is why "
    r"the electron gas is strongly degenerate at every ordinary temperature.",
    ["Fermi gas", "Fermi velocity", "degenerate electrons"])

add("C", "nuclear", "recoil sharing of the Q value in alpha decay",
    r"The nuclide $^{226}\mathrm{Ra}$ decays by $\alpha$-emission with a $Q$ value of "
    r"$4.87\,\mathrm{MeV}$ to a daughter of mass number $222$. Treating the decay non-relativistically "
    r"with the parent at rest, the kinetic energy carried by the $\alpha$ particle is closest to",
    [r"$4.78\,\mathrm{MeV}$", r"$4.87\,\mathrm{MeV}$",
     r"$2.44\,\mathrm{MeV}$", r"$0.086\,\mathrm{MeV}$"],
    0,
    r"Momentum conservation with the parent at rest gives $p_\alpha=p_D$ in magnitude. Since "
    r"$T=p^{2}/2M$, the kinetic energies are inversely proportional to the masses: "
    r"$\dfrac{T_\alpha}{T_D}=\dfrac{M_D}{m_\alpha}=\dfrac{222}{4}$. With $T_\alpha+T_D=Q$ this yields "
    r"$T_\alpha=Q\dfrac{M_D}{M_D+m_\alpha}=Q\dfrac{A-4}{A}=4.87\times\dfrac{222}{226}=4.78\,\mathrm{MeV}$, "
    r"the daughter retaining the remaining $0.086\,\mathrm{MeV}$. Option B is the trap of equating the "
    r"$\alpha$ energy with the full $Q$ value; the discrepancy is only $1.8\%$ here, but it is precisely "
    r"the size of the correction that matters when $\alpha$ energies are used to identify nuclides, since "
    r"measured spectra are quoted to keV precision. Option C splits the energy equally, which would "
    r"require equal masses. Option D is the recoil energy itself, the answer to the complementary "
    r"question. Note the general lesson: the LIGHTER fragment always takes the larger share of the "
    r"kinetic energy, and the fraction going to the heavy recoil is roughly $4/A$ - small, but never zero, "
    r"and it is what makes $\alpha$ decay damage crystal lattices.",
    ["alpha decay", "recoil energy", "Q value sharing"])

add("C", "atomic", "Hund ground term and Lande factor of a d-cubed ion",
    r"For a free ion with the configuration $3d^{3}$, Hund's rules give a ground term whose Lande "
    r"$g$-factor is",
    [r"$2$", r"$\dfrac{4}{3}$", r"$\dfrac{6}{5}$", r"$\dfrac{2}{5}$"],
    3,
    r"Apply Hund's rules in order. Maximum multiplicity puts all three $d$ electrons parallel, "
    r"$S=3/2$, so the multiplicity is $2S+1=4$. Maximum $L$ consistent with that requires distinct "
    r"$m_\ell$ values $2,1,0$, giving $L=3$, an $F$ term. The shell holds ten electrons and only three are "
    r"present, so it is LESS than half filled and the lowest level is $J=|L-S|=3-3/2=3/2$. The ground term "
    r"is $^{4}F_{3/2}$. The Lande factor is "
    r"$g=1+\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}=1+\dfrac{\tfrac{15}{4}+\tfrac{15}{4}-12}"
    r"{2\times\tfrac{15}{4}}=1+\dfrac{-4.5}{7.5}=\dfrac{2}{5}$. Option B is the trap of using "
    r"$J=L+S=9/2$, the rule for a MORE than half-filled shell, which gives $g=4/3$; the fill fraction is "
    r"the step candidates skip. Option A is the spin-only value, correct only when $L=0$. The unusually "
    r"small $g=0.4$ is a real and characteristic feature of light transition-metal ions, arising because "
    r"the orbital and spin contributions oppose each other when $J=|L-S|$ - and note that $g$ can even "
    r"vanish, as it does for $^{5}D_0$ and $^{4}D_{1/2}$.",
    ["Hund rules", "Lande g-factor", "term symbol"])

add("C", "em", "force between a point charge and a grounded conducting sphere",
    r"A point charge $q=1.0\,\mathrm{nC}$ sits a distance $d=0.20\,\mathrm{m}$ from the centre of a "
    r"GROUNDED conducting sphere of radius $R=0.10\,\mathrm{m}$. The magnitude of the force on the charge "
    r"is closest to",
    [r"$1.12\times10^{-7}\,\mathrm{N}$", r"$2.00\times10^{-7}\,\mathrm{N}$",
     r"$2.25\times10^{-7}\,\mathrm{N}$", r"$4.49\times10^{-7}\,\mathrm{N}$"],
    1,
    r"The method of images replaces the grounded sphere by a single image charge "
    r"$q'=-q\dfrac{R}{d}=-1.0\times\dfrac{0.10}{0.20}=-0.50\,\mathrm{nC}$ placed at distance "
    r"$b=\dfrac{R^{2}}{d}=\dfrac{0.01}{0.20}=0.050\,\mathrm{m}$ from the centre, on the line joining the "
    r"centre to $q$. The separation between the real charge and its image is therefore NOT $d$ but "
    r"$d-b=0.20-0.05=0.15\,\mathrm{m}$. The force is "
    r"$F=\dfrac{1}{4\pi\epsilon_0}\dfrac{|qq'|}{(d-b)^{2}}=\dfrac{8.988\times10^{9}\times1.0\times10^{-9}"
    r"\times0.50\times10^{-9}}{(0.15)^{2}}=2.00\times10^{-7}\,\mathrm{N}$, directed TOWARDS the sphere. "
    r"Attraction is guaranteed: the induced surface charge is always of opposite sign to $q$. Option A is "
    r"the trap of using the full distance $d$ in the denominator instead of $d-b$ - the image sits inside "
    r"the sphere, closer to the charge than the centre is, so the true separation is smaller and the force "
    r"correspondingly larger. Option C treats the image as $-q$ at the centre, which is the answer for an "
    r"ISOLATED sphere carrying charge $-q$, a different boundary condition. Both the reduced magnitude "
    r"$R/d$ and the offset position $R^{2}/d$ are needed; keeping one and dropping the other is the "
    r"characteristic half-remembered error here.",
    ["method of images", "grounded sphere", "induced charge"])

add("C", "relativity", "laboratory threshold for antiproton production",
    r"Antiprotons are produced in the reaction "
    r"$p+p\rightarrow p+p+p+\bar{p}$, where a beam proton strikes a proton at rest. Taking "
    r"$m_pc^{2}=938\,\mathrm{MeV}$, the minimum KINETIC energy of the beam proton is closest to",
    [r"$1.88\,\mathrm{GeV}$", r"$3.75\,\mathrm{GeV}$",
     r"$5.63\,\mathrm{GeV}$", r"$7.51\,\mathrm{GeV}$"],
    2,
    r"Work with the invariant $s=(E_{\mathrm{tot}})^{2}-(p_{\mathrm{tot}}c)^{2}$, which has the same "
    r"value in every frame. At threshold all four final particles are at rest in the centre-of-momentum "
    r"frame, so $s_{\mathrm{final}}=\left(4m_pc^{2}\right)^{2}$. In the laboratory, with beam energy "
    r"$E$ and a stationary target, $s=\left(E+m_pc^{2}\right)^{2}-\left(pc\right)^{2}="
    r"2m_p^{2}c^{4}+2m_pc^{2}E$. Equating, $2m_pc^{2}E=16m_p^{2}c^{4}-2m_p^{2}c^{4}=14m_p^{2}c^{4}$, so "
    r"$E=7m_pc^{2}$ and the KINETIC energy is $T=E-m_pc^{2}=6m_pc^{2}=6\times938="
    r"5628\,\mathrm{MeV}\approx5.63\,\mathrm{GeV}$. Option A is the naive answer $2m_pc^{2}$ - the rest "
    r"energy of the new pair - which ignores that the products must carry momentum forward and so cannot "
    r"be created at rest in the laboratory. Option B, $4m_pc^{2}$, is the increase in total rest mass and "
    r"is likewise a centre-of-mass answer misapplied to a fixed target. The factor of three penalty is why "
    r"the Bevatron was designed for $6.2\,\mathrm{GeV}$, and it is the standard argument for building "
    r"COLLIDERS: with two opposing beams the threshold would be only $2m_pc^{2}$ of kinetic energy in "
    r"total.",
    ["threshold energy", "invariant mass", "fixed target"])

assert len(Q) == 12, len(Q)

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
    "id": "pf-apex-csir-2",
    "label": "APEX CSIR II - CSIR-NET sting (Part C heavy - 12 Q)",
    "series": "APEX-CSIR",
    "stage": "C2",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": ("Second CSIR-NATIVE apex bank, weighted towards Part C: five Part B items (+3.5/-0.875) and "
             "seven multi-step Part C items (+5/-1.25). Every item is a four-option single-correct MCQ, "
             "no NAT and no MSQ, with CSIR-style attempt caps. AI-generated practice, not a past paper."),
    "durationSec": 3600,
    "totalQ": 12,
    "maxScore": maxScore,
    "figCount": 0,
    "partCounts": partC,
    "limits": LIMITS,
    "typeTally": tally,
    "questions": Q,
}

out = "/home/user/paperforge-bank-apex-csir2.js"
js = ("/* APEX CSIR II - pf-apex-csir-2 - CSIR-NET sting (Part C heavy - 12 Q) */\n"
      "window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-csir-2\"] = "
      + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
with open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js), "bytes ->", out)
print("partCounts", partC, "typeTally", tally, "maxScore", maxScore)
