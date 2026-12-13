"""Tests unitaires de l'exercice 3."""

import unittest
from unittest.mock import patch

from exercice3_taches import Tache


class TestTache(unittest.TestCase):

    def test_creation_et_date(self):
        tache = Tache("Rapport", "Préparer les données")
        self.assertEqual(tache.titre, "Rapport")
        self.assertEqual(tache.description, "Préparer les données")
        self.assertIsNotNone(tache.date_creation)
        self.assertEqual(tache.historique, [])

    def test_titre_obligatoire(self):
        with self.assertRaises(ValueError):
            Tache("", "Description")

        with self.assertRaises(ValueError):
            Tache("   ", "Description")

    def test_mise_a_jour_enregistre_ancienne_description(self):
        tache = Tache("Rapport", "Version initiale")
        tache.mettre_a_jour("Version corrigée")

        self.assertEqual(tache.description, "Version corrigée")
        self.assertEqual(len(tache.historique), 1)
        self.assertEqual(
            tache.historique[0]["description"],
            "Version initiale"
        )

    def test_plusieurs_modifications(self):
        tache = Tache("Rapport", "Version 1")
        tache.mettre_a_jour("Version 2")
        tache.mettre_a_jour("Version 3")

        self.assertEqual(len(tache.historique), 2)
        self.assertEqual(
            [version["description"] for version in tache.historique],
            ["Version 1", "Version 2"]
        )

    def test_description_vide_refusee(self):
        tache = Tache("Rapport", "Version initiale")
        with self.assertRaises(ValueError):
            tache.mettre_a_jour("")

        self.assertEqual(tache.description, "Version initiale")
        self.assertEqual(tache.historique, [])

    def test_afficher_historique_retourne_versions(self):
        tache = Tache("Rapport", "Ancienne")
        tache.mettre_a_jour("Nouvelle")

        with patch("builtins.print"):
            historique = tache.afficher_historique()

        self.assertEqual(len(historique), 1)
        self.assertEqual(historique[0]["description"], "Ancienne")

    @patch("builtins.print")
    def test_journalisation_creation_et_modification(self, mock_print):
        tache = Tache("Rapport", "Initial")
        tache.mettre_a_jour("Mis à jour")

        self.assertGreaterEqual(mock_print.call_count, 2)
        messages = " ".join(str(appel) for appel in mock_print.call_args_list)
        self.assertIn("Création de la tâche", messages)
        self.assertIn("Mise à jour de la tâche", messages)


if __name__ == "__main__":
    unittest.main()
