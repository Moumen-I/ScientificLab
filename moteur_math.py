"""Lecture contrôlée des expressions de ScientificLab."""
import ast
import math
import sympy as sp

def lire_expression(texte, x, anglais=False):
    def tr(fr, en):
        return en if anglais else fr

    fonctions = {"sqrt": sp.sqrt, "exp": sp.exp, "log": sp.log, "ln": sp.log, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "abs": sp.Abs}

    texte = texte.strip().replace("^", "**")

    if len(texte) > 150:
        raise ValueError(tr("Expression trop longue.", "Expression too long."))

    if not texte:
        raise ValueError(tr("Saisissez une fonction.", "Enter a function."))
    try:
        arbre = ast.parse(texte, mode="eval")
    except SyntaxError:
        raise ValueError(tr("Expression mathématique incomplète ou invalide.", "Incomplete or invalid mathematical expression.")) from None

    # Les limites sont appliquees avant toute construction SymPy.
    def refuser():
        raise ValueError(tr("Expression trop complexe pour ce simulateur.", "Expression too complex for this simulator."))

    if sum(1 for _ in ast.walk(arbre)) > 65:
        refuser()

    def verifier(n, profondeur=0, puissances=0, appels=0):
        if profondeur > 12:
            refuser()
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow):
            puissances += 1
            if puissances > 1:
                refuser()
        if isinstance(n, ast.Call):
            appels += 1
            if appels > 2:
                refuser()
        for enfant in ast.iter_child_nodes(n):
            verifier(enfant, profondeur+1, puissances, appels)
    verifier(arbre.body)

    def convertir(noeud):

        if isinstance(noeud, ast.Constant):

            if type(noeud.value) not in (int, float):
                raise ValueError(tr("Nombre invalide.", "Invalid number."))

            if not math.isfinite(noeud.value) or abs(noeud.value) > 1e10:
                raise ValueError(tr("Nombre trop grand.", "Number too large."))

            return sp.Rational(str(noeud.value))

        if isinstance(noeud, ast.Name):

            if noeud.id == "x":
                return x

            if noeud.id == "pi":
                return sp.pi

            if noeud.id == "E":
                return sp.E

        if isinstance(noeud, ast.UnaryOp):

            valeur = convertir(noeud.operand)

            if isinstance(noeud.op, ast.USub):
                return -valeur

            if isinstance(noeud.op, ast.UAdd):
                return valeur

        if isinstance(noeud, ast.BinOp):

            a = convertir(noeud.left)
            b = convertir(noeud.right)

            if isinstance(noeud.op, ast.Add):
                return sp.Add(a, b, evaluate=False)

            if isinstance(noeud.op, ast.Sub):
                return sp.Add(a, -b, evaluate=False)

            if isinstance(noeud.op, ast.Mult):
                return sp.Mul(a, b, evaluate=False)

            if isinstance(noeud.op, ast.Div):
                if b.is_zero is True or (not b.has(x) and b.doit().is_zero is True):
                    raise ValueError(tr("Division par zéro interdite.", "Division by zero is not allowed."))
                return sp.Mul(
                    a,
                    sp.Pow(b, -1, evaluate=False),
                    evaluate=False
                )

            if isinstance(noeud.op, ast.Pow):

                # Un exposant constant doit etre un nombre rationnel simple.
                if not b.has(x):
                    try:
                        if any(isinstance(n, (ast.Call, ast.Name)) for n in ast.walk(noeud.right)):
                            refuser()
                        exposant = sp.Rational(b.doit())
                    except (TypeError, ValueError, ZeroDivisionError):
                        refuser()
                    if abs(exposant) > 100:
                        raise ValueError(tr("Exposant trop grand.", "Exponent too large."))
                elif b != x and b != -x:
                    refuser()

                if b.is_negative is True and (a.is_zero is True or (not a.has(x) and a.doit().is_zero is True)):
                    raise ValueError(tr("Division par zéro interdite.", "Division by zero is not allowed."))
                return sp.Pow(a, b, evaluate=False)

        if isinstance(noeud, ast.Call):

            if (
                isinstance(noeud.func, ast.Name)
                and noeud.func.id in fonctions
                and len(noeud.args) == 1
                and not noeud.keywords
            ):

                argument = convertir(noeud.args[0])

                if noeud.func.id == "exp" and not argument.has(x):
                    if not argument.is_Rational or abs(argument) > 100:
                        refuser()
                return fonctions[noeud.func.id](
                    argument,
                    evaluate=False
                )

        raise ValueError(
            tr("Expression ou symbole non autorisé.", "Expression or symbol not allowed.")
        )

    return convertir(arbre.body)

