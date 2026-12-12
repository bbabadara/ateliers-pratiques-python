# Atelier 07 — Polymorphisme

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre le polymorphisme (redéfinition de méthodes dans les classes enfants) ;
2. Utiliser `isinstance` pour tester le type d'un objet ;
3. Manipuler une liste d'objets de types différents via leur type commun ;
4. Comprendre le "duck typing" (typage par canard) en Python.

---

## 1. Le polymorphisme

Le polymorphisme permet à des objets de types différents d'être traités de manière uniforme via une interface commune. En Python, cela se manifeste principalement par la **redéfinition de méthode** dans une classe enfant.

```python
class Animal:
    def faire_du_bruit(self):
        print("L'animal fait un bruit.")

class Chien(Animal):
    def faire_du_bruit(self):
        print("Wouaf !")

class Chat(Animal):
    def faire_du_bruit(self):
        print("Miaou !")
```

Usage polymorphique :

```python
mon_animal = Chien()
mon_animal.faire_du_bruit()  # Affiche "Wouaf !"

mon_animal = Chat()
mon_animal.faire_du_bruit()  # Affiche "Miaou !"
```

La méthode appelée dépend du **type réel de l'objet**, pas du type de la variable.

---

## 2. `isinstance`

L'opérateur `isinstance` teste si un objet est une instance d'une classe.

```python
if isinstance(mon_animal, Chien):
    print("C'est un chien !")
```

---

## 3. Liste d'objets polymorphes

Vous pouvez stocker des objets de types différents dans une liste de leur type commun :

```python
animaux = [Chien("Rex"), Chat("Minou"), Chien("Buddy")]

for animal in animaux:
    print(animal.__class__.__name__, end=" : ")
    animal.faire_du_bruit()
```

---

## 4. Duck typing (typage par canard)

En Python, on ne vérifie pas le type de l'objet, on vérifie s'il a la méthode dont on a besoin. C'est le "duck typing" : "si ça marche comme un canard et que ça cancane comme un canard, c'est un canard."

```python
def faire_bruit(quelconque_objet):
    quelconque_objet.faire_du_bruit()  # peu importe le type, tant qu'il a la méthode

faire_bruit(Chien("Rex"))  # Wouaf !
faire_bruit(Chat("Minou"))  # Miaou !
```

---

## 5. Exemple complet : système d'animaux

```python
class Animal:
    def __init__(self, nom):
        self.nom = nom

    def faire_du_bruit(self):
        print(f"{self.nom} fait un bruit générique.")

    def deplacer(self):
        print(f"{self.nom} se déplace.")

class Chien(Animal):
    def __init__(self, nom):
        super().__init__(nom)

    def faire_du_bruit(self):
        print(f"{self.nom} dit : Wouaf !")

    def rapporter(self):
        print(f"{self.nom} rapporte la balle.")

class Chat(Animal):
    def __init__(self, nom):
        super().__init__(nom)

    def faire_du_bruit(self):
        print(f"{self.nom} dit : Miaou !")

    def griffer(self):
        print(f"{self.nom} griffe le canapé.")


# Test
animaux = [
    Chien("Rex"),
    Chat("Minou"),
    Chien("Buddy")
]

for animal in animaux:
    print(f"{animal.__class__.__name__} : ", end="")
    animal.faire_du_bruit()

print("\n--- Test isinstance ---")
a = Chien("Max")
if isinstance(a, Chien):
    a.rapporter()  # spécifique au Chien
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Liste d'animaux qui parlent, avec `isinstance` pour appeler des méthodes spécifiques.

### Exercice libre

Voir le dossier `exercice-libre/`. Formes géométriques (`Cercle`, `Rectangle`) avec calcul de surface polymorphique.

---