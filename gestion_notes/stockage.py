"""Persistence CSV des dossiers étudiants."""
import csv
import os
import tempfile
from pathlib import Path


def enregistrer_csv(chemin: str | Path, etudiants: dict[str, list[float]]) -> None:
    """Enregistre les notes sans laisser de fichier partiellement écrit."""
    fichier = Path(chemin)
    fichier.parent.mkdir(parents=True, exist_ok=True)
    temporaire = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            dir=fichier.parent,
            prefix=f".{fichier.name}.",
            suffix=".tmp",
            delete=False,
        ) as sortie:
            temporaire = Path(sortie.name)
            writer = csv.writer(sortie, delimiter=";")
            writer.writerow(["# nom", "notes sur 20"])
            for nom, notes in etudiants.items():
                writer.writerow([nom, *(f"{note:g}" for note in notes)])
        os.replace(temporaire, fichier)
    finally:
        if temporaire is not None and temporaire.exists():
            temporaire.unlink()
