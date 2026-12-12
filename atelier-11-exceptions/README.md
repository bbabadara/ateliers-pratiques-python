# Atelier 11 — Exceptions

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre la différence entre une exception et une erreur ;
2. Utiliser `try / except / finally` pour gérer les exceptions ;
3. Lever une exception avec `raise` ;
4. Créer sa propre exception personnalisée en héritant de `Exception` ;
5. Comprendre les exceptions courantes (`ValueError`, `TypeError`, `ZeroDivisionError`, `FileNotFoundError`).

---

## 1. Qu'est-ce qu'une exception ?

Une exception est un événement qui perturbe le flux normal d'exécution d'un programme. En Python, toutes les exceptions héritent de `BaseException` :

```
BaseException
└── Exception
    ├── ValueError
    ├── TypeError
    ├── ZeroDivisionError
    ├── FileNotFoundError
    └── ...
```

---

## 2. `try / except / finally`

```python
try:
    resultat = 10 / 0
except ZeroDivisionError:
    print("Erreur : division par zéro !")
finally:
    print("Nettoyage terminé.")
```

- `try` : protège le code à risque.
- `except` : attrape un type d'exception précis. Vous pouvez avoir plusieurs `except`.
- `finally` : toujours exécuté, qu'il y ait eu une exception ou non (fermeture de fichiers, nettoyage).

Vous pouvez aussi attraper l'exception pour accéder à son message :

```python
try:
    int("abc")
except ValueError as e:
    print(f"Erreur de conversion : {e}")
```

---

## 3. Lever une exception avec `raise`

```python
def verifier_age(age):
    if age < 0:
        raise ValueError("L'âge ne peut pas être négatif.")
    if age > 120:
        raise ValueError("L'âge ne peut pas dépasser 120 ans.")
    print(f"Âge valide : {age}")
```

---

## 4. Créer sa propre exception métier

```python
class SoldeInsuffisantException(Exception):
    """Exception levée quand le solde est insuffisant pour un retrait."""
    def __init__(self, message):
        super().__init__(message)
```

Utilisation :

```python
class CompteBancaire:
    def __init__(self, solde):
        self.solde = solde

    def retirer(self, montant):
        if montant > self.solde:
            raise SoldeInsuffisantException(
                f"Solde insuffisant : {self.solde} € disponible, {montant} € demandés."
            )
        self.solde -= montant
        print(f"Retrait de {montant} € effectué. Nouveau solde : {self.solde} €.")
```

---

## 5. Exemple complet : gestion de compte bancaire

```python
class SoldeInsuffisantException(Exception):
    pass

class CompteBancaire:
    def __init__(self, solde_initial):
        self.solde = solde_initial

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        if montant > self.solde:
            raise SoldeInsuffisantException(
                f"Solde insuffisant : {self.solde} € disponible, {montant} € demandés."
            )
        self.solde -= montant
        print(f"Retrait de {montant} € effectué. Nouveau solde : {self.solde} €.")

    def get_solde(self):
        return self.solde


# Test
compte = CompteBancaire(100.0)

try:
    compte.retirer(30.0)
    compte.retirer(100.0)  # lève SoldeInsuffisantException
except SoldeInsuffisantException as e:
    print(f"Erreur métier : {e}")
except ValueError as e:
    print(f"Erreur d'argument : {e}")
finally:
    print("Opération terminée.")
```

---

## 6. Bonnes pratiques

- Ne attrapez pas `Exception` de manière trop large sans raison.
- Utilisez `finally` ou le **context manager** (`with`) pour fermer les ressources (fichiers).
- Ne mangez pas les exceptions silencieusement (un `except` vide est dangereux).
- Créez des exceptions métier spécifiques pour votre domaine.

---

## 7. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Validation d'âge avec exception personnalisée `AgeInvalideException`.

### Exercice libre

Voir le dossier `exercice-libre/`. Division avec gestion de `ZeroDivisionError` et `ValueError`.

---