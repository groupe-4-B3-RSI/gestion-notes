"""Tests de non-régression pour le classement des ex aequo."""
from gestion_notes.classement import classer


def test_ex_aequo_ordre_alphabetique():
    """À moyenne égale, les étudiants doivent être classés de A à Z."""
    etudiants = {"Claire": (15.0, 15.0), "Alice": (15.0, 15.0), "Bob": (15.0, 15.0)}
    resultat = classer(etudiants)
    assert resultat == [
        (1, "Alice", 15.0),
        (2, "Bob", 15.0),
        (3, "Claire", 15.0),
    ]


def test_ex_aequo_parmi_autres_moyennes():
    """Le tri alphabétique ne s'applique qu'à moyenne égale."""
    etudiants = {"Zoe": (18.0,), "Bob": (14.0,), "Alice": (14.0,), "Marc": (10.0,)}
    resultat = classer(etudiants)
    assert resultat == [
        (1, "Zoe", 18.0),
        (2, "Alice", 14.0),
        (3, "Bob", 14.0),
        (4, "Marc", 10.0),
    ]


def test_ex_aequo_rangs_competition():
    """En mode compétition, les ex aequo partagent le même rang (1, 1, 3)."""
    etudiants = {"Zoe": (18.0,), "Bob": (14.0,), "Alice": (14.0,), "Marc": (10.0,)}
    resultat = classer(etudiants, competition=True)
    assert resultat == [
        (1, "Zoe", 18.0),
        (2, "Alice", 14.0),
        (2, "Bob", 14.0),
        (4, "Marc", 10.0),
    ]


def test_classer_dictionnaire_vide():
    """Un dictionnaire vide retourne une liste vide."""
    assert classer({}) == []
