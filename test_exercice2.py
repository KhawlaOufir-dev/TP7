"""Tests unitaires de l'exercice 2."""

import json
import unittest
from unittest.mock import patch

from exercice2_mixins import Contrat


class TestContrat(unittest.TestCase):

    def test_creation(self):
        contrat = Contrat(1, "Initial")
        self.assertEqual(contrat.id, 1)
        self.assertEqual(contrat.description, "Initial")
        self.assertEqual(contrat.historique, [])

    def test_validation_identifiant(self):
        with self.assertRaises(ValueError):
            Contrat(0, "Initial")

    def test_validation_description(self):
        with self.assertRaises(ValueError):
            Contrat(1, " ")

    def test_modification_conserve_ancien_etat(self):
        contrat = Contrat(1, "Initial")
        self.assertTrue(contrat.modifier("Révisé"))
        self.assertEqual(contrat.description, "Révisé")
        self.assertEqual(len(contrat.historique), 1)
        self.assertEqual(
            contrat.historique[0]["etat"]["description"],
            "Initial"
        )

    def test_modification_identique_ne_cree_pas_historique(self):
        contrat = Contrat(1, "Initial")
        self.assertFalse(contrat.modifier("Initial"))
        self.assertEqual(len(contrat.historique), 0)

    def test_modification_invalide(self):
        contrat = Contrat(1, "Initial")
        with self.assertRaises(ValueError):
            contrat.modifier("")

    def test_serialisation_et_deserialisation(self):
        contrat = Contrat(2, "Contrat de service")
        contrat.modifier("Contrat mis à jour")
        donnees = json.loads(contrat.to_json())
        self.assertEqual(donnees, {
            "id": 2,
            "description": "Contrat mis à jour"
        })

        copie = Contrat.from_json(contrat.to_json())
        self.assertEqual(copie.id, 2)
        self.assertEqual(copie.description, "Contrat mis à jour")
        self.assertEqual(copie.historique, [])

    @patch("builtins.print")
    def test_journalisation(self, mock_print):
        contrat = Contrat(3, "Initial")
        contrat.modifier("Nouveau texte")
        self.assertTrue(mock_print.called)
        self.assertIn("Modification du contrat 3", str(mock_print.call_args))


if __name__ == "__main__":
    unittest.main()
