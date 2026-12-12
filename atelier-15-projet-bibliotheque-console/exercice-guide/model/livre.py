class Livre:
    def __init__(self, id, isbn, titre, auteur, categorie_id, quantite, disponible=True):
        self.id = id
        self.isbn = isbn
        self.titre = titre
        self.auteur = auteur
        self.categorie_id = categorie_id
        self.quantite = quantite
        self.disponible = disponible

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
