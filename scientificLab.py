from radioactivite import radioactivite
from ondes import ondes
from mathematiques import mathematiques
from mecanique import mecanique
from chimie import chimie
from finance import finance

def main():
    print("================================")
    print("         SCIENTIFICLAB          ")
    print("         Version 1.0            ")
    print("================================")
    print("Developpeur : Imad Moumen")

    while True:

        print("\n========== MENU PRINCIPAL ==========")
        print("1. Mathematiques")
        print("2. Physique nucleaire")
        print("3. Ondes")
        print("4. Mecanique")
        print("5. Chimie")
        print("6. Finance")
        print("0. Quitter")

        choix = input("\nChoisissez un module : ")

        if choix == "1":
            mathematiques()

        elif choix == "2":
            radioactivite()

        elif choix == "3":
            ondes()

        elif choix == "4":
            mecanique()

        elif choix == "5":
            chimie()

        elif choix == "6":
            finance()

        elif choix == "0":
            print("Merci d'avoir utilise ScientificLab !")
            break

        else:
            print("Choix invalide !")


if __name__ == "__main__":
    main()
