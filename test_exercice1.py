"""Tests unitaires de l'exercice 1."""

import unittest
from unittest.mock import patch

from exercice1_mixins import Document


class TestDocument(unittest.TestCase):

    def test_creation_document(self):
        document = Document("Rapport", "Contenu")
        self.assertEqual(document.titre, "Rapport")
        self.assertEqual(document.contenu, "Contenu")
        self.assertEqual(len(document.historique_actions), 1)

    def test_titre_vide_refuse(self):
        with self.assertRaises(ValueError):
            Document("   ", "Contenu")

    def test_sauvegarder_enregistre_action(self):
        document = Document("Rapport", "Contenu")
        self.assertTrue(document.sauvegarder())
        self.assertEqual(len(document.historique_actions), 2)
        self.assertEqual(
            document.historique_actions[-1]["action"],
            "Sauvegarde du document"
        )

    def test_serialisation_json(self):
        document = Document("Rapport", "Contenu")
        donnees = document.to_json()
        self.assertIn('"titre": "Rapport"', donnees)
        self.assertIn('"contenu": "Contenu"', donnees)

    @patch("builtins.print")
    def test_horodatage_et_validation_sont_appeles(self, mock_print):
        document = Document("Rapport", "Contenu")
        document.sauvegarder()
        messages = [str(appel) for appel in mock_print.call_args_list]
        self.assertTrue(any("[LOG] Action" in message for message in messages))
        self.assertTrue(any("Validation OK" in message for message in messages))


if __name__ == "__main__":
    unittest.main()
