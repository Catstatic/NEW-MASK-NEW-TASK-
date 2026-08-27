#!/usr/bin/env python3
# APEX CSIR I  -  pf-apex-csir-1  -  stage C1
# CSIR-NET Physical Sciences native format:
#   * every item is 4-option SINGLE-correct MCQ (no NAT, no MSQ)
#   * Part B  +3.5 / -0.875   (6 items)
#   * Part C  +5.0 / -1.25    (6 items, multi-step)
# All numbers verified in sympy/numpy before authoring.
import json

Q = []


def add(part, lane, sub, typ, stem, opts, ans, sol, tags):
    cm = 3.5 if part == "B" else 5.0
    wm = 0.875 if part == "B" else 1.25
    Q.append({
        "id": "AC1-%02d" % (len(Q) + 1),
        "n": len(Q) + 1,
        "part": part,
        "lane": lane,
        "sub": sub,
        "type": typ,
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
add("B", "quantum", "delta perturbation at the centre of an infinite well", "MCQ",
    r"A particle is in an infinite square well of width $L$ occupying $0\le x\le L$. A weak "
    r"perturbation $V'(x)=\alpha\,\delta\!\left(x-\tfrac{L}{2}\right)$ with $\alpha>0$ is switched on. "
    r"The first-order correction to the energy of the $n$-th level is",
    [r"$\dfrac{2\alpha}{L}$ for every $n$",
     r"$\dfrac{2\alpha}{L}$ for odd $n$ and $0$ for even $n$",
     r"$\dfrac{\alpha}{L}$ for every $n$",
     r"$0$ for odd $n$ and $\dfrac{2\alpha}{L}$ for even $n$"],
    1,
    r"First-order perturbation theory gives $E_n^{(1)}=\langle n|V'|n\rangle=\alpha|\psi_n(L/2)|^2$ "
    r"because the delta function simply evaluates the integrand at $x=L/2$. With "
    r"$\psi_n(x)=\sqrt{2/L}\,\sin(n\pi x/L)$ we get $|\psi_n(L/2)|^2=\dfrac{2}{L}\sin^2\!\left(\dfrac{n\pi}{2}\right)$. "
    r"The sine squared equals $1$ for odd $n$ and $0$ for even $n$, so the shift is $2\alpha/L$ for odd $n$ "
    r"and exactly zero for even $n$. The physics is transparent: every even state has a NODE at the centre "
    r"of the well, so it has no amplitude where the perturbation lives and cannot feel it at all. "
    r"Option A is the trap - it applies the odd-$n$ result blindly to all states, which is what you get if "
    r"you forget to evaluate the sine and just quote the normalisation factor $2/L$. Option C drops the "
    r"factor of $2$ from the normalisation. Note that this vanishing is exact only to first order; at second "
    r"order even states do shift, because the perturbation mixes them with odd states.",
    ["perturbation theory", "infinite well", "nodes"])

add("B", "statmech", "two-level occupation ratio fixing the temperature", "MCQ",
    r"A system consists of $N$ non-interacting particles, each having only two accessible states of "
    r"energy $0$ and $\varepsilon>0$. At temperature $T$ the FRACTION OF ALL PARTICLES found in the "
    r"upper state is $1/3$. The temperature is",
    [r"$T=\dfrac{\varepsilon}{k_B\ln 2}$",
     r"$T=\dfrac{\varepsilon}{k_B\ln 3}$",
     r"$T=\dfrac{2\varepsilon}{k_B\ln 3}$",
     r"$T=\dfrac{\varepsilon}{2k_B\ln 2}$"],
    0,
    r"The single-particle partition function is $Z=1+e^{-\varepsilon/k_BT}$, so the fraction in the upper "
    r"state is $p_1=\dfrac{e^{-\varepsilon/k_BT}}{1+e^{-\varepsilon/k_BT}}$. Setting $p_1=1/3$ gives "
    r"$3e^{-\varepsilon/k_BT}=1+e^{-\varepsilon/k_BT}$, hence $e^{-\varepsilon/k_BT}=\tfrac12$ and "
    r"$\varepsilon/k_BT=\ln 2$, so $T=\varepsilon/(k_B\ln 2)$. The trap is option B, and it is the single "
    r"most common error on this question type: it comes from reading the given $1/3$ as the RATIO "
    r"$n_1/n_0$ of upper to lower populations rather than as the fraction of the total. That reading gives "
    r"$e^{-\varepsilon/k_BT}=1/3$ and $T=\varepsilon/(k_B\ln 3)$. The stem says FRACTION OF ALL PARTICLES, "
    r"so the denominator is $n_0+n_1$, not $n_0$. A useful sanity check: $p_1$ can never exceed $1/2$ for a "
    r"two-level system at positive temperature, and $1/3$ is comfortably below that ceiling.",
    ["Boltzmann factor", "two-level system", "population fraction"])

add("B", "nuclear", "parallel decay channels and branching ratio", "MCQ",
    r"A radioactive nuclide decays through two independent channels. Its PARTIAL half-life for "
    r"$\beta$-emission alone is $10$ minutes and its partial half-life for $\alpha$-emission alone is "
    r"$20$ minutes. The observed half-life of the nuclide and the fraction of decays that proceed by "
    r"$\beta$-emission are, respectively,",
    [r"$6.67$ min and $1/3$",
     r"$15$ min and $2/3$",
     r"$30$ min and $1/2$",
     r"$6.67$ min and $2/3$"],
    3,
    r"Decay constants ADD for parallel channels, half-lives do not. With "
    r"$\lambda_\beta=\ln 2/10$ and $\lambda_\alpha=\ln 2/20$ per minute, the total is "
    r"$\lambda=\lambda_\beta+\lambda_\alpha=\ln 2\left(\tfrac{1}{10}+\tfrac{1}{20}\right)=\dfrac{3\ln 2}{20}$, "
    r"so $T_{1/2}=\ln 2/\lambda=20/3=6.67$ minutes. Note this is SHORTER than either partial half-life, "
    r"which it must be - opening a second decay route can only make the nuclide die faster. The branching "
    r"fraction is $\lambda_\beta/\lambda=\dfrac{1/10}{3/20}=\dfrac{2}{3}$. Option B is the trap of averaging "
    r"the two half-lives, option C of adding them; both give an answer longer than $10$ minutes and are "
    r"killed instantly by the sanity check above. Option A inverts the branching ratio: the FASTER channel "
    r"(shorter partial half-life, larger $\lambda$) must carry the LARGER share of the decays, not the smaller.",
    ["radioactive decay", "branching ratio", "partial half-life"])

add("B", "em", "characteristic impedance of an air-filled coaxial line", "MCQ",
    r"An air-filled coaxial cable has inner conductor radius $a$ and outer conductor radius $b$ with "
    r"$b/a=3$. Taking the impedance of free space as $\eta_0=376.7\,\Omega$, the characteristic impedance "
    r"of the line is closest to",
    [r"$28.6\,\Omega$", r"$132\,\Omega$", r"$65.9\,\Omega$", r"$50.0\,\Omega$"],
    2,
    r"For a coaxial line the per-unit-length inductance and capacitance are "
    r"$L'=\dfrac{\mu_0}{2\pi}\ln(b/a)$ and $C'=\dfrac{2\pi\epsilon_0}{\ln(b/a)}$, so "
    r"$Z_0=\sqrt{L'/C'}=\dfrac{1}{2\pi}\sqrt{\dfrac{\mu_0}{\epsilon_0}}\,\ln\!\left(\dfrac{b}{a}\right)="
    r"\dfrac{\eta_0}{2\pi}\ln\!\left(\dfrac{b}{a}\right)$. Numerically $\eta_0/2\pi=59.96\,\Omega$ and "
    r"$\ln 3=1.0986$, giving $Z_0=65.9\,\Omega$. Option A is the logarithm trap - using $\log_{10}3=0.477$ "
    r"instead of the natural logarithm scales the answer down by $\ln 10=2.303$ and yields $28.6\,\Omega$. "
    r"Option B drops the factor of $2$ and uses $\eta_0/\pi$. Option D is pure recognition bait: $50\,\Omega$ "
    r"is the industry-standard cable impedance and is therefore the most tempting number on the page, but it "
    r"corresponds to $b/a=2.30$, not $3$. Observe also that $Z_0$ depends only on the RATIO $b/a$, never on "
    r"the absolute radii, and that the phase velocity $1/\sqrt{L'C'}=c$ is independent of geometry entirely.",
    ["coaxial line", "characteristic impedance", "transmission line"])

add("B", "relativity", "relativistic Doppler shift of a receding source", "MCQ",
    r"A distant galaxy recedes from the Earth at $\beta=v/c=0.6$. A spectral line emitted with rest "
    r"wavelength $\lambda_0$ is observed on Earth at wavelength $\lambda$. The ratio $\lambda/\lambda_0$ is",
    [r"$2.00$", r"$1.25$", r"$0.50$", r"$1.60$"],
    0,
    r"The longitudinal relativistic Doppler formula for a RECEDING source is "
    r"$\dfrac{\lambda}{\lambda_0}=\sqrt{\dfrac{1+\beta}{1-\beta}}$. With $\beta=0.6$ this is "
    r"$\sqrt{1.6/0.4}=\sqrt{4}=2.00$, a redshift $z=\lambda/\lambda_0-1=1$. Every distractor is a specific "
    r"error. Option B is $\gamma=1/\sqrt{1-\beta^2}=1.25$, the answer you get by applying time dilation to "
    r"the emitted period and forgetting that the source also moves further away between successive "
    r"wavefronts - the classical recession factor and the dilation factor BOTH contribute. Option C is "
    r"$\sqrt{(1-\beta)/(1+\beta)}=0.5$, the same formula with the sign of $\beta$ flipped, i.e. an "
    r"APPROACHING source; recession must lengthen the wavelength, so any answer below $1$ is wrong on "
    r"inspection. Option D is the non-relativistic result $1+\beta=1.6$, which is the leading behaviour but "
    r"misses the $\gamma$ correction that matters at $\beta=0.6$.",
    ["relativistic Doppler", "redshift", "longitudinal"])

add("B", "thermo", "Clausius-Clapeyron shift of a boiling point", "MCQ",
    r"Water boils at $100\,{}^\circ\mathrm{C}$ under $1$ atm. Its enthalpy of vaporisation is "
    r"$40.65\,\mathrm{kJ\,mol^{-1}}$ and may be treated as constant; the vapour behaves ideally and the "
    r"liquid volume is negligible. The boiling point at $0.5$ atm is closest to",
    [r"$50.0\,{}^\circ\mathrm{C}$", r"$120.8\,{}^\circ\mathrm{C}$",
     r"$88.9\,{}^\circ\mathrm{C}$", r"$81.3\,{}^\circ\mathrm{C}$"],
    3,
    r"The integrated Clausius-Clapeyron relation is "
    r"$\ln\!\dfrac{P_2}{P_1}=-\dfrac{\Delta H_{\mathrm{vap}}}{R}\left(\dfrac{1}{T_2}-\dfrac{1}{T_1}\right)$. "
    r"Rearranging, $\dfrac{1}{T_2}=\dfrac{1}{T_1}+\dfrac{R}{\Delta H}\ln\!\dfrac{P_1}{P_2}$. With "
    r"$T_1=373.15\,\mathrm{K}$, $R/\Delta H=8.314/40650=2.045\times10^{-4}$ and $\ln 2=0.6931$, "
    r"$1/T_2=2.6799\times10^{-3}+1.4175\times10^{-4}=2.8216\times10^{-3}$, so $T_2=354.4\,\mathrm{K}="
    r"81.3\,{}^\circ\mathrm{C}$. Option B is the sign trap: writing $-\ln(P_1/P_2)$ pushes the boiling "
    r"point UP to $120.8\,{}^\circ\mathrm{C}$, which is physically absurd - reducing the pressure must make "
    r"a liquid boil at a LOWER temperature, which is why water boils below $100\,{}^\circ\mathrm{C}$ on a "
    r"mountain. Option A is the trap of assuming the boiling point scales linearly with pressure, halving "
    r"$100\,{}^\circ\mathrm{C}$; the relation is logarithmic in $P$ and reciprocal in $T$, and in any case "
    r"the linear scaling would have to be applied on the KELVIN scale, never on the Celsius scale.",
    ["Clausius-Clapeyron", "phase equilibrium", "boiling point"])

# ----------------------------------------------------------------- PART C ---
add("C", "quantum", "attractive delta well under a doubled coupling", "MCQ",
    r"A particle of mass $m$ moves in one dimension in the attractive potential $V(x)=-\alpha\,\delta(x)$ "
    r"with $\alpha>0$. For a certain $\alpha$ the binding energy of the system is measured to be "
    r"$3.0\,\mathrm{eV}$. The strength is now doubled to $2\alpha$, all else unchanged. The new binding "
    r"energy and the total number of bound states are, respectively,",
    [r"$6.0\,\mathrm{eV}$ and one bound state",
     r"$12.0\,\mathrm{eV}$ and two bound states",
     r"$12.0\,\mathrm{eV}$ and one bound state",
     r"$6.0\,\mathrm{eV}$ and two bound states"],
    2,
    r"Matching the discontinuity in $\psi'$ across the delta function, "
    r"$\psi'(0^+)-\psi'(0^-)=-\dfrac{2m\alpha}{\hbar^2}\psi(0)$, gives the unique bound state "
    r"$\psi(x)=\sqrt{\kappa}\,e^{-\kappa|x|}$ with $\kappa=m\alpha/\hbar^2$ and energy "
    r"$E=-\dfrac{\hbar^2\kappa^2}{2m}=-\dfrac{m\alpha^2}{2\hbar^2}$. The binding energy is therefore "
    r"QUADRATIC in the coupling: doubling $\alpha$ multiplies it by four, so $3.0\,\mathrm{eV}$ becomes "
    r"$12.0\,\mathrm{eV}$. Options A and D carry the linear-scaling error, which is the dominant mistake "
    r"here. The second half of the question is the deeper trap. A one-dimensional delta well supports "
    r"EXACTLY ONE bound state no matter how strong it is made, because the derivation above yields a single "
    r"value of $\kappa$; deepening the well pulls that one level further down but never manufactures a "
    r"second. Intuition drawn from the finite square well - where new levels appear as the well deepens - is "
    r"misleading, because the delta well has zero width and so admits only one node-free solution. Note "
    r"also that in one dimension ANY attractive potential, however weak, binds at least one state.",
    ["delta potential", "bound state", "scaling"])

add("C", "statmech", "Schottky anomaly peak temperature", "MCQ",
    r"A solid contains non-interacting magnetic impurities, each behaving as a two-level system with an "
    r"energy gap $\varepsilon$ such that $\varepsilon/k_B=100\,\mathrm{K}$. The impurity contribution to "
    r"the heat capacity passes through a maximum (the Schottky anomaly) at a temperature closest to",
    [r"$100\,\mathrm{K}$", r"$41.7\,\mathrm{K}$", r"$50.0\,\mathrm{K}$", r"$25.0\,\mathrm{K}$"],
    1,
    r"With $x=\varepsilon/k_BT$ the two-level heat capacity is "
    r"$C=Nk_B\,x^2\dfrac{e^{x}}{\left(1+e^{x}\right)^2}$. Maximising with respect to $x$ gives the "
    r"transcendental condition $x\tanh(x/2)=2$, whose root is $x=2.399$, i.e. "
    r"$k_BT/\varepsilon=1/2.399=0.4168$. Hence $T_{\max}=0.4168\times100=41.7\,\mathrm{K}$. Option A is the "
    r"dimensional-analysis trap and by far the most attractive wrong answer: $\varepsilon/k_B$ is the only "
    r"temperature in the problem, so it looks like the natural scale, but the maximum sits at a definite "
    r"NUMERICAL fraction of it, a little above $0.4$. The reason the peak falls below $\varepsilon/k_B$ is "
    r"that $C$ measures how sharply the occupation responds to temperature; once $k_BT$ approaches "
    r"$\varepsilon$ the level is already close to being equally populated, the response saturates and $C$ "
    r"falls again as $1/T^2$. Both tails matter: $C$ is exponentially small as $T\to0$ because the gap "
    r"freezes the system out, and the resulting bump is the signature of ANY system with a finite level "
    r"spacing and no states above it.",
    ["Schottky anomaly", "heat capacity maximum", "magnetic impurities"])

add("C", "classical", "amplitude resonance of a damped driven oscillator", "MCQ",
    r"A damped oscillator driven by a harmonic force obeys "
    r"$\ddot{x}+\gamma\dot{x}+\omega_0^2x=\dfrac{F_0}{m}\cos\omega t$ with "
    r"$\omega_0=1000\,\mathrm{rad\,s^{-1}}$ and $\gamma=200\,\mathrm{s^{-1}}$. The driving frequency at "
    r"which the STEADY-STATE AMPLITUDE is largest is closest to",
    [r"$989.9\,\mathrm{rad\,s^{-1}}$", r"$1000.0\,\mathrm{rad\,s^{-1}}$",
     r"$995.0\,\mathrm{rad\,s^{-1}}$", r"$979.8\,\mathrm{rad\,s^{-1}}$"],
    0,
    r"The steady-state amplitude is "
    r"$A(\omega)=\dfrac{F_0/m}{\sqrt{\left(\omega_0^2-\omega^2\right)^2+\gamma^2\omega^2}}$. Minimising the "
    r"radicand, $\dfrac{d}{d\omega^2}\left[\left(\omega_0^2-\omega^2\right)^2+\gamma^2\omega^2\right]=0$ "
    r"gives $\omega_r=\sqrt{\omega_0^2-\gamma^2/2}=\sqrt{10^6-2\times10^4}=989.9\,\mathrm{rad\,s^{-1}}$. "
    r"This problem is built around three distinct frequencies that damping separates and that candidates "
    r"routinely conflate. Option B is the undamped natural frequency $\omega_0=1000$, the answer if damping "
    r"is ignored in locating the peak. Option C is the FREE damped oscillation frequency "
    r"$\omega_d=\sqrt{\omega_0^2-\gamma^2/4}=995.0$, which governs the transient ringing, not the driven "
    r"response. Option D is $\sqrt{\omega_0^2-\gamma^2}=979.8$, a plausible-looking but spurious "
    r"combination. The ordering is always $\omega_r<\omega_d<\omega_0$, and here the quality factor is "
    r"$Q=\omega_0/\gamma=5$, high enough that all three cluster within $2\%$ - which is exactly why the "
    r"distractors are dangerous. Note that the VELOCITY amplitude peaks at $\omega_0$ exactly, for any "
    r"damping.",
    ["driven oscillator", "amplitude resonance", "quality factor"])

add("C", "solid", "carrier density from a Hall measurement", "MCQ",
    r"A rectangular semiconductor slab of thickness $0.5\,\mathrm{mm}$ (measured along the magnetic "
    r"field) carries a current of $5.0\,\mathrm{mA}$. A magnetic field of $0.4\,\mathrm{T}$ is applied "
    r"perpendicular to the current, and a Hall voltage of $2.0\,\mathrm{mV}$ is measured. Assuming a "
    r"single carrier type, the carrier density is closest to",
    [r"$6.2\times10^{18}\,\mathrm{m^{-3}}$", r"$2.5\times10^{22}\,\mathrm{m^{-3}}$",
     r"$1.25\times10^{25}\,\mathrm{m^{-3}}$", r"$1.25\times10^{22}\,\mathrm{m^{-3}}$"],
    3,
    r"In steady state the Lorentz force on the carriers is balanced by the transverse electric field, "
    r"giving the Hall voltage $V_H=\dfrac{IB}{n\,e\,t}$ where $t$ is the slab dimension ALONG the field. "
    r"Solving, $n=\dfrac{IB}{e\,t\,V_H}=\dfrac{(5.0\times10^{-3})(0.4)}"
    r"{(1.602\times10^{-19})(0.5\times10^{-3})(2.0\times10^{-3})}=1.25\times10^{22}\,\mathrm{m^{-3}}$. "
    r"Option A is the trap of omitting the thickness altogether, which not only changes the number but "
    r"leaves the expression with the wrong dimensions - a units check kills it immediately. Option B is a "
    r"stray factor of two, the usual result of confusing the slab thickness with its width. Option C "
    r"mishandles the millimetre-to-metre conversion by three orders. The structural point worth "
    r"remembering is that $V_H$ is inversely proportional to $t$ but INDEPENDENT of the length and width of "
    r"the sample, which is why Hall bars are made thin: a thinner slab gives a larger signal. The sign of "
    r"$V_H$, not its magnitude, is what distinguishes electron from hole conduction.",
    ["Hall effect", "carrier density", "Hall voltage"])

add("C", "atomic", "rotational Raman versus infrared line spacing", "MCQ",
    r"The rotational constant of a diatomic molecule is $B=10.59\,\mathrm{cm^{-1}}$. In its PURE "
    r"ROTATIONAL RAMAN spectrum, the spacing between adjacent Stokes lines and the shift of the FIRST "
    r"Stokes line from the Rayleigh line are, respectively,",
    [r"$21.18\,\mathrm{cm^{-1}}$ and $42.36\,\mathrm{cm^{-1}}$",
     r"$42.36\,\mathrm{cm^{-1}}$ and $63.54\,\mathrm{cm^{-1}}$",
     r"$42.36\,\mathrm{cm^{-1}}$ and $21.18\,\mathrm{cm^{-1}}$",
     r"$21.18\,\mathrm{cm^{-1}}$ and $63.54\,\mathrm{cm^{-1}}$"],
    1,
    r"Rotational Raman scattering is a TWO-PHOTON process, so its selection rule is $\Delta J=\pm2$, "
    r"not the $\Delta J=\pm1$ of one-photon infrared absorption. With term values $F(J)=BJ(J+1)$, the "
    r"Stokes shift for $J\to J+2$ is $F(J+2)-F(J)=B(4J+6)$. Putting $J=0,1,2,\dots$ gives shifts "
    r"$6B,10B,14B,\dots$: the first Stokes line sits at $6B=63.54\,\mathrm{cm^{-1}}$ from the Rayleigh "
    r"line and successive lines are separated by $4B=42.36\,\mathrm{cm^{-1}}$. Option A is the central "
    r"trap - it quotes the INFRARED spacing $2B=21.18\,\mathrm{cm^{-1}}$, correct for $\Delta J=\pm1$ but "
    r"wrong for Raman, and is chosen by anyone who does not notice the change of selection rule. Option C "
    r"gets the spacing right but places the first line at $2B$, forgetting the $6B$ gap that opens up "
    r"because $J=0\to2$ skips a level. That larger initial gap is the visual signature of a rotational "
    r"Raman spectrum. Note that Raman activity requires an anisotropic POLARISABILITY, so homonuclear "
    r"molecules such as $\mathrm{N_2}$ and $\mathrm{O_2}$ - infrared-inactive because they have no dipole "
    r"moment - do show rotational Raman spectra.",
    ["rotational Raman", "selection rules", "Stokes lines"])

add("C", "mathphys", "contour integration with a second-order pole", "MCQ",
    r"Evaluate $\displaystyle I=\int_0^{\infty}\frac{dx}{\left(x^2+a^2\right)^2}$ for $a=2$.",
    [r"$\dfrac{\pi}{16}$", r"$\dfrac{\pi}{8}$", r"$\dfrac{\pi}{32}$", r"$\dfrac{\pi}{64}$"],
    2,
    r"The integrand is even, so $I=\dfrac12\displaystyle\int_{-\infty}^{\infty}\frac{dx}"
    r"{\left(x^2+a^2\right)^2}$. Close the contour in the upper half plane, where the only singularity is a "
    r"DOUBLE pole at $z=ia$. For a second-order pole the residue requires a derivative: "
    r"$\mathrm{Res}=\lim_{z\to ia}\dfrac{d}{dz}\left[\dfrac{(z-ia)^2}{(z-ia)^2(z+ia)^2}\right]="
    r"\lim_{z\to ia}\dfrac{-2}{(z+ia)^3}=\dfrac{-2}{-8ia^3}=\dfrac{1}{4ia^3}$. Then "
    r"$\int_{-\infty}^{\infty}=2\pi i\cdot\dfrac{1}{4ia^3}=\dfrac{\pi}{2a^3}$ and "
    r"$I=\dfrac{\pi}{4a^3}$. With $a=2$, $I=\pi/32\approx0.0982$. Option A is the trap of forgetting the "
    r"factor of one half that converts the full line to the half line - the single most common slip in this "
    r"family. Option B is $\pi/(4a)$, the answer to the DIFFERENT integral "
    r"$\int_0^{\infty}dx/(x^2+a^2)$, which has only a simple pole; quoting it means the squared denominator "
    r"was never noticed. A fast dimensional check settles the matter: the integrand scales as $a^{-4}$ and "
    r"$dx$ as $a$, so $I$ must go as $a^{-3}$, which immediately rules out any answer linear in $1/a$.",
    ["contour integration", "double pole", "residue theorem"])

assert len(Q) == 12, len(Q)

partC = {}
tally = {}
for q in Q:
    partC[q["part"]] = partC.get(q["part"], 0) + 1
    tally[q["type"]] = tally.get(q["type"], 0) + 1

# CSIR quotes the ATTEMPTABLE maximum, not the sum over every printed question:
# Part B 25 Q attempt 20 -> 70 marks, Part C 30 Q attempt 20 -> 100 marks.
# Mirror that here so the cockpit's "score / maxScore" is actually reachable.
LIMITS = {"B": {"max": 5}, "C": {"max": 4}}
PARTMK = {"B": 3.5, "C": 5.0}
maxScore = sum(LIMITS[p]["max"] * PARTMK[p] for p in LIMITS)
for p in LIMITS:
    assert LIMITS[p]["max"] <= partC[p], "cap exceeds question count in part " + p

bank = {
    "id": "pf-apex-csir-1",
    "label": "APEX CSIR I - CSIR-NET sting (Part B + Part C - 12 Q)",
    "series": "APEX-CSIR",
    "stage": "C1",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": ("First CSIR-NATIVE apex bank. Genuine CSIR-NET Physical Sciences format: every item is a "
             "four-option single-correct MCQ, no NAT and no MSQ. Part B scores +3.5/-0.875 and Part C "
             "+5/-1.25, with CSIR-style attempt caps. AI-generated practice, not a past paper."),
    "durationSec": 3300,
    "totalQ": 12,
    "maxScore": maxScore,
    "figCount": 0,
    "partCounts": partC,
    "limits": LIMITS,
    "typeTally": tally,
    "questions": Q,
}

out = "/home/user/paperforge-bank-apex-csir1.js"
js = ("/* APEX CSIR I - pf-apex-csir-1 - CSIR-NET sting (Part B + Part C - 12 Q) */\n"
      "window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-csir-1\"] = "
      + json.dumps(bank, ensure_ascii=False, indent=2) + ";\n")
with open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js), "bytes ->", out)
print("partCounts", partC, "typeTally", tally, "maxScore", maxScore)
