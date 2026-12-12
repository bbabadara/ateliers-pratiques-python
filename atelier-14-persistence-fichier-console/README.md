# Atelier 14 — Persistance fichier (Console, Python pur)

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Lire et écrire un fichier texte avec `pathlib` et `json` ;
2. Sauvegarder et charger des objets sous forme de JSON ;
3. Intégrer la persistance dans l'architecture en couches (Repository fichier au lieu de Repository en mémoire) ;
4. Gérer les exceptions d'entrée/sortie (`FileNotFoundError`, `JSONDecodeError`) avec `try/except`.

---

## 1. Lire et écrire un fichier avec `pathlib` et `json`

Python fournit `pathlib.Path` pour manipuler les chemins de fichiers et `json` pour la sérialisation/désérialisation.

### Écrire dans un fichier JSON

```python
import json
from pathlib import Path

chemin = Path("livres.json")
donnees = [
    {"id": 1, "titre": "1984", "auteur": "George Orwell", "disponible": True},
    {"id": 2, "titre": "Le Petit Prince", "auteur": "Saint-Exupéry", "disponible": True}
]

chemin.write_text(json.dumps(donnees, indent=2, ensure_ascii=False), encoding="utf-8")
```

### Lire un fichier JSON

```python
import json
from pathlib import Path

chemin = Path("livres.json")
if chemin.exists():
    contenu = chemin.read_text(encoding="utf-8")
    donnees = json.loads(contenu)
    for d in donnees:
        print(d)
```

---

## 2. Repository fichier : `LivreRepositoryFichier`

Au lieu de stocker les livres en mémoire (`list`), ce Repository les lit et les écrit dans un fichier JSON.

```python
import json
from pathlib import Path
from livre import Livre


class LivreRepositoryFichier:
    def __init__(self, nom_fichier="livres.json"):
        self._chemin = Path(nom_fichier)
        self._livres = []
        self._next_id = 1
        self._charger_depuis_fichier()

    def _charger_depuis_fichier(self):
        if not self._chemin.exists():
            return
        try:
            contenu = self._chemin.read_text(encoding="utf-8")
            donnees = json.loads(contenu)
            for d in donnees:
                livre = Livre(d["id"], d["titre"], d["auteur"], d.get("disponible", True))
                self._livres.append(livre)
                self._next_id = max(self._next_id, d["id"] + 1)
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Erreur de lecture du fichier : {e}")

    def _sauvegarder_dans_fichier(self):
        donnees = [
            {"id": l.id, "titre": l.titre, "auteur": l.auteur, "disponible": l.disponible}
            for l in self._livres
        ]
        self._chemin.write_text(
            json.dumps(donnees, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

    def ajouter(self, livre):
        livre.id = self._next_id
        self._next_id += 1
        self._livres.append(livre)
        self._sauvegarder_dans_fichier()

    def lister_tous(self):
        return list(self._livres)

    def trouver_par_id(self, id):
        for livre in self._livres:
            if livre.id == id:
                return livre
        return None

    def supprimer(self, id):
        self._livres = [l for l in self._livres if l.id != id]
        self._sauvegarder_dans_fichier()
```

---

## 3. Intégration dans l'architecture en couches

L'avantage de l'architecture en couches est que vous pouvez **remplacer le Repository en mémoire par un Repository fichier** sans modifier le Service ni le Menu.

| Avant | Après |
|-------|-------|
| `repository = LivreRepository()` | `repository = LivreRepositoryFichier("livres.json")` |

Le Service continue d'appeler `repository.ajouter(livre)`, `repository.lister_tous()`, etc. Seul l'implémentation interne change (fichier au lieu de liste en mémoire).

---

## 4. Exemple complet : point d'entrée avec persistance

```python
from livre import Livre
from livre_repository_fichier import LivreRepositoryFichier
from livre_service import LivreService
from library_menu import LibraryMenu


def main():
    repository = LivreRepositoryFichier("livres.json")
    service = LivreService(repository)
    menu = LibraryMenu(service)

    menu.demarrer()


if __name__ == "__main__":
    main()
```

---

## 5. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer un `LivreRepositoryFichier` qui lit/écrit les livres dans un fichier `livres.json`.

### Exercice libre

Voir le dossier `exercice-libre/`. Sauvegarder et charger les utilisateurs et les emprunts dans des fichiers JSON séparés.

---