window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-fig-11"] = {
  "id": "pf-apex-fig-11",
  "label": "APEX FIGURES XI - Solid State & Classical Mechanics (GATE level)",
  "series": "APEX-FIG",
  "stage": "F11",
  "minted": "2026-08-27",
  "aiGenerated": true,
  "note": "AI-authored GATE-level practice set. Every question is figure-based. Not a past paper.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 12,
  "partCounts": {
    "FIG": 12
  },
  "typeTally": {
    "NAT": 6,
    "MSQ": 4,
    "MCQ": 2
  },
  "questions": [
    {
      "id": "AF11-01",
      "n": 1,
      "lane": "solid",
      "sub": "heat capacity",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure plots $C/T$ against $T^{2}$ for a metal at low temperature, where $C$ is the molar heat capacity. The line is straight with intercept $\\gamma = 0.70$ mJ mol$^{-1}$ K$^{-2}$ and slope $\\beta = 0.048$ mJ mol$^{-1}$ K$^{-4}$. Using $\\beta = \\tfrac{12\\pi^{4}}{5}\\,\\dfrac{R}{\\Theta_D^{3}}$ with $R = 8.314$ J mol$^{-1}$ K$^{-1}$, the Debye temperature $\\Theta_D$ in kelvin is (round to the nearest integer)",
      "figSvg": "<svg viewBox=\"0 0 470 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">low-temperature heat capacity of a metal</text><g stroke=\"#1b2836\" stroke-width=\"1\"><path d=\"M100.0,155.0 L445,155.0\"/><path d=\"M100.0,105.0 L445,105.0\"/><path d=\"M100.0,55.0 L445,55.0\"/></g><g stroke=\"#8aa0b5\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M100.0,205.0 L445,205.0\"/><path d=\"M100.0,205.0 L100.0,50\"/></g><polyline points=\"100.0,170.0 105.6,168.5 111.1,166.9 116.7,165.4 122.2,163.8 127.8,162.3 133.3,160.7 138.9,159.2 144.4,157.6 150.0,156.1 155.6,154.5 161.1,153.0 166.7,151.5 172.2,149.9 177.8,148.4 183.3,146.8 188.9,145.3 194.4,143.7 200.0,142.2 205.5,140.6 211.1,139.1 216.7,137.5 222.2,136.0 227.8,134.4 233.3,132.9 238.9,131.4 244.4,129.8 250.0,128.3 255.5,126.7 261.1,125.2 266.7,123.6 272.2,122.1 277.8,120.5 283.3,119.0 288.9,117.4 294.4,115.9 300.0,114.4 305.5,112.8 311.1,111.3 316.6,109.7 322.2,108.2 327.8,106.6 333.3,105.1 338.9,103.5 344.4,102.0 350.0,100.4 355.5,98.9 361.1,97.3 366.6,95.8 372.2,94.3 377.8,92.7 383.3,91.2 388.9,89.6 394.4,88.1 400.0,86.5 405.5,85.0 411.1,83.4 416.6,81.9 422.2,80.3 427.8,78.8\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><path d=\"M100.0,170.0 L445,170.0\" stroke=\"#e3bd6e\" stroke-width=\"1.2\" stroke-dasharray=\"5 3\"/><circle cx=\"100.0\" cy=\"170.0\" r=\"5\" fill=\"#e3bd6e\"/><text x=\"114.0\" y=\"160.0\" fill=\"#e3bd6e\" font-size=\"12\">intercept &#947;</text><circle cx=\"324.2\" cy=\"107.6\" r=\"4.2\" fill=\"#9ad7a8\"/><text x=\"318.2\" y=\"95.6\" fill=\"#9ad7a8\" font-size=\"11\" text-anchor=\"middle\">slope &#946;</text><g fill=\"#b6c2cf\" font-size=\"11\"><text x=\"92.0\" y=\"209.0\" text-anchor=\"end\">0</text><text x=\"92.0\" y=\"159.0\" text-anchor=\"end\">1</text><text x=\"92.0\" y=\"109.0\" text-anchor=\"end\">2</text><text x=\"92.0\" y=\"59.0\" text-anchor=\"end\">3</text><text x=\"186.2\" y=\"222.0\" text-anchor=\"middle\">10</text><text x=\"272.5\" y=\"222.0\" text-anchor=\"middle\">20</text><text x=\"358.8\" y=\"222.0\" text-anchor=\"middle\">30</text></g><text x=\"270\" y=\"242\" fill=\"#b6c2cf\" font-size=\"12\" text-anchor=\"middle\">T&#178; (K&#178;)</text><text x=\"26\" y=\"128\" fill=\"#b6c2cf\" font-size=\"11\" transform=\"rotate(-90 26,128)\" text-anchor=\"middle\">C/T (mJ mol&#8315;&#185; K&#8315;&#178;)</text></svg>",
      "figCaption": "C/T versus T-squared for a metal; the intercept gives the electronic term.",
      "opts": [],
      "ans": "340 to 347",
      "sol": "Below $\\Theta_D$ the molar heat capacity is $C = \\gamma T + \\beta T^{3}$, so $C/T = \\gamma + \\beta T^{2}$: the intercept is the electronic (Sommerfeld) term and the slope is the lattice term. Only the SLOPE is wanted here. Invert $\\beta = \\tfrac{12\\pi^{4}}{5} R/\\Theta_D^{3}$ to get $\\Theta_D = \\left(\\tfrac{12\\pi^{4}R}{5\\beta}\\right)^{1/3}$. Numerator: $\\tfrac{12\\pi^{4}}{5}R = 2.368 \\times 8.314 \\times 98.6/5$; evaluated exactly, $\\tfrac{12\\pi^{4}}{5}R = 1943.8$ J mol$^{-1}$ K$^{-1}$. The slope must be converted to SI: $\\beta = 0.048$ mJ mol$^{-1}$ K$^{-4}$ $= 4.8\\times10^{-5}$ J mol$^{-1}$ K$^{-4}$. Then $\\Theta_D^{3} = 1943.8/4.8\\times10^{-5} = 4.049\\times10^{7}$ K$^{3}$, so $\\Theta_D = 343$ K. Trap: leaving $\\beta$ in mJ gives $\\Theta_D = 34.3$ K, ten times too small; a second trap is using the intercept $\\gamma$, which fixes the electronic term and says nothing about $\\Theta_D$.",
      "tags": [
        "Debye temperature",
        "Sommerfeld term",
        "C/T versus T^2 plot",
        "unit conversion"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-02",
      "n": 2,
      "lane": "solid",
      "sub": "magnetism",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "The hysteresis loop of a transformer core is idealised as a RECTANGLE of half-width $H_c = 1.5$ kA m$^{-1}$ and half-height $B_r = 0.60$ T, as sketched. The core volume is $2.0\\times10^{-4}$ m$^{3}$ and it is driven at $50$ Hz. The hysteresis power loss in watts is",
      "figSvg": "<svg viewBox=\"0 0 470 262\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"262\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">hysteresis loop of a transformer core</text><g stroke=\"#8aa0b5\" stroke-width=\"1.3\" fill=\"none\"><path d=\"M78.9,140.0 L421.1,140.0\"/><path d=\"M250.0,90.4 L250.0,189.6\"/></g><polyline points=\"400.8,102.8 400.8,103.7 400.7,103.7 400.6,103.7 400.5,103.7 400.3,103.7 400.1,103.7 399.9,103.8 399.6,103.8 399.3,103.8 398.9,103.8 398.5,103.9 398.1,103.9 397.7,103.9 397.2,104.0 396.6,104.0 396.0,104.0 395.4,104.1 394.8,104.2 394.1,104.2 393.4,104.3 392.6,104.4 391.8,104.5 391.0,104.6 390.2,104.7 389.3,104.8 388.3,104.9 387.4,105.0 386.4,105.2 385.3,105.4 384.3,105.5 383.2,105.8 382.1,106.0 380.9,106.2 379.7,106.5 378.5,106.8 377.2,107.2 375.9,107.6 374.6,108.0 373.2,108.4 371.9,109.0 370.4,109.5 369.0,110.2 367.5,110.9 366.0,111.7 364.5,112.5 362.9,113.5 361.3,114.5 359.7,115.6 358.1,116.9 356.4,118.2 354.7,119.7 353.0,121.3 351.3,123.1 349.5,124.9 347.7,126.9 345.9,129.0 344.0,131.2 342.2,133.5 340.3,135.8 338.3,138.3 336.4,140.8 334.5,143.3 332.5,145.8 330.5,148.2 328.5,150.6 326.4,153.0 324.4,155.2 322.3,157.4 320.2,159.4 318.1,161.3 316.0,163.1 313.8,164.7 311.7,166.2 309.5,167.5 307.3,168.7 305.1,169.8 302.9,170.7 300.6,171.6 298.4,172.3 296.1,173.0 293.9,173.6 291.6,174.1 289.3,174.5 287.0,174.9 284.7,175.2 282.4,175.5 280.1,175.8 277.7,176.0 275.4,176.2 273.1,176.3 270.7,176.4 268.4,176.6 266.0,176.6 263.6,176.7 261.3,176.8 258.9,176.9 256.5,176.9 254.2,177.0 251.8,177.0 249.4,177.0 247.0,177.1 244.7,177.1 242.3,177.1 239.9,177.1 237.5,177.1 235.2,177.1 232.8,177.1 230.5,177.2 228.1,177.2 225.8,177.2 223.4,177.2 221.1,177.2 218.8,177.2 216.4,177.2 214.1,177.2 211.8,177.2 209.5,177.2 207.3,177.2 205.0,177.2 202.7,177.2 200.5,177.2 198.2,177.2 196.0,177.2 193.8,177.2 191.6,177.2 189.4,177.2 187.3,177.2 185.1,177.2 183.0,177.2 180.9,177.2 178.7,177.2 176.7,177.2 174.6,177.2 172.6,177.2 170.5,177.2 168.5,177.2 166.5,177.2 164.6,177.2 162.6,177.2 160.7,177.2 158.8,177.2 156.9,177.2 155.1,177.2 153.2,177.2 151.4,177.2 149.6,177.2 147.9,177.2 146.1,177.2 144.4,177.2 142.7,177.2 141.1,177.2 139.5,177.2 137.9,177.2 136.3,177.2 134.7,177.2 133.2,177.2 131.7,177.2 130.3,177.2 128.8,177.2 127.4,177.2 126.1,177.2 124.7,177.2 123.4,177.2 122.2,177.2 120.9,177.2 119.7,177.2 118.5,177.2 117.4,177.2 116.3,177.2 115.2,177.2 114.1,177.2 113.1,177.2 112.1,177.2 111.2,177.2 110.3,177.2 109.4,177.2 108.6,177.2 107.8,177.2 107.0,177.2 106.3,177.2 105.6,177.2 104.9,177.2 104.3,177.2 103.7,177.2 103.1,177.2 102.6,177.2 102.1,177.2 101.7,177.2 101.3,177.2 100.9,177.2 100.5,177.2 100.3,177.2 100.0,177.2 99.8,177.2 99.6,177.2 99.4,177.2 99.3,177.2 99.2,177.2 99.2,177.2 99.2,176.3 99.2,176.3 99.3,176.3 99.4,176.3 99.6,176.3 99.8,176.3 100.0,176.2 100.3,176.2 100.5,176.2 100.9,176.2 101.3,176.2 101.7,176.1 102.1,176.1 102.6,176.1 103.1,176.0 103.7,176.0 104.3,175.9 104.9,175.9 105.6,175.8 106.3,175.7 107.0,175.7 107.8,175.6 108.6,175.5 109.4,175.4 110.3,175.3 111.2,175.2 112.1,175.0 113.1,174.9 114.1,174.7 115.2,174.5 116.3,174.4 117.4,174.1 118.5,173.9 119.7,173.6 120.9,173.3 122.2,173.0 123.4,172.6 124.7,172.2 126.1,171.8 127.4,171.3 128.8,170.8 130.3,170.2 131.7,169.5 133.2,168.7 134.7,167.9 136.3,167.0 137.9,166.0 139.5,164.9 141.1,163.8 142.7,162.4 144.4,161.0 146.1,159.5 147.9,157.8 149.6,156.0 151.4,154.1 153.2,152.1 155.1,149.9 156.9,147.7 158.8,145.4 160.7,143.0 162.6,140.5 164.6,138.0 166.5,135.5 168.5,133.0 170.5,130.6 172.6,128.2 174.6,125.9 176.7,123.7 178.7,121.6 180.9,119.6 183.0,117.8 185.1,116.1 187.3,114.6 189.4,113.2 191.6,111.9 193.8,110.7 196.0,109.7 198.2,108.8 200.5,108.0 202.7,107.3 205.0,106.7 207.3,106.2 209.5,105.7 211.8,105.3 214.1,104.9 216.4,104.6 218.8,104.4 221.1,104.1 223.4,103.9 225.8,103.8 228.1,103.6 230.5,103.5 232.8,103.4 235.2,103.3 237.5,103.2 239.9,103.2 242.3,103.1 244.7,103.1 247.0,103.0 249.4,103.0 251.8,103.0 254.2,102.9 256.5,102.9 258.9,102.9 261.3,102.9 263.6,102.9 266.0,102.9 268.4,102.9 270.7,102.8 273.1,102.8 275.4,102.8 277.7,102.8 280.1,102.8 282.4,102.8 284.7,102.8 287.0,102.8 289.3,102.8 291.6,102.8 293.9,102.8 296.1,102.8 298.4,102.8 300.6,102.8 302.9,102.8 305.1,102.8 307.3,102.8 309.5,102.8 311.7,102.8 313.8,102.8 316.0,102.8 318.1,102.8 320.2,102.8 322.3,102.8 324.4,102.8 326.4,102.8 328.5,102.8 330.5,102.8 332.5,102.8 334.5,102.8 336.4,102.8 338.3,102.8 340.3,102.8 342.2,102.8 344.0,102.8 345.9,102.8 347.7,102.8 349.5,102.8 351.3,102.8 353.0,102.8 354.7,102.8 356.4,102.8 358.1,102.8 359.7,102.8 361.3,102.8 362.9,102.8 364.5,102.8 366.0,102.8 367.5,102.8 369.0,102.8 370.4,102.8 371.9,102.8 373.2,102.8 374.6,102.8 375.9,102.8 377.2,102.8 378.5,102.8 379.7,102.8 380.9,102.8 382.1,102.8 383.2,102.8 384.3,102.8 385.3,102.8 386.4,102.8 387.4,102.8 388.3,102.8 389.3,102.8 390.2,102.8 391.0,102.8 391.8,102.8 392.6,102.8 393.4,102.8 394.1,102.8 394.8,102.8 395.4,102.8 396.0,102.8 396.6,102.8 397.2,102.8 397.7,102.8 398.1,102.8 398.5,102.8 398.9,102.8 399.3,102.8 399.6,102.8 399.9,102.8 400.1,102.8 400.3,102.8 400.5,102.8 400.6,102.8 400.7,102.8 400.8,102.8 400.8,102.8\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.4\"/><circle cx=\"337.0\" cy=\"140.0\" r=\"3.8\" fill=\"#e3bd6e\"/><circle cx=\"163.0\" cy=\"140.0\" r=\"3.8\" fill=\"#e3bd6e\"/><circle cx=\"250.0\" cy=\"102.8\" r=\"3.8\" fill=\"#9ad7a8\"/><circle cx=\"250.0\" cy=\"177.2\" r=\"3.8\" fill=\"#9ad7a8\"/><text x=\"353.0\" y=\"158.0\" fill=\"#e3bd6e\" font-size=\"11\" text-anchor=\"middle\">+H_c</text><text x=\"147.0\" y=\"130.0\" fill=\"#e3bd6e\" font-size=\"11\" text-anchor=\"middle\">-H_c</text><text x=\"259.0\" y=\"106.8\" fill=\"#9ad7a8\" font-size=\"11\">+B_r</text><text x=\"241.0\" y=\"181.2\" fill=\"#9ad7a8\" font-size=\"11\" text-anchor=\"end\">-B_r</text><text x=\"419.1\" y=\"130.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"end\">H (kA/m)</text><text x=\"220.0\" y=\"94.4\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">B (T)</text><text x=\"235\" y=\"250\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">for the calculation, idealise the loop as a rectangle 2H_c wide and 2B_r tall</text></svg>",
      "figCaption": "Idealised rectangular B-H loop with coercivity and remanence marked.",
      "opts": [],
      "ans": "34.0 to 38.0",
      "sol": "The energy dissipated per unit volume per cycle equals the AREA enclosed by the $B$-$H$ loop, $w = \\oint H\\,dB$. For a rectangle of half-width $H_c$ and half-height $B_r$ the full width is $2H_c$ and the full height is $2B_r$, so the area is $w = (2H_c)(2B_r) = 4 H_c B_r$. Numerically $w = 4 \\times 1.5\\times10^{3} \\times 0.60 = 3.6\\times10^{3}$ J m$^{-3}$ per cycle. Multiply by the volume: $3.6\\times10^{3} \\times 2.0\\times10^{-4} = 0.72$ J per cycle. Multiply by the frequency: $P = 0.72 \\times 50 = 36$ W. Trap 1: using $H_c B_r = 900$ J m$^{-3}$ (one quadrant only) gives 9 W. Trap 2: forgetting the kilo in $H_c$ gives 0.036 W. Note the loop area is a LOSS per cycle, so the power scales linearly with frequency, which is why laminated cores are rated by frequency.",
      "tags": [
        "hysteresis loss",
        "B-H loop area",
        "coercivity",
        "remanence"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-03",
      "n": 3,
      "lane": "solid",
      "sub": "phonons",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure shows the phonon contribution to the heat capacity of a TWO-dimensional crystal on log-log axes. At low temperature the plot is a straight line of slope marked $?$, and at high temperature it saturates. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 470 254\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"254\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">phonon heat capacity of a 2D crystal (log-log)</text><g stroke=\"#1b2836\" stroke-width=\"1\"><path d=\"M112.0,175.0 L440,175.0\"/><path d=\"M112.0,145.0 L440,145.0\"/><path d=\"M112.0,115.0 L440,115.0\"/><path d=\"M112.0,85.0 L440,85.0\"/><path d=\"M176.0,205.0 L176.0,46\"/><path d=\"M240.0,205.0 L240.0,46\"/><path d=\"M304.0,205.0 L304.0,46\"/><path d=\"M368.0,205.0 L368.0,46\"/></g><g stroke=\"#8aa0b5\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M112.0,205.0 L440,205.0\"/><path d=\"M112.0,205.0 L112.0,46\"/></g><polyline points=\"120.0,197.0 251.2,74.0\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><path d=\"M251.2,74.0 C287.2,56.0 325.2,49.0 432.0,48.0\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><path d=\"M112.0,48.0 L440,48.0\" stroke=\"#9ad7a8\" stroke-width=\"1.4\" stroke-dasharray=\"6 4\"/><text x=\"360\" y=\"42.0\" fill=\"#9ad7a8\" font-size=\"11\" text-anchor=\"middle\">classical limit</text><g stroke=\"#e3bd6e\" stroke-width=\"1.6\" fill=\"none\"><path d=\"M144.0,167.0 L208.0,167.0\"/><path d=\"M208.0,167.0 L208.0,107.0\"/></g><text x=\"176.0\" y=\"183.0\" fill=\"#e3bd6e\" font-size=\"12\" text-anchor=\"middle\">1 decade</text><text x=\"216.0\" y=\"137.0\" fill=\"#e3bd6e\" font-size=\"13\">?</text><text x=\"276\" y=\"228\" fill=\"#b6c2cf\" font-size=\"12\" text-anchor=\"middle\">log T</text><text x=\"30\" y=\"122\" fill=\"#b6c2cf\" font-size=\"12\" transform=\"rotate(-90 30,122)\" text-anchor=\"middle\">log C</text><text x=\"276\" y=\"244\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">gridlines are one decade apart on both axes</text></svg>",
      "figCaption": "Log-log plot of phonon heat capacity for a 2D crystal.",
      "opts": [
        "The low-temperature slope would still be $2$ if the crystal were three-dimensional",
        "The marked low-temperature slope is $2$, i.e. $C \\propto T^{2}$",
        "The saturation value is the Dulong-Petit limit $2Nk_B$ per atom in 2D",
        "In $d$ dimensions the low-temperature Debye heat capacity behaves as $C \\propto T^{\\,d}$"
      ],
      "ans": [
        1,
        2,
        3
      ],
      "sol": "In the Debye model the low-temperature heat capacity comes from long-wavelength acoustic phonons with $\\omega = v k$. The number of modes below $\\omega$ scales as the volume of a $d$-dimensional ball in $k$-space, $\\propto k^{d}$, so the density of states is $g(\\omega) \\propto \\omega^{d-1}$. Each mode contributes appreciably only if $\\hbar\\omega \\lesssim k_BT$, and carrying out the standard integral gives $C \\propto T^{\\,d}$. Option D states this general result and is correct; in $d = 2$ it gives $C \\propto T^{2}$, so the marked slope on a log-log plot is exactly 2 and Option B is correct. At high temperature every mode carries $k_B$ by equipartition; a 2D crystal has $2N$ vibrational modes, so $C \\to 2Nk_B$, and Option C is correct. Option A is the trap: in three dimensions the same argument gives the familiar $C \\propto T^{3}$ law, slope 3, not 2. The dimensionality enters through the phase-space counting, not through the dispersion.",
      "tags": [
        "2D Debye model",
        "dimensionality",
        "T^d law",
        "Dulong-Petit"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-04",
      "n": 4,
      "lane": "solid",
      "sub": "crystallography",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure is an X-ray powder pattern of a cubic metal taken with Cu-K$\\alpha$ radiation, $\\lambda = 1.54$ A. The reflections are indexed as shown, and the FIRST reflection $(110)$ occurs at $2\\theta = 44.0^\\circ$. The cubic lattice parameter $a$ in angstroms is",
      "figSvg": "<svg viewBox=\"0 0 480 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"480\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"240\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">X-ray powder pattern of a cubic metal</text><g stroke=\"#8aa0b5\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M90,200 L460,200\"/><path d=\"M90,200 L90,50\"/></g><path d=\"M135.8,200.0 L135.8,60.0\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"135.8\" y=\"54.0\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">110</text><path d=\"M201.2,200.0 L201.2,123.0\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"201.2\" y=\"117.0\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">200</text><path d=\"M256.6,200.0 L256.6,102.0\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"256.6\" y=\"96.0\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">211</text><path d=\"M309.4,200.0 L309.4,155.2\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"309.4\" y=\"149.2\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">220</text><path d=\"M364.2,200.0 L364.2,144.0\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"364.2\" y=\"138.0\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">310</text><path d=\"M427.6,200.0 L427.6,174.8\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><text x=\"427.6\" y=\"168.8\" fill=\"#b6c2cf\" font-size=\"10\" text-anchor=\"middle\">222</text><circle cx=\"135.8\" cy=\"60.0\" r=\"4\" fill=\"#e3bd6e\"/><text x=\"201.8\" y=\"44.0\" fill=\"#e3bd6e\" font-size=\"11\" text-anchor=\"middle\">first reflection, 2&#952; = 44.0&#176;</text><g fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\"><text x=\"90\" y=\"218\">30</text><text x=\"450\" y=\"218\">140</text></g><text x=\"240\" y=\"238\" fill=\"#b6c2cf\" font-size=\"12\" text-anchor=\"middle\">2&#952; (degrees)</text><text x=\"30\" y=\"125\" fill=\"#b6c2cf\" font-size=\"12\" transform=\"rotate(-90 30,125)\" text-anchor=\"middle\">intensity</text></svg>",
      "figCaption": "Indexed powder diffraction pattern of a body-centred cubic metal.",
      "opts": [],
      "ans": "2.88 to 2.94",
      "sol": "Bragg's law is $\\lambda = 2 d_{hkl}\\sin\\theta$, and for a cubic lattice $d_{hkl} = a/\\sqrt{h^{2}+k^{2}+l^{2}}$. Combining, $a = \\dfrac{\\lambda\\sqrt{h^{2}+k^{2}+l^{2}}}{2\\sin\\theta}$. The first peak is indexed $(110)$, so $\\sqrt{h^2+k^2+l^2} = \\sqrt{2}$. The peak is quoted as $2\\theta = 44.0^\\circ$, hence $\\theta = 22.0^\\circ$ and $\\sin\\theta = 0.3746$. Then $d_{110} = 1.54/(2\\times0.3746) = 2.056$ A and $a = \\sqrt{2}\\times 2.056 = 2.91$ A. Trap 1: using $2\\theta$ in place of $\\theta$ gives $\\sin 44^\\circ = 0.6947$ and $a = 1.57$ A. Trap 2: forgetting the $\\sqrt{2}$, i.e. treating the first line as $(100)$, gives 2.06 A. The indexing matters: the allowed reflections here have $h+k+l$ even, the signature of a BCC lattice, so the first line cannot be $(100)$. The observed $\\sin^{2}\\theta$ ratios $1:2:3:4:5:6$ confirm this.",
      "tags": [
        "Bragg law",
        "powder diffraction",
        "cubic indexing",
        "systematic absences"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-05",
      "n": 5,
      "lane": "solid",
      "sub": "band structure",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The square shown is the first Brillouin zone of a 2D square lattice of constant $a$; $\\Gamma$ is the zone centre, $X$ the midpoint of an edge and $M$ a corner. In the empty-lattice (free-electron) approximation $E = \\hbar^{2}k^{2}/2m$, the ratio $E(M)/E(X)$ is",
      "figSvg": "<svg viewBox=\"0 0 470 262\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"262\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">free-electron bands of a 2D square lattice</text><g stroke=\"#1b2836\" stroke-width=\"1\"><path d=\"M146.0,130.0 L318.0,130.0\"/><path d=\"M232.0,44.0 L232.0,216.0\"/></g><path d=\"M146.0,216.0 L318.0,216.0 L318.0,44.0 L146.0,44.0 Z\" fill=\"#7ec8ff\" fill-opacity=\"0.10\" stroke=\"#8aa0b5\" stroke-width=\"1.8\"/><path d=\"M232.0,130.0 L318.0,130.0\" stroke=\"#e3bd6e\" stroke-width=\"2\" stroke-dasharray=\"5 3\"/><path d=\"M318.0,130.0 L318.0,44.0\" stroke=\"#e3bd6e\" stroke-width=\"2\" stroke-dasharray=\"5 3\"/><circle cx=\"232.0\" cy=\"130.0\" r=\"5\" fill=\"#e3bd6e\"/><circle cx=\"318.0\" cy=\"130.0\" r=\"5\" fill=\"#9ad7a8\"/><circle cx=\"318.0\" cy=\"44.0\" r=\"5\" fill=\"#ff8aa0\"/><text x=\"216.0\" y=\"135.0\" fill=\"#e3bd6e\" font-size=\"13\">&#915;</text><text x=\"327.0\" y=\"135.0\" fill=\"#9ad7a8\" font-size=\"13\">X</text><text x=\"327.0\" y=\"48.0\" fill=\"#ff8aa0\" font-size=\"13\">M</text><text x=\"275.0\" y=\"147.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">&#960;/a</text><text x=\"192.0\" y=\"234.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">first Brillouin zone</text><text x=\"330.0\" y=\"152.0\" fill=\"#b6c2cf\" font-size=\"11\">k_x</text><text x=\"222.0\" y=\"36.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"end\">k_y</text><text x=\"398\" y=\"196\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">empty lattice</text><text x=\"398\" y=\"214\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">E = &#8463;&#178;k&#178;/2m</text><text x=\"235\" y=\"252\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">&#915; zone centre, X edge midpoint, M corner</text></svg>",
      "figCaption": "First Brillouin zone of a 2D square lattice with the points Gamma, X and M.",
      "opts": [
        "$\\sqrt{2}$",
        "$1$",
        "$2$",
        "$4$"
      ],
      "ans": 2,
      "sol": "Place $\\Gamma$ at the origin. The zone boundary of a square lattice of constant $a$ lies at $\\pm\\pi/a$ in each direction. The edge midpoint is $X = (\\pi/a,\\,0)$, so $k_X^{2} = (\\pi/a)^{2}$. The corner is $M = (\\pi/a,\\,\\pi/a)$, so $k_M^{2} = (\\pi/a)^{2} + (\\pi/a)^{2} = 2(\\pi/a)^{2}$. Since the empty-lattice energy is proportional to $k^{2}$, $E(M)/E(X) = k_M^{2}/k_X^{2} = 2$, which is Option C. Option A is the classic trap: $\\sqrt{2}$ is the ratio of the LENGTHS $|k_M|/|k_X|$, not of the energies, and the energy goes as the SQUARE of the wavevector. Option D would follow from squaring twice. Option B would require the corner and the edge midpoint to be equidistant from $\\Gamma$, which the figure plainly contradicts.",
      "tags": [
        "Brillouin zone",
        "empty lattice",
        "high-symmetry points",
        "2D square lattice"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF11-06",
      "n": 6,
      "lane": "solid",
      "sub": "Fermi surface",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure shows the Fermi circle of a 2D free-electron metal drawn inside the square first Brillouin zone; the circle lies entirely within the zone. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 470 255\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"255\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">Fermi circle inside the square Brillouin zone</text><g stroke=\"#8aa0b5\" stroke-width=\"1.6\" fill=\"none\"><path d=\"M140,205 L340,205 L340,55 L140,55 Z\"/></g><circle cx=\"240\" cy=\"130\" r=\"62\" fill=\"#7ec8ff\" fill-opacity=\"0.18\" stroke=\"#7ec8ff\" stroke-width=\"2.2\"/><circle cx=\"240\" cy=\"130\" r=\"3.6\" fill=\"#e3bd6e\"/><text x=\"232\" y=\"148\" fill=\"#e3bd6e\" font-size=\"12\">&#915;</text><path d=\"M240,130 L302,130\" stroke=\"#e3bd6e\" stroke-width=\"1.6\" stroke-dasharray=\"4 3\"/><text x=\"273\" y=\"120\" fill=\"#e3bd6e\" font-size=\"12\" text-anchor=\"middle\">k_F</text><path d=\"M340,86 L372,86\" stroke=\"#9ad7a8\" stroke-width=\"1.4\"/><text x=\"376\" y=\"90\" fill=\"#9ad7a8\" font-size=\"11\">zone edge &#960;/a</text><text x=\"235\" y=\"238\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">circle lies entirely within the zone</text></svg>",
      "figCaption": "Fermi circle contained within the square first Brillouin zone.",
      "opts": [
        "The metal has a partially filled band and therefore conducts",
        "Because the circle does not touch the zone boundary, the crystal potential can have no effect anywhere on the Fermi surface",
        "For free electrons in 2D the density of states is independent of energy",
        "The Fermi wavevector satisfies $k_F = \\sqrt{2\\pi n}$ with $n$ the areal electron density"
      ],
      "ans": [
        0,
        2,
        3
      ],
      "sol": "Option A is correct: states inside the circle are occupied and those just outside are empty, within the same band, which is the definition of a partially filled band and hence metallic conduction. Option C is correct and is special to two dimensions. With $E = \\hbar^{2}k^{2}/2m$, the number of states up to $k$ is $N = 2\\times \\pi k^{2}/(2\\pi/L)^{2}$, giving $g(E) = m/(\\pi\\hbar^{2})$, a constant. Option D is correct: setting $n = k_F^{2}/2\\pi$ from the same counting and inverting gives $k_F = \\sqrt{2\\pi n}$. Option B is the trap. A weak periodic potential distorts states most strongly where they are degenerate, i.e. at the zone boundary, but it also mixes plane waves everywhere else at second order, shifting energies and making the true constant-energy contour non-circular. Saying the potential can have NO effect anywhere is too strong; the correct statement is that no gap OPENS on this Fermi surface because it never reaches the boundary.",
      "tags": [
        "2D Fermi surface",
        "density of states",
        "Brillouin zone",
        "nearly free electrons"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-07",
      "n": 7,
      "lane": "classical",
      "sub": "oscillations",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "The amplitude resonance curve of a lightly damped driven oscillator is shown. The peak sits at $\\omega_0 = 400$ rad s$^{-1}$ and the two marked points, where the amplitude has fallen to $A_{\\max}/\\sqrt{2}$, are at $386.9$ and $411.9$ rad s$^{-1}$. The quality factor $Q$ of the oscillator is",
      "figSvg": "<svg viewBox=\"0 0 470 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">amplitude resonance of a driven oscillator</text><g stroke=\"#8aa0b5\" stroke-width=\"1.4\" fill=\"none\"><path d=\"M95,205 L450,205\"/><path d=\"M95,205 L95,50\"/></g><polyline points=\"95.0,185.3 95.9,185.2 96.8,185.1 97.6,185.0 98.5,184.9 99.4,184.8 100.3,184.7 101.1,184.6 102.0,184.5 102.9,184.4 103.8,184.3 104.6,184.2 105.5,184.1 106.4,184.0 107.3,183.9 108.2,183.8 109.0,183.7 109.9,183.6 110.8,183.4 111.7,183.3 112.5,183.2 113.4,183.1 114.3,183.0 115.2,182.9 116.1,182.7 116.9,182.6 117.8,182.5 118.7,182.4 119.6,182.2 120.4,182.1 121.3,182.0 122.2,181.9 123.1,181.7 123.9,181.6 124.8,181.4 125.7,181.3 126.6,181.2 127.5,181.0 128.3,180.9 129.2,180.7 130.1,180.6 131.0,180.4 131.8,180.3 132.7,180.1 133.6,180.0 134.5,179.8 135.4,179.6 136.2,179.5 137.1,179.3 138.0,179.1 138.9,179.0 139.7,178.8 140.6,178.6 141.5,178.4 142.4,178.3 143.2,178.1 144.1,177.9 145.0,177.7 145.9,177.5 146.8,177.3 147.6,177.1 148.5,176.9 149.4,176.7 150.3,176.5 151.1,176.3 152.0,176.0 152.9,175.8 153.8,175.6 154.6,175.4 155.5,175.1 156.4,174.9 157.3,174.7 158.2,174.4 159.0,174.2 159.9,173.9 160.8,173.7 161.7,173.4 162.5,173.1 163.4,172.9 164.3,172.6 165.2,172.3 166.1,172.0 166.9,171.7 167.8,171.4 168.7,171.1 169.6,170.8 170.4,170.5 171.3,170.2 172.2,169.9 173.1,169.5 173.9,169.2 174.8,168.8 175.7,168.5 176.6,168.1 177.5,167.7 178.3,167.4 179.2,167.0 180.1,166.6 181.0,166.2 181.8,165.8 182.7,165.4 183.6,164.9 184.5,164.5 185.4,164.0 186.2,163.6 187.1,163.1 188.0,162.6 188.9,162.1 189.7,161.6 190.6,161.1 191.5,160.6 192.4,160.0 193.2,159.5 194.1,158.9 195.0,158.3 195.9,157.7 196.8,157.1 197.6,156.5 198.5,155.8 199.4,155.2 200.3,154.5 201.1,153.8 202.0,153.1 202.9,152.3 203.8,151.6 204.6,150.8 205.5,150.0 206.4,149.2 207.3,148.3 208.2,147.4 209.0,146.5 209.9,145.6 210.8,144.7 211.7,143.7 212.5,142.6 213.4,141.6 214.3,140.5 215.2,139.4 216.1,138.3 216.9,137.1 217.8,135.9 218.7,134.6 219.6,133.3 220.4,131.9 221.3,130.6 222.2,129.1 223.1,127.6 223.9,126.1 224.8,124.5 225.7,122.9 226.6,121.2 227.5,119.5 228.3,117.7 229.2,115.9 230.1,114.0 231.0,112.1 231.8,110.1 232.7,108.0 233.6,106.0 234.5,103.8 235.4,101.6 236.2,99.4 237.1,97.2 238.0,94.9 238.9,92.6 239.7,90.3 240.6,88.0 241.5,85.7 242.4,83.4 243.2,81.2 244.1,79.1 245.0,77.1 245.9,75.1 246.8,73.3 247.6,71.7 248.5,70.2 249.4,68.9 250.3,67.9 251.1,67.0 252.0,66.5 252.9,66.2 253.8,66.1 254.6,66.3 255.5,66.8 256.4,67.6 257.3,68.6 258.2,69.8 259.0,71.3 259.9,72.9 260.8,74.7 261.7,76.7 262.5,78.8 263.4,81.0 264.3,83.2 265.2,85.6 266.1,87.9 266.9,90.3 267.8,92.7 268.7,95.1 269.6,97.5 270.4,99.9 271.3,102.2 272.2,104.5 273.1,106.8 273.9,109.0 274.8,111.2 275.7,113.3 276.6,115.3 277.5,117.3 278.3,119.2 279.2,121.1 280.1,122.9 281.0,124.7 281.8,126.4 282.7,128.1 283.6,129.7 284.5,131.3 285.4,132.8 286.2,134.2 287.1,135.6 288.0,137.0 288.9,138.3 289.7,139.6 290.6,140.9 291.5,142.1 292.4,143.2 293.2,144.4 294.1,145.5 295.0,146.5 295.9,147.6 296.8,148.6 297.6,149.5 298.5,150.5 299.4,151.4 300.3,152.3 301.1,153.2 302.0,154.0 302.9,154.8 303.8,155.6 304.6,156.4 305.5,157.1 306.4,157.9 307.3,158.6 308.2,159.3 309.0,159.9 309.9,160.6 310.8,161.2 311.7,161.8 312.5,162.4 313.4,163.0 314.3,163.6 315.2,164.2 316.1,164.7 316.9,165.3 317.8,165.8 318.7,166.3 319.6,166.8 320.4,167.3 321.3,167.7 322.2,168.2 323.1,168.7 323.9,169.1 324.8,169.5 325.7,170.0 326.6,170.4 327.5,170.8 328.3,171.2 329.2,171.6 330.1,172.0 331.0,172.3 331.8,172.7 332.7,173.1 333.6,173.4 334.5,173.7 335.4,174.1 336.2,174.4 337.1,174.7 338.0,175.1 338.9,175.4 339.7,175.7 340.6,176.0 341.5,176.3 342.4,176.6 343.2,176.8 344.1,177.1 345.0,177.4 345.9,177.7 346.8,177.9 347.6,178.2 348.5,178.4 349.4,178.7 350.3,178.9 351.1,179.2 352.0,179.4 352.9,179.7 353.8,179.9 354.6,180.1 355.5,180.3 356.4,180.5 357.3,180.8 358.2,181.0 359.0,181.2 359.9,181.4 360.8,181.6 361.7,181.8 362.5,182.0 363.4,182.2 364.3,182.4 365.2,182.6 366.1,182.7 366.9,182.9 367.8,183.1 368.7,183.3 369.6,183.5 370.4,183.6 371.3,183.8 372.2,184.0 373.1,184.1 373.9,184.3 374.8,184.4 375.7,184.6 376.6,184.8 377.5,184.9 378.3,185.1 379.2,185.2 380.1,185.3 381.0,185.5 381.8,185.6 382.7,185.8 383.6,185.9 384.5,186.1 385.4,186.2 386.2,186.3 387.1,186.5 388.0,186.6 388.9,186.7 389.7,186.8 390.6,187.0 391.5,187.1 392.4,187.2 393.2,187.3 394.1,187.5 395.0,187.6 395.9,187.7 396.8,187.8 397.6,187.9 398.5,188.0 399.4,188.1 400.3,188.2 401.1,188.4 402.0,188.5 402.9,188.6 403.8,188.7 404.6,188.8 405.5,188.9 406.4,189.0 407.3,189.1 408.2,189.2 409.0,189.3 409.9,189.4 410.8,189.5 411.7,189.6 412.5,189.7 413.4,189.7 414.3,189.8 415.2,189.9 416.1,190.0 416.9,190.1 417.8,190.2 418.7,190.3 419.6,190.4 420.4,190.4 421.3,190.5 422.2,190.6 423.1,190.7 423.9,190.8 424.8,190.9 425.7,190.9 426.6,191.0 427.5,191.1 428.3,191.2 429.2,191.3 430.1,191.3 431.0,191.4 431.8,191.5 432.7,191.6 433.6,191.6 434.5,191.7 435.4,191.8 436.2,191.8 437.1,191.9 438.0,192.0 438.9,192.0 439.7,192.1 440.6,192.2 441.5,192.2 442.4,192.3 443.2,192.4 444.1,192.4 445.0,192.5\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><path d=\"M233.2,106.8 L273.1,106.8\" stroke=\"#e3bd6e\" stroke-width=\"1.4\" stroke-dasharray=\"5 3\"/><circle cx=\"233.2\" cy=\"106.8\" r=\"4\" fill=\"#e3bd6e\"/><circle cx=\"273.1\" cy=\"106.8\" r=\"4\" fill=\"#e3bd6e\"/><path d=\"M254.1,205 L254.1,66.1\" stroke=\"#9ad7a8\" stroke-width=\"1.2\" stroke-dasharray=\"3 3\"/><circle cx=\"254.1\" cy=\"66.1\" r=\"4.2\" fill=\"#9ad7a8\"/><text x=\"258.1\" y=\"54.1\" fill=\"#9ad7a8\" font-size=\"11\" text-anchor=\"middle\">peak at 400 rad/s</text><text x=\"221.2\" y=\"110.8\" fill=\"#e3bd6e\" font-size=\"11\" text-anchor=\"end\">A_max/&#8730;2</text><text x=\"233.2\" y=\"225\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">386.9</text><text x=\"273.1\" y=\"225\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">411.9</text><text x=\"235\" y=\"242\" fill=\"#b6c2cf\" font-size=\"12\" text-anchor=\"middle\">drive frequency &#969; (rad/s)</text><text x=\"32\" y=\"128\" fill=\"#b6c2cf\" font-size=\"12\" transform=\"rotate(-90 32,128)\" text-anchor=\"middle\">amplitude</text></svg>",
      "figCaption": "Resonance curve with the half-power points marked.",
      "opts": [],
      "ans": "15.0 to 17.0",
      "sol": "For a lightly damped oscillator the quality factor is the ratio of the resonant frequency to the full width of the resonance measured between the half-power points, $Q = \\omega_0/\\Delta\\omega$. The marked points are exactly the half-power (or $-3$ dB) points, since the power goes as the square of the amplitude and $(1/\\sqrt{2})^{2} = 1/2$. The width is $\\Delta\\omega = 411.9 - 386.9 = 25.0$ rad s$^{-1}$. Hence $Q = 400/25.0 = 16$. Trap 1: using the HALF width $12.5$ rad s$^{-1}$ gives 32, double the correct value. Trap 2: reading the marked amplitude as half rather than $1/\\sqrt{2}$ of the peak gives a different width and a wrong $Q$; the $1/\\sqrt{2}$ amplitude is what corresponds to half POWER. As a check, $Q = 16$ implies a damping constant $\\gamma = \\omega_0/Q = 25$ s$^{-1}$, consistent with the width read off the figure.",
      "tags": [
        "quality factor",
        "resonance width",
        "half-power points",
        "damped oscillator"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-08",
      "n": 8,
      "lane": "classical",
      "sub": "rigid body",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "A uniform disc of mass $M = 2.0$ kg and radius $R = 0.30$ m has a thin uniform rod of mass $m = 1.0$ kg and length $L = 0.60$ m rigidly fixed along a radius produced, so that the rod runs from the rim outward, as shown. The moment of inertia of the whole body about the axis through the disc centre perpendicular to the page, in kg m$^{2}$, is",
      "figSvg": "<svg viewBox=\"0 0 470 250\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"250\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">disc with a rod fixed along a radius</text><circle cx=\"200\" cy=\"140\" r=\"72\" fill=\"#7ec8ff\" fill-opacity=\"0.16\" stroke=\"#7ec8ff\" stroke-width=\"2.2\"/><circle cx=\"200\" cy=\"140\" r=\"4\" fill=\"#e3bd6e\"/><path d=\"M272,140 L416,140\" stroke=\"#9ad7a8\" stroke-width=\"7\" stroke-linecap=\"round\"/><path d=\"M200,140 L272,140\" stroke=\"#e3bd6e\" stroke-width=\"1.4\" stroke-dasharray=\"4 3\"/><text x=\"236\" y=\"132\" fill=\"#e3bd6e\" font-size=\"12\" text-anchor=\"middle\">R</text><text x=\"344\" y=\"128\" fill=\"#9ad7a8\" font-size=\"12\" text-anchor=\"middle\">L</text><text x=\"200\" y=\"52\" fill=\"#7ec8ff\" font-size=\"12\" text-anchor=\"middle\">disc, mass M</text><text x=\"344\" y=\"163\" fill=\"#9ad7a8\" font-size=\"12\" text-anchor=\"middle\">rod, mass m</text><circle cx=\"200\" cy=\"140\" r=\"11\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.4\"/><text x=\"200\" y=\"230\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">axis through the centre, perpendicular to the page</text></svg>",
      "figCaption": "Uniform disc with a rod fixed radially outward from the rim.",
      "opts": [],
      "ans": "0.46 to 0.50",
      "sol": "Moments of inertia about a common axis simply add. Disc about its own centre, perpendicular axis: $I_{\\text{disc}} = \\tfrac12 MR^{2} = \\tfrac12(2.0)(0.30)^{2} = 0.090$ kg m$^{2}$. For the rod, note carefully that it does NOT start at the axis: it runs from $r = R = 0.30$ m to $r = R + L = 0.90$ m. Integrating directly with linear density $m/L$, $I_{\\text{rod}} = \\int_{R}^{R+L} \\frac{m}{L} r^{2}\\,dr = \\frac{m}{3L}\\left[(R+L)^{3} - R^{3}\\right]$. Numerically $\\frac{1.0}{3(0.60)}\\left[0.729 - 0.027\\right] = 0.390$ kg m$^{2}$. Equivalently, by the parallel-axis theorem about the rod's own centre at $R + L/2 = 0.60$ m: $\\tfrac{1}{12}(1.0)(0.60)^{2} + (1.0)(0.60)^{2} = 0.030 + 0.360 = 0.390$, which agrees. Total $I = 0.090 + 0.390 = 0.48$ kg m$^{2}$. Trap: using $\\tfrac13 mL^{2} = 0.12$ for the rod, the formula for a rod pivoted at ITS OWN end, ignores that the rod is displaced by $R$ from the axis and gives 0.21.",
      "tags": [
        "moment of inertia",
        "parallel axis theorem",
        "composite body",
        "integration"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-09",
      "n": 9,
      "lane": "classical",
      "sub": "normal modes",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "The figure shows the three normal modes of a linear symmetric triatomic molecule (outer masses $m$, central mass $M$, springs of stiffness $k$), restricted to motion along the axis. Arrows give the instantaneous displacements. Which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 470 275\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"275\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">normal modes of a linear triatomic molecule</text><path d=\"M170.0,78.0 L172.4,86.0 L177.2,70.0 L182.1,86.0 L186.9,70.0 L191.8,86.0 L196.6,70.0 L201.4,86.0 L206.2,70.0 L211.1,86.0 L215.9,70.0 L220.8,86.0 L225.6,70.0 L228.0,78.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><path d=\"M272.0,78.0 L274.4,86.0 L279.2,70.0 L284.1,86.0 L288.9,70.0 L293.8,86.0 L298.6,70.0 L303.4,86.0 L308.2,70.0 L313.1,86.0 L317.9,70.0 L322.8,86.0 L327.6,70.0 L330.0,78.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><circle cx=\"150\" cy=\"78\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M132,78 L112,78\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M104,78 L112,73 L112,83 Z\" fill=\"#e3bd6e\"/><circle cx=\"250\" cy=\"78\" r=\"14\" fill=\"#ff8aa0\" fill-opacity=\"0.25\" stroke=\"#ff8aa0\" stroke-width=\"1.8\"/><circle cx=\"350\" cy=\"78\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M368,78 L388,78\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M396,78 L388,73 L388,83 Z\" fill=\"#e3bd6e\"/><text x=\"30\" y=\"82\" fill=\"#e6edf3\" font-size=\"12\">mode 1</text><path d=\"M170.0,150.0 L172.4,158.0 L177.2,142.0 L182.1,158.0 L186.9,142.0 L191.8,158.0 L196.6,142.0 L201.4,158.0 L206.2,142.0 L211.1,158.0 L215.9,142.0 L220.8,158.0 L225.6,142.0 L228.0,150.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><path d=\"M272.0,150.0 L274.4,158.0 L279.2,142.0 L284.1,158.0 L288.9,142.0 L293.8,158.0 L298.6,142.0 L303.4,158.0 L308.2,142.0 L313.1,158.0 L317.9,142.0 L322.8,158.0 L327.6,142.0 L330.0,150.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><circle cx=\"150\" cy=\"150\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M168,150 L188,150\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M196,150 L188,145 L188,155 Z\" fill=\"#e3bd6e\"/><circle cx=\"250\" cy=\"150\" r=\"14\" fill=\"#ff8aa0\" fill-opacity=\"0.25\" stroke=\"#ff8aa0\" stroke-width=\"1.8\"/><path d=\"M268,150 L288,150\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M296,150 L288,145 L288,155 Z\" fill=\"#e3bd6e\"/><circle cx=\"350\" cy=\"150\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M368,150 L388,150\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M396,150 L388,145 L388,155 Z\" fill=\"#e3bd6e\"/><text x=\"30\" y=\"154\" fill=\"#e6edf3\" font-size=\"12\">mode 2</text><path d=\"M170.0,230.0 L172.4,238.0 L177.2,222.0 L182.1,238.0 L186.9,222.0 L191.8,238.0 L196.6,222.0 L201.4,238.0 L206.2,222.0 L211.1,238.0 L215.9,222.0 L220.8,238.0 L225.6,222.0 L228.0,230.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><path d=\"M272.0,230.0 L274.4,238.0 L279.2,222.0 L284.1,238.0 L288.9,222.0 L293.8,238.0 L298.6,222.0 L303.4,238.0 L308.2,222.0 L313.1,238.0 L317.9,222.0 L322.8,238.0 L327.6,222.0 L330.0,230.0\" stroke=\"#b6c2cf\" stroke-width=\"1.7\" fill=\"none\"/><circle cx=\"150\" cy=\"230\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M168,230 L188,230\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M196,230 L188,225 L188,235 Z\" fill=\"#e3bd6e\"/><circle cx=\"250\" cy=\"230\" r=\"14\" fill=\"#ff8aa0\" fill-opacity=\"0.25\" stroke=\"#ff8aa0\" stroke-width=\"1.8\"/><path d=\"M232,230 L212,230\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M204,230 L212,225 L212,235 Z\" fill=\"#e3bd6e\"/><circle cx=\"350\" cy=\"230\" r=\"14\" fill=\"#7ec8ff\" fill-opacity=\"0.25\" stroke=\"#7ec8ff\" stroke-width=\"1.8\"/><path d=\"M368,230 L388,230\" stroke=\"#e3bd6e\" stroke-width=\"2.2\"/><path d=\"M396,230 L388,225 L388,235 Z\" fill=\"#e3bd6e\"/><text x=\"30\" y=\"234\" fill=\"#e6edf3\" font-size=\"12\">mode 3</text><text x=\"235\" y=\"44\" fill=\"#b6c2cf\" font-size=\"10.5\" text-anchor=\"middle\">outer masses m, central mass M, springs k; arrows show instantaneous displacement</text></svg>",
      "figCaption": "The three longitudinal normal modes of a linear symmetric triatomic molecule.",
      "opts": [
        "Mode 2, in which all three atoms move together, has $\\omega = 0$ and is a pure translation",
        "Mode 1, in which the central atom is at rest, has $\\omega^{2} = k/m$",
        "The three angular frequencies are in the ratio $1 : 2 : 3$",
        "Mode 3 has $\\omega^{2} = \\dfrac{k}{m}\\left(1 + \\dfrac{2m}{M}\\right)$"
      ],
      "ans": [
        0,
        1,
        3
      ],
      "sol": "Write the equations of motion for displacements $x_1, x_2, x_3$ and solve the eigenvalue problem for $\\mathbf{M}^{-1}\\mathbf{K}$. The three eigenvalues are $\\omega^{2} = 0$, $\\omega^{2} = k/m$ and $\\omega^{2} = \\dfrac{k}{m} + \\dfrac{2k}{M}$. Option A is correct: the uniform-translation mode costs no spring energy, so $\\omega = 0$; it is the zero mode guaranteed by momentum conservation. Option B is correct: if the heavy central atom stays fixed, each outer mass is a single mass on a single spring, giving $\\omega^{2} = k/m$. This is the symmetric stretch. Option D is correct: factorising the third eigenvalue, $\\dfrac{k}{m} + \\dfrac{2k}{M} = \\dfrac{k}{m}\\left(1 + \\dfrac{2m}{M}\\right)$, the asymmetric stretch, which always lies HIGHEST because the central atom recoils against both springs. Option C is the trap: normal-mode frequencies of a mass-spring chain are not in integer ratios. For CO$_2$ ($m = 16$, $M = 12$) the two non-zero frequencies are in the ratio $\\sqrt{1 + 32/12} = 1.91$, not 2.",
      "tags": [
        "normal modes",
        "triatomic molecule",
        "zero mode",
        "eigenvalue problem"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-10",
      "n": 10,
      "lane": "classical",
      "sub": "statics",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A uniform ladder leans at $60^\\circ$ to the horizontal against a FRICTIONLESS vertical wall, with friction coefficient $\\mu$ at the floor, as shown. The minimum $\\mu$ for which the ladder does not slip is",
      "figSvg": "<svg viewBox=\"0 0 470 262\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"262\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">ladder leaning against a smooth wall</text><path d=\"M110.0,42 L110.0,215.0\" stroke=\"#8aa0b5\" stroke-width=\"3\"/><path d=\"M98.0,215.0 L430,215.0\" stroke=\"#8aa0b5\" stroke-width=\"3\"/><g stroke=\"#8aa0b5\" stroke-width=\"1\" opacity=\"0.5\"><path d=\"M122,215.0 L113,225.0\"/><path d=\"M144,215.0 L135,225.0\"/><path d=\"M166,215.0 L157,225.0\"/><path d=\"M188,215.0 L179,225.0\"/><path d=\"M210,215.0 L201,225.0\"/><path d=\"M232,215.0 L223,225.0\"/><path d=\"M254,215.0 L245,225.0\"/><path d=\"M276,215.0 L267,225.0\"/><path d=\"M298,215.0 L289,225.0\"/><path d=\"M320,215.0 L311,225.0\"/><path d=\"M342,215.0 L333,225.0\"/><path d=\"M364,215.0 L355,225.0\"/><path d=\"M386,215.0 L377,225.0\"/><path d=\"M408,215.0 L399,225.0\"/><path d=\"M110.0,52 L100.0,43\"/><path d=\"M110.0,74 L100.0,65\"/><path d=\"M110.0,96 L100.0,87\"/><path d=\"M110.0,118 L100.0,109\"/><path d=\"M110.0,140 L100.0,131\"/><path d=\"M110.0,162 L100.0,153\"/><path d=\"M110.0,184 L100.0,175\"/><path d=\"M110.0,206 L100.0,197\"/></g><path d=\"M110.0,58.0 L200.6,215.0\" stroke=\"#7ec8ff\" stroke-width=\"5.5\" stroke-linecap=\"round\"/><polyline points=\"154.6,215.0 154.7,213.8 154.7,212.5 154.8,211.3 154.9,210.1 155.1,208.8 155.2,207.6 155.5,206.4 155.7,205.2 156.0,204.0 156.3,202.8 156.6,201.6 157.0,200.4 157.4,199.3 157.9,198.1 158.3,197.0 158.8,195.8 159.4,194.7 159.9,193.6 160.5,192.5 161.1,191.5 161.8,190.4 162.4,189.4 163.1,188.4 163.9,187.4 164.6,186.4 165.4,185.4 166.2,184.5 167.0,183.6 167.9,182.7 168.8,181.8 169.7,181.0 170.6,180.2 171.6,179.4 172.5,178.6 173.5,177.9 174.5,177.1 175.5,176.5 176.6,175.8 177.6,175.2\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.7\"/><text x=\"174.7\" y=\"204.0\" fill=\"#e3bd6e\" font-size=\"13\" text-anchor=\"middle\">60&#176;</text><circle cx=\"155.3\" cy=\"136.5\" r=\"4.2\" fill=\"#9ad7a8\"/><path d=\"M155.3,136.5 L155.3,180.5\" stroke=\"#9ad7a8\" stroke-width=\"2.2\"/><path d=\"M155.3,182.5 l-4.5,-9 l9,0 Z\" fill=\"#9ad7a8\"/><text x=\"147.3\" y=\"166.5\" fill=\"#9ad7a8\" font-size=\"12\" text-anchor=\"end\">W</text><text x=\"169.3\" y=\"132.5\" fill=\"#9ad7a8\" font-size=\"11\">centre of mass</text><text x=\"352\" y=\"112\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">wall: frictionless</text><text x=\"352\" y=\"132\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">floor: friction &#956;</text><text x=\"235\" y=\"250\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">uniform ladder, on the verge of slipping</text></svg>",
      "figCaption": "Uniform ladder against a smooth wall, floor friction mu.",
      "opts": [
        "$\\dfrac{\\tan 60^\\circ}{2} \\approx 0.87$",
        "$\\dfrac{1}{2\\tan 60^\\circ} \\approx 0.29$",
        "$\\dfrac{1}{\\tan 60^\\circ} \\approx 0.58$",
        "$\\dfrac{1}{2\\sin 60^\\circ} \\approx 0.58$"
      ],
      "ans": 1,
      "sol": "Let the ladder have length $L$, weight $W$, and make angle $\\theta$ with the floor. Because the wall is frictionless it exerts only a horizontal normal force $N_w$. The floor exerts a normal force $N_f$ and friction $f$. Vertical equilibrium: $N_f = W$. Horizontal equilibrium: $f = N_w$. Take torques about the foot of the ladder. The weight acts at the midpoint, with moment arm $(L/2)\\cos\\theta$, and the wall force acts at the top, with moment arm $L\\sin\\theta$: $W\\,(L/2)\\cos\\theta = N_w\\,L\\sin\\theta$, so $N_w = \\tfrac{W}{2}\\cot\\theta$. At the verge of slipping $f = \\mu N_f$, giving $\\mu W = \\tfrac{W}{2}\\cot\\theta$ and hence $\\mu_{\\min} = \\dfrac{1}{2\\tan\\theta}$. At $\\theta = 60^\\circ$, $\\mu_{\\min} = 1/(2\\times1.732) = 0.29$, Option B. Option C drops the factor 2, which comes from the weight acting at the MIDPOINT rather than the top. Option A inverts the ratio. Option D uses $\\sin$ where the torque balance requires $\\cot$.",
      "tags": [
        "statics",
        "torque balance",
        "friction",
        "ladder problem"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AF11-11",
      "n": 11,
      "lane": "classical",
      "sub": "orbits",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "A satellite is transferred from a circular orbit of radius $r_1 = 7000$ km to a coplanar circular orbit of radius $r_2 = 42000$ km by a Hohmann transfer, as shown: the transfer ellipse touches the inner circle at periapsis and the outer circle at apoapsis. Taking $GM_\\oplus = 3.986\\times10^{5}$ km$^{3}$ s$^{-2}$, the TIME spent on the transfer ellipse, in hours, is",
      "figSvg": "<svg viewBox=\"0 0 500 268\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"500\" height=\"268\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"250\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">Hohmann transfer between circular orbits</text><polyline points=\"336.0,134.0 336.0,135.8 335.9,137.6 335.9,139.5 335.7,141.3 335.6,143.1 335.4,144.9 335.2,146.7 335.0,148.5 334.7,150.3 334.4,152.1 334.1,153.9 333.7,155.7 333.3,157.5 332.9,159.2 332.4,161.0 331.9,162.7 331.4,164.5 330.9,166.2 330.3,167.9 329.7,169.7 329.1,171.4 328.4,173.1 327.7,174.7 327.0,176.4 326.2,178.1 325.4,179.7 324.6,181.3 323.8,182.9 322.9,184.5 322.0,186.1 321.1,187.7 320.1,189.2 319.1,190.8 318.1,192.3 317.1,193.8 316.0,195.3 314.9,196.7 313.8,198.2 312.7,199.6 311.5,201.0 310.4,202.4 309.1,203.7 307.9,205.1 306.7,206.4 305.4,207.7 304.1,209.0 302.8,210.2 301.4,211.4 300.0,212.7 298.7,213.8 297.2,215.0 295.8,216.1 294.4,217.2 292.9,218.3 291.4,219.4 289.9,220.4 288.4,221.4 286.9,222.4 285.3,223.3 283.7,224.2 282.2,225.1 280.5,226.0 278.9,226.8 277.3,227.6 275.7,228.4 274.0,229.1 272.3,229.9 270.6,230.6 268.9,231.2 267.2,231.8 265.5,232.5 263.8,233.0 262.1,233.6 260.3,234.1 258.6,234.6 256.8,235.0 255.0,235.4 253.2,235.8 251.5,236.2 249.7,236.5 247.9,236.8 246.1,237.0 244.3,237.3 242.4,237.5 240.6,237.6 238.8,237.8 237.0,237.9 235.2,238.0 233.4,238.0 231.5,238.0 229.7,238.0 227.9,237.9 226.1,237.8 224.3,237.7 222.5,237.6 220.6,237.4 218.8,237.2 217.0,236.9 215.2,236.6 213.4,236.3 211.7,236.0 209.9,235.6 208.1,235.2 206.3,234.8 204.6,234.3 202.8,233.8 201.1,233.3 199.3,232.7 197.6,232.2 195.9,231.5 194.2,230.9 192.5,230.2 190.8,229.5 189.2,228.8 187.5,228.0 185.9,227.2 184.3,226.4 182.6,225.5 181.1,224.7 179.5,223.8 177.9,222.8 176.4,221.9 174.8,220.9 173.3,219.9 171.8,218.8 170.4,217.8 168.9,216.7 167.5,215.6 166.0,214.4 164.6,213.2 163.3,212.1 161.9,210.8 160.6,209.6 159.3,208.3 158.0,207.1 156.7,205.7 155.5,204.4 154.2,203.1 153.1,201.7 151.9,200.3 150.7,198.9 149.6,197.5 148.5,196.0 147.4,194.5 146.4,193.0 145.4,191.5 144.4,190.0 143.4,188.5 142.5,186.9 141.6,185.3 140.7,183.8 139.8,182.1 139.0,180.5 138.2,178.9 137.4,177.2 136.7,175.6 136.0,173.9 135.3,172.2 134.6,170.5 134.0,168.8 133.4,167.1 132.8,165.4 132.3,163.6 131.8,161.9 131.3,160.1 130.9,158.3 130.5,156.6 130.1,154.8 129.8,153.0 129.4,151.2 129.1,149.4 128.9,147.6 128.7,145.8 128.5,144.0 128.3,142.2 128.2,140.4 128.1,138.5 128.0,136.7 128.0,134.9 128.0,133.1 128.0,131.3 128.1,129.5 128.2,127.6 128.3,125.8 128.5,124.0 128.7,122.2 128.9,120.4 129.1,118.6 129.4,116.8 129.8,115.0 130.1,113.2 130.5,111.4 130.9,109.7 131.3,107.9 131.8,106.1 132.3,104.4 132.8,102.6 133.4,100.9 134.0,99.2 134.6,97.5 135.3,95.8 136.0,94.1 136.7,92.4 137.4,90.8 138.2,89.1 139.0,87.5 139.8,85.9 140.7,84.2 141.6,82.7 142.5,81.1 143.4,79.5 144.4,78.0 145.4,76.5 146.4,75.0 147.4,73.5 148.5,72.0 149.6,70.5 150.7,69.1 151.9,67.7 153.1,66.3 154.2,64.9 155.5,63.6 156.7,62.3 158.0,60.9 159.3,59.7 160.6,58.4 161.9,57.2 163.3,55.9 164.6,54.8 166.0,53.6 167.5,52.4 168.9,51.3 170.4,50.2 171.8,49.2 173.3,48.1 174.8,47.1 176.4,46.1 177.9,45.2 179.5,44.2 181.1,43.3 182.6,42.5 184.3,41.6 185.9,40.8 187.5,40.0 189.2,39.2 190.8,38.5 192.5,37.8 194.2,37.1 195.9,36.5 197.6,35.8 199.3,35.3 201.1,34.7 202.8,34.2 204.6,33.7 206.3,33.2 208.1,32.8 209.9,32.4 211.7,32.0 213.4,31.7 215.2,31.4 217.0,31.1 218.8,30.8 220.6,30.6 222.5,30.4 224.3,30.3 226.1,30.2 227.9,30.1 229.7,30.0 231.5,30.0 233.4,30.0 235.2,30.0 237.0,30.1 238.8,30.2 240.6,30.4 242.4,30.5 244.3,30.7 246.1,31.0 247.9,31.2 249.7,31.5 251.5,31.8 253.2,32.2 255.0,32.6 256.8,33.0 258.6,33.4 260.3,33.9 262.1,34.4 263.8,35.0 265.5,35.5 267.2,36.2 268.9,36.8 270.6,37.4 272.3,38.1 274.0,38.9 275.7,39.6 277.3,40.4 278.9,41.2 280.5,42.0 282.2,42.9 283.7,43.8 285.3,44.7 286.9,45.6 288.4,46.6 289.9,47.6 291.4,48.6 292.9,49.7 294.4,50.8 295.8,51.9 297.2,53.0 298.7,54.2 300.0,55.3 301.4,56.6 302.8,57.8 304.1,59.0 305.4,60.3 306.7,61.6 307.9,62.9 309.1,64.3 310.4,65.6 311.5,67.0 312.7,68.4 313.8,69.8 314.9,71.3 316.0,72.7 317.1,74.2 318.1,75.7 319.1,77.2 320.1,78.8 321.1,80.3 322.0,81.9 322.9,83.5 323.8,85.1 324.6,86.7 325.4,88.3 326.2,89.9 327.0,91.6 327.7,93.3 328.4,94.9 329.1,96.6 329.7,98.3 330.3,100.1 330.9,101.8 331.4,103.5 331.9,105.3 332.4,107.0 332.9,108.8 333.3,110.5 333.7,112.3 334.1,114.1 334.4,115.9 334.7,117.7 335.0,119.5 335.2,121.3 335.4,123.1 335.6,124.9 335.7,126.7 335.9,128.5 335.9,130.4 336.0,132.2 336.0,134.0\" fill=\"none\" stroke=\"#7ec8ff\" stroke-width=\"1.8\" stroke-dasharray=\"5 4\"/><polyline points=\"249.3,134.0 249.3,134.3 249.3,134.6 249.3,134.9 249.3,135.2 249.3,135.5 249.2,135.8 249.2,136.1 249.2,136.4 249.1,136.7 249.1,137.0 249.0,137.3 249.0,137.6 248.9,137.9 248.8,138.2 248.7,138.5 248.7,138.8 248.6,139.1 248.5,139.4 248.4,139.7 248.3,139.9 248.2,140.2 248.1,140.5 247.9,140.8 247.8,141.1 247.7,141.3 247.6,141.6 247.4,141.9 247.3,142.2 247.1,142.4 247.0,142.7 246.8,142.9 246.7,143.2 246.5,143.5 246.4,143.7 246.2,144.0 246.0,144.2 245.8,144.5 245.6,144.7 245.4,144.9 245.3,145.2 245.1,145.4 244.9,145.6 244.7,145.8 244.4,146.1 244.2,146.3 244.0,146.5 243.8,146.7 243.6,146.9 243.3,147.1 243.1,147.3 242.9,147.5 242.6,147.7 242.4,147.9 242.2,148.0 241.9,148.2 241.7,148.4 241.4,148.6 241.1,148.7 240.9,148.9 240.6,149.0 240.4,149.2 240.1,149.3 239.8,149.5 239.5,149.6 239.3,149.7 239.0,149.9 238.7,150.0 238.4,150.1 238.2,150.2 237.9,150.3 237.6,150.4 237.3,150.5 237.0,150.6 236.7,150.7 236.4,150.8 236.1,150.8 235.8,150.9 235.5,151.0 235.2,151.0 234.9,151.1 234.6,151.1 234.3,151.2 234.0,151.2 233.7,151.2 233.4,151.3 233.1,151.3 232.8,151.3 232.5,151.3 232.2,151.3 231.9,151.3 231.6,151.3 231.3,151.3 231.0,151.3 230.7,151.3 230.4,151.3 230.1,151.2 229.8,151.2 229.5,151.2 229.2,151.1 228.9,151.1 228.6,151.0 228.3,150.9 228.0,150.9 227.7,150.8 227.4,150.7 227.1,150.6 226.8,150.5 226.6,150.5 226.3,150.4 226.0,150.3 225.7,150.1 225.4,150.0 225.1,149.9 224.9,149.8 224.6,149.7 224.3,149.5 224.0,149.4 223.8,149.3 223.5,149.1 223.2,149.0 223.0,148.8 222.7,148.6 222.5,148.5 222.2,148.3 222.0,148.1 221.7,148.0 221.5,147.8 221.2,147.6 221.0,147.4 220.8,147.2 220.5,147.0 220.3,146.8 220.1,146.6 219.9,146.4 219.7,146.2 219.5,146.0 219.2,145.7 219.0,145.5 218.8,145.3 218.6,145.1 218.5,144.8 218.3,144.6 218.1,144.3 217.9,144.1 217.7,143.8 217.6,143.6 217.4,143.3 217.2,143.1 217.1,142.8 216.9,142.6 216.8,142.3 216.6,142.0 216.5,141.8 216.4,141.5 216.2,141.2 216.1,140.9 216.0,140.7 215.9,140.4 215.8,140.1 215.7,139.8 215.6,139.5 215.5,139.2 215.4,138.9 215.3,138.6 215.2,138.4 215.1,138.1 215.1,137.8 215.0,137.5 215.0,137.2 214.9,136.9 214.9,136.6 214.8,136.3 214.8,136.0 214.7,135.7 214.7,135.4 214.7,135.1 214.7,134.8 214.7,134.5 214.7,134.2 214.7,133.8 214.7,133.5 214.7,133.2 214.7,132.9 214.7,132.6 214.7,132.3 214.8,132.0 214.8,131.7 214.9,131.4 214.9,131.1 215.0,130.8 215.0,130.5 215.1,130.2 215.1,129.9 215.2,129.6 215.3,129.4 215.4,129.1 215.5,128.8 215.6,128.5 215.7,128.2 215.8,127.9 215.9,127.6 216.0,127.3 216.1,127.1 216.2,126.8 216.4,126.5 216.5,126.2 216.6,126.0 216.8,125.7 216.9,125.4 217.1,125.2 217.2,124.9 217.4,124.7 217.6,124.4 217.7,124.2 217.9,123.9 218.1,123.7 218.3,123.4 218.5,123.2 218.6,122.9 218.8,122.7 219.0,122.5 219.2,122.3 219.5,122.0 219.7,121.8 219.9,121.6 220.1,121.4 220.3,121.2 220.5,121.0 220.8,120.8 221.0,120.6 221.2,120.4 221.5,120.2 221.7,120.0 222.0,119.9 222.2,119.7 222.5,119.5 222.7,119.4 223.0,119.2 223.2,119.0 223.5,118.9 223.8,118.7 224.0,118.6 224.3,118.5 224.6,118.3 224.9,118.2 225.1,118.1 225.4,118.0 225.7,117.9 226.0,117.7 226.3,117.6 226.6,117.5 226.8,117.5 227.1,117.4 227.4,117.3 227.7,117.2 228.0,117.1 228.3,117.1 228.6,117.0 228.9,116.9 229.2,116.9 229.5,116.8 229.8,116.8 230.1,116.8 230.4,116.7 230.7,116.7 231.0,116.7 231.3,116.7 231.6,116.7 231.9,116.7 232.2,116.7 232.5,116.7 232.8,116.7 233.1,116.7 233.4,116.7 233.7,116.8 234.0,116.8 234.3,116.8 234.6,116.9 234.9,116.9 235.2,117.0 235.5,117.0 235.8,117.1 236.1,117.2 236.4,117.2 236.7,117.3 237.0,117.4 237.3,117.5 237.6,117.6 237.9,117.7 238.2,117.8 238.4,117.9 238.7,118.0 239.0,118.1 239.3,118.3 239.5,118.4 239.8,118.5 240.1,118.7 240.4,118.8 240.6,119.0 240.9,119.1 241.1,119.3 241.4,119.4 241.7,119.6 241.9,119.8 242.2,120.0 242.4,120.1 242.6,120.3 242.9,120.5 243.1,120.7 243.3,120.9 243.6,121.1 243.8,121.3 244.0,121.5 244.2,121.7 244.4,121.9 244.7,122.2 244.9,122.4 245.1,122.6 245.3,122.8 245.4,123.1 245.6,123.3 245.8,123.5 246.0,123.8 246.2,124.0 246.4,124.3 246.5,124.5 246.7,124.8 246.8,125.1 247.0,125.3 247.1,125.6 247.3,125.8 247.4,126.1 247.6,126.4 247.7,126.7 247.8,126.9 247.9,127.2 248.1,127.5 248.2,127.8 248.3,128.1 248.4,128.3 248.5,128.6 248.6,128.9 248.7,129.2 248.7,129.5 248.8,129.8 248.9,130.1 249.0,130.4 249.0,130.7 249.1,131.0 249.1,131.3 249.2,131.6 249.2,131.9 249.2,132.2 249.3,132.5 249.3,132.8 249.3,133.1 249.3,133.4 249.3,133.7 249.3,134.0\" fill=\"none\" stroke=\"#9ad7a8\" stroke-width=\"1.8\" stroke-dasharray=\"4 3\"/><polyline points=\"249.3,134.0 249.3,134.2 249.3,134.5 249.3,134.7 249.3,135.0 249.3,135.2 249.3,135.5 249.3,135.7 249.3,136.0 249.2,136.2 249.2,136.5 249.2,136.7 249.2,137.0 249.2,137.2 249.1,137.5 249.1,137.7 249.1,138.0 249.0,138.2 249.0,138.5 249.0,138.7 248.9,139.0 248.9,139.2 248.8,139.5 248.8,139.7 248.7,140.0 248.7,140.2 248.6,140.5 248.6,140.8 248.5,141.0 248.4,141.3 248.4,141.5 248.3,141.8 248.2,142.0 248.2,142.3 248.1,142.5 248.0,142.8 247.9,143.1 247.9,143.3 247.8,143.6 247.7,143.8 247.6,144.1 247.5,144.3 247.4,144.6 247.3,144.9 247.2,145.1 247.1,145.4 247.0,145.6 246.9,145.9 246.8,146.2 246.7,146.4 246.6,146.7 246.4,147.0 246.3,147.2 246.2,147.5 246.1,147.8 245.9,148.0 245.8,148.3 245.7,148.6 245.5,148.8 245.4,149.1 245.2,149.4 245.1,149.6 244.9,149.9 244.7,150.2 244.6,150.5 244.4,150.7 244.2,151.0 244.1,151.3 243.9,151.6 243.7,151.8 243.5,152.1 243.3,152.4 243.1,152.7 242.9,153.0 242.7,153.2 242.5,153.5 242.3,153.8 242.1,154.1 241.9,154.4 241.7,154.7 241.4,154.9 241.2,155.2 241.0,155.5 240.7,155.8 240.5,156.1 240.2,156.4 240.0,156.7 239.7,157.0 239.4,157.3 239.1,157.6 238.9,157.9 238.6,158.1 238.3,158.4 238.0,158.7 237.7,159.0 237.3,159.3 237.0,159.6 236.7,159.9 236.4,160.2 236.0,160.5 235.7,160.8 235.3,161.1 235.0,161.4 234.6,161.7 234.2,162.0 233.8,162.3 233.4,162.6 233.0,163.0 232.6,163.3 232.2,163.6 231.8,163.9 231.4,164.2 230.9,164.5 230.5,164.8 230.0,165.1 229.5,165.4 229.0,165.7 228.5,166.0 228.0,166.3 227.5,166.6 227.0,166.9 226.5,167.2 225.9,167.5 225.4,167.8 224.8,168.1 224.2,168.4 223.6,168.7 223.0,169.0 222.4,169.3 221.8,169.6 221.1,169.9 220.5,170.2 219.8,170.4 219.1,170.7 218.4,171.0 217.7,171.3 217.0,171.5 216.3,171.8 215.5,172.1 214.7,172.3 213.9,172.6 213.1,172.8 212.3,173.1 211.5,173.3 210.6,173.6 209.8,173.8 208.9,174.0 208.0,174.2 207.1,174.5 206.1,174.7 205.2,174.9 204.2,175.0 203.2,175.2 202.2,175.4 201.2,175.5 200.1,175.7 199.1,175.8 198.0,176.0 196.9,176.1 195.7,176.2 194.6,176.3 193.4,176.3 192.3,176.4 191.1,176.4 189.9,176.4 188.6,176.5 187.4,176.4 186.1,176.4 184.8,176.4 183.5,176.3 182.2,176.2 180.8,176.1 179.5,176.0 178.1,175.8 176.7,175.6 175.3,175.4 173.9,175.2 172.5,174.9 171.1,174.6 169.6,174.3 168.2,174.0 166.7,173.6 165.3,173.2 163.8,172.7 162.3,172.2 160.9,171.7 159.4,171.2 157.9,170.6 156.5,170.0 155.0,169.3 153.6,168.6 152.2,167.9 150.8,167.1 149.4,166.3 148.0,165.5 146.6,164.6 145.3,163.7 144.0,162.7 142.7,161.7 141.5,160.7 140.3,159.6 139.1,158.5 138.0,157.4 137.0,156.2 135.9,155.0 135.0,153.8 134.0,152.5 133.2,151.2 132.4,149.9 131.6,148.5 131.0,147.1 130.4,145.7 129.8,144.3 129.3,142.9 128.9,141.4 128.6,139.9 128.3,138.5 128.1,137.0 128.0,135.5 128.0,134.0\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"2.8\"/><circle cx=\"232.0\" cy=\"134.0\" r=\"6.5\" fill=\"#f2d98a\"/><circle cx=\"249.3\" cy=\"134.0\" r=\"4.6\" fill=\"#9ad7a8\"/><circle cx=\"128.0\" cy=\"134.0\" r=\"4.6\" fill=\"#7ec8ff\"/><text x=\"259.3\" y=\"124.0\" fill=\"#9ad7a8\" font-size=\"11\">burn 1</text><text x=\"118.0\" y=\"124.0\" fill=\"#7ec8ff\" font-size=\"11\" text-anchor=\"end\">burn 2</text><text x=\"206.0\" y=\"139.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"end\">Earth</text><g font-size=\"11\"><text x=\"376\" y=\"62\" fill=\"#9ad7a8\">r&#8321; = 7000 km</text><text x=\"376\" y=\"82\" fill=\"#7ec8ff\">r&#8322; = 42000 km</text><text x=\"376\" y=\"102\" fill=\"#e3bd6e\">transfer ellipse</text></g><text x=\"250\" y=\"258\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">the ellipse is tangent to the inner circle at burn 1 and to the outer circle at burn 2</text></svg>",
      "figCaption": "Hohmann transfer ellipse tangent to both circular orbits.",
      "opts": [],
      "ans": "5.1 to 5.5",
      "sol": "The transfer ellipse touches both circles, so its major axis spans them: $2a_t = r_1 + r_2$, giving $a_t = (7000 + 42000)/2 = 24500$ km. Kepler's third law gives the FULL period $T = 2\\pi\\sqrt{a_t^{3}/GM}$. The transfer covers exactly HALF the ellipse, from periapsis to apoapsis, so the time required is $t = \\tfrac{T}{2} = \\pi\\sqrt{a_t^{3}/GM}$. Compute $a_t^{3} = 1.4706\\times10^{13}$ km$^{3}$, so $a_t^{3}/GM = 3.690\\times10^{7}$ s$^{2}$ and $\\sqrt{\\cdot} = 6074$ s. Then $t = \\pi \\times 6074 = 1.908\\times10^{4}$ s $= 5.30$ hours. Trap 1: quoting the full period gives 10.6 hours. Trap 2: using $r_2$ rather than $a_t$ as the semi-major axis gives 12.0 hours. Trap 3: forgetting that $a_t$ is the MEAN of the two radii and using their sum gives a result larger by $2^{3/2}$.",
      "tags": [
        "Hohmann transfer",
        "Kepler third law",
        "orbital mechanics",
        "semi-major axis"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AF11-12",
      "n": 12,
      "lane": "classical",
      "sub": "rotating frames",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A Foucault pendulum is operated at latitude $\\lambda$ in the northern hemisphere, as sketched. The plane of swing is observed to rotate. Taking the sidereal day as $23.9345$ h, which statement(s) is/are CORRECT?",
      "figSvg": "<svg viewBox=\"0 0 470 268\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"ui-sans-serif,system-ui,sans-serif\"><rect x=\"0\" y=\"0\" width=\"470\" height=\"268\" fill=\"#0b1118\" stroke=\"#2a3a4c\"/><text x=\"235\" y=\"20\" fill=\"#e6edf3\" font-size=\"13\" text-anchor=\"middle\">Foucault pendulum and the Coriolis deflection</text><circle cx=\"148.0\" cy=\"140.0\" r=\"80.0\" fill=\"none\" stroke=\"#8aa0b5\" stroke-width=\"1.8\"/><ellipse cx=\"148.0\" cy=\"140.0\" rx=\"80.0\" ry=\"25\" fill=\"none\" stroke=\"#b6c2cf\" stroke-width=\"1.1\" stroke-dasharray=\"4 3\"/><path d=\"M148.0,46.0 L148.0,234.0\" stroke=\"#b6c2cf\" stroke-width=\"1.1\" stroke-dasharray=\"4 3\"/><text x=\"148.0\" y=\"40.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">rotation axis</text><path d=\"M148.0,140.0 L224.8,140.0\" stroke=\"#b6c2cf\" stroke-width=\"1.2\"/><path d=\"M148.0,140.0 L197.3,77.0\" stroke=\"#e3bd6e\" stroke-width=\"1.5\"/><polyline points=\"194.0,140.0 194.0,138.7 193.9,137.3 193.8,136.0 193.7,134.6 193.5,133.3 193.3,132.0 193.0,130.6 192.7,129.3 192.4,128.0 192.0,126.7 191.6,125.4 191.2,124.2 190.7,122.9 190.2,121.7 189.6,120.4 189.0,119.2 188.4,118.0 187.8,116.9 187.1,115.7 186.3,114.6 185.6,113.5 184.8,112.4 184.0,111.3 183.1,110.3 182.2,109.3 181.3,108.3 180.4,107.3 179.4,106.4 178.4,105.5 177.4,104.6 176.3,103.8\" fill=\"none\" stroke=\"#e3bd6e\" stroke-width=\"1.5\"/><circle cx=\"197.3\" cy=\"77.0\" r=\"4.8\" fill=\"#e3bd6e\"/><text x=\"207.3\" y=\"69.0\" fill=\"#e3bd6e\" font-size=\"11\">latitude &#955;</text><circle cx=\"368.0\" cy=\"150.0\" r=\"54.0\" fill=\"none\" stroke=\"#8aa0b5\" stroke-width=\"1.4\"/><path d=\"M324.0,178.0 L412.0,122.0\" stroke=\"#7ec8ff\" stroke-width=\"2.6\"/><path d=\"M338.0,108.0 L398.0,192.0\" stroke=\"#ff8aa0\" stroke-width=\"2\" stroke-dasharray=\"5 3\"/><polyline points=\"401.4,96.6 403.4,97.9 405.4,99.3 407.3,100.8 409.2,102.3 411.0,104.0 412.7,105.6 414.4,107.4 416.0,109.2 417.6,111.1 419.0,113.0 420.4,115.0 421.7,117.1 422.9,119.2 424.1,121.3 425.1,123.5 426.1,125.7 427.0,128.0 427.8,130.2 428.5,132.6 429.2,134.9 429.7,137.3 430.1,139.7 430.5,142.1 430.8,144.5 430.9,146.9 431.0,149.3 431.0,151.7 430.9,154.2 430.7,156.6\" fill=\"none\" stroke=\"#9ad7a8\" stroke-width=\"2\"/><path d=\"M430.7,156.6 l-7,-5 l1,9 Z\" fill=\"#9ad7a8\"/><text x=\"368.0\" y=\"70.0\" fill=\"#9ad7a8\" font-size=\"11\" text-anchor=\"middle\">swing plane turns</text><text x=\"328.0\" y=\"104.0\" fill=\"#ff8aa0\" font-size=\"10\" text-anchor=\"middle\">later</text><text x=\"368.0\" y=\"226.0\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">viewed from above</text><text x=\"235\" y=\"258\" fill=\"#b6c2cf\" font-size=\"11\" text-anchor=\"middle\">northern hemisphere; sidereal day = 23.9345 h</text></svg>",
      "figCaption": "Foucault pendulum: latitude on the rotating Earth and the precessing swing plane.",
      "opts": [
        "The plane rotates at $\\Omega\\sin\\lambda$, so the period of one full turn is $23.9345/\\sin\\lambda$ hours",
        "Seen from above, the plane turns CLOCKWISE in the northern hemisphere",
        "At latitude $52^\\circ$ the plane completes one turn in about $30.4$ hours",
        "The effect vanishes at the poles and is largest at the equator"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "The Coriolis acceleration in the Earth frame is $-2\\boldsymbol{\\Omega}\\times\\mathbf{v}$. For horizontal motion only the VERTICAL component of $\\boldsymbol{\\Omega}$, namely $\\Omega\\sin\\lambda$, rotates the swing plane; the horizontal component merely produces a small vertical force. Option A is therefore correct: the precession rate is $\\Omega\\sin\\lambda$ and the period is the sidereal day divided by $\\sin\\lambda$. Option B is correct: in the northern hemisphere $\\sin\\lambda > 0$ and the deflection is to the right of the motion, so viewed from above the plane turns clockwise. Option C is correct: at $\\lambda = 52^\\circ$, $\\sin\\lambda = 0.7880$ and $23.9345/0.7880 = 30.4$ hours. Option D is the trap, and it is exactly inverted. At the pole $\\sin\\lambda = 1$ and the period is one sidereal day, the LARGEST possible effect; at the equator $\\sin\\lambda = 0$ and the plane does not rotate at all. Using the solar day of 24 h instead of the sidereal day gives 30.5 h, a small but systematic error.",
      "tags": [
        "Coriolis force",
        "Foucault pendulum",
        "rotating frame",
        "latitude dependence"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    }
  ]
};
