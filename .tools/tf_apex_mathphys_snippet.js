
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
MP.meta.scheme.forge = { p: 5, n: -1.25 };
MP.mocks.push({
  "id": "TF-MP-A1",
  "lane": "mathphys",
  "title": "APEX FORGE I - Residues, Defective Matrices, Gibbs & Classification",
  "focus": [
    "complex-analysis",
    "fourier-laplace",
    "greens-functions",
    "group-theory",
    "linear-algebra",
    "ode-pde",
    "probability",
    "special-functions",
    "vector-calculus"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-MP-A1-Q01",
      "sub": "complex-analysis",
      "concept": "residue-higher-order-pole",
      "diff": "forge",
      "q": "The residue of $f\\left(z\\right)=\\dfrac{e^{z}}{z^{3}}$ at $z=0$ is",
      "o": [
        "$\\dfrac{1}{2}$",
        "$1$",
        "$\\dfrac{1}{6}$",
        "$e$"
      ],
      "a": 0,
      "sol": "The pole is of order three, so the residue is NOT simply $\\lim zf\\left(z\\right)$; that formula applies only to a simple pole. The correct expression is $\\mathrm{Res}=\\dfrac{1}{\\left(m-1\\right)!}\\lim_{z\\rightarrow0}\\dfrac{d^{m-1}}{dz^{m-1}}\\left[z^{m}f\\left(z\\right)\\right]$ with $m=3$, giving $\\tfrac12\\lim\\dfrac{d^{2}}{dz^{2}}e^{z}=\\tfrac12$. The faster route is to read the residue straight off the Laurent series: $e^{z}/z^{3}=z^{-3}+z^{-2}+\\tfrac12z^{-1}+\\tfrac16+\\ldots$, and the residue is by definition the coefficient of $z^{-1}$, namely $\\tfrac12$. Option B is the trap of applying the simple-pole formula, and it is also the coefficient of $z^{-2}$. Option C is the $z^{0}$ Taylor coefficient $1/3!$, which a candidate picks up by differentiating one time too many or by confusing the series index. Sympy confirms the value $1/2$. The Laurent-coefficient definition is worth preferring wherever the expansion is easy, since it removes any need to remember factorials and derivative orders at all.",
      "vfy": "e^z/z^3 = z^-3 + z^-2 + (1/2)z^-1 + 1/6 + ... ; residue = coefficient of z^-1 = 1/2. sympy.residue(exp(z)/z**3, z, 0) = 1/2. Simple-pole formula would wrongly give 1."
    },
    {
      "id": "TF-MP-A1-Q02",
      "sub": "complex-analysis",
      "concept": "contour-vs-real-line-integral",
      "diff": "forge",
      "q": "Consider $g\\left(z\\right)=\\dfrac{1}{\\left(z^{2}+1\\right)^{2}}$. The integral of $g$ around the CLOSED contour $\\left|z\\right|=2$ traversed once anticlockwise equals",
      "o": [
        "$\\dfrac{\\pi}{2}$",
        "$2\\pi i$",
        "$\\pi$",
        "$0$"
      ],
      "a": 3,
      "sol": "The contour $\\left|z\\right|=2$ encloses BOTH second-order poles, at $z=+i$ and $z=-i$. Sympy gives the residues as $-i/4$ and $+i/4$ respectively, so their sum vanishes and the closed-contour integral is $2\\pi i\\times0=0$. Option A is the trap and it is an unusually instructive one: $\\pi/2$ is the value of the REAL-LINE integral $\\int_{-\\infty}^{\\infty}g\\left(x\\right)dx$, which is evaluated by closing the contour in the UPPER half plane only and therefore picks up the residue at $+i$ alone, giving $2\\pi i\\left(-i/4\\right)=\\pi/2$. The two calculations look almost identical on paper and differ entirely in which poles are enclosed, so the first question to ask of any contour problem is which singularities lie inside. The vanishing here is not a coincidence: $g$ decays as $\\left|z\\right|^{-4}$, so the integral over a large circle tends to zero, forcing the total enclosed residue to vanish once the radius exceeds one.",
      "vfy": "Poles of order 2 at z = +-i, both inside |z|=2. sympy residues: -i/4 at +i, +i/4 at -i, sum 0 -> closed integral 0. Real-line integral (upper half plane only) = 2 pi i(-i/4) = pi/2."
    },
    {
      "id": "TF-MP-A1-Q03",
      "sub": "special-functions",
      "concept": "legendre-expansion-coefficients",
      "diff": "forge",
      "q": "The function $f\\left(x\\right)=x^{2}$ on $\\left[-1,1\\right]$ is expanded in Legendre polynomials as $\\sum_n c_nP_n\\left(x\\right)$. The non-zero coefficients are",
      "o": [
        "$c_0=\\tfrac13$, $c_2=\\tfrac23$",
        "$c_0=1$, $c_2=1$",
        "$c_2=1$ only",
        "$c_0=\\tfrac23$, $c_2=\\tfrac13$"
      ],
      "a": 0,
      "sol": "Using $P_0=1$ and $P_2=\\tfrac12\\left(3x^{2}-1\\right)$, invert directly: $x^{2}=\\tfrac13P_0+\\tfrac23P_2$, which sympy confirms via $c_n=\\dfrac{2n+1}{2}\\int_{-1}^{1}x^{2}P_n\\,dx$. All odd coefficients vanish because $x^{2}$ is even and $P_n$ has parity $\\left(-1\\right)^{n}$, and every coefficient above $n=2$ vanishes because a polynomial of degree two can need no higher term - the expansion TERMINATES, unlike a Fourier series. Option C is the trap of assuming $x^{2}$ is proportional to $P_2$ alone, which fails because $P_2$ contains a constant piece that must be cancelled. Option D transposes the two coefficients, and a quick sanity check catches it: setting $x=1$, where every $P_n\\left(1\\right)=1$, requires the coefficients to sum to $1$, which both A and D satisfy, but setting $x=0$ gives $c_0-\\tfrac12c_2=0$, which only $c_0=\\tfrac13$, $c_2=\\tfrac23$ satisfies. Evaluating an expansion at convenient points is the cheapest possible check.",
      "vfy": "x^2 = (1/3)P0 + (2/3)P2, verified by c_n = (2n+1)/2 int x^2 P_n dx in sympy: c0=1/3, c1=0, c2=2/3, c3=0. Check at x=1: 1/3+2/3=1. At x=0: 1/3 - (2/3)(1/2) = 0."
    },
    {
      "id": "TF-MP-A1-Q04",
      "sub": "linear-algebra",
      "concept": "defective-matrix-diagonalisability",
      "diff": "forge",
      "q": "The matrix $A=\\begin{pmatrix}2&1\\\\0&2\\end{pmatrix}$",
      "o": [
        "is diagonalisable with eigenvalues $2$ and $1$",
        "has a single eigenvalue $2$ and is NOT diagonalisable",
        "is diagonalisable with a repeated eigenvalue $2$",
        "has complex eigenvalues"
      ],
      "a": 1,
      "sol": "The characteristic polynomial is $\\left(2-\\lambda\\right)^{2}$, so $\\lambda=2$ with ALGEBRAIC multiplicity two. Solving $\\left(A-2I\\right)v=0$ gives $\\begin{pmatrix}0&1\\\\0&0\\end{pmatrix}v=0$, whose solution space is spanned by $\\left(1,0\\right)^{T}$ alone: the GEOMETRIC multiplicity is only one. Since the two multiplicities differ, there is no basis of eigenvectors and the matrix is defective; sympy's is_diagonalizable returns False. Option A is the trap of reading the diagonal entries as the eigenvalues of a matrix that is not diagonal - true for triangular matrices in the sense that the eigenvalues ARE the diagonal entries, but here both are $2$ and the off-diagonal $1$ is precisely what breaks diagonalisability. Option C is the subtler error, assuming that a repeated eigenvalue is still diagonalisable, which holds only when enough independent eigenvectors exist, as for the identity. This matrix is the standard $2\\times2$ Jordan block, and it is why the Jordan normal form exists at all; physically it generates solutions of the form $\\left(c_1+c_2t\\right)e^{2t}$, the secular growth seen in critically damped systems.",
      "vfy": "char poly (2-l)^2 -> lambda=2 twice. (A-2I) = [[0,1],[0,0]], null space dim 1. Algebraic mult 2 != geometric mult 1 -> defective. sympy is_diagonalizable() = False. Standard 2x2 Jordan block."
    },
    {
      "id": "TF-MP-A1-Q05",
      "sub": "group-theory",
      "concept": "point-group-irrep-dimensions",
      "diff": "forge",
      "q": "A finite group of order $6$ has exactly three conjugacy classes. The dimensions of its irreducible representations are",
      "o": [
        "$1,1,1,1,1,1$",
        "$2,2,2$",
        "$1,1,2$",
        "$1,2,3$"
      ],
      "a": 2,
      "sol": "Two theorems fix the answer completely. First, the number of inequivalent irreducible representations equals the number of conjugacy classes, which is three here. Second, the sum of the SQUARES of their dimensions equals the group order, so $d_1^{2}+d_2^{2}+d_3^{2}=6$. The only solution in positive integers is $1+1+4$, giving dimensions $1$, $1$ and $2$. This is the character table of $C_{3v}$, equivalently $S_3$, with classes $\\left\\{E\\right\\}$, $\\left\\{2C_3\\right\\}$ and $\\left\\{3\\sigma_v\\right\\}$ - the symmetry group of the ammonia molecule and of an equilateral triangle. Option A is the trap: six one-dimensional representations would be correct for an ABELIAN group of order six, such as $C_6$, where every element is its own conjugacy class and there are therefore six classes, not three. The stem's mention of three classes is the decisive clue and immediately signals a non-abelian group. Option D fails the sum rule outright, since $1+4+9=14$. The two-dimensional representation is what permits degenerate vibrational and electronic states in such molecules.",
      "vfy": "#irreps = #classes = 3; sum of d^2 = |G| = 6 -> 1+1+4. Unique positive-integer solution. C3v ~ S3: classes {E},{2C3},{3sigma_v}, irreps A1,A2,E of dims 1,1,2. Abelian C6 would give six 1-D irreps and six classes."
    },
    {
      "id": "TF-MP-A1-Q06",
      "sub": "fourier-laplace",
      "concept": "gibbs-phenomenon-overshoot",
      "diff": "forge",
      "q": "When a Fourier series is truncated near a jump discontinuity, the partial sums overshoot the limiting value. As the number of terms tends to infinity, the overshoot",
      "o": [
        "tends to a constant, about $9\\%$ of the jump",
        "grows without bound",
        "decays to zero as $1/N$",
        "tends to a constant, about $50\\%$ of the jump"
      ],
      "a": 0,
      "sol": "This is the Gibbs phenomenon. The peak of the partial sum approaches $\\dfrac{2}{\\pi}\\mathrm{Si}\\left(\\pi\\right)=1.17898$ times the half-jump, so the overshoot settles at $8.95\\%$ of the jump and does NOT diminish as more terms are added. What does happen is that the overshoot moves closer to the discontinuity, so its WIDTH shrinks and the error tends to zero in the mean-square sense even though the pointwise maximum error does not. Option C is the trap, and it is the reasonable expectation of anyone who knows that Fourier series converge: they do converge, but not UNIFORMLY across a jump, and distinguishing pointwise, uniform and $L^{2}$ convergence is exactly what this question probes. The effect is not a numerical artefact and cannot be removed by computing harder; it is intrinsic to truncating an orthogonal expansion of a discontinuous function. Practical remedies exist, notably Fejer averaging and Lanczos sigma factors, which suppress the ringing at the cost of blurring the edge - a trade-off familiar in signal and image processing.",
      "vfy": "Peak/half-jump = (2/pi) Si(pi) = 1.178980 -> overshoot 17.898% of the HALF-jump = 8.949% of the full jump. Independent of N; width shrinks but height does not. L2 convergence still holds."
    },
    {
      "id": "TF-MP-A1-Q07",
      "sub": "fourier-laplace",
      "concept": "laplace-final-value-theorem",
      "diff": "forge",
      "q": "For $F\\left(s\\right)=\\dfrac{1}{s\\left(s+2\\right)}$, the final value $\\lim_{t\\rightarrow\\infty}f\\left(t\\right)$ is",
      "o": [
        "$0$",
        "the theorem does not apply",
        "$2$",
        "$\\dfrac{1}{2}$"
      ],
      "a": 3,
      "sol": "The final value theorem gives $\\lim_{t\\rightarrow\\infty}f\\left(t\\right)=\\lim_{s\\rightarrow0}sF\\left(s\\right)=\\lim_{s\\rightarrow0}\\dfrac{1}{s+2}=\\tfrac12$. Inverting explicitly confirms it: sympy returns $f\\left(t\\right)=\\tfrac12\\left(1-e^{-2t}\\right)$ for $t>0$, which indeed approaches $\\tfrac12$. Option A is the trap of evaluating $F\\left(s\\right)$ itself at large $s$, or of confusing this with the INITIAL value theorem $f\\left(0^{+}\\right)=\\lim_{s\\rightarrow\\infty}sF\\left(s\\right)$, which here correctly gives zero. The two theorems are mirror images and are easily transposed under time pressure. The important caveat is the one option B gestures at: the final value theorem is valid only when all poles of $sF\\left(s\\right)$ lie strictly in the left half plane. Here $sF=1/\\left(s+2\\right)$ has its only pole at $s=-2$, so the theorem applies. Applied blindly to $F=1/\\left(s^{2}+1\\right)$ it would return zero, whereas $f=\\sin t$ has no limit at all - so checking the pole locations is part of using the theorem, not an optional refinement.",
      "vfy": "lim s->0 of s/(s(s+2)) = 1/2. sympy inverse Laplace: (1 - exp(-2t))/2 for t>0 -> 1/2. Initial value theorem gives 0. Theorem requires poles of sF(s) in open left half plane."
    },
    {
      "id": "TF-MP-A1-Q08",
      "sub": "greens-functions",
      "concept": "greens-function-sturm-liouville",
      "diff": "forge",
      "q": "For $-\\dfrac{d^{2}G}{dx^{2}}=\\delta\\left(x-x'\\right)$ on $\\left[0,L\\right]$ with $G\\left(0\\right)=G\\left(L\\right)=0$, the Green's function is",
      "o": [
        "$\\dfrac{x_{<}x_{>}}{L}$",
        "$x_{<}\\left(L-x_{>}\\right)$",
        "$\\dfrac{x_{<}\\left(L-x_{>}\\right)}{L}$",
        "$\\dfrac{\\left(L-x_{<}\\right)\\left(L-x_{>}\\right)}{L}$"
      ],
      "a": 2,
      "sol": "Away from the source the equation is $G''=0$, so $G$ is piecewise LINEAR. Imposing $G\\left(0\\right)=0$ makes it proportional to $x$ on the left, and $G\\left(L\\right)=0$ makes it proportional to $L-x$ on the right, giving $G=Ax_{<}\\left(L-x_{>}\\right)$ where $x_{<}$ and $x_{>}$ denote the smaller and larger of $x$ and $x'$. The constant follows from the jump condition: integrating across the delta requires $G'$ to drop by one unit, and evaluating the two slopes gives $A=1/L$. Option B is the trap of omitting that normalisation, which is the step candidates most often skip; the boundary conditions alone fix the SHAPE but never the amplitude, and the amplitude is where the delta function actually enters. Two structural features are worth noting: $G$ is symmetric under exchange of $x$ and $x'$, as it must be for a self-adjoint operator by reciprocity, and it is continuous everywhere while its derivative is not. Option A satisfies neither boundary condition.",
      "vfy": "G'' = 0 off source -> piecewise linear; G(0)=G(L)=0 -> G = A x_< (L - x_>). Jump [G'] = -1 gives A = 1/L. Symmetric in x,x' (self-adjoint reciprocity); G continuous, G' discontinuous."
    },
    {
      "id": "TF-MP-A1-Q09",
      "sub": "ode-pde",
      "concept": "pde-classification-discriminant",
      "diff": "forge",
      "q": "The Tricomi equation $y\\,u_{xx}+u_{yy}=0$ is",
      "o": [
        "hyperbolic everywhere",
        "elliptic for $y>0$ and hyperbolic for $y<0$",
        "elliptic everywhere",
        "parabolic everywhere"
      ],
      "a": 1,
      "sol": "For $Au_{xx}+2Bu_{xy}+Cu_{yy}=0$ the type is fixed by the discriminant $B^{2}-AC$: positive is hyperbolic, zero parabolic, negative elliptic. Here $A=y$, $B=0$ and $C=1$, so $B^{2}-AC=-y$. That is negative for $y>0$, making the equation elliptic there, and positive for $y<0$, making it hyperbolic, with a parabolic degeneracy on the line $y=0$ itself. The equation therefore CHANGES TYPE across the domain, which is the entire point and the reason it carries a name. Option A and option C both assume the type is a global property, which holds only when the coefficients are constant; for variable coefficients the classification is pointwise. The physical realisation is transonic flow, where the elliptic region corresponds to subsonic flow and the hyperbolic region to supersonic flow, with the sonic line as the parabolic boundary. This is why transonic aerodynamics is so much harder than either limit alone: elliptic problems need boundary data all around, while hyperbolic problems propagate initial data along characteristics, and no single numerical scheme suits both.",
      "vfy": "A=y, B=0, C=1 -> B^2-AC = -y. y>0: negative -> elliptic. y<0: positive -> hyperbolic. y=0 parabolic. Transonic flow analogue: subsonic elliptic, supersonic hyperbolic, sonic line parabolic."
    },
    {
      "id": "TF-MP-A1-Q10",
      "sub": "special-functions",
      "concept": "bessel-drumhead-zeros",
      "diff": "forge",
      "q": "A circular drumhead of radius $a$ clamped at its rim has normal-mode frequencies proportional to the zeros of Bessel functions. The ratio of the frequency of the first overtone with no nodal diameter to the fundamental is",
      "o": [
        "$2.000$",
        "$1.593$",
        "$2.295$",
        "$1.500$"
      ],
      "a": 2,
      "sol": "Axially symmetric modes correspond to $J_0$, whose first two zeros are $2.40483$ and $5.52008$. The frequency ratio is therefore $5.52008/2.40483=2.2954$. Option A is the trap and it is a deep one: $2$ would be the ratio for a one-dimensional string, whose overtones are exact integer multiples of the fundamental. Bessel zeros are NOT equally spaced, so a drum's overtones are inharmonic, and that is precisely why a drum sounds percussive rather than pitched while a string sounds musical. Option B, $1.593$, is the ratio $3.8317/2.4048$ of the first zero of $J_1$ to the first zero of $J_0$, which is the frequency of the mode with ONE nodal diameter relative to the fundamental - a real mode of the drum, but not the overtone specified, since the stem asks for the mode with no nodal diameter. Reading which family of zeros is wanted matters as much as knowing the numbers. Asymptotically the zeros do approach uniform spacing of $\\pi$, so high overtones become nearly harmonic.",
      "vfy": "J0 zeros: 2.404826, 5.520078 -> ratio 2.2954. J1 first zero 3.831706 -> 3.8317/2.4048 = 1.5933 (one nodal diameter). String would give exactly 2. Zeros asymptotically spaced by pi."
    },
    {
      "id": "TF-MP-A1-Q11",
      "sub": "probability",
      "concept": "poisson-variance-limit",
      "diff": "forge",
      "q": "A radioactive source is counted for a fixed interval and yields $N=10\\,000$ counts, Poisson distributed. To HALVE the fractional statistical uncertainty, the counting time must be",
      "o": [
        "halved",
        "doubled",
        "left unchanged; it does not affect the fraction",
        "quadrupled"
      ],
      "a": 3,
      "sol": "For a Poisson process the variance equals the mean, so $\\sigma=\\sqrt{N}$ and the fractional uncertainty is $\\sigma/N=1/\\sqrt{N}$. With $N=10\\,000$ that is $1\\%$. Halving it to $0.5\\%$ requires $\\sqrt{N}$ to double, hence $N$ to QUADRUPLE, and since counts accumulate linearly in time the counting interval must also quadruple. Option B is the trap of assuming the uncertainty is inversely proportional to the time rather than to its square root, and it is the single most expensive misjudgement in experiment planning: it underestimates the required run by a factor of two. The $1/\\sqrt{N}$ law is what makes precision counting so costly, since each additional decimal digit demands a hundredfold increase in time, and it is why long-exposure astronomy and rare-event searches are dominated by integration time. Note also that the ABSOLUTE uncertainty $\\sqrt{N}$ GROWS with counting time even as the fractional uncertainty shrinks, which is not a contradiction but a consequence of the mean growing faster than its own square root.",
      "vfy": "Poisson: variance = mean, sigma = sqrt(N), fractional = 1/sqrt(N). N=1e4 -> 1%. To halve to 0.5% need N = 4e4, i.e. 4x the counting time. Absolute sigma grows as sqrt(t); fractional falls as 1/sqrt(t)."
    },
    {
      "id": "TF-MP-A1-Q12",
      "sub": "vector-calculus",
      "concept": "delta-composition-jacobian",
      "diff": "forge",
      "q": "The integral $\\displaystyle\\int_{-\\infty}^{\\infty}\\delta\\left(x^{2}-a^{2}\\right)dx$, with $a>0$, equals",
      "o": [
        "$1$",
        "$\\dfrac{1}{a}$",
        "$\\dfrac{1}{2a}$",
        "$2a$"
      ],
      "a": 1,
      "sol": "The composition rule is $\\delta\\left(g\\left(x\\right)\\right)=\\sum_i\\dfrac{\\delta\\left(x-x_i\\right)}{\\left|g'\\left(x_i\\right)\\right|}$, summed over the SIMPLE zeros of $g$. Here $g=x^{2}-a^{2}$ has two zeros, at $x=\\pm a$, and $\\left|g'\\left(\\pm a\\right)\\right|=2a$ at each. Hence $\\delta\\left(x^{2}-a^{2}\\right)=\\dfrac{1}{2a}\\left[\\delta\\left(x-a\\right)+\\delta\\left(x+a\\right)\\right]$, and integrating over the whole line collects both spikes to give $\\dfrac{1}{2a}+\\dfrac{1}{2a}=\\dfrac{1}{a}$. Option C is the trap of finding the correct Jacobian factor but counting only ONE of the two roots - the single most common error with this rule, and the reason the sum in the formula is written explicitly. Option A ignores the Jacobian entirely, treating $\\delta\\left(g\\right)$ as though it integrated to one regardless of the argument, which would violate dimensional consistency: if $x$ carries units of length then $\\delta\\left(x^{2}-a^{2}\\right)$ carries units of inverse length squared, so the integral must have units of inverse length. That dimensional check alone eliminates two options immediately.",
      "vfy": "delta(g) = sum delta(x-xi)/|g'(xi)|. g = x^2-a^2, zeros +-a, |g'| = 2a at each. Integral = 1/(2a) + 1/(2a) = 1/a. Dimensional check: [delta(x^2)] = 1/length^2."
    }
  ]
});
