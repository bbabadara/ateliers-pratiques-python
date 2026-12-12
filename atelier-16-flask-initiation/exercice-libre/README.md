# Exercice libre — API REST TODO List avec Flask

## Énoncé

Concevez, sans squelette fourni, une API REST Flask pour gérer une liste de tâches (TODO).

## Ressources attendues

1. `GET /api/taches` — lister toutes les tâches
2. `GET /api/taches/<int:id>` — récupérer une tâche par ID
3. `POST /api/taches` — créer une tâche (JSON : `{"titre": "...", "termine": false}`)
4. `PUT /api/taches/<int:id>` — mettre à jour une tâche
5. `DELETE /api/taches/<int:id>` — supprimer une tâche

## Contraintes

- Aucun fichier n'est fourni : créez `app.py` et `requirements.txt` vous-même.
- Stockez les tâches en mémoire (une liste Python).
- Retournez des codes HTTP appropriés (200, 201, 204, 404).
- Utilisez `jsonify` et `request.get_json()`.

## Lancement

```bash
pip install flask
python app.py
```

Testez avec `curl` ou Postman.

Bonne chance !