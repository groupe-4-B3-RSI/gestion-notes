from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"

def test_classement_ex_aequo():
    etudiants = {"Zoe": (14.0, 16.0), "Alice": (15.0, 15.0), "Bob": (15.0,)}
    resultat = classer(etudiants)
    assert resultat == [(1, "Alice", 15.0), (2, "Bob", 15.0), (3, "Zoe", 15.0)]
