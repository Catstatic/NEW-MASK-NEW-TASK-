
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched; their top tier is
   honestly MODERATE+ recall, not exam-apex.
   --------------------------------------------------------------------- */
QM.meta.scheme.forge = { p: 5, n: -1.25 };
QM.mocks.push({
  "id": "TF-QM-A1",
  "lane": "quantum",
  "title": "APEX FORGE I - Variational, WKB, Berry Phase & Many-Body Symmetry",
  "focus": [
    "bound-states-3d",
    "degenerate-perturbation",
    "density-matrix",
    "geometric-phase",
    "hellmann-feynman",
    "identical-particles",
    "magnetic-quantum-systems",
    "scattering-theory",
    "time-dependent-qm",
    "variational-method",
    "wkb-approximation"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-QM-A1-Q01",
      "sub": "variational-method",
      "concept": "gaussian-trial-delta-well",
      "diff": "forge",
      "q": "A Gaussian trial function $\\psi(x)=\\left(\\tfrac{2A}{\\pi}\\right)^{1/4}e^{-Ax^{2}}$ is used to estimate the ground-state energy of the one-dimensional attractive delta well $V(x)=-\\alpha\\,\\delta(x)$. The ratio of the variational estimate to the EXACT ground-state energy is",
      "o": [
        "$1$",
        "$\\dfrac{2}{\\pi}$",
        "$\\dfrac{\\pi}{2}$",
        "$\\dfrac{1}{2}$"
      ],
      "a": 1,
      "sol": "The kinetic expectation is $\\langle T\\rangle=\\dfrac{\\hbar^{2}A}{2m}$ and the potential term is $-\\alpha|\\psi(0)|^{2}=-\\alpha\\sqrt{2A/\\pi}$, so $E(A)=\\dfrac{\\hbar^{2}A}{2m}-\\alpha\\sqrt{\\dfrac{2A}{\\pi}}$. Setting $dE/dA=0$ gives $A^{*}=\\dfrac{2m^{2}\\alpha^{2}}{\\pi\\hbar^{4}}$ and hence $E_{\\mathrm{var}}=-\\dfrac{m\\alpha^{2}}{\\pi\\hbar^{2}}$. The exact answer is $E_{\\mathrm{exact}}=-\\dfrac{m\\alpha^{2}}{2\\hbar^{2}}$, so the ratio is $2/\\pi=0.637$. The variational estimate recovers only about $64\\%$ of the true binding energy, yet it lies ABOVE the exact value as the variational theorem demands - a less negative number is a higher energy. The discrepancy is structural, not numerical: the true eigenfunction $e^{-\\kappa|x|}$ has a CUSP at the origin, where the delta function lives, while every Gaussian is smooth there. No amount of tuning $A$ can reproduce a derivative discontinuity, so the trial family is qualitatively wrong at exactly the point that matters most. Choosing $1$ assumes the method is exact; choosing $\\pi/2$ inverts the ratio and would place the estimate BELOW the ground state, violating the theorem outright.",
      "vfy": "sympy: E(A)=hbar^2*A/(2m) - alpha*sqrt(2A/pi); dE/dA=0 at A=2*alpha^2*m^2/(pi*hbar^4); E_min=-alpha^2*m/(pi*hbar^2); exact=-alpha^2*m/(2*hbar^2); ratio=2/pi=0.6366197723675814."
    },
    {
      "id": "TF-QM-A1-Q02",
      "sub": "wkb-approximation",
      "concept": "bouncing-ball-quantisation",
      "diff": "forge",
      "q": "A particle of mass $m$ bounces vertically on a perfectly rigid floor under gravity, so that $V(z)=mgz$ for $z>0$ and $V=\\infty$ for $z<0$. In the WKB approximation the energy levels scale with the quantum number $n$ as",
      "o": [
        "$E_n\\propto n$",
        "$E_n\\propto n^{2}$",
        "$E_n\\propto n^{1/2}$",
        "$E_n\\propto n^{2/3}$"
      ],
      "a": 3,
      "sol": "With one hard wall and one smooth turning point the quantisation condition carries the $3/4$ index: $\\displaystyle\\int_{0}^{z_t}p\\,dz=\\left(n-\\tfrac14\\right)\\pi\\hbar$. Using $p=\\sqrt{2m(E-mgz)}$ and $z_t=E/mg$, the integral evaluates to $\\dfrac{2}{3}\\dfrac{\\sqrt{2m}\\,E^{3/2}}{mg}$, so $E^{3/2}\\propto\\left(n-\\tfrac14\\right)$ and therefore $E_n\\propto n^{2/3}$ at large $n$. Explicitly $E_n=\\left[\\dfrac{9\\pi^{2}mg^{2}\\hbar^{2}}{8}\\left(n-\\tfrac14\\right)^{2}\\right]^{1/3}$. The exponent follows directly from the LINEAR potential and is worth reading off dimensionally rather than memorising: a harmonic well gives $E\\propto n$, an infinite square well $E\\propto n^{2}$, and a general $V\\propto|z|^{k}$ gives $E\\propto n^{2k/(k+2)}$, which returns $2/3$ at $k=1$. Comparing with the exact treatment, the true levels are set by the zeros of the Airy function; the WKB ground state is low by only about $0.4\\%$, and the agreement improves rapidly with $n$.",
      "vfy": "WKB coeff for n=1: (9*pi^2*(3/4)^2/8)^(1/3)=1.841584 vs exact Airy a1/2^(1/3)=1.855757; ratio 0.99236, i.e. WKB accurate to 0.4% already at the ground state."
    },
    {
      "id": "TF-QM-A1-Q03",
      "sub": "time-dependent-qm",
      "concept": "sudden-approximation-overlap",
      "diff": "forge",
      "q": "A particle sits in the ground state of a harmonic oscillator of frequency $\\omega$. The spring constant is SUDDENLY quadrupled, so that the frequency jumps to $2\\omega$. The probability that the particle is found in the ground state of the new oscillator is",
      "o": [
        "$\\dfrac{2\\sqrt{2}}{3}$",
        "$\\dfrac{1}{2}$",
        "$1$",
        "$\\dfrac{8}{9}$"
      ],
      "a": 0,
      "sol": "In the sudden approximation the wavefunction has no time to change, so the probability is the squared overlap of the two ground states. For Gaussians $\\psi_i\\propto e^{-m\\omega_ix^{2}/2\\hbar}$ the overlap integral gives $\\left|\\langle0'|0\\rangle\\right|^{2}=\\dfrac{2\\sqrt{\\omega_1\\omega_2}}{\\omega_1+\\omega_2}$. With $\\omega_2=2\\omega_1$ this is $\\dfrac{2\\sqrt{2}}{3}=0.943$. Note that quadrupling the SPRING CONSTANT only doubles the frequency, since $\\omega=\\sqrt{k/m}$ - a deliberate step in the stem. The answer $1$ would require the state to remain an eigenstate, which it does not: the old ground state is too wide for the new, stiffer well and therefore contains admixtures of the excited states. Only EVEN excited states appear, because both Gaussians are symmetric and the overlap with any odd state vanishes by parity - so the residual $5.7\\%$ is distributed over $n'=2,4,6,\\dots$. The value $0.971$ is the amplitude $\\langle0'|0\\rangle$ rather than its square, a distinction the Born rule makes essential.",
      "vfy": "|<0'|0>|^2 = 2*sqrt(w1*w2)/(w1+w2) with w2=2*w1 -> 2*sqrt(2)/3 = 0.9428090415820634; amplitude = 0.9710 (the trap value)."
    },
    {
      "id": "TF-QM-A1-Q04",
      "sub": "magnetic-quantum-systems",
      "concept": "landau-level-degeneracy",
      "diff": "forge",
      "q": "Electrons are confined to a two-dimensional sheet of area $S$ in a perpendicular magnetic field $B$. Ignoring spin, the number of states in each Landau level is",
      "o": [
        "$\\dfrac{eBS}{2\\pi\\hbar^{2}}$",
        "$\\dfrac{2eBS}{h}$",
        "$\\dfrac{eBS}{h}$",
        "$\\dfrac{eBS}{4\\pi\\hbar}$"
      ],
      "a": 2,
      "sol": "Each Landau level holds one state per quantum of magnetic flux threading the sample, so the degeneracy is $N=\\dfrac{\\Phi}{\\Phi_0}=\\dfrac{BS}{h/e}=\\dfrac{eBS}{h}$. Equivalently $N=\\dfrac{eBS}{2\\pi\\hbar}$, which is the same expression written with $\\hbar$; option A differs from it by a spurious extra factor of $\\hbar$ and so is not even dimensionless, which settles it without any physics. Option B double counts, as one would if spin degeneracy were included after the stem has explicitly excluded it. Numerically the density is $eB/h=2.42\\times10^{14}\\,\\mathrm{m^{-2}}$ per tesla per level, or about $2.4\\times10^{10}\\,\\mathrm{cm^{-2}}$ - large enough that at a few tesla a typical two-dimensional electron gas fills only a handful of levels, which is precisely the regime where the quantum Hall effect appears. The result is independent of the electron mass and of the level index: every Landau level, however high, holds exactly the same number of states, and the mass enters only through the SPACING $\\hbar\\omega_c=\\hbar eB/m$.",
      "vfy": "eB/h at B=1T = 2.4180e14 per m^2 per level = 2.4180e10 per cm^2; flux quantum h/e=4.1357e-15 Wb."
    },
    {
      "id": "TF-QM-A1-Q05",
      "sub": "identical-particles",
      "concept": "two-spin-one-symmetry",
      "diff": "forge",
      "q": "Two identical spin-$1$ bosons occupy the SAME spatial orbital. The allowed values of the total spin $S$ are",
      "o": [
        "$S=2$ and $S=0$ only",
        "$S=2$, $S=1$ and $S=0$",
        "$S=1$ only",
        "$S=2$ only"
      ],
      "a": 0,
      "sol": "Combining two spin-$1$ objects gives $S=2$, $1$ and $0$, with $5+3+1=9$ states in all, matching $3\\times3$. Symmetry then selects among them. For two spin-$j$ particles the total-spin state is symmetric under exchange when $2j-S$ is even and antisymmetric when it is odd; with $j=1$ this makes $S=2$ and $S=0$ SYMMETRIC (six states) and $S=1$ ANTISYMMETRIC (three states). Since the particles are bosons the total wavefunction must be symmetric, and since they share one spatial orbital the spatial factor is already symmetric, so the spin factor must be symmetric too. Only $S=2$ and $S=0$ survive. Listing all three values ignores the exchange constraint entirely; choosing $S=1$ alone applies the FERMION rule, which would be right for two spin-$1$ particles obeying Fermi statistics but is exactly backwards here. The same counting explains why two identical spin-$\\tfrac12$ fermions in one orbital are forced into the singlet - there the antisymmetric spin state is $S=0$, and the triplet is excluded.",
      "vfy": "3x3=9 states: S=2 (5, symmetric) + S=1 (3, antisymmetric) + S=0 (1, symmetric). Symmetric total = 6 = 3*4/2 as required for two identical bosons in one orbital."
    },
    {
      "id": "TF-QM-A1-Q06",
      "sub": "bound-states-3d",
      "concept": "minimum-well-depth",
      "diff": "forge",
      "q": "A particle of mass $m$ moves in a three-dimensional spherical square well of radius $a$ and depth $V_0$. Which statement is correct?",
      "o": [
        "Any $V_0>0$ binds at least one state, as in one dimension",
        "A bound state exists only if $V_0a^{2}\\ge\\dfrac{\\pi^{2}\\hbar^{2}}{2m}$",
        "A bound state exists only if $V_0a^{2}\\ge\\dfrac{\\pi^{2}\\hbar^{2}}{8m}$",
        "No bound state exists for any finite $V_0$"
      ],
      "a": 2,
      "sol": "For $l=0$ the substitution $u=rR$ turns the radial equation into a one-dimensional problem on $r>0$ with the boundary condition $u(0)=0$ - equivalent to an infinite wall at the origin. That wall is decisive: it forces the interior solution to be $\\sin(kr)$ with no cosine admixture, so a quarter wavelength must fit inside the well before the exterior decaying tail can be matched. The condition is $ka\\ge\\pi/2$ with $k=\\sqrt{2mV_0}/\\hbar$, giving $V_0a^{2}\\ge\\dfrac{\\pi^{2}\\hbar^{2}}{8m}$. Option A states the one-dimensional theorem, which is true in one and two dimensions but FAILS in three - this is the single most valuable fact in the question, and it explains why the deuteron is only just bound and why there is no bound di-neutron. Option B is the same algebra with the quarter-wave condition mistakenly replaced by a half-wave, $ka\\ge\\pi$, and so overestimates the threshold by a factor of four. Note also that higher partial waves need deeper wells still, because the centrifugal barrier $l(l+1)\\hbar^{2}/2mr^{2}$ adds a repulsive term.",
      "vfy": "l=0 threshold: sqrt(2mV0)*a/hbar = pi/2 -> V0*a^2 = pi^2*hbar^2/(8m). Contrast 1D and 2D, where an arbitrarily weak attractive well always binds."
    },
    {
      "id": "TF-QM-A1-Q07",
      "sub": "density-matrix",
      "concept": "purity-of-a-mixed-state",
      "diff": "forge",
      "q": "A qubit is described by the density matrix $\\rho=\\tfrac34|0\\rangle\\langle0|+\\tfrac14|1\\rangle\\langle1|$. Its purity $\\mathrm{Tr}\\!\\left(\\rho^{2}\\right)$ is",
      "o": [
        "$1$",
        "$\\dfrac{1}{2}$",
        "$\\dfrac{3}{4}$",
        "$\\dfrac{5}{8}$"
      ],
      "a": 3,
      "sol": "The matrix is diagonal, so $\\rho^{2}=\\mathrm{diag}\\!\\left(\\tfrac{9}{16},\\tfrac{1}{16}\\right)$ and $\\mathrm{Tr}\\!\\left(\\rho^{2}\\right)=\\tfrac{9}{16}+\\tfrac{1}{16}=\\tfrac{10}{16}=\\tfrac58=0.625$. Purity is bounded by $\\tfrac1d\\le\\mathrm{Tr}(\\rho^{2})\\le1$, so for a qubit it runs from $0.5$ for the maximally mixed state to $1$ for any pure state; the value $0.625$ places this state nearer the mixed end. Choosing $1$ asserts purity, which holds only when $\\rho$ is a projector, i.e. $\\rho^{2}=\\rho$ - false here since $\\tfrac{9}{16}\\neq\\tfrac34$. Choosing $\\tfrac34$ simply quotes the larger eigenvalue, confusing a population with a purity. The essential distinction this question draws is between a MIXTURE and a SUPERPOSITION: the state $\\sqrt{\\tfrac34}|0\\rangle+\\sqrt{\\tfrac14}|1\\rangle$ has the same diagonal populations and the same measurement statistics in the computational basis, yet it is pure, has $\\mathrm{Tr}(\\rho^{2})=1$, and carries off-diagonal coherences that make it behave completely differently in any other basis.",
      "vfy": "rho=diag(0.75,0.25) -> Tr(rho^2)=0.5625+0.0625=0.625=5/8. Bounds for d=2: 0.5 (maximally mixed) to 1 (pure)."
    },
    {
      "id": "TF-QM-A1-Q08",
      "sub": "scattering-theory",
      "concept": "born-yukawa-to-rutherford",
      "diff": "forge",
      "q": "In the first Born approximation the scattering amplitude for the Yukawa potential $V(r)=\\beta\\dfrac{e^{-\\mu r}}{r}$ is $f(q)=-\\dfrac{2m\\beta}{\\hbar^{2}\\left(q^{2}+\\mu^{2}\\right)}$. In the limit $\\mu\\rightarrow0$ the differential cross-section behaves as",
      "o": [
        "$\\dfrac{1}{\\sin^{2}(\\theta/2)}$",
        "$\\dfrac{1}{\\sin^{4}(\\theta/2)}$",
        "independent of $\\theta$",
        "$\\dfrac{1}{\\sin(\\theta/2)}$"
      ],
      "a": 1,
      "sol": "Setting $\\mu=0$ leaves $f(q)=-\\dfrac{2m\\beta}{\\hbar^{2}q^{2}}$, and for elastic scattering the momentum transfer is $q=2k\\sin(\\theta/2)$. Hence $\\dfrac{d\\sigma}{d\\Omega}=|f|^{2}=\\left(\\dfrac{2m\\beta}{\\hbar^{2}}\\right)^{2}\\dfrac{1}{16k^{4}\\sin^{4}(\\theta/2)}$, the Rutherford result. The recovery is exact: the Born approximation reproduces the classical Rutherford cross-section for a pure Coulomb potential, one of the celebrated coincidences of quantum mechanics, since the classical and quantum calculations agree despite resting on entirely different pictures. Option A squares the amplitude only once, and the fourth power is the signature that distinguishes Coulomb scattering from the isotropic option C. Two caveats belong with the limit. The $\\mu\\rightarrow0$ cross-section DIVERGES as $\\theta\\rightarrow0$, so the total cross-section is infinite - a direct consequence of the infinite range of the Coulomb force. And in any real material the screening length $1/\\mu$ is finite, which cuts off the forward divergence and keeps the total cross-section finite.",
      "vfy": "f(q) ~ 1/q^2 with q=2k*sin(th/2) -> |f|^2 ~ 1/sin^4(th/2). Rutherford limit recovered exactly."
    },
    {
      "id": "TF-QM-A1-Q09",
      "sub": "hellmann-feynman",
      "concept": "parameter-derivative-of-energy",
      "diff": "forge",
      "q": "Applying the Hellmann-Feynman theorem to the one-dimensional harmonic oscillator with $H=\\dfrac{p^{2}}{2m}+\\tfrac12m\\omega^{2}x^{2}$, treating $\\omega$ as the parameter, gives $\\langle x^{2}\\rangle$ in the state $|n\\rangle$ as",
      "o": [
        "$\\dfrac{n\\hbar}{m\\omega}$",
        "$\\dfrac{\\hbar}{2m\\omega}$",
        "$\\dfrac{\\left(n+\\tfrac12\\right)\\hbar}{m\\omega}$",
        "$\\dfrac{\\left(2n+1\\right)\\hbar}{m\\omega}$"
      ],
      "a": 2,
      "sol": "The theorem states $\\dfrac{\\partial E_n}{\\partial\\lambda}=\\left\\langle\\dfrac{\\partial H}{\\partial\\lambda}\\right\\rangle$ for any parameter $\\lambda$ on which $H$ depends. Here $E_n=\\left(n+\\tfrac12\\right)\\hbar\\omega$ gives $\\dfrac{\\partial E_n}{\\partial\\omega}=\\left(n+\\tfrac12\\right)\\hbar$, while $\\dfrac{\\partial H}{\\partial\\omega}=m\\omega x^{2}$. Equating, $\\left(n+\\tfrac12\\right)\\hbar=m\\omega\\langle x^{2}\\rangle$, so $\\langle x^{2}\\rangle=\\dfrac{\\left(n+\\tfrac12\\right)\\hbar}{m\\omega}$. Option B is the $n=0$ special case quoted as though it were general - correct for the ground state, wrong for every other. Option D omits the factor of two in the denominator. The result can be cross-checked instantly by the virial theorem, which for a quadratic potential gives $\\langle V\\rangle=\\tfrac12E_n$, i.e. $\\tfrac12m\\omega^{2}\\langle x^{2}\\rangle=\\tfrac12\\left(n+\\tfrac12\\right)\\hbar\\omega$ - the same expression. The power of Hellmann-Feynman is that it delivers a non-trivial expectation value with NO integration over Hermite polynomials at all, and the same trick applied to the hydrogen atom with $\\lambda=e^{2}$ or $\\lambda=l$ yields $\\langle1/r\\rangle$ and $\\langle1/r^{2}\\rangle$ just as cheaply.",
      "vfy": "dE/dw=(n+1/2)*hbar = <dH/dw> = m*w*<x^2> -> <x^2>=(n+1/2)*hbar/(m*w). Check n=0: hbar/(2mw), the standard ground-state value. Virial cross-check agrees."
    },
    {
      "id": "TF-QM-A1-Q10",
      "sub": "geometric-phase",
      "concept": "aharonov-bohm-flux-period",
      "diff": "forge",
      "q": "Electrons traverse a NORMAL (non-superconducting) metal ring enclosing a magnetic flux $\\Phi$ confined entirely to a solenoid through the ring's hole, so the electrons never enter the field region. The conductance oscillates with $\\Phi$ with period",
      "o": [
        "$\\dfrac{h}{e}$",
        "$\\dfrac{h}{2e}$",
        "$\\dfrac{2h}{e}$",
        "no oscillation, since $B=0$ on the path"
      ],
      "a": 0,
      "sol": "The vector potential cannot be gauged away on a multiply connected path, and the two arms of the ring acquire a relative phase $\\Delta\\varphi=\\dfrac{e}{\\hbar}\\oint\\mathbf{A}\\cdot d\\mathbf{l}=\\dfrac{e\\Phi}{\\hbar}$. Interference therefore repeats when $\\Delta\\varphi$ advances by $2\\pi$, i.e. every $\\Phi=h/e$. Option D is the trap that the effect was invented to demolish: the electrons move where $\\mathbf{B}=0$ throughout, yet the observable interference pattern still shifts, which is the decisive demonstration that the POTENTIALS carry physical content in quantum mechanics even where the fields vanish. Option B, $h/2e$, is the superconducting flux quantum and is genuinely observed - but in superconductors, where the charge carriers are Cooper PAIRS of charge $2e$, and also in normal rings as the weaker Altshuler-Aronov-Spivak harmonic arising from time-reversed paths that encircle the flux twice. For a single-particle interference experiment in a normal metal the fundamental period is $h/e=4.14\\times10^{-15}\\,\\mathrm{Wb}$.",
      "vfy": "Phase = e*Phi/hbar; 2pi advance at Phi = h/e = 4.1357e-15 Wb. Superconducting pair value h/2e = 2.0678e-15 Wb is the distractor."
    },
    {
      "id": "TF-QM-A1-Q11",
      "sub": "degenerate-perturbation",
      "concept": "xy-coupling-in-2d-oscillator",
      "diff": "forge",
      "q": "A two-dimensional isotropic harmonic oscillator is perturbed by $H'=\\lambda xy$. The FIRST excited level, which is two-fold degenerate, is",
      "o": [
        "unshifted, because $\\langle xy\\rangle=0$ in both states",
        "split into two levels separated by $\\dfrac{\\lambda\\hbar}{m\\omega}$",
        "shifted uniformly by $\\dfrac{\\lambda\\hbar}{2m\\omega}$",
        "split into three levels"
      ],
      "a": 1,
      "sol": "The degenerate subspace is spanned by $|1,0\\rangle$ and $|0,1\\rangle$. Both DIAGONAL elements vanish, since $\\langle1,0|xy|1,0\\rangle=\\langle x\\rangle_1\\langle y\\rangle_0=0$, and that is exactly why option A is tempting. But degenerate perturbation theory requires the full matrix, and the OFF-DIAGONAL element is non-zero: $\\langle1,0|xy|0,1\\rangle=\\langle1|x|0\\rangle\\langle0|y|1\\rangle=\\dfrac{\\hbar}{2m\\omega}$. The perturbation matrix is thus $\\dfrac{\\lambda\\hbar}{2m\\omega}\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}$, with eigenvalues $\\pm\\dfrac{\\lambda\\hbar}{2m\\omega}$ - a splitting of $\\dfrac{\\lambda\\hbar}{m\\omega}$ between the two resulting levels. The correct zeroth-order states are the symmetric and antisymmetric combinations $\\left(|1,0\\rangle\\pm|0,1\\rangle\\right)/\\sqrt2$, which are just the normal modes along the rotated axes $x'=(x+y)/\\sqrt2$ and $y'=(x-y)/\\sqrt2$. In those coordinates the perturbed Hamiltonian is again a sum of two independent oscillators with frequencies shifted in opposite directions, so the result is exact rather than merely first order.",
      "vfy": "<10|xy|01> = hbar/(2*m*w); matrix lambda*hbar/(2mw)*[[0,1],[1,0]]; eigenvalues +-lambda*hbar/(2mw); separation lambda*hbar/(mw)."
    },
    {
      "id": "TF-QM-A1-Q12",
      "sub": "geometric-phase",
      "concept": "berry-phase-solid-angle",
      "diff": "forge",
      "q": "A spin-$\\tfrac12$ in a magnetic field of constant magnitude is transported adiabatically around a closed cone of half-angle $\\theta$ in parameter space. The Berry phase acquired by the spin-up state is",
      "o": [
        "$-2\\pi\\left(1-\\cos\\theta\\right)$",
        "$-\\pi\\cos\\theta$",
        "$-2\\pi\\cos\\theta$",
        "$-\\pi\\left(1-\\cos\\theta\\right)$"
      ],
      "a": 3,
      "sol": "For a spin-$j$ state the Berry phase is $\\gamma=-m_j\\Omega$, where $\\Omega$ is the solid angle subtended at the origin by the closed circuit in field space. A cone of half-angle $\\theta$ subtends $\\Omega=2\\pi\\left(1-\\cos\\theta\\right)$, and for the spin-up state $m_j=+\\tfrac12$, so $\\gamma=-\\pi\\left(1-\\cos\\theta\\right)$. Option A omits the factor $m_j=\\tfrac12$ and returns the bare solid angle. The result is strikingly independent of how FAST the circuit is traversed and of the field's magnitude - it is purely geometric, depending only on the path swept in parameter space, which is what distinguishes it from the ordinary dynamical phase $-\\tfrac{1}{\\hbar}\\int E\\,dt$. Two limits are worth checking. At $\\theta\\rightarrow0$ the cone collapses, $\\Omega=0$ and $\\gamma=0$, as it must. At $\\theta=\\pi$ the path encircles the entire sphere, $\\Omega=4\\pi$ and $\\gamma=-2\\pi$; the half-integer spin then picks up a phase whose half-angle character is the same $4\\pi$ periodicity that makes a spinor change sign under a single $2\\pi$ rotation.",
      "vfy": "Omega=2*pi*(1-cos(theta)); gamma=-m_j*Omega with m_j=+1/2 -> -pi*(1-cos(theta)). theta=60deg: Omega=pi sr, gamma=-pi/2. theta=180deg: Omega=4pi, gamma=-2pi."
    }
  ]
});
