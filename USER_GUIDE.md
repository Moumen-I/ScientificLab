# ScientificLab 1.0 — Manuel utilisateur / User guide

**Explore. Calculate. Simulate.** | Imad Moumen — projet éducatif / educational project

[Accueil](README.md) · [English README](README_EN.md) · [Installation](INSTALLATION.md) · [English user guide](#english-user-guide)

![ScientificLab](logo_small.png)

## Manuel utilisateur — français

### 1. Premiers pas

Sur macOS ARM64, si la version autonome est installée, ouvrir ScientificLab depuis Applications. Sinon, ouvrir `interface.py` dans IDLE puis lancer le module avec F5, ou exécuter `python3 interface.py` depuis le dossier du projet. Voir le guide d'installation pour les prérequis. Sur le tableau de bord, sélectionner FR ou EN, puis cliquer sur une discipline. Pour changer la langue d'une simulation déjà ouverte, fermer cette fenêtre puis la rouvrir. Le premier chargement peut prendre quelques secondes.

Dans chaque simulation, saisir les valeurs dans les unités indiquées, cliquer sur **Calculer** (ou **Analyser la fonction**), puis lire les résultats et le graphique. Faire défiler la zone de résultats si nécessaire. **Réinitialiser** rétablit les paramètres de départ. **Retour au menu principal** ferme la fenêtre du module. Les exemples ci-dessous sont des cas pédagogiques ; les nombres affichés peuvent être arrondis.

### 2. Mathématiques — bleu

Entrer une fonction réelle de `x`, le point de tangence `x0`, les bornes horizontales et, facultativement, les bornes verticales (vides pour l'échelle automatique). Cocher les options de dérivée et de tangente selon le besoin, puis analyser. Lire le domaine, la dérivée, les racines et les limites lorsque le moteur peut les déterminer. Utiliser la barre d'outils du graphique pour déplacer, agrandir ou restaurer la vue.

| Saisie | Signification |
|---|---|
| `x**2` ou `x^2` | Puissance |
| `3*x+2` | Multiplication explicite |
| `sqrt(x)` | Racine carrée |
| `ln(x)` ou `log(x)` | Logarithme naturel |
| `exp(x)` | Exponentielle |
| `sin(x)`, `cos(x)`, `tan(x)` | Trigonométrie (radians) |
| `abs(x)` | Valeur absolue |

**Exemple :** `x**3-3*x+2`, x0 = 0, xmin = -3, xmax = 3. La dérivée vaut 3x² − 3 et la tangente en zéro est y = −3x + 2. Essayer `1/x` : domaine ℝ privé de 0 et deux branches ; `1/0` doit être refusé. Le moteur limite volontairement la complexité et ne garantit pas la résolution de toute fonction symbolique.

### 3. Physique nucléaire — violet

Entrer le nombre initial de noyaux N0, la demi-vie en secondes et le temps écoulé en secondes. Calculer pour obtenir la constante radioactive λ = ln(2)/T½, la population restante N(t) = N0 exp(−λt), la population désintégrée et l'activité A(t) = λN(t). Examiner les graphiques de décroissance et d'activité.

**Exemple :** N0 = 1000, T½ = 10 s, t = 20 s. Il reste 250 noyaux en moyenne, 750 se sont désintégrés selon le modèle, et A ≈ 17,33 Bq. Il s'agit d'un modèle statistique continu, non d'une simulation d'événements nucléaires individuels.

### 4. Ondes — cyan

| Onglet | Paramètres et utilisation | Exemple attendu |
|---|---|---|
| Ondes mécaniques | Fréquence (Hz), célérité (m/s), amplitude (cm), distance (m), instant (s). Calculer T, λ, retard, pulsation et nombre d'onde. | f = 2, v = 4, A = 2, d = 10, t = 0 : T = 0,5 s, λ = 2 m, retard = 2,5 s. |
| Ondes lumineuses | Longueur d'onde dans le vide (nm), indice de réfraction. Le curseur explore le visible de 380 à 780 nm. | 600 nm, n = 1,5 : λ dans le milieu = 400 nm, v ≈ 2,00 × 10⁸ m/s, f ≈ 5,00 × 10¹⁴ Hz. |
| Réfraction | Indices n1, n2 et angle d'incidence (degrés, mesuré depuis la normale). | n1 = 1, n2 = 1,5, i = 30° : r ≈ 19,47°. Avec n1 = 1,5, n2 = 1 et i = 50° : réflexion totale. |

Dans le premier onglet, **Animer l'onde** lance l'animation ; la pause permet de l'interrompre. Choisir une vitesse de lecture de 0,25× à 4×. Cette animation est ralentie à des fins pédagogiques. Les couleurs des courbes lumineuses sont des repères, et le schéma de réfraction ne calcule pas les intensités lumineuses.

### 5. Mécanique — orange

| Onglet | Paramètres | Exemple attendu |
|---|---|---|
| MRU | x0 (m), v0 (m/s), durée (s) | 0, 5, 10 : position finale 50 m, vitesse 5 m/s. |
| MRUV | x0 (m), v0 (m/s), a (m/s²), durée (s) | 0, 10, 2, 10 : position 200 m, vitesse 30 m/s. |
| Projectile | Vitesse initiale (m/s), angle (°), g (m/s²), hauteur initiale (m) | 20, 45, 9,81, 0 : portée ≈ 40,77 m, hauteur maximale ≈ 10,19 m, vol ≈ 2,88 s. |

Pour les mouvements rectilignes, distinguer le déplacement signé de la distance totale parcourue, notamment lors d'un changement de sens. Pour le projectile, lancer l'animation, mettre en pause ou reprendre ; modifier la vitesse de lecture et l'affichage des vecteurs si souhaité. Le modèle suppose une pesanteur constante et l'absence de frottements ; les vecteurs sont indicatifs, non à l'échelle.

### 6. Chimie — vert

| Onglet | Saisie et résultat attendu |
|---|---|
| pH | [H₃O⁺] = 0,001 mol/L → pH = 3, pOH = 11. |
| Ions | pH = 11 → [H₃O⁺] = 10⁻¹¹ mol/L, [OH⁻] = 10⁻³ mol/L. |
| Concentrations | Choisir le mode m, M, V ; n, V ; ou C, V. Exemple : m = 5,85 g, M = 58,5 g/mol, V = 0,5 L → n = 0,1 mol, C = 0,2 mol/L, Cm = 11,7 g/L. |
| Dilution | C initiale = 1 mol/L, volume prélevé = 10 mL, volume final = 100 mL → C finale = 0,1 mol/L. Option d'échelle logarithmique. |
| Cinétique | x final = 0,1 mol, k = 0,05 s⁻¹, V = 0,5 L, t = 20 s → x ≈ 0,06321 mol, t½ ≈ 13,86 s, progression ≈ 63,21 %. |

Le pH et les ions utilisent le modèle aqueux idéal à 25 °C (pH + pOH = 14). La dilution suppose la conservation de la quantité de soluté. La cinétique représente une évolution du premier ordre à volume constant ; ce n'est pas un modèle universel de toute réaction chimique.

### 7. Finance — jaune

Les valeurs monétaires sont exprimées en DH. Saisir les taux annuels en pourcentage (5 pour 5 %).

| Onglet | Exemple de saisie | Résultat attendu |
|---|---|---|
| Intérêts simples | 10 000 DH, 5 %, 10 ans | 15 000 DH |
| Intérêts composés | 10 000 DH, 5 %, 10 ans | 16 288,95 DH |
| Versements mensuels | 10 000 DH, 1 000 DH/mois, 5 %, 10 ans | 170 652,11 DH ; total versé 130 000 DH |
| Rentabilité | 10 000 DH investis, 12 500 DH finaux | +25 %, gain 2 500 DH |
| Inflation | 100 000 DH, 3 %, 10 ans | Pouvoir d'achat ≈ 74 409,39 DH |

Les versements sont réalisés en fin de mois et le taux mensuel est calculé à partir du rendement annuel effectif : (1 + r)^(1/12) − 1, où r est en décimal. La durée doit correspondre à un nombre entier de mois (1 à 1200). Les modèles supposent des taux constants, sans frais ni fiscalité ; les résultats sont des illustrations et non des prévisions ou conseils d'investissement.

### 8. Exporter, résoudre un problème et quitter

Calculer d'abord la simulation désirée, puis cliquer sur **Exporter le graphique**. Choisir PNG ou PDF dans la boîte de dialogue et un emplacement accessible en écriture. Utiliser l'extension correspondante `.png` ou `.pdf`. Ouvrir le fichier enregistré pour contrôler le résultat. L'exportation concerne le graphique, pas un rapport complet de toutes les données saisies.

En cas de saisie refusée, vérifier les unités, les signes, les valeurs finies et les limites du modèle ; utiliser le point décimal si nécessaire. En mathématiques, utiliser une multiplication explicite (`2*x`, non `2x`). Si une animation est active, la mettre en pause avant de modifier les paramètres. Si le graphique est peu lisible, agrandir la fenêtre ou ajuster les bornes disponibles. En cas de problème persistant, noter le module, les paramètres, le message d'erreur et la version de Python ; voir aussi [INSTALLATION.md](INSTALLATION.md). Quitter via le tableau de bord.

---

## English user guide

### 1. Getting started

On ARM64 macOS, if the standalone build is installed, launch ScientificLab from Applications. Otherwise, open `interface.py` in IDLE and press F5, or run `python3 interface.py` from the project directory. See the installation guide for prerequisites. Select FR or EN on the dashboard and open a discipline. Close and reopen a simulation window to apply a language change. First opening may take a few seconds.

Enter the values in the displayed units, click **Calculate** (or **Analyze function**), and read the results and chart. Scroll the results panel where necessary. **Reset** restores the default parameters; **Back to main menu** closes the module. The examples below are educational reference cases; displayed numbers may be rounded.

### 2. Mathematics — blue

Enter a real function of `x`, tangent point `x0`, horizontal bounds and optional vertical bounds (blank for automatic scaling). Select derivative and tangent options as needed and analyze. Read the domain, derivative, roots and limits when available. The graph toolbar allows panning, zooming and restoring the initial view.

Use `x**2` or `x^2` for powers, `3*x` for multiplication, `sqrt(x)` for square roots, `ln(x)` or `log(x)` for natural logarithms, `exp(x)` for exponentials, `sin(x)`, `cos(x)`, `tan(x)` for trigonometry in radians, and `abs(x)` for absolute value.

**Example:** `x**3-3*x+2`, x0 = 0, xmin = -3, xmax = 3. Derivative: 3x² − 3; tangent at zero: y = −3x + 2. Try `1/x`: domain excludes zero and the graph has two branches. `1/0` should be rejected. The parser restricts complexity and does not guarantee symbolic solutions for every function.

### 3. Nuclear physics — purple

Enter initial nuclei N0, half-life in seconds and elapsed time in seconds. Calculate the decay constant λ = ln(2)/T½, remaining nuclei N(t) = N0 exp(−λt), decayed nuclei and activity A(t) = λN(t). Explore the decay and activity charts.

**Example:** N0 = 1000, T½ = 10 s, t = 20 s: 250 nuclei remain on average, 750 have decayed according to the model, and activity is approximately 17.33 Bq. This is a continuous statistical model, not a simulation of individual nuclear events.

### 4. Waves — cyan

| Tab | Inputs and use | Expected example |
|---|---|---|
| Mechanical waves | Frequency (Hz), wave speed (m/s), amplitude (cm), distance (m), time (s). | f = 2, v = 4, A = 2, d = 10, t = 0: period 0.5 s, wavelength 2 m, delay 2.5 s. |
| Light waves | Vacuum wavelength (nm), refractive index. Slider explores 380–780 nm. | 600 nm, n = 1.5: medium wavelength 400 nm, speed ≈ 2.00 × 10⁸ m/s, frequency ≈ 5.00 × 10¹⁴ Hz. |
| Refraction | n1, n2 and incidence angle in degrees, measured from the normal. | n1 = 1, n2 = 1.5, i = 30°: r ≈ 19.47°. For n1 = 1.5, n2 = 1 and i = 50°: total internal reflection. |

Use **Animate wave** and **Pause** in the mechanical waves tab; playback ranges from 0.25× to 4×. Animation is deliberately slowed for education. Light-wave curve colors are identifiers; ray diagrams do not calculate light intensity.

### 5. Mechanics — orange

| Tab | Inputs | Expected example |
|---|---|---|
| Uniform rectilinear motion | x0 (m), v0 (m/s), duration (s) | 0, 5, 10: final position 50 m, velocity 5 m/s. |
| Uniformly accelerated rectilinear motion | x0 (m), v0 (m/s), a (m/s²), duration (s) | 0, 10, 2, 10: position 200 m, velocity 30 m/s. |
| Projectile | Initial speed (m/s), angle (°), g (m/s²), initial height (m) | 20, 45, 9.81, 0: range ≈ 40.77 m, maximum height ≈ 10.19 m, flight time ≈ 2.88 s. |

Distinguish signed displacement from total distance, especially after a direction reversal. Animate, pause or resume the projectile and adjust playback speed or vector display. The projectile model assumes constant gravity and no drag; vector lengths are illustrative.

### 6. Chemistry — green

| Tab | Inputs and expected result |
|---|---|
| pH | [H₃O⁺] = 0.001 mol/L → pH = 3, pOH = 11. |
| Ions | pH = 11 → [H₃O⁺] = 10⁻¹¹ mol/L, [OH⁻] = 10⁻³ mol/L. |
| Concentrations | Choose m, M, V; n, V; or C, V. Example: m = 5.85 g, M = 58.5 g/mol, V = 0.5 L → n = 0.1 mol, C = 0.2 mol/L, Cm = 11.7 g/L. |
| Dilution | Initial C = 1 mol/L, sample 10 mL, final volume 100 mL → final C = 0.1 mol/L. Optional logarithmic scale. |
| Kinetics | Final extent = 0.1 mol, k = 0.05 s⁻¹, V = 0.5 L, t = 20 s → extent ≈ 0.06321 mol, half-life ≈ 13.86 s, progress ≈ 63.21%. |

The pH and ion models assume ideal aqueous conditions at 25 °C (pH + pOH = 14). Dilution assumes conservation of solute amount. Kinetics uses a first-order constant-volume model, not a universal reaction model.

### 7. Finance — yellow

Money is expressed in DH. Enter annual rates as percentages (5 means 5%).

| Tab | Example inputs | Expected result |
|---|---|---|
| Simple interest | 10,000 DH, 5%, 10 years | 15,000 DH |
| Compound interest | 10,000 DH, 5%, 10 years | 16,288.95 DH |
| Monthly contributions | 10,000 DH, 1,000 DH/month, 5%, 10 years | 170,652.11 DH; total contributed 130,000 DH |
| Return | 10,000 DH invested, final value 12,500 DH | +25%; gain 2,500 DH |
| Inflation | 100,000 DH, 3%, 10 years | Purchasing power ≈ 74,409.39 DH |

Contributions occur at month end. Monthly rate = (1 + r)^(1/12) − 1, where r is the effective annual rate as a decimal. Duration must correspond to a whole number of months (1–1200). Models assume constant rates without taxes or fees; they are educational illustrations, not investment forecasts or advice.

### 8. Export, troubleshooting and exit

Calculate the intended simulation, click **Export graph**, choose PNG or PDF and a writable destination, and use the matching `.png` or `.pdf` extension. Open the saved file to check the result. Export saves the chart, not a full report of all input data.

If an input is rejected, check units, signs, finite values and model limits; use a decimal point if needed. Use explicit multiplication (`2*x`, not `2x`) in mathematics. Pause animations before changing parameters. Enlarge the window or adjust available axis bounds if a chart is difficult to read. For persistent problems, record the module, inputs, error message and Python version; see [INSTALLATION.md](INSTALLATION.md). Exit from the dashboard.

---

Documentation de référence / Reference documentation: ScientificLab 1.0, source archive `scientificLab 5.zip` (simulation code unchanged from archive 4). Examples are theoretical reference values, not new GUI test results. / Les exemples sont des valeurs théoriques de référence, pas de nouveaux résultats de tests graphiques.

