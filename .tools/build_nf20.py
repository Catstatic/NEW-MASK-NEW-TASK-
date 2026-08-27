#!/usr/bin/env python3
# APEX TEXT XX - Experimental Techniques & Data Analysis (GATE-style, 12 Q, no figures)
# Fills the largest coverage hole in the 396-question apex fleet: before this bank
# there was exactly ONE experimental/error-analysis item (AN8-10, pendulum g).
import json
import re

Q = []
PERMS = {}
PERMS[5] = "ABDC"
PERMS[7] = "BACD"
PERMS[10] = "ACBD"


def permute(num, opts, ans, sol):
    """Re-letter an MCQ's options, keeping ans and every 'Option X' in sol in sync."""
    perm = PERMS.get(num)
    if not perm:
        return opts, ans, sol
    assert sorted(perm) == list("ABCD"), (num, perm)
    o2 = [opts["ABCD".index(c)] for c in perm]
    a2 = perm.index("ABCD"[ans])
    sol2 = re.sub(r"([Oo]ption )([A-D])",
                  lambda m: m.group(1) + "ABCD"[perm.index(m.group(2))], sol)
    assert o2[a2] == opts[ans], (num, "answer text moved")
    assert sorted(o2) == sorted(opts), (num, "options lost")
    return o2, a2, sol2


def add(lane, sub, typ, stem, opts, ans, sol, tags):
    n = len(Q) + 1
    if typ == "MCQ":
        opts, ans, sol = permute(n, opts, ans, sol)
    wrong = 0.66 if typ == "MCQ" else 0        # GATE: no negative on MSQ/NAT
    Q.append({
        "id": "AN20-%02d" % n, "lane": lane, "sub": sub, "type": typ,
        "stem": stem, "opts": opts, "ans": ans, "sol": sol, "tags": tags,
        "n": n, "marks": 2, "diff": "apex", "figSvg": "",
        "correctMarks": 2, "wrongMarks": wrong,
    })


# ------------------------------------------------------------------ 01 NAT
add("mathphys", "least-squares-slope", "NAT",
    r"A straight line $y=mx+c$ is fitted by unweighted least squares to the five points "
    r"$(1,2.1)$, $(2,3.9)$, $(3,6.2)$, $(4,7.8)$, $(5,10.1)$. The fitted slope $m$, to two "
    r"decimal places, is",
    [], "1.97 to 2.01",
    r"The normal equations give $m=\dfrac{n\sum xy-\sum x\sum y}{n\sum x^{2}-\left(\sum x\right)^{2}}$. "
    r"Here $n=5$, $\sum x=15$, $\sum y=30.1$, $\sum xy=109.4$ and $\sum x^{2}=55$, so the "
    r"denominator is $5\times55-225=50$ and the numerator is $5\times109.4-15\times30.1=45.5$, "
    r"giving $m=1.99$. The intercept follows as $c=\bar{y}-m\bar{x}=6.02-5.97=0.05$. Two habits "
    r"are worth carrying. First, the fitted line always passes through the centroid "
    r"$\left(\bar{x},\bar{y}\right)$, which is a one-line check on any regression result. Second, "
    r"the slope uncertainty is not optional decoration: with residual standard deviation "
    r"$s=\sqrt{\sum r_i^{2}/\left(n-2\right)}=0.189$ one finds "
    r"$\sigma_m=s\sqrt{n/\Delta}=0.060$, so the honest statement of this result is "
    r"$m=1.99\pm0.06$. The divisor is $n-2$, not $n-1$, because fitting two parameters consumes "
    r"two degrees of freedom - using $n-1$ here is a standard and silent error.",
    ["least squares", "normal equations", "slope uncertainty", "degrees of freedom"])

# ------------------------------------------------------------------ 02 MCQ
add("mathphys", "counting-statistics-precision", "MCQ",
    r"A radioactive source is counted until $10\,000$ events are recorded. To IMPROVE the "
    r"fractional statistical precision of the measurement by a factor of two, the number of "
    r"recorded counts must be",
    [r"doubled to $20\,000$", r"quadrupled to $40\,000$", r"halved to $5000$",
     r"increased by $\sqrt{2}$ to about $14\,100$"],
    1,
    r"Radioactive counting is a Poisson process, so the standard deviation on $N$ recorded events "
    r"is $\sigma=\sqrt{N}$ and the FRACTIONAL precision is "
    r"$\sigma/N=1/\sqrt{N}$. At $N=10^{4}$ this is $1\%$. Halving the fractional error therefore "
    r"requires $\sqrt{N}$ to double, that is $N$ to increase by a factor of FOUR, to $40\,000$. "
    r"Option A is the trap of treating precision as inversely proportional to $N$ rather than to "
    r"$\sqrt{N}$, and it is the single most common misjudgement in planning counting experiments "
    r"because it underestimates the required time by a factor of two. The practical consequence is "
    r"harsh: since counts accumulate linearly in time, each additional factor of two in precision "
    r"costs four times the running time, which is why pushing a counting measurement from $1\%$ to "
    r"$0.1\%$ demands a hundredfold longer run. Note also that $\sigma=\sqrt{N}$ applies to the "
    r"RAW count, not to a background-subtracted or normalised rate, where the errors of each "
    r"contributing term must be combined in quadrature.",
    ["Poisson statistics", "counting precision", "sqrt-N law"])

# ------------------------------------------------------------------ 03 NAT
add("electronics", "detector-dead-time", "NAT",
    r"A non-paralysable detector with dead time $\tau=1.0\,\mathrm{\mu s}$ registers a measured "
    r"count rate of $1.0\times10^{5}$ counts per second. The TRUE incident rate, in units of "
    r"$10^{5}\,\mathrm{s^{-1}}$, is",
    [], "1.08 to 1.14",
    r"For a non-paralysable detector the fraction of time the system is busy is $m\tau$, where $m$ "
    r"is the MEASURED rate, so the true rate is $n=\dfrac{m}{1-m\tau}$. Substituting "
    r"$m=10^{5}\,\mathrm{s^{-1}}$ and $\tau=10^{-6}\,\mathrm{s}$ gives $m\tau=0.10$ and "
    r"$n=\dfrac{10^{5}}{0.90}=1.11\times10^{5}\,\mathrm{s^{-1}}$, so about $10\%$ of the true "
    r"events are being lost. The inverted formula $m=n/\left(1+n\tau\right)$ is the one to use "
    r"when going the other way, and confusing which rate sits in the correction term is the "
    r"classic error - a useful guard is that the true rate must always EXCEED the measured rate, "
    r"so any correction that lowers the answer is wrong. The distinction from a PARALYSABLE "
    r"detector matters at high rates: there each new event during the dead period extends it, "
    r"giving $m=n\,e^{-n\tau}$, which is non-monotonic and reaches a maximum at $n=1/\tau$. A "
    r"paralysable system can therefore report a deceptively LOW rate in an intense field, and the "
    r"ambiguity is resolved only by varying the source strength.",
    ["dead time", "non-paralysable", "count loss", "detector response"])

# ------------------------------------------------------------------ 04 MSQ
add("electronics", "johnson-shot-noise", "MSQ",
    r"Concerning fundamental noise sources in a measurement, which of the following statements "
    r"are CORRECT?",
    [r"Johnson-Nyquist noise voltage across a resistor scales as $\sqrt{R}$ and as $\sqrt{T}$",
     r"Shot noise arises from the discreteness of charge and scales as $\sqrt{I}$",
     r"Johnson noise can be eliminated by using a perfectly noiseless amplifier",
     r"Reducing the measurement bandwidth reduces both Johnson and shot noise"],
    [0, 1, 3],
    r"The Johnson-Nyquist voltage is $V_{\mathrm{rms}}=\sqrt{4k_BTRB}$, so it grows as the square "
    r"root of resistance, temperature and bandwidth - for $R=1\,\mathrm{M\Omega}$ at "
    r"$300\,\mathrm{K}$ over $10\,\mathrm{kHz}$ it is $12.9\,\mathrm{\mu V}$, or equivalently "
    r"$129\,\mathrm{nV/\sqrt{Hz}}$. Shot noise is "
    r"$i_{\mathrm{rms}}=\sqrt{2eIB}$, growing as $\sqrt{I}$, so the fractional current noise "
    r"$i/I$ actually FALLS as the current rises; at $1\,\mathrm{mA}$ over $10\,\mathrm{kHz}$ it "
    r"is $1.79\,\mathrm{nA}$, a mere $1.8$ parts per million. Both scale as $\sqrt{B}$, which is "
    r"why narrowing the bandwidth - the entire principle behind lock-in detection and long "
    r"integration times - improves every measurement. The false statement is the third: Johnson "
    r"noise is generated by thermal agitation in the SOURCE resistance itself, a consequence of "
    r"the fluctuation-dissipation theorem, and is present before the signal ever reaches an "
    r"amplifier. A noiseless amplifier would amplify it faithfully along with the signal. The only "
    r"remedies are to cool the resistor, lower the resistance, or narrow the bandwidth.",
    ["Johnson noise", "shot noise", "fluctuation-dissipation", "bandwidth"])

# ------------------------------------------------------------------ 05 MCQ
add("electronics", "nyquist-aliasing-frequency", "MCQ",
    r"A signal containing a pure $1200\,\mathrm{Hz}$ tone is digitised at a sampling rate of "
    r"$1000\,\mathrm{Hz}$ with NO anti-aliasing filter. In the reconstructed spectrum the tone "
    r"appears at",
    [r"$1200\,\mathrm{Hz}$, correctly", r"$500\,\mathrm{Hz}$", r"$200\,\mathrm{Hz}$",
     r"$800\,\mathrm{Hz}$"],
    2,
    r"The Nyquist frequency is half the sampling rate, $500\,\mathrm{Hz}$. Any component above it "
    r"is folded back into the baseband, appearing at "
    r"$\left|f-kf_s\right|$ for the integer $k$ that brings the result below Nyquist. With "
    r"$f=1200$ and $f_s=1000$ the nearest multiple is $k=1$, so the tone masquerades as "
    r"$\left|1200-1000\right|=200\,\mathrm{Hz}$. Option D is the trap of folding about the "
    r"sampling rate as though the mirror sat at $f_s$, or of computing $1000-200$; the reflection "
    r"is about MULTIPLES of $f_s$, not about $f_s/2$ in this direction. The insidious feature of "
    r"aliasing is that the corrupted data are indistinguishable from a genuine $200\,\mathrm{Hz}$ "
    r"signal - no amount of later processing can undo it, because the information was destroyed at "
    r"the moment of sampling. That is precisely why an ANALOGUE low-pass filter must sit before "
    r"the converter, and why real systems oversample so that the filter's finite roll-off has room "
    r"to work.",
    ["Nyquist criterion", "aliasing", "anti-alias filter", "sampling"])

# ------------------------------------------------------------------ 06 NAT
add("electronics", "adc-quantisation-snr", "NAT",
    r"An ideal $12$-bit analogue-to-digital converter digitises a full-scale sinusoid. Its "
    r"signal-to-quantisation-noise ratio, in dB to two decimal places, is",
    [], "73.50 to 74.50",
    r"For an ideal uniform quantiser driven by a full-scale sinusoid the result is "
    r"$\mathrm{SNR}=6.02N+1.76\,\mathrm{dB}$, which for $N=12$ gives "
    r"$72.24+1.76=74.00\,\mathrm{dB}$. The two terms have distinct origins and neither may be "
    r"dropped: the $6.02N$ comes from $20\log_{10}2^{N}$, each extra bit halving the step size and "
    r"so buying $6.02\,\mathrm{dB}$, while the $1.76\,\mathrm{dB}$ is "
    r"$20\log_{10}\left(\sqrt{3/2}\right)$, arising because a sinusoid's RMS value is "
    r"$1/2\sqrt{2}$ of full scale while the quantisation error is uniformly distributed with RMS "
    r"$q/\sqrt{12}$. Omitting the $1.76$ is the standard slip and yields $72.24\,\mathrm{dB}$. "
    r"Run backwards the same formula defines the EFFECTIVE number of bits of a real converter, "
    r"$\mathrm{ENOB}=\left(\mathrm{SNDR}-1.76\right)/6.02$, and a converter marketed as $12$-bit "
    r"typically delivers about $11$ effective bits once its own noise and distortion are included. "
    r"Note the formula assumes a full-scale input; a signal at half scale loses a further "
    r"$6\,\mathrm{dB}$.",
    ["quantisation noise", "ADC", "ENOB", "dynamic range"])

# ------------------------------------------------------------------ 07 MCQ
add("mathphys", "weighted-mean-combination", "MCQ",
    r"Two independent measurements of the same quantity give $10.0\pm0.5$ and $10.6\pm0.3$ in the "
    r"same units. Their best combined estimate is",
    [r"$10.30\pm0.40$", r"$10.44\pm0.26$", r"$10.30\pm0.58$", r"$10.44\pm0.80$"],
    1,
    r"Independent measurements are combined by inverse-variance weighting, "
    r"$w_i=1/\sigma_i^{2}$, giving "
    r"$\bar{x}=\dfrac{\sum w_ix_i}{\sum w_i}=10.44$ with "
    r"$\sigma=1/\sqrt{\sum w_i}=0.26$. Option A is the trap of taking the unweighted arithmetic "
    r"mean, $10.30$, which throws away the information that the second measurement is nearly three "
    r"times more precise; the correct estimate is pulled TOWARD the sharper value, and noticing "
    r"that the combined value must lie closer to $10.6$ than to $10.0$ eliminates two options "
    r"immediately. The second essential feature is that the combined uncertainty $0.26$ is smaller "
    r"than EITHER input uncertainty, as it must be - adding data can never degrade precision. Any "
    r"option quoting a combined error larger than $0.3$ is therefore wrong on principle. Before "
    r"averaging one should also check consistency: the two values differ by $0.6$ against a "
    r"difference uncertainty of $\sqrt{0.5^{2}+0.3^{2}}=0.58$, about one standard deviation, so "
    r"they are compatible and combining them is legitimate.",
    ["weighted mean", "inverse variance", "error combination", "consistency check"])

# ------------------------------------------------------------------ 08 NAT
add("solid", "four-probe-resistivity", "NAT",
    r"A four-point probe with equally spaced collinear tips, spacing $s=2.0\,\mathrm{mm}$, is "
    r"placed on a semi-infinite semiconductor. A current of $1.0\,\mathrm{mA}$ through the outer "
    r"probes produces $5.0\,\mathrm{mV}$ across the inner pair. The resistivity, in "
    r"$\mathrm{\Omega\,cm}$, is",
    [], "6.0 to 6.6",
    r"For a semi-infinite bulk sample with equally spaced collinear probes the standard result is "
    r"$\rho=2\pi s\left(V/I\right)$. Here $V/I=5.0\,\Omega$ and $s=2.0\times10^{-3}\,\mathrm{m}$, "
    r"giving $\rho=2\pi\times2.0\times10^{-3}\times5.0=6.28\times10^{-2}\,\mathrm{\Omega\,m}$, "
    r"which is $6.28\,\mathrm{\Omega\,cm}$. The entire point of the four-probe geometry is that "
    r"the current-carrying and voltage-sensing paths are SEPARATE, so the contact resistance at "
    r"the probe tips - often comparable to or larger than the sample resistance itself - carries "
    r"no measurement current and drops out. A two-probe measurement cannot make that separation "
    r"and systematically overestimates $\rho$. The geometry matters: for a THIN sheet of thickness "
    r"$t\ll s$ the formula changes entirely to $\rho=\dfrac{\pi t}{\ln2}\left(V/I\right)=4.532\,t"
    r"\left(V/I\right)$, with no dependence on the probe spacing at all, and applying the bulk "
    r"formula to a thin film is a serious and common error.",
    ["four-probe", "resistivity", "contact resistance", "sheet resistance"])

# ------------------------------------------------------------------ 09 MSQ
add("mathphys", "systematic-vs-random-error", "MSQ",
    r"Which of the following statements about SYSTEMATIC and RANDOM errors are CORRECT?",
    [r"The standard deviation of repeated readings estimates the systematic error",
     r"Averaging many repeated readings reduces random error but not systematic error",
     r"A zero-offset in an instrument is a systematic error",
     r"Systematic errors can shift a result far outside its quoted statistical uncertainty"],
    [1, 2, 3],
    r"Random errors fluctuate in sign from reading to reading, so the standard error of the mean "
    r"falls as $\sigma/\sqrt{n}$ and averaging genuinely helps. Systematic errors bias every "
    r"reading in the SAME direction and are entirely untouched by repetition - a miscalibrated "
    r"scale or an uncorrected zero offset shifts the thousandth reading exactly as much as the "
    r"first. The false statement is the FIRST: the scatter of repeated readings characterises only "
    r"the RANDOM component and is completely blind to a systematic bias, which is why a "
    r"beautifully reproducible measurement can still be badly wrong. This is the most dangerous "
    r"failure mode in precision physics, because shrinking error bars create false confidence; the "
    r"historical drift of successive measurements of the electron charge after Millikan's slightly "
    r"low viscosity value is the classic cautionary tale. Systematic errors are hunted down by "
    r"changing the method, not by taking more data: recalibrating against a standard, reversing "
    r"the apparatus, or measuring the same quantity by an independent technique.",
    ["systematic error", "random error", "standard error of the mean", "calibration"])

# ------------------------------------------------------------------ 10 MCQ
add("mathphys", "error-propagation-power-law", "MCQ",
    r"A quantity is computed as $Z=X^{2}/Y^{3}$. The fractional uncertainties are "
    r"$\Delta X/X=1\%$ and $\Delta Y/Y=2\%$, and the errors are independent. The fractional "
    r"uncertainty in $Z$ is closest to",
    [r"$8\%$", r"$6.3\%$", r"$3\%$", r"$5\%$"],
    1,
    r"For a product of powers $Z=X^{a}Y^{b}$ the fractional uncertainties combine as "
    r"$\left(\dfrac{\Delta Z}{Z}\right)^{2}=\left(a\dfrac{\Delta X}{X}\right)^{2}"
    r"+\left(b\dfrac{\Delta Y}{Y}\right)^{2}$. The exponents multiply the fractional errors BEFORE "
    r"squaring, so here $\Delta Z/Z=\sqrt{\left(2\times1\right)^{2}+\left(3\times2\right)^{2}}"
    r"=\sqrt{4+36}=6.3\%$. Option A is the trap of adding the contributions LINEARLY, "
    r"$2+6=8\%$, which is the correct rule only for errors that are fully correlated and is an "
    r"overestimate for independent ones. Option C both forgets the exponents AND adds linearly, "
    r"$1+2=3\%$. Two structural "
    r"points are worth extracting. First, the quadrature sum is dominated by the largest term: the "
    r"$6\%$ from $Y$ swamps the $2\%$ from $X$, so effort spent improving the measurement of $X$ "
    r"would be almost wasted. Second, the SIGN of the exponent is irrelevant to the magnitude, so "
    r"$Y^{-3}$ and $Y^{3}$ propagate identically - though the correlation structure would differ "
    r"if $X$ and $Y$ were not independent.",
    ["error propagation", "quadrature", "power law", "dominant term"])

# ------------------------------------------------------------------ 11 MCQ
add("electronics", "lock-in-detection", "MCQ",
    r"A lock-in amplifier recovers a small signal buried in noise by multiplying the input by a "
    r"reference at frequency $f_0$ and then low-pass filtering. Its noise rejection arises "
    r"principally because",
    [r"the multiplication amplifies only components at $f_0$ by a large factor",
     r"the output filter's narrow bandwidth passes only noise within a tiny band around $f_0$",
     r"the reference signal cancels the noise by destructive interference",
     r"phase-sensitive detection removes all noise regardless of frequency"],
    1,
    r"Multiplying an input component at $f$ by a reference at $f_0$ produces sum and difference "
    r"terms at $f+f_0$ and $f-f_0$. Only components with $f$ very close to $f_0$ yield a near-DC "
    r"difference term that survives the output low-pass filter; everything else is shifted away and "
    r"rejected. The effective noise bandwidth of a first-order filter with time constant $\tau$ is "
    r"$1/4\tau$, so a $100\,\mathrm{ms}$ time constant gives an equivalent bandwidth of just "
    r"$2.5\,\mathrm{Hz}$ - and since noise power scales with bandwidth, this is what delivers "
    r"enormous improvements in signal-to-noise ratio. Option A misidentifies the mechanism as "
    r"selective GAIN; the multiplier applies no frequency-dependent gain whatsoever, it merely "
    r"translates frequencies, and the selectivity lives entirely in the filter that follows. The "
    r"technique also explains why experiments deliberately CHOP or modulate a signal: it moves the "
    r"measurement away from DC into a quiet spectral region, escaping $1/f$ flicker noise and "
    r"slow drift, which no amount of averaging at DC could remove.",
    ["lock-in amplifier", "phase-sensitive detection", "noise bandwidth", "1/f noise"])

# ------------------------------------------------------------------ 12 NAT
add("mathphys", "screw-gauge-least-count", "NAT",
    r"A screw gauge has a pitch of $0.5\,\mathrm{mm}$ and $100$ divisions on its circular scale, "
    r"but suffers a ZERO ERROR of $+3$ circular divisions. A reading shows main scale "
    r"$2.5\,\mathrm{mm}$ and circular scale $68$ divisions. The corrected diameter, in mm to three "
    r"decimal places, is",
    [], "2.820 to 2.830",
    r"The least count is the pitch divided by the number of circular divisions, "
    r"$0.5/100=0.005\,\mathrm{mm}$. The observed reading is "
    r"$2.5+68\times0.005=2.5+0.340=2.840\,\mathrm{mm}$. A zero error of $+3$ divisions means the "
    r"instrument reads $3\times0.005=0.015\,\mathrm{mm}$ too HIGH when its jaws are closed, so the "
    r"correction is SUBTRACTED: $2.840-0.015=2.825\,\mathrm{mm}$. The sign convention is where "
    r"most marks are lost, and the reliable way to fix it is to reason from the closed-jaws state "
    r"rather than memorising a rule - if the gauge shows a positive value when it should show "
    r"zero, every subsequent reading inherits that excess and must have it removed. Note that a "
    r"zero error is a SYSTEMATIC effect: it is identical on every reading, so averaging repeated "
    r"measurements will never reveal or reduce it, and it is corrected only by the separate "
    r"closed-jaws calibration. Note also that the pitch is $0.5\,\mathrm{mm}$, not $1\,\mathrm{mm}$; "
    r"assuming a unit pitch doubles the least count and gives $3.14\,\mathrm{mm}$.",
    ["least count", "screw gauge", "zero error", "systematic correction"])

# ---------------------------------------------------------------- guards
assert len(Q) == 12, len(Q)
KEYPLAN = "BDACB"  # MCQ answer letters in question order (Q02, Q05, Q07, Q10, Q11)
mcq = [q for q in Q if q["type"] == "MCQ"]
letters = "".join("ABCD"[q["ans"]] for q in mcq)

tally = {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
print("type tally:", tally)
print("MCQ key string:", letters, "(%d MCQ)" % len(mcq))
assert letters == KEYPLAN, (letters, KEYPLAN)

# no adjacent repeats among MCQ keys; no letter used more than twice in 5 MCQs
for i in range(len(letters) - 1):
    assert letters[i] != letters[i + 1], ("adjacent MCQ key repeat", i)
cnt = {c: letters.count(c) for c in "ABCD"}
assert max(cnt.values()) <= 2, cnt

ids = set()
subs = set()
for q in Q:
    assert q["id"] not in ids
    ids.add(q["id"])
    assert q["sub"] not in subs, q["sub"]
    subs.add(q["sub"])
    assert q["marks"] == 2 and q["diff"] == "apex" and q["figSvg"] == ""
    assert q["correctMarks"] == 2
    if q["type"] == "MCQ":
        assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, q["id"]
        assert isinstance(q["ans"], int) and 0 <= q["ans"] <= 3
        assert q["wrongMarks"] == 0.66, q["id"]
    elif q["type"] == "MSQ":
        assert len(q["opts"]) == 4 and len(set(q["opts"])) == 4, q["id"]
        assert isinstance(q["ans"], list) and 2 <= len(q["ans"]) <= 3, q["id"]
        assert q["wrongMarks"] == 0, q["id"]
        # MSQ correct answers must not all sit at the same position pattern
    else:
        assert q["opts"] == [] and isinstance(q["ans"], str), q["id"]
        assert " to " in q["ans"] and "e" not in q["ans"].replace("to", ""), q["id"]
        lo, hi = [float(v) for v in q["ans"].split(" to ")]
        assert lo < hi, q["id"]
        assert q["wrongMarks"] == 0, q["id"]
    blob = q["stem"] + q["sol"] + "".join(q["opts"])
    assert blob.count("$") % 2 == 0, q["id"]
    assert not re.search(r"[\t\b\f\v\r]", blob), q["id"]
    assert len(q["sol"]) >= 400, (q["id"], len(q["sol"]))
    assert "PLACEHOLDER" not in blob
    if q["type"] == "MCQ":
        me = "ABCD"[q["ans"]]
        for m in re.findall(r"[Oo]ption ([A-D])", q["sol"]):
            assert m != me, (q["id"], "sol names its own letter", me)

# MSQ false-option positions must not all coincide
false_pos = []
for q in Q:
    if q["type"] == "MSQ":
        f = [i for i in range(4) if i not in q["ans"]]
        false_pos.append(tuple(f))
assert len(set(false_pos)) == len(false_pos), ("MSQ false options at identical positions", false_pos)

lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1
print("lane mix:", lanes)
print("MSQ false-option positions:", false_pos)

BANK = {
    "id": "pf-apex-nf-20",
    "label": "APEX TEXT XX \u2014 Experimental Techniques & Data Analysis (no figures \u00b7 12 Q)",
    "series": "APEX-NF",
    "stage": "N20",
    "minted": "2026-08-26",
    "aiGenerated": True,
    "note": "Closes the largest coverage gap in the apex fleet: before this bank the 396 "
            "apex questions contained exactly one experimental-technique item. Least-squares "
            "fitting and slope uncertainty, Poisson counting precision, non-paralysable detector "
            "dead time, Johnson and shot noise, Nyquist aliasing, ADC quantisation SNR, "
            "inverse-variance weighted means, four-probe resistivity, systematic versus random "
            "error, quadrature propagation through a power law, lock-in detection, and a screw "
            "gauge with a zero error. Experimental Techniques & Data Analysis is a named CSIR "
            "syllabus unit and live GATE material. AI-generated practice, not a past paper.",
    "durationSec": 2400,
    "totalQ": 12,
    "maxScore": 24,
    "figCount": 0,
    "partCounts": {"TXT": 12},
    "typeTally": tally,
    "questions": Q,
}

body = ('window.FORGE_BANKS = window.FORGE_BANKS || {};\n'
        'window.FORGE_BANKS["pf-apex-nf-20"] = '
        + json.dumps(BANK, ensure_ascii=False, indent=2) + ';\n')
path = "/home/user/paperforge-bank-apex-nf20.js"
with open(path, "w", encoding="utf-8") as f:
    f.write(body)
print("wrote %s  (%d bytes)" % (path, len(body.encode("utf-8"))))
