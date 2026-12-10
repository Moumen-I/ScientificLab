import math
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from moteur_math import lire_expression

from sympy.calculus.util import continuous_domain


def mathematiques():

    print("\n================================")
    print("    MODULE DE MATHEMATIQUES")
    print("================================")

    x = sp.Symbol("x", real=True)

    print("\nExemples de fonctions :")
    print("x**3 - 3*x + 2")
    print("sqrt(x)")
    print("1/x")
    print("exp(x)")
    print("log(x)")

    try:

        expression = input("\nEntrez votre fonction f(x) : ")
        expression = expression.replace("^", "**")

        # Verification de la saisie

        f_originale = lire_expression(expression, x)
        domaine = continuous_domain(f_originale, x, sp.S.Reals)
        f = sp.simplify(f_originale)

        # Calcul des derivees

        derivee = sp.diff(f, x)
        derivee2 = sp.diff(f, x, 2)

        # Domaine de definition


        # Resolution des equations

        racines = sp.solveset(f, x, domain=domaine)

        points_critiques = sp.solveset(
            derivee, x, domain=domaine
        )

        # Calcul des limites

        limite_plus = sp.limit(f, x, sp.oo)
        limite_moins = sp.limit(f, x, -sp.oo)

        print("\n========== RESULTATS ==========")

        print("Fonction :", f)
        print("Domaine de definition :", domaine)
        print("Derivee premiere :", derivee)
        print("Derivee seconde :", derivee2)
        print("Solutions de f(x) = 0 :", racines)
        print("Solutions de f'(x) = 0 :", points_critiques)
        print("Limite en +infini :", limite_plus)
        print("Limite en -infini :", limite_moins)

        # Calcul de la tangente

        x0 = float(input("\nAbscisse du point de tangence : "))

        if not math.isfinite(x0):
            print("Abscisse invalide.")
            return

        y0 = f.subs(x, x0)
        pente = derivee.subs(x, x0)

        if y0.is_real is not True or pente.is_real is not True:
            print("Tangente non definie en ce point.")
            return

        if y0.is_finite is not True or pente.is_finite is not True:
            print("Tangente non definie en ce point.")
            return

        if domaine.contains(x0) != sp.S.true:
            print("Point hors du domaine.")
            return

        tangente = sp.expand(pente * (x - x0) + y0)

        print("\n========== TANGENTE ==========")
        print("Point de tangence :", (x0, y0))
        print("Coefficient directeur :", pente)
        print("Equation : y =", tangente)

        # Creation des fonctions numeriques

        f_num = sp.lambdify(x, f, "numpy")
        d_num = sp.lambdify(x, derivee, "numpy")
        t_num = sp.lambdify(x, tangente, "numpy")

        xmin = float(input("\nValeur minimale de x : "))
        xmax = float(input("Valeur maximale de x : "))

        if not all(math.isfinite(v) for v in (xmin, xmax)):
            print("Intervalle invalide.")
            return

        if xmin >= xmax:
            print("Intervalle invalide.")
            return

        valeurs_x = np.linspace(xmin, xmax, 2000)

        def calcul_courbe(fonction):
            with np.errstate(all="ignore"):
                y = np.asarray(
                    fonction(valeurs_x),
                    dtype=complex
                )

                y = np.broadcast_to(
                    y, valeurs_x.shape
                ).copy()

                invalides = (
                    (np.abs(y.imag) > 1e-10)
                    | ~np.isfinite(y)
                )

                resultat = y.real.copy()
                resultat[invalides] = np.nan

                return resultat

        valeurs_y = calcul_courbe(f_num)
        valeurs_d = calcul_courbe(d_num)
        valeurs_t = calcul_courbe(t_num)

        # Creation du graphique

        plt.figure(figsize=(11, 7))

        plt.plot(
            valeurs_x, valeurs_y,
            color="blue",
            label="Fonction f(x)"
        )

        plt.plot(
            valeurs_x, valeurs_d,
            color="red",
            linestyle="--",
            label="Derivee f'(x)"
        )

        plt.plot(
            valeurs_x, valeurs_t,
            color="green",
            label="Tangente"
        )

        plt.scatter(
            x0, float(y0),
            color="black",
            label="Point de tangence"
        )

        plt.axhline(0, color="black", linewidth=0.8)
        plt.axvline(0, color="black", linewidth=0.8)

        plt.title(
            "ScientificLab - Function Analyzer",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("x")
        plt.ylabel("y")

        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()

        plt.show()

    except Exception as erreur:
        print("Calcul impossible :", erreur)
