# Exercice libre — Formes géométriques

## Énoncé

Concevez un programme de calcul de surface basé sur le polymorphisme, sans squelette fourni.

### Classe parente : `Forme`

**Attribut** :
- `nom` (str)

**Constructeur** : `__init__(self, nom)`

**Méthode** :
- `calculer_surface()` : retourne la surface (à redéfinir dans chaque enfant)
- `afficher()` : affiche le nom et la surface

### Classe enfant : `Cercle` (hérite de Forme)

**Attribut** :
- `rayon` (float)

**Constructeur** : `__init__(self, rayon)`

**Redéfinition** : `calculer_surface()` retourne `π * rayon * rayon` (utilisez `math.pi`)

### Classe enfant : `Rectangle` (hérite de Forme)

**Attributs** :
- `largeur` (float)
- `hauteur` (float)

**Constructeur** : `__init__(self, largeur, hauteur)`

**Redéfinition** : `calculer_surface()` retourne `largeur * hauteur`

## Classe de test `main.py`

1. Créez une liste `formes` contenant un `Cercle(5)` et un `Rectangle(4, 6)`.
2. Parcourez la liste et appelez `afficher()` sur chaque élément.
3. Calculez la surface totale de toutes les formes.
4. Affichez le résultat.

## Contraintes

- Aucun fichier n'est fourni : vous créez toutes les classes vous-même.
- Utilisez `math.pi` pour le cercle.

## Exemple de sortie attendue

```
=== FORMES GÉOMÉTRIQUES ===
Cercle : surface = 78.54
Rectangle : surface = 24.0

Surface totale : 102.54
```

Bonne chance !