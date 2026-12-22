import json
import sys
from collections import namedtuple
from dataclasses import FrozenInstanceError, asdict, dataclass, replace


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        """Retourne une copie avec un nouveau prix."""
        return replace(self, prix=prix_reduit)

    def __lt__(self, autre):              # comparaison selon le prix
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


def livre_depuis_json(texte):
    return Livre(**json.loads(texte))


LivreTuple = namedtuple("LivreTuple", "titre auteur annee prix")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    print("\n--- Extensions ---")
    solde = livre.promo(5.0)
    print("Original :", livre.prix, "| Promo :", solde.prix)
    print("Rechargé identique :", livre_depuis_json(livre.to_json()) == livre)

    autre = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 7.50)
    for l in sorted([livre, autre]):
        print(f"{l.titre} : {l.prix:.2f} €")

    print("\n--- Immutabilité et namedtuple ---")
    try:
        livre.prix = 1.0
    except FrozenInstanceError as e:
        print("Modification refusée :", e)
    t = LivreTuple("1984", "George Orwell", 1949, 9.90)
    print(t)
    print("Accès par indice :", t[0])
