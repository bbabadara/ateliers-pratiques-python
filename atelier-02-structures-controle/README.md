# Atelier 02 — Structures de contrôle

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Utiliser les instructions conditionnelles `if / elif / else` ;
2. Utiliser les boucles `for` et `while` ;
3. Utiliser `break` et `continue` pour contrôler le flux d'une boucle ;
4. Imbriquer des conditions et des boucles ;
5. Utiliser `range()` pour générer des séquences de nombres.

---

## 1. Instruction conditionnelle `if / elif / else`

Python n'a pas de `switch/case` (avant 3.10, et même avec `match/case` on utilise surtout `if/elif/else`).

```python
age = 20

if age < 18:
    print("Mineur")
elif age < 65:
    print("Adulte")
else:
    print("Senior")
```

### Règles

- Seule la première condition vraie est exécutée.
- `elif` = "else if".
- L'indentation est **obligatoire** en Python pour délimiter les blocs.

---

## 2. Boucle `for`

Idéale pour parcourir une collection ou une plage de nombres.

```python
# Afficher les nombres de 1 à 5
for i in range(1, 6):
    print("Numéro :", i)

# Parcourir une liste
noms = ["Alice", "Bob", "Charlie"]
for nom in noms:
    print(nom)
```

`range(debut, fin)` génère des nombres de `debut` à `fin-1`.

---

## 3. Boucle `while`

Tant qu'une condition est vraie, on répète le bloc.

```python
compteur = 0
while compteur < 5:
    print("Compteur :", compteur)
    compteur += 1
```

---

## 4. `break` et `continue`

- `break` : sort immédiatement de la boucle ;
- `continue` : saute le reste de l'itération actuelle et passe à la suivante.

```python
for i in range(1, 11):
    if i == 5:
        continue  # saute l'affichage du 5
    if i == 8:
        break     # s'arrête complètement à 8
    print(i)
# Affiche : 1 2 3 4 6 7
```

---

## 5. Exemple complet : jeu du nombre mystère

```python
import random

nombre_secret = random.randint(1, 100)
proposition = None
essais = 0

print("=== JEU DU NOMBRE MYSTÈRE ===")
print("J'ai choisi un nombre entre 1 et 100. À vous de le deviner !")

while proposition != nombre_secret:
    proposition = int(input("Votre proposition : "))
    essais += 1

    if proposition < nombre_secret:
        print("C'est plus grand !")
    elif proposition > nombre_secret:
        print("C'est plus petit !")
    else:
        print(f"Gagné en {essais} essais !")
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Table de multiplication et boucle `for`.

### Exercice libre

Voir le dossier `exercice-libre/`. Suite de Fibonacci et calcul de factoriel avec boucles.

---