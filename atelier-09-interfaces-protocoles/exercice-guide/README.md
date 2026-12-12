# Exercice guidé — Livre affichable et sauvegardable

## Énoncé

Créez un protocole et une interface formelle, et une classe `Livre` qui les implémente toutes les deux.

### Protocole `Affichable` (typing.Protocol)

- Méthode : `afficher(self) -> None`

### Interface formelle `Sauvegardable` (abc.ABC)

- Méthode abstraite : `sauvegarder(self) -> str` qui retourne une représentation texte (ex: CSV).

### Classe `Livre`

**Attributs** :
- `titre` (str)
- `auteur` (str)
- `annee` (int)

**Constructeur** : `__init__(self, titre, auteur, annee)`

**Implémentations** :
- `afficher()` : affiche `Titre: [titre] - Auteur: [auteur] - Année: [annee]`
- `sauvegarder()` : retourne `titre;auteur;annee`

## Squelette de `affichable.py`

```python
from typing import Protocol

class Affichable(Protocol):
    # TODO : Méthode afficher(self) -> None

```

## Squelette de `sauvegardable.py`

```python
from abc import ABC, abstractmethod

class Sauvegardable(ABC):
    # TODO : Méthode abstraite sauvegarder(self) -> str

```

## Squelette de `livre.py`

```python
from affichable import Affichable
from sauvegardable import Sauvegardable

class Livre(Affichable, Sauvegardable):
    # TODO : Constructeur, afficher(), sauvegarder()
```

## Classe de test `main.py`

```python
from livre import Livre

# TODO 1 : Créer un Livre

# TODO 2 : Appeler afficher()

# TODO 3 : Appeler sauvegarder() et afficher le résultat

# TODO 4 : Test de polymorphisme par protocole : affichable: Affichable = livre; affichable.afficher()
```

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== AFFICHAGE ===
Titre: 1984 - Auteur: George Orwell - Année: 1949

=== SAUVEGARDE ===
1984;George Orwell;1949

=== POLYMORPHISME PAR PROTOCOLE ===
Titre: 1984 - Auteur: George Orwell - Année: 1949
```

---