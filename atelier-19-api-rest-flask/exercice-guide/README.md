# Exercice guidé — API REST Livres avec Flask

## Énoncé

Créez une API REST complète pour gérer des livres avec Flask.

## Structure attendue

```
atelier-19/
├── app.py
└── requirements.txt
```

## `app.py`

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

livres = {}
next_id = 1


@app.route("/api/livres", methods=["GET"])
def lister():
    # TODO : Retourner jsonify(list(livres.values()))
    pass


@app.route("/api/livres/<int:id_livre>", methods=["GET"])
def get_par_id(id_livre):
    # TODO : Chercher le livre, retourner 404 si introuvable, sinon jsonify(livre)
    pass


@app.route("/api/livres", methods=["POST"])
def creer():
    global next_id
    # TODO : Récupérer data = request.get_json()
    # TODO : Créer le livre avec next_id, l'ajouter à livres, incrémenter next_id
    # TODO : Retourner jsonify(livre), 201
    pass


@app.route("/api/livres/<int:id_livre>", methods=["PUT"])
def modifier(id_livre):
    # TODO : Vérifier que le livre existe (404 sinon)
    # TODO : Récupérer data = request.get_json()
    # TODO : Mettre à jour titre et auteur
    # TODO : Retourner jsonify(livre mis à jour)
    pass


@app.route("/api/livres/<int:id_livre>", methods=["DELETE"])
def supprimer(id_livre):
    # TODO : Vérifier que le livre existe (404 sinon)
    # TODO : del livres[id_livre]
    # TODO : Retourner jsonify({"message": "Livre supprimé"}), 200
    pass


@app.route("/api/livres/recherche", methods=["GET"])
def rechercher():
    # TODO : Récupérer request.args.get("titre", "")
    # TODO : Filtrer les livres contenant le titre (insensible à la casse)
    # TODO : Retourner jsonify(resultats)
    pass


if __name__ == "__main__":
    app.run(debug=True)
```

## `requirements.txt`

```
flask
```

## Test avec curl

```bash
# Créer un livre
curl -X POST http://127.0.0.1:5000/api/livres \
  -H "Content-Type: application/json" \
  -d '{"isbn":"978-2-07-041057-3","titre":"LÉtranger","auteur":"Albert Camus"}'

# Lister
curl http://127.0.0.1:5000/api/livres

# Rechercher
curl "http://127.0.0.1:5000/api/livres/recherche?titre=Camus"
```

---