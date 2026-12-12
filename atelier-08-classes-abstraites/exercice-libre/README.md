# Exercice libre — Produits abstraits

## Énoncé

Concevez un système de gestion de produits avec une classe abstraite, sans squelette fourni.

### Classe abstraite : `Produit`

**Attributs** :
- `ref` (str, référence)
- `libelle` (str)
- `prix_ht` (float, prix hors taxe)

**Constructeur** : `__init__(self, ref, libelle, prix_ht)`

**Méthode abstraite** :
- `calculer_prix_ttc()` : retourne le prix toutes taxes comprises

**Méthode concrète** :
- `afficher()` : affiche la référence, le libellé, le prix HT et le prix TTC

### Classe concrète : `ProduitPhysique` (hérite de Produit)

**Attribut** :
- `poids` (float, en kg)

**Constructeur** : `__init__(self, ref, libelle, prix_ht, poids)`

**TVA** : 20% (constante de classe `TVA = 0.20`)

**Implémentation** : `calculer_prix_ttc()` retourne `prix_ht * (1 + TVA)`

### Classe concrète : `ProduitNumerique` (hérite de Produit)

**Constructeur** : `__init__(self, ref, libelle, prix_ht)`

**TVA** : 5,5% (constante de classe `TVA = 0.055`)

**Implémentation** : `calculer_prix_ttc()` retourne `prix_ht * (1 + TVA)`

## Classe de test `main.py`

1. Créez une liste `produits` avec au moins un `ProduitPhysique` et un `ProduitNumerique`.
2. Affichez les détails de chacun.
3. Calculez et affichez la valeur totale du stock (somme des prix TTC).

## Contraintes

- Aucun fichier n'est fourni : vous créez toutes les classes vous-même.
- `Produit` doit être abstraite et ne doit pas pouvoir être instanciée.

## Exemple de sortie attendue

```
=== PRODUITS ===
Ref : P001 | Ordinateur portable | Prix HT : 1000.0 € | Prix TTC : 1200.0 €
Ref : P002 | Abonnement musique | Prix HT : 9.99 € | Prix TTC : 10.54 €

Valeur totale TTC : 1210.54 €
```

Bonne chance !