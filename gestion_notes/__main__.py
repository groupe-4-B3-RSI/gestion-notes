"""Calcul et gestion interactive des notes d'une promotion."""
import argparse
import sys
from operator import itemgetter

from gestion_notes import export
from gestion_notes.classement import classer
from gestion_notes.gestion import lancer_gestion
from gestion_notes.lecture import lire_csv, lire_csv_pondere
from gestion_notes.notes import mention, moyenne_ponderee


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Calcul et gestion des notes d'une promotion.")
    parser.add_argument("fichier", help="Chemin du CSV de notes à consulter ou gérer")
    parser.add_argument("--gerer", action="store_true", help="Ouvre le menu interactif de gestion")
    parser.add_argument("--export", help="Chemin du fichier CSV du classement")
    parser.add_argument(
        "--pondere",
        action="store_true",
        help="Calcule les moyennes pondérées (format note:coef dans le CSV)",
    )
    args = parser.parse_args(argv)

    try:
        if args.gerer:
            return lancer_gestion(args.fichier)
        if args.pondere:
            donnees = lire_csv_pondere(args.fichier)
            lignes = [(nom, moyenne_ponderee(notes)) for nom, notes in donnees.items()]
            lignes.sort(key=itemgetter(0))
            lignes.sort(key=itemgetter(1), reverse=True)
            resultat = [
                (rang, nom, moyenne) for rang, (nom, moyenne) in enumerate(lignes, start=1)
            ]
        else:
            resultat = classer(lire_csv(args.fichier))
    except (FileNotFoundError, ValueError, OSError) as err:
        print(f"Erreur : {err}", file=sys.stderr)
        return 1

    for rang, nom, moyenne in resultat:
        print(f"{rang}. {nom} : {moyenne:.2f} ({mention(moyenne)})")

    if args.export:
        fn_export = getattr(export, "exporter_csv", getattr(export, "exporter", None))
        if fn_export:
            fn_export(resultat, args.export)
            print(f"Classement exporté dans {args.export}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
