# Atelier 12 — Collections et modules utiles

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Utiliser `list` pour une liste ordonnée d'objets ;
2. Utiliser `set` pour une collection sans doublons ;
3. Utiliser `dict` pour des associations clé → valeur ;
4. Utiliser `tuple` pour des séquences immuables ;
5. Utiliser le module `collections` (`Counter`, `defaultdict`, `namedtuple`) ;
6. Trier des objets avec `sorted()` et `key=` ;
7. Parcourir des collections avec des boucles `for`.

---

## 1. Les listes (`list`)

```python
fruits = ["pomme", "banane", "cerise"]
fruits.append("dattes")
fruits.remove("banane")

for fruit in fruits:
    print(fruit)

print(len(fruits))        # 3
print("pomme" in fruits)  # True
```

---

## 2. Les ensembles (`set`)

Un `set` est une collection non ordonnée sans doublons.

```python
villes = {"Paris", "Lyon", "Paris", "Marseille"}
print(villes)  # {'Paris', 'Lyon', 'Marseille'} (3 éléments, pas de doublon)

villes.add("Bordeaux")
villes.discard("Lyon")
```

---

## 3. Les dictionnaires (`dict`)

```python
ages = {"Alice": 25, "Bob": 30, "Charlie": 22}

print(ages["Alice"])   # 25
ages["Alice"] = 26     # modification
ages["David"] = 28     # ajout
del ages["Bob"]        # suppression

for cle, valeur in ages.items():
    print(cle, ":", valeur)

print(ages.get("Eve", "Inconnu"))  # "Inconnu" (valeur par défaut si clé absente)
```

---

## 4. Les tuples (`tuple`)

Un tuple est une séquence immuable.

```python
point = (10, 20)
x, y = point  # déballage (unpacking)
```

---

## 5. Le module `collections`

### `Counter` : compter les occurrences

```python
from collections import Counter

mots = ["pomme", "banane", "pomme", "cerise", "banane", "pomme"]
compteur = Counter(mots)
print(compteur)  # Counter({'pomme': 3, 'banane': 2, 'cerise': 1})
```

### `defaultdict` : dictionnaire avec valeur par défaut

```python
from collections import defaultdict

groupes = defaultdict(list)
groupes["maths"].append("Alice")
groupes["maths"].append("Bob")
groupes["physique"].append("Charlie")

print(dict(groupes))  # {'maths': ['Alice', 'Bob'], 'physique': ['Charlie']}
```

### `namedtuple` : tuple avec champs nommés

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
print(p.x, p.y)  # 10 20
```

---

## 6. Tri avec `sorted()` et `key=`

```python
livres = [
    {"titre": "1984", "annee": 1949},
    {"titre": "Le Petit Prince", "annee": 1943},
    {"titre": "Fondation", "annee": 1951}
]

# Tri par année
livres_trie = sorted(livres, key=lambda l: l["annee"])

# Tri par titre (ordre alphabétique)
livres_trie = sorted(livres, key=lambda l: l["titre"])
```

---

## 7. Exemple complet : gestion d'une bibliothèque

```python
from collections import Counter, defaultdict

livres = [
    {"titre": "1984", "auteur": "Orwell", "annee": 1949},
    {"titre": "Le Petit Prince", "auteur": "Saint-Exupéry", "annee": 1943},
    {"titre": "Fondation", "auteur": "Asimov", "annee": 1951},
    {"titre": "1984", "auteur": "Orwell", "annee": 1949},  # doublon
]

# Trier par année
livres_par_annee = sorted(livres, key=lambda l: l["annee"])
for l in livres_par_annee:
    print(f"{l['annee']} - {l['titre']} par {l['auteur']}")

# Compter les livres par auteur
auteurs = Counter(l["auteur"] for l in livres)
print(auteurs)  # Counter({'Orwell': 2, 'Saint-Exupéry': 1, 'Asimov': 1})

# Regrouper par auteur
par_auteur = defaultdict(list)
for l in livres:
    par_auteur[l["auteur"]].append(l["titre"])
print(dict(par_auteur))
```

---

## 8. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Gestion d'une liste de produits avec recherche et calcul de total.

### Exercice libre

Voir le dossier `exercice-libre/`. Panier d'achat avec dictionnaire (produit → quantité).

---