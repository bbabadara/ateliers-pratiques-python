# Atelier 09 — Interfaces et Protocoles

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre le concept d'interface en Python (pas de mot-clé `interface` natif) ;
2. Utiliser `typing.Protocol` pour définir des protocoles (interfaces structurelles) ;
3. Comprendre le "duck typing" (typage implicite) ;
4. Utiliser `abc.ABC` et `@abstractmethod` pour des interfaces formelles ;
5. Faire implémenter un protocole par plusieurs classes sans lien de parenté.

---

## 1. Pas d'interface native en Python

Contrairement à Java (`interface`) ou C#, Python n'a pas de mot-clé `interface`. En Python, on utilise deux approches :

1. **Protocoles structurels** (`typing.Protocol`, Python 3.8+) : l'implémentation est implicite (duck typing avec vérification de type statique).
2. **Classes abstraites formelles** (`abc.ABC`, `@abstractmethod`) : l'héritage est explicite.

---

## 2. Duck typing (typage par canard)

Le principe : "si ça marche comme un canard et que ça cancane comme un canard, c'est un canard." On ne vérifie pas le type, on vérifie si l'objet a la méthode dont on a besoin.

```python
class Chien:
    def faire_du_bruit(self):
        print("Wouaf !")

class Canard:
    def faire_du_bruit(self):
        print="Coin coin !"

class Voiture:
    def faire_du_bruit(self):
        print("Vroom !")

def faire_bruit(nimporte_quoi):
    nimporte_quoi.faire_du_bruit()

faire_bruit(Chien())    # Wouaf !
faire_bruit(Canard())   # Coin coin !
faire_bruit(Voiture())  # Vroom !
```

Aucune classe mère commune n'est nécessaire. Seul l'existence de la méthode compte.

---

## 3. Protocoles avec `typing.Protocol`

Un **protocole** définit un ensemble de méthodes qu'une classe doit avoir pour être considérée comme implémentant ce protocole. La vérification se fait au moment de l'écriture (via un vérificateur de types comme `mypy`), pas à l'exécution.

```python
from typing import Protocol

class Affichable(Protocol):
    def afficher(self) -> None: ...

class Livre:
    def afficher(self) -> None:
        print("Livre : 1984")

class Ecran:
    def afficher(self) -> None:
        print("Écran : affichage graphique")

def afficher_nimporte_quoi(obj: Affichable) -> None:
    obj.afficher()

afficher_nimporte_quoi(Livre())   # OK
afficher_nimporte_quoi(Ecran())   # OK
```

> `Livre` et `Ecran` n'héritent pas de `Affichable`. Elles ont simplement la méthode `afficher()`, donc elles satisfont au protocole.

---

## 4. Interface formelle avec `abc.ABC`

Pour une interface stricte (héritage obligatoire), utilisez `abc.ABC` :

```python
from abc import ABC, abstractmethod

class Paiement(ABC):
    @abstractmethod
    def payer(self, montant: float) -> None:
        pass

    @abstractmethod
    def get_type(self) -> str:
        pass

class CarteBancaire(Paiement):
    def payer(self, montant: float) -> None:
        print(f"Paiement de {montant} € par carte")

    def get_type(self) -> str:
        return "Carte bancaire"

class Especes(Paiement):
    def payer(self, montant: float) -> None:
        print(f"Paiement de {montant} € en espèces")

    def get_type(self) -> str:
        return "Espèces"
```

Si une classe hérite de `Paiement` sans implémenter `payer()` et `get_type()`, elle reste abstraite et ne peut pas être instanciée.

---

## 5. Comparaison Protocole vs ABC

| Caractéristique | Protocole (`Protocol`) | ABC (`ABC`) |
|-----------------|----------------------|-------------|
| Héritage | Non requis (structurel) | Requis (explicite) |
| Vérification | Statique (mypy) | Dynamique (exécution) |
| Couplage | Faible | Plus fort |
| Usage recommandé | Bibliothèques, flexibilité | Frameworks, contrats stricts |

---

## 6. Exemple complet : système de paiement mixte

```python
from typing import Protocol
from abc import ABC, abstractmethod

# Protocole : tout objet avec une méthode payer() est un moyen de paiement
class MoyenPaiement(Protocol):
    def payer(self, montant: float) -> None: ...

# Interface formelle : contrat strict pour le remboursement
class Remboursable(ABC):
    @abstractmethod
    def rembourser(self, montant: float) -> None:
        pass

class CarteBancaire:
    def payer(self, montant: float) -> None:
        print(f"Paiement de {montant} € par carte bancaire")

    def rembourser(self, montant: float) -> None:
        print(f"Remboursement de {montant} € sur la carte")

class Especes:
    def payer(self, montant: float) -> None:
        print(f"Paiement de {montant} € en espèces")
    # N'implémente pas rembourser()

def effectuer_paiement(moyen: MoyenPaiement, montant: float) -> None:
    moyen.payer(montant)

def effectuer_remboursement(objet: Remboursable, montant: float) -> None:
    objet.rembourser(montant)


# Test
cb = CarteBancaire()
especes = Especes()

effectuer_paiement(cb, 100.0)      # OK (protocole)
effectuer_paiement(especes, 50.0)  # OK (protocole)

effectuer_remboursement(cb, 30.0)  # OK (implémente Remboursable)
# effectuer_remboursement(especes, 30.0)  # ERREUR à l'exécution (pas de rembourser)
```

---

## 7. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Protocole `Affichable` et interface `Sauvegardable` implémentés par `Livre`.

### Exercice libre

Voir le dossier `exercice-libre/`. Protocole `Paiement` implémenté par `CarteBancaire`, `Especes`, `Cheque`.

---