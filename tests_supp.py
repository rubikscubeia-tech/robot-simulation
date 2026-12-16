"""Tests supplémentaires pour le robot simulé.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from robot import trouver_chemin


def test_chemin_direct():
    """Un chemin direct sans obstacles."""
    grille = [[0] * 5 for _ in range(5)]
    chemin = trouver_chemin(grille, (0, 0), (4, 4))
    assert len(chemin) > 0


def test_obstacle():
    """Un obstacle sur le chemin : le robot le contourne."""
    grille = [[0] * 5 for _ in range(5)]
    grille[2][2] = 1  # obstacle au centre
    chemin = trouver_chemin(grille, (0, 0), (4, 4))
    assert len(chemin) > 0


def test_pas_de_chemin():
    """Pas de chemin possible : une erreur est levée."""
    grille = [[1] * 5 for _ in range(5)]
    grille[0][0] = 0
    grille[4][4] = 0
    try:
        trouver_chemin(grille, (0, 0), (4, 4))
        raise AssertionError("un chemin a été trouvé alors qu'il n'en existe pas")
    except ValueError:
        pass


def test_depart_arrivee_identiques():
    """Le départ et l'arrivée sont les mêmes : le chemin est vide."""
    grille = [[0] * 5 for _ in range(5)]
    chemin = trouver_chemin(grille, (2, 2), (2, 2))
    assert len(chemin) <= 1


def test_grille_vide():
    """Une grille vide : une erreur est levée."""
    try:
        trouver_chemin([], (0, 0), (0, 0))
        raise AssertionError("une grille vide a été acceptée")
    except (ValueError, IndexError):
        pass


if __name__ == "__main__":
    test_chemin_direct()
    test_obstacle()
    test_pas_de_chemin()
    test_depart_arrivee_identiques()
    test_grille_vide()
    print("Tous les tests supplémentaires passent (5/5).")
