import csv
from pathlib import Path


def lire_csv(chemin: str | Path) -> dict[str, list[float]]:
    """Lit un fichier CSV (nom, note1, note2, ...) et valide chaque ligne."""
    fichier = Path(chemin)
    if not fichier.exists():
        raise FileNotFoundError(f"Fichier introuvable : {chemin}")

    etudiants: dict[str, list[float]] = {}
    with fichier.open(encoding="utf-8", newline="") as f:
        lecteur = csv.reader(f)
        next(lecteur, None)  # Ignorer l'en-tête
        for num_ligne, ligne in enumerate(lecteur, start=2):
            if not ligne or all(c.strip() == "" for c in ligne):
                continue
            nom = ligne.__getitem__(0).strip()
            if not nom:
                raise ValueError(f"Ligne {num_ligne} : le nom de l'étudiant est manquant.")
            if nom in etudiants:
                raise ValueError(f"Ligne {num_ligne} : étudiant en double ({nom}).")
            if len(ligne) < 2:
                raise ValueError(f"Ligne {num_ligne} : aucune note fournie pour {nom}.")

            notes: list[float] = []
            for brut in ligne[1:]:
                texte = brut.strip()
                if not texte:
                    continue
                try:
                    val = float(texte)
                except ValueError as err:
                    raise ValueError(
                        f"Ligne {num_ligne} : note invalide '{texte}' pour {nom}."
                    ) from err
                if val < 0 or val > 20:
                    raise ValueError(
                        f"Ligne {num_ligne} : note hors bornes ({val}) pour {nom} (attendu 0..20)."
                    )
                notes.append(val)

            if not notes:
                raise ValueError(f"Ligne {num_ligne} : aucune note valide pour {nom}.")
            etudiants[nom] = notes

    return etudiants


def lire_csv_pondere(chemin: str | Path) -> dict[str, list[tuple[float, float]]]:
    """Lit un CSV où chaque note peut s'écrire 'note:coef' (ex: 14:2) ou 'note' (coef 1)."""
    fichier = Path(chemin)
    if not fichier.exists():
        raise FileNotFoundError(f"Fichier introuvable : {chemin}")

    etudiants: dict[str, list[tuple[float, float]]] = {}
    with fichier.open(encoding="utf-8", newline="") as f:
        lecteur = csv.reader(f)
        next(lecteur, None)
        for num_ligne, ligne in enumerate(lecteur, start=2):
            if not ligne or all(c.strip() == "" for c in ligne):
                continue
            nom = ligne.__getitem__(0).strip()
            if not nom:
                raise ValueError(f"Ligne {num_ligne} : le nom de l'étudiant est manquant.")
            if nom in etudiants:
                raise ValueError(f"Ligne {num_ligne} : étudiant en double ({nom}).")

            couples: list[tuple[float, float]] = []
            for brut in ligne[1:]:
                texte = brut.strip()
                if not texte:
                    continue
                if ":" in texte:
                    part_note, part_coef = texte.split(":", 1)
                else:
                    part_note, part_coef = texte, "1"
                try:
                    note = float(part_note)
                    coef = float(part_coef)
                except ValueError as err:
                    raise ValueError(
                        f"Ligne {num_ligne} : format invalide '{texte}' pour {nom}."
                    ) from err
                if note < 0 or note > 20 or coef <= 0:
                    raise ValueError(
                        f"Ligne {num_ligne} : note (0..20) ou coefficient (>0) invalide pour {nom}."
                    )
                couples.append((note, coef))

            if not couples:
                raise ValueError(f"Ligne {num_ligne} : aucune note valide pour {nom}.")
            etudiants[nom] = couples

    return etudiants
