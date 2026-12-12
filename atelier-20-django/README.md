# Atelier 20 — Django (Initiation)

## Objectifs

À la fin de cet atelier, vous serez capable de :

1. Installer Django avec `pip` ;
2. Créer un projet Django et une application Django (`startproject`, `startapp`) ;
3. Comprendre l'architecture MTV (Model-Template-View) de Django ;
4. Définir des modèles Django avec `models.Model` ;
5. Utiliser l'interface d'administration Django (`admin`) ;
6. Créer des vues et des templates pour afficher des données ;
7. Configurer les URLs avec `urls.py` ;
8. Comprendre l'authentification de base de Django.

---

## 1. Qu'est-ce que Django ?

Django est un **framework web "batteries included"** pour Python. Contrairement à Flask (micro-framework), Django fournit tout en standard :
- ORM (base de données) ;
- Interface d'administration automatique ;
- Système d'authentification ;
- Templates ;
- Routage d'URLs ;
- Formulaires, sécurité, etc.

---

## 2. Installation

```bash
pip install django
```

---

## 3. Créer un projet et une application

```bash
# Créer le projet
django-admin startproject bibliotheque_project

# Se placer dans le projet
cd bibliotheque_project

# Créer une application "livres"
python manage.py startapp livres
```

Structure créée :

```
bibliotheque_project/
├── manage.py
├── bibliotheque_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── livres/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── migrations/
    ├── models.py
    ├── tests.py
    └── views.py
```

---

## 4. Déclarer l'application dans `settings.py`

Dans `bibliotheque_project/settings.py`, ajoutez `'livres'` à `INSTALLED_APPS` :

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'livres',  # <-- votre application
]
```

---

## 5. Créer un modèle : `livres/models.py`

```python
from django.db import models


class Livre(models.Model):
    isbn = models.CharField(max_length=20)
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    annee = models.IntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre
```

---

## 6. Activer l'administration : `livres/admin.py`

```python
from django.contrib import admin
from .models import Livre

admin.site.register(Livre)
```

---

## 7. Migrations et base de données

```bash
# Créer les fichiers de migration
python manage.py makemigrations livres

# Appliquer les migrations à la base de données (SQLite par défaut)
python manage.py migrate

# Créer un superutilisateur pour l'admin
python manage.py createsuperuser
```

---

## 8. Créer une vue : `livres/views.py`

```python
from django.shortcuts import render
from .models import Livre


def liste_livres(request):
    livres = Livre.objects.all()
    return render(request, "livres/liste.html", {"livres": livres})


def detail_livre(request, livre_id):
    livre = Livre.objects.get(id=livre_id)
    return render(request, "livres/detail.html", {"livre": livre})
```

---

## 9. Configurer les URLs

### `livres/urls.py` (à créer)

```python
from django.urls import path
from . import views

urlpatterns = [
    path("", views.liste_livres, name="liste_livres"),
    path("<int:livre_id>/", views.detail_livre, name="detail_livre"),
]
```

### `bibliotheque_project/urls.py` (à modifier)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("livres/", include("livres.urls")),
]
```

---

## 10. Créer le template : `livres/templates/livres/liste.html`

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Liste des livres</title>
</head>
<body>
    <h1>Liste des livres</h1>
    <ul>
        {% for livre in livres %}
            <li>
                <a href="{% url 'detail_livre' livre.id %}">{{ livre.titre }}</a>
                par {{ livre.auteur }} ({{ livre.annee }})
            </li>
        {% empty %}
            <li>Aucun livre.</li>
        {% endfor %}
    </ul>
</body>
</html>
```

### `livres/templates/livres/detail.html`

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ livre.titre }}</title>
</head>
<body>
    <h1>{{ livre.titre }}</h1>
    <p>Auteur : {{ livre.auteur }}</p>
    <p>Année : {{ livre.annee }}</p>
    <p>Disponible : {% if livre.disponible %}Oui{% else %}Non{% endif %}</p>
    <a href="{% url 'liste_livres' %}">Retour à la liste</a>
</body>
</html>
```

---

## 11. Lancer le serveur de développement

```bash
python manage.py runserver
```

Puis ouvrez :

- `http://127.0.0.1:8000/livres/` — liste des livres
- `http://127.0.0.1:8000/admin/` — interface d'administration (avec le superutilisateur créé)

---

## 12. Comparaison Flask vs Django

| Caractéristique | Flask | Django |
|-----------------|-------|--------|
| Philosophie | Micro-framework, minimaliste | "Batteries included", complet |
| Base de données | Extension (SQLAlchemy, Flask-SQLAlchemy) | ORM intégré |
| Administration | À construire soi-même | Interface admin automatique |
| Authentification | Extension (Flask-Login) | Intégré |
| Courbe d'apprentissage | Progressive | Plus raide au début |
| Cas d'usage | Petites applications, microservices | Applications complexes, sites complets |

---

## 13. Exercices

### Exercice guidé

Voir le dossier `exercice-guide/`. Créer un projet Django complet avec modèle `Livre`, interface admin, vues et templates.

### Exercice libre

Voir le dossier `exercice-libre/`. Créer une application de gestion de bibliothèque avec Django (modèles Utilisateur, Livre, Emprunt, vues, templates, authentification).

---