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
