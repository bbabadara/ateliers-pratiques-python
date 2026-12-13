# Quiz — Atelier 08 : Classes abstraites

## Questions

**Q1.** Quel module fournit les classes abstraites en Python ?
- [ ] `abc`
- [ ] `abstract`
- [ ] `interfaces`
- [ ] `oop`

**Q2.** Quel décorateur marque une méthode comme abstraite ?
- [ ] `@abstract`
- [ ] `@abstractmethod`
- [ ] `@virtual`
- [ ] `@interface`

**Q3.** Peut-on instancier une classe abstraite en Python ?
- [ ] Oui
- [ ] Non
- [ ] Uniquement si elle n'a pas de méthodes abstraites
- [ ] Uniquement avec `super()`

**Q4.** Une classe concrète qui hérite d'une classe abstraite doit :
- [ ] Rien implémenter
- [ ] Implémenter toutes les méthodes abstraites de la parente
- [ ] Supprimer toutes les méthodes de la parente
- [ ] Rendre tous les attributs publics

**Q5.** Une classe abstraite peut-elle avoir des méthodes concrètes ?
- [ ] Non
- [ ] Oui, elle peut avoir des méthodes avec implémentation
- [ ] Uniquement des méthodes statiques
- [ ] Uniquement des méthodes privées

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **a)** `abc` | Le module `abc` (Abstract Base Classes) fournit les classes abstraites en Python |
| Q2 | **b)** `@abstractmethod` | Le décorateur `@abstractmethod` marque une méthode comme abstraite |
| Q3 | **b)** Non | Une classe abstraite ne peut pas être instanciée directement |
| Q4 | **b)** Implémenter toutes les méthodes abstraites de la parente | Obligatoire pour qu'une classe soit concrète |
| Q5 | **b)** Oui, elle peut avoir des méthodes avec implémentation | Une classe abstraite peut contenir des méthodes concrètes et abstraites |

**Score :** 5/5 = Maîtrise des classes abstraites Python