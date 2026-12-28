# E4. Interprétation

- Unicité Yellow : 98,837 → 100 % (2024) et 98,483 → 100 % (2025), grâce au rejet des paires + / −.
- Validité : peu de changement (Yellow 2025 : 95,532 → 95,576 %), car les courses douteuses sont gardées et signalées.
- Les 100 % des valeurs fiables sont attendus : le filtre reprend les mêmes règles.
- Cohérence Yellow hors Flex Fare : environ 99 %. La formule dépend de l'entreprise (VendorID 1).
- Cohérence Flex Fare : 11 % (2024) et 19 % (2025). L'écart le plus fréquent est de +2,50 $ chez les entreprises 1 et 2 ; l'explication (surcharge de congestion non renseignée) reste une hypothèse.
- La cohérence globale baisse de 2024 à 2025 (90,1 → 77,8 %), en partie parce que la part de Flex Fare augmente.
- La cohérence globale est un peu plus basse après nettoyage, probablement parce que des lignes négatives cohérentes ont été rejetées (non vérifié).
- HVFHV : la cohérence mesure seulement l'absence de montants négatifs. Elle n'est pas comparable à celle de Yellow.

Limite : la règle pour VendorID 1 est déduite des données, pas confirmée par le dictionnaire.