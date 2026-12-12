# Atelier 18 — Flask + SQLAlchemy

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Installer Flask-SQLAlchemy avec `pip` ;
2. Configurer une base de données SQLite avec Flask ;
3. Créer des modèles SQLAlchemy avec `db.Model`, `db.Column`, `db.Integer`, `db.String` ;
4. Créer, lire, mettre à jour et supprimer des enregistrements (CRUD) ;
5. Utiliser une base de données dans une application Flask avec templates.

---

## 1. Installation

```bash
pip install flask flask-sqlalchemy
```

---

## 2. Configuration

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bibliotheque.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
```

---

## 3. Créer un modèle : `Livre`

```python
from datetime import datetime

class Livre(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(100), nullable=False)
    auteur = db.Column(db.String(100), nullable=False)
    annee = db.Column(db.Integer, nullable=False)
    disponible = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<Livre {self.titre}>"
```

---

## 4. Créer les tables et ajouter des données

```python
with app.app_context():
    db.create_all()  # crée les tables si elles n'existent pas

    # Ajouter un livre
    livre = Livre(titre="1984", auteur="George Orwell", annee=1949)
    db.session.add(livre)
    db.session.commit()
```

---

## 5. Requêtes SQLAlchemy

```python
# Lister tous les livres
livres = Livre.query.all()

# Récupérer par ID
livre = Livre.query.get(1)

# Filtrer
livres_disponibles = Livre.query.filter_by(disponible=True).all()

# Mettre à jour
livre.titre = "Nouveau titre"
db.session.commit()

# Supprimer
db.session.delete(livre)
db.session.commit()
```

---

## 6. Exemple complet : application Flask avec SQLAlchemy et templates

```python
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bibliotheque.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


class Livre(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(100), nullable=False)
    auteur = db.Column(db.String(100), nullable=False)
    disponible = db.Column(db.Boolean, default=True)


@app.route("/")
def accueil():
    return render_template("accueil.html")


@app.route("/livres")
def lister_livres():
    livres = Livre.query.all()
    return render_template("livres.html", livres=livres)


@app.route("/ajouter", methods=["GET", "POST"])
def ajouter_livre():
    if request.method == "POST":
        titre = request.form.get("titre")
        auteur = request.form.get("auteur")
        livre = Livre(titre=titre, auteur=auteur)
        db.session.add(livre)
        db.session.commit()
        return redirect(url_for("lister_livres"))
    return render_template("ajouter.html")


@app.route("/supprimer/<int:id>")
def supprimer_livre(id):
    livre = Livre.query.get(id)
    if livre:
        db.session.delete(livre)
        db.session.commit()
    return redirect(url_for("lister_livres"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
```

---

## 7. Template `livres.html` avec SQLAlchemy

```html
{% extends "base.html" %}

{% block content %}
<h1>Liste des livres</h1>
<a href="{{ url_for('ajouter_livre') }}">Ajouter un livre</a>

<ul>
    {% for livre in livres %}
        <li>
            {{ livre.titre }} par {{ livre.auteur }}
            {% if livre.disponible %} (Disponible){% else %} (Indisponible){% endif %}
            <a href="{{ url_for('supprimer_livre', id=livre.id) }}">[Supprimer]</a>
        </li>
    {% endfor %}
</ul>
{% endblock %}
```

---

## 8. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer une application Flask + SQLAlchemy pour gérer des livres (CRUD complet avec base SQLite).

### Exercice libre

Voir le dossier `exercice-libre/`. Créer une application de gestion de tâches (TODO) avec Flask + SQLAlchemy (titre, description, termine, date_creation).

---