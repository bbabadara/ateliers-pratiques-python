# Exercice guidé — Gestion de produits avec collections

## Énoncé

Écrivez un programme Python qui gère une liste de produits avec des listes et des dictionnaires.

## Classe `Produit`

Utilisez un `dataclass` ou une classe simple avec :
- `nom` (str)
- `prix` (float)
- `quantite` (int)

## Fonctionnalités attendues

1. `ajouter_produit(nom, prix, quantite)` : ajoute un produit à une liste.
2. `lister_produits()` : affiche tous les produits.
3. `calculer_valeur_totale()` : retourne la somme de `prix * quantite`.
4. `rechercher_par_nom(nom)` : cherche un produit par nom (insensible à la casse) et retourne son dictionnaire ou `None`.
5. `produits_par_catégorie()` : utilisez un `defaultdict(list)` pour regrouper les produits par catégorie (ajoutez un champ `categorie` au produit).

## Squelette de `main.py`

```python
from collections import defaultdict

produits = []

# TODO 1 : Définir la classe Produit (ou dataclass) avec nom, prix, quantite, categorie

# TODO 2 : Définir ajouter_produit(nom, prix, quantite, categorie)

# TODO 3 : Définir lister_produits()

# TODO 4 : Définir calculer_valeur_totale()

# TODO 5 : Définir rechercher_par_nom(nom)

# TODO 6 : Définir produits_par_categorie() -> defaultdict

# TODO 7 : Tester avec au moins 5 produits de 3 catégories différentes
```

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== LISTE DES PRODUITS ===
Stylo - 1.50 € (x 10) [Papeterie]
Cahier - 3.20 € (x 5) [Papeterie]
Ordinateur - 999.99 € (x 2) [Informatique]
Souris - 15.00 € (x 4) [Informatique]
Livre - 12.00 € (x 3) [Livres]

Valeur totale du stock : 2084.48 €

Recherche 'Cahier' : Trouvé - 3.20 € (x 5) [Papeterie]
Recherche 'Tablette' : Non trouvé

=== PRODUITS PAR CATÉGORIE ===
Papeterie: Stylo, Cahier
Informatique: Ordinateur, Souris
Livres: Livre
```

---