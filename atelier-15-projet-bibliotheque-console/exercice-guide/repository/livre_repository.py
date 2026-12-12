import json
from pathlib import Path
from model.livre import Livre

class LivreRepository:
    def __init__(self, nom_fichier="data/livres.json"):
        self._chemin = Path(nom_fichier)
        self._livres = []
        self._next_id = 1
        self._charger_depuis_fichier()

    # TODO : _charger_depuis_fichier(), _sauvegarder_dans_fichier(),
    #        ajouter(), lister_tous(), trouver_par_id(), supprimer(), modifier()
