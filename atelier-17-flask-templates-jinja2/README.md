# Atelier 17 — Flask + Templates Jinja2

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Utiliser `render_template()` pour afficher des pages HTML ;
2. Comprendre la structure des dossiers Flask (`templates/`, `static/`) ;
3. Utiliser les boucles Jinja2 (`{% for %}`) et les conditions (`{% if %}`) ;
4. Afficher des variables dans les templates (`{{ variable }}`) ;
5. Créer des formulaires HTML et recevoir les données avec `request.form` ;
6. Rediriger après un POST (pattern Post/Redirect/Get).

---

## 1. Structure des dossiers Flask

```
mon_projet/
├── app.py
├── templates/
│   ├── base.html
│   ├── accueil.html
│   └── livres.html
└── static/
    └── style.css
```

Flask cherche automatiquement les templates dans le dossier `templates/`.

---

## 2. `render_template` et variables

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def accueil():
    return render_template("accueil.html", message="Bonjour !", utilisateur="Alice")
```

Template `templates/accueil.html` :

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Accueil</title>
</head>
<body>
    <h1>{{ message }}</h1>
    <p>Utilisateur : {{ utilisateur }}</p>
</body>
</html>
```

---

## 3. Boucles et conditions Jinja2

```python
@app.route("/livres")
def lister_livres():
    livres = [
        {"titre": "1984", "auteur": "George Orwell"},
        {"titre": "Le Petit Prince", "auteur": "Saint-Exupéry"}
    ]
    return render_template("livres.html", livres=livres)
```

Template `templates/livres.html` :

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Livres</title>
</head>
<body>
    <h1>Liste des livres</h1>
    <ul>
        {% for livre in livres %}
            <li>{{ livre.titre }} par {{ livre.auteur }}</li>
        {% endfor %}
    </ul>
</body>
</html>
```

---

## 4. Formulaires et `request.form`

```python
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

livres = []

@app.route("/ajouter-livre", methods=["GET", "POST"])
def ajouter_livre():
    if request.method == "POST":
        titre = request.form.get("titre")
        auteur = request.form.get("auteur")
        livres.append({"titre": titre, "auteur": auteur})
        return redirect(url_for("lister_livres"))  # Post/Redirect/Get
    return render_template("ajouter_livre.html")
```

Template `templates/ajouter_livre.html` :

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Ajouter un livre</title>
</head>
<body>
    <h1>Ajouter un livre</h1>
    <form method="post">
        <label>Titre : <input type="text" name="titre"></label><br>
        <label>Auteur : <input type="text" name="auteur"></label><br>
        <button type="submit">Ajouter</button>
    </form>
    <a href="{{ url_for('lister_livres') }}">Voir la liste</a>
</body>
</html>
```

---

## 5. `url_for` pour générer des URLs

Au lieu d'écrire en dur `/livres`, utilisez `url_for("nom_de_la_fonction")` :

```python
<a href="{{ url_for('lister_livres') }}">Voir les livres</a>
```

---

## 6. Exemple complet : gestion de livres avec templates

```python
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

livres = [
    {"id": 1, "titre": "1984", "auteur": "George Orwell"},
    {"id": 2, "titre": "Le Petit Prince", "auteur": "Saint-Exupéry"}
]
next_id = 3


@app.route("/")
def accueil():
    return render_template("accueil.html")


@app.route("/livres")
def lister_livres():
    return render_template("livres.html", livres=livres)


@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():
    global next_id
    if request.method == "POST":
        titre = request.form.get("titre")
        auteur = request.form.get("auteur")
        livres.append({"id": next_id, "titre": titre, "auteur": auteur})
        next_id += 1
        return redirect(url_for("lister_livres"))
    return render_template("ajouter.html")


if __name__ == "__main__":
    app.run(debug=True)
```

---

## 7. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer un contrôleur Flask avec template pour ajouter et lister des livres.

### Exercice libre

Voir le dossier `exercice-libre/`. Créer une application de gestion de contacts (nom, email, téléphone) avec liste, ajout, et affichage détaillé.

---