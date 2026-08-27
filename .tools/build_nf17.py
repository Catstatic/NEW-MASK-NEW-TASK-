#!/usr/bin/env python3
# APEX TEXT XVII  (pf-apex-nf-17, stage N17) - 12 non-figure GATE-level questions.
# Sixth exam-weighted bank. Deficits after nf16: quantum +6, nuclear +5, em +4,
# classical +4, mathphys +4, solid +4, atomic +4.
# Lane plan: quantum x2, nuclear x2, em x2, classical x2, mathphys x2, solid x1, atomic x1.
# Key steering: series MCQ ledger B:42 C:40 A:35 D:32 -> use D,A,D,A,D (no B, no C).
# MSQ false options at A,B,C (series D:20, A/B/C all 16 - keep avoiding D).
import json, io

Q = []

def add(**kw):
    kw['n'] = len(Q) + 1
    kw['marks'] = 2
    kw['diff'] = 'apex'
    kw['figSvg'] = ''
    kw['correctMarks'] = 2
    kw['wrongMarks'] = 0.66 if kw['type'] == 'MCQ' else 0
    Q.append(kw)

# ---------------- 01  atomic / nmr-larmor  (NAT) ----------------
add(id="AN17-01", lane="atomic", sub="nmr-frequency", type="NAT",
    stem=r"A proton has $g_p=5.586$ and nuclear magneton "
         r"$\mu_N=5.051\times10^{-27}\,\mathrm{J\,T^{-1}}$. In a clinical MRI field of "
         r"$B=1.5\,\mathrm{T}$, the NMR resonance frequency $\nu=g_p\mu_NB/h$, with "
         r"$h=6.626\times10^{-34}\,\mathrm{J\,s}$, in MHz, is",
    opts=[], ans="62.5 to 65.0",
    sol=r"Substituting directly, "
        r"$\nu=\dfrac{(5.586)(5.051\times10^{-27})(1.5)}{6.626\times10^{-34}}"
        r"=6.39\times10^{7}\,\mathrm{Hz}=63.9\,\mathrm{MHz}$. "
        r"The result is worth memorising in the form of the proton gyromagnetic ratio, "
        r"$42.58\,\mathrm{MHz\,T^{-1}}$, which gives $42.58\times1.5=63.9\,\mathrm{MHz}$ instantly and "
        r"provides an independent check. Note this sits in the FM radio band - it is a radio-frequency "
        r"transition, not an optical one, because the nuclear magneton is smaller than the Bohr magneton "
        r"by the proton-to-electron mass ratio of $1836$. "
        r"The trap is inserting a spurious factor of two, either by writing $2h$ in the denominator or by "
        r"confusing the level SPLITTING $g_p\mu_NB$ with the transition energy; that gives "
        r"$31.9\,\mathrm{MHz}$. Electron spin resonance in the same field would occur near "
        r"$42\,\mathrm{GHz}$, in the microwave region.",
    tags=["NMR", "gyromagnetic ratio", "nuclear magneton"])

# ---------------- 02  quantum / isotropic-oscillator  (MCQ, key D) ----------------
add(id="AN17-02", lane="quantum", sub="isotropic-oscillator", type="MCQ",
    stem=r"For the three-dimensional ISOTROPIC harmonic oscillator, "
         r"$E_n=\left(n+\tfrac{3}{2}\right)\hbar\omega$ with $n=n_x+n_y+n_z$. The degeneracy of the level "
         r"$n=4$ is",
    opts=[r"$5$, one for each allowed value of $l$", r"$9$, as $(2l+1)$ with $l=4$",
          r"$3$, one for each Cartesian direction", r"$15$"],
    ans=3,
    sol=r"The degeneracy is the number of ways to write $n$ as an ordered sum of three non-negative "
        r"integers, which is $\dfrac{(n+1)(n+2)}{2}$. For $n=4$ that gives "
        r"$\dfrac{5\times6}{2}=15$, and a direct enumeration of $(n_x,n_y,n_z)$ confirms fifteen triples. "
        r"Equivalently, in the spherical basis $n=4$ contains $l=4$, $l=2$ and $l=0$ - the states of a "
        r"given $n$ all share its PARITY, so $l$ skips by two - and "
        r"$9+5+1=15$, matching exactly. Option B keeps only the largest $l$ multiplet and is the standard "
        r"trap, since it forgets that several $l$ values coexist at one energy. This extra degeneracy "
        r"beyond the rotational $(2l+1)$ is again an accidental symmetry, here $SU(3)$, and it is what "
        r"makes the oscillator the starting point of the nuclear shell model.",
    tags=["isotropic oscillator", "degeneracy counting", "SU(3) symmetry"])

# ---------------- 03  quantum / variational-bound  (MSQ, false at A) ----------------
add(id="AN17-03", lane="quantum", sub="variational-principle-bounds", type="MSQ",
    stem=r"The variational method estimates ground-state energies using a trial wavefunction "
         r"$\psi_t$ with parameters. Which statement(s) is/are CORRECT?",
    opts=[r"The estimate $\langle\psi_t|\hat{H}|\psi_t\rangle$ is a LOWER bound on the true ground-state "
          r"energy",
          r"If $\psi_t$ is orthogonal to the exact ground state, the method bounds the first excited state "
          r"instead",
          r"An error of order $\epsilon$ in the wavefunction produces an error of order $\epsilon^{2}$ in "
          r"the energy",
          r"Equality holds if and only if the trial function is exactly the ground state"],
    ans=[1, 2, 3],
    sol=r"Expanding $\psi_t=\sum_nc_n\psi_n$ gives "
        r"$\langle H\rangle=\sum_n|c_n|^{2}E_n\geq E_0\sum_n|c_n|^{2}=E_0$, so the estimate can never "
        r"fall below the true ground state. That makes A the trap - it is an UPPER bound, which is what "
        r"makes the method useful, since minimising over parameters can only improve it. Removing the "
        r"$n=0$ term from the sum gives B, the standard route to excited states, provided orthogonality "
        r"can be enforced by symmetry. C is the quadratic insensitivity: since $E_0$ is a stationary point "
        r"of the functional, first-order wavefunction errors cancel, which is why crude trial functions "
        r"often give energies good to a few per cent while the wavefunctions themselves are poor. D "
        r"follows from the same expansion, equality requiring $|c_0|=1$.",
    tags=["variational principle", "upper bound", "quadratic error"])

# ---------------- 04  em / capacitor-plate-force  (NAT) ----------------
add(id="AN17-04", lane="em", sub="capacitor-plate-force", type="NAT",
    stem=r"A parallel-plate capacitor in vacuum has plate area $A=100\,\mathrm{cm^{2}}$ and separation "
         r"$d=1.0\,\mathrm{mm}$, and is charged to $V=100\,\mathrm{V}$. With "
         r"$\varepsilon_0=8.854\times10^{-12}\,\mathrm{F\,m^{-1}}$, the magnitude of the attractive force "
         r"between the plates, in micronewton, is",
    opts=[], ans="420 to 460",
    sol=r"The force is $F=\dfrac{\varepsilon_0AV^{2}}{2d^{2}}"
        r"=\dfrac{(8.854\times10^{-12})(0.0100)(100)^{2}}{2(1.0\times10^{-3})^{2}}"
        r"=4.43\times10^{-4}\,\mathrm{N}=443\,\mu\mathrm{N}$. "
        r"The factor of one half is the crux and is easily lost. Each plate sits in the field of the "
        r"OTHER plate, which is $\sigma/2\varepsilon_0$, not the total field $\sigma/\varepsilon_0$ "
        r"between them - a plate cannot exert a force on itself. Equivalently, differentiate the stored "
        r"energy at constant CHARGE, $F=-\partial U/\partial d$ with $U=Q^{2}d/2\varepsilon_0A$. "
        r"Omitting the half gives $885\,\mu\mathrm{N}$, exactly double. Note that differentiating at "
        r"constant VOLTAGE instead requires care with the work done by the battery, and getting the sign "
        r"right there is a classic examination trap in its own right.",
    tags=["electrostatic pressure", "self-field exclusion", "energy method"])

# ---------------- 05  em / eddy-currents  (MSQ, false at B) ----------------
add(id="AN17-05", lane="em", sub="eddy-currents", type="MSQ",
    stem=r"A conducting sheet moves through a region of non-uniform magnetic field, inducing eddy "
         r"currents. Which statement(s) is/are CORRECT?",
    opts=[r"The induced currents oppose the change in flux, producing a retarding force - the basis of "
          r"magnetic braking",
          r"The braking force grows without limit as the speed increases, being proportional to $v$ at all "
          r"speeds",
          r"Laminating a transformer core into insulated sheets reduces eddy-current losses substantially",
          r"For a good conductor the losses scale as the SQUARE of the driving frequency at low frequency"],
    ans=[0, 2, 3],
    sol=r"A is Lenz's law, and C is its engineering consequence: lamination interrupts the current loops, "
        r"and since the dissipation in each sheet scales as the square of its thickness, dividing a core "
        r"into $N$ sheets cuts the loss by roughly $N^{2}$. D follows because the induced emf is "
        r"proportional to $\omega$ and the power to the emf squared. "
        r"B is the trap. The linear regime holds only at LOW speed. Once the motion becomes fast enough "
        r"that the induced currents cannot decay within a transit time, the field is expelled from the "
        r"conductor by the skin effect, the flux gradient the currents can sample saturates, and the drag "
        r"peaks and then FALLS as roughly $1/v$. This non-monotonic behaviour is precisely why eddy-current "
        r"brakes cannot bring a vehicle to a complete stop and must be paired with friction brakes at low "
        r"speed.",
    tags=["Lenz's law", "eddy-current braking", "lamination"])

# ---------------- 06  classical / physical-pendulum  (NAT) ----------------
add(id="AN17-06", lane="classical", sub="physical-pendulum", type="NAT",
    stem=r"A uniform thin rod of length $L=1.00\,\mathrm{m}$ is pivoted at one end and swings in a "
         r"vertical plane under gravity, $g=9.81\,\mathrm{m\,s^{-2}}$. Its period of small oscillation, "
         r"in seconds, is",
    opts=[], ans="1.60 to 1.68",
    sol=r"For a physical pendulum $T=2\pi\sqrt{\dfrac{I}{mgd}}$, where $d$ is the distance from pivot to "
        r"centre of mass. A rod about its end has $I=\tfrac{1}{3}mL^{2}$ and $d=L/2$, so "
        r"$T=2\pi\sqrt{\dfrac{mL^{2}/3}{mgL/2}}=2\pi\sqrt{\dfrac{2L}{3g}}"
        r"=2\pi\sqrt{\dfrac{2}{3(9.81)}}=1.638\,\mathrm{s}$. "
        r"The mass cancels, as it must. Equivalently the rod behaves as a simple pendulum of EQUIVALENT "
        r"length $2L/3=0.67\,\mathrm{m}$ - the centre of oscillation, which lies below the centre of mass "
        r"and is the point where a struck bat delivers no sting to the hands. Traps: treating it as a "
        r"simple pendulum of length $L$ gives $2.01\,\mathrm{s}$, while putting all the mass at the centre "
        r"of mass, $L/2$, gives $1.42\,\mathrm{s}$ - the true answer lies between the two.",
    tags=["physical pendulum", "parallel axis", "centre of oscillation"])

# ---------------- 07  classical / central-force-stability  (MCQ, key A) ----------------
add(id="AN17-07", lane="classical", sub="orbit-stability", type="MCQ",
    stem=r"A particle moves in a central attractive power-law potential $V(r)=-kr^{-n}$. Circular orbits "
         r"are STABLE against small radial perturbations provided",
    opts=[r"$n<2$", r"$n>2$", r"$n<0$ only", r"$n=1$ exclusively"],
    ans=0,
    sol=r"Write the effective potential "
        r"$V_{\mathrm{eff}}=-kr^{-n}+\dfrac{L^{2}}{2mr^{2}}$. A circular orbit sits at its extremum, and "
        r"stability requires that extremum to be a MINIMUM, "
        r"$V_{\mathrm{eff}}''(r_0)>0$. Carrying out the differentiation and eliminating $L^{2}$ using the "
        r"equilibrium condition gives the requirement $n<2$. "
        r"The two familiar cases sit comfortably inside: gravity and Coulomb have $n=1$, and the isotropic "
        r"oscillator corresponds to $n=-2$. The boundary $n=2$ is marginal - the centrifugal term and the "
        r"attraction share the same radial dependence, so no stable orbit exists and the particle either "
        r"spirals in or escapes. For $n>2$, as in a $1/r^{4}$ attraction, the potential has a maximum and "
        r"any perturbation grows. This is also the classical statement of why an inverse-square force law "
        r"in more than three spatial dimensions would give no stable planetary orbits.",
    tags=["effective potential", "orbit stability", "Bertrand context"])

# ---------------- 08  nuclear / level-width  (NAT) ----------------
add(id="AN17-08", lane="nuclear", sub="level-width", type="NAT",
    stem=r"An excited nuclear state decays with a mean life $\tau=1.0\times10^{-20}\,\mathrm{s}$. Using "
         r"$\hbar=6.582\times10^{-16}\,\mathrm{eV\,s}$, its natural energy width "
         r"$\Gamma=\hbar/\tau$, in keV, is",
    opts=[], ans="60 to 72",
    sol=r"Directly, $\Gamma=\dfrac{6.582\times10^{-16}}{1.0\times10^{-20}}"
        r"=6.58\times10^{4}\,\mathrm{eV}=65.8\,\mathrm{keV}$. "
        r"A width of tens of keV is enormous by nuclear spectroscopy standards and marks a state decaying "
        r"by the STRONG interaction; electromagnetic transitions with lifetimes near $10^{-14}\,\mathrm{s}$ "
        r"have widths in the tens of milli-electron-volts, and beta-unstable states are narrower still by "
        r"many orders. Comparing $\Gamma$ with the level SPACING is the standard diagnostic for whether "
        r"resonances overlap. "
        r"Traps: using the half-life instead of the mean life introduces a factor $\ln2$ and gives "
        r"$45.6\,\mathrm{keV}$; and quoting the answer in eV rather than keV loses three decades.",
    tags=["natural line width", "uncertainty principle", "strong decay"])

# ---------------- 09  nuclear / magic-numbers  (MSQ, false at C) ----------------
add(id="AN17-09", lane="nuclear", sub="magic-numbers", type="MSQ",
    stem=r"The nuclear shell model reproduces the magic numbers $2,8,20,28,50,82,126$. Which statement(s) "
         r"is/are CORRECT?",
    opts=[r"A strong SPIN-ORBIT coupling is essential; a pure harmonic-oscillator or square-well potential "
          r"gives $2,8,20$ but then fails",
          r"Doubly magic nuclei such as ${}^{208}\mathrm{Pb}$ are exceptionally tightly bound and "
          r"spherical",
          r"The nuclear spin-orbit interaction has the same sign and comparable magnitude to the atomic "
          r"one",
          r"For a nucleus with a single nucleon outside a closed shell, the ground-state spin and parity "
          r"are usually those of that nucleon's orbital"],
    ans=[0, 1, 3],
    sol=r"A is the historic insight of Mayer and Jensen: the oscillator alone reproduces only the first "
        r"three magic numbers, and adding a strong $\mathbf{l}\cdot\mathbf{s}$ term pushes the "
        r"$j=l+\tfrac12$ member of each high-$l$ pair down far enough to close shells at $28$, $50$, $82$ "
        r"and $126$. B is the empirical signature, visible as sharp peaks in the separation energy. D is "
        r"the single-particle rule that predicts most ground-state spins correctly. "
        r"C is the trap on two counts. The nuclear spin-orbit force is roughly twenty times STRONGER "
        r"relative to level spacings than its atomic counterpart, and it has the OPPOSITE sign - in atoms "
        r"the $j=l+\tfrac12$ level lies higher, whereas in nuclei it is driven lower. Without that "
        r"inversion the magic numbers simply do not emerge.",
    tags=["shell model", "spin-orbit inversion", "doubly magic"])

# ---------------- 10  mathphys / matrix-exponential  (MCQ, key D) ----------------
add(id="AN17-10", lane="mathphys", sub="matrix-exponential", type="MCQ",
    stem=r"Let $M=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Then $e^{\theta M}$ equals",
    opts=[r"$\begin{pmatrix}1&-\theta\\\theta&1\end{pmatrix}$, the first-order truncation being exact "
          r"since $M$ is nilpotent",
          r"$\begin{pmatrix}e^{-\theta}&0\\0&e^{\theta}\end{pmatrix}$",
          r"$\begin{pmatrix}\cosh\theta&-\sinh\theta\\\sinh\theta&\cosh\theta\end{pmatrix}$",
          r"$\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$"],
    ans=3,
    sol=r"The key observation is $M^{2}=-I$, so $M$ behaves exactly like the imaginary unit. Splitting the "
        r"exponential series into even and odd powers gives "
        r"$e^{\theta M}=I\left(1-\tfrac{\theta^{2}}{2!}+\cdots\right)"
        r"+M\left(\theta-\tfrac{\theta^{3}}{3!}+\cdots\right)=I\cos\theta+M\sin\theta$, which is the "
        r"rotation matrix. Its determinant is $\cos^{2}\theta+\sin^{2}\theta=1$, as any exponential of a "
        r"traceless matrix must have. Option A wrongly calls $M$ nilpotent; $M^{2}=-I\neq0$. Option C is "
        r"the answer for $M^{2}=+I$ - the boost generator "
        r"$\begin{pmatrix}0&1\\1&0\end{pmatrix}$ - and swapping the hyperbolic and circular cases is the "
        r"commonest error. Option B would require $M$ to be diagonal already.",
    tags=["matrix exponential", "generator of rotations", "series resummation"])

# ---------------- 11  mathphys / eigenvalue-degeneracy  (MCQ, key A) ----------------
add(id="AN17-11", lane="mathphys", sub="normal-matrices", type="MCQ",
    stem=r"A square complex matrix $N$ satisfies $N^{\dagger}N=NN^{\dagger}$. Such a NORMAL matrix",
    opts=[r"is always diagonalisable by a UNITARY transformation, though its eigenvalues may be complex",
          r"must be Hermitian, since the condition forces $N^{\dagger}=N$",
          r"has real eigenvalues and orthogonal eigenvectors",
          r"is diagonalisable only if all its eigenvalues are distinct"],
    ans=0,
    sol=r"The spectral theorem states that a matrix is unitarily diagonalisable precisely when it is "
        r"normal. The eigenvalues need not be real: unitary matrices are normal with eigenvalues on the "
        r"unit circle, and anti-Hermitian matrices are normal with purely imaginary eigenvalues. That "
        r"disposes of B and C - Hermitian matrices are a special CASE of normal, not the whole class. "
        r"Option D confuses two different sufficient conditions: distinct eigenvalues guarantee "
        r"diagonalisability for ANY matrix, but normality guarantees it even with degeneracies, since a "
        r"degenerate subspace can always be given an orthonormal basis. The physical relevance is direct: "
        r"observables are Hermitian and symmetry operations are unitary, and both are normal, which is why "
        r"complete orthonormal eigenbases exist in both cases.",
    tags=["normal matrices", "spectral theorem", "unitary diagonalisation"])

# ---------------- 12  solid / meissner-effect  (MCQ, key D) ----------------
add(id="AN17-12", lane="solid", sub="meissner-effect", type="MCQ",
    stem=r"The Meissner effect is the expulsion of magnetic flux from a superconductor cooled below "
         r"$T_c$. It demonstrates that superconductivity is",
    opts=[r"simply perfect conductivity, since infinite conductivity forbids any change of interior flux",
          r"a surface phenomenon only, the bulk remaining unaffected",
          r"the result of induced eddy currents that decay slowly but eventually vanish",
          r"a distinct thermodynamic PHASE, since flux is expelled even when the field was applied BEFORE "
          r"cooling"],
    ans=3,
    sol=r"The distinction is the entire point. A hypothetical perfect conductor would freeze in whatever "
        r"flux was present when its resistance vanished, because $\mathbf{E}=0$ implies "
        r"$\partial\mathbf{B}/\partial t=0$ - it preserves the STATUS QUO. A superconductor instead "
        r"ACTIVELY expels flux on cooling through $T_c$, reaching the same final state whether the field "
        r"was applied before or after. That path independence is what makes the superconducting state a "
        r"true thermodynamic phase with a well-defined free energy, and it is why option A - the "
        r"pre-1933 assumption - is wrong. Option C fails because the screening currents are persistent and "
        r"dissipationless, not decaying. Option B misreads the geometry: the currents flow within the "
        r"London penetration depth of the surface, typically tens of nanometres, but the resulting flux "
        r"exclusion applies to the entire bulk.",
    tags=["Meissner effect", "perfect conductor contrast", "thermodynamic phase"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-17",
    "label": "APEX TEXT XVII \u2014 GATE sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N17",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Sixth exam-weighted text set, spread across the remaining deficits: quantum x2, nuclear x2, "
            "EM x2, classical x2, mathematical physics x2, solid state x1, atomic x1. Proton NMR, "
            "isotropic-oscillator degeneracy, variational upper bounds, the capacitor's factor of two, "
            "eddy-current drag and why it peaks, the physical pendulum, power-law orbit stability, "
            "nuclear level widths, spin-orbit inversion in the shell model, the rotation generator, "
            "normal matrices and the Meissner effect. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-17\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf17.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
