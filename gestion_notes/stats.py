"""Statistiques simples sur une liste de notes."""


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    if not notes:
        raise ValueError("La liste des notes ne peut pas être vide.")
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    if not notes:
        raise ValueError("La liste des notes ne peut pas être vide.")
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2
