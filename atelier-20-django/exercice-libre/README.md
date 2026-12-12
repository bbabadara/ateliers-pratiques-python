# Exercice libre — Bibliothèque complète avec Django

## Énoncé

Concevez, sans squelette fourni, une application complète de gestion de bibliothèque avec Django.

## Entités attendues

- `Utilisateur` (ou utilisez `django.contrib.auth.models.User`)
- `Livre` (id, isbn, titre, auteur, categorie, quantite)
- `Categorie` (id, libelle)
- `Emprunt` (id, utilisateur, livre, date_emprunt, date_retour_prevue, date_retour, statut)

## Fonctionnalités attendues

1. Interface d'administration Django pour gérer tous les modèles.
2. Vues et templates pour lister les livres, voir le détail d'un livre.
3. Authentification Django (connexion/déconnexion).
4. Protection de certaines vues avec `@login_required`.

## Contraintes

- Aucun fichier n'est fourni : créez le projet Django, l'application, les modèles, les vues, les URLs et les templates vous-même.
- Utilisez `python manage.py startproject` et `python manage.py startapp`.
- Configurez `INSTALLED_APPS`, `urls.py`, `settings.py`.
- Faites les migrations (`makemigrations`, `migrate`).
- Créez un superutilisateur pour l'admin.

## Lancement

```bash
pip install django
django-admin startproject bibliotheque_project
cd bibliotheque_project
python manage.py startapp livres
# ... configurer ...
python manage.py runserver
```

Puis ouvrez `http://127.0.0.1:8000/admin/` et `http://127.0.0.1:8000/livres/`.

Bonne chance !