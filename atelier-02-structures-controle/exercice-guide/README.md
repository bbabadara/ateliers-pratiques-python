# Exercice guidé — Table de multiplication

## Énoncé

Écrivez un programme Python qui affiche la table de multiplication d'un nombre choisi par l'utilisateur.

Le programme doit :

1. Afficher `=== TABLE DE MULTIPLICATION ===` ;
2. Demander un nombre entier à l'utilisateur ;
3. Afficher la table de multiplication de ce nombre de 1 à 10, sous la forme :
   ```
   5 x 1 = 5
   5 x 2 = 10
   ...
   5 x 10 = 50
   ```
4. Calculer et afficher la **somme de tous les résultats** de la table ;
5. Afficher `=== FIN ===`.

## Contraintes

- Utilisez une boucle `for` avec `range(1, 11)`.
- Utilisez une variable pour accumuler la somme.

## Squelette à compléter

Ouvrez `main.py` et remplacez les `# TODO`.

```python
# TODO 1 : Afficher le titre "=== TABLE DE MULTIPLICATION ==="

# TODO 2 : Demander et lire le nombre entier avec int(input())

# TODO 3 : Déclarer une variable somme initialisée à 0

# TODO 4 : Boucle for de 1 à 10 (inclus)
#          À l'intérieur :
#          - calculer le produit
#          - afficher "n x i = produit"
#          - ajouter le produit à la somme

# TODO 5 : Afficher la somme totale

# TODO 6 : Afficher "=== FIN ==="
```

## Exécution

```bash
python main.py
```

Exemple d'exécution :

```
=== TABLE DE MULTIPLICATION ===
Entrez un nombre : 7
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
Somme des résultats : 385
=== FIN ===
```

---