# Exercice guidé — Livres avec Flask + SQLAlchemy

## Énoncé

Créez une application Flask avec SQLAlchemy et base SQLite pour gérer des livres (CRUD complet).

## Structure attendue

```
atelier-18/
├── app.py
├── requirements.txt
└── templates/
    ├── base.html
    ├── accueil.html
    ├── livres.html
    └── ajouter.html
```

## `app.py`

```python
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bibliotheque.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


class Livre(db.Model):
    # TODO : id, titre, auteur, disponible (db.Column appropriés)

    # TODO : __repr__


@app.route("/")
def accueil():
    # TODO : render_template("accueil.html")
    pass


@app.route("/livres")
def lister_livres():
    # TODO : Livre.query.all() puis render_template("livres.html", livres=livres)
    pass


@app.route("/ajouter", methods=["GET", "POST"])
def ajouter_livre():
    if request.method == "POST":
        # TODO : Récupérer titre et auteur avec request.form.get()
        # TODO : Créer un Livre, db.session.add(), db.session.commit()
        # TODO : redirect(url_for("lister_livres"))
        pass
    # TODO : render_template("ajouter.html")
    pass


@app.route("/supprimer/<int:id>")
def supprimer_livre(id):
    # TODO : Livre.query.get(id), db.session.delete(), db.session.commit()
    # TODO : redirect(url_for("lister_livres"))
    pass


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
```

## `requirements.txt`

```
flask
flask-sqlalchemy
```

## Templates

### `templates/base.html`

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Bibliothèque{% endblock %}</title>
</head>
<body>
    <nav>
        <a href="{{ url_for('accueil') }}">Accueil</a> |
        <a href="{{ url_for('lister_livres') }}">Livres</a> |
        <a href="{{ url_for('ajouter_livre') }}">Ajouter</a>
    </nav>
    {% block content %}{% endblock %}
</body>
</html>
```

### `templates/livres.html`

```html
{% extends "base.html" %}

{% block content %}
<h1>Liste des livres</h1>
<a href="{{ url_for('ajouter_livre') }}">Ajouter un livre</a>

{% if livres %}
    <ul>
        {% for livre in livres %}
            <li>
                {{ livre.titre }} par {{ livre.auteur }}
                {% if livre.disponible %} (Disponible){% else %} (Indisponible){% endif %}
                | <a href="{{ url_for('supprimer_livre', id=livre.id) }}">Supprimer</a>
            </li>
        {% endfor %}
    </ul>
{% else %}
    <p>Aucun livre.</p>
{% endif %}
{% endblock %}
```

### `templates/ajouter.html`

```html
{% extends "base.html" %}

{% block content %}
<h1>Ajouter un livre</h1>
<form method="post">
    <label>Titre : <input type="text" name="titre"></label><br><br>
    <label>Auteur : <input type="text" name="auteur"></label><br><br>
    <button type="submit">Ajouter</button>
</form>
<a href="{{ url_for('lister_livres') }}">Retour</a>
{% endblock %}
```

## Exécution

```bash
pip install -r requirements.txt
python app.py
```

Puis ouvrez `http://127.0.0.1:5000/livres`.

---