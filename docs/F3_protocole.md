# F3. Protocole d'annotation

## Question posée pour chaque course
Cette course est-elle plausible comme trajet et paiement réels ?
Réponse : 0 = normale, 1 = anormale.

## Informations montrées
Service, date et heure, zones de départ et d'arrivée, distance, durée, vitesse,
montant hors pourboire, péages, frais d'aéroport.

## Informations cachées
Score ou avis du modèle, colonnes `..._fiable`, réponses de l'autre annotateur.

## Une course est anormale si au moins un cas est clair
- La durée ne correspond pas à la distance (beaucoup trop rapide ou trop lente).
- Le montant ne correspond pas au trajet (très élevé ou très faible).
- La distance ne correspond pas aux zones (presque nulle entre deux quartiers éloignés).
- Une valeur est impossible (distance ou durée nulle, valeur négative).

## Ce qui ne suffit pas
- Une course longue mais cohérente, par exemple vers un aéroport.
- Un montant élevé expliqué par des péages ou des frais.
- Une lenteur modérée aux heures de pointe.

## En cas de doute
Répondre 0 et écrire la raison dans la colonne `commentaire`.

## Déroulement
1. Essai sur 20 cas, hors des 200, puis mise au point des règles.
2. Protocole figé avant les vrais cas.
3. Membre 1 annote les 200 cas. Membre 2 en annote 50, séparément.
4. Calcul du kappa de Cohen sur les réponses d'origine.
5. Discussion des désaccords pour fixer la réponse finale.

## Limites
Les annotateurs ne sont pas des experts du taxi et ne voient pas le trajet réel.
Le membre 1 a écrit les règles de nettoyage, ce qui peut influencer ses réponses.