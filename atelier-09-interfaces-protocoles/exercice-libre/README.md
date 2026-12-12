# Exercice libre — Moyens de paiement

## Énoncé

Concevez un système de paiement basé sur des protocoles et interfaces, sans squelette fourni.

### Protocole `Paiement` (typing.Protocol)

- Méthode : `payer(self, montant: float) -> None`
- Méthode : `get_type(self) -> str`

### Interface formelle `Remboursable` (abc.ABC)

- Méthode abstraite : `rembourser(self, montant: float) -> None`

### Classes concrètes

1. `CarteBancaire` implémente `Paiement` et `Remboursable`
   - Attribut : `numero_carte` (str)
   - `payer()` : affiche le paiement par carte
   - `rembourser()` : affiche le remboursement sur la carte

2. `Especes` implémente `Paiement` seulement
   - `payer()` : affiche le paiement en espèces
   - N'implémente pas `Remboursable`

3. `Cheque` implémente `Paiement` et `Remboursable`
   - Attribut : `numero_cheque` (str)
   - `payer()` : affiche le paiement par chèque
   - `rembourser()` : affiche le remboursement par chèque

## Classe de test `main.py`

1. Créez une liste de moyens de paiement (`Paiement`).
2. Pour chacun, appelez `payer(100.0)`.
3. Pour ceux qui sont `isinstance(x, Remboursable)`, appelez `rembourser(30.0)`.

## Contraintes

- Aucun fichier n'est fourni.
- Utilisez `isinstance` avant d'appeler `rembourser`.

## Exemple de sortie attendue

```
=== PAIEMENT PAR CARTE ===
Paiement de 100.0 € par carte 1234-5678
Remboursement de 30.0 € sur la carte 1234-5678

=== PAIEMENT EN ESPÈCES ===
Paiement de 100.0 € en espèces.
(Non remboursable)

=== PAIEMENT PAR CHÈQUE ===
Paiement de 100.0 € par chèque n° 55555
Remboursement de 30.0 € par chèque n° 55555
```

Bonne chance !