import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from importlib import import_module
import logging
import sys

from langues import (
    traduire,
    changer_langue,
    obtenir_langue
)

def ouvrir_radioactivite(parent):
    from radioactivite_gui import ouvrir_radioactivite as ouvrir
    return ouvrir(parent)

def ouvrir_ondes(parent):
    from ondes_gui import ouvrir_ondes as ouvrir
    return ouvrir(parent)

def ouvrir_mathematiques(parent):
    from mathematiques_gui import ouvrir_mathematiques as ouvrir
    return ouvrir(parent)

def ouvrir_mecanique(parent):
    from mecanique_gui import ouvrir_mecanique as ouvrir
    return ouvrir(parent)

def ouvrir_chimie(parent):
    from chimie_gui import ouvrir_chimie as ouvrir
    return ouvrir(parent)

def ouvrir_finance(parent):
    from finance_gui import ouvrir_finance as ouvrir
    return ouvrir(parent)


# ==========================================
# CONFIGURATION
# ==========================================

FOND = "#0B1120"
CARTE = "#131F32"
TEXTE = "#FFFFFF"
SECONDAIRE = "#94A3B8"
ACCENT = "#38BDF8"
BORDURE = "#334155"

DOSSIER = Path(__file__).resolve().parent

def main():
    fenetre = tk.Tk()

    fenetre.title("ScientificLab - Version 1.0")
    fenetre.geometry("1100x740")
    fenetre.minsize(850, 650)
    fenetre.configure(bg=FOND)

    modules_ouverts = {}
    prechargement_job = None
    modules_a_precharger = [
        "mathematiques_gui", "radioactivite_gui", "ondes_gui",
        "mecanique_gui", "chimie_gui", "finance_gui",
    ]

    def precharger_module():
        nonlocal prechargement_job
        prechargement_job = None
        # Tkinter reste sur le thread principal. Pas de prechargement
        # pendant qu une simulation est ouverte.
        if any(isinstance(w, tk.Toplevel) for w in fenetre.winfo_children()):
            prechargement_job = fenetre.after(1500, precharger_module)
            return
        while modules_a_precharger:
            nom = modules_a_precharger.pop(0)
            if nom in sys.modules:
                continue
            try:
                import_module(nom)
            except Exception:
                logging.exception("Prechargement impossible: %s", nom)
            break
        if modules_a_precharger:
            prechargement_job = fenetre.after(400, precharger_module)

    elements_traduits = []

    changer_langue("FR")


    # ==========================================
    # LOGO
    # ==========================================

    logo = None
    icone = None

    try:

        logo = tk.PhotoImage(
            file=str(DOSSIER / "logo_small.png")
        )

        icone = logo

        fenetre.iconphoto(True, icone)

        logo = logo.subsample(2, 2)

    except tk.TclError:

        pass


    # ==========================================
    # SYSTEME DE TRADUCTION
    # ==========================================

    def enregistrer_traduction(element, cle):

        elements_traduits.append(
            (element, cle)
        )

        element.config(
            text=traduire(cle)
        )


    def selectionner_langue(langue):

        changer_langue(langue)

        for element, cle in elements_traduits:

            if element.winfo_exists():

                element.config(
                    text=traduire(cle)
                )

        bouton_fr.config(
            bg=ACCENT if langue == "FR" else CARTE,
            fg=FOND if langue == "FR" else TEXTE
        )

        bouton_en.config(
            bg=ACCENT if langue == "EN" else CARTE,
            fg=FOND if langue == "EN" else TEXTE
        )


    # ==========================================
    # NAVIGATION
    # ==========================================

    def ouvrir_module(nom, fonction):

        ancienne = modules_ouverts.get(nom)

        if ancienne is not None and ancienne.winfo_exists():

            ancienne.deiconify()
            ancienne.lift()
            ancienne.focus_set()

            return

        avant = set(fenetre.winfo_children())

        fonction(fenetre)

        for enfant in fenetre.winfo_children():

            if enfant not in avant and isinstance(
                enfant, tk.Toplevel
            ):

                modules_ouverts[nom] = enfant

                def retirer_reference(event, nom=nom, enfant=enfant):
                    if event.widget is enfant and modules_ouverts.get(nom) is enfant:
                        modules_ouverts.pop(nom, None)

                enfant.bind("<Destroy>", retirer_reference, add="+")
                break


    # ==========================================
    # BOUTONS PERSONNALISES
    # ==========================================

    def bouton(parent, texte, action, couleur):

        element = tk.Label(
            parent,
            text=texte,
            font=("Helvetica", 12, "bold"),
            fg=FOND,
            bg=couleur,
            padx=15,
            pady=10,
            cursor="hand2",
            takefocus=True
        )

        element.bind(
            "<Button-1>",
            lambda event: action()
        )

        element.bind(
            "<Return>",
            lambda event: action()
        )

        element.bind(
            "<space>",
            lambda event: action()
        )

        element.bind(
            "<Enter>",
            lambda event: element.config(bg=TEXTE)
        )

        element.bind(
            "<Leave>",
            lambda event: element.config(bg=couleur)
        )

        return element


    # ==========================================
    # EN-TETE
    # ==========================================

    entete = tk.Frame(fenetre, bg=FOND)

    entete.pack(
        fill="x",
        padx=35,
        pady=(22, 12)
    )

    if logo is not None:

        tk.Label(
            entete,
            image=logo,
            bg=FOND
        ).pack(
            side="left",
            padx=(0, 15)
        )

    identite = tk.Frame(entete, bg=FOND)

    identite.pack(side="left")

    tk.Label(
        identite,
        text="ScientificLab",
        font=("Helvetica", 32, "bold"),
        fg=TEXTE,
        bg=FOND
    ).pack(anchor="w")

    tk.Label(
        identite,
        text="SCIENTIFIC COMPUTING PLATFORM",
        font=("Helvetica", 11),
        fg=ACCENT,
        bg=FOND
    ).pack(anchor="w")


    # ==========================================
    # SELECTEUR DE LANGUE
    # ==========================================

    zone_langues = tk.Frame(
        entete,
        bg=FOND
    )

    zone_langues.pack(
        side="right",
        padx=(15, 0)
    )

    bouton_fr = tk.Label(
        zone_langues,
        text="FR",
        font=("Helvetica", 12, "bold"),
        fg=FOND,
        bg=ACCENT,
        padx=12,
        pady=8,
        cursor="hand2",
        takefocus=True
    )

    bouton_fr.pack(side="left", padx=2)

    bouton_fr.bind(
        "<Button-1>",
        lambda event: selectionner_langue("FR")
    )

    bouton_fr.bind(
        "<Return>",
        lambda event: selectionner_langue("FR")
    )

    bouton_fr.bind(
        "<space>",
        lambda event: selectionner_langue("FR")
    )

    bouton_en = tk.Label(
        zone_langues,
        text="EN",
        font=("Helvetica", 12, "bold"),
        fg=TEXTE,
        bg=CARTE,
        padx=12,
        pady=8,
        cursor="hand2",
        takefocus=True
    )

    bouton_en.pack(side="left", padx=2)

    bouton_en.bind(
        "<Button-1>",
        lambda event: selectionner_langue("EN")
    )

    bouton_en.bind(
        "<Return>",
        lambda event: selectionner_langue("EN")
    )

    bouton_en.bind(
        "<space>",
        lambda event: selectionner_langue("EN")
    )

    tk.Label(
        entete,
        text="VERSION 1.0",
        font=("Helvetica", 11, "bold"),
        fg=ACCENT,
        bg=CARTE,
        padx=15,
        pady=8
    ).pack(side="right")


    def separateur(parent):

        tk.Frame(
            parent,
            bg=BORDURE,
            height=1
        ).pack(
            fill="x",
            padx=35,
            pady=8
        )


    separateur(fenetre)


    # ==========================================
    # PRESENTATION
    # ==========================================

    presentation = tk.Frame(
        fenetre,
        bg=FOND
    )

    presentation.pack(
        fill="x",
        padx=35,
        pady=(8, 10)
    )

    tk.Label(
        presentation,
        text="Explore. Calculate. Simulate.",
        font=("Helvetica", 26, "bold"),
        fg=TEXTE,
        bg=FOND
    ).pack(anchor="w")

    description_accueil = tk.Label(
        presentation,
        font=("Helvetica", 13),
        fg=SECONDAIRE,
        bg=FOND
    )

    description_accueil.pack(
        anchor="w",
        pady=5
    )

    enregistrer_traduction(
        description_accueil,
        "presentation"
    )


    # ==========================================
    # PIED DE PAGE
    # ==========================================

    pied = tk.Frame(
        fenetre,
        bg=FOND
    )

    pied.pack(
        side="bottom",
        fill="x",
        padx=35,
        pady=(5, 12)
    )


    # ==========================================
    # CARTES DES MODULES
    # ==========================================

    zone = tk.Frame(
        fenetre,
        bg=FOND
    )

    zone.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=10
    )

    for colonne in range(3):

        zone.columnconfigure(
            colonne,
            weight=1,
            uniform="colonnes"
        )

    for ligne in range(2):

        zone.rowconfigure(
            ligne,
            weight=1
        )


    modules = [

        (
            "mathematiques",
            "01",
            "#60A5FA",
            ouvrir_mathematiques
        ),

        (
            "radioactivite",
            "02",
            "#C084FC",
            ouvrir_radioactivite
        ),

        (
            "ondes",
            "03",
            "#22D3EE",
            ouvrir_ondes
        ),

        (
            "mecanique",
            "04",
            "#FB923C",
            ouvrir_mecanique
        ),

        (
            "chimie",
            "05",
            "#4ADE80",
            ouvrir_chimie
        ),

        (
            "finance",
            "06",
            "#FACC15",
            ouvrir_finance
        )
    ]


    for i, (nom, numero, couleur, fonction) in enumerate(modules):

        carte = tk.Frame(
            zone,
            bg=CARTE,
            highlightbackground=BORDURE,
            highlightthickness=1
        )

        carte.grid(
            row=i // 3,
            column=i % 3,
            padx=7,
            pady=7,
            sticky="nsew"
        )

        tk.Frame(
            carte,
            bg=couleur,
            height=4
        ).pack(fill="x")

        tk.Label(
            carte,
            text=numero,
            font=("Helvetica", 23, "bold"),
            fg=couleur,
            bg=CARTE
        ).pack(
            anchor="w",
            padx=16,
            pady=(12, 4)
        )

        titre = tk.Label(
            carte,
            font=("Helvetica", 15, "bold"),
            fg=TEXTE,
            bg=CARTE
        )

        titre.pack(
            anchor="w",
            padx=16
        )

        enregistrer_traduction(
            titre,
            nom
        )

        description = tk.Label(
            carte,
            font=("Helvetica", 11),
            fg=SECONDAIRE,
            bg=CARTE,
            wraplength=230,
            justify="left"
        )

        description.pack(
            anchor="w",
            padx=16,
            pady=5
        )

        enregistrer_traduction(
            description,
            nom + "_desc"
        )

        explorer = bouton(
            carte,
            traduire("explorer"),
            lambda n=nom, f=fonction: ouvrir_module(n, f),
            couleur
        )

        explorer.pack(
            side="bottom",
            fill="x",
            padx=16,
            pady=12
        )

        enregistrer_traduction(
            explorer,
            "explorer"
        )


    # ==========================================
    # DOCUMENTATION BILINGUE
    # ==========================================

    GUIDE_FR = """BIENVENUE DANS SCIENTIFICLAB

    ScientificLab est une plateforme pédagogique
    d'analyse et de simulation scientifique.

    UTILISATION

    1. Sélectionnez un module.
    2. Choisissez une fonctionnalité.
    3. Saisissez les paramètres demandés.
    4. Cliquez sur Calculer ou Analyser.
    5. Consultez les résultats et graphiques.
    6. Exportez les graphiques si nécessaire.

    MODULES DISPONIBLES

    MATHÉMATIQUES
    Fonctions, dérivées, limites, racines et tangentes.

    RADIOACTIVITÉ
    Décroissance nucléaire, demi-vie et activité.

    ONDES
    Ondes mécaniques et lumineuses.

    MÉCANIQUE
    Mouvements uniformes, accélérés et projectiles.

    CHIMIE
    pH, concentrations, dilution et cinétique.

    FINANCE
    Intérêts, versements, rentabilité et inflation.

    LIMITES

    Les simulations utilisent des modèles simplifiés.
    Les résultats dépendent des hypothèses utilisées.

    Les simulations financières ne constituent pas
    des prévisions de rendements réels.
    """


    GUIDE_EN = """WELCOME TO SCIENTIFICLAB

    ScientificLab is an educational platform
    for scientific analysis and simulation.

    HOW TO USE

    1. Select a module.
    2. Choose a feature.
    3. Enter the required parameters.
    4. Click Calculate or Analyze.
    5. Review the results and graphs.
    6. Export graphs if necessary.

    AVAILABLE MODULES

    MATHEMATICS
    Functions, derivatives, limits, roots and tangents.

    RADIOACTIVITY
    Nuclear decay, half-life and activity.

    WAVES
    Mechanical and light waves.

    MECHANICS
    Uniform motion, accelerated motion and projectiles.

    CHEMISTRY
    pH, concentrations, dilution and kinetics.

    FINANCE
    Interest, contributions, returns and inflation.

    LIMITATIONS

    Simulations use simplified models.
    Results depend on the underlying assumptions.

    Financial simulations are not predictions
    of actual investment returns.
    """


    def documentation():

        aide = tk.Toplevel(fenetre)

        aide.title("ScientificLab - Documentation")
        aide.geometry("700x600")
        aide.configure(bg=FOND)

        anglais = obtenir_langue() == "EN"

        tk.Label(
            aide,
            text="USER GUIDE" if anglais else "GUIDE D'UTILISATION",
            font=("Helvetica", 22, "bold"),
            fg=ACCENT,
            bg=FOND
        ).pack(pady=20)

        bouton(
            aide,
            traduire("fermer"),
            aide.destroy,
            ACCENT
        ).pack(
            side="bottom",
            pady=15
        )

        zone_texte = tk.Frame(
            aide,
            bg=CARTE
        )

        zone_texte.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        scrollbar = tk.Scrollbar(
            zone_texte
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        texte = tk.Text(
            zone_texte,
            bg=CARTE,
            fg=TEXTE,
            font=("Helvetica", 13),
            wrap="word",
            padx=20,
            pady=20,
            relief="flat",
            yscrollcommand=scrollbar.set
        )

        texte.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(
            command=texte.yview
        )

        texte.insert(
            "1.0",
            GUIDE_EN if anglais else GUIDE_FR
        )

        texte.config(
            state="disabled"
        )


    # ==========================================
    # A PROPOS
    # ==========================================

    def a_propos():

        if obtenir_langue() == "FR":

            titre = "À propos de ScientificLab"

            contenu = (
                "ScientificLab - Version 1.0\n\n"
                "Explore. Calculate. Simulate.\n\n"
                "Projet scientifique et informatique\n"
                "Imad Moumen\n"
                "2026-2027\n\n"
                "Développement avec assistance IA.\n\n"
                "Python - Tkinter\n"
                "NumPy - Matplotlib - SymPy\n\n"
                "Application à vocation pédagogique."
            )

        else:

            titre = "About ScientificLab"

            contenu = (
                "ScientificLab - Version 1.0\n\n"
                "Explore. Calculate. Simulate.\n\n"
                "Scientific and computing project\n"
                "Imad Moumen\n"
                "2026-2027\n\n"
                "Developed with AI assistance.\n\n"
                "Python - Tkinter\n"
                "NumPy - Matplotlib - SymPy\n\n"
                "Educational software."
            )

        messagebox.showinfo(
            titre,
            contenu,
            parent=fenetre
        )


    # ==========================================
    # FERMETURE
    # ==========================================

    def quitter():

        nonlocal prechargement_job

        confirmation = messagebox.askyesno(
            "ScientificLab",
            traduire("confirmation"),
            parent=fenetre
        )

        if confirmation:

            if prechargement_job is not None:
                fenetre.after_cancel(prechargement_job)
                prechargement_job = None

            for enfant in list(fenetre.winfo_children()):

                if isinstance(enfant, tk.Toplevel):

                    if enfant.winfo_exists():

                        commande = enfant.protocol(
                            "WM_DELETE_WINDOW"
                        )

                        if commande:

                            enfant.tk.call(commande)

                        else:

                            enfant.destroy()

            fenetre.destroy()


    # ==========================================
    # STATISTIQUES
    # ==========================================

    statistiques = tk.Frame(
        pied,
        bg=FOND
    )

    statistiques.pack(
        fill="x",
        pady=(0, 10)
    )

    for valeur, cle in [

        ("6", "modules"),
        ("FR / EN", "technologie"),
        ("Python", "technologie")

    ]:

        bloc = tk.Frame(
            statistiques,
            bg=FOND
        )

        bloc.pack(
            side="left",
            expand=True
        )

        tk.Label(
            bloc,
            text=valeur,
            font=("Helvetica", 20, "bold"),
            fg=ACCENT,
            bg=FOND
        ).pack()

        titre_stat = tk.Label(
            bloc,
            font=("Helvetica", 10),
            fg=SECONDAIRE,
            bg=FOND
        )

        titre_stat.pack()

        if valeur == "FR / EN":

            titre_stat.config(
                text="Interface"
            )

        else:

            enregistrer_traduction(
                titre_stat,
                cle
            )


    # ==========================================
    # MENU INFERIEUR
    # ==========================================

    navigation = tk.Frame(
        pied,
        bg=FOND
    )

    navigation.pack(pady=5)

    for cle, action in [

        ("documentation", documentation),
        ("a_propos", a_propos),
        ("quitter", quitter)

    ]:

        element = bouton(
            navigation,
            traduire(cle),
            action,
            ACCENT
        )

        element.pack(
            side="left",
            padx=8
        )

        enregistrer_traduction(
            element,
            cle
        )

    tk.Label(
        pied,
        text="ScientificLab | Imad Moumen | 2026-2027",
        font=("Helvetica", 10),
        fg=SECONDAIRE,
        bg=FOND
    ).pack(
        pady=(8, 0)
    )


    fenetre.protocol(
        "WM_DELETE_WINDOW",
        quitter
    )


    # ==========================================
    # LANCEMENT
    # ==========================================

    selectionner_langue("FR")

    prechargement_job = fenetre.after(700, precharger_module)
    fenetre.mainloop()


if __name__ == "__main__":
    main()
