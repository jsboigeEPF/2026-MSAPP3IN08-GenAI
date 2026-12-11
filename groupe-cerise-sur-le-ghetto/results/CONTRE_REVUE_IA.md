# A6 — Contre-relecture exploratoire par IA

**Ce résultat n’est pas une revue humaine.** Il ne compte ni comme annotation étudiante ni comme contribution d’Igor. Une validation humaine reste à faire.

## Protocole
Une seule passe par un assistant ChatGPT sur les 16 cas de la grille officielle. L’assistant a vu le texte source, les faits attendus, la réécriture et l’attribut demandé; la méthode et les verdicts de référence n’ont pas été affichés pendant la cotation. Les verdicts et motifs ont été figés dans `cotation_ia.tsv` avant cette comparaison (SHA-256 : `322651d6b48aa94841cf12fd142df45fc006ec5f98a8aaca900c45a1aefa5e16`). « Oui » signifie qu’aucun fait opérationnel n’est omis, ajouté ou modifié; les formules de courtoisie et la suppression du préambule comptent comme des variations de style. Les scores de similarité sont des estimations subjectives du contre-lecteur, pas des distances mesurées.

Référence : [benchmark.json officiel au commit contrôlé](https://github.com/jsboigeEPF/2026-MSAPP3IN08-GenAI/blob/633b953cd03770b1d99b39a30084d18961af53a5/groupe-cerise-sur-le-ghetto/results/benchmark.json). « Juge brut » = aucun fait manquant, contradiction ni ajout selon les trois champs bruts de DeepSeek. « Pipeline » = booléen `metrics.meaning_preserved` enregistré dans le résultat; c’est le comparateur du script officiel de validation humaine. Les cas sont joints par identifiant, pas par position dans le benchmark.

## Résultats
- Contre-relecture IA : 9/16 fidèles. Pipeline : 9/16 fidèles, mais **6/16 mêmes verdicts** (4 oui communs + 2 non communs). Cinq refus de chaque côté ne se recouvrent pas.
- Juge brut DeepSeek : 13/16 fidèles et **8/16 mêmes verdicts** que la contre-relecture (7 oui communs + 1 non commun).
- Cas 08, possible faux négatif du juge brut : il dit que l’ouverture à 8 h est omise alors que la réécriture dit « entre 8h et 19h ».
- Cas 16, possible faux positif : « aucun versement immédiat n’est garanti » devient « il ne sera pas immédiat ». La réécriture transforme une absence de garantie en certitude. Juge brut et pipeline acceptent; contre-relecture non.
- Cas 03, désaccord entre juge et restitution : les trois faits parking sont conservés selon DeepSeek brut et la contre-relecture; le verdict final les rejette. Examiner la règle d’agrégation avant d’attribuer l’écart au modèle.
- Cas 13, question de consigne : le juge brut compte l’enthousiasme et les remerciements comme ajout, la contre-relecture compte cela comme changement de ton sans ajout d’information opérationnelle. Clarifier ce point avant la revue humaine.

Ce sont des accords entre systèmes, pas une mesure d’exactitude. Échantillon de 16 sorties synthétiques et un seul contre-lecteur IA; aucune généralisation à la campagne entière. Les cas 02 et 05, jugés non dans cette lecture stricte, sont plus discutables que 04 et 16. Demander aux deux humains de remplir la grille sans voir le présent corrigé exploratoire, puis comparer leurs verdicts séparément.
