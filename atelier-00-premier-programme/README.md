# Atelier 00 — Premier programme en Python

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Vérifier l'installation de **Python 3.10+** ;
2. Écrire un premier script Python avec `print()` ;
3. Exécuter un programme Python avec `python` ou `python3` ;
4. Déclarer et utiliser des variables (`int`, `float`, `bool`, `str`) ;
5. Afficher du texte à l'écran et lire une saisie utilisateur avec `input()`.

---

## 1. Vérifier l'installation de Python

Ouvrez un terminal et tapez :

```bash
python --version
# ou
python3 --version
```

Vous devez voir une version **3.10 ou supérieure**.

---

## 2. Votre premier programme Python

Créez un fichier `bonjour.py` :

```python
print("Bonjour le monde !")
```

### Exécution

```bash
python bonjour.py
# ou
python3 bonjour.py
```

Résultat :

```
Bonjour le monde !
```

Contrairement à Java, il n'y a pas besoin de classe, ni de méthode `main`, ni de compilation. Python interprète le fichier ligne par ligne.

---

## 3. Les variables et les types

Python est **dynamiquement typé** : on ne précise pas le type d'une variable, Python le détermine tout seul.

```python
nom = "Alice"        # str (chaîne de caractères)
age = 30             # int (entier)
taille = 1.75        # float (nombre à virgule)
est_etudiant = False # bool (booléen)
```

### Affichage avec `print()`

```python
print(nom)
print("Âge :", age)
print(f"{nom} a {age} ans et mesure {taille} m")  # f-string (recommandé depuis Python 3.6)
```

Les **f-strings** (préfixe `f` avant les guillemets) permettent d'insérer directement des variables dans une chaîne avec `{ }`.

---

## 4. Lire une saisie utilisateur avec `input()`

```python
prenom = input("Entrez votre prénom : ")
print("Bonjour", prenom)
```

`input()` lit toujours une **chaîne de caractères**. Pour lire un nombre, il faut convertir :

```python
age_str = input("Entrez votre âge : ")
age = int(age_str)          # conversion en entier
prix = float(input("Prix : "))  # conversion en nombre décimal
```

---

## 5. Exemple complet : informations personnelles

```python
print("=== INFORMATIONS PERSONNELLES ===")

nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
taille = float(input("Taille (m) : "))
etudiant = input("Êtes-vous étudiant ? (o/n) : ").lower() == "o"

print(f"\nBonjour {prenom} {nom} !")
print(f"Âge : {age} ans")
print(f"Taille : {taille} m")
print(f"Étudiant : {etudiant}")
print("=== FIN ===")
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Programme de bienvenue personnalisé avec saisie clavier.

### Exercice libre

Voir le dossier `exercice-libre/`. Calculatrice simple en Python.

---