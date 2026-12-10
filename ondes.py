import math
import numpy as np
import matplotlib.pyplot as plt


def ondes():
    print("\n================================")
    print("       MODULE DES ONDES")
    print("================================")

    print("1. Ondes mecaniques")
    print("2. Ondes lumineuses")
    print("0. Retour au menu principal")

    choix = input("\nVotre choix : ")

    try:
        if choix == "1":

            f = float(input("Frequence en Hz : "))
            v = float(input("Celerite en m/s : "))
            amplitude = float(input("Amplitude en cm : "))
            d = float(input("Distance parcourue en m : "))
            t = float(input("Instant t en secondes : "))

            if not all(math.isfinite(i) for i in
                       (f, v, amplitude, d, t)):
                print("Valeurs invalides.")
                return

            if f <= 0 or v <= 0 or amplitude <= 0 or d < 0 or t < 0:
                print("Valeurs physiques invalides.")
                return

            T = 1 / f
            longueur = v / f
            retard = d / v
            omega = 2 * math.pi * f
            k = 2 * math.pi / longueur

            print("\n========== RESULTATS ==========")
            print(f"Periode : {T:.6g} s")
            print(f"Longueur d'onde : {longueur:.6g} m")
            print(f"Celerite : {v:.6g} m/s")
            print(f"Retard temporel : {retard:.6g} s")
            print(f"Pulsation : {omega:.6g} rad/s")
            print(f"Nombre d'onde : {k:.6g} rad/m")

            x = np.linspace(0, 4 * longueur, 1000)

            y = amplitude * np.sin(k * x - omega * t)

            plt.figure(figsize=(10, 5))
            plt.plot(x, y, color="blue", label="Onde progressive")
            plt.axhline(0, color="black", linewidth=0.8)
            plt.title("ScientificLab - Onde mecanique")
            plt.xlabel("Position x (m)")
            plt.ylabel("Elongation (cm)")
            plt.grid(True, alpha=0.3)
            plt.legend()
            plt.tight_layout()
            plt.show()

        elif choix == "2":

            c = 299792458

            longueur_nm = float(input(
                "Longueur d'onde dans le vide en nm : "
            ))

            n = float(input("Indice de refraction : "))

            if not all(math.isfinite(i) for i in (longueur_nm, n)):
                print("Valeurs invalides.")
                return

            if longueur_nm <= 0 or n < 1:
                print("Valeurs invalides pour ce modele.")
                return

            longueur0 = longueur_nm * 1e-9

            f = c / longueur0
            T = 1 / f
            v = c / n
            longueur = longueur0 / n

            print("\n========== RESULTATS ==========")
            print(f"Frequence : {f:.6e} Hz")
            print(f"Periode : {T:.6e} s")
            print(f"Celerite dans le milieu : {v:.6e} m/s")
            print(f"Longueur d'onde dans le milieu : {longueur * 1e9:.2f} nm")

            x = np.linspace(0, 4 * longueur0, 1000)

            y0 = np.sin(2 * math.pi * x / longueur0)
            y = np.sin(2 * math.pi * x / longueur)

            plt.figure(figsize=(10, 5))

            plt.plot(x * 1e9, y0, label="Onde dans le vide")
            plt.plot(x * 1e9, y, label="Onde dans le milieu")

            plt.title("ScientificLab - Ondes lumineuses")
            plt.xlabel("Position (nm)")
            plt.ylabel("Amplitude normalisee")
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.show()

        elif choix == "0":
            return

        else:
            print("Choix invalide.")

    except ValueError:
        print("Erreur : veuillez saisir des nombres.")
