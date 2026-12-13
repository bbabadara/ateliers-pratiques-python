# Quiz — Atelier 06 : Héritage

## Questions

**Q1.** Quel mot-clé indique qu'une classe hérite d'une autre en Python ?
- [ ] `inherits`
- [ ] `extends`
- [ ] Aucune syntaxe spéciale, on met la classe parente entre parenthèses : `class Enfant(Parent):`
- [ ] `subclass`

**Q2.** Quelle fonction appelle le constructeur de la classe parente ?
- [ ] `this()`
- [ ] `super().__init__()`
- [ ] `parent.__init__()`
- [ ] `base.__init__()`

**Q3.** Peut-on hériter de plusieurs classes en Python ?
- [ ] Non
- [ ] Oui (héritage multiple)
- [ ] Uniquement si elles sont abstraites
- [ ] Uniquement si elles sont vides

**Q4.** Quelle méthode permet de redéfinir une méthode de la classe parente ?
- [ ] Aucune, on redéfinit simplement la méthode avec le même nom
- [ ] `@override`
- [ ] `override()`
- [ ] `redefine()`

**Q5.** Dans une hiérarchie d'héritage, la méthode appelée est celle de :
- [ ] La classe parente la plus éloignée
- [ ] La classe la plus spécifique (l'enfant le plus dérivé)
- [ ] La première classe définie
- [ ] La classe `object`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **c)** Aucune syntaxe spéciale, on met la classe parente entre parenthèses : `class Enfant(Parent):` | Python utilise l'héritage par parenthèses, pas de mot-clé `extends` |
| Q2 | **b)** `super().__init__()` | Appelle le constructeur de la classe parente |
| Q3 | **b)** Oui (héritage multiple) | Python permet l'héritage de plusieurs classes |
| Q4 | **a)** Aucune, on redéfinit simplement la méthode avec le même nom | En Python, on redéfinit simplement en redéclarant la méthode avec le même nom |
| Q5 | **b)** La classe la plus spécifique (l'enfant le plus dérivé) | La résolution de méthode choisit la méthode la plus spécifique |

**Score :** 5/5 = Maîtrise de l'héritage Python