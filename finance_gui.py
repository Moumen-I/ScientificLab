import tkinter as tk
import theme
from tkinter import ttk, messagebox, filedialog
import math
from langues import obtenir_langue
import numpy as np

from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)


def ouvrir_finance(parent):

    anglais = obtenir_langue() == "EN"

    def tr(fr, en):
        return en if anglais else fr

    FOND = theme.FOND
    CARTE = theme.CARTE
    TEXTE = theme.TEXTE
    SECONDAIRE = theme.SECONDAIRE
    ACCENT = theme.COULEURS['finance']
    VERT = "#4ADE80"
    BLEU = "#60A5FA"
    ROUGE = "#F87171"

    fenetre = tk.Toplevel(parent)
    fenetre.title("ScientificLab - Finance")
    fenetre.geometry("1100x740")
    fenetre.minsize(850, 600)
    fenetre.configure(bg=FOND)
    theme.configurer_style(fenetre)

    theme.entete(fenetre, "FINANCE", tr('Simulations mathématiques et financières', 'Mathematical and financial simulations'), ACCENT).pack(fill="x", padx=24, pady=(12, 8))

    tk.Label(
        fenetre,
        text=tr('Simulations pédagogiques - Hors frais et fiscalité', 'Educational simulations - Excluding fees and taxes'),
        fg=SECONDAIRE,
        bg=FOND,
        font=("Helvetica", 10)
    ).pack(pady=(0, 5))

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

    def argent(valeur):

        return nombre(valeur, 2) + " DH"

    def nombre(valeur, decimales=2):
        if abs(valeur) < 0.5 * 10**(-decimales):
            valeur = 0.0
        texte = f"{valeur:,.{decimales}f}"
        return texte if anglais else texte.replace(",", " ").replace(".", ",")

    def pourcentage(valeur, decimales=2):
        verifier(valeur)
        return nombre(valeur, decimales) + " %"

    def ligne(fr, en, valeur):
        return tr(fr + " : ", en + ": ") + valeur

    def bilan(lignes, gain, formule, explication):
        return "\n\n".join(lignes) + "\n\n" + tr("Formules :", "Formulas:") + "\n" + formule + "\n\n" + explication, gain

    def point_final(ax, t, valeur, couleur):
        ax.scatter([t], [valeur], color=couleur, s=25, zorder=5)
        ax.annotate(argent(valeur), (t, valeur), xytext=(-6, 10),
                    textcoords="offset points", ha="right", color=TEXTE, fontsize=9)
        ax.margins(y=0.17)


    def verifier(*valeurs):

        if not all(math.isfinite(v) for v in valeurs):
            raise ValueError(tr('Résultat hors limites.', 'Result out of range.'))

    def style(ax):

        ax.clear()
        theme.style_graphique(ax)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, pos: nombre(v, 0) if abs(v) >= 1 and v == round(v) else (nombre(v, 2) if abs(v) >= 0.01 or v == 0 else f"{v:.2e}")))

    def legende(ax):

        ax.legend(
            facecolor=CARTE,
            labelcolor=TEXTE
        )

    # ==============================
    # INTERETS SIMPLES
    # ==============================

    def interets_simples(valeurs, ax):

        C0, taux, t = valeurs
        r = taux / 100

        if C0 <= 0 or t < 0 or 1 + r * t < 0:
            raise ValueError

        Cf = C0 * (1 + r * t)
        gain = Cf - C0

        verifier(Cf, gain)

        temps = np.linspace(0, t, 500)

        capital = C0 * (1 + r * temps)

        ax.plot(
            temps,
            capital,
            color=VERT if gain >= 0 else ROUGE,
            linewidth=2,
            label=tr('Capital', 'Capital')
        )

        ax.axhline(
            C0,
            color=BLEU,
            linestyle="--",
            label=tr('Capital initial', 'Initial capital')
        )

        ax.set_title(tr('Évolution - Intérêts simples', 'Growth - Simple interest'))
        ax.set_xlabel(tr('Temps (années)', 'Time (years)'))
        ax.set_ylabel(tr('Capital (DH)', 'Capital (DH)'))

        legende(ax)

        point_final(ax, t, Cf, VERT if gain >= 0 else ROUGE)
        return bilan([
            ligne("Capital initial", "Initial capital", argent(C0)),
            ligne("Capital final", "Final capital", argent(Cf)),
            ligne("Gain ou perte", "Gain or loss", argent(gain)),
            ligne("Rendement total", "Total return", pourcentage(gain / C0 * 100))
        ], gain, "Cf = C0 × (1 + r × t)\nG = Cf - C0", tr("Les intérêts sont calculés uniquement sur le capital initial. r est le taux annuel décimal.", "Interest is calculated only on initial capital. r is the annual rate as a decimal."))

    # ==============================
    # INTERETS COMPOSES
    # ==============================

    def interets_composes(valeurs, ax):

        C0, taux, t = valeurs

        r = taux / 100

        if C0 <= 0 or r <= -1 or t < 0:
            raise ValueError

        Cf = C0 * (1 + r)**t

        gain = Cf - C0

        rentabilite = gain / C0 * 100

        verifier(Cf, gain, rentabilite)

        temps = np.linspace(0, t, 500)

        capital = C0 * (1 + r)**temps

        simple = C0 * (1 + r * temps)

        ax.plot(
            temps,
            capital,
            color=VERT if gain >= 0 else ROUGE,
            linewidth=2.5,
            label=tr('Intérêts composés', 'Compound interest')
        )

        ax.plot(
            temps,
            simple,
            color=BLEU,
            linestyle="--",
            label=tr('Intérêts simples (théoriques)', 'Simple interest (theoretical)')
        )

        ax.set_title(tr('Comparaison des intérêts', 'Interest comparison'))
        ax.set_xlabel(tr('Temps (années)', 'Time (years)'))
        ax.set_ylabel(tr('Capital (DH)', 'Capital (DH)'))

        legende(ax)

        point_final(ax, t, Cf, VERT if gain >= 0 else ROUGE)
        return bilan([
            ligne("Capital initial", "Initial capital", argent(C0)),
            ligne("Capital final", "Final capital", argent(Cf)),
            ligne("Gain ou perte", "Gain or loss", argent(gain)),
            ligne("Rentabilité", "Return", pourcentage(rentabilite)),
            ligne("Capital simple théorique", "Theoretical simple capital", argent(float(simple[-1])))
        ], gain, "Cf = C0 × (1 + r)^t\nG = Cf - C0", tr("Les intérêts sont réinvestis. La comparaison simple est théorique et peut devenir négative.", "Interest is reinvested. The simple-interest comparison is theoretical and may become negative."))

    # ==============================
    # VERSEMENTS MENSUELS
    # ==============================

    def versements_mensuels(valeurs, ax):

        C0, versement, taux, duree = valeurs

        r = taux / 100

        if C0 < 0 or versement < 0 or r <= -1:
            raise ValueError

        if duree <= 0 or duree > 100:
            raise ValueError

        mois = round(duree * 12)

        if mois < 1 or not math.isclose(
            duree * 12, mois,
            rel_tol=0,
            abs_tol=1e-8
        ):
            raise ValueError

        taux_mensuel = math.expm1(
            math.log1p(r) / 12
        )

        capital = C0

        historique = [C0]

        for i in range(mois):

            capital *= 1 + taux_mensuel

            capital += versement

            verifier(capital)

            historique.append(capital)

        total_verse = C0 + versement * mois

        gain = capital - total_verse

        verifier(total_verse, gain)

        temps = np.arange(mois + 1) / 12

        sommes = (
            C0 + versement * np.arange(mois + 1)
        )

        ax.plot(
            temps,
            historique,
            color=VERT if gain >= 0 else ROUGE,
            linewidth=2.5,
            label=tr('Capital simulé', 'Simulated capital')
        )

        ax.plot(
            temps,
            sommes,
            color=BLEU,
            linestyle="--",
            label=tr('Sommes versées', 'Total contributions')
        )

        ax.fill_between(
            temps,
            historique,
            sommes,
            where=np.asarray(historique) >= sommes,
            color=VERT,
            alpha=0.15
        )

        ax.fill_between(
            temps,
            historique,
            sommes,
            where=np.asarray(historique) < sommes,
            color=ROUGE,
            alpha=0.15
        )

        ax.set_title(tr('Simulation avec versements mensuels', 'Monthly contribution simulation'))
        ax.set_xlabel(tr('Temps (années)', 'Time (years)'))
        ax.set_ylabel(tr('Capital (DH)', 'Capital (DH)'))

        legende(ax)

        point_final(ax, duree, capital, VERT if gain >= 0 else ROUGE)
        return bilan([
            ligne("Capital final", "Final capital", argent(capital)),
            ligne("Capital initial", "Initial capital", argent(C0)),
            ligne("Versements mensuels cumulés", "Cumulative monthly contributions", argent(versement * mois)),
            ligne("Total versé", "Total contributed", argent(total_verse)),
            ligne("Gain ou perte", "Gain or loss", argent(gain)),
            ligne("Nombre de versements", "Number of contributions", str(mois)),
            ligne("Taux mensuel", "Monthly rate", pourcentage(taux_mensuel * 100, 4))
        ], gain, "rm = (1 + r)^(1/12) - 1\nC(k+1) = C(k) × (1 + rm) + V", tr("Taux annuel effectif constant. Versements en fin de mois. V est le versement mensuel.", "Constant effective annual rate. End-of-month contributions. V is the monthly contribution."))

    # ==============================
    # RENTABILITE
    # ==============================

    def rentabilite(valeurs, ax):

        C0, Cf = valeurs

        if C0 <= 0 or Cf < 0:
            raise ValueError

        gain = Cf - C0

        rendement = gain / C0 * 100

        verifier(gain, rendement)

        couleur = VERT if gain >= 0 else ROUGE

        barres = ax.bar(
            [tr('Capital investi', 'Invested capital'), tr('Valeur finale', 'Final value')],
            [C0, Cf],
            color=[BLEU, couleur],
            width=0.5
        )

        ax.bar_label(
            barres,
            labels=[argent(C0), argent(Cf)],
            color=TEXTE,
            padding=5
        )

        verifier(max(C0, Cf) * 1.25)
        ax.set_ylim(
            0,
            max(C0, Cf) * 1.25
        )

        ax.set_title(tr('Analyse de la rentabilité', 'Return analysis'))
        ax.set_ylabel(tr('Capital (DH)', 'Capital (DH)'))

        return bilan([
            ligne("Capital investi", "Invested capital", argent(C0)),
            ligne("Valeur finale", "Final value", argent(Cf)),
            ligne("Gain ou perte", "Gain or loss", argent(gain)),
            ligne("Rentabilité", "Return", pourcentage(rendement))
        ], gain, "ROI = (Cf - C0) / C0 × 100", tr("Rendement total, non annualisé, sans flux intermédiaires.", "Total return, not annualized, without intermediate cash flows."))

    # ==============================
    # INFLATION
    # ==============================

    def inflation(valeurs, ax):

        capital, taux, t = valeurs

        i = taux / 100

        if capital < 0 or i <= -1 or t < 0:
            raise ValueError

        valeur_reelle = capital / (1 + i)**t

        variation = valeur_reelle - capital

        verifier(valeur_reelle, variation)

        temps = np.linspace(0, t, 500)

        reel = capital / (1 + i)**temps

        ax.plot(
            temps,
            reel,
            color=ACCENT,
            linewidth=2.5,
            label=tr('Pouvoir d’achat réel', 'Real purchasing power')
        )

        ax.axhline(
            capital,
            color=BLEU,
            linestyle="--",
            label=tr('Capital nominal', 'Nominal capital')
        )

        ax.set_title(tr('Effet de l’inflation', 'Effect of inflation'))
        ax.set_xlabel(tr('Temps (années)', 'Time (years)'))
        ax.set_ylabel(tr('Pouvoir d’achat (DH)', 'Purchasing power (DH)'))

        legende(ax)

        point_final(ax, t, valeur_reelle, VERT if variation >= 0 else ROUGE)
        pct = pourcentage(variation / capital * 100) if capital else tr("Non applicable", "Not applicable")
        return bilan([
            ligne("Capital nominal", "Nominal capital", argent(capital)),
            ligne("Pouvoir d’achat réel", "Real purchasing power", argent(valeur_reelle)),
            ligne("Variation", "Change", argent(variation)),
            ligne("Variation du pouvoir d’achat", "Purchasing power change", pct)
        ], variation, "Cr = C0 / (1 + i)^t", tr("Inflation constante, capital nominal inchangé. Le pouvoir d’achat est exprimé en dirhams de départ.", "Constant inflation, unchanged nominal capital. Purchasing power is expressed in initial dirhams."))

    # ==============================
    # CREATION DES INTERFACES
    # ==============================

    def creer_module(nom, champs, fonction):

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

        for titre, valeur in champs:

            tk.Label(
                gauche,
                text=titre,
                bg=CARTE,
                fg=TEXTE,
                font=("Helvetica", 11)
            ).pack(
                anchor="w",
                padx=15,
                pady=(8, 3)
            )

            entree = theme.champ(gauche, largeur=24)

            entree.insert(0, valeur)

            entree.pack(
                padx=15,
                pady=3
            )

            entrees.append(entree)

        figure = Figure(
            figsize=(7, 6),
            dpi=90,
            facecolor=FOND
        )

        ax = figure.add_subplot(111)

        canvas = FigureCanvasTkAgg(
            figure,
            master=droite
        )

        barre = NavigationToolbar2Tk(
            canvas,
            droite,
            pack_toolbar=False
        )

        barre.update()
        barre.configure(bg=FOND)
        for widget in barre.winfo_children():
            try:
                widget.configure(background=FOND, foreground=TEXTE)
            except tk.TclError:
                pass

        barre.pack(
            side="bottom",
            fill="x"
        )

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        panneaux.append((sc, item, gauche, canvas))

        resultats = tk.Label(
            gauche,
            text="",
            bg=CARTE,
            fg=VERT,
            justify="left",
            wraplength=260,
            font=("Helvetica", 11)
        )

        valide = False

        def calculer():
            nonlocal valide
            valide = False

            try:

                valeurs = [
                    float(
                        entree.get().replace(",", ".")
                    )
                    for entree in entrees
                ]

                verifier(*valeurs)

                style(ax)

                with np.errstate(
                    over="raise",
                    divide="raise",
                    invalid="raise"
                ):

                    texte, gain = fonction(valeurs, ax)

                resultats.config(text=texte, fg=VERT if gain > 0 else ROUGE if gain < 0 else TEXTE)

                figure.tight_layout(pad=2)

                barre.update()

                canvas.draw()
                valide = True

            except (
                ValueError,
                OverflowError,
                ZeroDivisionError,
                FloatingPointError
            ):

                resultats.config(
                    text=tr('Saisie invalide.', 'Invalid input.'), fg=ROUGE
                )

                style(ax)
                canvas.draw()

                messagebox.showerror(
                    tr('Erreur', 'Error'),
                    tr('Veuillez saisir des valeurs valides.', 'Please enter valid values.'),
                    parent=fenetre
                )

        def reinitialiser():

            for entree, (_, valeur) in zip(
                entrees, champs
            ):

                entree.delete(0, tk.END)
                entree.insert(0, valeur)

            calculer()

        def exporter():
            if not valide:
                messagebox.showerror(tr("Erreur", "Error"), tr("Calculez un résultat valide avant l’exportation.", "Calculate a valid result before exporting."), parent=fenetre)
                return

            fichier = filedialog.asksaveasfilename(
                parent=fenetre,
                defaultextension=".png",
                initialfile="ScientificLab_Finance.png",
                filetypes=[
                    (tr("Image PNG", "PNG image"), "*.png"),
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
                        tr('Exportation impossible.', 'Export failed.'),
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

        resultats.pack(
            fill="x", anchor="w",
            padx=15,
            pady=10
        )

        calculer()

    # ==============================
    # LANCEMENT DES CINQ MODULES
    # ==============================

    creer_module(
        tr('Intérêts simples', 'Simple interest'),
        [
            (tr('Capital initial (DH)', 'Initial capital (DH)'), "10000"),
            (tr('Taux annuel (%)', 'Annual rate (%)'), "5"),
            (tr('Durée (années)', 'Duration (years)'), "10")
        ],
        interets_simples
    )

    creer_module(
        tr('Intérêts composés', 'Compound interest'),
        [
            (tr('Capital initial (DH)', 'Initial capital (DH)'), "10000"),
            (tr('Taux annuel (%)', 'Annual rate (%)'), "5"),
            (tr('Durée (années)', 'Duration (years)'), "10")
        ],
        interets_composes
    )

    creer_module(
        tr('Versements mensuels', 'Monthly contributions'),
        [
            (tr('Capital initial (DH)', 'Initial capital (DH)'), "10000"),
            (tr('Versement mensuel (DH)', 'Monthly contribution (DH)'), "1000"),
            (tr('Rendement annuel (%)', 'Annual return (%)'), "5"),
            (tr('Durée (années)', 'Duration (years)'), "10")
        ],
        versements_mensuels
    )

    creer_module(
        tr('Rentabilité', 'Return'),
        [
            (tr('Capital investi (DH)', 'Invested capital (DH)'), "10000"),
            (tr('Valeur finale (DH)', 'Final value (DH)'), "12500")
        ],
        rentabilite
    )

    creer_module(
        "Inflation",
        [
            (tr('Capital nominal (DH)', 'Nominal capital (DH)'), "100000"),
            (tr('Inflation annuelle (%)', 'Annual inflation (%)'), "3"),
            (tr('Durée (années)', 'Duration (years)'), "10")
        ],
        inflation
    )

    choisir(0)
