# Quiz — Atelier 20 : Authentification Flask

## Questions

**Q1.** Quelle extension Flask gère l'authentification et les sessions ?
- [ ] `flask-login`
- [ ] `flask-auth`
- [ ] `flask-user`
- [ ] `flask-session`

**Q2.** Quel décorateur protège une vue pour qu'elle soit accessible uniquement aux utilisateurs connectés ?
- [ ] `@login_required`
- [ ] `@auth_required`
- [ ] `@login_check`
- [ ] `@user_required`

**Q3.** Quelle méthode de `flask_login` connecte un utilisateur ?
- [ ] `login_user()`
- [ ] `connect_user()`
- [ ] `sign_in()`
- [ ] `authenticate()`

**Q4.** Quelle méthode déconnecte un utilisateur ?
- [ ] `logout_user()`
- [ ] `disconnect_user()`
- [ ] `sign_out()`
- [ ] `unauthenticate()`

**Q5.** Où Flask-Login stocke-t-il l'état de connexion par défaut ?
- [ ] Dans la base de données
- [ ] Dans la session Flask (`session`)
- [ ] Dans un cookie sécurisé uniquement
- [ ] Dans un fichier texte

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **a)** `flask-login` | L'extension Flask pour l'authentification et les sessions |
| Q2 | **a)** `@login_required` | Protège une vue pour qu'elle soit accessible uniquement aux utilisateurs connectés |
| Q3 | **a)** `login_user()` | Connecte un utilisateur dans Flask-Login |
| Q4 | **a)** `logout_user()` | Déconnecte un utilisateur dans Flask-Login |
| Q5 | **b)** Dans la session Flask (`session`) | Flask-Login stocke l'état de connexion dans la session Flask |

**Score :** 5/5 = Maîtrise de l'authentification Flask