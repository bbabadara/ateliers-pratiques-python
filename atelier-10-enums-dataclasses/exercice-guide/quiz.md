# Quiz — Atelier 10 : Enums, dataclasses et f-strings

## Questions

**Q1.** Quel module fournit les énumérations en Python ?
- [ ] `enum`
- [ ] `enumeration`
- [ ] `types`
- [ ] `collections`

**Q2.** Quel décorateur crée une classe de données concise en Python ?
- [ ] `@dataclass`
- [ ] `@data`
- [ ] `@record`
- [ ] `@model`

**Q3.** Quelle syntaxe crée une f-string en Python ?
- [ ] `"texte {variable}"`
- [ ] `f"texte {variable}"`
- [ ] `"texte {variable}".format()`
- [ ] `"texte %s" % variable`

**Q4.** Un `record` (dataclass avec `frozen=True`) :
- [ ] Peut être modifié après création
- [ ] Ne peut pas être modifié après création (immuable)
- [ ] Ne peut pas avoir de constructeur
- [ ] Ne peut pas avoir de méthodes

**Q5.** Quelle méthode est automatiquement générée par `@dataclass` ?
- [ ] `__init__`, `__repr__`, `__eq__`
- [ ] `__main__`
- [ ] `__run__`
- [ ] `__execute__`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **a)** `enum` | Le module `enum` fournit les énumérations en Python |
| Q2 | **a)** `@dataclass` | Le décorateur `@dataclass` crée une classe de données concise |
| Q3 | **b)** `f"texte {variable}"` | Le préfixe `f` indique une f-string |
| Q4 | **b)** Ne peut pas être modifié après création (immuable) | `frozen=True` rend le dataclass immuable |
| Q5 | **a)** `__init__`, `__repr__`, `__eq__` | `@dataclass` génère automatiquement ces méthodes |

**Score :** 5/5 = Maîtrise des Enums, dataclasses et f-strings