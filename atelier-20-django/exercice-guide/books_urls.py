# Ce fichier est un exemple de ce que vous devez créer dans livres/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path("", views.liste_livres, name="liste_livres"),
    path("<int:livre_id>/", views.detail_livre, name="detail_livre"),
]
