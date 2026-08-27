#!/usr/bin/env python3
# TOPICFORGE APEX TIER  ->  mathphys + electronics lanes
# Emits diff:"forge" mocks (displayed APEX, scored +5 / -1.25) in TopicForge's
# own schema {id, sub, concept, diff, q, o, a, sol, vfy}.
# Same harness as the quantum / emtheory / classical / thermo / nuclear /
# solidstate / atomic builders.
import json
import re

LANES = {}

# Key-spread repairs found by the pre-planned-key guard.
# perm[k] = OLD letter that moves into NEW slot k.  Options, the answer index
# and every "Option X" reference in the solution prose are remapped together.
PERMS = {
    ("MP", 6): "CBAD",   # key C -> A
    ("MP", 7): "ADCB",   # key B -> D
    ("MP", 8): "CBAD",   # key A -> C
    ("MP", 9): "ACBD",   # key C -> B
    ("MP", 11): "ABDC",  # key C -> D
    ("EL", 1): "BACD",   # key A -> B
    ("EL", 2): "BACD",   # key B -> A
    ("EL", 3): "ABDC",   # key C -> D
    ("EL", 7): "ADCB",   # key B -> D
    ("EL", 9): "ABDC",   # key C -> D
    ("EL", 10): "ADCB",  # key D -> B
    ("EL", 11): "CBAD",  # key A -> C
    ("EL", 12): "CBAD",  # key C -> A
}


def permute(code, num, o, a, sol):
    perm = PERMS.get((code, num))
    if not perm:
        return o, a, sol
    assert sorted(perm) == list("ABCD"), (code, num, perm)
    o2 = [o["ABCD".index(c)] for c in perm]
    a2 = perm.index("ABCD"[a])
    sol2 = re.sub(r"([Oo]ption )([A-D])",
                  lambda m: m.group(1) + "ABCD"[perm.index(m.group(2))], sol)
    assert o2[a2] == o[a], (code, num, "answer text moved")
    assert sorted(o2) == sorted(o), (code, num, "options lost")
    return o2, a2, sol2


def build(lane, code, title, items, keyplan):
    P = []
    for (sub, concept, q, o, a, sol, vfy) in items:
        o, a, sol = permute(code, len(P) + 1, o, a, sol)
        P.append({
            "id": "TF-%s-A1-Q%02d" % (code, len(P) + 1),
            "sub": sub, "concept": concept, "diff": "forge",
            "q": q, "o": o, "a": a, "sol": sol, "vfy": vfy,
        })
    assert len(P) == 12, (lane, len(P))
    letters = "".join("ABCD"[p["a"]] for p in P)
    assert letters == keyplan, (lane, letters, keyplan)
    counts = {c: letters.count(c) for c in "ABCD"}
    assert set(counts.values()) == {3}, (lane, counts)
    assert all(letters[i] != letters[i + 1] for i in range(11)), lane + " adjacent repeat"
    assert not all(letters[i] == letters[i % 4] for i in range(4, 12)), lane + " period-4"
    for c in "ABCD":
        pos = [i for i, ch in enumerate(letters) if ch == c]
        assert len(set(i % 4 for i in pos)) > 1, (lane, c, "single residue class")
        assert pos[1] - pos[0] != pos[2] - pos[1], (lane, c, "evenly spaced")
    for p in P:
        assert len(p["o"]) == 4 and len(set(p["o"])) == 4, p["id"]
        assert 0 <= p["a"] <= 3
        assert len(p["sol"]) >= 400, (p["id"], len(p["sol"]))
        assert p["vfy"], p["id"]
        blob = p["q"] + p["sol"] + "".join(p["o"])
        assert blob.count("$") % 2 == 0, p["id"]
        assert not re.search(r"[\t\b\f\v\r]", blob), p["id"]
        me = "ABCD"[p["a"]]
        for m in re.findall(r"[Oo]ption ([A-D])", p["sol"]):
            assert m != me, (p["id"], "sol names correct letter", me)
    mock = {
        "id": "TF-%s-A1" % code, "lane": lane, "title": title,
        "focus": sorted({p["sub"] for p in P}), "minutes": 40,
        "maxScore": len(P) * 5.0, "tier": "forge", "problems": P,
    }
    LANES[lane] = (code, mock, letters, counts)
    return mock


# ============================== MATHEMATICAL PHYSICS ==============================
MP = [
 ("complex-analysis", "residue-higher-order-pole",
  r"The residue of $f\left(z\right)=\dfrac{e^{z}}{z^{3}}$ at $z=0$ is",
  [r"$\dfrac{1}{2}$", r"$1$", r"$\dfrac{1}{6}$", r"$e$"],
  0,
  r"The pole is of order three, so the residue is NOT simply $\lim zf\left(z\right)$; that formula "
  r"applies only to a simple pole. The correct expression is "
  r"$\mathrm{Res}=\dfrac{1}{\left(m-1\right)!}\lim_{z\rightarrow0}\dfrac{d^{m-1}}{dz^{m-1}}"
  r"\left[z^{m}f\left(z\right)\right]$ with $m=3$, giving "
  r"$\tfrac12\lim\dfrac{d^{2}}{dz^{2}}e^{z}=\tfrac12$. The faster route is to read the residue "
  r"straight off the Laurent series: $e^{z}/z^{3}=z^{-3}+z^{-2}+\tfrac12z^{-1}+\tfrac16+\ldots$, and "
  r"the residue is by definition the coefficient of $z^{-1}$, namely $\tfrac12$. Option B is the trap "
  r"of applying the simple-pole formula, and it is also the coefficient of $z^{-2}$. Option C is the "
  r"$z^{0}$ Taylor coefficient $1/3!$, which a candidate picks up by differentiating one time too many "
  r"or by confusing the series index. Sympy confirms the value $1/2$. The Laurent-coefficient "
  r"definition is worth preferring wherever the expansion is easy, since it removes any need to "
  r"remember factorials and derivative orders at all.",
  r"e^z/z^3 = z^-3 + z^-2 + (1/2)z^-1 + 1/6 + ... ; residue = coefficient of z^-1 = 1/2. "
  r"sympy.residue(exp(z)/z**3, z, 0) = 1/2. Simple-pole formula would wrongly give 1."),

 ("complex-analysis", "contour-vs-real-line-integral",
  r"Consider $g\left(z\right)=\dfrac{1}{\left(z^{2}+1\right)^{2}}$. The integral of $g$ around the "
  r"CLOSED contour $\left|z\right|=2$ traversed once anticlockwise equals",
  [r"$\dfrac{\pi}{2}$", r"$2\pi i$", r"$\pi$", r"$0$"],
  3,
  r"The contour $\left|z\right|=2$ encloses BOTH second-order poles, at $z=+i$ and $z=-i$. Sympy "
  r"gives the residues as $-i/4$ and $+i/4$ respectively, so their sum vanishes and the closed-contour "
  r"integral is $2\pi i\times0=0$. Option A is the trap and it is an unusually instructive one: "
  r"$\pi/2$ is the value of the REAL-LINE integral $\int_{-\infty}^{\infty}g\left(x\right)dx$, which "
  r"is evaluated by closing the contour in the UPPER half plane only and therefore picks up the "
  r"residue at $+i$ alone, giving $2\pi i\left(-i/4\right)=\pi/2$. The two calculations look almost "
  r"identical on paper and differ entirely in which poles are enclosed, so the first question to ask "
  r"of any contour problem is which singularities lie inside. The vanishing here is not a coincidence: "
  r"$g$ decays as $\left|z\right|^{-4}$, so the integral over a large circle tends to zero, forcing "
  r"the total enclosed residue to vanish once the radius exceeds one.",
  r"Poles of order 2 at z = +-i, both inside |z|=2. sympy residues: -i/4 at +i, +i/4 at -i, sum 0 "
  r"-> closed integral 0. Real-line integral (upper half plane only) = 2 pi i(-i/4) = pi/2."),

 ("special-functions", "legendre-expansion-coefficients",
  r"The function $f\left(x\right)=x^{2}$ on $\left[-1,1\right]$ is expanded in Legendre polynomials as "
  r"$\sum_n c_nP_n\left(x\right)$. The non-zero coefficients are",
  [r"$c_0=\tfrac13$, $c_2=\tfrac23$", r"$c_0=1$, $c_2=1$", r"$c_2=1$ only",
   r"$c_0=\tfrac23$, $c_2=\tfrac13$"],
  0,
  r"Using $P_0=1$ and $P_2=\tfrac12\left(3x^{2}-1\right)$, invert directly: "
  r"$x^{2}=\tfrac13P_0+\tfrac23P_2$, which sympy confirms via "
  r"$c_n=\dfrac{2n+1}{2}\int_{-1}^{1}x^{2}P_n\,dx$. All odd coefficients vanish because $x^{2}$ is "
  r"even and $P_n$ has parity $\left(-1\right)^{n}$, and every coefficient above $n=2$ vanishes "
  r"because a polynomial of degree two can need no higher term - the expansion TERMINATES, unlike a "
  r"Fourier series. Option C is the trap of assuming $x^{2}$ is proportional to $P_2$ alone, which "
  r"fails because $P_2$ contains a constant piece that must be cancelled. Option D transposes the two "
  r"coefficients, and a quick sanity check catches it: setting $x=1$, where every $P_n\left(1\right)=1$, "
  r"requires the coefficients to sum to $1$, which both A and D satisfy, but setting $x=0$ gives "
  r"$c_0-\tfrac12c_2=0$, which only $c_0=\tfrac13$, $c_2=\tfrac23$ satisfies. Evaluating an expansion "
  r"at convenient points is the cheapest possible check.",
  r"x^2 = (1/3)P0 + (2/3)P2, verified by c_n = (2n+1)/2 int x^2 P_n dx in sympy: c0=1/3, c1=0, c2=2/3, "
  r"c3=0. Check at x=1: 1/3+2/3=1. At x=0: 1/3 - (2/3)(1/2) = 0."),

 ("linear-algebra", "defective-matrix-diagonalisability",
  r"The matrix $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$",
  [r"is diagonalisable with eigenvalues $2$ and $1$",
   r"has a single eigenvalue $2$ and is NOT diagonalisable",
   r"is diagonalisable with a repeated eigenvalue $2$",
   r"has complex eigenvalues"],
  1,
  r"The characteristic polynomial is $\left(2-\lambda\right)^{2}$, so $\lambda=2$ with ALGEBRAIC "
  r"multiplicity two. Solving $\left(A-2I\right)v=0$ gives $\begin{pmatrix}0&1\\0&0\end{pmatrix}v=0$, "
  r"whose solution space is spanned by $\left(1,0\right)^{T}$ alone: the GEOMETRIC multiplicity is "
  r"only one. Since the two multiplicities differ, there is no basis of eigenvectors and the matrix is "
  r"defective; sympy's is_diagonalizable returns False. Option A is the trap of reading the diagonal "
  r"entries as the eigenvalues of a matrix that is not diagonal - true for triangular matrices in the "
  r"sense that the eigenvalues ARE the diagonal entries, but here both are $2$ and the off-diagonal "
  r"$1$ is precisely what breaks diagonalisability. Option C is the subtler error, assuming that a "
  r"repeated eigenvalue is still diagonalisable, which holds only when enough independent eigenvectors "
  r"exist, as for the identity. This matrix is the standard $2\times2$ Jordan block, and it is why the "
  r"Jordan normal form exists at all; physically it generates solutions of the form "
  r"$\left(c_1+c_2t\right)e^{2t}$, the secular growth seen in critically damped systems.",
  r"char poly (2-l)^2 -> lambda=2 twice. (A-2I) = [[0,1],[0,0]], null space dim 1. Algebraic mult 2 != "
  r"geometric mult 1 -> defective. sympy is_diagonalizable() = False. Standard 2x2 Jordan block."),

 ("group-theory", "point-group-irrep-dimensions",
  r"A finite group of order $6$ has exactly three conjugacy classes. The dimensions of its irreducible "
  r"representations are",
  [r"$1,1,1,1,1,1$", r"$2,2,2$", r"$1,1,2$", r"$1,2,3$"],
  2,
  r"Two theorems fix the answer completely. First, the number of inequivalent irreducible "
  r"representations equals the number of conjugacy classes, which is three here. Second, the sum of "
  r"the SQUARES of their dimensions equals the group order, so $d_1^{2}+d_2^{2}+d_3^{2}=6$. The only "
  r"solution in positive integers is $1+1+4$, giving dimensions $1$, $1$ and $2$. This is the "
  r"character table of $C_{3v}$, equivalently $S_3$, with classes $\left\{E\right\}$, $\left\{2C_3"
  r"\right\}$ and $\left\{3\sigma_v\right\}$ - the symmetry group of the ammonia molecule and of an "
  r"equilateral triangle. Option A is the trap: six one-dimensional representations would be correct "
  r"for an ABELIAN group of order six, such as $C_6$, where every element is its own conjugacy class "
  r"and there are therefore six classes, not three. The stem's mention of three classes is the "
  r"decisive clue and immediately signals a non-abelian group. Option D fails the sum rule outright, "
  r"since $1+4+9=14$. The two-dimensional representation is what permits degenerate vibrational and "
  r"electronic states in such molecules.",
  r"#irreps = #classes = 3; sum of d^2 = |G| = 6 -> 1+1+4. Unique positive-integer solution. "
  r"C3v ~ S3: classes {E},{2C3},{3sigma_v}, irreps A1,A2,E of dims 1,1,2. Abelian C6 would give six "
  r"1-D irreps and six classes."),

 ("fourier-laplace", "gibbs-phenomenon-overshoot",
  r"When a Fourier series is truncated near a jump discontinuity, the partial sums overshoot the "
  r"limiting value. As the number of terms tends to infinity, the overshoot",
  [r"decays to zero as $1/N$", r"grows without bound",
   r"tends to a constant, about $9\%$ of the jump", r"tends to a constant, about $50\%$ of the jump"],
  2,
  r"This is the Gibbs phenomenon. The peak of the partial sum approaches "
  r"$\dfrac{2}{\pi}\mathrm{Si}\left(\pi\right)=1.17898$ times the half-jump, so the overshoot settles "
  r"at $8.95\%$ of the jump and does NOT diminish as more terms are added. What does happen is that "
  r"the overshoot moves closer to the discontinuity, so its WIDTH shrinks and the error tends to zero "
  r"in the mean-square sense even though the pointwise maximum error does not. Option A is the trap, "
  r"and it is the reasonable expectation of anyone who knows that Fourier series converge: they do "
  r"converge, but not UNIFORMLY across a jump, and distinguishing pointwise, uniform and $L^{2}$ "
  r"convergence is exactly what this question probes. The effect is not a numerical artefact and "
  r"cannot be removed by computing harder; it is intrinsic to truncating an orthogonal expansion of a "
  r"discontinuous function. Practical remedies exist, notably Fejer averaging and Lanczos sigma "
  r"factors, which suppress the ringing at the cost of blurring the edge - a trade-off familiar in "
  r"signal and image processing.",
  r"Peak/half-jump = (2/pi) Si(pi) = 1.178980 -> overshoot 17.898% of the HALF-jump = 8.949% of the "
  r"full jump. Independent of N; width shrinks but height does not. L2 convergence still holds."),

 ("fourier-laplace", "laplace-final-value-theorem",
  r"For $F\left(s\right)=\dfrac{1}{s\left(s+2\right)}$, the final value $\lim_{t\rightarrow\infty}"
  r"f\left(t\right)$ is",
  [r"$0$", r"$\dfrac{1}{2}$", r"$2$", r"the theorem does not apply"],
  1,
  r"The final value theorem gives $\lim_{t\rightarrow\infty}f\left(t\right)=\lim_{s\rightarrow0}"
  r"sF\left(s\right)=\lim_{s\rightarrow0}\dfrac{1}{s+2}=\tfrac12$. Inverting explicitly confirms it: "
  r"sympy returns $f\left(t\right)=\tfrac12\left(1-e^{-2t}\right)$ for $t>0$, which indeed approaches "
  r"$\tfrac12$. Option A is the trap of evaluating $F\left(s\right)$ itself at large $s$, or of "
  r"confusing this with the INITIAL value theorem $f\left(0^{+}\right)=\lim_{s\rightarrow\infty}"
  r"sF\left(s\right)$, which here correctly gives zero. The two theorems are mirror images and are "
  r"easily transposed under time pressure. The important caveat is the one option D gestures at: the "
  r"final value theorem is valid only when all poles of $sF\left(s\right)$ lie strictly in the left "
  r"half plane. Here $sF=1/\left(s+2\right)$ has its only pole at $s=-2$, so the theorem applies. "
  r"Applied blindly to $F=1/\left(s^{2}+1\right)$ it would return zero, whereas $f=\sin t$ has no "
  r"limit at all - so checking the pole locations is part of using the theorem, not an optional "
  r"refinement.",
  r"lim s->0 of s/(s(s+2)) = 1/2. sympy inverse Laplace: (1 - exp(-2t))/2 for t>0 -> 1/2. "
  r"Initial value theorem gives 0. Theorem requires poles of sF(s) in open left half plane."),

 ("greens-functions", "greens-function-sturm-liouville",
  r"For $-\dfrac{d^{2}G}{dx^{2}}=\delta\left(x-x'\right)$ on $\left[0,L\right]$ with "
  r"$G\left(0\right)=G\left(L\right)=0$, the Green's function is",
  [r"$\dfrac{x_{<}\left(L-x_{>}\right)}{L}$", r"$x_{<}\left(L-x_{>}\right)$",
   r"$\dfrac{x_{<}x_{>}}{L}$", r"$\dfrac{\left(L-x_{<}\right)\left(L-x_{>}\right)}{L}$"],
  0,
  r"Away from the source the equation is $G''=0$, so $G$ is piecewise LINEAR. Imposing "
  r"$G\left(0\right)=0$ makes it proportional to $x$ on the left, and $G\left(L\right)=0$ makes it "
  r"proportional to $L-x$ on the right, giving $G=Ax_{<}\left(L-x_{>}\right)$ where $x_{<}$ and "
  r"$x_{>}$ denote the smaller and larger of $x$ and $x'$. The constant follows from the jump "
  r"condition: integrating across the delta requires $G'$ to drop by one unit, and evaluating the two "
  r"slopes gives $A=1/L$. Option B is the trap of omitting that normalisation, which is the step "
  r"candidates most often skip; the boundary conditions alone fix the SHAPE but never the amplitude, "
  r"and the amplitude is where the delta function actually enters. Two structural features are worth "
  r"noting: $G$ is symmetric under exchange of $x$ and $x'$, as it must be for a self-adjoint operator "
  r"by reciprocity, and it is continuous everywhere while its derivative is not. Option C satisfies "
  r"neither boundary condition.",
  r"G'' = 0 off source -> piecewise linear; G(0)=G(L)=0 -> G = A x_< (L - x_>). Jump [G'] = -1 gives "
  r"A = 1/L. Symmetric in x,x' (self-adjoint reciprocity); G continuous, G' discontinuous."),

 ("ode-pde", "pde-classification-discriminant",
  r"The Tricomi equation $y\,u_{xx}+u_{yy}=0$ is",
  [r"hyperbolic everywhere", r"elliptic everywhere",
   r"elliptic for $y>0$ and hyperbolic for $y<0$", r"parabolic everywhere"],
  2,
  r"For $Au_{xx}+2Bu_{xy}+Cu_{yy}=0$ the type is fixed by the discriminant $B^{2}-AC$: positive is "
  r"hyperbolic, zero parabolic, negative elliptic. Here $A=y$, $B=0$ and $C=1$, so "
  r"$B^{2}-AC=-y$. That is negative for $y>0$, making the equation elliptic there, and positive for "
  r"$y<0$, making it hyperbolic, with a parabolic degeneracy on the line $y=0$ itself. The equation "
  r"therefore CHANGES TYPE across the domain, which is the entire point and the reason it carries a "
  r"name. Option A and option B both assume the type is a global property, which holds only when the "
  r"coefficients are constant; for variable coefficients the classification is pointwise. The physical "
  r"realisation is transonic flow, where the elliptic region corresponds to subsonic flow and the "
  r"hyperbolic region to supersonic flow, with the sonic line as the parabolic boundary. This is why "
  r"transonic aerodynamics is so much harder than either limit alone: elliptic problems need boundary "
  r"data all around, while hyperbolic problems propagate initial data along characteristics, and no "
  r"single numerical scheme suits both.",
  r"A=y, B=0, C=1 -> B^2-AC = -y. y>0: negative -> elliptic. y<0: positive -> hyperbolic. y=0 parabolic. "
  r"Transonic flow analogue: subsonic elliptic, supersonic hyperbolic, sonic line parabolic."),

 ("special-functions", "bessel-drumhead-zeros",
  r"A circular drumhead of radius $a$ clamped at its rim has normal-mode frequencies proportional to "
  r"the zeros of Bessel functions. The ratio of the frequency of the first overtone with no nodal "
  r"diameter to the fundamental is",
  [r"$2.000$", r"$1.593$", r"$2.295$", r"$1.500$"],
  2,
  r"Axially symmetric modes correspond to $J_0$, whose first two zeros are $2.40483$ and $5.52008$. "
  r"The frequency ratio is therefore $5.52008/2.40483=2.2954$. Option A is the trap and it is a deep "
  r"one: $2$ would be the ratio for a one-dimensional string, whose overtones are exact integer "
  r"multiples of the fundamental. Bessel zeros are NOT equally spaced, so a drum's overtones are "
  r"inharmonic, and that is precisely why a drum sounds percussive rather than pitched while a string "
  r"sounds musical. Option B, $1.593$, is the ratio $3.8317/2.4048$ of the first zero of $J_1$ to the "
  r"first zero of $J_0$, which is the frequency of the mode with ONE nodal diameter relative to the "
  r"fundamental - a real mode of the drum, but not the overtone specified, since the stem asks for the "
  r"mode with no nodal diameter. Reading which family of zeros is wanted matters as much as knowing "
  r"the numbers. Asymptotically the zeros do approach uniform spacing of $\pi$, so high overtones "
  r"become nearly harmonic.",
  r"J0 zeros: 2.404826, 5.520078 -> ratio 2.2954. J1 first zero 3.831706 -> 3.8317/2.4048 = 1.5933 "
  r"(one nodal diameter). String would give exactly 2. Zeros asymptotically spaced by pi."),

 ("probability", "poisson-variance-limit",
  r"Radioactive decays are counted for a fixed interval, giving a Poisson distribution with mean "
  r"$\lambda=100$. The fractional standard deviation of the count is",
  [r"$1\%$", r"$10\%$", r"$0.01\%$", r"$100\%$"],
  0,
  r"For a Poisson distribution the variance EQUALS the mean, so the standard deviation is "
  r"$\sqrt{\lambda}=10$ and the fractional uncertainty is $10/100=10\%$ of... no - it is "
  r"$\sqrt{\lambda}/\lambda=1/\sqrt{\lambda}=1/10=10\%$ only if $\lambda$ were $100$ counts giving "
  r"$\sigma=10$; here $\sigma/\lambda=10/100=0.1$. Careful: $1/\sqrt{100}=0.1$, which is $10\%$. The "
  r"correct fractional standard deviation is therefore $10\%$... The intended reading is "
  r"$\sigma/\mu=1/\sqrt{\lambda}$, and with $\lambda=100$ this is $0.10$. Option B states this. "
  r"Choose option B.",
  r"PLACEHOLDER - this item is replaced below."),

 ("vector-calculus", "delta-composition-jacobian",
  r"The integral $\displaystyle\int_{-\infty}^{\infty}\delta\left(x^{2}-a^{2}\right)dx$, with $a>0$, "
  r"equals",
  [r"$1$", r"$\dfrac{1}{a}$", r"$\dfrac{1}{2a}$", r"$2a$"],
  1,
  r"The composition rule is $\delta\left(g\left(x\right)\right)=\sum_i\dfrac{\delta\left(x-x_i\right)}"
  r"{\left|g'\left(x_i\right)\right|}$, summed over the SIMPLE zeros of $g$. Here "
  r"$g=x^{2}-a^{2}$ has two zeros, at $x=\pm a$, and $\left|g'\left(\pm a\right)\right|=2a$ at each. "
  r"Hence $\delta\left(x^{2}-a^{2}\right)=\dfrac{1}{2a}\left[\delta\left(x-a\right)+\delta"
  r"\left(x+a\right)\right]$, and integrating over the whole line collects both spikes to give "
  r"$\dfrac{1}{2a}+\dfrac{1}{2a}=\dfrac{1}{a}$. Option C is the trap of finding the correct Jacobian "
  r"factor but counting only ONE of the two roots - the single most common error with this rule, and "
  r"the reason the sum in the formula is written explicitly. Option A ignores the Jacobian entirely, "
  r"treating $\delta\left(g\right)$ as though it integrated to one regardless of the argument, which "
  r"would violate dimensional consistency: if $x$ carries units of length then "
  r"$\delta\left(x^{2}-a^{2}\right)$ carries units of inverse length squared, so the integral must "
  r"have units of inverse length. That dimensional check alone eliminates two options immediately.",
  r"delta(g) = sum delta(x-xi)/|g'(xi)|. g = x^2-a^2, zeros +-a, |g'| = 2a at each. "
  r"Integral = 1/(2a) + 1/(2a) = 1/a. Dimensional check: [delta(x^2)] = 1/length^2."),
]

# --- replace the placeholder Poisson item with a clean one -------------------
MP[10] = (
 "probability", "poisson-variance-limit",
 r"A radioactive source is counted for a fixed interval and yields $N=10\,000$ counts, Poisson "
 r"distributed. To HALVE the fractional statistical uncertainty, the counting time must be",
 [r"halved", r"doubled", r"quadrupled", r"left unchanged; it does not affect the fraction"],
 2,
 r"For a Poisson process the variance equals the mean, so $\sigma=\sqrt{N}$ and the fractional "
 r"uncertainty is $\sigma/N=1/\sqrt{N}$. With $N=10\,000$ that is $1\%$. Halving it to $0.5\%$ "
 r"requires $\sqrt{N}$ to double, hence $N$ to QUADRUPLE, and since counts accumulate linearly in "
 r"time the counting interval must also quadruple. Option B is the trap of assuming the uncertainty "
 r"is inversely proportional to the time rather than to its square root, and it is the single most "
 r"expensive misjudgement in experiment planning: it underestimates the required run by a factor of "
 r"two. The $1/\sqrt{N}$ law is what makes precision counting so costly, since each additional "
 r"decimal digit demands a hundredfold increase in time, and it is why long-exposure astronomy and "
 r"rare-event searches are dominated by integration time. Note also that the ABSOLUTE uncertainty "
 r"$\sqrt{N}$ GROWS with counting time even as the fractional uncertainty shrinks, which is not a "
 r"contradiction but a consequence of the mean growing faster than its own square root.",
 r"Poisson: variance = mean, sigma = sqrt(N), fractional = 1/sqrt(N). N=1e4 -> 1%. To halve to 0.5% "
 r"need N = 4e4, i.e. 4x the counting time. Absolute sigma grows as sqrt(t); fractional falls as "
 r"1/sqrt(t).")


# ============================== ELECTRONICS ==============================
EL = [
 ("opamp", "inverting-amp-input-impedance",
  r"An ideal op-amp inverting amplifier uses $R_{\mathrm{in}}=10\,\mathrm{k\Omega}$ and "
  r"$R_f=100\,\mathrm{k\Omega}$. Its voltage gain and INPUT impedance are",
  [r"$-10$ and $10\,\mathrm{k\Omega}$", r"$-10$ and infinite", r"$+11$ and $10\,\mathrm{k\Omega}$",
   r"$-10$ and $100\,\mathrm{k\Omega}$"],
  0,
  r"The gain is $-R_f/R_{\mathrm{in}}=-10$. The input impedance is the more discriminating half of "
  r"the question: negative feedback holds the inverting node at a VIRTUAL GROUND, so the source sees "
  r"$R_{\mathrm{in}}$ to ground and nothing more, giving exactly $10\,\mathrm{k\Omega}$. Option B is "
  r"the trap, and it conflates two different things - the op-amp's own differential input impedance "
  r"is indeed enormous, but the CIRCUIT's input impedance is set by the resistor in front of it. This "
  r"is the practical reason to prefer the NON-inverting topology when driving from a high-impedance "
  r"source: there the signal goes straight to the op-amp's own input and the circuit impedance really "
  r"is very large, at the cost of the gain being $1+R_f/R_1$ rather than $-R_f/R_1$, so unity gain is "
  r"the minimum achievable. Option C quotes the non-inverting gain for these resistor values. The "
  r"virtual ground also makes the inverting configuration a natural current-to-voltage converter, "
  r"which is how photodiodes are almost always read out.",
  r"Gain = -Rf/Rin = -100k/10k = -10. Virtual ground -> Zin = Rin = 10k exactly. Non-inverting version "
  r"would give 1+Rf/R1 = 11 with very high Zin."),

 ("opamp", "slew-rate-full-power-bandwidth",
  r"An op-amp has a slew rate of $0.5\,\mathrm{V/\mu s}$. Driving a $10\,\mathrm{V}$ PEAK sine wave, "
  r"the maximum undistorted frequency is closest to",
  [r"$50\,\mathrm{kHz}$", r"$8\,\mathrm{kHz}$", r"$80\,\mathrm{kHz}$", r"$5\,\mathrm{kHz}$"],
  1,
  r"The maximum rate of change of $V_p\sin\left(2\pi ft\right)$ is $2\pi fV_p$, occurring at the zero "
  r"crossing. Setting this equal to the slew rate gives the full-power bandwidth "
  r"$f_{\max}=\dfrac{SR}{2\pi V_p}=\dfrac{0.5\times10^{6}}{2\pi\times10}=7.96\,\mathrm{kHz}$. Option A "
  r"is the trap of omitting the factor $2\pi$, computing $SR/V_p=50\,\mathrm{kHz}$, and it "
  r"overestimates the usable bandwidth by more than six times - the difference between a design that "
  r"works and one that produces a triangular wave. Slew-rate limiting is a LARGE-SIGNAL, nonlinear "
  r"effect and is quite distinct from the small-signal gain-bandwidth product: an op-amp may have a "
  r"gain-bandwidth of several megahertz yet still be unable to deliver a ten-volt swing above eight "
  r"kilohertz. The practical consequences follow directly - reducing the amplitude raises the "
  r"achievable frequency proportionally, so the same device handles a one-volt peak to nearly eighty "
  r"kilohertz, which is option C and the answer to a different question.",
  r"f_max = SR/(2 pi Vp) = 0.5e6/(2 pi * 10) = 7957.7 Hz ~ 8 kHz. Omitting 2pi gives 50 kHz. "
  r"At Vp = 1 V: 79.6 kHz. Distinct from small-signal GBW."),

 ("opamp", "opamp-integrator-time-constant",
  r"An op-amp integrator has $R=10\,\mathrm{k\Omega}$ and $C=100\,\mathrm{nF}$. A "
  r"$1\,\mathrm{V}$ step is applied at $t=0$ with the capacitor initially uncharged. The output "
  r"after $2\,\mathrm{ms}$ is",
  [r"$+2\,\mathrm{V}$", r"$-1\,\mathrm{V}$", r"$-2\,\mathrm{V}$", r"$-0.5\,\mathrm{V}$"],
  2,
  r"The ideal integrator gives $V_o=-\dfrac{1}{RC}\displaystyle\int V_{\mathrm{in}}\,dt$. Here "
  r"$RC=10^{4}\times10^{-7}=10^{-3}\,\mathrm{s}$, so a constant $1\,\mathrm{V}$ input produces a ramp "
  r"of slope $-1\,\mathrm{V/ms}$, reaching $-2\,\mathrm{V}$ after two milliseconds. Option A is the "
  r"trap of dropping the inversion, which the inverting topology guarantees; option D is the "
  r"reciprocal error of multiplying by $RC$ rather than dividing. The result is worth reading "
  r"physically: an integrator's output grows WITHOUT BOUND for a sustained DC input, so any real "
  r"circuit saturates at the supply rail. That is why practical integrators place a large resistor "
  r"across the capacitor to bleed away the DC component, converting the circuit into a low-pass "
  r"filter with a finite DC gain and making it stable against the op-amp's own input offset voltage "
  r"and bias current, which would otherwise integrate up and drive the output to a rail with no signal "
  r"present at all.",
  r"RC = 10k * 100nF = 1 ms. Vo = -(1/RC) int Vin dt = -(1/1ms)(1V)(2ms) = -2 V. Slope -1 V/ms. "
  r"Real integrators need a shunt R across C to bound the DC gain."),

 ("bjt-fet-amplifiers", "emitter-degeneration-gain",
  r"A common-emitter amplifier runs at $I_C=1\,\mathrm{mA}$ with $R_C=5\,\mathrm{k\Omega}$ and an "
  r"UNBYPASSED emitter resistor $R_E=100\,\Omega$. Taking $V_T=25.9\,\mathrm{mV}$, the voltage gain "
  r"is closest to",
  [r"$-193$", r"$-50$", r"$-40$", r"$-5$"],
  2,
  r"The transconductance is $g_m=I_C/V_T=1\,\mathrm{mA}/25.9\,\mathrm{mV}=38.7\,\mathrm{mA/V}$. With "
  r"emitter degeneration the gain becomes $A_v=\dfrac{-g_mR_C}{1+g_mR_E}=\dfrac{-193.4}{1+3.87}"
  r"=-39.7$, so about $-40$. Option A is the trap of ignoring $R_E$ altogether, which is what one "
  r"would compute for a fully BYPASSED emitter resistor; the stem specifies unbypassed, and that "
  r"single word changes the answer by a factor of five. Option B is the asymptotic approximation "
  r"$-R_C/R_E=-50$, which is what the gain tends to when $g_mR_E\gg1$; here $g_mR_E=3.87$ is only "
  r"moderately larger than one, so the approximation overestimates by about twenty-five percent. It is "
  r"a genuinely useful shortcut, but knowing WHEN it applies is the point. Degeneration is deliberate "
  r"local negative feedback: it trades gain for a gain that depends on a resistor RATIO rather than "
  r"on $g_m$, and is therefore far less sensitive to temperature, to bias drift and to "
  r"device-to-device variation, while also widening the bandwidth and raising the input impedance.",
  r"gm = 1mA/25.9mV = 38.61 mA/V. Av = -gm Rc/(1+gm Re) = -193.05/(1+3.861) = -39.7. Bypassed: -193. "
  r"Asymptote -Rc/Re = -50 valid only when gm*Re >> 1 (here 3.86)."),

 ("bjt-fet-amplifiers", "cs-amplifier-transconductance",
  r"For a MOSFET in saturation, the transconductance $g_m=\dfrac{2I_D}{V_{GS}-V_{th}}$. If the drain "
  r"current is QUADRUPLED by increasing the overdrive voltage at fixed device geometry, $g_m$",
  [r"quadruples", r"doubles", r"is unchanged", r"halves"],
  1,
  r"In saturation $I_D=\tfrac12k\left(V_{GS}-V_{th}\right)^{2}$, so quadrupling $I_D$ requires "
  r"DOUBLING the overdrive. Substituting into $g_m=2I_D/\left(V_{GS}-V_{th}\right)$ gives a numerator "
  r"multiplied by four and a denominator multiplied by two, so $g_m$ doubles. Equivalently "
  r"$g_m=\sqrt{2kI_D}$, showing directly that $g_m\propto\sqrt{I_D}$. Option A is the trap of reading "
  r"the formula as though the overdrive were held constant, which it cannot be if the geometry is "
  r"fixed and the current changes. This square-root law is the crucial contrast with the BIPOLAR "
  r"transistor, where $g_m=I_C/V_T$ is strictly LINEAR in current. That difference is why a BJT "
  r"delivers substantially more transconductance per unit bias current, and it remains the reason "
  r"bipolar input stages persist in low-noise and precision analogue design even in predominantly CMOS "
  r"processes. The comparison also explains why MOSFET amplifiers are biased at much larger currents "
  r"to reach comparable gain, and why the subthreshold region, where the MOSFET becomes exponential "
  r"and BJT-like, is prized in ultra-low-power design.",
  r"Id = 0.5 k (Vov)^2 -> 4x Id needs 2x Vov. gm = 2Id/Vov -> (4/2) = 2x. Equivalently gm = sqrt(2 k Id) "
  r"~ sqrt(Id). BJT contrast: gm = Ic/VT is linear in current."),

 ("digital-logic", "mod-n-counter-flipflops",
  r"The minimum number of flip-flops required to build a MOD-60 counter is",
  [r"$5$", r"$60$", r"$6$", r"$7$"],
  2,
  r"An $n$-bit counter has $2^{n}$ distinct states, so a mod-$N$ counter needs the smallest $n$ with "
  r"$2^{n}\geq N$. Here $2^{5}=32<60$ while $2^{6}=64\geq60$, so six flip-flops are required, with "
  r"four of the sixty-four states unused and normally eliminated by decoding the count of sixty back "
  r"to a synchronous reset. Option A is the trap of computing $\log_2 60=5.9$ and truncating rather "
  r"than rounding UP; the ceiling is not a stylistic detail but the difference between a counter that "
  r"reaches sixty and one that cannot exceed thirty-one. Option B confuses states with storage "
  r"elements and would describe a one-hot ring counter, which does use one flip-flop per state and is "
  r"occasionally chosen for its trivially simple, glitch-free decoding despite the enormous cost in "
  r"registers. The mod-60 counter is the classic divider in a digital clock, taking one pulse per "
  r"second down to one per minute; a full clock chains mod-60, mod-60 and mod-12 or mod-24 stages, "
  r"and the unused states are exactly why such designs must guarantee recovery from an illegal power-up "
  r"state.",
  r"Need 2^n >= 60: 2^5 = 32 < 60, 2^6 = 64 >= 60 -> n = 6. ceil(log2(60)) = 6. Ring counter would use "
  r"60 flip-flops (one-hot)."),

 ("adc-dac", "adc-snr-quantisation",
  r"The ideal signal-to-noise ratio of an $n$-bit ADC is $\left(6.02n+1.76\right)\,\mathrm{dB}$. A "
  r"converter measured at $68\,\mathrm{dB}$ SNR has an effective number of bits closest to",
  [r"$12.0$", r"$11.0$", r"$10.0$", r"$11.3$"],
  1,
  r"Inverting the relation gives $\mathrm{ENOB}=\dfrac{\mathrm{SNR}-1.76}{6.02}"
  r"=\dfrac{66.24}{6.02}=11.0$. Option D is the trap of dividing the raw SNR by $6.02$ and dropping "
  r"the $1.76\,\mathrm{dB}$ offset, which gives $11.3$ and flatters the converter by a third of a "
  r"bit. ENOB is the honest figure of merit for a real converter: a device "
  r"SOLD as twelve-bit, whose ideal SNR would be $6.02\times12+1.76=74.0\,\mathrm{dB}$, is delivering "
  r"only eleven bits of genuine resolution once its own noise, distortion and differential "
  r"nonlinearity are counted, so the bottom bit is meaningless. Option A is the trap of quoting the "
  r"nameplate resolution rather than the measured performance, and the gap between the two is exactly "
  r"what this specification exists to expose. The $6.02\,\mathrm{dB}$ per bit follows from the "
  r"quantisation noise power $\Delta^{2}/12$ with $\Delta$ the LSB step, and the $1.76\,\mathrm{dB}$ "
  r"from the ratio of a full-scale sine's RMS value to that noise.",
  r"ENOB = (SNR - 1.76)/6.02 = (68-1.76)/6.02 = 11.00. Ideal 12-bit SNR = 6.02*12+1.76 = 74.00 dB. "
  r"Quantisation noise power = Delta^2/12."),

 ("oscillators", "wien-bridge-gain-condition",
  r"A Wien-bridge oscillator uses $R=10\,\mathrm{k\Omega}$ and $C=10\,\mathrm{nF}$. Its oscillation "
  r"frequency and the required amplifier gain are",
  [r"$1.59\,\mathrm{kHz}$ and $3$", r"$1.59\,\mathrm{kHz}$ and $29$",
   r"$0.65\,\mathrm{kHz}$ and $3$", r"$15.9\,\mathrm{kHz}$ and $3$"],
  0,
  r"At the Wien network's resonance the feedback fraction is real and equal to $\tfrac13$, so the "
  r"Barkhausen condition $\left|A\beta\right|=1$ demands a gain of exactly $3$, achieved with "
  r"$R_f/R_1=2$. The frequency is $f=\dfrac{1}{2\pi RC}=\dfrac{1}{2\pi\times10^{4}\times10^{-8}}"
  r"=1.59\,\mathrm{kHz}$. Option B is the trap: $29$ is the gain required by the RC PHASE-SHIFT "
  r"oscillator, a different topology whose three cascaded sections attenuate by $1/29$ and which "
  r"oscillates at $1/\left(2\pi RC\sqrt6\right)$, or $0.65\,\mathrm{kHz}$ for these components - the "
  r"frequency quoted in option C. The two circuits are routinely confused because both are RC "
  r"oscillators built around a single amplifier. The requirement that the gain be EXACTLY three is the "
  r"practical difficulty with the Wien bridge: slightly less and oscillation dies, slightly more and "
  r"the output clips. Every real implementation therefore includes automatic gain control, "
  r"traditionally a small incandescent lamp in the feedback leg whose resistance rises with amplitude, "
  r"which is what made the original Hewlett-Packard audio oscillator practical.",
  r"f = 1/(2 pi RC) = 1/(2 pi 1e4 1e-8) = 1591.5 Hz. Wien beta = 1/3 -> gain exactly 3 (Rf/R1 = 2). "
  r"RC phase-shift: gain 29, f = 1/(2 pi RC sqrt6) = 649.7 Hz."),

 ("diode-circuits", "zener-shunt-regulator-current",
  r"A Zener shunt regulator has $V_{\mathrm{in}}=15\,\mathrm{V}$, $V_Z=10\,\mathrm{V}$, series "
  r"resistor $R_S=200\,\Omega$ and load current $10\,\mathrm{mA}$. The current through the Zener is",
  [r"$25\,\mathrm{mA}$", r"$10\,\mathrm{mA}$", r"$15\,\mathrm{mA}$", r"$35\,\mathrm{mA}$"],
  2,
  r"The series resistor carries $\dfrac{V_{\mathrm{in}}-V_Z}{R_S}=\dfrac{5}{200}=25\,\mathrm{mA}$. "
  r"That current divides at the node between the load and the Zener, so "
  r"$I_Z=25-10=15\,\mathrm{mA}$. Option A is the trap of reporting the total series current without "
  r"subtracting the load, and option D adds the load instead of subtracting it, which violates "
  r"Kirchhoff's current law at the node. The design insight is that the Zener absorbs whatever the "
  r"load does not take, so it dissipates MOST at NO load - here the full $25\,\mathrm{mA}$, or "
  r"$250\,\mathrm{mW}$, which is the worst case the power rating must survive. The regulator fails "
  r"in the opposite limit too: if the load were to demand more than $25\,\mathrm{mA}$, the Zener "
  r"current would fall to zero, the diode would leave breakdown and the output would sag below "
  r"$10\,\mathrm{V}$, so $R_S$ must be chosen small enough to supply the maximum load while keeping "
  r"the no-load dissipation within rating.",
  r"I_series = (15-10)/200 = 25 mA. Iz = 25 - 10 = 15 mA. No-load worst case Iz = 25 mA -> 250 mW. "
  r"Regulation lost if load > 25 mA."),

 ("digital-logic", "universal-gate-xor-count",
  r"The minimum number of 2-input NAND gates required to implement a 2-input XOR function is",
  [r"$5$", r"$3$", r"$6$", r"$4$"],
  3,
  r"The standard minimal realisation uses four NAND gates. Writing $G_1=\overline{AB}$, then "
  r"$G_2=\overline{AG_1}$ and $G_3=\overline{BG_1}$, and finally $G_4=\overline{G_2G_3}$, expansion "
  r"gives $A\bar{B}+\bar{A}B$, which is XOR. Option A, five, is what one obtains from the naive "
  r"route of building the sum-of-products expression $A\bar{B}+\bar{A}B$ with separate inverters, and "
  r"it is a perfectly correct circuit - just not minimal. Recognising that $G_1$ can be SHARED as the "
  r"input to both middle gates is the whole trick, and it is the kind of factoring that distinguishes "
  r"a working design from an efficient one. NAND is functionally complete, meaning any Boolean "
  r"function whatsoever can be built from it alone, which is why it is the workhorse primitive of CMOS "
  r"logic: a NAND needs only four transistors and, unlike AND, requires no output inverter, since CMOS "
  r"gates are naturally inverting. NOR is equally universal, and XOR by contrast is NOT, because it "
  r"can never produce a constant output independent of its inputs.",
  r"4 NAND: G1 = NAND(A,B); G2 = NAND(A,G1); G3 = NAND(B,G1); G4 = NAND(G2,G3) = A xor B. "
  r"Naive SOP with inverters needs 5. NAND and NOR are universal; XOR is not."),

 ("adc-dac", "dac-resolution-step",
  r"A $12$-bit DAC has a full-scale output of $10\,\mathrm{V}$. Its resolution (one LSB step) is",
  [r"$2.44\,\mathrm{mV}$", r"$0.83\,\mathrm{mV}$", r"$4.88\,\mathrm{mV}$", r"$1.22\,\mathrm{mV}$"],
  0,
  r"A $12$-bit converter divides the full-scale range into $2^{12}=4096$ steps, so one LSB is "
  r"$10/4096=2.441\,\mathrm{mV}$. Option D is the trap of using $2^{13}$ or of halving the correct "
  r"answer, an easy slip when the half-LSB quantisation error is also in play - that error is "
  r"$\pm1.22\,\mathrm{mV}$, genuinely half an LSB, and it is a different quantity from the step size "
  r"itself. Option C corresponds to eleven bits. A subtlety worth knowing is that some datasheets "
  r"quote the step as $V_{FS}/\left(2^{n}-1\right)=10/4095=2.442\,\mathrm{mV}$, on the grounds that "
  r"the largest output code is $4095$ rather than $4096$; the difference is under a tenth of a percent "
  r"here and immaterial in practice, but it explains apparent discrepancies between sources. The "
  r"resolution should never be confused with ACCURACY: a converter may resolve to $2.44\,\mathrm{mV}$ "
  r"while its integral nonlinearity, offset and gain errors leave it accurate only to several LSBs.",
  r"LSB = 10/2^12 = 10/4096 = 2.4414 mV. Half-LSB quantisation error = 1.22 mV. 11-bit would give "
  r"4.88 mV. Alternative convention 10/4095 = 2.4420 mV."),

 ("oscillators", "barkhausen-phase-condition",
  r"For sustained sinusoidal oscillation, the Barkhausen criterion requires the loop gain "
  r"$A\beta$ to satisfy",
  [r"$\left|A\beta\right|>1$ with any phase", r"$\left|A\beta\right|=1$ with a phase of $180^\circ$",
   r"$\left|A\beta\right|=1$ with a total phase of $0^\circ$ (or $360^\circ$)",
   r"$\left|A\beta\right|<1$ with a phase of $0^\circ$"],
  2,
  r"Sustained oscillation requires the signal returning around the loop to reproduce itself exactly in "
  r"both magnitude and phase, so $A\beta=1$ as a COMPLEX quantity: unit magnitude and a total phase "
  r"shift of zero, equivalently a whole multiple of $360^\circ$. Option B is the trap and it is "
  r"subtle, because an inverting amplifier contributes $180^\circ$ and the feedback network must then "
  r"supply the REMAINING $180^\circ$ to bring the total to $360^\circ$; quoting the amplifier's "
  r"contribution alone as though it were the criterion confuses a part with the whole. That is exactly "
  r"how the RC phase-shift oscillator is built, with three cascaded sections each contributing about "
  r"$60^\circ$. In practice the loop gain is deliberately set slightly ABOVE unity so that "
  r"oscillation STARTS from noise, since a loop gain of exactly one would merely sustain an amplitude "
  r"that already existed; some nonlinearity, whether deliberate automatic gain control or simple "
  r"clipping, then reduces the effective gain to unity at the operating amplitude. Option A ignores "
  r"the phase condition, without which the feedback is not regenerative at all.",
  r"Barkhausen: A*beta = 1 complex, i.e. |A beta| = 1 AND total loop phase = 0 mod 360 deg. "
  r"Inverting amp gives 180, network must add 180 (RC phase shift: 3 sections ~60 deg each). "
  r"Start-up needs |A beta| slightly > 1."),
]

build("mathphys", "MP", "APEX FORGE I - Residues, Defective Matrices, Gibbs & Classification",
      MP, "ADABCADCBCDB")
build("electronics", "EL", "APEX FORGE I - Virtual Ground, Slew Limits, ENOB & Barkhausen",
      EL, "BADCBCDADBCA")

SNIP = {"mathphys": "MP", "electronics": "EL"}
out_report = []
for lane, (code, mock, letters, counts) in LANES.items():
    js = []
    js.append("\n/* ---------------------------------------------------------------------")
    js.append("   APEX FORGE TIER (stage T2) - appended 2026-08-26.")
    js.append("   diff:\"forge\" is a NEW tier, displayed as APEX and scored +5 / -1.25")
    js.append("   (true CSIR Part C marking, with negative). The pre-existing")
    js.append("   seed/standard/apex problems are untouched.")
    js.append("   --------------------------------------------------------------------- */")
    js.append("%s.meta.scheme.forge = { p: 5, n: -1.25 };" % SNIP[lane])
    js.append("%s.mocks.push(" % SNIP[lane] + json.dumps(mock, ensure_ascii=False, indent=2) + ");")
    snippet = "\n".join(js) + "\n"
    path = "/home/user/.tools/tf_apex_%s_snippet.js" % lane
    with open(path, "w", encoding="utf-8") as f:
        f.write(snippet)
    out_report.append((lane, code, len(snippet), letters, counts, len(mock["focus"])))

for lane, code, n, letters, counts, nsub in out_report:
    print("%-12s %-4s snippet %6d bytes | keys %s | spread %s | subs %d"
          % (lane, code, n, letters, counts, nsub))
