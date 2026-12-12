# Exercice libre — Agenda hebdomadaire

## Énoncé

Concevez un petit programme d'agenda hebdomadaire, sans squelette fourni.

### Enum `JourSemaine`

Déclarez une enum avec les 7 jours de la semaine. Chaque jour doit avoir :
- un champ `nom_fr` (str, ex: "Lundi")
- un champ `est_weekend` (bool)
- un constructeur `__init__(self, nom_fr, est_weekend)`
- des méthodes `get_nom_fr()` et `is_weekend()`
- une méthode `get_type_jour()` retournant "Jour ouvré" ou "Week-end"

### Dataclass `RendezVous`

Déclarez un dataclass avec :
- `titre: str`
- `jour: JourSemaine`
- `heure: str` (ex: "14h00")

### Classe de test `main.py`

1. Créez une liste de `RendezVous` avec plusieurs entrées sur différents jours.
2. Affichez tous les rendez-vous classés par jour.
3. Comptez et affichez combien de rendez-vous tombent le week-end.
4. Utilisez des f-strings pour construire un récapitulatif texte de la semaine.

## Contraintes

- Aucun fichier n'est fourni : vous créez tout vous-même.
- Utilisez `JourSemaine` pour itérer sur tous les jours si vous le souhaitez.

## Exemple de sortie attendue

```
=== AGENDA ===
Lundi : Réunion d'équipe à 09h00
Mardi : Dentiste à 14h00
Mercredi : (aucun)
Jeudi : (aucun)
Vendredi : Rendez-vous client à 11h00
Samedi : Cinéma à 20h00
Dimanche : (aucun)

Nombre de rendez-vous le week-end : 1

=== RÉCAPITULATIF ===
Lundi: Réunion d'équipe (09h00)
Mardi: Dentiste (14h00)
Vendredi: Rendez-vous client (11h00)
Samedi: Cinéma (20h00)
==================
```

Bonne chance !