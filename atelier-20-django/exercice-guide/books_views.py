# Ce fichier est un exemple de ce que vous devez créer dans livres/views.py

from django.shortcuts import render
from .models import Livre


def liste_livres(request):
    livres = Livre.objects.all()
    return render(request, "livres/liste.html", {"livres": livres})


def detail_livre(request, livre_id):
    livre = Livre.objects.get(id=livre_id)
    return render(request, "livres/detail.html", {"livre": livre})
