import tkinter as tk
import theme
from tkinter import messagebox, filedialog
from langues import obtenir_langue
import math
import numpy as np

from matplotlib.figure import Figure
from matplotlib.ticker import ScalarFormatter
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# Calcul indépendant de l'interface, pour faciliter les tests.
LN2 = math.log(2)
EXPOSANTS = str.maketrans("-+0123456789", "⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹")


def calculer_decroissance(N0, demi_vie, t):
    if not all(math.isfinite(v) for v in (N0, demi_vie, t)):
        raise ValueError("Non-finite input")
    if N0 <= 0 or demi_vie <= 0 or t < 0:
        raise ValueError("Invalid physical input")
    constante = LN2 / demi_vie
    duree = max(t, 5 * demi_vie)
    A0 = constante * N0
    if not all(math.isfinite(v) for v in (constante, duree, A0)) or A0 == 0:
        raise ValueError("Outside numerical range")
    u = constante * t
    fraction = math.exp(-u)
    fraction_d = -math.expm1(-u)
    # expm1 évite la perte de précision pour les durées très courtes.
    N = N0 * fraction
    Nd = N0 * fraction_d
    A = A0 * fraction
    # Récupérer les produits représentables même si exp(-u) est sous-flux.
    if fraction == 0 and math.isfinite(u):
        N = math.exp(math.log(N0) - u)
        A = math.exp(math.log(A0) - u)
    return constante, duree, A0, N, Nd, A, fraction, fraction_d


def nombre_scientifique(v, anglais=False, chiffres=7):
    if v == 0:
        return "0"
    if abs(v) >= 1e6 or abs(v) < 1e-3:
        m, e = format(v, f".{chiffres-1}e").split("e")
        m = m.rstrip("0").rstrip(".")
        if not anglais:
            m = m.replace(".", ",")
        return m + " × 10" + str(int(e)).translate(EXPOSANTS)
    texte = format(v, f".{chiffres}g")
    if "e" in texte:
        texte = format(v, f".{max(0, chiffres-1-int(math.floor(math.log10(abs(v)))))}f")
    return texte if anglais else texte.replace(".", ",")


def pourcentages(f, d, t, anglais=False):
    def local(s):
        return s if anglais else s.replace(".", ",")
    if t == 0:
        return local("100.00") + " %", local("0.00") + " %"
    # Afficher suffisamment de décimales près de 0 et 100.
    petit = min(f, d) * 100
    if petit == 0:
        bas = "≈ 0 %"
        haut = "≈ 100 %"
    elif petit < 1e-10:
        bas = nombre_scientifique(petit, anglais) + " %"
        haut = "≈ 100 %"
    elif petit < 0.01:
        n = max(2, min(12, 6-int(math.floor(math.log10(petit)))-1))
        bas = local(f"{petit:.{n}f}") + " %"
        # Decimal empêche l'arrondi binaire de masquer le complément.
        from decimal import Decimal
        haut = local(f"{Decimal(100)-Decimal(str(petit)):.{n}f}") + " %"
    else:
        bas = local(f"{petit:.2f}") + " %"
        haut = local(f"{100-petit:.2f}") + " %"
    return (bas, haut) if f <= d else (haut, bas)


def ouvrir_radioactivite(parent):

    anglais = obtenir_langue() == "EN"

    def tr(fr, en):
        return en if anglais else fr

    FOND = theme.FOND
    CARTE = theme.CARTE
    TEXTE = theme.TEXTE
    SECONDAIRE = theme.SECONDAIRE
    ACCENT = theme.COULEURS['radioactivite']

    fenetre = tk.Toplevel(parent)
    fenetre.title(tr('ScientificLab - Radioactivité', 'ScientificLab - Radioactivity'))
    fenetre.geometry("1050x700")
    fenetre.minsize(850, 600)
    fenetre.configure(bg=FOND)
    theme.configurer_style(fenetre)

    # En-tete

    theme.entete(fenetre, tr('PHYSIQUE NUCLÉAIRE', 'NUCLEAR PHYSICS'), tr('Simulateur de décroissance radioactive', 'Radioactive decay simulator'), ACCENT).pack(fill="x", padx=24, pady=(12, 8))

    theme.bouton(fenetre, tr('Retour au menu principal', 'Back to main menu'), fenetre.destroy, ACCENT, principal=tr('Retour au menu principal', 'Back to main menu') in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(side="bottom", pady=10)

    # Organisation de la fenetre

    contenu = tk.Frame(fenetre, bg=FOND)
    contenu.pack(fill="both", expand=True, padx=20, pady=10)

    gauche = tk.Frame(contenu, bg=CARTE, width=300)
    gauche.pack(side="left", fill="y", padx=(0, 15))

    droite = tk.Frame(contenu, bg=CARTE)
    droite.pack(side="right", fill="both", expand=True)

    # Champs de saisie

    def creer_champ(titre, valeur):

        tk.Label(
            gauche,
            text=titre,
            fg=TEXTE,
            bg=CARTE,
            font=("Helvetica", 11)
        ).pack(anchor="w", padx=15, pady=(12, 4))

        champ = theme.champ(gauche, largeur=24)

        champ.insert(0, valeur)
        champ.pack(padx=15, pady=3)

        return champ

    champ_N0 = creer_champ(
        tr('Nombre initial de noyaux', 'Initial number of nuclei'), "1000"
    )

    champ_demi = creer_champ(
        tr('Demi-vie en secondes', 'Half-life in seconds'), "10"
    )

    champ_t = creer_champ(
        tr('Temps écoulé en secondes', 'Elapsed time in seconds'), "20"
    )

    # Zone de resultats

    cadre_resultats = tk.Frame(gauche, bg=CARTE)
    barre = tk.Scrollbar(cadre_resultats, orient="vertical")
    resultats = tk.Text(cadre_resultats, width=30, height=8,
                        wrap="word", font=("Helvetica", 11),
                        fg="#4ADE80", bg=CARTE, relief="flat",
                        padx=5, pady=5, yscrollcommand=barre.set)
    barre.config(command=resultats.yview)
    barre.pack(side="right", fill="y")
    resultats.pack(side="left", fill="both", expand=True)
    resultats.config(state="disabled")

    def afficher(texte):
        resultats.config(state="normal")
        resultats.delete("1.0", tk.END)
        resultats.insert("1.0", texte)
        resultats.config(state="disabled")
        resultats.yview_moveto(0)

    def fmt(v, chiffres=7):
        return nombre_scientifique(v, anglais, chiffres)

    # Creation des graphiques

    figure = Figure(
        figsize=(7, 6),
        dpi=90,
        facecolor=FOND
    )

    ax1 = figure.add_subplot(211)
    ax2 = figure.add_subplot(212)

    canvas = FigureCanvasTkAgg(
        figure,
        master=droite
    )

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    # Fonction de calcul

    def calculer():

        try:

            N0 = float(champ_N0.get())
            demi_vie = float(champ_demi.get())
            t = float(champ_t.get())

            constante, duree, A0, N, Nd, A, f, d = calculer_decroissance(N0, demi_vie, t)
            restant, decaye = pourcentages(f, d, t, anglais)
            texte = (
                tr("Constante radioactive λ", "Decay constant λ") + f": {fmt(constante)} s⁻¹\n\n"
                + tr("Noyaux restants (moyenne)", "Remaining nuclei (mean)") + f": {fmt(N)}\n\n"
                + tr("Noyaux désintégrés (moyenne)", "Decayed nuclei (mean)") + f": {fmt(Nd, 12)}\n\n"
                + tr("Activité initiale", "Initial activity") + f": {fmt(A0)} Bq\n\n"
                + tr("Activité finale", "Final activity") + f": {fmt(A)} Bq\n\n"
                + tr("Restants", "Remaining") + f": {restant}\n"
                + tr("Désintégrés", "Decayed") + f": {decaye}\n\n"
                + tr("Modèle statistique : les nombres calculés sont des valeurs moyennes théoriques.",
                     "Statistical model: calculated counts are theoretical mean values.")
                + "\n\n" + tr("Formules utilisées", "Formulas used") + ":\n"
                + "λ = ln(2) / t½\nN(t) = N₀ · exp(−λt)\n"
                + "N_d(t) = N₀ − N(t)\nA(t) = λ · N(t)"
            )
            if t > 0 and (f == 0 or d == 0 or N == 0 or A == 0 or Nd == 0):
                texte += "\n\n" + tr("Certaines valeurs sont trop petites pour la précision numérique disponible.",
                                            "Some values are below available numerical precision.")
            afficher(texte)

            # Échantillonnage renforcé près de l'origine pour les temps longs.
            temps = np.unique(np.concatenate((np.linspace(0, duree, 500),
                np.linspace(0, min(duree, 20 * demi_vie), 500), [t, demi_vie])))
            with np.errstate(over="ignore", under="ignore"):
                u = constante * temps
                noyaux = N0 * np.exp(-u)
                desintegres = -N0 * np.expm1(-u)
                activite = A0 * np.exp(-u)
                masque = (np.exp(-u) == 0)
                noyaux[masque] = np.exp(math.log(N0) - u[masque])
                activite[masque] = np.exp(math.log(A0) - u[masque])

            # Nettoyage des anciens graphiques

            ax1.clear()
            ax2.clear()

            # Style sombre

            for ax in (ax1, ax2):
                theme.style_graphique(ax)
                for axe in (ax.xaxis, ax.yaxis):
                    formateur = ScalarFormatter(useMathText=True)
                    formateur.set_powerlimits((-3, 5))
                    axe.set_major_formatter(formateur)
                    axe.get_offset_text().set_color(TEXTE)

            # Graphique des noyaux

            ax1.plot(
                temps,
                noyaux,
                color="#60A5FA",
                label=tr('Noyaux restants', 'Remaining nuclei')
            )

            ax1.plot(
                temps,
                desintegres,
                color="#F87171",
                label=tr('Noyaux désintégrés', 'Decayed nuclei')
            )

            ax1.axvline(
                demi_vie,
                color="#94A3B8",
                linestyle="--",
                label=tr('Demi-vie', 'Half-life')
            )

            ax1.scatter(t, N, color="#60A5FA")
            ax1.scatter(t, Nd, color="#F87171")

            ax1.set_title(tr('Évolution des noyaux', 'Number of nuclei over time'))
            ax1.set_xlabel(tr('Temps (s)', 'Time (s)'))
            ax1.set_ylabel(tr('Nombre moyen de noyaux', 'Mean number of nuclei'))

            ax1.legend(
                facecolor=CARTE,
                labelcolor=TEXTE
            )

            # Graphique de l'activite

            ax2.plot(
                temps,
                activite,
                color="#4ADE80",
                label=tr('Activité radioactive', 'Radioactive activity')
            )

            ax2.scatter(t, A, color="#4ADE80")

            ax2.set_title(tr('Évolution de l’activité', 'Activity over time'))
            ax2.set_xlabel(tr('Temps (s)', 'Time (s)'))
            ax2.set_ylabel(tr('Activité (Bq)', 'Activity (Bq)'))

            ax2.legend(
                facecolor=CARTE,
                labelcolor=TEXTE
            )

            figure.tight_layout(pad=2)

            canvas.draw()

        except (ValueError, OverflowError):

            messagebox.showerror(
                tr('Erreur', 'Error'),
                tr('Veuillez saisir des valeurs physiques valides.', 'Please enter valid physical values.'),
                parent=fenetre
            )

    # Fonction de reinitialisation

    def reinitialiser():

        for champ, valeur in [
            (champ_N0, "1000"),
            (champ_demi, "10"),
            (champ_t, "20")
        ]:

            champ.delete(0, tk.END)
            champ.insert(0, valeur)

        calculer()

    # Fonction d'exportation

    def exporter():

        fichier = filedialog.asksaveasfilename(
            parent=fenetre,
            defaultextension=".png",
            initialfile="ScientificLab_Radioactivite.png",
            filetypes=[
                (tr('Image PNG', 'PNG image'), "*.png"),
                (tr('Document PDF', 'PDF document'), "*.pdf")
            ]
        )

        if fichier:
            try:

                figure.savefig(
                    fichier,
                    dpi=300,
                    facecolor=figure.get_facecolor()
                )

                messagebox.showinfo(
                    tr('Exportation', 'Export'),
                    tr('Graphique enregistré avec succès.', 'Graph saved successfully.'),
                    parent=fenetre
                )

            except (OSError, ValueError):

                messagebox.showerror(
                    tr('Erreur', 'Error'),
                    tr('Impossible d’enregistrer le graphique.', 'Unable to save the graph.'),
                    parent=fenetre
                )

    # Boutons

    theme.bouton(gauche, tr('Calculer', 'Calculate'), calculer, ACCENT, principal=tr('Calculer', 'Calculate') in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=(15, 5))

    theme.bouton(gauche, tr('Réinitialiser', 'Reset'), reinitialiser, ACCENT, principal=tr('Réinitialiser', 'Reset') in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=5)

    theme.bouton(gauche, tr('Exporter le graphique', 'Export graph'), exporter, ACCENT, principal=tr('Exporter le graphique', 'Export graph') in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=5)

    cadre_resultats.pack(fill="both", expand=True, padx=12, pady=10)


    calculer()
