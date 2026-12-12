from model.role import Role

class Utilisateur:
    def __init__(self, id, nom, prenom, email, role):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.role = role

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
