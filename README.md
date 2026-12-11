[![ScientificLab Tests](https://github.com/Moumen-I/ScientificLab/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Moumen-I/ScientificLab/actions/workflows/tests.yml)

**[Télécharger ScientificLab pour macOS - v1.0.0](https://github.com/Moumen-I/ScientificLab/releases/download/v1.0.0/ScientificLab-1.0.0-arm64.dmg)**

# ScientificLab 1.0.0

**Explore. Calculate. Simulate.**

[English version](README_EN.md)

![Logo ScientificLab](logo_small.png)

ScientificLab est une application de bureau pédagogique de simulation et d’analyse scientifique, réalisée par Imad Moumen (2026–2027) avec assistance IA. Elle permet d’explorer des modèles mathématiques, physiques, chimiques et financiers en modifiant leurs paramètres et en visualisant les résultats.

[Installation](INSTALLATION.md) · [Guide utilisateur](USER_GUIDE.md) · [Architecture technique](TECHNICAL.md) · [Modèles scientifiques](SCIENTIFIC_MODELS.md) · [Licence MIT](LICENSE.txt)

**Python 3.13 · macOS ARM64 testé · MIT · FR / EN**

![ScientificLab — Tableau de bord](screenshots/dashboard.webp)

## Fonctionnalités

| Module | Simulations et analyses |
|---|---|
| Mathématiques | Fonctions réelles, domaine, dérivée, limites, racines, tangente et graphiques |
| Physique nucléaire | Décroissance radioactive, demi-vie, activité et populations de noyaux |
| Ondes | Ondes mécaniques, ondes lumineuses, spectre visible, réfraction et réflexion totale |
| Mécanique | MRU, MRUV, trajectoire de projectile et animation |
| Chimie | pH, ions, concentration, dilution et cinétique du premier ordre |
| Finance | Intérêts simples et composés, versements mensuels, rentabilité et inflation |

Interface sombre, navigation en français et anglais, graphiques interactifs et exportation PNG/PDF. Un mode console est également disponible ; ses fonctionnalités peuvent différer de celles de l’interface graphique.

## Captures d’écran

Captures réelles de la version macOS sur iMac M3, interface anglaise.

| Mathématiques — fonction, dérivée et tangente | Physique nucléaire — décroissance et activité |
|---|---|
| ![Mathématiques — fonction, dérivée et tangente](screenshots/mathematics.webp) | ![Physique nucléaire — décroissance et activité](screenshots/nuclear-physics.webp) |

| Ondes — propagation mécanique | Mécanique — mouvement rectiligne uniforme |
|---|---|
| ![Ondes — propagation mécanique](screenshots/waves.webp) | ![Mécanique — mouvement rectiligne uniforme](screenshots/mechanics.webp) |

| Chimie — échelle de pH | Finance — intérêts simples |
|---|---|
| ![Chimie — échelle de pH](screenshots/chemistry.webp) | ![Finance — intérêts simples](screenshots/finance.webp) |


## Installation

### Application macOS autonome

Une version ARM64 a été construite avec PyInstaller 6.22.3 sur un iMac M3 sous macOS Tahoe 26.5. Le fichier `ScientificLab-1.0.0-arm64.dmg` (environ 42 Mio) intègre Python et ses dépendances. Son intégrité a été vérifiée et l’application installée dans Applications a été lancée avec succès sur cet iMac. Aucun Python externe n’est nécessaire pour cette version.

Le DMG est disponible dans les [Releases](https://github.com/Moumen-I/ScientificLab/releases). L’application n’est pas notariée ni signée avec un certificat Developer ID ; Gatekeeper peut donc refuser son ouverture sur d’autres Mac. La compatibilité avec les autres versions de macOS n’est pas établie, et cette compilation ne cible pas les Mac Intel. Ne désactivez pas les protections de macOS.

### Installation depuis les sources

Environnements utilisés : Python 3.12.10 sur macOS High Sierra (Intel), puis Python 3.13.17 sur macOS Tahoe 26.5 (ARM64). Un Python avec Tkinter fonctionnel et un écran sont nécessaires. Les dépendances NumPy, Matplotlib, SymPy et Pillow ne sont pas encore verrouillées.

Depuis le dossier du projet :

```bash
python3 -m tkinter
```

Fermer la fenêtre de démonstration, puis :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python interface.py
```

Sur une installation fonctionnelle, inutile de mettre à jour les dépendances. Sous IDLE, utiliser le même interpréteur et ouvrir `interface.py` (F5). Conserver les logos. Voir [INSTALLATION.md](INSTALLATION.md) pour Windows et les détails.

Mode console : `python scientificLab.py` dans l’environnement activé.

## Utilisation

1. Choisir FR ou EN sur le tableau de bord, puis ouvrir un module.
2. Renseigner les paramètres dans les unités indiquées.
3. Lancer le calcul, lire les résultats et examiner le graphique.
4. Utiliser les commandes de réinitialisation, d’animation (si disponibles) et d’exportation selon le module.
5. Pour changer la langue d’un module déjà ouvert, le fermer puis le rouvrir.

Exemples : `1/x` en mathématiques (deux branches, domaine excluant zéro) ; capital de 10 000 DH à 5 % annuels composés pendant 10 ans (16 288,95 DH). Les simulations sont pédagogiques, non destinées aux décisions cliniques, industrielles ou financières réelles.

## Architecture

```text
scientificLab/
├── interface.py            # Tableau de bord graphique
├── scientificLab.py        # Menu console
├── *_gui.py                # Six interfaces spécialisées
├── mathematiques.py, ...   # Six modules console
├── moteur_math.py          # Analyse contrôlée des expressions
├── theme.py                # Thème commun
├── langues.py              # Traductions et langue active
├── logo.py                 # Génération des logos
├── logo.png / logo_small.png
├── requirements.txt        # Dépendances
├── test_scientificlab.py    # Tests de régression
└── .gitignore
```

Le tableau de bord utilise Tkinter ; Matplotlib dessine les graphiques, NumPy fournit les calculs numériques, SymPy les calculs symboliques et Pillow les outils d’image. Le chargement progressif des modules répartit le coût d’importation ; la première ouverture peut rester plus lente. Le moteur mathématique utilise une analyse AST restreinte, qui réduit certains risques mais ne garantit pas un temps de calcul borné pour toutes les expressions.

## Tests

```bash
python -m unittest -v test_scientificlab
```

La suite `unittest` vérifie huit méthodes de test, incluant des sous-tests pour les expressions, les modèles physiques, la langue et l’ouverture des six interfaces dans les deux langues (avec contrôle de résultats par défaut en chimie et finance). Sans écran, le test graphique est explicitement ignoré. Ces tests ne constituent pas une validation exhaustive des animations, de la mémoire ou de la compatibilité multiplateforme.

**Validation locale sur iMac M3 :** 8 méthodes de test réussies en 3,765 s, sans test ignoré, le 10 décembre 2026 (heure locale affichée). Dix vérifications manuelles de l’application compilée ont également été confirmées par l’auteur. Les 8 méthodes de test ont également réussi sur GitHub Actions sous Ubuntu 24.04 avec Python 3.13, sans test ignoré.

## Statut et licence

Version 1.0.0, projet éducatif sous [licence MIT](LICENSE.txt). La licence concerne le code du projet ; les dépendances conservent leurs licences respectives. Distribution publique vérifiée, avec contrôle SHA-256 et ouverture sur iMac M3. Compatibilité sur d’autres machines à vérifier.

**Auteur :** Imad Moumen — projet développé avec assistance IA.
