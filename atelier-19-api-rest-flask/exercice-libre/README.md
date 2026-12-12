# Exercice libre — API REST Commandes avec Flask

## Énoncé

Concevez, sans squelette fourni, une API REST complète pour gérer des commandes et des articles avec Flask.

## Ressources attendues

1. `POST /api/commandes` — créer une commande (avec liste d'articles et quantités).
2. `GET /api/commandes` — lister toutes les commandes.
3. `GET /api/commandes/<int:id>` — récupérer une commande par ID.
4. `PUT /api/commandes/<int:id>` — mettre à jour une commande.
5. `DELETE /api/commandes/<int:id>` — supprimer une commande.
6. `GET /api/commandes/<int:id>/total` — calculer et retourner le montant total de la commande.
7. `GET /api/commandes/recherche?client=...` — filtrer les commandes par nom de client.

## Modèle suggéré

- `Commande` : id, client (nom), date, liste d'articles (`List<Article>`)
- `Article` : id, nom, prix_unitaire, quantite

## Contraintes

- Aucun fichier n'est fourni : créez `app.py` et `requirements.txt` vous-même.
- Retournez des codes HTTP appropriés (200, 201, 204, 404).
- Utilisez `jsonify` et `request.get_json()`.
- Stockez les données en mémoire (`dict` ou `list`).

## Lancement

```bash
pip install flask
python app.py
```

Testez avec `curl` ou Postman.

Bonne chance !