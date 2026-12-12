# Exercice guidé — Bibliothèque avec Django

## Énoncé

Créez un projet Django complet pour gérer des livres avec modèle, interface admin, vues et templates.

## Structure attendue

```
bibliotheque_project/
├── manage.py
├── bibliotheque_project/
│   ├── settings.py
│   └── urls.py
└── livres/
    ├── models.py
    ├── admin.py
    ├── views.py
    ├── urls.py
    └── templates/livres/
        ├── liste.html
        └── detail.html
```

## Étapes

1. `django-admin startproject bibliotheque_project`
2. `cd bibliotheque_project`
3. `python manage.py startapp livres`
4. Ajouter `'livres'` à `INSTALLED_APPS` dans `settings.py`
5. Créer le modèle `Livre` dans `livres/models.py` (isbn, titre, auteur, annee, disponible)
6. Enregistrer `Livre` dans `livres/admin.py`
7. Créer `livres/urls.py` et l'inclure dans `bibliotheque_project/urls.py`
8. Créer les vues `liste_livres` et `detail_livre` dans `livres/views.py`
9. Créer les templates `liste.html` et `detail.html`
10. `python manage.py makemigrations livres`
11. `python manage.py migrate`
12. `python manage.py createsuperuser`
13. `python manage.py runserver`

## Modèle `Livre` attendu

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

## Test

- Ouvrez `http://127.0.0.1:8000/admin/` et connectez-vous avec le superutilisateur.
- Ajoutez des livres via l'admin.
- Ouvrez `http://127.0.0.1:8000/livres/` pour voir la liste.

---