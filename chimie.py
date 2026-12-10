import math
import numpy as np
import matplotlib.pyplot as plt


def chimie():

    print("\n================================")
    print("       MODULE DE CHIMIE")
    print("================================")

    print("1. Calcul du pH")
    print("2. Concentrations ioniques")
    print("3. Concentration molaire")
    print("4. Dilution")
    print("5. Cinetique chimique")
    print("0. Retour au menu principal")

    choix = input("\nVotre choix : ")

    def nombre(message):
        valeur = float(input(message))

        if not math.isfinite(valeur):
            raise ValueError("Valeur non finie.")

        return valeur

    try:

        if choix == "1":

            H = nombre("Concentration H3O+ en mol/L : ")

            if H <= 0:
                print("Concentration invalide.")
                return

            pH = -math.log10(H)

            print("\n========== RESULTATS ==========")
            print(f"pH : {pH:.4f}")

            if pH < 7:
                print("Solution acide")
            elif pH > 7:
                print("Solution basique")
            else:
                print("Solution neutre")

        elif choix == "2":

            pH = nombre("Valeur du pH : ")

            if pH < 0 or pH > 14:
                print("pH hors de la plage du modele.")
                return

            H = 10**(-pH)
            OH = 10**(pH - 14)

            print("\n========== RESULTATS ==========")
            print(f"[H3O+] : {H:.6e} mol/L")
            print(f"[OH-] : {OH:.6e} mol/L")

            if pH < 7:
                print("Solution acide")
            elif pH > 7:
                print("Solution basique")
            else:
                print("Solution neutre")

        elif choix == "3":

            m = nombre("Masse du solute en g : ")
            M = nombre("Masse molaire en g/mol : ")
            V = nombre("Volume de solution en L : ")

            if m < 0 or M <= 0 or V <= 0:
                print("Valeurs physiques invalides.")
                return

            n = m / M
            C = n / V
            Cm = m / V

            print("\n========== RESULTATS ==========")
            print(f"Quantite de matiere : {n:.6g} mol")
            print(f"Concentration molaire : {C:.6g} mol/L")
            print(f"Concentration massique : {Cm:.6g} g/L")

        elif choix == "4":

            C1 = nombre("Concentration initiale en mol/L : ")
            V1 = nombre("Volume preleve en mL : ")
            V2 = nombre("Volume final en mL : ")

            if C1 <= 0 or V1 <= 0 or V2 < V1:
                print("Valeurs de dilution invalides.")
                return

            C2 = C1 * V1 / V2
            F = V2 / V1

            print("\n========== RESULTATS ==========")
            print(f"Concentration finale : {C2:.6g} mol/L")
            print(f"Facteur de dilution : {F:.6g}")

            plt.figure(figsize=(8, 5))

            plt.bar(
                ["Solution mere", "Solution fille"],
                [C1, C2],
                color=["blue", "skyblue"]
            )

            plt.title("ScientificLab - Dilution")
            plt.ylabel("Concentration (mol/L)")
            plt.grid(axis="y", alpha=0.3)
            plt.tight_layout()
            plt.show()

        elif choix == "5":

            xf = nombre("Avancement final en mol : ")
            k = nombre("Constante cinetique en s^-1 : ")
            V = nombre("Volume de solution en L : ")
            t = nombre("Temps ecoule en secondes : ")

            if xf <= 0 or k <= 0 or V <= 0 or t < 0:
                print("Valeurs physiques invalides.")
                return

            demi_reaction = math.log(2) / k

            x = xf * (1 - math.exp(-k * t))

            rendement = x / xf * 100

            vitesse = k * xf * math.exp(-k * t) / V

            print("\n========== RESULTATS ==========")
            print(f"Avancement : {x:.6g} mol")
            print(f"Avancement final : {xf:.6g} mol")
            print(f"Progression : {rendement:.2f} %")
            print(f"Temps de demi-reaction : {demi_reaction:.4f} s")
            print(f"Vitesse volumique : {vitesse:.6e} mol/L/s")

            temps = np.linspace(
                0,
                max(t, 5 * demi_reaction),
                500
            )

            avancement = xf * (1 - np.exp(-k * temps))

            vitesses = k * xf * np.exp(-k * temps) / V

            fig, axes = plt.subplots(
                2, 1,
                figsize=(10, 8)
            )

            fig.suptitle(
                "ScientificLab - Chemical Kinetics",
                fontsize=16,
                fontweight="bold"
            )

            axes[0].plot(
                temps,
                avancement,
                color="blue",
                label="Avancement x(t)"
            )

            axes[0].axhline(
                xf,
                color="red",
                linestyle="--",
                label="Avancement final"
            )

            axes[0].axvline(
                demi_reaction,
                color="gray",
                linestyle="--",
                label="Temps de demi-reaction"
            )

            axes[0].scatter(t, x, color="blue")

            axes[0].set_title("Evolution de l'avancement")
            axes[0].set_ylabel("Avancement (mol)")
            axes[0].legend()

            axes[1].plot(
                temps,
                vitesses,
                color="green",
                label="Vitesse volumique"
            )

            axes[1].scatter(
                t, vitesse,
                color="green"
            )

            axes[1].set_title("Evolution de la vitesse")
            axes[1].set_ylabel("Vitesse (mol/L/s)")
            axes[1].legend()

            for ax in axes:
                ax.set_xlabel("Temps (s)")
                ax.grid(True, alpha=0.3)

            plt.tight_layout()
            plt.show()

        elif choix == "0":
            return

        else:
            print("Choix invalide.")

    except (ValueError, OverflowError):
        print("Erreur : veuillez saisir des nombres valides.")
