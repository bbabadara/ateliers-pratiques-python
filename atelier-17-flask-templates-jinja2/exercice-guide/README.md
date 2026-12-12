# Exercice guidé — Gestion de livres avec Flask + Templates

## Énoncé

Créez une application Flask avec templates Jinja2 permettant d'ajouter des livres et d'afficher la liste.

## Structure attendue

```
atelier-17/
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

app = Flask(__name__)

livres = []
next_id = 1


@app.route("/")
def accueil():
    # TODO : Retourner render_template("accueil.html")
    pass


@app.route("/livres")
def lister_livres():
    # TODO : Retourner render_template("livres.html", livres=livres)
    pass


@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():
    global next_id
    if request.method == "POST":
        # TODO : Récupérer titre et auteur avec request.form.get()
        # TODO : Ajouter le livre à la liste avec next_id
        # TODO : Incrémenter next_id
        # TODO : Rediriger vers url_for("lister_livres")
        pass
    # TODO : Retourner render_template("ajouter.html")
    pass


if __name__ == "__main__":
    app.run(debug=True)
```

## `requirements.txt`

```
flask
```

## Templates

### `templates/base.html` (template de base avec bloc `content`)

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Mon site{% endblock %}</title>
</head>
<body>
    <nav>
        <a href="{{ url_for('accueil') }}">Accueil</a> |
        <a href="{{ url_for('lister_livres') }}">Livres</a> |
        <a href="{{ url_for('ajouter') }}">Ajouter un livre</a>
    </nav>

    {% block content %}{% endblock %}
</body>
</html>
```

### `templates/accueil.html`

```html
{% extends "base.html" %}

{% block title %}Accueil{% endblock %}

{% block content %}
<h1>Bienvenue sur la bibliothèque Flask</h1>
<p>Gérez vos livres avec des templates Jinja2.</p>
{% endblock %}
```

### `templates/livres.html`

```html
{% extends "base.html" %}

{% block title %}Liste des livres{% endblock %}

{% block content %}
<h1>Liste des livres</h1>
{% if livres %}
    <ul>
        {% for livre in livres %}
            <li>{{ livre.titre }} par {{ livre.auteur }}</li>
        {% endfor %}
    </ul>
{% else %}
    <p>Aucun livre pour le moment.</p>
{% endif %}
{% endblock %}
```

### `templates/ajouter.html`

```html
{% extends "base.html" %}

{% block title %}Ajouter un livre{% endblock %}

{% block content %}
<h1>Ajouter un livre</h1>
<form method="post">
    <label>Titre : <input type="text" name="titre"></label><br><br>
    <label>Auteur : <input type="text" name="auteur"></label><br><br>
    <button type="submit">Ajouter</button>
</form>
<a href="{{ url_for('lister_livres') }}">Retour à la liste</a>
{% endblock %}
```

## Exécution

```bash
pip install -r requirements.txt
python app.py
```

Puis ouvrez `http://127.0.0.1:5000/` dans votre navigateur.

---