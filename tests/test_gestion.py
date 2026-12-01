from gestion_notes.gestion import lancer_gestion
from gestion_notes.lecture import lire_csv


def test_menu_cree_et_sauvegarde_un_etudiant(tmp_path):
    fichier = tmp_path / "notes.csv"
    choix = iter(["2", "Nadia Essomba", "12;14,5;16", "0"])
    messages = []

    assert lancer_gestion(fichier, input_fn=lambda _: next(choix), afficher=messages.append) == 0
    assert lire_csv(fichier) == {"Nadia Essomba": [12.0, 14.5, 16.0]}
    assert any("enregistrées" in message for message in messages)


def test_menu_modifie_et_supprime_un_etudiant(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Nadia;12;14\n", encoding="utf-8")
    choix = iter(["3", "Nadia", "16;18", "4", "Nadia", "o", "0"])

    assert lancer_gestion(fichier, input_fn=lambda _: next(choix), afficher=lambda _: None) == 0
    assert lire_csv(fichier) == {}


def test_menu_refuse_les_notes_hors_plage(tmp_path):
    fichier = tmp_path / "notes.csv"
    choix = iter(["2", "Nadia", "21", "0"])
    messages = []

    assert lancer_gestion(fichier, input_fn=lambda _: next(choix), afficher=messages.append) == 0
    assert not fichier.exists()
    assert any("comprises entre 0 et 20" in message for message in messages)
