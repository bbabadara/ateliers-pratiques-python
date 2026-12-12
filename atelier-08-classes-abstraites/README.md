# Atelier 08 — Classes abstraites

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Déclarer une classe abstraite avec `abc.ABC` et `@abstractmethod` ;
2. Comprendre qu'on ne peut pas instancier une classe abstraite ;
3. Créer des classes concrètes qui héritent d'une classe abstraite et implémentent ses méthodes abstraites ;
4. Différencier classe abstraite et interface/protocole (préparation atelier 09).

---

## 1. Qu'est-ce qu'une classe abstraite ?

Une **classe abstraite** est une classe qui ne peut pas être instanciée directement. Elle sert de modèle commun à plusieurs classes enfants.

En Python, on utilise le module `abc` (Abstract Base Classes) :

```python
from abc import ABC, abstractmethod

class Forme(ABC):
    def __init__(self, nom):
        self.nom = nom

    @abstractmethod
    def calculer_surface(self):
        pass  # pas d'implémentation, juste la signature

    def afficher_nom(self):
        print(f"Nom de la forme : {self.nom}")
```

### Règles

- Une classe héritant de `ABC` et contenant au moins une méthode `@abstractmethod` est abstraite.
- On ne peut pas faire `Forme("Test")` : Python lève une `TypeError`.
- Une classe concrète enfant doit implémenter **toutes** les méthodes abstraites, sinon elle reste abstraite.

---

## 2. Implémentation dans une classe concrète

```python
from math import pi
from forme import Forme

class Cercle(Forme):
    def __init__(self, nom, rayon):
        super().__init__(nom)
        self.rayon = rayon

    def calculer_surface(self):
        return pi * self.rayon * self.rayon

class Rectangle(Forme):
    def __init__(self, nom, largeur, hauteur):
        super().__init__(nom)
        self.largeur = largeur
        self.hauteur = hauteur

    def calculer_surface(self):
        return self.largeur * self.hauteur
```

---

## 3. Utilisation polymorphique

```python
formes = [
    Cercle("Mon cercle", 5),
    Rectangle("Mon rectangle", 4, 6),
    Cercle("Autre cercle", 3)
]

for f in formes:
    f.afficher_nom()
    print(f"Surface : {f.calculer_surface():.2f}")
```

---

## 4. Différence avec une interface (aperçu)

| Caractéristique | Classe abstraite | Interface / Protocole |
|-----------------|------------------|----------------------|
| Peut avoir des attributs | Oui | Non (seulement des méthodes) |
| Peut avoir un constructeur | Oui | Non |
| Méthodes abstraites | Oui | Oui |
| Méthodes concrètes | Oui | Oui (dans les protocoles Python) |
| Héritage | Une seule classe | Plusieurs protocoles possibles |

Nous verrons les protocoles et le duck typing à l'atelier 09.

---

## 5. Exemple complet : système de formes

```python
from abc import ABC, abstractmethod
from math import pi

class Forme(ABC):
    def __init__(self, nom):
        self.nom = nom

    @abstractmethod
    def calculer_surface(self):
        pass

    def afficher_infos(self):
        print(f"{self.nom} - Surface : {self.calculer_surface():.2f}")

class Cercle(Forme):
    def __init__(self, nom, rayon):
        super().__init__(nom)
        self.rayon = rayon

    def calculer_surface(self):
        return pi * self.rayon * self.rayon

class Rectangle(Forme):
    def __init__(self, nom, largeur, hauteur):
        super().__init__(nom)
        self.largeur = largeur
        self.hauteur = hauteur

    def calculer_surface(self):
        return self.largeur * self.hauteur


# Test
# f = Forme("Test")  # ERREUR : TypeError (classe abstraite)

formes = [
    Cercle("Cercle 1", 5),
    Rectangle("Rectangle 1", 4, 6),
    Cercle("Cercle 2", 3)
]

for f in formes:
    f.afficher_infos()
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. `Employe` abstrait avec `calculer_salaire()` abstraite, enfants `Technicien` et `Vendeur`.

### Exercice libre

Voir le dossier `exercice-libre/`. `Produit` abstrait avec enfants `ProduitPhysique` et `ProduitNumerique`.

---