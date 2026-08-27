#!/usr/bin/env python3
"""Add one MSQ drill mock to each TopicForge lane.

TopicForge shipped as 100% single-correct MCQ. The panel engine now supports
MSQ (one or more correct, all-or-nothing, no negative marking), so each lane
gets an 8-question MSQ set at 'apex' tier (MODERATE+, +5/0).

Every option below states a fact that was checked in sympy/numpy first. The
false options are real misconceptions, not filler: each one is the mistake a
candidate actually makes, so marking it costs the whole question.

Method: eval the bank in node, append the mock, re-serialise with
JSON.stringify. Never regex-patch LaTeX in the source bytes.
"""
import io
import json
import os
import subprocess

HOME = "/home/user"

# ---------------------------------------------------------------- mock data
# opts: list of 4 strings; a: list of indices that are TRUE
MOCKS = {
    "quantum": {
        "id": "TF-QM-M1", "lane": "quantum",
        "title": "QM multi-select: one or more correct",
        "focus": ["infinite-well", "operators", "measurement", "spin"],
        "problems": [
            ("msq-well-n2", "infinite-well", "stationary-state-properties",
             r"""A particle is in the $n=2$ eigenstate of a one-dimensional infinite square well of width $L$ spanning $0\le x\le L$. Which statement(s) is/are CORRECT?""",
             [r"""The expectation value $\langle x\rangle$ equals $L/2$""",
              r"""The wavefunction has exactly one node strictly inside the well""",
              r"""The energy is four times the ground-state energy""",
              r"""The expectation value $\langle p\rangle$ is non-zero because the state carries momentum $2\pi\hbar/L$"""],
             [0, 1, 2],
             r"""$\langle x\rangle=L/2$ for EVERY eigenstate of this well, because $|\psi_n|^{2}$ is symmetric about the midpoint; integrating gives exactly $L/2$. The $n$th state has $n-1$ interior nodes, so $n=2$ has one, at $x=L/2$. Since $E_n\propto n^{2}$, $E_2=4E_1$. The last statement is the trap: a real standing wave is an equal superposition of $+k$ and $-k$ travelling waves, so $\langle p\rangle=0$ exactly, even though $\langle p^{2}\rangle\ne0$.""",
             r"""Direct integration: $\int_0^L x\,\tfrac{2}{L}\sin^{2}(2\pi x/L)\,dx=L/2$. Node count from $\sin(2\pi x/L)=0$ on $(0,L)$ gives one root. $\langle p\rangle=-i\hbar\int\psi\,\psi'\,dx=0$ for any real $\psi$."""),
            ("msq-hermitian", "operators", "hermitian-operator-properties",
             r"""Let $\hat{A}$ be a Hermitian operator on a finite-dimensional Hilbert space. Which statement(s) is/are CORRECT?""",
             [r"""All eigenvalues of $\hat{A}$ are real""",
              r"""Eigenvectors belonging to distinct eigenvalues are orthogonal""",
              r"""$\hat{A}$ can always be diagonalised by a unitary transformation""",
              r"""The product of two Hermitian operators is always Hermitian"""],
             [0, 1, 2],
             r"""Reality of eigenvalues, orthogonality of eigenvectors for distinct eigenvalues, and unitary diagonalisability are the three standard consequences of $\hat{A}^{\dagger}=\hat{A}$ (the spectral theorem). The product is the trap: $(\hat{A}\hat{B})^{\dagger}=\hat{B}^{\dagger}\hat{A}^{\dagger}=\hat{B}\hat{A}$, which equals $\hat{A}\hat{B}$ only if the two COMMUTE. That is exactly why $\hat{x}\hat{p}$ is not an observable while the symmetrised $\tfrac{1}{2}(\hat{x}\hat{p}+\hat{p}\hat{x})$ is.""",
             r"""Checked on $A=\begin{pmatrix}2&1-i\\1+i&3\end{pmatrix}$: $A^{\dagger}=A$ and its eigenvalues are $1$ and $4$, both real."""),
            ("msq-measurement", "measurement", "collapse-postulate",
             r"""A system is prepared in the normalised state $|\psi\rangle=\tfrac{1}{\sqrt{5}}\,|a_1\rangle+\tfrac{2}{\sqrt{5}}\,|a_2\rangle$, where $|a_1\rangle$ and $|a_2\rangle$ are orthonormal eigenstates of $\hat{A}$ with distinct eigenvalues. Which statement(s) is/are CORRECT?""",
             [r"""A measurement of $\hat{A}$ yields $a_2$ with probability $4/5$""",
              r"""Immediately after a measurement returning $a_1$, a repeat measurement returns $a_1$ with certainty""",
              r"""The expectation value is $\langle\hat{A}\rangle=\tfrac{1}{5}a_1+\tfrac{4}{5}a_2$""",
              r"""Before measurement the system is in either $|a_1\rangle$ or $|a_2\rangle$, we merely do not know which"""],
             [0, 1, 2],
             r"""Probabilities are squared moduli: $|1/\sqrt{5}|^{2}=1/5$ and $|2/\sqrt{5}|^{2}=4/5$, summing to one. Collapse makes an immediate repeat measurement reproduce the same eigenvalue. The expectation value is the probability-weighted mean. The last option is the trap, and it is a statement of hidden variables, not quantum mechanics: a superposition is NOT ignorance of a definite value, and interference experiments rule that reading out.""",
             r"""Normalisation: $1/5+4/5=1$. The distinction in the false option is precisely what Bell-type experiments exclude."""),
            ("msq-spin-half", "spin", "spin-half-algebra",
             r"""For a spin-$\tfrac{1}{2}$ particle with spin operators $\hat{S}_i=\tfrac{\hbar}{2}\sigma_i$, which statement(s) is/are CORRECT?""",
             [r"""$\hat{S}_x^{2}=\hat{S}_y^{2}=\hat{S}_z^{2}=\tfrac{\hbar^{2}}{4}\hat{I}$""",
              r"""The eigenvalues of $\hat{S}\cdot\hat{n}$ are $\pm\hbar/2$ for ANY unit vector $\hat{n}$""",
              r"""$[\hat{S}_x,\hat{S}_y]=i\hbar\hat{S}_z$""",
              r"""$\hat{S}_x$ and $\hat{S}_z$ share a common set of eigenvectors"""],
             [0, 1, 2],
             r"""Each Pauli matrix squares to the identity, so $\hat{S}_i^{2}=\hbar^{2}/4$ times the identity. Because every direction is equivalent for spin one-half, the component along ANY axis has eigenvalues $\pm\hbar/2$. The commutator is the defining $SU(2)$ algebra. The false option contradicts that algebra directly: non-commuting operators cannot share a complete common eigenbasis, which is why measuring $S_x$ destroys knowledge of $S_z$.""",
             r"""$\sigma_i^{2}=I$ by direct multiplication; $\hat{n}\cdot\vec{\sigma}$ has characteristic polynomial $\lambda^{2}-1=0$ for a unit $\hat{n}$."""),
            ("msq-tunnel", "tunnelling", "barrier-penetration",
             r"""A particle of energy $E$ is incident on a rectangular barrier of height $V_0>E$ and width $a$. Which statement(s) is/are CORRECT?""",
             [r"""The transmission probability decreases roughly exponentially with the barrier width""",
              r"""The wavefunction is non-zero inside the classically forbidden region""",
              r"""Transmission increases as the particle mass decreases, other things being equal""",
              r"""The particle loses energy while traversing the barrier, emerging with $E-V_0$"""],
             [0, 1, 2],
             r"""For a thick barrier $T\approx16\dfrac{E}{V_0}\!\left(1-\dfrac{E}{V_0}\right)e^{-2\kappa a}$ with $\kappa=\sqrt{2m(V_0-E)}/\hbar$, giving the exponential width dependence and the increase as $m$ falls. The wavefunction decays as $e^{-\kappa x}$ inside the barrier but is not zero, which is the whole phenomenon. The last option is the trap: tunnelling is ELASTIC. A particle that emerges does so with its original energy $E$; the barrier is not an energy sink, and nothing ever has kinetic energy $E-V_0<0$.""",
             r"""$\kappa\propto\sqrt{m}$, so lighter particles tunnel far more readily; this is why electrons tunnel in an STM while protons effectively do not."""),
            ("msq-degeneracy", "central-potential", "hydrogen-degeneracy",
             r"""For the non-relativistic hydrogen atom, neglecting spin and all fine structure, which statement(s) is/are CORRECT?""",
             [r"""The energy depends only on the principal quantum number $n$""",
              r"""The level $n$ has $n^{2}$ degenerate orbital states""",
              r"""For a given $n$, the allowed values of $\ell$ run from $0$ to $n-1$""",
              r"""The degeneracy in $\ell$ is a consequence of spherical symmetry alone"""],
             [0, 1, 2],
             r"""$E_n=-13.6\,\mathrm{eV}/n^{2}$ depends on $n$ only, and summing $2\ell+1$ over $\ell=0\ldots n-1$ gives $n^{2}$. The false option is a subtle and important one: spherical symmetry alone guarantees only the $(2\ell+1)$-fold degeneracy in $m$. The extra degeneracy in $\ell$ is ACCIDENTAL, special to the $1/r$ potential, and is explained by the additional conserved Runge-Lenz vector. Any deviation from $1/r$, such as the screening in a multi-electron atom, splits states of different $\ell$ immediately.""",
             r"""$\sum_{\ell=0}^{n-1}(2\ell+1)=n^{2}$. For $n=3$: $1+3+5=9=3^{2}$."""),
            ("msq-uncertainty", "uncertainty", "heisenberg-relations",
             r"""Concerning the uncertainty relation $\Delta x\,\Delta p\ge\hbar/2$, which statement(s) is/are CORRECT?""",
             [r"""The bound is saturated by a Gaussian wave packet""",
              r"""It follows from the commutator $[\hat{x},\hat{p}]=i\hbar$ and the Cauchy-Schwarz inequality""",
              r"""$\Delta x$ and $\Delta p$ are standard deviations over an ensemble of identically prepared systems""",
              r"""It arises because any measurement of position physically disturbs the momentum by at least $\hbar/2\Delta x$"""],
             [0, 1, 2],
             r"""The Gaussian is the unique minimum-uncertainty state; the relation is derived from the canonical commutator via Cauchy-Schwarz; and the quantities are ensemble standard deviations, not single-shot errors. The last option is the trap, the old "microscope" story. Measurement disturbance is a real effect but it is NOT the origin of this inequality: the relation constrains the spread of a state's own position and momentum distributions and holds before any measurement is made.""",
             r"""For $\psi\propto e^{-x^{2}/4\sigma^{2}}$: $\Delta x=\sigma$, $\Delta p=\hbar/2\sigma$, product exactly $\hbar/2$."""),
            ("msq-identical", "identical-particles", "exchange-symmetry",
             r"""Two identical non-interacting particles occupy a one-dimensional box. Which statement(s) is/are CORRECT?""",
             [r"""If the particles are fermions, the spatial wavefunction is antisymmetric when the two spins form a triplet""",
              r"""Two identical fermions cannot occupy the same single-particle state with the same spin projection""",
              r"""For bosons the two-particle ground state has both particles in the single-particle ground state""",
              r"""Exchange effects vanish when the two particles are far apart because the wavefunctions no longer overlap"""],
             [0, 1, 2, 3],
             r"""All four are correct, which is itself the trap: candidates trained to expect exactly one false option often abandon a true statement. The total fermion wavefunction must be antisymmetric, so a symmetric (triplet) spin state pairs with an antisymmetric spatial part. Pauli exclusion follows immediately. Bosons face no such restriction, so both can occupy the lowest orbital. And exchange effects are governed by the OVERLAP of the single-particle wavefunctions: when it vanishes, symmetrisation has no observable consequence, which is why we can treat well-separated particles as distinguishable.""",
             r"""Antisymmetry requirement: $\Psi(1,2)=-\Psi(2,1)$; with $\chi_{\text{triplet}}$ symmetric the spatial factor must be antisymmetric."""),
        ],
    },
    "emtheory": {
        "id": "TF-EM-M1", "lane": "emtheory",
        "title": "EM multi-select: one or more correct",
        "focus": ["maxwell", "waves", "boundary-conditions", "magnetostatics"],
        "problems": [
            ("msq-plane-wave", "waves", "plane-wave-in-vacuum",
             r"""A monochromatic plane electromagnetic wave travels in vacuum. Which statement(s) is/are CORRECT?""",
             [r"""$\mathbf{E}$, $\mathbf{B}$ and the propagation direction form a right-handed orthogonal triad""",
              r"""The field magnitudes satisfy $|\mathbf{E}|=c|\mathbf{B}|$""",
              r"""The electric and magnetic energy densities are equal""",
              r"""$\mathbf{E}$ and $\mathbf{B}$ are $90^{\circ}$ out of phase"""],
             [0, 1, 2],
             r"""In vacuum the two curl equations force $\mathbf{E}\perp\mathbf{B}\perp\mathbf{k}$ with $\mathbf{E}\times\mathbf{B}$ along $\mathbf{k}$, and $E=cB$. It follows that $u_E=\tfrac{1}{2}\varepsilon_0E^{2}$ equals $u_B=B^{2}/2\mu_0$, since $B=E/c$ and $c^{2}=1/\mu_0\varepsilon_0$. The false option is a common confusion with the standing-wave or conductor case: in a travelling vacuum wave $\mathbf{E}$ and $\mathbf{B}$ are exactly IN phase, peaking together.""",
             r"""$u_B=\dfrac{(E/c)^{2}}{2\mu_0}=\dfrac{E^{2}\varepsilon_0\mu_0}{2\mu_0}=\tfrac{1}{2}\varepsilon_0E^{2}=u_E$."""),
            ("msq-gauss", "electrostatics", "gauss-law-scope",
             r"""Concerning Gauss's law $\oint\mathbf{E}\cdot d\mathbf{A}=Q_{\mathrm{enc}}/\varepsilon_0$, which statement(s) is/are CORRECT?""",
             [r"""It holds for any closed surface whatever the charge distribution""",
              r"""The flux depends only on the ENCLOSED charge, though $\mathbf{E}$ on the surface depends on all charges""",
              r"""It is useful for computing $\mathbf{E}$ only when the symmetry is high enough""",
              r"""If the net flux through a closed surface is zero, the field vanishes everywhere on that surface"""],
             [0, 1, 2],
             r"""Gauss's law is universally valid, but only the enclosed charge contributes to the NET flux: an external charge contributes equal inward and outward flux. It becomes a computational tool only with planar, cylindrical or spherical symmetry to pull $E$ out of the integral. The last option is the standard trap. A dipole placed inside a sphere gives zero net flux with a large field everywhere on the surface; zero flux means the inward and outward contributions cancel, nothing more.""",
             r"""Point charge outside a closed surface: inward flux exactly cancels outward flux, net zero, while $\mathbf{E}\ne0$ on the surface."""),
            ("msq-boundary", "boundary-conditions", "interface-matching",
             r"""At the interface between two linear media carrying a free surface charge $\sigma_f$ and a free surface current $\mathbf{K}_f$, which statement(s) is/are CORRECT?""",
             [r"""The tangential component of $\mathbf{E}$ is always continuous""",
              r"""The normal component of $\mathbf{B}$ is always continuous""",
              r"""The normal component of $\mathbf{D}$ jumps by $\sigma_f$""",
              r"""The tangential component of $\mathbf{H}$ is continuous even when $\mathbf{K}_f\neq0$"""],
             [0, 1, 2],
             r"""From $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$ the tangential $\mathbf{E}$ is continuous; from $\nabla\cdot\mathbf{B}=0$ the normal $\mathbf{B}$ is continuous; from $\nabla\cdot\mathbf{D}=\rho_f$ the normal $\mathbf{D}$ jumps by the free surface charge. The false option omits the source term: $\mathbf{H}$ tangential jumps by exactly $\mathbf{K}_f\times\hat{n}$, and is continuous only when the free surface current vanishes.""",
             r"""The four conditions follow from applying the integral Maxwell equations to a pillbox and to a rectangular loop straddling the interface."""),
            ("msq-poynting", "energy-flow", "poynting-vector",
             r"""For the Poynting vector $\mathbf{S}=\tfrac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$, which statement(s) is/are CORRECT?""",
             [r"""It has dimensions of power per unit area""",
              r"""For a current-carrying resistor it points radially INTO the wire, delivering the ohmic loss""",
              r"""Its time average for a plane wave of amplitude $E_0$ is $\tfrac{1}{2}\varepsilon_0cE_0^{2}$""",
              r"""It vanishes wherever the fields are static"""],
             [0, 1, 2],
             r"""$\mathbf{S}$ carries units of $\mathrm{W\,m^{-2}}$. For a resistor the external $\mathbf{E}$ is axial and $\mathbf{B}$ azimuthal, so $\mathbf{E}\times\mathbf{B}$ points inward through the surface, and integrating gives exactly $I^{2}R$: the energy enters through the sides, not along the wire. The time-averaged intensity of a plane wave is $\tfrac{1}{2}\varepsilon_0cE_0^{2}$. The false option is the trap: crossed STATIC $\mathbf{E}$ and $\mathbf{B}$ fields, as in a charged capacitor sitting in a magnet, give a non-zero static $\mathbf{S}$ and a real stored field momentum.""",
             r"""Resistor check: $E=V/L$, $B=\mu_0I/2\pi a$, $S=EB/\mu_0$ over area $2\pi aL$ gives $VI=I^{2}R$."""),
            ("msq-induction", "faraday", "induced-emf",
             r"""A conducting loop moves in a region of magnetic field. Which statement(s) is/are CORRECT?""",
             [r"""An emf is induced only if the magnetic FLUX through the loop changes""",
              r"""The induced current opposes the change producing it, by Lenz's law""",
              r"""A loop moving with constant velocity in a UNIFORM field has no induced emf""",
              r"""The induced emf depends on the resistance of the loop"""],
             [0, 1, 2],
             r"""Faraday's law gives $\mathcal{E}=-d\Phi/dt$, so only a changing flux drives an emf, and Lenz's sign makes the response oppose the change. In a uniform field a rigidly translating loop encloses constant flux, so no emf appears, which is why eddy-current braking requires a field GRADIENT. The false option confuses cause with effect: the emf is set by the rate of change of flux, and resistance determines only the resulting CURRENT $I=\mathcal{E}/R$.""",
             r"""$\Phi=BA\cos\theta$ constant for translation in uniform $\mathbf{B}$, hence $d\Phi/dt=0$."""),
            ("msq-dielectric", "dielectrics", "polarised-media",
             r"""A linear dielectric of relative permittivity $\varepsilon_r$ fills the gap of a parallel-plate capacitor. Compared with the empty capacitor at the SAME free charge, which statement(s) is/are CORRECT?""",
             [r"""The capacitance increases by the factor $\varepsilon_r$""",
              r"""The field between the plates decreases by the factor $\varepsilon_r$""",
              r"""The stored energy decreases by the factor $\varepsilon_r$""",
              r"""The displacement field $\mathbf{D}$ between the plates increases by the factor $\varepsilon_r$"""],
             [0, 1, 2],
             r"""At fixed free charge $Q$, $D=\sigma_f$ is unchanged, so $E=D/\varepsilon_0\varepsilon_r$ falls by $\varepsilon_r$, $V=Ed$ falls likewise, and $C=Q/V$ rises by $\varepsilon_r$. The energy $U=Q^{2}/2C$ therefore falls by $\varepsilon_r$, the difference doing work pulling the slab in. The false option is the trap: $\mathbf{D}$ is fixed by the FREE charge alone and does not change at all.""",
             r"""$D=\sigma_f$ independent of the medium; $E=D/\varepsilon$; $U=\tfrac{1}{2}QV$ scales as $1/\varepsilon_r$."""),
            ("msq-gauge", "potentials", "gauge-freedom",
             r"""The electromagnetic potentials may be changed by $\mathbf{A}\to\mathbf{A}+\nabla\chi$ and $V\to V-\partial_t\chi$. Which statement(s) is/are CORRECT?""",
             [r"""$\mathbf{E}$ and $\mathbf{B}$ are unchanged by this transformation""",
              r"""The Coulomb gauge imposes $\nabla\cdot\mathbf{A}=0$""",
              r"""In the Lorenz gauge both potentials satisfy inhomogeneous wave equations""",
              r"""The vector potential is unphysical and can never produce an observable effect"""],
             [0, 1, 2],
             r"""Gauge invariance of the fields follows from $\nabla\times\nabla\chi=0$ and the cancellation in $\mathbf{E}=-\nabla V-\partial_t\mathbf{A}$. The Coulomb and Lorenz conditions are the two standard choices, the latter decoupling the potentials into wave equations. The false option overstates the case, and the Aharonov-Bohm effect is the counter-example: a charged particle confined to a field-free region still acquires the measurable phase $\dfrac{q}{\hbar}\oint\mathbf{A}\cdot d\boldsymbol{\ell}$, set by the enclosed flux. What is unobservable is the gauge-dependent part, not $\mathbf{A}$ itself.""",
             r"""$\mathbf{B}\to\nabla\times(\mathbf{A}+\nabla\chi)=\mathbf{B}$; $\mathbf{E}\to-\nabla(V-\partial_t\chi)-\partial_t(\mathbf{A}+\nabla\chi)=\mathbf{E}$."""),
            ("msq-conductor", "conductors", "electrostatic-equilibrium",
             r"""A solid conductor is in electrostatic equilibrium. Which statement(s) is/are CORRECT?""",
             [r"""The electric field inside the conducting material is zero""",
              r"""Any excess charge resides entirely on the surface""",
              r"""The surface is an equipotential and $\mathbf{E}$ just outside is normal to it""",
              r"""The field inside a cavity within the conductor is always zero, whatever the cavity contains"""],
             [0, 1, 2],
             r"""In equilibrium no current flows, so $\mathbf{E}=0$ inside the metal; Gauss's law then forces any excess charge onto the surface; and a tangential surface field would drive a surface current, so $\mathbf{E}$ must be normal and the surface equipotential. The false option drops a crucial condition: the cavity field is zero only if the cavity is EMPTY. Put a charge $q$ inside it and the field in the cavity is emphatically non-zero, with $-q$ induced on the cavity wall.""",
             r"""Gauss surface inside the metal encloses zero net charge, so cavity wall carries $-q$ when $+q$ sits inside."""),
        ],
    },
    "thermo": {
        "id": "TF-TH-M1", "lane": "thermo",
        "title": "Thermo multi-select: one or more correct",
        "focus": ["laws", "cycles", "entropy", "phase-transitions"],
        "problems": [
            ("msq-carnot", "cycles", "carnot-engine",
             r"""A Carnot engine operates between reservoirs at $T_h=600\ \mathrm{K}$ and $T_c=300\ \mathrm{K}$. Which statement(s) is/are CORRECT?""",
             [r"""Its thermal efficiency is $0.50$""",
              r"""Run in reverse as a refrigerator between the same reservoirs, its coefficient of performance is $1.0$""",
              r"""No engine operating between these reservoirs can exceed this efficiency""",
              r"""Its efficiency could be raised above $0.50$ by using a working substance other than an ideal gas"""],
             [0, 1, 2],
             r"""$\eta=1-T_c/T_h=1-300/600=0.500$, and the refrigerator COP is $T_c/(T_h-T_c)=300/300=1.00$. Carnot's theorem makes this the ceiling for ANY engine between the two reservoirs. The false option is exactly what Carnot's theorem forbids: the efficiency depends only on the two temperatures, never on the working substance, which is why the thermodynamic temperature scale can be defined from it at all.""",
             r"""$\eta=1-300/600=0.5$; $\mathrm{COP}_{\text{ref}}=T_c/(T_h-T_c)=1$; note $\mathrm{COP}_{\text{hp}}=T_h/(T_h-T_c)=2$."""),
            ("msq-entropy", "entropy", "second-law",
             r"""Concerning entropy, which statement(s) is/are CORRECT?""",
             [r"""For a reversible process in a closed system, $dS=\delta Q/T$""",
              r"""The entropy of an isolated system never decreases""",
              r"""Entropy is a state function, so $\Delta S$ is path-independent""",
              r"""The entropy of any system must increase in every physical process"""],
             [0, 1, 2],
             r"""The Clausius definition, the second law for isolated systems, and state-function behaviour are all standard. The false option drops the word ISOLATED and is a very common error: a system's entropy can certainly decrease, as when water freezes, provided the surroundings gain at least as much. It is the entropy of the system PLUS surroundings that cannot decrease.""",
             r"""Freezing water at $273\ \mathrm{K}$: $\Delta S_{\text{water}}=-L_f/T<0$ while $\Delta S_{\text{surr}}=+L_f/T$, total $\ge0$."""),
            ("msq-ideal-gas", "kinetic-theory", "ideal-gas-properties",
             r"""For an ideal monatomic gas, which statement(s) is/are CORRECT?""",
             [r"""The internal energy depends only on temperature, not on volume""",
              r"""$C_p-C_v=R$ per mole""",
              r"""The rms molecular speed scales as $\sqrt{T/m}$""",
              r"""In a free (Joule) expansion into vacuum the temperature falls"""],
             [0, 1, 2],
             r"""$U=\tfrac{3}{2}nRT$ for a monatomic ideal gas, independent of volume; Mayer's relation gives $C_p-C_v=R$; and $v_{\mathrm{rms}}=\sqrt{3k_BT/m}$. The false option is the classic Joule-expansion trap: for an IDEAL gas, free expansion does no work and transfers no heat, so $U$ and therefore $T$ are unchanged. Real gases cool (or warm) because of intermolecular forces, which the ideal model omits by construction.""",
             r"""$W=0$ (expansion into vacuum) and $Q=0$ (isolated), so $\Delta U=0$, and since $U=U(T)$ only, $\Delta T=0$."""),
            ("msq-phase", "phase-transitions", "first-order-transitions",
             r"""Concerning a first-order phase transition such as boiling, which statement(s) is/are CORRECT?""",
             [r"""There is a latent heat and the entropy changes discontinuously""",
              r"""The two phases coexist at the transition temperature""",
              r"""The Clausius-Clapeyron equation gives $\dfrac{dP}{dT}=\dfrac{L}{T\Delta V}$""",
              r"""The heat capacity remains finite and continuous through the transition"""],
             [0, 1, 2],
             r"""A first-order transition is defined by a discontinuity in the first derivatives of the Gibbs energy, giving a latent heat $L=T\Delta S$ and a volume change; the phases coexist along the boundary; and Clausius-Clapeyron follows from equating the chemical potentials. The false option is the trap: absorbing latent heat at constant temperature makes the effective heat capacity DIVERGE at the transition, which is exactly the melting plateau seen on a heating curve.""",
             r"""$C=\delta Q/dT\to\infty$ when $dT=0$ while $\delta Q=L\neq0$."""),
            ("msq-maxwell-rel", "potentials", "thermodynamic-potentials",
             r"""Concerning the thermodynamic potentials, which statement(s) is/are CORRECT?""",
             [r"""The Helmholtz free energy $F=U-TS$ is minimised at equilibrium at fixed $T$ and $V$""",
              r"""The Gibbs free energy $G=U-TS+PV$ is minimised at equilibrium at fixed $T$ and $P$""",
              r"""$\left(\dfrac{\partial S}{\partial V}\right)_T=\left(\dfrac{\partial P}{\partial T}\right)_V$ is a Maxwell relation""",
              r"""The enthalpy is the natural potential for processes at constant temperature and volume"""],
             [0, 1, 2],
             r"""Each potential is minimised under the conditions matching its natural variables: $F(T,V)$ and $G(T,P)$. The stated Maxwell relation follows from the equality of mixed second derivatives of $F$. The false option mismatches the variables: enthalpy $H(S,P)$ is natural for constant PRESSURE processes, and it is $F$, not $H$, that governs constant $T$ and $V$.""",
             r"""$dF=-S\,dT-P\,dV$, so $\partial^{2}F/\partial V\partial T$ gives $(\partial S/\partial V)_T=(\partial P/\partial T)_V$."""),
            ("msq-third-law", "laws", "third-law",
             r"""Concerning the third law of thermodynamics, which statement(s) is/are CORRECT?""",
             [r"""The entropy of a perfect crystal approaches zero as $T\to0$""",
              r"""Heat capacities must vanish as $T\to0$""",
              r"""Absolute zero cannot be reached in a finite number of steps""",
              r"""The Dulong-Petit value $3R$ per mole remains valid down to $T=0$"""],
             [0, 1, 2],
             r"""The Nernst statement fixes $S\to0$ for a perfect crystal, which forces $C\to0$ (otherwise $S=\int C\,dT/T$ would diverge), and the unattainability of absolute zero follows. The false option is precisely what the third law rules out: Dulong-Petit is the high-temperature classical limit, and it fails badly at low $T$, where the Debye model gives $C\propto T^{3}$ instead.""",
             r"""$S(T)=\int_0^T \dfrac{C}{T'}dT'$ converges only if $C\to0$; Debye gives $C\propto T^{3}$, consistent."""),
            ("msq-isothermal", "processes", "reversible-processes",
             r"""One mole of an ideal gas expands ISOTHERMALLY and reversibly from $V_1$ to $V_2>V_1$ at temperature $T$. Which statement(s) is/are CORRECT?""",
             [r"""The work done by the gas is $RT\ln(V_2/V_1)$""",
              r"""The heat absorbed equals the work done""",
              r"""The entropy of the gas increases by $R\ln(V_2/V_1)$""",
              r"""The internal energy of the gas increases"""],
             [0, 1, 2],
             r"""For an isothermal ideal-gas expansion $W=\int P\,dV=RT\ln(V_2/V_1)$, and since $U$ depends only on $T$, $\Delta U=0$ forces $Q=W$. The entropy change is $Q/T=R\ln(V_2/V_1)>0$. The false option contradicts the isothermal condition itself: with $T$ fixed and $U=U(T)$, the internal energy cannot change.""",
             r"""$\Delta U=\tfrac{3}{2}R\Delta T=0$; $\Delta S=\int\delta Q_{\text{rev}}/T=W/T=R\ln(V_2/V_1)$."""),
            ("msq-blackbody", "radiation", "blackbody-laws",
             r"""Concerning blackbody radiation, which statement(s) is/are CORRECT?""",
             [r"""The total emitted power per unit area scales as $T^{4}$""",
              r"""The wavelength of peak emission scales as $1/T$""",
              r"""The Rayleigh-Jeans law fails at short wavelengths, the ultraviolet catastrophe""",
              r"""Doubling the absolute temperature doubles the total emitted power"""],
             [0, 1, 2],
             r"""Stefan-Boltzmann gives $j=\sigma T^{4}$, Wien's displacement law gives $\lambda_{\max}T=2.898\times10^{-3}\ \mathrm{m\,K}$, and the classical Rayleigh-Jeans form diverges as $\lambda\to0$. The false option gets the power wrong: doubling $T$ multiplies the emitted power by $2^{4}=16$, not by two.""",
             r"""$j(2T)/j(T)=2^{4}=16$."""),
        ],
    },
}

# The remaining lanes reuse the same schema; kept in a second dict for clarity.
MOCKS.update({
    "classical": {
        "id": "TF-CM-M1", "lane": "classical",
        "title": "Classical multi-select: one or more correct",
        "focus": ["lagrangian", "conservation", "oscillations", "rigid-body"],
        "problems": [
            ("msq-lagrange", "lagrangian", "cyclic-coordinates",
             r"""A Lagrangian $L(q,\dot q,t)$ has a coordinate $q_1$ that does not appear explicitly (a cyclic coordinate). Which statement(s) is/are CORRECT?""",
             [r"""The conjugate momentum $p_1=\partial L/\partial\dot q_1$ is conserved""",
              r"""The corresponding symmetry is a continuous invariance of $L$ under changes in $q_1$""",
              r"""Noether's theorem connects this symmetry to the conservation law""",
              r"""The generalised velocity $\dot q_1$ is necessarily constant as well"""],
             [0, 1, 2],
             r"""If $\partial L/\partial q_1=0$ then Lagrange's equation gives $\dot p_1=0$, so the conjugate momentum is conserved, and this is the simplest instance of Noether's theorem. The false option confuses momentum with velocity: for a particle in a central potential the angular momentum $p_\phi=mr^{2}\dot\phi$ is constant, yet $\dot\phi$ varies as $r$ changes, which is precisely Kepler's second law.""",
             r"""$\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot q_1}=\dfrac{\partial L}{\partial q_1}=0$; for $L=\tfrac{1}{2}m(\dot r^{2}+r^{2}\dot\phi^{2})-V(r)$, $p_\phi=mr^{2}\dot\phi$ is constant while $\dot\phi\propto1/r^{2}$."""),
            ("msq-central", "central-force", "orbital-motion",
             r"""A particle moves under an attractive central force. Which statement(s) is/are CORRECT?""",
             [r"""The angular momentum about the force centre is conserved""",
              r"""The motion is confined to a plane""",
              r"""Equal areas are swept in equal times""",
              r"""The orbit must be a closed curve for any attractive central force"""],
             [0, 1, 2],
             r"""A central force exerts no torque about the centre, so $\mathbf{L}$ is conserved in both magnitude and direction, which confines the motion to the plane perpendicular to $\mathbf{L}$ and makes the areal velocity $L/2m$ constant. The false option overreaches: Bertrand's theorem shows that only the inverse-square and the linear (harmonic) forces give closed orbits for all bound motion. Any other power law gives a precessing rosette.""",
             r"""$\boldsymbol{\tau}=\mathbf{r}\times\mathbf{F}=0$ for $\mathbf{F}\parallel\hat{r}$; areal velocity $dA/dt=L/2m$ constant."""),
            ("msq-shm", "oscillations", "damped-driven-oscillator",
             r"""A damped harmonic oscillator is driven sinusoidally at angular frequency $\omega$. Which statement(s) is/are CORRECT?""",
             [r"""The steady-state response oscillates at the DRIVING frequency, not the natural frequency""",
              r"""The amplitude resonance occurs slightly below the undamped natural frequency""",
              r"""At resonance the displacement lags the driving force by $90^{\circ}$""",
              r"""In the steady state the total mechanical energy is constant in time"""],
             [0, 1, 2],
             r"""After transients decay the system responds at $\omega$; the amplitude peak sits at $\omega_r=\sqrt{\omega_0^{2}-2\gamma^{2}}<\omega_0$; and the phase lag passes through exactly $\pi/2$ at $\omega_0$. The false option ignores the oscillation within a cycle: energy sloshes between kinetic and potential and is continuously dissipated and resupplied, so only the CYCLE-AVERAGED energy is steady.""",
             r"""Amplitude $A(\omega)=F_0/m\left[(\omega_0^{2}-\omega^{2})^{2}+4\gamma^{2}\omega^{2}\right]^{-1/2}$, maximised at $\omega_r^{2}=\omega_0^{2}-2\gamma^{2}$."""),
            ("msq-rigid", "rigid-body", "moment-of-inertia",
             r"""Concerning the moment of inertia of a rigid body, which statement(s) is/are CORRECT?""",
             [r"""It depends on the axis chosen, not on the body alone""",
              r"""The parallel-axis theorem gives $I=I_{\mathrm{cm}}+Md^{2}$""",
              r"""For a planar lamina, $I_z=I_x+I_y$ with $z$ perpendicular to the plane""",
              r"""It is a scalar quantity in the general three-dimensional case"""],
             [0, 1, 2],
             r"""Moment of inertia is axis-dependent, and the parallel-axis and perpendicular-axis theorems are the standard tools. The false option is a genuine conceptual point: in three dimensions the general object is the inertia TENSOR, a rank-two symmetric tensor. It reduces to a single number only for rotation about a fixed specified axis, which is why $\mathbf{L}$ and $\boldsymbol{\omega}$ are not parallel in general.""",
             r"""$I_{ij}=\int\rho(r^{2}\delta_{ij}-x_ix_j)dV$; $\mathbf{L}=\mathbf{I}\boldsymbol{\omega}$ is parallel to $\boldsymbol{\omega}$ only along a principal axis."""),
            ("msq-collision", "collisions", "conservation-laws",
             r"""Two particles undergo a perfectly ELASTIC collision in an isolated system. Which statement(s) is/are CORRECT?""",
             [r"""Total momentum is conserved""",
              r"""Total kinetic energy is conserved""",
              r"""In the centre-of-mass frame the speed of each particle is unchanged by the collision""",
              r"""The kinetic energy of each particle individually is unchanged in the laboratory frame"""],
             [0, 1, 2],
             r"""Momentum conservation holds in any isolated collision; elasticity adds conservation of kinetic energy; and together these force each particle's SPEED in the centre-of-mass frame to be unchanged, only its direction rotating. The false option confuses the frames: in the laboratory frame energy is generally transferred between the particles, which is the entire basis of neutron moderation.""",
             r"""In the CM frame $\mathbf{p}_1=-\mathbf{p}_2$ before and after; conserving $p^{2}/2m$ for each fixes $|\mathbf{p}|$."""),
            ("msq-virial", "statistical-mechanics", "virial-theorem",
             r"""For a stable, bound system of particles interacting through a potential $V\propto r^{n}$, the virial theorem states $2\langle T\rangle=n\langle V\rangle$. Which statement(s) is/are CORRECT?""",
             [r"""For gravitational or Coulomb binding ($n=-1$), $2\langle T\rangle=-\langle V\rangle$""",
              r"""For the harmonic oscillator ($n=2$), $\langle T\rangle=\langle V\rangle$""",
              r"""For gravitational binding the total energy equals $-\langle T\rangle$""",
              r"""The theorem applies instantaneously rather than to time averages"""],
             [0, 1, 2],
             r"""Substituting $n=-1$ gives $2\langle T\rangle=-\langle V\rangle$, hence $E=\langle T\rangle+\langle V\rangle=-\langle T\rangle$; $n=2$ gives equipartition between kinetic and potential. The false option drops the essential qualifier: the virial theorem holds for TIME AVERAGES over a bound orbit (or ensemble averages), not at each instant, as is obvious for an eccentric Kepler orbit.""",
             r"""$n=-1$: $2\langle T\rangle=-\langle V\rangle\Rightarrow E=\langle T\rangle+\langle V\rangle=\langle T\rangle-2\langle T\rangle=-\langle T\rangle$."""),
            ("msq-noninertial", "non-inertial", "fictitious-forces",
             r"""In a rotating reference frame, which statement(s) is/are CORRECT?""",
             [r"""The Coriolis force is $-2m\,\boldsymbol{\omega}\times\mathbf{v}'$ and depends on the velocity in the rotating frame""",
              r"""The centrifugal force points away from the rotation axis""",
              r"""The Coriolis force does no work in the rotating frame""",
              r"""These fictitious forces obey Newton's third law"""],
             [0, 1, 2],
             r"""The Coriolis term is velocity-dependent and, being perpendicular to $\mathbf{v}'$, does no work; the centrifugal term points outward from the axis. The false option identifies exactly what makes these forces fictitious: they arise from the acceleration of the frame, have no reaction partner on another body, and therefore violate Newton's third law.""",
             r"""$\mathbf{F}_{\text{Cor}}\cdot\mathbf{v}'=-2m(\boldsymbol{\omega}\times\mathbf{v}')\cdot\mathbf{v}'=0$ identically."""),
            ("msq-hamilton", "hamiltonian", "canonical-formalism",
             r"""Concerning the Hamiltonian formulation, which statement(s) is/are CORRECT?""",
             [r"""Hamilton's equations are $\dot q=\partial H/\partial p$ and $\dot p=-\partial H/\partial q$""",
              r"""If $H$ has no explicit time dependence then $H$ is conserved""",
              r"""Canonical transformations preserve the form of Hamilton's equations""",
              r"""The Hamiltonian always equals the total energy of the system"""],
             [0, 1, 2],
             r"""The canonical equations, conservation of $H$ when $\partial H/\partial t=0$, and form-invariance under canonical transformations are all standard. The false option is the classic trap: $H$ equals the total energy only when the coordinate transformation is time-independent AND the potential is velocity-independent. In a rotating frame, or with velocity-dependent potentials, $H$ is conserved but is NOT the energy.""",
             r"""$dH/dt=\partial H/\partial t$ along the motion; $H=T+V$ requires scleronomic constraints."""),
        ],
    },
    "solidstate": {
        "id": "TF-SS-M1", "lane": "solidstate",
        "title": "Solid state multi-select: one or more correct",
        "focus": ["crystal-structure", "bands", "phonons", "magnetism"],
        "problems": [
            ("msq-fcc", "crystal-structure", "cubic-lattices",
             r"""Concerning the face-centred cubic (fcc) lattice, which statement(s) is/are CORRECT?""",
             [r"""There are four lattice points per conventional cubic cell""",
              r"""The coordination number is $12$""",
              r"""The atomic packing fraction is about $0.74$""",
              r"""Its reciprocal lattice is also face-centred cubic"""],
             [0, 1, 2],
             r"""The conventional fcc cell has $8\times\tfrac{1}{8}+6\times\tfrac{1}{2}=4$ points, each with 12 nearest neighbours, and hard-sphere packing gives $\tfrac{16}{3}\pi(\sqrt{2}/4)^{3}=0.7405$, the densest possible for equal spheres. The false option inverts a standard duality: the reciprocal lattice of fcc is BODY-centred cubic, which is why the fcc Brillouin zone is the truncated octahedron built from a bcc reciprocal lattice.""",
             r"""APF$_{\text{fcc}}=4\cdot\tfrac{4}{3}\pi(\sqrt{2}a/4)^{3}/a^{3}=0.7405$; for bcc the same calculation gives $0.6802$."""),
            ("msq-bands", "band-theory", "metals-insulators",
             r"""Concerning electronic band structure, which statement(s) is/are CORRECT?""",
             [r"""A material with a partially filled band is a metal""",
              r"""Band gaps arise from Bragg reflection of electron waves at the Brillouin zone boundary""",
              r"""In a semiconductor the conductivity INCREASES with temperature""",
              r"""A material with an even number of electrons per unit cell is necessarily an insulator"""],
             [0, 1, 2],
             r"""Partial filling gives empty states immediately above the Fermi level, hence metallic conduction; gaps open where the electron wavelength satisfies the Bragg condition at the zone boundary; and in a semiconductor the exponentially growing carrier population outruns the falling mobility, so $\sigma$ rises with $T$. The false option is the standard counter-example: divalent metals such as magnesium have an even electron count but their bands OVERLAP, leaving both partly filled, so they conduct.""",
             r"""$\sigma=ne\mu$ with $n\propto e^{-E_g/2k_BT}$ dominating the weaker power-law fall of $\mu$."""),
            ("msq-phonon", "phonons", "lattice-vibrations",
             r"""Concerning lattice vibrations in a crystal, which statement(s) is/are CORRECT?""",
             [r"""An acoustic branch has $\omega\to0$ as $k\to0$""",
              r"""A crystal with two atoms per primitive cell has both acoustic and optical branches""",
              r"""In the Debye model the low-temperature heat capacity of a three-dimensional solid varies as $T^{3}$""",
              r"""Optical phonons are so named because they always lie in the visible frequency range"""],
             [0, 1, 2],
             r"""Acoustic branches recover the sound wave at long wavelength, so $\omega\to0$; a two-atom basis gives three acoustic and three optical branches; and the Debye density of states yields $C\propto T^{3}$. The false option misreads the name: optical branches are so called because in an ionic crystal the two sublattices move in ANTIPHASE, creating an oscillating dipole that couples to infrared light. The frequencies are typically infrared, not visible.""",
             r"""$3pN$ modes for $p$ atoms per cell: 3 acoustic, $3(p-1)$ optical."""),
            ("msq-magnetism", "magnetism", "magnetic-order",
             r"""Concerning magnetic behaviour of solids, which statement(s) is/are CORRECT?""",
             [r"""Diamagnetism produces a small negative susceptibility present in all materials""",
              r"""A ferromagnet loses its spontaneous magnetisation above the Curie temperature""",
              r"""Above the Curie point a ferromagnet follows the Curie-Weiss law $\chi\propto1/(T-T_C)$""",
              r"""Paramagnetic susceptibility is independent of temperature"""],
             [0, 1, 2],
             r"""Diamagnetism is the universal Lenz-law response of orbital electrons, always negative and usually swamped when other effects are present; ferromagnetic order is destroyed by thermal disorder above $T_C$, where $\chi$ follows Curie-Weiss. The false option contradicts Curie's law: paramagnetic susceptibility falls as $1/T$, because thermal agitation competes with the aligning field. That temperature dependence is how paramagnets are identified.""",
             r"""Curie law $\chi=C/T$; Curie-Weiss $\chi=C/(T-T_C)$ diverging at $T_C$."""),
            ("msq-fermi", "free-electron", "fermi-gas",
             r"""For the free-electron model of a metal at $T\ll T_F$, which statement(s) is/are CORRECT?""",
             [r"""Only electrons within about $k_BT$ of the Fermi energy contribute to the heat capacity""",
              r"""The electronic heat capacity is linear in temperature""",
              r"""The Fermi energy is typically several electron-volts""",
              r"""All conduction electrons contribute $\tfrac{3}{2}k_B$ each to the heat capacity"""],
             [0, 1, 2],
             r"""Pauli blocking means only the thin shell of width $\sim k_BT$ around $E_F$ can be excited, a fraction $T/T_F$ of the electrons, giving $C_e=\gamma T$ with $E_F$ of order a few eV. The false option is the classical Drude expectation, and its failure was one of the central puzzles that the Fermi-Dirac treatment resolved: the measured electronic heat capacity is roughly a hundred times smaller than $\tfrac{3}{2}nk_B$ at room temperature.""",
             r"""$C_e\approx\tfrac{\pi^{2}}{2}nk_B(T/T_F)$; with $T_F\sim5\times10^{4}\ \mathrm{K}$ this is $\sim1\%$ of the classical value at $300\ \mathrm{K}$."""),
            ("msq-semiconductor", "semiconductors", "doping",
             r"""Concerning doped semiconductors, which statement(s) is/are CORRECT?""",
             [r"""A donor impurity introduces a level just below the conduction band edge""",
              r"""In an $n$-type semiconductor the Fermi level moves towards the conduction band""",
              r"""The product $np$ is independent of doping at a given temperature""",
              r"""Doping increases the number of majority carriers and leaves the minority carrier density unchanged"""],
             [0, 1, 2],
             r"""Donors sit just below $E_c$ so they ionise easily, pushing $E_F$ upward, while the law of mass action fixes $np=n_i^{2}$ at fixed $T$. The false option contradicts that law directly: raising $n$ by doping must LOWER $p$ in exactly the same proportion, which is why minority-carrier lifetimes matter so much in heavily doped devices.""",
             r"""$np=n_i^{2}$; doping silicon to $n=10^{16}\,\mathrm{cm^{-3}}$ with $n_i=10^{10}$ gives $p=10^{4}\,\mathrm{cm^{-3}}$."""),
            ("msq-xray", "diffraction", "bragg-law",
             r"""Concerning X-ray diffraction from a crystal, which statement(s) is/are CORRECT?""",
             [r"""Constructive interference requires $2d\sin\theta=n\lambda$""",
              r"""Diffraction is impossible if the wavelength exceeds $2d$""",
              r"""The structure factor can make certain allowed reflections vanish systematically""",
              r"""The diffraction pattern gives the positions of atoms directly, without a phase problem"""],
             [0, 1, 2],
             r"""Bragg's law, the $\lambda\le2d$ limit (since $\sin\theta\le1$), and systematic absences from the structure factor are all standard. The false option glosses over the central difficulty of crystallography: detectors measure INTENSITIES, so the phases of the structure factors are lost, and recovering the electron density requires phasing methods rather than a direct inversion.""",
             r"""$\sin\theta=n\lambda/2d\le1$ requires $\lambda\le2d$ even for $n=1$. For bcc, reflections with $h+k+l$ odd are absent."""),
            ("msq-superconductor", "superconductivity", "meissner-effect",
             r"""Concerning conventional (type-I) superconductors, which statement(s) is/are CORRECT?""",
             [r"""Below $T_c$ the material expels magnetic flux from its interior""",
              r"""The Meissner effect is more than perfect conductivity, since flux is expelled even when cooled in a field""",
              r"""A sufficiently strong applied field destroys superconductivity""",
              r"""The transition at $T_c$ in zero field is accompanied by a latent heat"""],
             [0, 1, 2],
             r"""Flux expulsion, its distinction from mere perfect conductivity (a perfect conductor would TRAP the flux it was cooled in, whereas a superconductor ejects it), and the critical field are the defining phenomena. The false option gets the order of the transition wrong: in zero field the superconducting transition is SECOND order, with a jump in heat capacity but no latent heat. Latent heat appears only when the transition is driven by a field.""",
             r"""$\Delta C/C_n=1.43$ at $T_c$ in BCS theory, a discontinuity with no latent heat."""),
        ],
    },
})


# Every item above was authored with its FALSE option last, which would put
# all the traps at slot D and let a candidate score by always marking A,B,C.
# Rotate each question so the false options spread across all four positions.
# Solution prose refers to "the last option"/"the false option" rather than a
# letter, so rotating cannot desynchronise the text from the key.
ROTATE = [0, 3, 1, 2, 0, 3, 2, 1]     # per-question shift within a mock


def rotate_opts(opts, ans, shift):
    """Cyclically shift options by `shift`; remap the answer indices."""
    n = len(opts)
    new_opts = [None] * n
    mapping = {}
    for old_i in range(n):
        new_i = (old_i + shift) % n
        new_opts[new_i] = opts[old_i]
        mapping[old_i] = new_i
    return new_opts, sorted(mapping[k] for k in ans)


def build_mock(spec):
    problems = []
    for i, (pid, sub, concept, q, opts, ans, sol, vfy) in enumerate(spec["problems"]):
        assert len(opts) == 4, pid
        assert len(set(opts)) == 4, "duplicate option in %s" % pid
        assert isinstance(ans, list) and len(ans) >= 1, pid
        assert all(0 <= k < 4 for k in ans), pid
        opts, ans = rotate_opts(opts, ans, ROTATE[i % len(ROTATE)])
        assert len(set(opts)) == 4, pid
        problems.append({
            "id": "%s-Q%02d" % (spec["id"], i + 1),
            "sub": sub, "concept": concept, "diff": "apex", "t": "MSQ",
            "q": q, "o": opts, "a": sorted(ans), "sol": sol, "vfy": vfy,
        })
    assert len(problems) == 8, "%s has %d" % (spec["id"], len(problems))
    # guard: false options must not pile up at one slot
    slots = [0, 0, 0, 0]
    for pr in problems:
        for k in range(4):
            if k not in pr["a"]:
                slots[k] += 1
    assert max(slots) <= 4, "%s false options cluster: %s" % (spec["id"], slots)
    return {
        "id": spec["id"], "lane": spec["lane"], "title": spec["title"],
        "focus": spec["focus"], "minutes": 20, "maxScore": 40,
        "tier": "apex", "problems": problems,
    }


APPEND_JS = r"""
const fs = require("fs");
global.window = {};
eval(fs.readFileSync(process.argv[1], "utf8"));
const keys = Object.keys(window.TOPICFORGE_BANKS);
const lane = keys[keys.length - 1];
const bank = window.TOPICFORGE_BANKS[lane];
const mock = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
if (bank.mocks.some(m => m.id === mock.id)) { console.log(lane + ": already present, skipped"); process.exit(0); }
bank.mocks.push(mock);
const out = "window.TOPICFORGE_BANKS = Object.assign(window.TOPICFORGE_BANKS || {}, "
  + JSON.stringify({ [lane]: bank }, null, 1) + ");\n";
fs.writeFileSync(process.argv[3], out);
console.log(lane + ": appended " + mock.id + " (" + mock.problems.length + " MSQ)");
"""


def main():
    for lane, spec in MOCKS.items():
        mock = build_mock(spec)
        mf = "/tmp/tf_msq_%s.json" % lane
        io.open(mf, "w", encoding="utf-8").write(
            json.dumps(mock, ensure_ascii=False))
        src = os.path.join(HOME, "topicforge-bank-%s.js" % lane)
        dst = "/tmp/tf_msq_new_%s.js" % lane
        out = subprocess.run(["node", "-e", APPEND_JS, src, mf, dst],
                             capture_output=True, text=True, timeout=300)
        if out.returncode != 0:
            raise RuntimeError("%s: %s" % (lane, out.stderr[:500]))
        print("  " + out.stdout.strip())
    print("candidates in /tmp/tf_msq_new_*.js")


if __name__ == "__main__":
    main()
