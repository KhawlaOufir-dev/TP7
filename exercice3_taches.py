"""Exercice 3 - Gestion de tâches professionnelles avec des mixins."""

from copy import deepcopy
from datetime import datetime


class ValidationMixin:
    """Valide les données obligatoires d'une tâche."""

    def valider_titre(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire")
        return True


class HistoriqueMixin:
    """Conserve les anciennes descriptions avant chaque modification."""

    def __init__(self, *args, **kwargs):
        self.historique = []
        super().__init__(*args, **kwargs)

    def enregistrer_ancienne_description(self):
        self.historique.append({
            "date": datetime.now(),
            "description": deepcopy(self.description)
        })


class JournalisationMixin:
    """Journalise les actions réalisées sur une tâche."""

    def journaliser(self, action):
        timestamp = datetime.now()
        print(f"[Journal] {timestamp}: {action}")
        return timestamp


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Représente une tâche professionnelle."""

    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.historique = []

        self.valider_titre()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.valider_titre()
        if not isinstance(description, str) or not description.strip():
            raise ValueError("La description ne peut pas être vide")

        self.enregistrer_ancienne_description()
        self.description = description
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")
        return True

    def afficher_historique(self):
        if not self.historique:
            print("Aucune ancienne version enregistrée.")
            return []

        for numero, version in enumerate(self.historique, start=1):
            print(
                f"Version {numero} - {version['date']}: "
                f"{version['description']}"
            )
        return self.historique


if __name__ == "__main__":
    tache = Tache("Préparer le rapport", "Rassembler les informations")
    tache.mettre_a_jour("Rédiger la première version")
    tache.mettre_a_jour("Relire et finaliser le rapport")
    tache.afficher_historique()
