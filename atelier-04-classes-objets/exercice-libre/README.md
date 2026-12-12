# Exercice libre — Compte bancaire

## Énoncé

Concevez une classe `CompteBancaire` entièrement par vous-même, sans squelette fourni.

### Attributs
- `titulaire` (str)
- `solde` (float)

### Constructeur
- `__init__(self, titulaire, solde_initial=0.0)`

### Méthodes
1. `deposer(self, montant)` : ajoute le montant au solde (si montant > 0).
2. `retirer(self, montant)` : retire le montant si le solde est suffisant. Retourne `True` si succès, `False` sinon.
3. `afficher_solde(self)` : affiche le solde actuel.
4. `get_titulaire(self)` : retourne le nom du titulaire.

## Classe de test `main.py`

Créez une classe `main.py` qui :
- Crée deux comptes (un avec solde initial, un par défaut).
- Effectue plusieurs dépôts et retraits.
- Affiche les soldes après chaque opération.
- Tente un retrait supérieur au solde pour vérifier qu'il est refusé.

## Contraintes

- Aucun fichier n'est fourni : vous créez `compte_bancaire.py` et `main.py` vous-même.

## Exemple de sortie attendue

```
=== COMPTE DE Alice ===
Solde initial : 1000.0 €
Dépôt de 500.0 € effectué.
Solde après dépôt : 1500.0 €
Retrait de 200.0 € effectué.
Solde après retrait : 1300.0 €
Tentative de retrait de 2000.0 € : refusée (solde insuffisant).
Solde final : 1300.0 €
```

Bonne chance !