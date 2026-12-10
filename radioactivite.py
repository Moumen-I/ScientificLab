import math
import numpy as np
import matplotlib.pyplot as plt


def radioactivite():
    print("\n================================")
    print("   MODULE DE RADIOACTIVITE")
    print("================================")

    try:
        N0 = float(input("Nombre initial de noyaux : "))
        demi_vie = float(input("Demi-vie en secondes : "))
        t = float(input("Temps ecoule en secondes : "))

        if not all(math.isfinite(v) for v in (N0, demi_vie, t)):
            print("Erreur : valeurs non finies.")
            return

        if N0 <= 0 or demi_vie <= 0 or t < 0:
            print("Erreur : valeurs physiques invalides.")
            return

        constante = math.log(2) / demi_vie

        N = N0 * math.exp(-constante * t)
        Nd = N0 - N

        A0 = constante * N0
        A = constante * N

        pourcentage = (N / N0) * 100

        print("\n========== RESULTATS ==========")
        print(f"Constante radioactive : {constante:.6e} s^-1")
        print(f"Noyaux restants : {N:.6g}")
        print(f"Noyaux desintegres : {Nd:.6g}")
        print(f"Activite initiale : {A0:.6e} Bq")
        print(f"Activite finale : {A:.6e} Bq")
        print(f"Pourcentage restant : {pourcentage:.2f} %")
        print(f"Pourcentage desintegre : {100 - pourcentage:.2f} %")

        # Creation des donnees du graphique

        temps = np.linspace(0, max(t, 5 * demi_vie), 500)

        noyaux = N0 * np.exp(-constante * temps)
        desintegres = N0 - noyaux
        activite = constante * noyaux

        # Creation de la figure

        fig, axes = plt.subplots(2, 1, figsize=(10, 8))

        fig.suptitle(
            "ScientificLab - Radioactive Decay",
            fontsize=16,
            fontweight="bold"
        )

        # Premier graphique

        axes[0].plot(
            temps, noyaux,
            color="blue",
            label="Noyaux restants"
        )

        axes[0].plot(
            temps, desintegres,
            color="red",
            label="Noyaux desintegres"
        )

        axes[0].scatter(t, N, color="blue")
        axes[0].scatter(t, Nd, color="red")

        axes[0].axvline(
            demi_vie,
            color="gray",
            linestyle="--",
            label="Demi-vie"
        )

        axes[0].set_title("Evolution du nombre de noyaux")
        axes[0].set_xlabel("Temps (s)")
        axes[0].set_ylabel("Nombre de noyaux")
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        # Deuxieme graphique

        axes[1].plot(
            temps, activite,
            color="green",
            label="Activite radioactive"
        )

        axes[1].scatter(t, A, color="green")

        axes[1].set_title("Evolution de l'activite radioactive")
        axes[1].set_xlabel("Temps (s)")
        axes[1].set_ylabel("Activite (Bq)")
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()

    except ValueError:
        print("Erreur : veuillez saisir des nombres.")
