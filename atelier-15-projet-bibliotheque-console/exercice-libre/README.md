# Exercice libre — Bibliothèque complète (console)

## Énoncé

Concevez entièrement, sans aucun squelette fourni, une application de gestion de bibliothèque en Python pur avec menu console.

## Spécifications fonctionnelles

### Entités
- Utilisateur (id, nom, prenom, email, role)
- Livre (id, isbn, titre, auteur, categorie, quantite)
- Categorie (id, libelle)
- Emprunt (id, utilisateur_id, livre_id, date_emprunt, date_retour_prevue, date_retour, statut)

### Rôles
- **ADMIN** : gestion utilisateurs, livres, catégories, statistiques
- **BIBLIOTHECAIRE** : gestion livres, catégories, emprunts, retours
- **LECTEUR** : consulter livres, emprunter (max 3), retourner, historique

### Règles métier
- Max 3 emprunts simultanés par lecteur.
- Livre indisponible (quantité 0) ne peut pas être emprunté.
- Pas d'emprunt du même livre deux fois en simultané.
- Retour = remise en stock.

### Persistance
- Tous les fichiers de données doivent être persistés sur disque (JSON via `pathlib` et `json`).
- Rechargement automatique au démarrage.

## Contraintes

- Aucun fichier n'est fourni : créez toutes les classes, packages et fichiers vous-même.
- Respectez strictement l'architecture en couches (Modèle / Repository / Service / Menu).
- Aucun framework (pas de Flask, pas de Django) pour cet exercice.
- Python 3.10+ uniquement.

## Livrable attendu

Un dossier contenant toutes les classes `.py`, exécutables avec `python main.py`.

Bonne chance !