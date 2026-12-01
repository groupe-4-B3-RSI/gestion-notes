from operator import itemgetter

from gestion_notes.notes import moyenne


def classer(etudiants: dict, competition: bool = False) -> list:
    """Classe les étudiants par moyenne décroissante.

    En cas d'égalité (ex aequo), les étudiants sont triés par ordre alphabétique
    croissant sur leur nom.

    Par défaut (``competition=False``), les rangs sont consécutifs (1, 2, 3).
    Si ``competition=True``, les ex aequo partagent le même rang (1, 1, 3).
    """
    lignes = [(nom, moyenne(notes)) for nom, notes in etudiants.items()]
    lignes.sort(key=itemgetter(0))
    lignes.sort(key=itemgetter(1), reverse=True)

    if not competition:
        return [(rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)]

    resultat = []
    rang_courant = 1
    for i, (nom, moy) in enumerate(lignes):
        if i > 0 and moy < lignes[i - 1][1]:
            rang_courant = i + 1
        resultat.append((rang_courant, nom, moy))
    return resultat
