# Exercice libre — Gestion de contacts (Flask + Templates)

## Énoncé

Concevez, sans squelette fourni, une application Flask de gestion de contacts avec templates Jinja2.

## Fonctionnalités attendues

1. **Liste des contacts** : afficher tous les contacts (nom, email, téléphone) dans un tableau HTML.
2. **Ajout de contact** : formulaire HTML pour ajouter un contact (nom, email, téléphone).
3. **Détail d'un contact** : page affichant les informations d'un contact sélectionné (par ID dans l'URL).
4. **Suppression** : possibilité de supprimer un contact depuis la liste.

## Contraintes

- Aucun fichier n'est fourni : créez `app.py`, `requirements.txt` et les templates vous-même.
- Utilisez une `list` en mémoire (pas de base de données pour cet exercice).
- Utilisez `render_template`, `url_for`, `request.form`, `redirect`.
- Respectez l'architecture MVC (contrôleur Flask + templates).

## Lancement

```bash
pip install flask
python app.py
```

Puis ouvrez `http://127.0.0.1:5000/`.

Bonne chance !