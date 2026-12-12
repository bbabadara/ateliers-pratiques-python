# Exercice guidé — Animaux polymorphes

## Énoncé

Créez un programme qui manipule une liste d'animaux de types différents via le polymorphisme.

### Classe `Animal`

**Attributs** :
- `nom` (str)

**Constructeur** : `__init__(self, nom)`

**Méthodes** :
- `faire_du_bruit()` : affiche `nom + " fait un bruit générique."`
- `deplacer()` : affiche `nom + " se déplace."`

### Classe `Chien` (hérite de Animal)

**Constructeur** : `__init__(self, nom)` appelant `super().__init__`

**Redéfinition** :
- `faire_du_bruit()` : affiche `nom + " dit : Wouaf !"`

**Méthode spécifique** :
- `rapporter()` : affiche `nom + " rapporte la balle."`

### Classe `Chat` (hérite de Animal)

**Constructeur** : `__init__(self, nom)` appelant `super().__init__`

**Redéfinition** :
- `faire_du_bruit()` : affiche `nom + " dit : Miaou !"`

**Méthode spécifique** :
- `griffer()` : affiche `nom + " griffe le canapé."`

## Classe de test `main.py`

1. Créez une liste `animaux` contenant : un `Chien("Rex")`, un `Chat("Minou")`, un `Chien("Buddy")`.
2. Parcourez la liste et appelez `faire_du_bruit()` sur chaque élément (polymorphisme).
3. Pour chaque élément, testez avec `isinstance` :
   - Si c'est un `Chien`, appelez `rapporter()`.
   - Si c'est un `Chat`, appelez `griffer()`.
4. Testez aussi un `Animal` qui est en réalité un `Chien`.

## Exécution

```bash
python animal.py
python chien.py
python chat.py
python main.py
```

Exemple de sortie attendue :

```
=== POLYMORPHISME ===
Rex dit : Wouaf !
Minou dit : Miaou !
Buddy dit : Wouaf !

=== INSTANCEOF ===
Rex rapporte la balle.
Minou griffe le canapé.
Buddy rapporte la balle.

Test cast :
Max dit : Wouaf !
Max rapporte la balle.
```

---