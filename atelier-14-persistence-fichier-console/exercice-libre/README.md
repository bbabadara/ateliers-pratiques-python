# Exercice libre — Persistance complète (livres, utilisateurs, emprunts)

## Énoncé

Partant de l'exercice guidé, étendez la persistance à l'ensemble de l'application, sans squelette fourni.

## Besoins

1. **Livres** : déjà sauvegardés dans `livres.json` (exercice guidé).
2. **Utilisateurs** : sauvegardés dans `utilisateurs.json` avec le format `{"id": ..., "nom": ..., "prenom": ..., "email": ..., "role": ...}`.
3. **Emprunts** : sauvegardés dans `emprunts.json` avec le format `{"id": ..., "utilisateur_id": ..., "livre_id": ..., "date_emprunt": ..., "date_retour_prevue": ..., "statut": ...}`.

## Fonctionnalités attendues

- Au démarrage, l'application charge les trois fichiers.
- Chaque ajout/modification/suppression met à jour le fichier correspondant immédiatement.
- Si un fichier n'existe pas encore, il est créé lors de la première sauvegarde.
- Gestion propre des `FileNotFoundError` et `JSONDecodeError` avec `try/except`.

## Contraintes

- Aucun fichier n'est fourni : vous adaptez ou créez toutes les classes nécessaires.
- Respectez l'architecture en couches (Modèle / Repository / Service / Menu).
- Utilisez `pathlib` et `json` pour la lecture/écriture.

## Exemple de structure attendue

```
livres.json       -> [{"id": 1, "titre": "1984", "auteur": "George Orwell", "disponible": true}]
utilisateurs.json -> [{"id": 1, "nom": "Dupont", "prenom": "Jean", "email": "jean@biblio.fr", "role": "LECTEUR"}]
emprunts.json     -> [{"id": 1, "utilisateur_id": 1, "livre_id": 1, "date_emprunt": "2026-01-10", "date_retour_prevue": "2026-01-24", "statut": "EN_COURS"}]
```

Bonne chance !