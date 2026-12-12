from model.livre import Livre
from repository.livre_repository import LivreRepository

class LivreService:
    def __init__(self, repository: LivreRepository):
        self._repository = repository

    # TODO : ajouter_livre(), lister_livres(), emprunter_livre(),
    #        retourner_livre(), rechercher_par_titre()
