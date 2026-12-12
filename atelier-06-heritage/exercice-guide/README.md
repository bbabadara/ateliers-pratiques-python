# Exercice guidé — Véhicules

## Énoncé

Créez une hiérarchie de classes pour gérer différents types de véhicules.

### Classe parente : `Vehicule`

**Attributs** :
- `marque` (str)
- `modele` (str)
- `annee` (int)

**Constructeur** : `__init__(self, marque, modele, annee)`

**Méthodes** :
- `afficher_infos()` : affiche marque, modèle et année.
- `demarrer()` : affiche "Le véhicule démarre."

### Classe enfant : `Voiture` (hérite de Vehicule)

**Attribut supplémentaire** :
- `nb_portes` (int)

**Constructeur** : `__init__(self, marque, modele, annee, nb_portes)` qui appelle `super().__init__`.

**Méthodes** :
- `afficher_infos()` : appelle `super().afficher_infos()` puis affiche le nombre de portes.
- `ouvrir_coffre()` : affiche "Ouverture du coffre."

### Classe enfant : `Camion` (hérite de Vehicule)

**Attribut supplémentaire** :
- `charge_max` (float, en tonnes)

**Constructeur** : `__init__(self, marque, modele, annee, charge_max)` qui appelle `super().__init__`.

**Méthodes** :
- `afficher_infos()` : appelle `super().afficher_infos()` puis affiche la charge max.
- `charger_marchandise()` : affiche "Chargement de marchandise (max X tonnes)."

## Classe de test `main.py`

Créez un fichier `main.py` qui :
1. Instancie une `Voiture` et un `Camion`.
2. Appelle `afficher_infos()` sur chacun.
3. Appelle `demarrer()` sur chacun.
4. Appelle les méthodes spécifiques (`ouvrir_coffre`, `charger_marchandise`).

## Exécution

```bash
python vehicule.py
python voiture.py
python camion.py
python main.py
# ou tout simplement :
python main.py  (si les classes sont importées)
```

Exemple de sortie attendue :

```
=== VOITURE ===
Marque : Toyota, Modèle : Corolla, Année : 2020
Portes : 4
Le véhicule démarre.
Ouverture du coffre.

=== CAMION ===
Marque : Renault, Modèle : Master, Année : 2018
Charge max : 3.5 tonnes
Le véhicule démarre.
Chargement de marchandise (max 3.5 tonnes).
```

---