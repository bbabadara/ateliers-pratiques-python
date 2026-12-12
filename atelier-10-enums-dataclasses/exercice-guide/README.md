# Exercice guidé — Catalogue de livres avec Enum et Dataclass

## Énoncé

Créez une enum `CategorieLivre`, un dataclass `LivreInfo`, et utilisez des f-strings pour construire un résumé.

### Enum `CategorieLivre`

Déclarez une enum avec les constantes suivantes, chacune ayant un `libelle` et un `taux_tva` :

- `ROMAN = ("Roman", 0.055)`
- `BD = ("Bande dessinée", 0.055)`
- `ESSAI = ("Essai", 0.20)`
- `MANGA = ("Manga", 0.055)`

Chaque constante a :
- un attribut `libelle` (str)
- un attribut `taux_tva` (float)
- un constructeur `__init__(self, libelle, taux_tva)`
- des méthodes `get_libelle()` et `get_taux_tva()`

### Dataclass `LivreInfo`

Déclarez un dataclass avec :
- `titre: str`
- `categorie: CategorieLivre`
- `prix_ht: float`

### Classe de test `main.py`

1. Créez un `LivreInfo` avec des valeurs de votre choix.
2. Calculez le prix TTC : `prix_ht * (1 + categorie.get_taux_tva())`.
3. Utilisez une f-string pour construire une chaîne de résumé :
   ```
   Titre: [titre]
   Catégorie: [libelle]
   Prix HT: [prix_ht] €
   Prix TTC: [prix_ttc] €
   ```
4. Affichez le résumé.

## Exécution

```bash
python main.py
```

Exemple de sortie attendue :

```
=== RÉSUMÉ DU LIVRE ===
Titre: 1984
Catégorie: Roman
Prix HT: 12.00 €
Prix TTC: 12.66 €
=======================
```

---