import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_moyenne_valeurs_limites():
    assert moyenne([0, 20]) == 10.0
    assert moyenne([0, 0]) == 0.0
    assert moyenne([20, 20]) == 20.0


def test_mentions():
    assert mention(0) == "Ajourné"
    assert mention(8) == "Ajourné"
    assert mention(9.99) == "Ajourné"
    assert mention(10) == "Passable"
    assert mention(11.99) == "Passable"
    assert mention(12) == "Assez bien"
    assert mention(13.99) == "Assez bien"
    assert mention(14) == "Bien"
    assert mention(15.99) == "Bien"
    assert mention(16) == "Très bien"
    assert mention(20) == "Très bien"


def test_admis():
    assert admis(10)
    assert admis(20)
    assert not admis(9.99)
    assert not admis(0)
