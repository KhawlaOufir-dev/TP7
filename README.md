# TP7 — Programmation orientée objet : les Mixins en Python

Ce dépôt regroupe trois exercices consacrés à la composition de comportements avec les **mixins** en Python.

## Objectifs pédagogiques

- Comprendre comment ajouter des fonctionnalités transversales à une classe.
- Séparer les responsabilités (validation, horodatage, journalisation, historique, sérialisation).
- Réutiliser des comportements sans construire une hiérarchie de classes métier.
- Vérifier le fonctionnement du code avec des tests unitaires.

## Structure du dépôt

```text
TP7/
├── exercice1_mixins.py
├── test_exercice1.py
├── exercice2_mixins.py
├── test_exercice2.py
├── exercice3_taches.py
├── test_exercice3.py
└── README.md
```

## Contenu des exercices

### Exercice 1 — Document et mixins

Fichier : `exercice1_mixins.py`

La classe `Document` compose les mixins suivants :

- `Horodatable` : affiche la date et l'heure d'une action.
- `Validable` : vérifie que le titre est une chaîne non vide.
- `Serializable` : permet de convertir l'objet en JSON.
- `Historisable` : conserve les actions effectuées.

La méthode `sauvegarder()` horodate, valide et enregistre la sauvegarde.

### Exercice 2 — Contrat et mixins

Fichier : `exercice2_mixins.py`

La classe `Contrat` utilise :

- `Serializable` : fournit `to_json()` et `from_json()`.
- `Historisable` : conserve une copie de l'état avant modification.
- `Journalisable` : affiche les opérations avec leur horodatage.

La méthode `modifier()` vérifie la nouvelle description, conserve l'ancien état, applique la modification et journalise l'action.

### Exercice 3 — Gestion de tâches

Fichier : `exercice3_taches.py`

La classe `Tache` est composée de trois mixins :

- `ValidationMixin` : garantit que le titre est obligatoire et non vide.
- `HistoriqueMixin` : conserve chaque ancienne description avant sa modification.
- `JournalisationMixin` : affiche les actions de création et de mise à jour.

La classe propose `mettre_a_jour(description)` et `afficher_historique()`.

## Prérequis

- Python 3.8 ou version ultérieure.
- Aucune bibliothèque externe : les exercices utilisent uniquement la bibliothèque standard de Python.

## Exécution des exercices

Depuis le répertoire du projet :

```bash
python exercice1_mixins.py
python exercice2_mixins.py
python exercice3_taches.py
```

Selon votre installation, la commande peut être `python3` au lieu de `python`.

## Exécution des tests

Les tests utilisent le module intégré `unittest`.

Lancer tous les tests en une seule commande :

```bash
python -m unittest -v
```

Ou lancer les tests d'un exercice séparément :

```bash
python -m unittest -v test_exercice1
python -m unittest -v test_exercice2
python -m unittest -v test_exercice3
```

## Concepts mis en pratique

- Mixins et héritage multiple en Python.
- Composition de comportements réutilisables.
- Validation des données.
- Sérialisation JSON.
- Historisation des états avec `copy.deepcopy()`.
- Horodatage avec `datetime.now()`.
- Tests unitaires avec `unittest`.

## Auteur

Travail pratique de programmation orientée objet — TP7.
