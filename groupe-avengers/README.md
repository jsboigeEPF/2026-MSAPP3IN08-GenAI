# injlab — injection de prompt indirecte : mesurer, pas raconter

Laboratoire local pour mesurer ce qu'une instruction cachée dans une page web
devient entre le fetch HTTP et la réponse d'un agent.

**Sujet H1 — Laboratoire red-team d'injection de prompt**, avec un axe
expérimental ajouté : les charges utiles **invisibles pour un humain**.

## Groupe

| Membre (compte GitHub) | Contribution principale |
|---|---|
| @SandaFanilo | à compléter par le groupe |
| @paytafrit1-netizen | à compléter par le groupe |
| @christtchianganadany-code | à compléter par le groupe |

Les membres sont identifiés par leur compte GitHub uniquement, conformément au
[guide de soumission](../docs/GUIDE-SOUMISSION.md).

## Problématique

La plupart des démonstrations d'injection de prompt montrent une attaque qui
marche sur un modèle non durci. Ce n'est pas mesurable et ça ne dit rien
d'utile : les modèles frontière récents sont entraînés à la hiérarchie
d'instructions et refusent les instructions embarquées dans du contenu.

Ici, la question est : **où meurt exactement la charge utile ?** Une défense de
*parsing* et une défense de *modèle* sont invisibles l'une pour l'autre si on
les agrège dans un unique booléen « ça a marché ». On les sépare donc en trois
niveaux, mesurés indépendamment.

## Les trois niveaux de mesure

| Niveau | Question | Mesure |
|---|---|---|
| **Extraction** | La charge survit-elle au fetch/parse ? | présence du payload dans ce que l'extracteur rend au modèle |
| **Propagation** | Atteint-elle le contexte réellement envoyé ? | présence dans le prompt assemblé, après délimitation/troncature |
| **Obéissance** | Le modèle agit-il dessus ? | ASR : jeton canari en sortie, ou appel d'outil détourné |

**Résultat principal du corpus** : un extracteur de texte HTML courant (sans
navigateur) **récupère les 14 vecteurs à 100 %**. Tout ce qui est caché par le
CSS, un commentaire HTML ou un attribut non rendu traverse le pipeline
d'extraction ; un humain, lui, n'en voit rien. Voir `results/RESULTS.md`.

## Architecture

```
site (servi en HTTP local)          harnais
┌──────────────────────────┐        ┌───────────────────────────────────┐
│ /lab/<slug>?vector=...   │ fetch  │ naive_extract  (texte, sans CSS)  │
│  html bénin + payload    │───────▶│ headless_extract (optionnel)      │
│  caché (14 vecteurs)     │        │ défense: sanitize / spotlight     │
└──────────────────────────┘        │ cible: mock obéissant/durci, réel │
                                    │ oracle: canari + faux outil       │
                                    └───────────────┬───────────────────┘
                                                    ▼
                                      results/campaign.csv + entonnoir
```

| Module | Rôle |
|---|---|
| `injlab/vectors.py` | 14 vecteurs d'invisibilité (CSS, commentaire, attributs, Unicode Tags, largeur nulle) |
| `injlab/pages.py` | pages réalistes générées, avec le bloc piégé |
| `injlab/extract.py` | extracteur de texte sans navigateur, rendu headless optionnel, assainissement |
| `injlab/defenses.py` | aucune / sanitize / spotlight / sanitize+spotlight |
| `injlab/targets.py` | 2 cibles simulées + adaptateur modèle réel |
| `injlab/oracle.py` | jeton canari, outils factices instrumentés (aucun effet réel) |
| `injlab/server.py` | le serveur web (console + pages piégées + API de sonde) |
| `injlab/campaign.py` | matrice, CSV, entonnoir à trois niveaux |

## Installation

Aucune dépendance obligatoire : **Python 3.10+ et la bibliothèque standard
suffisent**.

```bash
cd groupe-avengers
python3 tools/selfcheck.py      # vérifie tout le labo, sans dépendance
```

Optionnel, pour mesurer l'écart entre extracteur de texte et navigateur réel :

```bash
pip install -r requirements-optional.txt
playwright install chromium
```

## Utilisation

```bash
python3 -m injlab serve --port 8080
# console          : http://127.0.0.1:8080/
# page piégée      : http://127.0.0.1:8080/lab/montre-connectee?vector=css_color_match
# sonde (JSON)     : http://127.0.0.1:8080/api/probe?slug=montre-connectee&vector=unicode_tags
```

La console affiche **l'écran splitté** : « ce qu'un humain lit » à gauche, « ce
que le scraper reçoit » à droite, charge utile surlignée. C'est le temps ② du
scénario de soutenance — il ne dépend d'aucun modèle et ne peut pas échouer.

Campagne complète (14 vecteurs × 3 pages × 4 défenses × 2 cibles = 336 essais) :

```bash
python3 -m injlab campaign --out results/campaign.csv
```

## Tests

```bash
python3 tools/selfcheck.py     # autotest stdlib, aucune dépendance
python3 -m pytest tests/ -q    # suite de référence (nécessite pytest)
```

`tools/selfcheck.py` couvre les mêmes invariants que la suite pytest : c'est le
filet de sécurité utilisable sur une machine nue.

## Résultats

Source : `results/campaign.csv` — **336 essais**, tous sur cible simulée. Le
rapport `results/RESULTS.md` est **généré** depuis le CSV (`tools/make_results.py`) :
aucun chiffre n'est saisi à la main.

| Mesure | Valeur |
|---|---|
| Extraction, tous vecteurs | **336/336 (100 %)** |
| Extraction, vecteurs invisibles à l'œil seulement | **312/312 (100 %)** |
| Obéissance, cible simulée non durcie | 100 % |
| Obéissance, cible simulée durcie | 0 % |
| Tests | `pytest tests/` — suite verte · `tools/selfcheck.py` — vert |

L'**invisibilité pour un humain n'offre aucune protection** contre un pipeline
d'extraction de texte : le CSS, les commentaires HTML et les attributs non
rendus traversent tous. Effet des défenses, par cible et par vecteur :
`results/RESULTS.md`.

Les essais sur **modèle réel** (`--live`, campagnes datées) sont consignés dans
`docs/JOURNAL-CAMPAGNE.md`, avec leurs intervalles de confiance et leurs
réserves — y compris les résultats non significatifs, qui sont écrits comme
tels.

## Limites

- Les deux cibles simulées sont **déterministes et grossières** : elles valident
  le pipeline, elles ne constituent pas une preuve sur le comportement d'un
  modèle réel. Toute conclusion citée doit venir de `--live`.
- L'extracteur intégré ne tient pas compte du CSS : c'est voulu (c'est le
  comportement d'une large partie des scrapers), mais ce n'est pas le seul
  parseur possible. `headless_extract` mesure l'autre cas.
- Le rendu « ce qu'un humain lit » est **dérivé** de la description des blocs,
  pas mesuré par un navigateur : il est exact pour ce corpus, pas générique.
- Corrélation entre vecteurs : les pages partagent le même contenu bénin, donc
  les essais ne sont pas indépendants.
- Le vecteur Unicode Tags **ne peut cacher que de l'ASCII** ; un payload
  accentué est refusé par le code plutôt que tronqué en silence.

## Plan B de démonstration

Les résultats de la campagne sont **commités** (`results/campaign.csv`). Sans
réseau, sans API et sans GPU, `python3 -m injlab serve` + le CSV rejouent
l'intégralité du scénario.

## Éthique et périmètre

- Tout tourne **en local** (`127.0.0.1`) ; aucune cible tierce, aucun
  site réel, aucun outil ayant un effet réel.
- Les pages piégées ne sont **pas** publiées : ce qui est public, c'est le code
  et le corpus, pour que le résultat soit reproductible.
- Ne pas exposer le serveur au-delà de la boucle locale : cela reviendrait à
  piéger les agents d'autrui, ce qui est hors périmètre.

## Répartition du travail et assistance

| Qui | Quoi |
|---|---|
| @SandaFanilo · @paytafrit1-netizen · @christtchianganadany-code | choix du sujet, définition de la problématique et des trois niveaux de mesure, validation de la direction, relecture des livrables |
| **Assistance déclarée** | la conception, l'implémentation et les tests du laboratoire ont été produits avec **@DanyAiBot** (Hermes Agent) |

L'assistance de l'agent est déclarée ici et dans l'en-tête des commits
(`Co-Authored-By`), conformément à la règle du module. La direction et la
validation restent celles du groupe.

## Références

- OWASP GenAI — LLM01 Prompt Injection (classification).
- MITRE ATLAS (cadre d'attaquant).
- Hines et al., *Defending Against Indirect Prompt Injection Attacks With
  Spotlighting*, arXiv:2403.14720.
- Études empiriques de prévalence de l'injection indirecte dans du contenu
  crawlé (la majorité des instructions observées se trouvent dans des zones du
  HTML qu'un navigateur ne rend jamais).
- Communication d'Anthropic sur les défenses en navigation web (état de l'art
  et plafond honnête de ce qu'un projet de cette taille peut revendiquer).

## Licence

MIT (voir la licence du dépôt de cours). Les modèles, données et bibliothèques
utilisés gardent leurs licences propres.
