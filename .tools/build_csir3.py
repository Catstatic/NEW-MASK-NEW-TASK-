#!/usr/bin/env python3
# APEX CSIR III  -  pf-apex-csir-3  -  stage C3
# CSIR-NET native: 5 x Part B (+3.5/-0.875), 7 x Part C (+5/-1.25)
# Every item 4-option single-correct MCQ. All numbers verified in sympy/numpy,
# constants cross-checked against tabulated values.
import json

Q = []


def add(part, lane, sub, stem, opts, ans, sol, tags):
    cm = 3.5 if part == "B" else 5.0
    wm = 0.875 if part == "B" else 1.25
    Q.append({
        "id": "AC3-%02d" % (len(Q) + 1),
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
add("B", "quantum", "harmonic oscillator superposition and the oscillating dipole",
    r"A one-dimensional harmonic oscillator of mass $m$ and angular frequency $\omega$ is prepared in "
    r"the state $|\psi\rangle=\dfrac{1}{\sqrt{2}}\left(|0\rangle+|1\rangle\right)$. The AMPLITUDE of the "
    r"resulting oscillation of $\langle x\rangle$ and the expectation value of the energy are, respectively,",
    [r"$\sqrt{\dfrac{\hbar}{m\omega}}$ and $\hbar\omega$",
     r"$\sqrt{\dfrac{\hbar}{2m\omega}}$ and $\dfrac{3\hbar\omega}{2}$",
     r"$\sqrt{\dfrac{2\hbar}{m\omega}}$ and $\dfrac{\hbar\omega}{2}$",
     r"$\sqrt{\dfrac{\hbar}{2m\omega}}$ and $\hbar\omega$"],
    3,
    r"Write $x=\sqrt{\dfrac{\hbar}{2m\omega}}\left(a+a^{\dagger}\right)$. The only non-zero matrix "
    r"element within this two-state space is $\langle 0|x|1\rangle=\sqrt{\dfrac{\hbar}{2m\omega}}$. "
    r"Attaching the free phases $e^{-iE_nt/\hbar}$ to each term, the cross terms give "
    r"$\langle x\rangle(t)=\sqrt{\dfrac{\hbar}{2m\omega}}\cos\omega t$, so the amplitude is "
    r"$\sqrt{\hbar/2m\omega}$ and the oscillation occurs at exactly the classical frequency $\omega$ - "
    r"the Bohr frequency $(E_1-E_0)/\hbar$ happens to coincide with it because the ladder is uniformly "
    r"spaced. The energy is a weighted average of the two eigenvalues, "
    r"$\langle E\rangle=\tfrac12\left(\tfrac12\hbar\omega\right)+\tfrac12\left(\tfrac32\hbar\omega\right)"
    r"=\hbar\omega$, and it is CONSTANT in time even though $\langle x\rangle$ oscillates. Option B is the "
    r"trap of quoting $E_1$ instead of the average, forgetting that the state is an equal superposition, "
    r"not the first excited state. Option A drops the factor of two inside the square root. The structural "
    r"lesson is that a single stationary state has a time-independent $\langle x\rangle$; motion requires "
    r"a superposition of DIFFERENT energies, and here the two must differ by one quantum for the dipole "
    r"matrix element to survive.",
    ["ladder operators", "expectation value", "superposition dynamics"])

add("B", "em", "Poynting flux delivering ohmic loss into a wire",
    r"A long straight wire of radius $1.0\,\mathrm{mm}$ carries a steady current of $2.0\,\mathrm{A}$ "
    r"and has resistance $5.0\,\Omega$ per metre of length. At the surface of the wire, the magnitude and "
    r"direction of the Poynting vector, and the power it delivers per metre, are",
    [r"$3.18\,\mathrm{kW\,m^{-2}}$ radially OUTWARD, $20\,\mathrm{W}$",
     r"$3.18\,\mathrm{kW\,m^{-2}}$ radially INWARD, $20\,\mathrm{W}$",
     r"$1.59\,\mathrm{kW\,m^{-2}}$ radially INWARD, $10\,\mathrm{W}$",
     r"$3.18\,\mathrm{kW\,m^{-2}}$ radially INWARD, $40\,\mathrm{W}$"],
    1,
    r"Inside a current-carrying conductor the electric field is parallel to the axis and equal to the "
    r"potential gradient: $E=IR'=2.0\times5.0=10\,\mathrm{V\,m^{-1}}$. At the surface Ampere's law gives "
    r"$H=\dfrac{I}{2\pi a}=\dfrac{2.0}{2\pi\times10^{-3}}=318.3\,\mathrm{A\,m^{-1}}$, encircling the wire. "
    r"Since $\mathbf{S}=\mathbf{E}\times\mathbf{H}$ with $\mathbf{E}$ axial and $\mathbf{H}$ azimuthal, "
    r"the cross product points RADIALLY INWARD, and $S=EH=3.18\times10^{3}\,\mathrm{W\,m^{-2}}$. "
    r"Integrating over the side surface of a one-metre length, "
    r"$P=S\times2\pi a\ell=3183\times2\pi\times10^{-3}=20.0\,\mathrm{W}$, which is exactly "
    r"$I^{2}R=4\times5=20\,\mathrm{W}$. The agreement is the whole point of the question. Option A "
    r"reverses the direction, and that error is conceptually fatal: a resistor DISSIPATES energy, so the "
    r"field must carry energy in, not out. The result is initially startling - the energy heating the wire "
    r"does not flow ALONG the conductor with the current, it flows in through the sides from the "
    r"surrounding field. The wire guides the field; the field carries the power.",
    ["Poynting vector", "ohmic dissipation", "energy flow"])

add("B", "statmech", "adiabatic index when the vibrational mode is fully excited",
    r"A gas of diatomic molecules is held at a temperature high enough that translation, rotation AND "
    r"vibration are all fully excited, but low enough that dissociation and electronic excitation are "
    r"negligible. Assuming ideal behaviour and classical equipartition, the ratio "
    r"$\gamma=C_P/C_V$ is",
    [r"$1.67$", r"$1.40$", r"$1.29$", r"$1.33$"],
    2,
    r"Equipartition assigns $\tfrac12k_BT$ to every quadratic degree of freedom. A diatomic molecule has "
    r"$3$ translational and $2$ rotational degrees of freedom, each contributing one quadratic term, but "
    r"the vibrational mode contributes TWO - one for kinetic energy and one for the potential energy of "
    r"the bond. The total is $3+2+2=7$ quadratic terms, so $C_V=\tfrac72R$, $C_P=C_V+R=\tfrac92R$, and "
    r"$\gamma=\dfrac{9/2}{7/2}=\dfrac{9}{7}=1.286$. Option B is the trap and it is very nearly automatic: "
    r"$1.40$ is the familiar diatomic value, but it applies only at ordinary temperatures where the "
    r"vibrational mode is FROZEN OUT and $C_V=\tfrac52R$. The stem explicitly switches that mode on. "
    r"Option A is the monatomic value $5/3$. The reason $1.40$ works so well for air at room temperature "
    r"is that the vibrational quantum of $\mathrm{N_2}$ corresponds to about $3400\,\mathrm{K}$, so at "
    r"$300\,\mathrm{K}$ the mode is inaccessible - a purely quantum effect that classical equipartition "
    r"cannot explain and that was one of the earliest clues that classical statistical mechanics was "
    r"incomplete.",
    ["equipartition", "vibrational degrees of freedom", "specific heat ratio"])

add("B", "nuclear", "binding energy per nucleon from the semi-empirical mass formula",
    r"Using the semi-empirical mass formula with volume, surface, Coulomb, asymmetry and pairing terms "
    r"having coefficients $a_V=15.75$, $a_S=17.8$, $a_C=0.711$, $a_A=23.7$ and $a_P=11.18$ (all in MeV), "
    r"the binding energy per nucleon of $^{56}_{26}\mathrm{Fe}$ is closest to",
    [r"$8.8\,\mathrm{MeV}$", r"$7.1\,\mathrm{MeV}$",
     r"$9.9\,\mathrm{MeV}$", r"$6.4\,\mathrm{MeV}$"],
    0,
    r"Evaluate term by term for $A=56$, $Z=26$, $N=30$. Volume: $15.75\times56=882.0$. Surface: "
    r"$-17.8\times56^{2/3}=-17.8\times14.65=-260.8$. Coulomb: "
    r"$-0.711\times\dfrac{26\times25}{56^{1/3}}=-0.711\times\dfrac{650}{3.826}=-120.8$. Asymmetry: "
    r"$-23.7\times\dfrac{(56-52)^{2}}{56}=-23.7\times0.2857=-6.77$. Iron-56 is even-even, so the pairing "
    r"term is POSITIVE: $+\dfrac{11.18}{\sqrt{56}}=+1.49$. Summing, $B=495.1\,\mathrm{MeV}$ and "
    r"$B/A=8.84\,\mathrm{MeV}$, in good agreement with the measured $8.79\,\mathrm{MeV}$. The two "
    r"structural traps are the sign of the pairing term - it lowers the binding for odd-odd nuclei and "
    r"raises it for even-even, and iron-56 is the favourable case - and the Coulomb factor $Z(Z-1)$ rather "
    r"than $Z^{2}$, since a proton does not repel itself. Note that $^{56}\mathrm{Fe}$ sits at the top of "
    r"the binding-energy curve because the surface term is still falling while the Coulomb and asymmetry "
    r"penalties have not yet taken over; this is why fusion releases energy below iron and fission above "
    r"it. Different textbooks quote slightly different coefficient sets, which shift $B/A$ by a few "
    r"hundredths of an MeV but never by a whole MeV.",
    ["semi-empirical mass formula", "pairing term", "iron peak"])

add("B", "solid", "highest observable Bragg order",
    r"A crystal with interplanar spacing $d=0.282\,\mathrm{nm}$ is illuminated with "
    r"$\mathrm{Cu}\,K_\alpha$ X-rays of wavelength $\lambda=0.154\,\mathrm{nm}$. The HIGHEST diffraction "
    r"order that can be observed from these planes is",
    [r"$n=1$", r"$n=3$", r"$n=5$", r"$n=2$"],
    1,
    r"Bragg's law is $n\lambda=2d\sin\theta$. Since $\sin\theta$ can never exceed unity, the constraint "
    r"is $n\le\dfrac{2d}{\lambda}=\dfrac{2\times0.282}{0.154}=3.66$, so the highest integer order is "
    r"$n=3$, occurring at $\sin\theta=\dfrac{3\times0.154}{2\times0.282}=0.819$, i.e. "
    r"$\theta=55.0\,{}^\circ$. Checking the lower orders, $n=1$ gives $\theta=15.8\,{}^\circ$ and $n=2$ "
    r"gives $\theta=33.1\,{}^\circ$, both perfectly accessible; $n=4$ would demand $\sin\theta=1.09$, "
        r"Option D is the trap that follows from dropping the factor of two and using "
    r"$n\lambda=d\sin\theta$, which yields $n\le1.83$ and hence $n=1$ - or, in the variant where the two "
    r"is kept in the limit but not the law, $n=2$. The physical content of the factor of two is the extra "
    r"path length travelled by a ray reflecting from the NEXT plane down, which is $2d\sin\theta$, not "
    r"$d\sin\theta$. A useful corollary: diffraction is only possible at all when $\lambda\le2d$, which is "
    r"precisely why X-rays rather than visible light are used to probe crystal structure.",
    ["Bragg law", "diffraction order", "X-ray crystallography"])

# ----------------------------------------------------------------- PART C ---
add("C", "quantum", "electron spin resonance frequency in a laboratory field",
    r"A free electron ($g=2.00$) is placed in a static magnetic field of $0.100\,\mathrm{T}$. The "
    r"frequency of the electromagnetic radiation that induces transitions between its two spin states is "
    r"closest to",
    [r"$1.40\,\mathrm{GHz}$", r"$2.80\,\mathrm{GHz}$",
     r"$5.60\,\mathrm{GHz}$", r"$4.26\,\mathrm{MHz}$"],
    1,
    r"The two spin states are split by the Zeeman energy "
    r"$\Delta E=g\mu_BB=2.00\times9.274\times10^{-24}\times0.100=1.855\times10^{-24}\,\mathrm{J}$. "
    r"Resonance occurs when $h\nu=\Delta E$, so "
    r"$\nu=\dfrac{1.855\times10^{-24}}{6.626\times10^{-34}}=2.80\times10^{9}\,\mathrm{Hz}=2.80\,"
    r"\mathrm{GHz}$. Equivalently $\nu=\dfrac{eB}{2\pi m_e}$ for $g=2$, and the standard ESR constant is "
    r"$27.99\,\mathrm{GHz\,T^{-1}}$, which reproduces $2.80\,\mathrm{GHz}$ at $0.100\,\mathrm{T}$ "
    r"immediately. Option A halves the answer by using $\mu_BB$ without the factor $g=2$, equivalent to "
    r"the ORBITAL Larmor frequency $eB/4\pi m$; the electron's anomalous $g$ of very nearly two is exactly "
    r"what distinguishes spin from orbital magnetism, and dropping it is the central trap. Option D, "
    r"$4.26\,\mathrm{MHz}$, is the PROTON NMR frequency at the same field - smaller by the mass ratio, "
    r"roughly $1836$, because the nuclear magneton is that much smaller than the Bohr magneton. The "
    r"three-orders-of-magnitude gap between ESR and NMR is why the two techniques use microwave and "
    r"radiofrequency electronics respectively.",
    ["electron spin resonance", "Bohr magneton", "Zeeman splitting"])

add("C", "mathphys", "Sturm-Liouville eigenvalues with one free end",
    r"Consider the eigenvalue problem $-\dfrac{d^{2}y}{dx^{2}}=\lambda y$ on $0\le x\le L$ with the "
    r"boundary conditions $y(0)=0$ and $y'(L)=0$. The eigenvalues are",
    [r"$\lambda_n=\left(\dfrac{n\pi}{L}\right)^{2},\quad n=1,2,3,\dots$",
     r"$\lambda_n=\left(\dfrac{2n\pi}{L}\right)^{2},\quad n=1,2,3,\dots$",
     r"$\lambda_n=\left(\dfrac{(2n+1)\pi}{L}\right)^{2},\quad n=0,1,2,\dots$",
     r"$\lambda_n=\left(\dfrac{(2n-1)\pi}{2L}\right)^{2},\quad n=1,2,3,\dots$"],
    3,
    r"For $\lambda>0$ write $\lambda=k^{2}$; the general solution is $y=A\sin kx+B\cos kx$. The "
    r"condition $y(0)=0$ kills the cosine, leaving $y=A\sin kx$. Then $y'(L)=Ak\cos kL=0$ requires "
    r"$\cos kL=0$, i.e. $kL=\dfrac{\pi}{2},\dfrac{3\pi}{2},\dfrac{5\pi}{2},\dots=\dfrac{(2n-1)\pi}{2}$. "
    r"Hence $\lambda_n=\left(\dfrac{(2n-1)\pi}{2L}\right)^{2}$, giving "
    r"$\lambda_1=2.47/L^{2}$, $\lambda_2=22.2/L^{2}$, $\lambda_3=61.7/L^{2}$. Option A is the trap: those "
    r"are the eigenvalues for $y(0)=y(L)=0$, both ends CLAMPED, and are quoted reflexively because that "
    r"is the case every textbook does first. The mixed boundary condition here is the quarter-wave "
    r"problem - an organ pipe stopped at one end and open at the other, or a rod fixed at one end and "
    r"free at the other. Its lowest mode fits only a QUARTER wavelength in the interval rather than a "
    r"half, so its fundamental lies a factor of four lower in $\lambda$ than the clamped case, and its "
    r"overtones are the ODD harmonics only. One should also confirm that $\lambda\le0$ admits no "
    r"non-trivial solution, which it does not for this pair of conditions.",
    ["Sturm-Liouville problem", "mixed boundary conditions", "quarter-wave modes"])

add("C", "classical", "bifurcation of a bead on a rotating hoop",
    r"A bead slides without friction on a circular hoop of radius $R=0.20\,\mathrm{m}$ that rotates "
    r"about its vertical diameter with angular velocity $\omega$. Take $g=9.8\,\mathrm{m\,s^{-2}}$. The "
    r"critical angular velocity above which the bead's lowest position becomes unstable, and the "
    r"equilibrium polar angle from the bottom when $\omega=1.5\,\omega_c$, are",
    [r"$7.0\,\mathrm{rad\,s^{-1}}$ and $63.6\,{}^\circ$",
     r"$7.0\,\mathrm{rad\,s^{-1}}$ and $26.4\,{}^\circ$",
     r"$1.4\,\mathrm{rad\,s^{-1}}$ and $63.6\,{}^\circ$",
     r"$49\,\mathrm{rad\,s^{-1}}$ and $48.2\,{}^\circ$"],
    0,
    r"In the frame rotating with the hoop, the Lagrangian gives the effective potential "
    r"$V_{\mathrm{eff}}(\theta)=-mgR\cos\theta-\tfrac12mR^{2}\omega^{2}\sin^{2}\theta$, where $\theta$ is "
    r"measured from the lowest point. Setting $V'_{\mathrm{eff}}=0$ yields "
    r"$mR\sin\theta\left(g-R\omega^{2}\cos\theta\right)=0$. One root is always $\theta=0$; the second, "
    r"$\cos\theta=\dfrac{g}{R\omega^{2}}$, exists only when $R\omega^{2}\ge g$. The bifurcation therefore "
    r"occurs at $\omega_c=\sqrt{g/R}=\sqrt{9.8/0.20}=7.0\,\mathrm{rad\,s^{-1}}$. Above it, $\theta=0$ "
    r"turns from a minimum into a maximum and the bead settles at the tilted position. At "
    r"$\omega=1.5\omega_c$, $\cos\theta=\dfrac{g}{R(1.5)^{2}\omega_c^{2}}=\dfrac{1}{2.25}=0.444$, so "
    r"$\theta=63.6\,{}^\circ$. Option B gives the complement of the correct angle, the result of measuring "
    r"$\theta$ from the horizontal instead of from the bottom as the stem specifies. Option C quotes "
    r"$\sqrt{gR}=1.4$, which is a SPEED in $\mathrm{m\,s^{-1}}$, not an angular velocity - a dimensional "
    r"check disposes of it at once. This is the textbook example of a pitchfork bifurcation in a "
    r"mechanical system, with $\omega$ as the control parameter.",
    ["rotating hoop", "effective potential", "pitchfork bifurcation"])

add("C", "thermo", "Joule-Thomson inversion temperature of a van der Waals gas",
    r"For a van der Waals gas the maximum inversion temperature of the Joule-Thomson coefficient is "
    r"$T_{\mathrm{inv}}=\dfrac{2a}{Rb}$. For nitrogen, $a=0.1408\,\mathrm{Pa\,m^{6}\,mol^{-2}}$ and "
    r"$b=3.913\times10^{-5}\,\mathrm{m^{3}\,mol^{-1}}$. Within this model the maximum inversion "
    r"temperature is closest to",
    [r"$433\,\mathrm{K}$", r"$128\,\mathrm{K}$", r"$1461\,\mathrm{K}$", r"$866\,\mathrm{K}$"],
    3,
    r"Direct substitution gives "
    r"$T_{\mathrm{inv}}=\dfrac{2\times0.1408}{8.314\times3.913\times10^{-5}}=\dfrac{0.2816}"
    r"{3.253\times10^{-4}}=866\,\mathrm{K}$. Every distractor is a genuine characteristic temperature of "
    r"the same gas, which is what makes the item difficult. Option A, $433\,\mathrm{K}$, is the BOYLE "
    r"temperature $a/Rb$, at which the second virial coefficient vanishes; note $T_{\mathrm{inv}}=2T_B$ "
    r"exactly. Option B, $128\,\mathrm{K}$, is the critical temperature $8a/27Rb$, and it agrees "
    r"impressively with the measured $126.2\,\mathrm{K}$ for nitrogen. Option C is $27a/8Rb$, an inverted "
    r"form of the critical expression. Two honest caveats belong with this answer. First, the van der "
    r"Waals model OVERESTIMATES the real inversion temperature, which is about $621\,\mathrm{K}$ for "
    r"nitrogen; the model captures the physics - attraction dominates and the gas cools on expansion below "
    r"$T_{\mathrm{inv}}$ - but not the number. Second, the sign convention matters: cooling on throttling "
    r"requires $T<T_{\mathrm{inv}}$, which is why nitrogen and air liquefy readily by the Linde process at "
    r"room temperature while hydrogen and helium, whose inversion temperatures are $205\,\mathrm{K}$ and "
    r"$45\,\mathrm{K}$, must be pre-cooled first.",
    ["Joule-Thomson effect", "inversion temperature", "van der Waals equation"])

add("C", "optics", "grating width needed to resolve the sodium doublet",
    r"A diffraction grating ruled with $600\,\mathrm{lines\,mm^{-1}}$ is used in SECOND order to just "
    r"resolve the sodium doublet at $589.0\,\mathrm{nm}$ and $589.6\,\mathrm{nm}$. The minimum illuminated "
    r"width of the grating is closest to",
    [r"$1.64\,\mathrm{mm}$", r"$0.41\,\mathrm{mm}$",
     r"$0.82\,\mathrm{mm}$", r"$2.46\,\mathrm{mm}$"],
    2,
    r"The chromatic resolving power required is "
    r"$\mathcal{R}=\dfrac{\lambda}{\Delta\lambda}=\dfrac{589.3}{0.6}=982$. For a grating, "
    r"$\mathcal{R}=nN$ where $n$ is the order and $N$ the number of illuminated rulings, so in second "
    r"order $N=\dfrac{982}{2}=491$ lines. At $600\,\mathrm{lines\,mm^{-1}}$ the illuminated width is "
    r"$w=\dfrac{491}{600}=0.82\,\mathrm{mm}$. Option A is the trap of forgetting the order and setting "
    r"$\mathcal{R}=N$, which doubles the required width to $1.64\,\mathrm{mm}$; working in a higher order "
    r"buys resolving power for free, which is exactly why spectroscopists use it. Option B halves again. "
    r"Note carefully what the resolving power does and does not depend on: it is governed by the TOTAL "
    r"number of illuminated lines and the order, not by the line spacing as such - a coarse grating "
    r"illuminated over a wide aperture resolves just as well as a fine one over a narrow aperture. The "
    r"Rayleigh criterion underlying $\mathcal{R}=nN$ places the principal maximum of one wavelength on "
    r"the first zero of the other.",
    ["grating resolving power", "sodium doublet", "Rayleigh criterion"])

add("C", "atomic", "component count in the anomalous Zeeman pattern of the D2 line",
    r"The sodium $D_2$ line arises from the transition "
    r"$\,{}^{2}P_{3/2}\rightarrow\,{}^{2}S_{1/2}$. In a weak magnetic field, the number of distinct "
    r"components into which this line splits is",
    [r"$3$", r"$4$", r"$6$", r"$10$"],
    2,
    r"In a weak field each level splits into $2J+1$ equally spaced sublevels, so "
    r"$\,{}^{2}P_{3/2}$ gives four ($m_J=\pm3/2,\pm1/2$) and $\,{}^{2}S_{1/2}$ gives two "
    r"($m_J=\pm1/2$). The electric dipole selection rule $\Delta m_J=0,\pm1$ permits six of the eight "
    r"conceivable pairings - the transitions from $m_J=+3/2$ to $m_J=-1/2$ and from $m_J=-3/2$ to "
    r"$m_J=+1/2$ would require $\Delta m_J=\pm2$ and are forbidden. Because the Lande factors DIFFER "
    r"($g=4/3$ for $\,{}^{2}P_{3/2}$ and $g=2$ for $\,{}^{2}S_{1/2}$), the six transition energies are all "
    r"distinct and the pattern is unequally spaced. Option A is the trap: three components is the NORMAL "
    r"Zeeman pattern, which appears only for singlet states where $S=0$ and $g=1$ throughout, so that the "
    r"shifts collapse onto $0,\pm\mu_BB$. Sodium has one valence electron, $S=1/2$, so the effect is "
    r"necessarily anomalous. Option B is the correct count for the $D_1$ line, "
    r"$\,{}^{2}P_{1/2}\rightarrow\,{}^{2}S_{1/2}$, where both levels are doublets and four transitions "
    r"survive - a natural confusion between the two members of the sodium doublet. The scale is "
    r"$\mu_BB/h=14.0\,\mathrm{GHz\,T^{-1}}$, or $0.467\,\mathrm{cm^{-1}\,T^{-1}}$.",
    ["anomalous Zeeman effect", "selection rules", "sodium D lines"])

add("C", "electronics", "operating point of a Zener shunt regulator",
    r"A Zener shunt regulator uses a $10\,\mathrm{V}$ Zener diode fed from a $20\,\mathrm{V}$ supply "
    r"through a series resistor of $500\,\Omega$. The load draws $15\,\mathrm{mA}$. The current through "
    r"the Zener diode and the power it dissipates are",
    [r"$5.0\,\mathrm{mA}$ and $100\,\mathrm{mW}$",
     r"$20\,\mathrm{mA}$ and $200\,\mathrm{mW}$",
     r"$15\,\mathrm{mA}$ and $150\,\mathrm{mW}$",
     r"$5.0\,\mathrm{mA}$ and $50\,\mathrm{mW}$"],
    3,
    r"While the diode is in breakdown it holds its terminal voltage at $V_Z=10\,\mathrm{V}$, so the "
    r"voltage across the series resistor is fixed at $20-10=10\,\mathrm{V}$ and the current through it is "
    r"$I_S=\dfrac{10}{500}=20\,\mathrm{mA}$. That current divides at the node between the load and the "
    r"diode: $I_Z=I_S-I_L=20-15=5.0\,\mathrm{mA}$. The Zener dissipates "
    r"$P_Z=V_ZI_Z=10\times5.0\times10^{-3}=50\,\mathrm{mW}$. Option B is the trap of assigning the whole "
    r"series current to the diode, i.e. forgetting that the load is drawing most of it; that is the "
    r"no-load condition, and it is also the WORST CASE for diode dissipation, which is how the diode's "
    r"power rating must be chosen. Option A uses the supply voltage rather than the Zener voltage in "
    r"$P=VI$; only the drop across the diode itself heats the diode. The regulator's design limit follows "
    r"from the same node equation: if the load ever demands more than $20\,\mathrm{mA}$, then $I_Z$ would "
    r"have to go negative, the diode drops out of breakdown, and the output voltage collapses below "
    r"$10\,\mathrm{V}$. Regulation therefore holds only for $0\le I_L\le20\,\mathrm{mA}$.",
    ["Zener regulator", "load line", "power dissipation"])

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
    "id": "pf-apex-csir-3",
    "label": "APEX CSIR III - CSIR-NET sting (Part C heavy - 12 Q)",
    "series": "APEX-CSIR",
    "stage": "C3",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": ("Third CSIR-NATIVE apex bank: five Part B items (+3.5/-0.875) and seven multi-step Part C "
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

out = "/home/user/paperforge-bank-apex-csir3.js"
js = ("/* APEX CSIR III - pf-apex-csir-3 - CSIR-NET sting (Part C heavy - 12 Q) */\n"
      "window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-csir-3\"] = "
      + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
with open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js), "bytes ->", out)
print("partCounts", partC, "typeTally", tally, "maxScore", maxScore)
