# Calculatrice simple en Python

def additionner(a, b):
    """Retourne la somme de a et b."""
    return a + b

def soustraire(a, b):
    """Retourne la différence de a et b."""
    return a - b

def multiplier(a, b):
    """Retourne le produit de a et b."""
    return a * b

def diviser(a, b):
    """Retourne le quotient de a et b."""
    if b == 0:
        return "Erreur : division par zéro"
    return a / b


if __name__ == "__main__":
    print("=== Calculatrice ===")
    print(f"3 + 5 = {additionner(3, 5)}")
    print(f"10 - 4 = {soustraire(10, 4)}")
    print(f"6 x 7 = {multiplier(6, 7)}")
    print(f"15 / 3 = {diviser(15, 3)}")
