#!/usr/bin/env python3
# TOPICFORGE APEX TIER - quantum lane
# Emits a new mock appended to the existing `quantum` bank, in TopicForge's OWN
# schema: {id, sub, concept, diff, q, o, a, sol, vfy}.
#
# New difficulty key: diff = "forge"  ->  displayed as APEX, scored +5 / -1.25
# (true CSIR Part C marking, WITH negative). The existing seed/standard/apex
# tiers are untouched; "apex" there is honestly MODERATE+ recall.
import json
import re

P = []


def add(sub, concept, q, o, a, sol, vfy):
    P.append({
        "id": "TF-QM-A1-Q%02d" % (len(P) + 1),
        "sub": sub,
        "concept": concept,
        "diff": "forge",
        "q": q,
        "o": o,
        "a": a,
        "sol": sol,
        "vfy": vfy,
    })


# 1 - key B
add("variational-method", "gaussian-trial-delta-well",
    r"A Gaussian trial function $\psi(x)=\left(\tfrac{2A}{\pi}\right)^{1/4}e^{-Ax^{2}}$ is used to "
    r"estimate the ground-state energy of the one-dimensional attractive delta well "
    r"$V(x)=-\alpha\,\delta(x)$. The ratio of the variational estimate to the EXACT ground-state energy is",
    [r"$1$", r"$\dfrac{2}{\pi}$", r"$\dfrac{\pi}{2}$", r"$\dfrac{1}{2}$"],
    1,
    r"The kinetic expectation is $\langle T\rangle=\dfrac{\hbar^{2}A}{2m}$ and the potential term is "
    r"$-\alpha|\psi(0)|^{2}=-\alpha\sqrt{2A/\pi}$, so "
    r"$E(A)=\dfrac{\hbar^{2}A}{2m}-\alpha\sqrt{\dfrac{2A}{\pi}}$. Setting $dE/dA=0$ gives "
    r"$A^{*}=\dfrac{2m^{2}\alpha^{2}}{\pi\hbar^{4}}$ and hence "
    r"$E_{\mathrm{var}}=-\dfrac{m\alpha^{2}}{\pi\hbar^{2}}$. The exact answer is "
    r"$E_{\mathrm{exact}}=-\dfrac{m\alpha^{2}}{2\hbar^{2}}$, so the ratio is $2/\pi=0.637$. The "
    r"variational estimate recovers only about $64\%$ of the true binding energy, yet it lies ABOVE the "
    r"exact value as the variational theorem demands - a less negative number is a higher energy. The "
    r"discrepancy is structural, not numerical: the true eigenfunction $e^{-\kappa|x|}$ has a CUSP at the "
    r"origin, where the delta function lives, while every Gaussian is smooth there. No amount of tuning "
    r"$A$ can reproduce a derivative discontinuity, so the trial family is qualitatively wrong at exactly "
    r"the point that matters most. Choosing $1$ assumes the method is exact; choosing $\pi/2$ inverts the "
    r"ratio and would place the estimate BELOW the ground state, violating the theorem outright.",
    r"sympy: E(A)=hbar^2*A/(2m) - alpha*sqrt(2A/pi); dE/dA=0 at A=2*alpha^2*m^2/(pi*hbar^4); "
    r"E_min=-alpha^2*m/(pi*hbar^2); exact=-alpha^2*m/(2*hbar^2); ratio=2/pi=0.6366197723675814.")

# 2 - key D
add("wkb-approximation", "bouncing-ball-quantisation",
    r"A particle of mass $m$ bounces vertically on a perfectly rigid floor under gravity, so that "
    r"$V(z)=mgz$ for $z>0$ and $V=\infty$ for $z<0$. In the WKB approximation the energy levels scale with "
    r"the quantum number $n$ as",
    [r"$E_n\propto n$", r"$E_n\propto n^{2}$",
     r"$E_n\propto n^{1/2}$", r"$E_n\propto n^{2/3}$"],
    3,
    r"With one hard wall and one smooth turning point the quantisation condition carries the $3/4$ "
    r"index: $\displaystyle\int_{0}^{z_t}p\,dz=\left(n-\tfrac14\right)\pi\hbar$. Using "
    r"$p=\sqrt{2m(E-mgz)}$ and $z_t=E/mg$, the integral evaluates to "
    r"$\dfrac{2}{3}\dfrac{\sqrt{2m}\,E^{3/2}}{mg}$, so $E^{3/2}\propto\left(n-\tfrac14\right)$ and "
    r"therefore $E_n\propto n^{2/3}$ at large $n$. Explicitly "
    r"$E_n=\left[\dfrac{9\pi^{2}mg^{2}\hbar^{2}}{8}\left(n-\tfrac14\right)^{2}\right]^{1/3}$. The "
    r"exponent follows directly from the LINEAR potential and is worth reading off dimensionally rather "
    r"than memorising: a harmonic well gives $E\propto n$, an infinite square well $E\propto n^{2}$, and "
    r"a general $V\propto|z|^{k}$ gives $E\propto n^{2k/(k+2)}$, which returns $2/3$ at $k=1$. Comparing "
    r"with the exact treatment, the true levels are set by the zeros of the Airy function; the WKB ground "
    r"state is low by only about $0.4\%$, and the agreement improves rapidly with $n$.",
    r"WKB coeff for n=1: (9*pi^2*(3/4)^2/8)^(1/3)=1.841584 vs exact Airy a1/2^(1/3)=1.855757; "
    r"ratio 0.99236, i.e. WKB accurate to 0.4% already at the ground state.")

# 3 - key A
add("time-dependent-qm", "sudden-approximation-overlap",
    r"A particle sits in the ground state of a harmonic oscillator of frequency $\omega$. The spring "
    r"constant is SUDDENLY quadrupled, so that the frequency jumps to $2\omega$. The probability that the "
    r"particle is found in the ground state of the new oscillator is",
    [r"$\dfrac{2\sqrt{2}}{3}$", r"$\dfrac{1}{2}$", r"$1$", r"$\dfrac{8}{9}$"],
    0,
    r"In the sudden approximation the wavefunction has no time to change, so the probability is the "
    r"squared overlap of the two ground states. For Gaussians "
    r"$\psi_i\propto e^{-m\omega_ix^{2}/2\hbar}$ the overlap integral gives "
    r"$\left|\langle0'|0\rangle\right|^{2}=\dfrac{2\sqrt{\omega_1\omega_2}}{\omega_1+\omega_2}$. With "
    r"$\omega_2=2\omega_1$ this is $\dfrac{2\sqrt{2}}{3}=0.943$. Note that quadrupling the SPRING "
    r"CONSTANT only doubles the frequency, since $\omega=\sqrt{k/m}$ - a deliberate step in the stem. "
    r"The answer $1$ would require the state to remain an eigenstate, which it does not: the old ground "
    r"state is too wide for the new, stiffer well and therefore contains admixtures of the excited "
    r"states. Only EVEN excited states appear, because both Gaussians are symmetric and the overlap with "
    r"any odd state vanishes by parity - so the residual $5.7\%$ is distributed over $n'=2,4,6,\dots$. "
    r"The value $0.971$ is the amplitude $\langle0'|0\rangle$ rather than its square, a distinction the "
    r"Born rule makes essential.",
    r"|<0'|0>|^2 = 2*sqrt(w1*w2)/(w1+w2) with w2=2*w1 -> 2*sqrt(2)/3 = 0.9428090415820634; "
    r"amplitude = 0.9710 (the trap value).")

# 4 - key C
add("magnetic-quantum-systems", "landau-level-degeneracy",
    r"Electrons are confined to a two-dimensional sheet of area $S$ in a perpendicular magnetic field "
    r"$B$. Ignoring spin, the number of states in each Landau level is",
    [r"$\dfrac{eBS}{2\pi\hbar^{2}}$", r"$\dfrac{2eBS}{h}$",
     r"$\dfrac{eBS}{h}$", r"$\dfrac{eBS}{4\pi\hbar}$"],
    2,
    r"Each Landau level holds one state per quantum of magnetic flux threading the sample, so the "
    r"degeneracy is $N=\dfrac{\Phi}{\Phi_0}=\dfrac{BS}{h/e}=\dfrac{eBS}{h}$. Equivalently "
    r"$N=\dfrac{eBS}{2\pi\hbar}$, which is the same expression written with $\hbar$; option A differs "
    r"from it by a spurious extra factor of $\hbar$ and so is not even dimensionless, which settles it "
    r"without any physics. Option B double counts, as one would if spin degeneracy were included after "
    r"the stem has explicitly excluded it. Numerically the density is "
    r"$eB/h=2.42\times10^{14}\,\mathrm{m^{-2}}$ per tesla per level, or about "
    r"$2.4\times10^{10}\,\mathrm{cm^{-2}}$ - large enough that at a few tesla a typical "
    r"two-dimensional electron gas fills only a handful of levels, which is precisely the regime where "
    r"the quantum Hall effect appears. The result is independent of the electron mass and of the level "
    r"index: every Landau level, however high, holds exactly the same number of states, and the mass "
    r"enters only through the SPACING $\hbar\omega_c=\hbar eB/m$.",
    r"eB/h at B=1T = 2.4180e14 per m^2 per level = 2.4180e10 per cm^2; flux quantum h/e=4.1357e-15 Wb.")

# 5 - key A
add("identical-particles", "two-spin-one-symmetry",
    r"Two identical spin-$1$ bosons occupy the SAME spatial orbital. The allowed values of the total "
    r"spin $S$ are",
    [r"$S=2$ and $S=0$ only", r"$S=2$, $S=1$ and $S=0$",
     r"$S=1$ only", r"$S=2$ only"],
    0,
    r"Combining two spin-$1$ objects gives $S=2$, $1$ and $0$, with $5+3+1=9$ states in all, matching "
    r"$3\times3$. Symmetry then selects among them. For two spin-$j$ particles the total-spin state is "
    r"symmetric under exchange when $2j-S$ is even and antisymmetric when it is odd; with $j=1$ this "
    r"makes $S=2$ and $S=0$ SYMMETRIC (six states) and $S=1$ ANTISYMMETRIC (three states). Since the "
    r"particles are bosons the total wavefunction must be symmetric, and since they share one spatial "
    r"orbital the spatial factor is already symmetric, so the spin factor must be symmetric too. Only "
    r"$S=2$ and $S=0$ survive. Listing all three values ignores the exchange constraint entirely; "
    r"choosing $S=1$ alone applies the FERMION rule, which would be right for two spin-$1$ particles "
    r"obeying Fermi statistics but is exactly backwards here. The same counting explains why two "
    r"identical spin-$\tfrac12$ fermions in one orbital are forced into the singlet - there the "
    r"antisymmetric spin state is $S=0$, and the triplet is excluded.",
    r"3x3=9 states: S=2 (5, symmetric) + S=1 (3, antisymmetric) + S=0 (1, symmetric). "
    r"Symmetric total = 6 = 3*4/2 as required for two identical bosons in one orbital.")

# 6 - key C
add("bound-states-3d", "minimum-well-depth",
    r"A particle of mass $m$ moves in a three-dimensional spherical square well of radius $a$ and "
    r"depth $V_0$. Which statement is correct?",
    [r"Any $V_0>0$ binds at least one state, as in one dimension",
     r"A bound state exists only if $V_0a^{2}\ge\dfrac{\pi^{2}\hbar^{2}}{2m}$",
     r"A bound state exists only if $V_0a^{2}\ge\dfrac{\pi^{2}\hbar^{2}}{8m}$",
     r"No bound state exists for any finite $V_0$"],
    2,
    r"For $l=0$ the substitution $u=rR$ turns the radial equation into a one-dimensional problem on "
    r"$r>0$ with the boundary condition $u(0)=0$ - equivalent to an infinite wall at the origin. That "
    r"wall is decisive: it forces the interior solution to be $\sin(kr)$ with no cosine admixture, so a "
    r"quarter wavelength must fit inside the well before the exterior decaying tail can be matched. The "
    r"condition is $ka\ge\pi/2$ with $k=\sqrt{2mV_0}/\hbar$, giving "
    r"$V_0a^{2}\ge\dfrac{\pi^{2}\hbar^{2}}{8m}$. Option A states the one-dimensional theorem, which is "
    r"true in one and two dimensions but FAILS in three - this is the single most valuable fact in the "
    r"question, and it explains why the deuteron is only just bound and why there is no bound "
    r"di-neutron. Option B is the same algebra with the quarter-wave condition mistakenly replaced by a "
    r"half-wave, $ka\ge\pi$, and so overestimates the threshold by a factor of four. Note also that "
    r"higher partial waves need deeper wells still, because the centrifugal barrier $l(l+1)\hbar^{2}/2mr^{2}$ "
    r"adds a repulsive term.",
    r"l=0 threshold: sqrt(2mV0)*a/hbar = pi/2 -> V0*a^2 = pi^2*hbar^2/(8m). "
    r"Contrast 1D and 2D, where an arbitrarily weak attractive well always binds.")

# 7 - key D
add("density-matrix", "purity-of-a-mixed-state",
    r"A qubit is described by the density matrix "
    r"$\rho=\tfrac34|0\rangle\langle0|+\tfrac14|1\rangle\langle1|$. Its purity "
    r"$\mathrm{Tr}\!\left(\rho^{2}\right)$ is",
    [r"$1$", r"$\dfrac{1}{2}$", r"$\dfrac{3}{4}$", r"$\dfrac{5}{8}$"],
    3,
    r"The matrix is diagonal, so $\rho^{2}=\mathrm{diag}\!\left(\tfrac{9}{16},\tfrac{1}{16}\right)$ and "
    r"$\mathrm{Tr}\!\left(\rho^{2}\right)=\tfrac{9}{16}+\tfrac{1}{16}=\tfrac{10}{16}=\tfrac58=0.625$. "
    r"Purity is bounded by $\tfrac1d\le\mathrm{Tr}(\rho^{2})\le1$, so for a qubit it runs from $0.5$ for "
    r"the maximally mixed state to $1$ for any pure state; the value $0.625$ places this state nearer the "
    r"mixed end. Choosing $1$ asserts purity, which holds only when $\rho$ is a projector, i.e. "
    r"$\rho^{2}=\rho$ - false here since $\tfrac{9}{16}\neq\tfrac34$. Choosing $\tfrac34$ simply quotes "
    r"the larger eigenvalue, confusing a population with a purity. The essential distinction this "
    r"question draws is between a MIXTURE and a SUPERPOSITION: the state "
    r"$\sqrt{\tfrac34}|0\rangle+\sqrt{\tfrac14}|1\rangle$ has the same diagonal populations and the same "
    r"measurement statistics in the computational basis, yet it is pure, has $\mathrm{Tr}(\rho^{2})=1$, "
    r"and carries off-diagonal coherences that make it behave completely differently in any other basis.",
    r"rho=diag(0.75,0.25) -> Tr(rho^2)=0.5625+0.0625=0.625=5/8. Bounds for d=2: 0.5 (maximally mixed) "
    r"to 1 (pure).")

# 8 - key B
add("scattering-theory", "born-yukawa-to-rutherford",
    r"In the first Born approximation the scattering amplitude for the Yukawa potential "
    r"$V(r)=\beta\dfrac{e^{-\mu r}}{r}$ is $f(q)=-\dfrac{2m\beta}{\hbar^{2}\left(q^{2}+\mu^{2}\right)}$. "
    r"In the limit $\mu\rightarrow0$ the differential cross-section behaves as",
    [r"$\dfrac{1}{\sin^{2}(\theta/2)}$", r"$\dfrac{1}{\sin^{4}(\theta/2)}$",
     r"independent of $\theta$", r"$\dfrac{1}{\sin(\theta/2)}$"],
    1,
    r"Setting $\mu=0$ leaves $f(q)=-\dfrac{2m\beta}{\hbar^{2}q^{2}}$, and for elastic scattering the "
    r"momentum transfer is $q=2k\sin(\theta/2)$. Hence "
    r"$\dfrac{d\sigma}{d\Omega}=|f|^{2}=\left(\dfrac{2m\beta}{\hbar^{2}}\right)^{2}"
    r"\dfrac{1}{16k^{4}\sin^{4}(\theta/2)}$, the Rutherford result. The recovery is exact: the Born "
    r"approximation reproduces the classical Rutherford cross-section for a pure Coulomb potential, one "
    r"of the celebrated coincidences of quantum mechanics, since the classical and quantum calculations "
    r"agree despite resting on entirely different pictures. Option A squares the amplitude only once, and "
    r"the fourth power is the signature that distinguishes Coulomb scattering from the isotropic option "
    r"C. Two caveats belong with the limit. The $\mu\rightarrow0$ cross-section DIVERGES as "
    r"$\theta\rightarrow0$, so the total cross-section is infinite - a direct consequence of the infinite "
    r"range of the Coulomb force. And in any real material the screening length $1/\mu$ is finite, which "
    r"cuts off the forward divergence and keeps the total cross-section finite.",
    r"f(q) ~ 1/q^2 with q=2k*sin(th/2) -> |f|^2 ~ 1/sin^4(th/2). Rutherford limit recovered exactly.")

# 9 - key C
add("hellmann-feynman", "parameter-derivative-of-energy",
    r"Applying the Hellmann-Feynman theorem to the one-dimensional harmonic oscillator with "
    r"$H=\dfrac{p^{2}}{2m}+\tfrac12m\omega^{2}x^{2}$, treating $\omega$ as the parameter, gives "
    r"$\langle x^{2}\rangle$ in the state $|n\rangle$ as",
    [r"$\dfrac{n\hbar}{m\omega}$", r"$\dfrac{\hbar}{2m\omega}$",
     r"$\dfrac{\left(n+\tfrac12\right)\hbar}{m\omega}$", r"$\dfrac{\left(2n+1\right)\hbar}{m\omega}$"],
    2,
    r"The theorem states $\dfrac{\partial E_n}{\partial\lambda}=\left\langle\dfrac{\partial H}"
    r"{\partial\lambda}\right\rangle$ for any parameter $\lambda$ on which $H$ depends. Here "
    r"$E_n=\left(n+\tfrac12\right)\hbar\omega$ gives "
    r"$\dfrac{\partial E_n}{\partial\omega}=\left(n+\tfrac12\right)\hbar$, while "
    r"$\dfrac{\partial H}{\partial\omega}=m\omega x^{2}$. Equating, "
    r"$\left(n+\tfrac12\right)\hbar=m\omega\langle x^{2}\rangle$, so "
    r"$\langle x^{2}\rangle=\dfrac{\left(n+\tfrac12\right)\hbar}{m\omega}$. Option B is the $n=0$ "
    r"special case quoted as though it were general - correct for the ground state, wrong for every "
    r"other. Option D omits the factor of two in the denominator. The result can be cross-checked "
    r"instantly by the virial theorem, which for a quadratic potential gives "
    r"$\langle V\rangle=\tfrac12E_n$, i.e. $\tfrac12m\omega^{2}\langle x^{2}\rangle="
    r"\tfrac12\left(n+\tfrac12\right)\hbar\omega$ - the same expression. The power of "
    r"Hellmann-Feynman is that it delivers a non-trivial expectation value with NO integration over "
    r"Hermite polynomials at all, and the same trick applied to the hydrogen atom with $\lambda=e^{2}$ "
    r"or $\lambda=l$ yields $\langle1/r\rangle$ and $\langle1/r^{2}\rangle$ just as cheaply.",
    r"dE/dw=(n+1/2)*hbar = <dH/dw> = m*w*<x^2> -> <x^2>=(n+1/2)*hbar/(m*w). "
    r"Check n=0: hbar/(2mw), the standard ground-state value. Virial cross-check agrees.")

# 10 - key A
add("geometric-phase", "aharonov-bohm-flux-period",
    r"Electrons traverse a NORMAL (non-superconducting) metal ring enclosing a magnetic flux $\Phi$ "
    r"confined entirely to a solenoid through the ring's hole, so the electrons never enter the field "
    r"region. The conductance oscillates with $\Phi$ with period",
    [r"$\dfrac{h}{e}$", r"$\dfrac{h}{2e}$", r"$\dfrac{2h}{e}$", r"no oscillation, since $B=0$ on the path"],
    0,
    r"The vector potential cannot be gauged away on a multiply connected path, and the two arms of the "
    r"ring acquire a relative phase $\Delta\varphi=\dfrac{e}{\hbar}\oint\mathbf{A}\cdot d\mathbf{l}"
    r"=\dfrac{e\Phi}{\hbar}$. Interference therefore repeats when $\Delta\varphi$ advances by $2\pi$, "
    r"i.e. every $\Phi=h/e$. Option D is the trap that the effect was invented to demolish: the electrons "
    r"move where $\mathbf{B}=0$ throughout, yet the observable interference pattern still shifts, which "
    r"is the decisive demonstration that the POTENTIALS carry physical content in quantum mechanics even "
    r"where the fields vanish. Option B, $h/2e$, is the superconducting flux quantum and is genuinely "
    r"observed - but in superconductors, where the charge carriers are Cooper PAIRS of charge $2e$, and "
    r"also in normal rings as the weaker Altshuler-Aronov-Spivak harmonic arising from time-reversed "
    r"paths that encircle the flux twice. For a single-particle interference experiment in a normal metal "
    r"the fundamental period is $h/e=4.14\times10^{-15}\,\mathrm{Wb}$.",
    r"Phase = e*Phi/hbar; 2pi advance at Phi = h/e = 4.1357e-15 Wb. Superconducting pair value h/2e "
    r"= 2.0678e-15 Wb is the distractor.")

# 11 - key B
add("degenerate-perturbation", "xy-coupling-in-2d-oscillator",
    r"A two-dimensional isotropic harmonic oscillator is perturbed by $H'=\lambda xy$. The FIRST "
    r"excited level, which is two-fold degenerate, is",
    [r"unshifted, because $\langle xy\rangle=0$ in both states",
     r"split into two levels separated by $\dfrac{\lambda\hbar}{m\omega}$",
     r"shifted uniformly by $\dfrac{\lambda\hbar}{2m\omega}$",
     r"split into three levels"],
    1,
    r"The degenerate subspace is spanned by $|1,0\rangle$ and $|0,1\rangle$. Both DIAGONAL elements "
    r"vanish, since $\langle1,0|xy|1,0\rangle=\langle x\rangle_1\langle y\rangle_0=0$, and that is "
    r"exactly why option A is tempting. But degenerate perturbation theory requires the full matrix, and "
    r"the OFF-DIAGONAL element is non-zero: "
    r"$\langle1,0|xy|0,1\rangle=\langle1|x|0\rangle\langle0|y|1\rangle=\dfrac{\hbar}{2m\omega}$. The "
    r"perturbation matrix is thus $\dfrac{\lambda\hbar}{2m\omega}\begin{pmatrix}0&1\\1&0\end{pmatrix}$, "
    r"with eigenvalues $\pm\dfrac{\lambda\hbar}{2m\omega}$ - a splitting of "
    r"$\dfrac{\lambda\hbar}{m\omega}$ between the two resulting levels. The correct zeroth-order states "
    r"are the symmetric and antisymmetric combinations "
    r"$\left(|1,0\rangle\pm|0,1\rangle\right)/\sqrt2$, which are just the normal modes along the "
    r"rotated axes $x'=(x+y)/\sqrt2$ and $y'=(x-y)/\sqrt2$. In those coordinates the perturbed "
    r"Hamiltonian is again a sum of two independent oscillators with frequencies shifted in opposite "
    r"directions, so the result is exact rather than merely first order.",
    r"<10|xy|01> = hbar/(2*m*w); matrix lambda*hbar/(2mw)*[[0,1],[1,0]]; eigenvalues "
    r"+-lambda*hbar/(2mw); separation lambda*hbar/(mw).")

# 12 - key D
add("geometric-phase", "berry-phase-solid-angle",
    r"A spin-$\tfrac12$ in a magnetic field of constant magnitude is transported adiabatically around a "
    r"closed cone of half-angle $\theta$ in parameter space. The Berry phase acquired by the spin-up "
    r"state is",
    [r"$-2\pi\left(1-\cos\theta\right)$", r"$-\pi\cos\theta$",
     r"$-2\pi\cos\theta$", r"$-\pi\left(1-\cos\theta\right)$"],
    3,
    r"For a spin-$j$ state the Berry phase is $\gamma=-m_j\Omega$, where $\Omega$ is the solid angle "
    r"subtended at the origin by the closed circuit in field space. A cone of half-angle $\theta$ "
    r"subtends $\Omega=2\pi\left(1-\cos\theta\right)$, and for the spin-up state $m_j=+\tfrac12$, so "
    r"$\gamma=-\pi\left(1-\cos\theta\right)$. Option A omits the factor $m_j=\tfrac12$ and returns the "
    r"bare solid angle. The result is strikingly independent of how FAST the circuit is traversed and of "
    r"the field's magnitude - it is purely geometric, depending only on the path swept in parameter "
    r"space, which is what distinguishes it from the ordinary dynamical phase $-\tfrac{1}{\hbar}\int "
    r"E\,dt$. Two limits are worth checking. At $\theta\rightarrow0$ the cone collapses, $\Omega=0$ and "
    r"$\gamma=0$, as it must. At $\theta=\pi$ the path encircles the entire sphere, $\Omega=4\pi$ and "
    r"$\gamma=-2\pi$; the half-integer spin then picks up a phase whose half-angle character is the same "
    r"$4\pi$ periodicity that makes a spinor change sign under a single $2\pi$ rotation.",
    r"Omega=2*pi*(1-cos(theta)); gamma=-m_j*Omega with m_j=+1/2 -> -pi*(1-cos(theta)). "
    r"theta=60deg: Omega=pi sr, gamma=-pi/2. theta=180deg: Omega=4pi, gamma=-2pi.")

assert len(P) == 12, len(P)

# ---------------- guards ----------------
letters = "".join("ABCD"[p["a"]] for p in P)
assert letters == "BDACACDBCABD", letters
counts = {c: letters.count(c) for c in "ABCD"}
assert set(counts.values()) == {3}, counts
assert all(letters[i] != letters[i + 1] for i in range(11)), "adjacent repeat"
assert not all(letters[i] == letters[i % 4] for i in range(4, 12)), "period-4 cycle"

for p in P:
    assert len(p["o"]) == 4 and len(set(p["o"])) == 4, p["id"]
    assert 0 <= p["a"] <= 3
    assert p["diff"] == "forge"
    assert len(p["sol"]) >= 400, (p["id"], len(p["sol"]))
    assert p["vfy"], p["id"]
    blob = p["q"] + p["sol"] + "".join(p["o"])
    assert blob.count("$") % 2 == 0, p["id"]
    assert not re.search(r"[\t\b\f\v\r]", blob), p["id"]
    me = "ABCD"[p["a"]]
    for m in re.findall(r"[Oo]ption ([A-D])", p["sol"]):
        assert m != me, (p["id"], "sol calls correct letter a distractor", me)

MAXSCORE = len(P) * 5.0

mock = {
    "id": "TF-QM-A1",
    "lane": "quantum",
    "title": "APEX FORGE I - Variational, WKB, Berry Phase & Many-Body Symmetry",
    "focus": sorted({p["sub"] for p in P}),
    "minutes": 40,
    "maxScore": MAXSCORE,
    "tier": "forge",
    "problems": P,
}

js = []
js.append("\n/* ---------------------------------------------------------------------")
js.append("   APEX FORGE TIER (stage T2) - appended 2026-08-26.")
js.append("   diff:\"forge\" is a NEW tier, displayed as APEX and scored +5 / -1.25")
js.append("   (true CSIR Part C marking, with negative). The pre-existing")
js.append("   seed/standard/apex problems are untouched; their top tier is")
js.append("   honestly MODERATE+ recall, not exam-apex.")
js.append("   --------------------------------------------------------------------- */")
js.append("QM.meta.scheme.forge = { p: 5, n: -1.25 };")
js.append("QM.mocks.push(" + json.dumps(mock, ensure_ascii=False, indent=2) + ");")
snippet = "\n".join(js) + "\n"

with open("/home/user/.tools/tf_apex_qm_snippet.js", "w", encoding="utf-8") as f:
    f.write(snippet)

print("snippet bytes:", len(snippet))
print("keys", letters, "| spread", counts)
print("problems", len(P), "| maxScore", MAXSCORE, "| subs", len(mock["focus"]))
