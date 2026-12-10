import tkinter as tk
import theme
from tkinter import ttk, messagebox, filedialog
import math
from langues import obtenir_langue
import numpy as np

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)


def ouvrir_chimie(parent):

    anglais = obtenir_langue() == "EN"

    def tr(fr, en):
        return en if anglais else fr

    def nombre(v, precision=8):
        if v == 0:
            return "0"
        if abs(v) < 1e-3 or abs(v) >= 1e6:
            mantisse, exposant = f"{v:.{precision-1}e}".split("e")
            mantisse = mantisse.rstrip("0").rstrip(".")
            if not anglais:
                mantisse = mantisse.replace(".", ",")
            return mantisse + " × 10" + str(int(exposant)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        texte = f"{v:.{precision}g}"
        return texte if anglais else texte.replace(".", ",")

    def decimal(v, digits):
        texte = f"{v + 0.0:.{digits}f}"
        return texte if anglais else texte.replace(".", ",")

    FOND = theme.FOND
    CARTE = theme.CARTE
    TEXTE = theme.TEXTE
    SECONDAIRE = theme.SECONDAIRE
    ACCENT = theme.COULEURS['chimie']

    fenetre = tk.Toplevel(parent)
    fenetre.title(tr('ScientificLab - Chimie', 'ScientificLab - Chemistry'))
    fenetre.geometry("1100x740")
    fenetre.minsize(850, 600)
    fenetre.configure(bg=FOND)
    theme.configurer_style(fenetre)

    theme.entete(fenetre, tr('CHIMIE', 'CHEMISTRY'), tr('Analyse des solutions et cinétique chimique', 'Solution analysis and chemical kinetics'), ACCENT).pack(fill="x", padx=24, pady=(12, 8))

    theme.bouton(fenetre, tr('Retour au menu principal', 'Back to main menu'), lambda: fermer(), ACCENT, principal=tr('Retour au menu principal', 'Back to main menu') in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(side="bottom", pady=10)

    navigation = tk.Frame(fenetre, bg=FOND)
    navigation.pack(fill="x", padx=20)
    onglets = tk.Frame(fenetre, bg=FOND)
    onglets.pack(fill="both", expand=True, padx=20, pady=8)
    pages, boutons, panneaux = [], [], []
    actif = None
    jobs = []

    def rafraichir(i):
        if actif != i or not fenetre.winfo_exists():
            return
        pages[i].lift()
        sc, item, panneau, cv = panneaux[i]
        fenetre.update_idletasks()
        sc.itemconfigure(item, width=max(1, sc.winfo_width()))
        panneau.update_idletasks()
        sc.configure(scrollregion=sc.bbox("all"))
        cv.draw()

    def choisir(i):
        nonlocal actif
        for job in jobs:
            fenetre.after_cancel(job)
        jobs.clear()
        actif = i
        for j, bouton in enumerate(boutons):
            bouton.configure(bg=CARTE if j == i else FOND, fg=ACCENT if j == i else TEXTE)
        pages[i].lift()
        jobs.extend([fenetre.after_idle(lambda: rafraichir(i)), fenetre.after(80, lambda: rafraichir(i))])

    def fermer():
        for job in jobs:
            fenetre.after_cancel(job)
        fenetre.destroy()

    fenetre.protocol("WM_DELETE_WINDOW", fermer)

    # ==============================
    # OUTILS COMMUNS
    # ==============================

    def style(ax):

        ax.clear()
        theme.style_graphique(ax)
        for axis in (ax.xaxis, ax.yaxis):
            axis.get_offset_text().set_color(TEXTE)

    def nature(ph):

        if ph < 7:
            return tr('Acide', 'Acidic')

        if ph > 7:
            return tr('Basique', 'Basic')

        return tr('Neutre', 'Neutral')

    def echelle_ph(ax, ph):

        couleurs = [
            "#B91C1C", "#DC2626", "#EF4444",
            "#F97316", "#FB923C", "#EAB308",
            "#A3C635", "#22C55E", "#14B8A6",
            "#0891B2", "#0284C7", "#2563EB",
            "#4F46E5", "#7C3AED", "#9333EA"
        ]

        ax.grid(False)

        for i, couleur in enumerate(couleurs):

            ax.bar(
                i,
                0.5,
                bottom=0.3,
                width=1,
                color=couleur
            )

        ax.scatter(
            ph,
            0.94,
            marker="v",
            color=TEXTE,
            s=150,
            zorder=5
        )

        ax.text(
            min(13.1, max(0.9, ph)),
            1.12,
            f"pH = {decimal(ph, 2)}",
            color=TEXTE,
            ha="center",
            fontsize=13,
            fontweight="bold"
        )

        ax.set_xlim(-0.5, 14.5)
        ax.set_ylim(0, 1.5)
        ax.set_xticks(range(15))
        ax.set_yticks([])

        ax.set_xlabel(tr('Échelle du pH', 'pH scale'))

        ax.set_title(
            tr('Nature de la solution à 25 °C', 'Solution type at 25 °C')
        )

        ax.text(
            2,
            0.12,
            tr('ACIDE', 'ACIDIC'),
            color="#FB923C",
            ha="center"
        )

        ax.text(
            7,
            0.12,
            tr('NEUTRE', 'NEUTRAL'),
            color="#4ADE80",
            ha="center"
        )

        ax.text(
            12,
            0.12,
            tr('BASIQUE', 'BASIC'),
            color="#60A5FA",
            ha="center"
        )

    # ==============================
    # CALCUL DU PH
    # ==============================

    def calcul_ph(valeurs, axes):

        H, = valeurs

        if H <= 0:
            raise ValueError

        ph = -math.log10(H) + 0.0

        if not 0 <= ph <= 14:
            raise ValueError

        OH = 10**(ph - 14)

        echelle_ph(axes[0], ph)

        return (
            f"pH : {decimal(ph, 4)}\n\n"
            f"pOH : {decimal(14-ph, 4)}\n\n"
            f"{tr('Nature :', 'Solution type:')} {nature(ph)}\n\n"
            f"[H₃O⁺] : {nombre(H)} mol/L\n\n"
            f"[OH⁻] : {nombre(OH)} mol/L\n\n"
            f"{tr('Modèle idéal à 25 °C.', 'Ideal model at 25 °C.')}\n\n"
            + tr('Formules :\npH = -log10([H₃O⁺])\npOH = 14 - pH\n[OH⁻] = 10^(pH - 14) mol/L', 'Formulas:\npH = -log10([H₃O⁺])\npOH = 14 - pH\n[OH⁻] = 10^(pH - 14) mol/L')
        )

    # ==============================
    # CONCENTRATIONS IONIQUES
    # ==============================

    def calcul_ions(valeurs, axes):

        ph, = valeurs
        ph += 0.0

        if not 0 <= ph <= 14:
            raise ValueError

        H = 10**(-ph)
        OH = 10**(ph - 14)

        ax = axes[0]

        ax.bar(
            ["H₃O⁺", "OH⁻"],
            [H-1e-15, OH-1e-15],
            bottom=1e-15,
            color=["#FB923C", "#60A5FA"]
        )

        ax.set_yscale("log")
        ax.set_ylim(1e-15, 10)
        ax.set_yticks([10.0**i for i in range(-14, 1, 2)])

        for i, valeur in enumerate((H, OH)):
            ax.annotate(nombre(valeur), (i, valeur), xytext=(0, 5), textcoords="offset points", ha="center", color=TEXTE)
        ax.set_ylabel(tr("Concentration (mol/L) — log", "Concentration (mol/L) — log"))

        ax.set_title(
            tr('Comparaison des concentrations ioniques', 'Comparison of ion concentrations')
        )

        return (
            f"pH : {decimal(ph, 4)}\n\n"
            f"pOH : {decimal(14-ph, 4)}\n\n"
            f"[H₃O⁺] : {nombre(H)} mol/L\n\n"
            f"[OH⁻] : {nombre(OH)} mol/L\n\n"
            f"{tr('Nature :', 'Solution type:')} {nature(ph)}\n\n"
            f"{tr('Modèle idéal à 25 °C.', 'Ideal model at 25 °C.')}\n\n"
            + tr('Formules :\n[H₃O⁺] = 10^(-pH) mol/L\n[OH⁻] = 10^(pH - 14) mol/L\npOH = 14 - pH\n\nÉchelle logarithmique : les écarts verticaux représentent des rapports, pas des différences.', 'Formulas:\n[H₃O⁺] = 10^(-pH) mol/L\n[OH⁻] = 10^(pH - 14) mol/L\npOH = 14 - pH\n\nLogarithmic scale: vertical gaps represent ratios, not differences.')
        )

    # ==============================
    # CONCENTRATION MOLAIRE
    # ==============================

    def calcul_concentration(valeurs, axes, mode=0):

        Cm = None
        if mode == 0:
            m, M, V = valeurs
            if m < 0 or M <= 0 or V <= 0:
                raise ValueError
            n = m / M
            C = n / V
            Cm = m / V
        elif mode == 1:
            n, V = valeurs
            if n < 0 or V <= 0:
                raise ValueError
            C = n / V
        else:
            C, V = valeurs
            if C < 0 or V <= 0:
                raise ValueError
            n = C * V
        if not all(math.isfinite(i) for i in (n, C, V, V*5, V/5)) or V/5 == 0:
            raise ValueError
        if Cm is not None and not math.isfinite(Cm):
            raise ValueError
        if not math.isfinite(n/(V/5)):
            raise ValueError

        ax = axes[0]

        volumes = np.linspace(
            V / 5, V * 5, 500
        )

        concentrations = n / volumes

        ax.plot(
            volumes,
            concentrations,
            color=ACCENT,
            linewidth=2,
            label="C = n / V"
        )

        ax.scatter(
            V, C,
            color="#FFFFFF",
            s=50,
            label=tr('Solution étudiée', 'Selected solution')
        )

        ax.set_xlabel("Volume (L)")
        ax.set_ylabel("Concentration (mol/L)")

        ax.set_title(
            tr('Concentration à quantité de matière constante', 'Concentration at constant amount of substance')
        )

        ax.legend(
            facecolor=CARTE,
            labelcolor=TEXTE
        )

        return (
            f"{tr('Quantité de matière :', 'Amount of substance:')}\n"
            f"{nombre(n)} mol\n\n"
            f"{tr('Concentration molaire :', 'Molar concentration:')}\n"
            f"{nombre(C)} mol/L\n\n"
            + (f"{tr('Concentration massique :', 'Mass concentration:')}\n{nombre(Cm)} g/L\n\n" if Cm is not None else tr('Concentration massique : masse molaire nécessaire.\n\n', 'Mass concentration: molar mass required.\n\n'))
            + tr('Formules : n = m/M ; C = n/V ; n = C×V ; Cm = m/V.', 'Formulas: n = m/M; C = n/V; n = C×V; Cm = m/V.')
        )

    # ==============================
    # DILUTION
    # ==============================

    def calcul_dilution(valeurs, axes, logarithmique=False):

        C1, V1, V2 = valeurs

        if C1 <= 0 or V1 <= 0 or V2 < V1:
            raise ValueError

        C2 = C1 * (V1 / V2)
        F = V2 / V1

        if C2 <= 0 or not all(
            math.isfinite(i)
            for i in (C2, F, C1 * 1.25)
        ):
            raise ValueError

        ax = axes[0]

        base = C2 / 10 if logarithmique else 0
        if logarithmique and (base <= 0 or not math.isfinite(C1 * 3)):
            raise ValueError
        barres = ax.bar(
            [tr('Solution mère', 'Stock solution'), tr('Solution fille', 'Diluted solution')],
            [C1-base, C2-base],
            bottom=base,
            color=["#60A5FA", "#4ADE80"],
            width=0.55
        )

        ax.bar_label(
            barres,
            labels=[nombre(C1), nombre(C2)],
            padding=5,
            color=TEXTE
        )

        if logarithmique:
            ax.set_yscale("log")
            ax.set_ylim(base, C1 * 3)
        else:
            ax.set_ylim(0, C1 * 1.25)

        ax.set_ylabel("Concentration (mol/L)")

        ax.set_title(
            tr('Comparaison avant et après dilution', 'Comparison before and after dilution')
        )

        return (
            f"{tr('Concentration initiale :', 'Initial concentration:')}\n"
            f"{nombre(C1)} mol/L\n\n"
            f"{tr('Concentration finale :', 'Final concentration:')}\n"
            f"{nombre(C2)} mol/L\n\n"
            f"{tr('Facteur de dilution :', 'Dilution factor:')} {nombre(F)}\n\n"
            f"{tr('Volume prélevé :', 'Sample volume:')} {nombre(V1)} mL\n\n"
            f"{tr('Volume final :', 'Final volume:')} {nombre(V2)} mL\n\n"
            + tr('Formules :\nC1 × V1 = C2 × V2\nC2 = C1 × V1 / V2\nF = V2 / V1 = C1 / C2\n\nLa quantité de soluté prélevée est conservée.', 'Formulas:\nC1 × V1 = C2 × V2\nC2 = C1 × V1 / V2\nF = V2 / V1 = C1 / C2\n\nThe amount of sampled solute is conserved.')
            + (tr('\n\nÉchelle logarithmique : hauteurs non proportionnelles aux concentrations.', '\n\nLog scale: bar heights are not proportional to concentrations.') if logarithmique else '')
        )

    # ==============================
    # CINETIQUE CHIMIQUE
    # ==============================

    def calcul_cinetique(valeurs, axes):

        xf, k, V, t = valeurs

        if xf <= 0 or k <= 0 or V <= 0 or t < 0:
            raise ValueError

        demi = math.log(2) / k

        x = -xf * math.expm1(-k * t)

        vitesse_initiale = k * xf / V

        vitesse = (
            vitesse_initiale * math.exp(-k * t)
        )

        progression = x / xf * 100

        duree = max(t, 5 * demi)

        if not all(
            math.isfinite(i)
            for i in (
                demi, x, vitesse_initiale,
                vitesse, progression, duree
            )
        ):
            raise ValueError

        temps = np.linspace(
            0, duree, 500
        )

        avancement = (
            -xf * np.expm1(-k * temps)
        )

        vitesses = (
            vitesse_initiale * np.exp(-k * temps)
        )

        ax1, ax2 = axes

        ax1.plot(
            temps,
            avancement,
            color="#60A5FA",
            label=tr('Avancement x(t)', 'Extent of reaction x(t)')
        )

        ax1.axhline(
            xf,
            color="#F87171",
            linestyle="--",
            label=tr('Avancement final', 'Final extent of reaction')
        )

        ax1.axvline(
            demi,
            color=SECONDAIRE,
            linestyle="--",
            label=tr('Temps de demi-réaction', 'Half-reaction time')
        )

        ax1.scatter(
            t, x,
            color="#FFFFFF",
            zorder=5
        )

        ax1.set_title(
            tr("Évolution de l'avancement", 'Extent of reaction over time')
        )

        ax1.set_ylabel(tr('Avancement (mol)', 'Extent of reaction (mol)'))

        ax2.plot(
            temps,
            vitesses,
            color=ACCENT,
            label=tr('Vitesse volumique', 'Volumetric reaction rate')
        )

        ax2.scatter(
            t,
            vitesse,
            color="#FFFFFF",
            zorder=5
        )

        ax2.set_title(
            tr('Évolution de la vitesse volumique', 'Volumetric reaction rate over time')
        )

        ax2.set_ylabel(tr('Vitesse (mol/L/s)', 'Rate (mol/L/s)'))

        for ax in axes:

            ax.set_xlabel(tr('Temps (s)', 'Time (s)'))

            ax.legend(
                facecolor=CARTE,
                labelcolor=TEXTE
            )

        return (
            f"{tr('Avancement :', 'Extent of reaction:')}\n"
            f"{nombre(x)} mol\n\n"
            f"{tr('Progression :', 'Progress:')} {decimal(progression, 2)} %\n\n"
            f"{tr('Temps de demi-réaction :', 'Half-reaction time:')}\n"
            f"{nombre(demi)} s\n\n"
            f"{tr('Vitesse volumique :', 'Volumetric reaction rate:')}\n"
            f"{nombre(vitesse)} mol/L/s\n\n"
            + tr("Modèle cinétique d'ordre 1, volume constant.\n\nFormules :\nx(t) = xf × (1 - exp(-kt))\nt1/2 = ln(2)/k\nv(t) = k × xf × exp(-kt)/V\nProgression = 100 × x/xf", "First-order kinetic model, constant volume.\n\nFormulas:\nx(t) = xf × (1 - exp(-kt))\nt1/2 = ln(2)/k\nv(t) = k × xf × exp(-kt)/V\nProgress = 100 × x/xf")
        )

    # ==============================
    # CREATION DES ONGLETS
    # ==============================

    def creer_module(
        nom,
        champs,
        fonction,
        nombre_axes=1, modes=None, option_log=False
    ):

        page = tk.Frame(
            onglets,
            bg=FOND
        )

        index = len(pages)
        pages.append(page)
        page.place(relx=0, rely=0, relwidth=1, relheight=1)
        bouton = tk.Label(navigation, text=nom, bg=FOND, fg=TEXTE, font=("Helvetica",11,"bold"), padx=12, pady=8, takefocus=True, cursor="hand2")
        bouton.pack(side="left", padx=2)
        for event in ("<Button-1>", "<Return>", "<space>"):
            bouton.bind(event, lambda e,i=index: choisir(i))
        boutons.append(bouton)
        cadre = tk.Frame(page, bg=CARTE, width=300)
        cadre.pack(side="left", fill="y", padx=(0,10))
        cadre.pack_propagate(False)
        sc = tk.Canvas(cadre, bg=CARTE, highlightthickness=0, width=280)
        sb = ttk.Scrollbar(cadre, orient="vertical", command=sc.yview)
        sb.pack(side="right", fill="y")
        sc.pack(side="left", fill="both", expand=True)
        sc.configure(yscrollcommand=sb.set)
        gauche = tk.Frame(sc, bg=CARTE)
        item = sc.create_window(0,0,anchor="nw",window=gauche)
        gauche.bind("<Configure>", lambda e: sc.configure(scrollregion=sc.bbox("all")))
        sc.bind("<Configure>", lambda e: sc.itemconfigure(item,width=e.width))
        droite = tk.Frame(page, bg=FOND)
        droite.pack(side="right", fill="both", expand=True)
        entrees = []
        champs_actuels = champs
        if modes:
            tk.Label(gauche, text=tr('Mode de calcul', 'Calculation mode'), bg=CARTE, fg=TEXTE).pack(anchor="w", padx=12, pady=(8,2))
            choix = ttk.Combobox(gauche, values=[m[0] for m in modes], state="readonly", width=25)
            choix.pack(fill="x", padx=12, pady=3)
            choix.current(0)
        zone_champs = tk.Frame(gauche,bg=CARTE)
        zone_champs.pack(fill="x")

        def remplir():
            nonlocal champs_actuels
            for w in zone_champs.winfo_children(): w.destroy()
            entrees.clear()
            champs_actuels = modes[choix.current()][1] if modes else champs
            for titre, valeur in champs_actuels:
                tk.Label(zone_champs,text=titre,bg=CARTE,fg=TEXTE,anchor="w",wraplength=255).pack(fill="x",padx=12,pady=(6,2))
                entree = theme.champ(zone_champs, valeur, largeur=20)
                entree.pack(fill="x",padx=12,pady=2)
                entrees.append(entree)
            sc.yview_moveto(0)
        remplir()

        figure = Figure(
            figsize=(7, 6),
            dpi=90,
            facecolor=FOND
        )

        axes = [
            figure.add_subplot(
                nombre_axes, 1, i + 1
            )
            for i in range(nombre_axes)
        ]

        canvas = FigureCanvasTkAgg(
            figure,
            master=droite
        )

        barre = NavigationToolbar2Tk(canvas, droite, pack_toolbar=False)
        barre.update()
        barre.pack(side="bottom", fill="x")
        canvas.get_tk_widget().pack(fill="both", expand=True)
        panneaux.append((sc,item,gauche,canvas))

        resultats = tk.Label(
            gauche,
            text="",
            bg=CARTE,
            fg=ACCENT,
            justify="left",
            wraplength=260,
            font=("Helvetica", 11)
        )

        log_var = tk.BooleanVar(master=fenetre, value=False) if option_log else None

        def calculer():

            try:

                valeurs = [
                    float(
                        entree.get().replace(",", ".")
                    )
                    for entree in entrees
                ]

                if not all(
                    math.isfinite(v)
                    for v in valeurs
                ):
                    raise ValueError

                for ax in axes:
                    style(ax)

                texte = fonction(valeurs, axes, choix.current()) if modes else (fonction(valeurs, axes, log_var.get()) if option_log else fonction(valeurs, axes))

                resultats.config(text=texte)

                figure.tight_layout(pad=2)
                barre.update()
                canvas.draw()

            except (
                ValueError,
                OverflowError,
                ZeroDivisionError
            ):

                resultats.config(
                    text=tr('Saisie invalide.', 'Invalid input.')
                )

                for ax in axes:
                    style(ax)

                canvas.draw()

                messagebox.showerror(
                    tr('Erreur', 'Error'),
                    tr('Veuillez saisir des valeurs physiques valides.', 'Please enter valid physical values.'),
                    parent=fenetre
                )

        def reinitialiser():
            if option_log:
                log_var.set(False)

            for entree, (_, valeur) in zip(
                entrees, champs_actuels
            ):

                entree.delete(0, tk.END)
                entree.insert(0, valeur)

            calculer()

        def exporter():

            fichier = filedialog.asksaveasfilename(
                parent=fenetre,
                defaultextension=".png",
                initialfile=tr("ScientificLab_Chimie.png", "ScientificLab_Chemistry.png"),
                filetypes=[
                    (tr('Image PNG', 'PNG image'), "*.png"),
                    (tr('Document PDF', 'PDF document'), "*.pdf")
                ]
            )

            if fichier:

                try:

                    figure.savefig(
                        fichier,
                        dpi=200,
                        facecolor=FOND
                    )

                    messagebox.showinfo(
                        tr('Exportation', 'Export'),
                        tr('Graphique enregistré.', 'Graph saved.'),
                        parent=fenetre
                    )

                except (OSError, ValueError):

                    messagebox.showerror(
                        tr('Erreur', 'Error'),
                        tr('Exportation impossible.', 'Unable to export graph.'),
                        parent=fenetre
                    )

        for texte, action in [
            (tr('Calculer', 'Calculate'), calculer),
            (tr('Réinitialiser', 'Reset'), reinitialiser),
            (tr('Exporter le graphique', 'Export graph'), exporter)
        ]:

            theme.bouton(gauche, texte, action, ACCENT, principal=texte in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(
                fill="x",
                padx=15,
                pady=4
            )

        if option_log:
            tk.Checkbutton(gauche, text=tr("Échelle logarithmique", "Logarithmic scale"), variable=log_var, command=calculer, bg=CARTE, fg=TEXTE, selectcolor=FOND, activebackground=CARTE, activeforeground=TEXTE).pack(anchor="w", padx=15, pady=4)

        resultats.pack(
            anchor="w",
            padx=15,
            pady=10
        )

        if modes:
            choix.bind("<<ComboboxSelected>>", lambda e: (remplir(), calculer()))
        calculer()

    # ==============================
    # LANCEMENT DES CINQ MODULES
    # ==============================

    creer_module(
        "pH",
        [
            (tr('Concentration H₃O⁺ (mol/L)', 'H₃O⁺ concentration (mol/L)'), "0.001")
        ],
        calcul_ph
    )

    creer_module(
        "Ions",
        [
            (tr('Valeur du pH', 'pH value'), "11")
        ],
        calcul_ions
    )

    creer_module(
        tr("Concentrations", "Concentrations"),
        [
            (tr('Masse du soluté (g)', 'Solute mass (g)'), "5.85"),
            (tr('Masse molaire (g/mol)', 'Molar mass (g/mol)'), "58.5"),
            (tr('Volume de solution (L)', 'Solution volume (L)'), "0.5")
        ],
        calcul_concentration,
        modes=[
            (tr('À partir de m, M et V','From m, M and V'), [(tr('Masse du soluté (g)','Solute mass (g)'), '5.85'), (tr('Masse molaire (g/mol)','Molar mass (g/mol)'), '58.5'), (tr('Volume de solution (L)','Solution volume (L)'), '0.5')]),
            (tr('À partir de n et V','From n and V'), [(tr('Quantité de matière (mol)','Amount of substance (mol)'), '0.5'), (tr('Volume de solution (L)','Solution volume (L)'), '2')]),
            (tr('À partir de C et V','From C and V'), [(tr('Concentration molaire (mol/L)','Molar concentration (mol/L)'), '0.25'), (tr('Volume de solution (L)','Solution volume (L)'), '2')])
        ]
    )

    creer_module(
        "Dilution",
        [
            (tr('Concentration initiale (mol/L)', 'Initial concentration (mol/L)'), "1"),
            (tr('Volume prélevé (mL)', 'Sample volume (mL)'), "10"),
            (tr('Volume final (mL)', 'Final volume (mL)'), "100")
        ],
        calcul_dilution, option_log=True
    )

    creer_module(
        tr('Cinétique', 'Kinetics'),
        [
            (tr('Avancement final (mol)', 'Final extent of reaction (mol)'), "0.1"),
            (tr('Constante cinétique (s⁻¹)', 'Rate constant (s⁻¹)'), "0.05"),
            (tr('Volume de solution (L)', 'Solution volume (L)'), "0.5"),
            (tr('Temps écoulé (s)', 'Elapsed time (s)'), "20")
        ],
        calcul_cinetique,
        nombre_axes=2
    )

    choisir(0)
    return fenetre
