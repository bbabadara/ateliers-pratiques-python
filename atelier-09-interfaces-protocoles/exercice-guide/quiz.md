# Quiz — Atelier 09 : Interfaces / Protocoles

## Questions

**Q1.** Quel module fournit les protocoles (interfaces structurelles) en Python ?
- [ ] `abc`
- [ ] `typing`
- [ ] `interfaces`
- [ ] `oop`

**Q2.** Quelle classe de base définit un protocole dans `typing` ?
- [ ] `ABC`
- [ ] `Protocol`
- [ ] `Interface`
- [ ] `InterfaceBase`

**Q3.** Une classe implémente-t-elle un protocole Python par héritage explicite ?
- [ ] Oui, obligatoirement
- [ ] Non, implicitement si elle a les méthodes requises (duck typing structurel)
- [ ] Uniquement si elle hérite de `ABC`
- [ ] Uniquement avec `@implements`

**Q4.** Quelle est la principale différence entre un protocole et une classe abstraite (`ABC`) ?
- [ ] Aucun, ce sont la même chose
- [ ] Le protocole est structurel (pas d'héritage requis), l'ABC est formel (héritage requis)
- [ ] Le protocole est plus strict
- [ ] L'ABC est plus flexible

**Q5.** Peut-on combiner un protocole et une classe abstraite ?
- [ ] Non
- [ ] Oui, une classe peut hériter d'une ABC et implémenter un protocole
- [ ] Uniquement en Java
- [ ] Uniquement en C++

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **b)** `typing` | Le module `typing` fournit `Protocol` pour les interfaces structurelles |
| Q2 | **b)** `Protocol` | La classe de base `Protocol` définit un protocole |
| Q3 | **b)** Non, implicitement si elle a les méthodes requises (duck typing structurel) | Les protocoles utilisent le duck typing structurel |
| Q4 | **b)** Le protocole est structurel (pas d'héritage requis), l'ABC est formel (héritage requis) | Différence fondamentale entre les deux approches |
| Q5 | **b)** Oui, une classe peut hériter d'une ABC et implémenter un protocole | Les deux approches sont compatibles |

**Score :** 5/5 = Maîtrise des interfaces/protocoles Python