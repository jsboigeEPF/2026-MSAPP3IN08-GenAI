# A6 G15 : soutenance à deux voix

**Durée cible : 4 min 50**, vote compris. Cliphton présente les slides 1 à 4 ; Gaëtan prend le relais pour les slides 5 à 8. La slide 9 sert uniquement aux questions. Ce déroulé suit le [PDF V3](A6_Soutenance_v3.pdf) et le diaporama dans l’Espace.

Avant l’oral : ouvrez [la démo du cas 08](Demo_A6.html) dans un navigateur. Aucun réseau ni clé API n’est nécessaire. Si vous n’ouvrez pas la démo, faites voter sur la slide 5 et dévoilez la réponse en passant à la slide 6.

## 1. Peut-on changer le style sans perdre un fait ?

**Cliphton | 0:00–0:25**

**À dire :** « Peut-on changer le style sans perdre un fait ? »

- Exemple à montrer : « dix jours ouvrés ≠ dix jours ».
- On veut modifier le style sans perdre une information utile.

**Transition :** « Pour le mesurer, on a comparé deux façons de donner la même tâche à l’IA. »

## 2. On compare deux consignes sur les mêmes textes

**Cliphton | 0:25–1:00**

**À dire :** « On a donné les mêmes messages à la même IA, avec deux façons de lui expliquer le travail. »

- Consigne simple : demande directe. Consigne détaillée (avec liste de faits) : cible détaillée et liste des faits à garder.
- 40 textes synthétiques × 2 consignes × 4 objectifs = 320 réécritures.
- 8 textes pour préparer l’expérience, 32 gardés pour comparer les résultats.

**Transition :** « Voilà maintenant ce qui se passe entre le texte de départ et le résultat. »

## 3. Une IA réécrit, une autre évalue

**Cliphton | 1:00–1:40**

**À dire :** « Qwen réécrit les messages. DeepSeek évalue ensuite les réponses sans connaître la consigne utilisée. »

- Des contrôles automatiques vérifient aussi des éléments comme la longueur et les nombres.
- 20 tests couvrent notamment les omissions, les négations et les nombres modifiés.
- Le code, les paramètres et les résultats enregistrés sont dans Git. Démo et rapport restent accessibles hors ligne.

**Transition :** « Avec ces contrôles, on peut comparer les deux méthodes, mais en regardant deux choses à la fois. »

## 4. Une consigne détaillée améliore la lisibilité, pas tout le reste

**Cliphton | 1:40–2:25**

**À dire :** « Pour compter une réussite, il faut à la fois atteindre le style demandé et conserver les faits. »

- En lisibilité, on passe de 15 à 23 sur 32 ; en longueur, de 16 à 0, car les réécritures raccourcissent trop souvent sous la cible.
- Le registre est le plus faible pour les deux méthodes : 5 puis 3 sur 32. Rendre un message plus formel sans perdre ses faits est rarement validé ici ; ce score ne dit pas, à lui seul, quel critère a échoué.
- Ce sont les résultats de l’évaluation automatique, pas des taux validés par des humains.

**Transition :** « Gaëtan va vous montrer pourquoi on ne prend pas chaque verdict de l’IA pour argent comptant. »

## 5. À vous de vérifier : l’heure de 8 h a-t-elle disparu ?

**Gaëtan | 2:25–3:10**

**À dire :** « Regardez les deux textes : est-ce que l’heure de 8 h a vraiment disparu ? »

- Ne pas montrer la réponse au départ. Laisser cinq secondes pour voter.
- Révéler la réponse dans la démo : l’heure de 8 h est encore écrite, alors que DeepSeek a signalé qu’elle manquait.
- Sans démo : lire l’extrait et demander où apparaît « 8 h ».

**Transition :** « Un exemple montre le problème. Pour savoir à quelle fréquence il arrive, il faut une relecture indépendante. »

## 6. Sur 16 cas, on confronte le verdict de l’IA à la lecture humaine

**Gaëtan | 3:10–3:45**

**À dire :** « Pour vérifier ce que l’IA détecte, on a préparé un échantillon de seize cas à relire sans voir ses verdicts. »

- Le relecteur compare la source et la version réécrite, puis exporte ses notes en CSV.
- Slide provisoire : tant que le fichier n’est pas vérifié, ne citer ni score humain ni nom de relecteur. Si aucun résultat n’est disponible le jour J, dire : « On vous présente le protocole, pas encore un chiffre humain. »

**Transition :** « Même avec cette vérification, il faut savoir jusqu’où nos résultats sont utiles. »

## 7. Nos résultats montrent une tendance, pas une règle générale

**Gaëtan | 3:45–4:20**

**À dire :** « On a testé des messages inventés pour l’expérience, donc on ne généralise pas à tous les textes. »

- Le juge peut se tromper, comme dans le vote.
- La consigne détaillée comporte aussi une liste de faits : on ne peut pas isoler l’effet de sa structure seule.
- On n’a testé qu’un changement de style à la fois.

**Transition :** « Du coup, voilà comment on utiliserait ce système en vrai. »

## 8. On choisit la consigne selon le but et on vérifie les faits importants

**Gaëtan | 4:20–4:50**

**À dire :** « Notre conclusion : une consigne détaillée aide parfois, mais il faut la choisir selon le résultat qu’on cherche. »

- Pour rendre un texte plus lisible, la consigne détaillée est prometteuse sur nos exemples.
- Pour un message sensible, vérifier les nombres, les dates, les conditions et les négations.
- Le dépôt et les résultats enregistrés permettent de retrouver les exemples ; la démo ne dépend pas du réseau.

**Transition :** « Merci. On peut reprendre un cas ou détailler la méthode si vous avez des questions. »

## 9. Annexe : si le jury pose la question

- **Pourquoi zéro sur la longueur ?** L’objectif était une plage. Certaines sorties vont en dessous et échouent donc même si elles gardent les informations.
- **Qu’est-ce qu’un gain en lisibilité ?** Un seuil fixé avant le test, fondé sur un indice qui tient compte de la longueur des phrases et des mots. Il ne prouve pas qu’un lecteur comprend mieux.
- **Pourquoi deux modèles ?** Qwen produit les textes ; DeepSeek les évalue sans le nom de la méthode. Les contrôles du programme s’ajoutent à son verdict.
- **Que signifient 6/16 et 8/16 ?** Une seconde IA, sans accès aux verdicts initiaux pendant sa cotation, rejoint le verdict final de fidélité dans 6 cas, et celui de DeepSeek seul dans 8. Ce sont des accords entre systèmes, sans mesure d’exactitude ni annotation humaine.
- **Un exemple d’erreur dans l’autre sens ?** « Aucun versement immédiat n’est garanti » devient « le versement ne sera pas immédiat ». La réécriture introduit une certitude que le texte de départ n’exprime pas.
- **Comment vérifier ou reproduire le travail ?** Commandes, paramètres et sorties enregistrées dans le [README](../README.md). Pour les contrôles : `PYTHONPATH=src python -m pytest -q`. Le résultat historique des 20 tests figure dans [results/tests.txt](../results/tests.txt).

Sources : [prototype testé](https://github.com/jsboigeEPF/2026-MSAPP3IN08-GenAI/pull/11#issuecomment-7212637285) et [mise à jour de la soutenance](https://github.com/jsboigeEPF/2026-MSAPP3IN08-GenAI/pull/20).
