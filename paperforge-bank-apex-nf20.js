window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-20"] = {
  "id": "pf-apex-nf-20",
  "label": "APEX TEXT XX — Experimental Techniques & Data Analysis (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N20",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Closes the largest coverage gap in the apex fleet: before this bank the 396 apex questions contained exactly one experimental-technique item. Least-squares fitting and slope uncertainty, Poisson counting precision, non-paralysable detector dead time, Johnson and shot noise, Nyquist aliasing, ADC quantisation SNR, inverse-variance weighted means, four-probe resistivity, systematic versus random error, quadrature propagation through a power law, lock-in detection, and a screw gauge with a zero error. Experimental Techniques & Data Analysis is a named CSIR syllabus unit and live GATE material. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 5,
    "MCQ": 5,
    "MSQ": 2
  },
  "questions": [
    {
      "id": "AN20-01",
      "lane": "mathphys",
      "sub": "least-squares-slope",
      "type": "NAT",
      "stem": "A straight line $y=mx+c$ is fitted by unweighted least squares to the five points $(1,2.1)$, $(2,3.9)$, $(3,6.2)$, $(4,7.8)$, $(5,10.1)$. The fitted slope $m$, to two decimal places, is",
      "opts": [],
      "ans": "1.97 to 2.01",
      "sol": "The normal equations give $m=\\dfrac{n\\sum xy-\\sum x\\sum y}{n\\sum x^{2}-\\left(\\sum x\\right)^{2}}$. Here $n=5$, $\\sum x=15$, $\\sum y=30.1$, $\\sum xy=109.4$ and $\\sum x^{2}=55$, so the denominator is $5\\times55-225=50$ and the numerator is $5\\times109.4-15\\times30.1=45.5$, giving $m=1.99$. The intercept follows as $c=\\bar{y}-m\\bar{x}=6.02-5.97=0.05$. Two habits are worth carrying. First, the fitted line always passes through the centroid $\\left(\\bar{x},\\bar{y}\\right)$, which is a one-line check on any regression result. Second, the slope uncertainty is not optional decoration: with residual standard deviation $s=\\sqrt{\\sum r_i^{2}/\\left(n-2\\right)}=0.189$ one finds $\\sigma_m=s\\sqrt{n/\\Delta}=0.060$, so the honest statement of this result is $m=1.99\\pm0.06$. The divisor is $n-2$, not $n-1$, because fitting two parameters consumes two degrees of freedom - using $n-1$ here is a standard and silent error.",
      "tags": [
        "least squares",
        "normal equations",
        "slope uncertainty",
        "degrees of freedom"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-02",
      "lane": "mathphys",
      "sub": "counting-statistics-precision",
      "type": "MCQ",
      "stem": "A radioactive source is counted until $10\\,000$ events are recorded. To IMPROVE the fractional statistical precision of the measurement by a factor of two, the number of recorded counts must be",
      "opts": [
        "doubled to $20\\,000$",
        "quadrupled to $40\\,000$",
        "halved to $5000$",
        "increased by $\\sqrt{2}$ to about $14\\,100$"
      ],
      "ans": 1,
      "sol": "Radioactive counting is a Poisson process, so the standard deviation on $N$ recorded events is $\\sigma=\\sqrt{N}$ and the FRACTIONAL precision is $\\sigma/N=1/\\sqrt{N}$. At $N=10^{4}$ this is $1\\%$. Halving the fractional error therefore requires $\\sqrt{N}$ to double, that is $N$ to increase by a factor of FOUR, to $40\\,000$. Option A is the trap of treating precision as inversely proportional to $N$ rather than to $\\sqrt{N}$, and it is the single most common misjudgement in planning counting experiments because it underestimates the required time by a factor of two. The practical consequence is harsh: since counts accumulate linearly in time, each additional factor of two in precision costs four times the running time, which is why pushing a counting measurement from $1\\%$ to $0.1\\%$ demands a hundredfold longer run. Note also that $\\sigma=\\sqrt{N}$ applies to the RAW count, not to a background-subtracted or normalised rate, where the errors of each contributing term must be combined in quadrature.",
      "tags": [
        "Poisson statistics",
        "counting precision",
        "sqrt-N law"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN20-03",
      "lane": "electronics",
      "sub": "detector-dead-time",
      "type": "NAT",
      "stem": "A non-paralysable detector with dead time $\\tau=1.0\\,\\mathrm{\\mu s}$ registers a measured count rate of $1.0\\times10^{5}$ counts per second. The TRUE incident rate, in units of $10^{5}\\,\\mathrm{s^{-1}}$, is",
      "opts": [],
      "ans": "1.08 to 1.14",
      "sol": "For a non-paralysable detector the fraction of time the system is busy is $m\\tau$, where $m$ is the MEASURED rate, so the true rate is $n=\\dfrac{m}{1-m\\tau}$. Substituting $m=10^{5}\\,\\mathrm{s^{-1}}$ and $\\tau=10^{-6}\\,\\mathrm{s}$ gives $m\\tau=0.10$ and $n=\\dfrac{10^{5}}{0.90}=1.11\\times10^{5}\\,\\mathrm{s^{-1}}$, so about $10\\%$ of the true events are being lost. The inverted formula $m=n/\\left(1+n\\tau\\right)$ is the one to use when going the other way, and confusing which rate sits in the correction term is the classic error - a useful guard is that the true rate must always EXCEED the measured rate, so any correction that lowers the answer is wrong. The distinction from a PARALYSABLE detector matters at high rates: there each new event during the dead period extends it, giving $m=n\\,e^{-n\\tau}$, which is non-monotonic and reaches a maximum at $n=1/\\tau$. A paralysable system can therefore report a deceptively LOW rate in an intense field, and the ambiguity is resolved only by varying the source strength.",
      "tags": [
        "dead time",
        "non-paralysable",
        "count loss",
        "detector response"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-04",
      "lane": "electronics",
      "sub": "johnson-shot-noise",
      "type": "MSQ",
      "stem": "Concerning fundamental noise sources in a measurement, which of the following statements are CORRECT?",
      "opts": [
        "Johnson-Nyquist noise voltage across a resistor scales as $\\sqrt{R}$ and as $\\sqrt{T}$",
        "Shot noise arises from the discreteness of charge and scales as $\\sqrt{I}$",
        "Johnson noise can be eliminated by using a perfectly noiseless amplifier",
        "Reducing the measurement bandwidth reduces both Johnson and shot noise"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "The Johnson-Nyquist voltage is $V_{\\mathrm{rms}}=\\sqrt{4k_BTRB}$, so it grows as the square root of resistance, temperature and bandwidth - for $R=1\\,\\mathrm{M\\Omega}$ at $300\\,\\mathrm{K}$ over $10\\,\\mathrm{kHz}$ it is $12.9\\,\\mathrm{\\mu V}$, or equivalently $129\\,\\mathrm{nV/\\sqrt{Hz}}$. Shot noise is $i_{\\mathrm{rms}}=\\sqrt{2eIB}$, growing as $\\sqrt{I}$, so the fractional current noise $i/I$ actually FALLS as the current rises; at $1\\,\\mathrm{mA}$ over $10\\,\\mathrm{kHz}$ it is $1.79\\,\\mathrm{nA}$, a mere $1.8$ parts per million. Both scale as $\\sqrt{B}$, which is why narrowing the bandwidth - the entire principle behind lock-in detection and long integration times - improves every measurement. The false statement is the third: Johnson noise is generated by thermal agitation in the SOURCE resistance itself, a consequence of the fluctuation-dissipation theorem, and is present before the signal ever reaches an amplifier. A noiseless amplifier would amplify it faithfully along with the signal. The only remedies are to cool the resistor, lower the resistance, or narrow the bandwidth.",
      "tags": [
        "Johnson noise",
        "shot noise",
        "fluctuation-dissipation",
        "bandwidth"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-05",
      "lane": "electronics",
      "sub": "nyquist-aliasing-frequency",
      "type": "MCQ",
      "stem": "A signal containing a pure $1200\\,\\mathrm{Hz}$ tone is digitised at a sampling rate of $1000\\,\\mathrm{Hz}$ with NO anti-aliasing filter. In the reconstructed spectrum the tone appears at",
      "opts": [
        "$1200\\,\\mathrm{Hz}$, correctly",
        "$500\\,\\mathrm{Hz}$",
        "$800\\,\\mathrm{Hz}$",
        "$200\\,\\mathrm{Hz}$"
      ],
      "ans": 3,
      "sol": "The Nyquist frequency is half the sampling rate, $500\\,\\mathrm{Hz}$. Any component above it is folded back into the baseband, appearing at $\\left|f-kf_s\\right|$ for the integer $k$ that brings the result below Nyquist. With $f=1200$ and $f_s=1000$ the nearest multiple is $k=1$, so the tone masquerades as $\\left|1200-1000\\right|=200\\,\\mathrm{Hz}$. Option C is the trap of folding about the sampling rate as though the mirror sat at $f_s$, or of computing $1000-200$; the reflection is about MULTIPLES of $f_s$, not about $f_s/2$ in this direction. The insidious feature of aliasing is that the corrupted data are indistinguishable from a genuine $200\\,\\mathrm{Hz}$ signal - no amount of later processing can undo it, because the information was destroyed at the moment of sampling. That is precisely why an ANALOGUE low-pass filter must sit before the converter, and why real systems oversample so that the filter's finite roll-off has room to work.",
      "tags": [
        "Nyquist criterion",
        "aliasing",
        "anti-alias filter",
        "sampling"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN20-06",
      "lane": "electronics",
      "sub": "adc-quantisation-snr",
      "type": "NAT",
      "stem": "An ideal $12$-bit analogue-to-digital converter digitises a full-scale sinusoid. Its signal-to-quantisation-noise ratio, in dB to two decimal places, is",
      "opts": [],
      "ans": "73.50 to 74.50",
      "sol": "For an ideal uniform quantiser driven by a full-scale sinusoid the result is $\\mathrm{SNR}=6.02N+1.76\\,\\mathrm{dB}$, which for $N=12$ gives $72.24+1.76=74.00\\,\\mathrm{dB}$. The two terms have distinct origins and neither may be dropped: the $6.02N$ comes from $20\\log_{10}2^{N}$, each extra bit halving the step size and so buying $6.02\\,\\mathrm{dB}$, while the $1.76\\,\\mathrm{dB}$ is $20\\log_{10}\\left(\\sqrt{3/2}\\right)$, arising because a sinusoid's RMS value is $1/2\\sqrt{2}$ of full scale while the quantisation error is uniformly distributed with RMS $q/\\sqrt{12}$. Omitting the $1.76$ is the standard slip and yields $72.24\\,\\mathrm{dB}$. Run backwards the same formula defines the EFFECTIVE number of bits of a real converter, $\\mathrm{ENOB}=\\left(\\mathrm{SNDR}-1.76\\right)/6.02$, and a converter marketed as $12$-bit typically delivers about $11$ effective bits once its own noise and distortion are included. Note the formula assumes a full-scale input; a signal at half scale loses a further $6\\,\\mathrm{dB}$.",
      "tags": [
        "quantisation noise",
        "ADC",
        "ENOB",
        "dynamic range"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-07",
      "lane": "mathphys",
      "sub": "weighted-mean-combination",
      "type": "MCQ",
      "stem": "Two independent measurements of the same quantity give $10.0\\pm0.5$ and $10.6\\pm0.3$ in the same units. Their best combined estimate is",
      "opts": [
        "$10.44\\pm0.26$",
        "$10.30\\pm0.40$",
        "$10.30\\pm0.58$",
        "$10.44\\pm0.80$"
      ],
      "ans": 0,
      "sol": "Independent measurements are combined by inverse-variance weighting, $w_i=1/\\sigma_i^{2}$, giving $\\bar{x}=\\dfrac{\\sum w_ix_i}{\\sum w_i}=10.44$ with $\\sigma=1/\\sqrt{\\sum w_i}=0.26$. Option B is the trap of taking the unweighted arithmetic mean, $10.30$, which throws away the information that the second measurement is nearly three times more precise; the correct estimate is pulled TOWARD the sharper value, and noticing that the combined value must lie closer to $10.6$ than to $10.0$ eliminates two options immediately. The second essential feature is that the combined uncertainty $0.26$ is smaller than EITHER input uncertainty, as it must be - adding data can never degrade precision. Any option quoting a combined error larger than $0.3$ is therefore wrong on principle. Before averaging one should also check consistency: the two values differ by $0.6$ against a difference uncertainty of $\\sqrt{0.5^{2}+0.3^{2}}=0.58$, about one standard deviation, so they are compatible and combining them is legitimate.",
      "tags": [
        "weighted mean",
        "inverse variance",
        "error combination",
        "consistency check"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN20-08",
      "lane": "solid",
      "sub": "four-probe-resistivity",
      "type": "NAT",
      "stem": "A four-point probe with equally spaced collinear tips, spacing $s=2.0\\,\\mathrm{mm}$, is placed on a semi-infinite semiconductor. A current of $1.0\\,\\mathrm{mA}$ through the outer probes produces $5.0\\,\\mathrm{mV}$ across the inner pair. The resistivity, in $\\mathrm{\\Omega\\,cm}$, is",
      "opts": [],
      "ans": "6.0 to 6.6",
      "sol": "For a semi-infinite bulk sample with equally spaced collinear probes the standard result is $\\rho=2\\pi s\\left(V/I\\right)$. Here $V/I=5.0\\,\\Omega$ and $s=2.0\\times10^{-3}\\,\\mathrm{m}$, giving $\\rho=2\\pi\\times2.0\\times10^{-3}\\times5.0=6.28\\times10^{-2}\\,\\mathrm{\\Omega\\,m}$, which is $6.28\\,\\mathrm{\\Omega\\,cm}$. The entire point of the four-probe geometry is that the current-carrying and voltage-sensing paths are SEPARATE, so the contact resistance at the probe tips - often comparable to or larger than the sample resistance itself - carries no measurement current and drops out. A two-probe measurement cannot make that separation and systematically overestimates $\\rho$. The geometry matters: for a THIN sheet of thickness $t\\ll s$ the formula changes entirely to $\\rho=\\dfrac{\\pi t}{\\ln2}\\left(V/I\\right)=4.532\\,t\\left(V/I\\right)$, with no dependence on the probe spacing at all, and applying the bulk formula to a thin film is a serious and common error.",
      "tags": [
        "four-probe",
        "resistivity",
        "contact resistance",
        "sheet resistance"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-09",
      "lane": "mathphys",
      "sub": "systematic-vs-random-error",
      "type": "MSQ",
      "stem": "Which of the following statements about SYSTEMATIC and RANDOM errors are CORRECT?",
      "opts": [
        "The standard deviation of repeated readings estimates the systematic error",
        "Averaging many repeated readings reduces random error but not systematic error",
        "A zero-offset in an instrument is a systematic error",
        "Systematic errors can shift a result far outside its quoted statistical uncertainty"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "Random errors fluctuate in sign from reading to reading, so the standard error of the mean falls as $\\sigma/\\sqrt{n}$ and averaging genuinely helps. Systematic errors bias every reading in the SAME direction and are entirely untouched by repetition - a miscalibrated scale or an uncorrected zero offset shifts the thousandth reading exactly as much as the first. The false statement is the FIRST: the scatter of repeated readings characterises only the RANDOM component and is completely blind to a systematic bias, which is why a beautifully reproducible measurement can still be badly wrong. This is the most dangerous failure mode in precision physics, because shrinking error bars create false confidence; the historical drift of successive measurements of the electron charge after Millikan's slightly low viscosity value is the classic cautionary tale. Systematic errors are hunted down by changing the method, not by taking more data: recalibrating against a standard, reversing the apparatus, or measuring the same quantity by an independent technique.",
      "tags": [
        "systematic error",
        "random error",
        "standard error of the mean",
        "calibration"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN20-10",
      "lane": "mathphys",
      "sub": "error-propagation-power-law",
      "type": "MCQ",
      "stem": "A quantity is computed as $Z=X^{2}/Y^{3}$. The fractional uncertainties are $\\Delta X/X=1\\%$ and $\\Delta Y/Y=2\\%$, and the errors are independent. The fractional uncertainty in $Z$ is closest to",
      "opts": [
        "$8\\%$",
        "$3\\%$",
        "$6.3\\%$",
        "$5\\%$"
      ],
      "ans": 2,
      "sol": "For a product of powers $Z=X^{a}Y^{b}$ the fractional uncertainties combine as $\\left(\\dfrac{\\Delta Z}{Z}\\right)^{2}=\\left(a\\dfrac{\\Delta X}{X}\\right)^{2}+\\left(b\\dfrac{\\Delta Y}{Y}\\right)^{2}$. The exponents multiply the fractional errors BEFORE squaring, so here $\\Delta Z/Z=\\sqrt{\\left(2\\times1\\right)^{2}+\\left(3\\times2\\right)^{2}}=\\sqrt{4+36}=6.3\\%$. Option A is the trap of adding the contributions LINEARLY, $2+6=8\\%$, which is the correct rule only for errors that are fully correlated and is an overestimate for independent ones. Option B both forgets the exponents AND adds linearly, $1+2=3\\%$. Two structural points are worth extracting. First, the quadrature sum is dominated by the largest term: the $6\\%$ from $Y$ swamps the $2\\%$ from $X$, so effort spent improving the measurement of $X$ would be almost wasted. Second, the SIGN of the exponent is irrelevant to the magnitude, so $Y^{-3}$ and $Y^{3}$ propagate identically - though the correlation structure would differ if $X$ and $Y$ were not independent.",
      "tags": [
        "error propagation",
        "quadrature",
        "power law",
        "dominant term"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN20-11",
      "lane": "electronics",
      "sub": "lock-in-detection",
      "type": "MCQ",
      "stem": "A lock-in amplifier recovers a small signal buried in noise by multiplying the input by a reference at frequency $f_0$ and then low-pass filtering. Its noise rejection arises principally because",
      "opts": [
        "the multiplication amplifies only components at $f_0$ by a large factor",
        "the output filter's narrow bandwidth passes only noise within a tiny band around $f_0$",
        "the reference signal cancels the noise by destructive interference",
        "phase-sensitive detection removes all noise regardless of frequency"
      ],
      "ans": 1,
      "sol": "Multiplying an input component at $f$ by a reference at $f_0$ produces sum and difference terms at $f+f_0$ and $f-f_0$. Only components with $f$ very close to $f_0$ yield a near-DC difference term that survives the output low-pass filter; everything else is shifted away and rejected. The effective noise bandwidth of a first-order filter with time constant $\\tau$ is $1/4\\tau$, so a $100\\,\\mathrm{ms}$ time constant gives an equivalent bandwidth of just $2.5\\,\\mathrm{Hz}$ - and since noise power scales with bandwidth, this is what delivers enormous improvements in signal-to-noise ratio. Option A misidentifies the mechanism as selective GAIN; the multiplier applies no frequency-dependent gain whatsoever, it merely translates frequencies, and the selectivity lives entirely in the filter that follows. The technique also explains why experiments deliberately CHOP or modulate a signal: it moves the measurement away from DC into a quiet spectral region, escaping $1/f$ flicker noise and slow drift, which no amount of averaging at DC could remove.",
      "tags": [
        "lock-in amplifier",
        "phase-sensitive detection",
        "noise bandwidth",
        "1/f noise"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN20-12",
      "lane": "mathphys",
      "sub": "screw-gauge-least-count",
      "type": "NAT",
      "stem": "A screw gauge has a pitch of $0.5\\,\\mathrm{mm}$ and $100$ divisions on its circular scale, but suffers a ZERO ERROR of $+3$ circular divisions. A reading shows main scale $2.5\\,\\mathrm{mm}$ and circular scale $68$ divisions. The corrected diameter, in mm to three decimal places, is",
      "opts": [],
      "ans": "2.820 to 2.830",
      "sol": "The least count is the pitch divided by the number of circular divisions, $0.5/100=0.005\\,\\mathrm{mm}$. The observed reading is $2.5+68\\times0.005=2.5+0.340=2.840\\,\\mathrm{mm}$. A zero error of $+3$ divisions means the instrument reads $3\\times0.005=0.015\\,\\mathrm{mm}$ too HIGH when its jaws are closed, so the correction is SUBTRACTED: $2.840-0.015=2.825\\,\\mathrm{mm}$. The sign convention is where most marks are lost, and the reliable way to fix it is to reason from the closed-jaws state rather than memorising a rule - if the gauge shows a positive value when it should show zero, every subsequent reading inherits that excess and must have it removed. Note that a zero error is a SYSTEMATIC effect: it is identical on every reading, so averaging repeated measurements will never reveal or reduce it, and it is corrected only by the separate closed-jaws calibration. Note also that the pitch is $0.5\\,\\mathrm{mm}$, not $1\\,\\mathrm{mm}$; assuming a unit pitch doubles the least count and gives $3.14\\,\\mathrm{mm}$.",
      "tags": [
        "least count",
        "screw gauge",
        "zero error",
        "systematic correction"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    }
  ]
};
