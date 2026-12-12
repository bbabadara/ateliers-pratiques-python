# Atelier 01 — Opérateurs et saisie clavier

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Utiliser `input()` pour lire des données depuis le clavier ;
2. Convertir les saisies avec `int()` et `float()` ;
3. Manipuler les opérateurs arithmétiques (`+`, `-`, `*`, `/`, `%`, `**`) ;
4. Utiliser les opérateurs de comparaison (`==`, `!=`, `<`, `>`, `<=`, `>=`) ;
5. Utiliser les opérateurs logiques (`and`, `or`, `not`) ;
6. Comprendre la priorité des opérateurs et utiliser des parenthèses.

---

## 1. Lire et convertir avec `input()`

`input()` retourne toujours une **chaîne de caractères** (`str`). Pour faire des calculs, il faut convertir :

```python
age_str = input("Entrez votre âge : ")
age = int(age_str)          # entier

prix_str = input("Entrez un prix : ")
prix = float(prix_str)      # nombre décimal
```

> Si l'utilisateur entre du texte là où on attend un nombre, Python lève une `ValueError`. Nous verrons comment la gérer à l'atelier 11 (Exceptions).

---

## 2. Opérateurs arithmétiques

| Opérateur | Nom | Exemple | Résultat |
|-----------|-----|---------|----------|
| `+` | Addition | `5 + 3` | `8` |
| `-` | Soustraction | `10 - 4` | `6` |
| `*` | Multiplication | `6 * 7` | `42` |
| `/` | Division | `10 / 3` | `3.333...` (toujours float) |
| `//` | Division entière | `10 // 3` | `3` |
| `%` | Modulo (reste) | `10 % 3` | `1` |
| `**` | Puissance | `2 ** 3` | `8` |

---

## 3. Opérateurs de comparaison

Ils retournent toujours `True` ou `False`.

| Opérateur | Signification | Exemple | Résultat |
|-----------|---------------|---------|----------|
| `==` | Égal à | `5 == 5` | `True` |
| `!=` | Différent de | `5 != 3` | `True` |
| `<` | Strictement inférieur | `5 < 3` | `False` |
| `>` | Strictement supérieur | `5 > 3` | `True` |
| `<=` | Inférieur ou égal | `5 <= 5` | `True` |
| `>=` | Supérieur ou égal | `5 >= 3` | `True` |

---

## 4. Opérateurs logiques

| Opérateur | Nom | Exemple | Résultat |
|-----------|-----|---------|----------|
| `and` | ET logique | `True and False` | `False` |
| `or` | OU logique | `True or False` | `True` |
| `not` | NON logique | `not True` | `False` |

Exemple : vérifier qu'un âge est compris entre 18 et 65 ans :

```python
est_adulte_actif = (age >= 18) and (age <= 65)
```

---

## 5. Priorité des opérateurs

De la plus forte à la plus faible :

1. Parenthèses `()`
2. Puissance `**`
3. Unaire `+`, `-`, `not`
4. Multiplicative `*`, `/`, `//`, `%`
5. Additive `+`, `-`
6. Comparaison `<`, `>`, `<=`, `>=`, `==`, `!=`
7. Logique `not`
8. Logique `and`
9. Logique `or`

Quand vous hésitez, ajoutez des parenthèses pour clarifier.

---

## 6. Exemple complet : calcul d'âge et catégorie

```python
age = int(input("Entrez votre âge : "))
est_etudiant = input("Êtes-vous étudiant ? (o/n) : ").lower() == "o"

if age < 12:
    categorie = "Enfant"
elif age < 18:
    categorie = "Adolescent"
else:
    categorie = "Adulte"

prix_base = 10.0

if categorie == "Enfant":
    prix_final = prix_base * 0.5   # -50%
elif est_etudiant:
    prix_final = prix_base * 0.75  # -25%
else:
    prix_final = prix_base         # plein tarif

print(f"Catégorie : {categorie}")
print(f"Prix à payer : {prix_final} €")
```

---

## 7. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Convertisseur de température Celsius ↔ Fahrenheit.

### Exercice libre

Voir le dossier `exercice-libre/`. Calculatrice avec opérateurs et gestion d'erreurs.

---