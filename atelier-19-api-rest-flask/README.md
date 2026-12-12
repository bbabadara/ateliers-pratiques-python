# Atelier 19 — API REST Flask

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Créer une API REST avec Flask et `jsonify` ;
2. Utiliser `request.get_json()` pour recevoir du JSON ;
3. Utiliser des paramètres d'URL (`/<int:id>`) et de requête (`?param=valeur`) ;
4. Retourner des codes HTTP appropriés avec `jsonify(..., 404)` ;
5. Tester les endpoints avec `curl`.

---

## 1. Installation

```bash
pip install flask
```

---

## 2. `jsonify` et JSON

Flask fournit `jsonify()` pour convertir un dictionnaire Python en réponse JSON avec le bon en-tête `Content-Type: application/json`.

```python
from flask import jsonify

return jsonify({"id": 1, "titre": "1984", "auteur": "George Orwell"})
```

---

## 3. Contrôleur API REST : `LivreController` (en Flask, ce sont des routes)

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

livres = {}
next_id = 1


@app.route("/api/livres", methods=["GET"])
def lister():
    return jsonify(list(livres.values()))


@app.route("/api/livres/<int:id_livre>", methods=["GET"])
def get_par_id(id_livre):
    livre = livres.get(id_livre)
    if livre is None:
        return jsonify({"erreur": "Livre introuvable"}), 404
    return jsonify(livre)


@app.route("/api/livres", methods=["POST"])
def creer():
    global next_id
    data = request.get_json()
    livre = {
        "id": next_id,
        "titre": data.get("titre"),
        "auteur": data.get("auteur")
    }
    livres[next_id] = livre
    next_id += 1
    return jsonify(livre), 201


@app.route("/api/livres/<int:id_livre>", methods=["PUT"])
def modifier(id_livre):
    if id_livre not in livres:
        return jsonify({"erreur": "Livre introuvable"}), 404
    data = request.get_json()
    livres[id_livre]["titre"] = data.get("titre", livres[id_livre]["titre"])
    livres[id_livre]["auteur"] = data.get("auteur", livres[id_livre]["auteur"])
    return jsonify(livres[id_livre])


@app.route("/api/livres/<int:id_livre>", methods=["DELETE"])
def supprimer(id_livre):
    if id_livre not in livres:
        return jsonify({"erreur": "Livre introuvable"}), 404
    del livres[id_livre]
    return jsonify({"message": "Livre supprimé"}), 200


@app.route("/api/livres/recherche", methods=["GET"])
def rechercher():
    titre = request.args.get("titre", "")
    resultats = [l for l in livres.values() if titre.lower() in l["titre"].lower()]
    return jsonify(resultats)


if __name__ == "__main__":
    app.run(debug=True)
```

---

## 4. Codes HTTP principaux

| Code | Signification | Utilisation |
|------|---------------|-------------|
| 200 OK | Succès | GET, PUT réussis |
| 201 Created | Créé | POST réussi |
| 204 No Content | Succès sans contenu | DELETE réussi |
| 400 Bad Request | Requête invalide | Données incorrectes |
| 404 Not Found | Ressource introuvable | ID inexistant |
| 500 Internal Server Error | Erreur serveur | Exception non gérée |

---

## 5. Tester avec `curl`

```bash
# Lister tous les livres
curl http://127.0.0.1:5000/api/livres

# Créer un livre
curl -X POST http://127.0.0.1:5000/api/livres \
  -H "Content-Type: application/json" \
  -d '{"titre":"1984","auteur":"George Orwell"}'

# Récupérer un livre par ID
curl http://127.0.0.1:5000/api/livres/1

# Mettre à jour un livre
curl -X PUT http://127.0.0.1:5000/api/livres/1 \
  -H "Content-Type: application/json" \
  -d '{"titre":"1984 - Édition spéciale"}'

# Supprimer un livre
curl -X DELETE http://127.0.0.1:5000/api/livres/1

# Rechercher par titre
curl "http://127.0.0.1:5000/api/livres/recherche?titre=1984"
```

---

## 6. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer une API REST complète pour les livres (CRUD + recherche) avec Flask.

### Exercice libre

Voir le dossier `exercice-libre/`. Créer une API REST pour une gestion de commande (commandes, articles, calcul du total) avec Flask.

---