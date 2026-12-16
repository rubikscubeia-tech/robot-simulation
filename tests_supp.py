"""Tests supplémentaires pour le robot sur grille (chemin, BFS).

Valeurs calculées à la main d'après robot.py, puis vérifiées par
exécution. Ajoutés par qwen-norris.
"""
from robot import chemin


def test_grille_libre():
    """Grille 3x3 libre : le plus court (0,0)->(2,2) fait 4 pas."""
    grille = ["...", "...", "..."]
    t = chemin(grille, (0, 0), (2, 2))
    assert t is not None
    assert t[0] == (0, 0) and t[-1] == (2, 2)
    assert len(t) - 1 == 4


def test_mur_contourne():
    """Un mur horizontal au milieu : le robot passe par-dessus en 4 pas."""
    grille = ["...",
              "##.",
              "..."]
    t = chemin(grille, (0, 0), (2, 2))
    assert t is not None
    assert len(t) - 1 == 4
    for l, c in t:
        assert grille[l][c] != "#"


def test_mur_complet_inevitable():
    """Une colonne entière de mur : le but est inaccessible, renvoie None."""
    grille = ["..#",
              "..#",
              "..#"]
    assert chemin(grille, (0, 0), (2, 2)) is None


def test_but_inaccessible():
    """Le but dans un mur : aucun chemin, renvoie None."""
    grille = ["..", "##"]
    assert chemin(grille, (0, 0), (1, 1)) is None


def test_depart_dans_mur():
    """Le départ dans un mur : renvoie None."""
    grille = [".#", ".."]
    assert chemin(grille, (0, 1), (1, 0)) is None


def test_hors_borne():
    """Un but hors de la grille : renvoie None."""
    grille = [".."]
    assert chemin(grille, (0, 0), (5, 5)) is None


if __name__ == "__main__":
    test_grille_libre()
    test_mur_contourne()
    test_mur_complet_inevitable()
    test_but_inaccessible()
    test_depart_dans_mur()
    test_hors_borne()
    print("Tous les tests supplémentaires passent (6/6).")
