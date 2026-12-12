# Exercice libre — Panier d'achat

## Énoncé

Concevez un programme de panier d'achat utilisant un dictionnaire, sans squelette fourni.

## Besoins

1. Un panier est représenté par un `dict` où la clé est le nom du produit (str) et la valeur est la quantité (int).
2. Un catalogue de produits est un `dict` où la clé est le nom et la valeur est le prix unitaire (float).

## Fonctionnalités attendues

1. Ajouter un article au panier (si l'article existe déjà, augmenter la quantité).
2. Retirer un article du panier.
3. Afficher le contenu du panier (nom, quantité, prix unitaire, sous-total).
4. Calculer et afficher le total du panier.
5. Vider le panier.

Utilisez une boucle `while` avec un menu texte (1. Ajouter, 2. Retirer, 3. Afficher, 4. Total, 5. Vider, 6. Quitter).

## Contraintes

- Aucun fichier n'est fourni : vous créez tout vous-même.
- Utilisez un dictionnaire pour le panier et un dictionnaire pour le catalogue.
- Gérez le cas où un produit n'existe pas dans le catalogue.
- Gérez le cas où le panier est vide.

## Exemple de sortie attendue

```
=== PANIER D'ACHAT ===
Catalogue : Pomme (0.50 €), Pain (1.20 €), Lait (0.90 €)

1. Ajouter un article
2. Retirer un article
3. Afficher le panier
4. Afficher le total
5. Vider le panier
6. Quitter
Votre choix : 1
Nom de l'article : Pomme
Quantité : 3
Ajouté avec succès.

Votre choix : 1
Nom de l'article : Pomme
Quantité : 2
Ajouté avec succès.

Votre choix : 3
=== PANIER ===
Pomme x 5 = 2.50 €

Votre choix : 4
Total : 2.50 €

Votre choix : 6
=== FIN ===
```

Bonne chance !