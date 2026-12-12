# Atelier 13 — Architecture en couches (Console, Python pur)

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Comprendre le principe de l'**architecture en couches** (Modèle / DAO / Repository / Service / Présentation) ;
2. Séparer les responsabilités : accès aux données, logique métier, interface utilisateur ;
3. Construire un **menu console** avec `input()` et une boucle `while` ;
4. Faire communiquer les couches entre elles sans aucun framework (pas de Flask, pas de Django) ;
5. Comprendre pourquoi cette séparation prépare l'arrivée de Flask/Django (injection de dépendances, séparation des rôles).

---

## 1. Pourquoi une architecture en couches ?

Sans séparation, tout le code est mélangé dans une seule fonction `main()` : saisie utilisateur, calculs, accès aux données. Cela devient rapidement impossible à maintenir.

L'architecture en couches divise l'application en couches distinctes :

| Couche | Rôle | Exemple de classe |
|--------|------|-------------------|
| **Modèle (Entités)** | Représente les données métier | `Livre`, `Utilisateur` |
| **Repository / DAO** | Accès aux données (ici en mémoire) | `LivreRepository` |
| **Service** | Logique métier, règles, orchestration | `LivreService` |
| **Présentation (Menu)** | Saisie utilisateur, affichage, `input()` | `LibraryMenu` |

**Règles d'or :**
- Le **Menu** ne parle qu'au **Service** (jamais directement au Repository).
- Le **Service** ne parle qu'au **Repository** (pour les données) et contient la logique.
- Le **Repository** ne connaît ni le Service ni le Menu.

---

## 2. Détail des couches avec un exemple : Livre

### Couche Modèle : `livre.py`

```python
class Livre:
    def __init__(self, id, titre, auteur, disponible=True):
        self.id = id
        self.titre = titre
        self.auteur = auteur
        self.disponible = disponible

    def __str__(self):
        statut = "Disponible" if self.disponible else "Indisponible"
        return f"{self.id} - {self.titre} par {self.auteur} ({statut})"
```

### Couche Repository : `livre_repository.py`

Le Repository stocke les livres en mémoire (une `list`). Il sait ajouter, lister, chercher par ID et supprimer.

```python
class LivreRepository:
    def __init__(self):
        self._livres = []
        self._next_id = 1

    def ajouter(self, livre):
        livre.id = self._next_id
        self._next_id += 1
        self._livres.append(livre)

    def lister_tous(self):
        return list(self._livres)  # retourne une copie

    def trouver_par_id(self, id):
        for livre in self._livres:
            if livre.id == id:
                return livre
        return None

    def supprimer(self, id):
        self._livres = [l for l in self._livres if l.id != id]
```

### Couche Service : `livre_service.py`

Le Service contient la **logique métier**. Il utilise le Repository pour accéder aux données.

```python
class LivreService:
    def __init__(self, repository):
        self._repository = repository

    def ajouter_livre(self, titre, auteur):
        if not titre or not titre.strip():
            raise ValueError("Le titre ne peut pas être vide.")
        livre = Livre(0, titre.strip(), auteur.strip())
        self._repository.ajouter(livre)
        print("Livre ajouté avec succès.")

    def lister_livres(self):
        return self._repository.lister_tous()

    def emprunter_livre(self, id):
        livre = self._repository.trouver_par_id(id)
        if livre is None:
            print("Livre introuvable.")
            return False
        if not livre.disponible:
            print("Ce livre est déjà emprunté.")
            return False
        livre.disponible = False
        print("Livre emprunté avec succès !")
        return True

    def retourner_livre(self, id):
        livre = self._repository.trouver_par_id(id)
        if livre is None:
            print("Livre introuvable.")
            return False
        livre.disponible = True
        print("Livre retourné avec succès !")
        return True

    def supprimer_livre(self, id):
        livre = self._repository.trouver_par_id(id)
        if livre is None:
            return False
        self._repository.supprimer(id)
        return True
```

### Couche Présentation : `library_menu.py`

Le Menu fait la saisie utilisateur avec `input()` et appelle le Service.

```python
class LibraryMenu:
    def __init__(self, service):
        self._service = service

    def demarrer(self):
        choix = -1
        while choix != 0:
            self._afficher_menu()
            try:
                choix = int(input("Votre choix : "))
            except ValueError:
                print("Veuillez entrer un nombre.")
                continue

            if choix == 1:
                self._ajouter_livre()
            elif choix == 2:
                self._lister_livres()
            elif choix == 3:
                self._emprunter_livre()
            elif choix == 4:
                self._retourner_livre()
            elif choix == 5:
                self._supprimer_livre()
            elif choix == 0:
                print("Au revoir !")
            else:
                print("Choix invalide.")

    def _afficher_menu(self):
        print("\n=== BIBLIOTHÈQUE (Menu Console) ===")
        print("1. Ajouter un livre")
        print("2. Lister les livres")
        print("3. Emprunter un livre")
        print("4. Retourner un livre")
        print("5. Supprimer un livre")
        print("0. Quitter")

    def _ajouter_livre(self):
        titre = input("Titre : ")
        auteur = input("Auteur : ")
        self._service.ajouter_livre(titre, auteur)

    def _lister_livres(self):
        livres = self._service.lister_livres()
        if not livres:
            print("Aucun livre dans la bibliothèque.")
        else:
            print("\n--- Liste des livres ---")
            for livre in livres:
                print(livre)

    def _emprunter_livre(self):
        try:
            id_livre = int(input("ID du livre à emprunter : "))
        except ValueError:
            print("ID invalide.")
            return
        self._service.emprunter_livre(id_livre)

    def _retourner_livre(self):
        try:
            id_livre = int(input("ID du livre à retourner : "))
        except ValueError:
            print("ID invalide.")
            return
        self._service.retourner_livre(id_livre)

    def _supprimer_livre(self):
        try:
            id_livre = int(input("ID du livre à supprimer : "))
        except ValueError:
            print("ID invalide.")
            return
        if self._service.supprimer_livre(id_livre):
            print("Livre supprimé.")
        else:
            print("Livre introuvable.")
```

### Point d'entrée : `main.py`

```python
from livre import Livre
from livre_repository import LivreRepository
from livre_service import LivreService
from library_menu import LibraryMenu


def main():
    # Instanciation des couches (ordre inverse des dépendances)
    repository = LivreRepository()
    service = LivreService(repository)
    menu = LibraryMenu(service)

    # Données de test
    service.ajouter_livre("1984", "George Orwell")
    service.ajouter_livre("Le Petit Prince", "Antoine de Saint-Exupéry")

    # Lancement du menu
    menu.demarrer()


if __name__ == "__main__":
    main()
```

---

## 3. Flux de données

```
Utilisateur
     ↓ (saisie input())
LibraryMenu (Présentation)
     ↓ (appel de méthode)
LivreService (Logique métier)
     ↓ (appel de méthode)
LivreRepository (Données en mémoire)
     ↓ (retour)
LivreService → LibraryMenu → Utilisateur (affichage)
```

---

## 4. Préparation à Flask/Django

Remarquez que dans `LivreService` et `LibraryMenu`, les dépendances sont injectées via le **constructeur** :

```python
def __init__(self, repository): ...
def __init__(self, service): ...
```

C'est exactement le principe de l'**injection de dépendances** que vous retrouverez dans Flask et Django. À l'atelier 16+, vous verrez comment Flask et Django gèrent cela automatiquement.

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Vous devez compléter les quatre couches (Livre, LivreRepository, LivreService, LibraryMenu) avec un squelette déjà préparé.

### Exercice libre

Voir le dossier `exercice-libre/`. Ajoutez la gestion des utilisateurs et des rôles (Admin, Bibliothécaire, Lecteur) avec vérification des droits dans le menu.

---