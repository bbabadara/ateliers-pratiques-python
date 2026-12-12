# Exercice libre — Employés et salaires

## Énoncé

Concevez une hiérarchie de classes pour gérer les employés d'une entreprise, sans squelette fourni.

### Classe parente : `Employe`

**Attributs** :
- `nom` (str)
- `salaire_base` (float)

**Constructeur** : `__init__(self, nom, salaire_base)`

**Méthodes** :
- `calculer_salaire_total()` : retourne `salaire_base` (à redéfinir dans les enfants).
- `afficher_infos()` : affiche le nom et le salaire total.

### Classe enfant : `Technicien` (hérite de Employe)

**Attribut supplémentaire** :
- `prime_technique` (float)

**Constructeur** : `__init__(self, nom, salaire_base, prime_technique)`

**Redéfinition** : `calculer_salaire_total()` retourne `salaire_base + prime_technique`.

### Classe enfant : `Vendeur` (hérite de Employe)

**Attribut supplémentaire** :
- `ventes` (float, montant total des ventes en €)

**Constructeur** : `__init__(self, nom, salaire_base, ventes)`

**Redéfinition** : `calculer_salaire_total()` retourne `salaire_base + (ventes * 0.05)` (5% de commission).

## Classe de test `main.py`

Créez un fichier `main.py` qui :
1. Instancie un `Technicien` et un `Vendeur`.
2. Affiche les informations de chacun (nom, salaire total).
3. Compare qui gagne le plus.

## Contraintes

- Aucun fichier n'est fourni : vous créez `employe.py`, `technicien.py`, `vendeur.py` et `main.py` vous-même.
- Utilisez `super()` dans les constructeurs des enfants.

## Exemple de sortie attendue

```
=== TECHNICIEN ===
Nom : Alice
Salaire total : 2800.0 €

=== VENDEUR ===
Nom : Bob
Salaire total : 3250.0 €

Le vendeur gagne plus que le technicien.
```

Bonne chance !