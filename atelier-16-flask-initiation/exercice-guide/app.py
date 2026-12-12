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
