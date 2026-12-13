# Quiz — Atelier 05 : Encapsulation

## Questions

**Q1.** Quelle convention indique qu'un attribut est "privé" en Python ?
- [ ] `__attribut`
- [ ] `_attribut`
- [ ] `private attribut`
- [ ] `#attribut`

**Q2.** Quel décorateur définit un getter en Python ?
- [ ] `@getter`
- [ ] `@property`
- [ ] `@getter_property`
- [ ] `@accessor`

**Q3.** Quel décorateur définit un setter associé à un getter ?
- [ ] `@setter`
- [ ] `@nom_attribut.setter`
- [ ] `@set`
- [ ] `@modify`

**Q4.** Qu'est-ce que l'encapsulation ?
- [ ] Rendre tous les attributs publics
- [ ] Cacher les données internes et contrôler l'accès via des méthodes/propriétés
- [ ] Créer plusieurs classes dans un même fichier
- [ ] Héritage entre classes

**Q5.** Un objet immuable en Python :
- [ ] Peut être modifié après sa création
- [ ] Ne peut pas être modifié après sa création
- [ ] Ne peut pas avoir de constructeur
- [ ] Ne peut pas avoir de méthodes

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **b)** `_attribut` | Par convention, un attribut commençant par `_` est considéré comme "privé" (protection conventionnelle) |
| Q2 | **b)** `@property` | Le décorateur `@property` définit un getter en Python |
| Q3 | **b)** `@nom_attribut.setter` | Le décorateur `@nom_attribut.setter` définit le setter associé |
| Q4 | **b)** Cacher les données internes et contrôler l'accès via des méthodes/propriétés | Définition de l'encapsulation |
| Q5 | **b)** Ne peut pas être modifié après sa création | Un objet immuable a un état fixe après construction |

**Score :** 5/5 = Maîtrise de l'encapsulation Python