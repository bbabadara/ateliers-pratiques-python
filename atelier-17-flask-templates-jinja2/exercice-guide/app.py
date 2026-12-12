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
