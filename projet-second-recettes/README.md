# 🍳 Projet Second — Site de recettes de cuisine (Python Flask/Django)

Ce projet est une application complète de gestion de recettes de cuisine, indépendante du projet bibliothèque. Elle met en pratique la POO Python, Flask, SQLAlchemy et l'API REST.

## Fonctionnalités attendues

| Domaine | Entités | Fonctionnalités |
|---------|---------|-----------------|
| **Recettes** | Recette, Categorie, Ingredient | Créer, modifier, supprimer des recettes, rechercher par ingrédient/catégorie |
| **Ingrédients** | Ingredient, Unité mesure | Gérer le catalogue des ingrédients, quantités |
| **Favoris** | Favoris, Utilisateur, Recette | Ajouter aux favoris, consulter les recettes favorites |
| **Utilisateurs** | Utilisateur, Rôle (Contributeur, Lecteur, Admin) | Authentification, publication de recettes, modération |

## Rôles et permissions

| Rôle | Peut publier une recette | Peut modifier une recette | Peut supprimer une recette | Peut modérer les commentaires |
|------|------------------------|--------------------------|---------------------------|------------------------------|
| Lecteur | ❌ | ❌ | ❌ | ❌ |
| Contributeur | ✅ | ✅ (ses propres recettes) | ❌ | ❌ |
| Admin | ✅ | ✅ (toutes) | ✅ | ✅ |

## Règles métier

- Une recette doit avoir au moins un ingrédient et une étape de préparation.
- Un contributeur ne peut modifier que ses propres recettes (sauf si admin).
- Une recette publiée ne peut être supprimée que par un administrateur.
- Les ingrédients ont une quantité et une unité de mesure.

## Architecture attendue

```
recettes-cuisine/
├── app.py                 # Point d'entrée Flask/Django
├── config.py              # Configuration base de données
├── modeles/
│   ├── Recette.py
│   ├── Ingredient.py
│   ├── Categorie.py
│   └── Utilisateur.py
├── controleurs/
│   ├── recettes.py
│   ├── ingredients.py
│   ├── utilisateurs.py
│   └── favoris.py
├── vues/
│   ├── layout/
│   ├── recettes/
│   ├── ingredients/
│   ├── utilisateurs/
│   └── favoris/
├── static/
│   ├── css/
│   └── images/
└── templates/
    └── (pour Flask/Django)
```

## Exercices associés

Cet exercice peut être réalisé en parallèle des ateliers 00 à 20 du cours Python. Chaque atelier peut être appliqué à ce projet (classes, POO, Flask, SQLAlchemy, API REST, Django).

---

*Ce projet est un exercice d'application indépendant. Il n'est pas lié au projet bibliothèque du cours principal.*