# ScientificLab 1.0 — Documentation technique / Technical documentation

[Français](#français) · [English](#english)

Source de référence / Reference source: `scientificLab 5.zip`, 10 décembre / December 2026. Ce document décrit le code existant, pas une architecture future. / This document describes the existing implementation, not a proposed architecture.

## Français

### 1. Architecture

ScientificLab est une application éducative locale en Python. Le tableau de bord Tkinter ouvre six fenêtres spécialisées. Une interface console indépendante est également disponible. Les calculs ne nécessitent pas de service distant.

```mermaid
flowchart TD
    A[interface.py] --> B[Six modules GUI]
    C[scientificLab.py] --> D[Six modules console]
    B --> E[theme.py et langues.py]
    B --> F[NumPy et Matplotlib]
    D --> F
    B --> G[moteur_math.py]
    D --> G
    G --> H[SymPy]
```

Les flèches vers le moteur mathématique concernent uniquement les deux modules de mathématiques. Les modules graphiques et console ne partagent pas systématiquement leurs fonctions de calcul : il faut vérifier les deux chemins lorsqu'une formule est modifiée.

### 2. Organisation des fichiers

| Fichier ou groupe | Responsabilité |
|---|---|
| `interface.py` | Point d'entrée graphique, navigation, gestion des fenêtres et préchargement |
| `scientificLab.py` | Point d'entrée console |
| `mathematiques_gui.py` / `mathematiques.py` | Analyse de fonctions, représentation et calcul symbolique |
| `radioactivite_gui.py` / `radioactivite.py` | Décroissance radioactive |
| `ondes_gui.py` / `ondes.py` | Ondes mécaniques, lumière et réfraction |
| `mecanique_gui.py` / `mecanique.py` | Mouvements rectilignes et projectiles |
| `chimie_gui.py` / `chimie.py` | Solutions, concentrations, dilution, cinétique |
| `finance_gui.py` / `finance.py` | Simulations financières |
| `moteur_math.py` | Analyse contrôlée des expressions mathématiques |
| `theme.py` | Styles Tkinter, champs, boutons, en-têtes et graphiques |
| `langues.py` | Langue globale et traductions communes |
| `logo.py`, `logo.png`, `logo_small.png` | Génération et ressources du logo |
| `test_scientificlab.py` | Tests de régression unittest |
| `requirements.txt`, `.gitignore` | Dépendances et exclusions Git |

L'archive contient 20 fichiers Python, dont l’ancien installateur du lanceur Mac (`installer_scientificlab.py`). Les caches Python et métadonnées Finder ne constituent pas des sources à distribuer.

### 3. Cycle de vie de l'interface

`interface.py` expose `main()` et des fonctions `ouvrir_<module>(parent)`. Les imports des interfaces sont différés avec `importlib.import_module`. Une tâche Tkinter `after` commence le préchargement après 700 ms, puis espace les imports de 400 ms ; une fenêtre ouverte entraîne un report de 1 500 ms. Les modules déjà chargés sont réutilisés par Python. Les références aux fenêtres détruites sont retirées et la tâche planifiée est annulée à la fermeture du tableau de bord. Les imports restent sur le thread principal : ils peuvent momentanément retarder l'interface. Aucun gain chiffré de vitesse ou de mémoire n'est garanti.

Chaque module construit sa fenêtre spécialisée. Matplotlib est intégré avec `FigureCanvasTkAgg`. Les graphiques sont calculés sur des tableaux NumPy et peuvent être exportés via les dialogues de fichiers. Les versions console utilisent `matplotlib.pyplot`.

### 4. Calcul et validation

Le moteur `lire_expression(texte, x, anglais=False)` transforme `^` en `**`, analyse la syntaxe avec `ast.parse(..., mode="eval")` et convertit uniquement les nœuds autorisés en expressions SymPy. Il accepte `x`, `pi`, `E`, les opérations arithmétiques et les fonctions `sqrt`, `exp`, `log`, `ln`, `sin`, `cos`, `tan`, `abs`. Il limite la longueur à 150 caractères, le nombre de nœuds AST à 65, la profondeur à 12 et les exposants constants à une magnitude de 100 ; les appels imbriqués et certaines puissances sont également restreints. Les constantes numériques doivent être finies et de magnitude au plus 10^10. Les divisions par zéro détectables par le moteur sont refusées. La construction non évaluée de certaines opérations aide à préserver les restrictions du domaine avant simplification.

Les limites, domaines et dérivées utilisent SymPy. Les fonctions numériques sont tracées avec NumPy et Matplotlib. Ce mécanisme n'est pas un bac à sable complet ni une garantie de durée maximale des opérations symboliques. Les expressions difficiles peuvent être refusées ou rester coûteuses.

Points de calcul directement testables : `calculer_decroissance` (nucléaire), `mecanique_valeurs`, `lumiere_valeurs`, `refraction_valeurs` (ondes), `rectiligne`, `projectile` (mécanique). Chimie et finance conservent leurs calculs dans les interfaces et les chemins console ; une extraction future de fonctions pures faciliterait leur couverture de tests.

### 5. Langues et présentation

`changer_langue`, `obtenir_langue` et `traduire` centralisent le choix FR/EN. Les fenêtres utilisent aussi leurs propres libellés localisés. Le changement de langue est pris en compte à l'ouverture des modules ; il ne garantit pas la mise à jour instantanée des fenêtres déjà ouvertes. `theme.py` centralise les couleurs et composants communs, mais chaque interface conserve certains styles propres.

### 6. Dépendances et exécution

- Python 3 avec Tkinter et Tcl/Tk utilisables.
- NumPy : tableaux et calcul numérique ; SymPy : symbolique ; Matplotlib : graphiques ; Pillow : génération de logos.
- Les versions des quatre bibliothèques externes ne sont pas verrouillées dans `requirements.txt`.

Depuis la racine du projet :

```bash
python3 -m pip install -r requirements.txt
python3 interface.py
python3 scientificLab.py
python3 test_scientificlab.py -v
```

Voir `INSTALLATION.md` pour les instructions de plateforme. Une compilation autonome macOS ARM64 a été réalisée ; voir la section distribution ci-dessous.

### 7. Assurance qualité

La suite `unittest` contient huit méthodes de test, dont des sous-tests. Elle compile les fichiers Python ; compare huit expressions et leurs domaines/dérivées dans les deux langues ; contrôle onze expressions invalides dans chaque langue ; vérifie des cas de décroissance, d'ondes et de mécanique ; teste les traductions communes ; ouvre les six modules dans chaque langue et contrôle notamment les libellés de résultats par défaut de chimie et finance. Les erreurs de callback sont collectées et les fenêtres sont fermées après chaque essai. Sans écran Tkinter, le test graphique est explicitement ignoré.

Les tests ne couvrent pas exhaustivement les onglets, les animations, les exports, les performances, les valeurs extrêmes ni tous les chemins console. Un résultat `OK` doit être lu avec le nombre de tests ignorés. Cette documentation ne constitue pas un nouveau rapport d'exécution des tests.

### 8. Maintenance et distribution

Pour chaque changement : sauvegarder la version précédente, modifier le composant concerné, ajouter un cas de régression, exécuter les tests, vérifier l'interface sur le système cible et actualiser la documentation. Ne pas publier les caches, fichiers personnels, métadonnées macOS ou exports de travail. Avant distribution, tester des environnements propres, préciser les versions compatibles et vérifier les licences des dépendances. Le code du projet est sous licence MIT. Les modèles sont pédagogiques et ne sont pas destinés aux décisions financières, aux mesures de radioprotection ni aux applications critiques.

---

## English

### 1. Architecture

ScientificLab is a local Python educational application with a Tkinter dashboard and six specialized simulation windows. A separate console interface is available. Calculations require no remote service. The graphical and console implementations do not systematically share numerical functions; both paths should be checked when changing a model. The architecture diagram above summarizes the dependencies; the shared mathematical parser is used specifically by the two mathematics implementations.

### 2. Source layout

| File or group | Responsibility |
|---|---|
| `interface.py` | GUI entry point, navigation, window lifecycle, deferred imports |
| `scientificLab.py` | Console entry point |
| `mathematiques[_gui].py` | Function analysis, plotting, symbolic mathematics |
| `radioactivite[_gui].py` | Radioactive decay |
| `ondes[_gui].py` | Mechanical waves, light and refraction |
| `mecanique[_gui].py` | Rectilinear motion and projectiles |
| `chimie[_gui].py` | Solutions, concentrations, dilution, kinetics |
| `finance[_gui].py` | Financial simulations |
| `moteur_math.py` | Controlled expression parser |
| `theme.py`, `langues.py` | Shared visual components and language settings |
| `logo.py`, `logo.png`, `logo_small.png` | Logo generation and assets |
| `test_scientificlab.py` | unittest regression suite |
| `requirements.txt`, `.gitignore` | Dependencies and Git exclusions |

The reference archive contains 20 Python files, including the legacy Mac launcher installer (`installer_scientificlab.py`). Python bytecode caches and Finder metadata are not distributable source code.

### 3. GUI lifecycle and performance

`interface.py` provides `main()` and `ouvrir_<module>(parent)` entry points. GUI imports are deferred using `importlib.import_module`. Tkinter schedules preloading after 700 ms and subsequent imports at 400 ms intervals; an open simulation postpones preloading by 1,500 ms. Imported modules remain cached by Python. Destroyed window references are removed, and the pending preload task is cancelled when the dashboard closes. Imports run on the main thread and may temporarily delay interaction. No quantified startup or memory improvement is guaranteed.

Specialized windows embed Matplotlib figures using `FigureCanvasTkAgg`. NumPy supports numerical plotting; file dialogs support chart exports. Console modules use `matplotlib.pyplot`.

### 4. Computation and input handling

`lire_expression(texte, x, anglais=False)` normalizes caret notation, parses with `ast.parse(..., mode="eval")`, and maps allowed syntax to SymPy. Supported names are `x`, `pi`, `E` and the functions `sqrt`, `exp`, `log`, `ln`, `sin`, `cos`, `tan`, `abs`. Limits include 150 characters, 65 AST nodes, depth 12, constant exponent magnitude 100 and numeric constant magnitude 10^10. Nested calls and certain powers are restricted. Detectable zero divisions are rejected. Unevaluated construction helps retain domain restrictions before simplification. SymPy handles symbolic derivatives, limits and domains; NumPy and Matplotlib handle numerical plotting. The parser is not a complete sandbox and does not guarantee bounded symbolic computation time.

Directly testable functions include `calculer_decroissance`, `mecanique_valeurs`, `lumiere_valeurs`, `refraction_valeurs`, `rectiligne` and `projectile`. Chemistry and finance computations remain within GUI and console paths; extracting pure functions in a future revision could improve test coverage.

### 5. Localization and visual system

`changer_langue`, `obtenir_langue` and `traduire` manage shared FR/EN settings. Modules also have local translated labels. A newly opened module uses the selected language; already open windows are not guaranteed to update instantly. `theme.py` centralizes common styling, while modules retain specialized styles.

### 6. Dependencies and execution

Python 3 with working Tkinter/Tcl-Tk is required. NumPy provides numerical arrays, SymPy symbolic mathematics, Matplotlib plotting and Pillow logo generation. External package versions are not pinned. From the project root:

```bash
python3 -m pip install -r requirements.txt
python3 interface.py
python3 scientificLab.py
python3 test_scientificlab.py -v
```

See `INSTALLATION.md` for platform instructions. A standalone ARM64 macOS build has been created; see distribution below.

### 7. Quality assurance

The unittest suite has eight test methods with multiple subtests. It compiles Python files, checks derivatives and domains of eight expressions in both languages, rejects eleven invalid inputs per language, verifies selected nuclear, wave and mechanics calculations, checks shared translations and opens six modules in both languages. Default chemistry and finance result labels are checked. Callback exceptions are collected and windows closed after each case. The GUI test is explicitly skipped when Tkinter cannot access a display.

Coverage is not exhaustive: animations, exports, performance, extreme values, all tab interactions and console paths require additional checks. Read the skipped-test count as well as the final result. This document is not a new test execution report.

### 8. Maintenance and distribution

Back up before changing code, update the relevant component, add regression cases, run tests, check the target platform and update documentation. Exclude caches, personal files, macOS metadata and temporary exports from public releases. Verify clean installations and compatible dependency versions, and review dependency licences before release. The project code is MIT licensed. Models are educational, not suitable for critical operations, radiation protection decisions or financial decisions.



## 9. Distribution macOS / macOS packaging

Build local validé par l’auteur / Local build confirmed by the author: iMac M3, ARM64, macOS Tahoe 26.5, Python 3.13.17, PyInstaller 6.22.3. NumPy 2.5.5, Matplotlib 3.11.2, SymPy 1.14.0, Pillow 13.0.0. Tests locaux / Local tests: 8/8 in 3.765 s, no skips; 10 manual packaged-app checks reported successful.

Depuis un environnement virtuel compatible / From a compatible virtual environment:

```bash
python -m pip install pyinstaller
python -c "from PIL import Image; Image.open('logo.png').save('ScientificLab.icns')"
python -m PyInstaller --name ScientificLab --windowed --onedir \
  --target-architecture arm64 --icon ScientificLab.icns \
  --osx-bundle-identifier com.imadmoumen.scientificlab \
  --add-data 'logo.png:.' --add-data 'logo_small.png:.' \
  --hidden-import mathematiques_gui --hidden-import radioactivite_gui \
  --hidden-import ondes_gui --hidden-import mecanique_gui \
  --hidden-import chimie_gui --hidden-import finance_gui \
  --hidden-import matplotlib.backends.backend_tkagg interface.py
```

Les imports explicites couvrent les modules chargés dynamiquement. / Explicit hidden imports cover dynamically loaded modules.

Le DMG est construit à partir de `dist/ScientificLab.app` et d’un lien vers `/Applications`, puis vérifié avec `hdiutil verify`. Il est destiné aux Releases, non au dépôt source. / The DMG is built from the app bundle and an Applications symlink, then verified with `hdiutil verify`. It belongs in Releases rather than source control.

Limitations: no Developer ID signature or Apple notarization; no independent clean-machine validation; Intel and other macOS versions are not certified. The legacy launcher installer is machine-specific and is not the autonomous build procedure. GitHub Actions results are not yet available.
