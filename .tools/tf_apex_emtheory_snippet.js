
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
EM.meta.scheme.forge = { p: 5, n: -1.25 };
EM.mocks.push({
  "id": "TF-EM-A1",
  "lane": "emtheory",
  "title": "APEX FORGE I - Lienard Power, Guide Dispersion, Gauges & Fresnel",
  "focus": [
    "boundary-value",
    "dielectrics",
    "fresnel-polarization",
    "magnetostatics",
    "maxwell-poynting",
    "radiation",
    "waveguides",
    "waves-media"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-EM-A1-Q01",
      "sub": "radiation",
      "concept": "lienard-relativistic-power",
      "diff": "forge",
      "q": "A relativistic charge of speed $v$ and Lorentz factor $\\gamma$ is accelerated with proper magnitude $a$. Comparing LINEAR acceleration ($\\mathbf{a}\\parallel\\mathbf{v}$) with CIRCULAR motion ($\\mathbf{a}\\perp\\mathbf{v}$) at the same $|a|$ and same $\\gamma$, the ratio of radiated powers $P_{\\parallel}/P_{\\perp}$ is",
      "o": [
        "$1$",
        "$\\gamma$",
        "$\\gamma^{4}$",
        "$\\gamma^{2}$"
      ],
      "a": 3,
      "sol": "The Lienard generalisation of the Larmor formula is $P=\\dfrac{\\mu_0q^{2}\\gamma^{6}}{6\\pi c}\\left(a^{2}-\\dfrac{|\\mathbf{v}\\times\\mathbf{a}|^{2}}{c^{2}}\\right)$. When $\\mathbf{a}\\parallel\\mathbf{v}$ the cross product vanishes and $P_{\\parallel}=\\dfrac{\\mu_0q^{2}\\gamma^{6}a^{2}}{6\\pi c}$. When $\\mathbf{a}\\perp\\mathbf{v}$ the cross product is $va$, so the bracket becomes $a^{2}\\left(1-\\beta^{2}\\right)=a^{2}/\\gamma^{2}$ and $P_{\\perp}=\\dfrac{\\mu_0q^{2}\\gamma^{4}a^{2}}{6\\pi c}$. The ratio is therefore $\\gamma^{2}$: linear acceleration radiates MORE at fixed proper acceleration. That sounds paradoxical next to the well-known fact that synchrotrons radiate ruinously while linacs do not, but the two statements answer different questions. In a linear accelerator the achievable $a$ is set by the field gradient and is minute, whereas circular motion imposes $a=v^{2}/R$, which is enormous at relativistic speeds. Comparing at fixed ENERGY GAIN PER UNIT LENGTH rather than fixed $a$ reverses the practical conclusion, and that is why electron-positron colliders above roughly $100\\,\\mathrm{GeV}$ must be linear.",
      "vfy": "Lienard: P = mu0 q^2 gamma^6/(6 pi c) * (a^2 - |v x a|^2/c^2). Parallel -> gamma^6 a^2; perpendicular -> gamma^6 a^2 (1-beta^2) = gamma^4 a^2. Ratio = gamma^2."
    },
    {
      "id": "TF-EM-A1-Q02",
      "sub": "waveguides",
      "concept": "waveguide-velocity-product",
      "diff": "forge",
      "q": "A hollow rectangular waveguide propagates the $\\mathrm{TE}_{10}$ mode above its cutoff frequency $f_c$. The phase velocity $v_p$ and group velocity $v_g$ satisfy",
      "o": [
        "$v_pv_g=c^{2}$, with $v_p>c$ and $v_g<c$",
        "$v_p=v_g=c$",
        "$v_pv_g=c$, with both less than $c$",
        "$v_pv_g=c^{2}$, with $v_p<c$ and $v_g>c$"
      ],
      "a": 0,
      "sol": "The guide dispersion relation is $\\beta=\\dfrac{\\omega}{c}\\sqrt{1-\\left(\\dfrac{f_c}{f}\\right)^{2}}$, from which $v_p=\\dfrac{\\omega}{\\beta}=\\dfrac{c}{\\sqrt{1-(f_c/f)^{2}}}$ and $v_g=\\dfrac{d\\omega}{d\\beta}=c\\sqrt{1-(f_c/f)^{2}}$. Their product is exactly $c^{2}$ at every frequency, so one must exceed $c$ and the other fall below it. It is the PHASE velocity that exceeds $c$ - for WR-90 at $10\\,\\mathrm{GHz}$, $v_p=1.32c$ while $v_g=0.755c$. No relativity violation occurs, because the phase velocity describes the motion of a surface of constant phase in an already-established infinite wave and carries no information; signals and energy travel at $v_g$, which stays safely below $c$ and tends to zero as $f\\rightarrow f_c$. The superluminal phase velocity has a simple geometric picture: the guided wave is a plane wave zig-zagging between the walls, and the intersection of its wavefront with the axis sweeps forward faster than the wave itself moves.",
      "vfy": "WR-90 (a=22.86mm) fc=6.5571 GHz; at f=10 GHz vp=1.3245c, vg=0.7550c, vp*vg=1.000000 c^2."
    },
    {
      "id": "TF-EM-A1-Q03",
      "sub": "maxwell-poynting",
      "concept": "radiation-pressure-on-a-conductor",
      "diff": "forge",
      "q": "A conductor carries a surface charge density $\\sigma$. The outward electrostatic force per unit area on the surface is",
      "o": [
        "$\\dfrac{\\sigma^{2}}{\\epsilon_0}$",
        "$\\dfrac{\\sigma}{\\epsilon_0}$",
        "$\\dfrac{\\sigma^{2}}{4\\epsilon_0}$",
        "$\\dfrac{\\sigma^{2}}{2\\epsilon_0}$"
      ],
      "a": 3,
      "sol": "The field just outside a conductor is $E=\\sigma/\\epsilon_0$ and just inside it is zero. The force on the surface charge cannot be found by multiplying $\\sigma$ by either of these, because a charge element does not exert force on itself. Removing the self-contribution leaves the AVERAGE of the fields on the two sides, $E_{\\mathrm{avg}}=\\tfrac12\\left(\\sigma/\\epsilon_0+0\\right)$, so the force per unit area is $\\sigma E_{\\mathrm{avg}}=\\dfrac{\\sigma^{2}}{2\\epsilon_0}$. Equivalently this is the electrostatic energy density $\\tfrac12\\epsilon_0E^{2}$ just outside, which is the Maxwell stress normal to the surface - a useful cross-check, since energy density and pressure share the same units. Using the full external field gives twice the correct answer, and that missing factor of two is the entire content of the question. The force is always OUTWARD, whatever the sign of $\\sigma$, because it depends on $\\sigma^{2}$; this is the electrostatic tension that makes a charged soap bubble expand and that sets the Rayleigh limit beyond which a charged droplet disintegrates.",
      "vfy": "E_out = sigma/eps0 = 1.1294e5 V/m at sigma=1e-6; f = sigma^2/(2 eps0) = 0.0565 N/m^2; naive sigma^2/eps0 = 0.1129 N/m^2 is exactly twice too large."
    },
    {
      "id": "TF-EM-A1-Q04",
      "sub": "boundary-value",
      "concept": "coax-energy-partition",
      "diff": "forge",
      "q": "A coaxial cable has inner radius $a$ and outer radius $b$. The radius inside which HALF the electrostatic energy per unit length is stored is",
      "o": [
        "$\\dfrac{a+b}{2}$",
        "$\\sqrt{ab}$",
        "$\\dfrac{2ab}{a+b}$",
        "$\\dfrac{b}{2}$"
      ],
      "a": 1,
      "sol": "Between the conductors $E\\propto1/r$, so the energy density is $u=\\tfrac12\\epsilon_0E^{2}\\propto1/r^{2}$. Integrating over an annular shell, the energy per unit length out to radius $r$ is $\\displaystyle\\int_{a}^{r}\\frac{1}{r'^{2}}2\\pi r'\\,dr'\\propto\\ln\\!\\frac{r}{a}$, and the total is $\\propto\\ln\\!\\frac{b}{a}$. Setting the ratio to one half gives $\\ln\\dfrac{r}{a}=\\tfrac12\\ln\\dfrac{b}{a}$, hence $r=\\sqrt{ab}$ - the GEOMETRIC mean, not the arithmetic one. For $a=1$ and $b=4$ the answer is $2$, and indeed $\\ln2$ is exactly half of $\\ln4$. The arithmetic mean $2.5$ would enclose $\\ln2.5/\\ln4=66\\%$ of the energy, noticeably more than half, which is the trap. The logarithmic measure is what makes the geometric mean natural here, and the same structure governs the coaxial capacitance and inductance, both of which depend on $b/a$ only through $\\ln(b/a)$. It also explains why most of the stored energy sits near the INNER conductor, where the field is strongest.",
      "vfy": "u ~ 1/r^2 -> energy(r) ~ ln(r/a). a=1,b=4: total ln4=1.3863, ln2=0.6931, fraction exactly 0.5000. Arithmetic mean 2.5 would give ln2.5/ln4 = 0.6610."
    },
    {
      "id": "TF-EM-A1-Q05",
      "sub": "magnetostatics",
      "concept": "displacement-current-interior-field",
      "diff": "forge",
      "q": "A parallel-plate capacitor with circular plates of radius $R$ is charged by a steady current $I$. At a radius $r<R$ BETWEEN the plates, the magnetic field is",
      "o": [
        "zero, since no conduction current flows there",
        "$\\dfrac{\\mu_0I}{2\\pi r}$",
        "$\\dfrac{\\mu_0Ir}{2\\pi R^{2}}$",
        "$\\dfrac{\\mu_0I}{2\\pi R}$"
      ],
      "a": 2,
      "sol": "The Ampere-Maxwell law is $\\oint\\mathbf{B}\\cdot d\\mathbf{l}=\\mu_0\\left(I_{\\mathrm{enc}}+\\epsilon_0\\dfrac{d\\Phi_E}{dt}\\right)$. Between the plates the conduction current is zero but the displacement term is not. With uniform field $E=\\dfrac{Q}{\\epsilon_0\\pi R^{2}}$, the flux through a loop of radius $r$ is $\\Phi_E=E\\pi r^{2}$ and $\\epsilon_0\\dfrac{d\\Phi_E}{dt}=I\\dfrac{r^{2}}{R^{2}}$. Hence $B\\cdot2\\pi r=\\mu_0I\\dfrac{r^{2}}{R^{2}}$ and $B=\\dfrac{\\mu_0Ir}{2\\pi R^{2}}$, rising linearly from the axis and matching $\\dfrac{\\mu_0I}{2\\pi R}$ at the rim, where it joins continuously onto the field of the external wire. Option A is the trap the displacement current was invented to remove: without it, Ampere's law would give different answers for two surfaces sharing the same boundary loop - one cutting the wire, one passing between the plates - and the law would be self-contradictory. Fixing that inconsistency is what led Maxwell to predict electromagnetic waves.",
      "vfy": "B(r<R) = mu0 I r/(2 pi R^2). For I=1A, R=0.05m: B(0.02)=1.60e-6 T, B(R)=4.00e-6 T, continuous with the external mu0 I/(2 pi R)."
    },
    {
      "id": "TF-EM-A1-Q06",
      "sub": "waves-media",
      "concept": "gauge-choice-and-causality",
      "diff": "forge",
      "q": "In the Coulomb gauge $\\nabla\\cdot\\mathbf{A}=0$, the scalar potential satisfies Poisson's equation and therefore responds INSTANTANEOUSLY to a change in the charge distribution. Which statement is correct?",
      "o": [
        "This violates relativity, so the Coulomb gauge is invalid for time-dependent problems",
        "The instantaneous term is exactly cancelled by a term in $\\partial\\mathbf{A}/\\partial t$, leaving $\\mathbf{E}$ and $\\mathbf{B}$ causal",
        "It is valid only in the static limit",
        "The Lorenz gauge is the only gauge in which Maxwell's equations hold"
      ],
      "a": 1,
      "sol": "Potentials are not observable; only $\\mathbf{E}$ and $\\mathbf{B}$ are, and they are gauge invariant. In the Coulomb gauge $V(\\mathbf{r},t)$ is indeed given by an instantaneous Poisson integral over the charge density, but the vector potential acquires a compensating piece such that $\\mathbf{E}=-\\nabla V-\\partial\\mathbf{A}/\\partial t$ still depends only on the retarded sources. The acausal parts cancel identically. This is why the Coulomb gauge remains the workhorse of bound-state quantum electrodynamics and of non-relativistic atomic physics, where the instantaneous Coulomb interaction between electrons is exactly what one wants to write down. Option D is false in a more basic way: Maxwell's equations hold in every gauge, since a gauge is a computational choice, not a physical condition. The Lorenz gauge is preferred for radiation problems only because it is manifestly Lorentz covariant and decouples the potentials into two symmetric wave equations, which makes the retarded solutions transparent.",
      "vfy": "Gauge invariance: E = -grad V - dA/dt and B = curl A are unchanged under V->V-dLambda/dt, A->A+grad Lambda. Observables identical in Coulomb and Lorenz gauges."
    },
    {
      "id": "TF-EM-A1-Q07",
      "sub": "fresnel-polarization",
      "concept": "fresnel-normal-incidence-two-surfaces",
      "diff": "forge",
      "q": "Light is normally incident on a parallel-sided glass slab of refractive index $1.5$ in air. Ignoring absorption and multiple internal reflections, the fraction of the incident intensity transmitted through BOTH surfaces is",
      "o": [
        "$0.92$",
        "$0.80$",
        "$0.96$",
        "$0.64$"
      ],
      "a": 0,
      "sol": "At normal incidence the intensity reflectance of a single interface is $R=\\left(\\dfrac{n_2-n_1}{n_2+n_1}\\right)^{2}=\\left(\\dfrac{0.5}{2.5}\\right)^{2}=0.04$, so each surface transmits $T=0.96$. Two surfaces in succession transmit $T^{2}=0.96^{2}=0.9216\\approx0.92$, a total loss of about $8\\%$. Option C is the trap of counting only ONE interface, forgetting that the beam must also exit. Option B applies the AMPLITUDE coefficient $0.2$ instead of the intensity coefficient $0.04$; the distinction between amplitude and intensity reflectance is the classic Fresnel pitfall, and squaring is what converts one into the other. The four-percent-per-surface figure is worth carrying as a working number: it is why an uncoated multi-element camera lens with a dozen air-glass surfaces would lose nearly forty percent of the light and suffer badly from internal flare, and why anti-reflection coatings - a quarter-wave layer of index $\\sqrt{n}$ - are universal on quality optics.",
      "vfy": "R=((1.5-1)/(1.5+1))^2=0.0400 per surface; T=0.96; two surfaces T^2=0.9216. Amplitude coefficient 0.2000 is the trap."
    },
    {
      "id": "TF-EM-A1-Q08",
      "sub": "dielectrics",
      "concept": "dielectric-image-charge",
      "diff": "forge",
      "q": "A point charge $q$ sits in vacuum a distance $d$ above the flat surface of a semi-infinite dielectric of relative permittivity $\\epsilon_r=4$. The image charge that reproduces the field in the vacuum region is",
      "o": [
        "$-q$",
        "$-\\dfrac{q}{4}$",
        "$-\\dfrac{3q}{5}$",
        "$-\\dfrac{4q}{5}$"
      ],
      "a": 2,
      "sol": "Matching the normal component of $\\mathbf{D}$ and the tangential component of $\\mathbf{E}$ at the interface gives the image charge $q'=-q\\dfrac{\\epsilon_r-1}{\\epsilon_r+1}$, located at the mirror position a distance $d$ below the surface. With $\\epsilon_r=4$ this is $-q\\dfrac{3}{5}=-0.6q$. Option A is the CONDUCTOR result, recovered correctly in the limit $\\epsilon_r\\rightarrow\\infty$, and it is the answer given by anyone who reaches for the familiar plane-image formula without noticing that the half-space is a dielectric rather than a conductor. Option B mistakes the ratio for $1/\\epsilon_r$. Two features distinguish the dielectric case from the conducting one and are worth remembering together: the image is WEAKER than $-q$, so the attraction is reduced, and the field INSIDE the dielectric is not zero - it is described by a different effective charge $q''=\\dfrac{2q}{\\epsilon_r+1}$ placed at the original position. A conductor screens completely; a dielectric only polarises.",
      "vfy": "q' = -q(er-1)/(er+1) = -0.6q at er=4. Conductor limit er->inf gives -q. Interior effective charge q'' = 2q/(er+1) = 0.4q."
    },
    {
      "id": "TF-EM-A1-Q09",
      "sub": "radiation",
      "concept": "short-dipole-radiation-resistance",
      "diff": "forge",
      "q": "A short centre-fed dipole antenna of total length $L=0.05\\lambda$ carries a uniform current. Using $R_{\\mathrm{rad}}=20\\pi^{2}\\left(L/\\lambda\\right)^{2}\\,\\Omega$, its radiation resistance is closest to",
      "o": [
        "$0.49\\,\\Omega$",
        "$73\\,\\Omega$",
        "$9.9\\,\\Omega$",
        "$377\\,\\Omega$"
      ],
      "a": 0,
      "sol": "Substituting directly, $R_{\\mathrm{rad}}=20\\pi^{2}(0.05)^{2}=20\\times9.87\\times0.0025=0.49\\,\\Omega$. The quadratic dependence on $L/\\lambda$ is the crucial feature: a short antenna is a very poor radiator, and halving its length in wavelengths quarters its radiation resistance. Because the ohmic resistance of the conductor does not shrink correspondingly, the radiation EFFICIENCY $R_{\\mathrm{rad}}/(R_{\\mathrm{rad}}+R_{\\mathrm{ohmic}})$ collapses, which is precisely the difficulty faced by electrically small antennas such as those in a mobile handset at low frequency, or by submarine communication at kilohertz wavelengths. Option B, $73\\,\\Omega$, is the radiation resistance of a resonant HALF-WAVE dipole - a standard number, and exactly the value a candidate will reach for if they miss that this antenna is short rather than resonant. Option D is the impedance of free space, $377\\,\\Omega$, which appears in the derivation but is not the answer.",
      "vfy": "R_rad = 20*pi^2*(0.05)^2 = 0.4935 ohm. Half-wave dipole 73 ohm; free-space impedance 376.7 ohm."
    },
    {
      "id": "TF-EM-A1-Q10",
      "sub": "radiation",
      "concept": "directivity-of-dipole-antennas",
      "diff": "forge",
      "q": "The directivities of a Hertzian (short) dipole and of a resonant half-wave dipole are, respectively,",
      "o": [
        "$1.0$ and $1.5$",
        "$2.15$ and $1.76$",
        "$1.5$ and $2.15$",
        "$1.5$ and $1.64$"
      ],
      "a": 3,
      "sol": "The short dipole has the radiation pattern $\\sin^{2}\\theta$, which integrates to a directivity of exactly $D=3/2$. The half-wave dipole has the slightly sharper pattern $\\left[\\dfrac{\\cos\\left(\\tfrac{\\pi}{2}\\cos\\theta\\right)}{\\sin\\theta}\\right]^{2}$ and gives $D=1.64$. Option B is the trap and a subtle one: $1.76$ and $2.15$ are these same two directivities expressed in DECIBELS, since $10\\log_{10}1.5=1.76\\,\\mathrm{dBi}$ and $10\\log_{10}1.64=2.15\\,\\mathrm{dBi}$. The option additionally transposes them. Mixing linear ratios with decibel values is one of the most common slips in antenna work, and the giveaway is that a directivity quoted as a bare number near $2$ and one quoted in dBi near $2$ describe quite different antennas. The physical point is how LITTLE directivity changes between the two: lengthening a dipole from infinitesimal to a half wavelength buys only $0.4\\,\\mathrm{dB}$, because both patterns are omnidirectional in azimuth. Real gain comes from arrays and apertures, not from stretching a single element.",
      "vfy": "Short dipole D=1.5 (1.76 dBi); half-wave D=1.64 (2.15 dBi); isotropic D=1 (0 dBi). 10*log10(1.5)=1.7609, 10*log10(1.64)=2.1484."
    },
    {
      "id": "TF-EM-A1-Q11",
      "sub": "magnetostatics",
      "concept": "magnetic-flux-closed-surface",
      "diff": "forge",
      "q": "A magnetic dipole of moment $\\mathbf{m}$ lies entirely inside a closed surface $S$ of arbitrary shape. The total magnetic flux through $S$ is",
      "o": [
        "$\\mu_0|\\mathbf{m}|$",
        "$0$",
        "$\\dfrac{\\mu_0|\\mathbf{m}|}{4\\pi}$",
        "dependent on the shape of $S$"
      ],
      "a": 1,
      "sol": "Gauss's law for magnetism, $\\nabla\\cdot\\mathbf{B}=0$, is one of Maxwell's equations and holds universally. By the divergence theorem the flux through ANY closed surface is therefore exactly zero, whatever the surface encloses and whatever its shape. There is no magnetic analogue of enclosed charge because no magnetic monopole has ever been observed; field lines of $\\mathbf{B}$ form closed loops, so every line entering the surface must leave it. Option A imports the structure of the electric Gauss law by analogy, replacing $q_{\\mathrm{enc}}/\\epsilon_0$ with $\\mu_0m$ - dimensionally plausible and physically wrong. Option D misreads the theorem as depending on geometry when its whole force is that it does not. It is worth being precise about what remains true if monopoles did exist: Gauss's law would acquire a source term, $\\nabla\\cdot\\mathbf{B}=\\mu_0\\rho_m$, and Dirac showed that the mere existence of one monopole anywhere would explain the observed quantisation of electric charge - which is why the search continues despite consistent null results.",
      "vfy": "div B = 0 identically -> closed-surface flux = 0 for any S, any enclosed magnetisation. No monopole term exists in the Standard Model."
    },
    {
      "id": "TF-EM-A1-Q12",
      "sub": "waves-media",
      "concept": "circular-polarization-decomposition",
      "diff": "forge",
      "q": "A linearly polarised plane wave is written as a superposition of left- and right-circularly polarised waves. The correct statement is",
      "o": [
        "It requires unequal amplitudes with zero relative phase",
        "It cannot be decomposed this way; circular states form no basis",
        "It requires equal amplitudes of both handednesses with a fixed relative phase",
        "Only elliptical polarisation admits such a decomposition"
      ],
      "a": 2,
      "sol": "The two circular states $\\hat{e}_{\\pm}=\\dfrac{1}{\\sqrt2}\\left(\\hat{x}\\pm i\\hat{y}\\right)$ form a complete orthonormal basis for transverse polarisation, exactly as $\\hat{x}$ and $\\hat{y}$ do. Adding them with EQUAL amplitude, $\\hat{e}_{+}+\\hat{e}_{-}=\\sqrt2\\,\\hat{x}$, reproduces linear polarisation along $x$; changing their relative phase by $\\delta$ rotates that linear direction through $\\delta/2$, while making the amplitudes UNEQUAL is what produces elliptical polarisation. Option D inverts the logic: ellipticity is the general case and both linear and circular states are limits of it. The equal-amplitude decomposition is not a formal curiosity - it is the working explanation of optical activity and Faraday rotation, in which a medium presents different refractive indices to the two circular components. They accumulate a relative phase as they propagate, and the plane of the recombined linear polarisation rotates by half that phase. The same basis change underlies the photon spin picture, where $\\hat{e}_{\\pm}$ carry $\\pm\\hbar$ of angular momentum along the propagation direction and linear polarisation is an equal mixture of the two.",
      "vfy": "e+ + e- = sqrt(2) xhat (linear); relative phase delta rotates the linear axis by delta/2; unequal amplitudes -> ellipse. Circular basis is complete and orthonormal."
    }
  ]
});
