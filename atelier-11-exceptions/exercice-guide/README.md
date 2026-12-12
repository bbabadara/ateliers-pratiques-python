# Exercice guidé — Validation d'âge avec exception personnalisée

## Énoncé

Créez une exception personnalisée et utilisez-la dans un programme qui valide l'âge d'un utilisateur.

### 1. Exception personnalisée : `AgeInvalideException`

Créez une classe `AgeInvalideException` qui hérite de `Exception` et prend un message en paramètre.

### 2. Classe `Utilisateur`

**Attribut** :
- `age` (int)

**Méthode** :
- `set_age(age)` : si `age < 0` ou `age > 120`, lève `AgeInvalideException` avec un message descriptif. Sinon, affecte l'âge.

**Getter** :
- `get_age()` : retourne l'âge.

## Squelette de `age_invalide_exception.py`

```python
class AgeInvalideException(Exception):
    # TODO : Constructeur prenant un message et appelant super().__init__(message)

```

## Squelette de `utilisateur.py`

```python
from age_invalide_exception import AgeInvalideException

class Utilisateur:
    # TODO : Attribut age, getter get_age(), setter set_age(age) avec validation

```

## Squelette de `main.py`

```python
from utilisateur import Utilisateur
from age_invalide_exception import AgeInvalideException

# TODO 1 : Demander l'âge à l'utilisateur avec input()

# TODO 2 : Créer un Utilisateur

# TODO 3 : try/except/finally
#          try:
#              utilisateur.set_age(age)
#              print(f"Âge enregistré : {utilisateur.get_age()} ans")
#          except AgeInvalideException as e:
#              print(f"Erreur : {e}")
#          finally:
#              print("Programme terminé.")
```

## Exécution

```bash
python main.py
```

Exemples d'exécution :

```
Entrez votre âge : 25
Âge enregistré : 25 ans
Programme terminé.
```

```
Entrez votre âge : -5
Erreur : L'âge doit être compris entre 0 et 120.
Programme terminé.
```

---