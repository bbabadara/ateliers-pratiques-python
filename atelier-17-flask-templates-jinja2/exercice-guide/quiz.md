# Quiz — Atelier 17 : Flask + Templates Jinja2

## Questions

**Q1.** Quelle fonction rend un template HTML avec des variables ?
- [ ] `render()`
- [ ] `render_template()`
- [ ] `template()`
- [ ] `html()`

**Q2.** Où se placent les fichiers de templates Flask par défaut ?
- [ ] Dans le dossier `html/`
- [ ] Dans le dossier `templates/`
- [ ] Dans le dossier `views/`
- [ ] Dans le dossier `views/html/`

**Q3.** Quelle syntaxe affiche une variable dans un template Jinja2 ?
- [ ] `{{ variable }}`
- [ ] `{{= variable }}`
- [ ] `{% variable %}`
- [ ] `$variable`

**Q4.** Quel attribut Thymeleaf/Jinja2 crée une boucle sur une liste ?
- [ ] `{% for item in liste %}`
- [ ] `{{ for item in liste }}`
- [ ] `<for item in liste>`
- [ ] `@for(item : liste)`

**Q5.** Quel attribut lie un champ de formulaire à un objet dans un template ?
- [ ] `th:field` / `th:object`
- [ ] `th:value`
- [ ] `th:name`
- [ ] `th:id`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **b)** `render_template()` | Rend un template HTML avec des variables |
| Q2 | **b)** `templates/` | Flask cherche les templates dans le dossier `templates/` par défaut |
| Q3 | **a)** `{{ variable }}` | La syntaxe `{{ }}` affiche une variable dans Jinja2 |
| Q4 | **a)** `{% for item in liste %}` | La syntaxe `{% %}` crée une boucle dans Jinja2 |
| Q5 | **a)** `th:field` / `th:object` | Lie un champ de formulaire à un objet dans un template |

**Score :** 5/5 = Maîtrise de Flask + Templates Jinja2