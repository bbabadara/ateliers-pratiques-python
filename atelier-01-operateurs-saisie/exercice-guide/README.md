# Exercice guidé — Convertisseur de température

## Énoncé

Écrivez un programme Python qui convertit une température entre Celsius et Fahrenheit.

Le programme doit :

1. Afficher `=== CONVERTISSEUR DE TEMPÉRATURE ===` ;
2. Demander à l'utilisateur de choisir le sens de conversion :
   - `1` : Celsius → Fahrenheit
   - `2` : Fahrenheit → Celsius
3. Lire le choix (un entier `1` ou `2`) ;
4. Demander la valeur de la température (nombre décimal) ;
5. Appliquer la formule appropriée :
   - Celsius → Fahrenheit : `F = C × 9/5 + 32`
   - Fahrenheit → Celsius : `C = (F - 32) × 5/9`
6. Afficher le résultat avec 2 décimales (utilisez `f"{resultat:.2f}"`) ;
7. Afficher `=== FIN ===`.

## Formules

- `F = C * 9 / 5 + 32`
- `C = (F - 32) * 5 / 9`

## Squelette à compléter

Ouvrez `main.py` et remplacez les `# TODO`.

```python
# TODO 1 : Afficher le titre "=== CONVERTISSEUR DE TEMPÉRATURE ==="

# TODO 2 : Afficher le menu (1: Celsius→Fahrenheit, 2: Fahrenheit→Celsius)

# TODO 3 : Lire le choix avec int(input())

# TODO 4 : Lire la température avec float(input())

# TODO 5 : Selon le choix, calculer le résultat

# TODO 6 : Afficher le résultat avec 2 décimales

# TODO 7 : Afficher "=== FIN ==="
```

## Exécution

```bash
python main.py
```

Exemple d'exécution :

```
=== CONVERTISSEUR DE TEMPÉRATURE ===
1 - Celsius vers Fahrenheit
2 - Fahrenheit vers Celsius
Votre choix : 1
Entrez la température en Celsius : 100
Résultat : 212.00 °F
=== FIN ===
```

---