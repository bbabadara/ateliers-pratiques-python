# Atelier 03 — Listes, dictionnaires et fonctions

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Utiliser les `list` (listes) pour stocker des séquences d'éléments ;
2. Utiliser les `dict` (dictionnaires) pour associer clés et valeurs ;
3. Définir et appeler des fonctions avec `def` ;
4. Utiliser des paramètres par défaut et des arguments nommés ;
5. Faire retornar des valeurs avec `return` ;
6. Comprendre la portée des variables (locale vs globale).

---

## 1. Les listes (`list`)

Une liste est une collection ordonnée et modifiable d'éléments.

```python
# Création
fruits = ["pomme", "banane", "cerise"]

# Accès (index à partir de 0)
print(fruits[0])  # "pomme"

# Ajout
fruits.append("dattes")

# Suppression
fruits.remove("banane")

# Longueur
print(len(fruits))  # 3

# Parcourir
for fruit in fruits:
    print(fruit)
```

### Opérations utiles

```python
nombres = [5, 2, 8, 1, 9]
nombres.sort()           # tri en place : [1, 2, 5, 8, 9]
nombres.reverse()        # inverse : [9, 8, 5, 2, 1]
print(8 in nombres)      # True (test d'appartenance)
```

---

## 2. Les dictionnaires (`dict`)

Un dictionnaire associe des **clés** à des **valeurs**. Les clés doivent être uniques.

```python
# Création
utilisateur = {
    "nom": "Dupont",
    "prenom": "Jean",
    "age": 30
}

# Accès
print(utilisateur["nom"])     # "Dupont"
print(utilisateur.get("email"))  # None (pas d'erreur si clé absente)

# Ajout / modification
utilisateur["email"] = "jean@example.com"
utilisateur["age"] = 31

# Suppression
del utilisateur["age"]

# Parcourir
for cle, valeur in utilisateur.items():
    print(cle, ":", valeur)

print(list(utilisateur.keys()))   # ['nom', 'prenom', 'email']
print(list(utilisateur.values())) # ['Dupont', 'Jean', 'jean@example.com']
```

---

## 3. Les fonctions (`def`)

Une fonction encapsule un bloc de code réutilisable.

```python
def dire_bonjour(nom):
    """Affiche un message de bienvenue."""
    print(f"Bonjour {nom} !")

dire_bonjour("Alice")  # Bonjour Alice !
```

### Retour de valeur

```python
def additionner(a, b):
    return a + b

resultat = additionner(5, 3)  # 8
```

### Paramètres par défaut

```python
def saluer(nom, message="Bonjour"):
    print(f"{message}, {nom} !")

saluer("Alice")           # Bonjour, Alice !
saluer("Bob", "Salut")    # Salut, Bob !
```

### Arguments nommés

```python
def presenter(prenom, nom, age):
    print(f"{prenom} {nom}, {age} ans")

presenter(nom="Dupont", prenom="Jean", age=30)
```

---

## 4. Exemple complet : gestion de contacts

```python
contacts = []

def ajouter_contact(nom, email, telephone):
    contacts.append({
        "nom": nom,
        "email": email,
        "telephone": telephone
    })

def lister_contacts():
    for c in contacts:
        print(f"{c['nom']} - {c['email']} - {c['telephone']}")

def rechercher_contact(nom):
    for c in contacts:
        if c["nom"].lower() == nom.lower():
            return c
    return None

# Utilisation
ajouter_contact("Dupont", "jean@example.com", "0123456789")
ajouter_contact("Martin", "marie@example.com", "0987654321")

lister_contacts()

resultat = rechercher_contact("Dupont")
if resultat:
    print("Trouvé :", resultat["email"])
else:
    print("Non trouvé")
```

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Gestion d'une liste de produits avec recherche et calcul de total.

### Exercice libre

Voir le dossier `exercice-libre/`. Gestionnaire de notes d'étudiants avec listes et dictionnaires.

---