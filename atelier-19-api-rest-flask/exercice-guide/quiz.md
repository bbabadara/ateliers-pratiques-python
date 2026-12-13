# Quiz — Atelier 19 : API REST Flask

## Questions

**Q1.** Quelle fonction convertit un dictionnaire Python en réponse JSON ?
- [ ] `json()`
- [ ] `jsonify()`
- [ ] `json.dumps()`
- [ ] `to_json()`

**Q2.** Quelle méthode récupère le corps JSON d'une requête ?
- [ ] `request.get_json()`
- [ ] `request.json()`
- [ ] `request.body()`
- [ ] `request.data()`

**Q3.** Quel code HTTP indique qu'une ressource a été créée avec succès ?
- [ ] 200
- [ ] 201
- [ ] 204
- [ ] 404

**Q4.** Quel code HTTP indique qu'une ressource est introuvable ?
- [ ] 200
- [ ] 404
- [ ] 500
- [ ] 403

**Q5.** Quelle fonction Flask crée une réponse avec un code HTTP personnalisé ?
- [ ] `return jsonify(data), 201`
- [ ] `return json(data), 201`
- [ ] `return response(data, 201)`
- [ ] `return send(data, 201)`

---

## Corrigé

| Question | Réponse | Explication |
|----------|---------|-------------|
| Q1 | **b)** `jsonify()` | Convertit un dictionnaire Python en réponse JSON avec le bon en-tête |
| Q2 | **a)** `request.get_json()` | Récupère le corps JSON d'une requête |
| Q3 | **b)** 201 | "Created" - ressource créée avec succès |
| Q4 | **b)** 404 | "Not Found" - ressource introuvable |
| Q5 | **a)** `return jsonify(data), 201` | Retourne une réponse JSON avec un code HTTP personnalisé |

**Score :** 5/5 = Maîtrise de l'API REST Flask