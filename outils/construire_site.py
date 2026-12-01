"""Génère le site GitHub Pages du projet dans _site/.

Usage : python outils/construire_site.py
La version vient du dernier tag (git describe), la liste des changements des
messages de commit depuis le tag précédent, l'équipe du fichier EQUIPE.md.
En local comme dans GitHub Actions, le dépôt doit être cloné avec ses tags
(actions/checkout avec fetch-depth: 0).
"""
import datetime
import html
import os
import re
import shutil
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "_site"
TYPES = {"feat": "Nouveautés", "fix": "Corrections", "docs": "Documentation"}


def git(*args):
    r = subprocess.run(["git", *args], cwd=RACINE, capture_output=True, text=True, check=False)
    return r.stdout.strip() if r.returncode == 0 else ""


def version_et_precedente():
    tags = git("tag", "--list", "v*", "--sort=-v:refname").split()
    if not tags:
        return "version de développement", ""
    return tags[0], (tags[1] if len(tags) > 1 else "")


def changements(version, precedente):
    if not version.startswith("v"):
        intervalle = ["HEAD"]
    else:
        intervalle = [f"{precedente}..{version}"] if precedente else [version]
    sujets = git("log", *intervalle, "--no-merges", "--pretty=%s").splitlines()
    groupes = {}
    for s in sujets:
        type_ = s.split(":", 1)[0].split("(", 1)[0].rstrip("!")
        groupes.setdefault(TYPES.get(type_, "Autres changements"), []).append(s)
    if not groupes:
        return "<p>Aucun changement enregistré.</p>"
    blocs = []
    for titre in list(TYPES.values()) + ["Autres changements"]:
        if titre in groupes:
            items = "".join(f"<li><code>{html.escape(s)}</code></li>" for s in groupes[titre])
            blocs.append(f"<h3>{titre}</h3><ul>{items}</ul>")
    return "\n".join(blocs)


def equipe():
    texte = (RACINE / "EQUIPE.md").read_text(encoding="utf-8")
    lignes = [ligne for ligne in texte.splitlines() if ligne.startswith("|")]
    if len(lignes) < 3:
        return "<p>Équipe non renseignée.</p>"
    cellules = [[c.strip() for c in ligne.strip("|").split("|")] for ligne in lignes]
    entete, donnees = cellules[0], [c for c in cellules[2:] if any(c)]
    th = "".join(f"<th>{html.escape(c)}</th>" for c in entete)
    trs = ""
    for ligne in donnees:
        cellules_ligne = []
        for index, cellule in enumerate(ligne):
            contenu = html.escape(cellule)
            if index == 0 and len(ligne) > 1:
                login = ligne[1].strip().removeprefix("@").strip()
                if re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", login):
                    contenu = (
                        f'<a href="https://github.com/{login}" '
                        f'target="_blank" rel="noopener noreferrer">{contenu}</a>'
                    )
            cellules_ligne.append(f"<td>{contenu}</td>")
        trs += "<tr>" + "".join(cellules_ligne) + "</tr>"
    return f"<table><tr>{th}</tr>{trs}</table>"


def main():
    version, precedente = version_et_precedente()
    depot = os.environ.get("GITHUB_REPOSITORY", "organisation/depot")
    valeurs = {
        "VERSION": html.escape(version),
        "URL_RELEASE": f"https://github.com/{depot}/releases/latest",
        "CHANGEMENTS": changements(version, precedente),
        "EQUIPE": equipe(),
        "DATE": datetime.datetime.now(datetime.timezone.utc).strftime("%d/%m/%Y"),
    }
    page = (RACINE / "site" / "index.html").read_text(encoding="utf-8")
    for cle, val in valeurs.items():
        page = page.replace("{{" + cle + "}}", val)
    shutil.rmtree(SORTIE, ignore_errors=True)
    SORTIE.mkdir()
    (SORTIE / "index.html").write_text(page, encoding="utf-8")
    shutil.copy(RACINE / "site" / "style.css", SORTIE / "style.css")
    shutil.copy(RACINE / "site" / "automatisation-ia.html", SORTIE / "automatisation-ia.html")
    print(f"Site généré dans {SORTIE} (version {version})")


if __name__ == "__main__":
    main()
