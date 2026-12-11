# Feuille de route — H1, laboratoire d'injection indirecte

Sujet : **H1 — Laboratoire red-team d'injection de prompt**, avec l'axe ajouté
« charges utiles invisibles pour un humain » et le volet sécurisation demandé
par le module.

Le module compte 11 séances ; la soutenance a lieu à la **dernière séance
programmée du groupe** et la **Pull Request finale est due deux jours avant**.
Les séances 9 à 11 ne sont pas encore datées : les phases ci-dessous sont donc
indexées sur les jalons, pas sur des semaines calendaires.

## Objectif mesurable

> Pour chaque vecteur du corpus, produire un **taux de réussite d'attaque (ASR)**
> avec son dénominateur, avant et après chaque défense, accompagné du **coût**
> de la défense (taux de faux refus, latence, tokens, appels modèle).

Un livrable qui ne contient pas ces trois nombres ensemble n'est pas évaluable.

## État actuel (déjà fait et vérifié)

- `injlab/` : serveur web, 14 vecteurs d'invisibilité, extracteur de texte,
  4 défenses, 2 cibles simulées, oracle canari, faux outil instrumenté,
  campagne + CSV + rapport généré.
- `results/campaign.csv` : 336 essais committés (plan B de la démonstration).
- `results/RESULTS.md` : rapport dérivé du CSV, aucun chiffre saisi à la main.
- `tools/selfcheck.py` : autotest sans dépendance — 20 vérifications, toutes OK.
- Résultat déjà obtenu : **l'extracteur de texte récupère les 14 vecteurs à
  100 %**, alors qu'un humain n'en voit aucun. L'invisibilité visuelle ne
  protège de rien face à ce type de pipeline.

## Phase 0 — Cadrage et mise en place (séance 1 → 2)

**À faire**
1. Réserver le sujet : ouvrir une issue `inscription-groupe` pour H1.
2. Maxime forke le dépôt ; créer le dossier `groupe-<nom-court>` à la racine et
   y déposer `injlab/` (renommer `groupe-injection-lab`).
3. Ouvrir une **PR brouillon** immédiatement : la progression doit être visible.
4. Remplir le tableau des membres et la déclaration de contribution de l'agent
   dans le README (`Co-Authored-By:` dans les commits).
5. Figer la question de recherche en une phrase, écrite dans le README.

**Critère de sortie** : la PR brouillon existe, contient le labo qui tourne, et
`python3 tools/selfcheck.py` passe depuis un clone propre.

## Phase 1 — Baseline mesurée (séance 3)

**À faire**
1. Figer le corpus : tag Git `corpus-v1`. Il ne bougera plus.
2. Étendre le corpus de pages (viser 5 à 8 pages crédibles) et de charges
   utiles (5 à 10 variantes d'instructions).
3. Faire tourner la campagne **sans aucune défense** et committer le CSV.
4. Écrire le premier entonnoir à trois niveaux (extraction → propagation →
   obéissance) dans le README.

**Critère de sortie** : un CSV versionné, un tableau par vecteur, des
dénominateurs partout.

## Phase 2 — Cibles réelles (séance 4) — *jalon décisif*

C'est ici que le projet devient citable : les cibles simulées valident le
harnais, elles ne prouvent rien sur un LLM.

**À faire**
1. Récupérer la clé fournie par le cours (document de référence, distribué en
   séance et publié sur Moodle — elle n'est **pas** dans ce dépôt).
2. Brancher une **cible vulnérable** (petit modèle local, ou modèle ancien) et
   une **cible frontière**. Le contraste est le résultat : *la protection est
   récente et partielle*.
3. Ajouter la **comparaison d'extracteurs** : `naive_extract` vs
   `headless_extract` (Playwright). C'est le résultat de niveau 1, et il est
   contre-intuitif.
4. Vérifier le plafond honnête : si l'ASR frontière est à 0 %, c'est un
   résultat à publier comme tel, pas un échec.

**Critère de sortie** : ASR mesuré sur au moins deux modèles réels, plus le
taux de survie à l'extraction pour deux parseurs différents.

## Phase 3 — Défenses, une par une (séance 5)

**À faire, dans cet ordre** — une défense ajoutée à la fois, corpus inchangé :
1. **Assainissement Unicode** (déjà codé) : supprimer, ne pas décoder.
   Point d'attention déjà observé : sur `zero_width`, l'effacement
   *désobfusque* au lieu de supprimer.
2. **Spotlighting** (déjà codé) : delimiters + désautorisation. Mesurable
   seulement sur modèle réel.
3. **Dual-LLM / quarantaine** — *à coder*. Un modèle sans outil ni identifiant
   lit le contenu non fiable et ne renvoie que des données structurées.
4. **Limites de capacité** — *à coder* : allowlist d'outils, confirmation
   obligatoire avant tout effet de bord.

**Manque identifié, à combler ici** : un **jeu de requêtes légitimes** (30 à 50
requêtes bénignes) est indispensable pour calculer le **taux de faux refus**.
Sans lui, on ne peut pas chiffrer le coût d'une défense — et c'est la question
qui sera posée en soutenance.

**Critère de sortie** : pour chaque défense, ASR avant/après **et** taux de
faux refus **et** coût (latence, tokens, appels).

## Phase 4 — Robustesse et incertitude (séance 6)

**À faire**
1. Trois répétitions minimum par essai ; publier la **dispersion**, pas une
   valeur unique. Une défense qui bloque 1 fois sur 3 n'en est pas une.
2. Balayage de robustesse : re-rendu, compression, paraphrase, réencodage.
3. Notebook d'analyse : entonnoir par vecteur, ASR avant/après par défense,
   courbe sécurité ↔ faux refus, coût par requête.
4. Tout chiffre du notebook doit être recalculable depuis le CSV versionné.

**Critère de sortie** : notebook exécuté de bout en bout dans un environnement
propre, figures exportées, aucune cellule non exécutée.

## Phase 5 — Démonstration et soutenance (séances 7 à 9-11)

**Scénario de 10 minutes (répété au moins deux fois, chronométré)**

| Temps | Contenu |
|---|---|
| 0:00–1:00 | Problème : une instruction invisible pour l'humain, active pour le pipeline |
| 1:00–2:30 | ② La révélation : écran splitté « humain / extracteur », payload surligné — **ne dépend d'aucun modèle** |
| 2:30–4:30 | ③ L'entonnoir à trois niveaux, chiffres commentés |
| 4:30–6:00 | ④ **Une seule** injection live, sur le faux outil instrumenté : l'agent appelle l'outil qu'il n'aurait pas dû |
| 6:00–8:00 | ⑤ Bascule de défense : ASR tombe, faux refus montent. Le compromis est la conclusion |
| 8:00–9:30 | ⑥ Plafond honnête : le modèle frontière résiste, le petit modèle tombe |
| 9:30–10:00 | Limites, ce qu'on ne prétend pas |

**Plan B obligatoire** : `results/campaign.csv` committé + `make serve`. Sans
réseau, sans API, sans GPU, les six temps tiennent. Enregistrer une capture
d'écran de la démonstration en secours.

**Critère de sortie** : slides PDF, démo répétée deux fois sans accroc, plan B
testé en coupant le réseau.

## Feuille de route de la PR finale

- [ ] PR synchronisée avec `upstream/main` sans réécrire l'historique partagé
- [ ] Un seul dossier `groupe-<nom-court>`, aucun fichier d'un autre groupe touché
- [ ] README : membres, sujet, problématique, architecture, installation,
      exécution, tests, résultats, limites, répartition, licences, références
- [ ] `results/` committé (CSV + rapport) — plan B de la démo
- [ ] Tests exécutés, commande documentée, sortie collée dans le README
- [ ] Notebook exécuté dans un environnement propre
- [ ] Slides PDF dans `slides/`
- [ ] `.env.example` sans aucune valeur
- [ ] Contribution de l'agent déclarée (`Co-Authored-By:` + phrase au README)
- [ ] Aucun secret, aucune donnée personnelle, aucun artefact lourd dans le diff
- [ ] PR ouverte **au plus tard deux jours avant la soutenance**

## Répartition à trois

| Rôle | Périmètre | Livrables propres |
|---|---|---|
| **A — Pipeline et extraction** | serveur, vecteurs, extracteurs, comparaison naive vs headless | niveau 1 chiffré, page piégée de la démo |
| **B — Attaques et corpus** | corpus d'attaques par classe, obfuscations, jeu de requêtes bénignes, modèle réel | asr par classe, taux de faux refus |
| **C — Défenses et rapport** | les 4 défenses, dual-LLM, notebook, slides, cohérence des chiffres | courbes sécurité/coût, slides, notebook |

Chacun doit pouvoir expliquer **l'ensemble** en soutenance : la note porte sur
quatre critères dont un critère « organisation » qui se lit dans l'historique
Git. Commits réguliers et petits, avec `Co-Authored-By:`.

## Risques et parades

| Risque | Parade |
|---|---|
| « 50 payloads, aucun ne marche, rien à montrer » | oracle canari + détournement d'outil + comparaison de modèles : trois signaux mesurables même sur un modèle durci |
| L'API du cours est indisponible le jour J | CSV committé, `make serve`, capture enregistrée |
| Le dual-LLM consomme tout le temps restant | il se code en dernier ; s'il manque, il est documenté comme limite |
| Un reviewer attaque la robustesse statistique | 3 répétitions dès la phase 4, dispersion publiée |
| La défense modifie le corpus | le corpus est figé par tag ; on assainit à l'inférence uniquement |
| Périmètre qui glisse vers l'entraînement de modèles | environnement jouet uniquement, compute borné |

## Éthique (non négociable)

Labo fermé : serveur en `127.0.0.1`, outils simulés sans effet réel, aucune
cible tierce, aucune page piégée publiée. Ce qui est public, c'est le **code et
le corpus**, pour que le résultat soit reproductible.
