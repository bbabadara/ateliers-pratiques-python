# Atelier 04 — Classes et objets

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Définir une classe avec le mot-clé `class` ;
2. Utiliser le constructeur `__init__` et le paramètre `self` ;
3. Instancier des objets avec `NomClasse()` ;
4. Définir des méthodes d'instance ;
5. Manipuler plusieurs instances d'une même classe.

---

## 1. Qu'est-ce qu'une classe ?

Une classe est un **modèle** qui définit les attributs (données) et les méthodes (comportements) d'un type d'objet.

```python
class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee

    def afficher_infos(self):
        print(f"{self.titre} par {self.auteur} ({self.annee})")
```

### Explication

- `__init__` : méthode spéciale appelée automatiquement lors de la création de l'objet (constructeur).
- `self` : fait référence à l'instance courante (équivalent de `this` en Java). Il permet d'accéder aux attributs de l'objet.
- Les attributs sont créés directement avec `self.nom_attribut = valeur`.

---

## 2. Instancier des objets

```python
livre1 = Livre("1984", "George Orwell", 1949)
livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943)

livre1.afficher_infos()  # 1984 par George Orwell (1949)
livre2.afficher_infos()  # Le Petit Prince par Antoine de Saint-Exupéry (1943)
```

Chaque objet a ses propres attributs. Modifier `livre1` n'affecte pas `livre2`.

---

## 3. Attributs et méthodes d'instance

```python
class CompteBancaire:
    def __init__(self, titulaire, solde=0.0):
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self, montant):
        self.solde += montant
        print(f"{montant} € déposés. Nouveau solde : {self.solde} €")

    def afficher_solde(self):
        print(f"Solde de {self.titulaire} : {self.solde} €")
```

Utilisation :

```python
compte = CompteBancaire("Alice", 100.0)
compte.deposer(50.0)   # 50.0 € déposés. Nouveau solde : 150.0 €
compte.afficher_solde() # Solde de Alice : 150.0 €
```

---

## 4. Exemple complet : petite bibliothèque

```python
class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.disponible = True

    def afficher_infos(self):
        statut = "Disponible" if self.disponible else "Indisponible"
        print(f"{self.titre} par {self.auteur} ({self.annee}) - {statut}")

    def emprunter(self):
        if self.disponible:
            self.disponible = False
            print(f"{self.titre} a été emprunté.")
        else:
            print(f"{self.titre} est déjà emprunté.")

    def retourner(self):
        self.disponible = True
        print(f"{self.titre} a été retourné.")


# Test
biblioteque = [
    Livre("1984", "George Orwell", 1949),
    Livre("Le Petit Prince", "Saint-Exupéry", 1943)
]

for livre in biblioteque:
    livre.afficher_infos()

biblioteque[0].emprunter()
biblioteque[0].emprunter()  # déjà emprunté
biblioteque[0].afficher_infos()
```

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Classe `Produit` avec constructeur et méthodes, puis utilisation dans `main`.

### Exercice libre

Voir le dossier `exercice-libre/`. Classe `CompteBancaire` avec dépôt, retrait et consultation de solde.

---