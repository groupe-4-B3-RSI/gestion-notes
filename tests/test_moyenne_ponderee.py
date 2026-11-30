"""Tests pour la fonction moyenne_ponderee."""
import pytest

from gestion_notes.notes import moyenne_ponderee


def test_moyenne_ponderee_deux_matieres():
    """12 avec coef 2 et 16 avec coef 3 -> (12*2 + 16*3) / (2+3) = 14.4"""
    assert moyenne_ponderee([(12, 2), (16, 3)]) == 14.4


def test_moyenne_ponderee_coefficients_egaux():
    """Avec des coefficients identiques, c'est une moyenne simple."""
    assert moyenne_ponderee([(10, 1), (20, 1)]) == 15.0


def test_moyenne_ponderee_une_seule_matiere():
    """Une seule matière -> la note est renvoyée telle quelle."""
    assert moyenne_ponderee([(14, 5)]) == 14.0


def test_moyenne_ponderee_coefficient_zero_leve_erreur():
    """Un coefficient de 0 lève une ValueError."""
    with pytest.raises(ValueError):
        moyenne_ponderee([(10, 0)])


def test_moyenne_ponderee_arrondie_deux_decimales():
    """Le résultat est arrondi à 2 décimales."""
    assert moyenne_ponderee([(11, 1), (14, 2)]) == 13.0
