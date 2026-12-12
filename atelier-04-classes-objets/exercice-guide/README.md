# Exercice guidé — Classe Produit

## Énoncé

Créez une classe `Produit` représentant un article en magasin, puis testez-la dans un fichier `main.py`.

### Attributs (via le constructeur `__init__`)
- `nom` (str)
- `prix` (float)
- `quantite` (int)

### Méthodes
1. `afficher_infos()` : affiche le nom, le prix et la quantité.
2. `calculer_valeur_totale()` : retourne `prix * quantite`.
3. `ajouter_stock(quantite_ajoutee)` : ajoute la quantité donnée au stock actuel.

## Squelette de `produit.py`

```python
class Produit:
    # TODO 1 : Constructeur __init__(self, nom, prix, quantite)

    # TODO 2 : Méthode afficher_infos(self)

    # TODO 3 : Méthode calculer_valeur_totale(self) -> retourne float

    # TODO 4 : Méthode ajouter_stock(self, quantite_ajoutee)
```

## Squelette de `main.py`

```python
from produit import Produit

# TODO 1 : Créer un produit p1 (nom, prix, quantite à votre choix)

# TODO 2 : Créer un produit p2

# TODO 3 : Appeler afficher_infos() sur p1 et p2

# TODO 4 : Appeler calculer_valeur_totale() sur p2 et afficher le résultat

# TODO 5 : Appeler ajouter_stock(3) sur p2, puis ré-afficher les infos
```

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== PRODUIT 1 ===
Nom : Stylo, Prix : 1.50 €, Quantité : 10

=== PRODUIT 2 ===
Nom : Ordinateur, Prix : 999.99 €, Quantité : 5
Valeur totale du stock : 4999.95 €

Ajout de 3 unités...
Nom : Ordinateur, Prix : 999.99 €, Quantité : 8
Valeur totale du stock : 7999.92 €
```

---