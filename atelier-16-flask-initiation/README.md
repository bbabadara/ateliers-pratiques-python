# Atelier 16 — Initiation Flask (pip, JDK-like : Python 3.10+)

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Installer Flask avec `pip` ;
2. Créer une application Flask minimale avec `@app.route` ;
3. Comprendre le cycle requête/réponse HTTP ;
4. Utiliser `app.run()` pour lancer le serveur de développement ;
5. Comprendre la différence entre un script Python pur et une application web Flask.

---

## 1. Qu'est-ce que Flask ?

Flask est un **micro-framework web** pour Python. Contrairement à Django (qui est "batteries included"), Flask fournit le strict minimum : routage, requêtes, réponses, templates. Vous ajoutez ce dont vous avez besoin (base de données, authentification, etc.) via des extensions.

---

## 2. Installation

```bash
pip install flask
```

---

## 3. Votre première application Flask

Créez un fichier `app.py` :

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def accueil():
    return "Bienvenue sur mon application Flask !"

@app.route("/bonjour")
def bonjour():
    return "Bonjour depuis Flask !"

if __name__ == "__main__":
    app.run(debug=True)
```

### Explication

| Élément | Rôle |
|---------|------|
| `Flask(__name__)` | Crée l'instance de l'application |
| `@app.route("/")` | Décorateur qui associe l'URL `/` à la fonction `accueil()` |
| `return "..."` | La valeur retournée est envoyée au navigateur comme corps de la réponse HTTP |
| `app.run(debug=True)` | Lance le serveur de développement avec rechargement automatique |

---

## 4. Lancer l'application

```bash
python app.py
```

Puis ouvrez votre navigateur à l'adresse :

```
http://127.0.0.1:5000/
http://127.0.0.1:5000/bonjour
```

---

## 5. Routes avec paramètres

Vous pouvez capturer des parties de l'URL :

```python
@app.route("/utilisateur/<nom>")
def profil(nom):
    return f"Profil de {nom}"

@app.route("/article/<int:id_article>")
def article(id_article):
    return f"Article n°{id_article}"
```

---

## 6. Exemple complet : mini-API de livres (en mémoire)

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

livres = [
    {"id": 1, "titre": "1984", "auteur": "George Orwell"},
    {"id": 2, "titre": "Le Petit Prince", "auteur": "Antoine de Saint-Exupéry"}
]


@app.route("/api/livres", methods=["GET"])
def lister_livres():
    return jsonify(livres)


@app.route("/api/livres/<int:id_livre>", methods=["GET"])
def get_livre(id_livre):
    for livre in livres:
        if livre["id"] == id_livre:
            return jsonify(livre)
    return jsonify({"erreur": "Livre introuvable"}), 404


@app.route("/api/livres", methods=["POST"])
def ajouter_livre():
    data = request.get_json()
    nouveau_id = max(l["id"] for l in livres) + 1
    nouveau_livre = {"id": nouveau_id, "titre": data["titre"], "auteur": data["auteur"]}
    livres.append(nouveau_livre)
    return jsonify(nouveau_livre), 201


if __name__ == "__main__":
    app.run(debug=True)
```

Testez avec `curl` :

```bash
curl http://127.0.0.1:5000/api/livres
curl http://127.0.0.1:5000/api/livres/1
curl -X POST http://127.0.0.1:5000/api/livres \
  -H "Content-Type: application/json" \
  -d '{"titre":"Fondation","auteur":"Asimov"}'
```

---

## 7. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer une calculatrice web avec Flask (routes pour addition, soustraction, multiplication, division).

### Exercice libre

Voir le dossier `exercice-libre/`. Créer une API REST simple pour gérer des tâches (TODO list) avec Flask.

---