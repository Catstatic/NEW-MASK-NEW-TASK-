
/* ---------------------------------------------------------------------
   APEX FORGE TIER (stage T2) - appended 2026-08-26.
   diff:"forge" is a NEW tier, displayed as APEX and scored +5 / -1.25
   (true CSIR Part C marking, with negative). The pre-existing
   seed/standard/apex problems are untouched.
   --------------------------------------------------------------------- */
EL.meta.scheme.forge = { p: 5, n: -1.25 };
EL.mocks.push({
  "id": "TF-EL-A1",
  "lane": "electronics",
  "title": "APEX FORGE I - Virtual Ground, Slew Limits, ENOB & Barkhausen",
  "focus": [
    "adc-dac",
    "bjt-fet-amplifiers",
    "digital-logic",
    "diode-circuits",
    "opamp",
    "oscillators"
  ],
  "minutes": 40,
  "maxScore": 60.0,
  "tier": "forge",
  "problems": [
    {
      "id": "TF-EL-A1-Q01",
      "sub": "opamp",
      "concept": "inverting-amp-input-impedance",
      "diff": "forge",
      "q": "An ideal op-amp inverting amplifier uses $R_{\\mathrm{in}}=10\\,\\mathrm{k\\Omega}$ and $R_f=100\\,\\mathrm{k\\Omega}$. Its voltage gain and INPUT impedance are",
      "o": [
        "$-10$ and infinite",
        "$-10$ and $10\\,\\mathrm{k\\Omega}$",
        "$+11$ and $10\\,\\mathrm{k\\Omega}$",
        "$-10$ and $100\\,\\mathrm{k\\Omega}$"
      ],
      "a": 1,
      "sol": "The gain is $-R_f/R_{\\mathrm{in}}=-10$. The input impedance is the more discriminating half of the question: negative feedback holds the inverting node at a VIRTUAL GROUND, so the source sees $R_{\\mathrm{in}}$ to ground and nothing more, giving exactly $10\\,\\mathrm{k\\Omega}$. Option A is the trap, and it conflates two different things - the op-amp's own differential input impedance is indeed enormous, but the CIRCUIT's input impedance is set by the resistor in front of it. This is the practical reason to prefer the NON-inverting topology when driving from a high-impedance source: there the signal goes straight to the op-amp's own input and the circuit impedance really is very large, at the cost of the gain being $1+R_f/R_1$ rather than $-R_f/R_1$, so unity gain is the minimum achievable. Option C quotes the non-inverting gain for these resistor values. The virtual ground also makes the inverting configuration a natural current-to-voltage converter, which is how photodiodes are almost always read out.",
      "vfy": "Gain = -Rf/Rin = -100k/10k = -10. Virtual ground -> Zin = Rin = 10k exactly. Non-inverting version would give 1+Rf/R1 = 11 with very high Zin."
    },
    {
      "id": "TF-EL-A1-Q02",
      "sub": "opamp",
      "concept": "slew-rate-full-power-bandwidth",
      "diff": "forge",
      "q": "An op-amp has a slew rate of $0.5\\,\\mathrm{V/\\mu s}$. Driving a $10\\,\\mathrm{V}$ PEAK sine wave, the maximum undistorted frequency is closest to",
      "o": [
        "$8\\,\\mathrm{kHz}$",
        "$50\\,\\mathrm{kHz}$",
        "$80\\,\\mathrm{kHz}$",
        "$5\\,\\mathrm{kHz}$"
      ],
      "a": 0,
      "sol": "The maximum rate of change of $V_p\\sin\\left(2\\pi ft\\right)$ is $2\\pi fV_p$, occurring at the zero crossing. Setting this equal to the slew rate gives the full-power bandwidth $f_{\\max}=\\dfrac{SR}{2\\pi V_p}=\\dfrac{0.5\\times10^{6}}{2\\pi\\times10}=7.96\\,\\mathrm{kHz}$. Option B is the trap of omitting the factor $2\\pi$, computing $SR/V_p=50\\,\\mathrm{kHz}$, and it overestimates the usable bandwidth by more than six times - the difference between a design that works and one that produces a triangular wave. Slew-rate limiting is a LARGE-SIGNAL, nonlinear effect and is quite distinct from the small-signal gain-bandwidth product: an op-amp may have a gain-bandwidth of several megahertz yet still be unable to deliver a ten-volt swing above eight kilohertz. The practical consequences follow directly - reducing the amplitude raises the achievable frequency proportionally, so the same device handles a one-volt peak to nearly eighty kilohertz, which is option C and the answer to a different question.",
      "vfy": "f_max = SR/(2 pi Vp) = 0.5e6/(2 pi * 10) = 7957.7 Hz ~ 8 kHz. Omitting 2pi gives 50 kHz. At Vp = 1 V: 79.6 kHz. Distinct from small-signal GBW."
    },
    {
      "id": "TF-EL-A1-Q03",
      "sub": "opamp",
      "concept": "opamp-integrator-time-constant",
      "diff": "forge",
      "q": "An op-amp integrator has $R=10\\,\\mathrm{k\\Omega}$ and $C=100\\,\\mathrm{nF}$. A $1\\,\\mathrm{V}$ step is applied at $t=0$ with the capacitor initially uncharged. The output after $2\\,\\mathrm{ms}$ is",
      "o": [
        "$+2\\,\\mathrm{V}$",
        "$-1\\,\\mathrm{V}$",
        "$-0.5\\,\\mathrm{V}$",
        "$-2\\,\\mathrm{V}$"
      ],
      "a": 3,
      "sol": "The ideal integrator gives $V_o=-\\dfrac{1}{RC}\\displaystyle\\int V_{\\mathrm{in}}\\,dt$. Here $RC=10^{4}\\times10^{-7}=10^{-3}\\,\\mathrm{s}$, so a constant $1\\,\\mathrm{V}$ input produces a ramp of slope $-1\\,\\mathrm{V/ms}$, reaching $-2\\,\\mathrm{V}$ after two milliseconds. Option A is the trap of dropping the inversion, which the inverting topology guarantees; option C is the reciprocal error of multiplying by $RC$ rather than dividing. The result is worth reading physically: an integrator's output grows WITHOUT BOUND for a sustained DC input, so any real circuit saturates at the supply rail. That is why practical integrators place a large resistor across the capacitor to bleed away the DC component, converting the circuit into a low-pass filter with a finite DC gain and making it stable against the op-amp's own input offset voltage and bias current, which would otherwise integrate up and drive the output to a rail with no signal present at all.",
      "vfy": "RC = 10k * 100nF = 1 ms. Vo = -(1/RC) int Vin dt = -(1/1ms)(1V)(2ms) = -2 V. Slope -1 V/ms. Real integrators need a shunt R across C to bound the DC gain."
    },
    {
      "id": "TF-EL-A1-Q04",
      "sub": "bjt-fet-amplifiers",
      "concept": "emitter-degeneration-gain",
      "diff": "forge",
      "q": "A common-emitter amplifier runs at $I_C=1\\,\\mathrm{mA}$ with $R_C=5\\,\\mathrm{k\\Omega}$ and an UNBYPASSED emitter resistor $R_E=100\\,\\Omega$. Taking $V_T=25.9\\,\\mathrm{mV}$, the voltage gain is closest to",
      "o": [
        "$-193$",
        "$-50$",
        "$-40$",
        "$-5$"
      ],
      "a": 2,
      "sol": "The transconductance is $g_m=I_C/V_T=1\\,\\mathrm{mA}/25.9\\,\\mathrm{mV}=38.7\\,\\mathrm{mA/V}$. With emitter degeneration the gain becomes $A_v=\\dfrac{-g_mR_C}{1+g_mR_E}=\\dfrac{-193.4}{1+3.87}=-39.7$, so about $-40$. Option A is the trap of ignoring $R_E$ altogether, which is what one would compute for a fully BYPASSED emitter resistor; the stem specifies unbypassed, and that single word changes the answer by a factor of five. Option B is the asymptotic approximation $-R_C/R_E=-50$, which is what the gain tends to when $g_mR_E\\gg1$; here $g_mR_E=3.87$ is only moderately larger than one, so the approximation overestimates by about twenty-five percent. It is a genuinely useful shortcut, but knowing WHEN it applies is the point. Degeneration is deliberate local negative feedback: it trades gain for a gain that depends on a resistor RATIO rather than on $g_m$, and is therefore far less sensitive to temperature, to bias drift and to device-to-device variation, while also widening the bandwidth and raising the input impedance.",
      "vfy": "gm = 1mA/25.9mV = 38.61 mA/V. Av = -gm Rc/(1+gm Re) = -193.05/(1+3.861) = -39.7. Bypassed: -193. Asymptote -Rc/Re = -50 valid only when gm*Re >> 1 (here 3.86)."
    },
    {
      "id": "TF-EL-A1-Q05",
      "sub": "bjt-fet-amplifiers",
      "concept": "cs-amplifier-transconductance",
      "diff": "forge",
      "q": "For a MOSFET in saturation, the transconductance $g_m=\\dfrac{2I_D}{V_{GS}-V_{th}}$. If the drain current is QUADRUPLED by increasing the overdrive voltage at fixed device geometry, $g_m$",
      "o": [
        "quadruples",
        "doubles",
        "is unchanged",
        "halves"
      ],
      "a": 1,
      "sol": "In saturation $I_D=\\tfrac12k\\left(V_{GS}-V_{th}\\right)^{2}$, so quadrupling $I_D$ requires DOUBLING the overdrive. Substituting into $g_m=2I_D/\\left(V_{GS}-V_{th}\\right)$ gives a numerator multiplied by four and a denominator multiplied by two, so $g_m$ doubles. Equivalently $g_m=\\sqrt{2kI_D}$, showing directly that $g_m\\propto\\sqrt{I_D}$. Option A is the trap of reading the formula as though the overdrive were held constant, which it cannot be if the geometry is fixed and the current changes. This square-root law is the crucial contrast with the BIPOLAR transistor, where $g_m=I_C/V_T$ is strictly LINEAR in current. That difference is why a BJT delivers substantially more transconductance per unit bias current, and it remains the reason bipolar input stages persist in low-noise and precision analogue design even in predominantly CMOS processes. The comparison also explains why MOSFET amplifiers are biased at much larger currents to reach comparable gain, and why the subthreshold region, where the MOSFET becomes exponential and BJT-like, is prized in ultra-low-power design.",
      "vfy": "Id = 0.5 k (Vov)^2 -> 4x Id needs 2x Vov. gm = 2Id/Vov -> (4/2) = 2x. Equivalently gm = sqrt(2 k Id) ~ sqrt(Id). BJT contrast: gm = Ic/VT is linear in current."
    },
    {
      "id": "TF-EL-A1-Q06",
      "sub": "digital-logic",
      "concept": "mod-n-counter-flipflops",
      "diff": "forge",
      "q": "The minimum number of flip-flops required to build a MOD-60 counter is",
      "o": [
        "$5$",
        "$60$",
        "$6$",
        "$7$"
      ],
      "a": 2,
      "sol": "An $n$-bit counter has $2^{n}$ distinct states, so a mod-$N$ counter needs the smallest $n$ with $2^{n}\\geq N$. Here $2^{5}=32<60$ while $2^{6}=64\\geq60$, so six flip-flops are required, with four of the sixty-four states unused and normally eliminated by decoding the count of sixty back to a synchronous reset. Option A is the trap of computing $\\log_2 60=5.9$ and truncating rather than rounding UP; the ceiling is not a stylistic detail but the difference between a counter that reaches sixty and one that cannot exceed thirty-one. Option B confuses states with storage elements and would describe a one-hot ring counter, which does use one flip-flop per state and is occasionally chosen for its trivially simple, glitch-free decoding despite the enormous cost in registers. The mod-60 counter is the classic divider in a digital clock, taking one pulse per second down to one per minute; a full clock chains mod-60, mod-60 and mod-12 or mod-24 stages, and the unused states are exactly why such designs must guarantee recovery from an illegal power-up state.",
      "vfy": "Need 2^n >= 60: 2^5 = 32 < 60, 2^6 = 64 >= 60 -> n = 6. ceil(log2(60)) = 6. Ring counter would use 60 flip-flops (one-hot)."
    },
    {
      "id": "TF-EL-A1-Q07",
      "sub": "adc-dac",
      "concept": "adc-snr-quantisation",
      "diff": "forge",
      "q": "The ideal signal-to-noise ratio of an $n$-bit ADC is $\\left(6.02n+1.76\\right)\\,\\mathrm{dB}$. A converter measured at $68\\,\\mathrm{dB}$ SNR has an effective number of bits closest to",
      "o": [
        "$12.0$",
        "$11.3$",
        "$10.0$",
        "$11.0$"
      ],
      "a": 3,
      "sol": "Inverting the relation gives $\\mathrm{ENOB}=\\dfrac{\\mathrm{SNR}-1.76}{6.02}=\\dfrac{66.24}{6.02}=11.0$. Option B is the trap of dividing the raw SNR by $6.02$ and dropping the $1.76\\,\\mathrm{dB}$ offset, which gives $11.3$ and flatters the converter by a third of a bit. ENOB is the honest figure of merit for a real converter: a device SOLD as twelve-bit, whose ideal SNR would be $6.02\\times12+1.76=74.0\\,\\mathrm{dB}$, is delivering only eleven bits of genuine resolution once its own noise, distortion and differential nonlinearity are counted, so the bottom bit is meaningless. Option A is the trap of quoting the nameplate resolution rather than the measured performance, and the gap between the two is exactly what this specification exists to expose. The $6.02\\,\\mathrm{dB}$ per bit follows from the quantisation noise power $\\Delta^{2}/12$ with $\\Delta$ the LSB step, and the $1.76\\,\\mathrm{dB}$ from the ratio of a full-scale sine's RMS value to that noise.",
      "vfy": "ENOB = (SNR - 1.76)/6.02 = (68-1.76)/6.02 = 11.00. Ideal 12-bit SNR = 6.02*12+1.76 = 74.00 dB. Quantisation noise power = Delta^2/12."
    },
    {
      "id": "TF-EL-A1-Q08",
      "sub": "oscillators",
      "concept": "wien-bridge-gain-condition",
      "diff": "forge",
      "q": "A Wien-bridge oscillator uses $R=10\\,\\mathrm{k\\Omega}$ and $C=10\\,\\mathrm{nF}$. Its oscillation frequency and the required amplifier gain are",
      "o": [
        "$1.59\\,\\mathrm{kHz}$ and $3$",
        "$1.59\\,\\mathrm{kHz}$ and $29$",
        "$0.65\\,\\mathrm{kHz}$ and $3$",
        "$15.9\\,\\mathrm{kHz}$ and $3$"
      ],
      "a": 0,
      "sol": "At the Wien network's resonance the feedback fraction is real and equal to $\\tfrac13$, so the Barkhausen condition $\\left|A\\beta\\right|=1$ demands a gain of exactly $3$, achieved with $R_f/R_1=2$. The frequency is $f=\\dfrac{1}{2\\pi RC}=\\dfrac{1}{2\\pi\\times10^{4}\\times10^{-8}}=1.59\\,\\mathrm{kHz}$. Option B is the trap: $29$ is the gain required by the RC PHASE-SHIFT oscillator, a different topology whose three cascaded sections attenuate by $1/29$ and which oscillates at $1/\\left(2\\pi RC\\sqrt6\\right)$, or $0.65\\,\\mathrm{kHz}$ for these components - the frequency quoted in option C. The two circuits are routinely confused because both are RC oscillators built around a single amplifier. The requirement that the gain be EXACTLY three is the practical difficulty with the Wien bridge: slightly less and oscillation dies, slightly more and the output clips. Every real implementation therefore includes automatic gain control, traditionally a small incandescent lamp in the feedback leg whose resistance rises with amplitude, which is what made the original Hewlett-Packard audio oscillator practical.",
      "vfy": "f = 1/(2 pi RC) = 1/(2 pi 1e4 1e-8) = 1591.5 Hz. Wien beta = 1/3 -> gain exactly 3 (Rf/R1 = 2). RC phase-shift: gain 29, f = 1/(2 pi RC sqrt6) = 649.7 Hz."
    },
    {
      "id": "TF-EL-A1-Q09",
      "sub": "diode-circuits",
      "concept": "zener-shunt-regulator-current",
      "diff": "forge",
      "q": "A Zener shunt regulator has $V_{\\mathrm{in}}=15\\,\\mathrm{V}$, $V_Z=10\\,\\mathrm{V}$, series resistor $R_S=200\\,\\Omega$ and load current $10\\,\\mathrm{mA}$. The current through the Zener is",
      "o": [
        "$25\\,\\mathrm{mA}$",
        "$10\\,\\mathrm{mA}$",
        "$35\\,\\mathrm{mA}$",
        "$15\\,\\mathrm{mA}$"
      ],
      "a": 3,
      "sol": "The series resistor carries $\\dfrac{V_{\\mathrm{in}}-V_Z}{R_S}=\\dfrac{5}{200}=25\\,\\mathrm{mA}$. That current divides at the node between the load and the Zener, so $I_Z=25-10=15\\,\\mathrm{mA}$. Option A is the trap of reporting the total series current without subtracting the load, and option C adds the load instead of subtracting it, which violates Kirchhoff's current law at the node. The design insight is that the Zener absorbs whatever the load does not take, so it dissipates MOST at NO load - here the full $25\\,\\mathrm{mA}$, or $250\\,\\mathrm{mW}$, which is the worst case the power rating must survive. The regulator fails in the opposite limit too: if the load were to demand more than $25\\,\\mathrm{mA}$, the Zener current would fall to zero, the diode would leave breakdown and the output would sag below $10\\,\\mathrm{V}$, so $R_S$ must be chosen small enough to supply the maximum load while keeping the no-load dissipation within rating.",
      "vfy": "I_series = (15-10)/200 = 25 mA. Iz = 25 - 10 = 15 mA. No-load worst case Iz = 25 mA -> 250 mW. Regulation lost if load > 25 mA."
    },
    {
      "id": "TF-EL-A1-Q10",
      "sub": "digital-logic",
      "concept": "universal-gate-xor-count",
      "diff": "forge",
      "q": "The minimum number of 2-input NAND gates required to implement a 2-input XOR function is",
      "o": [
        "$5$",
        "$4$",
        "$6$",
        "$3$"
      ],
      "a": 1,
      "sol": "The standard minimal realisation uses four NAND gates. Writing $G_1=\\overline{AB}$, then $G_2=\\overline{AG_1}$ and $G_3=\\overline{BG_1}$, and finally $G_4=\\overline{G_2G_3}$, expansion gives $A\\bar{B}+\\bar{A}B$, which is XOR. Option A, five, is what one obtains from the naive route of building the sum-of-products expression $A\\bar{B}+\\bar{A}B$ with separate inverters, and it is a perfectly correct circuit - just not minimal. Recognising that $G_1$ can be SHARED as the input to both middle gates is the whole trick, and it is the kind of factoring that distinguishes a working design from an efficient one. NAND is functionally complete, meaning any Boolean function whatsoever can be built from it alone, which is why it is the workhorse primitive of CMOS logic: a NAND needs only four transistors and, unlike AND, requires no output inverter, since CMOS gates are naturally inverting. NOR is equally universal, and XOR by contrast is NOT, because it can never produce a constant output independent of its inputs.",
      "vfy": "4 NAND: G1 = NAND(A,B); G2 = NAND(A,G1); G3 = NAND(B,G1); G4 = NAND(G2,G3) = A xor B. Naive SOP with inverters needs 5. NAND and NOR are universal; XOR is not."
    },
    {
      "id": "TF-EL-A1-Q11",
      "sub": "adc-dac",
      "concept": "dac-resolution-step",
      "diff": "forge",
      "q": "A $12$-bit DAC has a full-scale output of $10\\,\\mathrm{V}$. Its resolution (one LSB step) is",
      "o": [
        "$4.88\\,\\mathrm{mV}$",
        "$0.83\\,\\mathrm{mV}$",
        "$2.44\\,\\mathrm{mV}$",
        "$1.22\\,\\mathrm{mV}$"
      ],
      "a": 2,
      "sol": "A $12$-bit converter divides the full-scale range into $2^{12}=4096$ steps, so one LSB is $10/4096=2.441\\,\\mathrm{mV}$. Option D is the trap of using $2^{13}$ or of halving the correct answer, an easy slip when the half-LSB quantisation error is also in play - that error is $\\pm1.22\\,\\mathrm{mV}$, genuinely half an LSB, and it is a different quantity from the step size itself. Option A corresponds to eleven bits. A subtlety worth knowing is that some datasheets quote the step as $V_{FS}/\\left(2^{n}-1\\right)=10/4095=2.442\\,\\mathrm{mV}$, on the grounds that the largest output code is $4095$ rather than $4096$; the difference is under a tenth of a percent here and immaterial in practice, but it explains apparent discrepancies between sources. The resolution should never be confused with ACCURACY: a converter may resolve to $2.44\\,\\mathrm{mV}$ while its integral nonlinearity, offset and gain errors leave it accurate only to several LSBs.",
      "vfy": "LSB = 10/2^12 = 10/4096 = 2.4414 mV. Half-LSB quantisation error = 1.22 mV. 11-bit would give 4.88 mV. Alternative convention 10/4095 = 2.4420 mV."
    },
    {
      "id": "TF-EL-A1-Q12",
      "sub": "oscillators",
      "concept": "barkhausen-phase-condition",
      "diff": "forge",
      "q": "For sustained sinusoidal oscillation, the Barkhausen criterion requires the loop gain $A\\beta$ to satisfy",
      "o": [
        "$\\left|A\\beta\\right|=1$ with a total phase of $0^\\circ$ (or $360^\\circ$)",
        "$\\left|A\\beta\\right|=1$ with a phase of $180^\\circ$",
        "$\\left|A\\beta\\right|>1$ with any phase",
        "$\\left|A\\beta\\right|<1$ with a phase of $0^\\circ$"
      ],
      "a": 0,
      "sol": "Sustained oscillation requires the signal returning around the loop to reproduce itself exactly in both magnitude and phase, so $A\\beta=1$ as a COMPLEX quantity: unit magnitude and a total phase shift of zero, equivalently a whole multiple of $360^\\circ$. Option B is the trap and it is subtle, because an inverting amplifier contributes $180^\\circ$ and the feedback network must then supply the REMAINING $180^\\circ$ to bring the total to $360^\\circ$; quoting the amplifier's contribution alone as though it were the criterion confuses a part with the whole. That is exactly how the RC phase-shift oscillator is built, with three cascaded sections each contributing about $60^\\circ$. In practice the loop gain is deliberately set slightly ABOVE unity so that oscillation STARTS from noise, since a loop gain of exactly one would merely sustain an amplitude that already existed; some nonlinearity, whether deliberate automatic gain control or simple clipping, then reduces the effective gain to unity at the operating amplitude. Option C ignores the phase condition, without which the feedback is not regenerative at all.",
      "vfy": "Barkhausen: A*beta = 1 complex, i.e. |A beta| = 1 AND total loop phase = 0 mod 360 deg. Inverting amp gives 180, network must add 180 (RC phase shift: 3 sections ~60 deg each). Start-up needs |A beta| slightly > 1."
    }
  ]
});
