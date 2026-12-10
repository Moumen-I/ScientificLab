import tkinter as tk
import theme
from tkinter import messagebox, filedialog

from langues import obtenir_langue

from moteur_math import lire_expression as lire_expression_securisee
import math
import re
import sympy as sp
import numpy as np

from sympy.calculus.util import continuous_domain
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk


def ouvrir_mathematiques(parent):

    # La langue est fixee a l'ouverture du module.
    anglais = obtenir_langue() == "EN"

    def tr(fr, en):
        return en if anglais else fr


    FOND = theme.FOND
    CARTE = theme.CARTE
    TEXTE = theme.TEXTE
    SECONDAIRE = theme.SECONDAIRE
    ACCENT = theme.COULEURS['mathematiques']

    x = sp.Symbol("x", real=True)

    fenetre = tk.Toplevel(parent)
    fenetre.title(tr("ScientificLab - Mathématiques", "ScientificLab - Mathematics"))
    fenetre.geometry("1100x740")
    fenetre.minsize(900, 650)
    fenetre.configure(bg=FOND)
    theme.configurer_style(fenetre)

    # En-tete

    theme.entete(fenetre, tr("MATHÉMATIQUES", "MATHEMATICS"), tr("Analyseur de fonctions mathématiques", "Mathematical function analyzer"), ACCENT).pack(fill="x", padx=24, pady=(12, 8))

    theme.bouton(fenetre, tr("Retour au menu principal", "Back to main menu"), fenetre.destroy, ACCENT, principal=tr("Retour au menu principal", "Back to main menu") in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(side="bottom", pady=10)

    contenu = tk.Frame(fenetre, bg=FOND)

    contenu.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    gauche = tk.Frame(contenu, bg=CARTE)

    gauche.pack(
        side="left",
        fill="y",
        padx=(0, 15)
    )

    droite = tk.Frame(contenu, bg=CARTE)

    droite.pack(
        side="right",
        fill="both",
        expand=True
    )

    # Champs de saisie

    def champ(titre, valeur):

        tk.Label(
            gauche,
            text=titre,
            fg=TEXTE,
            bg=CARTE,
            font=("Helvetica", 11)
        ).pack(
            anchor="w",
            padx=15,
            pady=(8, 3)
        )

        entree = theme.champ(gauche, largeur=28)

        entree.insert(0, valeur)
        entree.pack(padx=15, pady=2)

        return entree

    entree_f = champ(
        tr("Fonction f(x)", "Function f(x)"), "x**3-3*x+2"
    )

    entree_x0 = champ(
        tr("Point de tangence x0", "Tangent point x0"), "0"
    )

    entree_min = champ(
        tr("Valeur minimale de x", "Minimum x"), "-3"
    )

    entree_max = champ(
        tr("Valeur maximale de x", "Maximum x"), "3"
    )

    # Bornes verticales facultatives, compactes pour préserver les résultats.
    cadre_y = tk.Frame(gauche, bg=CARTE)
    cadre_y.pack(fill="x", padx=15, pady=(6, 2))
    tk.Label(cadre_y, text=tr("Ymin / Ymax (vide = auto)", "Ymin / Ymax (blank = auto)"),
             bg=CARTE, fg=TEXTE, font=("Helvetica", 10)).pack(anchor="w")
    ligne_y = tk.Frame(cadre_y, bg=CARTE)
    ligne_y.pack(fill="x")
    entree_ymin = theme.champ(ligne_y, largeur=12)
    entree_ymax = theme.champ(ligne_y, largeur=12)
    entree_ymin.pack(side="left", expand=True, fill="x", padx=(0, 4))
    entree_ymax.pack(side="left", expand=True, fill="x", padx=(4, 0))

    afficher_derivee = tk.BooleanVar(
        value=True
    )

    afficher_tangente = tk.BooleanVar(
        value=True
    )

    # Lecture securisee des expressions

    def lire_expression(texte):
        return lire_expression_securisee(texte, x, anglais)

    # Creation du graphique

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

    class BarreOutils(NavigationToolbar2Tk):
        toolitems = tuple(
            (nom, aide, image, commande) if nom is None or anglais else
            (nom, {
                "Home": "Vue initiale",
                "Back": "Vue précédente",
                "Forward": "Vue suivante",
                "Pan": "Déplacer le graphique",
                "Zoom": "Zoom rectangulaire",
                "Subplots": "Configurer les marges",
                "Save": "Enregistrer le graphique"
            }.get(nom, aide), image, commande)
            for nom, aide, image, commande in NavigationToolbar2Tk.toolitems
        )

    barre_outils = BarreOutils(
        canvas,
        droite,
        pack_toolbar=False
    )

    barre_outils.update()

    barre_outils.pack(
        side="bottom",
        fill="x"
    )

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    # Zone de resultats

    cadre_resultats = tk.Frame(gauche, bg=CARTE)
    defilement = tk.Scrollbar(cadre_resultats, orient="vertical")
    resultats = tk.Text(
        cadre_resultats,
        width=34,
        height=13,
        bg=CARTE,
        fg="#4ADE80",
        font=("Helvetica", 11),
        wrap="word",
        relief="flat",
        yscrollcommand=defilement.set
    )
    defilement.config(command=resultats.yview)
    defilement.pack(side="right", fill="y")
    resultats.pack(side="left", fill="both", expand=True)

    def afficher_resultats(texte):

        resultats.config(state="normal")
        resultats.delete("1.0", tk.END)
        resultats.insert(tk.END, texte)
        resultats.config(state="disabled")
        resultats.yview_moveto(0)

    # Style du graphique

    def style_graphique():

        theme.style_graphique(ax)

    # Analyse réelle : les expressions symboliques ne suffisent pas à
    # déterminer les domaines, les limites et les dérivées classiques.
    def notation(obj):
        if obj == sp.S.Reals:
            return "ℝ"
        if obj == sp.S.EmptySet:
            return "∅"
        if obj == sp.S.Integers:
            return "ℤ"
        if obj == sp.oo:
            return "+∞"
        if obj == -sp.oo:
            return "−∞"
        if isinstance(obj, sp.Interval):
            return (("]" if obj.left_open else "[") + notation(obj.start)
                    + " ; " + notation(obj.end) + ("[" if obj.right_open else "]"))
        if isinstance(obj, sp.Union):
            return " ∪ ".join(notation(a) for a in obj.args)
        if isinstance(obj, sp.Complement):
            return notation(obj.args[0]) + " ∖ (" + notation(obj.args[1]) + ")"
        if isinstance(obj, sp.FiniteSet):
            return "{" + "; ".join(notation(a) for a in obj) + "}"
        if isinstance(obj, sp.ImageSet) and obj.base_set == sp.S.Integers:
            k = sp.Symbol("k", integer=True)
            return "{" + notation(obj.lamda(k)) + " : k ∈ ℤ}"
        texte = str(obj)
        texte = re.sub(r"\*\*(-?\d+)(?![\d.])", lambda m: m[1].translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")), texte)
        texte = re.sub(r"\bpi\b", "π", texte)
        return texte.replace("log(", "ln(").replace("sqrt(", "√(").replace("**", "^").replace("*", "·")

    def points_discrets(ensemble, a, b):
        """Énumère les ensembles finis ou périodiques affines sur [a,b]."""
        if ensemble == sp.S.EmptySet:
            return []
        if isinstance(ensemble, sp.FiniteSet):
            return [p for p in ensemble if p.is_real is True and a <= float(p) <= b]
        if isinstance(ensemble, sp.Union):
            return list(set(p for e in ensemble.args for p in points_discrets(e, a, b)))
        if isinstance(ensemble, sp.ImageSet) and ensemble.base_set == sp.S.Integers:
            n = ensemble.lamda.variables[0]
            expr = ensemble.lamda.expr
            pas = sp.diff(expr, n)
            origine = expr.subs(n, 0)
            if pas.has(n) or pas.is_real is not True or pas == 0:
                raise NotImplementedError
            p, o = float(pas), float(origine)
            bas, haut = sorted(((a-o)/p, (b-o)/p))
            premier, dernier = math.ceil(bas-1e-12), math.floor(haut+1e-12)
            if dernier-premier > 200:
                raise ValueError(tr("Trop de branches : réduisez l’intervalle.", "Too many branches: narrow the interval."))
            return [expr.subs(n, i) for i in range(premier, dernier+1) if a <= float(expr.subs(n,i)) <= b]
        raise NotImplementedError

    def borner(domaine, a, b):
        if isinstance(domaine, sp.Complement):
            base, exclus = domaine.args
            return borner(base, a, b) - sp.FiniteSet(*points_discrets(exclus, a, b))
        if isinstance(domaine, sp.Union):
            return sp.Union(*(borner(d, a, b) for d in domaine.args))
        if isinstance(domaine, sp.Intersection):
            return sp.Intersection(*(borner(d, a, b) for d in domaine.args))
        return domaine.intersect(sp.Interval(a, b))

    def morceaux(zone):
        if zone == sp.S.EmptySet:
            return []
        if isinstance(zone, (sp.Interval, sp.FiniteSet)):
            return [zone]
        if isinstance(zone, sp.Union):
            return [m for z in zone.args for m in morceaux(z)]
        raise NotImplementedError

    def vers_infini(domaine, sens):
        # Un ensemble discret affine retiré d'un intervalle ne supprime
        # pas son caractère non borné.
        if isinstance(domaine, sp.Complement):
            try:
                points_discrets(domaine.args[1], -1, 1)
                return vers_infini(domaine.args[0], sens)
            except (NotImplementedError, ValueError):
                return None
        if isinstance(domaine, sp.Union):
            valeurs = [vers_infini(d, sens) for d in domaine.args]
            return True if True in valeurs else None if None in valeurs else False
        try:
            return (domaine.sup == sp.oo) if sens > 0 else (domaine.inf == -sp.oo)
        except (NotImplementedError, AttributeError):
            return None

    def limite_texte(expr, point, direction=None):
        try:
            val = sp.limit(expr, x, point, **({"dir": direction} if direction else {}))
            if isinstance(val, sp.AccumBounds):
                return tr("N’existe pas (oscillations)", "Does not exist (oscillations)") if val.min != val.max else notation(val.min)
            if val in (sp.oo, -sp.oo) or (val.is_real is True and val.is_finite is True):
                return notation(val)
            return tr("Non déterminée dans ℝ", "Not determined in ℝ")
        except (NotImplementedError, ValueError, TypeError):
            return tr("Non déterminée", "Not determined")

    def limite_inf(expr, domaine, sens):
        possible = vers_infini(domaine, sens)
        if possible is False:
            return tr("Non applicable (hors domaine)", "Not applicable (outside domain)")
        if possible is None:
            return tr("Domaine non vérifié", "Domain not verified")
        return limite_texte(expr, sp.oo if sens > 0 else -sp.oo)

    def domaine_derivee(expr, domaine):
        # sign(g) a une discontinuité possible aux zéros de g.
        # Exclusion prudente : les cas symboliques indécidables sont signalés.
        signes = expr.atoms(sp.sign)
        base = expr.xreplace({a: sp.S.One for a in signes})
        d = continuous_domain(base, x, sp.S.Reals).intersect(domaine)
        for signe in signes:
            arg = signe.args[0]
            d = d.intersect(continuous_domain(arg, x, sp.S.Reals))
            d = d - sp.solveset(arg, x, domain=sp.S.Reals)
        return d

    def tracer(expr, domaine, xmin, xmax, couleur, nom, style="-"):
        zone = borner(domaine, xmin, xmax)
        fonction = sp.lambdify(x, expr, "numpy")
        trace = False
        for intervalle in morceaux(zone):
            if isinstance(intervalle, sp.FiniteSet):
                for p in intervalle:
                    val = expr.subs(x, p)
                    if val.is_real is True and val.is_finite is True:
                        ax.scatter(float(p), float(val), color=couleur, label=nom if not trace else "_nolegend_")
                        trace = True
                continue
            debut, fin = float(intervalle.start), float(intervalle.end)
            if intervalle.left_open:
                debut = np.nextafter(debut, fin)
            if intervalle.right_open:
                fin = np.nextafter(fin, debut)
            if debut >= fin:
                continue
            valeurs_x = np.linspace(debut, fin, 1500)
            with np.errstate(all="ignore"):
                valeurs_y = np.asarray(fonction(valeurs_x), dtype=complex)
                valeurs_y = np.broadcast_to(valeurs_y, valeurs_x.shape)
            invalides = (np.abs(valeurs_y.imag) > 1e-10) | ~np.isfinite(valeurs_y)
            y = valeurs_y.real.copy()
            y[invalides] = np.nan
            if not np.any(np.isfinite(y)):
                continue
            ligne, = ax.plot(valeurs_x, y, color=couleur, linestyle=style,
                             linewidth=1.8, label=nom if not trace else "_nolegend_")
            ligne._sl_donnees = True
            trace = True
        return trace

    def bornes_visibles(domaine, xmin, xmax):
        zone = borner(domaine, xmin, xmax)
        limites = {}
        for intervalle in morceaux(zone):
            if not isinstance(intervalle, sp.Interval):
                continue
            for p, direction in ((intervalle.start, "+"), (intervalle.end, "-")):
                # Les limites à l’intérieur de la fenêtre sont de vraies
                # bornes; ne pas confondre avec les bords de l’écran.
                if xmin < float(p) < xmax:
                    limites.setdefault(p, set()).add(direction)
        return limites

    def trous(expr, domaine, bornes, couleur):
        for p, directions in bornes.items():
            if domaine.contains(p) != sp.S.false or directions != {"+", "-"}:
                continue
            g = sp.limit(expr, x, p, dir="-")
            d = sp.limit(expr, x, p, dir="+")
            if g == d and g.is_real is True and g.is_finite is True:
                ax.scatter(float(p), float(g), s=45, facecolors=CARTE,
                           edgecolors=couleur, linewidths=1.8, zorder=8)

    def calculer():
        try:
            expression = entree_f.get()
            f_originale = lire_expression(expression)
            domaine = continuous_domain(f_originale, x, sp.S.Reals)
            f = sp.simplify(f_originale)
            tan_simple = f_originale == sp.tan(x)
            if tan_simple:
                k = sp.Dummy("k", integer=True)
                domaine = sp.Complement(sp.S.Reals, sp.ImageSet(sp.Lambda(k, sp.pi/2 + k*sp.pi), sp.S.Integers))
            if domaine == sp.S.EmptySet or (not f.has(x) and (f.is_real is not True or f.is_finite is not True)):
                raise ValueError(tr("L’expression n’a pas de domaine réel.", "The expression has no real domain."))
            x0, xmin, xmax = (float(e.get().replace(",", ".")) for e in (entree_x0, entree_min, entree_max))
            if not all(math.isfinite(v) for v in (x0, xmin, xmax)):
                raise ValueError(tr("Valeurs non finies.", "Non-finite values."))
            if xmin >= xmax or not math.isfinite(xmax-xmin):
                raise ValueError(tr("Intervalle invalide.", "Invalid interval."))
            texte_ymin, texte_ymax = (e.get().strip().replace(",", ".") for e in (entree_ymin, entree_ymax))
            bornes_y = None
            if texte_ymin or texte_ymax:
                if not texte_ymin or not texte_ymax:
                    raise ValueError(tr("Renseigne les deux bornes Y ou laisse-les vides.", "Enter both Y bounds or leave both blank."))
                bornes_y = (float(texte_ymin), float(texte_ymax))
                if not all(math.isfinite(v) for v in bornes_y) or bornes_y[0] >= bornes_y[1] or not math.isfinite(bornes_y[1]-bornes_y[0]):
                    raise ValueError(tr("Bornes verticales invalides.", "Invalid vertical bounds."))
            derivee = sp.diff(f, x)
            domaine_d = domaine if tan_simple else domaine_derivee(derivee, domaine)
            # Les distributions de Dirac ne sont pas des dérivées classiques.
            derivee2 = sp.diff(derivee, x)
            for delta in derivee2.atoms(sp.DiracDelta):
                zeros = sp.solveset(delta.args[0], x, domain=sp.S.Reals)
                if zeros.intersect(domaine_d) == sp.S.EmptySet:
                    derivee2 = derivee2.xreplace({delta: sp.S.Zero})
            domaine_d2 = domaine if tan_simple else (None if derivee2.has(sp.DiracDelta) else domaine_derivee(derivee2, domaine_d))
            racines = sp.solveset(f, x, domain=domaine) if not tan_simple else None
            critiques = sp.solveset(derivee, x, domain=domaine_d) if not tan_simple else sp.S.EmptySet
            if (f == sp.sin(x) and domaine == sp.S.Reals) or tan_simple:
                racines_txt = "x = kπ, k ∈ ℤ"
            else:
                racines_txt = notation(racines)
            if f == sp.sin(x) and domaine == sp.S.Reals:
                critiques_txt = "x = π/2 + kπ, k ∈ ℤ"
            else:
                critiques_txt = notation(critiques)
            derivee_txt = notation(derivee)
            if f == sp.Abs(x):
                derivee_txt = tr("−1 si x < 0 ; 1 si x > 0", "−1 if x < 0; 1 if x > 0")
            texte = (
                f"{tr('Fonction', 'Function')} : {notation(f)}\n\n"
                f"{tr('Domaine', 'Domain')} : {notation(domaine)}\n\n"
                f"{tr('Domaine de dérivabilité (calculé)', 'Differentiability domain (computed)')} : {notation(domaine_d)}\n\n"
                f"{tr('Dérivée', 'Derivative')} : {derivee_txt}\n\n"
                f"{tr('Dérivée seconde', 'Second derivative')} : {notation(derivee2) if domaine_d2 is not None else tr('Non déterminée classiquement', 'Not determined classically')}\n"
                + (f"{tr('Domaine de f″', 'Domain of f″')} : {notation(domaine_d2)}\n\n" if domaine_d2 is not None else "\n")
                + f"f(x) = 0 : {racines_txt}\n\nf'(x) = 0 : {critiques_txt}\n\n"
                + f"{tr('Limite en +∞', 'Limit at +∞')} : {limite_inf(f, domaine, 1)}\n"
                + f"{tr('Limite en −∞', 'Limit at −∞')} : {limite_inf(f, domaine, -1)}\n\n"
            )
            if derivee.has(sp.sign) and f != sp.Abs(x):
                texte += tr("Attention : domaine de dérivabilité conservateur ; certains zéros peuvent nécessiter une étude locale.\n", "Note: conservative differentiability domain; some zeros may require local analysis.\n")
            ax.clear()
            style_graphique()
            if not tracer(f, domaine, xmin, xmax, ACCENT, tr("Fonction f(x)", "Function f(x)")):
                texte += tr("Aucun point réel à tracer sur cet intervalle.\n", "No real points to plot on this interval.\n")
            bornes = bornes_visibles(domaine, xmin, xmax)
            # Limites aux bornes dans la fenêtre (maximum 20 points).
            for p in sorted(bornes, key=float)[:20]:
                for direction in sorted(bornes[p]):
                    texte += f"{tr('Limite en', 'Limit at')} {notation(p)}{direction} : {limite_texte(f, p, direction)}\n"
            if len(bornes) > 20:
                texte += tr("Autres bornes non affichées.\n", "Other boundaries not listed.\n")
            trous(f, domaine, bornes, ACCENT)
            if afficher_derivee.get():
                if not tracer(derivee, domaine_d, xmin, xmax, "#F87171", tr("Dérivée f'(x)", "Derivative f'(x)"), "--"):
                    texte += tr("Aucun point de la dérivée à tracer.\n", "No derivative points to plot.\n")
                # Marquer également les limites finies différentes (sauts).
                for p, directions in bornes_visibles(domaine_d, xmin, xmax).items():
                    if domaine_d.contains(p) != sp.S.false:
                        continue
                    for direction in directions:
                        v = sp.limit(derivee, x, p, dir=direction)
                        if v.is_real is True and v.is_finite is True:
                            ax.scatter(float(p), float(v), s=42, facecolors=CARTE, edgecolors="#F87171", linewidths=1.6, zorder=8)
            verticales = []
            if afficher_tangente.get():
                point = sp.Rational(str(x0))
                if domaine.contains(point) == sp.S.true:
                    y0 = f.subs(x, point)
                    h = sp.Symbol("h", real=True)
                    quotient = (f.subs(x, point+h)-y0)/h
                    # Vérifier les côtés accessibles localement dans le domaine.
                    local = morceaux(borner(domaine, x0-1, x0+1))
                    cotes = set()
                    for i in local:
                        if isinstance(i, sp.Interval):
                            if i.start < point <= i.end:
                                cotes.add("-")
                            if i.start <= point < i.end:
                                cotes.add("+")
                    pentes = {c: sp.limit(quotient, h, 0, dir=c) for c in cotes}
                    if y0.is_real is True and y0.is_finite is True and pentes:
                        pente = next(iter(pentes.values()))
                        if len(cotes) == 2 and all(v == pente for v in pentes.values()) and pente.is_real is True and pente.is_finite is True:
                            tangente = sp.expand(pente*(x-point)+y0)
                            texte += f"\n{tr('Point', 'Point')} : ({notation(point)}, {notation(y0)})\n{tr('Pente', 'Slope')} : {notation(pente)}\n{tr('Tangente', 'Tangent')} : y = {notation(tangente)}\n"
                            tracer(tangente, sp.S.Reals, xmin, xmax, "#4ADE80", tr("Tangente", "Tangent"))
                        elif all(v in (sp.oo, -sp.oo) for v in pentes.values()):
                            texte += tr("\nTangente verticale" if len(cotes)==2 else "\nDemi-tangente verticale", "\nVertical tangent" if len(cotes)==2 else "\nVertical half-tangent") + f" : x = {notation(point)}\n"
                            if xmin <= x0 <= xmax:
                                directions_y = { (1 if v==sp.oo else -1)*(1 if c=="+" else -1) for c,v in pentes.items() }
                                verticales.append((x0, float(y0), directions_y))
                        else:
                            texte += tr("\nPas de tangente ordinaire en ce point.\n", "\nNo ordinary tangent at this point.\n")
                            for c,v in sorted(pentes.items()):
                                texte += f"{tr('Pente à gauche' if c=='-' else 'Pente à droite', 'Left slope' if c=='-' else 'Right slope')} : {notation(v)}\n"
                        if xmin <= x0 <= xmax:
                            ax.scatter(x0, float(y0), color=TEXTE, zorder=9, label=tr("Point étudié", "Selected point"))
                    else:
                        texte += tr("\nTangente non déterminée.\n", "\nTangent not determined.\n")
                else:
                    texte += tr("\nPoint de tangence hors domaine.\n", "\nTangent point outside domain.\n")
            ax.axhline(0, color=SECONDAIRE, linewidth=0.8)
            ax.axvline(0, color=SECONDAIRE, linewidth=0.8)
            ax.set_xlim(xmin, xmax)
            valeurs = [np.asarray(l.get_ydata(), dtype=float) for l in ax.lines if getattr(l, "_sl_donnees", False)]
            if valeurs:
                y = np.concatenate(valeurs)
                y = y[np.isfinite(y)]
                if y.size:
                    # Conserver toutes les branches; utiliser des quantiles
                    # seulement lorsque des valeurs extrêmes écrasent le tracé.
                    mini, maxi = float(y.min()), float(y.max())
                    q1, q99 = np.percentile(y, [1, 99])
                    largeur = max(float(q99-q1), 1e-12)
                    if not math.isfinite(maxi-mini) or maxi-mini > 10*largeur:
                        mini, maxi = float(q1), float(q99)
                        texte += tr("\nÉchelle verticale adaptée aux valeurs extrêmes.\n", "\nVertical scale adjusted for extreme values.\n")
                    mini, maxi = min(mini, 0), max(maxi, 0)
                    marge = max((maxi-mini)*0.08, 0.5)
                    ax.set_ylim(mini-marge, maxi+marge)
            # Une vue initiale lisible pour tan(x), sans modifier les données.
            if bornes_y is not None:
                ax.set_ylim(*bornes_y)
                texte += tr("\nÉchelle verticale manuelle.\n", "\nManual vertical scale.\n")
            elif tan_simple:
                ax.set_ylim(-10, 20)
                texte += tr("\nVue initiale de tan(x) : Y de -10 à 20.\n", "\nInitial tan(x) view: Y from -10 to 20.\n")
            for px, py, directions in verticales:
                ymin, ymax = ax.get_ylim()
                ax.plot([px, px], [ymin if -1 in directions else py, ymax if 1 in directions else py], color="#4ADE80", linewidth=2, label=tr("Tangente verticale", "Vertical tangent"), zorder=7)
            ax.set_title(tr("ScientificLab - Analyseur de fonctions", "ScientificLab - Function Analyzer"))
            ax.set_xlabel("x")
            ax.set_ylabel("y")
            if ax.get_legend_handles_labels()[0]:
                ax.legend(facecolor=CARTE, labelcolor=TEXTE)
            afficher_resultats(texte)
            figure.tight_layout()
            barre_outils.update()
            canvas.draw()
        except Exception as erreur:
            ax.clear()
            style_graphique()
            afficher_resultats(tr("Analyse indisponible : ", "Analysis unavailable: ") + str(erreur))
            canvas.draw()
            messagebox.showerror(tr("Erreur", "Error"), tr("Calcul impossible : ", "Calculation failed: ") + str(erreur), parent=fenetre)

    # Reinitialisation

    def reinitialiser():

        for entree, valeur in [
            (entree_f, "x**3-3*x+2"),
            (entree_x0, "0"),
            (entree_min, "-3"),
            (entree_max, "3"),
            (entree_ymin, ""),
            (entree_ymax, "")
        ]:

            entree.delete(0, tk.END)
            entree.insert(0, valeur)

        afficher_derivee.set(True)
        afficher_tangente.set(True)

        calculer()

    # Exportation du graphique

    def exporter():

        fichier = filedialog.asksaveasfilename(
            parent=fenetre,
            defaultextension=".png",
            initialfile="ScientificLab_Maths.png",
            filetypes=[
                (tr("Image PNG", "PNG image"), "*.png"),
                (tr("Document PDF", "PDF document"), "*.pdf")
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
                    tr("Exportation", "Export"),
                    tr("Graphique enregistré.", "Graph saved."),
                    parent=fenetre
                )

            except (OSError, ValueError):

                messagebox.showerror(
                    tr("Erreur", "Error"),
                    tr("Exportation impossible.", "Export failed."),
                    parent=fenetre
                )

    # Options et boutons

    tk.Checkbutton(
        gauche,
        text=tr("Afficher la dérivée", "Show derivative"),
        variable=afficher_derivee,
        bg=CARTE,
        fg=TEXTE,
        selectcolor=FOND,
        activebackground=CARTE,
        activeforeground=TEXTE
    ).pack(anchor="w", padx=15, pady=3)

    tk.Checkbutton(
        gauche,
        text=tr("Afficher la tangente", "Show tangent"),
        variable=afficher_tangente,
        bg=CARTE,
        fg=TEXTE,
        selectcolor=FOND,
        activebackground=CARTE,
        activeforeground=TEXTE
    ).pack(anchor="w", padx=15, pady=3)

    theme.bouton(gauche, tr("Analyser la fonction", "Analyze function"), calculer, ACCENT, principal=tr("Analyser la fonction", "Analyze function") in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=5)

    theme.bouton(gauche, tr("Réinitialiser", "Reset"), reinitialiser, ACCENT, principal=tr("Réinitialiser", "Reset") in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=3)

    theme.bouton(gauche, tr("Exporter le graphique", "Export graph"), exporter, ACCENT, principal=tr("Exporter le graphique", "Export graph") in (tr("Calculer", "Calculate"), tr("Analyser la fonction", "Analyze function"))).pack(fill="x", padx=15, pady=3)

    cadre_resultats.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    calculer()
