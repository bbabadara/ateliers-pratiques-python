# Exercice libre — Notes d'étudiants

## Énoncé

Concevez un programme Python de gestion de notes d'étudiants, sans squelette fourni.

## Besoins

1. Stocker les étudiants dans une liste de dictionnaires. Chaque étudiant a :
   - `nom` (str)
   - `notes` (list de floats)

2. Fonctions à implémenter :
   - `ajouter_etudiant(nom, notes)` : ajoute un étudiant.
   - `calculer_moyenne(etudiant)` : retourne la moyenne des notes d'un étudiant.
   - `etudiant_avec_meilleure_moyenne()` : retourne l'étudiant ayant la meilleure moyenne.
   - `afficher_tous()` : affiche tous les étudiants avec leur moyenne.

3. Un menu texte (boucle `while`) permet de :
   1. Ajouter un étudiant
   2. Afficher tous les étudiants et leurs moyennes
   3. Afficher l'étudiant avec la meilleure moyenne
   4. Quitter

## Contraintes

- Aucun squelette n'est fourni.
- Gérez le cas où la liste des notes est vide (moyenne = 0).
- Gérez le cas où il n'y a aucun étudiant.

## Exemple de sortie attendue

```
=== GESTION DES NOTES ===
1. Ajouter un étudiant
2. Afficher tous les étudiants
3. Étudiant avec la meilleure moyenne
4. Quitter
Votre choix : 1
Nom : Alice
Notes (séparées par des espaces) : 14 16 12
Étudiant ajouté.

Votre choix : 2
Alice : moyenne 14.00

Votre choix : 3
Meilleure moyenne : Alice (14.00)

Votre choix : 4
=== FIN ===
```

Bonne chance !