# ScientificLab 1.0 — Modèles scientifiques / Scientific models

[Accueil / Home](README.md) · [English README](README_EN.md) · [Guide utilisateur / User guide](USER_GUIDE.md) · [Architecture](TECHNICAL.md)

Ce document décrit les modèles effectivement utilisés dans les six interfaces graphiques de l’archive `scientificLab 5.zip` (code scientifique identique à l’archive 4 / scientific code unchanged from archive 4). Les exemples sont des références théoriques arrondies, et non de nouveaux tests exécutés. Les modèles sont éducatifs : ils simplifient la réalité et ne constituent pas une validation expérimentale.

This document describes the models actually used in the six graphical modules of the `scientificLab 5.zip` (code scientifique identique à l’archive 4 / scientific code unchanged from archive 4) archive. Examples are rounded theoretical reference values, not newly executed tests. These educational models simplify reality and are not experimental validation.

## 1. Mathématiques / Mathematics

Source: `mathematiques_gui.py`, `moteur_math.py`.

| Relation | Interprétation / Meaning |
|---|---|
| $D_f=\{x\in\mathbb R:f(x)\text{ est défini}\}$ | Domaine réel / Real domain |
| $f'(a)=\lim_{h\to0}(f(a+h)-f(a))/h$ | Dérivée / Derivative, when the finite two-sided limit exists |
| $f''=(f')'$ | Dérivée seconde / Second derivative |
| $f(x)=0$ | Racines / Roots |
| $f'(x)=0$ | Points stationnaires / Stationary points |
| $y=f(a)+f'(a)(x-a)$ | Tangente ordinaire / Ordinary tangent |

**FR.** Le domaine est calculé sur l’expression originale avant simplification. Le logiciel utilise SymPy pour les calculs symboliques et NumPy pour l’échantillonnage des courbes. Les limites à l’infini et les limites latérales aux bornes visibles sont étudiées lorsque possible. Les racines de la dérivée ne sont pas nécessairement des extrema. Les tangentes verticales et demi-tangentes sont traitées séparément. La syntaxe utilise notamment `**`, `sqrt`, `ln`, `exp`, `sin`, `cos`, `tan` et `abs`.

**EN.** The domain is computed from the original expression before simplification. SymPy handles symbolic computations and NumPy samples curves. Limits at infinity and one-sided limits at visible boundaries are evaluated when possible. Stationary points need not be extrema. Vertical tangents and half-tangents are handled separately. The parser supports the operators and functions listed above.

**Exemple / Example:** `x**3-3*x+2`: $f'=3x^2-3$, $f''=6x$; maximum local at $x=-1$, $f(-1)=4$; minimum local at $x=1$, $f(1)=0$. For `(x**2-1)/(x-1)`, the simplified expression is $x+1$ but $x=1$ remains excluded.

**Limites / Limitations:** symbolic results and differentiability domains may be incomplete or conservative for complex expressions; finite plot sampling cannot prove continuity or detect every feature. Parser restrictions reduce, but do not eliminate, expensive computations.

## 2. Physique nucléaire / Nuclear physics

Source: `radioactivite_gui.py` (`calculer_decroissance`).

| Relation | Grandeur / Quantity |
|---|---|
| $\lambda=\ln(2)/t_{1/2}$ | Constante radioactive / Decay constant (s⁻¹) |
| $N(t)=N_0e^{-\lambda t}$ | Noyaux restants / Remaining nuclei |
| $N_d=N_0(1-e^{-\lambda t})$ | Noyaux désintégrés / Decayed nuclei |
| $A_0=\lambda N_0$ | Activité initiale / Initial activity (Bq) |
| $A(t)=\lambda N(t)$ | Activité / Activity (Bq) |
| $100N/N_0$, $100N_d/N_0$ | Pourcentages / Percentages |

$t,t_{1/2}$: seconds; $N_0$: initial number of nuclei (positive), $t_{1/2}>0$, $t\ge0$.

**FR.** Un seul radionucléide, sans production de nouveaux noyaux parents, avec constante de désintégration fixe. L’évolution représente une moyenne statistique et non les instants de désintégration individuels. Le calcul utilise `expm1` pour les petites durées afin de limiter les pertes de précision.

**EN.** Single radionuclide, constant decay rate, no production of parent nuclei. The curve represents a statistical expectation, not individual decay events. `expm1` improves precision for short durations.

**Exemple / Example:** $N_0=1000$, $t_{1/2}=10$ s, $t=10$ s: $\lambda\approx0.069315$ s⁻¹, $N=500$, $N_d=500$, $A\approx34.6574$ Bq.

## 3. Ondes / Waves

Source: `ondes_gui.py` (`mecanique_valeurs`, `lumiere_valeurs`, `refraction_valeurs`).

### 3.1 Onde mécanique progressive / Travelling mechanical wave

| Relation | Grandeur / Quantity |
|---|---|
| $T=1/f$ | Période / Period (s) |
| $\lambda=v/f=vT$ | Longueur d’onde / Wavelength (m) |
| $\tau=d/v$ | Retard / Delay (s) |
| $\omega=2\pi f$ | Pulsation / Angular frequency (rad/s) |
| $k=2\pi/\lambda$ | Nombre d’onde / Wave number (rad/m) |
| $y(x,t)=A\sin(2\pi(x/\lambda-t/T))$ | Élongation / Displacement (cm in the interface) |

$f$ in Hz, $v$ in m/s, $d,x$ in m, $t$ in s, $A$ in cm. The application requires positive frequency, speed and amplitude, and nonnegative distance and time.

**FR / EN.** Onde sinusoïdale se propageant vers les x croissants, sans amortissement ni dispersion. / Sinusoidal wave travelling in the positive x direction, without damping or dispersion.

**Exemple / Example:** $f=2$ Hz, $v=4$ m/s, $d=6$ m: $T=0.5$ s, $\lambda=2$ m, $\tau=1.5$ s.

### 3.2 Lumière / Light

$c=299792458$ m/s; $\lambda_0$ is the vacuum wavelength entered in nm (multiply by $10^{-9}$ for metres); $n$ is the dimensionless refractive index.

- $f=c/\lambda_0$ (with wavelength in metres), $T=1/f$.
- $v=c/n$, $\lambda_m=\lambda_0/n$ (same wavelength unit as input).
- La fréquence reste constante au passage entre milieux immobiles. / Frequency remains constant across a stationary interface.
- L’interface accepte $1\le n\le100$ et une longueur d’onde positive. / The interface accepts this index range and positive wavelength.

**Exemple / Example:** 600 nm, $n=1.5$: $f\approx4.99654\times10^{14}$ Hz, $v\approx1.99862\times10^8$ m/s, $\lambda_m=400$ nm. Visible spectrum display is approximate (380–780 nm); the plotted optical amplitude is normalized.

### 3.3 Réfraction / Refraction

$n_1\sin i=n_2\sin r$. Angles are measured from the normal and entered in degrees. If $n_1>n_2$, $i_c=\arcsin(n_2/n_1)$; for $i>i_c$ total internal reflection occurs. At the critical angle the refracted ray is tangent to the interface. Code accepts $0\le i<90^\circ$ and indices in [1,100], with a small numerical tolerance near the critical angle.

**Exemple / Example:** $n_1=1.5$, $n_2=1$: $i_c\approx41.81^\circ$; $i=50^\circ$ gives total internal reflection.

**Limites / Limitations:** homogeneous media, geometrical optics, no absorption or polarization model; no prediction of reflected/transmitted intensity.

## 4. Mécanique / Mechanics

Source: `mecanique_gui.py` (`rectiligne`, `projectile`).

### 4.1 MRU et MRUV / Uniform and uniformly accelerated motion

- $x(t)=x_0+v_0t+at^2/2$; $v(t)=v_0+at$; $\Delta x=x(t)-x_0$.
- MRU / uniform motion: $a=0$.
- Si $a\ne0$, changement de sens possible à $t_*= -v_0/a$. Si $0<t_*<t$, distance $D=|x(t_*)-x_0|+|x(t)-x(t_*)|$; sinon $D=|\Delta x|$. / If the turning time lies inside the interval, sum the absolute lengths of both segments; otherwise use absolute displacement.

Units: position and distance in m, velocity in m/s, acceleration in m/s², time in s (nonnegative).

**Exemple / Example:** $x_0=0$, $v_0=10$, $a=-2$, $t=8$: $x=16$ m, $v=-6$ m/s, turning time 5 s, distance $25+9=34$ m.

### 4.2 Projectile / Projectile motion

| Relation | Grandeur / Quantity |
|---|---|
| $v_x=v_0\cos\theta$, $v_{y0}=v_0\sin\theta$ | Composantes initiales / Initial components |
| $x=v_xt$, $y=h+v_{y0}t-gt^2/2$ | Trajectoire / Trajectory |
| $v_y=v_{y0}-gt$ | Vitesse verticale / Vertical velocity |
| $T=(v_{y0}+\sqrt{v_{y0}^2+2gh})/g$ | Durée de vol / Flight time |
| $H=h+v_{y0}^2/(2g)$ | Hauteur maximale / Maximum height above ground |
| $R=v_xT$ | Portée / Range |
| $v_{impact}=\sqrt{v_x^2+v_{y0}^2+2gh}$ | Vitesse à l’impact / Impact speed |

$h$ in m, $g$ in m/s², $v_0$ in m/s, angle in degrees. Code accepts $0\le\theta\le90^\circ$, $h\ge0$, $g>0$, $v_0\ge0$.

**Exemple / Example:** $v_0=20$, $\theta=45^\circ$, $h=0$, $g=9.81$: $T\approx2.883$ s, $H\approx10.194$ m, $R\approx40.775$ m, impact speed 20 m/s.

**Limites / Limitations:** point mass, flat ground, constant acceleration and gravity, no air resistance, wind or rotation.

## 5. Chimie / Chemistry

Source: `chimie_gui.py` (five tabs).

### 5.1 pH et ions / pH and ions

Ideal aqueous model at 25 °C; concentrations in mol/L.

- $pH=-\log_{10}([H_3O^+]/(1\,\mathrm{mol/L}))$.
- $pOH=14-pH$; $[H_3O^+]=10^{-pH}$ mol/L; $[OH^-]=10^{pH-14}$ mol/L.
- $[H_3O^+][OH^-]=10^{-14}$ (mol/L)² in this model.

**FR.** Le programme limite le pH à [0,14]. En réalité, des pH hors de cet intervalle existent ; le pH rigoureux dépend de l’activité ionique et le produit ionique de l’eau dépend de la température.

**EN.** The application restricts pH to [0,14]. Real pH values can fall outside that range; rigorous pH depends on ionic activity, and the water ion product depends on temperature.

**Exemple / Example:** $[H_3O^+]=10^{-3}$ mol/L → pH 3, pOH 11, $[OH^-]=10^{-11}$ mol/L.

### 5.2 Concentration / Concentration

$n=m/M$, $C=n/V$, $n=CV$, $C_m=m/V$. Here $m$ is mass (g), $M$ molar mass (g/mol), $n$ amount (mol), $V$ volume (L), $C$ molar concentration (mol/L), $C_m$ mass concentration (g/L). Positive volume and molar mass; nonnegative solute amount or concentration.

**Exemple / Example:** $m=5.85$ g, $M=58.5$ g/mol, $V=0.5$ L → $n=0.1$ mol, $C=0.2$ mol/L, $C_m=11.7$ g/L.

### 5.3 Dilution

$C_1V_1=C_2V_2$, $C_2=C_1V_1/V_2$, $F=V_2/V_1=C_1/C_2$. Concentrations in mol/L; both volumes in mL in the interface. Solute amount conserved, no reaction; $C_1>0$ and $V_2\ge V_1>0$.

**Exemple / Example:** 1 mol/L, 10 mL diluted to 100 mL → 0.1 mol/L, $F=10$.

### 5.4 Cinétique / Kinetics

Model with first-order approach to final extent $x_f$, constant solution volume $V$:

- $x(t)=x_f(1-e^{-kt})$; $t_{1/2}=\ln(2)/k$.
- $v(t)=\frac1V\frac{dx}{dt}=kx_fe^{-kt}/V$; $v(0)=kx_f/V$.
- Progression / progress: $100x(t)/x_f$ (%).

$x,x_f$ in mol, $k$ in s⁻¹, $t$ in s, $V$ in L, $v$ in mol·L⁻¹·s⁻¹. Positive $x_f,k,V$, nonnegative time.

**Exemple / Example:** $x_f=0.1$ mol, $k=0.2$ s⁻¹, $V=0.5$ L: half-time 3.466 s; at half-time, $x=0.05$ mol and $v=0.02$ mol·L⁻¹·s⁻¹.

**Limites / Limitations:** fixed kinetic constant, no general reaction-order fitting, no temperature dependence or multi-step mechanism.

## 6. Finance

Source: `finance_gui.py` (five tabs). Currency shown in DH; annual rates entered in percent and divided by 100. Models assume fixed rates, no taxes, no fees, no random market fluctuations. Educational simulations, not investment forecasts or advice.

### 6.1 Intérêts simples / Simple interest

$C_f=C_0(1+rt)$, $G=C_f-C_0$. $t$ in years, $r$ annual decimal rate; positive initial capital, nonnegative duration, nonnegative final capital.

Example: 10,000 DH, 5%, 10 years → 15,000 DH; gain 5,000 DH.

### 6.2 Intérêts composés / Compound interest

$C_f=C_0(1+r)^t$, $G=C_f-C_0$, $ROI=100G/C_0$. Positive initial capital, $r>-1$, nonnegative duration. Fractional-year values use the same exponential model.

Example: 10,000 DH, 5%, 10 years → 16,288.95 DH.

### 6.3 Versements mensuels / Monthly contributions

Annual effective rate converted to monthly rate $j=(1+r)^{1/12}-1$. End-of-month payment $P$, initial capital $C_0$, whole number of months $m=12t$.

Implemented recurrence: $C_{q+1}=C_q(1+j)+P$.

Equivalent closed form for $j\ne0$: $C_m=C_0(1+j)^m+P((1+j)^m-1)/j$. At $j=0$: $C_m=C_0+mP$.

Total contributed $C_0+mP$; gain $C_m-(C_0+mP)$. Nonnegative capital and payment; annual rate greater than −100%; whole-month duration, 1–1200 months. The code uses `log1p` and `expm1` for rate conversion and iteration rather than dividing by a near-zero rate.

Example: 10,000 DH initially + 1,000 DH/month, 5% effective annual return, 10 years → 170,652.11 DH; total contributed 130,000 DH; gain 40,652.11 DH.

### 6.4 Rentabilité / Return on investment

$G=C_f-C_0$, $ROI=100(C_f-C_0)/C_0$. Positive initial capital, nonnegative final value. This is a total return, not an annualized return.

Example: 10,000 DH → 7,500 DH: loss 2,500 DH and ROI −25%.

### 6.5 Inflation

$C_{real}=C_{nominal}/(1+i)^t$, variation $C_{real}-C_{nominal}$. Here $i$ is the annual decimal inflation rate, $t$ is in years, and purchasing power is expressed in base-year DH. Nonnegative nominal capital and duration; $i>-1$. Negative inflation represents deflation.

Example: 100,000 DH, 3%, 10 years → 74,409.39 DH purchasing power; change −25,590.61 DH (−25.59%).

## 7. Précision et validation / Precision and validation

**FR.** Les résultats sont calculés avec des nombres flottants et, en mathématiques, des expressions symboliques. Les valeurs affichées peuvent être arrondies ; les courbes utilisent un nombre fini de points. Les contrôles de saisie ne garantissent pas que toute expression ou tout paramètre extrême soit calculable. Les modèles ci-dessus décrivent principalement les interfaces graphiques ; les anciennes versions console peuvent avoir des conventions ou restrictions différentes. Pour reproduire les contrôles existants, consulter `test_scientificlab.py` et `INSTALLATION.md`.

**EN.** Results use floating-point arithmetic and, for mathematics, symbolic expressions. Displayed values may be rounded; plots use finitely many samples. Input validation cannot guarantee that every extreme parameter or expression is computationally tractable. This reference primarily describes the graphical interfaces; legacy console modules may use different conventions or restrictions. See `test_scientificlab.py` and `INSTALLATION.md` to reproduce the existing checks.
