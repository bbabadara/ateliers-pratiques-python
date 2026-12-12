# Exercice guidé — Repository fichier pour les livres

## Énoncé

Créez un `LivreRepositoryFichier` qui persiste les livres dans un fichier JSON `livres.json`, et intégrez-le dans l'architecture en couches.

## Format du fichier

Le fichier `livres.json` contient un tableau JSON d'objets livres :

```json
[
  {"id": 1, "titre": "1984", "auteur": "George Orwell", "disponible": true},
  {"id": 2, "titre": "Le Petit Prince", "auteur": "Saint-Exupéry", "disponible": true}
]
```

## Classes à créer

### `livre.py`

Doit avoir une méthode `to_dict()` et une méthode statique `from_dict(d)` pour faciliter la sérialisation JSON.

### `livre_repository_fichier.py`

- `ajouter(livre)` : ajoute le livre et sauvegarde immédiatement dans le fichier.
- `lister_tous()` : lit le fichier et retourne la liste des livres.
- `trouver_par_id(id)` : lit le fichier et cherche le livre.
- `supprimer(id)` : lit le fichier, retire le livre, réécrit le fichier.

### Méthodes privées utiles

- `_charger_depuis_fichier()` : lit le fichier JSON, parse les objets `Livre`.
- `_sauvegarder_dans_fichier()` : écrit tous les livres dans le fichier JSON.

## Classe de test `main.py`

1. Instanciez un `LivreRepositoryFichier("livres.json")`.
2. Instanciez un `LivreService` avec ce repository.
3. Instanciez un `LibraryMenu` avec ce service.
4. Ajoutez des livres via le menu.
5. Quittez le programme, relancez-le : les livres doivent encore être là (persistance).

## Exécution

```bash
python main.py
```

## Vérification

Après avoir ajouté des livres et quitté, ouvrez le fichier `livres.json` avec un éditeur de texte : vous devez y voir vos livres au format JSON.

---