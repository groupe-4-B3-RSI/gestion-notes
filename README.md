##Welcome dans le ReadMe

# lien

https://groupe-4-B3-RSI.github.io/gestion-notes/

# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

```bash
python -m venv .venv
# Windows (Git Bash) : source .venv/Scripts/activate
# Linux / macOS      : source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

### Gérer les notes

Ouvrez le menu interactif pour ajouter, consulter, modifier ou supprimer des étudiants et afficher le classement :

```bash
python -m gestion_notes donnees/mes-notes.csv --gerer
```

Chaque changement est enregistré immédiatement dans le fichier CSV. Si le fichier n'existe pas, il est créé au premier ajout. Entrez plusieurs notes séparées par des points-virgules, par exemple `12;14,5;16`. Pour modifier les notes d'un étudiant, remplacez sa liste entière. Les notes doivent être comprises entre 0 et 20.

Le mode de calcul classique reste disponible avec la commande d'origine :

```bash
python -m gestion_notes donnees/mes-notes.csv
```

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier          | Contenu                                                          |
| ---------------- | ---------------------------------------------------------------- |
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/`         | les tests pytest                                                 |
| `donnees/`       | un fichier de notes d'exemple                                    |
| `site/`          | le modèle de la page GitHub Pages du projet                      |
| `outils/`        | création des labels, milestones et issues ; génération du site   |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

Suivi du projet : [Tableau Projects](https://github.com/orgs/groupe-4-B3-RSI/projects/1)
Documentation : [Wiki du projet](https://github.com/groupe-4-B3-RSI/gestion-notes/wiki)
