# Cours Python — Des fondamentaux à Flask & Django

🔗 **Dépôt GitHub :** [bbabadara/ateliers-pratiques-python](https://github.com/bbabadara/ateliers-pratiques-python) (public)

Progression pédagogique en **20 ateliers pratiques + projet final** pour apprendre la programmation en Python, de zéro jusqu'à une architecture professionnelle avec **Flask** et **Django**.

## Philosophie du cours

1. **Python pur d'abord** (ateliers 00 → 15) : aucun outil de package (ni pip, ni virtualenv), ni framework. On exécute avec `python3` ou `python` uniquement.
2. **Architecture par couches avant Flask** (ateliers 13 → 15) : on sépare Modèle, DAO/Repository, Service et Présentation (menu console) en Python pur, pour comprendre pourquoi Flask existe.
3. **Flask ensuite** (ateliers 16 → 19) : pip, routes, templates Jinja2, SQLAlchemy, API REST, authentification.
4. **Django** (atelier 20) : découverte du framework "batteries included" (projet, app, modèles, admin, MTV, authentification).
5. **Projet final** : application complète de gestion de bibliothèque numérique (fil rouge).

## Prérequis

- **Python 3.10 ou supérieur**
- Un éditeur de texte ou un IDE (VS Code, PyCharm Community, etc.)
- Un terminal

Aucune installation de pip n'est requise pour les 15 premiers ateliers.

## Comment utiliser ce cours

1. Ouvrez le **portail** : `index.html` dans votre navigateur.
2. Suivez les ateliers **dans l'ordre** (00 → 20).
3. Chaque atelier contient :
   - **`README.md`** : le cours détaillé avec des exemples de code Python commentés.
   - **`exercice-guide/`** : un énoncé pas à pas avec un squelette de code à compléter (`# TODO`).
   - **`exercice-libre/`** : un énoncé autonome, sans guide, pour pratiquer en solo.
4. Les ateliers 13 à 15 utilisent un **menu console** (`input()`) pour mettre en pratique l'architecture par couches sans Flask.
5. À partir de l'atelier 16, on introduit **pip** et **Flask**.
6. L'atelier 20 introduit **Django** (`pip install django`).

## Sommaire des ateliers

| # | Atelier | Thème | Outil |
|---|---------|-------|-------|
| 00 | Premier programme | Python, print, variables, input | Python pur |
| 01 | Opérateurs et saisie | input, calculs, conversions | Python pur |
| 02 | Structures de contrôle | if/elif/else, boucles for/while | Python pur |
| 03 | Listes, dictionnaires, fonctions | Collections, def, retour | Python pur |
| 04 | Classes et objets | class, __init__, self | Python pur |
| 05 | Encapsulation | _private, @property, setters | Python pur |
| 06 | Héritage | super(), classes filles | Python pur |
| 07 | Polymorphisme | redéfinition, isinstance | Python pur |
| 08 | Classes abstraites | abc.ABC, @abstractmethod | Python pur |
| 09 | Interfaces / Protocoles | protocoles, duck typing | Python pur |
| 10 | Enums, dataclasses | Enum, @dataclass, f-strings | Python pur |
| 11 | Exceptions | try/except/finally, raise | Python pur |
| 12 | Collections | list, set, dict, collections | Python pur |
| 13 | **Architecture en couches (console)** | Modèle / DAO / Service / Menu | Python pur |
| 14 | Persistance fichier (console) | json, csv, pathlib | Python pur |
| 15 | Projet Bibliothèque (console) | Fil rouge complet en Python pur | Python pur |
| 16 | Initiation Flask | pip, routes, @app.route | pip + Flask |
| 17 | Flask + Templates Jinja2 | render_template, formulaires | pip + Flask |
| 18 | Flask + SQLAlchemy | Modèles ORM, base SQLite | pip + Flask |
| 19 | API REST Flask | jsonify, routes JSON, codes HTTP | pip + Flask |
| 20 | **Django** | startproject, startapp, modèles, admin, MTV | pip + Django |

## Projet final

Le dossier `bibliotheque-flask/` contient l'application complète de gestion de bibliothèque :
authentification, rôles, CRUD livres/catégories/utilisateurs, emprunts avec règles métier,
API REST et interface web Flask.

## Exécuter un atelier Python pur

Dans le dossier d'un atelier (par exemple `atelier-00/exercice-guide`) :

```bash
python main.py
# ou
python3 main.py
```

Pour les ateliers Flask (à partir du 16), utilisez pip :

```bash
pip install flask
python app.py
```

Pour l'atelier 20 (Django) :

```bash
pip install django
django-admin startproject mon_projet
cd mon_projet
python manage.py runserver
```

---

## 🔗 Parcours et liens vers les autres cours

Ce cours fait partie d'un ensemble de 6 supports pédagogiques disponibles dans le dossier parent `cours-php/`.

| Cours | Dossier | Thème principal | Niveau |
|-------|---------|-----------------|--------|
| **PHP POO → Laravel** | `cours-php/` | POO, architecture type Laravel, API REST, projet bibliothèque | Débutant → Avancé |
| **PHP Fondamentaux** | `cours-php-fondamentaux/` | Syntaxe, console CLI, procédural, sessions, PDO, fichiers, sécurité, SPA, MVC maison | Débutant → Intermédiaire |
| **Java** | `cours-java/` | POO, architecture en couches, Spring Boot, MVC, JPA, API REST, Security | Intermédiaire → Avancé |
| **UML** | `cours-uml/` | Cas d'utilisation, classes, séquences, activités, états, composants, déploiement (StarUML) | Conception |
| **MERISE** | `cours-merise/` | MCD, MLD, MPD, MCT, MLT, MOT | Conception |

### 🗺️ Parcours suggéré depuis ce cours

1. **Java** — pour approfondir Spring Boot et l'architecture en couches professionnelle
2. **PHP Fondamentaux** — pour découvrir la programmation procédurale web
3. **UML / MERISE** — pour modéliser avant de coder (conception)

### 🏗️ Projet interconnecté

Un **projet transversal Médiathèque complète** assemble tous les cours :
- API REST Java (Spring Boot)
- Interface web PHP procédural (consomme l'API Java)
- Scripts Python d'automatisation
- Conception UML et MERISE

Voir : `../projet-intercours/README.md`