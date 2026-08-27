window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-10"] = {
  "id": "pf-apex-nf-10",
  "label": "APEX TEXT X — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N10",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 10, weighted to the lightest lanes: relativity, thermodynamics and statistical mechanics x3 each. Transverse Doppler and beaming, relativistic force, Joule-Thomson inversion, free expansion, entropy generation, speed moments, the Schottky anomaly, the photon gas, Paschen-Back, London depth and Stirling. AI-generated practice, not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "NAT": 4,
    "MCQ": 5,
    "MSQ": 3
  },
  "questions": [
    {
      "id": "AN10-01",
      "lane": "relativity",
      "sub": "transverse-doppler",
      "type": "NAT",
      "stem": "A source emitting light of proper frequency $f_0$ moves at $v=0.600c$ across an observer's line of sight, so that at the moment of reception the source is at $90\\,{}^\\circ$ to that line in the OBSERVER's frame. The ratio $f_{\\mathrm{obs}}/f_0$ is (two decimal places)",
      "opts": [],
      "ans": "0.78 to 0.82",
      "sol": "In this geometry the radial velocity is instantaneously zero, so the entire effect is time dilation: the moving source's clock runs slow by $\\gamma$, giving $f_{\\mathrm{obs}}=\\dfrac{f_0}{\\gamma}$. With $\\gamma=\\dfrac{1}{\\sqrt{1-0.36}}=\\dfrac{1}{0.800}=1.25$, the ratio is $\\dfrac{1}{1.25}=0.80$ - a RED shift even though the source is neither approaching nor receding. Classical wave theory predicts no transverse shift whatever, so this is a purely relativistic signature and was the key test in the Ives-Stilwell experiment. Two traps: quoting $\\gamma=1.25$ itself, which inverts the shift into a blue one; and applying the longitudinal formula $\\sqrt{(1-\\beta)/(1+\\beta)}=0.50$, which belongs to a source receding straight away.",
      "tags": [
        "transverse Doppler",
        "time dilation",
        "Ives-Stilwell"
      ],
      "n": 1,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-02",
      "lane": "relativity",
      "sub": "aberration",
      "type": "MCQ",
      "stem": "A source at rest radiates ISOTROPICALLY. The same source is now observed in a laboratory frame in which it moves at a speed very close to $c$, with Lorentz factor $\\gamma\\gg1$. In the laboratory the emitted radiation is",
      "opts": [
        "still isotropic, since the number of photons cannot depend on the observer",
        "concentrated in the BACKWARD direction, opposite to the motion",
        "unchanged in direction, but shifted uniformly in frequency",
        "beamed into a narrow forward cone of half-angle of order $1/\\gamma$"
      ],
      "ans": 3,
      "sol": "Aberration transforms emission angles as $\\cos\\theta_{\\mathrm{lab}}=\\dfrac{\\cos\\theta'+\\beta}{1+\\beta\\cos\\theta'}$. A photon emitted sideways in the source frame, $\\theta'=90\\,{}^\\circ$, appears in the laboratory at $\\cos\\theta=\\beta$, that is $\\theta\\approx1/\\gamma$ for $\\gamma\\gg1$: HALF of all the radiation is squeezed into a forward cone of that half-angle. This relativistic headlight effect is why synchrotron sources are so intensely directional and why a relativistic jet pointed at us looks far brighter than one pointed away. Option A confuses photon NUMBER, which is indeed invariant, with their angular distribution, which is not; the same total is merely redistributed. Option C ignores aberration altogether, and B has the beaming backwards.",
      "tags": [
        "relativistic aberration",
        "headlight effect",
        "beaming"
      ],
      "n": 2,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN10-03",
      "lane": "relativity",
      "sub": "relativistic-dynamics",
      "type": "MSQ",
      "stem": "A particle of rest mass $m$ moves at relativistic speed under an applied force. Which statement(s) is/are CORRECT?",
      "opts": [
        "The acceleration is always parallel to the applied force",
        "The momentum is $\\mathbf{p}=\\gamma m\\mathbf{v}$, and Newton's law survives in the form $\\mathbf{F}=\\dfrac{d\\mathbf{p}}{dt}$",
        "Under a constant force applied from rest the speed approaches $c$ asymptotically but never reaches it, while the momentum grows without bound",
        "The kinetic energy is $(\\gamma-1)mc^{2}$, which reduces to $\\tfrac12mv^{2}$ when $v\\ll c$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B, C and D are the standard results: momentum and the force law keep their form provided $\\gamma$ is carried along, and expanding $(\\gamma-1)mc^{2}$ to order $v^{2}/c^{2}$ recovers the Newtonian kinetic energy. A is the trap. Differentiating $\\mathbf{p}=\\gamma m\\mathbf{v}$ gives a term in $\\dot\\gamma\\mathbf{v}$ as well as one in $\\dot{\\mathbf{v}}$, so $\\mathbf{F}=\\gamma m\\mathbf{a}+\\gamma^{3}m\\dfrac{(\\mathbf{v}\\cdot\\mathbf{a})}{c^{2}}\\mathbf{v}$. Force and acceleration are therefore parallel only in the two special cases $\\mathbf{F}\\parallel\\mathbf{v}$ and $\\mathbf{F}\\perp\\mathbf{v}$; in general the particle accelerates in a direction different from the push. The old device of a direction-dependent 'longitudinal' and 'transverse' mass was invented precisely to paper over this, and is best avoided.",
      "tags": [
        "relativistic dynamics",
        "force and acceleration",
        "kinetic energy"
      ],
      "n": 3,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-04",
      "lane": "thermo",
      "sub": "joule-thomson",
      "type": "MCQ",
      "stem": "A real gas is forced steadily through a porous plug from high to low pressure, thermally insulated from its surroundings. Which statement is CORRECT?",
      "opts": [
        "The gas always cools, whatever its initial temperature, which is the basis of gas liquefaction",
        "The process is isentropic, and the gas always cools on expanding",
        "The process is ISENTHALPIC, and the gas cools only if its initial temperature lies below the inversion temperature",
        "An ideal gas would also cool, because it does work pushing back the downstream fluid"
      ],
      "ans": 2,
      "sol": "Steady flow through the plug conserves enthalpy: the work $P_1V_1$ done pushing gas in equals $P_2V_2$ plus the change in internal energy, so $H_1=H_2$. This is emphatically NOT isentropic - throttling is irreversible and the entropy rises - which disposes of B. The sign of the temperature change is set by the Joule-Thomson coefficient $\\mu_{JT}=\\left(\\dfrac{\\partial T}{\\partial P}\\right)_H=\\dfrac{V}{C_P}\\left(T\\alpha-1\\right)$, which changes sign at the inversion temperature: below it the gas cools, above it the gas WARMS. Hydrogen and helium have inversion temperatures below room temperature and must be precooled before throttling will liquefy them, which is exactly why D is false. For an ideal gas $H$ depends on $T$ alone, so $\\mu_{JT}=0$ and there is no temperature change at all - the effect measures departures from ideality, ruling out C.",
      "tags": [
        "Joule-Thomson",
        "isenthalpic",
        "inversion temperature"
      ],
      "n": 4,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN10-05",
      "lane": "thermo",
      "sub": "free-expansion",
      "type": "MSQ",
      "stem": "An ideal gas of $n$ moles, initially confined to volume $V$ by a partition, expands freely into an evacuated chamber so that the final volume is $2V$. The container is rigid and thermally isolated. Which statement(s) is/are CORRECT?",
      "opts": [
        "No work is done by the gas, because the external pressure it expands against is zero",
        "The process is reversible, since no heat crosses the boundary",
        "The internal energy and hence the temperature of the gas are unchanged",
        "The entropy of the gas increases by $nR\\ln2$"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "With $W=0$ (nothing to push against) and $Q=0$ (isolated), the first law gives $\\Delta U=0$, and for an ideal gas $U$ depends only on $T$, so the temperature is unchanged - A and C hold. Entropy is a state function, so it may be computed along ANY convenient path between the same endpoints; choosing a reversible isotherm gives $\\Delta S=nR\\ln(V_2/V_1)=nR\\ln2>0$, and D holds. B is the trap: $Q=0$ makes the process ADIABATIC, not reversible. The two are quite different, and the positive entropy change proves it - a reversible adiabatic process is isentropic by definition. Free expansion is the textbook irreversible process; the gas will never spontaneously crowd back into half the vessel.",
      "tags": [
        "free expansion",
        "irreversibility",
        "entropy of mixing"
      ],
      "n": 5,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-06",
      "lane": "thermo",
      "sub": "entropy-irreversible",
      "type": "NAT",
      "stem": "A quantity of heat $Q=1200\\,\\mathrm{J}$ is conducted through a metal bar from a large reservoir at $T_h=400\\,\\mathrm{K}$ to a large reservoir at $T_c=300\\,\\mathrm{K}$. Both reservoirs are big enough that their temperatures do not change, and the bar returns to its initial state. The total entropy generated, in $\\mathrm{J\\,K^{-1}}$, is",
      "opts": [],
      "ans": "0.95 to 1.05",
      "sol": "The bar itself is unchanged, so all the entropy change belongs to the two reservoirs. The hot one loses $\\dfrac{Q}{T_h}=\\dfrac{1200}{400}=3.00\\,\\mathrm{J\\,K^{-1}}$ and the cold one gains $\\dfrac{Q}{T_c}=\\dfrac{1200}{300}=4.00\\,\\mathrm{J\\,K^{-1}}$, so $\\Delta S_{\\mathrm{tot}}=4.00-3.00=1.00\\,\\mathrm{J\\,K^{-1}}>0$, as the second law demands for a spontaneous process. Note that the SAME $Q$ appears in both terms - energy is conserved - but it is divided by different temperatures, and that asymmetry is the whole content of the calculation. Two traps: using the temperature DIFFERENCE, $Q/(T_h-T_c)=12$, and forgetting the sign of the hot reservoir's term to obtain $7.00$. The lost opportunity is measurable: a Carnot engine running between these reservoirs could have extracted $Q(1-T_c/T_h)=300\\,\\mathrm{J}$ of work, and $T_c\\Delta S_{\\mathrm{tot}}=300\\,\\mathrm{J}$ is exactly what conduction squandered.",
      "tags": [
        "entropy generation",
        "irreversible heat flow",
        "second law"
      ],
      "n": 6,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-07",
      "lane": "statmech",
      "sub": "speed-averages",
      "type": "NAT",
      "stem": "For the Maxwell-Boltzmann speed distribution the most probable, mean and root-mean-square speeds are $v_{mp}=\\sqrt{2k_BT/m}$, $\\bar{v}=\\sqrt{8k_BT/\\pi m}$ and $v_{rms}=\\sqrt{3k_BT/m}$. The ratio $v_{rms}/v_{mp}$ is (three decimal places)",
      "opts": [],
      "ans": "1.215 to 1.235",
      "sol": "The temperature and mass cancel, leaving a pure number: $\\dfrac{v_{rms}}{v_{mp}}=\\sqrt{\\dfrac{3}{2}}=1.225$. The full ordering is $v_{mp}<\\bar{v}<v_{rms}$, in the ratios $1:1.128:1.225$, and it can be read off without algebra - the distribution has a long high-speed tail, and successively higher moments weight that tail more heavily. The trap is answering $1.128$, which is $\\bar{v}/v_{mp}=\\sqrt{4/\\pi}$, or $3/2=1.5$ by forgetting the square root. Note that it is $v_{rms}$, not $\\bar{v}$, that enters the kinetic-theory pressure and the equipartition result $\\tfrac12m\\overline{v^{2}}=\\tfrac32k_BT$, because pressure involves the mean of the SQUARED speed.",
      "tags": [
        "Maxwell distribution",
        "speed moments",
        "kinetic theory"
      ],
      "n": 7,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-08",
      "lane": "statmech",
      "sub": "schottky-anomaly",
      "type": "MCQ",
      "stem": "A system consists of $N$ independent, distinguishable particles, each having exactly TWO non-degenerate energy levels separated by $\\Delta$. As the temperature is raised from near zero to far above $\\Delta/k_B$, the heat capacity",
      "opts": [
        "rises from zero, passes through a maximum near $k_BT\\approx0.42\\Delta$, and then falls back towards zero as $1/T^{2}$",
        "stays constant at $Nk_B$, by equipartition",
        "increases monotonically towards the classical value $\\tfrac32Nk_B$",
        "diverges at $k_BT=\\Delta$, signalling a phase transition"
      ],
      "ans": 0,
      "sol": "Both limits are forced to vanish, and for different reasons. At very low temperature the gap cannot be bridged - excitations are frozen out by the factor $e^{-\\Delta/k_BT}$ - so no energy can be absorbed. At very high temperature the two levels are EQUALLY populated and the system is saturated: further heating cannot raise the mean energy above $\\Delta/2$ per particle, so again $C\\to0$, falling as $1/T^{2}$. In between there must be a maximum, the Schottky anomaly, sitting near $k_BT\\approx0.42\\Delta$. Option C imports a result for translational degrees of freedom, which a two-level system does not possess; B misapplies equipartition, which requires a quadratic, continuously variable coordinate and fails outright for a bounded discrete spectrum. C confuses a smooth finite hump with a genuine singularity - independent particles cannot produce a phase transition. The bump is routinely seen in paramagnetic salts and in nuclear spin systems.",
      "tags": [
        "two-level system",
        "Schottky anomaly",
        "saturation"
      ],
      "n": 8,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN10-09",
      "lane": "statmech",
      "sub": "photon-gas",
      "type": "MSQ",
      "stem": "Black-body radiation in a cavity at temperature $T$ is treated as an ideal photon gas. Which statement(s) is/are CORRECT?",
      "opts": [
        "The photon number is conserved, so the gas has a non-zero chemical potential fixed by that constraint",
        "The energy density obeys $u\\propto T^{4}$",
        "The equilibrium photon number density varies as $T^{3}$",
        "The radiation pressure is $P=\\dfrac{u}{3}$, one third of the energy density"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "B is the Stefan-Boltzmann law in its energy-density form, C follows from integrating the Planck distribution over modes, and D is the standard result for an ultra-relativistic gas - note it is $u/3$, whereas a non-relativistic ideal gas gives $2u/3$. A is the trap, and it inverts the defining feature of the photon gas. Photons are freely created and destroyed by the cavity walls, so their number is NOT conserved; it is instead a thermodynamic variable that settles to whatever value minimises the free energy. Minimising with respect to $N$ gives precisely $\\mu=0$. That vanishing chemical potential is why the Bose-Einstein occupation reduces to the Planck form $1/(e^{h\\nu/k_BT}-1)$ with no fugacity factor, and why a photon gas can never undergo Bose-Einstein condensation - it simply thins out as it cools.",
      "tags": [
        "photon gas",
        "zero chemical potential",
        "radiation pressure"
      ],
      "n": 9,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-10",
      "lane": "atomic",
      "sub": "paschen-back",
      "type": "MCQ",
      "stem": "An atomic multiplet is observed in a magnetic field so strong that the interaction with the field greatly exceeds the spin-orbit coupling. In this Paschen-Back regime,",
      "opts": [
        "$J$ remains a good quantum number and the splitting is still governed by the Lande $g$-factor",
        "$\\mathbf{L}$ and $\\mathbf{S}$ decouple and precess independently about $\\mathbf{B}$, so the shift is $\\left(m_L+2m_S\\right)\\mu_BB$ and the complicated anomalous pattern collapses towards a simple triplet",
        "the splitting becomes independent of the field strength once the spin-orbit coupling is exceeded",
        "all magnetic sublevels merge back into a single unsplit line"
      ],
      "ans": 1,
      "sol": "At weak field the spin-orbit interaction dominates, $\\mathbf{L}$ and $\\mathbf{S}$ stay locked into $\\mathbf{J}$, and the anomalous Zeeman splittings are set by $g_J$ - the situation described in option A, which is the WEAK-field answer and therefore wrong here. Once the Zeeman energy is the larger term the coupling is broken: $\\mathbf{L}$ and $\\mathbf{S}$ each precess about $\\mathbf{B}$ on their own, $m_L$ and $m_S$ become the good quantum numbers, and the energy shift is $\\left(m_L+2m_S\\right)\\mu_BB$, the factor $2$ being the electron spin $g$-factor. Because $m_L+2m_S$ takes closely spaced integer values, the many anomalous components crowd together into something resembling the normal Zeeman triplet - a simplification at high field rather than a complication. The shift stays strictly proportional to $B$, ruling out C, and the levels remain split, ruling out D.",
      "tags": [
        "Paschen-Back effect",
        "strong field",
        "decoupling"
      ],
      "n": 10,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN10-11",
      "lane": "solid",
      "sub": "london-penetration",
      "type": "NAT",
      "stem": "In the London theory of superconductivity the magnetic penetration depth is $\\lambda_L=\\sqrt{\\dfrac{m}{\\mu_0ne^{2}}}$. For a superconducting-electron density $n=5.0\\times10^{28}\\,\\mathrm{m^{-3}}$, with $m=9.109\\times10^{-31}\\,\\mathrm{kg}$, $e=1.602\\times10^{-19}\\,\\mathrm{C}$ and $\\mu_0=4\\pi\\times10^{-7}\\,\\mathrm{H\\,m^{-1}}$, the value of $\\lambda_L$ in nanometres (one decimal place) is",
      "opts": [],
      "ans": "23.0 to 24.8",
      "sol": "Evaluate the denominator first: $\\mu_0ne^{2}=(1.2566\\times10^{-6})(5.0\\times10^{28})(1.602\\times10^{-19})^{2}=1.613\\times10^{-15}$. Then $\\lambda_L=\\sqrt{\\dfrac{9.109\\times10^{-31}}{1.613\\times10^{-15}}}=\\sqrt{5.648\\times10^{-16}}=2.38\\times10^{-8}\\,\\mathrm{m}=23.8\\,\\mathrm{nm}$ - tens of nanometres, the right order for a classic elemental superconductor. This is the depth over which an applied field decays exponentially inside the sample, $B(x)=B_0e^{-x/\\lambda_L}$, so the Meissner state is not quite perfect diamagnetism: a thin surface sheath carries the screening supercurrent. Note $\\lambda_L\\propto n^{-1/2}$, so as $T\\to T_c$ the superfluid density collapses and the penetration depth diverges - the field floods back in. The common slip is forgetting the square root, which gives a meaningless $5.6\\times10^{-16}$.",
      "tags": [
        "London penetration depth",
        "Meissner effect",
        "superfluid density"
      ],
      "n": 11,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN10-12",
      "lane": "mathphys",
      "sub": "stirling-approximation",
      "type": "MCQ",
      "stem": "Statistical mechanics routinely replaces $\\ln N!$ by the Stirling form $N\\ln N-N$. For $N=100$, given that $\\ln(100!)=363.739$, the fractional error committed by this approximation is closest to",
      "opts": [
        "$9\\%$",
        "$3\\%$",
        "$0.09\\%$",
        "$0.9\\%$"
      ],
      "ans": 3,
      "sol": "The approximation gives $100\\ln100-100=460.517-100=360.517$, so the error is $363.739-360.517=3.222$ and the fractional error is $\\dfrac{3.222}{363.739}=0.886\\%\\approx0.9\\%$. The discarded piece is essentially $\\tfrac12\\ln(2\\pi N)$, from the sharper form $\\ln N!\\approx N\\ln N-N+\\tfrac12\\ln(2\\pi N)$: here that equals $3.221$, accounting for almost the whole discrepancy. The important point for thermodynamics is that the error is not merely small but grows only LOGARITHMICALLY while $\\ln N!$ itself grows as $N\\ln N$, so the fractional error vanishes as $N\\to\\infty$. At $N=10^{23}$ it is around $10^{-22}$, which is why the crude form is used without apology in the thermodynamic limit - even though at $N=100$ it is already good to about one percent.",
      "tags": [
        "Stirling approximation",
        "thermodynamic limit",
        "logarithmic error"
      ],
      "n": 12,
      "marks": 2,
      "diff": "apex",
      "figSvg": "",
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
