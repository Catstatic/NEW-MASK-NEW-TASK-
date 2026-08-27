window.TOPICFORGE_BANKS = Object.assign(window.TOPICFORGE_BANKS || {}, {
 "thermo": {
  "meta": {
   "lane": "thermo",
   "laneLabel": "Thermo & Statistical Mechanics",
   "stage": "T3",
   "forged": "2026-08-14",
   "aiGenerated": true,
   "label": "AI-GENERATED PRACTICE CONTENT — original problems, exam-flavored; not official PYQs",
   "mined": {
    "hits": 96,
    "subtopics": 10
   },
   "stamp": {
    "seed": 6,
    "standard": 12,
    "apex": 7
   },
   "scheme": {
    "seed": {
     "p": 3.5,
     "n": -0.875
    },
    "standard": {
     "p": 3.5,
     "n": -0.875
    },
    "apex": {
     "p": 5,
     "n": 0
    },
    "forge": {
     "p": 5,
     "n": -1.25
    }
   },
   "minutes": 55,
   "maxScore": 98
  },
  "mocks": [
   {
    "id": "TF-TH-01",
    "lane": "thermo",
    "stage": "T3",
    "title": "Laws of Thermodynamics & Maxwell Relations I",
    "focus": [
     "laws-maxwell"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-TH-01-Q01",
      "sub": "laws-maxwell",
      "concept": "first-law",
      "diff": "seed",
      "q": "The first law of thermodynamics, with $W$ the work done BY the system, reads",
      "o": [
       "$dU = \\delta Q + \\delta W$",
       "$dU = \\delta Q - P\\,dV$ in general, equivalently $dU = \\delta Q - \\delta W$ for quasi-static work",
       "$dU = \\delta W - \\delta Q$",
       "$dU = 0$ for isolated only"
      ],
      "a": 1,
      "sol": "$dU = \\delta Q - \\delta W$: heat in minus work out is the change in internal energy; quasi-static $\\delta W = P\\,dV$ writes it $dU = \\delta Q - P\\,dV$. The barred deltas mark path-dependent inexact differentials — heat and work are journeys, energy is the bank balance.",
      "vfy": "Cycle audit: around any cycle $\\oint dU = 0$, forcing $Q_{\\text{net}} = W_{\\text{net}}$ — the loop bookkeeping that powers engines and forbids perpetual motion of the first kind."
     },
     {
      "id": "TF-TH-01-Q02",
      "sub": "laws-maxwell",
      "concept": "isothermal-work",
      "diff": "seed",
      "q": "The quasi-static isothermal expansion of $n$ moles of ideal gas from $V_1$ to $V_2$ at temperature $T$ produces work (by the gas)",
      "o": [
       "$W = P(V_2 - V_1)$",
       "$W = 0$",
       "$W = nR\\Delta T$",
       "$W = nRT\\ln\\dfrac{V_2}{V_1}$"
      ],
      "a": 3,
      "sol": "$W = \\int P\\,dV = \\int nRT\\,dV/V = nRT\\ln(V_2/V_1)$, since isothermal ideal gas has $P = nRT/V$ throughout. Logarithmic work — each doubling of volume adds one identical $nRT\\ln 2$ brick of area under the isotherm.",
      "vfy": "Energy audit: ideal-gas $U$ depends on $T$ alone, so $\\Delta U = 0$ here and $Q = W = nRT\\ln(V_2/V_1)$ — all the absorbed heat walked out as work."
     },
     {
      "id": "TF-TH-01-Q03",
      "sub": "laws-maxwell",
      "concept": "equipartition-internal-energy",
      "diff": "seed",
      "q": "The internal energy of $n$ moles of ideal gas with $f$ active quadratic degrees of freedom is",
      "o": [
       "$U = fnRT$",
       "$U = \\dfrac{f}{2}nRT$",
       "$U = \\dfrac{3}{2}nRT$ always",
       "$U = nRT/(f)$"
      ],
      "a": 1,
      "sol": "Equipartition gives $\\frac{1}{2}kT$ per quadratic slot per molecule: $U = \\frac{f}{2}nRT$. Monatomic $f = 3$ gives $3nRT/2$; diatomic at room temperature adds two rotations ($f = 5$); vibrations wait for higher $T$ — counting degrees of freedom IS the classical molecular thermometer.",
      "vfy": "Capacity audit: differentiating gives $C_V = \\frac{f}{2}nR$, matching the monatomic value $3R/2$ per mole measured for noble gases to high precision."
     },
     {
      "id": "TF-TH-01-Q04",
      "sub": "laws-maxwell",
      "concept": "mayer-relation",
      "diff": "seed",
      "q": "For an ideal gas, the molar heat capacities obey the Mayer relation",
      "o": [
       "$C_P = C_V$",
       "$C_P C_V = R^{2}$",
       "$c_P + c_V = R$",
       "$C_P - C_V = R$"
      ],
      "a": 3,
      "sol": "$C_P - C_V = R$: at constant pressure part of the heat exits as expansion work, so $C_P$ always exceeds $C_V$ by exactly one gas constant (per mole). Deep origin: the general identity $C_P - C_V = TV\\alpha^{2}/\\kappa_T$ collapses to $R$ when $PV = RT$ is inserted per mole.",
      "vfy": "Gamma audit: $\\gamma = C_P/C_V = 1 + R/C_V = 1 + 2/f$ — monatomic 5/3, diatomic 7/5 — the measured sound-speed exponents match this counting."
     },
     {
      "id": "TF-TH-01-Q05",
      "sub": "laws-maxwell",
      "concept": "zeroth-law",
      "diff": "seed",
      "q": "The zeroth law of thermodynamics — two systems each in equilibrium with a third are in equilibrium with each other — establishes",
      "o": [
       "entropy as a state function",
       "the possibility of perpetual motion",
       "temperature as a meaningful, transitive state variable",
       "the arrow of time"
      ],
      "a": 2,
      "sol": "Equilibrium needs a label both sides share; transitivity of thermal equilibrium guarantees ONE scalar — temperature — does the job, readable off any third-party thermometer. Without the zeroth law, two thermometers could disagree about \"same hotness\" and thermometry would be folk art.",
      "vfy": "Operational audit: mercury column agreeing with a gas thermometer across melting and boiling points is the law working; failures of agreement would break the transitivity it asserts."
     },
     {
      "id": "TF-TH-01-Q06",
      "sub": "laws-maxwell",
      "concept": "carnot-efficiency",
      "diff": "seed",
      "q": "A Carnot engine operating between $T_h$ and $T_c$ (absolute temperatures) has efficiency",
      "o": [
       "$\\eta = 1 - \\dfrac{T_c}{T_h}$ — the maximum ANY engine between those baths can reach",
       "$\\eta = 1 - \\dfrac{T_h}{T_c}$",
       "$\\eta = \\dfrac{T_c}{T_h}$",
       "$\\eta = 1$ in the reversible limit"
      ],
      "a": 0,
      "sol": "Reversibility forces $\\frac{Q_c}{Q_h} = \\frac{T_c}{T_h}$ (entropy balance), so $\\eta = 1 - Q_c/Q_h = 1 - T_c/T_h$. No engine topology beats it between the same baths — the second law's hard ceiling, written in kelvins only.",
      "vfy": "Clausius audit: $\\oint \\delta Q/T = Q_h/T_h - Q_c/T_c = 0$ for a reversible cycle — the efficiency formula is that circle integral restated."
     },
     {
      "id": "TF-TH-01-Q07",
      "sub": "laws-maxwell",
      "concept": "maxwell-from-du",
      "diff": "standard",
      "q": "From $dU = T\\,dS - P\\,dV$, equality of mixed partial derivatives yields the Maxwell relation",
      "o": [
       "$\\left(\\dfrac{\\partial T}{\\partial V}\\right)_S = -\\left(\\dfrac{\\partial P}{\\partial S}\\right)_V$",
       "$\\left(\\dfrac{T}{V}\\right)_S = \\left(\\dfrac{P}{S}\\right)_V$",
       "$\\left(\\dfrac{\\partial T}{\\partial V}\\right)_S = +\\left(\\dfrac{\\partial P}{\\partial S}\\right)_V$",
       "$(\\partial U/\\partial T)_V = 0$"
      ],
      "a": 0,
      "sol": "$U(S,V)$ analytic: $\\partial^2 U/\\partial V\\partial S = \\partial^2 U/\\partial S\\partial V$ gives $(\\partial T/\\partial V)_S = -(\\partial P/\\partial S)_V$. One of four (from $U, H, F, G$) — each converts an unmeasurable $S$-derivative into a measurable $P$-$V$-$T$ derivative, the working capital of thermodynamic analysis.",
      "vfy": "Dimensional audit: both sides carry units of pressure per entropy-density... explicitly, $[T/V]$ and $[P/S]$ both reduce to energy per volume per entropy — the units agree, as a derivative identity must."
     },
     {
      "id": "TF-TH-01-Q08",
      "sub": "laws-maxwell",
      "concept": "energy-equation",
      "diff": "standard",
      "q": "The thermodynamic energy equation $(\\partial U/\\partial V)_T = T(\\partial P/\\partial T)_V - P$ implies, for an ideal gas ($PV = nRT$), that",
      "o": [
       "$(\\partial U/\\partial V)_T = nRT/V$",
       "$(\\partial U/\\partial V)_T = -P$",
       "$(\\partial U/\\partial V)_T = P$",
       "$(\\partial U/\\partial V)_T = 0$ — $U$ is volume-blind at fixed $T$"
      ],
      "a": 3,
      "sol": "Insert $P = nRT/V$: $T(nR/V) - nRT/V = 0$. Ideal-gas internal energy genuinely depends on temperature alone — Joule's free-expansion observation ($\\Delta T = 0$) elevated to a theorem via one Maxwell relation.",
      "vfy": "Real-gas audit: for van der Waals the same formula yields $a n^{2}/V^{2} \\neq 0$ — nonzero exactly where molecular attraction lives, confirming the formula detects real physics."
     },
     {
      "id": "TF-TH-01-Q09",
      "sub": "laws-maxwell",
      "concept": "entropy-ideal-gas",
      "diff": "standard",
      "q": "The entropy change of $n$ moles of ideal gas between $(T_1, V_1)$ and $(T_2, V_2)$ is",
      "o": [
       "$\\Delta S = nC_V\\ln\\dfrac{T_2}{T_1} + nR\\ln\\dfrac{V_2}{V_1}$",
       "$\\Delta S = nR\\ln\\dfrac{T_2}{T_1}$",
       "$\\Delta S = \\dfrac{nR(T_2 - T_1)}{V}$",
       "$\\Delta S = 0$ for reversible paths, undefined otherwise"
      ],
      "a": 0,
      "sol": "Integrate $dS = (dU + P\\,dV)/T$ along any convenient reversible path (entropy is a state function): warm first ($nC_V\\ln(T_2/T_1)$), then expand isothermally ($nR\\ln(V_2/V_1)$). The actual path taken by the gas is irrelevant — the ledger only reads endpoints.",
      "vfy": "Adiabat audit: reversible adiabatic has $TV^{\\gamma - 1} = $ const, which makes the two logs cancel exactly: $\\Delta S = 0$ — the formula reproduces isentropy, its prime consistency test."
     },
     {
      "id": "TF-TH-01-Q10",
      "sub": "laws-maxwell",
      "concept": "thermodynamic-potentials",
      "diff": "standard",
      "q": "The Legendre-transform family of potentials attaches natural variables as follows:",
      "o": [
       "$H = U - PV$, $F = U + TS$",
       "$H(S, V)$, $G(T, V)$",
       "$G = U - TS + PV$ only",
       "$H = U + PV$ (natural $S, P$), $\\;F = U - TS$ (natural $T, V$), $\\;G = H - TS$ (natural $T, P$)"
      ],
      "a": 3,
      "sol": "Each swap replaces a variable by its conjugate: $H = U + PV$ trades $V$ for $P$ (isobaric calorimetry $\\Delta H = Q_P$); $F = U - TS$ trades $S$ for $T$; $G = F + PV$ does both (chemistry's phase-rule currency). d$G = -S\\,dT + V\\,dP$ and siblings each spawn a Maxwell relation.",
      "vfy": "Differential audit: $d(U + PV) = TdS - PdV + PdV + VdP = TdS + VdP$ — the transform genuinely manufactures the advertised natural pair, no remainder."
     },
     {
      "id": "TF-TH-01-Q11",
      "sub": "laws-maxwell",
      "concept": "entropy-mixing",
      "diff": "standard",
      "q": "Two moles of ideal gas A and two of gas B, same $T$ and $P$, mix into double volume. The entropy of mixing is",
      "o": [
       "zero — ideal gases mix silently",
       "$\\Delta S_{\\text{mix}} = -R\\sum_i n_i\\ln x_i \\gt 0$ (here $4R\\ln 2$)",
       "negative (mixing orders)",
       "$\\Delta S = nR\\ln 2$ only for isotopes"
      ],
      "a": 1,
      "sol": "Each species expands into the full volume independently: $\\Delta S_i = -n_iR\\ln(V_i/V_f) = -n_iR\\ln x_i$; with $x_A = x_B = 1/2$, $\\Delta S = 4R\\ln 2$. Gibbs paradox: the same formula with identical gases must give ZERO — distinguishability, not density, is what's being doubled.",
      "vfy": "Extremal audit: at $x = 1$ (pure) the law returns $-\\ln 1 = 0$ — pure ends contribute nothing; only genuine dilution of a minority pays entropy."
     },
     {
      "id": "TF-TH-01-Q12",
      "sub": "laws-maxwell",
      "concept": "clausius-clapeyron",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 200 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"26\" y1=\"128\" x2=\"188\" y2=\"128\" stroke=\"#405060\"/><line x1=\"26\" y1=\"128\" x2=\"26\" y2=\"16\" stroke=\"#405060\"/><text x=\"178\" y=\"144\" fill=\"#9db2c8\" font-size=\"9\">T</text><text x=\"8\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">P</text><path d=\"M60 40 L76 128\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.5\"/><path d=\"M70 40 C 90 60 120 70 140 74\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.5\"/><circle cx=\"140\" cy=\"74\" r=\"3\" fill=\"#e5534b\"/><text x=\"146\" y=\"70\" fill=\"#e5534b\" font-size=\"8\">C</text><circle cx=\"70\" cy=\"40\" r=\"2.5\" fill=\"#7ee787\"/><text x=\"40\" y=\"36\" fill=\"#7ee787\" font-size=\"8\">TP</text><text x=\"88\" y=\"34\" fill=\"#9db2c8\" font-size=\"8\">solid</text><text x=\"88\" y=\"122\" fill=\"#9db2c8\" font-size=\"8\">liquid</text><text x=\"156\" y=\"122\" fill=\"#9db2c8\" font-size=\"8\">gas</text></svg>",
      "q": "The Clausius-Clapeyron equation governing a first-order coexistence line is",
      "o": [
       "$\\dfrac{dP}{dT} = \\dfrac{P}{T}$",
       "$\\dfrac{dP}{dT} = 0$ at coexistence",
       "$\\dfrac{dP}{dT} = \\dfrac{L}{T\\,\\Delta V}$ — latent heat over temperature times volume jump",
       "$\\dfrac{dP}{dT} = \\dfrac{\\Delta V}{TL}$ inverted"
      ],
      "a": 2,
      "sol": "Coexistence requires $g_1(T,P) = g_2(T,P)$ along the line; differentiating the equality and using $dg = -s\\,dT + v\\,dP$ per phase: $dP/dT = (s_2 - s_1)/(v_2 - v_1) = L/(T\\Delta V)$. Ice skating lore aside, this ONE equation maps every melting/boiling/sublimation line.",
      "vfy": "Water audit: $\\Delta V \\lt 0$ on melting makes $dP/dT \\lt 0$ — pressure lowers ice's melting point, the signature anomaly Clausius-Clapeyron reads off the volume jump directly."
     },
     {
      "id": "TF-TH-01-Q13",
      "sub": "laws-maxwell",
      "concept": "joule-thomson",
      "diff": "standard",
      "q": "The Joule-Thomson coefficient $\\mu_{JT} = (\\partial T/\\partial P)_H$ for an ideal gas equals",
      "o": [
       "$B(T)$ the second virial coefficient",
       "$1/C_P$",
       "$\\mu_{JT} = 0$ — throttling ideal gas changes no $T$",
       "$\\mu_{JT} = R/P$"
      ],
      "a": 2,
      "sol": "Throttling conserves $H$; for ideal gas $H = H(T)$ alone (since $U = U(T)$ and $PV = nRT$), so $T$ cannot budge: $\\mu_{JT} = 0$. Real gases deviate via $a, b$: cooling below the inversion temperature, warming above — the basis of Linde liquefiers.",
      "vfy": "Formula audit: $\\mu_{JT} = \\frac{V}{C_P}(T\\alpha - 1)$ vanishes for $\\alpha = 1/T$ — the ideal-gas thermal expansion sits exactly at the cancellation point."
     },
     {
      "id": "TF-TH-01-Q14",
      "sub": "laws-maxwell",
      "concept": "cp-cv-general",
      "diff": "standard",
      "q": "The exact general relation between heat capacities at constant pressure and volume is",
      "o": [
       "$C_P - C_V = \\dfrac{TV\\alpha^{2}}{\\kappa_T}$, with $\\alpha$ the expansion coefficient, $\\kappa_T$ the isothermal compressibility",
       "$C_P - C_V = R$ for all substances",
       "$C_P - C_V = TV\\alpha\\kappa_T$",
       "$C_P = C_V$ for solids exactly"
      ],
      "a": 0,
      "sol": "From $C_P - C_V = T(\\partial P/\\partial T)_V(\\partial V/\\partial T)_P$ (Maxwell algebra) and the triple-product rule: $C_P - C_V = TV\\alpha^{2}/\\kappa_T$. Both factors in the denominator-numerator are non-negative for stable matter, proving $C_P \\geq C_V$ universally — and solids' tiny difference falls out of small $\\alpha$.",
      "vfy": "Ideal audit: $\\alpha = 1/T$, $\\kappa_T = 1/P$ substitute to $TV(1/T^{2})P = PV/T = nR$ per $n$ moles — the general theorem pays its classical debt exactly."
     },
     {
      "id": "TF-TH-01-Q15",
      "sub": "laws-maxwell",
      "concept": "second-law-clausius",
      "diff": "standard",
      "q": "Clausius's statement of the second law forbids",
      "o": [
       "refrigerators in general",
       "any cyclic device converting heat to work",
       "heat flow from cold to hot with NO other effect — as the cycle's SOLE result",
       "efficiency above 50%"
      ],
      "a": 2,
      "sol": "No device whose only cycle result is moving heat from cold to hot. Equivalent to Kelvin-Planck (no engine turning bath-heat wholly into work) — each implies the other, and both enshrine entropy's rise. Refrigerators are legal exactly because they import work: the \"other effect\".",
      "vfy": "Equivalence audit: a Clausius violator paired with a Carnot engine yields a Kelvin-Planck violator (heat-to-work with no cold dump) — implication proven by construction."
     },
     {
      "id": "TF-TH-01-Q16",
      "sub": "laws-maxwell",
      "concept": "entropy-state-function",
      "diff": "standard",
      "q": "The integrating factor converting inexact $\\delta Q_{\\text{rev}}$ into the exact differential $dS$ is",
      "o": [
       "$1/V$",
       "$T$",
       "$P$",
       "$1/T$ — the absolute temperature itself"
      ],
      "a": 3,
      "sol": "$dS = \\delta Q_{\\text{rev}}/T$: only reversible heat divided by absolute temperature is a state function; $\\delta Q$ alone integrates differently along different paths. The factor $1/T$ is what elevates heat bookkeeping into the entropy landscape — Clausius 1865.",
      "vfy": "Cycle audit: $\\oint \\delta Q_{\\text{rev}}/T = 0$ around any reversible loop — vanishing loop integral is exactly the state-function certificate for $S$."
     },
     {
      "id": "TF-TH-01-Q17",
      "sub": "laws-maxwell",
      "concept": "virial-vdw-meaning",
      "diff": "standard",
      "q": "In the van der Waals equation $\\left(P + \\dfrac{a\\,n^{2}}{V^{2}}\\right)(V - nb) = nRT$, the constants encode",
      "o": [
       "relativistic corrections",
       "$a$: quantum statistics, $b$: lattice effects",
       "pure curve-fit without interpretation",
       "$a$: molecular ATTRACTION (pressure deficit), $b$: finite molecular SIZE (excluded volume)"
      ],
      "a": 3,
      "sol": "The measured pressure is what an ideal gas would give, minus the pull-back of intermolecular attraction: $a/V^{2}$ corrects $P$ upward inside the equation; the volume truly available shrinks by the molecules' own bulk: $V - nb$. Both constants are microscopic stories told in bulk units.",
      "vfy": "Critical audit: the inflection conditions at the critical point locate it at $V_c = 3nb$, $T_c = 8a/(27Rb)$ — consistency demands $a, b$ alone fix the critical point; they do."
     },
     {
      "id": "TF-TH-01-Q18",
      "sub": "laws-maxwell",
      "concept": "tds-equations",
      "diff": "standard",
      "q": "The first $TdS$ equation, useful for computing entropy from measurables, reads",
      "o": [
       "$T\\,dS = C_V\\,dT + T\\left(\\dfrac{\\partial P}{\\partial T}\\right)_V dV$",
       "$T\\,dS = C_P\\,dT$ only",
       "$T\\,dS = P\\,dV$",
       "$T\\,dS = C_V\\,dT - T(\\partial P/\\partial T)_V dV$"
      ],
      "a": 0,
      "sol": "Write $S(T,V)$: $dS = (\\partial S/\\partial T)_V dT + (\\partial S/\\partial V)_T dV = \\frac{C_V}{T}dT + (\\partial P/\\partial T)_V dV$ (Maxwell from $F$), then multiply by $T$. Isothermal entropy change needs only the pressure's thermal slope — entirely measurable.",
      "vfy": "Ideal audit: $(\\partial P/\\partial T)_V = nR/V$ inserts to give $\\Delta S = nC_V\\ln(T_2/T_1) + nR\\ln(V_2/V_1)$ — TF-TH-01-Q09 recovered by integrating the $TdS$ equation."
     },
     {
      "id": "TF-TH-01-Q19",
      "sub": "laws-maxwell",
      "concept": "vdw-critical-constants",
      "diff": "apex",
      "fig": "<svg viewBox=\"0 0 220 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"26\" y1=\"128\" x2=\"206\" y2=\"128\" stroke=\"#405060\"/><line x1=\"26\" y1=\"128\" x2=\"26\" y2=\"16\" stroke=\"#405060\"/><text x=\"196\" y=\"144\" fill=\"#9db2c8\" font-size=\"9\">V</text><text x=\"8\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">P</text><path d=\"M40 122 C 80 100 150 78 200 58\" fill=\"none\" stroke=\"#7ee787\" stroke-width=\"1.5\"/><path d=\"M44 120 C 90 96 150 70 198 52\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.5\"/><path d=\"M48 120 C 60 105 72 100 80 106 C 86 111 82 116 88 118 C 98 122 110 112 120 106 C 140 92 170 64 198 48\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.5\"/><circle cx=\"128\" cy=\"84\" r=\"3\" fill=\"#e5534b\"/><text x=\"134\" y=\"80\" fill=\"#e5534b\" font-size=\"8\">C</text><text x=\"52\" y=\"30\" fill=\"#7ee787\" font-size=\"8\">T&gt;Tc</text><text x=\"52\" y=\"42\" fill=\"#6ea8fe\" font-size=\"8\">T=Tc</text><text x=\"52\" y=\"54\" fill=\"#d9a441\" font-size=\"8\">T&lt;Tc</text></svg>",
      "q": "The van der Waals critical point (where the isotherm inflects: both first and second $P$-$V$ derivatives vanish) sits at",
      "o": [
       "$V_c = 2nb$, $T_c = a/(Rb)$",
       "$P_c = \\dfrac{a}{27b^{2}}$, $V_c = 3nb$, $T_c = \\dfrac{8a}{27Rb}$",
       "$V_c = nb$, $P_c = a/b^{2}$",
       "$T_c = a/(27Rb)$, $V_c = 3b/2$"
      ],
      "a": 1,
      "sol": "$(\\partial P/\\partial V)_T = 0$ and $(\\partial^{2}P/\\partial V^{2})_T = 0$ on $P = nRT/(V - nb) - an^{2}/V^{2}$: solving the pair gives $V_c = 3nb$; back-substitution yields $T_c = 8a/(27Rb)$ and $P_c = a/(27b^{2})$. The universal ratio $RT_c/(P_cV_c) = 8/3$ (i.e. $Z_c = 3/8$) is vdW's falsifiable fingerprint.",
      "vfy": "Fit audit: real gases show $Z_c \\approx 0.23$–$0.3$ rather than 0.375 — the theory gets the STRUCTURE right and the number roughly, exactly as a two-constant model should."
     },
     {
      "id": "TF-TH-01-Q20",
      "sub": "laws-maxwell",
      "concept": "stability-conditions",
      "diff": "apex",
      "q": "Intrinsic stability of a homogeneous phase against spontaneous split requires",
      "o": [
       "$C_V \\lt 0$ and $\\kappa_T$ free",
       "$C_V = 0$",
       "$C_V \\gt 0$ AND $\\kappa_T = -\\frac{1}{V}(\\partial V/\\partial P)_T \\gt 0$ — heat capacity AND compressibility positive",
       "no conditions; all phases persist"
      ],
      "a": 2,
      "sol": "Stability of the energy landscape demands positive curvature in both directions: thermal ($C_V = T(\\partial S/\\partial T)_V \\gt 0$ — a warmed region must not suck more heat) and mechanical ($\\kappa_T \\gt 0$ — a squeezed region must push back). Violating either lets fluctuations run away into a phase split.",
      "vfy": "Spinodal audit: inside the vdW loop $(\\partial P/\\partial V)_T \\gt 0$ — negative compressibility — the uniform state is impossible, exactly what Maxwell's equal-area construction excises."
     },
     {
      "id": "TF-TH-01-Q21",
      "sub": "laws-maxwell",
      "concept": "free-expansion-entropy",
      "diff": "apex",
      "q": "$n$ moles of ideal gas free-expand (Joule expansion: no heat, no work, no $\\Delta T$) into double volume. The entropy change of the universe is",
      "o": [
       "zero — nothing happened thermally",
       "negative — gases order themselves",
       "impossible to compute",
       "$nR\\ln 2$ — computed via a REVERSIBLE bridge since $S$ is a state function"
      ],
      "a": 3,
      "sol": "The free expansion itself is irreversible ($Q = W = 0$, no equilibrium path), but entropy is state-only: bridge endpoints with a reversible isotherm at the same $T$: $\\Delta S = nR\\ln(V_2/V_1) = nR\\ln 2 \\gt 0$. The universe's book records the irreversibility even though the gas thermometer noticed nothing.",
      "vfy": "Second-law audit: the process mixes a vacuum away with zero compensation anywhere else — a net $\\Delta S_{\\text{univ}} = nR\\ln 2$, consistent with its absolute irreversibility."
     },
     {
      "id": "TF-TH-01-Q22",
      "sub": "laws-maxwell",
      "concept": "gibbs-phase-rule",
      "diff": "apex",
      "q": "The Gibbs phase rule for a $C$-component system with $P$ coexisting phases states variance",
      "o": [
       "$F = C + P - 2$",
       "$F = P - C + 2$",
       "$F = C - P + 2$ — e.g. one-component triple point is INVARIANT ($F = 0$)",
       "$F = C - P$"
      ],
      "a": 2,
      "sol": "Count: $P(C-1) + 2$ free intensive variables (fractions per phase, plus $T$, $P$) minus $C(P-1)$ chemical-potential equalities between phases leaves $F = C - P + 2$. One component: triple point $F = 0$ (a point), two-phase line $F = 1$, single phase $F = 2$ — the phase diagram's skeleton law.",
      "vfy": "Water audit: $C = 1$, ice-water-steam coexistence at exactly one $(T, P)$ — matches $F = 1 - 3 + 2 = 0$; the rule predicts the observed invariance perfectly."
     },
     {
      "id": "TF-TH-01-Q23",
      "sub": "laws-maxwell",
      "concept": "maxwell-construction",
      "diff": "apex",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"16\" y1=\"86\" x2=\"144\" y2=\"86\" stroke=\"#405060\"/><line x1=\"20\" y1=\"10\" x2=\"20\" y2=\"86\" stroke=\"#405060\"/><path d=\"M26 18 C 46 24, 52 44, 66 58 C 78 70, 88 74, 100 60 C 110 48, 118 46, 132 50\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><line x1=\"58\" y1=\"62\" x2=\"112\" y2=\"62\" stroke=\"#d9a441\" stroke-width=\"2\"/><text x=\"70\" y=\"58\" fill=\"#d9a441\" font-size=\"8\">equal areas</text><text x=\"24\" y=\"12\" fill=\"#9db2c8\" font-size=\"8\">P</text><text x=\"136\" y=\"94\" fill=\"#9db2c8\" font-size=\"8\">V</text><circle cx=\"100\" cy=\"60\" r=\"2.6\" fill=\"#e5534b\"/><circle cx=\"62\" cy=\"61\" r=\"2.6\" fill=\"#e5534b\"/></svg>",
      "q": "Maxwell's equal-area construction on a van der Waals isotherm replaces the unphysical wiggle by",
      "o": [
       "a horizontal tie-line positioned so the two signed areas between curve and line are EQUAL — encoding $\\mu$ equality of the two phases",
       "a vertical jump at the spinodal",
       "the steepest tangent line",
       "a parabolic cap"
      ],
      "a": 0,
      "sol": "Phase coexistence demands equal chemical potentials: $\\mu_{\\text{liq}} = \\mu_{\\text{gas}}$ along the flat tie-line; integrating $\\oint V\\,dP = 0$ around the loop converts this into the equality of the two signed areas. The drawn horizontal is nature's verdict: the interval contracts out of existence as binodal endpoints.",
      "vfy": "Endpoint audit: at $T_c$ the two area lobes shrink to the single inflection — the construction terminates exactly at the critical point defined independently in TF-TH-01-Q19."
     },
     {
      "id": "TF-TH-01-Q24",
      "sub": "laws-maxwell",
      "concept": "third-law",
      "diff": "apex",
      "q": "The third law of thermodynamics (Nernst-Planck) states that as $T \\to 0$",
      "o": [
       "entropy of a perfect crystal approaches a universal minimum — conventionally $S \\to 0$",
       "heat capacities diverge",
       "entropy diverges to $-\\infty$",
       "all gases liquefy"
      ],
      "a": 0,
      "sol": "Approaching absolute zero, a perfect crystalline system crowds into its unique ground state: $\\Omega = 1$, so $S = k\\ln\\Omega \\to 0$ up to degeneracy corrections. Consequences that ARE measurable: heat capacities fall to zero ($C_V \\sim T^{3}$ Debye), and $0$ K stays unreachable in finite operations.",
      "vfy": "Stat-mech audit: $S(0) = k\\ln\\Omega_0$ — a $g$-fold ground degeneracy leaves $k\\ln g$, the microscopic revision of the law; for perfect crystals $g = 1$ and the macro law stands."
     },
     {
      "id": "TF-TH-01-Q25",
      "sub": "laws-maxwell",
      "concept": "carnot-cop-fridge",
      "diff": "apex",
      "q": "A reversible Carnot REFRIGERATOR and HEAT PUMP between $T_c$ and $T_h$ have coefficients of performance",
      "o": [
       "both equal $\\eta = 1 - T_c/T_h$",
       "$\\mathrm{COP}_{\\text{fridge}} = \\dfrac{T_c}{T_h - T_c}$, $\\;\\mathrm{COP}_{\\text{pump}} = \\dfrac{T_h}{T_h - T_c}$ (exactly $1 + \\mathrm{COP}_{\\text{fridge}}$)",
       "$\\mathrm{COP} = T_h/T_c$ both",
       "both unbounded above 1 without limit only for pump"
      ],
      "a": 1,
      "sol": "Reverse the Carnot arrows: refrigerator removes $Q_c$ per work $W$: $\\mathrm{COP} = Q_c/W = T_c/(T_h - T_c)$; heat pump delivers $Q_h = Q_c + W$: $T_h/(T_h - T_c)$ — identically COP$\\!$pump $=$ COP$\\!$fridge $+ 1$. As $T_h \\to T_c$ both soar: gentle temperature lifts are thermodynamically cheap.",
      "vfy": "Conservation audit: $Q_h/W - Q_c/W = (Q_h - Q_c)/W = 1$ — the \"+1\" offset is nothing but the first law wearing COP clothes."
     }
    ]
   },
   {
    "id": "TF-TH-02",
    "lane": "thermo",
    "stage": "T3",
    "title": "Ensembles, Partition Functions & Fluctuations",
    "focus": [
     "ensembles-partition",
     "laws-maxwell",
     "fluctuations"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-TH-02-Q01",
      "sub": "ensembles-partition",
      "concept": "boltzmann-entropy",
      "diff": "seed",
      "q": "Boltzmann's bridge between microscopic multiplicity $\\Omega$ and macroscopic entropy is",
      "o": [
       "$S = k_B\\ln\\Omega$",
       "$S = \\Omega/k_B$",
       "$S = e^{\\Omega}$",
       "$S = k_B\\Omega$"
      ],
      "a": 0,
      "sol": "$S = k_B\\ln\\Omega$ — the equation carved on Boltzmann's tombstone. Logarithm because entropies add while multiplicities multiply for two systems; the constant $k_B$ sizes the step between atomic counting and joules per kelvin.",
      "vfy": "Additivity audit: two independent systems have $\\Omega = \\Omega_1\\Omega_2$ and $\\ln$ splits it into $S_1 + S_2$ — the ONLY function converting products to sums (up to scale) is the logarithm."
     },
     {
      "id": "TF-TH-02-Q02",
      "sub": "ensembles-partition",
      "concept": "partition-definition",
      "diff": "seed",
      "q": "The canonical partition function of a system with levels $E_i$ at inverse temperature $\\beta$ is",
      "o": [
       "$Z = \\sum_i e^{+\\beta E_i}$",
       "$Z = \\beta\\sum_i E_i$",
       "$Z = \\sum_i e^{-\\beta E_i}$",
       "$Z = \\prod_i e^{-\\beta E_i}$"
      ],
      "a": 2,
      "sol": "$Z = \\sum_i e^{-\\beta E_i}$ (trace over states): the Boltzmann-weighted census of the spectrum. Every thermodynamic quantity of the canonical ensemble is a derivative of $\\ln Z$ — the single most profitable function in statistical mechanics.",
      "vfy": "Units audit: $\\beta E$ is dimensionless, so $Z$ is a pure number counting \"effectively occupied states\"; at $T \\to \\infty$ all weights are 1 and $Z$ tends to the level count."
     },
     {
      "id": "TF-TH-02-Q03",
      "sub": "ensembles-partition",
      "concept": "boltzmann-probabilities",
      "diff": "seed",
      "q": "In the canonical ensemble, the probability of occupying state $i$ is",
      "o": [
       "uniform $1/N$",
       "$\\propto E_i$",
       "$\\propto e^{+\\beta E_i}$",
       "$p_i = \\dfrac{e^{-\\beta E_i}}{Z}$ — high energy, exponentially rare"
      ],
      "a": 3,
      "sol": "Maximize $\\Omega$ of system+bath (or Gibbs-Shannon entropy with fixed $\\langle E\\rangle$) and the exponential drops out: $p_i = e^{-\\beta E_i}/Z$. Temperature's entire statistical role lives in that minus-signed slope — populations cascade downward at rate set by $\\beta$.",
      "vfy": "Ratio audit: $p_j/p_i = e^{-\\beta(E_j - E_i)}$ — level population ratios depend only on energy GAPS, giving spectroscopy its thermometer."
     },
     {
      "id": "TF-TH-02-Q04",
      "sub": "laws-maxwell",
      "concept": "gibbs-natural",
      "diff": "seed",
      "q": "The Gibbs free energy $G = U + PV - TS$ has natural variables and differential",
      "o": [
       "$G(U, V)$; $dG = TdS - PdV$",
       "$G(T, V)$; $dG = -SdT + VdP + \\mu dN$-structure absent",
       "$G(S, P)$",
       "$G(T, P, N)$; $\\;dG = -S\\,dT + V\\,dP + \\mu\\,dN$"
      ],
      "a": 3,
      "sol": "Legendre-transform twice ($V \\to P$ via $U + PV$, then $S \\to T$ via $-TS$): $dG = -S\\,dT + V\\,dP + \\mu\\,dN$. Fixed $T$, $P$ — the laboratory defaults — make $G$ the spontaneity referee: processes roll downhill in $G$, and coexistence means equal molar $g$ across phases.",
      "vfy": "Euler audit: $G = \\mu N$ for a single-component phase follows from extensivity of the Euler relation $U = TS - PV + \\mu N$ — intensive chemistry in one line."
     },
     {
      "id": "TF-TH-02-Q05",
      "sub": "laws-maxwell",
      "concept": "maxwell-from-f",
      "diff": "seed",
      "q": "From $dF = -S\\,dT - P\\,dV$ ($F$: Helmholtz), the Maxwell relation is",
      "o": [
       "$\\left(\\dfrac{\\partial S}{\\partial V}\\right)_T = \\left(\\dfrac{\\partial P}{\\partial T}\\right)_V$",
       "$(\\partial S/\\partial V)_T = -nR/V$ always",
       "$\\left(\\dfrac{\\partial S}{\\partial V}\\right)_T = 0$",
       "$\\left(\\dfrac{\\partial T}{\\partial V}\\right)_S = 1$"
      ],
      "a": 0,
      "sol": "Mixed partials of $F(T,V)$: $-\\partial^{2}F/\\partial V\\partial T$ read two ways gives $(\\partial S/\\partial V)_T = (\\partial P/\\partial T)_V$. Entropy-vs-volume at fixed $T$ becomes a vapor-pressure slope — the relation that powered several TH-01 results ($TdS$ equations, energy equation).",
      "vfy": "Ideal audit: $(\\partial P/\\partial T)_V = nR/V$, integrate: isothermal $\\Delta S = nR\\ln(V_2/V_1)$ — the Maxwell relation replays the ideal-gas entropy law exactly."
     },
     {
      "id": "TF-TH-02-Q06",
      "sub": "fluctuations",
      "concept": "sqrt-n-scaling",
      "diff": "seed",
      "q": "For $N$ independent particles, the RELATIVE size of fluctuations in an extensive additive observable scales as",
      "o": [
       "$1/N^{2}$",
       "$\\propto N$ (fluctuations dominate)",
       "constant",
       "$\\dfrac{1}{\\sqrt{N}}$ — statistics self-averages"
      ],
      "a": 3,
      "sol": "Independent variances add: $\\sigma^{2} \\propto N$, so $\\sigma/\\langle X\\rangle \\propto \\sqrt{N}/N = 1/\\sqrt{N}$. A mole of gas pins density fluctuations near $10^{-12}$ — the deep reason thermodynamics LOOKS deterministic at human scales while milk-in-coffee brownian jiggle betrays the atoms anyway.",
      "vfy": "Poisson audit: Geiger counts have $\\sigma = \\sqrt{N}$ exactly — relative error $1/\\sqrt{N}$ measured to all precision; the scaling is no asymptote, it is exact for i.i.d. sums."
     },
     {
      "id": "TF-TH-02-Q07",
      "sub": "ensembles-partition",
      "concept": "helmholtz-from-z",
      "diff": "standard",
      "q": "The Helmholtz free energy is extracted from the partition function as",
      "o": [
       "$F = -k_B T\\ln Z$",
       "$F = k_B T Z$",
       "$F = -\\partial Z/\\partial\\beta$",
       "$F = k_BT\\ln Z$ (wrong sign)"
      ],
      "a": 0,
      "sol": "Matching $p_i = e^{-\\beta E_i}/Z$ to the thermodynamic $p_i \\propto e^{-\\beta(E_i - F)}$ structure — or summing $\\sum p_i(E_i + k_BT\\ln p_i)$ — yields $F = -k_BT\\ln Z$. All else follows: $S = -\\partial_T F$, $P = -\\partial_V F$, $U = F + TS$ — a one-line factory of thermodynamics.",
      "vfy": "Zero-T audit: $T \\to 0$ leaves $Z \\to g_0e^{-\\beta E_0}$, so $F \\to E_0 - k_BT\\ln g_0 \\to E_0$ — the free energy correctly lands on the ground-state energy."
     },
     {
      "id": "TF-TH-02-Q08",
      "sub": "ensembles-partition",
      "concept": "energy-from-z",
      "diff": "standard",
      "q": "The mean energy in the canonical ensemble equals which derivative of $\\ln Z$?",
      "o": [
       "$\\langle E\\rangle = \\dfrac{\\partial Z}{\\partial\\beta}$",
       "$\\langle E\\rangle = -\\dfrac{\\partial\\ln Z}{\\partial\\beta}$ (= $k_BT^{2}\\,\\partial_T\\ln Z$)",
       "$\\langle E\\rangle = -\\ln\\dfrac{\\partial Z}{\\partial\\beta}$",
       "$\\langle E\\rangle = \\beta\\,\\dfrac{\\partial\\ln Z}{\\partial V}$"
      ],
      "a": 1,
      "sol": "$\\partial_\\beta\\ln Z = \\frac{1}{Z}\\sum_i(-E_i)e^{-\\beta E_i} = -\\langle E\\rangle$. One differentiation of the census weights each state by its energy — the average is read straight off. Chain rule converts: $-\\partial_\\beta = k_BT^{2}\\partial_T$.",
      "vfy": "Two-level audit: $Z = 1 + e^{-\\beta\\varepsilon}$ gives $\\langle E\\rangle = \\varepsilon e^{-\\beta\\varepsilon}/(1 + e^{-\\beta\\varepsilon})$ — energy between $0$ and $\\varepsilon$, saturating at $\\varepsilon/2$ hot: exactly physical."
     },
     {
      "id": "TF-TH-02-Q09",
      "sub": "laws-maxwell",
      "concept": "gibbs-helmholtz",
      "diff": "standard",
      "q": "The Gibbs-Helmholtz equation recovers enthalpy from the temperature slope of $G/T$:",
      "o": [
       "$\\left(\\dfrac{\\partial(G/T)}{\\partial T}\\right)_P = -\\dfrac{H}{T^{2}}$",
       "$(\\partial G/\\partial T)_P = -H$",
       "$(\\partial(G/T)/\\partial T)_P = S/T$",
       "$\\left(\\dfrac{\\partial(G/T)}{\\partial T}\\right)_P = \\dfrac{G}{T}$"
      ],
      "a": 0,
      "sol": "Differentiate: $(\\partial(G/T)/\\partial T)_P = (1/T)(\\partial G/\\partial T)_P - G/T^{2} = -S/T - G/T^{2} = -(G + TS)/T^{2} = -H/T^{2}$. Temperature-slope analysis of equilibrium constants ($\\ln K$ vs $1/T$ — van't Hoff) is this equation running in reverse.",
      "vfy": "Ideal audit: for temperature-independent $H$, $\\ln K$ is linear in $1/T$ with slope $-\\Delta H/R$ — the experimental van't Hoff line is Gibbs-Helmholtz integrated."
     },
     {
      "id": "TF-TH-02-Q10",
      "sub": "laws-maxwell",
      "concept": "entropy-from-f",
      "diff": "standard",
      "q": "Given $F(T, V)$, the entropy is obtained as",
      "o": [
       "$S = -\\left(\\dfrac{\\partial F}{\\partial T}\\right)_V$",
       "$S = \\dfrac{F}{T}$",
       "$S = -\\left(\\dfrac{\\partial F}{\\partial V}\\right)_T$",
       "$S = F - U$"
      ],
      "a": 0,
      "sol": "From $dF = -S\\,dT - P\\,dV$: the coefficient of $dT$ is $-S$, so $S = -(\\partial F/\\partial T)_V$ — and its twin $P = -(\\partial F/\\partial V)_T$. With $F = -k_BT\\ln Z$ this becomes the statistical entropy formula $S = k_B\\partial_T(T\\ln Z)$.",
      "vfy": "Books audit: $F + TS = F - T\\partial_T F = -T^{2}\\partial_T(F/T)$ must equal $U$ — and Gibbs-Helmholtz for $F$ says exactly that: the derivatives are consistent accountants."
     },
     {
      "id": "TF-TH-02-Q11",
      "sub": "ensembles-partition",
      "concept": "schottky-anomaly",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"14\" y1=\"86\" x2=\"144\" y2=\"86\" stroke=\"#405060\"/><line x1=\"14\" y1=\"86\" x2=\"14\" y2=\"12\" stroke=\"#405060\"/><path d=\"M16 84 Q 30 82, 46 62 Q 60 45, 78 47 Q 100 50, 120 62 Q 134 70, 142 72\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><circle cx=\"66\" cy=\"48\" r=\"3\" fill=\"#d9a441\"/><text x=\"72\" y=\"40\" fill=\"#d9a441\" font-size=\"8\">Schottky hump kT ~ gap</text><text x=\"88\" y=\"90\" fill=\"#9db2c8\" font-size=\"8\">T</text><text x=\"16\" y=\"20\" fill=\"#9db2c8\" font-size=\"8\">C</text></svg>",
      "q": "A two-level system (gap $\\varepsilon$ at every site) shows a heat capacity that",
      "o": [
       "obeys Dulong-Petit $3R$",
       "rises monotonically forever",
       "diverges at some $T$",
       "vanishes at both $T \\to 0$ and $T \\to \\infty$, with a SCHOTTKY HUMP near $k_BT \\sim \\varepsilon$"
      ],
      "a": 3,
      "sol": "$U = N\\varepsilon/(e^{\\beta\\varepsilon} + 1)$; $C = Nk_B(\\beta\\varepsilon)^{2}e^{\\beta\\varepsilon}/(e^{\\beta\\varepsilon}+1)^{2}$. Cold: frozen out exponentially; hot: levels equally full, no more heat to absorb; in between, the hump. Schottky anomalies betray hidden level structure in dilute magnetic salts.",
      "vfy": "Entropy audit: $S$ must run from $0$ to $Nk_B\\ln 2$ across the hump — the integrated $C/T$ does exactly that, so the hump's area is FIXED by the level count alone."
     },
     {
      "id": "TF-TH-02-Q12",
      "sub": "laws-maxwell",
      "concept": "entropy-from-z",
      "diff": "standard",
      "q": "In terms of $Z$ and mean energy $U$, the canonical entropy is",
      "o": [
       "$S = -k_B\\ln Z$",
       "$S = k_B\\beta^{2}U$",
       "$S = k_B\\left(\\ln Z + \\beta U\\right)$",
       "$S = U/T$ only"
      ],
      "a": 2,
      "sol": "$S = -k_B\\sum_i p_i\\ln p_i = -k_B\\langle(-\\beta E - \\ln Z)\\rangle = k_B\\beta U + k_B\\ln Z$. Equivalent to $S = (U - F)/T$ via $F = -k_BT\\ln Z$ — Gibbs's fine-grained entropy computing exactly Clausius's coarse one.",
      "vfy": "Microcanonical audit: for an isolated system all microstates share equal weight $p_i = 1/\\Omega$, so the Gibbs sum and the same formula collapses to $k_B\\ln\\Omega$ — Boltzmann recovered inside Gibbs."
     },
     {
      "id": "TF-TH-02-Q13",
      "sub": "laws-maxwell",
      "concept": "spontaneity-multiplicity",
      "diff": "standard",
      "q": "Statistically, a spontaneous macroscopic process is one in which the system migrates toward macrostates with",
      "o": [
       "higher energy always",
       "lower temperature",
       "zero entropy",
       "LARGER multiplicity $\\Omega$ — overwhelmingly larger, so reversal is not impossible, just fantastically unlikely"
      ],
      "a": 3,
      "sol": "Phase-space volume argument: macrostates with larger $\\Omega$ occupy enormously more microstates — a system wandering fairly among microstates steps into the fat macrostate and effectively never returns (Poincare times exceed cosmic ages by hundreds of orders). The second law shifts from NEVER to NEVER-IN-PRACTICE.",
      "vfy": "Gas audit: 10$^{23}$ molecules confined to half a box happen with probability $2^{-N}$ — a number whose reciprocal dwarfs any age of the universe; the statistical law is ironclad at $N$."
     },
     {
      "id": "TF-TH-02-Q14",
      "sub": "laws-maxwell",
      "concept": "chemical-potential-def",
      "diff": "standard",
      "q": "The chemical potential is defined thermodynamically as",
      "o": [
       "$\\mu = G/N$ is exact only for single phases",
       "$\\mu = \\left(\\dfrac{\\partial U}{\\partial V}\\right)_S$",
       "$\\mu = TS/N$",
       "$\\mu = \\left(\\dfrac{\\partial G}{\\partial N}\\right)_{T,P}$ — free energy cost of adding one particle"
      ],
      "a": 3,
      "sol": "$\\mu = (\\partial G/\\partial N)_{T,P}$: the marginal Gibbs cost of one more particle. Equivalently partials of $U(S,V,N)$ or $F(T,V,N)$ at their natural variables. Particles flow from high $\\mu$ to low $\\mu$ exactly as heat flows down $T$ — it is the particle-pressure of thermodynamics.",
      "vfy": "Euler audit: $G = \\mu N$ for a pure phase — differentiating recovers $\\mu$ as molar $g$, consistent with the marginal definition at fixed $T,P$."
     },
     {
      "id": "TF-TH-02-Q15",
      "sub": "ensembles-partition",
      "concept": "oscillator-mean-energy",
      "diff": "standard",
      "q": "A quantum harmonic oscillator of frequency $\\omega$ at temperature $T$ carries mean energy",
      "o": [
       "$\\langle E\\rangle = k_BT$ classically always",
       "$\\langle E\\rangle = \\hbar\\omega\\left(\\dfrac{1}{2} + \\dfrac{1}{e^{\\beta\\hbar\\omega} - 1}\\right)$",
       "$\\langle E\\rangle = \\hbar\\omega/2$ regardless",
       "$\\langle E\\rangle = \\hbar\\omega e^{-\\beta\\hbar\\omega}$"
      ],
      "a": 1,
      "sol": "$Z = \\frac{e^{-\\beta\\hbar\\omega/2}}{1 - e^{-\\beta\\hbar\\omega}}$; then $-\\partial_\\beta\\ln Z = \\hbar\\omega\\left(\\frac{1}{2} + \\frac{1}{e^{\\beta\\hbar\\omega} - 1}\\right)$ — zero-point energy PLUS a Planck occupation term. Hot limit recovers the classical $k_BT$; cold limit freezes to the ground state $\\hbar\\omega/2$.",
      "vfy": "Planck audit: summing this $\\langle E\\rangle$ (minus zero-point) over the electromagnetic mode density yields the Planck spectrum — the oscillator formula is literally the atom of blackbody theory."
     },
     {
      "id": "TF-TH-02-Q16",
      "sub": "fluctuations",
      "concept": "energy-fluctuation-cv",
      "diff": "standard",
      "q": "In the canonical ensemble, the mean-square energy fluctuation obeys",
      "o": [
       "$\\langle(\\Delta E)^{2}\\rangle = k_BT$",
       "$\\langle(\\Delta E)^{2}\\rangle = \\langle E\\rangle^{2}$",
       "$\\langle(\\Delta E)^{2}\\rangle = k_BT^{2}C_V$ — fluctuation equals response",
       "$\\langle(\\Delta E)^{2}\\rangle = 0$ by definition of temperature"
      ],
      "a": 2,
      "sol": "Differentiate $\\langle E\\rangle = -\\partial_\\beta\\ln Z$ once more: $\\langle E^{2}\\rangle - \\langle E\\rangle^{2} = \\partial^{2}_\\beta\\ln Z = k_BT^{2}C_V$. Fluctuations are proportional to the heat capacity — a system's thermal jiggle measures how much energy it must absorb to warm. At criticality $C_V$ spikes and so do fluctuations: critical opalescence.",
      "vfy": "Gaussian audit: the classical ideal gas ($C_V = 3Nk/2$) gives relative spread $\\sqrt{2/(3N)}$ — right back to TF-TH-02-Q06's $1/\\sqrt{N}$ self-averaging."
     },
     {
      "id": "TF-TH-02-Q17",
      "sub": "laws-maxwell",
      "concept": "adiabatic-relations",
      "diff": "standard",
      "q": "For a REVERSIBLE adiabatic (isentropic) expansion of ideal gas, which combination stays constant?",
      "o": [
       "$PV = $ const",
       "$T^{\\gamma}V = $ const",
       "$P^{\\gamma}V$",
       "$TV^{\\gamma - 1} = $ const, equivalently $PV^{\\gamma}$ = const"
      ],
      "a": 3,
      "sol": "$\\delta Q = 0$: $nC_VdT = -P\\,dV = -(nRT/V)dV$; integrate with $C_V = R/(\\gamma - 1)$: $\\ln T + (\\gamma - 1)\\ln V = $ const — so $TV^{\\gamma-1}$ fixed, and multiplying through by $PV = nRT$ converts to $PV^{\\gamma}$ fixed. Steeper than the isotherm because the gas cools as it works.",
      "vfy": "Slope audit: an adiabat's slope $|-\\gamma P/V|$ exceeds the isotherm's $P/V$ by exactly $\\gamma$ — the visual test on any $p$-$V$ diagram."
     },
     {
      "id": "TF-TH-02-Q18",
      "sub": "laws-maxwell",
      "concept": "extensive-intensive",
      "diff": "standard",
      "q": "Sorting thermodynamic variables: which set is ENTIRELY intensive (size-independent)?",
      "o": [
       "$U, S, V$",
       "$T, P, \\mu, \\;density$",
       "$S, G, N$",
       "temperature and entropy together"
      ],
      "a": 1,
      "sol": "Intensive variables ($T$, $P$, $\\mu$, $\\rho$, molar anything) survive dividing the system in half unchanged; extensive ones ($U, S, V, N$) double. Euler's theorem ties them: $U = TS - PV + \\sum\\mu_iN_i$ — every extensive total is a sum of intensive times extensive.",
      "vfy": "Gibbs-Duhem audit: $S\\,dT - V\\,dP + N\\,d\\mu = 0$ says the intensities cannot all vary freely — one degree less than expected, the constraint phase-rule counting leans on."
     },
     {
      "id": "TF-TH-02-Q19",
      "sub": "ensembles-partition",
      "concept": "equipartition-from-z",
      "diff": "apex",
      "q": "Classically, a quadratic energy term $\\alpha q^{2}$ contributes exactly $\\frac{1}{2}k_BT$ to mean energy because its partition integral",
      "o": [
       "is a delta function at $\\alpha q^{2} = k_BT$",
       "is $\\int e^{-\\beta\\alpha q^{2}}dq \\propto \\beta^{-1/2}$, and $-\\partial_\\beta\\ln z = \\dfrac{1}{2\\beta} = \\dfrac{k_BT}{2}$",
       "diverges logarithmically",
       "is $e^{-\\alpha q^{2}/kT}$ exactly"
      ],
      "a": 1,
      "sol": "$z_q = \\int_{-\\infty}^{\\infty}e^{-\\beta\\alpha q^{2}}dq = \\sqrt{\\pi/(\\beta\\alpha)} \\propto \\beta^{-1/2}$; then $\\langle\\alpha q^{2}\\rangle = -\\partial_\\beta\\ln z_q = 1/(2\\beta) = k_BT/2$ — INDEPENDENT of $\\alpha$: stiff and floppy springs share energy equally. Gas kinetic ($p^{2}/2m$ thrice) + this rule = the equipartition temple.",
      "vfy": "Failure audit: quantum levels wider than $k_BT$ ($\\hbar\\omega \\gg k_BT$) escape the integral approximation — exactly the freezing-out that ruins Dulong-Petit at low $T$."
     },
     {
      "id": "TF-TH-02-Q20",
      "sub": "ensembles-partition",
      "concept": "negative-temperature",
      "diff": "apex",
      "q": "A two-level population INVERSION (more particles in the upper level) corresponds to",
      "o": [
       "$T = 0$",
       "$T = \\infty$ only",
       "imaginary temperature",
       "a NEGATIVE absolute temperature — hotter than $+\\infty$, reached ONLY in bounded spectra"
      ],
      "a": 3,
      "sol": "$1/T = \\partial S/\\partial U$: more energy past half-filling REDUCES the multiplicity (fewer arrangements left), so the slope flips sign — $T \\lt 0$ formally. Such states dump heat into ANY positive-temperature system: they sit beyond $+\\infty$ on the temperature line... requiring an upper-bounded spectrum (spins, not gases), since unbounded kinetic energy never inverts.",
      "vfy": "Laser audit: the steady-state inversion of a laser is not equilibrium, but the NMR experiments (Purcell-Pound, LiF nuclei 1951) genuinely thermalized spins into negative-$T$ Boltzmann factors — observed directly."
     },
     {
      "id": "TF-TH-02-Q21",
      "sub": "ensembles-partition",
      "concept": "grand-partition",
      "diff": "apex",
      "q": "The GRAND canonical ensemble (open system, fixed $\\mu$) uses the grand partition function and gives pressure via",
      "o": [
       "$\\Xi = \\sum_{N,i}e^{-\\beta(E_i - \\mu N)}$, $\\;\\Phi = -k_BT\\ln\\Xi = -PV$",
       "$\\Xi = Z^{2}$",
       "$PV = k_BT\\ln\\Xi$ with reversed sign",
       "$\\Phi = +TS$"
      ],
      "a": 0,
      "sol": "Trading $N$ for $\\mu$ via Legendre transform: weights become $e^{-\\beta(E - \\mu N)}$, census $\\Xi$, and $\\Phi = -k_BT\\ln\\Xi = -PV$ (grand potential $= U - TS - \\mu N$). Indispensable when particle number fluctuates: quantum ideal gases and adsorption isotherms are its home turf.",
      "vfy": "Classical audit: $\\Xi = \\exp(e^{\\beta\\mu}V/\\lambda^{3})$ for the ideal gas gives $PV = k_BT\\,e^{\\beta\\mu}V/\\lambda^{3}$ — and $\\langle N\\rangle = e^{\\beta\\mu}V/\\lambda^{3}$, so $PV = \\langle N\\rangle k_BT$: the ideal gas law rebuilt from the open ensemble."
     },
     {
      "id": "TF-TH-02-Q22",
      "sub": "laws-maxwell",
      "concept": "maxwell-from-g",
      "diff": "apex",
      "q": "From $dG = -S\\,dT + V\\,dP$, the Maxwell relation usable in magneto/electrocaloric analysis is",
      "o": [
       "$\\left(\\dfrac{\\partial V}{\\partial T}\\right)_P = -\\left(\\dfrac{\\partial S}{\\partial P}\\right)_T$",
       "$(\\partial V/\\partial P)_T = -S$",
       "$(\\partial S/\\partial T)_P = (\\partial P/\\partial S)_V$",
       "no relation exists for $G$"
      ],
      "a": 0,
      "sol": "Mixed partials of $G(T,P)$: $(\\partial V/\\partial T)_P = -(\\partial S/\\partial P)_T$. Isothermal entropy change under pressure equals minus the thermal expansivity — squeeze a material warm-upon-heating-expanding and its entropy FALLS: the squeeze-cooling cycle of elastocaloric refrigerators runs on this exact identity.",
      "vfy": "Ideal audit: $(\\partial V/\\partial T)_P = nR/P$ at constant $P$ — integrating $-(\\partial S/\\partial P)_T$ gives $\\Delta S = -nR\\ln(P_2/P_1)$ isothermal — agreeing with the volume form through $PV = nRT$."
     },
     {
      "id": "TF-TH-02-Q23",
      "sub": "laws-maxwell",
      "concept": "enthalpy-pressure-derivative",
      "diff": "apex",
      "q": "The pressure response of enthalpy at fixed temperature, central to Joule-Thomson analysis, equals",
      "o": [
       "$\\left(\\dfrac{\\partial H}{\\partial P}\\right)_T = V\\big(1 - \\alpha T\\big)$, $\\alpha$ the expansion coefficient",
       "$(\\partial H/\\partial P)_T = V$",
       "$(\\partial H/\\partial P)_T = -TS$",
       "zero for all gases"
      ],
      "a": 0,
      "sol": "$dH = TdS + VdP$; divide by $dP$ at constant $T$ and insert the TH-02-Q22 Maxwell swap for $(\\partial S/\\partial P)_T$: $(\\partial H/\\partial P)_T = V - T(\\partial V/\\partial T)_P = V(1 - \\alpha T)$. Ideal gas ($\\alpha = 1/T$) gives zero — throttling neutrality — while real gases deviate on either side of inversion.",
      "vfy": "JT audit: $\\mu_{JT} = -(\\partial H/\\partial P)_T/C_P = V(T\\alpha - 1)/C_P$ — the earlier inversion rule $\\alpha T = 1$ drops straight out of this derivative."
     },
     {
      "id": "TF-TH-02-Q24",
      "sub": "laws-maxwell",
      "concept": "clausius-inequality",
      "diff": "apex",
      "q": "The Clausius inequality $\\oint \\delta Q/T \\leq 0$ implies, for any irreversible process between two states,",
      "o": [
       "$\\Delta S = \\int\\delta Q/T$ still",
       "$\\Delta S \\lt \\int \\delta Q/T$",
       "entropy is conserved",
       "$\\Delta S \\gt \\displaystyle\\int\\dfrac{\\delta Q}{T}$ along the real path — entropy creation is the excess"
      ],
      "a": 3,
      "sol": "Close the loop with a reversible return: $\\int_{\\text{irr}}\\delta Q/T + \\Delta S_{\\text{rev return}} \\leq 0$ rearranges to $\\Delta S \\geq \\int\\delta Q_{\\text{actual}}/T$, equality only for reversible travel. For isolated systems $\\delta Q = 0$ forces $\\Delta S \\geq 0$ — the second law's statistical rampart in one line.",
      "vfy": "Free-expansion audit: Joule expansion has $\\int\\delta Q/T = 0$ yet $\\Delta S = nR\\ln 2 \\gt 0$ — a standing example of the strict inequality doing real work."
     },
     {
      "id": "TF-TH-02-Q25",
      "sub": "ensembles-partition",
      "concept": "classical-gas-z",
      "diff": "apex",
      "q": "The classical ideal-gas partition function $Z_N = \\dfrac{1}{N!}\\left(\\dfrac{V}{\\lambda_T^{3}}\\right)^{N}$ (thermal wavelength $\\lambda_T$) contains the $N!$ because",
      "o": [
       "of relativistic corrections",
       "counting labeled arrangements manually is faster",
       "without it entropy is not extensive — GIBBS' paradox: indistinguishable particles must not be permuted-counted",
       "it converts bosons to fermions"
      ],
      "a": 2,
      "sol": "Swapping two identical molecules changes NO physical state, yet naive phase-space integration counted each permutation separately — yielding $S$ growing super-extensively (the paradox). Dividing by $N!$ restores extensivity and manufactures the Sackur-Tetrode entropy, quantum indistinguishability arriving a decade early through thermodynamic honesty.",
      "vfy": "Mixing audit: with $N!$ included, mixing two halves of the SAME gas gives $\\Delta S = 0$ and different gases give TF-TH-01-Q11's $-R\\sum n_i\\ln x_i$ — both answers fall out of one corrected census."
     }
    ]
   },
   {
    "id": "TF-TH-03",
    "lane": "thermo",
    "stage": "T3",
    "title": "Quantum Statistics — Fermi, Bose, BEC & Photons",
    "focus": [
     "quantum-stats",
     "bec",
     "blackbody"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-TH-03-Q01",
      "sub": "quantum-stats",
      "concept": "fd-distribution",
      "diff": "seed",
      "q": "The Fermi-Dirac mean occupation of a level of energy $\\varepsilon$ is",
      "o": [
       "$\\bar{n} = \\dfrac{1}{e^{\\beta(\\varepsilon - \\mu)} + 1}$",
       "$\\bar{n} = \\dfrac{1}{e^{\\beta(\\varepsilon - \\mu)} - 1}$",
       "$\\bar{n} = e^{-\\beta(\\varepsilon - \\mu)}$",
       "$\\bar{n} = \\beta(\\varepsilon - \\mu)$"
      ],
      "a": 0,
      "sol": "$\\bar{n} = 1/(e^{\\beta(\\varepsilon - \\mu)} + 1)$: the $+1$ is Pauli written arithmetically — one state can hold occupation at most 1 (per spin channel), forcing the sigmoid. At $T = 0$ it is a hard step at $\\varepsilon_F$: everything below full, everything above empty.",
      "vfy": "Limit audit: at $\\varepsilon = \\mu$ the factor is exactly $1/2$ — the chemical potential sits at the half-filled point of the step at any temperature."
     },
     {
      "id": "TF-TH-03-Q02",
      "sub": "quantum-stats",
      "concept": "be-distribution",
      "diff": "seed",
      "q": "The Bose-Einstein mean occupation differs from Fermi-Dirac only by the sign in the denominator:",
      "o": [
       "$\\bar{n} = \\dfrac{1}{e^{\\beta(\\varepsilon - \\mu)} - 1}$ — bunching bosons, unbounded occupation",
       "$\\bar{n} = e^{-\\beta(\\varepsilon + \\mu)}/N$",
       "identical to FD",
       "$\\bar{n} = \\dfrac{1}{e^{\\beta(\\varepsilon - \\mu)} + 1}$"
      ],
      "a": 0,
      "sol": "$\\bar{n} = 1/(e^{\\beta(\\varepsilon - \\mu)} - 1)$: the $-1$ ENCOURAGES stacking — occupation can run to infinity, which is why the ground state can swallow a macroscopic crowd (BEC). Positivity forces $\\mu \\leq \\varepsilon_0$: boson chemical potential never exceeds the ground-level energy.",
      "vfy": "Classical audit: when $e^{\\beta(\\varepsilon-\\mu)} \\gg 1$ both FD and BE relax onto $e^{-\\beta(\\varepsilon-\\mu)}$ — Boltzmann is their shared dilute limit, the plus/minus both irrelevant overhead."
     },
     {
      "id": "TF-TH-03-Q03",
      "sub": "quantum-stats",
      "concept": "classical-limit",
      "diff": "seed",
      "q": "Quantum statistics reduce to Maxwell-Boltzmann (classical) statistics when",
      "o": [
       "$T \\to 0$",
       "only for photons",
       "never exactly",
       "$e^{\\beta(\\varepsilon - \\mu)} \\gg 1$ — dilute occupancy, indistinguishability pressure vanishes"
      ],
      "a": 3,
      "sol": "When every level is mostly empty (occupation $\\ll 1$, achieved for dilute hot gases, $n\\lambda_T^{3} \\ll 1$), the $+1$ and $-1$ in the denominators become negligible corrections: both gangs revert to $e^{-\\beta(\\varepsilon-\\mu)}$. Quantum statistics matter only once phase-space crowding $n\\lambda_T^{3}$ approaches 1.",
      "vfy": "Number audit: room-temperature air has $n\\lambda_T^{3} \\sim 10^{-6}$ — deeply classical; conduction electrons in copper hit $10^{4}$ — deeply degenerate. The same discriminant spans both worlds."
     },
     {
      "id": "TF-TH-03-Q04",
      "sub": "quantum-stats",
      "concept": "fermi-energy-def",
      "diff": "seed",
      "q": "At $T = 0$, the Fermi energy $\\varepsilon_F$ is",
      "o": [
       "the average electron energy",
       "zero",
       "exactly $k_BT$",
       "the energy of the HIGHEST occupied state — the step edge of the FD distribution"
      ],
      "a": 3,
      "sol": "At zero temperature fermions stack from the bottom, one per state, up to the last seat: that top energy is $\\varepsilon_F = \\mu(T = 0)$. In metals it lives at electron-volts — thousands of kelvins — so room-temperature electrons are effectively frozen in their sea.",
      "vfy": "Counting audit: filling states in 3D with density of states $g(\\varepsilon) \\propto \\sqrt{\\varepsilon}$ up to $\\varepsilon_F$ must total $N$ — that normalization is exactly what fixes $\\varepsilon_F$ as a function of $n$."
     },
     {
      "id": "TF-TH-03-Q05",
      "sub": "blackbody",
      "concept": "photon-statistics",
      "diff": "seed",
      "q": "Photons in a cavity follow Bose-Einstein statistics with chemical potential",
      "o": [
       "$\\mu = h\\nu$",
       "$\\mu = 0$ — number is not conserved; $G$ minimization kills $\\mu$",
       "$\\mu = -k_BT$",
       "$\\mu = \\varepsilon_F$"
      ],
      "a": 1,
      "sol": "Photon number floats freely — walls emit and absorb at will — so equilibrium imposes no number constraint and the Lagrange multiplier $\\mu$ is absent: $\\bar{n} = 1/(e^{\\beta\\varepsilon} - 1)$, the Planck factor. Any $\\mu \\neq 0$ would contradict free creation of photons at zero marginal cost.",
      "vfy": "Planck audit: inserting $\\mu = 0$ into the BE factor and summing over two polarizations per mode gives the Planck spectrum exactly — the zero-$\\mu$ axiom IS the blackbody law."
     },
     {
      "id": "TF-TH-03-Q06",
      "sub": "bec",
      "concept": "bec-idea",
      "diff": "seed",
      "q": "Bose-Einstein condensation is the macroscopic occupation of",
      "o": [
       "the highest excited state",
       "all states equally",
       "$\\mu$-state",
       "the single-particle GROUND state below a critical temperature — one wavefunction hosting a finite fraction of all atoms"
      ],
      "a": 3,
      "sol": "Cool a dilute boson gas until $n\\lambda_T^{3} \\approx 2.612$ and the excited states saturate: every additional atom is forced into the ground state, whose occupancy becomes $\\mathcal{O}(N)$. One quantum state goes macroscopic — superfluidity and superconductivity are its dressed descendants.",
      "vfy": "Saturation audit: above $T_c$ the ground-state fraction is $1/N$-small; below it, $N_0/N = 1 - (T/T_c)^{3/2}$ — a discontinuous change of ORDER, the definition of condensation."
     },
     {
      "id": "TF-TH-03-Q07",
      "sub": "quantum-stats",
      "concept": "fermi-energy-formula",
      "diff": "standard",
      "q": "The Fermi energy of a free-electron gas with number density $n$ in 3D (two spin states) is",
      "o": [
       "$\\varepsilon_F = \\dfrac{\\hbar^{2}}{2m}(3\\pi^{2}n)^{2/3}$",
       "$\\varepsilon_F = \\dfrac{\\hbar^{2}\\pi n}{2m}$",
       "$\\varepsilon_F = k_BTn^{1/3}$",
       "$\\varepsilon_F = hc n^{1/3}$"
      ],
      "a": 0,
      "sol": "Fill a Fermi sphere: $N = 2 \\times \\frac{4}{3}\\pi k_F^{3} \\times \\frac{V}{(2\\pi)^{3}}$ gives $k_F = (3\\pi^{2}n)^{1/3}$; then $\\varepsilon_F = \\hbar^{2}k_F^{2}/2m = \\frac{\\hbar^{2}}{2m}(3\\pi^{2}n)^{2/3}$. Density to the $2/3$ — the stiffness that makes metals incompressible.",
      "vfy": "Dimension audit: $\\hbar^{2}/m \\times n^{2/3}$ has units of energy$\\cdot$... precisely energy (joules): $[\\hbar^{2}/m \\cdot L^{-2}] = [$J$]$, and no dimensional rival formula exists."
     },
     {
      "id": "TF-TH-03-Q08",
      "sub": "quantum-stats",
      "concept": "fermi-gas-ground-energy",
      "diff": "standard",
      "q": "The total GROUND-STATE kinetic energy ($T = 0$) of the 3D degenerate Fermi gas is",
      "o": [
       "$U_0 = \\dfrac{3}{5}N\\varepsilon_F$",
       "$U_0 = N\\varepsilon_F$",
       "$U_0 = \\dfrac{1}{2}N\\varepsilon_F$",
       "$U_0 = 0$ at zero temperature"
      ],
      "a": 0,
      "sol": "$U_0 = \\int_0^{\\varepsilon_F}\\varepsilon\\,g(\\varepsilon)\\,d\\varepsilon$ with $g \\propto \\sqrt{\\varepsilon}$: the mean energy per particle is $\\frac{3}{5}\\varepsilon_F$, so $U_0 = \\frac{3}{5}N\\varepsilon_F$. Electrons are NOT at rest at absolute zero — Pauli keeps the sea storming, and its pressure holds metals and white dwarfs up.",
      "vfy": "Integration audit: $\\frac{\\int_0^{\\varepsilon_F}\\varepsilon^{3/2}d\\varepsilon}{\\int_0^{\\varepsilon_F}\\varepsilon^{1/2}d\\varepsilon} = \\frac{2\\varepsilon_F^{5/2}/5}{2\\varepsilon_F^{3/2}/3} = \\frac{3}{5}\\varepsilon_F$ — the $3/5$ is pure $\\sqrt{\\varepsilon}$ bookkeeping."
     },
     {
      "id": "TF-TH-03-Q09",
      "sub": "quantum-stats",
      "concept": "degeneracy-pressure",
      "diff": "standard",
      "q": "The degeneracy pressure of the $T = 0$ Fermi gas relates to its energy density as",
      "o": [
       "$P = \\frac{1}{3}\\dfrac{U}{V}$ (relativistic-style)",
       "$P = n\\varepsilon_F$",
       "$P = 0$ at absolute zero",
       "$P = \\dfrac{2}{3}\\dfrac{U}{V}$ — nonzero pressure with ZERO thermal motion"
      ],
      "a": 3,
      "sol": "$P = -\\partial U/\\partial V$ at fixed $N$: $U_0 \\propto V^{-2/3}$, so $P = \\frac{2}{3}\\frac{U_0}{V} = \\frac{2}{5}n\\varepsilon_F$. Quadratic dispersion halves the relativistic $1/3$. This pressure — pure quantum bookkeeping, no heat — is what gravity must beat to crush a white dwarf.",
      "vfy": "Structure audit: inserting the electron degeneracy pressure into hydrostatic equilibrium yields the Chandrasekhar scaling $M \\sim R^{-3}$ before relativistic saturation — the $2/3$ factor lives at the base of stellar corpses."
     },
     {
      "id": "TF-TH-03-Q10",
      "sub": "blackbody",
      "concept": "stefan-boltzmann-u",
      "diff": "standard",
      "q": "The energy density of blackbody radiation scales with temperature as",
      "o": [
       "$u \\propto T^{2}$",
       "$u \\propto T^{3}$",
       "$u = aT^{4}$ — the $T^{4}$ law powering Stefan-Boltzmann",
       "$u \\propto T$"
      ],
      "a": 2,
      "sol": "Sum Planck occupations over the mode density $\\propto \\nu^{2}$ with energy $h\\nu$ each: $u = \\frac{8\\pi h}{c^{3}}\\int_0^{\\infty}\\frac{\\nu^{3}d\\nu}{e^{h\\nu/kT} - 1} = \\frac{8\\pi^{5}k^{4}}{15h^{3}c^{3}}T^{4} = aT^{4}$. Total emitted surface flux: $\\sigma T^{4}$ with $\\sigma = ac/4$.",
      "vfy": "Classical audit: replacing Planck with equipartition ($kT$ per mode) makes the integral $\\int\\nu^{2}d\\nu$ diverge — the ultraviolet catastrophe — so $T^{4}$ is unobtainable without the quantum factor."
     },
     {
      "id": "TF-TH-03-Q11",
      "sub": "blackbody",
      "concept": "wien-law",
      "diff": "standard",
      "q": "Wien's displacement law states that the blackbody spectral peak wavelength obeys",
      "o": [
       "$\\lambda_{\\text{max}} = \\sqrt{b/T}$",
       "$\\lambda_{\\text{max}}T^{2} = b$",
       "$\\lambda_{\\text{max}}T = b$ ($\\approx 2.9\\times10^{-3}$ m·K) — hotter peaks bluer",
       "$\\lambda_{\\text{max}}/T = b$"
      ],
      "a": 2,
      "sol": "Maximizing the Planck spectrum yields $x = hc/\\lambda kT$ solving $(5 - x)e^{x} = 5$: constant $x \\approx 4.965$, hence $\\lambda_{\\text{max}}T = hc/(4.965k) = b$. Stellar colors are thermometry: the Sun peaks green-visible at 5800 K, IR cameras read skin at 310 K near 9 $\\mu$m.",
      "vfy": "Shift audit: the spectrum at $2T$ is the old one frequency-doubled and amplitudes scaled by the self-similar factor $u(\\nu,T) = \\nu^{3}F(\\nu/T)$ — direct algebra on Planck's form, and the peak obeys the reciprocal move promised by Wien."
     },
     {
      "id": "TF-TH-03-Q12",
      "sub": "quantum-stats",
      "concept": "boltzmann-factor-twolevel",
      "diff": "standard",
      "q": "At finite $T$, the population ratio of two non-degenerate levels spaced by $\\Delta E$ is",
      "o": [
       "$N_1/N_2 = 1$",
       "$N_{\\text{up}}/N_{\\text{down}} = e^{-\\Delta E/k_BT}$, never exceeding 1 at positive $T$",
       "$e^{+\\Delta E/k_BT}$",
       "$\\Delta E/k_BT$"
      ],
      "a": 1,
      "sol": "Boltzmann factors per level: $N_{\\text{up}}/N_{\\text{down}} = e^{-\\beta\\Delta E}$. Positive temperature can never invert a population exponentially; lasers need pumping precisely because equilibrium forbids the upside-down census (negative $T$ aside — and that is no equilibrium for gases).",
      "vfy": "Degeneracy audit: fold statistical weights in as $g_2/g_1 \\times e^{-\\Delta E/kT}$ — NMR and ESR intensities read exactly this corrected ratio."
     },
     {
      "id": "TF-TH-03-Q13",
      "sub": "quantum-stats",
      "concept": "fd-at-t",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 220 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"120\" x2=\"206\" y2=\"120\" stroke=\"#405060\"/><line x1=\"30\" y1=\"120\" x2=\"30\" y2=\"16\" stroke=\"#405060\"/><text x=\"196\" y=\"136\" fill=\"#9db2c8\" font-size=\"9\">&#949;</text><text x=\"12\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">n(&#949;)</text><path d=\"M30 34 L120 34 L120 120 L206 120\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><path d=\"M30 38 C 70 36 90 40 120 77 C 150 114 175 119 204 120\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"2\"/><line x1=\"120\" y1=\"34\" x2=\"120\" y2=\"120\" stroke=\"#405060\" stroke-dasharray=\"3 4\"/><text x=\"124\" y=\"28\" fill=\"#e5534b\" font-size=\"8\">&#956;=&#949;F</text><text x=\"44\" y=\"50\" fill=\"#9db2c8\" font-size=\"8\">1</text><text x=\"150\" y=\"64\" fill=\"#6ea8fe\" font-size=\"8\">T=0</text><text x=\"34\" y=\"108\" fill=\"#7ee787\" font-size=\"8\">T&gt;0 (smeared ~kT)</text></svg>",
      "q": "At finite $T \\ll T_F$, the Fermi-Dirac step smears symmetrically over a width of order",
      "o": [
       "$\\varepsilon_F/2$",
       "$\\hbar\\omega$",
       "$k_BT$ around $\\mu$ — only a thin shell participates",
       "$T^{2}$"
      ],
      "a": 2,
      "sol": "The tail function $1/(e^{x}+1)$ deviates from the $T = 0$ step only within $|x| \\lesssim$ few: an energy shell of width $\\sim k_BT$ around $\\mu$. Only that shell is thermally active — the Pauli reason metals' $C_V$ is linear in $T$ (factor $k_BT/\\varepsilon_F$ of particles times classical $3k/2$) and not $3R$.",
      "vfy": "Heat-capacity audit: the Sommerfeld result $C_V = \\frac{\\pi^{2}}{2}Nk\\frac{T}{T_F}$ scales with exactly that shell fraction — width-translated-into-numbers."
     },
     {
      "id": "TF-TH-03-Q14",
      "sub": "quantum-stats",
      "concept": "bose-mu-bound",
      "diff": "standard",
      "q": "For an ideal Bose gas with ground energy $\\varepsilon_0 = 0$, the chemical potential obeys",
      "o": [
       "$\\mu \\gt 0$ at low $T$",
       "$\\mu = k_BT$ always",
       "$\\mu \\leq 0$ — approaching 0 from below exactly when condensation begins",
       "$\\mu = \\varepsilon_F$"
      ],
      "a": 2,
      "sol": "The occupation $1/(e^{\\beta(\\varepsilon - \\mu)} - 1)$ must stay non-negative for the ground state $\\varepsilon = 0$: $e^{-\\beta\\mu} \\gt 1$, i.e. $\\mu \\lt 0$... at condensation the excited-state capacity saturates and $\\mu$ pins to $0^{-}$ — any further atoms avalanche into the ground state.",
      "vfy": "Classical audit: hot dilute gas has $\\mu = k_BT\\ln(n\\lambda_T^{3}) \\ll 0$; as cooling raises $n\\lambda_T^{3}$ toward $2.612$, $\\mu$ climbs steadily toward the zero ceiling — monotone and bounded as stated."
     },
     {
      "id": "TF-TH-03-Q15",
      "sub": "bec",
      "concept": "bec-fraction",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 220 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"120\" x2=\"206\" y2=\"120\" stroke=\"#405060\"/><line x1=\"30\" y1=\"120\" x2=\"30\" y2=\"16\" stroke=\"#405060\"/><text x=\"196\" y=\"136\" fill=\"#9db2c8\" font-size=\"9\">T</text><text x=\"12\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">N0/N</text><path d=\"M30 34 C 70 44 110 66 150 120 L206 120\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><line x1=\"150\" y1=\"120\" x2=\"150\" y2=\"28\" stroke=\"#405060\" stroke-dasharray=\"3 4\"/><text x=\"154\" y=\"30\" fill=\"#e5534b\" font-size=\"8\">Tc</text><text x=\"40\" y=\"26\" fill=\"#9db2c8\" font-size=\"8\">1</text><text x=\"160\" y=\"112\" fill=\"#9db2c8\" font-size=\"8\">normal</text></svg>",
      "q": "Below $T_c$, the condensate fraction of an ideal 3D Bose gas is",
      "o": [
       "$N_0/N = 1 - \\left(\\dfrac{T}{T_c}\\right)^{3/2}$",
       "$N_0/N = (T/T_c)^{3}$",
       "$N_0/N = 1 - e^{-T_c/T}$",
       "$N_0/N = 1$ immediately below $T_c$ (first order)"
      ],
      "a": 0,
      "sol": "Excited-state capacity: $N_{\\text{ex}} = N\\left(T/T_c\\right)^{3/2}$ (integral over $\\sqrt{\\varepsilon}$ density with $\\mu = 0$); the overflow piles into the ground: $N_0/N = 1 - (T/T_c)^{3/2}$. The condensate switches on continuously but with an infinite slope at $T_c^{-}$ — the classic power-law onset of the ideal BEC transition.",
      "vfy": "Endpoint audits: $T = 0$ gives fraction 1 (all condensed, ideal gas), $T = T_c$ gives 0 — both trivially correct endpoints of the stated law."
     },
     {
      "id": "TF-TH-03-Q16",
      "sub": "quantum-stats",
      "concept": "photon-gas-pressure",
      "diff": "standard",
      "q": "The radiation pressure of a photon gas relates to its energy density by",
      "o": [
       "$P = u/3$ — the $\\frac{1}{3}$ of isotropic relativistic motion",
       "$P = u$",
       "$P = \\frac{2}{3}u$",
       "$P = 3u$"
      ],
      "a": 0,
      "sol": "Each photon transfers momentum $p = \\varepsilon/c$ per wall hit; the isotropic angular average ($\\langle\\cos^{2}\\theta\\rangle = 1/3$) yields $P = u/3 = aT^{4}/3$ — versus $2u/3$ for the nonrelativistic gas (Q9). Radiation pressure therefore grows as $T^{4}$, the term that puffs massive stars.",
      "vfy": "Trace audit: the stress tensor of the EM field is traceless, $P_x + P_y + P_z = u$; isotropy $P_i = P$ then forces $3P = u$ — a one-line tensor proof of the factor."
     },
     {
      "id": "TF-TH-03-Q17",
      "sub": "quantum-stats",
      "concept": "dos-3d",
      "diff": "standard",
      "q": "The density of states $g(\\varepsilon)$ for free particles in 3D scales as",
      "o": [
       "constant",
       "$\\varepsilon^{-1/2}$",
       "$g(\\varepsilon) \\propto \\sqrt{\\varepsilon}$ (and $\\propto 1/\\sqrt{\\varepsilon}$ in 1D, constant in 2D)",
       "$g \\propto \\varepsilon^{2}$"
      ],
      "a": 2,
      "sol": "States pack uniformly in $\\vec{k}$-space: shell volume $4\\pi k^{2}dk$, and $\\varepsilon = \\hbar^{2}k^{2}/2m$ converts to $g(\\varepsilon) \\propto \\varepsilon^{1/2}$. Dimension demotes the exponent by halves: 2D flat, 1D diverging inverse-root — the reason BEC needs $D \\gt 2$ in free space.",
      "vfy": "Normalization audit: $\\int_0^{\\infty}\\sqrt{\\varepsilon}\\,f(\\varepsilon)d\\varepsilon$-integrals reproduce $N$ and $U = \\frac{3}{2}NkT$ classically — Q7 and Q8 already lived on this DOS."
     },
     {
      "id": "TF-TH-03-Q18",
      "sub": "quantum-stats",
      "concept": "pauli-paramagnetism",
      "diff": "standard",
      "q": "Pauli paramagnetism of conduction electrons is tiny and nearly $T$-independent because",
      "o": [
       "electrons have no magnetic moment",
       "only electrons within $\\sim k_BT$ of $\\varepsilon_F$ can flip — a fraction $T/T_F$ of the sea",
       "all moments cancel pairwise at all scales",
       "it requires phonons to proceed"
      ],
      "a": 1,
      "sol": "An applied $B$ shifts spin-up/down bands by $\\pm\\mu_BB$; only mismatched surfers within $k_BT$ of the Fermi level reshuffle, giving susceptibility $\\chi \\approx \\mu_0\\mu_B^{2}g(\\varepsilon_F)$ — temperature-blind to leading order. Classical Curie $1/T$ would overestimate magnetic response by $T_F/T$.",
      "vfy": "Comparison audit: the same Fermi-shell fraction controls the linear-$T$ $C_V$ (Q13) — one degeneracy logic explaining both the thermal AND magnetic smallness of metals."
     },
     {
      "id": "TF-TH-03-Q19",
      "sub": "quantum-stats",
      "concept": "sommerfeld-cv",
      "diff": "apex",
      "q": "The electronic heat capacity of a metal at low $T$ is",
      "o": [
       "classical $\\frac{3}{2}Nk_B$",
       "$C_V = \\gamma T$ with $\\gamma = \\dfrac{\\pi^{2}k_B^{2}}{3}g(\\varepsilon_F)$ (Sommerfeld) — LINEAR in $T$",
       "$\\propto T^{3}$",
       "$C_V \\propto e^{-T_F/T}$"
      ],
      "a": 1,
      "sol": "Only a shell of width $k_BT$ around $\\varepsilon_F$ unfreezes, holding energy $\\sim g(\\varepsilon_F)(k_BT)^{2}$; differentiating gives $C_V = \\frac{\\pi^{2}}{3}k_B^{2}g(\\varepsilon_F)\\,T \\equiv \\gamma T$. Total metal heat capacity: $\\gamma T + AT^{3}$ (electrons + Debye phonons), separated by plotting $C/T$ vs $T^{2}$.",
      "vfy": "Free-electron audit: $g(\\varepsilon_F) = 3N/(2\\varepsilon_F)$ inserts to give $C_V = \\frac{\\pi^{2}}{2}Nk\\frac{T}{T_F}$ — the shell-fraction estimate $N \\times (T/T_F) \\times k$ in its precise dress."
     },
     {
      "id": "TF-TH-03-Q20",
      "sub": "bec",
      "concept": "bec-tc-scaling",
      "diff": "apex",
      "q": "The BEC critical temperature of a non-interacting 3D Bose gas scales with density as",
      "o": [
       "$T_c \\propto n$",
       "$T_c$ independent of $n$",
       "$T_c \\propto n^{2}$",
       "$T_c = \\dfrac{2\\pi\\hbar^{2}}{mk_B}\\left(\\dfrac{n}{\\zeta(3/2)}\\right)^{2/3} \\propto n^{2/3}$"
      ],
      "a": 3,
      "sol": "Saturation: excited capacity at $\\mu = 0$ equals $N$ when $n\\lambda_{T_c}^{3} = \\zeta(3/2) \\approx 2.612$; the thermal wavelength $\\lambda_T \\propto T^{-1/2}$ converts this to $T_c = \\frac{2\\pi\\hbar^{2}}{mk_B}\\left(\\frac{n}{2.612}\\right)^{2/3}$. Liquid He-4 scaled this way lands near 3.1 K vs measured $\\lambda$-point 2.17 K — interactions shave the rest.",
      "vfy": "Dimension audit: setting thermal de Broglie wavelength equal to interparticle spacing $n^{-1/3}$: $\\hbar/\\sqrt{mk_BT} \\sim n^{-1/3}$ squares out to the same $n^{2/3}$ law — the wavepackets-touch criterion."
     },
     {
      "id": "TF-TH-03-Q21",
      "sub": "blackbody",
      "concept": "planck-spectrum",
      "diff": "apex",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"16\" y1=\"86\" x2=\"146\" y2=\"86\" stroke=\"#405060\"/><line x1=\"16\" y1=\"86\" x2=\"16\" y2=\"10\" stroke=\"#405060\"/><path d=\"M20 84 Q 30 40, 44 34 Q 60 30, 80 46 T 142 74\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.9\"/><path d=\"M20 84 Q 34 20, 52 18 Q 74 20, 96 40 T 142 62\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.7\"/><path d=\"M20 84 Q 22 60, 32 56 Q 46 52, 66 62 T 142 82\" fill=\"none\" stroke=\"#9db2c8\" stroke-width=\"1.4\"/><text x=\"100\" y=\"18\" fill=\"#d9a441\" font-size=\"8\">2T</text><text x=\"104\" y=\"34\" fill=\"#6ea8fe\" font-size=\"8\">T</text><text x=\"118\" y=\"94\" fill=\"#9db2c8\" font-size=\"8\">nu</text><text x=\"18\" y=\"16\" fill=\"#9db2c8\" font-size=\"8\">u(nu,T)</text></svg>",
      "q": "The Planck spectral energy density (per unit frequency) of blackbody radiation is",
      "o": [
       "$u(\\nu,T) = \\dfrac{8\\pi h\\nu^{3}}{c^{3}}\\dfrac{1}{e^{h\\nu/k_BT} - 1}$",
       "$u = \\dfrac{8\\pi\\nu^{2}}{c^{3}}k_BT$ for ALL frequencies",
       "$u = \\dfrac{h\\nu^{3}}{c^{3}}e^{-h\\nu/kT}$",
       "$u \\propto \\nu^{4}$ always"
      ],
      "a": 0,
      "sol": "Modes per volume per frequency: $\\frac{8\\pi\\nu^{2}}{c^{3}}$ (2 polarizations); mean quantum energy per mode: $\\frac{h\\nu}{e^{h\\nu/kT} - 1}$. Product = Planck's law. Low-frequency limit $\\frac{8\\pi\\nu^{2}}{c^{3}}k_BT$ (Rayleigh-Jeans, valid branch); high-frequency tail kills the ultraviolet catastrophe exponentially.",
      "vfy": "Two-limit audit: $h\\nu \\ll kT$ expands the BE factor to $kT/h\\nu$, cancelling $h\\nu$ into Rayleigh-Jeans exactly; $h\\nu \\gg kT$ collapses to Wien's exponential — both classical caps are inside."
     },
     {
      "id": "TF-TH-03-Q22",
      "sub": "quantum-stats",
      "concept": "bh-vs-einstein-cv",
      "diff": "apex",
      "q": "The Debye $T^{3}$ law for insulating solid heat capacity at low $T$ comes from integrating phonon modes up to a cutoff, with the low-$T$ active DOS being",
      "o": [
       "constant",
       "exponentially activated",
       "$g(\\omega) \\propto \\omega^{2}$ (3D acoustic branches), giving $C_V \\propto T^{3}$",
       "$g(\\omega) \\propto \\sqrt{\\omega}$"
      ],
      "a": 2,
      "sol": "Acoustic phonons behave as a boson gas with linear dispersion: DOS $\\propto \\omega^{2}$, modes up to the thermal ceiling $\\hbar\\omega \\sim k_BT$ each carry roughly $k_BT$, and the mode census $\\int_0^{k_BT/\\hbar}\\omega^{2}d\\omega$ scales as $T^{3}$; energy therefore scales as $T^{4}$. Direct integration gives $U \\propto T^{4}$ hence $C_V = \\frac{12\\pi^{4}}{5}Nk(T/\\theta_D)^{3}$. The Einstein model dies exponentially instead — flat spectrum vs acoustic continuum.",
      "vfy": "Blackbody audit: photons are the no-cutoff case — same $\\omega^{2}$ DOS, same $T^{4}$ energy; Debye is blackbody radiation with a ceiling, which is why the $T^{4}$ integrals match."
     },
     {
      "id": "TF-TH-03-Q23",
      "sub": "bec",
      "concept": "bec-dimensionality",
      "diff": "apex",
      "q": "An ideal Bose gas in free space undergoes BEC only in dimension",
      "o": [
       "any $D$",
       "$D = 1$",
       "$D \\gt 2$ — in 1D/2D the excited-state integral $\\int \\varepsilon^{D/2 - 1}/(e^{\\beta\\varepsilon}-1)d\\varepsilon$ fails to converge at low energy, so no finite saturation cap exists",
       "$D \\geq 4$"
      ],
      "a": 2,
      "sol": "Saturation requires $\\int_0 g(\\varepsilon)/(e^{\\beta\\varepsilon}-1)d\\varepsilon$ finite as $\\mu \\to 0^-$; with $g \\propto \\varepsilon^{D/2-1}$ the integral converges at the bottom only if $D/2 - 1 \\gt 0$, i.e. $D \\gt 2$. Traps rescue low dimensions: harmonic confinement reshapes the DOS exponents enough to restore condensation in 2D harmonic traps — which is how real 2D cold-atom BECs exist.",
      "vfy": "DOS audit: inserting $g \\propto \\varepsilon^{D/2-1}$ and demanding $\\varepsilon^{D/2-1}/\\varepsilon \\sim \\varepsilon^{D/2 - 2}$ integrable at 0 gives $D/2 \\gt 1$ — the identical $D \\gt 2$ verdict, no hand-waving needed."
     },
     {
      "id": "TF-TH-03-Q24",
      "sub": "blackbody",
      "concept": "kirchhoff-law",
      "diff": "apex",
      "q": "Kirchhoff's law of thermal radiation states that at a given $T$ and $\\nu$, good absorbers are good emitters:",
      "o": [
       "emissivity is independent of material",
       "only black surfaces radiate",
       "emissivity/absorptivity is temperature-only",
       "$e(\\nu,T) = \\alpha(\\nu,T)$ — spectral emissivity EQUALS spectral absorptivity, or cavities would self-heat"
      ],
      "a": 3,
      "sol": "Two bodies facing in a cavity must exchange equal flux at equilibrium (else spontaneous temperature difference — a second-law violation); hence any frequency-resolved imbalance of emission versus absorption is forbidden: $e/\\alpha = $ the universal blackbody function. A perfect mirror ($\\alpha = 0$) cannot thermally emit at all.",
      "vfy": "Chamber audit: a punctured cavity walls' spectrum reads black regardless of wall material — the universality enforced by Kirchhoff equality is what makes cavity radiation material-blind."
     },
     {
      "id": "TF-TH-03-Q25",
      "sub": "quantum-stats",
      "concept": "detailed-balance-not",
      "diff": "apex",
      "q": "Comparing $C_V$ of ideal Fermi and Bose gases well below their degeneracy/condensation temperatures reveals",
      "o": [
       "identical classical $3Nk/2$",
       "both exponentially small",
       "FD: $C_V \\propto T$ (Fermi shell) while BE: total internal energy $\\propto T^{5/2}$ and $C_V \\propto T^{3/2}$ below $T_c$",
       "both $T^{3}$ like solids"
      ],
      "a": 2,
      "sol": "Degenerate Fermi gas: only the Fermi shell heats, so $U - U_0 \\propto T^{2}$, $C_V \\propto T$. Ideal Bose gas below $T_c$: excited population $\\int_0 \\frac{g(\\varepsilon)\\,\\varepsilon}{e^{\\beta\\varepsilon}-1}d\\varepsilon \\propto T^{5/2}$ — total (condensed atoms carry none), giving $C_V = \\frac{15}{4}\\zeta(5/2)/\\zeta(3/2)\\,Nk(T/T_c)^{3/2}$. Statistics sculpts the exponent: super-classical behavior per surviving excited particle.",
      "vfy": "Classical audit: above both characteristic temperatures both gases converge to $\\frac{3}{2}Nk$ — the quantum exponents are low-$T$ signatures that must evaporate in the MB limit, and they do."
     }
    ]
   },
   {
    "id": "TF-TH-04",
    "lane": "thermo",
    "stage": "T3",
    "title": "Phase Transitions, Kinetic Theory & Ising Model",
    "focus": [
     "phase-transitions",
     "kinetic-theory",
     "fluctuations",
     "ising-critical"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-TH-04-Q01",
      "sub": "phase-transitions",
      "concept": "first-order-definition",
      "diff": "seed",
      "q": "A FIRST-order phase transition is characterized by",
      "o": [
       "continuous free energy with a DISCONTINUOUS first derivative — latent heat and volume jump",
       "no discontinuity anywhere",
       "diverging susceptibility only",
       "perfect smoothness"
      ],
      "a": 0,
      "sol": "First derivatives of $G$ (entropy, volume) jump across a first-order line — boiling carries latent heat $L = T\\Delta S$ and a density change, with both phases coexisting at the tie-line. Second-order/continuous transitions keep first derivatives smooth and sing in the second ones ($C_P$, $\\kappa$ diverging).",
      "vfy": "Diagram audit: the Clapeyron slope $dP/dT = L/(T\\Delta V)$ is finite and meaningful only when $L$ and $\\Delta V$ are nonzero — first-order territory, by construction."
     },
     {
      "id": "TF-TH-04-Q02",
      "sub": "kinetic-theory",
      "concept": "rms-speed",
      "diff": "seed",
      "q": "The root-mean-square speed of gas molecules of mass $m$ at temperature $T$ is",
      "o": [
       "$v_{\\text{rms}} = \\sqrt{\\dfrac{3k_BT}{m}}$",
       "$v_{\\text{rms}} = \\sqrt{\\dfrac{2k_BT}{m}}$",
       "$v_{\\text{rms}} = \\sqrt{\\dfrac{8k_BT}{\\pi m}}$",
       "$v_{\\text{rms}} = \\dfrac{3k_BT}{m}$"
      ],
      "a": 0,
      "sol": "$\\frac{1}{2}m\\langle v^{2}\\rangle = \\frac{3}{2}k_BT$ (three translational slots at $k_BT/2$ each), so $v_{\\text{rms}} = \\sqrt{3k_BT/m}$. N$_2$ at 300 K: about 517 m/s — molecules move at bullet-train-plus speeds, yet dinner smells arrive slowly: diffusion.",
      "vfy": "Companion audit: the trio $v_p = \\sqrt{2kT/m}$, $\\bar{v} = \\sqrt{8kT/\\pi m}$, $v_{\\text{rms}} = \\sqrt{3kT/m}$ must order $v_p \\lt \\bar{v} \\lt v_{\\text{rms}}$ — Jensen ($\\langle v\\rangle^{2} \\lt \\langle v^{2}\\rangle$) forces exactly this."
     },
     {
      "id": "TF-TH-04-Q03",
      "sub": "phase-transitions",
      "concept": "order-parameter",
      "diff": "seed",
      "q": "An ORDER PARAMETER is a quantity that",
      "o": [
       "diverges at $T_c$",
       "is always the density",
       "cannot be measured",
       "vanishes in the disordered phase and grows continuously from (or at) $T_c$ in the ordered phase"
      ],
      "a": 3,
      "sol": "Magnetization for ferromagnets, condensate fraction for BEC, density difference for liquid-gas: one number whose on/off across $T_c$ embodies the transition. Landau theory expands the free energy in it; critical exponents describe its rise $\\sim (T_c - T)^{\\beta}$.",
      "vfy": "Existence audit: for the 2D Ising model Onsager gives $M \\propto (T_c - T)^{1/8}$ — an order parameter with a specific fractional exponent, confirming the concept carries quantitative cargo."
     },
     {
      "id": "TF-TH-04-Q04",
      "sub": "kinetic-theory",
      "concept": "mean-free-path",
      "diff": "seed",
      "q": "The mean free path of hard-sphere molecules (diameter $d$, number density $n$) is",
      "o": [
       "$\\lambda = \\dfrac{1}{\\sqrt{2}\\,\\pi d^{2} n}$",
       "$\\lambda = \\dfrac{1}{n}$",
       "$\\lambda = \\pi d^{2}n$",
       "$\\lambda = \\dfrac{k_BT}{P}$ exactly"
      ],
      "a": 0,
      "sol": "A molecule sweeping collision cross-section $\\pi d^{2}$ meets another roughly every $1/(n\\pi d^{2})$; the $\\sqrt{2}$ corrects for BOTH bodies moving (relative speed $\\sqrt{2}\\,\\bar{v}$): $\\lambda = 1/(\\sqrt{2}\\pi d^{2}n)$. At atmospheric density: ~68 nm — a molecule's privacy radius.",
      "vfy": "Circuit audit: since $n = P/kT$, $\\lambda = k_BT/(\\sqrt{2}\\pi d^{2}P)$ — pressure halved at fixed $T$ doubles the path, the working rule of vacuum engineering."
     },
     {
      "id": "TF-TH-04-Q05",
      "sub": "ising-critical",
      "concept": "ising-model-def",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 200 150\" xmlns=\"http://www.w3.org/2000/svg\"><g stroke=\"#405060\" stroke-width=\"1.2\"><line x1=\"50\" y1=\"40\" x2=\"100\" y2=\"40\"/><line x1=\"100\" y1=\"40\" x2=\"150\" y2=\"40\"/><line x1=\"50\" y1=\"85\" x2=\"100\" y2=\"85\"/><line x1=\"100\" y1=\"85\" x2=\"150\" y2=\"85\"/><line x1=\"50\" y1=\"130\" x2=\"100\" y2=\"130\"/><line x1=\"100\" y1=\"130\" x2=\"150\" y2=\"130\"/><line x1=\"50\" y1=\"40\" x2=\"50\" y2=\"85\"/><line x1=\"50\" y1=\"85\" x2=\"50\" y2=\"130\"/><line x1=\"100\" y1=\"40\" x2=\"100\" y2=\"85\"/><line x1=\"100\" y1=\"85\" x2=\"100\" y2=\"130\"/><line x1=\"150\" y1=\"40\" x2=\"150\" y2=\"85\"/><line x1=\"150\" y1=\"85\" x2=\"150\" y2=\"130\"/></g><text x=\"45\" y=\"47\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"95\" y=\"47\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"145\" y=\"47\" fill=\"#d9a441\" font-size=\"13\">&#8595;</text><text x=\"45\" y=\"92\" fill=\"#d9a441\" font-size=\"13\">&#8595;</text><text x=\"95\" y=\"92\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"145\" y=\"92\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"45\" y=\"137\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"95\" y=\"137\" fill=\"#d9a441\" font-size=\"13\">&#8595;</text><text x=\"145\" y=\"137\" fill=\"#6ea8fe\" font-size=\"13\">&#8593;</text><text x=\"160\" y=\"60\" fill=\"#7ee787\" font-size=\"8\">s_i=&#177;1</text><text x=\"56\" y=\"118\" fill=\"#9db2c8\" font-size=\"8\">J</text></svg>",
      "q": "The Ising Hamiltonian on a lattice, spins $s_i = \\pm 1$, couples",
      "o": [
       "$H = -J\\sum_{\\langle ij\\rangle}s_i s_j - h\\sum_i s_i$ — NEAREST neighbors only, $J \\gt 0$ ferromagnetic",
       "$H = -J\\sum_{\\text{all pairs}}s_is_j$",
       "$H = Js_i$ per site",
       "$H = \\vec{s}_i\\times\\vec{s}_j$ vector products"
      ],
      "a": 0,
      "sol": "$H = -J\\sum_{\\langle ij\\rangle}s_is_j - h\\sum_i s_i$: parallel neighbor pairs pay $-J$, antiparallel $+J$; the field term tilts spins along $h$. Scalar spins, nearest neighbors — maximal simplification that nonetheless sustains a genuine phase transition (in $D \\geq 2$).",
      "vfy": "Ground audit: at $h = 0$, all-up and all-down both minimize $H$: the $Z_2$ symmetry whose spontaneous breaking IS ferromagnetism in this language."
     },
     {
      "id": "TF-TH-04-Q06",
      "sub": "fluctuations",
      "concept": "gibbs-fluctuation-response",
      "diff": "seed",
      "q": "The fluctuation-response connection says equilibrium fluctuations of an observable are controlled by its conjugate SUSCEPTIBILITY:",
      "o": [
       "they are unrelated",
       "bigger damping means bigger fluctuations",
       "$\\langle(\\Delta X)^{2}\\rangle = k_BT\\,\\chi$ family — the fluctuation-dissipation theorem",
       "fluctuations vanish at large response"
      ],
      "a": 2,
      "sol": "$\\langle(\\Delta X)^{2}\\rangle = k_BT\\partial\\langle X\\rangle/\\partial f$ (conjugate field $f$): response and fluctuation are the SAME second derivative of $\\ln Z$. Met examples: energy fluctuations $= kT^{2}C_V$ (TH-02-Q16), number fluctuations tie to compressibility — Einstein's $1/\\sqrt{N}$ droplets grow near criticality because $\\chi$ diverges.",
      "vfy": "Einstein audit: Brownian motion mobility and diffusion obey $D = \\mu k_BT$ — the 1905 working case of fluctuation-dissipation before the theorem had a name."
     },
     {
      "id": "TF-TH-04-Q07",
      "sub": "phase-transitions",
      "concept": "critical-point-definition",
      "diff": "standard",
      "q": "The critical point of the liquid-gas system terminates the coexistence line at the state where",
      "o": [
       "density becomes infinite",
       "pressure first reaches 1 atm",
       "$\\Delta V_{\\text{lg}} \\to 0$ and $(\\partial P/\\partial V)_T = (\\partial^{2}P/\\partial V^{2})_T = 0$ — the meniscus dissolves: liquid and gas become indistinguishable",
       "temperature reaches the triple point"
      ],
      "a": 2,
      "sol": "As $T \\to T_c^{-}$ the liquid-gas density gap closes to zero; the isotherm at $T_c$ is the flattest possible: both derivatives vanish (inflection). Above it, ONE supercritical fluid — the coexistence line simply ends. Order parameter $\\rho_l - \\rho_g$ and huge compressibility are its badges.",
      "vfy": "Opalescence audit: at criticality $\\kappa_T \\to \\infty$ and density fluctuations grow to visible wavelengths, scattering white light — the meniscus region glows milky: fluctuations made visible."
     },
     {
      "id": "TF-TH-04-Q08",
      "sub": "phase-transitions",
      "concept": "landau-expansion",
      "diff": "standard",
      "q": "Landau theory expands the free energy in the order parameter $m$ near $T_c$ as (symmetric case)",
      "o": [
       "$F = a(T)m + b m^{3}$",
       "$F = e^{-m/T}$",
       "$F = m\\ln m$ only",
       "$F = F_0 + a(T)m^{2} + bm^{4}$ with $a(T) = a_0(T - T_c)$, $b \\gt 0$"
      ],
      "a": 3,
      "sol": "Symmetry kills odd terms (for $h = 0$ magnets); stability needs $b \\gt 0$. Above $T_c$ the parabola bottoms at $m = 0$; below, $a \\lt 0$ tilts it into a double well and $\\pm\\sqrt{-a/2b}$ minima slide apart — continuous onset, mean-field exponents $\\beta = 1/2$, $\\gamma = 1$, $\\delta = 3$ dropping out for free.",
      "vfy": "Exponent audit: minimizing $a_0(T-T_c)m + bm^{3} = 0$ gives $m \\propto (T_c - T)^{1/2}$ — $\\beta = 1/2$ read directly off the expansion; the susceptibility $\\partial m/\\partial h \\propto |T - T_c|^{-1}$ gives $\\gamma = 1$."
     },
     {
      "id": "TF-TH-04-Q09",
      "sub": "kinetic-theory",
      "concept": "maxwell-boltzmann-dist",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"16\" y1=\"86\" x2=\"146\" y2=\"86\" stroke=\"#405060\"/><line x1=\"16\" y1=\"86\" x2=\"16\" y2=\"12\" stroke=\"#405060\"/><path d=\"M16 84 Q 30 30, 52 36 Q 78 44, 104 62 T 146 82\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.9\"/><line x1=\"47\" y1=\"86\" x2=\"47\" y2=\"38\" stroke=\"#d9a441\" stroke-dasharray=\"4 3\" stroke-width=\"1.4\"/><text x=\"50\" y=\"32\" fill=\"#d9a441\" font-size=\"8\">vp</text><text x=\"74\" y=\"54\" fill=\"#9db2c8\" font-size=\"8\">v_mean</text><text x=\"88\" y=\"66\" fill=\"#9db2c8\" font-size=\"8\">v_rms</text><text x=\"16\" y=\"20\" fill=\"#9db2c8\" font-size=\"8\">f(v)</text></svg>",
      "q": "The Maxwell-Boltzmann speed distribution in 3D is $f(v)\\,dv \\propto$",
      "o": [
       "$e^{-mv^{2}/2kT}dv$",
       "$v^{2}e^{-mv^{2}/2k_BT}dv$ — the $v^{2}$ phase-space shell weighting",
       "$v e^{-mv^{2}/2kT}dv$",
       "constant up to $v_{\\text{rms}}$"
      ],
      "a": 1,
      "sol": "Velocities are Gaussian per component ($\\propto e^{-mv_x^{2}/2kT}$); speeds collect whole shells of radius $v$, weight $4\\pi v^{2}$: $f(v) \\propto v^{2}e^{-mv^{2}/2k_BT}$. The $v^{2}$ head multiplied by the Gaussian tail draws the asymmetric hump with $v_p \\lt \\bar{v} \\lt v_{\\text{rms}}$.",
      "vfy": "Moment audit: $\\left[\\int_0^{\\infty}v^{3}e^{-mv^{2}/2kT}dv\\right]\\big/\\left[\\int_0^{\\infty}v^{2}e^{-mv^{2}/2kT}dv\\right] = \\sqrt{8kT/\\pi m}$, and $\\langle v^{2}\\rangle = 3kT/m$ — the raw distribution hands back both known averages."
     },
     {
      "id": "TF-TH-04-Q10",
      "sub": "kinetic-theory",
      "concept": "pressure-derivation",
      "diff": "standard",
      "q": "Kinetic theory derives the ideal-gas pressure as",
      "o": [
       "$P = \\dfrac{1}{3}nm\\langle v^{2}\\rangle$",
       "$P = nm\\langle v\\rangle$",
       "$P = \\dfrac{2}{3}nmv^{2}$",
       "$P = \\dfrac{nk_BT}{3}$ only"
      ],
      "a": 0,
      "sol": "Molecular bombardment: each hit refunds $2mv_x$ of momentum; flux $\\frac{1}{2}n\\bar{v}_x$-style counting over the box gives $P = \\frac{1}{3}nm\\langle v^{2}\\rangle$. Combined with equipartition $\\frac{1}{2}m\\langle v^{2}\\rangle = \\frac{3}{2}kT$: $P = nkT$ — the gas law DERIVED from mechanics, thermodynamics' first trophy from atoms.",
      "vfy": "Energy audit: $P = \\frac{2}{3}u$ with $u$ the translational kinetic energy density — the nonrelativistic cousin of photon $P = u/3$ (TF-TH-03-Q16) — the same virial family with a different dispersion power."
     },
     {
      "id": "TF-TH-04-Q11",
      "sub": "ising-critical",
      "concept": "1d-ising-no-transition",
      "diff": "standard",
      "q": "The 1D Ising model ($h = 0$) has NO phase transition at any finite temperature because",
      "o": [
       "domain walls cost too much energy",
       "spins cannot flip in one dimension",
       "a single wall of cost $2J$ gains entropy $\\sim k\\ln N$ — for ANY $T \\gt 0$ the entropy wins, disordering the chain",
       "its free energy is not analytic at $T = 0$ only"
      ],
      "a": 2,
      "sol": "Energy-entropy duel: inserting one domain wall costs $2J$ but buys $\\ln N$ arrangements: $\\Delta F = 2J - k_BT\\ln N \\lt 0$ for large $N$ at any $T \\gt 0$ — walls flood in, order dies. Only $T = 0$ orders 1D; 2D walls cost $\\propto$ length, so the duel goes the other way below $T_c$ (Peierls argument).",
      "vfy": "Exact audit: the transfer matrix gives $m = 0$ for all $T \\gt 0$ and correlation length $\\xi = -1/\\ln(\\tanh\\beta J)$ — finite for all finite $T$, diverging only at $T \\to 0$: exactly the no-transition verdict."
     },
     {
      "id": "TF-TH-04-Q12",
      "sub": "phase-transitions",
      "concept": "universality",
      "diff": "standard",
      "q": "UNIVERSALITY at continuous phase transitions means critical exponents depend only on",
      "o": [
       "microscopic coupling strengths",
       "the lattice brand",
       "dimension of space and symmetry of the order parameter — not microscopic detail",
       "$J/k_BT_c$"
      ],
      "a": 2,
      "sol": "Oxygen's liquid-gas, binary alloys, uniaxial ferromagnets in 3D share Ising-class exponents ($\\beta \\approx 0.326$) because critical fluctuations average away microscopic differences — only $D$ and the order-parameter symmetry class survive the renormalization group flow to the fixed point.",
      "vfy": "Observation audit: measured $\\beta$ for 3D Ising-like systems clusters near 0.326 across wildly different materials — magicians' hat of different couplings producing identical numbers, exactly as universality promises."
     },
     {
      "id": "TF-TH-04-Q13",
      "sub": "phase-transitions",
      "concept": "correlation-length-divergence",
      "diff": "standard",
      "q": "Approaching a critical point, the correlation length — range over which fluctuations are coordinated —",
      "o": [
       "shrinks to zero",
       "stays microscopic",
       "saturates at the lattice spacing",
       "diverges as $\\xi \\propto |T - T_c|^{-\\nu}$, enabling scale invariance"
      ],
      "a": 3,
      "sol": "$\\xi \\to \\infty$ as $|T-T_c|^{-\\nu}$: droplets of all sizes coexist, the system loses its length scale, and power laws replace exponentials everywhere. Scale invariance at criticality is the physical input of the renormalization group — and why exponents are pure numbers independent of detail.",
      "vfy": "Scattering audit: critical opalescence (TH-04-Q07) is $\\xi$ literally reaching optical wavelengths — fluctuation patches big enough to scatter light certify the divergence visually."
     },
     {
      "id": "TF-TH-04-Q14",
      "sub": "kinetic-theory",
      "concept": "collision-frequency",
      "diff": "standard",
      "q": "The collision frequency per molecule in a hard-sphere gas is",
      "o": [
       "$z = \\sqrt{2}\\pi d^{2}\\bar{v}n$",
       "$z = 1/(\\pi d^{2}n)$",
       "$z = \\bar{v}\\lambda$",
       "$z = n\\pi d^{2}$"
      ],
      "a": 0,
      "sol": "Rate = sweep speed times target density times cross-section, with relative speed $\\sqrt{2}\\bar{v}$: $z = \\sqrt{2}\\pi d^{2}n\\bar{v}$. Consistency: $z = \\bar{v}/\\lambda$ with the TF-TH-04-Q04 mean free path — a molecule at 300 K air suffers ~5 billion collisions a second.",
      "vfy": "Ratio audit: dividing Q4's $\\lambda$ formula into $\\bar{v}$ returns this $z$ exactly — the two kinetic theorems are each other's quotient by $\\bar{v}$."
     },
     {
      "id": "TF-TH-04-Q15",
      "sub": "ising-critical",
      "concept": "mean-field-ising-tc",
      "diff": "standard",
      "q": "Mean-field theory for the Ising ferromagnet (coordination number $z$, coupling $J$) predicts the critical temperature",
      "o": [
       "$k_BT_c = J$",
       "$k_BT_c = zJ^{2}$",
       "$k_BT_c = zJ$ — each spin feels the average field of its $z$ neighbors",
       "$k_BT_c = J/z$"
      ],
      "a": 2,
      "sol": "Replace neighbors by their mean: effective field $h_{\\text{eff}} = zJm$; self-consistency $m = \\tanh(\\beta zJm)$ acquires nonzero solutions when slopes match at origin: $\\beta_c zJ = 1$, i.e. $k_BT_c = zJ$. Simple, everywhere-2D-wrong-quantitatively (Onsager: $k_BT_c = 2.269J$ on square lattice vs MF $4J$) yet qualitatively immortal.",
      "vfy": "Square-lattice audit: MF overestimates $T_c$ ($4J$ vs $2.269J$) because fluctuations it ignores sabotage order — the direction of error is itself instructive."
     },
     {
      "id": "TF-TH-04-Q16",
      "sub": "fluctuations",
      "concept": "number-fluctuations",
      "diff": "standard",
      "q": "For a classical ideal gas in an open subvolume, the particle-number fluctuations obey",
      "o": [
       "$\\langle(\\Delta N)^{2}\\rangle = \\langle N\\rangle$ — Poisson bookkeeping, i.e. relative spread $1/\\sqrt{\\langle N\\rangle}$",
       "$\\langle(\\Delta N)^{2}\\rangle = \\langle N\\rangle^{2}$",
       "zero in equilibrium",
       "$\\langle(\\Delta N)^{2}\\rangle = k_TV$"
      ],
      "a": 0,
      "sol": "Grand-canonical derivative: $\\langle(\\Delta N)^{2}\\rangle = (k_BT)\\partial\\langle N\\rangle/\\partial\\mu$; ideal gas gives exactly $\\langle N\\rangle$ — Poisson statistics of independent arrivals. Compressibility enters generally: $\\langle(\\Delta N)^{2}\\rangle = \\langle N\\rangle k_BT \\kappa_T n$ — fluctuations read the softness directly.",
      "vfy": "Crowding audit: Fermi statistics SUPPRESS the factor (already-full seats block jiggle), Bose enhance it — measured in quantum gases; classical Poisson sits exactly between."
     },
     {
      "id": "TF-TH-04-Q17",
      "sub": "phase-transitions",
      "concept": "lambda-transition-helium",
      "diff": "standard",
      "q": "The specific heat of liquid helium-4 at the $\\lambda$-point (2.17 K) shows",
      "o": [
       "a finite step",
       "nothing unusual",
       "a symmetric log-divergent-looking spike shaped like the letter $\\lambda$ (logarithmic singularity, $\\alpha \\approx 0$) marking a continuous transition",
       "exponential freeze-out"
      ],
      "a": 2,
      "sol": "The measured $C$ spikes in the iconic $\\lambda$ shape near 2.17 K — the superfluid transition is CONTINUOUS (no latent heat) with a near-logarithmic singularity ($\\alpha \\approx -0.013$ in microgravity measurements). Its sibling: Bose condensation dressed by interactions.",
      "vfy": "Two-fluid audit: below $T_\\lambda$ helium flows through capillaries without viscosity while fountains shoot uphill when heated — impossible without a genuine new phase on the far side of the spike."
     },
     {
      "id": "TF-TH-04-Q18",
      "sub": "kinetic-theory",
      "concept": "effusion-rates",
      "diff": "standard",
      "q": "Two gases effuse through a pinhole at rates in the ratio (Graham's law)",
      "o": [
       "$r_1/r_2 = \\sqrt{M_2/M_1}$ — inverse square root of molar mass",
       "$r_1/r_2 = M_1/M_2$",
       "$r_1/r_2 = M_2/M_1$",
       "$r_1/r_2 = (M_2/M_1)^{2}$"
      ],
      "a": 0,
      "sol": "Effusion rate counts wall arrivals: $\\propto n\\bar{v} \\propto 1/\\sqrt{M}$ at equal $P, T$. Hence $r_1/r_2 = \\bar{v}_1/\\bar{v}_2 = \\sqrt{M_2/M_1}$. The margin ($\\sqrt{352/349} \\approx 1.0043$ for UF$_6$) is small enough to demand cascades — the uranium enrichment industry's physics invoice.",
      "vfy": "Rayleigh audit: repeated stages multiply the per-stage factor: separation factor compounds as $(M_2/M_1)^{N_{\\text{stage}}/2}$ — the cascade math only compounds iff the single-stage law is the stated root."
     },
     {
      "id": "TF-TH-04-Q19",
      "sub": "ising-critical",
      "concept": "onsager-exponents",
      "diff": "apex",
      "q": "Onsager's exact 2D Ising solution gives the magnetization critical exponent",
      "o": [
       "$\\beta = 1/2$ (mean-field)",
       "$\\beta = 1/8$ — $M \\propto (T_c - T)^{1/8}$, startlingly flat near $T_c$",
       "$\\beta = 1/3$",
       "$\\beta = 2$"
      ],
      "a": 1,
      "sol": "$M(T) = \\left[1 - \\sinh^{-4}(2J/kT)\\right]^{1/8}$ below $T_c$: magnetization clings to near-full value then crashes with exponent $1/8$ — versus mean-field's gentle $1/2$. The transfer-matrix solution (1944) was the first exact non-mean-field critical behavior, founding the whole accuracy revolution.",
      "vfy": "Cross-check audit: the same solution yields the logarithmic $C_v$ divergence ($\\alpha = 0$) and $\\gamma = 7/4$ — the full 2D Ising exponent family hanging together non-trivially."
     },
     {
      "id": "TF-TH-04-Q20",
      "sub": "phase-transitions",
      "concept": "critical-slowing",
      "diff": "apex",
      "q": "CRITICAL SLOWING DOWN at a continuous transition refers to",
      "o": [
       "molecules freezing statically",
       "$c$ falling below light speed",
       "relaxation times diverging as $\\tau \\propto \\xi^{z}$, since ever-larger correlated droplets reorganize ever more slowly",
       "measurement noise only"
      ],
      "a": 2,
      "sol": "Dynamics inherits the static divergence: to equilibrate, coherence must spread over regions of size $\\xi \\to \\infty$, so relaxation $\\tau \\propto \\xi^{z}$ (dynamic exponent $z$). Near criticality systems respond glacially — a practical hazard for simulations and a diagnostic of approach to $T_c$.",
      "vfy": "Scaling audit: combining $\\tau \\propto \\xi^{z}$ with $\\xi \\propto |T-T_c|^{-\\nu}$ gives $\\tau \\propto |T-T_c|^{-\\nu z}$ — the measurable finite-time signature that dynamic light scattering tracks directly."
     },
     {
      "id": "TF-TH-04-Q21",
      "sub": "ising-critical",
      "concept": "peierls-argument",
      "diff": "apex",
      "q": "The Peierls argument proves 2D Ising order survives at low $T$ by showing domain walls",
      "o": [
       "are energetically free",
       "cost $\\propto$ perimeter while entropy per shape stays bounded — energy ($2J \\times$ length) wins below some $T_c$, so a single giant wall cannot roam free",
       "cannot exist in 2D",
       "appeal to quantum mechanics"
      ],
      "a": 1,
      "sol": "A closed wall of length $L$ costs $2JL$; the census of shapes is bounded by $\\sim 3^{L}$ walks — comparing the two exponentials shows closed droplets stay rare below a finite $T_c$. Energy-versus-entropy with geometry counted honestly: the rigorous bridge between 1D's failure (Q11) and 2D's success.",
      "vfy": "Consistency audit: the Peierls bound underestimates $T_c$ but Onsager CONFIRMS a nonzero one — the argument's job is existence, and existence it delivers."
     },
     {
      "id": "TF-TH-04-Q22",
      "sub": "fluctuations",
      "concept": "brownian-einstein",
      "diff": "apex",
      "q": "Einstein's 1905 result for a Brownian particle's mean-square displacement in a fluid is",
      "o": [
       "$\\langle x^{2}\\rangle = v^{2}t^{2}$ ballistic",
       "$\\langle x^{2}\\rangle = 2Dt$ in 1D, $D = \\dfrac{k_BT}{6\\pi\\eta a}$ — diffusion constant from drag and temperature alone",
       "$\\langle x^{2}\\rangle \\propto \\sqrt{t}$",
       "$\\langle x^{2}\\rangle = k_BT t^{2}/m$"
      ],
      "a": 1,
      "sol": "Balancing diffusion current against mobility drag gives the Einstein relation $D = \\mu k_BT$ with Stokes mobility $\\mu = 1/(6\\pi\\eta a)$; then $\\langle x^{2}\\rangle = 2Dt$ (per dimension). Perrin's microscopy of gamboge grains measured $N_A$ this way — atoms won their citizenship through visible jitter.",
      "vfy": "Random-walk audit: the linear-in-time variance mirrors TF-MP-05-Q09's $\\langle R^{2}\\rangle = N\\ell^{2}$ with $N \\propto t$ steps — same mathematics, one molecular, one colloidal."
     },
     {
      "id": "TF-TH-04-Q23",
      "sub": "phase-transitions",
      "concept": "scaling-relations-exponents",
      "diff": "apex",
      "q": "Scaling theory ties critical exponents together; one such identity (Rushbrooke) reads",
      "o": [
       "$\\alpha + 2\\beta + \\gamma = 2$",
       "$\\alpha\\beta\\gamma = 1$",
       "$\\alpha + \\beta + \\gamma = 1$",
       "no relations exist — all exponents are independent"
      ],
      "a": 0,
      "sol": "Rushbrooke: $\\alpha + 2\\beta + \\gamma = 2$, with siblings Widom $\\gamma = \\beta(\\delta - 1)$ and hyperscaling $\\nu D = 2 - \\alpha$ (valid below the upper critical dimension). Check 2D Ising: $0 + 2/8 + 7/4 = 2$ ✓; mean field: $0 + 1 + 1 = 2$ ✓ — the identities adapt to both true and approximate answers.",
      "vfy": "Measurement audit: real 3D Ising values $\\alpha \\approx 0.11$, $\\beta \\approx 0.326$, $\\gamma \\approx 1.237$: sum $0.11 + 0.65 + 1.24 = 2.00$ — experiment respects the identity to two decimals."
     },
     {
      "id": "TF-TH-04-Q24",
      "sub": "fluctuations",
      "concept": "wiener-khintchine-noise",
      "diff": "apex",
      "q": "The Wiener-Khintchine theorem identifies the power spectral density of a stationary random signal with",
      "o": [
       "its rms value squared",
       "the derivative of its mean",
       "the FOURIER TRANSFORM of its autocorrelation function",
       "$1/f$ universally"
      ],
      "a": 2,
      "sol": "$S(\\omega) = \\int_{-\\infty}^{\\infty}\\langle x(t)x(t+\\tau)\\rangle e^{i\\omega\\tau}d\\tau$: spectrum = transform of memory. Johnson-Nyquist noise is its showcase: white spectrum $4k_BTR$, flat because equilibrium voltage memory is microscopically short-lived.",
      "vfy": "Inverse audit: setting $\\tau = 0$ inside the inverse transform gives $\\langle x^{2}\\rangle = \\int S(\\omega)d\\omega/2\\pi$ — total variance equals integrated spectrum, the book-balancing identity of the theorem."
     },
     {
      "id": "TF-TH-04-Q25",
      "sub": "ising-critical",
      "concept": "spontaneous-symmetry-breaking",
      "diff": "apex",
      "q": "Spontaneous symmetry breaking in the ferromagnet means that below $T_c$",
      "o": [
       "the Hamiltonian loses its symmetry",
       "all spins must point up by law",
       "fluctuations choose randomly per measurement but globally cancel",
       "the symmetric equations select a NON-symmetric ground state: bulk $h \\to 0^{\\pm}$ leaves $\\pm M$ frozen in, the $Z_2$ symmetry broken by the state, not the law"
      ],
      "a": 3,
      "sol": "The equations keep up-down symmetry; the INFINITE system cannot flip coherently, so an infinitesimal field (or history) chooses a direction that then persists ($h \\to 0$ AFTER $N \\to \\infty$ is the rigorous sequence). Goldstone modes, Higgs mechanism, and broken gauge symmetry are its decorated descendants.",
      "vfy": "Order audit: the two-limit order matters — $\\lim_{h\\to 0}\\lim_{N\\to\\infty}M(h,N) \\neq 0$ while the finite-$N$ limit is zero; swapping limits erases the phase, which is why thermodynamic limit precedes everything."
     }
    ]
   },
   {
    "id": "TF-TH-05",
    "lane": "thermo",
    "stage": "T3",
    "title": "Engines, Cycles & Thermodynamic Frontiers",
    "focus": [
     "engines-cycles",
     "laws-maxwell",
     "blackbody",
     "ising-critical"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-TH-05-Q01",
      "sub": "engines-cycles",
      "concept": "otto-efficiency",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 220 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"126\" x2=\"206\" y2=\"126\" stroke=\"#405060\"/><line x1=\"30\" y1=\"126\" x2=\"30\" y2=\"16\" stroke=\"#405060\"/><text x=\"196\" y=\"142\" fill=\"#9db2c8\" font-size=\"9\">V</text><text x=\"12\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">P</text><line x1=\"70\" y1=\"58\" x2=\"70\" y2=\"116\" stroke=\"#d9a441\" stroke-width=\"2\"/><line x1=\"150\" y1=\"50\" x2=\"150\" y2=\"104\" stroke=\"#d9a441\" stroke-width=\"2\"/><path d=\"M150 104 C 120 100 95 72 70 58\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><path d=\"M70 116 C 95 102 120 74 150 50\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><circle cx=\"150\" cy=\"104\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"156\" y=\"108\" fill=\"#e5534b\" font-size=\"8\">1</text><circle cx=\"70\" cy=\"58\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"62\" y=\"54\" fill=\"#e5534b\" font-size=\"8\">2</text><circle cx=\"70\" cy=\"116\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"62\" y=\"124\" fill=\"#e5534b\" font-size=\"8\">3</text><circle cx=\"150\" cy=\"50\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"156\" y=\"48\" fill=\"#e5534b\" font-size=\"8\">4</text><text x=\"120\" y=\"34\" fill=\"#7ee787\" font-size=\"8\">adiabats + isochores</text></svg>",
      "q": "The ideal Otto cycle (petrol engine: two adiabats + two isochores) with compression ratio $r$ has efficiency",
      "o": [
       "$\\eta = 1 - \\dfrac{1}{r}$",
       "$\\eta = 1 - r^{1-\\gamma}$",
       "$\\eta = 1 - T_c/T_h$ only",
       "$\\eta = \\gamma/r$"
      ],
      "a": 1,
      "sol": "Heat in/out at constant volume: $Q \\propto \\Delta T$ on each isochore; the two adiabats pinch the temperature ratios through $TV^{\\gamma-1}$, giving $\\eta = 1 - (V_2/V_1)^{\\gamma-1} = 1 - r^{1-\\gamma}$. Compression ratio is the ONLY knob — why engines chase high $r$ until knock ($r \\sim 10$–$12$ petrol) stops them.",
      "vfy": "Carnot audit: the Otto efficiency always falls BELOW the Carnot bound $1 - T_{min}/T_{max}$ of its extreme temperatures — it must, or the second law would be violated."
     },
     {
      "id": "TF-TH-05-Q02",
      "sub": "engines-cycles",
      "concept": "cop-definitions",
      "diff": "seed",
      "q": "Coefficients of performance for a refrigerator and a heat pump are defined as",
      "o": [
       "$\\mathrm{COP}_{\\text{fridge}} = Q_c/W$ (heat LIFTED per work); $\\mathrm{COP}_{\\text{pump}} = Q_h/W$ (heat DELIVERED per work)",
       "both $W/Q$",
       "both equal $\\eta$",
       "$\\mathrm{COP} = T_h/T_c$ universally"
      ],
      "a": 0,
      "sol": "COP is \"what you want / what you pay\": a fridge wants $Q_c$ removed, a pump wants $Q_h$ delivered; both divide by work in. Since $Q_h = Q_c + W$, pump COP always exceeds fridge COP by exactly 1 — and since they can exceed 1 enormously, marketing deftly calls them \"300% efficient\" heaters.",
      "vfy": "Carnot audit: reversible limits $T_c/(T_h - T_c)$ and $T_h/(T_h - T_c)$ differ by exactly 1, matching TF-TH-01-Q25 — the definitions nest the maxima faithfully."
     },
     {
      "id": "TF-TH-05-Q03",
      "sub": "laws-maxwell",
      "concept": "kelvin-statement",
      "diff": "seed",
      "q": "The Kelvin-Planck statement of the second law forbids a cyclic device that",
      "o": [
       "produces any work at all",
       "uses two reservoirs",
       "has efficiency below Carnot",
       "absorbs heat from ONE reservoir and converts it ENTIRELY into work — nothing else happening"
      ],
      "a": 3,
      "sol": "One bath + full conversion: forbidden. Every honest engine must dump waste heat to a colder bath — $\\eta \\lt 1$ grudgingly accepted, $T_c/T_h$ the tax rate. Equivalent to Clausius's no-free-cooling statement, and its violation would power ships by chilling the ocean.",
      "vfy": "Cycle audit: TF-TH-01-Q01's $\\oint dU = 0$ means net work out requires net heat in — the Kelvin statement adds the crucial qualifier: net heat CANNOT come from a single temperature."
     },
     {
      "id": "TF-TH-05-Q04",
      "sub": "engines-cycles",
      "concept": "carnot-cycle-structure",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"20\" y1=\"86\" x2=\"146\" y2=\"86\" stroke=\"#405060\"/><line x1=\"20\" y1=\"86\" x2=\"20\" y2=\"12\" stroke=\"#405060\"/><path d=\"M45 26 Q 62 40, 78 52\" fill=\"none\" stroke=\"#e5534b\" stroke-width=\"1.9\"/><path d=\"M78 52 Q 96 66, 116 74\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.9\"/><path d=\"M116 74 Q 96 82, 74 78\" fill=\"none\" stroke=\"#e5534b\" stroke-width=\"1.9\"/><path d=\"M74 78 Q 52 62, 45 26\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.9\" stroke-dasharray=\"1 0\"/><text x=\"50\" y=\"24\" fill=\"#e5534b\" font-size=\"7\">isotherm Th</text><text x=\"96\" y=\"86\" fill=\"#9db2c8\" font-size=\"7\">isotherm Tc</text><text x=\"16\" y=\"20\" fill=\"#9db2c8\" font-size=\"8\">P</text><text x=\"138\" y=\"94\" fill=\"#9db2c8\" font-size=\"8\">V</text></svg>",
      "q": "The Carnot cycle — the efficiency ceiling machine of classical thermodynamics — consists of",
      "o": [
       "two isotherms and two isobars",
       "two adiabats and two isochores",
       "four isotherms",
       "two reversible ISOTHERMS (bath contact) joined by two reversible ADIABATS (insulated legs)"
      ],
      "a": 3,
      "sol": "Isothermal expansion at $T_h$ (absorb $Q_h$), adiabatic expansion to $T_c$, isothermal compression (reject $Q_c$), adiabatic compression home. Reversible everywhere, baths only at the two temperatures: the entropy books $Q_h/T_h = Q_c/T_c$ close, which is why its efficiency is THE cap.",
      "vfy": "T-S audit: on a $T$-$S$ diagram the cycle is a RECTANGLE (isotherms horizontal, adiabats vertical) with area $= W = (T_h - T_c)\\Delta S$ — efficiency read off as the aspect ratio."
     },
     {
      "id": "TF-TH-05-Q05",
      "sub": "laws-maxwell",
      "concept": "gamma-monatomic",
      "diff": "seed",
      "q": "For an ideal MONATOMIC gas, the adiabatic index $\\gamma = C_P/C_V$ equals",
      "o": [
       "$\\gamma = 7/5$",
       "$\\gamma = 1$",
       "$5/3$ — from $f = 3$: $C_V = \\frac{3}{2}R$, $C_P = \\frac{5}{2}R$",
       "$4/3$"
      ],
      "a": 2,
      "sol": "$f = 3$ (translations only): $C_V = \\frac{3}{2}R$, Mayer adds $R$: $C_P = \\frac{5}{2}R$, ratio $5/3$. Diatomic at room $T$: $f = 5$ and $\\gamma = 7/5$. Measured sound speed $c_s = \\sqrt{\\gamma RT/M}$ reads $\\gamma$ off a standing wave — atom counting by acoustics.",
      "vfy": "Noble audit: helium/neon/argon all show $\\gamma = 1.66$ to experiment precision — monatomic predictions confirmed across the noble column."
     },
     {
      "id": "TF-TH-05-Q06",
      "sub": "blackbody",
      "concept": "stefan-surface-flux",
      "diff": "seed",
      "q": "The total radiant flux from a blackbody surface is",
      "o": [
       "$F = \\sigma T^{4}$ with $\\sigma = 5.67\\times10^{-8}$ W m$^{-2}$ K$^{-4}$",
       "$F = \\sigma T^{2}$",
       "$F = aT^{4}/3$",
       "$F = hc/\\lambda^{5}$"
      ],
      "a": 0,
      "sol": "Integrate the Planck hemispheric flux (cosine-weighted) over frequency: $F = \\sigma T^{4}$, $\\sigma = \\frac{2\\pi^{5}k^{4}}{15h^{3}c^{2}} = \\frac{ac}{4}$. The $T^{4}$ is why small temperature edits swing stellar luminosities — and why Earth's radiative balance arithmetic is a one-line climate skeleton.",
      "vfy": "Sun audit: solar surface flux $\\sigma\\,5800^{4} \\approx 6.3\\times10^{7}$ W/m$^{2}$ diluted by $(R_\\odot/d)^{2}$ gives the ${\\approx}\\,1360$ W/m$^{2}$ solar constant — two numbers separated by pure geometry."
     },
     {
      "id": "TF-TH-05-Q07",
      "sub": "engines-cycles",
      "concept": "otto-vs-carnot",
      "diff": "standard",
      "q": "An Otto cycle and a Carnot cycle spanning the SAME extreme temperatures differ in efficiency because",
      "o": [
       "they are equal always",
       "Carnot is lower",
       "Otto EXCEEDS Carnot",
       "heat enters the Otto at RISING temperature (isochoric combustion), so its mean heat-input $T$ lies below $T_h$ — lowering efficiency below $1 - T_c/T_h$"
      ],
      "a": 3,
      "sol": "Carnot sips ALL heat at $T_h$ and dumps at $T_c$; realistic cycles spread heat exchange over temperature swings. Mean-temperature bookkeeping ($\\eta_{\\text{any}} = 1 - \\bar{T}_{\\text{out}}/\\bar{T}_{\\text{in}}$ for reversible cycles) immediately ranks Otto below Carnot between the same pillars — a thermodynamic averaging argument, not brand loyalty.",
      "vfy": "Number audit: $r = 8$, $\\gamma = 1.4$ gives $\\eta_{\\text{Otto}} = 1 - 8^{-0.4} \\approx 56.5\\%$, while Carnot across its (huge) internal extremes would claim far more — direction of inequality confirmed."
     },
     {
      "id": "TF-TH-05-Q08",
      "sub": "engines-cycles",
      "concept": "diesel-vs-otto",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 220 150\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"126\" x2=\"206\" y2=\"126\" stroke=\"#405060\"/><line x1=\"30\" y1=\"126\" x2=\"30\" y2=\"16\" stroke=\"#405060\"/><text x=\"196\" y=\"142\" fill=\"#9db2c8\" font-size=\"9\">V</text><text x=\"12\" y=\"20\" fill=\"#9db2c8\" font-size=\"9\">P</text><line x1=\"70\" y1=\"56\" x2=\"100\" y2=\"56\" stroke=\"#d9a441\" stroke-width=\"2\"/><line x1=\"150\" y1=\"48\" x2=\"150\" y2=\"104\" stroke=\"#d9a441\" stroke-width=\"2\"/><path d=\"M150 104 C 120 100 95 72 70 56\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><path d=\"M100 56 C 120 50 140 50 150 48\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><circle cx=\"150\" cy=\"104\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"156\" y=\"108\" fill=\"#e5534b\" font-size=\"8\">1</text><circle cx=\"70\" cy=\"56\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"62\" y=\"52\" fill=\"#e5534b\" font-size=\"8\">2</text><circle cx=\"100\" cy=\"56\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"92\" y=\"50\" fill=\"#e5534b\" font-size=\"8\">3</text><circle cx=\"150\" cy=\"48\" r=\"2.5\" fill=\"#e5534b\"/><text x=\"156\" y=\"48\" fill=\"#e5534b\" font-size=\"8\">4</text><text x=\"116\" y=\"30\" fill=\"#7ee787\" font-size=\"8\">isobar 2&#8594;3</text></svg>",
      "q": "The Diesel cycle differs from Otto in that combustion is modeled at",
      "o": [
       "constant VOLUME (same as Otto)",
       "constant ENTROPY",
       "constant PRESSURE (controlled fuel injection), with cutoff ratio $\\rho$ degrading $\\eta$ below $1 - r^{1-\\gamma}$ at equal $r$",
       "constant temperature"
      ],
      "a": 2,
      "sol": "Diesel: compress adiabatically, burn at constant $P$ (fuel squirted into hot air), expand adiabatically, exhaust at constant $V$: $\\eta = 1 - r^{1-\\gamma}\\frac{\\rho^{\\gamma}-1}{\\gamma(\\rho-1)}$. The cutoff correction $[\\rho^{\\gamma}-1]/[\\gamma(\\rho-1)]$ exceeds 1 — Diesel trades peak efficiency for compression-only ignition and far higher $r$ ($\\sim 18$–$25$), winning overall.",
      "vfy": "Limit audit: $\\rho \\to 1$ shrinks constant-pressure burning to a point, and the formula relaxes exactly onto Otto — the two cycles continuously merge at zero cutoff."
     },
     {
      "id": "TF-TH-05-Q09",
      "sub": "laws-maxwell",
      "concept": "joule-coefficient-real-gas",
      "diff": "standard",
      "q": "Joule free expansion of a van der Waals gas (isolated, $\\Delta U = 0$) cools it because",
      "o": [
       "work is done on the walls",
       "momentum dissipates",
       "attraction potential ($a$) increases as molecules separate — kinetic energy (temperature) pays the bill",
       "$T$ cannot change in free expansion"
      ],
      "a": 2,
      "sol": "For vdW, $(\\partial U/\\partial V)_T = an^{2}/V^{2} \\gt 0$: expanding at zero total $U$ converts kinetic to intermolecular potential — temperature drops by $\\Delta T \\approx -\\frac{an}{C_V V}$-style scaling. Ideal gas ($a = 0$) shows nothing: the Joule coefficient senses attraction directly.",
      "vfy": "Consistency audit: this is the same $a$ that fixed $(\\partial U/\\partial V)_T$ in TF-TH-01-Q08 — free expansion and the energy equation measure the SAME constant by different plumbing."
     },
     {
      "id": "TF-TH-05-Q10",
      "sub": "laws-maxwell",
      "concept": "adiabatic-lapse-rate",
      "diff": "standard",
      "q": "The dry adiabatic lapse rate — cooling of a lifted air parcel — is",
      "o": [
       "$dT/dz = -g/c_p$ about $9.8$ K/km",
       "$dT/dz = -R/c_p$",
       "$dT/dz = +g/c_p$",
       "$dT/dz = 0$ (atmosphere is isothermal)"
      ],
      "a": 0,
      "sol": "Parcel rises quasi-adiabatically: hydrostatics $dP = -\\rho g\\,dz$ plus adiabatic $T \\propto P^{R/c_p}$-structure combine to $dT/dz = -g/c_p \\approx -9.8$ K/km for dry air. Mountain wind compresses on descent (foehn warmth); saturated parcels shed latent heat and cool slower — the wet rate.",
      "vfy": "Aviation audit: standard atmosphere indeed drops about 6.5 K/km in the troposphere — between dry and saturated, exactly the bracket the theory sets."
     },
     {
      "id": "TF-TH-05-Q11",
      "sub": "engines-cycles",
      "concept": "carnot-work-output",
      "diff": "standard",
      "q": "A Carnot engine between 600 K and 300 K absorbs 1000 J per cycle from the hot bath. Work output per cycle is",
      "o": [
       "$1000$ J",
       "$500$ J",
       "$250$ J",
       "$W = Q_h\\eta = 1000\\left(1 - \\dfrac{300}{600}\\right) = 500$ J of work, 500 J rejected"
      ],
      "a": 3,
      "sol": "$\\eta = 1 - 300/600 = 0.5$: $W = \\eta Q_h = 500$ J; the remaining $Q_c = 500$ J exits at 300 K ($Q_c/Q_h = T_c/T_h$). Any real engine measuring higher would be a second-law journalist's dream and a patent office's rejection slip.",
      "vfy": "Entropy audit: entropy in $1000/600 = 5/3$ J/K, entropy out $500/300 = 5/3$ J/K — balanced books, reversible as advertised."
     },
     {
      "id": "TF-TH-05-Q12",
      "sub": "laws-maxwell",
      "concept": "thermodynamic-temperature",
      "diff": "standard",
      "q": "Kelvin's absolute temperature is DEFINED via reversible engines by the ratio rule",
      "o": [
       "$T$ by ideal-gas law only",
       "$\\dfrac{T_2}{T_1} = \\dfrac{Q_2}{Q_1}$ for a reversible engine between the two baths",
       "using mercury expansion",
       "$T \\propto PV$ is axiomatically absolute"
      ],
      "a": 1,
      "sol": "Define $\\Theta$ so a reversible engine's heats satisfy $Q_2/Q_1 = \\Theta_2/\\Theta_1$ — universal since all reversible engines share efficiency (Carnot's theorem). Fix one point (triple point of water $= 273.16$ K) and every temperature is measurable in principle by engine heat ratios — thermometer-independent thermometry.",
      "vfy": "Gas audit: ideal-gas temperature matches Kelvin's — inserting $PV = nRT$ into a Carnot loop shows the gas scale ratio equals the heat ratio, so the two scales coincide exactly."
     },
     {
      "id": "TF-TH-05-Q13",
      "sub": "blackbody",
      "concept": "blackbody-u-vs-flux",
      "diff": "standard",
      "q": "Energy density $u$ of cavity radiation and the hemispheric flux emitted through a hole are related by",
      "o": [
       "$F = u c$",
       "$F = u c/2$",
       "$F = \\dfrac{uc}{4}$ — the $\\frac{1}{4}$ geometric factor from isotropic angular averaging",
       "$F = 4uc$"
      ],
      "a": 2,
      "sol": "Isotropic radiation crossing a patch carries $\\frac{1}{2}$ from the outward hemisphere times $\\langle\\cos\\theta\\rangle = 1/2$: $F = u c \\times \\frac{1}{2} \\times \\frac{1}{2} = uc/4$. Hence $\\sigma = ac/4$ — the geometric quarter powering TF-TH-05-Q06's flux law.",
      "vfy": "Sun-audit consistency: $a(5800)^{4}c/4$ reproduces $\\sigma\\,5800^{4}$ identically because $\\sigma$ was defined as $ac/4$ — the two constants are one geometry apart."
     },
     {
      "id": "TF-TH-05-Q14",
      "sub": "laws-maxwell",
      "concept": "entropy-conduction-baths",
      "diff": "standard",
      "q": "Heat $Q$ conducts directly from a bath at $T_h$ to one at $T_c$. The total entropy change is",
      "o": [
       "zero — heat is conserved",
       "$Q\\left(\\dfrac{1}{T_c} - \\dfrac{1}{T_h}\\right) \\gt 0$ — irreversibility paid in entropy",
       "$Q\\left(\\dfrac{1}{T_h} - \\dfrac{1}{T_c}\\right)$ negative",
       "$Q/(T_h + T_c)$"
      ],
      "a": 1,
      "sol": "Each bath changes entropy quasi-statically (infinite heat capacity): hot loses $Q/T_h$, cold gains $Q/T_c$; total $\\Delta S = Q(1/T_c - 1/T_h) \\gt 0$ whenever $T_h \\gt T_c$. Direct conduction is irreversible BECAUSE the equal-and-opposite heats buy more entropy at the cheap end.",
      "vfy": "Equal-$T$ audit: at $T_h = T_c$ the gain is zero — reversible limit reached exactly where the temperature difference vanishes, as the second law promises."
     },
     {
      "id": "TF-TH-05-Q15",
      "sub": "engines-cycles",
      "concept": "stirling-carnot-ideal",
      "diff": "standard",
      "q": "An ideal Stirling cycle WITH perfect regenerator (two isochores through a heat store) achieves",
      "o": [
       "Otto efficiency",
       "$\\eta = 0.5$ universal",
       "half Carnot always",
       "exactly the CARNOT efficiency $1 - T_c/T_h$ — regeneration makes the isochore heat flows internal, free of cost"
      ],
      "a": 3,
      "sol": "Without regeneration, isochoric heat transfers to external baths wreck efficiency; with a perfect regenerator those heats loop INSIDE the machine — the baths see only the two isothermal legs. What remains is Carnot in disguise: $2$ isotherms + free internal shuffles $\\Rightarrow \\eta = 1 - T_c/T_h$.",
      "vfy": "Ledger audit: the regenerator stores $Q_{\\text{hot leg}}$ and returns it on the cold leg with zero net exchange — subtracting internal loops from the books leaves exactly the Carnot heat pair."
     },
     {
      "id": "TF-TH-05-Q16",
      "sub": "ising-critical",
      "concept": "curie-weiss",
      "diff": "standard",
      "q": "The Curie-Weiss law for a ferromagnet above $T_c$ gives susceptibility",
      "o": [
       "$\\chi = C/(T - T_c)$ — the MF form of $\\gamma = 1$: divergence at $T_c$",
       "$\\chi = C/T$ always",
       "$\\chi = C T$",
       "$\\chi = C/(T + T_c)$"
      ],
      "a": 0,
      "sol": "Mean-field self-consistency $m = \\tanh(\\beta(zJm + h))$ expanded at small $m$: $\\chi \\propto 1/(T - zJ/k) = C/(T - T_c)$ — Curie's $1/T$ translated down by the internal field. Real magnets follow $\\chi \\propto (T - T_c)^{-\\gamma}$ with $\\gamma \\approx 1.24$–$1.4$ near enough criticality: MF right structure, wrong exponent.",
      "vfy": "High-$T$ audit: $T \\gg T_c$ recovers Curie $\\chi \\approx C/T$ — the interacting law must and does relax to the non-interacting one when correlations die."
     },
     {
      "id": "TF-TH-05-Q17",
      "sub": "laws-maxwell",
      "concept": "why-cp-exceeds-cv",
      "diff": "standard",
      "q": "For ANY stable material $C_P \\gt C_V$ thermodynamically because at constant pressure",
      "o": [
       "work is forbidden",
       "measured heat includes expansion work AGAINST the surroundings: $C_P - C_V = TV\\alpha^{2}/\\kappa_T \\geq 0$ by stability",
       "the gas is ideal",
       "entropy grows"
      ],
      "a": 1,
      "sol": "Part of the heat fed at constant pressure leaves as $P\\,dV$ work, never reaching $U$: $C_P$ must exceed $C_V$. The exact difference $TV\\alpha^{2}/\\kappa_T$ is a square over a positive compressibility — smashing any chance of equality... and for condensed matter it is small ($\\alpha$ tiny), so solids barely distinguish them.",
      "vfy": "Ideal audit: the formula returns $nR$ per amount for ideal gas — the general inequality nests the gas identity inside it (TF-TH-01-Q14 rerun)."
     },
     {
      "id": "TF-TH-05-Q18",
      "sub": "blackbody",
      "concept": "photon-number-density",
      "diff": "standard",
      "q": "The photon NUMBER density (not energy) of blackbody radiation scales as",
      "o": [
       "$n_\\gamma \\propto T^{4}$",
       "$n_\\gamma \\propto T^{2}$",
       "$n_\\gamma \\propto e^{-T}$",
       "$n_\\gamma \\propto T^{3}$ — with mean photon energy $\\approx 2.70\\,k_BT$"
      ],
      "a": 3,
      "sol": "$n_\\gamma = \\frac{8\\pi}{c^{3}}\\int_0^{\\infty}\\frac{\\nu^{2}d\\nu}{e^{h\\nu/kT}-1} = \\frac{16\\pi\\zeta(3)}{c^{3}}\\left(\\frac{kT}{h}\\right)^{3} \\propto T^{3}$, while energy density took four powers (Q10): mean energy per photon $u/n \\approx 2.70\\,k_BT$. Cosmic background today: $\\sim 411$ photons/cm$^{3}$ at 2.725 K.",
      "vfy": "Ratio audit: $(T^{4})/(T^{3}) \\propto T$ — the mean photon energy must scale linearly with $T$ by Wien scaling alone, and $u/n_\\gamma$ honors it automatically."
     },
     {
      "id": "TF-TH-05-Q19",
      "sub": "engines-cycles",
      "concept": "exergy-availability",
      "diff": "apex",
      "q": "The maximum useful work (exergy) extractable as a system equilibrates with an environment at $(T_0, P_0)$ is",
      "o": [
       "$W_{\\text{max}} = \\Delta H$ always",
       "$W_{\\text{max}} = Q$",
       "zero for heat",
       "$W_{\\text{max}} = \\Delta U + P_0\\Delta V - T_0\\Delta S$ — the environment claims its $T_0\\Delta S$ and $P_0\\Delta V$ tribute first"
      ],
      "a": 3,
      "sol": "Combine first law with the second: heat drawn from the dead environment costs $T_0\\Delta S$ and expansion against it costs $P_0\\Delta V$; availability $\\mathcal{A} = U + P_0V - T_0S$ measures work potential over the dead state. Lost work: $W_{\\text{lost}} = T_0S_{\\text{gen}}$ — the Gouy-Stodola invoice for irreversibility.",
      "vfy": "Friction audit: a process generating $S_{\\text{gen}}$ throws away exactly $T_0S_{\\text{gen}}$ of work capacity — matching the exergy balance, with $T_0$ the dead-state tax collector."
     },
     {
      "id": "TF-TH-05-Q20",
      "sub": "laws-maxwell",
      "concept": "curzon-ahlborn",
      "diff": "apex",
      "q": "The Curzon-Ahlborn (endoreversible) efficiency at MAXIMUM POWER output — internal reversibility, finite-rate heat leaks to the baths — is",
      "o": [
       "$\\eta_{CA} = 1 - \\dfrac{T_c}{T_h}$",
       "$\\eta_{CA} = \\dfrac{T_h}{T_c}$",
       "$1 - T_c^{2}/T_h^{2}$",
       "$\\eta_{CA} = 1 - \\sqrt{\\dfrac{T_c}{T_h}}$ — BELOW Carnot: power costs efficiency"
      ],
      "a": 3,
      "sol": "Optimize power $W = $ heat-engine throughput under Newton-law heat exchange: the working fluid equilibrates to intermediate temperatures and maximum power lands at $\\eta = 1 - \\sqrt{T_c/T_h}$. Real plants cluster nearer this than Carnot: observed coal-plant numbers bow to $1 - \\sqrt{T_c/T_h}$ surprisingly well.",
      "vfy": "Limit audit: $T_c \\to T_h$ sends Carnot to zero as $\\Delta T/T$ and CA to zero as $\\Delta T/(2T)$ — CA is exactly half of Carnot near equilibrium, from expanding the square root."
     },
     {
      "id": "TF-TH-05-Q21",
      "sub": "engines-cycles",
      "concept": "ts-diagram-rectangle",
      "diff": "apex",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"20\" y1=\"86\" x2=\"146\" y2=\"86\" stroke=\"#405060\"/><line x1=\"20\" y1=\"86\" x2=\"20\" y2=\"12\" stroke=\"#405060\"/><rect x=\"48\" y=\"30\" width=\"64\" height=\"40\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"2\"/><path d=\"M108 30 l6 0\" stroke=\"#e5534b\" stroke-width=\"2\"/><path d=\"M114 30 l-6 -3.5 v 7 z\" fill=\"#e5534b\"/><path d=\"M52 70 l-6 0\" stroke=\"#d9a441\" stroke-width=\"2\"/><path d=\"M46 70 l6 3.5 v -7 z\" fill=\"#d9a441\"/><text x=\"16\" y=\"20\" fill=\"#9db2c8\" font-size=\"8\">T</text><text x=\"138\" y=\"94\" fill=\"#9db2c8\" font-size=\"8\">S</text><text x=\"60\" y=\"24\" fill=\"#e5534b\" font-size=\"8\">Qh = Th DS</text><text x=\"60\" y=\"80\" fill=\"#d9a441\" font-size=\"8\">Qc = Tc DS</text><text x=\"68\" y=\"52\" fill=\"#9db2c8\" font-size=\"8\">W</text></svg>",
      "q": "On a temperature-entropy diagram, the Carnot cycle appears as",
      "o": [
       "a rectangle: work $= (T_h - T_c)\\Delta S$ is read as its AREA directly",
       "a circle",
       "a triangle",
       "two crossing hyperbolas"
      ],
      "a": 0,
      "sol": "Isotherms are horizontal legs ($T$ fixed), reversible adiabats are vertical ($S$ fixed): a clean rectangle of height $T_h - T_c$ and width $\\Delta S$, area $W = (T_h-T_c)\\Delta S$. Any other reversible cycle is a blob on this canvas with area $= W$ and efficiency below the bounding rectangle's ratio.",
      "vfy": "Comparison audit: Otto on $T$-$S$ is two vertical legs pinched by exponentials — a lopsided blob entirely INSIDE its bounding Carnot rectangle, visualizing its lower $\\eta$ instantly."
     },
     {
      "id": "TF-TH-05-Q22",
      "sub": "laws-maxwell",
      "concept": "gibbs-shannon-entropy",
      "diff": "apex",
      "q": "The Gibbs (Shannon) fine-grained entropy $S = -k_B\\sum_i p_i\\ln p_i$",
      "o": [
       "applies only to coins",
       "requires all $p_i$ equal",
       "generalizes both Boltzmann (equal $p_i$: $k_B\\ln\\Omega$) and canonical ($p_i = e^{-\\beta E_i}/Z$: $k_B(\\ln Z + \\beta U)$) — and equals Shannon information up to $k_B$",
       "contradicts Clausius"
      ],
      "a": 2,
      "sol": "$-k_B\\sum p_i\\ln p_i$ needs only the probability distribution. Equal weights: $k_B\\ln\\Omega$ (Boltzmann). Canonical weights: $k_B(\\ln Z + \\beta U)$ (TF-TH-02-Q12). It is concave, additive for independent systems, maximal at uniform — the unique measure sharing those axioms, which is why information theory adopted it unchanged.",
      "vfy": "Mixing audit: two equal microstates merged into one DROP $S$ by $k_B\\ln 2$ per bit lost — the very unit Landauer's principle (Q24) prices."
     },
     {
      "id": "TF-TH-05-Q23",
      "sub": "ising-critical",
      "concept": "mermin-wagner",
      "diff": "apex",
      "q": "The Mermin-Wagner theorem says that in $D \\leq 2$, models with a CONTINUOUS spin symmetry (Heisenberg, XY)",
      "o": [
       "order more strongly",
       "still order at finite $T$",
       "have infinite $T_c$",
       "cannot sustain long-range order at ANY $T \\gt 0$ — gapless spin waves destroy it (only discrete symmetries like Ising survive in 2D)"
      ],
      "a": 3,
      "sol": "Continuous symmetry supports arbitrarily soft long-wavelength spin waves whose fluctuation integral $\\int d^{D}k/k^{2}$ diverges in $D \\leq 2$: thermally excited waves smear any would-be magnetization to zero. Discrete $Z_2$ Ising dodges it (walls cost finite energy density) — hence 2D Ising orders while 2D Heisenberg cannot.",
      "vfy": "Log audit: in $D = 2$ the integral $\\int dk/k \\sim \\ln L$ diverges only logarithmically — the BORDERLINE case predicting the exotic Kosterlitz-Thouless transition instead of true order."
     },
     {
      "id": "TF-TH-05-Q24",
      "sub": "laws-maxwell",
      "concept": "landauer-principle",
      "diff": "apex",
      "q": "Landauer's principle prices the erasure of one bit of information at minimum heat",
      "o": [
       "$k_BT\\ln 2$ dumped to the environment — erasure is thermodynamically irreversible",
       "zero — information is free",
       "$h\\nu$",
       "$e^{2}/4\\pi\\varepsilon_0$"
      ],
      "a": 0,
      "sol": "Erasing squeezes two logical states into one, shrinking the system's phase volume by 2: $\\Delta S_{\\text{sys}} = -k_B\\ln 2$, so the environment must absorb $Q \\geq k_BT\\ln 2$ to keep total entropy non-decreasing. Measurement itself is (controversially) free; RESET is not — Maxwell's demon pays at memory cleanup.",
      "vfy": "Demon audit: Szilard's engine gains $kT\\ln 2$ per cycle then owes exactly $kT\\ln 2$ to erase the record — the books balance and the second law survives the demon."
     },
     {
      "id": "TF-TH-05-Q25",
      "sub": "engines-cycles",
      "concept": "gouy-stodola",
      "diff": "apex",
      "q": "The Gouy-Stodola theorem pegs lost work capacity in an irreversible process to",
      "o": [
       "$W_{\\text{lost}} = T_0\\,S_{\\text{gen}}$ — dead-state temperature times entropy GENERATED",
       "generated power only",
       "$W_{\\text{lost}} = Q/T_0$",
       "$W_{\\text{lost}} = 0$ for slow processes only"
      ],
      "a": 0,
      "sol": "Actual work $= W_{\\text{rev}} - T_0S_{\\text{gen}}$: every irreversible step (friction, free expansion, finite-$\\Delta T$ heat transfer, mixing) burns work capacity at the universal rate $T_0$ per entropy unit minted. Second-law analysis of plants is literally a hunt for the biggest $S_{\\text{gen}}$ sources.",
      "vfy": "Consistency audit: for TF-TH-05-Q14's direct conduction, $S_{\\text{gen}} = Q(1/T_c - 1/T_h)$, and $T_0S_{\\text{gen}}$ with $T_0 = T_c$ is precisely the work a Carnot engine BETWEEN those baths would have harvested — closure."
     }
    ]
   },
   {
    "id": "TF-TH-A1",
    "lane": "thermo",
    "title": "APEX FORGE I - Fluctuations, Condensates, Inversion & Critical Exponents",
    "focus": [
     "bec",
     "blackbody",
     "engines-cycles",
     "fluctuations",
     "ising-critical",
     "kinetic-theory",
     "laws-maxwell",
     "phase-transitions",
     "quantum-stats"
    ],
    "minutes": 40,
    "maxScore": 60,
    "tier": "forge",
    "problems": [
     {
      "id": "TF-TH-A1-Q01",
      "sub": "fluctuations",
      "concept": "energy-fluctuation-heat-capacity",
      "diff": "forge",
      "q": "For a monatomic ideal gas of $N$ particles in the canonical ensemble, the relative root-mean-square fluctuation of the total energy, $\\dfrac{\\sqrt{\\langle\\Delta E^{2}\\rangle}}{\\langle E\\rangle}$, is",
      "o": [
       "$\\sqrt{\\dfrac{3}{2N}}$",
       "$\\dfrac{1}{N}$",
       "$\\sqrt{\\dfrac{2}{3N}}$",
       "$\\dfrac{1}{\\sqrt{N}}$"
      ],
      "a": 2,
      "sol": "The canonical ensemble gives $\\langle\\Delta E^{2}\\rangle=k_BT^{2}C_V$, an exact and very general fluctuation-response relation. For a monatomic ideal gas $\\langle E\\rangle=\\tfrac32Nk_BT$ and $C_V=\\tfrac32Nk_B$, so $\\langle\\Delta E^{2}\\rangle=\\tfrac32N\\left(k_BT\\right)^{2}$ and the ratio is $\\dfrac{\\sqrt{\\tfrac32N}\\,k_BT}{\\tfrac32Nk_BT}=\\sqrt{\\dfrac{2}{3N}}$. Option A inverts the fraction inside the root, which is the single most common slip here and is worth guarding against by checking the $N$ dependence rather than the prefactor. The physical content matters more than the number: the fluctuation falls as $N^{-1/2}$, so for a mole the relative spread is around $10^{-12}$, utterly unmeasurable. That is precisely why the canonical and microcanonical ensembles give identical predictions in the thermodynamic limit - the canonical energy is not fixed, but it is so sharply peaked that fixing it changes nothing. Option D is the correct scaling with the wrong coefficient, and it is the answer of someone who remembers the $N^{-1/2}$ law but not its origin. Ensemble equivalence fails only where $C_V$ diverges, which is exactly what happens at a critical point.",
      "vfy": "<dE^2> = kT^2 Cv; Cv=1.5Nk; <E>=1.5NkT -> ratio = sqrt(2/(3N)). Verified symbolically in sympy."
     },
     {
      "id": "TF-TH-A1-Q02",
      "sub": "quantum-stats",
      "concept": "fermi-energy-dimensionality",
      "diff": "forge",
      "q": "A degenerate ideal Fermi gas is confined to TWO dimensions. At $T=0$ the average energy per particle in terms of the Fermi energy is",
      "o": [
       "$\\dfrac{1}{3}E_F$",
       "$\\dfrac{3}{5}E_F$",
       "$\\dfrac{2}{3}E_F$",
       "$\\dfrac{1}{2}E_F$"
      ],
      "a": 3,
      "sol": "The density of states in $d$ dimensions for a non-relativistic dispersion goes as $g(E)\\propto E^{d/2-1}$. In two dimensions this is a CONSTANT, independent of energy, which is the defining peculiarity of the 2D electron gas. The average energy is then $\\langle E\\rangle=\\dfrac{\\int_0^{E_F}E\\,g\\,dE}{\\int_0^{E_F}g\\,dE}=\\dfrac{E_F}{2}$, the plain arithmetic midpoint, because every energy interval is equally weighted. Option B is the famous THREE-dimensional result $\\tfrac35E_F$, and it is the trap: it is quoted so often that candidates reproduce it reflexively without noticing the dimensionality stated in the stem. Working the general case once is the cure, since $\\langle E\\rangle/E_F=\\dfrac{d/2}{d/2+1}$ gives $\\tfrac13$ in 1D, $\\tfrac12$ in 2D and $\\tfrac35$ in 3D. The constant 2D density of states is not a curiosity: it is why the chemical potential of a 2D gas has a simple closed form at all temperatures, and it underlies the physics of inversion layers, quantum wells and the integer quantum Hall effect.",
      "vfy": "g(E) ~ E^(d/2-1); <E>/E_F = (d/2)/(d/2+1). d=1 -> 1/3, d=2 -> 1/2, d=3 -> 3/5. sympy integrated."
     },
     {
      "id": "TF-TH-A1-Q03",
      "sub": "laws-maxwell",
      "concept": "schottky-anomaly-peak",
      "diff": "forge",
      "q": "A system of $N$ non-interacting two-level units with splitting $\\epsilon$ shows a Schottky peak in its heat capacity. The temperature at which $C$ is maximum satisfies $k_BT_{\\max}\\approx$",
      "o": [
       "$\\epsilon$",
       "$2.40\\,\\epsilon$",
       "$0.417\\,\\epsilon$",
       "$0.5\\,\\epsilon$"
      ],
      "a": 2,
      "sol": "For a two-level system $C=Nk_B x^{2}\\dfrac{e^{x}}{\\left(1+e^{x}\\right)^{2}}$ with $x=\\epsilon/k_BT$. Maximising numerically gives $x_{\\max}=2.3994$, hence $k_BT_{\\max}=\\epsilon/2.3994=0.4168\\,\\epsilon$, and the peak height is $C_{\\max}=0.4393\\,Nk_B$. Option B is the trap and a well-designed one: $2.40$ is the root $x_{\\max}$ itself, so anyone who solves the maximisation correctly but forgets that $x$ is the INVERSE reduced temperature will select it. Reading off which variable was extremised is as much a part of the answer as the extremisation. The Schottky anomaly is the standard signature of a discrete level structure: the heat capacity vanishes exponentially as $e^{-\\epsilon/k_BT}$ at low temperature because the gap cannot be bridged, and falls off as $1/T^{2}$ at high temperature because both levels are equally populated and no further energy can be absorbed. A bounded spectrum can only store a bounded energy, which is also the origin of negative temperatures in nuclear spin systems.",
      "vfy": "C/Nk = x^2 e^x/(1+e^x)^2, x=eps/kT. Numerical max at x=2.39936 -> kT_max=0.41678 eps, C_max=0.43929 Nk."
     },
     {
      "id": "TF-TH-A1-Q04",
      "sub": "bec",
      "concept": "bec-condensate-fraction",
      "diff": "forge",
      "q": "An ideal Bose gas in three dimensions is cooled to $T=T_c/2$, where $T_c$ is the condensation temperature. The fraction of particles in the condensate is closest to",
      "o": [
       "$0.354$",
       "$0.875$",
       "$0.500$",
       "$0.646$"
      ],
      "a": 3,
      "sol": "Below $T_c$ the excited-state population follows $N_{\\mathrm{exc}}/N=\\left(T/T_c\\right)^{3/2}$, so the condensate fraction is $N_0/N=1-\\left(T/T_c\\right)^{3/2}$. At $T=T_c/2$ this gives $1-2^{-3/2}=1-0.3536=0.6464$. The exponent $3/2$ comes from counting excited states with the free particle density of states in 3D, and it is the whole content of the question. Option B uses an exponent of $3$ instead of $3/2$, which is the law for the ENERGY-like moments and for a harmonically trapped gas, not for the uniform-gas population; the distinction between a box and a trap changes the exponent and is a favourite examiner's hinge. Option A is $2^{-3/2}$ itself, the EXCITED fraction, and is the answer of someone who computes correctly but reports the complement. Reading which fraction is asked for is the last step of the calculation, not a formality. The abrupt macroscopic occupation of a single quantum state below $T_c$ is a purely statistical effect requiring no interaction whatsoever, which is what made Einstein's 1925 prediction so startling.",
      "vfy": "N0/N = 1-(T/Tc)^1.5 = 1-2^-1.5 = 0.646447 at T=Tc/2. Excited fraction 0.353553; exponent-3 trap 0.875."
     },
     {
      "id": "TF-TH-A1-Q05",
      "sub": "blackbody",
      "concept": "photon-gas-adiabat",
      "diff": "forge",
      "q": "A photon gas expands reversibly and adiabatically. The relation between pressure and volume along this process is",
      "o": [
       "$PV^{5/3}=\\mathrm{const}$",
       "$PV^{4/3}=\\mathrm{const}$",
       "$PV=\\mathrm{const}$",
       "$PV^{7/5}=\\mathrm{const}$"
      ],
      "a": 1,
      "sol": "For blackbody radiation $u=aT^{4}$, $P=u/3$ and $S=\\tfrac43aT^{3}V$. A reversible adiabat holds $S$ fixed, so $T^{3}V=\\mathrm{const}$, giving $T\\propto V^{-1/3}$. Substituting into $P=\\tfrac13aT^{4}$ yields $P\\propto V^{-4/3}$, that is $PV^{4/3}=\\mathrm{const}$. Sympy confirms the logarithmic derivative $d\\ln P/d\\ln V=-4/3$ exactly. Option A is the trap: $5/3$ is the adiabatic index of a monatomic IDEAL GAS, and the two systems are easy to conflate because both are 'simple' gases. They are not the same - a photon gas has $P=u/3$ rather than $P=2u/3$, because photons are ultrarelativistic, and that single factor is what changes the exponent. Option D is the diatomic value $7/5$, included for the same reason. Note that although the exponent coincides numerically with the $\\gamma$ of an ultrarelativistic ideal gas, a photon gas has no fixed particle number, so the agreement is a consequence of the equation of state rather than of any counting of degrees of freedom.",
      "vfy": "S ~ V T^3 const -> T ~ V^(-1/3); P = aT^4/3 -> P ~ V^(-4/3). sympy dlnP/dlnV = -4/3 exactly."
     },
     {
      "id": "TF-TH-A1-Q06",
      "sub": "laws-maxwell",
      "concept": "vdw-internal-pressure",
      "diff": "forge",
      "q": "For a van der Waals gas obeying $\\left(P+\\dfrac{a}{V^{2}}\\right)\\left(V-b\\right)=RT$ per mole, the internal pressure $\\left(\\partial U/\\partial V\\right)_T$ equals",
      "o": [
       "$\\dfrac{a}{V^{2}}$",
       "$-\\dfrac{a}{V^{2}}$",
       "$\\dfrac{RT}{V-b}$",
       "$0$"
      ],
      "a": 0,
      "sol": "The thermodynamic equation of state, obtained from a Maxwell relation, is $\\left(\\dfrac{\\partial U}{\\partial V}\\right)_T=T\\left(\\dfrac{\\partial P}{\\partial T}\\right)_V-P$. For the van der Waals gas $P=\\dfrac{RT}{V-b}-\\dfrac{a}{V^{2}}$, so $\\left(\\partial P/\\partial T\\right)_V=\\dfrac{R}{V-b}$ and the expression collapses to $\\dfrac{RT}{V-b}-\\dfrac{RT}{V-b}+\\dfrac{a}{V^{2}}=\\dfrac{a}{V^{2}}$, which sympy confirms. Note that the $b$ term cancels entirely: excluded volume does not contribute to the internal pressure, only the attractive $a$ term does. Option B has the right magnitude with the wrong sign, and the sign is the physics: $\\left(\\partial U/\\partial V\\right)_T>0$ means the internal energy RISES on isothermal expansion, because work must be done against the mutual attraction of the molecules. That is exactly why a real gas cools on free expansion while an ideal gas, option D, does not. This same $a/V^{2}$ is what makes the Joule coefficient non-zero and is the origin of the Joule-Thomson effect used in gas liquefaction.",
      "vfy": "(dU/dV)_T = T(dP/dT)_V - P = a/V^2 for vdW; sympy simplify gives a/V**2. b cancels; ideal gas gives 0."
     },
     {
      "id": "TF-TH-A1-Q07",
      "sub": "phase-transitions",
      "concept": "joule-thomson-inversion-vdw",
      "diff": "forge",
      "q": "Within the low-density van der Waals model, the Joule-Thomson inversion temperature is $T_{\\mathrm{inv}}=2a/Rb$. For nitrogen ($a=0.1408\\,\\mathrm{Pa\\,m^{6}mol^{-2}}$, $b=3.913\\times10^{-5}\\,\\mathrm{m^{3}mol^{-1}}$) this model predicts $T_{\\mathrm{inv}}$ closest to",
      "o": [
       "$621\\,\\mathrm{K}$",
       "$866\\,\\mathrm{K}$",
       "$433\\,\\mathrm{K}$",
       "$126\\,\\mathrm{K}$"
      ],
      "a": 1,
      "sol": "Substituting directly, $T_{\\mathrm{inv}}=\\dfrac{2\\times0.1408}{8.314\\times3.913\\times10^{-5}}=866\\,\\mathrm{K}$. Above this temperature throttling WARMS the gas and below it the gas cools, which is why nitrogen can be liquefied by simple Joule-Thomson expansion at room temperature while hydrogen and helium, whose inversion temperatures are $205\\,\\mathrm{K}$ and $45\\,\\mathrm{K}$, must be pre-cooled first. Two honest caveats belong with this number. First, the measured inversion temperature of nitrogen is about $621\\,\\mathrm{K}$, option A, so the simple van der Waals estimate overshoots by roughly forty percent - the model captures the mechanism but not the magnitude, and the stem therefore asks what THIS MODEL predicts. Second, $T_{\\mathrm{inv}}=2a/Rb$ is the low-density limit of a full inversion CURVE; the maximum inversion temperature is exactly twice the Boyle temperature $a/Rb$, a relation worth carrying. Option D is the critical temperature of nitrogen, a different quantity entirely.",
      "vfy": "2a/(Rb) = 2*0.1408/(8.3145*3.913e-5) = 865.5 K. Experimental N2 inversion ~621 K (model overestimates ~39%). Boyle T = a/Rb = 433 K; N2 critical T = 126 K."
     },
     {
      "id": "TF-TH-A1-Q08",
      "sub": "kinetic-theory",
      "concept": "mean-free-path-stp",
      "diff": "forge",
      "q": "Air at $0\\,{}^\\circ\\mathrm{C}$ and $1\\,\\mathrm{atm}$ has an effective molecular diameter $d=3.5\\times10^{-10}\\,\\mathrm{m}$. Its mean free path is closest to",
      "o": [
       "$0.68\\,\\mathrm{nm}$",
       "$97\\,\\mathrm{nm}$",
       "$6.8\\,\\mu\\mathrm{m}$",
       "$68\\,\\mathrm{nm}$"
      ],
      "a": 3,
      "sol": "The number density is $n=P/k_BT=\\dfrac{101325}{1.381\\times10^{-23}\\times273.15}=2.69\\times10^{25}\\,\\mathrm{m^{-3}}$, the Loschmidt number. The mean free path including the relative-velocity correction is $\\lambda=\\dfrac{1}{\\sqrt2\\pi d^{2}n}$, which evaluates to $68.4\\,\\mathrm{nm}$. Option B, $97\\,\\mathrm{nm}$, is the trap: it is exactly what one obtains by omitting the $\\sqrt2$, that is, by treating the target molecules as stationary rather than moving with the same Maxwell distribution as the projectile. The factor arises because the mean RELATIVE speed is $\\sqrt2$ times the mean speed, and forgetting it is the classic kinetic-theory error. The result is worth memorising as a benchmark: the mean free path in air at room conditions is a few tens of nanometres, roughly two hundred molecular diameters, which is why air behaves as a continuum in everyday flows. It also sets the Knudsen number, and it explains why a rough vacuum of $10^{-3}\\,\\mathrm{mbar}$ already pushes $\\lambda$ to centimetres, making molecular-flow pumping a different engineering problem.",
      "vfy": "n = P/kT = 2.6868e25 /m^3; lambda = 1/(sqrt(2) pi d^2 n) = 68.4 nm. Without sqrt(2): 96.7 nm."
     },
     {
      "id": "TF-TH-A1-Q09",
      "sub": "ising-critical",
      "concept": "ising-2d-exact-tc",
      "diff": "forge",
      "q": "For the two-dimensional Ising model on a square lattice with nearest-neighbour coupling $J$, Onsager's exact solution gives the critical temperature $k_BT_c/J$ equal to",
      "o": [
       "$2.269$",
       "$4$",
       "$1$",
       "$2.885$"
      ],
      "a": 0,
      "sol": "Onsager's 1944 solution gives $\\sinh\\left(2J/k_BT_c\\right)=1$, hence $k_BT_c/J=\\dfrac{2}{\\ln\\left(1+\\sqrt2\\right)}=2.269185$. Option B is the trap and it is the MEAN-FIELD prediction $k_BT_c=zJ$ with coordination number $z=4$. The comparison is the whole point of the question: mean-field theory overestimates $T_c$ by about seventy-six percent in two dimensions because it ignores the fluctuations that fight ordering, and the lower the dimensionality the worse it does. In one dimension it is catastrophically wrong, predicting $T_c=2J/k_B$ when the exact answer is that no finite-temperature transition exists at all; in three dimensions it is off by only about twenty percent; above four dimensions, the upper critical dimension, it becomes exact. Option D is the Bethe-Peierls estimate $2/\\ln2=2.885$, which corrects mean-field theory by treating one shell of neighbours exactly and lands much closer, though still high. Alongside $T_c$, the exact 2D solution delivers critical exponents $\\beta=1/8$, $\\gamma=7/4$ and a logarithmically divergent specific heat $\\alpha=0$, all of which differ sharply from the mean-field values $1/2$, $1$ and $0$ with a jump discontinuity.",
      "vfy": "sinh(2J/kTc)=1 -> kTc/J = 2/ln(1+sqrt2) = 2.269185. Mean-field zJ with z=4 gives 4. 2D exponents beta=1/8, gamma=7/4."
     },
     {
      "id": "TF-TH-A1-Q10",
      "sub": "engines-cycles",
      "concept": "otto-cycle-efficiency",
      "diff": "forge",
      "q": "An ideal Otto cycle operates with a compression ratio of $8$ using a diatomic working substance ($\\gamma=1.4$). Its thermal efficiency is closest to",
      "o": [
       "$75.0\\%$",
       "$56.5\\%$",
       "$87.5\\%$",
       "$43.5\\%$"
      ],
      "a": 1,
      "sol": "The Otto efficiency depends only on the compression ratio and the adiabatic index, $\\eta=1-r^{1-\\gamma}=1-8^{-0.4}=1-0.4353=0.5647$, so about $56.5\\%$. Option C, $87.5\\%$, is the trap: it is $1-1/r$, which is what a candidate writes who remembers that efficiency rises with compression ratio but drops the exponent $\\gamma-1$ entirely. Option A is the same formula evaluated with the MONATOMIC index $\\gamma=5/3$, and it is a reasonable-looking answer that fails only because the stem specifies a diatomic gas - a reminder that $\\gamma$ must be read from the problem rather than assumed. The physical lesson behind the algebra is that the Otto efficiency is independent of the heat added and of the load, depending only on geometry and on the gas, which is why engine designers chase compression ratio. Option D is the complement $r^{1-\\gamma}=0.435$, the fraction of the heat REJECTED rather than converted. The limit is set by pre-ignition of the fuel-air mixture, which is exactly what octane rating measures, and it is why Diesel engines, compressing air alone, can run at ratios above $20$.",
      "vfy": "eta = 1 - r^(1-gamma) = 1 - 8^-0.4 = 0.564724. Traps: 1-1/r = 0.875; gamma=5/3 gives 0.750."
     },
     {
      "id": "TF-TH-A1-Q11",
      "sub": "blackbody",
      "concept": "wien-displacement-frequency-trap",
      "diff": "forge",
      "q": "The Sun's photosphere radiates approximately as a blackbody at $5800\\,\\mathrm{K}$. Using Wien's displacement law in the WAVELENGTH form, the spectral peak lies closest to",
      "o": [
       "$500\\,\\mathrm{nm}$",
       "$1000\\,\\mathrm{nm}$",
       "$880\\,\\mathrm{nm}$",
       "$5000\\,\\mathrm{nm}$"
      ],
      "a": 0,
      "sol": "Wien's displacement law in wavelength form is $\\lambda_{\\max}T=2.898\\times10^{-3}\\,\\mathrm{m\\,K}$, giving $\\lambda_{\\max}=2.898\\times10^{-3}/5800=5.00\\times10^{-7}\\,\\mathrm{m}=500\\,\\mathrm{nm}$, in the green, near the peak of human photopic sensitivity. Option C is the trap and it is a subtle, genuinely instructive one: the FREQUENCY form of the law peaks at a different place. The transcendental equation is $xe^{x}/\\left(e^{x}-1\\right)=5$ for the wavelength form, root $x=4.9651$, but $=3$ for the frequency form, root $x=2.8214$, and converting that frequency peak to a wavelength gives $880\\,\\mathrm{nm}$, well into the infrared. Both are correct answers to different questions. The discrepancy is not a paradox but a consequence of the Jacobian $d\\nu=-\\left(c/\\lambda^{2}\\right)d\\lambda$: a spectral DENSITY depends on the variable it is measured against, so 'where the spectrum peaks' is meaningless until one says peaks per unit what. Option D is a decade slip in the displacement constant, using $2.898\\times10^{-2}$ in place of $2.898\\times10^{-3}\\,\\mathrm{m\\,K}$.",
      "vfy": "lambda_max = 2.8978e-3/5800 = 499.6 nm. Wavelength-form root x=4.96511; frequency-form root x=2.82144 -> equivalent 879 nm. Jacobian dnu = -(c/lambda^2) dlambda explains the difference."
     },
     {
      "id": "TF-TH-A1-Q12",
      "sub": "quantum-stats",
      "concept": "diatomic-heat-capacity-freezeout",
      "diff": "forge",
      "q": "For gaseous hydrogen with rotational temperature $\\Theta_r\\approx85\\,\\mathrm{K}$ and vibrational temperature $\\Theta_v\\approx6300\\,\\mathrm{K}$, the molar heat capacity $C_V/R$ at $300\\,\\mathrm{K}$ is closest to",
      "o": [
       "$3.5$",
       "$3.0$",
       "$2.5$",
       "$1.5$"
      ],
      "a": 2,
      "sol": "At $300\\,\\mathrm{K}$ the gas is well above $\\Theta_r=85\\,\\mathrm{K}$, so the two rotational degrees of freedom are fully excited, but far below $\\Theta_v=6300\\,\\mathrm{K}$, so the vibrational mode is frozen out and contributes essentially nothing. Counting three translational and two rotational quadratic degrees of freedom gives $C_V=\\tfrac52R$. Option A is the trap: it adds the vibrational contribution, which for a harmonic mode is a full $R$ rather than $\\tfrac12R$ because vibration carries BOTH kinetic and potential quadratic terms. That mode only switches on near and above $6300\\,\\mathrm{K}$, by which point hydrogen has largely dissociated. Option D is the monatomic value, appropriate only below about $85\\,\\mathrm{K}$ where rotation itself freezes out. The staircase in $C_V(T)$ for hydrogen was a genuine crisis for classical physics, since equipartition permits no temperature dependence at all; only quantised energy levels with spacings compared against $k_BT$ explain why degrees of freedom can switch off.",
      "vfy": "T=300K: 3 translational + 2 rotational active -> Cv = 2.5R. Vibration (worth 1R, not 0.5R) frozen since T << Theta_v=6300K. Below Theta_r=85K only 1.5R."
     }
    ]
   },
   {
    "id": "TF-TH-M1",
    "lane": "thermo",
    "title": "Thermo multi-select: one or more correct",
    "focus": [
     "laws",
     "cycles",
     "entropy",
     "phase-transitions"
    ],
    "minutes": 20,
    "maxScore": 40,
    "tier": "apex",
    "problems": [
     {
      "id": "TF-TH-M1-Q01",
      "sub": "cycles",
      "concept": "carnot-engine",
      "diff": "apex",
      "t": "MSQ",
      "q": "A Carnot engine operates between reservoirs at $T_h=600\\ \\mathrm{K}$ and $T_c=300\\ \\mathrm{K}$. Which statement(s) is/are CORRECT?",
      "o": [
       "Its thermal efficiency is $0.50$",
       "Run in reverse as a refrigerator between the same reservoirs, its coefficient of performance is $1.0$",
       "No engine operating between these reservoirs can exceed this efficiency",
       "Its efficiency could be raised above $0.50$ by using a working substance other than an ideal gas"
      ],
      "a": [
       0,
       1,
       2
      ],
      "sol": "$\\eta=1-T_c/T_h=1-300/600=0.500$, and the refrigerator COP is $T_c/(T_h-T_c)=300/300=1.00$. Carnot's theorem makes this the ceiling for ANY engine between the two reservoirs. The false option is exactly what Carnot's theorem forbids: the efficiency depends only on the two temperatures, never on the working substance, which is why the thermodynamic temperature scale can be defined from it at all.",
      "vfy": "$\\eta=1-300/600=0.5$; $\\mathrm{COP}_{\\text{ref}}=T_c/(T_h-T_c)=1$; note $\\mathrm{COP}_{\\text{hp}}=T_h/(T_h-T_c)=2$."
     },
     {
      "id": "TF-TH-M1-Q02",
      "sub": "entropy",
      "concept": "second-law",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning entropy, which statement(s) is/are CORRECT?",
      "o": [
       "The entropy of an isolated system never decreases",
       "Entropy is a state function, so $\\Delta S$ is path-independent",
       "The entropy of any system must increase in every physical process",
       "For a reversible process in a closed system, $dS=\\delta Q/T$"
      ],
      "a": [
       0,
       1,
       3
      ],
      "sol": "The Clausius definition, the second law for isolated systems, and state-function behaviour are all standard. The false option drops the word ISOLATED and is a very common error: a system's entropy can certainly decrease, as when water freezes, provided the surroundings gain at least as much. It is the entropy of the system PLUS surroundings that cannot decrease.",
      "vfy": "Freezing water at $273\\ \\mathrm{K}$: $\\Delta S_{\\text{water}}=-L_f/T<0$ while $\\Delta S_{\\text{surr}}=+L_f/T$, total $\\ge0$."
     },
     {
      "id": "TF-TH-M1-Q03",
      "sub": "kinetic-theory",
      "concept": "ideal-gas-properties",
      "diff": "apex",
      "t": "MSQ",
      "q": "For an ideal monatomic gas, which statement(s) is/are CORRECT?",
      "o": [
       "In a free (Joule) expansion into vacuum the temperature falls",
       "The internal energy depends only on temperature, not on volume",
       "$C_p-C_v=R$ per mole",
       "The rms molecular speed scales as $\\sqrt{T/m}$"
      ],
      "a": [
       1,
       2,
       3
      ],
      "sol": "$U=\\tfrac{3}{2}nRT$ for a monatomic ideal gas, independent of volume; Mayer's relation gives $C_p-C_v=R$; and $v_{\\mathrm{rms}}=\\sqrt{3k_BT/m}$. The false option is the classic Joule-expansion trap: for an IDEAL gas, free expansion does no work and transfers no heat, so $U$ and therefore $T$ are unchanged. Real gases cool (or warm) because of intermolecular forces, which the ideal model omits by construction.",
      "vfy": "$W=0$ (expansion into vacuum) and $Q=0$ (isolated), so $\\Delta U=0$, and since $U=U(T)$ only, $\\Delta T=0$."
     },
     {
      "id": "TF-TH-M1-Q04",
      "sub": "phase-transitions",
      "concept": "first-order-transitions",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning a first-order phase transition such as boiling, which statement(s) is/are CORRECT?",
      "o": [
       "The Clausius-Clapeyron equation gives $\\dfrac{dP}{dT}=\\dfrac{L}{T\\Delta V}$",
       "The heat capacity remains finite and continuous through the transition",
       "There is a latent heat and the entropy changes discontinuously",
       "The two phases coexist at the transition temperature"
      ],
      "a": [
       0,
       2,
       3
      ],
      "sol": "A first-order transition is defined by a discontinuity in the first derivatives of the Gibbs energy, giving a latent heat $L=T\\Delta S$ and a volume change; the phases coexist along the boundary; and Clausius-Clapeyron follows from equating the chemical potentials. The false option is the trap: absorbing latent heat at constant temperature makes the effective heat capacity DIVERGE at the transition, which is exactly the melting plateau seen on a heating curve.",
      "vfy": "$C=\\delta Q/dT\\to\\infty$ when $dT=0$ while $\\delta Q=L\\neq0$."
     },
     {
      "id": "TF-TH-M1-Q05",
      "sub": "potentials",
      "concept": "thermodynamic-potentials",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning the thermodynamic potentials, which statement(s) is/are CORRECT?",
      "o": [
       "The Helmholtz free energy $F=U-TS$ is minimised at equilibrium at fixed $T$ and $V$",
       "The Gibbs free energy $G=U-TS+PV$ is minimised at equilibrium at fixed $T$ and $P$",
       "$\\left(\\dfrac{\\partial S}{\\partial V}\\right)_T=\\left(\\dfrac{\\partial P}{\\partial T}\\right)_V$ is a Maxwell relation",
       "The enthalpy is the natural potential for processes at constant temperature and volume"
      ],
      "a": [
       0,
       1,
       2
      ],
      "sol": "Each potential is minimised under the conditions matching its natural variables: $F(T,V)$ and $G(T,P)$. The stated Maxwell relation follows from the equality of mixed second derivatives of $F$. The false option mismatches the variables: enthalpy $H(S,P)$ is natural for constant PRESSURE processes, and it is $F$, not $H$, that governs constant $T$ and $V$.",
      "vfy": "$dF=-S\\,dT-P\\,dV$, so $\\partial^{2}F/\\partial V\\partial T$ gives $(\\partial S/\\partial V)_T=(\\partial P/\\partial T)_V$."
     },
     {
      "id": "TF-TH-M1-Q06",
      "sub": "laws",
      "concept": "third-law",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning the third law of thermodynamics, which statement(s) is/are CORRECT?",
      "o": [
       "Heat capacities must vanish as $T\\to0$",
       "Absolute zero cannot be reached in a finite number of steps",
       "The Dulong-Petit value $3R$ per mole remains valid down to $T=0$",
       "The entropy of a perfect crystal approaches zero as $T\\to0$"
      ],
      "a": [
       0,
       1,
       3
      ],
      "sol": "The Nernst statement fixes $S\\to0$ for a perfect crystal, which forces $C\\to0$ (otherwise $S=\\int C\\,dT/T$ would diverge), and the unattainability of absolute zero follows. The false option is precisely what the third law rules out: Dulong-Petit is the high-temperature classical limit, and it fails badly at low $T$, where the Debye model gives $C\\propto T^{3}$ instead.",
      "vfy": "$S(T)=\\int_0^T \\dfrac{C}{T'}dT'$ converges only if $C\\to0$; Debye gives $C\\propto T^{3}$, consistent."
     },
     {
      "id": "TF-TH-M1-Q07",
      "sub": "processes",
      "concept": "reversible-processes",
      "diff": "apex",
      "t": "MSQ",
      "q": "One mole of an ideal gas expands ISOTHERMALLY and reversibly from $V_1$ to $V_2>V_1$ at temperature $T$. Which statement(s) is/are CORRECT?",
      "o": [
       "The entropy of the gas increases by $R\\ln(V_2/V_1)$",
       "The internal energy of the gas increases",
       "The work done by the gas is $RT\\ln(V_2/V_1)$",
       "The heat absorbed equals the work done"
      ],
      "a": [
       0,
       2,
       3
      ],
      "sol": "For an isothermal ideal-gas expansion $W=\\int P\\,dV=RT\\ln(V_2/V_1)$, and since $U$ depends only on $T$, $\\Delta U=0$ forces $Q=W$. The entropy change is $Q/T=R\\ln(V_2/V_1)>0$. The false option contradicts the isothermal condition itself: with $T$ fixed and $U=U(T)$, the internal energy cannot change.",
      "vfy": "$\\Delta U=\\tfrac{3}{2}R\\Delta T=0$; $\\Delta S=\\int\\delta Q_{\\text{rev}}/T=W/T=R\\ln(V_2/V_1)$."
     },
     {
      "id": "TF-TH-M1-Q08",
      "sub": "radiation",
      "concept": "blackbody-laws",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning blackbody radiation, which statement(s) is/are CORRECT?",
      "o": [
       "Doubling the absolute temperature doubles the total emitted power",
       "The total emitted power per unit area scales as $T^{4}$",
       "The wavelength of peak emission scales as $1/T$",
       "The Rayleigh-Jeans law fails at short wavelengths, the ultraviolet catastrophe"
      ],
      "a": [
       1,
       2,
       3
      ],
      "sol": "Stefan-Boltzmann gives $j=\\sigma T^{4}$, Wien's displacement law gives $\\lambda_{\\max}T=2.898\\times10^{-3}\\ \\mathrm{m\\,K}$, and the classical Rayleigh-Jeans form diverges as $\\lambda\\to0$. The false option gets the power wrong: doubling $T$ multiplies the emitted power by $2^{4}=16$, not by two.",
      "vfy": "$j(2T)/j(T)=2^{4}=16$."
     }
    ]
   },
   {
    "id": "TF-TH-N1",
    "lane": "thermo",
    "title": "Thermo numerical answer type",
    "focus": [
     "radiation",
     "kinetic-theory",
     "quantum-stats",
     "cycles"
    ],
    "minutes": 20,
    "maxScore": 40,
    "tier": "apex",
    "problems": [
     {
      "id": "TF-TH-N1-Q01",
      "sub": "blackbody",
      "concept": "wien-displacement",
      "diff": "apex",
      "t": "NAT",
      "q": "The effective surface temperature of the Sun is $5800\\ \\mathrm{K}$. Using Wien's displacement law, calculate the wavelength of peak spectral emission, in nanometres.",
      "o": [],
      "a": [
       494,
       505
      ],
      "sol": "Wien's displacement law gives $\\lambda_{\\max}=\\dfrac{b}{T}$ with $b=2.8978\\times10^{-3}\\ \\mathrm{m\\,K}$. Substituting $T=5800\\ \\mathrm{K}$ gives $\\lambda_{\\max}=4.996\\times10^{-7}\\ \\mathrm{m}=499.6\\ \\mathrm{nm}$, in the green, which is why the solar spectrum peaks in the middle of the visible band. The trap is to use the frequency form of the law: the peak of the spectral radiance per unit FREQUENCY corresponds to a different wavelength, about $880\\ \\mathrm{nm}$, because $\\lambda_{\\max}\\nu_{\\max}\\neq c$.",
      "vfy": "$\\lambda_{\\max}=2.897772\\times10^{-3}/5800=4.99616\\times10^{-7}\\ \\mathrm{m}=499.62\\ \\mathrm{nm}$.",
      "unit": "nm"
     },
     {
      "id": "TF-TH-N1-Q02",
      "sub": "blackbody",
      "concept": "stefan-boltzmann",
      "diff": "apex",
      "t": "NAT",
      "q": "Calculate the total power radiated per unit area by a black body at $1000\\ \\mathrm{K}$, in $\\mathrm{kW\\,m^{-2}}$.",
      "o": [],
      "a": [
       56.1,
       57.3
      ],
      "sol": "The Stefan-Boltzmann law gives $j=\\sigma T^{4}$ with $\\sigma=5.6704\\times10^{-8}\\ \\mathrm{W\\,m^{-2}K^{-4}}$. At $T=1000\\ \\mathrm{K}$, $T^{4}=10^{12}$ and $j=5.670\\times10^{4}\\ \\mathrm{W\\,m^{-2}}=56.70\\ \\mathrm{kW\\,m^{-2}}$. The trap is a factor-of-four error from confusing the emitted flux with the energy density $u=4\\sigma T^{4}/c$, or forgetting that the exponent applies to the ABSOLUTE temperature.",
      "vfy": "$j=5.670374\\times10^{-8}\\times(1000)^{4}=5.67037\\times10^{4}\\ \\mathrm{W\\,m^{-2}}=56.704\\ \\mathrm{kW\\,m^{-2}}$.",
      "unit": "kW/m$^2$"
     },
     {
      "id": "TF-TH-N1-Q03",
      "sub": "kinetic-theory",
      "concept": "molecular-speeds",
      "diff": "apex",
      "t": "NAT",
      "q": "Calculate the root-mean-square speed of nitrogen molecules ($M=28.0\\ \\mathrm{g\\,mol^{-1}}$) at $300\\ \\mathrm{K}$, in $\\mathrm{m\\,s^{-1}}$.",
      "o": [],
      "a": [
       511,
       523
      ],
      "sol": "From kinetic theory $v_{\\mathrm{rms}}=\\sqrt{\\dfrac{3RT}{M}}$ with $M$ in $\\mathrm{kg\\,mol^{-1}}$. Substituting gives $\\sqrt{3(8.314)(300)/0.0280}=516.8\\ \\mathrm{m\\,s^{-1}}$. Two traps: leaving $M$ in grams, which inflates the answer by $\\sqrt{1000}$, and confusing the three characteristic speeds — the most probable is $422\\ \\mathrm{m\\,s^{-1}}$ (factor $\\sqrt{2}$) and the mean is $476\\ \\mathrm{m\\,s^{-1}}$ (factor $\\sqrt{8/\\pi}$).",
      "vfy": "$v_{\\mathrm{rms}}=\\sqrt{3(8.314463)(300)/0.0280134}=516.84\\ \\mathrm{m\\,s^{-1}}$.",
      "unit": "m/s"
     },
     {
      "id": "TF-TH-N1-Q04",
      "sub": "laws-maxwell",
      "concept": "entropy-of-mixing",
      "diff": "apex",
      "t": "NAT",
      "q": "One mole of an ideal gas A and one mole of a different ideal gas B, initially separated at the same temperature and pressure, are allowed to mix freely at constant total volume and temperature. Calculate the total entropy change, in $\\mathrm{J\\,K^{-1}}$.",
      "o": [],
      "a": [
       11.3,
       11.75
      ],
      "sol": "Each gas expands irreversibly into twice its original volume, so each contributes $\\Delta S=nR\\ln2$. The total is $\\Delta S=2R\\ln2=2(8.3145)(0.6931)=11.53\\ \\mathrm{J\\,K^{-1}}$. The essential subtlety is the Gibbs paradox: if the two gases were IDENTICAL the entropy change would be exactly zero, because no macroscopically distinguishable change occurs. The trap is answering $R\\ln2=5.76$ by treating the mixture as a single mole.",
      "vfy": "$\\Delta S=2(8.314463)\\ln2=11.5263\\ \\mathrm{J\\,K^{-1}}$.",
      "unit": "J/K"
     },
     {
      "id": "TF-TH-N1-Q05",
      "sub": "quantum-stats",
      "concept": "fermi-energy",
      "diff": "apex",
      "t": "NAT",
      "q": "Copper has a free-electron number density $n=8.49\\times10^{28}\\ \\mathrm{m^{-3}}$. Calculate the Fermi energy, in $\\mathrm{eV}$.",
      "o": [],
      "a": [
       6.9,
       7.19
      ],
      "sol": "For a free-electron gas $E_F=\\dfrac{\\hbar^{2}}{2m_e}\\left(3\\pi^{2}n\\right)^{2/3}$. Evaluating $3\\pi^{2}n=2.514\\times10^{30}$ and raising to the two-thirds power gives $1.842\\times10^{20}$, so $E_F=1.128\\times10^{-18}\\ \\mathrm{J}=7.04\\ \\mathrm{eV}$. The corresponding Fermi temperature is about $81{,}700\\ \\mathrm{K}$, which is why room temperature counts as \"cold\" for the electron gas. A common trap is using $(3\\pi^{2}n)^{3/2}$ with the exponent inverted.",
      "vfy": "$E_F=\\dfrac{(1.054572\\times10^{-34})^{2}}{2(9.109384\\times10^{-31})}(3\\pi^{2}\\times8.49\\times10^{28})^{2/3}=1.1285\\times10^{-18}\\ \\mathrm{J}=7.0438\\ \\mathrm{eV}$.",
      "unit": "eV"
     },
     {
      "id": "TF-TH-N1-Q06",
      "sub": "ensembles-partition",
      "concept": "schottky-peak",
      "diff": "apex",
      "t": "NAT",
      "q": "For a two-level system with energy gap $\\varepsilon$, the heat capacity has a maximum at a particular temperature. Calculate the value of the dimensionless ratio $k_BT/\\varepsilon$ at that maximum.",
      "o": [],
      "a": [
       0.408,
       0.426
      ],
      "sol": "With $x=\\varepsilon/k_BT$ the heat capacity is $C=k_Bx^{2}\\dfrac{e^{x}}{(1+e^{x})^{2}}$. Setting $dC/dx=0$ gives the transcendental condition $x\\tanh(x/2)=2$, whose root is $x=2.3994$. The requested ratio is therefore $1/x=0.4168$. The physical content is that the Schottky peak occurs when the thermal energy is comparable to, but somewhat below, the level spacing. The trap is answering $1$, by assuming the peak sits exactly at $k_BT=\\varepsilon$.",
      "vfy": "Numerical root of $\\dfrac{d}{dx}\\left[x^{2}e^{x}/(1+e^{x})^{2}\\right]=0$ is $x=2.39936$, giving $1/x=0.416778$."
     },
     {
      "id": "TF-TH-N1-Q07",
      "sub": "engines-cycles",
      "concept": "carnot-work",
      "diff": "apex",
      "t": "NAT",
      "q": "A Carnot engine absorbs $1200\\ \\mathrm{J}$ of heat from a reservoir at $800\\ \\mathrm{K}$ and rejects heat to a reservoir at $320\\ \\mathrm{K}$. Calculate the work output per cycle, in joules.",
      "o": [],
      "a": [
       712,
       728
      ],
      "sol": "The Carnot efficiency is $\\eta=1-\\dfrac{T_c}{T_h}=1-\\dfrac{320}{800}=0.600$, so the work output is $W=\\eta Q_h=0.600(1200)=720\\ \\mathrm{J}$, with $480\\ \\mathrm{J}$ rejected. The temperatures must be ABSOLUTE; using Celsius values here would give a completely different and meaningless efficiency. A second trap is reporting $Q_c=480\\ \\mathrm{J}$, the rejected heat, in place of the work.",
      "vfy": "$\\eta=1-320/800=0.6$; $W=0.6\\times1200=720\\ \\mathrm{J}$; check $Q_c=Q_h-W=480\\ \\mathrm{J}$ and $Q_c/Q_h=0.4=T_c/T_h$.",
      "unit": "J"
     },
     {
      "id": "TF-TH-N1-Q08",
      "sub": "bec",
      "concept": "condensation-temperature",
      "diff": "apex",
      "t": "NAT",
      "q": "A gas of $^{87}\\mathrm{Rb}$ atoms has number density $1.00\\times10^{19}\\ \\mathrm{m^{-3}}$. Calculate the Bose-Einstein condensation temperature, in nanokelvin. Use $T_c=\\dfrac{2\\pi\\hbar^{2}}{mk_B}\\left(\\dfrac{n}{2.612}\\right)^{2/3}$.",
      "o": [],
      "a": [
       84,
       87.5
      ],
      "sol": "The atomic mass is $m=87\\times1.6605\\times10^{-27}=1.4445\\times10^{-25}\\ \\mathrm{kg}$. The prefactor $\\dfrac{2\\pi\\hbar^{2}}{mk_B}=3.503\\times10^{-17}$, and $\\left(n/2.612\\right)^{2/3}=(3.829\\times10^{18})^{2/3}=2.447\\times10^{12}$. Multiplying gives $T_c=8.574\\times10^{-8}\\ \\mathrm{K}=85.7\\ \\mathrm{nK}$. The trap is dropping the factor $2.612=\\zeta(3/2)$, which raises the answer by about $1.9$ times.",
      "vfy": "$T_c=\\dfrac{2\\pi(1.054572\\times10^{-34})^{2}}{(1.44465\\times10^{-25})(1.380649\\times10^{-23})}\\left(\\dfrac{10^{19}}{2.612}\\right)^{2/3}=8.5736\\times10^{-8}\\ \\mathrm{K}$.",
      "unit": "nK"
     }
    ]
   }
  ]
 }
});
