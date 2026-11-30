# Guide de contribution — gestion-notes

## Prérequis

- Python ≥ 3.10
- Git ≥ 2.40
- GitHub CLI (`gh`) : [cli.github.com](https://cli.github.com)

## Cloner le projet et installer les dépendances

```bash
git clone https://github.com/groupe-4-B3-RSI/gestion-notes.git
cd gestion-notes
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate

pip install -e ".[dev]"
```

## Activer les hooks Git partagés

```bash
git config core.hooksPath .githooks
```

> **Windows** : les hooks sont des scripts shell. Git for Windows les exécute via bash.
> Les fins de ligne sont gérées automatiquement par `.gitattributes`.

## Format des commits — Conventional Commits

```
type(scope): description courte en français (max 100 caractères)
```

| Type | Quand l'utiliser |
|------|-----------------|
| `feat` | Nouvelle fonctionnalité |
| `fix` | Correction de bug |
| `docs` | Documentation uniquement |
| `test` | Ajout ou correction de tests |
| `refactor` | Refactorisation (sans changement fonctionnel) |
| `chore` | Maintenance, configuration |
| `ci` | Workflows GitHub Actions |

**Exemples corrects :**
```
feat(notes): ajouter le calcul de la moyenne pondérée
fix(classement): corriger le tri des étudiants ex aequo
docs(wiki): mettre à jour le journal des incidents
chore(release): passer à la version 1.0.0
```

## Workflow GitFlow — étapes pour chaque tâche

```bash
# 1. Toujours partir de develop à jour
git switch develop && git pull

# 2. Créer une branche nommée feature/<numéro>-<sujet>
git switch -c feature/8-moyenne-ponderee

# 3. Travailler et commiter de façon atomique
git add nom_du_fichier.py
git commit -m "feat(notes): ajouter le calcul de la moyenne pondérée"

# 4. Nettoyer l'historique avant la PR (supprimer les commits "wip")
git rebase -i develop

# 5. Pousser et ouvrir la PR vers develop
git push -u origin feature/8-moyenne-ponderee
gh pr create --base develop --title "feat(notes): moyenne pondérée" --fill
```

## Règles de revue

- Toute PR doit être relue par **au moins un autre membre de l'équipe**
- Le relecteur laisse **au moins un commentaire** (même positif)
- Délai de réponse maximum : **24 heures**
- **On ne fusionne jamais sa propre PR**

## Règles strictes (jamais transgresser)

- ❌ Pas de `git push` direct sur `main` ou `develop`
- ❌ Pas de `git push --force` sur une branche partagée
- ❌ Pas de secrets (tokens, mots de passe, clés) dans le code
- ❌ Pas de fichiers générés (`.venv/`, `__pycache__/`, `dist/`, `_site/`)

## Travail en binôme sur la même machine

Ajouter à la fin du message de commit :
```
feat(notes): ajouter la moyenne pondérée

Co-authored-by: Prénom Nom <email@exemple.com>
```

## Lancer les vérifications en local

```bash
pytest -v          # tests unitaires
ruff check .       # vérification du style
```
