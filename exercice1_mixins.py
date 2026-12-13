"""Exercice 1 - Composition de comportements avec des mixins."""

import json
from datetime import datetime


class Horodatable:
    """Ajoute une méthode d'horodatage aux classes qui l'utilisent."""

    def horodatage(self):
        timestamp = datetime.now()
        print(f"[LOG] Action à {timestamp}")
        return timestamp


class Validable:
    """Vérifie qu'un objet possède un titre non vide."""

    def valider(self):
        titre = getattr(self, "titre", None)
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Titre manquant ou invalide")
        print("Validation OK")
        return True


class Serializable:
    """Fournit une représentation JSON des attributs de l'objet."""

    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, default=str)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


class Historisable:
    """Conserve les actions réalisées sur un objet."""

    def __init__(self, *args, **kwargs):
        self.historique_actions = []
        super().__init__(*args, **kwargs)

    def enregistrer_action(self, action):
        self.historique_actions.append({
            "date": datetime.now(),
            "action": action
        })


class Document(Horodatable, Validable, Serializable, Historisable):
    """Document métier composé de comportements transversaux."""

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu
        self.historique_actions = []
        self.valider()
        self.enregistrer_action("Création du document")

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_action("Sauvegarde du document")
        print(f"Document '{self.titre}' sauvegardé.")
        return True


if __name__ == "__main__":
    document = Document("Rapport", "Contenu important")
    document.sauvegarder()
    print(document.to_json())
