# Améliorations proposées — gestion-notes

## 1. Interface et CSS

- Rendre le site lisible sur téléphone : tableau défilant ou cartes pour l’équipe, marges et titres adaptatifs.
- Renforcer l’accessibilité : contraste, focus clavier visible et libellés clairs.
- Améliorer la présentation du classement et des messages d’erreur.
- Fichiers : `site/style.css`, `site/index.html`.

## 2. Saisie CSV et code

- Valider chaque ligne : nom présent, notes numériques entre 0 et 20, erreurs indiquant le numéro de ligne.
- Signaler les noms en double au lieu d’écraser silencieusement leurs notes.
- Afficher des erreurs simples dans la commande si le fichier manque ou est mal formé.
- Ajouter une option pour calculer la moyenne pondérée et définir comment fournir les coefficients dans le CSV.
- Fichiers : `gestion_notes/lecture.py`, `gestion_notes/__main__.py`, `gestion_notes/export.py`.

## 3. Calculs et vérifications

- Gérer les listes de notes vides pour la moyenne, l’écart et la médiane.
- Refuser les coefficients négatifs ou nuls et les notes hors plage dans la moyenne pondérée.
- Décider comment attribuer les rangs ex æquo : rangs consécutifs (1, 2, 3) ou compétition (1, 1, 3).
- Ajouter des tests pour les CSV invalides, doublons, valeurs limites, listes vides et coefficients incorrects.
- Corriger `.github/workflows/release.yml` : retirer les balises Markdown ```` ```yaml ```` et ```` ``` ```` autour du YAML.
- Fichiers : `gestion_notes/notes.py`, `gestion_notes/stats.py`, `gestion_notes/classement.py`, `tests/`, `.github/workflows/release.yml`.
