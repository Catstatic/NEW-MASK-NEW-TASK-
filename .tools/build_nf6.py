#!/usr/bin/env python3
# APEX TEXT VI  (pf-apex-nf-6, stage N6) - 12 non-figure GATE/CSIR-level questions.
# Lane focus: the six lanes tied at 4 text questions each after nf5 -
# relativity x2, atomic x2, classical x2, mathphys x2, electronics x2, optics x2.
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

# ---------------- 01  relativity / length-contraction  (NAT) ----------------
add(id="AN6-01", lane="relativity", sub="length-contraction", type="NAT",
    stem=r"Muons created in the upper atmosphere travel towards the ground at $v=0.995c$. Their proper mean "
         r"lifetime is $\tau_0=2.20\,\mu\mathrm{s}$. In the muon's own rest frame, the thickness of the "
         r"$10.0\,\mathrm{km}$ atmospheric layer it must traverse, in kilometres (two decimal places), is",
    opts=[], ans="0.95 to 1.05",
    sol=r"The Lorentz factor is $\gamma=\dfrac{1}{\sqrt{1-0.995^{2}}}=\dfrac{1}{\sqrt{0.009975}}=10.01$. "
        r"The $10.0\,\mathrm{km}$ is a proper length in the GROUND frame, so in the muon frame it is "
        r"contracted: $L=\dfrac{L_0}{\gamma}=\dfrac{10.0}{10.01}=0.999\approx1.00\,\mathrm{km}$. "
        r"This is the muon's own account of why it survives: it does not experience a dilated lifetime at all - "
        r"it still decays with $\tau_0=2.20\,\mu\mathrm{s}$ - but it only has to cross one kilometre, which at "
        r"$0.995c$ takes $3.35\,\mu\mathrm{s}$, comparable to its lifetime. The ground observer describes the "
        r"same survival using time dilation on a full $10\,\mathrm{km}$. The trap is multiplying by $\gamma$ "
        r"instead of dividing, giving $100\,\mathrm{km}$ - always ask which frame measures the PROPER length.",
    tags=["length contraction", "muon decay", "frame reciprocity"])

# ---------------- 02  relativity / four-momentum  (MCQ, key C) ----------------
add(id="AN6-02", lane="relativity", sub="four-momentum", type="MCQ",
    stem=r"An isolated excited atom of rest mass $M$ at rest decays to its ground state of rest mass $m$ by "
         r"emitting a single photon. Comparing the photon energy $E_\gamma$ with the level spacing "
         r"$\Delta E=(M-m)c^{2}$,",
    opts=[r"$E_\gamma=\Delta E$ exactly, because energy is conserved",
          r"$E_\gamma>\Delta E$, the excess coming from the atom's recoil",
          r"$E_\gamma=\Delta E-\dfrac{E_\gamma^{2}}{2Mc^{2}}$ approximately, so the photon is slightly "
          r"RED-shifted from the nominal spacing",
          r"$E_\gamma$ depends on the direction of emission, even though the atom starts at rest"],
    ans=2,
    sol=r"Conserving four-momentum, the atom must recoil with momentum equal and opposite to the photon's, "
        r"$p=E_\gamma/c$, and that recoil carries kinetic energy "
        r"$T\approx\dfrac{p^{2}}{2M}=\dfrac{E_\gamma^{2}}{2Mc^{2}}$. Energy conservation therefore reads "
        r"$\Delta E=E_\gamma+T$, so the photon is slightly LESS energetic than the level spacing - the recoil "
        r"shift. Option A ignores the recoil (exact only in the limit $M\to\infty$), and B has the sign "
        r"backwards: the recoil takes energy away, it does not supply it. D fails by symmetry - a stationary "
        r"atom has no preferred direction, so $E_\gamma$ is the same whichever way the photon goes. This tiny "
        r"shift is what stops resonant re-absorption in free atoms, and eliminating it by locking the nucleus "
        r"into a crystal is the Mossbauer effect.",
    tags=["recoil shift", "four-momentum", "Mossbauer"])

# ---------------- 03  atomic / lande-g  (NAT) ----------------
add(id="AN6-03", lane="atomic", sub="lande-g", type="NAT",
    stem=r"For the level $^{4}D_{1/2}$, the Lande $g$-factor "
         r"$g_J=1+\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$ takes the value (two decimal places)",
    opts=[], ans="-0.05 to 0.05",
    sol=r"Read the term symbol $^{2S+1}L_J$: the multiplicity $4$ gives $S=\tfrac32$, the letter $D$ gives "
        r"$L=2$, and $J=\tfrac12$. Then $J(J+1)=0.75$, $S(S+1)=3.75$ and $L(L+1)=6$, so "
        r"$g_J=1+\dfrac{0.75+3.75-6}{2(0.75)}=1+\dfrac{-1.5}{1.5}=1-1=0$. "
        r"A vanishing $g$-factor is a real and striking result: to first order this level shows NO Zeeman "
        r"splitting at all, because the spin and orbital contributions to the magnetic moment cancel along "
        r"$\mathbf{J}$. Such levels are prized as magnetically insensitive clock transitions. The usual "
        r"errors are reading $S=4$ straight off the superscript instead of solving $2S+1=4$, or assuming a "
        r"$g$-factor must lie between $1$ and $2$ and rejecting the arithmetic.",
    tags=["Lande g-factor", "term symbol", "Zeeman"])

# ---------------- 04  atomic / hunds-rules  (MSQ, key [0,2,3]) ----------------
add(id="AN6-04", lane="atomic", sub="hunds-rules", type="MSQ",
    stem=r"Hund's rules are applied to the ground configurations of free atoms and ions. Which statement(s) "
         r"is/are CORRECT?",
    opts=[r"For a HALF-filled shell such as $3d^{5}$, the ground term is $^{6}S_{5/2}$ and the total orbital "
          r"angular momentum is zero",
          r"For a shell that is less than half full, the ground level has the LARGEST available $J$",
          r"Maximising $S$ takes priority over maximising $L$",
          r"The rules apply to the ground configuration only, and give no reliable ordering of excited "
          r"configurations"],
    ans=[0, 2, 3],
    sol=r"With five electrons in $d$ orbitals, all spins parallel gives $S=\tfrac52$ (multiplicity $6$) and "
        r"the five $m_\ell$ values $-2\ldots+2$ sum to $L=0$, hence $^{6}S_{5/2}$, so A holds. The hierarchy "
        r"is indeed maximise $S$ first, then $L$, then apply the $J$ rule, so C holds; D is the standard "
        r"caveat and holds too. B is the trap: the third rule is direction dependent. For a shell LESS than "
        r"half full the ground level has the SMALLEST $J=|L-S|$, and only for a MORE than half filled shell "
        r"does the largest $J=L+S$ lie lowest, because the effective spin-orbit constant changes sign. Carbon "
        r"$2p^{2}$ illustrates the first case with $^{3}P_{0}$; oxygen $2p^{4}$ illustrates the second with "
        r"$^{3}P_{2}$.",
    tags=["Hund's rules", "ground term", "spin-orbit sign"])

# ---------------- 05  classical / normal-modes  (MCQ, key A) ----------------
add(id="AN6-05", lane="classical", sub="normal-modes", type="MCQ",
    stem=r"Two identical pendulums of natural frequency $\omega_0$ are coupled by a weak spring, giving normal "
         r"modes at $\omega_1=\omega_0$ (in phase) and $\omega_2=\sqrt{\omega_0^{2}+2k/m}$ (out of phase). "
         r"One pendulum is displaced and released from rest while the other is held at equilibrium. The time "
         r"at which the FIRST complete transfer of energy to the second pendulum occurs is",
    opts=[r"$\dfrac{\pi}{\omega_2-\omega_1}$", r"$\dfrac{2\pi}{\omega_2-\omega_1}$",
          r"$\dfrac{2\pi}{\omega_2+\omega_1}$", r"$\dfrac{\pi}{\omega_0}$"],
    ans=0,
    sol=r"The initial condition is an equal superposition of both modes, so "
        r"$x_1=A\cos\!\left(\dfrac{\omega_2-\omega_1}{2}t\right)\cos\!\left(\dfrac{\omega_1+\omega_2}{2}t\right)$ "
        r"and $x_2=A\sin\!\left(\dfrac{\omega_2-\omega_1}{2}t\right)\sin\!\left(\dfrac{\omega_1+\omega_2}{2}t\right)$: "
        r"a fast oscillation at the mean frequency inside a slow envelope at half the difference frequency. "
        r"Pendulum $1$ is momentarily dead when its envelope first vanishes, "
        r"$\dfrac{\omega_2-\omega_1}{2}t=\dfrac{\pi}{2}$, i.e. $t=\dfrac{\pi}{\omega_2-\omega_1}$. "
        r"Option B is the trap and it is the commonest slip: $\dfrac{2\pi}{\omega_2-\omega_1}$ is the full "
        r"BEAT period, by which time the energy has gone across and come all the way back, so it is twice the "
        r"time asked for. Note also that energy goes as amplitude SQUARED, so the energy exchange runs at "
        r"$\omega_2-\omega_1$ while the amplitude envelope runs at half that.",
    tags=["coupled oscillators", "normal modes", "beats"])

# ---------------- 06  classical / hamiltonian  (MSQ, key [0,1,3]) ----------------
add(id="AN6-06", lane="classical", sub="hamiltonian", type="MSQ",
    stem=r"A charged particle moves in a static magnetic field described by a vector potential $\mathbf{A}$, "
         r"with Hamiltonian $H=\dfrac{(\mathbf{p}-q\mathbf{A})^{2}}{2m}$. Which statement(s) is/are CORRECT?",
    opts=[r"The canonical momentum $\mathbf{p}$ differs from the kinetic momentum $m\mathbf{v}$ by "
          r"$q\mathbf{A}$",
          r"$H$ equals the kinetic energy $\tfrac12mv^{2}$, and is conserved",
          r"The canonical momentum $\mathbf{p}$ is gauge invariant",
          r"The magnetic force does no work, so the speed of the particle is constant"],
    ans=[0, 1, 3],
    sol=r"By definition $\mathbf{p}=\partial L/\partial\dot{\mathbf{q}}=m\mathbf{v}+q\mathbf{A}$, giving A. "
        r"Substituting back, $H=\dfrac{(m\mathbf{v})^{2}}{2m}=\tfrac12mv^{2}$, and since $H$ has no explicit "
        r"time dependence it is conserved, giving B. The magnetic force $q\mathbf{v}\times\mathbf{B}$ is "
        r"always perpendicular to $\mathbf{v}$ and so does no work, giving D - consistent with B. "
        r"C is the trap: under $\mathbf{A}\to\mathbf{A}+\nabla\chi$ the canonical momentum shifts to "
        r"$\mathbf{p}+q\nabla\chi$, so it is NOT gauge invariant and is not directly measurable. The "
        r"gauge-invariant combination is precisely the kinetic momentum "
        r"$\mathbf{p}-q\mathbf{A}=m\mathbf{v}$, which is why every physical prediction is written in terms "
        r"of that difference.",
    tags=["canonical momentum", "gauge dependence", "magnetic force"])

# ---------------- 07  mathphys / sturm-liouville  (MCQ, key D) ----------------
add(id="AN6-07", lane="mathphys", sub="sturm-liouville", type="MCQ",
    stem=r"A regular Sturm-Liouville problem is "
         r"$\dfrac{d}{dx}\!\left[p(x)\dfrac{dy}{dx}\right]+\left[q(x)+\lambda w(x)\right]y=0$ on $[a,b]$ with "
         r"$p,w>0$ and homogeneous boundary conditions. Which statement is CORRECT?",
    opts=[r"The eigenvalues are real, and eigenfunctions belonging to different eigenvalues are orthogonal "
          r"in the unweighted sense $\int_a^{b}y_my_n\,dx=0$",
          r"The eigenvalues form a finite set determined by the degree of $p(x)$",
          r"Eigenfunctions may be complex even when $p$, $q$ and $w$ are real",
          r"The eigenvalues are real and form an infinite discrete sequence, and eigenfunctions are orthogonal "
          r"with respect to the WEIGHT $w(x)$"],
    ans=3,
    sol=r"The Sturm-Liouville operator is self-adjoint under the inner product carrying the weight, which "
        r"forces the eigenvalues to be real and gives $\int_a^{b}y_my_nw(x)\,dx=0$ for $\lambda_m\neq\lambda_n$. "
        r"Option A drops that weight, and the weight is exactly what distinguishes the classical orthogonality "
        r"relations: Legendre has $w=1$, but Chebyshev carries $w=(1-x^{2})^{-1/2}$, Hermite carries "
        r"$e^{-x^{2}}$ and Laguerre carries $e^{-x}$ - so an unweighted statement is simply false in general. "
        r"The spectrum of a regular problem is infinite, discrete and bounded below, ruling out B, and the "
        r"eigenfunctions can always be chosen real, ruling out C. This structure is the mathematical backbone "
        r"of expanding an arbitrary field in normal modes.",
    tags=["Sturm-Liouville", "weight function", "orthogonality"])

# ---------------- 08  mathphys / tensor-index  (MCQ, key A) ----------------
add(id="AN6-08", lane="mathphys", sub="tensor-index", type="MCQ",
    stem=r"Let $S_{ij}$ be a symmetric tensor and $A_{ij}$ an antisymmetric tensor in three dimensions. "
         r"The contraction $S_{ij}A_{ij}$ (summed over both indices) equals",
    opts=[r"$0$, identically", r"$\mathrm{tr}(S)$", r"$\tfrac12\epsilon_{ijk}A_{jk}$",
          r"a quantity depending on the choice of coordinate axes"],
    ans=0,
    sol=r"Relabel the dummy indices $i\leftrightarrow j$: $S_{ij}A_{ij}=S_{ji}A_{ji}$. Now use the symmetries, "
        r"$S_{ji}=S_{ij}$ and $A_{ji}=-A_{ij}$, which turns the right-hand side into $-S_{ij}A_{ij}$. Hence "
        r"$S_{ij}A_{ij}=-S_{ij}A_{ij}$, so the contraction is zero - identically, for every symmetric and "
        r"antisymmetric pair, independent of any coordinate choice, which rules out D. This one-line argument "
        r"is used constantly: it is why only the symmetric part of a velocity gradient contributes to the "
        r"strain-rate energy, why the antisymmetric part of a stress tensor drops out of an isotropic "
        r"contraction, and why $\epsilon_{ijk}\partial_i\partial_jf=0$ gives "
        r"$\nabla\times\nabla f=0$ immediately.",
    tags=["index gymnastics", "symmetric-antisymmetric", "contraction"])

# ---------------- 09  electronics / negative-feedback  (MSQ, key [0,1,2]) ----------------
add(id="AN6-09", lane="electronics", sub="negative-feedback", type="MSQ",
    stem=r"An amplifier of open-loop gain $A=10^{5}$ is placed in a negative-feedback loop with feedback "
         r"fraction $\beta=0.01$, so the closed-loop gain is $A_f=\dfrac{A}{1+A\beta}$. Which statement(s) "
         r"is/are CORRECT?",
    opts=[r"The closed-loop gain is approximately $100$, essentially $1/\beta$",
          r"A $10\%$ drop in the open-loop gain $A$ changes $A_f$ by only about $0.01\%$",
          r"The loop trades gain for bandwidth: the closed-loop bandwidth is larger than the open-loop "
          r"bandwidth by the factor $1+A\beta$",
          r"Negative feedback reduces the gain, and therefore also reduces the signal-to-noise ratio for "
          r"noise generated at the amplifier INPUT"],
    ans=[0, 1, 2],
    sol=r"With $A\beta=10^{3}\gg1$, $A_f=\dfrac{10^{5}}{1001}=99.9\approx1/\beta$, so A holds and the gain is "
        r"set by the passive feedback network rather than by the device. Desensitivity follows from "
        r"$\dfrac{dA_f}{A_f}=\dfrac{1}{1+A\beta}\dfrac{dA}{A}$: a $10\%$ change in $A$ becomes "
        r"$10\%/1001=0.01\%$, so B holds. The gain-bandwidth product is preserved, so bandwidth rises by the "
        r"same factor $1+A\beta$ that the gain falls, giving C. D is the trap. Noise referred to the INPUT is "
        r"amplified by exactly the same path as the signal, so feedback scales both down together and leaves "
        r"the input-referred signal-to-noise ratio unchanged. Feedback improves distortion and noise "
        r"introduced LATER in the chain, not noise at the input.",
    tags=["negative feedback", "desensitivity", "gain-bandwidth"])

# ---------------- 10  electronics / cmrr  (NAT) ----------------
add(id="AN6-10", lane="electronics", sub="cmrr", type="NAT",
    stem=r"A differential amplifier has a differential-mode gain $A_d=500$ and a common-mode gain "
         r"$A_{cm}=0.025$. Its common-mode rejection ratio, expressed in decibels (integer), is",
    opts=[], ans="84 to 88",
    sol=r"$\mathrm{CMRR}=\left|\dfrac{A_d}{A_{cm}}\right|=\dfrac{500}{0.025}=2.0\times10^{4}$, and since these "
        r"are VOLTAGE gains the decibel value is "
        r"$20\log_{10}(2.0\times10^{4})=20(4.301)=86.0\,\mathrm{dB}$. "
        r"The trap is using $10\log_{10}$, the power convention, which halves the answer to $43\,\mathrm{dB}$. "
        r"The practical meaning: an interfering signal appearing equally on both inputs - mains hum picked up "
        r"by a pair of electrode leads, say - is suppressed by a factor of twenty thousand relative to the "
        r"wanted difference signal. This is why biomedical and instrumentation front ends are built "
        r"differentially.",
    tags=["CMRR", "differential amplifier", "decibel"])

# ---------------- 11  optics / thin-film  (NAT) ----------------
add(id="AN6-11", lane="optics", sub="thin-film", type="NAT",
    stem=r"A camera lens of glass ($n=1.52$) is to be given a single-layer antireflection coating of magnesium "
         r"fluoride ($n=1.38$) optimised for $\lambda=550\,\mathrm{nm}$ at normal incidence. The minimum "
         r"physical thickness of the coating, in nanometres (integer), is",
    opts=[], ans="97 to 102",
    sol=r"Both reflections - air-to-coating and coating-to-glass - occur at a rise in refractive index "
        r"($1<1.38<1.52$), so BOTH acquire a $\pi$ phase shift and the two shifts cancel. Destructive "
        r"interference therefore needs a half-wave optical path difference: $2nt=\lambda/2$, giving "
        r"$t=\dfrac{\lambda}{4n}=\dfrac{550}{4(1.38)}=99.6\approx100\,\mathrm{nm}$ - the quarter-wave layer. "
        r"Two traps: forgetting the factor $n$ and quoting $\lambda/4=137\,\mathrm{nm}$ (that is the "
        r"quarter-wave thickness in vacuum, not in the film), and applying the $2nt=\lambda$ condition that "
        r"would be right if only ONE of the two reflections flipped phase - which is exactly the case when "
        r"the film sits on a lower-index substrate. Always check the index ordering before choosing the "
        r"condition.",
    tags=["antireflection coating", "quarter-wave", "phase shift on reflection"])

# ---------------- 12  optics / rayleigh-scattering  (MCQ, key B) ----------------
add(id="AN6-12", lane="optics", sub="rayleigh-scattering", type="MCQ",
    stem=r"Rayleigh scattering from particles much smaller than the wavelength has a cross-section "
         r"$\sigma\propto\lambda^{-4}$. Comparing violet light at $400\,\mathrm{nm}$ with red light at "
         r"$700\,\mathrm{nm}$, the ratio of scattered intensities $I_{400}/I_{700}$ is closest to",
    opts=[r"$1.75$", r"$9.4$", r"$3.1$", r"$5.4$"],
    ans=1,
    sol=r"$\dfrac{I_{400}}{I_{700}}=\left(\dfrac{700}{400}\right)^{4}=(1.75)^{4}=9.38\approx9.4$. "
        r"Option A is the bare wavelength ratio, C is its square and D is a plausible-looking miss - the "
        r"fourth power is the whole content of the law. This factor of nine is why the daytime sky is blue "
        r"and why the setting sun is red: along a long slant path through the atmosphere the short "
        r"wavelengths are scattered out of the direct beam most strongly, leaving the transmitted light "
        r"reddened. The eye's reduced violet sensitivity, plus the solar spectrum peaking in the green, is "
        r"why the sky reads as blue rather than violet.",
    tags=["Rayleigh scattering", "inverse fourth power", "sky colour"])

# --------------------------------------------------------------------------
assert len(Q) == 12, len(Q)
tally = {}
for q in Q:
    tally[q['type']] = tally.get(q['type'], 0) + 1

BANK = {
    "id": "pf-apex-nf-6",
    "label": "APEX TEXT VI \u2014 GATE/CSIR sting (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N6",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Exam-level TEXT set 6. Even spread across the six thinnest text lanes: length contraction and "
            "recoil shift, Lande g and Hund's rules, normal modes and canonical momentum, Sturm-Liouville "
            "and index gymnastics, feedback and CMRR, thin films and Rayleigh scattering. "
            "AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

js = ("window.FORGE_BANKS = window.FORGE_BANKS || {};\n"
      "window.FORGE_BANKS[\"pf-apex-nf-6\"] = "
      + json.dumps(BANK, ensure_ascii=False, indent=2) + ";\n")

out = "/home/user/paperforge-bank-apex-nf6.js"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(js)
print("written", len(js.encode("utf-8")), "bytes ->", out)
print("typeTally", tally)
