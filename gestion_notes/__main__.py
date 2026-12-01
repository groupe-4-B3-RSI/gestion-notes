import argparse
from operator import itemgetter
import sys

from gestion_notes import export
from gestion_notes.classement import classer
from gestion_notes.lecture import lire_csv, lire_csv_pondere
from gestion_notes.notes import mention, moyenne_ponderee


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Calcul des moyennes et du classement.")
    parser.add_argument("fichier", help="Chemin vers le fichier CSV de notes")
    parser.add_argument("--export", help="Chemin du fichier CSV de sortie")
    parser.add_argument(
        "--pondere",
        action="store_true",
        help="Active la moyenne pondérée (format note:coef dans le CSV)",
    )
    args = parser.parse_args(argv)

    try:
        if args.pondere:
            donnees = lire_csv_pondere(args.fichier)
            lignes = [
                (nom, moyenne_ponderee(couples)) for nom, couples in donnees.items()
            ]
            lignes.sort(key=itemgetter(0))
            lignes.sort(key=itemgetter(1), reverse=True)
            resultat = [
                (rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)
            ]
        else:
            etudiants = lire_csv(args.fichier)
            resultat = classer(etudiants)
    except (FileNotFoundError, ValueError, OSError) as err:
        print(f"Erreur : {err}", file=sys.stderr)
        return 1

    for rang, nom, moy in resultat:
        print(f"{rang}. {nom} : {moy:.2f} ({mention(moy)})")

    if args.export:
        fn_export = getattr(export, "exporter_csv", getattr(export, "exporter", None))
        if fn_export:
            fn_export(resultat, args.export)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
