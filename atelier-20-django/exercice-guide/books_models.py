# Ce fichier est un exemple de ce que vous devez créer dans livres/models.py
# Il n'est pas exécutable directement (il doit être dans le package livres/)

from django.db import models

class Livre(models.Model):
    isbn = models.CharField(max_length=20)
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    annee = models.IntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre
