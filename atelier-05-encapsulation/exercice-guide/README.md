# Exercice guidé — Livre encapsulé

## Énoncé

Écrivez une classe `Livre` avec encapsulation complète et validation, puis testez-la dans `main.py`.

### Attributs privés
- `_titre` (str)
- `_auteur` (str)
- `_prix` (float)
- `_annee_parution` (int)

### Constructeur
`__init__(self, titre, auteur, prix, annee_parution)` qui utilise les setters pour valider.

### Propriétés et setters

| Attribut | Règle de validation dans le setter |
|----------|-----------------------------------|
| `titre` | Si vide ou None → "Titre inconnu" |
| `auteur` | Si vide ou None → "Auteur inconnu" |
| `prix` | Si négatif → 0 |
| `annee_parution` | Si < 1000 ou > 2100 → 2000 |

### Méthode supplémentaire
- `afficher_infos()` : affiche toutes les informations du livre.

## Squelette de `livre.py`

```python
class Livre:
    # TODO 1 : Constructeur __init__(self, titre, auteur, prix, annee_parution)

    # TODO 2 : Property et setter pour titre (avec validation)

    # TODO 3 : Property et setter pour auteur (avec validation)

    # TODO 4 : Property et setter pour prix (prix >= 0, sinon 0)

    # TODO 5 : Property et setter pour annee_parution (entre 1000 et 2100, sinon 2000)

    # TODO 6 : Méthode afficher_infos(self)
```

## Squelette de `main.py`

```python
from livre import Livre

# TODO 1 : Créer un livre avec des valeurs valides

# TODO 2 : Afficher les infos

# TODO 3 : Tenter de modifier le prix avec une valeur négative (doit être rejeté)

# TODO 4 : Tenter de modifier l'année avec une valeur aberrante (ex: 500)

# TODO 5 : Afficher les infos à nouveau pour vérifier que les valeurs aberrantes n'ont pas été enregistrées
```

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== LIVRE ===
Titre : 1984
Auteur : George Orwell
Prix : 12.50 €
Année : 1949

Tentative de définition d'un prix négatif : rejetée.
Tentative de définition d'une année aberrante : rejetée.

=== LIVRE (après tentatives) ===
Titre : 1984
Auteur : George Orwell
Prix : 12.50 €
Année : 1949
```

---