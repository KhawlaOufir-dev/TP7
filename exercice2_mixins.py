"""Exercice 2 - Mixins de sérialisation, historique et journalisation."""

import json
from copy import deepcopy
from datetime import datetime


class Serializable:
    """Convertit un objet métier en JSON et inversement."""

    def to_json(self):
        donnees = {
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if cle != "historique"
        }
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


class Historisable:
    """Enregistre des copies des états successifs de l'objet."""

    def __init__(self, *args, **kwargs):
        self.historique = []
        super().__init__(*args, **kwargs)

    def enregistrer_etat(self):
        etat = deepcopy({
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if cle != "historique"
        })
        self.historique.append({
            "date": datetime.now(),
            "etat": etat
        })


class Journalisable:
    """Affiche une trace horodatée d'une action."""

    def journaliser(self, message):
        timestamp = datetime.now()
        print(f"[Journal] {timestamp}: {message}")
        return timestamp


class Contrat(Serializable, Historisable, Journalisable):
    """Contrat métier doté de capacités optionnelles via des mixins."""

    def __init__(self, id, description):
        if not isinstance(id, int) or id <= 0:
            raise ValueError("L'identifiant doit être un entier positif")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("La description ne peut pas être vide")

        self.id = id
        self.description = description
        self.historique = []

    def modifier(self, nouvelle_desc):
        if not isinstance(nouvelle_desc, str) or not nouvelle_desc.strip():
            raise ValueError("La nouvelle description ne peut pas être vide")
        if nouvelle_desc == self.description:
            self.journaliser(f"Aucune modification du contrat {self.id}")
            return False

        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.journaliser(f"Modification du contrat {self.id}")
        return True


if __name__ == "__main__":
    contrat = Contrat(1, "Initial")
    contrat.modifier("Révisé")
    print(contrat.to_json())
