# Exercice guidé — Bienvenue personnalisé

## Énoncé

Écrivez un programme Python qui :

1. Affiche `=== BIENVENUE ===` ;
2. Demande le prénom de l'utilisateur ;
3. Demande le nom de l'utilisateur ;
4. Affiche un message de bienvenue personnalisé : `Bonjour [Prénom] [Nom], bienvenue dans votre premier programme Python !` ;
5. Affiche `=== FIN ===`.

## Utilisation de `input()`

```python
prenom = input("Votre prénom : ")
nom = input("Votre nom : ")
print(f"Bonjour {prenom} {nom}, bienvenue !")
```

## Squelette à compléter

Ouvrez le fichier `main.py` et remplacez chaque `# TODO` par le code approprié.

```python
# TODO 1 : Afficher "=== BIENVENUE ==="

# TODO 2 : Demander et lire le prénom avec input()

# TODO 3 : Demander et lire le nom avec input()

# TODO 4 : Afficher le message de bienvenue personnalisé avec une f-string

# TODO 5 : Afficher "=== FIN ==="
```

## Exécution

```bash
python main.py
# ou
python3 main.py
```

Exemple d'exécution attendue :

```
=== BIENVENUE ===
Votre prénom : Marie
Votre nom : Curie
Bonjour Marie Curie, bienvenue dans votre premier programme Python !
=== FIN ===
```

---