window.TOPICFORGE_BANKS = Object.assign(window.TOPICFORGE_BANKS || {}, {
 "atomic": {
  "meta": {
   "lane": "atomic",
   "laneLabel": "Atomic, Molecular & Optical Physics",
   "stage": "T4",
   "forged": "2026-08-14",
   "aiGenerated": true,
   "label": "AI-GENERATED PRACTICE CONTENT — original problems, exam-flavored; not official PYQs",
   "mined": {
    "hits": 32,
    "subtopics": 6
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
    "id": "TF-AM-01",
    "lane": "atomic",
    "stage": "T4",
    "title": "Hydrogenic Atoms, Fine & Hyperfine Structure, Selection Rules",
    "focus": [
     "fine-hyperfine",
     "selection-rules",
     "coupling-terms"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-AM-01-Q01",
      "sub": "fine-hyperfine",
      "concept": "rydberg-formula",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"84\" x2=\"138\" y2=\"84\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"10\" y=\"87\" fill=\"#9db2c8\" font-size=\"7\">n=1</text><line x1=\"30\" y1=\"60\" x2=\"138\" y2=\"60\" stroke=\"#405060\"/><text x=\"10\" y=\"63\" fill=\"#9db2c8\" font-size=\"7\">n=2</text><line x1=\"30\" y1=\"46\" x2=\"138\" y2=\"46\" stroke=\"#405060\"/><text x=\"10\" y=\"49\" fill=\"#9db2c8\" font-size=\"7\">n=3</text><line x1=\"30\" y1=\"38\" x2=\"138\" y2=\"38\" stroke=\"#405060\"/><text x=\"10\" y=\"41\" fill=\"#9db2c8\" font-size=\"7\">n=4</text><line x1=\"30\" y1=\"26\" x2=\"138\" y2=\"26\" stroke=\"#405060\" stroke-dasharray=\"3 3\"/><text x=\"4\" y=\"29\" fill=\"#9db2c8\" font-size=\"7\">inf</text><line x1=\"86\" y1=\"60\" x2=\"86\" y2=\"84\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><polygon points=\"83,80 89,80 86,86\" fill=\"#6ea8fe\"/><line x1=\"104\" y1=\"46\" x2=\"104\" y2=\"84\" stroke=\"#d9a441\" stroke-width=\"1.8\"/><polygon points=\"101,80 107,80 104,86\" fill=\"#d9a441\"/><line x1=\"122\" y1=\"38\" x2=\"122\" y2=\"84\" stroke=\"#e5534b\" stroke-width=\"1.8\"/><polygon points=\"119,80 125,80 122,86\" fill=\"#e5534b\"/><text x=\"60\" y=\"74\" fill=\"#6ea8fe\" font-size=\"6\">Ly-a 121.6</text><text x=\"90\" y=\"20\" fill=\"#9db2c8\" font-size=\"6\">Lyman to n=1</text></svg>",
      "q": "The energy levels of atomic hydrogen follow (up to the binding sign convention) $E_n = -13.6/n^2\\,\\text{eV}$. The ionization energy from the ground state is therefore",
      "o": [],
      "a": [
       12.92,
       14.28
      ],
      "sol": "Ionization means $n = 1 \\to \\infty$: $\\Delta E = 0 - (-13.6) = 13.6\\,\\text{eV}$ — the Rydberg in disguise. The figure crowds levels like $1/n^2$ toward zero, and every Lyman arrow lands on $n = 1$; the deepest arrow (from the continuum) prices exactly one Rydberg of ultraviolet photon energy.",
      "vfy": "Series audit: the Lyman-series limit sits at $hc/13.6\\,\\text{eV} = 91.2\\,\\text{nm}$ — the documented far-UV edge, recovered from the same 13.6.",
      "t": "NAT",
      "unit": "eV"
     },
     {
      "id": "TF-AM-01-Q02",
      "sub": "fine-hyperfine",
      "concept": "balmer-series",
      "diff": "seed",
      "q": "The Balmer series of hydrogen collects transitions ending on $n = 2$; its longest-wavelength member (H$\\alpha$, $3 \\to 2$) lies at about",
      "o": [],
      "a": [
       623.2,
       688.8
      ],
      "sol": "$\\Delta E = 13.6\\left(\\tfrac{1}{4} - \\tfrac{1}{9}\\right) = 1.89\\,\\text{eV}$ gives $\\lambda = hc/\\Delta E = 1240/1.89 \\approx 656\\,\\text{nm}$ — the deep-red H$\\alpha$ glowing from every emission nebula photograph. Balmer members pile up toward the $365\\,\\text{nm}$ limit, and the next two in line are H$\\beta$ $486$ and H$\\gamma$ $434\\,\\text{nm}$ — the visible ladder astronomers read redshifts from.",
      "vfy": "Arithmetic audit: $1/4 - 1/9 = 5/36$; $13.6 \\times 5/36 = 1.89\\,\\text{eV}$, and $1240/1.89 = 656\\,\\text{nm}$ — each link recomputed, none trusted.",
      "t": "NAT",
      "unit": "nm"
     },
     {
      "id": "TF-AM-01-Q03",
      "sub": "selection-rules",
      "concept": "dipole-selection-rule",
      "diff": "seed",
      "q": "For an ELECTRIC-DIPOLE (E1) atomic transition the orbital angular momentum must change as",
      "o": [
       "$\\Delta l = 0$",
       "$\\Delta l = \\pm 2$",
       "$\\Delta l = \\pm 1$",
       "no constraint on $l$"
      ],
      "a": 2,
      "sol": "The dipole operator $\\vec{r}$ is a rank-1 object: by the triangle rule it can only couple states whose $l$ differs by exactly one (parity flips too, since $\\vec{r}$ is odd). Hence $s \\leftrightarrow p$, $p \\leftrightarrow d$ are allowed while $s \\leftrightarrow s$ or $p \\leftrightarrow p$ are forbidden at E1 order — atoms may cheat via the far weaker magnetic-dipole or quadrupole channels.",
      "vfy": "Parity audit: the matrix element $\\langle f|\\vec{r}|i\\rangle$ between same-parity states integrates an odd function to zero — the $\\Delta l = \\pm 1$ rule from one symmetry line."
     },
     {
      "id": "TF-AM-01-Q04",
      "sub": "coupling-terms",
      "concept": "electron-spin",
      "diff": "seed",
      "q": "A single electron's spin quantum numbers are $s$ and the possible $m_s$ values",
      "o": [
       "$s = 1,\\; m_s = -1, 0, +1$",
       "$s = 1/2,\\; m_s = \\pm 1/2$ — two orientations",
       "$s = 0,\\; m_s = 0$",
       "$s = 3/2,\\; m_s = \\pm 3/2$"
      ],
      "a": 1,
      "sol": "The electron carries half a unit of spin: $s = 1/2$ fixed, with $m_s = \\pm 1/2$ the only two projections along any field. That two-ness is everything: the Pauli principle stacks two per orbital, fine structure exists because spin couples to orbit, and silver atoms split into exactly TWO beams in Stern–Gerlach — atomic physics' most famous fingerprint.",
      "vfy": "Counting audit: $2s + 1 = 2$ orientations for $s = 1/2$, matching the two Gerlach spots — multiplicity arithmetic confirmed by experiment."
     },
     {
      "id": "TF-AM-01-Q05",
      "sub": "fine-hyperfine",
      "concept": "hyperfine-21cm",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"40\" y1=\"30\" x2=\"130\" y2=\"30\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"132\" y=\"33\" fill=\"#6ea8fe\" font-size=\"7\">F=1</text><line x1=\"40\" y1=\"76\" x2=\"130\" y2=\"76\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"132\" y=\"79\" fill=\"#9db2c8\" font-size=\"7\">F=0</text><line x1=\"85\" y1=\"34\" x2=\"85\" y2=\"72\" stroke=\"#d9a441\" stroke-width=\"1.8\"/><polygon points=\"82,68 88,68 85,74\" fill=\"#d9a441\"/><text x=\"92\" y=\"56\" fill=\"#d9a441\" font-size=\"7\">21 cm, 1420 MHz</text><text x=\"16\" y=\"44\" fill=\"#9db2c8\" font-size=\"6\">ground state 1S of H</text></svg>",
      "q": "The 21-cm line of radio astronomy comes from the ground-state hydrogen splitting shown — the hyperfine transition between",
      "o": [
       "$F = 2 \\to F = 1$",
       "$n = 2 \\to n = 1$ levels",
       "$F = 1 \\to F = 0$ (triplet to singlet spin flip)",
       "$m_l = 1 \\to m_l = 0$ Zeeman levels"
      ],
      "a": 2,
      "sol": "Proton spin $I = 1/2$ meets electron spin $J = 1/2$: total $F = 1$ (triplet) sits a hair above $F = 0$ (singlet) via the magnetic contact interaction. The spin-flip photon exits at $1420\\,\\text{MHz}$ — $\\lambda \\approx 21\\,\\text{cm}$ — a forbidden magnetic-dipole whisper that became the standard candle of galactic hydrogen mapping.",
      "vfy": "Energy audit: $h\\nu = 4.14 \\times 10^{-15} \\times 1.42 \\times 10^{9} = 5.9\\,\\mu\\text{eV}$ versus the $10.2\\,\\text{eV}$ Lyman-α — nine orders of magnitude below, exactly \"hyper\" fine."
     },
     {
      "id": "TF-AM-01-Q06",
      "sub": "selection-rules",
      "concept": "metastable-2s",
      "diff": "seed",
      "q": "The $2s$ level of hydrogen is famously metastable because its decay to the $1s$ ground state is",
      "o": [
       "allowed and therefore instant",
       "forbidden at E1 order ($\\Delta l = 0$, no parity change), so it survives $\\sim 1/8\\,\\text{s}$ instead of nanoseconds",
       "blocked by angular momentum conservation of spin",
       "impossible under all circumstances"
      ],
      "a": 1,
      "sol": "E1 demands $\\Delta l = \\pm 1$ and a parity flip; $2s \\to 1s$ has $l = 0 \\to 0$ with even-to-even parity — the dipole matrix element vanishes identically. The level leaks only through the two-photon channel, living $\\sim 0.12\\,\\text{s}$ against typical allowed lifetimes of $10^{-9}\\,\\text{s}$ — a ten-crore-fold slower clock that made Lamb-shift spectroscopy possible.",
      "vfy": "Lifetime audit: measured decays per second $\\approx 8$ versus $\\sim 10^{9}$ for an allowed line — the metastability factor matches the E1-forbidden story."
     },
     {
      "id": "TF-AM-01-Q07",
      "sub": "fine-hyperfine",
      "concept": "fine-structure-scaling",
      "diff": "standard",
      "q": "The leading fine-structure splitting of hydrogen-like levels scales with nuclear charge $Z$ and principal quantum number $n$ as",
      "o": [
       "$Z^{2}/n^{2}$ precisely, like the gross energy",
       "$Z/n$",
       "independent of $Z$",
       "$Z^{4}/n^{3}$ in magnitude — fine effects explode for heavy hydrogenic ions"
      ],
      "a": 3,
      "sol": "The Dirac expansion serves $\\Delta E_{fs} \\sim E_n\\,(Z\\alpha)^{2}/n$: with $E_n \\propto Z^{2}/n^{2}$ the splitting tracks $Z^{4}/n^{3}$ (times level-dependent factors). Check the stakes: hydrogenic uranium's fine splitting is $(92)^{4} \\approx 7 \\times 10^{7}$ times hydrogen's — relativistic corrections turn from footnotes into headlines.",
      "vfy": "Ratio audit: singly stripped helium ($Z = 2$) shows fine splittings $2^{4} = 16$ times wider than hydrogen's at matched $n$ — the scaling, measured."
     },
     {
      "id": "TF-AM-01-Q08",
      "sub": "coupling-terms",
      "concept": "ls-coupling-addition",
      "diff": "standard",
      "q": "Two electrons with $l_1 = 1$ and $l_2 = 1$ couple through LS coupling to total orbital values",
      "o": [
       "$L = 1$ only",
       "$L = 0, 1, 2$ ($S$, $P$, $D$ terms)",
       "$L = 2$ only",
       "$L = 1/2, 3/2$"
      ],
      "a": 1,
      "sol": "Angular momenta add in integer steps between $|l_1 - l_2|$ and $l_1 + l_2$: $L = 0, 1, 2$ — $S$, $P$, $D$ terms. The same triangle rule governs the spin sum ($S = 0, 1$) and then $J = |L - S| \\ldots L + S$: every term symbol of every configuration is this one rule iterated three times with the Pauli filter applied.",
      "vfy": "Counting audit: $3 \\times 3 = 9$ microstates in $(m_{l1}, m_{l2})$ decompose as $5 + 3 + 1 = D + P + S$ — the ladder closes with no state left over."
     },
     {
      "id": "TF-AM-01-Q09",
      "sub": "coupling-terms",
      "concept": "multiplicity",
      "diff": "standard",
      "q": "The \"multiplicity\" written as the superscript $2S + 1$ in a term symbol counts",
      "o": [
       "the number of electrons",
       "the orbital degeneracy $2L + 1$",
       "how many spin projections the term supports: singlet for $S = 0$, triplet for $S = 1$",
       "the number of $J$ levels always"
      ],
      "a": 2,
      "sol": "$2S + 1$ is the spin manifold's dimension: two-electrons give $S = 0$ (singlet) or $S = 1$ (triplet). It occasionally exceeds the available $J$ count — for $L = 0$, $J$ runs only to one value regardless — but multiplicity still flags the spin: orthohelium's triplet versus parhelium's singlet is the canonical split personality.",
      "vfy": "Degeneracy audit: a triplet contributes $3(2L+1)$ microstates; e.g. $^{3}P$: $3 \\times 3 = 9$, matching the sum over $J = 0,1,2$ of $(2J+1) = 1 + 3 + 5$ — ledger balanced."
     },
     {
      "id": "TF-AM-01-Q10",
      "sub": "selection-rules",
      "concept": "allowed-transition",
      "diff": "standard",
      "q": "Which of these single-electron atomic transitions is E1-ALLOWED per $\\Delta l = \\pm 1$ with parity change?",
      "o": [
       "$3d \\to 1s$",
       "$3s \\to 2s$",
       "$3d \\to 2p$",
       "$4f \\to 3p$"
      ],
      "a": 2,
      "sol": "Check the rules: $3d \\to 2p$ flips $l$ by one ($2 \\to 1$) and changes parity — allowed. The rejects: $3d \\to 1s$ jumps $\\Delta l = 2$ (quadrupole country), $3s \\to 2s$ holds $\\Delta l = 0$ with no parity change, and $4f \\to 3p$ also demands $\\Delta l = 2$ ($3 \\to 1$). One pass of the two-question filter — $\\Delta l$? parity? — sorts the whole table.",
      "vfy": "Spectral audit: Balmer-α type lines are always $p \\to s$ or $d \\to p$ characters: the hydrogen $n = 3 \\to n = 2$ blend is exactly the allowed $3d \\to 2p$ family, observed bright."
     },
     {
      "id": "TF-AM-01-Q11",
      "sub": "selection-rules",
      "concept": "polarization-deltam",
      "diff": "standard",
      "q": "In a Zeeman-split E1 pattern, the $\\Delta m = 0$ components emit light polarized parallel to the field ($\\pi$) while $\\Delta m = \\pm 1$ components carry",
      "o": [
       "also parallel polarization",
       "random polarization always",
       "no polarization information",
       "$\\sigma$ polarization — perpendicular to the field, circular along it"
      ],
      "a": 3,
      "sol": "Photons carry one unit of angular momentum: $\\Delta m = 0$ leaves the atom's $z$-spin untouched, so the light vibrates along the field ($\\pi$); $\\Delta m = \\pm 1$ exchanges angular momentum and the field sees $\\sigma$ radiation — circular looking down the axis, linear (perpendicular) looking across it. Astronomers read solar and stellar magnetic fields off exactly this polarization anatomy.",
      "vfy": "Viewing audit: observed along $B$, the $\\pi$ component vanishes and the two $\\sigma$ lines show opposite circular handedness — the longitudinal Zeeman signature, as measured."
     },
     {
      "id": "TF-AM-01-Q12",
      "sub": "fine-hyperfine",
      "concept": "lamb-shift",
      "diff": "standard",
      "q": "The Lamb shift — the tiny splitting between hydrogen's $2S_{1/2}$ and $2P_{1/2}$ levels, degenerate in the Dirac theory — is about $1057\\,\\text{MHz}$ and originates in",
      "o": [
       "the finite size of the proton alone",
       "nuclear recoil",
       "quantum-electrodynamic vacuum fluctuations and self-energy of the electron",
       "thermal Doppler broadening"
      ],
      "a": 2,
      "sol": "Dirac's equation pins $2S_{1/2}$ onto $2P_{1/2}$ exactly; QED breaks the tie: the electron's interaction with its own radiated-and-reabsorbed photons plus vacuum polarization lifts the $S$ state by $1057\\,\\text{MHz}$ (about $4.4\\,\\mu\\text{eV}$). Lamb's 1947 measurement cracked open quantum field theory — the shift is the vacuum's receipt that real particles pay for virtual company.",
      "vfy": "Order audit: the shift is $\\sim \\alpha^{5}\\ln(1/\\alpha)$ in Rydbergs — compute $\\alpha^{5} \\times 13.6\\,\\text{eV} \\sim 10^{-6}\\,\\text{eV}$ — the micro-eV scale falls out naturally."
     },
     {
      "id": "TF-AM-01-Q13",
      "sub": "coupling-terms",
      "concept": "hunds-rules",
      "diff": "standard",
      "q": "Hund's rules rank the ground term of an $np^{2}$ configuration (two equivalent p electrons) as",
      "o": [
       "$^{1}S_0$",
       "$^{1}D_2$",
       "$^{3}D$",
       "$^{3}P$ — maximize $S$ first (triplet), then the largest surviving $L$ selects $L = 1$: the ground is $^{3}P$"
      ],
      "a": 3,
      "sol": "Rule one: maximize total spin — triplet beats singlet by exchange energy. Rule two: among Pauli-allowed partners of $S = 1$, maximize $L$: the anti-symmetric spatial options from $p^{2}$ top out at $L = 1$, so the ground term is $^{3}P$ (with $J = 0$ by the less-than-half-filled third rule). Pauli prunes $^{3}D$ and $^{3}S$ from the $p^{2}$ menu entirely.",
      "vfy": "Menu audit: the allowed terms of $p^{2}$ are exactly $^{1}S, ^{1}D, ^{3}P$ — the spacing of microstate ladders admits nothing else; $^{3}P$ wins by the rules."
     },
     {
      "id": "TF-AM-01-Q14",
      "sub": "fine-hyperfine",
      "concept": "structure-hierarchy",
      "diff": "standard",
      "q": "Ordering atomic energy corrections in hydrogen from largest to smallest gives",
      "o": [
       "hyperfine larger than fine larger than gross",
       "gross structure $\\gg$ fine ($\\sim \\alpha^{2}$ down) $\\gg$ hyperfine ($\\sim m_e/m_p$ further down)",
       "fine larger than gross structure",
       "all three are the same order"
      ],
      "a": 1,
      "sol": "Each refinement is suppressed by a small parameter: fine structure rides $(Z\\alpha)^{2} \\sim 10^{-4}$, hyperfine structure multiplies by $m_e/m_p \\sim 1/1836$. The spectrum confirms: Lyman-α gross at $10.2\\,\\text{eV}$, Balmer fine splitting $10^{-4}\\,\\text{eV}$ scale, the 21-cm hyperfine at $6 \\times 10^{-6}\\,\\text{eV}$ — three stories, three different rulers.",
      "vfy": "Log audit: $\\alpha^{2} = 5.3 \\times 10^{-5}$ and $m_e/m_p = 5.4 \\times 10^{-4}$ — multiplying gross 10 eV by each rung lands within a factor 2 of the observed splittings."
     },
     {
      "id": "TF-AM-01-Q15",
      "sub": "selection-rules",
      "concept": "forbidden-astro-lines",
      "diff": "standard",
      "q": "The \"forbidden lines\" written with brackets like [O III] $\\lambda 500.7\\,\\text{nm}$ that light up nebulae are forbidden because",
      "o": [
       "they violate energy conservation",
       "they are E1-forbidden and proceed only as slow magnetic-dipole/electric-quadrupole decays — visible solely where densities are too low for collisions to de-excite first",
       "they occur only above $10^{6}$ K",
       "the electrons tunnel to other ions"
      ],
      "a": 1,
      "sol": "In lab plasmas an atom is collisionally shuffled before a $\"forbidden\"$ millisecond-to-second lifetime elapses; in nebulae ($n \\sim 10^{4}\\,\\text{cm}^{-3}$) collisions come hours apart, so M1/E2 channels actually fire. Green [O III] therefore dominated every nebular photograph — and fooled a generation into postulating \"nebulium\" before Bowen decoded it as metastable oxygen in 1927.",
      "vfy": "Density audit: critical density $n_c \\approx A/\\sigma v$ for [O III] is $\\sim 10^{5}$–$10^{6}\\,\\text{cm}^{-3}$ — galaxies are brighter and emptier than that, as the line's existence demands."
     },
     {
      "id": "TF-AM-01-Q16",
      "sub": "coupling-terms",
      "concept": "jj-coupling",
      "diff": "standard",
      "q": "jj coupling — each electron's own $l$ and $s$ first merging into a $j$ — becomes the better description primarily for",
      "o": [
       "light atoms with two electrons",
       "hydrogen ground states",
       "EXCITED states of HEAVY atoms, where spin-orbit inside one electron beats the electrostatic inter-electron coupling",
       "atoms in strong electric fields only"
      ],
      "a": 2,
      "sol": "Coupling schemes are a competition: if electrostatic correlation dominates, $l$'s and $s$'s pool first (LS, light atoms, low excitation); when the individual spin-orbit interaction wins — heavy atoms, high-$n$ Rydberg states — each electron forms its own $j$ and the $j$'s couple afterward. Lead and mercury spectra classify naturally jj; helium refuses to, which is exactly the trend the mass argument predicts.",
      "vfy": "Ratio audit: spin-orbit scales $\\sim Z^{4}$ while exchange stays roughly constant along a series; beyond $Z \\sim 30$ the ordering flips — the crossover is quantitative."
     },
     {
      "id": "TF-AM-01-Q17",
      "sub": "fine-hyperfine",
      "concept": "sodium-doublet",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"34\" y1=\"80\" x2=\"130\" y2=\"80\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"12\" y=\"83\" fill=\"#9db2c8\" font-size=\"7\">3s</text><line x1=\"34\" y1=\"26\" x2=\"82\" y2=\"26\" stroke=\"#405060\"/><text x=\"22\" y=\"29\" fill=\"#9db2c8\" font-size=\"6\">3p 2P1/2</text><line x1=\"92\" y1=\"20\" x2=\"136\" y2=\"20\" stroke=\"#405060\"/><text x=\"82\" y=\"14\" fill=\"#9db2c8\" font-size=\"6\">2P3/2</text><line x1=\"58\" y1=\"30\" x2=\"58\" y2=\"76\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><text x=\"44\" y=\"56\" fill=\"#6ea8fe\" font-size=\"6\">D2 589.0</text><line x1=\"112\" y1=\"24\" x2=\"112\" y2=\"76\" stroke=\"#d9a441\" stroke-width=\"1.8\"/><text x=\"114\" y=\"56\" fill=\"#d9a441\" font-size=\"6\">D1 589.6</text></svg>",
      "q": "Sodium's famous yellow doublet (D lines, drawn) exists because the excited $3p$ level is split by",
      "o": [
       "hyperfine contact with the nucleus",
       "isotopic abundance of two Na isotopes",
       "fine structure — spin-orbit splitting of $^{2}P_{1/2}$ and $^{2}P_{3/2}$, radiating 589.0 and $589.6\\,\\text{nm}$ to the common $3s$ ground",
       "Zeeman splitting in the lamp's stray field"
      ],
      "a": 2,
      "sol": "The $3p$ electron's spin sees two couplings — $j = 1/2$ and $j = 3/2$ — split by spin-orbit before any field arrives: hence D1 and D2 a mere $0.6\\,\\text{nm}$ apart, sharing one ground level. The figure sketches the two-to-one funnel; street lamps painted cities yellow with this pair for a century, and laser cooling keeps the D2 line employed daily.",
      "vfy": "Energy audit: $\\Delta E = hc\\,\\Delta(1/\\lambda) \\approx 2.1\\,\\text{meV}$ between members — a thousandth of the transition energy, signature fine-structure ratio."
     },
     {
      "id": "TF-AM-01-Q18",
      "sub": "coupling-terms",
      "concept": "exchange-splitting",
      "diff": "standard",
      "q": "In helium, the energy gulf between the singlet (para) and triplet (ortho) states of the same configuration originates in",
      "o": [
       "the hyperfine interaction",
       "the EXCHANGE (Coulomb) integral — the Pauli-enforced symmetry difference in two-electron densities",
       "spin-spin dipole coupling between electrons",
       "nuclear quadrupole moments"
      ],
      "a": 1,
      "sol": "Antisymmetrized two-electron wavefunctions cost $J \\pm K$: the direct integral $J$ both share, but the exchange integral $K$ — pure quantum overlap with no classical analog — splits the spin partners. Triplet spatial functions vanish at coincidence (Pauli hole), dodge electron repulsion, and sit lower: the singlet–triplet gap is chemistry's invisible hand, from helium spectra to why $O_2$ is a triplet ground state.",
      "vfy": "Order audit: the helium $1s2s$ gap is $\\sim 0.8\\,\\text{eV}$ — electrostatics-sized, not magnetic (10^{-4} eV) — pinning the origin on exchange, as claimed."
     },
     {
      "id": "TF-AM-01-Q19",
      "sub": "fine-hyperfine",
      "concept": "series-limit",
      "diff": "apex",
      "q": "The Balmer SERIES LIMIT — the convergence wavelength as the upper level runs to infinity — sits at",
      "o": [],
      "a": [
       346.37,
       382.83
      ],
      "sol": "Series limit means $n_{upper} \\to \\infty$: $1/\\lambda = R\\left(1/2^{2} - 0\\right) = R/4$, hence $\\lambda_{\\infty} = 4/R_H = 4 \\times 91.18\\,\\text{nm} = 364.6\\,\\text{nm}$. The Lyman limit ($91.2\\,\\text{nm}$) and H$\\alpha$ ($656.3\\,\\text{nm}$) are the decoy distractors; note $\\lambda_{\\infty}$ is also exactly the photon that ionizes a hydrogen atom held in the $n = 2$ state.",
      "vfy": "Physical audit: $hc/\\lambda_{\\infty} = 3.4\\,\\text{eV}$ matches the $n = 2$ binding energy $13.6/4$ — the limit line and the binding energy are the same fact.",
      "t": "NAT",
      "unit": "nm"
     },
     {
      "id": "TF-AM-01-Q20",
      "sub": "fine-hyperfine",
      "concept": "fine-structure-constant",
      "diff": "apex",
      "q": "In the Bohr model the ground-state electron's speed equals $\\alpha c$, with $\\alpha \\approx 1/137$, i.e. about",
      "o": [],
      "a": [
       2090000,
       2310000
      ],
      "sol": "$v_1 = \\alpha c = c/137 \\approx 2.2 \\times 10^{6}\\,\\text{m/s}$ — about $0.7\\%$ of light speed. That smallness is a structural fact: $(v/c)^{2} \\sim 10^{-4}$ prices exactly the fine-structure correction to gross structure, and $\\alpha = e^{2}/(4\\pi\\varepsilon_0\\hbar c)$ being dimensionless is why Dirac called its unexplained value the deepest riddle in physics.",
      "vfy": "Kinetic audit: $\\tfrac{1}{2}mv^{2} = \\tfrac{1}{2} \\times 511\\,\\text{keV} \\times (1/137)^{2} = 13.6\\,\\text{eV}$ — closing the loop back onto the Rydberg to the digit.",
      "t": "NAT",
      "unit": "m/s"
     },
     {
      "id": "TF-AM-01-Q21",
      "sub": "fine-hyperfine",
      "concept": "hyperfine-energy",
      "diff": "apex",
      "q": "The hydrogen 21-cm hyperfine photon (from $1420\\,\\text{MHz}$) carries an energy of about",
      "o": [],
      "a": [
       0.000005605,
       0.000006195
      ],
      "sol": "$E = h\\nu = (4.136 \\times 10^{-15}\\,\\text{eV\\,s})(1.420 \\times 10^{9}\\,\\text{Hz}) = 5.87 \\times 10^{-6}\\,\\text{eV}$. Stack the rulers: gross $10.2\\,\\text{eV}$, fine $4.5 \\times 10^{-5}\\,\\text{eV}$ for the $n = 2$ split, and hyperfine an order lower still — the hierarchy of TF-AM-01-Q14 wearing numbers. At $T \\sim 100\\,\\text{K}$ interstellar gas, $kT \\gg E$ keeps the levels thermalized ($e^{-E/kT} \\approx 1$), so the line traces MASS, not temperature.",
      "vfy": "Wavelength audit: $c/\\nu = 3 \\times 10^{8}/1.42 \\times 10^{9} = 21.1\\,\\text{cm}$ — frequency and wavelength tell the same photon story.",
      "t": "NAT",
      "unit": "eV"
     },
     {
      "id": "TF-AM-01-Q22",
      "sub": "selection-rules",
      "concept": "m1-transition",
      "diff": "apex",
      "q": "Radiatively, the 21-cm hyperfine decay proceeds — with a mean lifetime of about $10\\,\\text{million}$ years — as a",
      "o": [
       "fast electric-dipole transition",
       "two-photon process only",
       "forbidden MAGNETIC-DIPOLE (M1) transition, its $A$ coefficient fantastically small by the E1 yardstick",
       "spontaneous fission channel"
      ],
      "a": 2,
      "sol": "Both levels are $s_{1/2}$ with identical parity: no dipole moment links them, and a single photon must flip spin — a magnetic, not electric, operation. The M1 $A$-value lands $\\sim 10^{9}$ times smaller than E1 allowed rates, giving $\\tau \\approx 1.1 \\times 10^{7}\\,\\text{yr}$. Yet the sky does it anyway: abundance defeats rate, and the Milky Way broadcasts one 21-cm photon per atom per eon — collectively deafening.",
      "vfy": "Flux audit: with $\\sim 10^{68}$ H atoms per galaxy, even an $A$ of $10^{-15}\\,\\text{s}^{-1}$ sums to galactic luminosity around $10^{28}\\,\\text{W}$ — from rate times number — the arithmetic rescues the tiny $A$."
     },
     {
      "id": "TF-AM-01-Q23",
      "sub": "coupling-terms",
      "concept": "lande-interval-rule",
      "diff": "apex",
      "q": "The Landé interval rule predicts the spacing ratio between the $J = 2 \\to 1$ and $J = 1 \\to 0$ levels WITHIN a $^{3}P$ term as",
      "o": [
       "$1:1$",
       "$3:1$",
       "$1:2$",
       "$2:1$"
      ],
      "a": 3,
      "sol": "Spin-orbit fine structure costs $E_J = \\tfrac{A}{2}[J(J+1) - L(L+1) - S(S+1)]$, so the gap between neighbors is $E_J - E_{J-1} = AJ$: proportional to the UPPER $J$. For $^{3}P$: $E_2 - E_1 = 2A$ against $E_1 - E_0 = A$ — a clean $2:1$ ladder. Deviations from Landé ratios diagnose breakdown of pure LS coupling, which is how spectroscopists catch intermediate coupling red-handed.",
      "vfy": "Spacing audit: the full term spans $3A$ while rule-obedient steps read $A$ then $2A$ — the pieces tile the whole, self-consistently."
     },
     {
      "id": "TF-AM-01-Q24",
      "sub": "coupling-terms",
      "concept": "pauli-allowed-terms",
      "diff": "apex",
      "q": "For TWO EQUIVALENT d electrons ($(nd)^{2}$), the Pauli-allowed LS terms are",
      "o": [
       "$^{1}S, {}^{1}D, {}^{1}G$ and $^{3}P, {}^{3}F$",
       "$^{1}S, {}^{1}P, {}^{1}D, {}^{1}F, {}^{1}G$",
       "$^{3}S, {}^{3}P, {}^{3}D, {}^{3}F, {}^{3}G$",
       "$^{1}P$ and $^{3}D$ only"
      ],
      "a": 0,
      "sol": "Total antisymmetry pairs even-$L$ spatial states with the (antisymmetric) singlet spin and odd-$L$ with the symmetric triplet: from $L = 0\\ldots4$ ($S, P, D, F, G$), allowed are $^{1}S + {}^{1}D + {}^{1}G + {}^{3}P + {}^{3}F$ — 45 microstates out of the $\\binom{10}{2} = 45$ available, exactly exhausting the box. Hund then crowns $^{3}F$ the ground term, with $^{3}F_2$ on the floor by the less-than-half-filled third rule: $J = |L - S| = 2$.",
      "vfy": "Counting audit: $1 + 5 + 9 + 3 \\times 3 + 3 \\times 7 = 45 = \\binom{10}{2}$ — every allowed microstate housed, none double-counted."
     },
     {
      "id": "TF-AM-01-Q25",
      "sub": "fine-hyperfine",
      "concept": "isotope-shift",
      "diff": "apex",
      "q": "Deuterium's H$\\alpha$ line sits slightly BLUE-SHIFTED relative to hydrogen's because of reduced-mass correction; the shift in wavelength is about",
      "o": [],
      "a": [
       0.171,
       0.189
      ],
      "sol": "Rydberg constants track reduced mass: $\\mu_D \\gt \\mu_H$ squeezes deuterium's wavelengths by $\\Delta\\lambda/\\lambda \\approx m_e/(2M_p) \\approx 1/3672$, so $\\Delta\\lambda = 656.3\\,\\text{nm}/3672 \\approx 0.18\\,\\text{nm}$. This tiny blue step is how Urey DISCOVERED deuterium in 1931 — spectroscopy catching an isotope hiding in plain hydrogen, and today the D/H ratio of quasar clouds is cosmic nucleosynthesis' cleanest probe.",
      "vfy": "Sign audit: heavier nucleus pins the center of mass closer to it, raising $\\mu$, raising $|E_n|$, shortening $\\lambda$ — deuterium bluer, exactly as observed.",
      "t": "NAT",
      "unit": "nm"
     }
    ]
   },
   {
    "id": "TF-AM-02",
    "lane": "atomic",
    "stage": "T4",
    "title": "Coupling Schemes, Term Symbols, Applied Fields & Light Sources",
    "focus": [
     "coupling-terms",
     "mol-spectra",
     "laser"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-AM-02-Q01",
      "sub": "coupling-terms",
      "concept": "term-symbol-anatomy",
      "diff": "seed",
      "q": "In the term symbol $^{2S+1}L_J$, the three entries encode respectively",
      "o": [
       "electron count, orbital letter, magnetic field",
       "spin multiplicity, nuclear spin, current",
       "spin multiplicity $2S+1$, total orbital $L$ (as a letter), total angular momentum $J$",
       "principal number, subshell, isotope"
      ],
      "a": 2,
      "sol": "The superscript $2S+1$ is the spin multiplicity, the central letter spells total orbital angular momentum ($S, P, D, F, \\ldots$ for $L = 0, 1, 2, 3, \\ldots$), and the subscript is total $J$. So $^{3}D_2$ reads \"triplet, $L = 2$, $J = 2$\" — a complete passport for the level, issued before any spectrum is measured.",
      "vfy": "Consistency audit: for $^{3}D_2$ the rule $|L - S| \\leq J \\leq L + S$ gives $J \\in \\{1, 2, 3\\}$ — $J = 2$ is legal; a bogus subscript would have been caught."
     },
     {
      "id": "TF-AM-02-Q02",
      "sub": "coupling-terms",
      "concept": "half-filled-shell",
      "diff": "seed",
      "q": "A half-filled subshell like nitrogen's $2p^{3}$ has ground term",
      "o": [
       "$^{2}P$",
       "$^{4}P$",
       "$^{2}D$",
       "$^{4}S_{3/2}$"
      ],
      "a": 3,
      "sol": "Three p electrons park one per orbital with parallel spins (Hund one): $S = 3/2$ and — because the three $m_l = 1, 0, -1$ sum to $M_L = 0$ — $L = 0$: the term is $^{4}S_{3/2}$. Every half-filled subshell lands on a maximally spun $S$-term, which is why Mn$^{2+}$ and Gd$^{3+}$ show such clean magnetic moments.",
      "vfy": "Multiplicity audit: $2S + 1 = 4$ with $S = 3/2$, and $L = 0$ forces the single $J = 3/2$ — the symbol assembles with no freedom left over."
     },
     {
      "id": "TF-AM-02-Q03",
      "sub": "coupling-terms",
      "concept": "pauli-principle",
      "diff": "seed",
      "q": "The Pauli exclusion principle dictates that a many-electron wavefunction must be",
      "o": [
       "totally ANTISYMMETRIC under exchange of any two electrons — no two electrons may share all four quantum numbers",
       "totally symmetric under exchange",
       "independent of spin",
       "normalized to the number of electrons"
      ],
      "a": 0,
      "sol": "Electrons are spin-$1/2$ fermions: the spin-statistics theorem demands antisymmetry under exchange, realized concretely by Slater determinants. The textbook slogan — no two electrons with identical $(n, l, m_l, m_s)$ — is antisymmetry's corollary: two same-quantum-number electrons would make the determinant vanish identically. Aufbau ordering, shell structure, and the periodic table are all this minus sign.",
      "vfy": "Boson audit: photons swap WITH a plus sign (stimulated-emission bunching is the result); the minus sign is what makes atoms extended objects instead of points."
     },
     {
      "id": "TF-AM-02-Q04",
      "sub": "mol-spectra",
      "concept": "born-oppenheimer-hierarchy",
      "diff": "seed",
      "q": "The Born-Oppenheimer separation orders molecular energy-level spacings as",
      "o": [
       "rotational largest, then vibrational, electronic smallest",
       "all equal within a factor $m_e/M$",
       "vibrational and rotational interleaved randomly",
       "electronic $\\gg$ vibrational $\\gg$ rotational — roughly eV, $10^{-1}$ eV, $10^{-3}$ eV"
      ],
      "a": 3,
      "sol": "Nuclei outweigh electrons by $M/m_e \\sim 10^{4}$: each dynamical degree freezes at its own scale. Electronic jumps cost eV, vibrations sit lower by $\\sqrt{m_e/M}$ at $\\sim 0.1\\,\\text{eV}$, rotations by another such factor at $\\sim$ meV. Spectra sort by region — UV-visible electronic, infrared vibrational, microwave rotational — and ro-vibrational bands are electronic bones fleshed out by the smaller scales.",
      "vfy": "Ratio audit: for $N_2$, electronic gap $\\sim 6\\,\\text{eV}$, vibration $0.29\\,\\text{eV}$, rotation $\\sim 2.5 \\times 10^{-4}\\,\\text{eV}$ — two decades per rung, as the mass ratio orders."
     },
     {
      "id": "TF-AM-02-Q05",
      "sub": "laser",
      "concept": "laser-acronym",
      "diff": "seed",
      "q": "The acronym LASER, coined for Maiman's 1960 device family, expands as",
      "o": [
       "Light Amplitude Stabilization by Electronic Resonance",
       "Light Amplification by Stimulated Emission of Radiation",
       "Logically Aligned Synchronized Emission Ray",
       "Lattice Absorption Spectroscopy of Electronic Relaxation"
      ],
      "a": 1,
      "sol": "Maiman's 1960 ruby device embodied Einstein's 1917 stimulated emission: an incoming photon goads the excited atom into emitting a CLONE — same frequency, phase, direction, polarization — and amplification is cascaded cloning. The acronym's each letter labors: amplification without the S is just fluorescence, and the cavity supplies the long path that turns gain into oscillation.",
      "vfy": "Twin audit: the microwave ancestor MASER (Townes, 1954) shares the phrase with M for microwave — the concept predated the optical version by six years."
     },
     {
      "id": "TF-AM-02-Q06",
      "sub": "laser",
      "concept": "einstein-coefficients",
      "diff": "seed",
      "q": "Einstein's relation between the stimulated coefficients for levels of equal degeneracy is",
      "o": [
       "$B_{12} = B_{21}$ — absorption and stimulated emission are equally strong per photon density",
       "$B_{12} = 0$",
       "$A_{21} = B_{21}$ exactly",
       "$B_{12} = 8\\pi B_{21}$"
      ],
      "a": 0,
      "sol": "Detailed balance in a thermal radiation bath pins $g_1 B_{12} = g_2 B_{21}$ — equal $g$'s mean equal $B$'s — and $A_{21}/B_{21} = 8\\pi h\\nu^{3}/c^{3}$. The physics-teacher translation: stimulated emission is no stronger than stimulated absorption, so with thermal populations (always $N_1 \\gt N_2$) loss wins; lasers exist ONLY because a non-thermal pump creates inversion that Boltzmann would never permit.",
      "vfy": "Planck audit: inserting the blackbody spectrum into rate balance between the two levels returns the $A/B$ ratio above — thermodynamics forces Einstein's algebra."
     },
     {
      "id": "TF-AM-02-Q07",
      "sub": "coupling-terms",
      "concept": "microstate-counting",
      "diff": "standard",
      "q": "An $(np)^{2}$ configuration (two equivalent p electrons) contains how many microstates, and therefore its term degeneracies must sum to",
      "o": [],
      "a": [
       14.25,
       15.75
      ],
      "sol": "Six spin-orbitals ($(m_l, m_s)$ choices: $3 \\times 2$), choose 2 with NO repeats: $\\binom{6}{2} = 15$ microstates. The allowed terms $^{1}S + {}^{1}D + {}^{3}P$ contribute $1 + 5 + 9 = 15$ — the census closes exactly, the standard check that no term was dropped and no ghost admitted (the $d^{2}$ box of TF-AM-01-Q24 closes at 45 the same way).",
      "vfy": "Sum audit: $1 + 5 + (1 + 3 + 5) = 15$ via individual $J$ levels of $^{3}P_{0,1,2}$ — two independent countings, one ledger.",
      "t": "NAT"
     },
     {
      "id": "TF-AM-02-Q08",
      "sub": "mol-spectra",
      "concept": "degrees-of-freedom",
      "diff": "standard",
      "q": "A non-linear molecule with $N$ atoms possesses how many vibrational normal modes?",
      "o": [
       "$3N$",
       "$3N - 5$",
       "$3N - 6$ — after removing 3 translations and 3 rotations",
       "$N - 1$"
      ],
      "a": 2,
      "sol": "Total mechanical freedom is $3N$; subtract three whole-body translations and three rotations (a LINEAR species has only two rotational axes, hence $3N - 5$). Vibrations inherit the rest: $3N - 6$ for non-linear. Water claims $3(3) - 6 = 3$ modes (symmetric, bending, asymmetric); benzene's 30 atoms hide 84 — group theory then sorts which couple to IR or Raman.",
      "vfy": "Small-case audit: $CO_2$ linear: $3(3) - 5 = 4$ — symmetric stretch, doubly degenerate bend, asymmetric stretch: the count, structure and all, checks against the textbook."
     },
     {
      "id": "TF-AM-02-Q09",
      "sub": "coupling-terms",
      "concept": "normal-zeeman",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"38\" x2=\"70\" y2=\"38\" stroke=\"#405060\"/><line x1=\"88\" y1=\"26\" x2=\"128\" y2=\"26\" stroke=\"#d9a441\"/><line x1=\"88\" y1=\"38\" x2=\"128\" y2=\"38\" stroke=\"#d9a441\"/><line x1=\"88\" y1=\"50\" x2=\"128\" y2=\"50\" stroke=\"#d9a441\"/><line x1=\"30\" y1=\"74\" x2=\"70\" y2=\"74\" stroke=\"#405060\"/><text x=\"12\" y=\"41\" fill=\"#9db2c8\" font-size=\"6\">J=1</text><text x=\"12\" y=\"77\" fill=\"#9db2c8\" font-size=\"6\">J=0</text><line x1=\"60\" y1=\"38\" x2=\"60\" y2=\"72\" stroke=\"#6ea8fe\" stroke-width=\"1.7\"/><line x1=\"102\" y1=\"26\" x2=\"102\" y2=\"72\" stroke=\"#e5534b\" stroke-width=\"1.7\"/><line x1=\"112\" y1=\"38\" x2=\"112\" y2=\"72\" stroke=\"#6ea8fe\" stroke-width=\"1.7\"/><line x1=\"122\" y1=\"50\" x2=\"122\" y2=\"72\" stroke=\"#e5534b\" stroke-width=\"1.7\"/><text x=\"34\" y=\"56\" fill=\"#9db2c8\" font-size=\"6\">no field</text><text x=\"76\" y=\"92\" fill=\"#9db2c8\" font-size=\"6\">in B: three transition energies</text></svg>",
      "q": "In the NORMAL Zeeman effect, a spectral line viewed perpendicular to the field splits into how many components?",
      "o": [
       "$2$",
       "$5$",
       "$9$",
       "$3$ — one unshifted $\\pi$ flanked by two $\\sigma$ components"
      ],
      "a": 3,
      "sol": "Levels splinter into $2J + 1$ equally spaced $m_J$ states, but selection rules $\\Delta m_J = 0, \\pm 1$ plus the IDENTICAL spacing in upper and lower manifolds collapse all transitions into just three energies: $\\sigma^{\\pm}$ at $\\Delta\\tilde{\\nu} = \\pm\\mu_BB/(hc)$ and an unshifted $\\pi$. The figure marks the fewer-energies miracle; \"anomalous\" Zeeman, where $g$ factors differ, is where the honest messes live.",
      "vfy": "Frequency audit: transverse observation shows the $\\pi$ member at the field-free wavelength with the sigma pair symmetrically parked — the Lorentz-triplet geometry, exactly as drawn."
     },
     {
      "id": "TF-AM-02-Q10",
      "sub": "coupling-terms",
      "concept": "anomalous-zeeman",
      "diff": "standard",
      "q": "The ANOMALOUS Zeeman pattern — more than three unequally spaced components — arises because",
      "o": [
       "the field mixes different $n$ levels",
       "upper and lower levels carry DIFFERENT Lande $g$-factors, so their $m_J$-ladders are unequally spaced",
       "the nucleus spins along the field",
       "electric fields accompany the magnetic field"
      ],
      "a": 1,
      "sol": "Shifts run as $\\Delta E = g_J\\mu_B m_J B$: with $g$ differing between levels (spin dilutes or enriches via the Landé formula), matching $\\Delta m_J$ values no longer share one step, and the triplet fans into a many-line fingerprint. The sodium D lines, cadmium's red workhorse, every stellar-magnetism measurement — all live in this \"anomalous\" (in truth, generic) regime; the neat triplet is the spin-zero exception.",
      "vfy": "Triplet audit: setting $g = 1$ in both manifolds (spin-singlet states) collapses the formula back into three equal steps — the normal case recovered as a limit."
     },
     {
      "id": "TF-AM-02-Q11",
      "sub": "coupling-terms",
      "concept": "paschen-back",
      "diff": "standard",
      "q": "Crossing into the PASCHEN–BACK regime — magnetic splitting larger than the fine structure — makes",
      "o": [
       "the pattern contract back into a single line",
       "$L$ and $S$ uncouple and precess independently about the field; energies follow $\\mu_BB(m_l + 2m_s)$ and the spectrum reverts toward normal-triplet form",
       "all selection rules relax",
       "hyperfine structure dominate"
      ],
      "a": 1,
      "sol": "Weak field: $J$ is good and Landé describes the mess. Strong field: the external torque beats spin-orbit, so $L$ and $S$ brake apart and precess solo — each $m_l, m_s$ earns its own shift, $m_s$ at double weight from $g_s \\approx 2$. Transitions keep $\\Delta m_s = 0$ and $\\Delta m_l = 0, \\pm 1$: the equal spacing resurrects the Lorentz triplet — the spectrum normalizes precisely when the field is strongest.",
      "vfy": "Crossover audit: for sodium D lines the flip occurs when $\\mu_BB$ rivals the $2.1\\,\\text{meV}$ fine gap — at roughly tens of tesla, a calculable laboratory-sized threshold."
     },
     {
      "id": "TF-AM-02-Q12",
      "sub": "coupling-terms",
      "concept": "stark-effect",
      "diff": "standard",
      "q": "The Stark splitting of hydrogen's $n = 2$ level in a weak ELECTRIC field is LINEAR in field strength, unlike most other species, because",
      "o": [
       "hydrogen's $2s$ and $2p$ states are (nearly) degenerate, so the field mixes them at first order",
       "hydrogen has no nucleus to screen",
       "all atoms show linear Stark shifts",
       "photons are uncharged"
      ],
      "a": 0,
      "sol": "A true permanent dipole mixes opposite-parity states; most atoms' $s/p$ separation forces SECOND-order mixing — the quadratic Stark effect. Hydrogen's (pre-Lamb) $2s$–$2p$ degeneracy lets the field synthesize a dipole directly, giving a linear split $\\Delta E \\sim 3eEa_0$ for $n = 2$. Accidental degeneracy plus perturbation theory is the entire trick — one more reason hydrogen is the physics lab rat of the periodic table.",
      "vfy": "Order audit: in alkali atoms measured Stark shifts track $E^{2}$ at small fields and only straighten once $eEa_{0}$ rivals the $s$–$p$ gap — textbook crossover behavior."
     },
     {
      "id": "TF-AM-02-Q13",
      "sub": "laser",
      "concept": "population-inversion",
      "diff": "standard",
      "q": "Sustained laser action fundamentally requires population inversion, and a simple two-level system in thermal equilibrium can NEVER achieve it because",
      "o": [
       "photons have integer spin",
       "the Planck spectrum is continuous there",
       "with $B_{12} = B_{21}$ and Boltzmann populations $N_2 \\lt N_1$ always, absorption beats stimulated emission; optical pumping of a two-level system at best equalizes the pair",
       "spontaneous emission is too slow"
      ],
      "a": 2,
      "sol": "Two levels under Boltzmann have $N_2 = N_1 e^{-\\Delta E/kT} \\lt N_1$ — pumping AT the transition only drives the pair toward equality (with equal $B$'s, gain coefficient $B_{21}(N_2 - N_1)$ never turns positive). Real lasers escape through a third (ruby) or fourth (Nd, He-Ne) level: the pump feeds a metastable shelf bypassing the lasing pair, so inversion lives between levels the pump never directly addresses.",
      "vfy": "Saturation audit: a strong pump on two levels asymptotes to $N_1 = N_2$ — transparency, not gain; inversion demands the extra shelf by theorem."
     },
     {
      "id": "TF-AM-02-Q14",
      "sub": "laser",
      "concept": "he-ne-laser",
      "diff": "standard",
      "q": "In the helium–neon laser the familiar red $632.8\\,\\text{nm}$ photon is emitted by",
      "o": [
       "helium atoms directly",
       "neon atoms — helium's role is capturing pump energy and delivering it by resonant collisional transfer",
       "the glass envelope",
       "electron–ion recombination in the discharge"
      ],
      "a": 1,
      "sol": "The discharge excites helium's metastable $2^{1}S$ and $2^{3}S$ shelves, which sit almost exactly at neon's upper laser levels; collisions hand the energy across, inverting neon's $5s \\to 3p$ family — the $632.8\\,\\text{nm}$ member wins the cavity race. Helium is all logistics, neon all optics: a division-of-labor masterpiece from 1961 that introduced four-level pumping to the world.",
      "vfy": "Match audit: He $2^{3}S$ at $19.82\\,\\text{eV}$ versus Ne $5s$ at $19.78\\,\\text{eV}$ — a $\\sim 0.04\\,\\text{eV}$ mismatch, well inside thermal stride $kT \\approx 0.03\\,\\text{eV}$; resonance confirmed."
     },
     {
      "id": "TF-AM-02-Q15",
      "sub": "laser",
      "concept": "stimulated-vs-spontaneous",
      "diff": "standard",
      "q": "The property that distinguishes a STIMULATED photon from a spontaneously emitted one is that it",
      "o": [
       "is slightly red-shifted",
       "carries twice the energy",
       "travels faster than the phase velocity",
       "is an exact clone of the stimulating photon — same frequency, phase, direction, and polarization"
      ],
      "a": 3,
      "sol": "Stimulated emission is quantum photocopying: the new photon joins the stimulating mode coherently, which is why laser light is monochromatic, directional, and phase-coherent while lamp light is a crowd. Spontaneous emission, by contrast, picks its mode at random from the whole $4\\pi$ — and the branching ratio $A/(\\rho B)$ measures the shimmer of that randomness against any imposed field.",
      "vfy": "Coherence audit: two slits fed by an independent lamp fringe-wash, but the same slits fed by a laser hold contrast — cloned phase is the experimentally bankable difference."
     },
     {
      "id": "TF-AM-02-Q16",
      "sub": "laser",
      "concept": "cavity-modes",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"24\" y1=\"24\" x2=\"24\" y2=\"76\" stroke=\"#6ea8fe\" stroke-width=\"2.4\"/><line x1=\"128\" y1=\"24\" x2=\"128\" y2=\"76\" stroke=\"#9db2c8\" stroke-width=\"2\"/><rect x=\"60\" y=\"40\" width=\"34\" height=\"20\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.6\"/><text x=\"63\" y=\"53\" fill=\"#d9a441\" font-size=\"7\">gain</text><path d=\"M24 50 Q40 34 56 50 T88 50 T120 50\" fill=\"none\" stroke=\"#6b7c8f\" stroke-width=\"1.2\"/><line x1=\"128\" y1=\"50\" x2=\"146\" y2=\"50\" stroke=\"#e5534b\" stroke-width=\"2\"/><text x=\"132\" y=\"44\" fill=\"#e5534b\" font-size=\"6\">out</text><text x=\"44\" y=\"84\" fill=\"#9db2c8\" font-size=\"7\">gain tube, L</text><text x=\"20\" y=\"18\" fill=\"#6ea8fe\" font-size=\"6\">R1=100%</text><text x=\"108\" y=\"18\" fill=\"#9db2c8\" font-size=\"6\">R2 partial</text></svg>",
      "q": "A Fabry–Pérot laser cavity of length $L = 30\\,\\text{cm}$ has a mode spacing (free spectral range) of",
      "o": [
       "$50\\,\\text{MHz}$",
       "$1\\,\\text{GHz}$",
       "$5\\,\\text{GHz}$",
       "$500\\,\\text{MHz}$"
      ],
      "a": 3,
      "sol": "Standing waves require $L = m\\lambda/2$, so neighbors differ by $\\Delta\\nu = \\dfrac{c}{2L} = \\dfrac{3 \\times 10^{8}}{0.6} = 5 \\times 10^{8}\\,\\text{Hz} = 500\\,\\text{MHz}$. Inside the gain envelope (GHz wide for He-Ne), a handful of these comb teeth oscillate simultaneously — single-frequency lasers are built by shrinking $L$ until just one tooth survives beneath the gain curve.",
      "vfy": "Round-trip audit: the photon shuttle time is $2L/c = 2\\,\\text{ns}$; a frequency comb spaced by its reciprocal, $500\\,\\text{MHz}$, is Fourier bookkeeping of the same fact."
     },
     {
      "id": "TF-AM-02-Q17",
      "sub": "mol-spectra",
      "concept": "rotational-levels",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"30\" y1=\"88\" x2=\"130\" y2=\"88\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"10\" y=\"91\" fill=\"#9db2c8\" font-size=\"6\">J=0</text><line x1=\"30\" y1=\"72\" x2=\"130\" y2=\"72\" stroke=\"#405060\"/><text x=\"10\" y=\"75\" fill=\"#9db2c8\" font-size=\"6\">J=1</text><line x1=\"30\" y1=\"50\" x2=\"130\" y2=\"50\" stroke=\"#405060\"/><text x=\"10\" y=\"53\" fill=\"#9db2c8\" font-size=\"6\">J=2</text><line x1=\"30\" y1=\"20\" x2=\"130\" y2=\"20\" stroke=\"#405060\"/><text x=\"10\" y=\"23\" fill=\"#9db2c8\" font-size=\"6\">J=3</text><line x1=\"60\" y1=\"72\" x2=\"60\" y2=\"86\" stroke=\"#6ea8fe\" stroke-width=\"1.7\"/><line x1=\"86\" y1=\"50\" x2=\"86\" y2=\"86\" stroke=\"#d9a441\" stroke-width=\"1.7\"/><line x1=\"112\" y1=\"20\" x2=\"112\" y2=\"86\" stroke=\"#e5534b\" stroke-width=\"1.7\"/><text x=\"56\" y=\"66\" fill=\"#6ea8fe\" font-size=\"6\">2B</text><text x=\"82\" y=\"44\" fill=\"#d9a441\" font-size=\"6\">4B</text><text x=\"108\" y=\"14\" fill=\"#e5534b\" font-size=\"6\">6B</text></svg>",
      "q": "A rigid-rotor diatomic ($E_J = BJ(J+1)$) shows microwave absorption lines whose NEIGHBOR spacing is",
      "o": [
       "uniform at $2B$ in wavenumbers",
       "uniform at $B$",
       "widening linearly as $B(J+1)$",
       "shrinking as $B/J$"
      ],
      "a": 0,
      "sol": "With $\\Delta J = +1$ absorption at $\\tilde{\\nu} = E_{J+1} - E_J = 2B(J+1)$: consecutive LINES (from $J$ and $J+1$ starts) sit $2B$ apart — an even picket fence in wavenumber, as the ladder figure's growing arrows advertise. Bond length extraction follows immediately: $B = h/(8\\pi^{2}cI)$, so microwave spectroscopy measures bond lengths to picometers.",
      "vfy": "Fence audit: lines at $2B, 4B, 6B, 8B$ arithmetic-progress exactly; any observed drift from even spacing flags centrifugal distortion ($-DJ^{2}(J+1)^{2}$) entering."
     },
     {
      "id": "TF-AM-02-Q18",
      "sub": "mol-spectra",
      "concept": "vibrational-harmonic",
      "diff": "standard",
      "q": "For a diatomic treated as a harmonic oscillator, the infrared-active vibrational selection rule and resulting spectrum are",
      "o": [
       "$\\Delta v = \\pm 1$ only, giving essentially one line at the vibrational frequency (plus rotational dressing)",
       "any $\\Delta v$ allowed",
       "only $\\Delta v = \\pm 2$ (overtones)",
       "no selection rule applies"
      ],
      "a": 0,
      "sol": "The harmonic oscillator's dipole matrix elements vanish except between neighbors: $\\Delta v = \\pm 1$, so the fundamental band sits at one vibrational frequency — split into P/R rotational branches, but no overtone ladder. Real bonds are anharmonic: the overtone $\\Delta v = 2$ line steals weak intensity exactly BECAUSE the parabola is imperfect — overtone weakness is anharmonicity's confession.",
      "vfy": "Order audit: the first overtone of HCl at $\\sim 5668\\,\\text{cm}^{-1}$ lies below $2 \\times 2990$ by anharmonicity $\\omega x_e$ — deviation direction matches the Morse potential."
     },
     {
      "id": "TF-AM-02-Q19",
      "sub": "coupling-terms",
      "concept": "lande-g-factor",
      "diff": "apex",
      "q": "The Landé $g$-factor for the $^{2}P_{3/2}$ state ($L = 1$, $S = 1/2$, $J = 3/2$) works out to",
      "o": [
       "$1$",
       "$2$",
       "$4/3$",
       "$2/3$"
      ],
      "a": 2,
      "sol": "$g_J = 1 + \\dfrac{J(J+1) + S(S+1) - L(L+1)}{2J(J+1)} = 1 + \\dfrac{15/4 + 3/4 - 2}{2 \\times 15/4} = 1 + \\dfrac{5/2}{15/2} = 1 + \\tfrac{1}{3} = \\dfrac{4}{3}$. Between the pure-spin $g = 2$ and pure-orbit $g = 1$, the formula prices how much of each the $J$ vector contains — and note the twin $^{2}P_{1/2}$ prices at $2/3$, the pair making sodium's D-line Zeeman anatomies distinct.",
      "vfy": "Limit audit: for $^{2}S_{1/2}$ the same formula returns $g = 2$ (pure spin) and for $^{1}P_{1}$ it returns $g = 1$ (pure orbit) — both endpoints correct."
     },
     {
      "id": "TF-AM-02-Q20",
      "sub": "coupling-terms",
      "concept": "zeeman-energy-shift",
      "diff": "apex",
      "q": "In a $1\\,\\text{T}$ field, the most-stretched $m_J = 3/2$ sublevel of the $^{2}P_{3/2}$ state shifts by ($\\mu_B = 5.788 \\times 10^{-5}\\,\\text{eV/T}$)",
      "o": [],
      "a": [
       0.0001102,
       0.0001218
      ],
      "sol": "$\\Delta E = g_J \\mu_B m_J B = \\dfrac{4}{3} \\times \\dfrac{3}{2} \\times 5.788 \\times 10^{-5} = 2 \\times 5.788 \\times 10^{-5} = 1.16 \\times 10^{-4}\\,\\text{eV}$ — order $100\\,\\mu\\text{eV}$, which is why Zeeman resolution demands sub-angstrom spectrographs. Cross-check against fine structure: sodium's D doublet gap $\\sim 2\\,\\text{meV}$ dwarfs this shift a hundredfold, keeping the atom safely in the anomalous-Zeeman, not Paschen-Back, regime.",
      "vfy": "Product audit: $(4/3)(3/2) = 2$ exactly, so the shift is two Bohr-magneton units of field energy — arithmetic simpler than the notation suggests.",
      "t": "NAT",
      "unit": "eV"
     },
     {
      "id": "TF-AM-02-Q21",
      "sub": "mol-spectra",
      "concept": "nuclear-spin-stats",
      "diff": "apex",
      "q": "The rotational Raman lines of $H_2$ alternate in intensity with ratio $3:1$ (ortho:para) because",
      "o": [
       "thermal population oscillates between $J$ values",
       "proton nuclear spin statistics make odd-$J$ (ortho, triplet) levels thrice as weighted as even-$J$ (para, singlet) for the fermionic $H_2$",
       "the dipole moment alternates sign",
       "hyperfine splitting doubles every second line"
      ],
      "a": 1,
      "sol": "Total wavefunction antisymmetry for two fermionic protons pairs odd rotational $J$ with the symmetric triplet nuclear-spin states (statistical weight 3, orthohydrogen) and even $J$ with the antisymmetric singlet (weight 1, parahydrogen): line strengths alternate $3:1$ ortho-rich. Bosonic partners flip the pattern or erase it — $^{16}O_2$ (spin-0 nuclei, antisymmetric spatial-only rule) DELETES every other rotational line entirely.",
      "vfy": "Cooling audit: liquid-hydrogen stored with odd-$J$ populations lingering releases ortho-to-para conversion heat — the alternation is an industrial engineering constraint, not just a spectral fingerprint."
     },
     {
      "id": "TF-AM-02-Q22",
      "sub": "coupling-terms",
      "concept": "anomalous-zeeman-components",
      "diff": "apex",
      "q": "Counting the allowed ($\\Delta m_J = 0, \\pm 1$) Zeeman subcomponents of the sodium D2 transition $^{2}P_{3/2} \\to {}^{2}S_{1/2}$ yields",
      "o": [
       "$3$",
       "$4$",
       "$6$ — two $\\pi$ ($\\Delta m_J = 0$) and four $\\sigma$ ($\\Delta m_J = \\pm 1$)",
       "$8$"
      ],
      "a": 2,
      "sol": "Upper $m_J$: $\\pm 1/2, \\pm 3/2$; lower: $\\pm 1/2$. Each $\\Delta m_J = 0$ pair gives two $\\pi$ lines; the $\\Delta m_J = \\pm 1$ moves $\\pm 1/2 \\to \\mp 1/2$ and $\\pm 3/2 \\to \\pm 1/2$ give four $\\sigma$ lines — six frequencies in all, and UNEQUAL Landé factors ($4/3$ up, $2$ down) scatter them asymmetrically around the parent line. The neat Lorentz triplet's quiet is purchased by spin-alignment that sodium simply does not have.",
      "vfy": "Branch audit: the allowed pairs enumerated — $(\\pm 1/2 \\to \\pm 1/2)$, $(\\pm 3/2 \\to \\pm 1/2)$, $(\\pm 1/2 \\to \\mp 1/2)$ — count $2 + 2 + 2 = 6$, none violating $|\\Delta m_J| \\leq 1$."
     },
     {
      "id": "TF-AM-02-Q23",
      "sub": "mol-spectra",
      "concept": "isotope-rotation-shift",
      "diff": "apex",
      "q": "The $J = 0 \\to 1$ rotational line of $H^{35}Cl$ lies at about $21.2\\,\\text{cm}^{-1}$. Replacing chlorine with $^{37}Cl$ shifts the line",
      "o": [
       "up by $2\\%$",
       "nowhere — rotation ignores isotope",
       "DOWN by about $0.03\\,\\text{cm}^{-1}$: $B \\propto 1/\\mu$ and the heavier isotopologue spins slower",
       "up by exactly $4\\,\\text{cm}^{-1}$"
      ],
      "a": 2,
      "sol": "$B = h/(8\\pi^{2}c\\mu r^{2})$ scales as $1/\\mu$: $\\dfrac{B_{37}}{B_{35}} = \\dfrac{\\mu_{35}}{\\mu_{37}} = \\dfrac{35/36}{37/38} = \\dfrac{1330}{1332} \\approx 0.9985$, dragging the $0 \\to 1$ line to $21.2 \\times 0.9985 \\approx 21.17\\,\\text{cm}^{-1}$ — $0.03$ lower. Isotopic rotational doublets are routinely resolved and even used to measure isotope abundance ratios in interstellar clouds.",
      "vfy": "Direction audit: heavier reduced mass means larger moment of inertia means SMALLER $B$ — the line can only redden, and magnitude $\\sim \\Delta\\mu/\\mu \\sim 0.15\\%$ of $21.2$ matches $0.03$."
     },
     {
      "id": "TF-AM-02-Q24",
      "sub": "mol-spectra",
      "concept": "rovib-branches",
      "diff": "apex",
      "q": "In the ro-vibrational spectrum of a $^{1}\\Sigma$ diatomic like HCl, the band CENTER conspicuously lacks a line at the bare vibrational frequency because",
      "o": [
       "the photon is absorbed by the permanent dipole first",
       "the $\\Delta J = 0$ (Q-branch) transition is forbidden for $\\Sigma$–$\\Sigma$: only $\\Delta J = \\pm 1$ fire, carving the central gap",
       "instrumental resolution erases it",
       "rotation stops during vibration"
      ],
      "a": 1,
      "sol": "With no electronic angular momentum about the axis, a $\\Delta J = 0$ photon cannot balance angular momentum, so the Q branch is dark: P branch ($\\Delta J = -1$, below) and R branch ($\\Delta J = +1$, above) flank the missing center — the iconic two-pronged HCl band. Molecules WITH perpendicular transitions or unsymmetrical tops, e.g. $CO_2$'s bend or $NH_3$, do sport Q branches — the gap is a fingerprint of $\\Sigma$ linear species.",
      "vfy": "Envelope audit: the Fortrat parabola of HCl shows R-branch lines compressing toward a head while P-branch lines stride evenly — asymmetry born of $B' \\lt B''$, visible in lab spectra."
     },
     {
      "id": "TF-AM-02-Q25",
      "sub": "laser",
      "concept": "threshold-gain",
      "diff": "apex",
      "q": "A laser cavity has $L = 0.5\\,\\text{m}$, mirror reflectivities $R_1 = 1$, $R_2 = 0.98$, and negligible internal losses. The threshold gain coefficient is about",
      "o": [
       "$0.02\\,\\text{m}^{-1}$",
       "$0.4\\,\\text{m}^{-1}$",
       "$2.0\\,\\text{m}^{-1}$",
       "$0.002\\,\\text{m}^{-1}$"
      ],
      "a": 0,
      "sol": "One round trip must break even: $R_1R_2 e^{2gL} = 1$, so $g_{th} = \\dfrac{1}{2L}\\ln\\dfrac{1}{R_1R_2} = \\dfrac{1}{1}\\ln\\dfrac{1}{0.98} \\approx 0.0202\\,\\text{m}^{-1}$. Every percentage point of output coupling or scattering loss taxes the medium with exactly this much required gain — cavity engineering is the art of keeping $g_{th}$ comfortably below what the pump can deliver.",
      "vfy": "Sense audit: perfect mirrors ($R_2 \\to 1$) send the logarithm to zero — threshold vanishes with loss, the correct physical limit."
     }
    ]
   },
   {
    "id": "TF-AM-03",
    "lane": "atomic",
    "stage": "T4",
    "title": "Molecular Spectroscopy I — Rotation, Vibration & Raman",
    "focus": [
     "mol-spectra"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-AM-03-Q01",
      "sub": "mol-spectra",
      "concept": "microwave-activity",
      "diff": "seed",
      "q": "Pure rotational (microwave) absorption is shown by",
      "o": [
       "$N_2$ and $O_2$",
       "$CO_2$ and $CH_4$",
       "all diatomics uniformly",
       "HCl and CO — molecules with a permanent dipole moment"
      ],
      "a": 3,
      "sol": "A photon's oscillating field needs a handle: only a molecule carrying a permanent dipole can be torqued between rotational states. Homonuclear $H_2, N_2, O_2$ are microwave-transparent for exactly this reason — their rotation hides in Raman instead. The rule generalizes: every rotational spectrometer is blind to symmetric molecules.",
      "vfy": "Dipole audit: $\\mu_{HCl} \\approx 1.1\\,\\text{D}$ versus $\\mu_{N_2} = 0$: the interaction energy $-\\mu \\cdot E$ exists for one and vanishes identically for the other."
     },
     {
      "id": "TF-AM-03-Q02",
      "sub": "mol-spectra",
      "concept": "ir-activity",
      "diff": "seed",
      "q": "The symmetric stretch of $CO_2$ is infrared-INACTIVE because the vibration",
      "o": [
       "is too fast for photons",
       "involves no change in dipole moment — the field has nothing to grab",
       "requires a magnetic field",
       "is fully degenerate"
      ],
      "a": 1,
      "sol": "IR activity demands $\\partial\\mu/\\partial Q \\neq 0$: as $CO_2$ stretches both bonds in unison the molecule stays centrosymmetric, $\\mu$ remains zero throughout — photons pass. The asymmetric stretch and the bend DO modulate a dipole and soak up $2349$ and $667\\,\\text{cm}^{-1}$; the silent symmetric stretch then sings at $1330\\,\\text{cm}^{-1}$ in RAMAN, where polarizability change is the currency.",
      "vfy": "Mode audit: the two CO$_2$ stretches trade activity tags — one IR, one Raman — the mutual-exclusion signature of a CENTROSYMMETRIC species."
     },
     {
      "id": "TF-AM-03-Q03",
      "sub": "mol-spectra",
      "concept": "moment-of-inertia",
      "diff": "seed",
      "q": "In rotational spectroscopy the constant $B = h/(8\\pi^{2}cI)$ depends on the molecule through",
      "o": [
       "its dipole moment",
       "the moment of inertia $I = \\mu r^{2}$ — reduced mass times bond length squared",
       "the number of electrons",
       "the vibrational frequency"
      ],
      "a": 1,
      "sol": "$I = \\sum m_i r_i^{2} = \\mu r^{2}$ for a diatomic: smaller moment means faster rotation at fixed $J$, hence wider line spacing. Spectroscopists invert the measurement: read $B$ off the microwave spectrum, divide into constants, and out rolls the bond length — $r = 0.113\\,\\text{nm}$ for CO — structural chemistry measured in gigahertz.",
      "vfy": "Units audit: $h/(cI)$ carries dimensions of wavenumbers precisely, and doubling $r$ quarters $B$ — the $r^{2}$ in the denominator asserts itself."
     },
     {
      "id": "TF-AM-03-Q04",
      "sub": "mol-spectra",
      "concept": "spectral-regions",
      "diff": "seed",
      "q": "Rotational, vibrational, and electronic molecular transitions characteristically appear in which spectral regions?",
      "o": [
       "all in the visible band",
       "rotational in microwave, vibrational in infrared, electronic in visible/ultraviolet",
       "rotational in X-ray, vibrational in radio, electronic in microwave",
       "rotational in ultraviolet, vibrational in microwave, electronic in radio"
      ],
      "a": 1,
      "sol": "The energy ladder orders the regions exactly as Born-Oppenheimer: meV rotational quanta live in microwave ($\\lambda \\sim$ mm), $\\sim 0.1\\,\\text{eV}$ vibrational quanta in mid-infrared, and eV electronic jumps in visible/UV. Each experiment samples its floor of the hierarchy — and a real ro-vibronic band braids all three scales into one high-resolution spectrum.",
      "vfy": "Conversion audit: $3000\\,\\text{cm}^{-1} = 0.37\\,\\text{eV}$ (IR stretch) and $c \\cdot 10\\,\\text{cm}^{-1} = 300\\,\\text{GHz}$ (rotation) — the regional assignments check to the right decades."
     },
     {
      "id": "TF-AM-03-Q05",
      "sub": "mol-spectra",
      "concept": "vibrational-frequency-scale",
      "diff": "seed",
      "q": "A typical single-bond stretch (say C–H or HCl) vibrates in which wavenumber neighborhood?",
      "o": [
       "$20\\,\\text{cm}^{-1}$",
       "$3000\\,\\text{cm}^{-1}$",
       "$30\\,000\\,\\text{cm}^{-1}$",
       "$2\\,\\text{cm}^{-1}$"
      ],
      "a": 1,
      "sol": "Stretch frequencies cluster near $10^{13}$–$10^{14}\\,\\text{Hz}$, i.e. hundreds-to-thousands of wavenumbers: C–H around $2900\\,\\text{cm}^{-1}$, HCl $2990\\,\\text{cm}^{-1}$, O–H $3600\\,\\text{cm}^{-1}$. Lighter atoms and stiffer bonds push the number up (bends and torsions live ten times lower) — the IR spectrum reads like a periodic table drawn in springs.",
      "vfy": "Frequency audit: $3000\\,\\text{cm}^{-1} \\times c = 9 \\times 10^{13}\\,\\text{Hz}$ — mid-infrared, precisely where the FTIR instrument's beamsplitter expects it."
     },
     {
      "id": "TF-AM-03-Q06",
      "sub": "mol-spectra",
      "concept": "rotational-degeneracy",
      "diff": "seed",
      "q": "The degeneracy of the rigid-rotor level with quantum number $J$ is",
      "o": [
       "$J^{2}$",
       "$2J$",
       "$2J + 1$",
       "unity"
      ],
      "a": 2,
      "sol": "Each $J$ carries $m_J = -J \\ldots +J$ space-orientations: $2J + 1$ degenerate sublevels in the field-free molecule (the rotor is free in all directions unlike a Zeeman-split atom). This degeneracy rides into level populations as $(2J+1)e^{-BJ(J+1)/kT}$ — the growth that makes low-$J$ populations swell with $J$ before the exponential wins.",
      "vfy": "Sum audit: $\\sum_{J=0}^{2}(2J+1) = 1 + 3 + 5 = 9 = 3^{2}$ — the odd-number staircase sums to squares, a consistency check of the counting."
     },
     {
      "id": "TF-AM-03-Q07",
      "sub": "mol-spectra",
      "concept": "bond-length-from-b",
      "diff": "standard",
      "q": "CO has $B_0 = 1.92\\,\\text{cm}^{-1}$. Its $J = 0 \\to 1$ pure rotational line therefore appears at",
      "o": [
       "$0.96\\,\\text{cm}^{-1}$",
       "$1.92\\,\\text{cm}^{-1}$",
       "$3.84\\,\\text{cm}^{-1}$",
       "$7.68\\,\\text{cm}^{-1}$"
      ],
      "a": 2,
      "sol": "$\\tilde{\\nu}(0 \\to 1) = 2B(J+1)$ with $J = 0$: exactly $2B_0 = 3.84\\,\\text{cm}^{-1}$ ($115\\,\\text{GHz}$ — CO's most famous astronomical line). The general ladder is $2B, 4B, 6B, \\ldots$, and measuring any two consecutive lines pins BOTH $B$ and, with their tiny drift, the centrifugal constant $D$.",
      "vfy": "Frequency audit: $c \\times 3.84\\,\\text{cm}^{-1} = 1.15 \\times 10^{11}\\,\\text{Hz}$ — the observed CO(1-0) beacon of radio astronomy, to the digit."
     },
     {
      "id": "TF-AM-03-Q08",
      "sub": "mol-spectra",
      "concept": "raman-activity",
      "diff": "standard",
      "q": "Rotational and vibrational RAMAN activity (the channel through which $N_2$ and $O_2$ become visible) requires",
      "o": [
       "a permanent dipole moment",
       "a non-zero isotope",
       "linear geometry strictly",
       "a change in POLARIZABILITY along the normal coordinate — $\\partial\\alpha/\\partial Q \\neq 0$"
      ],
      "a": 3,
      "sol": "Raman is inelastic light scattering driven by the induced dipole $\\alpha E$: a mode speaks only if the molecule's squashiness changes along it. That flips the activity maps — the $CO_2$ symmetric stretch, IR-silent, is Raman-loud — and lets nonpolar $N_2, O_2, H_2$ register strong rotational Raman combs, rescuing atmospheric spectroscopy of the two most abundant gases on Earth.",
      "vfy": "Exclusion audit: for centrosymmetric molecules no mode is both IR- and Raman-active — the rule of mutual exclusion, obeyed by $CO_2$ mode for mode."
     },
     {
      "id": "TF-AM-03-Q09",
      "sub": "mol-spectra",
      "concept": "stokes-antistokes",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"26\" y1=\"82\" x2=\"74\" y2=\"82\" stroke=\"#405060\" stroke-width=\"1.6\"/><line x1=\"26\" y1=\"62\" x2=\"74\" y2=\"62\" stroke=\"#405060\"/><line x1=\"26\" y1=\"20\" x2=\"74\" y2=\"20\" stroke=\"#405060\" stroke-dasharray=\"3 3\"/><text x=\"10\" y=\"85\" fill=\"#9db2c8\" font-size=\"6\">v=0</text><text x=\"10\" y=\"65\" fill=\"#9db2c8\" font-size=\"6\">v=1</text><text x=\"10\" y=\"23\" fill=\"#9db2c8\" font-size=\"6\">virtual</text><line x1=\"40\" y1=\"80\" x2=\"40\" y2=\"22\" stroke=\"#d9a441\" stroke-width=\"1.6\"/><line x1=\"52\" y1=\"22\" x2=\"52\" y2=\"60\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><text x=\"44\" y=\"46\" fill=\"#6ea8fe\" font-size=\"6\">Stokes</text><line x1=\"96\" y1=\"62\" x2=\"96\" y2=\"24\" stroke=\"#d9a441\" stroke-width=\"1.6\"/><line x1=\"108\" y1=\"24\" x2=\"108\" y2=\"80\" stroke=\"#e5534b\" stroke-width=\"1.6\"/><text x=\"98\" y=\"58\" fill=\"#e5534b\" font-size=\"6\">anti-Stokes</text><line x1=\"88\" y1=\"62\" x2=\"124\" y2=\"62\" stroke=\"#405060\"/><line x1=\"88\" y1=\"82\" x2=\"124\" y2=\"82\" stroke=\"#405060\"/><line x1=\"88\" y1=\"20\" x2=\"124\" y2=\"20\" stroke=\"#405060\" stroke-dasharray=\"3 3\"/></svg>",
      "q": "Anti-Stokes Raman lines are weaker than their Stokes counterparts at room temperature chiefly because",
      "o": [
       "the detector is less sensitive on the high side",
       "they originate from molecules ALREADY in an excited vibrational state, whose Boltzmann population is small",
       "Stokes photons travel faster",
       "selection rules permit Stokes only"
      ],
      "a": 1,
      "sol": "Stokes starts from $v = 0$, anti-Stokes must START from $v = 1$ — and the thermal ratio $N_1/N_0 = e^{-hc\\tilde{\\nu}/kT}$ is tiny (for a $3000\\,\\text{cm}^{-1}$ mode at $300\\,\\text{K}$, $e^{-14.4} \\sim 10^{-6}$). The intensity ratio of the pair literally reads out the sample's temperature: Raman thermometry is probe-free bolometry of flames and turbines.",
      "vfy": "Ratio audit: doubling temperature roughly squares the anti-Stokes fraction (log-linear in $1/T$) — an Arrhenius thermometer drawn with pure photons."
     },
     {
      "id": "TF-AM-03-Q10",
      "sub": "mol-spectra",
      "concept": "morse-anharmonicity",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"16\" y1=\"88\" x2=\"146\" y2=\"88\" stroke=\"#405060\"/><line x1=\"26\" y1=\"88\" x2=\"26\" y2=\"8\" stroke=\"#405060\"/><path d=\"M30 84 Q33 34 44 28 Q56 22 74 40 T140 46\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><line x1=\"30\" y1=\"46\" x2=\"146\" y2=\"46\" stroke=\"#d9a441\" stroke-dasharray=\"4 3\"/><text x=\"118\" y=\"42\" fill=\"#d9a441\" font-size=\"7\">De</text><line x1=\"36\" y1=\"78\" x2=\"56\" y2=\"78\" stroke=\"#9db2c8\"/><line x1=\"38\" y1=\"66\" x2=\"62\" y2=\"66\" stroke=\"#9db2c8\"/><line x1=\"40\" y1=\"56\" x2=\"70\" y2=\"56\" stroke=\"#9db2c8\"/><line x1=\"43\" y1=\"49\" x2=\"80\" y2=\"49\" stroke=\"#9db2c8\"/><line x1=\"47\" y1=\"44\" x2=\"94\" y2=\"44\" stroke=\"#9db2c8\"/><text x=\"120\" y=\"86\" fill=\"#9db2c8\" font-size=\"7\">r</text><text x=\"18\" y=\"16\" fill=\"#9db2c8\" font-size=\"7\">V</text></svg>",
      "q": "In the Morse potential shown, the vibrational levels CONVERGE with rising $v$ (gaps shrink), because",
      "o": [
       "the well widens faster than a parabola — anharmonicity lowers each successive spacing until dissociation",
       "levels always converge for any potential",
       "the dipole moment saturates",
       "rotation ceases at high $v$"
      ],
      "a": 0,
      "sol": "A real bond's wall is soft on the outside: the Morse $V = D_e(1 - e^{-a(r-r_e)})^{2}$ flattens into the dissociation asymptote, so higher levels span a WIDER, flatter region and the gaps compress: $\\Delta G_{v+1/2} = \\omega_e - 2\\omega_ex_e(v+1)$. Watch the ladder: equal harmonic steps become a staircase converging to $D_e$ — chemistry's cliff edge where the molecule comes apart.",
      "vfy": "Linear-fit audit: Birge–Sponer plots of $\\Delta G$ versus $v$ run straight with slope $-2\\omega_ex_e$ — convergence is quantitative, and its intercept estimates the well depth."
     },
     {
      "id": "TF-AM-03-Q11",
      "sub": "mol-spectra",
      "concept": "centrifugal-distortion",
      "diff": "standard",
      "q": "Centrifugal distortion modifies rigid-rotor energies to $E_J = BJ(J+1) - DJ^{2}(J+1)^{2}$. Its physical content is",
      "o": [
       "the bond shortens as rotation speeds up",
       "rotation stretches the bond, slightly lowering $B$-effective spacing as $J$ climbs",
       "$D$ is always larger than $B$",
       "it only affects $J = 0$"
      ],
      "a": 1,
      "sol": "Spinning faster yanks the atoms apart: the bond is a spring, so centrifugal force lengthens $r$, grows $I$, and shrinks the effective $B$ at high $J$ — microwaves observe line spacings drifting SHORT of the rigid prediction. The distortion constant $D \\sim B^{3}/\\omega^{2} \\ll B$ quantifies the spring's compliance; spectra fit $D$ to extract even the bond's elasticity from pure rotation.",
      "vfy": "Sign audit: measured HCl spacings fall BELOW $2B(J+1)$ and the deficit scales like $(J+1)^{2}$ — exactly the $-DJ^{2}(J+1)^{2}$ fingerprint, sign and power alike."
     },
     {
      "id": "TF-AM-03-Q12",
      "sub": "mol-spectra",
      "concept": "vibrational-population",
      "diff": "standard",
      "q": "The fraction of HCl molecules ($\\tilde{\\nu} = 2990\\,\\text{cm}^{-1}$) in $v = 1$ at $300\\,\\text{K}$ ($kT/hc = 207\\,\\text{cm}^{-1}$) is about",
      "o": [
       "$50\\%$",
       "$45\\%$",
       "$e^{-14.4} \\approx 5 \\times 10^{-7}$ — essentially none",
       "exactly $1/e$"
      ],
      "a": 2,
      "sol": "Boltzmann: $N_1/N_0 = e^{-2990/207} = e^{-14.4} \\approx 5 \\times 10^{-7}$. Room-temperature vibrations are FROZEN OUT — the gas is vibrationally pure $v = 0$, which is why fundamental IR bands tower over hot bands and why anti-Stokes Raman is a whisper. Rotations are the opposite story ($2B = 21\\,\\text{cm}^{-1} \\ll kT$): fully awake at room temperature.",
      "vfy": "Hierarchy audit: $\\tilde{\\nu}/T$ ratio $2990/207 \\approx 14$ versus $2B/kT ratio \\approx 0.1$ — vibration sleeps while rotation spins, the same Maxwell law at two scales."
     },
     {
      "id": "TF-AM-03-Q13",
      "sub": "mol-spectra",
      "concept": "fermi-resonance",
      "diff": "standard",
      "q": "$CO_2$ shows an unexpectedly strong RAMAN doublet near $1330\\,\\text{cm}^{-1}$ instead of one line: Fermi resonance — which is",
      "o": [
       "a gain from two overlapping lasers",
       "mixing of the symmetric-stretch fundamental with a near-degenerate bend OVERTONE, splitting and intensity-sharing between the pair",
       "pressure broadening splitting the line",
       "two isotopologues overlapping accidentally"
      ],
      "a": 1,
      "sol": "The stretch fundamental ($\\sim 1337\\,\\text{cm}^{-1}$) sits almost atop the bend's overtone ($2 \\times 667$); anharmonic coupling mixes states of like symmetry, repels the levels apart ($1285$ and $1388\\,\\text{cm}^{-1}$), and lends the overtone borrowed fundamental strength. Fermi resonance is perturbation theory luminous — and was Fermi's own 1931 decode of the $CO_2$ Raman anomaly.",
      "vfy": "Sum audit: the doublet's center of gravity ($1337$) equals the unperturbed estimate — level repulsion conserves the spectral mass, the telltale of genuine mixing."
     },
     {
      "id": "TF-AM-03-Q14",
      "sub": "mol-spectra",
      "concept": "rotational-intensity-envelope",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"18\" y1=\"86\" x2=\"146\" y2=\"86\" stroke=\"#405060\"/><line x1=\"18\" y1=\"86\" x2=\"18\" y2=\"12\" stroke=\"#405060\"/><rect x=\"28\" y=\"66\" width=\"10\" height=\"20\" fill=\"#6ea8fe\"/><rect x=\"44\" y=\"52\" width=\"10\" height=\"34\" fill=\"#6ea8fe\"/><rect x=\"60\" y=\"42\" width=\"10\" height=\"44\" fill=\"#d9a441\"/><rect x=\"76\" y=\"46\" width=\"10\" height=\"40\" fill=\"#6ea8fe\"/><rect x=\"92\" y=\"54\" width=\"10\" height=\"32\" fill=\"#6ea8fe\"/><rect x=\"108\" y=\"64\" width=\"10\" height=\"22\" fill=\"#6ea8fe\"/><rect x=\"124\" y=\"72\" width=\"10\" height=\"14\" fill=\"#6ea8fe\"/><text x=\"24\" y=\"94\" fill=\"#9db2c8\" font-size=\"6\">J=0</text><text x=\"124\" y=\"94\" fill=\"#9db2c8\" font-size=\"6\">J=6</text><text x=\"20\" y=\"20\" fill=\"#9db2c8\" font-size=\"7\">I(J)</text></svg>",
      "q": "The intensity envelope of a rotational absorption series peaks at an intermediate $J$ (as sketched) because population carries a factor",
      "o": [
       "$e^{-E_J/kT}$ only — decreasing",
       "$(2J+1)$ only — increasing",
       "$(2J+1)e^{-BJ(J+1)/kT}$: degeneracy growth versus Boltzmann decay, with maximum near $J^* \\approx \\sqrt{kT/2B} - 1/2$",
       "$J(J+1)$ exactly"
      ],
      "a": 2,
      "sol": "Line strength tracks the absorbing level's population, which races upward as $(2J+1)$ degeneracy while the Boltzmann tail eventually strangles it — product peaked where their slopes balance, $J^* \\approx \\sqrt{(kT)/(2B)} - \\tfrac{1}{2}$. Read the maximum of a microwave comb and you hold the gas temperature and the moment of inertia in one glance.",
      "vfy": "Endpoint audit: as $T \\to 0$ the formula slides $J^* \\to 0$ — cold gas peaks at the first line, exactly the cryogenic limit observed."
     },
     {
      "id": "TF-AM-03-Q15",
      "sub": "mol-spectra",
      "concept": "group-frequencies",
      "diff": "standard",
      "q": "A carbonyl C=O stretch appears near $1700\\,\\text{cm}^{-1}$ in almost every molecule that contains it. This transferability of \"group frequencies\" works because",
      "o": [
       "the C=O bond is much lighter and stiffer than its molecular frame, so its local mode barely mixes with the rest",
       "all force constants are universal constants",
       "carbonyl rotates freely",
       "the oxygen nucleus is always $^{16}O$"
      ],
      "a": 0,
      "sol": "A fast oscillator bolted onto a sluggish frame keeps its own identity: the C=O stretch decouples from the molecule's slow framework modes, so its frequency travels nearly unchanged from acetone to peptides. That transferability built the entire IR identification chart — O–H at $3600$, C=O at $1700$, nitrile at $2250\\,\\text{cm}^{-1}$ — spectra read as barcodes of functional groups.",
      "vfy": "Trend audit: replacing $^{12}C$ with $^{13}C$ drops the band by $\\sqrt{12/13} \\approx 4\\%$, $\\sim 70\\,\\text{cm}^{-1}$ — isotope sensitivity confirms a LOCAL bond oscillator, not a global mode."
     },
     {
      "id": "TF-AM-03-Q16",
      "sub": "mol-spectra",
      "concept": "hot-bands",
      "diff": "standard",
      "q": "\"Hot bands\" — ro-vibrational transitions starting from $v = 1$ — grow rapidly in importance when a gas sample is",
      "o": [
       "cooled toward $0\\,\\text{K}$",
       "diluted to extreme vacuum",
       "ionized",
       "HEATED: the $v = 1$ Boltzmann population rises and its (anharmonically shifted) band lights up slightly to the red of the fundamentals"
      ],
      "a": 3,
      "sol": "The $v = 1 \\to 2$ climb needs population downstairs first: $N_1/N_0 = e^{-hc\\tilde{\\nu}/kT}$ grows with temperature, and anharmonicity ($\\omega_e x_e$) parks the band just below the fundamental. Furnaces and flames therefore flaunt hot bands — and their intensity ratio against the cold band measures temperature without any thermometer.",
      "vfy": "Ratio audit: at $1500\\,\\text{K}$ the HCl $v = 1$ fraction is $e^{-2.87} \\approx 5.7\\%$ (TF-AM-03-Q21 machinery) — hot-band strength of furnace HCl matches exactly that."
     },
     {
      "id": "TF-AM-03-Q17",
      "sub": "mol-spectra",
      "concept": "force-constant",
      "diff": "standard",
      "q": "From the HCl fundamental at $2990\\,\\text{cm}^{-1}$ (reduced mass $\\mu \\approx 1.61 \\times 10^{-27}\\,\\text{kg}$), the bond force constant computes to about",
      "o": [],
      "a": [
       484.5,
       535.5
      ],
      "sol": "$\\omega = 2\\pi c\\tilde{\\nu} = 2\\pi \\times 3 \\times 10^{10} \\times 2990 = 5.63 \\times 10^{14}\\,\\text{s}^{-1}$; then $k = \\omega^{2}\\mu = (5.63 \\times 10^{14})^{2} \\times 1.61 \\times 10^{-27} \\approx 510\\,\\text{N/m}$. Fundamental constants in, a single bond's spring out — infrared spectroscopy doubles as mechanical engineering at angstrom scale.",
      "vfy": "Sanity audit: molecular springs cluster near $10^{2}$–$10^{3}\\,\\text{N/m}$ (stretch) and $10\\,\\text{N/m}$ (bend) — the computed $510$ sits correctly in the stretch window.",
      "t": "NAT",
      "unit": "N/m"
     },
     {
      "id": "TF-AM-03-Q18",
      "sub": "mol-spectra",
      "concept": "zero-point-energy",
      "diff": "standard",
      "q": "The zero-point vibrational energy of a diatomic oscillator is",
      "o": [
       "zero at absolute zero",
       "exactly $h\\nu$",
       "$\\tfrac{1}{2}h\\nu$ — the molecule never stops jiggling, a non-negotiable quantum tax",
       "temperature-dependent"
      ],
      "a": 2,
      "sol": "The oscillator spectrum is $E_v = h\\nu(v + \\tfrac{1}{2})$: even $v = 0$ costs $\\tfrac{1}{2}h\\nu$, since a motionless bond would violate $\\Delta x\\,\\Delta p \\geq \\hbar/2$. Consequences are real: zero-point energy DETRACTS from measured dissociation energies ($D_0 = D_e - \\tfrac{1}{2}h\\nu$), and isotope-dependent zero points drive kinetic isotope effects — D bonds break slower because they start deeper.",
      "vfy": "Difference audit: H–Cl versus D–Cl zero points differ by $\\tfrac{1}{2}h\\nu(1 - 0.717) \\approx 0.05\\,\\text{eV}$ — matching the measured bond-strength asymmetry."
     },
     {
      "id": "TF-AM-03-Q19",
      "sub": "mol-spectra",
      "concept": "band-head",
      "diff": "apex",
      "q": "Ro-vibrational bands of molecules like HCl form a band HEAD on the R-branch side because",
      "o": [
       "$B' \\lt B''$: the upper vibrational state rotates slightly slower, so R lines compress and turn around (the Fortrat parabola vertex)",
       "$B' \\gt B''$",
       "P-branch lines are forbidden beyond $J = 5$",
       "the dipole moment changes sign"
      ],
      "a": 0,
      "sol": "Vibrating longer stretches the average bond: $B_v = B_e - \\alpha_e(v + \\tfrac{1}{2})$ falls with $v$, so the excited ladder is squeezed. R-branch frequencies $\\tilde{\\nu}_0 + 2B' + (3B' - B'')J + (B' - B'')J^{2}$ curve BACKWARD since $B' - B'' \\lt 0$ — lines pile to a head (a local max in $J$) before returning. P branches march away headless: that one-sided brand identifies which state rotates slower.",
      "vfy": "Vertex audit: differentiating the Fortrat formula, the head sits at $J^* = -(3B' - B'')/[2(B' - B'')] \\gt 0$ — real and positive exactly when $B' \\lt B''$."
     },
     {
      "id": "TF-AM-03-Q20",
      "sub": "mol-spectra",
      "concept": "isotope-vibrational-shift",
      "diff": "apex",
      "q": "Replacing H by D in HCl ($\\mu$: $0.972 \\to 1.892\\,\\text{u}$) moves the fundamental from $2990\\,\\text{cm}^{-1}$ to about",
      "o": [
       "$4170\\,\\text{cm}^{-1}$",
       "$2140\\,\\text{cm}^{-1}$",
       "$2990\\,\\text{cm}^{-1}$ unchanged",
       "$1500\\,\\text{cm}^{-1}$"
      ],
      "a": 1,
      "sol": "$\\tilde{\\nu} \\propto 1/\\sqrt{\\mu}$ with the spring unchanged: $\\tilde{\\nu}_{DCl} = 2990\\sqrt{0.972/1.892} = 2990 \\times 0.717 \\approx 2140\\,\\text{cm}^{-1}$. That isotopic red-shift by $\\sqrt{2}$-scale factors is THE diagnostic for hydrogen participation in an IR band — mutate to deuterium and watch which peak runs: an isotope-label experiment in a single spectrum.",
      "vfy": "Mechanics audit: the force constant $k$ computed from BOTH isotopologues comes out identical ($\\sim 510\\,\\text{N/m}$) — same spring, different masses, exactly the model."
     },
     {
      "id": "TF-AM-03-Q21",
      "sub": "mol-spectra",
      "concept": "boltzmann-vib-pop",
      "diff": "apex",
      "q": "For HCl ($\\tilde{\\nu} = 2990\\,\\text{cm}^{-1}$) at $1500\\,\\text{K}$ the $v = 1$ population fraction is closest to (with $hc/k = 1.4388\\,\\text{cm\\,K}$)",
      "o": [
       "$0.06\\%$",
       "$5.7\\%$",
       "$37\\%$",
       "$51\\%$"
      ],
      "a": 1,
      "sol": "$N_1/(N_0 + N_1) \\approx e^{-hc\\tilde{\\nu}/kT} = e^{-1.4388 \\times 2990/1500} = e^{-2.867} = 0.057$ — five percent and climbing. Against the $5 \\times 10^{-7}$ cold fraction of TF-AM-03-Q12, a furnace glows hot bands a hundred thousand times stronger: flames advertise their temperature directly through vibrational demographics.",
      "vfy": "Exponent audit: at $T = 300$, the same formula recovers $e^{-14.4} = 5.6 \\times 10^{-7}$ — spanning eight decades of population over $5\\times$ temperature, the Boltzmann lever."
     },
     {
      "id": "TF-AM-03-Q22",
      "sub": "mol-spectra",
      "concept": "oxygen-missing-lines",
      "diff": "apex",
      "q": "In the rotational Raman spectrum of $^{16}O_2$ (nuclear spin zero) every OTHER rotational line is missing entirely — keeping only certain $J$ — because",
      "o": [
       "spin-zero bosonic nuclei impose a total-wavefunction symmetry that ERASES odd-$J$ or even-$J$ levels outright",
       "the instrument skips them",
       "oxygen has no anisotropy",
       "$O_2$ lacks electrons"
      ],
      "a": 0,
      "sol": "Exchanging two spin-0 bosons demands a totally symmetric wavefunction; with ground-state $O_2$ carrying antisymmetric electronic spatial parity, only ODD rotational $J$ towers survive — the even-$J$ levels simply do not exist. Compare $H_2$, where the same law only re-weights lines $3:1$ (TF-AM-02-Q21): nuclear spin zero DELETES, spin one-half only THINS.",
      "vfy": "Census audit: atmospheric oxygen bands indeed show half-line erasure in their Raman combs — one of the cleanest experimental proofs of quantum statistics under chemistry."
     },
     {
      "id": "TF-AM-03-Q23",
      "sub": "mol-spectra",
      "concept": "overtone-intensity",
      "diff": "apex",
      "q": "The first overtone ($\\Delta v = 2$) of a diatomic gains weak intensity, riding on anharmonicity, because",
      "o": [
       "anharmonicity mixes $v$ states, so the strictly forbidden harmonic $\\Delta v = 2$ matrix element no longer vanishes identically",
       "photons pair up cooperatively",
       "overtones bypass parity",
       "the overtone is always electric-quadrupole"
      ],
      "a": 0,
      "sol": "A perfect parabola kills all but adjacent transitions; real wells are asymmetric, so the true eigenstates are mixtures of harmonic ones — and the operator $\\mu(r)$ with its nonzero slope connects $v$ to $v + 2$ through the admixed pieces. Overtone strength scales with anharmonicity ($\\sim x_e^{2}$), typically 1–10% of the fundamental — near-IR overtone bands are anharmonicity made photographable.",
      "vfy": "Ratio audit: HCl overtones at $5668\\,\\text{cm}^{-1}$ measure about 1–2% of fundamental intensity, consistent with $x_e \\approx 0.017$ wavefunction mixing — the numbers meet."
     },
     {
      "id": "TF-AM-03-Q24",
      "sub": "mol-spectra",
      "concept": "vibration-rotation-alpha",
      "diff": "apex",
      "q": "Given $B_v = B_e - \\alpha_e(v + \\tfrac{1}{2})$ with HCl's $\\alpha_e = 0.30\\,\\text{cm}^{-1}$, the difference $B_0 - B_1$ equals",
      "o": [
       "$0.15\\,\\text{cm}^{-1}$",
       "$0.60\\,\\text{cm}^{-1}$",
       "$1.20\\,\\text{cm}^{-1}$",
       "$0.30\\,\\text{cm}^{-1}$"
      ],
      "a": 3,
      "sol": "$B_0 = B_e - \\alpha_e/2$ and $B_1 = B_e - 3\\alpha_e/2$, so the separation is exactly one $\\alpha_e = 0.30\\,\\text{cm}^{-1}$ — every added vibrational quantum deflates the rotational constant by the same stamp. Measure any two consecutive line spacings inside a ro-vib band to read this off: it is how $\\alpha_e$ — the rotation-vibration interaction constant — first gets catalogued.",
      "vfy": "Cumulative audit: across five vibrational levels the constant slims by $5\\alpha_e = 1.5\\,\\text{cm}^{-1}$, ~$7\\%$ of $B$ — a giant, measurable sag consistent with an expanding bond."
     },
     {
      "id": "TF-AM-03-Q25",
      "sub": "mol-spectra",
      "concept": "distortion-line-formula",
      "diff": "apex",
      "q": "With centrifugal distortion, the measured rotational transition frequencies obey",
      "o": [
       "$\\tilde{\\nu} = 2B(J+1) - 4D(J+1)^{3}$ — drifting short of the rigid prediction as $J^{3}$",
       "$\\tilde{\\nu} = 2B(J+1)^{2}$",
       "$\\tilde{\\nu} = BJ(J+1)$",
       "$\\tilde{\\nu} = 2B(J+1) + 4D(J+1)^{3}$ — drifting LONG"
      ],
      "a": 0,
      "sol": "Start from $E = BJ(J+1) - DJ^{2}(J+1)^{2}$ and difference $E_{J+1} - E_J$: the distortion term expands as $[(J+2)^{2}(J+1) - J^{2}(J+1)]D$-algebra into $4D(J+1)^{3}$. Hence $\\tilde{\\nu} = 2B(J+1) - 4D(J+1)^{3}$: exact for a non-rigid rotor. The minus sign and cube power are diagnostics — line spacings fall short progressively, and a fit in $B, D$ extracts both bond length AND bond stretchiness.",
      "vfy": "Difference audit: expanding $(J+1)^{2}[(J+2)^{2} - J^{2}]D$ gives $(4J + 4)(J+1)^{2}D = 4D(J+1)^{3}$ — algebra agrees with the quoted line formula."
     }
    ]
   },
   {
    "id": "TF-AM-04",
    "lane": "atomic",
    "stage": "T4",
    "title": "Molecular Spectra II — Raman, Electronic Bands, Photophysics & Laser Systems",
    "focus": [
     "mol-spectra",
     "laser"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-AM-04-Q01",
      "sub": "mol-spectra",
      "concept": "rayleigh-vs-raman",
      "diff": "seed",
      "q": "Rayleigh scattering and Raman scattering differ in that Raman photons are",
      "o": [
       "shifted in frequency by a rotational/vibrational quantum of the molecule, Rayleigh ones are not",
       "always more intense",
       "polarized randomly while Rayleigh are not",
       "produced only by solids"
      ],
      "a": 0,
      "sol": "Rayleigh is elastic — the molecule borrows and returns a photon unchanged; Raman is inelastic, the photon leaving a vibrational or rotational quantum behind (Stokes) or collecting one (anti-Stokes). About one scattering in $10^{7}$ is Raman, which is why it took C.V. Raman filtered sunlight and persistence to see it in 1928 — and why notch filters guard every Raman spectrometer's tender detector.",
      "vfy": "Shift audit: subtracting the Rayleigh line position from each satellite yields exactly the molecule's IR/microwave frequencies — Raman as a finned translation of dark spectra into visible light."
     },
     {
      "id": "TF-AM-04-Q02",
      "sub": "laser",
      "concept": "ruby-first-laser",
      "diff": "seed",
      "q": "The first laser ever operated (Maiman, 1960) used a ruby rod — chromium ions in alumina — emitting at",
      "o": [
       "$632.8\\,\\text{nm}$",
       "$1064\\,\\text{nm}$",
       "$694.3\\,\\text{nm}$",
       "$488\\,\\text{nm}$"
      ],
      "a": 2,
      "sol": "Ruby is $Cr^{3+}$:Al_2O_3, a three-level system pumped by a flashlamp into broad bands that dump fast onto the metastable $^{2}E$ shelf; the R1 line at $694.3\\,\\text{nm}$ (deep red) then bursts coherent. Maiman's strip of pink corundum beat every gas-tube favorite to the title — and its metastable-level trick (long spontaneous life, slow leak) became the standard laser-level shopping list.",
      "vfy": "History audit: He-Ne followed months later at the infrared $1.15\\,\\mu\\text{m}$ before its famous red; wavelength trivia tracks the order of invention correctly."
     },
     {
      "id": "TF-AM-04-Q03",
      "sub": "mol-spectra",
      "concept": "franck-condon",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"12\" y1=\"90\" x2=\"146\" y2=\"90\" stroke=\"#405060\"/><line x1=\"12\" y1=\"90\" x2=\"12\" y2=\"6\" stroke=\"#405060\"/><path d=\"M22 40 Q40 78 62 78 Q84 78 100 46\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><path d=\"M60 46 Q80 12 102 12 Q124 12 140 42\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.8\"/><line x1=\"62\" y1=\"74\" x2=\"102\" y2=\"24\" stroke=\"#e5534b\" stroke-width=\"1.8\"/><polygon points=\"98,24 104,22 103,28\" fill=\"#e5534b\"/><text x=\"104\" y=\"34\" fill=\"#e5534b\" font-size=\"7\">vertical</text><text x=\"24\" y=\"32\" fill=\"#6ea8fe\" font-size=\"7\">ground X</text><text x=\"120\" y=\"52\" fill=\"#d9a441\" font-size=\"7\">excited A</text><line x1=\"34\" y1=\"72\" x2=\"78\" y2=\"72\" stroke=\"#9db2c8\"/><line x1=\"38\" y1=\"62\" x2=\"76\" y2=\"62\" stroke=\"#9db2c8\"/><line x1=\"70\" y1=\"24\" x2=\"118\" y2=\"24\" stroke=\"#9db2c8\"/><line x1=\"74\" y1=\"33\" x2=\"114\" y2=\"33\" stroke=\"#9db2c8\"/><text x=\"80\" y=\"88\" fill=\"#9db2c8\" font-size=\"7\">r</text></svg>",
      "q": "The Franck–Condon principle, pictured as the vertical arrow between the wells, says electronic transitions in molecules",
      "o": [
       "wait for nuclei to reach their new equilibrium before absorbing",
       "occur so fast that nuclei stand still — the jump is VERTICAL at fixed $r$, landing on whatever vibrational level overlaps",
       "only happen between identical bond lengths",
       "require rotational angular momentum mismatch"
      ],
      "a": 1,
      "sol": "Photons negotiate in femtoseconds while nuclei amble picoseconds: during the jump the skeleton is effectively frozen, so the transition draws straight up on the potential diagram. The landing level is chosen by overlap of stationary vibrational wavefunctions — the ground-state inner turning point launches strongest into whichever upper ridge sits directly above. Band INTENSITIES are a snapshot of wavefunction overlap — that is the whole principle.",
      "vfy": "Classical audit: the Born-Oppenheimer mass ratio $m_e/M \\sim 10^{-4}$ is the frozen-nucleus claim dressed as a ratio — three-plus decades of speed separation."
     },
     {
      "id": "TF-AM-04-Q04",
      "sub": "laser",
      "concept": "coherence",
      "diff": "seed",
      "q": "A laser's two advertised kinds of coherence are",
      "o": [
       "temporal (one frequency, long phase memory — from narrow linewidth) and spatial (one wavefront across the beam)",
       "electrical and magnetic",
       "left and right circular",
       "near-field and far-field false colors"
      ],
      "a": 0,
      "sol": "Temporal coherence = how far along the beam phases stay correlated, $l_c \\approx c/\\Delta\\nu$: a $1\\,\\text{MHz}$-wide line remembers itself for ~$300\\,\\text{m}$. Spatial coherence = points ACROSS the beam wave in step, enabling diffraction-limited focus and collimation to lunar distances. Both spawn from stimulated cloning — interferometry, holography, and metrology buy exactly these two properties.",
      "vfy": "Contrast audit: a filament lamp holds nanometers of coherence length and zero across the filament — that is precisely why holograms cannot be shot with flashlights."
     },
     {
      "id": "TF-AM-04-Q05",
      "sub": "mol-spectra",
      "concept": "chromophore",
      "diff": "seed",
      "q": "In UV-Vis molecular absorption, the strongest bands typically belong to which transition type?",
      "o": [
       "$n \\to \\sigma^{*}$",
       "$\\sigma \\to \\sigma^{*}$",
       "$\\pi \\to \\pi^{*}$ of conjugated chromophores — large transition dipoles, allowed, intense",
       "$\\pi \\to \\sigma^{*}$"
      ],
      "a": 2,
      "sol": "$\\pi \\to \\pi^{*}$ promotions in conjugated systems run fully allowed with fat transition dipoles: molar absorptivities $10^{4}$–$10^{5}\\,\\text{L mol}^{-1}\\text{cm}^{-1}$, and extension of the conjugation pushes the color bathochromically — carotene's eleven double bonds are why carrots are orange. Lone-pair $\\to \\pi^{*}$ lines ride along weakly (often symmetry-suppressed), tagging carbonyls with their gentle $280\\,\\text{nm}$ blush.",
      "vfy": "Scale audit: dye laws of thumb give $\\lambda_{max} \\approx (2N + c)$ of hundreds of nm for $N$ conjugated bonds — longer chains, longer wavelength, direction verified."
     },
     {
      "id": "TF-AM-04-Q06",
      "sub": "laser",
      "concept": "diode-laser",
      "diff": "seed",
      "q": "Semiconductor (diode) lasers generate light where",
      "o": [
       "electron–hole pairs recombine across a direct bandgap in a forward-biased p–n junction",
       "thermal filaments glow in vacuum",
       "ions cascade in a gas discharge",
       "dye molecules fluoresce in solution"
      ],
      "a": 0,
      "sol": "Forward bias floods the junction with electrons and holes; their recombination energy exits as photons at the bandgap wavelength ($E_g \\approx hc/\\lambda$: GaAs-family red-IR, GaN violet-blue). Direct-gap materials recombine radiatively (momentum-free), which is why silicon — indirect gap — is a miserable laser and GaAs a trillion-dollar one. Double heterostructures then corral both carriers AND light for CW room-temperature work.",
      "vfy": "Gap audit: $\\lambda = 1240/E_g(\\text{eV})$ gives $840\\,\\text{nm}$ for GaAs at $1.42\\,\\text{eV}$ — the classic near-IR GaAs wavelength returned correctly."
     },
     {
      "id": "TF-AM-04-Q07",
      "sub": "mol-spectra",
      "concept": "raman-shift-wavelength",
      "diff": "standard",
      "q": "A Raman spectrometer pumps at $514.5\\,\\text{nm}$ ($19\\,436\\,\\text{cm}^{-1}$). The Stokes line of a $2990\\,\\text{cm}^{-1}$ vibrational mode appears near",
      "o": [
       "$514.5\\,\\text{nm}$",
       "$545\\,\\text{nm}$",
       "$608\\,\\text{nm}$",
       "$480\\,\\text{nm}$"
      ],
      "a": 2,
      "sol": "Stokes subtracts in WAVENUMBER: $19\\,436 - 2\\,990 = 16\\,446\\,\\text{cm}^{-1}$, i.e. $\\lambda = 10^{7}/16\\,446 \\approx 608\\,\\text{nm}$. The classic student trap is subtracting wavelengths — shifts live in frequency/wavenumber space. Anti-Stokes of the same mode would add: $22\\,426\\,\\text{cm}^{-1}$, about $446\\,\\text{nm}$, and far weaker by Boltzmann.",
      "vfy": "Backwards audit: $10^{7}/608 = 16\\,447\\,\\text{cm}^{-1}$; adding the shift back returns $19\\,437\\,\\text{cm}^{-1} \\approx$ the pump — arithmetic closes within rounding."
     },
     {
      "id": "TF-AM-04-Q08",
      "sub": "mol-spectra",
      "concept": "beer-lambert",
      "diff": "standard",
      "q": "Under the Beer–Lambert law, doubling a sample's path length changes TRANSMITTED intensity from $I_0/2$ to",
      "o": [
       "$I_0/4$",
       "$2I_0/3$",
       "$I_0/8$",
       "$I_0/\\sqrt{2}$"
      ],
      "a": 0,
      "sol": "Law: $I = I_0 \\cdot 10^{-\\varepsilon c l}$, exponential in path. If $l$ gave $I_0/2$ (one \"half-life length\"), then $2l$ compounds it: $(1/2)^{2} = I_0/4$. Absorbance $A = \\varepsilon c l$ is the linear scale — doubling $l$ doubles $A$ ($0.301 \\to 0.602$) while transmission multiplies; confusing the two accounts for half of all lab-notebook disasters.",
      "vfy": "Log audit: $A = 2 \\times 0.301 = 0.602$ maps to $10^{-0.602} = 0.25$ — coincidence-free closure with the squaring argument."
     },
     {
      "id": "TF-AM-04-Q09",
      "sub": "mol-spectra",
      "concept": "franck-condon-intensity",
      "diff": "standard",
      "q": "Within an electronic absorption band, the MOST intense vibronic member corresponds to the transition whose",
      "o": [
       "upper level has the highest $v'$",
       "wavelength is shortest",
       "lower and upper vibrational wavefunctions overlap best at the VERTICAL launch point (largest Franck–Condon factor $|\\\\langle v'|v''\\\\rangle|^{2}$)",
       "photon arrives polarized"
      ],
      "a": 2,
      "sol": "Intensity follows $|\\langle\\chi_{v'}|\\chi_{v''}\\rangle|^{2}$: launched vertically from the ground state's maximum (turning point), probability lands where the upper wavefunction peaks AT THE SAME $r$ — for shifted wells that is some $v' \\gt 0$, painting a long progression whose envelope apex marks the vertical point. The measured band shape thus directly reveals the excited-state bond-length change $\\Delta r_e$.",
      "vfy": "Limit audit: for $\\Delta r_e = 0$ (parallel wells), the $0 \\to 0$ line dominates and the progression dies instantly — the overlap principle in its purest geometry."
     },
     {
      "id": "TF-AM-04-Q10",
      "sub": "laser",
      "concept": "three-level-pumping",
      "diff": "standard",
      "q": "In the three-level ruby scheme the flashlamp drives ions into broad pump bands, which then",
      "o": [
       "lase immediately from the bands",
       "ionize out of the crystal",
       "emit the pump light backward",
       "decay RAPIDLY and non-radiatively onto the metastable $^{2}E$ shelf, whose long life lets population pile up against the ground state"
      ],
      "a": 3,
      "sol": "The $\\Delta E$ mismatch between bands and shelf is dumped as lattice phonons in $\\sim$nanoseconds, while $^{2}E \\to $ ground lives milliseconds — accumulation versus trickle, until the shelf outnumbers home. Three-level lasers must invert MORE THAN HALF the total population (the lasing lower level IS the ground state): the four-level design (Nd) dodges that tax, which is why it won the commercial war.",
      "vfy": "Population audit: inversion condition $N_2 \\gt N_1$ with $N_1$ the ground state needs pumping half the population up — the three-level energetic surcharge, made explicit."
     },
     {
      "id": "TF-AM-04-Q11",
      "sub": "laser",
      "concept": "nd-yag",
      "diff": "standard",
      "q": "The Nd:YAG workhorse laser radiates its fundamental at",
      "o": [
       "$632.8\\,\\text{nm}$",
       "$10.6\\,\\mu\\text{m}$",
       "$1064\\,\\text{nm}$ — neodymium's $^{4}F_{3/2} \\to {}^{4}I_{11/2}$ line inside the YAG host",
       "$355\\,\\text{nm}$ directly"
      ],
      "a": 2,
      "sol": "Nd$^{3+}$ doped into yttrium aluminum garnet lases four-level through $^{4}F_{3/2} \\to {}^{4}I_{11/2}$ at $1064\\,\\text{nm}$ — the near-IR workhorse of industry, surgery, and (frequency-doubled to $532\\,\\text{nm}$) every green pointer. The lower laser level empties thermally fast, so inversion is cheap; efficiency, power-scaling, and $Q$-switched monsters all flow from that one empty-lower-level convenience.",
      "vfy": "Division audit: $532 = 1064/2$ — the pointer green is exactly the second harmonic, an internal-consistency datum for the line position."
     },
     {
      "id": "TF-AM-04-Q12",
      "sub": "mol-spectra",
      "concept": "electronic-band-branches",
      "diff": "standard",
      "q": "Inside an electronic absorption band of a molecule, the fine structure sorted as P, Q, R branches comes from",
      "o": [
       "isotope mixtures",
       "nuclear spin flips",
       "pressure shifts",
       "rotational changes accompanying the vibronic jump: $\\Delta J = -1, 0, +1$ (Q present only when angular-momentum bookkeeping allows)"
      ],
      "a": 3,
      "sol": "The electronic+vibrational jump rides with rotational $\\Delta J$: P $(-1)$, R $(+1)$ always, and Q $(0)$ appears when neither state is a $\\Sigma_0$ (i.e., when the transition carries perpendicular character) — the three branches braid the electronic band's rich cloth. This is rotational spectroscopy riding an electronic carrier: the same $B$ values, dressed by two electronic states at once, and band heads again betray which state revs slower.",
      "vfy": "Cross-check audit: comparing the pure ro-vib branch pattern (TF-AM-02-Q24: Q ABSENT for $^{1}\\Sigma$) with an electronic $^{1}\\Pi \\leftarrow {}^{1}\\Sigma$ band — Q suddenly present — nails the angular-momentum rule."
     },
     {
      "id": "TF-AM-04-Q13",
      "sub": "laser",
      "concept": "coherence-length",
      "diff": "standard",
      "q": "A single-frequency laser with linewidth $\\Delta\\nu = 1\\,\\text{MHz}$ has a coherence length of roughly",
      "o": [
       "$3\\,\\text{mm}$",
       "$30\\,\\text{cm}$",
       "$300\\,\\text{m}$",
       "$30\\,\\text{km}$"
      ],
      "a": 2,
      "sol": "$l_c = c/\\Delta\\nu = 3 \\times 10^{8}/10^{6} = 300\\,\\text{m}$: two path segments within that range still interfere crisply. Scale-reading: narrowing a laser to $1\\,\\text{Hz}$ (stabilized metrology) stretches coherence to $300\\,\\text{million}$ meters, while a $1\\,\\text{THz}$-wide LED collapses to $300\\,\\mu\\text{m}$ — superluminescent OCT imaging rides exactly on that short end.",
      "vfy": "Time audit: $\\tau_c = 1/\\Delta\\nu = 1\\,\\mu\\text{s}$; $c\\tau_c = 300\\,\\text{m}$ — length and time versions of one number."
     },
     {
      "id": "TF-AM-04-Q14",
      "sub": "mol-spectra",
      "concept": "fluorescence-vs-phosphorescence",
      "diff": "standard",
      "q": "Fluorescence decays in nanoseconds while phosphorescence can persist for SECONDS, because phosphorescence",
      "o": [
       "uses higher photon energies",
       "returns from a TRIPLET state reached by intersystem crossing — the $T_1 \\to S_0$ emission is spin-forbidden and slow",
       "is amplified by mirrors",
       "occurs only at low pressure"
      ],
      "a": 1,
      "sol": "After prompt singlet fluorescence routes, some population leaks via intersystem crossing into the isoenergetic triplet $T_1$; radiative return demands a spin flip — spin-forbidden — so lifetimes balloon from nanosecond fluorescence to millisecond-to-second afterglow. Glow-in-the-dark toys are phosphors doing exactly this; triplet harvesting in OLEDs monetizes it at $10^{9}$ scale.",
      "vfy": "Fingerprint audit: cutting the excitation and watching the red afterglow decay single-exponentially over seconds — triplet bookkeeping made visible on a stopwatch."
     },
     {
      "id": "TF-AM-04-Q15",
      "sub": "laser",
      "concept": "q-switching",
      "diff": "standard",
      "q": "Q-switching a laser produces giant nanosecond pulses by",
      "o": [
       "pumping harder continuously",
       "widening the beam",
       "cooling the mirrors",
       "spoiling the cavity Q (blocking feedback) while inversion builds far above normal threshold, then restoring Q so the hoard dumps in one burst"
      ],
      "a": 3,
      "sol": "Threshold is $g_{th} \\propto$ mirror losses: with Q murdered, the medium charges to inversion densities no lasing cavity could sustain; restoring Q collapses threshold under the stored gain, and the population evacuates in a few round trips — megawatt-to-gigawatt pulses from tabletop hardware. Range-finders, tattoo removal, and LIBS spark spectrometers all spend these bursts.",
      "vfy": "Timescale audit: pulse width tracks $nL/c$ plus build-up — for $L = 30\\,\\text{cm}$, a few-nanosecond envelope matches observed Q-switched outputs directly."
     },
     {
      "id": "TF-AM-04-Q16",
      "sub": "mol-spectra",
      "concept": "jablonski",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"12\" y1=\"86\" x2=\"60\" y2=\"86\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"10\" y=\"92\" fill=\"#9db2c8\" font-size=\"6\">S0</text><line x1=\"12\" y1=\"46\" x2=\"60\" y2=\"46\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"10\" y=\"40\" fill=\"#9db2c8\" font-size=\"6\">S1</text><line x1=\"100\" y1=\"52\" x2=\"140\" y2=\"52\" stroke=\"#405060\" stroke-width=\"1.6\"/><text x=\"100\" y=\"46\" fill=\"#9db2c8\" font-size=\"6\">T1</text><line x1=\"30\" y1=\"84\" x2=\"30\" y2=\"48\" stroke=\"#d9a441\" stroke-width=\"1.7\"/><polygon points=\"27,52 33,52 30,46\" fill=\"#d9a441\"/><text x=\"20\" y=\"68\" fill=\"#d9a441\" font-size=\"6\">abs</text><line x1=\"48\" y1=\"48\" x2=\"48\" y2=\"84\" stroke=\"#6ea8fe\" stroke-width=\"1.7\"/><text x=\"50\" y=\"68\" fill=\"#6ea8fe\" font-size=\"6\">fluor</text><path d=\"M60 46 Q78 44 98 50\" fill=\"none\" stroke=\"#9db2c8\" stroke-width=\"1.4\" stroke-dasharray=\"3 3\"/><text x=\"66\" y=\"38\" fill=\"#9db2c8\" font-size=\"6\">ISC</text><line x1=\"118\" y1=\"54\" x2=\"118\" y2=\"84\" stroke=\"#e5534b\" stroke-width=\"1.7\"/><line x1=\"118\" y1=\"84\" x2=\"60\" y2=\"86\" stroke=\"#e5534b\" stroke-width=\"1.4\" stroke-dasharray=\"2 2\"/><text x=\"120\" y=\"70\" fill=\"#e5534b\" font-size=\"6\">phos</text></svg>",
      "q": "In the Jablonski diagram, the dashed S1→T1 crossover labeled ISC is",
      "o": [
       "another absorption step",
       "internal conversion within the singlet manifold",
       "the laser transition",
       "intersystem crossing — a spin-flip hop from singlet to triplet, the doorway to phosphorescence"
      ],
      "a": 3,
      "sol": "Intersystem crossing trades spin multiplicity through spin-orbit coupling: S1's excitation dives sideways into the triplet system, bypassing fast fluorescence. Once parked on T1, radiative return is forbidden enough (ms–s) that triplets become photochemistry's busy reservoirs — energy transfer, singlet oxygen, phosphorescence, and reaction initiation all lease out of that metastable hangar.",
      "vfy": "Scheme audit: internal conversion (S2→S1, same spin) precedes ISC in the diagram — reading multiplet-conserving versus multiplet-crossing arrows sorts IC from ISC instantly."
     },
     {
      "id": "TF-AM-04-Q17",
      "sub": "laser",
      "concept": "mode-locking",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"10\" y1=\"76\" x2=\"146\" y2=\"76\" stroke=\"#405060\"/><path d=\"M18 76 Q24 30 30 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><path d=\"M48 76 Q54 38 60 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><path d=\"M78 76 Q84 34 90 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><path d=\"M108 76 Q114 42 120 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><path d=\"M138 76 Q142 52 146 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><text x=\"20\" y=\"20\" fill=\"#d9a441\" font-size=\"7\">phase-locked modes add up to pulses</text><line x1=\"10\" y1=\"88\" x2=\"146\" y2=\"88\" stroke=\"#405060\"/><text x=\"60\" y=\"96\" fill=\"#9db2c8\" font-size=\"6\">time</text></svg>",
      "q": "Mode-locking forces the laser's many longitudinal modes to oscillate with FIXED relative phases, converting their sum into",
      "o": [
       "a broader continuum",
       "steady CW output with lower noise",
       "a train of ultrashort pulses spaced by the round-trip time, each pulse width $\\sim$ inverse gain bandwidth",
       "random spiking"
      ],
      "a": 2,
      "sol": "Modes unlocked beat incoherently; lock their phases (saturable absorber or active modulator at the round-trip rate) and the Fourier sum piles all frequencies into sharp peaks every $T = 2L/c$ — pulses whose width is inverse total bandwidth: $\\Delta t \\approx 0.44/\\Delta\\nu_{gain}$. Ti:sapphire's terahertz-broad gain thus births femtosecond pulses, the time-resolution that opened femtochemistry and attosecond gates.",
      "vfy": "Count audit: $10^{5}$ locked modes at $500\\,\\text{MHz}$ spacing spanned coherently give $\\sim 10^{14}\\,\\text{Hz}$ effective bandwidth — ten-femtosecond-class pulses, as observed."
     },
     {
      "id": "TF-AM-04-Q18",
      "sub": "mol-spectra",
      "concept": "photoelectron-spectroscopy",
      "diff": "standard",
      "q": "In photoelectron spectroscopy, UV/X-ray photons eject electrons whose measured kinetic energy reads $E_{kin} = h\\nu - I$ — directly yielding",
      "o": [
       "bond lengths",
       "the orbital's ionization energy $I$ — a photoelectron band per occupied MO level",
       "vibrational force constants only",
       "the molecular weight"
      ],
      "a": 1,
      "sol": "Energy conservation is the whole instrument: monoenergetic photons in, kinetic energies out, and each filled molecular orbital writes one line at its own ionization energy ($21.2\\,\\text{eV}$ He-I lamp for valence shells). Vibrational fine structure ON each band even audits the ion's geometry change — Koopmans' theorem turns the spectrum into an MO energy diagram printed by the molecule itself.",
      "vfy": "Number audit: for N$_2$, He-I PES bands at $15.6, 16.7, 18.8\\,\\text{eV}$ map one-to-one onto the $\\sigma_g, \\pi_u, \\sigma_u$ valence orbitals — the diagram and the data agree line for line."
     },
     {
      "id": "TF-AM-04-Q19",
      "sub": "mol-spectra",
      "concept": "rydberg-series-ip",
      "diff": "apex",
      "q": "A molecule's Rydberg series converges to a limit whose energy directly yields",
      "o": [
       "the dissociation energy of the ground state",
       "the first ionization energy: term values fit $T_n = I - R/(n - \\delta)^{2}$, and $n \\to \\infty$ gives $I$",
       "the zero-point energy",
       "the electron affinity"
      ],
      "a": 1,
      "sol": "A Rydberg electron sees a point-like ionic core, so its energies mimic hydrogen's with a quantum defect $\\delta$: extrapolating the observed line series to $n = \\infty$ pins the ionization threshold — first molecular IPs (and appearance of each excited ionic state) were long measured exactly this way before photoelectron spectroscopy arrived. The series-limit method survives wherever sharp Rydberg structure outlives instrument resolution.",
      "vfy": "Fit audit: with $\\delta \\approx 1.2$ for ns-series of Na-like species, converging computed limits reproduce tabulated IPs — the working formula honestly fits."
     },
     {
      "id": "TF-AM-04-Q20",
      "sub": "laser",
      "concept": "pulse-bandwidth",
      "diff": "apex",
      "q": "A transform-limited $100\\,\\text{fs}$ pulse centered at $800\\,\\text{nm}$ must carry a spectral bandwidth of at least about",
      "o": [
       "$0.1\\,\\text{nm}$",
       "$9.4\\,\\text{nm}$",
       "$80\\,\\text{nm}$",
       "$1\\,\\mu\\text{m}$"
      ],
      "a": 1,
      "sol": "Time-bandwidth product: $\\Delta\\nu\\,\\Delta t \\approx 0.44$ (Gaussian), so $\\Delta\\nu \\geq 4.4\\,\\text{THz}$; converting, $\\Delta\\lambda = \\lambda^{2}\\Delta\\nu/c = (0.8\\,\\mu\\text{m})^{2} \\times 4.4 \\times 10^{12}/c \\approx 9.4\\,\\text{nm}$. Inverse-reading the same law: to build $10\\,\\text{fs}$ pulses you must shepherd $\\sim 100\\,\\text{nm}$ of spectrum phase-coherently — ultrafast engineering is bandwidth husbandry.",
      "vfy": "Scaling audit: bandwidth-to-duration ratio holds constant $0.44$: halving pulse duration doubles required nanometers — the observed Ti:sapphire spectra obey exactly."
     },
     {
      "id": "TF-AM-04-Q21",
      "sub": "mol-spectra",
      "concept": "resonance-raman",
      "diff": "apex",
      "q": "Resonance Raman scattering — exploding in intensity when the excitation laser is tuned INTO an electronic absorption band — enhances specifically the vibrational modes that",
      "o": [
       "are totally symmetric to the exclusion of all others",
       "are active along the chromophore's structural distortion — the modes whose motion couples to the electronic excitation",
       "have the lowest frequencies only",
       "are infrared-inactive only"
      ],
      "a": 1,
      "sol": "Franck-Condon logic again: the resonant electronic state distorts along particular normal coordinates, and exactly THOSE modes borrow the electronic transition's giant oscillator strength — enhancement factors $10^{3}$–$10^{6}$ painted selectively on coupled vibrations. Biologists exploit it: heme proteins answer resonance Raman with their iron-ligand modes ONLY, a single atom's report from a protein of thousands.",
      "vfy": "Selectivity audit: tuning the laser OFF the visible band collapses the heme-mode spectrum while solvated modes survive — the resonance criterion isolates the chromophore, as required."
     },
     {
      "id": "TF-AM-04-Q22",
      "sub": "laser",
      "concept": "single-frequency-etalon",
      "diff": "apex",
      "q": "To force a broadband laser into SINGLE-frequency (single longitudinal mode) operation, labs insert into the cavity",
      "o": [
       "a second gain tube",
       "an etalon — a tilted thin Fabry-Perot plate whose sparse transmission comb admits only one cavity mode under the gain curve",
       "a chopper wheel",
       "an absorber that blocks all modes"
      ],
      "a": 1,
      "sol": "The cavity comb ($c/2L$, hundreds of MHz) often hosts several modes; a tilted etalon adds its own much sparser passbands ($c/2nd\\cos\\theta$, angles tuned), and only the mode satisfying BOTH combs survives the loss election. Scanning the etalon angle then slides the single frequency smoothly — this is how ring dye lasers and Ti:sapphires deliver their advertised MHz-class single longitudinal modes.",
      "vfy": "Comb audit: with a $1\\,\\text{mm}$ glass etalon the free spectral range is $\\sim 100\\,\\text{GHz}$ — wider than typical dye gain windows, so one-and-only-one joint tooth can win."
     },
     {
      "id": "TF-AM-04-Q23",
      "sub": "mol-spectra",
      "concept": "lifetime-broadening",
      "diff": "apex",
      "q": "A spectral line broadened to a $\\Delta\\tilde{\\nu} = 1\\,\\text{cm}^{-1}$ width by rapid PREDISSOCIATION implies an excited-state lifetime of about",
      "o": [
       "$5.3\\,\\text{ps}$",
       "$53\\,\\text{ns}$",
       "$0.5\\,\\text{ms}$",
       "$5.3\\,\\text{fs}$"
      ],
      "a": 0,
      "sol": "Uncertainty bookkeeping: $\\tau \\approx 1/(2\\pi\\,\\Delta\\nu)$ with $\\Delta\\nu = c\\Delta\\tilde{\\nu} = 3 \\times 10^{10}\\,\\text{Hz}$: $\\tau = 1/(2\\pi \\times 3 \\times 10^{10}) = 5.3 \\times 10^{-12}\\,\\text{s}$. The line having no sharp edge IS the state dying: ro-vibronic structure smears or vanishes past a curve-crossing, and measured linewidths double as femtosecond dissociation stopwatches — no pump-probe needed.",
      "vfy": "Uncertainty audit: $\\Delta E \\cdot \\tau = \\hbar$: $1\\,\\text{cm}^{-1}$ is $2 \\times 10^{-4}\\,\\text{eV}$, and $\\hbar/\\Delta E = 5.3\\,\\text{ps}$ — the same clock from the energy side."
     },
     {
      "id": "TF-AM-04-Q24",
      "sub": "laser",
      "concept": "co2-laser",
      "diff": "apex",
      "q": "The $CO_2$ laser — industrial cutting's $10.6\\,\\mu\\text{m}$ workhorse — actually radiates on",
      "o": [
       "an electronic transition of $CO_2$ ions",
       "pure rotational lines",
       "vibration-rotation lines of the asymmetric stretch manifold — with $N_2$'s metastable vibration pumping the gas by near-resonant transfer",
       "nitrogen electronic bands"
      ],
      "a": 2,
      "sol": "The $10.6\\,\\mu\\text{m}$ beam exits between vibrational levels ($00^{0}1 \\to 10^{0}0$) dressed by rotational $J$ structure: a pure ro-vibrational laser. $N_2$ earns its mixture fraction because its first vibrational quantum collides energy into $CO_2$'s upper laser level efficiently (an echo of the He-Ne division of labor); helium then quenches the lower level. Quantum-cascade cousins now run the same principle in semiconductor band-structure form.",
      "vfy": "Wavenumber audit: $10.6\\,\\mu\\text{m} = 943\\,\\text{cm}^{-1}$, and the $CO_2$ asymmetric stretch sits at $2349\\,\\text{cm}^{-1}$ — the lasing pair is a difference of vibrational energies, exactly as claimed."
     },
     {
      "id": "TF-AM-04-Q25",
      "sub": "mol-spectra",
      "concept": "cavity-ringdown",
      "diff": "apex",
      "q": "A cavity ring-down spectrometer (1 m cavity, mirrors $R = 99.99\\%$) measures an absorption by timing the light's exponential decay — whose time constant is about",
      "o": [
       "$3.3\\,\\text{ns}$",
       "$33\\,\\mu\\text{s}$",
       "$3.3\\,\\text{ms}$",
       "$330\\,\\text{ns}$"
      ],
      "a": 1,
      "sol": "Each round trip loses a fraction $(1 - R)$ per mirror bounce: intensity decays with $\\tau = \\dfrac{L}{c(1 - R)} = \\dfrac{1}{3 \\times 10^{8} \\times 10^{-4}} = 33\\,\\mu\\text{s}$ — kilometres of effective path inside a meter box. Gas stuffed into the cavity eats photons on top of mirror loss, shortening $\\tau$ measurably: absorptions of parts per billion are routine, which is why CRDS sniffs methane leaks and breath biomarkers.",
      "vfy": "Path audit: $c\\tau = 10\\,\\text{km}$ of accumulated travel — matching the advertised ten-thousand-pass effective path, precisely the point of the technique."
     }
    ]
   },
   {
    "id": "TF-AM-05",
    "lane": "atomic",
    "stage": "T4",
    "title": "Lasers, Masers, Magnetic Resonance & Field Spectroscopy",
    "focus": [
     "laser",
     "nmr-esr",
     "mol-spectra"
    ],
    "minutes": 55,
    "problems": [
     {
      "id": "TF-AM-05-Q01",
      "sub": "nmr-esr",
      "concept": "larmor-resonance",
      "diff": "seed",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"20\" y1=\"80\" x2=\"140\" y2=\"80\" stroke=\"#405060\"/><line x1=\"20\" y1=\"80\" x2=\"20\" y2=\"12\" stroke=\"#405060\"/><line x1=\"24\" y1=\"74\" x2=\"136\" y2=\"52\" stroke=\"#6ea8fe\" stroke-width=\"1.8\"/><line x1=\"24\" y1=\"62\" x2=\"136\" y2=\"18\" stroke=\"#e5534b\" stroke-width=\"1.8\"/><text x=\"118\" y=\"48\" fill=\"#6ea8fe\" font-size=\"6\">ms=+1/2 (ground)</text><text x=\"104\" y=\"14\" fill=\"#e5534b\" font-size=\"6\">ms=-1/2 (excited)</text><text x=\"126\" y=\"94\" fill=\"#9db2c8\" font-size=\"7\">B0</text><text x=\"16\" y=\"10\" fill=\"#9db2c8\" font-size=\"7\">E</text><line x1=\"86\" y1=\"46\" x2=\"86\" y2=\"62\" stroke=\"#d9a441\" stroke-width=\"1.8\" stroke-dasharray=\"3 2\"/><text x=\"78\" y=\"72\" fill=\"#d9a441\" font-size=\"6\">h nu</text></svg>",
      "q": "NMR flips nuclear spins between the energy levels shown using an RF field whose frequency satisfies",
      "o": [
       "$\\nu = 2\\gamma B_0$",
       "$\\nu = \\gamma/(2\\pi B_0)$",
       "$\\nu = \\gamma B_0/(2\\pi)$ — the Larmor condition: photon energy $h\\nu$ matches the Zeeman gap $\\gamma\\hbar B_0$",
       "$\\nu = \\hbar/(2\\pi\\gamma B_0)$"
      ],
      "a": 2,
      "sol": "The nuclear Zeeman splitting is $\\Delta E = \\gamma\\hbar B_0$; resonance demands $h\\nu = \\Delta E$, i.e. $\\nu = \\gamma B_0/(2\\pi)$ — frequency strictly proportional to field. Protons (largest nuclear $\\gamma$) sing at $42.58\\,\\text{MHz}$ per tesla, and every other nucleus carries its own gyromagnetic passport — the periodic table read out in RF channels.",
      "vfy": "Ratio audit: since $\\gamma$ differs per nuclide, at one fixed field a probe must retune per nucleus ($^{1}$H $42.6$, $^{13}$C $10.7$, $^{31}$P $17.2\\,\\text{MHz/T}$) — observed exactly."
     },
     {
      "id": "TF-AM-05-Q02",
      "sub": "laser",
      "concept": "maser-history",
      "diff": "seed",
      "q": "The maser — laser's microwave parent, built by Townes's group in 1954 — first oscillated on an inversion line of",
      "o": [
       "ammonia, $NH_3$, near $24\\,\\text{GHz}$",
       "neon at $632.8\\,\\text{nm}$",
       "ruby at $694.3\\,\\text{nm}$",
       "hydrogen at $21\\,\\text{cm}$"
      ],
      "a": 0,
      "sol": "A state-selected beam of $NH_3$ entered a cavity hung on the molecule's $23.9\\,\\text{GHz}$ umbrella-inversion doublet: stimulated inversion-flips fed the cavity until oscillation — proof per saldo that stimulated emission could be engineering, six years before Maiman flashed ruby. Interstellar hydroxyl and water masers were later found blazing the SAME trick across parsecs of gas — nature built masers long before Townes.",
      "vfy": "Frequency audit: ammonia's inversion splitting is $2.4 \\times 10^{10}\\,\\text{Hz} \\approx 24\\,\\text{GHz}$ — microwave as promised, and the 1954 device quote matches."
     },
     {
      "id": "TF-AM-05-Q03",
      "sub": "nmr-esr",
      "concept": "chemical-shift",
      "diff": "seed",
      "q": "The chemical shift in $^{1}$H NMR — protons of a molecule resonating at slightly different frequencies — arises because",
      "o": [
       "nuclear charges differ atom to atom",
       "local electron clouds shield each site differently from $B_0$, shifting its Larmor frequency by parts per million",
       "the RF coil is inhomogeneous",
       "protons have different masses"
      ],
      "a": 1,
      "sol": "Circulating electrons screen each proton by a site-dependent $\\sigma B_0$: methyl, aromatic, and hydroxyl protons then tune apart by parts-per-million of the carrier frequency — reported as $\\delta$ in ppm against tetramethylsilane's zero. That ppm grammar is why a $500\\,\\text{MHz}$ and $800\\,\\text{MHz}$ spectrometer print THE SAME shift table: shifts are fractions, and chemistry lives in the fractions.",
      "vfy": "Calibration audit: ethanol shows triplets near $1.2$ and quartets near $3.7$ ppm plus an OH — regardless of field strength, the ppm row is machine-independent."
     },
     {
      "id": "TF-AM-05-Q04",
      "sub": "laser",
      "concept": "coherence-holography",
      "diff": "seed",
      "q": "Recording a hologram requires laser light rather than lamp light because interference between object and reference beams demands",
      "o": [
       "high peak power",
       "short wavelengths only",
       "infrared sensitivity",
       "long coherence length — phase memory over the metre-scale path difference"
      ],
      "a": 3,
      "sol": "A hologram is a frozen interference pattern: fringes between scene-light and reference span path mismatches of centimeters to meters, which resolves ONLY if the source stays phase-stable over that lag — $l_c \\gg$ path difference. A lamp's micrometer coherence dead-ends the experiment at the first beam splitter; the laser's long temporal and spatial coherence is the actual enabling technology (Gabor's 1948 idea sat unworkable until Leith–Upatnieks reignited it with the 1960s lasers).",
      "vfy": "Scale audit: $10\\,\\text{cm}$ object depth needs $l_c \\gt 20\\,\\text{cm}$: He-Ne ($\\Delta\\nu \\sim 1.5\\,\\text{GHz}$, $l_c \\sim 20\\,\\text{cm}$) barely suffices, and single-frequency units ($l_c \\sim$ km) glow — exactly the observed threshold."
     },
     {
      "id": "TF-AM-05-Q05",
      "sub": "mol-spectra",
      "concept": "dial-lidar",
      "diff": "seed",
      "q": "DIAL (differential absorption lidar) measures a pollutant gas column by firing two laser wavelengths that are",
      "o": [
       "one on a molecular absorption line and one just off it — the on/off return difference isolates the gas's path absorption",
       "one red and one blue for color balance",
       "both far from any line for background subtraction",
       "one polarized and one not"
      ],
      "a": 0,
      "sol": "Backscattered light returns range-resolved (time = height); the on-line beam is eaten by the target gas along the path while the off-line twin sees plain air — the log-ratio of the two returns converts directly into concentration profile via the absorption cross-section. Ozone layers, methane leaks, and water-vapor weather soundings all flow from one laser twiddled a wavenumber.",
      "vfy": "Bookkeeping audit: subtracting returns cancels the unknown aerosol background — common-mode rejection is precisely what \"differential\" buys."
     },
     {
      "id": "TF-AM-05-Q06",
      "sub": "nmr-esr",
      "concept": "fid-ft",
      "diff": "seed",
      "q": "After a $90^{\\circ}$ RF pulse, the NMR pickup coil records a decaying oscillating voltage (the free-induction decay), and the spectrum is obtained by",
      "o": [
       "averaging the DC level",
       "Fourier transforming the FID — the time record is literally the interference of all Larmor frequencies at once",
       "counting zero crossings by hand",
       "scanning the magnet field"
      ],
      "a": 1,
      "sol": "The pulse tips every site's magnetization into the transverse plane; each chemical environment then precesses at its own Larmor offset, and the coil voltage is their sum beating and relaxing. Fourier decomposition un-mixes the chord into single pitches — one peak per site. Ernst's FT trick (Nobel 1991) replaced slow field-sweeps with this multiplex record, cutting acquisition from hours to seconds.",
      "vfy": "Dimension audit: one time window $T$ long yields frequency resolution $1/T$ — longer acquisitions sharpen lines, exactly the observed FT trade."
     },
     {
      "id": "TF-AM-05-Q07",
      "sub": "nmr-esr",
      "concept": "larmor-compute",
      "diff": "standard",
      "q": "For protons ($\\gamma/2\\pi = 42.58\\,\\text{MHz/T}$) the resonance frequency in a $2.35\\,\\text{T}$ magnet is",
      "o": [],
      "a": [
       95,
       105
      ],
      "sol": "$\\nu = (\\gamma/2\\pi)B_0 = 42.58 \\times 2.35 = 100.07\\,\\text{MHz}$ — FM-band NMR. The same multiplication prices the big clinical machines: at $7\\,\\text{T}$ protons resonate near $300\\,\\text{MHz}$. Every spectrometer's name — \"$400$\", \"$600$\" — is simply its proton frequency at the magnet it hosts.",
      "vfy": "Inverse audit: $100/42.58 = 2.349\\,\\text{T}$: quoted field and quoted frequency regenerate each other to the advertised precision.",
      "t": "NAT",
      "unit": "MHz"
     },
     {
      "id": "TF-AM-05-Q08",
      "sub": "laser",
      "concept": "heterostructure",
      "diff": "standard",
      "q": "The double-heterostructure made CW room-temperature diode lasers possible by sandwiching a thin active layer between wider-bandgap cladding, which",
      "o": [
       "doubles the bandgap frequency",
       "confines BOTH the injected carriers (potential wells) and the optical mode (index guiding) into the same thin layer",
       "prevents any recombination",
       "cools the chip thermoelectrically"
      ],
      "a": 1,
      "sol": "The bandgap step is a fence for electrons and holes — they pile into the active slab where recombination is dense; meanwhile the refractive-index step makes the slab a WAVEGUIDE, so the light streaks the exact same region. Gain and photons finally cohabit: thresholds fell from pulsed-cryogenic to continuous tabletop. Kroemer and Alferov's Nobel citation is this one architectural insight.",
      "vfy": "Constraint audit: early homojunctions leaked carriers into thick neutral regions demanding kiloamp thresholds; heterostructure thresholds dropped two orders of magnitude — confinement, quantified."
     },
     {
      "id": "TF-AM-05-Q09",
      "sub": "mol-spectra",
      "concept": "doppler-width",
      "diff": "standard",
      "q": "The Doppler (inhomogeneous) width of a visible gas-phase absorption line at room temperature is of order",
      "o": [
       "$1\\,\\text{Hz}$",
       "$1\\,\\text{kHz}$",
       "$1\\,\\text{GHz}$",
       "$1\\,\\text{THz}$"
      ],
      "a": 2,
      "sol": "Thermal speed spreads the seen frequency as $\\Delta\\nu_D \\approx \\nu_0\\sqrt{(2kT\\ln 2)/(Mc^{2})}$: for $N_2$-mass molecules in the visible at $300\\,\\text{K}$, speeds $\\sim 500\\,\\text{m/s}$ against $c$ give $\\Delta\\nu/\\nu \\sim 10^{-6}$ — so $\\sim 10^{14.7}\\,\\text{Hz}$ lines broaden to GHz. Crossing the MHz floor requires Doppler-free tricks (saturated absorption, free beams, two-photon) — every precision spectrometer has made that journey.",
      "vfy": "Ballpark audit: $v_{th}/c = 500/3 \\times 10^{8} \\approx 1.7 \\times 10^{-6}$; multiplying a $500\\,\\text{THz}$ optical carrier lands $0.8\\,\\text{GHz}$ — the promised decade."
     },
     {
      "id": "TF-AM-05-Q10",
      "sub": "nmr-esr",
      "concept": "spin-echo",
      "diff": "standard",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"12\" y1=\"46\" x2=\"146\" y2=\"46\" stroke=\"#405060\"/><rect x=\"24\" y=\"30\" width=\"8\" height=\"16\" fill=\"#d9a441\"/><text x=\"20\" y=\"24\" fill=\"#d9a441\" font-size=\"6\">90x</text><rect x=\"78\" y=\"24\" width=\"8\" height=\"22\" fill=\"#e5534b\"/><text x=\"74\" y=\"18\" fill=\"#e5534b\" font-size=\"6\">180x</text><path d=\"M36 44 Q48 76 70 76\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\" stroke-dasharray=\"3 2\"/><path d=\"M88 74 Q104 78 120 60 Q126 54 130 48\" fill=\"none\" stroke=\"#6ea8fe\" stroke-width=\"1.6\"/><circle cx=\"124\" cy=\"56\" r=\"4\" fill=\"#6ea8fe\"/><text x=\"116\" y=\"42\" fill=\"#6ea8fe\" font-size=\"6\">echo</text><text x=\"58\" y=\"94\" fill=\"#9db2c8\" font-size=\"6\">90 at t=0, 180 at tau, echo at 2 tau</text></svg>",
      "q": "The Hahn spin echo (a $90^{\\circ}$ pulse, wait $\\tau$, a $180^{\\circ}$ pulse, wait $\\tau$ — sketched) refocuses the FREE-INDUCTION signal because",
      "o": [
       "the $180^{\\circ}$ pulse reverses the sign of the Hamiltonian",
       "the second pulse flips the spin packet, so spins that precessed FAST during the first $\\tau$ find themselves BEHIND and re-converge exactly at $2\\tau$ — undoing field inhomogeneity",
       "neighboring molecules swap spins",
       "the echo doubles the gyromagnetic ratio"
      ],
      "a": 1,
      "sol": "Static field spread makes spins fan apart in the rotating frame; the $180^{\\circ}$ mirror-flip makes laggards into leaders — an egalitarian footrace where the turnaround forces everyone back to the start line at $2\\tau$. Inhomogeneous dephasing ($T_2^{*}$) unwinds; only the irreversible, spin-spin part ($T_2$) is not refundable — so echo trains measure TRUE $T_2$ free of magnet blemishes.",
      "vfy": "Peaks audit: echo heights at $2\\tau, 4\\tau, \\ldots$ decay as $e^{-t/T_2}$ — a monoexponential fit returns $T_2$ directly, the standard clinical sequence."
     },
     {
      "id": "TF-AM-05-Q11",
      "sub": "laser",
      "concept": "argon-ion",
      "diff": "standard",
      "q": "The argon-ion laser's strongest visible lines lie in the",
      "o": [
       "blue-green: $488.0$ and $514.5\\,\\text{nm}$",
       "deep red: $694\\,\\text{nm}$",
       "near-IR: $1.06\\,\\mu\\text{m}$",
       "far-UV: $157\\,\\text{nm}$ only"
      ],
      "a": 0,
      "sol": "Singly and doubly ionized argon plasmas radiate from excited ionic terms, with the blue-green pair $488.0/514.5\\,\\text{nm}$ dominating — the workhorse white-light-era graphics and confocal-microscopy pumps. The cruel trade: ionizing argon THEN exciting the ions devours wall-plug efficiency ($\\sim 0.01\\%$ class), which is why diode arrays and DPSS greens muscled in — the ion laser sold photons dearly.",
      "vfy": "Energy audit: creating Ar$^{+}$ costs $15.8\\,\\text{eV}$ and exciting to the upper laser level another $\\sim 20\\,\\text{eV}$ — about $35\\,\\text{eV}$ invested per $2.5\\,\\text{eV}$ photon, consistent with the dismal efficiency drumbeat."
     },
     {
      "id": "TF-AM-05-Q12",
      "sub": "laser",
      "concept": "cesium-clock",
      "diff": "standard",
      "q": "The SI second is defined via the ground-state hyperfine frequency of cesium-133, fixed at exactly",
      "o": [
       "$1.420\\,\\text{GHz}$",
       "$100\\,\\text{MHz}$",
       "$5.14\\,\\text{GHz}$",
       "$9\\,192\\,631\\,770\\,\\text{Hz}$"
      ],
      "a": 3,
      "sol": "By definition the $^{133}$Cs ground $F = 3 \\leftrightarrow F = 4$ hyperfine transition oscillates $9\\,192\\,631\\,770$ times per second — optically-pumped fountain clocks interrogate it with laser-cooled atoms tossed through a microwave cavity, realizing the second to $10^{-16}$. Laser cooling + atomic fountain + Ramsey interrogation is the modern time machine: every GPS fix banks on its accuracy.",
      "vfy": "Cross-hold audit: hydrogen's 21-cm hyperfine at $1.42\\,\\text{GHz}$ (TF-AM-01-Q05) is a DIFFERENT atom's line — cesium was chosen for stability, and its fixed integer is definitional, not measured."
     },
     {
      "id": "TF-AM-05-Q13",
      "sub": "nmr-esr",
      "concept": "relaxation-times",
      "diff": "standard",
      "q": "In NMR the longitudinal relaxation time $T_1$ (recovery of $M_z$ toward its Boltzmann value) necessarily obeys which relation with the transverse time $T_2$?",
      "o": [
       "$T_2 \\leq T_1$ always — transverse coherence can't outlive the population recovery that feeds it",
       "$T_2 = 2T_1$ universally",
       "$T_2 \\gg T_1$ normally",
       "$T_1 = T_2$ exactly"
      ],
      "a": 0,
      "sol": "$T_2$ times out BOTH the spin-lattice decay that drains the coherent population AND pure dephasing that merely scrambles phases: $1/T_2 = 1/(2T_1) + 1/T_2'$ with $T_2' \\gt 0$, forcing $T_2 \\leq T_1$, equality only when dephasing is frozen out. Solids sprint at $T_2 \\sim \\mu\\text{s}$ under $T_1 \\sim$ seconds; liquids approach equality — the ratio is a molecular-motion thermometer.",
      "vfy": "Formula audit: substituting $T_2' = T_1$ yields $T_2 = (2/3)T_1 \\lt T_1$ — the inequality survives any legal $T_2'$, as the relation demands."
     },
     {
      "id": "TF-AM-05-Q14",
      "sub": "laser",
      "concept": "dye-laser",
      "diff": "standard",
      "q": "A dye laser (rhodamine 6G in solution) owes its unique selling point to the dye's",
      "o": [
       "broad fluorescent gain profile — one dye is continuously TUNABLE over tens of nanometers",
       "$10^{-18}$ frequency stability",
       "narrow single line like a gas",
       "crystal hardness"
      ],
      "a": 0,
      "sol": "The dye's manifold of rotational-vibrational sublevels smears its $S_1 \\to S_0$ emission into tens of nanometers of broadband fluorescence: an intracavity grating etalon then picks the frequency anywhere within it — R6G tunes roughly $570$–$650\\,\\text{nm}$. Before Ti:sapphire arrived (1986+), dye rings were THE tunable lasers of high-resolution spectroscopy; every sodium-D resonance experiment of that era ran on rhodamine.",
      "vfy": "Range audit: a single dye covers $\\sim 10\\%$ of visible spectrum, stacks of six dyes span $400$–$1000\\,\\text{nm}$ — tunability bottled in a molecular lifetime, confirmed in catalogs."
     },
     {
      "id": "TF-AM-05-Q15",
      "sub": "mol-spectra",
      "concept": "qcl-fingerprint",
      "diff": "standard",
      "q": "Quantum cascade lasers opened the mid-infrared \"molecular fingerprint\" region ($3$–$12\\,\\mu\\text{m}$) because their emission wavelength is set by",
      "o": [
       "the material bandgap alone",
       "engineered quantum-well layer thicknesses — subband spacings are designed, not elemental",
       "gas pressure tuning",
       "the Bragg stack period"
      ],
      "a": 1,
      "sol": "Conduction electrons staircase down a designed sequence of quantum wells, emitting a photon per step: the transition energy is pure band-structure engineering, decoupled from any element's gap — one material family (InGaAs/InAlAs) then covers $3$–$25\\,\\mu\\text{m}$ at will. That is precisely where fundamental vibrations blaze (C–H stretches, N–O bends), so QCL-based breath analyzers and smokestack monitors arrived the day the technology matured.",
      "vfy": "Design audit: published QCL families trace $\\lambda$ versus well thickness monotonically across decades — the tuning-by-thickness claim printed in data."
     },
     {
      "id": "TF-AM-05-Q16",
      "sub": "mol-spectra",
      "concept": "ceas",
      "diff": "standard",
      "q": "Cavity-enhanced absorption (CEAS/ring-down family) reaches parts-per-billion sensitivity inside a one-meter cell because",
      "o": [
       "the sample fluoresces brightly",
       "high-finesse mirrors make photons pass the sample $\\sim 10^{4}$ times, folding many kilometers of path into a tabletop",
       "the lasers are extremely powerful",
       "detectors are cooled"
      ],
      "a": 1,
      "sol": "With $R = 99.99\\%$ mirrors a photon rattle-bounces an effective path $L/(1-R) \\sim 10\\,\\text{km}$: every pass multiplies Beer–Lambert odds, converting a per-meter whisper of absorption into a grossly measurable lifetime change (ring-down) or transmission deficit (CEAS). All of trace-gas atmospheric chemistry — isotopologues of $CO_2$, methane point sources — rides this mirror-based compound interest.",
      "vfy": "Arithmetic audit: $(1-R) = 10^{-4}$ gives $10^{4}$ passes of $1\\,\\text{m}$ — the advertised kilometre-scale folding, reproduction closed."
     },
     {
      "id": "TF-AM-05-Q17",
      "sub": "laser",
      "concept": "excimer",
      "diff": "standard",
      "q": "Excimer lasers (ArF at $193\\,\\text{nm}$, KrF at $248\\,\\text{nm}$) power deep-UV photolithography and eye surgery with photons from",
      "o": [
       "heated filaments",
       "Sodium vapor",
       "Nitrogen vibrational levels",
       "excited dimers/complexes (ArF*, KrF*) that exist only in the excited state, so the emitting population is automatically inverted over the REPULSIVE ground state"
      ],
      "a": 3,
      "sol": "The excimer (excited dimer) has a bound upper state but dissociative ground: any formed ArF* radiates and instantly falls apart, so the lower laser level is perpetually empty — textbook-perfect inversion built into the chemistry. Energetic $193\\,\\text{nm}$ photons then write nano-circuit features and reshape corneas micron by micron, ablation cold enough not to collateral-cook the surrounding tissue.",
      "vfy": "Inversion audit: ground-state ArF dissociates in femtoseconds, so $N_{lower} \\approx 0$ by construction — the auto-inversion claim holds against any pump class."
     },
     {
      "id": "TF-AM-05-Q18",
      "sub": "laser",
      "concept": "frequency-doubling",
      "diff": "standard",
      "q": "A green $532\\,\\text{nm}$ laser pointer contains an infrared Nd:YAG/YVO chip plus a KTP crystal performing",
      "o": [
       "optical rectification",
       "two-photon absorption",
       "$\\chi^{(2)}$ second-harmonic generation: two $1064\\,\\text{nm}$ photons fuse into one $532\\,\\text{nm}$ photon inside the nonlinear lattice",
       "stimulated Raman shifting"
      ],
      "a": 2,
      "sol": "In a non-centrosymmetric crystal driven hard, polarization responds nonlinearly: the second-order term radiates at doubled frequency. Phase matching (birefringence steering so fundamental and harmonic ride in step) makes conversion from milli-watts of guided $1064$ efficient — the pointer's green is actually frequency-arithmetic $1064/2$ performed inside a crystal a millimeter long. The filter glass removes the invisible pump before it ever ships.",
      "vfy": "Photon audit: energy ledger $2 \\times hc/1064 = hc/532$ closes exactly; momentum ledger is what phase matching balances, completing both conservation laws."
     },
     {
      "id": "TF-AM-05-Q19",
      "sub": "laser",
      "concept": "tisapphire-fs",
      "diff": "apex",
      "q": "Ti:sapphire is the default femtosecond oscillator medium and Kerr-lens mode-locking exploits the fact that its",
      "o": [
       "Kerr nonlinearity lets intense intra-cavity light self-focus into a preferentially-open aperture — short spikes transmissively outcompete CW light",
       "gain window is the narrowest known",
       "crystal is a perfect conductor",
       "emission sits at $10.6\\,\\mu\\text{m}$"
      ],
      "a": 0,
      "sol": "The intensity-dependent index $n = n_0 + n_2 I$ self-focuses the beam when it gets briefly intense; with an aperture (or the gain itself) placed right, the pulsed state suffers less loss than CW — the cavity CHOOSES pulses. Wrapped around $Ti^{3+}$ sapphire's enormous $650$–$1100\\,\\text{nm}$ gain, Kerr-lens mode-locking converts that span directly into few-cycle femtosecond bursts: the fastest strobe lights physics owns.",
      "vfy": "Bandwidth audit: a $5\\,\\text{fs}$ pulse needs $\\Delta\\lambda \\approx 300\\,\\text{nm}$ at $800\\,\\text{nm}$ — the quoted gain span supplies it with margin, exactly the link mode-locking forges."
     },
     {
      "id": "TF-AM-05-Q20",
      "sub": "laser",
      "concept": "frequency-comb",
      "diff": "apex",
      "fig": "<svg viewBox=\"0 0 150 100\" xmlns=\"http://www.w3.org/2000/svg\"><line x1=\"12\" y1=\"80\" x2=\"146\" y2=\"80\" stroke=\"#405060\"/><line x1=\"12\" y1=\"80\" x2=\"12\" y2=\"14\" stroke=\"#405060\"/><path d=\"M16 78 Q60 30 96 38 Q120 44 142 52\" fill=\"none\" stroke=\"#d9a441\" stroke-width=\"1.4\"/><line x1=\"26\" y1=\"80\" x2=\"26\" y2=\"56\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"40\" y1=\"80\" x2=\"40\" y2=\"46\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"54\" y1=\"80\" x2=\"54\" y2=\"38\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"68\" y1=\"80\" x2=\"68\" y2=\"33\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"82\" y1=\"80\" x2=\"82\" y2=\"33\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"96\" y1=\"80\" x2=\"96\" y2=\"36\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"110\" y1=\"80\" x2=\"110\" y2=\"42\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><line x1=\"124\" y1=\"80\" x2=\"124\" y2=\"48\" stroke=\"#6ea8fe\" stroke-width=\"1.4\"/><text x=\"44\" y=\"20\" fill=\"#9db2c8\" font-size=\"6\">teeth: fceo + n frep</text><text x=\"90\" y=\"94\" fill=\"#9db2c8\" font-size=\"7\">frequency</text></svg>",
      "q": "A frequency comb (sketched) locks an ultrafast laser's output into millions of equidistant teeth at $\\nu_n = f_{ceo} + n f_{rep}$; its metrological revolution is that it",
      "o": [
       "doubles laser power",
       "directly counts OPTICAL frequencies against a microwave clock by spanning an octave — bridging $10^{15}$ to $10^{10}\\,\\text{Hz}$ in one ruler",
       "shortens all pulses",
       "eliminates quantum noise"
      ],
      "a": 1,
      "sol": "With an octave-spanned comb self-referenced, $f_{ceo}$ is measured and locked: every tooth's frequency is then an exact microwave-derived number, so an optical transition reads against the cesium definition without the abandoned chain of intermediate standards. Hall and Hänsch shared the 2005 Nobel for exactly this zipper — one set of teeth now calibrates clocks to $10^{-18}$, tests fundamental-constant drift, and calls exoplanets out of stellar wobbles.",
      "vfy": "Span audit: $2^n$ octaves: $10^{15}/10^{10} = 10^{5}$ — no chain beats an integer ruler: comb tooth $n$ carries absolute precision because $f_{rep}$ and $f_{ceo}$ are radio-referenced."
     },
     {
      "id": "TF-AM-05-Q21",
      "sub": "mol-spectra",
      "concept": "two-photon-doppler-free",
      "diff": "apex",
      "q": "Two-photon Doppler-free spectroscopy (Schawlow's counter-propagating trick) sees sub-natural-linewidth resolution because two photons arriving from OPPOSITE directions",
      "o": [
       "have Doppler shifts that cancel: $\\Delta\\nu_1 + \\Delta\\nu_2 = 0$ for every velocity class, so ALL molecules absorb identically regardless of motion",
       "cancel each other's amplitudes",
       "double the linewidth",
       "require relativistic beams"
      ],
      "a": 0,
      "sol": "A molecule with velocity $v$ sees the two beams shifted oppositely ($\\pm kv$); absorbing one photon from EACH sums their detunings to zero for every $v$ — first-order Doppler annihilated for the whole ensemble at once, no velocity selection required. Hydrogen's $1S \\to 2S$ — lifetime-limited at $5\\,\\text{Hz}$-class width — became measurable through exactly this door, anchoring the Rydberg constant at the heart of precision metrology.",
      "vfy": "Residual audit: second-order Doppler ($v^{2}$) survives as a tiny red shift — the scheme's named limitation, matching the order analysis completely."
     },
     {
      "id": "TF-AM-05-Q22",
      "sub": "mol-spectra",
      "concept": "lamb-dip",
      "diff": "apex",
      "q": "Saturated-absorption spectroscopy burns a narrow \"Lamb dip\" at line center when pump and probe address the SAME gas because",
      "o": [
       "the probe is color-shifted",
       "only molecules with zero axial velocity are resonant with BOTH beams; the pump bleaches that class, transmitting more probe exactly at the unshifted frequency",
       "the pump heats the gas uniformly",
       "cross-beam interference nodes appear"
      ],
      "a": 1,
      "sol": "Counter-propagating beams share resonance only for the $v_z = 0$ class. The strong pump saturates (empties the ground state of) that class, and the weak probe — crossing the dip in its own Doppler profile — finds fewer absorbers precisely at rest detuning zero: a spike of transparency a natural-linewidth wide. Laser frequency standards (iodine-locked He-Ne) and the Rb-locking of every AMO lab all survive on this pinpoint.",
      "vfy": "Width audit: observed dips run MHz-narrow against GHz Doppler envelopes — a $10^{3}$ resolution gain matching the velocity-class argument."
     },
     {
      "id": "TF-AM-05-Q23",
      "sub": "mol-spectra",
      "concept": "ism-molecules",
      "diff": "apex",
      "q": "The interstellar inventory of known molecules ($CO$, $HCN$, cyanopolyynes like $HC_{11}N$) was assembled overwhelmingly through detections in the",
      "o": [
       "gamma-ray window",
       "optical absorption band",
       "radio/mm-wave rotational lines — cold clouds talk in pure rotation, and each molecule owns a unique ladder fingerprint",
       "X-ray continuum"
      ],
      "a": 2,
      "sol": "Cold molecular gas ($10$–$100\\,\\text{K}$) populates only rotation, so its rotational combs — $CO$'s $115\\,\\text{GHz}$, $HCN$'s $88.6\\,\\text{GHz}$, the cyanopolyyne ladders of TMC-1 — blaze in radio/mm astronomy as unambiguous fingerprints plus Doppler velocities. Over two hundred species found this way founded astrochemistry; optical bands freeze out completely at cloud temperatures, leaving rotation the only messenger.",
      "vfy": "Energy audit: at $20\\,\\text{K}$, $kT/hc \\approx 14\\,\\text{cm}^{-1}$ floods rotational but starves vibrational ($\\sim 3000\\,\\text{cm}^{-1}$) levels by $e^{-200}$ — the channel-selection claim, checked."
     },
     {
      "id": "TF-AM-05-Q24",
      "sub": "nmr-esr",
      "concept": "c13-frequency",
      "diff": "apex",
      "q": "In the same $2.35\\,\\text{T}$ magnet where protons resonate at $100\\,\\text{MHz}$, carbon-13 ($\\gamma/2\\pi = 10.7\\,\\text{MHz/T}$) resonates at about",
      "o": [
       "$400\\,\\text{MHz}$",
       "$100\\,\\text{MHz}$ also",
       "$5\\,\\text{MHz}$",
       "$25\\,\\text{MHz}$ — one quarter of the proton frequency"
      ],
      "a": 3,
      "sol": "Resonance is linear in $\\gamma$: $10.7 \\times 2.35 = 25.1\\,\\text{MHz}$. The quarter-frequency reflects $\\gamma$ quartering; combined with $1.1\\%$ natural abundance this makes $^{13}$C spectra $\\sim 6000$ times less sensitive — the reason $^{13}$C NMR arrives in scans, not shots. Chemical-shift spread (200 ppm wide, 10x the proton window) compensates: carbon NMR is the organic chemist's cleanest structural skyline.",
      "vfy": "Sensitivity audit: sensitivity $\\propto \\gamma^{3} \\times$ abundance: $(1/4)^{3} \\times 0.011 \\approx 1.7 \\times 10^{-4}$ — the six-thousand-fold claim serial-numbered."
     },
     {
      "id": "TF-AM-05-Q25",
      "sub": "mol-spectra",
      "concept": "supersonic-jet",
      "diff": "apex",
      "q": "Supersonic-jet spectroscopy simplifies dense molecular spectra by expansion into vacuum, which",
      "o": [
       "ionizes all impurities",
       "adds Doppler shifts",
       "cools internal degrees to single-digit kelvin: only a few $J$ and $v = 0$ survive, collapsing congestion (hence clear electronic bands)",
       "accelerates molecules to $keV$"
      ],
      "a": 2,
      "sol": "Isentropic expansion trades enthalpy for bulk speed: rotational/translational temperatures crash below $5\\,\\text{K}$ while $v = 0$ wins vibrationally. Populations collapse onto a handful of levels, so every band's rotational huddle sharpens — congested laser dyes and biomolecules like tryptophan yield textbook-clean mass-resolved spectra, and van der Waals complexes form for the asking (Zewail's femtochemistry began in such beams).",
      "vfy": "Population audit: at $5\\,\\text{K}$ with $B \\sim 1\\,\\text{cm}^{-1}$, states beyond $J \\approx 3$ drain below $1\\%$ — the spectrum prunes itself, as the cooling argument requires."
     }
    ]
   },
   {
    "id": "TF-AM-A1",
    "lane": "atomic",
    "title": "APEX FORGE I - Term Symbols, Selection Rules, Anharmonicity & Resonance",
    "focus": [
     "coupling-terms",
     "fine-hyperfine",
     "laser",
     "mol-spectra",
     "nmr-esr",
     "selection-rules"
    ],
    "minutes": 40,
    "maxScore": 60,
    "tier": "forge",
    "problems": [
     {
      "id": "TF-AM-A1-Q01",
      "sub": "coupling-terms",
      "concept": "p2-term-symbols-hund",
      "diff": "forge",
      "q": "For the ground configuration $np^{2}$ (as in carbon), the Pauli-allowed terms are ${}^{1}S$, ${}^{1}D$ and ${}^{3}P$. Hund's rules place the ground state at",
      "o": [
       "${}^{3}P_{2}$",
       "${}^{1}S_{0}$",
       "${}^{1}D_{2}$",
       "${}^{3}P_{0}$"
      ],
      "a": 3,
      "sol": "Hund's first rule selects maximum spin multiplicity, which picks ${}^{3}P$ over the two singlets. The second rule selects maximum $L$ among terms of that multiplicity, but ${}^{3}P$ is the only triplet here, so it is unopposed. The third rule fixes $J$: for a shell LESS than half filled the lowest $J$ lies lowest, and $p^{2}$ holds two electrons in a shell of capacity six, so $J_{\\min}=\\left|L-S\\right|=0$ and the ground state is ${}^{3}P_{0}$. Option A is the trap, taking the HIGHEST $J$ of the correct term; that would be right for a MORE than half-filled shell such as oxygen's $p^{4}$, whose ground state is indeed ${}^{3}P_{2}$. The reversal happens because a more-than-half-filled shell is better described by holes, which reverse the sign of the spin-orbit coupling constant. A useful consistency check is the microstate count: the three terms carry $1+5+9=15$ states, exactly $\\binom{6}{2}=15$, confirming that no Pauli-allowed combination has been missed and that the excluded terms such as ${}^{3}D$ are genuinely forbidden.",
      "vfy": "p^2 terms 1S,1D,3P; degeneracies 1+5+9 = 15 = C(6,2). Hund: max S -> 3P; less than half filled -> J = |L-S| = 0 -> 3P0. Oxygen p^4 (more than half) -> 3P2."
     },
     {
      "id": "TF-AM-A1-Q02",
      "sub": "fine-hyperfine",
      "concept": "hydrogen-fine-structure-scale",
      "diff": "forge",
      "q": "In hydrogen, the fine-structure splitting of a level scales with principal quantum number and with nuclear charge as",
      "o": [
       "$Z^{2}/n^{2}$",
       "$Z^{4}/n^{3}$",
       "$Z^{2}/n^{3}$",
       "$Z^{4}/n^{2}$"
      ],
      "a": 1,
      "sol": "The fine-structure correction is of order $\\alpha^{2}$ relative to the gross structure, and carrying the $Z$ and $n$ dependence through gives $\\Delta E_{\\mathrm{fs}}\\propto\\dfrac{Z^{4}\\alpha^{2}}{n^{3}}\\,\\mathrm{Ry}$. The $Z^{4}$ makes fine structure a dramatically larger effect in heavy hydrogen-like ions, which is why it is barely visible in hydrogen but dominant in highly charged ions, and the $n^{-3}$ makes it collapse rapidly for excited states. Option A is the trap: $Z^{2}/n^{2}$ is the scaling of the GROSS structure, the Bohr energy itself, and it is what a candidate reproduces who recalls the hydrogenic energy formula rather than its relativistic correction. For hydrogen the numbers are worth carrying: the $n=2$ splitting between $2P_{3/2}$ and $2P_{1/2}$ is $4.5\\times10^{-5}\\,\\mathrm{eV}$, about $10\\,969\\,\\mathrm{MHz}$ or $0.365\\,\\mathrm{cm^{-1}}$. It should not be confused with the Lamb shift, a QED effect of $1057\\,\\mathrm{MHz}$ that separates $2S_{1/2}$ from $2P_{1/2}$, two states that fine structure alone leaves exactly degenerate.",
      "vfy": "E_fs ~ Z^4 alpha^2 / n^3 Ry. H n=2: 2P3/2-2P1/2 = 4.53e-5 eV = 10969 MHz = 0.365 cm^-1. Gross structure Z^2/n^2. Lamb shift 1057 MHz is separate (QED)."
     },
     {
      "id": "TF-AM-A1-Q03",
      "sub": "fine-hyperfine",
      "concept": "lande-g-anomalous-zeeman",
      "diff": "forge",
      "q": "The Lande $g$-factor for the ${}^{2}P_{3/2}$ level of an alkali atom is",
      "o": [
       "$2$",
       "$1$",
       "$2/3$",
       "$4/3$"
      ],
      "a": 3,
      "sol": "The Lande formula is $g_J=1+\\dfrac{J\\left(J+1\\right)+S\\left(S+1\\right)-L\\left(L+1\\right)}{2J\\left(J+1\\right)}$. For ${}^{2}P_{3/2}$ we have $S=\\tfrac12$, $L=1$, $J=\\tfrac32$, giving $g_J=1+\\dfrac{3.75+0.75-2}{7.5}=1+\\dfrac{2.5}{7.5}=\\dfrac43$. Option A is the trap in two different ways: it is the free-ELECTRON $g$-factor, and it is also the correct Lande value for any ${}^{2}S_{1/2}$ level, where $L=0$ and the moment is pure spin. Option C is the value for ${}^{2}P_{1/2}$, the other member of the same fine-structure doublet, so a candidate who computes correctly but for the wrong $J$ lands there. These three numbers - $2$, $4/3$ and $2/3$ - govern the sodium D lines and are worth memorising together: because the upper and lower levels have DIFFERENT $g$ values, the Zeeman pattern is not the simple normal triplet but the anomalous structure of four components for $D_1$ and six for $D_2$. It was precisely this failure of the classical Lorentz picture that pointed to electron spin.",
      "vfy": "g(2P3/2) = 1 + (3.75+0.75-2)/7.5 = 4/3. g(2P1/2) = 2/3, g(2S1/2) = 2. Na D1 -> 4 components, D2 -> 6 components (anomalous Zeeman)."
     },
     {
      "id": "TF-AM-A1-Q04",
      "sub": "selection-rules",
      "concept": "e1-selection-parity",
      "diff": "forge",
      "q": "Which of the following electric-dipole transitions is STRICTLY forbidden?",
      "o": [
       "${}^{2}P_{1/2}\\rightarrow{}^{2}S_{1/2}$",
       "${}^{1}P_{1}\\rightarrow{}^{1}S_{0}$",
       "${}^{2}S_{1/2}\\rightarrow{}^{2}S_{1/2}$",
       "${}^{3}P_{1}\\rightarrow{}^{3}S_{1}$"
      ],
      "a": 2,
      "sol": "Electric-dipole radiation requires a change of PARITY, and parity is $\\left(-1\\right)^{\\ell}$ for the active electron. A transition between two $S$ states leaves $\\ell$ unchanged at zero, so parity is unchanged and the matrix element vanishes identically; the rule $\\Delta\\ell=\\pm1$ is violated. Option A satisfies every rule, with $\\Delta\\ell=-1$, $\\Delta J=0$ permitted because $J\\neq0$, and $\\Delta S=0$. Option B likewise, with $\\Delta J=-1$ and a parity change. Option D is the most tempting distractor, since $\\Delta J=0$ looks suspicious, but $\\Delta J=0$ is forbidden ONLY for $J=0\\rightarrow J=0$; here $J=1\\rightarrow1$ with $\\Delta\\ell=-1$, so the transition is perfectly allowed and is in fact a common laser line. The distinction between 'this particular $\\Delta J=0$ is forbidden' and 'all $\\Delta J=0$ are forbidden' is exactly what the question tests. Note that an $S\\rightarrow S$ transition is forbidden only for E1; it can proceed weakly by two-photon emission, which is what makes the hydrogen $2S$ state metastable for about $0.12\\,\\mathrm{s}$.",
      "vfy": "E1 rules: dl = +-1 (parity MUST change), dJ = 0,+-1 but NOT 0->0, dS = 0. S->S has dl=0 -> strictly forbidden. 3P1->3S1 has dJ=0 with J=1 != 0 -> allowed. H 2S metastable lifetime 0.12 s (2-photon)."
     },
     {
      "id": "TF-AM-A1-Q05",
      "sub": "fine-hyperfine",
      "concept": "hyperfine-splitting-scaling",
      "diff": "forge",
      "q": "Hyperfine splitting is smaller than fine structure by a factor of order",
      "o": [
       "$m_e/M_p\\approx1/1836$",
       "$\\alpha\\approx1/137$",
       "$\\alpha^{2}\\approx5\\times10^{-5}$",
       "$\\left(m_e/M_p\\right)^{2}$"
      ],
      "a": 0,
      "sol": "Fine structure arises from the coupling of the electron's spin to its own orbital motion, so it scales with the electron magnetic moment $\\mu_B=e\\hbar/2m_e$. Hyperfine structure comes from the coupling to the NUCLEAR moment, which scales with the nuclear magneton $\\mu_N=e\\hbar/2M_p$. The ratio of the two moments, and hence of the two splittings, is therefore $m_e/M_p\\approx1/1836$. Option C is the trap: $\\alpha^{2}$ is the factor by which FINE structure is smaller than the GROSS structure, a different step in the same hierarchy, and the question is testing whether the ladder is understood rather than memorised piecemeal. The hierarchy runs gross structure of order $10\\,\\mathrm{eV}$, fine structure smaller by $\\alpha^{2}$ at $10^{-4}\\,\\mathrm{eV}$, and hyperfine smaller again by $m_e/M_p$ at $10^{-7}\\,\\mathrm{eV}$. The most celebrated consequence is the ground-state hyperfine transition of hydrogen at $1420.4\\,\\mathrm{MHz}$, the $21\\,\\mathrm{cm}$ line, whose $5.9\\times10^{-6}\\,\\mathrm{eV}$ energy maps neutral hydrogen throughout the galaxy and reveals the flat rotation curves that argued for dark matter.",
      "vfy": "Fine/gross ~ alpha^2 = 5.3e-5. Hyperfine/fine ~ mu_N/mu_B = m_e/M_p = 1/1836. 21 cm: 1420.4058 MHz = 5.87e-6 eV, wavelength 21.106 cm."
     },
     {
      "id": "TF-AM-A1-Q06",
      "sub": "mol-spectra",
      "concept": "rigid-rotor-line-spacing",
      "diff": "forge",
      "q": "The pure rotational spectrum of a rigid diatomic molecule consists of lines at $\\tilde{\\nu}=2B\\left(J+1\\right)$. Carbon monoxide shows adjacent lines separated by $3.845\\,\\mathrm{cm^{-1}}$. Its rotational constant $B$ is",
      "o": [
       "$3.845\\,\\mathrm{cm^{-1}}$",
       "$7.690\\,\\mathrm{cm^{-1}}$",
       "$1.922\\,\\mathrm{cm^{-1}}$",
       "$0.961\\,\\mathrm{cm^{-1}}$"
      ],
      "a": 2,
      "sol": "Successive transitions $J\\rightarrow J+1$ occur at $2B$, $4B$, $6B$ and so on, so the SPACING between adjacent lines is $2B$, not $B$. Hence $B=3.845/2=1.922\\,\\mathrm{cm^{-1}}$, the accepted value for carbon monoxide. Option A is the trap of identifying the observed spacing directly with $B$, and it is the most common error in rotational spectroscopy precisely because the spectrum looks like a uniform comb whose period invites that reading. From $B$ one extracts real structural information: $B=\\dfrac{h}{8\\pi^{2}cI}$ gives the moment of inertia and hence the bond length, $113\\,\\mathrm{pm}$ for carbon monoxide, which is how microwave spectroscopy became the most precise method for determining molecular geometry. Two refinements matter in practice. Centrifugal distortion adds a small $-4D_JJ^{3}$ term that makes the spacing shrink slowly at high $J$, and a homonuclear molecule such as $\\mathrm{N_2}$ has no permanent dipole and therefore no pure rotational spectrum at all.",
      "vfy": "Lines at 2B(J+1) -> spacing 2B = 3.845 cm^-1 -> B = 1.9225 cm^-1 (CO literature value). Bond length 112.8 pm. Homonuclear molecules: no pure rotational spectrum."
     },
     {
      "id": "TF-AM-A1-Q07",
      "sub": "mol-spectra",
      "concept": "anharmonic-zero-point",
      "diff": "forge",
      "q": "For an anharmonic diatomic oscillator with $G\\left(v\\right)=\\omega_e\\left(v+\\tfrac12\\right)-\\omega_ex_e\\left(v+\\tfrac12\\right)^{2}$, the observed fundamental transition $v=0\\rightarrow1$ occurs at",
      "o": [
       "$\\omega_e-2\\omega_ex_e$",
       "$\\omega_e$",
       "$\\omega_e-\\omega_ex_e$",
       "$\\omega_e+2\\omega_ex_e$"
      ],
      "a": 0,
      "sol": "Evaluating the term values, $G\\left(0\\right)=\\tfrac12\\omega_e-\\tfrac14\\omega_ex_e$ and $G\\left(1\\right)=\\tfrac32\\omega_e-\\tfrac94\\omega_ex_e$. Subtracting gives $\\Delta G=\\omega_e-2\\omega_ex_e$. Option B is the trap: $\\omega_e$ is the HARMONIC frequency, a parameter of the fitted potential that is never directly observed, since every real transition carries an anharmonic correction. The distinction matters because $\\omega_e$ is what appears in $\\sqrt{k/\\mu}$ and therefore what yields the force constant. The general expression for the $v\\rightarrow v+1$ interval is $\\omega_e-2\\omega_ex_e\\left(v+1\\right)$, so successive intervals CONVERGE as $v$ rises; extrapolating them to zero is the Birge-Sponer method for estimating the dissociation energy. Anharmonicity is also what makes overtones weakly allowed: for a strictly harmonic oscillator only $\\Delta v=\\pm1$ is permitted, whereas real molecules show $\\Delta v=2,3,\\ldots$ at rapidly decreasing intensity. Note too that $D_0=D_e-G\\left(0\\right)$, since the zero-point energy is never available for dissociation.",
      "vfy": "G(0) = we/2 - wexe/4; G(1) = 3we/2 - 9wexe/4; difference = we - 2wexe. General v->v+1: we - 2wexe(v+1). ZPE = we/2 - wexe/4. D0 = De - G(0)."
     },
     {
      "id": "TF-AM-A1-Q08",
      "sub": "laser",
      "concept": "laser-three-vs-four-level",
      "diff": "forge",
      "q": "A four-level laser reaches threshold at a much lower pump rate than a three-level laser principally because",
      "o": [
       "its upper laser level has a longer lifetime",
       "it requires no population inversion at all",
       "it emits at a longer wavelength",
       "its lower laser level is essentially empty at thermal equilibrium"
      ],
      "a": 3,
      "sol": "In a three-level laser the lower laser level IS the ground state, so more than half of all the active ions must be pumped out of it before inversion is achieved - a very costly requirement, which is why ruby needs intense flash pumping. In a four-level scheme the lower laser level sits well above the ground state, typically by many times $k_BT$, so its thermal population is negligible and ANY population placed in the upper level constitutes an inversion. Threshold is correspondingly small. Option B is the trap and is simply false: a four-level laser still requires inversion, it merely achieves it far more easily; genuine inversionless lasing is an exotic coherence phenomenon and not what distinguishes these two designs. Option A confuses a helpful secondary condition with the defining one - a metastable upper level is needed in BOTH schemes, and ruby's upper level is in fact long-lived at about $3\\,\\mathrm{ms}$. The four-level design also requires the lower level to depopulate rapidly to the ground state, otherwise it bottlenecks. Neodymium-YAG is the standard example, with its lower level roughly $2000\\,\\mathrm{cm^{-1}}$ above the ground state.",
      "vfy": "3-level: lower laser level = ground state -> need >50% pumped. 4-level: lower level >> kT above ground (Nd:YAG ~2000 cm^-1 vs kT=208 cm^-1 at 300K) -> thermal population negligible. Inversion still required."
     },
     {
      "id": "TF-AM-A1-Q09",
      "sub": "laser",
      "concept": "einstein-coefficient-ratio",
      "diff": "forge",
      "q": "The ratio of Einstein coefficients is $A/B=8\\pi h\\nu^{3}/c^{3}$. This explains why",
      "o": [
       "stimulated emission dominates spontaneous emission at optical frequencies",
       "spontaneous emission is negligible at microwave frequencies but dominant in the optical",
       "population inversion is impossible at microwave frequencies",
       "the ratio is independent of frequency for blackbody radiation"
      ],
      "a": 1,
      "sol": "Because $A/B$ grows as $\\nu^{3}$, spontaneous emission becomes overwhelmingly more probable relative to stimulated emission as frequency rises. In the microwave region it is utterly negligible, which is why the MASER was demonstrated in 1954, seven years before the laser: maintaining an inversion is far easier when the upper level does not spontaneously empty itself. At optical frequencies, some $10^{15}$ times higher, the ratio is larger by roughly $10^{15}$, so spontaneous emission dominates and an optical laser must overcome it with a resonant cavity and strong pumping. Option A inverts the conclusion, and its plausibility rests on the fact that inside an operating laser stimulated emission does prevail - but only because the cavity photon density is enormous, not because of the $A/B$ ratio itself. Option C is false, since masers work precisely by inverting a microwave transition. The same $\\nu^{3}$ factor sets the fundamental linewidth floor of a laser, through spontaneous emission into the lasing mode, and it is why X-ray lasers are so difficult to build.",
      "vfy": "A/B = 8 pi h nu^3/c^3 = 7.73e-14 J s /m^3 at 500 THz. Scales as nu^3, so 1e15 larger in optical than microwave. Maser (1954) preceded laser (1960) for this reason."
     },
     {
      "id": "TF-AM-A1-Q10",
      "sub": "nmr-esr",
      "concept": "nmr-larmor-frequency",
      "diff": "forge",
      "q": "The proton gyromagnetic ratio is $\\gamma/2\\pi=42.58\\,\\mathrm{MHz\\,T^{-1}}$. A spectrometer described as a '$500\\,\\mathrm{MHz}$ instrument' has a magnetic field of about",
      "o": [
       "$0.085\\,\\mathrm{T}$",
       "$1.5\\,\\mathrm{T}$",
       "$11.7\\,\\mathrm{T}$",
       "$500\\,\\mathrm{T}$"
      ],
      "a": 2,
      "sol": "NMR spectrometers are named by their PROTON resonance frequency, so $B=\\dfrac{500}{42.58}=11.7\\,\\mathrm{T}$. This is a large but entirely achievable superconducting-magnet field; the highest commercial instruments today reach around $28\\,\\mathrm{T}$, corresponding to $1.2\\,\\mathrm{GHz}$. Option A is the trap of inverting the relation, computing $42.58/500$ instead of $500/42.58$, and it can be rejected immediately by the sanity check that $42.58\\,\\mathrm{MHz}$ corresponds to $1\\,\\mathrm{T}$, so $500\\,\\mathrm{MHz}$ must need somewhat more than ten tesla. Option B is the field of a typical clinical MRI scanner, which resonates protons at $63.9\\,\\mathrm{MHz}$ - a useful benchmark, and a reminder that MRI and NMR are the same physics at different field strengths. Higher fields are pursued because both sensitivity and chemical-shift dispersion improve with $B$: the shift in hertz is proportional to the field, so crowded spectra separate. The nuclear moment is small, which is why the fields must be so large and why NMR is an intrinsically insensitive technique.",
      "vfy": "B = 500/42.577 = 11.74 T. At 1.5 T (MRI) proton resonates at 63.87 MHz. Highest commercial 1.2 GHz = 28.2 T."
     },
     {
      "id": "TF-AM-A1-Q11",
      "sub": "nmr-esr",
      "concept": "esr-nmr-ratio",
      "diff": "forge",
      "q": "In the same magnetic field, the ESR resonance frequency of a free electron exceeds the NMR frequency of a proton by a factor of about",
      "o": [
       "$658$",
       "$1836$",
       "$2$",
       "$137$"
      ],
      "a": 0,
      "sol": "Both resonances occur at $\\nu=g\\mu B/h$, so the ratio is set by the magnetic moments. The electron's gyromagnetic ratio is $28.02\\,\\mathrm{GHz\\,T^{-1}}$ and the proton's is $42.58\\,\\mathrm{MHz\\,T^{-1}}$, giving a ratio of $658$. Option B is the trap and a very tempting one: $1836$ is the proton-to-electron MASS ratio, and one might expect the moments to scale exactly inversely with mass. They nearly do - but not quite, because the proton's $g$-factor is $5.586$ rather than the Dirac value of $2$, reflecting its composite quark structure. The correct ratio is $\\dfrac{1836\\times2}{5.586}=658$, so the discrepancy from $1836$ is itself evidence that the proton is not elementary. In practice this means ESR is performed in the microwave region, typically $9.5\\,\\mathrm{GHz}$ at $0.34\\,\\mathrm{T}$ for X-band, while NMR at the same field sits at radio frequencies near $14\\,\\mathrm{MHz}$. ESR is also far more sensitive, by roughly this same factor cubed in favourable circumstances, since both the Boltzmann population difference and the induced signal grow with the moment.",
      "vfy": "gamma_e/2pi = 28.0250 GHz/T; gamma_p/2pi = 42.5775 MHz/T; ratio = 658.2. Not 1836 because g_p = 5.586 not 2: (1836*2)/5.586 = 657.2. X-band ESR 9.5 GHz at 0.34 T."
     },
     {
      "id": "TF-AM-A1-Q12",
      "sub": "selection-rules",
      "concept": "stern-gerlach-spin-evidence",
      "diff": "forge",
      "q": "The Stern-Gerlach experiment sent silver atoms through an inhomogeneous field and observed TWO beams. The significance of the number two is that",
      "o": [
       "it confirmed the orbital angular momentum $\\ell=1$ of the valence electron",
       "it demonstrated an angular momentum with half-integer quantum number",
       "it showed that the silver atom has two valence electrons",
       "it verified the Bohr model's prediction of quantised orbits"
      ],
      "a": 1,
      "sol": "Space quantisation of an orbital angular momentum $\\ell$ always yields $2\\ell+1$ components, which is an ODD number for any integer $\\ell$. Observing exactly two beams is therefore impossible for any purely orbital moment and requires $2j+1=2$, that is $j=\\tfrac12$: a half-integer angular momentum, which is spin. Silver's ground configuration ends in a single $5s$ electron, so $L=0$ and the entire moment is that electron's spin, making the result especially clean. Option A is the trap, and it fails on its own terms since $\\ell=1$ would give THREE beams; it also misidentifies the silver ground state, which is ${}^{2}S_{1/2}$. There is a genuine historical irony worth knowing: the 1922 experiment was designed to test the Bohr-Sommerfeld model, option D, and its two beams were initially read as confirming that theory, since Bohr's model also predicted two orientations for $\\ell=1$ by excluding $m=0$. Electron spin was not proposed until 1925, so the experiment gave the right answer for what turned out to be the wrong reason.",
      "vfy": "Orbital gives 2l+1 = odd number of beams. Two beams -> 2j+1 = 2 -> j = 1/2 (half-integer, spin). Ag ground state 5s^1 -> 2S1/2, L=0. Experiment 1922; spin proposed 1925."
     }
    ]
   },
   {
    "id": "TF-AM-M1",
    "lane": "atomic",
    "title": "Atomic multi-select: one or more correct",
    "focus": [
     "term-symbols",
     "zeeman",
     "spectra",
     "resonance"
    ],
    "minutes": 20,
    "maxScore": 40,
    "tier": "apex",
    "problems": [
     {
      "id": "TF-AM-M1-Q01",
      "sub": "coupling-terms",
      "concept": "hunds-rules",
      "diff": "apex",
      "t": "MSQ",
      "q": "For the ground configuration of neutral carbon, $1s^{2}2s^{2}2p^{2}$, which statement(s) is/are CORRECT?",
      "o": [
       "The ground term is $^{3}P_{0}$",
       "Hund's first rule selects the largest total spin $S$ compatible with the Pauli principle",
       "Because the $2p$ shell is less than half filled, the lowest level has the SMALLEST $J$",
       "The term $^{1}D_{2}$ is forbidden for this configuration"
      ],
      "a": [
       0,
       1,
       2
      ],
      "sol": "Two equivalent $p$ electrons give the allowed terms $^{3}P$, $^{1}D$ and $^{1}S$. Hund's rules pick maximum $S$ first, giving $^{3}P$, and for a less-than-half-filled shell the lowest $J$ lies lowest, so the ground level is $^{3}P_{0}$. The false option is the trap: $^{1}D_{2}$ is a perfectly ALLOWED term of $p^{2}$, it simply lies higher in energy. Confusing \"not the ground term\" with \"forbidden by Pauli\" is the standard error here.",
      "vfy": "Pauli-allowed $p^{2}$ terms: $^{1}S_{0}$, $^{3}P_{0,1,2}$, $^{1}D_{2}$, totalling $1+9+5=15=\\binom{6}{2}$ microstates, which confirms the term list is complete."
     },
     {
      "id": "TF-AM-M1-Q02",
      "sub": "fine-hyperfine",
      "concept": "lande-g-factor",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning the Lande $g$-factor $g_J$ in the weak-field (anomalous) Zeeman effect, which statement(s) is/are CORRECT?",
      "o": [
       "For a $^{2}P_{1/2}$ level, $g_J=2/3$",
       "A level with $S=0$ has $g_J=1$",
       "$g_J$ is the same for all levels of a given term",
       "For a $^{2}S_{1/2}$ level, $g_J=2$"
      ],
      "a": [
       0,
       1,
       3
      ],
      "sol": "Using $g_J=1+\\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$: the $^{2}S_{1/2}$ level ($L=0$, $S=J=\\tfrac{1}{2}$) gives exactly $2$; $^{2}P_{1/2}$ gives $2/3$; and any singlet ($S=0$, $J=L$) gives $1$, the pure orbital value. The false option ignores the $J$ dependence: within the $^{2}P$ term the $J=1/2$ and $J=3/2$ levels have $g_J=2/3$ and $4/3$ respectively, and that difference is exactly why the anomalous pattern has unequal splittings.",
      "vfy": "$g(^{2}P_{3/2})=1+\\dfrac{\\tfrac{15}{4}+\\tfrac{3}{4}-2}{2\\cdot\\tfrac{15}{4}}=\\dfrac{4}{3}$; $g(^{2}P_{1/2})=\\dfrac{2}{3}$; $g(^{2}S_{1/2})=2$."
     },
     {
      "id": "TF-AM-M1-Q03",
      "sub": "fine-hyperfine",
      "concept": "normal-vs-anomalous",
      "diff": "apex",
      "t": "MSQ",
      "q": "Comparing the normal and the anomalous Zeeman effect, which statement(s) is/are CORRECT?",
      "o": [
       "The anomalous effect disappears in a sufficiently strong field, which is the Zeeman limit",
       "The normal effect occurs for transitions between SINGLET levels",
       "The anomalous effect arises because electron spin has $g_s\\approx2$ rather than $1$",
       "In the normal effect a line splits into three components"
      ],
      "a": [
       1,
       2,
       3
      ],
      "sol": "With $S=0$ every level has $g_J=1$, so all splittings are equal and the pattern collapses to the classical Lorentz triplet. The anomalous pattern exists precisely because $g_s\\approx2$ makes $g_J$ level-dependent. The false option names the wrong limit: at high field the anomalous pattern DOES simplify towards a triplet-like structure, but that is the Paschen-Back regime, where $\\mathbf{L}$ and $\\mathbf{S}$ decouple. The Zeeman limit is the WEAK-field case.",
      "vfy": "Weak field: $\\mu_BBg_JM_J\\ll$ fine-structure splitting. Paschen-Back: the reverse inequality."
     },
     {
      "id": "TF-AM-M1-Q04",
      "sub": "nmr-esr",
      "concept": "magnetic-resonance",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning nuclear magnetic resonance of protons, which statement(s) is/are CORRECT?",
      "o": [
       "The chemical shift arises from partial shielding of the nucleus by the surrounding electrons",
       "NMR frequencies are typically higher than ESR frequencies in the same field",
       "The resonance condition is $\\hbar\\omega=g_N\\mu_NB$, linear in the applied field",
       "The proton resonance frequency is about $42.6\\ \\mathrm{MHz}$ per tesla"
      ],
      "a": [
       0,
       2,
       3
      ],
      "sol": "The resonance is linear in $B$, the proton gyromagnetic ratio gives $\\gamma/2\\pi=42.58\\ \\mathrm{MHz\\,T^{-1}}$, and electronic shielding produces the chemical shift that makes NMR chemically informative. The false option inverts the scale: the electron magnetic moment is about 660 times larger than the proton's, so ESR sits in the GHz microwave range while NMR is in the MHz radio range, three orders of magnitude apart.",
      "vfy": "$\\gamma_p=2.675\\times10^{8}\\ \\mathrm{rad\\,s^{-1}T^{-1}}\\Rightarrow\\gamma_p/2\\pi=42.58\\ \\mathrm{MHz\\,T^{-1}}$; electron: $28.0\\ \\mathrm{GHz\\,T^{-1}}$."
     },
     {
      "id": "TF-AM-M1-Q05",
      "sub": "selection-rules",
      "concept": "electric-dipole-rules",
      "diff": "apex",
      "t": "MSQ",
      "q": "For electric-dipole transitions in a one-electron atom, which statement(s) is/are CORRECT?",
      "o": [
       "$\\Delta\\ell=\\pm1$ is required",
       "$\\Delta m_\\ell=0,\\pm1$ is allowed",
       "The parity of the state must change",
       "$\\Delta\\ell=0$ transitions are allowed provided $\\Delta j=\\pm1$"
      ],
      "a": [
       0,
       1,
       2
      ],
      "sol": "The dipole operator is a rank-one odd-parity tensor, which forces $\\Delta\\ell=\\pm1$, permits $\\Delta m_\\ell=0,\\pm1$, and requires a parity change. The false option contradicts the parity requirement directly: $\\Delta\\ell=0$ would connect states of the SAME parity, for which the dipole matrix element vanishes identically. Such transitions can proceed only through higher multipoles, and are correspondingly weak.",
      "vfy": "$\\langle f|\\hat{\\mathbf{r}}|i\\rangle$ vanishes unless the integrand is even; $\\hat{\\mathbf{r}}$ is odd, so $\\pi_i\\pi_f=-1$."
     },
     {
      "id": "TF-AM-M1-Q06",
      "sub": "mol-spectra",
      "concept": "rigid-rotor-spectrum",
      "diff": "apex",
      "t": "MSQ",
      "q": "For the pure rotational spectrum of a rigid diatomic molecule, which statement(s) is/are CORRECT?",
      "o": [
       "Adjacent spectral lines are equally spaced by $2B$",
       "A homonuclear diatomic such as $\\mathrm{N}_2$ shows no pure rotational spectrum",
       "The rotational levels are non-degenerate",
       "The energy levels are $E_J=BJ(J+1)$"
      ],
      "a": [
       0,
       1,
       3
      ],
      "sol": "The rigid-rotor ladder $E_J=BJ(J+1)$ with $\\Delta J=\\pm1$ gives transition energies $2B(J+1)$, hence the constant $2B$ spacing that makes microwave spectra so easy to read. A homonuclear molecule has no permanent dipole, so it is microwave-inactive. The false option forgets the $m_J$ degeneracy: each level is $(2J+1)$-fold degenerate, which is exactly what produces the characteristic intensity envelope of a rotational band.",
      "vfy": "$E_{J+1}-E_J=B[(J+1)(J+2)-J(J+1)]=2B(J+1)$; consecutive differences are constant at $2B$."
     },
     {
      "id": "TF-AM-M1-Q07",
      "sub": "laser",
      "concept": "population-inversion",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning laser operation, which statement(s) is/are CORRECT?",
      "o": [
       "A metastable upper level helps because its long lifetime lets population accumulate",
       "Laser light is monochromatic because spontaneous emission is suppressed entirely",
       "Sustained laser action requires a population inversion",
       "A strict two-level system cannot achieve inversion by optical pumping alone"
      ],
      "a": [
       0,
       2,
       3
      ],
      "sol": "Gain requires stimulated emission to outrun absorption, hence inversion. In a two-level system the pump drives both absorption and stimulated emission with equal cross-sections, so the best attainable state is equal populations, never inversion, which is why real lasers use three or four levels. A metastable upper state accumulates population. The false option overstates the mechanism: spontaneous emission always occurs and in fact SEEDS the laser. Monochromaticity comes from the cavity mode structure and gain narrowing, not from abolishing spontaneous emission.",
      "vfy": "Two-level rate equations: $\\dot{N_2}=B\\rho(N_1-N_2)-AN_2$, whose steady state satisfies $N_2<N_1$ always."
     },
     {
      "id": "TF-AM-M1-Q08",
      "sub": "fine-hyperfine",
      "concept": "energy-scale-hierarchy",
      "diff": "apex",
      "t": "MSQ",
      "q": "Concerning the hierarchy of atomic energy scales, which statement(s) is/are CORRECT?",
      "o": [
       "Hyperfine splitting arises from the interaction of electron spin with the electron's own orbital motion",
       "Fine structure is smaller than the gross structure by a factor of order $\\alpha^{2}$",
       "Hyperfine structure is smaller than fine structure by roughly the electron-to-proton mass ratio",
       "The Lamb shift is a quantum-electrodynamic effect not contained in the Dirac equation"
      ],
      "a": [
       1,
       2,
       3
      ],
      "sol": "Fine structure enters at relative order $\\alpha^{2}\\approx5.3\\times10^{-5}$; hyperfine is suppressed by a further $\\sim m_e/m_p\\approx5.4\\times10^{-4}$ because the nuclear magneton is small; and the Lamb shift, which splits $2s_{1/2}$ from $2p_{1/2}$, requires QED radiative corrections. The false option describes SPIN-ORBIT coupling, which is fine structure. Hyperfine structure is the coupling of the electron to the NUCLEAR magnetic moment, and it is what gives the 21 cm hydrogen line.",
      "vfy": "$\\alpha^{2}=5.325\\times10^{-5}$; $m_e/m_p=5.446\\times10^{-4}$; 21 cm line = hyperfine splitting of the hydrogen ground state."
     }
    ]
   }
  ]
 }
});
