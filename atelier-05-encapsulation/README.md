# Atelier 05 — Encapsulation

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre le principe d'encapsulation (cacher les données internes) ;
2. Utiliser les attributs "privés" par convention (`_attribut` ou `__attribut`) ;
3. Utiliser les décorateurs `@property` et `@setter` pour créer des getters et setters ;
4. Ajouter de la validation dans les setters (protection de l'intégrité des données) ;
5. Comprendre la différence entre attribut protégé (`_`) et privé (`__`).

---

## 1. Le problème sans encapsulation

Si tous les attributs sont publics, n'importe quel code peut les modifier librement, même avec des valeurs aberrantes :

```python
class Personne:
    def __init__(self, age):
        self.age = age  # n'importe qui peut mettre -5 ou 200

p = Personne(25)
p.age = -5  # autorisé, mais absurde
```

L'encapsulation consiste à **rendre les attributs non directement accessibles** et à fournir des **méthodes contrôlées** pour y accéder.

---

## 2. Attributs protégés et privés en Python

Python n'a pas de vraie notion de `private` comme Java. On utilise des conventions :

| Préfixe | Signification | Accessible depuis l'extérieur |
|---------|--------------|------------------------------|
| `nom` | Public | ✅ Oui |
| `_nom` | Protégé (convention : "ne pas toucher de l'extérieur") | ⚠️ Oui, mais déconseillé |
| `__nom` | Privé (name mangling : `_Classe__nom`) | 🔒 Difficile, mais pas impossible |

---

## 3. Getters et setters avec `@property`

Le décorateur `@property` permet de définir une méthode qui s'utilise comme un attribut (lecture). Le décorateur `@nom.setter` permet de définir la modification.

```python
class Livre:
    def __init__(self, titre, prix):
        self._titre = titre
        self._prix = prix

    @property
    def titre(self):
        return self._titre

    @titre.setter
    def titre(self, valeur):
        if not valeur or not valeur.strip():
            self._titre = "Titre inconnu"
        else:
            self._titre = valeur

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, valeur):
        if valeur < 0:
            self._prix = 0
        else:
            self._prix = valeur
```

Utilisation :

```python
livre = Livre("1984", 12.50)
print(livre.titre)  # "1984" (utilise le getter)

livre.prix = -5     # utilise le setter avec validation
print(livre.prix)   # 0 (valeur négative rejetée)

livre.titre = ""    # titre vide rejeté
print(livre.titre)  # "Titre inconnu"
```

---

## 4. Exemple complet : classe `Produit` encapsulée

```python
class Produit:
    def __init__(self, nom, prix, quantite=0):
        self.nom = nom      # utilise le setter
        self.prix = prix    # utilise le setter
        self.quantite = quantite  # utilise le setter

    @property
    def nom(self):
        return self._nom

    @nom.setter
    def nom(self, valeur):
        if not valeur or not valeur.strip():
            self._nom = "Produit sans nom"
        else:
            self._nom = valeur.strip()

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, valeur):
        if valeur < 0:
            self._prix = 0.0
        else:
            self._prix = float(valeur)

    @property
    def quantite(self):
        return self._quantite

    @quantite.setter
    def quantite(self, valeur):
        if valeur < 0:
            self._quantite = 0
        else:
            self._quantite = int(valeur)

    def calculer_valeur_totale(self):
        return self._prix * self._quantite
```

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Encapsuler une classe `Livre` avec validation du prix et de l'année.

### Exercice libre

Voir le dossier `exercice-libre/`. Encapsuler une classe `Personne` avec validation de l'email et de l'âge.

---