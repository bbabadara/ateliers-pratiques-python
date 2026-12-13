# Quiz — Atelier 07 : Polymorphisme

## Questions

**Q1.** Qu'est-ce que le polymorphisme en Python ?
- [ ] La capacité d'un objet à prendre plusieurs formes selon son type réel
- [ ] La capacité d'une classe à avoir plusieurs noms
- [ ] La capacité d'une fonction à avoir plusieurs retour
- [ ] La capacité d'une variable à changer de type

**Q2.** Quelle fonction teste si un objet est une instance d'une classe ?
- [ ] `is_instance()`
- [ ] `isinstance()`
- [ ] `type_of()`
- [ ] `class_of()`

**Q3.** Qu'est-ce que le "duck typing" ?
- [ ] Le typage par canard : si ça marche comme un canard et ça cancane comme un canard, c'est un canard
- [ ] Un typage strict des canards
- [ ] Un typage uniquement pour les objets de type "duck"
- [ ] Un typage qui n'existe pas en Python

**Q4.** Peut-on stocker des objets de types différents dans une même liste en Python ?
- [ ] Non
- [ ] Oui, Python est typé dynamiquement
- [ ] Uniquement s'ils héritent de la même classe
- [ ] Uniquement s'ils implémentent la même interface

**Q5.** Quelle fonction retourne le nom de la classe d'un objet ?
- [ ] `objet.nom()`
- [ ] `objet.__class__.__name__`
- [ ] `type_name(objet)`
- [ ] `class_name(objet)`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **a)** La capacité d'un objet à prendre plusieurs formes selon son type réel | Définition du polymorphisme |
| Q2 | **b)** `isinstance()` | Teste si un objet est une instance d'une classe |
| Q3 | **a)** Le typage par canard : si ça marche comme un canard et ça cancane comme un canard, c'est un canard | Le duck typing vérifie la présence de méthodes, pas le type |
| Q4 | **b)** Oui, Python est typé dynamiquement | Python permet de stocker des objets de types différents dans une même liste |
| Q5 | **b)** `objet.__class__.__name__` | Retourne le nom de la classe de l'objet |

**Score :** 5/5 = Maîtrise du polymorphisme Python