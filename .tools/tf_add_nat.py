#!/usr/bin/env python3
"""Author NAT mocks for the four lanes that have none: quantum, emtheory,
thermo, classical.

These are AUTHORED, not converted. The conversion pass (tf_convert_types.py)
was rightly limited to MCQs whose four options were numeric, unit-consistent
and well separated, which those four lanes simply did not supply. Writing
fresh items is the only honest way to give them NAT coverage.

Every answer below was computed in numpy/sympy first and the value is echoed
in the `vfy` field. Tolerance bands are explicit [lo, hi] pairs sized to the
rounding a candidate would plausibly carry through the calculation -- wide
enough not to punish a legitimate 3-significant-figure route, tight enough
that a wrong method lands outside.

Units are stored so that the panel's setMathText renders them: anything with
a backslash MUST be wrapped in $...$, or it prints literally.
"""
import io
import json
import os
import re
import subprocess

HOME = "/home/user"

# (pid, sub, concept, q, lo, hi, unit, sol, vfy)
MOCKS = {
    "quantum": {
        "id": "TF-QM-N1", "lane": "quantum",
        "title": "QM numerical answer type",
        "focus": ["wells", "hydrogen", "tunnelling", "perturbation"],
        "problems": [
            ("nat-well", "wells-bound-states", "infinite-well-transition",
             r"""An electron is confined to a one-dimensional infinite square well of width $0.500\ \mathrm{nm}$. Calculate the photon energy required for the transition from the ground state to the $n=3$ level, in $\mathrm{eV}$.""",
             11.91, 12.16, "eV",
             r"""For an infinite well $E_n=\dfrac{n^{2}h^{2}}{8mL^{2}}$, so the ground-state energy is $E_1=\dfrac{h^{2}}{8m_eL^{2}}$. Substituting $L=0.500\ \mathrm{nm}$ gives $E_1=1.504\ \mathrm{eV}$. The transition energy is $E_3-E_1=(9-1)E_1=8E_1=12.03\ \mathrm{eV}$. The trap is to report $E_3=9E_1=13.54\ \mathrm{eV}$, the level energy rather than the DIFFERENCE, or to use $(3-1)E_1$ by forgetting that the energy scales as $n^{2}$.""",
             r"""$E_1=\dfrac{(6.626\times10^{-34})^{2}}{8(9.109\times10^{-31})(5.00\times10^{-10})^{2}}=2.410\times10^{-19}\ \mathrm{J}=1.5041\ \mathrm{eV}$; $8E_1=12.033\ \mathrm{eV}$."""),
            ("nat-hydrogenic", "hydrogen-atom", "expectation-radius",
             r"""For the ground state of the hydrogen-like ion $\mathrm{Li}^{2+}$ ($Z=3$), calculate the expectation value $\langle r\rangle$ in picometres.""",
             26.20, 26.72, "pm",
             r"""For a hydrogenic $1s$ state $\langle r\rangle=\dfrac{3a_0}{2Z}$, which is $1.5$ times the Bohr radius divided by $Z$. With $Z=3$, $\langle r\rangle=\dfrac{3(52.918\ \mathrm{pm})}{6}=26.46\ \mathrm{pm}$. Two traps sit here: quoting $a_0/Z=17.64\ \mathrm{pm}$, which is the MOST PROBABLE radius rather than the mean, and forgetting the $Z$ scaling altogether to give $79.4\ \mathrm{pm}$.""",
             r"""$\langle r\rangle=\dfrac{3a_0}{2Z}=\dfrac{3(5.29177\times10^{-11})}{2(3)}=2.6459\times10^{-11}\ \mathrm{m}=26.459\ \mathrm{pm}$."""),
            ("nat-tunnel", "wells-tunneling", "barrier-transmission",
             r"""An electron of energy $2.00\ \mathrm{eV}$ is incident on a rectangular barrier of height $5.00\ \mathrm{eV}$ and width $0.300\ \mathrm{nm}$. Using the standard thick-barrier approximation $T\simeq16\dfrac{E}{V_0}\left(1-\dfrac{E}{V_0}\right)e^{-2\kappa a}$, calculate the transmission probability, expressed as a percentage.""",
             1.78, 1.96, r"$\%$",
             r"""The decay constant is $\kappa=\dfrac{\sqrt{2m_e(V_0-E)}}{\hbar}$. With $V_0-E=3.00\ \mathrm{eV}$ this gives $\kappa=8.874\times10^{9}\ \mathrm{m^{-1}}$, so $2\kappa a=5.324$ and $e^{-2\kappa a}=4.868\times10^{-3}$. The prefactor is $16(0.4)(0.6)=3.84$, giving $T=1.87\times10^{-2}$, or $1.87\%$. The common error is dropping the factor of two in the exponent, which yields $0.24\%$ and understates the tunnelling by nearly an order of magnitude.""",
             r"""$\kappa=\sqrt{2(9.109\times10^{-31})(3.00\times1.602\times10^{-19})}/1.0546\times10^{-34}=8.8736\times10^{9}\ \mathrm{m^{-1}}$; $T=3.84e^{-5.3241}=1.871\times10^{-2}$."""),
            ("nat-spin", "angular-spin", "spin-measurement-probability",
             r"""A spin-$\tfrac{1}{2}$ particle is prepared in the state $|\psi\rangle=\dfrac{1}{\sqrt{5}}\left(|{\uparrow}_z\rangle+2|{\downarrow}_z\rangle\right)$. Calculate the probability of obtaining $+\hbar/2$ in a measurement of $S_x$.""",
             0.885, 0.915, "",
             r"""Expand in the $S_x$ basis using $|{\uparrow}_x\rangle=\dfrac{1}{\sqrt{2}}\left(|{\uparrow}_z\rangle+|{\downarrow}_z\rangle\right)$. Then $\langle{\uparrow}_x|\psi\rangle=\dfrac{1}{\sqrt{2}}\cdot\dfrac{1}{\sqrt{5}}(1+2)=\dfrac{3}{\sqrt{10}}$, so the probability is $\dfrac{9}{10}=0.900$. The trap is to reuse the $z$-basis weights and answer $\tfrac{1}{5}$ or $\tfrac{4}{5}$: those are the probabilities for $S_z$, and a measurement along a different axis requires re-expansion.""",
             r"""$P=\left|\dfrac{1}{\sqrt{2}}\left(\tfrac{1}{\sqrt5}+\tfrac{2}{\sqrt5}\right)\right|^{2}=\dfrac{9}{10}=0.9$; the complementary $P(-\hbar/2)=\dfrac{1}{10}$ confirms normalisation."""),
            ("nat-perturb", "perturbation", "first-order-shift",
             r"""A particle in a one-dimensional infinite well of width $L=1.00\ \mathrm{nm}$ is perturbed by $H'=\lambda\,\delta\!\left(x-\tfrac{L}{2}\right)$ with $\lambda=1.50\times10^{-29}\ \mathrm{J\,m}$. Calculate the first-order energy shift of the GROUND state, in $\mathrm{meV}$.""",
             184.0, 190.5, "meV",
             r"""First-order perturbation theory gives $E^{(1)}=\langle\psi_1|H'|\psi_1\rangle=\lambda|\psi_1(L/2)|^{2}$. Since $\psi_1(x)=\sqrt{2/L}\sin(\pi x/L)$ peaks at the centre with $|\psi_1(L/2)|^{2}=2/L$, the shift is $E^{(1)}=\dfrac{2\lambda}{L}$. Substituting gives $3.00\times10^{-20}\ \mathrm{J}=187.3\ \mathrm{meV}$. Note the $n=2$ state would be UNSHIFTED, because it has a node exactly at the centre — a favourite follow-up.""",
             r"""$E^{(1)}=2(1.50\times10^{-29})/(1.00\times10^{-9})=3.00\times10^{-20}\ \mathrm{J}=0.18725\ \mathrm{eV}=187.25\ \mathrm{meV}$."""),
            ("nat-sho", "harmonic-oscillator", "oscillator-spread",
             r"""An electron is bound in a one-dimensional harmonic potential of angular frequency $\omega=3.1416\times10^{14}\ \mathrm{rad\,s^{-1}}$. Calculate the root-mean-square displacement $\sqrt{\langle x^{2}\rangle}$ in the $n=2$ state, in picometres.""",
             950.0, 970.0, "pm",
             r"""For the harmonic oscillator $\langle x^{2}\rangle_n=\left(n+\tfrac{1}{2}\right)\dfrac{\hbar}{m\omega}$. With $n=2$ this is $\dfrac{5\hbar}{2m_e\omega}=9.2125\times10^{-19}\ \mathrm{m^{2}}$, so the rms displacement is $9.598\times10^{-10}\ \mathrm{m}=959.8\ \mathrm{pm}$. The trap is to use $n=2$ in place of $n+\tfrac{1}{2}$, giving $\sqrt{2\hbar/m\omega}$ and an answer about $3\%$ low, or to forget the square root entirely.""",
             r"""$\langle x^{2}\rangle=\dfrac{5(1.0546\times10^{-34})}{2(9.109\times10^{-31})(3.1416\times10^{14})}=9.2125\times10^{-19}\ \mathrm{m^{2}}$; $\sqrt{\cdot}=959.82\ \mathrm{pm}$."""),
            ("nat-degeneracy", "bound-states-3d", "cubic-box-levels",
             r"""For a particle in a three-dimensional cubic box, consider the level with quantum numbers $(n_x,n_y,n_z)=(2,2,1)$. Calculate the ratio of its energy to the ground-state energy.""",
             2.94, 3.06, "",
             r"""Energies scale as $n_x^{2}+n_y^{2}+n_z^{2}$. The ground state $(1,1,1)$ gives $3$; the level $(2,2,1)$ gives $4+4+1=9$. The ratio is therefore $9/3=3.00$ exactly. The trap is to treat the box as one-dimensional and answer $4$, or to compute $9/1$ by forgetting that the ground state itself sums to three rather than one. Note this level is threefold degenerate, since $(2,1,2)$ and $(1,2,2)$ share the energy.""",
             r"""$E\propto\sum n_i^{2}$: $(2,2,1)\to9$, $(1,1,1)\to3$, ratio exactly $3$."""),
            ("nat-rydberg", "hydrogen-atom", "ionisation-energy",
             r"""Calculate the energy required to ionise a hydrogen atom that is initially in the $n=4$ state, in $\mathrm{eV}$.""",
             0.838, 0.862, "eV",
             r"""The bound-state energies are $E_n=-\dfrac{13.606\ \mathrm{eV}}{n^{2}}$, so $E_4=-\dfrac{13.606}{16}=-0.8504\ \mathrm{eV}$. Ionisation means promotion to $E_\infty=0$, so the energy required is $+0.850\ \mathrm{eV}$. The trap is to quote $13.6\ \mathrm{eV}$, the ionisation energy from the GROUND state, or to compute the $n=4\to n=1$ difference of $12.75\ \mathrm{eV}$, which is emission rather than ionisation.""",
             r"""$E_4=-13.606/16=-0.85038\ \mathrm{eV}$; ionisation energy $=|E_4|=0.8504\ \mathrm{eV}$."""),
        ],
    },
    "emtheory": {
        "id": "TF-EM-N1", "lane": "emtheory",
        "title": "EM numerical answer type",
        "focus": ["capacitance", "waves", "waveguides", "radiation"],
        "problems": [
            ("nat-coax", "electrostatics", "coaxial-capacitance",
             r"""A long air-filled coaxial cable has inner conductor radius $1.00\ \mathrm{mm}$ and outer conductor inner radius $4.00\ \mathrm{mm}$. Calculate the capacitance per unit length, in $\mathrm{pF/m}$.""",
             39.5, 40.8, "pF/m",
             r"""Applying Gauss's law between the conductors gives $E(r)=\dfrac{\lambda}{2\pi\varepsilon_0r}$, and integrating from $a$ to $b$ gives $V=\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{b}{a}$. Hence $\dfrac{C}{L}=\dfrac{2\pi\varepsilon_0}{\ln(b/a)}$. With $b/a=4$, $\ln4=1.3863$ and $C/L=40.13\ \mathrm{pF/m}$. The trap is using $\log_{10}$ instead of the natural logarithm, which inflates the answer to $92.4\ \mathrm{pF/m}$.""",
             r"""$C/L=2\pi(8.8542\times10^{-12})/\ln(4)=5.5632\times10^{-11}/1.38629=4.0130\times10^{-11}\ \mathrm{F/m}=40.130\ \mathrm{pF/m}$."""),
            ("nat-skin", "waves-media", "skin-depth",
             r"""Calculate the skin depth in copper at a frequency of $1.00\ \mathrm{MHz}$, given $\sigma=5.96\times10^{7}\ \mathrm{S\,m^{-1}}$ and $\mu=\mu_0$. Give the answer in micrometres.""",
             64.2, 66.2, r"$\mu\mathrm{m}$",
             r"""For a good conductor $\delta=\sqrt{\dfrac{2}{\omega\mu\sigma}}$. With $\omega=2\pi\times10^{6}=6.2832\times10^{6}\ \mathrm{rad\,s^{-1}}$, the product $\omega\mu_0\sigma=4.705\times10^{8}$, so $\delta=6.519\times10^{-5}\ \mathrm{m}=65.19\ \mathrm{\mu m}$. The classic error is substituting $f$ for $\omega$, which omits the $2\pi$ and inflates the depth by $\sqrt{2\pi}\approx2.5$ to about $163\ \mathrm{\mu m}$.""",
             r"""$\delta=\sqrt{2/(6.2832\times10^{6}\times4\pi\times10^{-7}\times5.96\times10^{7})}=6.5192\times10^{-5}\ \mathrm{m}$."""),
            ("nat-waveguide", "waveguides", "te10-cutoff",
             r"""A rectangular waveguide has internal broad-wall dimension $a=2.286\ \mathrm{cm}$. Calculate the cutoff frequency of the dominant $\mathrm{TE}_{10}$ mode, in $\mathrm{GHz}$.""",
             6.49, 6.63, "GHz",
             r"""The cutoff for $\mathrm{TE}_{mn}$ is $f_c=\dfrac{c}{2}\sqrt{\left(\dfrac{m}{a}\right)^{2}+\left(\dfrac{n}{b}\right)^{2}}$, which for the dominant mode reduces to $f_c=\dfrac{c}{2a}$, depending only on the BROAD wall. Substituting gives $f_c=\dfrac{2.998\times10^{8}}{2(0.02286)}=6.557\ \mathrm{GHz}$. Two traps: using the narrow dimension $b$, and writing $c/a$ without the factor of two, which doubles the answer to $13.1\ \mathrm{GHz}$.""",
             r"""$f_c=2.99792458\times10^{8}/(2\times0.02286)=6.5571\times10^{9}\ \mathrm{Hz}$ — the standard WR-90 X-band value."""),
            ("nat-brewster", "fresnel-polarization", "brewster-angle",
             r"""Light travelling in air is incident on a flat glass surface of refractive index $1.50$. Calculate the Brewster angle, in degrees.""",
             55.7, 56.9, r"$^\circ$",
             r"""At the Brewster angle the reflected and refracted rays are perpendicular, which gives $\tan\theta_B=\dfrac{n_2}{n_1}$. With $n_2/n_1=1.50$, $\theta_B=\arctan(1.50)=56.31^{\circ}$, and the reflected light is then completely polarised perpendicular to the plane of incidence. The trap is to use $\sin\theta=1/n$, which is the CRITICAL angle formula ($41.8^{\circ}$) and applies to total internal reflection going the other way.""",
             r"""$\theta_B=\arctan(1.5)=56.3099^{\circ}$; check $\theta_B+\theta_t=90^{\circ}$ with $\theta_t=\arcsin(\sin56.31^{\circ}/1.5)=33.69^{\circ}$."""),
            ("nat-intensity", "maxwell-poynting", "wave-intensity",
             r"""A plane electromagnetic wave in vacuum has peak electric field amplitude $E_0=100.0\ \mathrm{V\,m^{-1}}$. Calculate the time-averaged intensity, in $\mathrm{W\,m^{-2}}$.""",
             13.05, 13.50, r"W/m$^2$",
             r"""The time-averaged Poynting magnitude is $\langle S\rangle=\tfrac{1}{2}\varepsilon_0cE_0^{2}$, the factor of one half coming from averaging $\cos^{2}$. Substituting gives $\tfrac{1}{2}(8.854\times10^{-12})(2.998\times10^{8})(10^{4})=13.27\ \mathrm{W\,m^{-2}}$. Omitting the one-half, that is using the peak rather than the average, doubles the answer to $26.5$ — the single most common slip in this calculation.""",
             r"""$\langle S\rangle=0.5\times8.8542\times10^{-12}\times2.9979\times10^{8}\times100^{2}=13.2721\ \mathrm{W\,m^{-2}}$."""),
            ("nat-solenoid", "magnetostatics", "solenoid-field",
             r"""A long solenoid of length $50.0\ \mathrm{cm}$ has $1000$ turns and carries a current of $2.00\ \mathrm{A}$. Calculate the magnitude of the magnetic field near its centre, in $\mathrm{mT}$.""",
             4.95, 5.10, "mT",
             r"""Ampere's law applied to a long solenoid gives $B=\mu_0nI$ where $n$ is the number of turns PER UNIT LENGTH. Here $n=1000/0.500=2000\ \mathrm{m^{-1}}$, so $B=(4\pi\times10^{-7})(2000)(2.00)=5.027\times10^{-3}\ \mathrm{T}=5.03\ \mathrm{mT}$. The dominant trap is using the total turn count $N=1000$ in place of $n$, which inflates the answer by the factor $L=0.5$ and gives $2.51\ \mathrm{T}$, an absurdly large field that should itself signal the error.""",
             r"""$B=4\pi\times10^{-7}\times2000\times2=5.0265\times10^{-3}\ \mathrm{T}=5.0265\ \mathrm{mT}$."""),
            ("nat-larmor", "radiation", "larmor-power",
             r"""An electron undergoes an instantaneous acceleration of $1.00\times10^{20}\ \mathrm{m\,s^{-2}}$. Using the non-relativistic Larmor formula, calculate the radiated power, in units of $10^{-14}\ \mathrm{W}$.""",
             5.60, 5.82, r"$10^{-14}$ W",
             r"""The Larmor formula is $P=\dfrac{q^{2}a^{2}}{6\pi\varepsilon_0c^{3}}$. The denominator evaluates to $6\pi(8.854\times10^{-12})(2.998\times10^{8})^{3}=4.5\times10^{14}$, and the numerator is $(1.602\times10^{-19})^{2}(10^{20})^{2}=2.567\times10^{2}$. Dividing gives $P=5.708\times10^{-14}\ \mathrm{W}$, so the answer is $5.71$. Watch the cube on $c$: using $c^{2}$ inflates the result by $3\times10^{8}$.""",
             r"""$P=(1.602177\times10^{-19})^{2}(10^{20})^{2}/[6\pi(8.8542\times10^{-12})(2.99792\times10^{8})^{3}]=5.7083\times10^{-14}\ \mathrm{W}$."""),
            ("nat-sphere", "electrostatics", "isolated-sphere-capacitance",
             r"""Calculate the capacitance of an isolated conducting sphere of radius $5.00\ \mathrm{cm}$ in vacuum, in $\mathrm{pF}$.""",
             5.45, 5.68, "pF",
             r"""An isolated sphere held at potential $V=\dfrac{Q}{4\pi\varepsilon_0R}$ has capacitance $C=Q/V=4\pi\varepsilon_0R$. With $R=0.0500\ \mathrm{m}$ this gives $C=5.563\times10^{-12}\ \mathrm{F}=5.56\ \mathrm{pF}$. Note the linear dependence on radius: the trap is to expect an area or volume scaling and insert $R^{2}$, which gives a value $20$ times too small.""",
             r"""$C=4\pi(8.8542\times10^{-12})(0.05)=5.5632\times10^{-12}\ \mathrm{F}=5.5632\ \mathrm{pF}$."""),
        ],
    },
    "thermo": {
        "id": "TF-TH-N1", "lane": "thermo",
        "title": "Thermo numerical answer type",
        "focus": ["radiation", "kinetic-theory", "quantum-stats", "cycles"],
        "problems": [
            ("nat-wien", "blackbody", "wien-displacement",
             r"""The effective surface temperature of the Sun is $5800\ \mathrm{K}$. Using Wien's displacement law, calculate the wavelength of peak spectral emission, in nanometres.""",
             494.0, 505.0, "nm",
             r"""Wien's displacement law gives $\lambda_{\max}=\dfrac{b}{T}$ with $b=2.8978\times10^{-3}\ \mathrm{m\,K}$. Substituting $T=5800\ \mathrm{K}$ gives $\lambda_{\max}=4.996\times10^{-7}\ \mathrm{m}=499.6\ \mathrm{nm}$, in the green, which is why the solar spectrum peaks in the middle of the visible band. The trap is to use the frequency form of the law: the peak of the spectral radiance per unit FREQUENCY corresponds to a different wavelength, about $880\ \mathrm{nm}$, because $\lambda_{\max}\nu_{\max}\neq c$.""",
             r"""$\lambda_{\max}=2.897772\times10^{-3}/5800=4.99616\times10^{-7}\ \mathrm{m}=499.62\ \mathrm{nm}$."""),
            ("nat-stefan", "blackbody", "stefan-boltzmann",
             r"""Calculate the total power radiated per unit area by a black body at $1000\ \mathrm{K}$, in $\mathrm{kW\,m^{-2}}$.""",
             56.1, 57.3, r"kW/m$^2$",
             r"""The Stefan-Boltzmann law gives $j=\sigma T^{4}$ with $\sigma=5.6704\times10^{-8}\ \mathrm{W\,m^{-2}K^{-4}}$. At $T=1000\ \mathrm{K}$, $T^{4}=10^{12}$ and $j=5.670\times10^{4}\ \mathrm{W\,m^{-2}}=56.70\ \mathrm{kW\,m^{-2}}$. The trap is a factor-of-four error from confusing the emitted flux with the energy density $u=4\sigma T^{4}/c$, or forgetting that the exponent applies to the ABSOLUTE temperature.""",
             r"""$j=5.670374\times10^{-8}\times(1000)^{4}=5.67037\times10^{4}\ \mathrm{W\,m^{-2}}=56.704\ \mathrm{kW\,m^{-2}}$."""),
            ("nat-vrms", "kinetic-theory", "molecular-speeds",
             r"""Calculate the root-mean-square speed of nitrogen molecules ($M=28.0\ \mathrm{g\,mol^{-1}}$) at $300\ \mathrm{K}$, in $\mathrm{m\,s^{-1}}$.""",
             511.0, 523.0, "m/s",
             r"""From kinetic theory $v_{\mathrm{rms}}=\sqrt{\dfrac{3RT}{M}}$ with $M$ in $\mathrm{kg\,mol^{-1}}$. Substituting gives $\sqrt{3(8.314)(300)/0.0280}=516.8\ \mathrm{m\,s^{-1}}$. Two traps: leaving $M$ in grams, which inflates the answer by $\sqrt{1000}$, and confusing the three characteristic speeds — the most probable is $422\ \mathrm{m\,s^{-1}}$ (factor $\sqrt{2}$) and the mean is $476\ \mathrm{m\,s^{-1}}$ (factor $\sqrt{8/\pi}$).""",
             r"""$v_{\mathrm{rms}}=\sqrt{3(8.314463)(300)/0.0280134}=516.84\ \mathrm{m\,s^{-1}}$."""),
            ("nat-mixing", "laws-maxwell", "entropy-of-mixing",
             r"""One mole of an ideal gas A and one mole of a different ideal gas B, initially separated at the same temperature and pressure, are allowed to mix freely at constant total volume and temperature. Calculate the total entropy change, in $\mathrm{J\,K^{-1}}$.""",
             11.30, 11.75, "J/K",
             r"""Each gas expands irreversibly into twice its original volume, so each contributes $\Delta S=nR\ln2$. The total is $\Delta S=2R\ln2=2(8.3145)(0.6931)=11.53\ \mathrm{J\,K^{-1}}$. The essential subtlety is the Gibbs paradox: if the two gases were IDENTICAL the entropy change would be exactly zero, because no macroscopically distinguishable change occurs. The trap is answering $R\ln2=5.76$ by treating the mixture as a single mole.""",
             r"""$\Delta S=2(8.314463)\ln2=11.5263\ \mathrm{J\,K^{-1}}$."""),
            ("nat-fermi", "quantum-stats", "fermi-energy",
             r"""Copper has a free-electron number density $n=8.49\times10^{28}\ \mathrm{m^{-3}}$. Calculate the Fermi energy, in $\mathrm{eV}$.""",
             6.90, 7.19, "eV",
             r"""For a free-electron gas $E_F=\dfrac{\hbar^{2}}{2m_e}\left(3\pi^{2}n\right)^{2/3}$. Evaluating $3\pi^{2}n=2.514\times10^{30}$ and raising to the two-thirds power gives $1.842\times10^{20}$, so $E_F=1.128\times10^{-18}\ \mathrm{J}=7.04\ \mathrm{eV}$. The corresponding Fermi temperature is about $81{,}700\ \mathrm{K}$, which is why room temperature counts as "cold" for the electron gas. A common trap is using $(3\pi^{2}n)^{3/2}$ with the exponent inverted.""",
             r"""$E_F=\dfrac{(1.054572\times10^{-34})^{2}}{2(9.109384\times10^{-31})}(3\pi^{2}\times8.49\times10^{28})^{2/3}=1.1285\times10^{-18}\ \mathrm{J}=7.0438\ \mathrm{eV}$."""),
            ("nat-schottky", "ensembles-partition", "schottky-peak",
             r"""For a two-level system with energy gap $\varepsilon$, the heat capacity has a maximum at a particular temperature. Calculate the value of the dimensionless ratio $k_BT/\varepsilon$ at that maximum.""",
             0.408, 0.426, "",
             r"""With $x=\varepsilon/k_BT$ the heat capacity is $C=k_Bx^{2}\dfrac{e^{x}}{(1+e^{x})^{2}}$. Setting $dC/dx=0$ gives the transcendental condition $x\tanh(x/2)=2$, whose root is $x=2.3994$. The requested ratio is therefore $1/x=0.4168$. The physical content is that the Schottky peak occurs when the thermal energy is comparable to, but somewhat below, the level spacing. The trap is answering $1$, by assuming the peak sits exactly at $k_BT=\varepsilon$.""",
             r"""Numerical root of $\dfrac{d}{dx}\left[x^{2}e^{x}/(1+e^{x})^{2}\right]=0$ is $x=2.39936$, giving $1/x=0.416778$."""),
            ("nat-carnot", "engines-cycles", "carnot-work",
             r"""A Carnot engine absorbs $1200\ \mathrm{J}$ of heat from a reservoir at $800\ \mathrm{K}$ and rejects heat to a reservoir at $320\ \mathrm{K}$. Calculate the work output per cycle, in joules.""",
             712.0, 728.0, "J",
             r"""The Carnot efficiency is $\eta=1-\dfrac{T_c}{T_h}=1-\dfrac{320}{800}=0.600$, so the work output is $W=\eta Q_h=0.600(1200)=720\ \mathrm{J}$, with $480\ \mathrm{J}$ rejected. The temperatures must be ABSOLUTE; using Celsius values here would give a completely different and meaningless efficiency. A second trap is reporting $Q_c=480\ \mathrm{J}$, the rejected heat, in place of the work.""",
             r"""$\eta=1-320/800=0.6$; $W=0.6\times1200=720\ \mathrm{J}$; check $Q_c=Q_h-W=480\ \mathrm{J}$ and $Q_c/Q_h=0.4=T_c/T_h$."""),
            ("nat-bec", "bec", "condensation-temperature",
             r"""A gas of $^{87}\mathrm{Rb}$ atoms has number density $1.00\times10^{19}\ \mathrm{m^{-3}}$. Calculate the Bose-Einstein condensation temperature, in nanokelvin. Use $T_c=\dfrac{2\pi\hbar^{2}}{mk_B}\left(\dfrac{n}{2.612}\right)^{2/3}$.""",
             84.0, 87.5, "nK",
             r"""The atomic mass is $m=87\times1.6605\times10^{-27}=1.4445\times10^{-25}\ \mathrm{kg}$. The prefactor $\dfrac{2\pi\hbar^{2}}{mk_B}=3.503\times10^{-17}$, and $\left(n/2.612\right)^{2/3}=(3.829\times10^{18})^{2/3}=2.447\times10^{12}$. Multiplying gives $T_c=8.574\times10^{-8}\ \mathrm{K}=85.7\ \mathrm{nK}$. The trap is dropping the factor $2.612=\zeta(3/2)$, which raises the answer by about $1.9$ times.""",
             r"""$T_c=\dfrac{2\pi(1.054572\times10^{-34})^{2}}{(1.44465\times10^{-25})(1.380649\times10^{-23})}\left(\dfrac{10^{19}}{2.612}\right)^{2/3}=8.5736\times10^{-8}\ \mathrm{K}$."""),
        ],
    },
    "classical": {
        "id": "TF-CM-N1", "lane": "classical",
        "title": "Classical numerical answer type",
        "focus": ["relativity", "oscillations", "rigid-body", "orbits"],
        "problems": [
            ("nat-ke", "relativity", "relativistic-kinetic-energy",
             r"""A proton (rest energy $938.272\ \mathrm{MeV}$) travels at $\beta=0.800$. Calculate its kinetic energy, in $\mathrm{MeV}$.""",
             618.0, 633.0, "MeV",
             r"""The Lorentz factor is $\gamma=\dfrac{1}{\sqrt{1-0.64}}=\dfrac{1}{0.600}=1.6667$. The relativistic kinetic energy is $T=(\gamma-1)mc^{2}=0.6667\times938.272=625.5\ \mathrm{MeV}$. Two traps: quoting $\gamma mc^{2}=1563.8\ \mathrm{MeV}$, which is the TOTAL energy, and using the Newtonian $\tfrac{1}{2}mv^{2}=300.2\ \mathrm{MeV}$, which is wrong by more than a factor of two at this speed.""",
             r"""$\gamma=1/\sqrt{1-0.8^{2}}=1.666667$; $T=(1.666667-1)(938.272)=625.515\ \mathrm{MeV}$."""),
            ("nat-muon", "relativity", "time-dilation-decay-length",
             r"""Muons with proper lifetime $2.1970\ \mathrm{\mu s}$ travel at $\beta=0.9950$. Calculate the mean distance they travel in the laboratory frame before decaying, in kilometres.""",
             6.42, 6.70, "km",
             r"""The Lorentz factor is $\gamma=\dfrac{1}{\sqrt{1-0.995^{2}}}=10.013$. In the laboratory the dilated lifetime is $\gamma\tau$, so the mean decay length is $d=\gamma\beta c\tau=10.013\times0.995\times2.998\times10^{8}\times2.197\times10^{-6}=6562\ \mathrm{m}=6.56\ \mathrm{km}$. Neglecting dilation gives only $656\ \mathrm{m}$ — a factor of ten short, and precisely the discrepancy that makes cosmic-ray muons detectable at sea level.""",
             r"""$\gamma=10.01252$; $d=10.01252\times0.995\times2.99792458\times10^{8}\times2.1970\times10^{-6}=6561.7\ \mathrm{m}$."""),
            ("nat-normalmode", "small-oscillations", "coupled-oscillator-modes",
             r"""Two equal masses $m=0.500\ \mathrm{kg}$ are connected in a line by three identical springs of stiffness $k=200\ \mathrm{N\,m^{-1}}$, the outer springs being anchored to fixed walls. Calculate the angular frequency of the HIGHER normal mode, in $\mathrm{rad\,s^{-1}}$.""",
             34.1, 35.2, "rad/s",
             r"""The two normal modes are the symmetric one, in which the masses move together and the central spring is unstretched, giving $\omega_1=\sqrt{k/m}$, and the antisymmetric one, in which they move oppositely and the central spring is doubly effective, giving $\omega_2=\sqrt{3k/m}$. With $k/m=400$, $\omega_2=\sqrt{1200}=34.64\ \mathrm{rad\,s^{-1}}$. The trap is reporting the lower mode $\omega_1=20.0$, or using $\sqrt{2k/m}=28.3$ by miscounting the restoring force on the antisymmetric mode.""",
             r"""Eigenvalues of $\dfrac{k}{m}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ are $k/m$ and $3k/m$; $\sqrt{3(200)/0.5}=34.641\ \mathrm{rad\,s^{-1}}$."""),
            ("nat-pendulum", "rigid-body", "physical-pendulum",
             r"""A uniform thin rod of length $1.000\ \mathrm{m}$ swings as a physical pendulum about a horizontal axis through one end. Taking $g=9.807\ \mathrm{m\,s^{-2}}$, calculate the period of small oscillations, in seconds.""",
             1.622, 1.655, "s",
             r"""For a physical pendulum $T=2\pi\sqrt{\dfrac{I}{mgd}}$. A uniform rod about its end has $I=\dfrac{mL^{2}}{3}$ with the centre of mass at $d=\dfrac{L}{2}$, so $T=2\pi\sqrt{\dfrac{2L}{3g}}=1.638\ \mathrm{s}$. The trap is to treat it as a simple pendulum of length $L$, giving $2.006\ \mathrm{s}$: the rod's mass distribution makes it swing FASTER than a point mass at its tip, its equivalent simple length being $2L/3$.""",
             r"""$T=2\pi\sqrt{2(1.000)/(3\times9.80665)}=1.63823\ \mathrm{s}$."""),
            ("nat-kepler", "central-orbits", "keplers-third-law",
             r"""A planet orbits the Sun with semi-major axis $1.524\ \mathrm{AU}$. Using Kepler's third law, calculate its orbital period, in years.""",
             1.862, 1.901, "y",
             r"""In solar-system units Kepler's third law is simply $T^{2}=a^{3}$ with $T$ in years and $a$ in astronomical units. Hence $T=a^{3/2}=1.524^{1.5}=1.881\ \mathrm{yr}$, the orbital period of Mars. The trap is to invert the exponent and compute $a^{2/3}=1.325$, or to assume a linear relation and answer $1.524$.""",
             r"""$T=1.524^{1.5}=1.88138\ \mathrm{yr}$; squaring gives $3.5396=1.524^{3}$, confirming the law."""),
            ("nat-rocket", "constraints", "tsiolkovsky-equation",
             r"""A rocket in field-free space has an exhaust velocity of $3000\ \mathrm{m\,s^{-1}}$ and a mass ratio (initial to final) of $3.00$. Calculate the change in speed, in $\mathrm{m\,s^{-1}}$.""",
             3260.0, 3335.0, "m/s",
             r"""The Tsiolkovsky rocket equation gives $\Delta v=v_e\ln\dfrac{m_i}{m_f}=3000\ln3=3000(1.0986)=3296\ \mathrm{m\,s^{-1}}$. The logarithmic dependence is the key physical point: tripling the mass ratio does not triple $\Delta v$. Two traps: using $\log_{10}3=0.477$ to get $1431$, and multiplying by the mass ratio directly to get $9000$.""",
             r"""$\Delta v=3000\times\ln(3)=3000\times1.098612=3295.84\ \mathrm{m\,s^{-1}}$."""),
            ("nat-rolling", "rigid-body", "rolling-without-slipping",
             r"""A uniform solid sphere rolls without slipping from rest down an incline of $30.0^{\circ}$. Taking $g=9.807\ \mathrm{m\,s^{-2}}$, calculate the acceleration of its centre of mass, in $\mathrm{m\,s^{-2}}$.""",
             3.465, 3.540, r"m/s$^2$",
             r"""For a body rolling without slipping, $a=\dfrac{g\sin\theta}{1+I/mR^{2}}$. A solid sphere has $I=\tfrac{2}{5}mR^{2}$, so the denominator is $1.4$ and $a=\dfrac{5}{7}g\sin\theta=\dfrac{5}{7}(9.807)(0.500)=3.502\ \mathrm{m\,s^{-2}}$. Note this is independent of both mass and radius. The trap is to answer $g\sin\theta=4.90$, the frictionless SLIDING result, which ignores the rotational inertia entirely.""",
             r"""$a=(5/7)(9.80665)(\sin30^{\circ})=3.50238\ \mathrm{m\,s^{-2}}$; the sliding value would be $4.903$."""),
            ("nat-escape", "central-orbits", "escape-velocity",
             r"""Calculate the escape velocity from the surface of the Earth, taking $M=5.972\times10^{24}\ \mathrm{kg}$, $R=6.371\times10^{6}\ \mathrm{m}$ and $G=6.674\times10^{-11}\ \mathrm{N\,m^{2}kg^{-2}}$. Give the answer in $\mathrm{km\,s^{-1}}$.""",
             11.02, 11.35, "km/s",
             r"""Setting the total energy to zero, $\tfrac{1}{2}mv^{2}=\dfrac{GMm}{R}$, gives $v_{\mathrm{esc}}=\sqrt{\dfrac{2GM}{R}}$. Substituting yields $1.1186\times10^{4}\ \mathrm{m\,s^{-1}}=11.19\ \mathrm{km\,s^{-1}}$. The trap is to omit the factor of two and compute the circular ORBITAL speed $\sqrt{GM/R}=7.91\ \mathrm{km\,s^{-1}}$; the two differ by exactly $\sqrt{2}$.""",
             r"""$v=\sqrt{2(6.674\times10^{-11})(5.972\times10^{24})/6.371\times10^{6}}=1.11857\times10^{4}\ \mathrm{m\,s^{-1}}$."""),
        ],
    },
}

POSREF = [r"[Oo]ption\s+[A-D]\b", r"[Oo]ption[- ]\d", r"\boptions?\s+\d",
          r"[Cc]hoice\s+[A-D]\b", r"\bstatements?\s+\d"]


def build_mock(spec):
    problems = []
    for i, (pid, sub, concept, q, lo, hi, unit, sol, vfy) in enumerate(spec["problems"]):
        assert lo < hi, "band order in %s" % pid
        mid = (lo + hi) / 2.0
        halfwidth = (hi - lo) / 2.0
        assert halfwidth / abs(mid) < 0.05, "band too wide in %s" % pid
        assert len(sol) > 200, "thin solution in %s" % pid
        for pat in POSREF:
            assert not re.search(pat, sol + " " + vfy), "positional ref in %s" % pid
        # a unit containing a backslash must be wrapped in $...$ or the panel
        # prints it literally -- the \AA bug found in the previous batch
        if "\\" in unit:
            assert unit.startswith("$") and unit.endswith("$"), \
                "raw-latex unit in %s: %r" % (pid, unit)
        p = {
            "id": "%s-Q%02d" % (spec["id"], i + 1),
            "sub": sub, "concept": concept, "diff": "apex", "t": "NAT",
            "q": q, "o": [], "a": [lo, hi], "sol": sol, "vfy": vfy,
        }
        if unit:
            p["unit"] = unit
        problems.append(p)
    assert len(problems) == 8, "%s has %d" % (spec["id"], len(problems))
    return {
        "id": spec["id"], "lane": spec["lane"], "title": spec["title"],
        "focus": spec["focus"], "minutes": 20, "maxScore": 40,
        "tier": "apex", "problems": problems,
    }


APPEND_JS = r"""
const fs = require("fs");
global.window = {};
eval(fs.readFileSync(process.argv[1], "utf8"));
const keys = Object.keys(window.TOPICFORGE_BANKS);
const lane = keys[keys.length - 1];
const bank = window.TOPICFORGE_BANKS[lane];
const mock = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
if (bank.mocks.some(m => m.id === mock.id)) { console.log(lane + ": already present, skipped"); process.exit(0); }
bank.mocks.push(mock);
const out = "window.TOPICFORGE_BANKS = Object.assign(window.TOPICFORGE_BANKS || {}, "
  + JSON.stringify({ [lane]: bank }, null, 1) + ");\n";
fs.writeFileSync(process.argv[3], out);
console.log(lane + ": appended " + mock.id + " (" + mock.problems.length + " NAT)");
"""


def main():
    for lane, spec in MOCKS.items():
        mock = build_mock(spec)
        mf = "/tmp/tf_nat_%s.json" % lane
        io.open(mf, "w", encoding="utf-8").write(json.dumps(mock, ensure_ascii=False))
        src = os.path.join(HOME, "topicforge-bank-%s.js" % lane)
        dst = "/tmp/tf_nat_new_%s.js" % lane
        out = subprocess.run(["node", "-e", APPEND_JS, src, mf, dst],
                             capture_output=True, text=True, timeout=300)
        if out.returncode != 0:
            raise RuntimeError("%s: %s" % (lane, out.stderr[:500]))
        print("  " + out.stdout.strip())
    print("candidates in /tmp/tf_nat_new_*.js")


if __name__ == "__main__":
    main()
