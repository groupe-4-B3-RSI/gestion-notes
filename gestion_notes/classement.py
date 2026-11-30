from operator import itemgetter

from gestion_notes.notes import moyenne


def classer(etudiants: dict) -> list:
    """Classe les étudiants par moyenne décroissante.

    En cas d'égalité (ex aequo), les étudiants sont triés par ordre alphabétique
    croissant sur leur nom.
    """
    lignes = [(nom, moyenne(notes)) for nom, notes in etudiants.items()]
    lignes.sort(key=itemgetter(0))
    lignes.sort(key=itemgetter(1), reverse=True)
    return [(rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)]
