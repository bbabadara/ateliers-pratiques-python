# 🏛️ Projet final — Bibliothèque numérique (Flask)

C'est l'application complète de gestion de bibliothèque, développée avec **Python**, **Flask**, **Flask-SQLAlchemy**, **Jinja2** et **Flask-Login**. C'est l'aboutissement des 20 ateliers de ce cours Python.

## Architecture

Le projet suit l'architecture en couches apprise tout au long du cours :

```
bibliotheque-flask/
├── run.py                      # Point d'entrée Flask
├── requirements.txt            # Dépendances pip
├── config.py                   # Configuration (base de données, secret key)
├── app/
│   ├── __init__.py             # Factory Flask (create_app)
│   ├── models.py               # Modèles SQLAlchemy (Utilisateur, Livre, Categorie, Emprunt)
│   ├── forms.py                # Formulaires Flask-WTF (optionnel)
│   ├── routes.py               # Routes Flask (@app.route, vues)
│   ├── api.py                  # API REST Flask (endpoints JSON, jsonify)
│   ├── templates/              # Vues Jinja2
│   │   ├── base.html
│   │   ├── accueil.html
│   │   ├── livres.html
│   │   ├── detail_livre.html
│   │   ├── ajouter_livre.html
│   │   ├── emprunts.html
│   │   ├── login.html
│   │   └── register.html
│   └── static/                 # CSS, JS, images
│       └── style.css
└── instance/                   # Base de données SQLite (bibliotheque.db)
```

## Fonctionnalités

| Rôle | Fonctionnalités |
|------|-----------------|
| **Lecteur** | Consulter les livres, rechercher, emprunter (max 3), retourner, consulter son historique |
| **Bibliothécaire** | Gérer les livres et catégories, gérer les emprunts et retours |
| **Administrateur** | Gérer les utilisateurs et rôles, consulter les statistiques |

## Règles métier

- Un lecteur ne peut pas emprunter plus de 3 livres simultanément.
- Un livre indisponible (quantité = 0) ne peut pas être emprunté.
- Un lecteur ne peut pas emprunter le même livre deux fois en même temps.
- Lors d'un emprunt : la quantité disponible diminue.
- Lors d'un retour : la quantité disponible augmente.

## Technologies

- **Python 3.10+**
- **pip** (gestion de dépendances)
- **Flask** (micro-framework web)
- **Flask-SQLAlchemy** (ORM, base SQLite)
- **Flask-Login** (authentification, sessions)
- **Jinja2** (templates HTML)
- **REST API** (`jsonify`, codes HTTP)

## Lancement

```bash
# 1. Se placer dans le dossier
cd bibliotheque-flask

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Lancer l'application
python run.py

# 4. Accéder à l'application web
# http://127.0.0.1:5000/

# 5. Accéder à l'API REST
# http://127.0.0.1:5000/api/livres
```

## Exemple de `requirements.txt`

```
flask
flask-sqlalchemy
flask-login
```

## Comptes de test (données de démarrage)

| Email | Mot de passe | Rôle |
|-------|--------------|------|
| admin@biblio.fr | admin123 | ADMIN |
| biblio@biblio.fr | biblio123 | BIBLIOTHECAIRE |
| lecteur@biblio.fr | lecteur123 | LECTEUR |

## Relation avec les ateliers

Ce projet final met en pratique tout ce qui a été vu dans le cours Python :

- **Ateliers 00-12** : Python pur, POO, collections, exceptions, architecture en couches
- **Ateliers 13-15** : Architecture en couches et menu console (préparation à Flask)
- **Atelier 16** : Initiation Flask (routes, `@app.route`)
- **Atelier 17** : Flask + Templates Jinja2 (interface web)
- **Atelier 18** : Flask + SQLAlchemy (modèles, base de données)
- **Atelier 19** : API REST Flask (endpoints JSON, `jsonify`, codes HTTP)
- **Atelier 20** : Django (framework alternatif "batteries included")

C'est l'équivalent du dossier `bibliotheque/` du cours PHP et du `bibliotheque-spring/` du cours Java, mais en **Python + Flask**.

---