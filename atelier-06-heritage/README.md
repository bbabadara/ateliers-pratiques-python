# Atelier 06 — Héritage

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre le principe d'héritage (`class Enfant(Parent)`) ;
2. Utiliser `super()` pour appeler le constructeur de la classe parente ;
3. Réutiliser du code entre une classe parent et des classes enfants ;
4. Comprendre la relation "est-un" (is-a).

---

## 1. Le principe d'héritage

L'héritage permet à une classe **enfant** de reprendre les attributs et méthodes d'une classe **parente**.

```python
class Employe:
    def __init__(self, nom, salaire):
        self.nom = nom
        self.salaire = salaire

    def travailler(self):
        print(f"{self.nom} travaille.")

class Developpeur(Employe):
    def __init__(self, nom, salaire, langage_prefere):
        super().__init__(nom, salaire)  # appelle le constructeur de Employe
        self.langage_prefere = langage_prefere

    def coder(self):
        print(f"{self.nom} code en {self.langage_prefere}")
```

Ici, `Developpeur` hérite de `nom`, `salaire` et `travailler()` d'`Employe`, et ajoute son propre comportement `coder()`.

---

## 2. Le mot-clé `super()`

`super()` permet d'appeler une méthode de la classe parente, généralement le constructeur `__init__`. C'est l'équivalent de `super(...)` en Java.

```python
class Developpeur(Employe):
    def __init__(self, nom, salaire, langage_prefere):
        super().__init__(nom, salaire)
        self.langage_prefere = langage_prefere
```

---

## 3. Exemple complet : hiérarchie d'employés

```python
class Employe:
    def __init__(self, nom, salaire):
        self.nom = nom
        self.salaire = salaire

    def afficher_infos(self):
        print(f"Nom : {self.nom}")
        print(f"Salaire : {self.salaire} €")

    def calculer_prime(self):
        return self.salaire * 0.05  # 5% de prime par défaut

class Developpeur(Employe):
    def __init__(self, nom, salaire, langage_prefere):
        super().__init__(nom, salaire)
        self.langage_prefere = langage_prefere

    def calculer_prime(self):
        return self.salaire * 0.10  # les développeurs ont 10% de prime

    def coder(self):
        print(f"{self.nom} code en {self.langage_prefere}")

class Manager(Employe):
    def __init__(self, nom, salaire, taille_equipe):
        super().__init__(nom, salaire)
        self.taille_equipe = taille_equipe

    def calculer_prime(self):
        return self.salaire * 0.15  # les managers ont 15% de prime

    def gerer_equipe(self):
        print(f"{self.nom} gère une équipe de {self.taille_equipe} personnes.")
```

### Test

```python
e = Employe("Alice", 3000)
d = Developpeur("Bob", 4000, "Python")
m = Manager("Charlie", 5000, 8)

print("=== Employé ===")
e.afficher_infos()
print(f"Prime : {e.calculer_prime()} €")

print("\n=== Développeur ===")
d.afficher_infos()
d.coder()
print(f"Prime : {d.calculer_prime()} €")

print("\n=== Manager ===")
m.afficher_infos()
m.gerer_equipe()
print(f"Prime : {m.calculer_prime()} €")
```

---

## 4. Points importants

- En Python, une classe peut hériter de **plusieurs classes** (héritage multiple) : `class Enfant(Parent1, Parent2)`.
- Si la classe parente a un constructeur qui prend des arguments, il faut l'appeler explicitement avec `super().__init__(...)`.
- Les attributs et méthodes de la parente sont accessibles dans l'enfant, sauf s'ils sont redéfinis.

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Hiérarchie `Vehicule` → `Voiture` / `Camion`.

### Exercice libre

Voir le dossier `exercice-libre/`. Hiérarchie `Employe` → `Technicien` / `Vendeur` avec calcul de salaire différent.

---