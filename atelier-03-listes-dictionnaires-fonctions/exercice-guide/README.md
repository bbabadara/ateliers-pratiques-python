# Exercice guidé — Gestion de produits

## Énoncé

Écrivez un programme Python qui gère une liste de produits avec des listes et des dictionnaires.

## Fonctionnalités attendues

Le programme doit proposer les fonctions suivantes :

1. `ajouter_produit(nom, prix, quantite)` : ajoute un produit (dictionnaire) à une liste globale.
2. `lister_produits()` : affiche tous les produits avec nom, prix et quantité.
3. `calculer_valeur_totale()` : retourne la somme de `prix * quantite` pour tous les produits.
4. `rechercher_produit(nom)` : cherche un produit par nom et retourne son dictionnaire, ou `None` si non trouvé.

## Squelette à compléter

Ouvrez `main.py` et remplacez les `# TODO`.

```python
# Liste globale pour stocker les produits
produits = []

# TODO 1 : Définir la fonction ajouter_produit(nom, prix, quantite)

# TODO 2 : Définir la fonction lister_produits()

# TODO 3 : Définir la fonction calculer_valeur_totale() -> retourne un float

# TODO 4 : Définir la fonction rechercher_produit(nom) -> retourne un dict ou None

# TODO 5 : Appeler les fonctions pour tester :
#          - ajouter 3 produits
#          - lister les produits
#          - afficher la valeur totale
#          - rechercher un produit existant et un produit inexistant
```

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== PRODUITS ===
Stylo - 1.50 € (x 10)
Cahier - 3.20 € (x 5)
Ordinateur - 999.99 € (x 2)

Valeur totale du stock : 2044.48 €

Recherche 'Cahier' : Trouvé - 3.20 € (x 5)
Recherche 'Tablette' : Non trouvé
```

---