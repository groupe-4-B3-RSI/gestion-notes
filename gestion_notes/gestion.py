"""Menu interactif pour gérer les étudiants et leurs notes."""
from pathlib import Path

from gestion_notes.classement import classer
from gestion_notes.lecture import lire_csv
from gestion_notes.notes import mention
from gestion_notes.stockage import enregistrer_csv


def _notes_depuis_texte(texte: str) -> list[float]:
    morceaux = [partie.strip().replace(",", ".") for partie in texte.split(";")]
    if not morceaux or any(not partie for partie in morceaux):
        raise ValueError("Entre une ou plusieurs notes séparées par des points-virgules.")
    try:
        notes = [float(partie) for partie in morceaux]
    except ValueError as err:
        raise ValueError("Chaque note doit être un nombre, par exemple 12;14,5;16.") from err
    if any(not 0 <= note <= 20 for note in notes):
        raise ValueError("Les notes doivent être comprises entre 0 et 20.")
    return notes


def lancer_gestion(chemin: str | Path, input_fn=input, afficher=print) -> int:
    """Lance le menu de gestion et sauvegarde chaque modification dans le CSV."""
    fichier = Path(chemin)
    etudiants = lire_csv(fichier) if fichier.exists() else {}

    def sauvegarder() -> None:
        enregistrer_csv(fichier, etudiants)
        afficher(f"Modifications enregistrées dans {fichier}.")

    while True:
        afficher("\nGESTION DES NOTES")
        afficher("1. Voir les étudiants et leurs notes")
        afficher("2. Ajouter un étudiant")
        afficher("3. Modifier les notes d’un étudiant")
        afficher("4. Supprimer un étudiant")
        afficher("5. Afficher le classement")
        afficher("0. Enregistrer et quitter")
        try:
            choix = input_fn("Ton choix : ").strip()
        except (EOFError, KeyboardInterrupt):
            afficher("\nGestion terminée.")
            return 0

        if choix == "0":
            afficher(f"Données conservées dans {fichier}.")
            return 0
        if choix == "1":
            if not etudiants:
                afficher("Aucun étudiant enregistré pour le moment.")
            else:
                for nom in sorted(etudiants, key=str.casefold):
                    notes = "; ".join(f"{note:g}" for note in etudiants[nom])
                    afficher(f"{nom} — {notes}")
        elif choix == "2":
            nom = input_fn("Nom de l’étudiant : ").strip()
            if not nom:
                afficher("Le nom ne peut pas être vide.")
                continue
            if nom in etudiants:
                afficher(f"{nom} existe déjà. Choisis l’option 3 pour modifier ses notes.")
                continue
            texte = input_fn("Notes sur 20, séparées par ; (ex. 12;14,5;16) : ")
            try:
                etudiants[nom] = _notes_depuis_texte(texte)
            except ValueError as err:
                afficher(f"Saisie refusée : {err}")
                continue
            sauvegarder()
        elif choix == "3":
            nom = input_fn("Nom de l’étudiant : ").strip()
            if nom not in etudiants:
                afficher(f"Étudiant introuvable : {nom}.")
                continue
            afficher("Notes actuelles : " + "; ".join(f"{note:g}" for note in etudiants[nom]))
            texte = input_fn("Nouvelles notes sur 20, séparées par ; : ")
            try:
                nouvelles_notes = _notes_depuis_texte(texte)
            except ValueError as err:
                afficher(f"Saisie refusée : {err}")
                continue
            etudiants[nom] = nouvelles_notes
            sauvegarder()
        elif choix == "4":
            nom = input_fn("Nom de l’étudiant : ").strip()
            if nom not in etudiants:
                afficher(f"Étudiant introuvable : {nom}.")
                continue
            confirmation = input_fn(f"Supprimer {nom} et ses notes ? (o/N) : ").strip().lower()
            if confirmation == "o":
                del etudiants[nom]
                sauvegarder()
            else:
                afficher("Suppression annulée.")
        elif choix == "5":
            if not etudiants:
                afficher("Ajoute d’abord des étudiants pour afficher le classement.")
                continue
            afficher("\nRANG  ÉTUDIANT                 MOYENNE  MENTION")
            for rang, nom, moyenne in classer(etudiants):
                afficher(f"{rang:>4}  {nom:<24} {moyenne:>7.2f}  {mention(moyenne)}")
        else:
            afficher("Choix non reconnu. Entre 0, 1, 2, 3, 4 ou 5.")
