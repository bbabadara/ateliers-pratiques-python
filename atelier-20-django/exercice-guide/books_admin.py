# Ce fichier est un exemple de ce que vous devez créer dans livres/admin.py

from django.contrib import admin
from .models import Livre

admin.site.register(Livre)
