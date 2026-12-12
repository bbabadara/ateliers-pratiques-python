# Exercice libre — Tâches (TODO) avec Flask + SQLAlchemy

## Énoncé

Concevez, sans squelette fourni, une application Flask de gestion de tâches (TODO) avec base SQLite via SQLAlchemy.

## Entité `Tâche`

- `id` (Integer, primary key)
- `titre` (String, non null)
- `description` (String, nullable)
- `termine` (Boolean, default False)
- `date_creation` (DateTime, default now)

## Fonctionnalités attendues

1. Lister toutes les tâches (avec indication terminée / non terminée).
2. Ajouter une tâche (formulaire HTML).
3. Marquer une tâche comme terminée / non terminée.
4. Supprimer une tâche.

## Contraintes

- Aucun fichier n'est fourni.
- Utilisez Flask, Flask-SQLAlchemy, SQLite, templates Jinja2.
- `db.create_all()` dans `app.app_context()`.

## Lancement

```bash
pip install flask flask-sqlalchemy
python app.py
```

Puis ouvrez `http://127.0.0.1:5000/`.

Bonne chance !