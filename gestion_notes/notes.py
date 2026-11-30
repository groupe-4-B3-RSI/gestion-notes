"""Calcul des moyennes et des mentions."""


def moyenne(notes):
    """Moyenne arithmétique d'une liste de notes sur 20."""
    return round(sum(notes) / len(notes), 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    return "Très bien"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10

def moyenne_ponderee(notes_coefficients):
    """Moyenne pondérée : reçoit une liste de tuples (note, coefficient).

    Exemple :
        >>> moyenne_ponderee([(12, 2), (16, 3)])
        14.4
    """
    total_points = sum(note * coef for note, coef in notes_coefficients)
    total_coefs = sum(coef for _, coef in notes_coefficients)
    if total_coefs == 0:
        raise ValueError("La somme des coefficients ne peut pas être zéro.")
    return round(total_points / total_coefs, 2)
