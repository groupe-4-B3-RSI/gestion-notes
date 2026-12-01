import pytest

from gestion_notes.stats import ecart, mediane


def test_ecart():
    assert ecart([8, 12, 17]) == 9
    assert ecart([12]) == 0


def test_ecart_liste_vide():
    with pytest.raises(ValueError):
        ecart([])


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11
    assert mediane([15]) == 15


def test_mediane_liste_vide():
    with pytest.raises(ValueError):
        mediane([])
