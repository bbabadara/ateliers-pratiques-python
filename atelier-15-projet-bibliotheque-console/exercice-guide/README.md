# Exercice guidé — Projet Bibliothèque console (partiel)

## Énoncé

Cet exercice vous donne un squelette partiel de l'application bibliothèque. Vous devez compléter les classes suivantes avec les `# TODO` :

### 1. `model/role.py` (enum)
```python
from enum import Enum

class Role(Enum):
    ADMIN = "ADMIN"
    BIBLIOTHECAIRE = "BIBLIOTHECAIRE"
    LECTEUR = "LECTEUR"
```

### 2. `model/utilisateur.py`
```python
class Utilisateur:
    def __init__(self, id, nom, prenom, email, role):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.role = role

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
```

### 3. `model/livre.py`
```python
class Livre:
    def __init__(self, id, isbn, titre, auteur, categorie_id, quantite, disponible=True):
        self.id = id
        self.isbn = isbn
        self.titre = titre
        self.auteur = auteur
        self.categorie_id = categorie_id
        self.quantite = quantite
        self.disponible = disponible

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
```

### 4. `model/categorie.py`
```python
class Categorie:
    def __init__(self, id, libelle, description=""):
        self.id = id
        self.libelle = libelle
        self.description = description

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
```

### 5. `model/emprunt.py`
```python
class Emprunt:
    def __init__(self, id, utilisateur_id, livre_id, date_emprunt, date_retour_prevue, date_retour=None, statut="EN_COURS"):
        self.id = id
        self.utilisateur_id = utilisateur_id
        self.livre_id = livre_id
        self.date_emprunt = date_emprunt
        self.date_retour_prevue = date_retour_prevue
        self.date_retour = date_retour
        self.statut = statut

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
```

### 6. Repository (ex: `repository/livre_repository.py`)

```python
import json
from pathlib import Path
from model.livre import Livre

class LivreRepository:
    def __init__(self, nom_fichier="data/livres.json"):
        self._chemin = Path(nom_fichier)
        self._livres = []
        self._next_id = 1
        self._charger_depuis_fichier()

    # TODO : _charger_depuis_fichier(), _sauvegarder_dans_fichier(),
    #        ajouter(), lister_tous(), trouver_par_id(), supprimer(), modifier()
```

### 7. Service (ex: `service/livre_service.py`)

```python
from model.livre import Livre
from repository.livre_repository import LivreRepository

class LivreService:
    def __init__(self, repository):
        self._repository = repository

    # TODO : ajouter_livre(), lister_livres(), emprunter_livre(),
    #        retourner_livre(), rechercher_par_titre()
```

### 8. Menu (`menu/library_menu.py`)

```python
class LibraryMenu:
    # TODO : Authentification, menu principal par rôle, sous-menus
```

### 9. `main.py`

```python
# TODO : Assembler repository, services, menu et lancer
```

## Règles métier à implémenter

- Un lecteur ne peut pas avoir plus de 3 emprunts `EN_COURS`.
- Un livre dont `quantite == 0` n'est pas empruntable.
- Lors d'un retour, remettre `disponible = True` si la quantité remonte.

## Exécution

Tous les fichiers sont dans le dossier `exercice-guide/`. Compilez avec :

```bash
python main.py
```

---