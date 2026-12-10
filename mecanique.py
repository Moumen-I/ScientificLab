import math
import numpy as np
import matplotlib.pyplot as plt


def mecanique():

    print("\n================================")
    print("      MODULE DE MECANIQUE")
    print("================================")

    print("1. Mouvement rectiligne uniforme")
    print("2. Mouvement uniformement varie")
    print("3. Mouvement d'un projectile")
    print("0. Retour au menu principal")

    choix = input("\nVotre choix : ")

    try:

        if choix == "1":

            x0 = float(input("Position initiale en m : "))
            v = float(input("Vitesse en m/s : "))
            t = float(input("Duree en secondes : "))

            if not all(math.isfinite(i) for i in (x0, v, t)) or t <= 0:
                print("Valeurs invalides.")
                return

            x = x0 + v * t
            distance = abs(v) * t

            print("\n========== RESULTATS ==========")
            print(f"Position finale : {x:.4f} m")
            print(f"Vitesse : {v:.4f} m/s")
            print(f"Distance parcourue : {distance:.4f} m")

            temps = np.linspace(0, t, 500)

            position = x0 + v * temps
            vitesse = np.full_like(temps, v)

            fig, axes = plt.subplots(2, 1, figsize=(10, 8))

            fig.suptitle("ScientificLab - Mouvement uniforme")

            axes[0].plot(temps, position, color="blue")
            axes[0].set_xlabel("Temps (s)")
            axes[0].set_ylabel("Position (m)")

            axes[1].plot(temps, vitesse, color="green")
            axes[1].set_xlabel("Temps (s)")
            axes[1].set_ylabel("Vitesse (m/s)")

            for ax in axes:
                ax.grid(True, alpha=0.3)

            plt.tight_layout()
            plt.show()

        elif choix == "2":

            x0 = float(input("Position initiale en m : "))
            v0 = float(input("Vitesse initiale en m/s : "))
            a = float(input("Acceleration en m/s^2 : "))
            t = float(input("Duree en secondes : "))

            if not all(math.isfinite(i) for i in (x0, v0, a, t)) or t <= 0:
                print("Valeurs invalides.")
                return

            x = x0 + v0 * t + 0.5 * a * t**2
            v = v0 + a * t

            print("\n========== RESULTATS ==========")
            print(f"Position finale : {x:.4f} m")
            print(f"Vitesse finale : {v:.4f} m/s")
            print(f"Acceleration : {a:.4f} m/s^2")
            print(f"Deplacement : {x - x0:.4f} m")

            temps = np.linspace(0, t, 500)

            position = x0 + v0 * temps + 0.5 * a * temps**2
            vitesse = v0 + a * temps
            acceleration = np.full_like(temps, a)

            fig, axes = plt.subplots(3, 1, figsize=(10, 9))

            fig.suptitle("ScientificLab - Mouvement uniformement varie")

            axes[0].plot(temps, position, color="blue")
            axes[0].set_ylabel("Position (m)")

            axes[1].plot(temps, vitesse, color="green")
            axes[1].set_ylabel("Vitesse (m/s)")

            axes[2].plot(temps, acceleration, color="red")
            axes[2].set_ylabel("Acceleration (m/s^2)")

            for ax in axes:
                ax.set_xlabel("Temps (s)")
                ax.grid(True, alpha=0.3)

            plt.tight_layout()
            plt.show()

        elif choix == "3":

            v0 = float(input("Vitesse initiale en m/s : "))
            angle = float(input("Angle en degres : "))
            g = float(input("Pesanteur en m/s^2 (9.81 sur Terre) : "))

            if not all(math.isfinite(i) for i in (v0, angle, g)):
                print("Valeurs invalides.")
                return

            if v0 <= 0 or angle <= 0 or angle >= 90 or g <= 0:
                print("Valeurs physiques invalides.")
                return

            theta = math.radians(angle)

            vx = v0 * math.cos(theta)
            vy = v0 * math.sin(theta)

            duree = 2 * vy / g
            hauteur = vy**2 / (2 * g)
            portee = vx * duree

            print("\n========== RESULTATS ==========")

            print(f"Vitesse horizontale : {vx:.4f} m/s")
            print(f"Vitesse verticale initiale : {vy:.4f} m/s")
            print(f"Duree du vol : {duree:.4f} s")
            print(f"Hauteur maximale : {hauteur:.4f} m")
            print(f"Portee horizontale : {portee:.4f} m")
            print(f"Vitesse a l'arrivee : {v0:.4f} m/s")

            temps = np.linspace(0, duree, 500)

            x = vx * temps
            y = vy * temps - 0.5 * g * temps**2

            plt.figure(figsize=(11, 6))

            plt.plot(x, y, color="blue", label="Trajectoire")

            plt.scatter(
                portee / 2, hauteur,
                color="red",
                label="Hauteur maximale"
            )

            plt.scatter(
                portee, 0,
                color="green",
                label="Point d'arrivee"
            )

            plt.axhline(0, color="black")

            plt.title("ScientificLab - Projectile Simulator")
            plt.xlabel("Distance horizontale (m)")
            plt.ylabel("Hauteur (m)")
            plt.grid(True, alpha=0.3)
            plt.legend()
            plt.tight_layout()

            plt.show()

        elif choix == "0":
            return

        else:
            print("Choix invalide.")

    except ValueError:
        print("Erreur : veuillez saisir des nombres.")
