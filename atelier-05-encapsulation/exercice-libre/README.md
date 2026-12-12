# Exercice libre — Personne encapsulée

## Énoncé

Concevez une classe `Personne` entièrement par vous-même, sans squelette fourni.

### Attributs privés
- `_nom` (str)
- `_prenom` (str)
- `_age` (int)
- `_email` (str)

### Constructeurs
1. Constructeur par défaut (tous les attributs à des valeurs par défaut).
2. Constructeur paramétré avec les quatre attributs (utilisant les setters pour validation).

### Propriétés et setters avec validation

| Attribut | Règles de validation |
|----------|---------------------|
| `nom` | Pas None, pas vide après strip. Sinon "Inconnu". |
| `prenom` | Pas None, pas vide après strip. Sinon "Inconnu". |
| `age` | Entre 0 et 120. Sinon 0. |
| `email` | Doit contenir un `@` et un `.`. Sinon "email@invalide.fr". |

### Méthodes supplémentaires
- `afficher_infos()` : affiche toutes les informations.
- `est_majeur()` : retourne `True` si age >= 18.

## Classe de test `main.py`

Créez une classe `main.py` qui :
- Crée une personne avec des données valides.
- Tente de modifier chaque attribut avec des données invalides (vérifier que le setter rejette).
- Affiche les informations avant et après.
- Teste `est_majeur()`.

## Contraintes

- Aucun fichier n'est fourni : vous créez `personne.py` et `main.py` vous-même.
- Tous les attributs doivent être "privés" (`_nom`, `_prenom`, etc.).

## Exemple de sortie attendue

```
=== PERSONNE ===
Nom : Dupont
Prénom : Jean
Âge : 25 ans
Email : jean.dupont@example.com
Majeur : True

Tentatives de modification avec des valeurs invalides...
Nom invalide -> rejeté.
Âge invalide (-5) -> rejeté.
Email invalide -> rejeté.

=== PERSONNE (après tentatives) ===
Nom : Dupont
Prénom : Jean
Âge : 25 ans
Email : jean.dupont@example.com
Majeur : True
```

Bonne chance !