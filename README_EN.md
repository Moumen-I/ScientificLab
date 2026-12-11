[![ScientificLab Tests](https://github.com/Moumen-I/ScientificLab/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Moumen-I/ScientificLab/actions/workflows/tests.yml)

**[Download ScientificLab for macOS - v1.0.0](https://github.com/Moumen-I/ScientificLab/releases/download/v1.0.0/ScientificLab-1.0.0-arm64.dmg)**

# ScientificLab 1.0.0

**Explore. Calculate. Simulate.**

[Version française](README.md)

![ScientificLab logo](logo_small.png)

ScientificLab is an educational desktop application for scientific simulation and analysis, created by Imad Moumen (2026–2027) with AI assistance. It enables users to explore mathematical, physical, chemical and financial models by changing parameters and visualising results.

[Installation](INSTALLATION.md) · [User guide](USER_GUIDE.md) · [Technical documentation](TECHNICAL.md) · [Scientific models](SCIENTIFIC_MODELS.md) · [MIT licence](LICENSE.txt)

**Python 3.13 · macOS ARM64 tested · MIT · FR / EN**

![ScientificLab — Dashboard](screenshots/dashboard.webp)

## Features

| Module | Simulations and analysis |
|---|---|
| Mathematics | Real functions, domains, derivatives, limits, roots, tangents and plots |
| Nuclear physics | Radioactive decay, half-life, activity and nuclear populations |
| Waves | Mechanical and light waves, visible spectrum, refraction and total internal reflection |
| Mechanics | Uniform and uniformly accelerated linear motion, projectile trajectories and animation |
| Chemistry | pH, ions, concentration, dilution and first-order kinetics |
| Finance | Simple and compound interest, monthly contributions, return and inflation |

Dark interface, French and English navigation, interactive plots and PNG/PDF export. A console mode is also available; its features may differ from the graphical interface.

## Screenshots

Actual screenshots of the macOS build on an M3 iMac, using the English interface.

| Mathematics — function, derivative and tangent | Nuclear physics — decay and activity |
|---|---|
| ![Mathematics — function, derivative and tangent](screenshots/mathematics.webp) | ![Nuclear physics — decay and activity](screenshots/nuclear-physics.webp) |

| Waves — mechanical propagation | Mechanics — uniform linear motion |
|---|---|
| ![Waves — mechanical propagation](screenshots/waves.webp) | ![Mechanics — uniform linear motion](screenshots/mechanics.webp) |

| Chemistry — pH scale | Finance — simple interest |
|---|---|
| ![Chemistry — pH scale](screenshots/chemistry.webp) | ![Finance — simple interest](screenshots/finance.webp) |


## Installation

### Standalone macOS application

An ARM64 build was created with PyInstaller 6.22.3 on an M3 iMac running macOS Tahoe 26.5. The `ScientificLab-1.0.0-arm64.dmg` disk image (approximately 42 MiB) bundles Python and its dependencies. Its integrity was verified, and the installed application was launched successfully from Applications on that iMac. No separate Python installation is needed for this build.

The DMG is available through [Releases](https://github.com/Moumen-I/ScientificLab/releases). The application is neither notarized nor signed with an Apple Developer ID certificate; Gatekeeper may prevent it from opening on other Macs. Compatibility with other macOS versions remains unverified, and this build does not target Intel Macs. Do not disable macOS security protections.

### Install from source

Development environments: Python 3.12.10 on macOS High Sierra (Intel), then Python 3.13.17 on macOS Tahoe 26.5 (ARM64). Working Tkinter and a graphical display are required. NumPy, Matplotlib, SymPy and Pillow are not yet version-pinned.

From the project directory:

```bash
python3 -m tkinter
```

Close the demonstration window, then:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python interface.py
```

Do not upgrade dependencies unnecessarily in a working installation. In IDLE, use the same interpreter and open `interface.py` (F5). Keep the logos. See [INSTALLATION.md](INSTALLATION.md) for Windows and further details.

Console mode: `python scientificLab.py` within the activated environment.

## Usage

1. Select FR or EN on the dashboard and open a module.
2. Enter parameters using the displayed units.
3. Calculate, read the results and examine the plot.
4. Use reset, animation (where available) and export controls as appropriate.
5. To change the language of an already open module, close and reopen it.

Examples: `1/x` in mathematics (two branches, domain excluding zero); DH 10,000 at 5% annual compound interest for 10 years (DH 16,288.95). Simulations are educational and are not intended for real-world clinical, industrial or financial decisions.

## Architecture

```text
scientificLab/
├── interface.py            # Graphical dashboard
├── scientificLab.py        # Console menu
├── *_gui.py                # Six graphical modules
├── mathematiques.py, ...   # Six console modules
├── moteur_math.py          # Controlled expression parsing
├── theme.py                # Shared theme
├── langues.py              # Translations and active language
├── logo.py                 # Logo generation
├── logo.png / logo_small.png
├── requirements.txt        # Dependencies
├── test_scientificlab.py    # Regression tests
└── .gitignore
```

Tkinter provides the dashboard, Matplotlib handles plotting, NumPy provides numerical computation, SymPy handles symbolic computation and Pillow provides image tools. Progressive module loading distributes import costs; first opening may still be slower. The mathematical engine uses restricted AST parsing, reducing some risks without guaranteeing bounded computation time for every expression.

## Testing

```bash
python -m unittest -v test_scientificlab
```

The `unittest` suite contains eight test methods, including subtests for expressions, physical models, language handling and opening all six graphical modules in both languages (with default result checks in chemistry and finance). Without a display, the graphical test is explicitly skipped. The suite does not exhaustively validate animations, memory usage or cross-platform compatibility.

**Local validation on M3 iMac:** all 8 test methods passed in 3.765 s, with no skips, on 10 December 2026 (displayed local time). The author also confirmed ten manual checks of the packaged application. All 8 test methods also passed on GitHub Actions using Ubuntu 24.04 and Python 3.13, with no skipped tests.

## Status and licence

Version 1.0.0, educational project under the [MIT licence](LICENSE.txt). Project code is covered by this licence; dependencies retain their respective licences. Public download, SHA-256 integrity and launch on the M3 iMac have been verified. Compatibility on other machines remains unverified.

**Author:** Imad Moumen — developed with AI assistance.
