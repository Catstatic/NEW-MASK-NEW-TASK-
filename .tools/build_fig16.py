#!/usr/bin/env python3
"""Build paperforge-bank-apex-fig16.js  (APEX FIGURES XVI).

quantum 6 + nuclear 6, all figure-based.  Type mix NAT 5 / MSQ 4 / MCQ 3.
Geometry comes from /tmp/fig16_geom.json (regenerate with
/home/user/.tools/geom/gen_fig16.py).

All LaTeX lives in Python r-strings and is emitted with json.dumps, so
backslashes survive into the JS file untouched.
"""
import json
import io
import os
import re

GEO = json.load(open("/tmp/fig16_geom.json"))
OUT = "/home/user/paperforge-bank-apex-fig16.js"

BG, BORD = "#0b1118", "#2a3a4c"
TXT, DIM = "#e6edf3", "#b6c2cf"
CURVE, HI = "#7ec8ff", "#e3bd6e"
GRN, PINK, AX = "#9ad7a8", "#ff8aa0", "#8aa0b5"

Q = []


def add(qid, lane, sub, typ, stem, opts, ans, sol, tags, fig="", cap=""):
    Q.append({
        "id": qid, "n": len(Q) + 1, "lane": lane, "sub": sub, "type": typ,
        "marks": 2, "diff": "apex", "stem": stem, "figSvg": fig,
        "figCaption": cap, "opts": opts, "ans": ans, "sol": sol, "tags": tags,
        "correctMarks": 2, "wrongMarks": (0.66 if typ == "MCQ" else 0),
    })


def svg(h, body, title):
    assert len(title) < 640 // 7, "title too long for the frame: %r" % title
    # NOTE: no style="height:auto" here. It renders fine in a browser but makes
    # cairosvg compute a zero-height canvas, so the PNG inspection step -- the
    # only thing that catches drawing errors -- silently produces a blank image.
    # Match the form every shipped bank already uses.
    return (
        '<svg viewBox="0 0 640 %d" xmlns="http://www.w3.org/2000/svg" '
        'font-family="ui-sans-serif,system-ui,sans-serif">'
        '<rect x="0" y="0" width="640" height="%d" fill="%s" stroke="%s"/>'
        '<text x="320" y="24" fill="%s" font-size="14" text-anchor="middle">%s</text>%s</svg>'
    ) % (h, h, BG, BORD, TXT, title, body)


def tx(x, y, s, c=DIM, sz=11, an="middle", extra=""):
    return ('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" text-anchor="%s"%s>'
            '%s</text>') % (x, y, c, sz, an, extra, s)


def ln(x1, y1, x2, y2, c=AX, w=1.4, dash=""):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (
        x1, y1, x2, y2, c, w, d)


def pl(pts, c=CURVE, w=2.0, dash="", op=""):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    o = ' stroke-opacity="%s"' % op if op else ""
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%.1f"%s%s/>' % (pts, c, w, d, o)


ARROW = ('<defs><marker id="ah" markerWidth="9" markerHeight="7" refX="8" refY="3.5" '
         'orient="auto"><polygon points="0 0, 9 3.5, 0 7" fill="%s"/></marker>'
         '<marker id="ahh" markerWidth="9" markerHeight="7" refX="8" refY="3.5" '
         'orient="auto"><polygon points="0 0, 9 3.5, 0 7" fill="%s"/></marker></defs>') % (AX, HI)


def axes(x0, y0, x1, ytop, xlab, ylab):
    return (ln(x0, y0, x1, y0, AX, 1.6) + ln(x0, y0, x0, ytop, AX, 1.6)
            + tx((x0 + x1) / 2, y0 + 34, xlab, DIM, 12)
            + tx(0, 0, ylab, DIM, 12, "middle",
                 ' transform="translate(%.0f,%.0f) rotate(-90)"' % (x0 - 42, (y0 + ytop) / 2)))


# ============================================================== F01 Kurie
F = GEO["F1"]
b = (ARROW + axes(90, 300, 580, 62, "electron kinetic energy T (MeV)",
                  "sqrt( N(p) / p^2 F(Z,p) )")
     + pl(F["lin"], CURVE, 2.4)
     + pl(F["mass"], PINK, 2.2, "6 4")
     + ln(F["x_end"], 300, F["x_end"], 78, HI, 1.3, "4 4")
     + tx(F["x_end"], 70, "endpoint T0", HI, 11)
     + tx(300, 108, "massless neutrino", CURVE, 11)
     + tx(470, 214, "finite neutrino mass", PINK, 11)
     + tx(95, 316, "0", DIM, 10, "start"))
add("AF16-01", "nuclear", "beta spectroscopy", "NAT",
    r"""The figure is a Kurie plot for the allowed beta decay $^{3}\mathrm{H}\to{}^{3}\mathrm{He}+e^{-}+\bar{\nu}_e$. The straight line, obtained assuming a massless neutrino, meets the energy axis at the endpoint $T_0=1.71\ \mathrm{MeV}$. Taking $m_ec^{2}=0.511\ \mathrm{MeV}$, the MOMENTUM of an electron emitted with the maximum kinetic energy, in $\mathrm{MeV}/c$, is""",
    [], "2.13 to 2.19",
    r"""A Kurie plot is constructed so that an allowed spectrum with a massless neutrino is a STRAIGHT line, and its intercept on the energy axis is the endpoint $T_0$. That is all the figure is being used for here: it fixes $T_0=1.71\ \mathrm{MeV}$.

The electron at the endpoint carries the entire available energy, and at $1.71\ \mathrm{MeV}$ it is thoroughly relativistic, so the momentum must come from the exact relation
$$E^{2}=(pc)^{2}+(m_ec^{2})^{2},\qquad E=T_0+m_ec^{2}.$$
Hence
$$pc=\sqrt{T_0^{2}+2T_0m_ec^{2}}=\sqrt{(1.71)^{2}+2(1.71)(0.511)}=\sqrt{2.9241+1.7476}=\sqrt{4.6717},$$
$$pc=2.161\ \mathrm{MeV}\ \Rightarrow\ p=2.161\ \mathrm{MeV}/c.$$
Check: $E=2.221\ \mathrm{MeV}$ and $E^{2}-(pc)^{2}=0.2611=(0.511)^{2}$, as required.

The trap is the non-relativistic formula $p=\sqrt{2m_eT_0}=1.32\ \mathrm{MeV}/c$, which is wrong by 39% because $T_0$ is more than three times the electron rest energy. A second trap is $p=T_0/c=1.71\ \mathrm{MeV}/c$, the ultra-relativistic limit, which ignores the rest mass and is 21% low. The dashed curve is a reminder of why Kurie plots are drawn at all: a finite neutrino mass pulls the last few keV of the plot down to meet the axis vertically, and searching for exactly that distortion is how tritium experiments bound $m_\nu$.""",
    ["nuclear", "beta-decay", "kurie-plot", "relativistic-kinematics"],
    svg(340, b, "Kurie plot for tritium beta decay"),
    "the straight line is the massless-neutrino expectation; T0 is its intercept")

# ======================================================== F02 Bethe-Bloch
F = GEO["F2"]
b = (ARROW + axes(95, 300, 580, 55, "beta*gamma  (log scale)",
                  "dE/dx  (MeV cm^2/g)")
     + pl(F["curve"], CURVE, 2.4)
     + '<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (F["min_x"], F["min_y"], HI)
     + ln(F["min_x"], F["min_y"] - 12, F["min_x"], 88, HI, 1.2, "4 3")
     + tx(F["min_x"], 80, "minimum ionising", HI, 11)
     + tx(138, 250, "1 / beta^2 rise", DIM, 11)
     + tx(505, 150, "relativistic rise", DIM, 11)
     + tx(95, 316, "0.1", DIM, 10) + tx(211, 316, "1", DIM, 10)
     + tx(328, 316, "10", DIM, 10) + tx(444, 316, "100", DIM, 10)
     + tx(560, 316, "1000", DIM, 10))
add("AF16-02", "nuclear", "particle detection", "MSQ",
    r"""The figure is the mass stopping power $-\,dE/dx$ of a singly charged heavy particle in a light absorber, plotted against $\beta\gamma$ on a logarithmic scale. Which statement(s) is/are CORRECT?""",
    [r"""The fall of the curve on the left is dominated by the $1/\beta^{2}$ factor in the Bethe formula, so a SLOWER particle deposits more energy per unit path length""",
     r"""At the broad minimum the stopping power is of order $2\ \mathrm{MeV\,cm^{2}/g}$, almost independently of the absorber, which is why such particles are called minimum ionising""",
     r"""For a particle of charge $ze$ the whole curve scales as $z^{2}$, so an alpha particle of the same $\beta\gamma$ loses energy four times as fast as a proton""",
     r"""The slow logarithmic rise beyond the minimum continues without limit in a dense medium, since it comes from the growth of the maximum energy transfer"""],
    [0, 1, 2],
    r"""The Bethe formula is
$$-\frac{dE}{dx}=Kz^{2}\frac{Z}{A}\frac{1}{\beta^{2}}\left[\tfrac{1}{2}\ln\frac{2m_ec^{2}\beta^{2}\gamma^{2}T_{\max}}{I^{2}}-\beta^{2}-\frac{\delta}{2}\right].$$

Option A is correct and is the single most useful qualitative fact in the plot. The prefactor $1/\beta^{2}$ dominates at low energy, so the curve rises steeply as the particle slows; between $\beta\gamma=1$ and $\beta\gamma=0.1$ the computed stopping power grows by a factor of about 32. This is exactly why the energy deposit is concentrated at the END of the track.

Option B is correct. The minimum computed from the formula sits at $\beta\gamma\approx3.5$ with $-dE/dx\approx2.2\ \mathrm{MeV\,cm^{2}/g}$. Because $Z/A\approx0.5$ for everything except hydrogen, the minimum is close to $2\ \mathrm{MeV\,cm^{2}/g}$ for nearly all materials, which is the standard estimate.

Option C is correct: the charge enters only as $z^{2}$, so at equal $\beta\gamma$ an alpha ($z=2$) loses energy four times as fast as a proton.

Option D is the trap. The logarithmic rise is real in a dilute gas but it does NOT continue without limit in a dense medium: the polarisation of the medium screens the distant-collision contribution, and the density-effect correction $\delta/2$ cancels the rise, producing the Fermi plateau. The stated reason is also only half the story, since the rise involves both $T_{\max}$ and the relativistic extension of the transverse field.""",
    ["nuclear", "bethe-bloch", "stopping-power", "detectors"],
    svg(340, b, "stopping power versus beta*gamma"),
    "log-log stopping power curve for a singly charged particle")

# ============================================================ F03 Bragg
F = GEO["F3"]
b = (ARROW + axes(95, 295, 580, 55, "depth in air  d (cm)", "ionisation per unit path")
     + pl(F["curve"], CURVE, 2.4)
     + ln(F["R_x"], 295, F["R_x"], 80, HI, 1.3, "4 4")
     + tx(F["R_x"] + 4, 74, "mean range R", HI, 11, "middle")
     + tx(190, 250, "entrance", DIM, 11)
     + tx(F["pk_x"] - 62, 104, "Bragg peak", CURVE, 11)
     + tx(95, 311, "0", DIM, 10, "start")
     + tx(F["R_x"], 311, "%.2f" % F["R"], DIM, 10))
add("AF16-03", "nuclear", "particle detection", "MCQ",
    r"""The figure is the Bragg ionisation curve of a $5.5\ \mathrm{MeV}$ alpha particle in air, whose mean range is $R=4.19\ \mathrm{cm}$. For alpha particles in air in this energy region the empirical range-energy relation is $R=0.325\,E^{3/2}$ with $R$ in cm and $E$ in MeV. The mean range in air of a $7.7\ \mathrm{MeV}$ alpha particle, in cm, is""",
    [r"""$5.87\ \mathrm{cm}$""", r"""$6.94\ \mathrm{cm}$""",
     r"""$4.96\ \mathrm{cm}$""", r"""$8.21\ \mathrm{cm}$"""], 1,
    r"""Apply the given relation directly:
$$R(7.7)=0.325\,(7.7)^{3/2}=0.325\times21.366=6.944\ \mathrm{cm}.$$

It is worth doing it a second way, as a ratio, because that is faster and shows the structure:
$$\frac{R_2}{R_1}=\left(\frac{7.7}{5.5}\right)^{3/2}=(1.4)^{3/2}=1.6565,\qquad R_2=4.19\times1.6565=6.94\ \mathrm{cm}.$$
Both routes agree, and the stated $R=4.19\ \mathrm{cm}$ is itself consistent with the formula at $5.5\ \mathrm{MeV}$, so the figure and the equation describe the same alpha.

The traps are the wrong exponent. Scaling LINEARLY gives $4.19\times(7.7/5.5)=5.87\ \mathrm{cm}$, and scaling as $E^{1/2}$ gives $4.96\ \mathrm{cm}$; both are well outside the band. The physics behind the $3/2$ power is the $1/\beta^{2}$ stopping power integrated along the track.

Note what the figure itself shows: the ionisation is roughly flat at the entrance and peaks sharply just BEFORE the particle stops, because $-dE/dx$ grows as the particle slows. That concentration of dose at the end of the range is the basis of hadron therapy, and the small tail past $R$ is range straggling, a statistical spread in individual track lengths.""",
    ["nuclear", "bragg-curve", "range-energy", "alpha-particles"],
    svg(335, b, "Bragg curve of a 5.5 MeV alpha particle in air"),
    "ionisation density rises to a sharp peak at the end of the range")

# ======================================================= F04 fission yield
F = GEO["F4"]
b = (ARROW + axes(95, 300, 580, 55, "fragment mass number A", "fission yield (%)")
     + pl(F["curve"], CURVE, 2.3)
     + ln(F["sym"], 300, F["sym"], 96, PINK, 1.2, "4 4")
     + tx(F["sym"], 88, "symmetric split", PINK, 11)
     + tx(F["pk1"] - 6, 74, "A = 95", HI, 11)
     + tx(F["pk2"] + 6, 74, "A = 139", HI, 11)
     + "".join(ln(95 + (a - 68) / 100.0 * 465, 300, 95 + (a - 68) / 100.0 * 465, 294, AX, 1.1)
                 for a in (80, 100, 120, 140, 160))
     + "".join(tx(95 + (a - 68) / 100.0 * 465, 316, str(a), DIM, 10)
               for a in (80, 100, 120, 140, 160))
     + tx(78, 300, "0.001", DIM, 10, "end") + tx(78, 243, "0.01", DIM, 10, "end")
     + tx(78, 186, "0.1", DIM, 10, "end") + tx(78, 129, "1", DIM, 10, "end")
     + tx(78, 72, "10", DIM, 10, "end"))
add("AF16-04", "nuclear", "fission", "MSQ",
    r"""The figure is the fission-fragment mass-yield curve for thermal-neutron-induced fission of $^{235}\mathrm{U}$, plotted on a logarithmic yield axis. Which statement(s) is/are CORRECT?""",
    [r"""The yields summed over ALL fragment masses come to about 200%, because each fission produces two fragments""",
     r"""Symmetric division into two fragments of $A\approx117$ is suppressed by roughly three orders of magnitude relative to the peaks""",
     r"""The two peaks are the direct evidence that the liquid-drop model alone describes low-energy fission, since a charged liquid drop divides preferentially into unequal parts""",
     r"""As the excitation energy of the fissioning nucleus is raised, the valley between the peaks fills in and the distribution tends towards symmetry"""],
    [0, 1, 3],
    r"""Option A is correct and is the normalisation convention behind the axis. Every fission yields two fragments, so if each fragment is counted the total yield over all $A$ is $200\%$, not $100\%$.

Option B is correct and is what the logarithmic axis is there to display. The peaks near $A=95$ and $A=139$ sit at about $6.5\%$ each, while the symmetric point $A\approx117$ lies near $0.01\%$. The ratio is
$$\frac{6.5}{0.01}\approx650,$$
between two and three orders of magnitude, which is why a linear plot would show the valley as simply zero. Note the fragment masses are consistent: $95+139=234=236-2$, the compound nucleus $^{236}\mathrm{U}$ less two prompt neutrons.

Option D is correct: raising the excitation energy washes out the shell effects that cause the asymmetry, and in high-energy fission the mass distribution becomes single-humped and symmetric.

Option C is the trap, and it is exactly backwards. A structureless charged liquid drop favours SYMMETRIC division; the observed asymmetry is a failure of the pure liquid-drop picture and is attributed to shell structure in the nascent fragments, the heavy peak being anchored near the doubly magic $Z=50$, $N=82$ region. The fact that the asymmetry disappears at high excitation, as option D says, is itself the evidence that a shell effect, not a bulk hydrodynamic effect, is responsible.""",
    ["nuclear", "fission", "mass-yield", "shell-effects"],
    svg(340, b, "fission fragment mass yield for thermal fission of U-235"),
    "double-humped yield curve on a logarithmic scale")

# ========================================================= F05 GM plateau
F = GEO["F5"]
b = (ARROW + axes(105, 300, 580, 55, "tube voltage V (volts)", "counts per minute")
     + pl(F["curve"], CURVE, 2.4)
     + ln(F["x900"], 300, F["x900"], 92, HI, 1.2, "4 4")
     + ln(F["x1300"], 300, F["x1300"], 92, HI, 1.2, "4 4")
     + tx(F["x900"], 84, "900 V", HI, 11) + tx(F["x1300"], 84, "1300 V", HI, 11)
     + tx((F["x900"] + F["x1300"]) / 2, 128, "plateau", DIM, 11)
     + '<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>' % (F["x900"], F["y_lo"], GRN)
     + tx(F["x900"] + 10, F["y_lo"] + 18, "10000", GRN, 10, "start")
     + '<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>' % (F["x1300"], F["y_hi"], GRN)
     + tx(F["x1300"] - 10, F["y_hi"] - 10, "10600", GRN, 10, "end")
     + tx(560, 240, "discharge", PINK, 11, "end"))
add("AF16-05", "nuclear", "particle detection", "NAT",
    r"""A Geiger-Muller tube is exposed to a source of constant strength and its counting rate is recorded against the applied voltage, giving the figure. The plateau runs from $900\ \mathrm{V}$, where the rate is $10\,000$ counts per minute, to $1300\ \mathrm{V}$, where it is $10\,600$ counts per minute. The plateau slope, expressed in the standard way as a percentage change per $100\ \mathrm{V}$, is""",
    [], "1.35 to 1.65",
    r"""The plateau slope is defined as the fractional change in counting rate per $100\ \mathrm{V}$ of applied voltage, referred to the counting rate at the START of the plateau:
$$\text{slope}=\frac{N_2-N_1}{N_1}\times\frac{100\ \mathrm{V}}{V_2-V_1}\times100\%.$$
Substituting,
$$\frac{10600-10000}{10000}=0.0600\quad\text{over}\quad 1300-900=400\ \mathrm{V},$$
$$\text{slope}=0.0600\times\frac{100}{400}\times100\%=1.50\%\ \text{per}\ 100\ \mathrm{V}.$$

The dominant trap is to stop at $6\%$, the total change across the whole plateau, forgetting that the quantity is quoted PER $100\ \mathrm{V}$; the factor of four is the whole point of the definition. A second trap is to normalise by $N_2$ instead of $N_1$, giving $1.415\%$, which is close enough to look plausible but is not the standard definition.

A good tube has a plateau slope of a few percent per $100\ \mathrm{V}$, so $1.5\%$ is healthy. The rise is not zero because of the small increase in effective sensitive volume and in spurious counts with voltage. The operating point is chosen near the middle of the plateau, so that ordinary drifts in the supply voltage barely change the count rate. Beyond $1300\ \mathrm{V}$ the tube enters continuous discharge and must not be operated there, since the count rate no longer measures the source.""",
    ["nuclear", "geiger-muller", "detectors", "plateau"],
    svg(340, b, "counting rate versus voltage for a Geiger-Muller tube"),
    "the plateau is the usable operating region of the tube")

# ==================================================== F06 neutron 1/v
F = GEO["F6"]
b = (ARROW + axes(100, 300, 580, 55, "neutron energy E (eV, log scale)",
                  "capture cross-section (barn, log)")
     + pl(F["curve"], CURVE, 2.4)
     + '<circle cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>' % (F["x_th"], F["y_th"], HI)
     + tx(F["x_th"] + 10, F["y_th"] + 20, "thermal point, 0.0253 eV", HI, 11, "start")
     + ln(F["x_1eV"], 300, F["x_1eV"], F["y_1eV"], GRN, 1.2, "4 4")
     + ln(100, F["y_1eV"], F["x_1eV"], F["y_1eV"], GRN, 1.2, "4 4")
     + tx(F["x_1eV"], 316, "1 eV", GRN, 10)
     + "".join(ln(100, 300 + (e - 0.5) / 3.7 * (60 - 300), 106,
                  300 + (e - 0.5) / 3.7 * (60 - 300), AX, 1.1) for e in (1, 2, 3))
     + "".join(tx(94, 300 + (e - 0.5) / 3.7 * (60 - 300) + 4, t, DIM, 10, "end")
               for e, t in ((1, "10"), (2, "100"), (3, "1000")))
     + tx(395, 105, "slope = -1/2 on log-log", DIM, 11))
add("AF16-06", "nuclear", "neutron physics", "NAT",
    r"""The figure shows the radiative-capture cross-section of a nuclide obeying the $1/v$ law over the whole plotted range, drawn on log-log axes. At the thermal point $E_{\mathrm{th}}=0.0253\ \mathrm{eV}$ the cross-section is $700\ \mathrm{barn}$. The capture cross-section at a neutron energy of $1.00\ \mathrm{eV}$, in barn, is""",
    [], "108 to 115",
    r"""The $1/v$ law says $\sigma\propto1/v$, and since $E=\tfrac{1}{2}mv^{2}$ gives $v\propto\sqrt{E}$,
$$\sigma\propto\frac{1}{\sqrt{E}}\qquad\Longrightarrow\qquad \sigma(E)=\sigma_{\mathrm{th}}\sqrt{\frac{E_{\mathrm{th}}}{E}}.$$
Hence
$$\sigma(1\ \mathrm{eV})=700\sqrt{\frac{0.0253}{1.00}}=700\times0.15906=111.3\ \mathrm{barn}.$$

This is exactly what the figure encodes: on log-log axes $\log\sigma=\log\sigma_{\mathrm{th}}-\tfrac{1}{2}\log(E/E_{\mathrm{th}})$ is a straight line of slope $-1/2$, which is the labelled slope. Reading the graph and computing the number must agree, and they do.

The traps are both about confusing energy with speed. Using $\sigma\propto1/E$ instead of $1/\sqrt{E}$ gives $700\times0.0253=17.7\ \mathrm{barn}$, a factor of six too small; that is the commonest error, because "$1/v$" invites substitution of the wrong variable. Inverting the ratio gives $700\sqrt{1/0.0253}=4401\ \mathrm{barn}$, which should be rejected on inspection since the cross-section must FALL as the neutron speeds up.

The physical origin of the law is that the reaction rate per nucleus $\sigma v$ is nearly constant when the capture proceeds through the low-energy tail of a distant resonance: the time the neutron spends near the nucleus scales as $1/v$.""",
    ["nuclear", "neutron-cross-section", "one-over-v", "reactor-physics"],
    svg(340, b, "capture cross-section obeying the 1/v law"),
    "a 1/v law is a straight line of slope -1/2 on log-log axes")

# ============================================================= F07 Rabi
F = GEO["F7"]
b = (ARROW + axes(100, 290, 580, 50, "time  t (microseconds)",
                  "excited-state probability")
     + ln(100, F["y1"], 580, F["y1"], DIM, 1.1, "5 4")
     + tx(586, F["y1"] + 4, "1", DIM, 10, "start")
     + pl(F["res"], CURVE, 2.2)
     + pl(F["off"], HI, 2.2)
     + ln(100, F["ymax"], 580, F["ymax"], HI, 1.1, "4 4")
     + tx(250, 78, "resonant, detuning = 0", CURVE, 11)
     + tx(452, F["ymax"] - 14, "detuned", HI, 11)
     + tx(95, 306, "0", DIM, 10, "end"))
add("AF16-07", "quantum", "two-level dynamics", "NAT",
    r"""A two-level atom is driven by a classical field of Rabi frequency $\Omega_0/2\pi=5.0\ \mathrm{MHz}$. The figure compares the resonant case with the case of a detuning $\Delta/2\pi=12.0\ \mathrm{MHz}$. For the DETUNED drive, the maximum probability of finding the atom in the excited state is""",
    [], "0.140 to 0.156",
    r"""For a two-level system driven off resonance, the Rabi formula gives the excited-state population
$$P_e(t)=\frac{\Omega_0^{2}}{\Omega_0^{2}+\Delta^{2}}\,\sin^{2}\!\left(\frac{\sqrt{\Omega_0^{2}+\Delta^{2}}}{2}\,t\right),$$
so the oscillation amplitude, which is the maximum value since the sine reaches unity, is
$$P_e^{\max}=\frac{\Omega_0^{2}}{\Omega_0^{2}+\Delta^{2}}=\frac{5.0^{2}}{5.0^{2}+12.0^{2}}=\frac{25}{169}=0.1479.$$
The $5$-$12$-$13$ triangle makes the generalised Rabi frequency exactly $\Omega/2\pi=13.0\ \mathrm{MHz}$.

Two things happen at once when the drive is detuned, and the figure shows both: the population oscillates FASTER, at $\Omega=\sqrt{\Omega_0^{2}+\Delta^{2}}>\Omega_0$, and it oscillates through a SMALLER range. Only on resonance does the atom undergo complete population transfer, $P_e^{\max}=1$, which is the upper curve.

The traps are the near misses. Using $\Omega_0^{2}/\Delta^{2}=25/144=0.174$ forgets that the detuning adds in quadrature to $\Omega_0$. Using the amplitude ratio $\Omega_0/\Omega=5/13=0.385$ confuses a probability amplitude with a probability. Quoting the time-AVERAGED population $\tfrac{1}{2}\times0.1479=0.0740$ answers a different question than the one asked.""",
    ["quantum", "rabi-oscillations", "two-level-system", "detuning"],
    svg(330, b, "Rabi oscillations on and off resonance"),
    "detuning speeds the oscillation up and reduces its amplitude")

# ================================================ F08 spherical harmonics
F = GEO["F8"]


def frame(cx, cy, lab):
    return (ln(cx, cy + 92, cx, cy - 92, AX, 1.1, "3 3")
            + ln(cx - 68, cy, cx + 68, cy, AX, 1.1, "3 3")
            + tx(cx, cy + 122, lab, DIM, 12))


b = (frame(165, 165, "sketch P") + frame(320, 165, "sketch Q") + frame(475, 165, "sketch R")
     + '<polygon points="%s" fill="%s" fill-opacity="0.20" stroke="%s" stroke-width="2"/>' % (F["Y10"], CURVE, CURVE)
     + '<polygon points="%s" fill="%s" fill-opacity="0.20" stroke="%s" stroke-width="2"/>' % (F["Y11"], HI, HI)
     + '<polygon points="%s" fill="%s" fill-opacity="0.20" stroke="%s" stroke-width="2"/>' % (F["Y20"], GRN, GRN)
     + tx(165, 44, "z", DIM, 11) + tx(320, 44, "z", DIM, 11) + tx(475, 44, "z", DIM, 11))
add("AF16-08", "quantum", "angular momentum", "MCQ",
    r"""The three polar diagrams are plots of $|Y_{\ell m}(\theta,\phi)|^{2}$ against the polar angle $\theta$, with the $z$-axis vertical in each case. Sketch $P$ is a pair of lobes along $\pm z$ vanishing in the $xy$-plane; sketch $Q$ is a single torus of maximum weight in the $xy$-plane, vanishing on the $z$-axis; sketch $R$ has lobes along $\pm z$, a smaller ring around the equator, and TWO nodal cones. The correct identification is""",
    [r"""$P:\ \ell=1,m=0$; $Q:\ \ell=1,|m|=1$; $R:\ \ell=2,m=0$""",
     r"""$P:\ \ell=1,|m|=1$; $Q:\ \ell=1,m=0$; $R:\ \ell=2,|m|=1$""",
     r"""$P:\ \ell=2,m=0$; $Q:\ \ell=2,|m|=2$; $R:\ \ell=1,m=0$""",
     r"""$P:\ \ell=1,m=0$; $Q:\ \ell=2,|m|=2$; $R:\ \ell=2,|m|=1$"""],
    0,
    r"""Count the nodes; the shapes then follow with no algebra.

$|Y_{10}|^{2}\propto\cos^{2}\theta$ is maximal along $\pm z$ and vanishes at $\theta=\pi/2$: two lobes on the axis with ONE nodal plane. That is sketch $P$, so $P$ is $\ell=1,m=0$, the familiar $p_z$ shape.

$|Y_{1\pm1}|^{2}\propto\sin^{2}\theta$ is the complement: zero on the axis, maximal in the equatorial plane, and since the $\phi$ dependence $e^{\pm i\phi}$ drops out of the modulus squared, the figure is a torus about $z$. That is sketch $Q$.

$|Y_{20}|^{2}\propto(3\cos^{2}\theta-1)^{2}$ vanishes where $\cos\theta=\pm1/\sqrt{3}$, that is at $\theta=54.74^{\circ}$ and $125.26^{\circ}$: TWO nodal cones, large lobes along $\pm z$ and a smaller equatorial ring. That is sketch $R$, the $d_{z^{2}}$ shape.

The general rule is that $|Y_{\ell m}|$ has $\ell-|m|$ nodal cones in $\theta$ and $|m|$ nodal planes containing the $z$-axis, giving $\ell$ angular nodes in all. Sketch $R$ has two $\theta$-nodes and none in $\phi$, forcing $\ell=2,m=0$; that alone eliminates every distractor. Note also that $|m|=\ell$ states always hug the equator, which is the classical picture of an orbit in the $xy$-plane with $L$ along $z$.""",
    ["quantum", "spherical-harmonics", "angular-momentum", "nodal-structure"],
    svg(310, b, "polar plots of three spherical harmonics"),
    "sketches P, Q and R are plots of |Y|^2 with z vertical")

# ===================================================== F09 Mach-Zehnder
F = GEO["F9"]
BSx1, BSx2, yA, yB = 170, 470, 120, 240
b = (ARROW
     + ln(80, yA, BSx1, yA, HI, 2.2) + tx(96, yA - 10, "input", HI, 11, "start")
     + ln(BSx1, yA, BSx2, yA, CURVE, 2) + ln(BSx1, yA, BSx1, yB, CURVE, 2)
     + ln(BSx1, yB, BSx2, yB, CURVE, 2) + ln(BSx2, yA, BSx2, yB, CURVE, 2)
     + ln(BSx2, yA, 575, yA, GRN, 2.2) + ln(BSx2, yB, 575, yB, GRN, 2.2)
     + '<rect x="%d" y="%d" width="14" height="14" fill="%s" transform="rotate(45 %d %d)"/>' % (BSx1 - 7, yA - 7, DIM, BSx1, yA)
     + '<rect x="%d" y="%d" width="14" height="14" fill="%s" transform="rotate(45 %d %d)"/>' % (BSx2 - 7, yB - 7, DIM, BSx2, yB)
     + '<rect x="%d" y="%d" width="13" height="13" fill="%s" transform="rotate(45 %d %d)"/>' % (BSx1 - 6, yB - 6, AX, BSx1, yB)
     + '<rect x="%d" y="%d" width="13" height="13" fill="%s" transform="rotate(45 %d %d)"/>' % (BSx2 - 6, yA - 6, AX, BSx2, yA)
     + tx(BSx1, yA - 18, "BS1", DIM, 11) + tx(BSx2, yB + 26, "BS2", DIM, 11)
     + tx(BSx1 - 22, yB + 20, "M", DIM, 11) + tx(BSx2 + 20, yA - 14, "M", DIM, 11)
     + '<rect x="290" y="%d" width="34" height="20" fill="none" stroke="%s" stroke-width="1.6"/>' % (yB - 10, PINK)
     + tx(307, yB + 30, "phase  phi", PINK, 11)
     + tx(580, yA + 4, "port 1", GRN, 11, "start") + tx(580, yB + 4, "port 2", GRN, 11, "start")
     + tx(320, yA - 14, "upper arm", DIM, 10))
add("AF16-09", "quantum", "interference", "MSQ",
    r"""A single photon enters the balanced Mach-Zehnder interferometer shown, with two 50:50 beam splitters and a phase shifter $\phi$ in the lower arm. With $\phi=0$ every photon leaves by port 1. Which statement(s) is/are CORRECT?""",
    [r"""With the phase shifter set to $\phi=60^{\circ}$, the probability of detection at port 2 is exactly $1/4$""",
     r"""If a which-path detector able to identify the arm taken is inserted, the interference disappears and each port receives half the photons whatever the value of $\phi$""",
     r"""Because a single photon is sent at a time, no interference occurs and the two ports are always equally likely""",
     r"""Summed over both ports the detection probability is unity for every $\phi$, so the interferometer redistributes photons rather than absorbing them"""],
    [0, 1, 3],
    r"""Option A is correct. For a balanced interferometer the output probabilities are
$$P_1=\cos^{2}(\phi/2),\qquad P_2=\sin^{2}(\phi/2),$$
which correctly give $P_1=1$ at $\phi=0$ as stated. At $\phi=60^{\circ}$,
$$P_2=\sin^{2}30^{\circ}=(0.5)^{2}=0.250 .$$
The trap here is using $\sin^{2}\phi=0.75$ instead of $\sin^{2}(\phi/2)$: the half-angle is not decorative, it comes from the phase being applied to the AMPLITUDE in one arm only.

Option B is correct and is the heart of complementarity. Path information destroys the interference: the two alternatives become distinguishable, probabilities rather than amplitudes add, and each port gets $1/2$ regardless of $\phi$.

Option D is correct: $P_1+P_2=\cos^{2}(\phi/2)+\sin^{2}(\phi/2)=1$ for every $\phi$. The interferometer is lossless, and the phase only decides WHICH port the photon leaves by.

Option C is the trap, and it is the classic misconception. Interference here is not between two photons; it is between the two amplitudes for a SINGLE photon to reach a port. Sending photons one at a time changes nothing, and the fringes build up click by click, exactly as observed in single-photon experiments.""",
    ["quantum", "mach-zehnder", "interference", "complementarity"],
    svg(320, b, "Mach-Zehnder interferometer with a phase shifter"),
    "BS1 and BS2 are 50:50 beam splitters; M are mirrors")

# ================================================== F10 wavefunction shapes
F = GEO["F10"]


def wf_box(x0, x1, ymid, lab, curve, col, mark=""):
    return (ln(x0, ymid, x1, ymid, AX, 1.2)
            + ln(x0, ymid - 62, x0, ymid + 62, DIM, 1.6)
            + ln(x1, ymid - 62, x1, ymid + 62, DIM, 1.6)
            + pl(curve, col, 2.2)
            + tx((x0 + x1) / 2, ymid + 80, lab, DIM, 12) + mark)


b = (wf_box(F["LX0"], F["LX1"], 95, "sketch W", F["n1"], CURVE)
     + wf_box(F["RX0"], F["RX1"], 95, "sketch X", F["n3"], CURVE)
     + wf_box(F["LX0"], F["LX1"], 275, "sketch Y", F["bad"], PINK)
     + wf_box(F["RX0"], F["RX1"], 275, "sketch Z", F["kink"], PINK)
     + tx(320, 392, "walls of an infinite square well are drawn as vertical bars", DIM, 11))
add("AF16-10", "quantum", "bound states", "MCQ",
    r"""The four sketches are proposed energy eigenfunctions of a particle in a one-dimensional INFINITE square well, drawn between the walls. $W$ is a single hump vanishing at both walls; $X$ has three humps and vanishes at both walls; $Y$ vanishes at the left wall but is clearly non-zero at the right wall; $Z$ vanishes at both walls but is made of two straight segments meeting at a sharp corner in the middle of the well. Which statement is CORRECT?""",
    [r"""$Y$ is inadmissible because it violates the boundary condition, and $Z$ is inadmissible because a kink implies an infinite $\psi''$ where the potential is finite""",
     r"""$Y$ and $Z$ are both acceptable, since only continuity of $\psi$ is required and both are continuous""",
     r"""$X$ is inadmissible because an eigenfunction of a symmetric well cannot have a node at the centre""",
     r"""$Z$ is acceptable but $W$ is not, since the ground state of a symmetric well must have at least one node"""],
    0,
    r"""Take the four sketches in turn against the two conditions an eigenfunction must satisfy.

$W$ is the ground state: no interior node, symmetric, vanishing at both walls. Perfectly acceptable, which disposes of option D. The ground state of any one-dimensional well is NODELESS; requiring a node of it inverts the node theorem.

$X$ has three humps and therefore two interior nodes, so it is $n=3$. Acceptable. A node AT the centre is not merely allowed but compulsory for every even $n$, so option C is wrong; what a symmetric well guarantees is that eigenfunctions are alternately even and odd about the centre, not that they avoid the centre.

$Y$ fails the boundary condition. The wall is infinite, the wavefunction must vanish there, and $Y$ does not. Inadmissible.

$Z$ fails the smoothness condition. From $\psi''=\dfrac{2m}{\hbar^{2}}(V-E)\psi$, a finite $V$ in the interior forces $\psi''$ finite, so $\psi'$ is continuous and no kink is allowed. A discontinuous slope in the interior would require an infinite potential AT that point, such as a delta function, and none is present here. This is exactly why option B is wrong: continuity of $\psi$ alone is not enough, $\psi'$ must be continuous too wherever $V$ is finite.

Only option A states both failures correctly.""",
    ["quantum", "boundary-conditions", "eigenfunctions", "node-theorem"],
    svg(406, b, "four proposed eigenfunctions of an infinite square well"),
    "which sketches can be genuine energy eigenfunctions?")

# ========================================================= F11 spin echo
F = GEO["F11"]
b = (ARROW + axes(95, 250, 580, 45, "time (ms)", "transverse signal")
     + pl(F["env"], TXT, 4.0, "", "0.45")
     + pl(F["sig"], CURVE, 1.6)
     + ln(F["x_pi"], 250, F["x_pi"], 74, PINK, 1.3, "4 4")
     + tx(F["x_pi"], 66, "pi pulse", PINK, 11)
     + ln(F["x_echo"], 250, F["x_echo"], F["y_echo"] - 8, HI, 1.3, "4 4")
     + tx(F["x_echo"], F["y_echo"] - 26, "echo", HI, 11)
     + tx(196, 84, "free induction decay", DIM, 11)
     + tx(338, 162, "envelope  exp(-t/T2)", TXT, 11, "start")
     + tx(95, 266, "0", DIM, 10, "end"))
add("AF16-11", "quantum", "spin dynamics", "NAT",
    r"""In the spin-echo experiment sketched, a $\pi/2$ pulse at $t=0$ is followed by a $\pi$ pulse at $\tau=10\ \mathrm{ms}$, and an echo appears at $2\tau$. The free induction decay has a time constant $T_2^{*}=1.6\ \mathrm{ms}$, set mainly by static inhomogeneity of the field, while the true irreversible transverse relaxation time is $T_2=50\ \mathrm{ms}$. The echo amplitude, as a fraction of the initial signal, is""",
    [], "0.64 to 0.70",
    r"""The whole point of the echo is that it separates the two kinds of dephasing.

Spins in slightly different static fields precess at slightly different rates, so the free induction signal collapses in a time $T_2^{*}=1.6\ \mathrm{ms}$. That dephasing is REVERSIBLE: the $\pi$ pulse at $\tau$ flips the accumulated phases, each spin continues to precess at its own unchanged rate, and at $2\tau$ every phase has been undone. The echo is the recovery of that lost coherence, so $T_2^{*}$ does NOT appear in its amplitude.

What cannot be undone is genuinely random relaxation, which proceeds throughout the interval $2\tau$ with time constant $T_2$:
$$\frac{A(2\tau)}{A(0)}=e^{-2\tau/T_2}=e^{-20/50}=e^{-0.4}=0.670 .$$

The traps follow directly from mixing the two constants. Using $T_2^{*}$ gives $e^{-20/1.6}=e^{-12.5}\approx4\times10^{-6}$, an invisible echo, which is precisely the outcome the technique was invented to avoid. Using $e^{-\tau/T_2}=e^{-0.2}=0.819$ counts only the time before the $\pi$ pulse and forgets that relaxation continues during the refocusing period.

Repeating the sequence with several values of $\tau$ and fitting the decay of the echo peaks is the standard method for measuring the true $T_2$, free of any contribution from magnet inhomogeneity.""",
    ["quantum", "spin-echo", "relaxation", "magnetic-resonance"],
    svg(290, b, "spin echo: refocusing of reversible dephasing"),
    "the echo at 2 tau is limited by T2, not by T2*")

# ============================================ F12 SHO forbidden region
F = GEO["F12"]
b = (ARROW + axes(95, 265, 580, 45, "position x", "probability density / potential")
     + pl(F["para"], DIM, 1.8, "5 4")
     + '<polygon points="%s %.1f,%.1f %.1f,%.1f" fill="%s" fill-opacity="0.30" '
       'stroke="none"/>' % (F["tl"], F["xm"], F["y0"], 95, F["y0"], PINK)
     + '<polygon points="%s %.1f,%.1f %.1f,%.1f" fill="%s" fill-opacity="0.30" '
       'stroke="none"/>' % (F["tr"], 565, F["y0"], F["xp"], F["y0"], PINK)
     + pl(F["dens"], CURVE, 2.4)
     + ln(F["xm"], 265, F["xm"], 72, HI, 1.3, "4 4")
     + ln(F["xp"], 265, F["xp"], 72, HI, 1.3, "4 4")
     + tx(F["xm"], 64, "-a", HI, 11) + tx(F["xp"], 64, "+a", HI, 11)
     + tx(320, 104, "|psi_0|^2", CURVE, 11)
     + tx(150, 232, "classically", PINK, 10) + tx(150, 246, "forbidden", PINK, 10)
     + tx(520, 232, "classically", PINK, 10) + tx(520, 246, "forbidden", PINK, 10)
     + tx(556, 92, "V(x)", DIM, 11))
add("AF16-12", "quantum", "harmonic oscillator", "NAT",
    r"""The figure shows the ground-state probability density $|\psi_0(x)|^{2}=\sqrt{\alpha/\pi}\,e^{-\alpha x^{2}}$ of a one-dimensional harmonic oscillator, together with the potential and the classical turning points $\pm a$ of a classical oscillator of the same energy $E_0=\tfrac{1}{2}\hbar\omega$, where $a=1/\sqrt{\alpha}$ and $\alpha=m\omega/\hbar$. The total probability of finding the particle in the shaded classically forbidden region, given $\mathrm{erf}(1)=0.8427$, is""",
    [], "0.150 to 0.165",
    r"""The classical turning point is where the whole energy is potential:
$$\tfrac{1}{2}m\omega^{2}a^{2}=\tfrac{1}{2}\hbar\omega\ \Longrightarrow\ a^{2}=\frac{\hbar}{m\omega}=\frac{1}{\alpha},\qquad a=\frac{1}{\sqrt{\alpha}},$$
as the figure states. The forbidden region is $|x|>a$, and it consists of TWO separate tails, so
$$P=2\int_{a}^{\infty}\sqrt{\frac{\alpha}{\pi}}\,e^{-\alpha x^{2}}\,dx .$$
Substituting $u=\sqrt{\alpha}\,x$, so that $x=a$ becomes $u=1$,
$$P=\frac{2}{\sqrt{\pi}}\int_{1}^{\infty}e^{-u^{2}}du=\mathrm{erfc}(1)=1-\mathrm{erf}(1)=1-0.8427=0.1573 .$$

So about $16\%$ of the time the particle is found where a classical oscillator of the same energy could never be. This is pure tunnelling into a forbidden region, and it is largest for the ground state, falling steadily as $n$ grows, which is the correspondence principle at work.

The traps are all near misses on the same integral. Quoting $\mathrm{erf}(1)=0.843$ gives the probability of being INSIDE the classically allowed region. Forgetting the factor of two and taking only the right-hand tail gives $0.0786$. Note the shaded region is deliberately drawn as two disjoint pieces, since integrating straight across the middle would sweep in the entire allowed region and is the error the factor of two is guarding against.""",
    ["quantum", "harmonic-oscillator", "tunnelling", "error-function"],
    svg(305, b, "ground state of a harmonic oscillator and its turning points"),
    "the shaded tails lie beyond the classical turning points +-a")

# ============================================================ assemble
assert len(Q) == 12, "expected 12 questions, got %d" % len(Q)
for q in Q:
    assert "PLACEHOLDER" not in json.dumps(q), "placeholder left in %s" % q["id"]
    assert q["figSvg"].startswith("<svg"), "%s has no figure" % q["id"]
    if q["type"] == "MCQ":
        assert len(q["opts"]) == 4 and isinstance(q["ans"], int)
        assert len(set(q["opts"])) == 4, "duplicate option in %s" % q["id"]
    elif q["type"] == "MSQ":
        assert len(q["opts"]) == 4 and isinstance(q["ans"], list) and len(q["ans"]) >= 2
        assert len(set(q["opts"])) == 4, "duplicate option in %s" % q["id"]
        for k in range(4):
            assert re.search(r"Option %s\b" % "ABCD"[k], q["sol"]), \
                "%s: solution never mentions Option %s" % (q["id"], "ABCD"[k])
    else:
        assert q["opts"] == [] and re.match(r"^-?[\d.]+ to -?[\d.]+$", q["ans"])
        lo, hi = [float(v) for v in q["ans"].split(" to ")]
        assert lo < hi, "%s: empty NAT band" % q["id"]

# MSQ false options must not pile up at one slot
slots = [0, 0, 0, 0]
for q in Q:
    if q["type"] == "MSQ":
        for k in range(4):
            if k not in q["ans"]:
                slots[k] += 1
assert max(slots) <= 2, "MSQ false options cluster at one position: %s" % slots

tally = {}
for q in Q:
    tally[q["type"]] = tally.get(q["type"], 0) + 1
lanes = {}
for q in Q:
    lanes[q["lane"]] = lanes.get(q["lane"], 0) + 1

bank = {
    "id": "pf-apex-fig-16", "label": "APEX FIGURES XVI - quantum & nuclear measurement",
    "series": "APEX-GATE", "stage": "apex", "minted": "2026-08-27", "aiGenerated": True,
    "note": ("AI-generated GATE-level practice. Twelve figure-based questions on quantum "
             "dynamics and nuclear measurement technique. Not a past paper."),
    "durationSec": 2400, "totalQ": 12, "maxScore": 24, "figCount": 12,
    "partCounts": {"quantum": lanes.get("quantum", 0), "nuclear": lanes.get("nuclear", 0)},
    "typeTally": tally, "questions": Q,
}
assert sum(q["correctMarks"] for q in Q) == bank["maxScore"]

js = ('window.FORGE_BANKS = window.FORGE_BANKS || {};\n'
      'window.FORGE_BANKS["pf-apex-fig-16"] = '
      + json.dumps(bank, ensure_ascii=False, indent=2) + ';\n')
io.open(OUT, "w", encoding="utf-8").write(js)
print("wrote %s  (%d bytes)" % (OUT, os.path.getsize(OUT)))
print("  types %s   lanes %s   MSQ false-slot spread %s" % (tally, lanes, tuple(slots)))
print("  MCQ key: %s" % "".join("ABCD"[q["ans"]] for q in Q if q["type"] == "MCQ"))
