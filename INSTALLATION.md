# ScientificLab 1.0 — Guide d’installation / Installation guide

[Présentation française](README.md) · [English overview](README_EN.md)

## Français

### 0. Application autonome macOS

Une version ARM64 a été construite avec PyInstaller 6.22.3 sur un iMac M3 sous macOS Tahoe 26.5. Le fichier `ScientificLab-1.0.0-arm64.dmg` (environ 42 Mio) intègre Python et ses dépendances. Son intégrité a été vérifiée et l’application installée dans Applications a été lancée avec succès sur cet iMac. Aucun Python externe n’est nécessaire pour cette version.

La mise à disposition du DMG est prévue dans les [Releases](https://github.com/Moumen-I/ScientificLab/releases). L’application n’est pas notariée ni signée avec un certificat Developer ID ; Gatekeeper peut donc refuser son ouverture sur d’autres Mac. La compatibilité avec les autres versions de macOS n’est pas établie, et cette compilation ne cible pas les Mac Intel. Ne désactivez pas les protections de macOS.

Lorsque le DMG sera disponible, ouvrir l’image disque, glisser ScientificLab vers Applications, éjecter le disque puis ouvrir l’application depuis Applications. Pour vérifier un fichier téléchargé : `hdiutil verify ScientificLab-1.0.0-arm64.dmg`.

### 1. Prérequis
- Python 3 avec Tkinter (environnement de développement : Python 3.12.10 sur macOS High Sierra, puis Python 3.13.17 sur macOS Tahoe ARM64).
- Un écran et une session graphique pour les simulations.
- NumPy, Matplotlib, SymPy et Pillow (voir `requirements.txt`).
- Le dossier complet du projet, notamment les fichiers Python et les deux logos PNG.

Les versions des bibliothèques ne sont pas verrouillées. La compatibilité avec chaque version de Windows, Linux ou macOS n’est pas certifiée. Sur un ancien système, conserver les versions déjà fonctionnelles plutôt que les mettre à jour sans nécessité.

### 2. Installation depuis les sources
Décompresser l’archive dans un dossier accessible. Ouvrir le Terminal dans ce dossier (par exemple, sur le Mac de développement : `cd "$HOME/scientificLab"`). Vérifier Python et Tkinter :

```bash
python3 --version
python3 -m tkinter
```

Une fenêtre de démonstration doit apparaître ; la fermer. Si Tkinter manque, utiliser une distribution Python compatible avec le système et incluant Tkinter. Sous Linux, le paquet Tkinter de la distribution peut être nécessaire.

Pour une nouvelle installation, créer un environnement isolé :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python interface.py
```

Sous Windows (PowerShell), depuis le dossier du projet, on peut éviter l’activation de l’environnement :

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe interface.py
```

Ces commandes sont des procédures proposées pour une nouvelle installation, pas une validation sur tous les systèmes. Si ScientificLab fonctionne déjà sur votre ordinateur, ne réinstallez pas ses dépendances.

### 3. Lancement avec IDLE (installation existante)
Ouvrir `interface.py` avec IDLE, puis Run > Run Module (F5). Choisir FR ou EN et ouvrir un module. Le mode console se lance séparément avec `python3 scientificLab.py` (utiliser le même interpréteur que pour les dépendances).

### 4. Vérification
Depuis le dossier, avec l’interpréteur utilisé pour lancer le logiciel :

```bash
python -m unittest -v test_scientificlab
```

Sur une installation sans environnement virtuel, remplacer `python` par `python3` si nécessaire. Sous Windows, utiliser l’interpréteur de `.venv` indiqué plus haut. La suite comporte huit méthodes de test ; le test graphique peut être ignoré si aucun écran n’est disponible. Un test ignoré n’est pas un succès de validation graphique.

### 5. Dépannage
| Symptôme | Action |
|---|---|
| `ModuleNotFoundError` | Vérifier que pip et le lancement utilisent le même interpréteur ; installer les dépendances manquantes. |
| Erreur Tkinter | Tester `python3 -m tkinter` ; vérifier l’installation de Python et la session graphique. |
| Première ouverture lente | Le chargement des bibliothèques et la construction des graphiques peuvent prendre du temps. |
| Logo absent | Vérifier `logo.png` et `logo_small.png` dans le dossier du projet. |
| Échec d’installation sur ancien macOS | Ne pas forcer une mise à jour ; identifier les versions compatibles avec le système. |

Aucun installateur Windows ou Linux n’est fourni à ce stade.

---

## English

### 0. Standalone macOS application

An ARM64 build was created with PyInstaller 6.22.3 on an M3 iMac running macOS Tahoe 26.5. The `ScientificLab-1.0.0-arm64.dmg` disk image (approximately 42 MiB) bundles Python and its dependencies. Its integrity was verified, and the installed application was launched successfully from Applications on that iMac. No separate Python installation is needed for this build.

The DMG is planned for distribution through [Releases](https://github.com/Moumen-I/ScientificLab/releases). The application is neither notarized nor signed with an Apple Developer ID certificate; Gatekeeper may prevent it from opening on other Macs. Compatibility with other macOS versions remains unverified, and this build does not target Intel Macs. Do not disable macOS security protections.

Once the DMG is available, open it, drag ScientificLab to Applications, eject the disk image and launch from Applications. Verify a downloaded image with `hdiutil verify ScientificLab-1.0.0-arm64.dmg`.

### 1. Requirements
Python 3 with working Tkinter (development environment: Python 3.12.10 on macOS High Sierra, then Python 3.13.17 on macOS Tahoe ARM64), a graphical session, the complete source folder with both PNG logos, and NumPy, Matplotlib, SymPy and Pillow as listed in `requirements.txt`. Dependencies are not version-pinned; compatibility across operating systems has not been certified. Keep working dependency versions on older systems.

### 2. Install from source
Extract the complete archive and open a terminal in the project directory. Check Python and Tkinter with `python3 --version` and `python3 -m tkinter`. Close the demonstration window. If Tkinter is missing, obtain a compatible Python distribution with Tkinter (Linux may require a distribution-specific package).

For a new installation on macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python interface.py
```

For Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe interface.py
```

These are proposed installation procedures, not proof of compatibility with every system. If the application already works, there is no need to reinstall dependencies.

### 3. Existing IDLE installation
Open `interface.py` in IDLE and select Run > Run Module (F5). Select FR or EN and open a module. To use the separate console interface, run `python3 scientificLab.py` with the appropriate interpreter.

### 4. Verify
From the project directory, using the same interpreter as the application, run `python -m unittest -v test_scientificlab` (or `python3` if appropriate). The suite has eight test methods; the graphical test may be skipped when no display is available. A skipped test does not establish graphical compatibility.

### 5. Troubleshooting
Missing modules: check that pip and Python refer to the same environment. Tkinter errors: run the Tkinter demonstration and check the graphical session. Slow first opening: libraries and plots need initialization. Missing logos: check both PNG files. Installation failures on old macOS: identify compatible dependency versions before upgrading.

Windows and Linux installers are not provided at this stage.

