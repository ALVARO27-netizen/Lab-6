import unittest
from dataclasses import FrozenInstanceError

from films import Favoris, Film


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Matrix", "Wachowski", 1999, 8.7)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 5

    def test_classique(self):
        self.assertTrue(self.film.est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_json(self):
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_comparaison(self):
        self.assertLess(Film("A", "B", 2001, 2), self.film)

    def test_notes_limites(self):
        Film("A", "B", 2001, 0)
        Film("A", "B", 2001, 10)
        for note in (-0.1, 10.1, float("nan")):
            with self.assertRaises(ValueError):
                Film("A", "B", 2001, note)

    def test_valeurs_nulles_et_types(self):
        for args in [(None, "B", 2001, 5), ("A", None, 2001, 5),
                     ("A", "B", "2001", 5), ("A", "B", 2001, None)]:
            with self.assertRaises(TypeError):
                Film(*args)
        with self.assertRaises(ValueError):
            Film("  ", "B", 2001, 5)

    def test_favoris(self):
        favoris = Favoris()
        favoris.ajouter(self.film)
        favoris.ajouter(self.film)
        copie = Favoris.from_json(favoris.to_json())
        self.assertEqual(copie.films, [self.film])


if __name__ == "__main__":
    unittest.main()
