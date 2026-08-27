window.FORGE_BANKS = window.FORGE_BANKS || {};
window.FORGE_BANKS["pf-apex-nf-1"] = {
  "id": "pf-apex-nf-1",
  "label": "APEX TEXT I — GATE sting (no figures · 12 Q)",
  "series": "APEX-NF",
  "stage": "N1",
  "minted": "2026-08-26",
  "aiGenerated": true,
  "note": "Exam-level TEXT set 1. No diagrams; sting is in the algebra and the traps.",
  "durationSec": 2400,
  "totalQ": 12,
  "maxScore": 24,
  "figCount": 0,
  "partCounts": {
    "TXT": 12
  },
  "typeTally": {
    "MCQ": 7,
    "MSQ": 3,
    "NAT": 2
  },
  "questions": [
    {
      "id": "AN1-01",
      "n": 1,
      "lane": "quantum",
      "sub": "commutators",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Evaluate $[\\hat{x}^2,\\hat{p}_x]$. (Use $[\\hat{x},\\hat{p}_x]=i\\hbar$.)",
      "figSvg": "",
      "opts": [
        "$0$",
        "$i\\hbar\\hat{x}$",
        "$2i\\hbar\\hat{x}$",
        "$2i\\hbar\\hat{p}_x$"
      ],
      "ans": 2,
      "sol": "$[x^2,p]=x[x,p]+[x,p]x=i\\hbar x+i\\hbar x=2i\\hbar x$. Not $2i\\hbar p$ (that is $[x,p^2]$).",
      "tags": [
        "commutator"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-02",
      "n": 2,
      "lane": "quantum",
      "sub": "hydrogen",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "A hydrogen atom (non-relativistic, infinite proton mass) absorbs a photon and goes from $n=2$ to $n=4$. The photon energy in eV, using $13.6\\,\\mathrm{eV}$ and reporting two decimals, is",
      "figSvg": "",
      "opts": [],
      "ans": "2.54 to 2.56",
      "sol": "$E=13.6(1/4-1/16)=13.6\\times(3/16)=2.55\\,\\mathrm{eV}$. (Lyman $\\alpha$ is $10.2$; Balmer $\\alpha$ is $1.89$.)",
      "tags": [
        "hydrogen"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN1-03",
      "n": 3,
      "lane": "em",
      "sub": "maxwell-vac",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "In free space ($\\rho=0$, $\\mathbf{J}=0$) which of the following is/are TRUE?",
      "figSvg": "",
      "opts": [
        "$\\nabla\\cdot\\mathbf{E}=0$ and $\\nabla\\cdot\\mathbf{B}=0$",
        "$\\nabla\\times\\mathbf{E}=-\\partial\\mathbf{B}/\\partial t$",
        "$c=1/\\sqrt{\\mu_0\\varepsilon_0}$ is the unique speed of plane electromagnetic waves",
        "$\\mathbf{E}$ and $\\mathbf{B}$ in a plane wave are parallel to each other and to $\\mathbf{k}$"
      ],
      "ans": [
        0,
        1,
        2
      ],
      "sol": "Vacuum Maxwell (A,B). Wave speed $c$ (C). In a plane wave $\\mathbf{E}\\perp\\mathbf{B}\\perp\\mathbf{k}$ (D false).",
      "tags": [
        "maxwell"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN1-04",
      "n": 4,
      "lane": "solid",
      "sub": "fermi",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "For a 3D free-electron gas, $E_F\\propto n^{\\alpha}$ where $n$ is the number density. The exponent $\\alpha$ is",
      "figSvg": "",
      "opts": [
        "$1/3$",
        "$2/3$",
        "$1$",
        "$3/2$"
      ],
      "ans": 1,
      "sol": "$k_F=(3\\pi^2 n)^{1/3}$, $E_F=\\hbar^2 k_F^2/2m\\propto n^{2/3}$. Density of states at $E_F$ goes as $E^{1/2}$, not $E_F$ itself.",
      "tags": [
        "fermi"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-05",
      "n": 5,
      "lane": "quantum",
      "sub": "3d-box",
      "type": "NAT",
      "marks": 2,
      "diff": "apex",
      "stem": "A particle is in a 3D cubic infinite well of side $L$. The degeneracy of the first excited level (next above the unique ground state) is",
      "figSvg": "",
      "opts": [],
      "ans": "2.99 to 3.01",
      "sol": "Ground state $(1,1,1)$, $n^2=3$. First excited: $n^2=6$ from permutations of $(2,1,1)$ — three states. (Not 6; that double-counts or includes spin.)",
      "tags": [
        "3d-box"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN1-06",
      "n": 6,
      "lane": "quantum",
      "sub": "addition",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "An electron ($s=1/2$) is in an orbital with $\\ell=2$. The possible values of the total angular momentum quantum number $j$ are",
      "figSvg": "",
      "opts": [
        "$2$ only",
        "$2$ and $1$",
        "$5/2$ and $3/2$",
        "$3$ and $1$"
      ],
      "ans": 2,
      "sol": "$j=\\ell\\pm s=2\\pm 1/2=5/2,\\,3/2$. Integer $j$ would be for integer spin.",
      "tags": [
        "clebsch"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-07",
      "n": 7,
      "lane": "thermo",
      "sub": "maxwell-rel",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "From $dU=T\\,dS-P\\,dV$ which Maxwell relation(s) follow?",
      "figSvg": "",
      "opts": [
        "$(\\partial T/\\partial V)_S= -(\\partial P/\\partial S)_V$",
        "$(\\partial T/\\partial P)_S=(\\partial V/\\partial S)_P$",
        "$(\\partial S/\\partial V)_T=(\\partial P/\\partial T)_V$",
        "$(\\partial S/\\partial P)_T= -(\\partial V/\\partial T)_P$"
      ],
      "ans": [
        0
      ],
      "sol": "Mixed partials of $U(S,V)$ give only (A). (C) is from $F=U-TS$; (D) from $G$; (B) from $H$. One letter only.",
      "tags": [
        "maxwell-rel"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN1-08",
      "n": 8,
      "lane": "relativity",
      "sub": "energy",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A particle of rest energy $mc^2$ has kinetic energy equal to its rest energy. Its speed in units of $c$ is",
      "figSvg": "",
      "opts": [
        "$\\sqrt{3}/2$",
        "$1/\\sqrt{2}$",
        "$1/2$",
        "$\\sqrt{8}/3$"
      ],
      "ans": 0,
      "sol": "$K=(\\gamma-1)mc^2=mc^2\\Rightarrow\\gamma=2$. $1/\\sqrt{1-\\beta^2}=2\\Rightarrow\\beta=\\sqrt{3}/2$. $\\sqrt{1/2}$ is $\\gamma=\\sqrt{2}$.",
      "tags": [
        "relativity"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-09",
      "n": 9,
      "lane": "em",
      "sub": "cyclotron-f",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Non-relativistic cyclotron frequency $\\omega_c=|q|B/m$ for an electron in $B=0.10\\,\\mathrm{T}$ is closest to",
      "figSvg": "",
      "opts": [
        "$1.8\\times 10^{9}\\,\\mathrm{rad\\,s^{-1}}$",
        "$1.8\\times 10^{12}\\,\\mathrm{rad\\,s^{-1}}$",
        "$1.8\\times 10^{11}\\,\\mathrm{rad\\,s^{-1}}$",
        "$1.8\\times 10^{10}\\,\\mathrm{rad\\,s^{-1}}$"
      ],
      "ans": 3,
      "sol": "$e/m_e\\approx 1.76\\times 10^{11}\\,\\mathrm{C\\,kg^{-1}}$, $\\omega_c=(e/m)B\\approx 1.76\\times 10^{10}\\,\\mathrm{rad\\,s^{-1}}$ at $0.10\\,\\mathrm{T}$.",
      "tags": [
        "cyclotron"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-10",
      "n": 10,
      "lane": "atomic",
      "sub": "selection",
      "type": "MSQ",
      "marks": 2,
      "diff": "apex",
      "stem": "Electric-dipole (E1) selection rules in the hydrogenic approximation (spin ignored for $\\ell$). Which is/are allowed?",
      "figSvg": "",
      "opts": [
        "$2p\\to 1s$",
        "$2s\\to 1s$",
        "$3d\\to 2p$",
        "$3d\\to 1s$"
      ],
      "ans": [
        0,
        2
      ],
      "sol": "$\\Delta\\ell=\\pm 1$. $2p\\to1s$ ($\\ell:1\\to0$) and $3d\\to2p$ ($2\\to1$) allowed. $2s\\to1s$ and $3d\\to1s$ are $\\Delta\\ell=0$ and $2$ — forbidden as E1.",
      "tags": [
        "selection"
      ],
      "correctMarks": 2,
      "wrongMarks": 0
    },
    {
      "id": "AN1-11",
      "n": 11,
      "lane": "classical",
      "sub": "virial",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "For a bound orbit in $V=-k/r$ (Kepler), the time-averaged kinetic and potential energies satisfy",
      "figSvg": "",
      "opts": [
        "$\\langle T\\rangle= -\\langle V\\rangle/2$",
        "$\\langle T\\rangle= -\\langle V\\rangle$",
        "$\\langle T\\rangle= \\langle V\\rangle$",
        "$\\langle T\\rangle= -2\\langle V\\rangle$"
      ],
      "ans": 0,
      "sol": "Virial: $2\\langle T\\rangle=n\\langle V\\rangle$ for $V\\propto r^n$. Here $n=-1$, so $2\\langle T\\rangle=-\\langle V\\rangle\\Rightarrow \\langle T\\rangle=-\\langle V\\rangle/2$. Also $E=\\langle T\\rangle+\\langle V\\rangle=\\langle V\\rangle/2=-\\langle T\\rangle$.",
      "tags": [
        "virial"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    },
    {
      "id": "AN1-12",
      "n": 12,
      "lane": "statmech",
      "sub": "equipartition",
      "type": "MCQ",
      "marks": 2,
      "diff": "apex",
      "stem": "A classical diatomic ideal gas (rigid rotor, vibration frozen) has molar $C_V$ equal to",
      "figSvg": "",
      "opts": [
        "$(3/2)R$",
        "$(7/2)R$",
        "$3R$",
        "$(5/2)R$"
      ],
      "ans": 3,
      "sol": "3 translational + 2 rotational quadratic terms: $C_V=(5/2)R$. $7/2$ includes vibration; $3/2$ is monatomic.",
      "tags": [
        "equipartition"
      ],
      "correctMarks": 2,
      "wrongMarks": 0.66
    }
  ]
};
