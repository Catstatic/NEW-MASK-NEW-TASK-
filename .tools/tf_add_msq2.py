#!/usr/bin/env python3
"""Batch 2 of TopicForge MSQ: atomic, electronics, mathphys, nuclear, drills.

Same contract as tf_add_msq.py: 8 MSQ per lane, apex tier (+5/0), all-or-
nothing. Every factual claim below was checked in sympy/numpy first (Lande
g-factors, Larmor frequency, alpha=beta/(beta+1), residues, Q-values,
magic numbers, virial ratios).

False options are real misconceptions, not filler, and the option order is
rotated so the traps do not cluster at one slot.
"""
import io
import json
import os
import re
import subprocess

HOME = "/home/user"

MOCKS = {
    # ------------------------------------------------------------- ATOMIC
    "atomic": {
        "id": "TF-AM-M1", "lane": "atomic",
        "title": "Atomic multi-select: one or more correct",
        "focus": ["term-symbols", "zeeman", "spectra", "resonance"],
        "problems": [
            ("msq-terms", "coupling-terms", "hunds-rules",
             r"""For the ground configuration of neutral carbon, $1s^{2}2s^{2}2p^{2}$, which statement(s) is/are CORRECT?""",
             [r"""The ground term is $^{3}P_{0}$""",
              r"""Hund's first rule selects the largest total spin $S$ compatible with the Pauli principle""",
              r"""Because the $2p$ shell is less than half filled, the lowest level has the SMALLEST $J$""",
              r"""The term $^{1}D_{2}$ is forbidden for this configuration"""],
             [0, 1, 2],
             r"""Two equivalent $p$ electrons give the allowed terms $^{3}P$, $^{1}D$ and $^{1}S$. Hund's rules pick maximum $S$ first, giving $^{3}P$, and for a less-than-half-filled shell the lowest $J$ lies lowest, so the ground level is $^{3}P_{0}$. The false option is the trap: $^{1}D_{2}$ is a perfectly ALLOWED term of $p^{2}$, it simply lies higher in energy. Confusing "not the ground term" with "forbidden by Pauli" is the standard error here.""",
             r"""Pauli-allowed $p^{2}$ terms: $^{1}S_{0}$, $^{3}P_{0,1,2}$, $^{1}D_{2}$, totalling $1+9+5=15=\binom{6}{2}$ microstates, which confirms the term list is complete."""),
            ("msq-lande", "fine-hyperfine", "lande-g-factor",
             r"""Concerning the Lande $g$-factor $g_J$ in the weak-field (anomalous) Zeeman effect, which statement(s) is/are CORRECT?""",
             [r"""For a $^{2}S_{1/2}$ level, $g_J=2$""",
              r"""For a $^{2}P_{1/2}$ level, $g_J=2/3$""",
              r"""A level with $S=0$ has $g_J=1$""",
              r"""$g_J$ is the same for all levels of a given term"""],
             [0, 1, 2],
             r"""Using $g_J=1+\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$: the $^{2}S_{1/2}$ level ($L=0$, $S=J=\tfrac{1}{2}$) gives exactly $2$; $^{2}P_{1/2}$ gives $2/3$; and any singlet ($S=0$, $J=L$) gives $1$, the pure orbital value. The false option ignores the $J$ dependence: within the $^{2}P$ term the $J=1/2$ and $J=3/2$ levels have $g_J=2/3$ and $4/3$ respectively, and that difference is exactly why the anomalous pattern has unequal splittings.""",
             r"""$g(^{2}P_{3/2})=1+\dfrac{\tfrac{15}{4}+\tfrac{3}{4}-2}{2\cdot\tfrac{15}{4}}=\dfrac{4}{3}$; $g(^{2}P_{1/2})=\dfrac{2}{3}$; $g(^{2}S_{1/2})=2$."""),
            ("msq-zeeman-norm", "fine-hyperfine", "normal-vs-anomalous",
             r"""Comparing the normal and the anomalous Zeeman effect, which statement(s) is/are CORRECT?""",
             [r"""The normal effect occurs for transitions between SINGLET levels""",
              r"""The anomalous effect arises because electron spin has $g_s\approx2$ rather than $1$""",
              r"""In the normal effect a line splits into three components""",
              r"""The anomalous effect disappears in a sufficiently strong field, which is the Zeeman limit"""],
             [0, 1, 2],
             r"""With $S=0$ every level has $g_J=1$, so all splittings are equal and the pattern collapses to the classical Lorentz triplet. The anomalous pattern exists precisely because $g_s\approx2$ makes $g_J$ level-dependent. The false option names the wrong limit: at high field the anomalous pattern DOES simplify towards a triplet-like structure, but that is the Paschen-Back regime, where $\mathbf{L}$ and $\mathbf{S}$ decouple. The Zeeman limit is the WEAK-field case.""",
             r"""Weak field: $\mu_BBg_JM_J\ll$ fine-structure splitting. Paschen-Back: the reverse inequality."""),
            ("msq-nmr", "nmr-esr", "magnetic-resonance",
             r"""Concerning nuclear magnetic resonance of protons, which statement(s) is/are CORRECT?""",
             [r"""The resonance condition is $\hbar\omega=g_N\mu_NB$, linear in the applied field""",
              r"""The proton resonance frequency is about $42.6\ \mathrm{MHz}$ per tesla""",
              r"""The chemical shift arises from partial shielding of the nucleus by the surrounding electrons""",
              r"""NMR frequencies are typically higher than ESR frequencies in the same field"""],
             [0, 1, 2],
             r"""The resonance is linear in $B$, the proton gyromagnetic ratio gives $\gamma/2\pi=42.58\ \mathrm{MHz\,T^{-1}}$, and electronic shielding produces the chemical shift that makes NMR chemically informative. The false option inverts the scale: the electron magnetic moment is about 660 times larger than the proton's, so ESR sits in the GHz microwave range while NMR is in the MHz radio range, three orders of magnitude apart.""",
             r"""$\gamma_p=2.675\times10^{8}\ \mathrm{rad\,s^{-1}T^{-1}}\Rightarrow\gamma_p/2\pi=42.58\ \mathrm{MHz\,T^{-1}}$; electron: $28.0\ \mathrm{GHz\,T^{-1}}$."""),
            ("msq-selection", "selection-rules", "electric-dipole-rules",
             r"""For electric-dipole transitions in a one-electron atom, which statement(s) is/are CORRECT?""",
             [r"""$\Delta\ell=\pm1$ is required""",
              r"""$\Delta m_\ell=0,\pm1$ is allowed""",
              r"""The parity of the state must change""",
              r"""$\Delta\ell=0$ transitions are allowed provided $\Delta j=\pm1$"""],
             [0, 1, 2],
             r"""The dipole operator is a rank-one odd-parity tensor, which forces $\Delta\ell=\pm1$, permits $\Delta m_\ell=0,\pm1$, and requires a parity change. The false option contradicts the parity requirement directly: $\Delta\ell=0$ would connect states of the SAME parity, for which the dipole matrix element vanishes identically. Such transitions can proceed only through higher multipoles, and are correspondingly weak.""",
             r"""$\langle f|\hat{\mathbf{r}}|i\rangle$ vanishes unless the integrand is even; $\hat{\mathbf{r}}$ is odd, so $\pi_i\pi_f=-1$."""),
            ("msq-rotational", "mol-spectra", "rigid-rotor-spectrum",
             r"""For the pure rotational spectrum of a rigid diatomic molecule, which statement(s) is/are CORRECT?""",
             [r"""The energy levels are $E_J=BJ(J+1)$""",
              r"""Adjacent spectral lines are equally spaced by $2B$""",
              r"""A homonuclear diatomic such as $\mathrm{N}_2$ shows no pure rotational spectrum""",
              r"""The rotational levels are non-degenerate"""],
             [0, 1, 2],
             r"""The rigid-rotor ladder $E_J=BJ(J+1)$ with $\Delta J=\pm1$ gives transition energies $2B(J+1)$, hence the constant $2B$ spacing that makes microwave spectra so easy to read. A homonuclear molecule has no permanent dipole, so it is microwave-inactive. The false option forgets the $m_J$ degeneracy: each level is $(2J+1)$-fold degenerate, which is exactly what produces the characteristic intensity envelope of a rotational band.""",
             r"""$E_{J+1}-E_J=B[(J+1)(J+2)-J(J+1)]=2B(J+1)$; consecutive differences are constant at $2B$."""),
            ("msq-laser", "laser", "population-inversion",
             r"""Concerning laser operation, which statement(s) is/are CORRECT?""",
             [r"""Sustained laser action requires a population inversion""",
              r"""A strict two-level system cannot achieve inversion by optical pumping alone""",
              r"""A metastable upper level helps because its long lifetime lets population accumulate""",
              r"""Laser light is monochromatic because spontaneous emission is suppressed entirely"""],
             [0, 1, 2],
             r"""Gain requires stimulated emission to outrun absorption, hence inversion. In a two-level system the pump drives both absorption and stimulated emission with equal cross-sections, so the best attainable state is equal populations, never inversion, which is why real lasers use three or four levels. A metastable upper state accumulates population. The false option overstates the mechanism: spontaneous emission always occurs and in fact SEEDS the laser. Monochromaticity comes from the cavity mode structure and gain narrowing, not from abolishing spontaneous emission.""",
             r"""Two-level rate equations: $\dot{N_2}=B\rho(N_1-N_2)-AN_2$, whose steady state satisfies $N_2<N_1$ always."""),
            ("msq-hyperfine", "fine-hyperfine", "energy-scale-hierarchy",
             r"""Concerning the hierarchy of atomic energy scales, which statement(s) is/are CORRECT?""",
             [r"""Fine structure is smaller than the gross structure by a factor of order $\alpha^{2}$""",
              r"""Hyperfine structure is smaller than fine structure by roughly the electron-to-proton mass ratio""",
              r"""The Lamb shift is a quantum-electrodynamic effect not contained in the Dirac equation""",
              r"""Hyperfine splitting arises from the interaction of electron spin with the electron's own orbital motion"""],
             [0, 1, 2],
             r"""Fine structure enters at relative order $\alpha^{2}\approx5.3\times10^{-5}$; hyperfine is suppressed by a further $\sim m_e/m_p\approx5.4\times10^{-4}$ because the nuclear magneton is small; and the Lamb shift, which splits $2s_{1/2}$ from $2p_{1/2}$, requires QED radiative corrections. The false option describes SPIN-ORBIT coupling, which is fine structure. Hyperfine structure is the coupling of the electron to the NUCLEAR magnetic moment, and it is what gives the 21 cm hydrogen line.""",
             r"""$\alpha^{2}=5.325\times10^{-5}$; $m_e/m_p=5.446\times10^{-4}$; 21 cm line = hyperfine splitting of the hydrogen ground state."""),
        ],
    },
    # -------------------------------------------------------- ELECTRONICS
    "electronics": {
        "id": "TF-EL-M1", "lane": "electronics",
        "title": "Electronics multi-select: one or more correct",
        "focus": ["opamp", "bjt", "feedback", "digital"],
        "problems": [
            ("msq-idealop", "opamp", "ideal-opamp-model",
             r"""For an ideal operational amplifier in a NEGATIVE-feedback configuration, which statement(s) is/are CORRECT?""",
             [r"""The differential input voltage is driven to zero, the virtual short""",
              r"""No current flows into either input terminal""",
              r"""The open-loop gain is taken to be infinite""",
              r"""The virtual-short rule applies equally well under positive feedback"""],
             [0, 1, 2],
             r"""Infinite open-loop gain plus negative feedback forces $V_+\approx V_-$, and infinite input impedance means no input current: the two golden rules. The false option is an important restriction that candidates routinely ignore: with POSITIVE feedback the amplifier saturates rather than balancing, so the virtual short fails completely. That is precisely why a Schmitt trigger has hysteresis instead of a virtual ground.""",
             r"""$V_{\text{out}}=A(V_+-V_-)$ finite with $A\to\infty$ requires $V_+-V_-\to0$, valid only if feedback restores balance."""),
            ("msq-feedback", "opamp", "negative-feedback-effects",
             r"""Applying negative feedback to an amplifier of open-loop gain $A$ with feedback fraction $\beta$ has which effect(s)?""",
             [r"""The closed-loop gain becomes $A/(1+A\beta)$""",
              r"""The bandwidth is increased by the factor $(1+A\beta)$""",
              r"""Distortion and gain sensitivity are both reduced by $(1+A\beta)$""",
              r"""The gain-bandwidth product is increased"""],
             [0, 1, 2],
             r"""Negative feedback divides the gain by the desensitivity factor $(1+A\beta)$ and multiplies the bandwidth by the same factor, while suppressing distortion and parameter sensitivity in the same proportion. The false option is the classic misreading: since gain falls and bandwidth rises by the SAME factor, their product is unchanged. Feedback trades gain for bandwidth, it does not create gain-bandwidth.""",
             r"""$A_f\cdot f_f=\dfrac{A}{1+A\beta}\cdot f_0(1+A\beta)=Af_0$, invariant."""),
            ("msq-bjt", "bjt-fet-amplifiers", "transistor-parameters",
             r"""For a bipolar junction transistor in the active region, which statement(s) is/are CORRECT?""",
             [r"""The emitter-base junction is forward biased and the collector-base junction is reverse biased""",
              r"""$\alpha=\beta/(\beta+1)$, so $\alpha$ is slightly less than unity""",
              r"""$I_E=I_B+I_C$""",
              r"""A common-collector stage provides high voltage gain"""],
             [0, 1, 2],
             r"""The active region is defined by that bias pair; current conservation gives $I_E=I_B+I_C$; and with $\beta=100$, $\alpha=100/101=0.990$. The false option misstates the emitter follower: the common-collector stage has voltage gain slightly LESS than one. Its value lies in current gain and impedance buffering, which is why it is used as an output stage rather than a voltage amplifier.""",
             r"""$\alpha=\beta/(\beta+1)=0.99010$ for $\beta=100$; emitter-follower gain $=\dfrac{g_mR_E}{1+g_mR_E}<1$."""),
            ("msq-diode", "diode-circuits", "rectifier-behaviour",
             r"""Concerning a full-wave bridge rectifier driven from a $50\ \mathrm{Hz}$ mains supply, which statement(s) is/are CORRECT?""",
             [r"""The ripple frequency at the output is $100\ \mathrm{Hz}$""",
              r"""Four diodes are required, two conducting on each half cycle""",
              r"""Adding a larger reservoir capacitor reduces the ripple voltage""",
              r"""The peak inverse voltage across each diode is twice the peak input voltage"""],
             [0, 1, 2],
             r"""Both half cycles are used, doubling the ripple frequency to $100\ \mathrm{Hz}$; the bridge needs four diodes conducting in diagonal pairs; and ripple $\approx I/(fC)$ falls as $C$ rises. The false option confuses the bridge with the CENTRE-TAPPED rectifier: in the bridge each diode sees a PIV of only $V_p$ (one diode drop), whereas the centre-tapped design is the one that requires $2V_p$.""",
             r"""$f_{\text{ripple}}=2\times50=100\ \mathrm{Hz}$; $V_{\text{ripple}}\approx I_{\text{load}}/(f_rC)$."""),
            ("msq-logic", "digital-logic", "universal-gates",
             r"""Concerning digital logic gates, which statement(s) is/are CORRECT?""",
             [r"""NAND is a universal gate: any Boolean function can be built from NAND alone""",
              r"""NOR is also universal""",
              r"""De Morgan's theorem gives $\overline{A\cdot B}=\bar{A}+\bar{B}$""",
              r"""The XOR gate is universal as well"""],
             [0, 1, 2],
             r"""NAND and NOR are each functionally complete because either can synthesise NOT, AND and OR, and De Morgan's identity is stated correctly. The false option fails a simple test: XOR cannot produce a constant or an inversion-free AND, and being linear over GF(2) it can only generate parity-type functions. XOR plus AND would be complete, but XOR alone is not.""",
             r"""NOT from NAND: tie the inputs together. XOR is linear over GF(2), and linear functions are closed under composition, so AND is unreachable."""),
            ("msq-counter", "flipflop-counters", "sequential-logic",
             r"""Concerning a ripple counter built from $n$ edge-triggered flip-flops, which statement(s) is/are CORRECT?""",
             [r"""It counts through $2^{n}$ distinct states before repeating""",
              r"""Each stage divides the frequency of the preceding stage by two""",
              r"""Propagation delays accumulate down the chain, which limits the maximum clock rate""",
              r"""All flip-flops change state simultaneously on the clock edge"""],
             [0, 1, 2],
             r"""An $n$-stage binary counter has $2^{n}$ states, each stage halves the frequency, and the delays add stage by stage. The false option describes a SYNCHRONOUS counter, not a ripple counter. In a ripple counter each flip-flop is clocked by the previous stage's output, so transitions propagate sequentially, producing the transient decoding glitches that motivate synchronous designs.""",
             r"""$n=4\Rightarrow16$ states; worst-case settling $=n\times t_{pd}$."""),
            ("msq-oscillator", "oscillators", "barkhausen-criterion",
             r"""For a sinusoidal oscillator, the Barkhausen criterion requires which of the following?""",
             [r"""The loop gain magnitude must equal unity in steady state""",
              r"""The total phase shift around the loop must be $0$ or a multiple of $2\pi$""",
              r"""At start-up the loop gain must exceed unity""",
              r"""An external sinusoidal input is required to initiate oscillation"""],
             [0, 1, 2],
             r"""Steady oscillation needs unit loop gain with in-phase feedback, and start-up needs a loop gain above one so that noise grows, with amplitude then limited by a nonlinearity. The false option misses the point of an oscillator: it is started by circuit NOISE or the power-on transient, and requires no external drive at all. A circuit that needs an input is an amplifier or filter.""",
             r"""$A\beta=1\angle0^{\circ}$ in steady state; $|A\beta|>1$ transiently for growth from noise."""),
            ("msq-fet", "bjt-fet-amplifiers", "fet-vs-bjt",
             r"""Comparing a field-effect transistor with a bipolar junction transistor, which statement(s) is/are CORRECT?""",
             [r"""The FET is a voltage-controlled device whereas the BJT is essentially current-controlled""",
              r"""The FET has a much higher input impedance""",
              r"""The FET is a unipolar device, conduction involving only majority carriers""",
              r"""The FET generally offers higher transconductance at the same operating current"""],
             [0, 1, 2],
             r"""Gate voltage controls FET drain current with negligible gate current, giving very high input impedance, and conduction involves one carrier type only, hence "unipolar". The false option reverses a well-known comparison: at equal bias current the BJT has substantially HIGHER transconductance, since $g_m=I_C/V_T$ for the BJT versus the weaker square-law dependence of the FET. That is why BJTs remain preferred where gain per unit current matters.""",
             r"""BJT: $g_m=I_C/V_T\approx I_C/25\ \mathrm{mV}$. JFET: $g_m=2\sqrt{I_{DSS}I_D}/|V_P|$, typically far smaller at the same $I_D$."""),
        ],
    },
    # ----------------------------------------------------------- MATHPHYS
    "mathphys": {
        "id": "TF-MP-M1", "lane": "mathphys",
        "title": "Math methods multi-select: one or more correct",
        "focus": ["linear-algebra", "complex-analysis", "probability", "vector-calculus"],
        "problems": [
            ("msq-unitary", "linear-algebra", "unitary-matrices",
             r"""Let $U$ be a unitary matrix, $U^{\dagger}U=I$. Which statement(s) is/are CORRECT?""",
             [r"""Every eigenvalue of $U$ has unit modulus""",
              r"""$U$ preserves the inner product, $\langle Ux,Uy\rangle=\langle x,y\rangle$""",
              r"""$|\det U|=1$""",
              r"""All eigenvalues of $U$ are real"""],
             [0, 1, 2],
             r"""Unitarity forces $|\lambda|=1$ for every eigenvalue, preserves inner products (hence norms), and gives $|\det U|=1$. The false option confuses unitary with Hermitian: unitary eigenvalues lie ON the unit circle, so they are generally complex phases $e^{i\theta}$. They are real only in the special case $\pm1$, which is why time evolution $e^{-iHt/\hbar}$ produces phases rather than real scale factors.""",
             r"""$U=\begin{pmatrix}0&i\\i&0\end{pmatrix}$ is unitary with eigenvalues $\pm i$: unit modulus, not real."""),
            ("msq-residue", "complex-analysis", "residue-theorem",
             r"""Concerning contour integration in the complex plane, which statement(s) is/are CORRECT?""",
             [r"""$\oint_C f(z)\,dz=2\pi i\sum\mathrm{Res}$ over poles enclosed by $C$, traversed anticlockwise""",
              r"""If $f$ is analytic everywhere inside and on $C$, the integral vanishes""",
              r"""The residue of $\dfrac{1}{z^{2}+1}$ at $z=i$ is $-\dfrac{i}{2}$""",
              r"""A function with an essential singularity inside $C$ has no residue there"""],
             [0, 1, 2],
             r"""The residue theorem and Cauchy's theorem are stated correctly, and $\mathrm{Res}_{z=i}\dfrac{1}{z^{2}+1}=\dfrac{1}{2i}=-\dfrac{i}{2}$. The false option confuses "no finite Laurent tail" with "no residue": an essential singularity has an infinite principal part, but the residue is simply the $a_{-1}$ coefficient, which is generally non-zero. For $e^{1/z}$ it equals exactly $1$.""",
             r"""$\mathrm{Res}_{z=i}=\lim_{z\to i}\dfrac{z-i}{(z-i)(z+i)}=\dfrac{1}{2i}=-\dfrac{i}{2}$; for $e^{1/z}=\sum z^{-n}/n!$ the $1/z$ coefficient is $1$."""),
            ("msq-vectorid", "vector-calculus", "differential-identities",
             r"""Which of the following vector identities is/are valid for smooth fields?""",
             [r"""$\nabla\times(\nabla f)=\mathbf{0}$""",
              r"""$\nabla\cdot(\nabla\times\mathbf{A})=0$""",
              r"""$\nabla\times(\nabla\times\mathbf{A})=\nabla(\nabla\cdot\mathbf{A})-\nabla^{2}\mathbf{A}$""",
              r"""$\nabla\cdot(\nabla f)=0$ for every scalar field $f$"""],
             [0, 1, 2],
             r"""The first two are the standard "curl of grad" and "div of curl" identities, both vanishing because mixed partial derivatives commute, and the third is the curl-of-curl expansion used to derive the wave equation. The false option confuses the Laplacian with zero: $\nabla\cdot(\nabla f)=\nabla^{2}f$, which vanishes only for HARMONIC $f$. For $f=x^{2}$ it equals $2$.""",
             r"""$f=x^{2}$: $\nabla^{2}f=2\neq0$, so the identity fails in general."""),
            ("msq-probdist", "probability", "distributions",
             r"""Concerning standard probability distributions, which statement(s) is/are CORRECT?""",
             [r"""For a Poisson distribution the mean and the variance are equal""",
              r"""A binomial distribution with $n=10$, $p=0.5$ has variance $2.5$""",
              r"""The Poisson distribution is the $n\to\infty$, $p\to0$ limit of the binomial with $np$ fixed""",
              r"""The sum of two independent Gaussian variables is generally non-Gaussian"""],
             [0, 1, 2],
             r"""Poisson has $\mu=\sigma^{2}=\lambda$; the binomial variance is $np(1-p)=10(0.5)(0.5)=2.5$; and the Poisson limit of the binomial is standard, which is why counting statistics are Poissonian. The false option contradicts the stability of the Gaussian family: a sum of independent Gaussians is exactly Gaussian, with variances adding. That closure property underlies the central limit theorem and all error propagation.""",
             r"""$\mathrm{Var}=np(1-p)=2.5$; convolution of two Gaussians of variance $\sigma_1^{2},\sigma_2^{2}$ is Gaussian of variance $\sigma_1^{2}+\sigma_2^{2}$."""),
            ("msq-fourier", "fourier-laplace", "transform-properties",
             r"""Concerning the Fourier transform, which statement(s) is/are CORRECT?""",
             [r"""The transform of a Gaussian is again a Gaussian""",
              r"""Convolution in the time domain corresponds to multiplication in the frequency domain""",
              r"""Parseval's theorem equates the total energy computed in either domain""",
              r"""A narrower pulse in time has a narrower spectrum in frequency"""],
             [0, 1, 2],
             r"""Gaussian self-similarity, the convolution theorem and Parseval's theorem are the three workhorse properties. The false option inverts the reciprocity that governs all of Fourier analysis: narrowing a pulse in time BROADENS its spectrum, since $\Delta t\,\Delta\omega\gtrsim1$. That is the classical root of the uncertainty principle and the reason short laser pulses need wide gain bandwidth.""",
             r"""$e^{-at^{2}}\leftrightarrow\sqrt{\pi/a}\,e^{-\omega^{2}/4a}$: increasing $a$ narrows in $t$ and widens in $\omega$."""),
            ("msq-eigen", "linear-algebra", "eigenvalue-structure",
             r"""For an $n\times n$ matrix $M$ over the complex numbers, which statement(s) is/are CORRECT?""",
             [r"""The trace equals the sum of the eigenvalues, counted with algebraic multiplicity""",
              r"""The determinant equals the product of the eigenvalues""",
              r"""Similar matrices have identical characteristic polynomials""",
              r"""Every such matrix is diagonalisable"""],
             [0, 1, 2],
             r"""Trace and determinant are the elementary symmetric functions of the spectrum, and similarity preserves the characteristic polynomial since $\det(P^{-1}MP-\lambda I)=\det(M-\lambda I)$. The false option is the standard trap: defective matrices exist. $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has the single eigenvalue $1$ with algebraic multiplicity two but only ONE independent eigenvector, so it admits only a Jordan form.""",
             r"""The stated $2\times2$ matrix has $(M-I)v=0$ solved only by $v\propto(1,0)^{T}$, a one-dimensional eigenspace."""),
            ("msq-group", "group-theory", "finite-groups",
             r"""Concerning finite groups, which statement(s) is/are CORRECT?""",
             [r"""By Lagrange's theorem the order of a subgroup divides the order of the group""",
              r"""Every group of prime order is cyclic""",
              r"""Every cyclic group is abelian""",
              r"""Every abelian group is cyclic"""],
             [0, 1, 2],
             r"""Lagrange's theorem is standard; a group of prime order $p$ has no proper non-trivial subgroups, so any non-identity element generates the whole group, making it cyclic; and cyclic groups are abelian since powers of a single generator commute. The false option reverses the last implication: the Klein four-group $\mathbb{Z}_2\times\mathbb{Z}_2$ is abelian but has no element of order four, so it is not cyclic.""",
             r"""Klein four-group: every non-identity element has order $2$, so no generator of order $4$ exists."""),
            ("msq-sturm", "ode-pde", "special-function-orthogonality",
             r"""Concerning Legendre polynomials $P_n(x)$ on $[-1,1]$, which statement(s) is/are CORRECT?""",
             [r"""They satisfy $\displaystyle\int_{-1}^{1}P_m(x)P_n(x)\,dx=\frac{2}{2n+1}\delta_{mn}$""",
              r"""$P_n(x)$ has exactly $n$ real zeros in the open interval $(-1,1)$""",
              r"""They arise as solutions of a Sturm-Liouville problem, which guarantees the orthogonality""",
              r"""They are orthonormal as they stand, requiring no normalisation factor"""],
             [0, 1, 2],
             r"""The orthogonality relation, the zero count and the Sturm-Liouville origin are all standard. The false option misreads that very relation: the norm is $\sqrt{2/(2n+1)}$, not one, so the set is orthogonal but NOT orthonormal. Expansion coefficients therefore carry the factor $(2n+1)/2$, a routine source of dropped constants.""",
             r"""$\int_{-1}^{1}P_2^{2}\,dx=2/5\neq1$, confirming orthogonal but unnormalised."""),
        ],
    },
    # ------------------------------------------------------------ NUCLEAR
    "nuclear": {
        "id": "TF-NU-M1", "lane": "nuclear",
        "title": "Nuclear multi-select: one or more correct",
        "focus": ["shell-model", "decay", "binding", "particles"],
        "problems": [
            ("msq-magic", "shell-model", "magic-numbers",
             r"""Concerning the nuclear shell model, which statement(s) is/are CORRECT?""",
             [r"""The magic numbers are $2,8,20,28,50,82,126$""",
              r"""Reproducing $28$ and above requires a strong spin-orbit coupling term""",
              r"""Doubly magic nuclei are unusually tightly bound and spherical""",
              r"""The spin-orbit term places the $j=\ell-\tfrac{1}{2}$ level BELOW the $j=\ell+\tfrac{1}{2}$ level"""],
             [0, 1, 2],
             r"""The magic numbers, the necessity of the Mayer-Jensen spin-orbit term beyond $20$, and the exceptional stability of doubly magic nuclei such as $^{208}\mathrm{Pb}$ are all standard. The false option inverts the sign: in NUCLEI the spin-orbit interaction pushes the higher-$j$ member $j=\ell+\tfrac{1}{2}$ DOWN in energy, opposite to the atomic case. That inversion is exactly what drives $1f_{7/2}$ below the rest of the shell and creates the gap at $28$.""",
             r"""$^{17}\mathrm{O}$ ($N=9$): the odd neutron occupies $1d_{5/2}$, predicting $J^{\pi}=5/2^{+}$, which is observed."""),
            ("msq-semf", "semf-binding", "liquid-drop-terms",
             r"""In the semi-empirical mass formula, which statement(s) is/are CORRECT?""",
             [r"""The volume term is proportional to $A$, reflecting the saturation of the nuclear force""",
              r"""The surface term reduces the binding and scales as $A^{2/3}$""",
              r"""The Coulomb term scales as $Z(Z-1)/A^{1/3}$""",
              r"""The asymmetry term favours nuclei with a large neutron excess"""],
             [0, 1, 2],
             r"""Saturation makes the binding energy roughly proportional to the nucleon number; surface nucleons are under-bound, giving the $A^{2/3}$ correction; and the Coulomb repulsion of $Z$ protons in a radius $R\propto A^{1/3}$ gives the stated form. The false option reverses the asymmetry term: it PENALISES any departure from $N=Z$, scaling as $(N-Z)^{2}/A$. Heavy nuclei tolerate a neutron excess only because the Coulomb term is even more costly, not because asymmetry is favoured.""",
             r"""$B=a_VA-a_SA^{2/3}-a_C\dfrac{Z(Z-1)}{A^{1/3}}-a_A\dfrac{(N-Z)^{2}}{A}\pm\delta$."""),
            ("msq-betadecay", "decay-kinematics", "beta-decay-conservation",
             r"""Concerning nuclear beta-minus decay, which statement(s) is/are CORRECT?""",
             [r"""The emitted electron has a continuous energy spectrum""",
              r"""An antineutrino is emitted, conserving lepton number""",
              r"""The mass number $A$ is unchanged while $Z$ increases by one""",
              r"""The process is mediated by the strong interaction"""],
             [0, 1, 2],
             r"""Three-body kinematics gives the continuous spectrum whose existence forced Pauli to postulate the neutrino; lepton number requires $\bar{\nu}_e$ alongside the $e^{-}$; and $n\to p$ raises $Z$ at fixed $A$. The false option names the wrong force: beta decay is the archetypal WEAK process, mediated by the $W$ boson, which is why its lifetimes are so long compared with strong or electromagnetic decays.""",
             r"""$n\to p+e^{-}+\bar{\nu}_e$: charge $0\to+1-1+0$; lepton number $0\to0+1-1$; baryon number $1\to1$."""),
            ("msq-qvalue", "reactions-qvalue", "alpha-decay-energetics",
             r"""For the decay $^{238}\mathrm{U}\to{}^{234}\mathrm{Th}+\alpha$, which statement(s) is/are CORRECT?""",
             [r"""The $Q$ value is positive, at about $4.27\ \mathrm{MeV}$""",
              r"""The alpha particle carries away most, but not all, of the released energy""",
              r"""Tunnelling through the Coulomb barrier explains the enormous range of alpha half-lives""",
              r"""The alpha particle carries the full $Q$ value as kinetic energy"""],
             [0, 1, 2],
             r"""Mass differences give $Q=4.27\ \mathrm{MeV}$, and Gamow's tunnelling picture explains how a small change in $Q$ produces a colossal change in half-life. Momentum conservation splits the energy in inverse proportion to the masses, so the alpha takes $A_{\text{daughter}}/A_{\text{parent}}\approx98\%$. The false option ignores the recoil: the daughter necessarily carries about $2\%$ of the energy, so the statement that the alpha takes the FULL $Q$ value directly contradicts the correct statement that it takes most but not all.""",
             r"""$Q=(238.0507882-234.0436014-4.002603254)\times931.494=4.2695\ \mathrm{MeV}$; $T_\alpha=Q\cdot\dfrac{234}{238}=4.198\ \mathrm{MeV}$."""),
            ("msq-fission", "fission-fusion", "binding-curve",
             r"""Concerning the binding energy per nucleon curve, which statement(s) is/are CORRECT?""",
             [r"""It peaks near $A\approx56$ at about $8.8\ \mathrm{MeV}$ per nucleon""",
              r"""Fusion of light nuclei releases energy because it moves them towards the peak""",
              r"""Fission of heavy nuclei releases energy for the same reason""",
              r"""Energy could be released by fusing two iron nuclei"""],
             [0, 1, 2],
             r"""The curve peaks at the iron-nickel region, and both fusion below the peak and fission above it move the system towards more tightly bound configurations, releasing the difference. The false option sits on the wrong side of the maximum: fusing iron moves AWAY from the peak and therefore costs energy. This is precisely why stellar nucleosynthesis by fusion halts at iron and the core collapses.""",
             r"""$\mathrm{BE}/A$: $^{56}\mathrm{Fe}$ $8.79\ \mathrm{MeV}$, $^{235}\mathrm{U}$ $7.59\ \mathrm{MeV}$, $^{4}\mathrm{He}$ $7.07\ \mathrm{MeV}$."""),
            ("msq-secular", "decay-activity", "radioactive-equilibrium",
             r"""A parent nuclide decays to a radioactive daughter. Which statement(s) is/are CORRECT?""",
             [r"""Secular equilibrium requires the parent half-life to greatly exceed the daughter's""",
              r"""In secular equilibrium the daughter activity approaches the parent activity""",
              r"""Activity is $\lambda N$, so equal activities do NOT imply equal numbers of atoms""",
              r"""In secular equilibrium the numbers of parent and daughter atoms become equal"""],
             [0, 1, 2],
             r"""Secular equilibrium needs $T_{1/2}^{\text{parent}}\gg T_{1/2}^{\text{daughter}}$, after which the activities equalise, $\lambda_PN_P=\lambda_DN_D$. The false option confuses activity with population: since the decay constants differ by orders of magnitude, so must the atom numbers. Radium in equilibrium with radon has vastly more radium atoms despite the equal activities.""",
             r"""$\lambda_PN_P=\lambda_DN_D\Rightarrow N_D/N_P=\lambda_P/\lambda_D=T_D/T_P\ll1$."""),
            ("msq-quark", "conservation-quark", "quark-content",
             r"""Concerning quark structure and conservation laws, which statement(s) is/are CORRECT?""",
             [r"""The proton is $uud$ and the neutron $udd$""",
              r"""Baryon number is conserved in strong, electromagnetic and weak interactions alike""",
              r"""Strangeness is conserved by the strong interaction but may change in weak decays""",
              r"""Free quarks are routinely observed in high-energy collisions"""],
             [0, 1, 2],
             r"""The quark assignments give charges $+1$ and $0$ correctly; baryon number is conserved by all three interactions; and strangeness-changing transitions are the signature of the weak force, which is why strange particles are produced quickly and decay slowly. The false option contradicts confinement: quarks are never seen free. Attempting to separate them creates new quark-antiquark pairs, so what emerges are hadronic JETS.""",
             r"""$q(uud)=\tfrac{2}{3}+\tfrac{2}{3}-\tfrac{1}{3}=+1$; $q(udd)=\tfrac{2}{3}-\tfrac{1}{3}-\tfrac{1}{3}=0$."""),
            ("msq-detector", "detectors-accelerators", "radiation-detection",
             r"""Concerning radiation detectors, which statement(s) is/are CORRECT?""",
             [r"""A Geiger-Muller tube gives a pulse whose size is independent of the deposited energy""",
              r"""A scintillator coupled to a photomultiplier can provide energy information""",
              r"""A semiconductor detector offers better energy resolution than a scintillator""",
              r"""A Geiger-Muller counter is well suited to gamma-ray spectroscopy"""],
             [0, 1, 2],
             r"""In the Geiger region the avalanche saturates, so every event gives the same pulse height: the tube counts but cannot measure energy. Scintillators do give proportional light output, and semiconductor detectors do better still because the small $\sim3\ \mathrm{eV}$ pair-creation energy yields far more charge carriers and hence lower statistical spread. The false option follows directly from the first: lacking energy information, a GM tube cannot do spectroscopy.""",
             r"""Resolution scales as $1/\sqrt{N}$; Ge needs $\sim3\ \mathrm{eV}$ per pair versus $\sim100\ \mathrm{eV}$ per photoelectron in NaI, giving roughly an order of magnitude better resolution."""),
        ],
    },
    # ------------------------------------------------------------- DRILLS
    "drills": {
        "id": "TF-CAP-M1", "lane": "drills",
        "title": "Mixed capstone multi-select: one or more correct",
        "focus": ["oscillator", "statistical", "probability", "scattering"],
        "problems": [
            ("msq-sho", "harmonic-oscillator", "quantum-oscillator",
             r"""For the one-dimensional quantum harmonic oscillator, which statement(s) is/are CORRECT?""",
             [r"""The energy levels $E_n=\left(n+\tfrac{1}{2}\right)\hbar\omega$ are equally spaced""",
              r"""The ground state has non-zero energy $\tfrac{1}{2}\hbar\omega$""",
              r"""In any eigenstate the average kinetic and potential energies are equal""",
              r"""The ground-state wavefunction has one node"""],
             [0, 1, 2],
             r"""Equal spacing, the zero-point energy demanded by the uncertainty principle, and the virial result $\langle T\rangle=\langle V\rangle=E_n/2$ for a quadratic potential are all standard. The false option miscounts: the $n$th state has $n$ nodes, so the GROUND state has none. Its Gaussian form is nodeless and strictly positive, as any ground state must be.""",
             r"""Virial theorem with $V\propto x^{2}$ ($n=2$) gives $2\langle T\rangle=2\langle V\rangle$; $\psi_0\propto e^{-m\omega x^{2}/2\hbar}>0$ everywhere."""),
            ("msq-twolevel", "partition-function-two-level", "schottky-anomaly",
             r"""A two-level system has states separated by energy $\varepsilon$. Which statement(s) is/are CORRECT?""",
             [r"""The partition function is $Z=1+e^{-\varepsilon/k_BT}$""",
              r"""As $T\to\infty$ the two levels become equally populated""",
              r"""The heat capacity shows a broad maximum near $k_BT\sim\varepsilon$, the Schottky anomaly""",
              r"""The heat capacity increases monotonically with temperature"""],
             [0, 1, 2],
             r"""With energies $0$ and $\varepsilon$ the partition function is as stated; at high temperature the Boltzmann factor tends to one, equalising the populations; and the heat capacity peaks where $k_BT$ matches the level spacing. The false option contradicts the finite level structure: once both levels are nearly equally populated the system can absorb no more energy, so $C$ falls back towards zero as $T^{-2}$. A bounded spectrum cannot have a monotonically rising heat capacity.""",
             r"""$C=k_B\left(\dfrac{\varepsilon}{k_BT}\right)^{2}\dfrac{e^{\varepsilon/k_BT}}{\left(1+e^{\varepsilon/k_BT}\right)^{2}}\to0$ in both limits, peaking near $k_BT\approx0.42\varepsilon$."""),
            ("msq-dice", "dice-coins-probability", "elementary-probability",
             r"""Two fair six-sided dice are thrown. Which statement(s) is/are CORRECT?""",
             [r"""The probability that the sum is $7$ equals $1/6$""",
              r"""A sum of $7$ is the most probable total""",
              r"""The probability that both dice show the same face is $1/6$""",
              r"""All sums from $2$ to $12$ are equally likely"""],
             [0, 1, 2],
             r"""Six of the thirty-six outcomes give a sum of seven, so $P=1/6$, and no other total has as many combinations, making seven the mode. The six doubles likewise give $6/36=1/6$. The false option is the classic error of counting SUMS rather than ordered outcomes: the equally likely events are the $36$ ordered pairs, and totals inherit a triangular distribution ranging from $1/36$ for a two to $6/36$ for a seven.""",
             r"""Sum $7$: $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$, six ways out of thirty-six."""),
            ("msq-scattering", "scattering-cross-section", "cross-section-basics",
             r"""Concerning scattering cross-sections, which statement(s) is/are CORRECT?""",
             [r"""The differential cross-section $d\sigma/d\Omega$ has dimensions of area per steradian""",
              r"""The total cross-section is obtained by integrating over all solid angles""",
              r"""In the Born approximation the amplitude is proportional to the Fourier transform of the potential""",
              r"""The cross-section is always equal to the geometrical area of the target"""],
             [0, 1, 2],
             r"""Cross-sections carry units of area, the total is the angular integral of the differential form, and the first Born approximation gives $f(\mathbf{q})\propto\tilde{V}(\mathbf{q})$. The false option confuses a cross-section with a physical size: it is an EFFECTIVE area that depends on the interaction and the energy. Resonant neutron capture cross-sections can exceed the geometric area by many orders of magnitude, while a weakly interacting neutrino's is vastly smaller.""",
             r"""$\sigma=\int\dfrac{d\sigma}{d\Omega}d\Omega$; resonance cross-sections reach $10^{4}$ barns, far above nuclear geometric areas of about $1$ barn."""),
            ("msq-wells", "wells-bound-states", "bound-state-counting",
             r"""For a finite one-dimensional square potential well, which statement(s) is/are CORRECT?""",
             [r"""There is always at least one bound state, however shallow the well""",
              r"""The number of bound states is finite""",
              r"""Bound-state wavefunctions decay exponentially outside the well""",
              r"""The same guarantee of at least one bound state holds in three dimensions"""],
             [0, 1, 2],
             r"""In one dimension any attractive well, no matter how weak, binds at least one state; the count is finite because the well depth is finite; and outside the well $E<V$ forces exponential decay. The false option is a genuine and much-tested dimensional subtlety: in THREE dimensions a shallow well may bind nothing at all. The deuteron is famously only just bound, and this is why.""",
             r"""1D: the even solution always intersects the first branch of the transcendental condition. 3D: $s$-wave binding requires $V_0a^{2}\ge\pi^{2}\hbar^{2}/8m$."""),
            ("msq-series", "series-completion", "sequence-reasoning",
             r"""Consider the sequence $2,\ 6,\ 12,\ 20,\ 30,\ \ldots$. Which statement(s) is/are CORRECT?""",
             [r"""The $n$th term is $n(n+1)$""",
              r"""The next term is $42$""",
              r"""The successive differences form the sequence $4,6,8,10,\ldots$""",
              r"""The sequence consists of perfect squares"""],
             [0, 1, 2],
             r"""Writing the terms as $1\cdot2,\ 2\cdot3,\ 3\cdot4,\ 4\cdot5,\ 5\cdot6$ identifies $a_n=n(n+1)$, so the next is $6\cdot7=42$, and the differences $a_{n+1}-a_n=2(n+1)$ give $4,6,8,10$. The false option is easily dismissed by inspection: $2$, $6$, $12$ and $20$ are all non-squares, lying strictly between consecutive squares. These are the pronic numbers, twice the triangular numbers.""",
             r"""$a_6=6\cdot7=42$; differences $6-2=4$, $12-6=6$, $20-12=8$, $30-20=10$."""),
            ("msq-opamp-drill", "opamp-golden-rules", "practical-opamp-limits",
             r"""Concerning departures of a real operational amplifier from the ideal, which statement(s) is/are CORRECT?""",
             [r"""A finite slew rate limits the maximum output rate of change""",
              r"""Input offset voltage produces a non-zero output when both inputs are grounded""",
              r"""A finite common-mode rejection ratio lets some common-mode signal appear at the output""",
              r"""Real op-amps have infinite bandwidth provided the gain is kept low"""],
             [0, 1, 2],
             r"""Slew-rate limiting, input offset voltage and finite CMRR are the three practical non-idealities that dominate precision design. The false option ignores the gain-bandwidth product: lowering the closed-loop gain widens the bandwidth but never makes it infinite, since $f_{3\mathrm{dB}}=\mathrm{GBW}/A_{\text{closed}}$ remains finite for any finite gain, and parasitic poles impose a further ceiling.""",
             r"""A $1\ \mathrm{MHz}$ GBW part at a closed-loop gain of $10$ gives $100\ \mathrm{kHz}$; at unity gain, $1\ \mathrm{MHz}$ — large but finite."""),
            ("msq-ratio", "ratio-percentage", "percentage-reasoning",
             r"""A quantity is increased by $20\%$ and the result is then decreased by $20\%$. Which statement(s) is/are CORRECT?""",
             [r"""The final value is $96\%$ of the original""",
              r"""There is a net decrease of $4\%$""",
              r"""Reversing the order, decreasing first and then increasing, gives the same final value""",
              r"""The two changes cancel exactly, restoring the original value"""],
             [0, 1, 2],
             r"""Successive factors multiply: $1.20\times0.80=0.96$, a net loss of $4\%$, and multiplication commutes so the order is irrelevant. The false option is the standard percentage trap: the $20\%$ decrease is taken on the ENLARGED value, so it removes more than the increase added. Percentage changes compose multiplicatively, never additively.""",
             r"""$1.2\times0.8=0.96=0.8\times1.2$; the deficit is $1-0.96=0.04$."""),
        ],
    },
}

ROTATE = [0, 3, 1, 2, 0, 3, 2, 1]


def rotate_opts(opts, ans, shift):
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
        assert len(sol) > 200, "thin solution in %s" % pid
        # Options get rotated below, so any positional reference in the prose
        # ("Option B", "option-2", "statements 1 and 3") would desynchronise
        # from the key. Solutions must argue by CONTENT, never by position.
        for _pat in (r"[Oo]ption\s+[A-D]\b", r"[Oo]ption[- ]\d", r"\boptions?\s+\d",
                     r"[Cc]hoice\s+[A-D]\b", r"marking both \d", r"\bstatements?\s+\d"):
            assert not re.search(_pat, sol + " " + vfy), \
                "positional option reference in %s: %s" % (pid, _pat)
        opts, ans = rotate_opts(opts, ans, ROTATE[i % len(ROTATE)])
        assert len(set(opts)) == 4, pid
        problems.append({
            "id": "%s-Q%02d" % (spec["id"], i + 1),
            "sub": sub, "concept": concept, "diff": "apex", "t": "MSQ",
            "q": q, "o": opts, "a": sorted(ans), "sol": sol, "vfy": vfy,
        })
    assert len(problems) == 8, "%s has %d" % (spec["id"], len(problems))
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
        mf = "/tmp/tf_msq2_%s.json" % lane
        io.open(mf, "w", encoding="utf-8").write(json.dumps(mock, ensure_ascii=False))
        src = os.path.join(HOME, "topicforge-bank-%s.js" % lane)
        dst = "/tmp/tf_msq2_new_%s.js" % lane
        out = subprocess.run(["node", "-e", APPEND_JS, src, mf, dst],
                             capture_output=True, text=True, timeout=300)
        if out.returncode != 0:
            raise RuntimeError("%s: %s" % (lane, out.stderr[:500]))
        print("  " + out.stdout.strip())
    print("candidates in /tmp/tf_msq2_new_*.js")


if __name__ == "__main__":
    main()
