class Emprunt:
    def __init__(self, id, utilisateur_id, livre_id, date_emprunt, date_retour_prevue, date_retour=None, statut="EN_COURS"):
        self.id = id
        self.utilisateur_id = utilisateur_id
        self.livre_id = livre_id
        self.date_emprunt = date_emprunt
        self.date_retour_prevue = date_retour_prevue
        self.date_retour = date_retour
        self.statut = statut

    # TODO : getters, setters, to_dict(), from_dict(), __str__()
