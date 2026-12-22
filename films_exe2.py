import json
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        for nom in ("titre", "realisateur"):
            valeur = getattr(self, nom)
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne peut pas être vide.")
        if type(self.annee) is not int:
            raise TypeError("annee doit être un entier.")
        if type(self.note) not in (int, float):
            raise TypeError("note doit être un nombre.")
        if not 0 <= self.note <= 10:
            raise ValueError("note doit être entre 0 et 10.")

    def __lt__(self, autre):              # ordre naturel : la note
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    def est_classique(self):
        return self.annee < 2000

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        return cls(**json.loads(texte))


class Favoris:
    def __init__(self):
        self.films = []

    def ajouter(self, film):
        if film not in self.films:        # pas de doublon
            self.films.append(film)

    def to_json(self):
        return json.dumps([asdict(f) for f in self.films], ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        favoris = cls()
        for donnees in json.loads(texte):
            favoris.ajouter(Film(**donnees))
        return favoris


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    favoris = Favoris()
    favoris.ajouter(Film("Inception", "Christopher Nolan", 2010, 8.8))
    favoris.ajouter(Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2))
    for film in sorted(favoris.films):
        print(film.to_json(), "| classique :", film.est_classique())
