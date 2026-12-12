# Exercice guidé — Employés abstraits

## Énoncé

Créez une hiérarchie avec une classe abstraite `Employe` et deux classes concrètes.

### Classe abstraite : `Employe`

**Attributs** :
- `nom` (str)
- `salaire_base` (float)

**Constructeur** : `__init__(self, nom, salaire_base)`

**Méthode abstraite** :
- `calculer_salaire_total()` : retourne le salaire total (sans implémentation)

**Méthode concrète** :
- `afficher_infos()` : affiche le nom et le salaire total (en appelant `calculer_salaire_total()`)

### Classe concrète : `Technicien` (hérite de Employe)

**Attribut** :
- `prime_technique` (float)

**Constructeur** : `__init__(self, nom, salaire_base, prime_technique)`

**Implémentation** : `calculer_salaire_total()` retourne `salaire_base + prime_technique`

### Classe concrète : `Vendeur` (hérite de Employe)

**Attribut** :
- `ventes` (float, montant des ventes en €)

**Constructeur** : `__init__(self, nom, salaire_base, ventes)`

**Implémentation** : `calculer_salaire_total()` retourne `salaire_base + (ventes * 0.05)`

## Classe de test `main.py`

1. Créez une liste `employes` contenant un `Technicien` et un `Vendeur`.
2. Parcourez la liste et appelez `afficher_infos()` sur chaque élément.
3. Essayez d'instancier `Employe(...)` : Python doit refuser (`TypeError`).

## Exécution

```bash
python employe.py
python technicien.py
python vendeur.py
python main.py
```

Exemple de sortie attendue :

```
=== EMPLOYÉS ===
Technicien - Alice - Salaire total : 2800.0 €
Vendeur - Bob - Salaire total : 3250.0 €
```

---