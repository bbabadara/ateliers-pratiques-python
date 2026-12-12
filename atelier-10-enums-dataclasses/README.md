# Atelier 10 — Enums, dataclasses et f-strings

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Déclarer et utiliser une `enum.Enum` (énumération) ;
2. Ajouter des méthodes et des champs à une enum ;
3. Utiliser un `@dataclass` pour créer une classe de données concise et immuable ;
4. Utiliser les f-strings pour le formatage de chaînes ;
5. Utiliser le module `typing` pour les annotations de types.

---

## 1. Les énumérations (`enum`)

Une `enum` définit un ensemble fini de constantes nommées.

```python
from enum import Enum

class JourSemaine(Enum):
    LUNDI = 1
    MARDI = 2
    MERCREDI = 3
    JEUDI = 4
    VENDREDI = 5
    SAMEDI = 6
    DIMANCHE = 7
```

### Utilisation

```python
aujourdhui = JourSemaine.MARDI

if aujourdhui == JourSemaine.SAMEDI:
    print("C'est le week-end !")

for j in JourSemaine:
    print(j.name, j.value)  # LUNDI 1, MARDI 2, etc.
```

### Enum avec champs et méthodes

```python
from enum import Enum

class CategorieLivre(Enum):
    ROMAN = ("Roman", 0.055)
    BD = ("Bande dessinée", 0.055)
    ESSAI = ("Essai", 0.20)
    MANGA = ("Manga", 0.055)

    def __init__(self, libelle, taux_tva):
        self.libelle = libelle
        self.taux_tva = taux_tva

    def get_libelle(self):
        return self.libelle

    def get_taux_tva(self):
        return self.taux_tva
```

Utilisation :

```python
cat = CategorieLivre.ROMAN
print(cat.get_libelle())      # "Roman"
print(cat.get_taux_tva())     # 0.055
```

---

## 2. Les dataclasses (`@dataclass`)

Un `dataclass` est une classe conçue pour stocker des données. Le décorateur `@dataclass` génère automatiquement `__init__`, `__repr__`, `__eq__`, etc.

```python
from dataclasses import dataclass

@dataclass
class Adresse:
    rue: str
    ville: str
    code_postal: str

@dataclass
class LivreInfo:
    titre: str
    categorie: CategorieLivre
    prix_ht: float
```

### Utilisation

```python
adresse = Adresse("10 rue de Paris", "Lyon", "69000")
livre = LivreInfo("Naruto", CategorieLivre.MANGA, 7.50)

print(adresse.rue)        # "10 rue de Paris"
print(livre.titre)        # "Naruto"
print(livre)              # LivreInfo(titre='Naruto', categorie=<CategorieLivre.MANGA: ...>, prix_ht=7.5)
```

Un dataclass n'a pas de setters automatiques, mais les attributs sont modifiables sauf si on utilise `frozen=True` :

```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int

# p.x = 10  # ERREUR : FrozenInstanceError
```

---

## 3. Les f-strings

Les f-strings (formatted string literals) permettent d'insérer des expressions directement dans une chaîne.

```python
nom = "Alice"
age = 30
print(f"{nom} a {age} ans")           # "Alice a 30 ans"
print(f"{nom.upper()} a {age + 1} ans")  # "ALICE a 31 ans"
print(f"Prix : {12.5:.2f} €")         # "Prix : 12.50 €"
```

---

## 4. Annotations de types (`typing`)

Python permet d'annoter les types (optionnel, non vérifié à l'exécution sans outil externe) :

```python
from typing import List, Dict, Optional

def saluer(nom: str) -> str:
    return f"Bonjour {nom}"

def additionner(a: int, b: int) -> int:
    return a + b

nombres: List[int] = [1, 2, 3]
utilisateur: Optional[Dict[str, str]] = None
```

---

## 5. Exemple complet

```python
from enum import Enum
from dataclasses import dataclass
from math import pi

class Forme(Enum):
    CERCLE = "Cercle"
    RECTANGLE = "Rectangle"

@dataclass
class Cercle:
    rayon: float

    def surface(self) -> float:
        return pi * self.rayon * self.rayon

@dataclass
class Rectangle:
    largeur: float
    hauteur: float

    def surface(self) -> float:
        return self.largeur * self.hauteur


# Test
c = Cercle(5)
r = Rectangle(4, 6)

print(f"{Forme.CERCLE.value} : surface = {c.surface():.2f}")
print(f"{Forme.RECTANGLE.value} : surface = {r.surface():.2f}")
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Enum `CategorieLivre`, dataclass `LivreInfo`, et construction d'un résumé avec f-strings.

### Exercice libre

Voir le dossier `exercice-libre/`. Enum `JourSemaine` avec méthode `est_weekend()`, dataclass `Point`, et manipulation de f-strings.

---