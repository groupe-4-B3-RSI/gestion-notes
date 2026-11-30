"""Calcul des moyennes et des mentions."""


def moyenne(notes):
    """Moyenne arithmétique d'une liste de notes sur 20."""
    if not notes:
        raise ValueError("La liste des notes ne peut pas être vide.")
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
    if not notes_coefficients:
        raise ValueError("La liste des notes ne peut pas être vide.")

    total_points = 0.0
    total_coefs = 0.0
    for note, coef in notes_coefficients:
        if not (0 <= note <= 20):
            raise ValueError(f"Note hors plage [0, 20] : {note}")
        if coef <= 0:
            raise ValueError(f"Le coefficient doit être strictement positif : {coef}")
        total_points += note * coef
        total_coefs += coef

    return round(total_points / total_coefs, 2)
