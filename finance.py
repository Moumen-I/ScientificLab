import math
import numpy as np
import matplotlib.pyplot as plt


def finance():

    print("\n================================")
    print("       MODULE DE FINANCE")
    print("================================")

    print("1. Interets simples")
    print("2. Interets composes")
    print("3. Simulation avec versements mensuels")
    print("4. Calcul de rentabilite")
    print("5. Effet de l'inflation")
    print("0. Retour au menu principal")

    choix = input("\nVotre choix : ")

    def nombre(message):

        valeur = float(input(message))

        if not math.isfinite(valeur):
            raise ValueError("Valeur non finie.")

        return valeur

    try:

        if choix == "1":

            C0 = nombre("Capital initial en DH : ")
            r = nombre("Taux annuel en % : ") / 100
            t = nombre("Duree en annees : ")

            if C0 <= 0 or r < 0 or t < 0:
                print("Valeurs invalides.")
                return

            Cf = C0 * (1 + r * t)

            gain = Cf - C0

            print("\n========== RESULTATS ==========")
            print(f"Capital final : {Cf:.2f} DH")
            print(f"Interets : {gain:.2f} DH")

        elif choix == "2":

            C0 = nombre("Capital initial en DH : ")
            r = nombre("Taux annuel en % : ") / 100
            t = nombre("Duree en annees : ")

            if C0 <= 0 or r <= -1 or t <= 0:
                print("Valeurs invalides.")
                return

            Cf = C0 * (1 + r)**t

            gain = Cf - C0

            rentabilite = gain / C0 * 100

            print("\n========== RESULTATS ==========")
            print(f"Capital final : {Cf:.2f} DH")
            print(f"Gain ou perte : {gain:.2f} DH")
            print(f"Rentabilite : {rentabilite:.2f} %")

            temps = np.linspace(0, t, 500)

            capital = C0 * (1 + r)**temps

            plt.figure(figsize=(10, 6))

            plt.plot(
                temps,
                capital,
                color="green",
                label="Interets composes"
            )

            plt.axhline(
                C0,
                color="blue",
                linestyle="--",
                label="Capital initial"
            )

            plt.title("ScientificLab - Compound Interest")
            plt.xlabel("Temps (annees)")
            plt.ylabel("Capital (DH)")
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.show()

        elif choix == "3":

            C0 = nombre("Capital initial en DH : ")
            versement = nombre("Versement mensuel en DH : ")
            r = nombre("Rendement annuel en % : ") / 100
            duree = nombre("Duree en annees : ")

            if C0 < 0 or versement < 0 or r <= -1:
                print("Valeurs invalides.")
                return

            if duree <= 0 or duree > 100:
                print("Duree invalide.")
                return

            mois = round(duree * 12)

            if mois < 1 or not math.isclose(
                duree * 12, mois, abs_tol=1e-8
            ):
                print("Choisissez une duree en mois entiers.")
                return

            taux_mensuel = math.expm1(
                math.log1p(r) / 12
            )

            capital = C0

            historique = [C0]

            for i in range(mois):

                capital = capital * (1 + taux_mensuel)

                capital += versement

                historique.append(capital)

            total_verse = C0 + versement * mois

            gain = capital - total_verse

            print("\n========== RESULTATS ==========")
            print(f"Capital final : {capital:.2f} DH")
            print(f"Total verse : {total_verse:.2f} DH")
            print(f"Gain ou perte : {gain:.2f} DH")

            temps = np.arange(mois + 1) / 12

            versements = C0 + versement * np.arange(mois + 1)

            plt.figure(figsize=(11, 6))

            plt.plot(
                temps,
                historique,
                color="green",
                label="Capital simule"
            )

            plt.plot(
                temps,
                versements,
                color="blue",
                linestyle="--",
                label="Sommes versees"
            )

            plt.fill_between(
                temps,
                historique,
                versements,
                alpha=0.15,
                color="green"
            )

            plt.title("ScientificLab - Investment Simulator")
            plt.xlabel("Temps (annees)")
            plt.ylabel("Capital (DH)")
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.show()

        elif choix == "4":

            C0 = nombre("Capital investi en DH : ")
            Cf = nombre("Valeur finale en DH : ")

            if C0 <= 0 or Cf < 0:
                print("Valeurs invalides.")
                return

            gain = Cf - C0

            rentabilite = gain / C0 * 100

            print("\n========== RESULTATS ==========")
            print(f"Gain ou perte : {gain:.2f} DH")
            print(f"Rentabilite : {rentabilite:.2f} %")

        elif choix == "5":

            capital = nombre("Capital en DH : ")
            inflation = nombre("Inflation annuelle en % : ") / 100
            t = nombre("Duree en annees : ")

            if capital < 0 or inflation <= -1 or t < 0:
                print("Valeurs invalides.")
                return

            valeur_reelle = capital / (1 + inflation)**t

            variation = valeur_reelle - capital

            print("\n========== RESULTATS ==========")
            print(f"Capital nominal : {capital:.2f} DH")
            print(f"Pouvoir d'achat reel : {valeur_reelle:.2f} DH")
            print(f"Variation du pouvoir d'achat : {variation:.2f} DH")

        elif choix == "0":

            return

        else:

            print("Choix invalide.")

    except (ValueError, OverflowError):

        print("Erreur : veuillez saisir des nombres valides.")
