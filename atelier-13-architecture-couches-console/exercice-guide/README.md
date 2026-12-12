# Exercice guidé — Bibliothèque en couches (console)

## Énoncé

Complétez une application de bibliothèque organisée en quatre couches, avec un menu console.

## Structure des couches

| Fichier | Couche | Rôle |
|---------|--------|------|
| `livre.py` | Modèle | Entité Livre |
| `livre_repository.py` | Repository | Stockage en mémoire (`list`) |
| `livre_service.py` | Service | Logique métier (ajout, emprunt, retour) |
| `library_menu.py` | Présentation | Menu texte avec `input()` |
| `main.py` | Point d'entrée | Assemble les couches |

## Squelette de `livre.py`

```python
class Livre:
    # TODO 1 : Constructeur __init__(self, id, titre, auteur, disponible=True)

    # TODO 2 : Méthode __str__(self)
```

## Squelette de `livre_repository.py`

```python
from livre import Livre

class LivreRepository:
    # TODO 1 : Constructeur __init__(self) avec self._livres = [] et self._next_id = 1

    # TODO 2 : Méthode ajouter(self, livre) qui assigne un id et ajoute à la liste

    # TODO 3 : Méthode lister_tous(self) retournant une copie de la liste

    # TODO 4 : Méthode trouver_par_id(self, id) retournant un Livre ou None

    # TODO 5 : Méthode supprimer(self, id)
```

## Squelette de `livre_service.py`

```python
from livre import Livre
from livre_repository import LivreRepository

class LivreService:
    # TODO 1 : Constructeur __init__(self, repository)

    # TODO 2 : Méthode ajouter_livre(self, titre, auteur) avec validation

    # TODO 3 : Méthode lister_livres(self) retournant une liste

    # TODO 4 : Méthode emprunter_livre(self, id) avec vérification de disponibilité

    # TODO 5 : Méthode retourner_livre(self, id)

    # TODO 6 : Méthode supprimer_livre(self, id) retournant bool
```

## Squelette de `library_menu.py`

```python
class LibraryMenu:
    # TODO 1 : Constructeur __init__(self, service)

    # TODO 2 : Méthode demarrer(self) avec boucle while et choix 1-5, 0 pour quitter

    # TODO 3 : Méthode privée _afficher_menu(self)

    # TODO 4 : Méthode privée _ajouter_livre(self) (saisie titre + auteur)

    # TODO 5 : Méthode privée _lister_livres(self) (afficher la liste)

    # TODO 6 : Méthode privée _emprunter_livre(self) (saisie ID)

    # TODO 7 : Méthode privée _retourner_livre(self) (saisie ID)

    # TODO 8 : Méthode privée _supprimer_livre(self) (saisie ID, appel service)
```

## Squelette de `main.py`

```python
from livre_repository import LivreRepository
from livre_service import LivreService
from library_menu import LibraryMenu

# TODO 1 : Instancier LivreRepository

# TODO 2 : Instancier LivreService avec le repository

# TODO 3 : Instancier LibraryMenu avec le service

# TODO 4 : Ajouter 2 livres de test via le service

# TODO 5 : Lancer menu.demarrer()
```

## Exécution

Tous les fichiers sont dans le même dossier.

```bash
python main.py
```

Exemple de session attendue :

```
=== BIBLIOTHÈQUE (Menu Console) ===
1. Ajouter un livre
2. Lister les livres
3. Emprunter un livre
4. Retourner un livre
5. Supprimer un livre
0. Quitter
Votre choix : 2

--- Liste des livres ---
1 - 1984 par George Orwell (Disponible)
2 - Le Petit Prince par Antoine de Saint-Exupéry (Disponible)

Votre choix : 3
ID du livre à emprunter : 1
Livre emprunté avec succès !

Votre choix : 0
Au revoir !
```

---