# Quiz — Atelier 18 : Flask + SQLAlchemy

## Questions

**Q1.** Quelle extension Flask permet d'utiliser SQLAlchemy ?
- [ ] `flask-sqlalchemy`
- [ ] `flask-database`
- [ ] `flask-db`
- [ ] `flask-orm`

**Q2.** Quelle classe de base doit hériter un modèle SQLAlchemy ?
- [ ] `db.Model`
- [ ] `Model`
- [ ] `Entity`
- [ ] `Table`

**Q3.** Quel type de colonne définit une clé primaire auto-incrémentée ?
- [ ] `db.String`
- [ ] `db.Integer`
- [ ] `db.Integer, primary_key=True`
- [ ] `db.Text`

**Q4.** Quelle méthode ajoute un objet à la session de base de données ?
- [ ] `db.save()`
- [ ] `db.add()`
- [ ] `db.session.add()`
- [ ] `db.insert()`

**Q5.** Quelle méthode valide et enregistre les changements en base de données ?
- [ ] `db.save()`
- [ ] `db.commit()`
- [ ] `db.session.commit()`
- [ ] `db.insert()`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **a)** `flask-sqlalchemy` | L'extension Flask pour SQLAlchemy |
| Q2 | **a)** `db.Model` | Les modèles SQLAlchemy héritent de `db.Model` |
| Q3 | **c)** `db.Integer, primary_key=True` | Définit une colonne entière comme clé primaire |
| Q4 | **c)** `db.session.add()` | Ajoute un objet à la session SQLAlchemy |
| Q5 | **c)** `db.session.commit()` | Valide et enregistre les changements en base de données |

**Score :** 5/5 = Maîtrise de Flask + SQLAlchemy