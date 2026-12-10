# ==========================================
# SCIENTIFICLAB - SYSTEME DE TRADUCTION
# ==========================================

langue_actuelle = "FR"

traductions = {

    "FR": {

        "presentation":
            "Votre laboratoire numérique de simulation scientifique.",

        "mathematiques": "MATHÉMATIQUES",
        "mathematiques_desc":
            "Fonctions, limites et dérivées",

        "radioactivite": "RADIOACTIVITÉ",
        "radioactivite_desc":
            "Décroissance nucléaire",

        "ondes": "ONDES",
        "ondes_desc":
            "Propagation et lumière",

        "mecanique": "MÉCANIQUE",
        "mecanique_desc":
            "Mouvements et trajectoires",

        "chimie": "CHIMIE",
        "chimie_desc":
            "Solutions et cinétique",

        "finance": "FINANCE",
        "finance_desc":
            "Modèles financiers",

        "explorer": "Explorer",
        "modules": "Modules scientifiques",
        "fonctionnalites": "Fonctionnalités",
        "technologie": "Technologie",

        "documentation": "Documentation",
        "a_propos": "À propos",
        "quitter": "Quitter",
        "confirmation":
            "Voulez-vous quitter ScientificLab ?",

        "calculer": "Calculer",
        "reinitialiser": "Réinitialiser",
        "exporter": "Exporter le graphique",
        "retour": "Retour au menu principal",
        "fermer": "Fermer",
        "resultats": "Résultats",
        "erreur": "Erreur",
        "saisie_invalide":
            "Veuillez saisir des valeurs valides.",

        "exportation": "Exportation",
        "graphique_enregistre":
            "Graphique enregistré avec succès."

    },

    "EN": {

        "presentation":
            "Your digital laboratory for scientific simulation.",

        "mathematiques": "MATHEMATICS",
        "mathematiques_desc":
            "Functions, limits and derivatives",

        "radioactivite": "RADIOACTIVITY",
        "radioactivite_desc":
            "Nuclear decay",

        "ondes": "WAVES",
        "ondes_desc":
            "Propagation and light",

        "mecanique": "MECHANICS",
        "mecanique_desc":
            "Motion and trajectories",

        "chimie": "CHEMISTRY",
        "chimie_desc":
            "Solutions and kinetics",

        "finance": "FINANCE",
        "finance_desc":
            "Financial models",

        "explorer": "Explore",
        "modules": "Scientific modules",
        "fonctionnalites": "Features",
        "technologie": "Technology",

        "documentation": "Documentation",
        "a_propos": "About",
        "quitter": "Exit",
        "confirmation":
            "Do you want to exit ScientificLab?",

        "calculer": "Calculate",
        "reinitialiser": "Reset",
        "exporter": "Export graph",
        "retour": "Back to main menu",
        "fermer": "Close",
        "resultats": "Results",
        "erreur": "Error",
        "saisie_invalide":
            "Please enter valid values.",

        "exportation": "Export",
        "graphique_enregistre":
            "Graph saved successfully."

    }

}


def changer_langue(langue):

    global langue_actuelle

    if langue not in traductions:
        raise ValueError("Langue non disponible.")

    langue_actuelle = langue


def obtenir_langue():

    return langue_actuelle


def traduire(cle):

    return traductions[langue_actuelle].get(
        cle,
        traductions["FR"].get(cle, cle)
    )


# Test indépendant du système

if __name__ == "__main__":

    print("TEST DU SYSTEME DE TRADUCTION")
    print("-----------------------------")

    changer_langue("FR")

    print("FRANCAIS :")
    print(traduire("mathematiques"))
    print(traduire("mecanique"))
    print(traduire("calculer"))

    changer_langue("EN")

    print()
    print("ENGLISH :")
    print(traduire("mathematiques"))
    print(traduire("mecanique"))
    print(traduire("calculer"))

    changer_langue("FR")

    print()
    print("Test termine.")
