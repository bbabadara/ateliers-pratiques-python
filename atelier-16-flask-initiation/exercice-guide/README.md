# Exercice guidé — Calculatrice web avec Flask

## Énoncé

Créez une application Flask qui propose une calculatrice via des routes HTTP.

## Structure attendue

```
atelier-16/
├── app.py                 (@app.route pour les opérations)
└── requirements.txt       (flask)
```

## `app.py`

```python
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def accueil():
    # TODO : Retourner une page d'accueil simple avec les liens vers les opérations
    pass


@app.route("/addition/<float:a>/<float:b>")
def addition(a, b):
    # TODO : Retourner JSON {"resultat": a + b}
    pass


@app.route("/soustraction/<float:a>/<float:b>")
def soustraction(a, b):
    # TODO : Retourner JSON {"resultat": a - b}
    pass


@app.route("/multiplication/<float:a>/<float:b>")
def multiplication(a, b):
    # TODO : Retourner JSON {"resultat": a * b}
    pass


@app.route("/division/<float:a>/<float:b>")
def division(a, b):
    # TODO : Retourner JSON {"resultat": a / b} ou erreur 400 si b == 0
    pass


if __name__ == "__main__":
    app.run(debug=True)
```

## `requirements.txt`

```
flask
```

## Exécution

```bash
pip install -r requirements.txt
python app.py
```

Puis testez avec `curl` ou votre navigateur :

```bash
curl http://127.0.0.1:5000/addition/10/5
curl http://127.0.0.1:5000/division/10/0
```

Exemple de sortie attendue :

```json
{"resultat": 15.0}
```

---