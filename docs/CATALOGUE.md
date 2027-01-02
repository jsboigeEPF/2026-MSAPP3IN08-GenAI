# Catalogue des sujets 2026

Ce catalogue est l'offre officielle **2026-2027** du module : **70 sujets actifs** répartis en douze axes. Un sujet attribué à un groupe dans le classeur d'inscription du cours devient indisponible aux autres groupes ; un sujet libre y entre par le formulaire de proposition ou par une Pull Request qui ajoute sa fiche à ce catalogue, au même format, puis validation de l'enseignant. Chaque sujet définit un MVP réalisable en six semaines, un protocole d'évaluation et un plan de repli. Les notebooks liés sont des ressources de démarrage : le livrable doit aller au-delà de leur reproduction.

La numérotation des fiches est héritée du catalogue commun des modules GenAI EPF : les identifiants absents correspondent à des sujets réservés cette année par des groupes d'une autre filière. Les fiches A6–A7, B6–B7, C5–C6, D5–D6, E5 et F5 sont des ajouts 2026 propres à ce module. Les fiches E4-b, H1-b, K2-b à K2-d et L2-b sont des variantes : elles gardent le thème de la fiche d'origine mais en changent le verrou technique et la mesure, afin que plusieurs groupes attirés par un même thème aient chacun un sujet distinct. Le 27/10, les fiches B5 et H1 ont été retirées parce que des groupes de l'autre filière les développent : un sujet n'est jamais proposé dans les deux catalogues. La variante H1-b reste proposée. Le 28/10, la fiche E1 est de nouveau proposée : le groupe de l'autre filière qui l'avait retenue a finalement choisi un autre sujet. Le 29/10, dix-sept fiches ont été ajoutées pour élargir l'offre : A6-b et K2-e sont des variantes des deux sujets les plus demandés ; A8, B8, B9, C7, C8, C9, D7, E6, F6, G5, I5, I6, I7, K4 et L4 ouvrent des thèmes absents du catalogue, sans reprendre un sujet de l'autre filière ni un thème exclu par l'[historique](HISTORIQUE-SUJETS.md).

Consultez également les [sujets historiques exclus](HISTORIQUE-SUJETS.md), le [guide de soumission](GUIDE-SOUMISSION.md) et les [modalités d'évaluation](EVALUATION.md).

## Index

| Catégorie | Sujets |
|---|---|
| A — Texte structuré, RAG et mémoire | [A2](#a2--mémoire-persistante-multi-sessions) · [A4](#a4--mémoire-multimodale-évaluable) · [A5](#a5--long-contexte-contre-rag-sous-ablation) · [A6](#a6--réécriture-contrôlée-par-attributs) · [A7](#a7--cohérence-interne-des-documents-longs) · [A6-b](#a6-b--simplification-en--facile-à-lire-et-à-comprendre-) · [A8](#a8--vérification-factuelle-atomique-des-réponses-longues) |
| B — Agents, orchestration et MCP | [B3](#b3--orchestrateur-agentique-sous-budget) · [B4](#b4--générateur-auto-validant-de-notebooks) · [B6](#b6--délibération-multi-agents-évaluée) · [B7](#b7--négociation-multi-agents-mesurée) · [B8](#b8--optimisation-automatique-de-prompts-sur-jeu-de-test) · [B9](#b9--agent-dinterface-web-en-bac-à-sable) |
| C — Images | [C1](#c1--benchmark-dévaluation-dédition-dimages) · [C4](#c4--cohérence-dune-série-visuelle) · [C5](#c5--restauration-dimages-sans-invention) · [C6](#c6--images-synthétiques-pour-lentraînement) · [C7](#c7--texte-rendu-dans-les-images--fidélité-mesurée) · [C8](#c8--annotation-dimages-par-vlm-face-à-lannotation-humaine) · [C9](#c9--reconstruction-3d-à-vues-réduites) |
| D — Audio et voix | [D3](#d3--séparation-et-restauration-de-sources-audio) · [D4](#d4--synthèse-vocale-expressive-et-prosodie) · [D5](#d5--diarisation-et-transcription-de-réunion) · [D6](#d6--podcast-sourcé-de-bout-en-bout) · [D7](#d7--transcription-robuste--bruit-accents-et-vocabulaire-métier) |
| E — Vidéo | [E1](#e1--micro-capsules-vidéo-pédagogiques) · [E2](#e2--benchmark-de-compréhension-temporelle-vidéo) · [E3](#e3--pipeline-audiovisuel-synchronisé) · [E4](#e4--restauration-et-upscaling-vidéo) · [E4-b](#e4-b--interpolation-dimages-et-ralenti) · [E5](#e5--montage-automatique-mesuré) · [E6](#e6--recherche-sémantique-dans-une-vidéothèque) |
| F — Plateformes et production | [F2](#f2--rag-wordpress-isolé-et-mesuré) · [F3](#f3--application-genai-observable-avec-net-aspire) · [F4](#f4--routeur-multi-fournisseurs-avec-failover) · [F5](#f5--assistant-support-avec-escalade-mesurée) · [F6](#f6--cache-sémantique--économies-et-fausses-réponses) |
| G — Ingénierie assistée | [G1](#g1--banc-dessai-dagents-de-codage) · [G2](#g2--garde-fous-roslyn-pour-code-généré) · [G3](#g3--pair-programming-ia-en-étude-contrôlée) · [G4](#g4--migration-de-code-par-tests-différentiels) · [G5](#g5--tests-unitaires-générés-évalués-par-mutation) |
| H — Évaluation, sécurité et fiabilité | [H1-b](#h1-b--empoisonnement-doutils-mcp) · [H2](#h2--harness-dévaluation-dagents) · [H3](#h3--observatoire-du-reward-hacking) · [H4](#h4--provenance-et-détection-de-contenus-synthétiques) · [H5](#h5--constitution-ia-et-coût-des-refus) |
| I — Adaptation et inférence | [I1](#i1--qlora-sans-contamination-de-lévaluation) · [I2](#i2--inférence-locale-net-face-aux-api-cloud) · [I3](#i3--frontière-coût-précision-du-test-time-compute) · [I4](#i4--fusion-et-routage-de-modèles-spécialisés) · [I5](#i5--distillation-dun-grand-modèle-vers-un-petit) · [I6](#i6--alignement-par-préférences-dpo-à-petite-échelle) · [I7](#i7--post-training-par-récompenses-vérifiables) |
| J — Données, science et décision | [J1](#j1--assistant-de-preuves-scientifiques) · [J2](#j2--analyste-multimodal-de-données) · [J3](#j3--expériences-reproductibles-auto-validées) |
| K — IA responsable, gouvernance et sobriété | [K1](#k1--confidentialité-des-données-synthétiques) · [K2](#k2--traçabilité-et-licences-des-générations) · [K2-b](#k2-b--licences-du-code-généré) · [K2-c](#k2-c--fiches-modèle-vérifiées-contre-les-artefacts) · [K2-d](#k2-d--contrôles-ai-act-exécutables) · [K3](#k3--sobriété--coût-énergie-et-tokens) · [K2-e](#k2-e--respect-des-réserves-de-fouille-de-textes-et-de-données) · [K4](#k4--anonymisation-de-documents-mesurée) |
| L — Applications sectorielles évaluables | [L1](#l1--assistant-médical-borné-avec-abstention) · [L2](#l2--analyse-financière-sourcée-et-auditable) · [L2-b](#l2-b--extraction-de-tableaux-financiers-complexes-ou-scannés) · [L3](#l3--tuteur-adaptatif-avec-mesure-dapprentissage) · [L4](#l4--descriptions-dimages-pour-laccessibilité) |

## Lire une fiche

- **Difficulté** : ampleur technique indicative, de 2/5 à 5/5.
- **MVP** : périmètre minimal attendu à la démonstration.
- **Réussite** : résultat mesurable, pas seulement une démonstration choisie.
- **Plan B** : solution permettant de démontrer le travail malgré une API ou un GPU indisponible.
- **Budget** : lorsqu'une API ou une ressource payante est utile, la fiche fixe un ordre de grandeur à confirmer par le groupe avant les campagnes d'essais.

---

## A — Texte structuré, RAG et mémoire sémantique

### A2 — Mémoire persistante multi-sessions

**Difficulté : 3/5** · Mots-clés : `memory`, `sessions`, `privacy`, `evaluation`

Concevoir une mémoire explicite qui décide quoi conserver, retrouver, mettre à jour ou oublier entre plusieurs sessions. Contrairement à l'ancien majordome, le domaine importe peu : le verrou est la politique de mémoire et sa mesure.

- **MVP** : journal d'événements, mémoire sémantique persistante, mise à jour des faits contradictoires et commande d'oubli.
- **Réussite** : scénarios multi-sessions reproductibles mesurant rappel utile, faux souvenirs, fraîcheur et suppression effective.
- **Extensions** : mémoire épisodique/sémantique séparée, chiffrement, expiration automatique.
- **Faisabilité** : base locale ou Qdrant ; GPU non requis ; données synthétiques obligatoires ; budget cible inférieur à 5 €. Plan B : embeddings locaux.

**CoursIA** : [Persistent Memory](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-14-Persistent_Memory-Python.ipynb) · [Hands-On Grounding](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-01-Hands-On-Grounding-Python.ipynb) · [Stockage vectoriel](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-05-Stockage-Vectoriel-Python.ipynb)

**Références** : [MemGPT](https://arxiv.org/abs/2310.08560) · [Qdrant — Payload](https://qdrant.tech/documentation/concepts/payload/) · [OWASP — LLM02 Insecure Output Handling](https://genai.owasp.org/llmrisk/llm02-insecure-output-handling/)

### A4 — Mémoire multimodale évaluable

**Difficulté : 4/5** · Mots-clés : `multimodal`, `kernel-memory`, `retrieval`, `grounding`

Indexer un corpus mêlant texte et images, puis répondre à des questions dont certaines exigent les deux modalités. Le projet doit isoler l'apport du retrieval multimodal.

- **MVP** : ingestion multimodale, recherche, réponses sourcées et interface minimale.
- **Réussite** : jeu annoté d'au moins 30 questions unimodales/multimodales, ablations texte seul/image seule/fusion.
- **Extensions** : OCR, tableaux, late fusion, cache d'embeddings.
- **Faisabilité** : Qdrant ou Kernel Memory ; API vision possible ; budget cible inférieur à 15 €. Plan B : embeddings et légendes pré-calculés.

**CoursIA** : [Kernel Memory Multimodal](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-09-KernelMemory-Multimodal-Python.ipynb) · [Kernel Memory In Process](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-06-KernelMemory-InProcess-CSharp.ipynb) · [Semantic Kernel Multimodal](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-07-MultiModal-Python.ipynb)

**Références** : [Microsoft Kernel Memory](https://github.com/microsoft/kernel-memory) · [CLIP](https://arxiv.org/abs/2103.00020) · [Qdrant — Multivectors](https://qdrant.tech/documentation/concepts/vectors/#multivectors)

### A5 — Long contexte contre RAG sous ablation

**Difficulté : 3/5** · Mots-clés : `long-context`, `rag`, `ablation`, `grounding`

Comparer sur un même corpus l'injection du document complet, un RAG simple et un RAG reranké. Le verrou technique est d'isoler l'effet du contexte disponible sans confondre qualité, coût et latence.

- **MVP** : corpus public, 50 questions, trois stratégies et journal des passages réellement fournis au modèle.
- **Réussite** : exactitude, fidélité des citations, coût, latence et performance selon la position de l'information.
- **Extensions** : compression de contexte, cache, questions multi-documents.
- **Faisabilité** : API texte ou modèle local ; budget cible inférieur à 12 €. Plan B : réponses mises en cache et corpus réduit.

**CoursIA** : [Long Context Strategies](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-10c-Long_Context_Strategies-Python.ipynb) · [RAG moderne](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-05-RAG_Modern-Python.ipynb)

**Références** : [Lost in the Middle](https://arxiv.org/abs/2307.03172) · [RAG](https://arxiv.org/abs/2005.11401) · [LongBench](https://arxiv.org/abs/2308.14508)

### A6 — Réécriture contrôlée par attributs

**Difficulté : 3/5** · Mots-clés : `style-transfer`, `controlled-generation`, `readability`, `evaluation`

Réécrire un même texte source sous plusieurs contraintes — registre, longueur, niveau de lecture, ton — et prouver que chaque attribut visé bouge sans que le sens ne se perde. Le verrou technique est la mesure conjointe du contrôle obtenu et de la préservation sémantique, pas la réécriture elle-même.

- **MVP** : corpus de 40 textes sources, quatre contraintes réévaluables, pipeline de réécriture et batterie de mesures automatiques.
- **Réussite** : écart visé/obtenu par attribut, similarité sémantique source–réécriture, taux de dérive factuelle et analyse des cas d'échec.
- **Extensions** : contraintes combinées et conflits, contrôle par exemples, réécriture itérative.
- **Faisabilité** : API texte ; budget cible inférieur à 8 €. Plan B : corpus de réécritures pré-générées annoté manuellement.

**CoursIA** : [Prompt Engineering](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-02-PromptEngineering-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb)

**Références** : [CTRL](https://arxiv.org/abs/1909.05858) · [Sentence-BERT](https://arxiv.org/abs/1908.10084) · [QAGS](https://arxiv.org/abs/2004.04228)

### A7 — Cohérence interne des documents longs

**Difficulté : 4/5** · Mots-clés : `consistency`, `nli`, `long-context`, `detection`

Construire un détecteur d'incohérences pour des documents générés de plusieurs pages : contradictions entre sections, chiffres divergents, annonces non tenues. Le verrou technique est la détection mesurée sur un corpus dont les incohérences sont connues.

- **MVP** : générateur de documents longs structurés, injecteur de contradictions contrôlées (20 documents, 60 incohérences) et pipeline de détection par paires de passages.
- **Réussite** : précision/rappel par type d'incohérence, fenêtres glissantes contre contexte complet, faux positifs sur textes cohérents.
- **Extensions** : graphe d'affirmations, réécriture corrective, détection pendant la génération.
- **Faisabilité** : API texte ou modèle local ; budget cible inférieur à 10 €. Plan B : corpus annoté fourni sans génération.

**CoursIA** : [Long Context Strategies](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-10c-Long_Context_Strategies-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb) · [Hands-On Grounding](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-01-Hands-On-Grounding-Python.ipynb)

**Références** : [SummaC](https://arxiv.org/abs/2111.09525) · [AlignScore](https://arxiv.org/abs/2305.16739) · [LongBench](https://arxiv.org/abs/2308.14508)

### A6-b — Simplification en « Facile à lire et à comprendre »

**Difficulté : 3/5** · Mots-clés : `text-simplification`, `easy-to-read`, `readability`, `faithfulness`

Réécrire des documents administratifs ou des consignes en français « Facile à lire et à comprendre » (FALC) et prouver que le texte devient plus lisible sans perdre d'information utile. Le verrou technique est la vérification de la fidélité : chaque information du texte source doit se retrouver dans la version simplifiée, ou son omission être justifiée, là où A6 mesure le déplacement de plusieurs attributs de style.

- **MVP** : corpus de 30 documents publics (consignes, courriers, notices), règles FALC traduites en contrôles automatiques, pipeline de simplification et grille de vérification des informations conservées.
- **Réussite** : scores de lisibilité avant et après, taux d'informations conservées (mêmes questions posées au texte source et au texte simplifié), taux d'ajouts non sourcés, comparaison à une simplification de référence.
- **Extensions** : relecture par des lecteurs cibles, pictogrammes, simplification interactive.
- **Faisabilité** : API texte ; budget cible inférieur à 5 €. Plan B : petit modèle local et corpus réduit annoté à la main.

**CoursIA** : [Prompt Engineering](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-02-PromptEngineering-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb)

**Références** : [Règles européennes FALC (Inclusion Europe)](https://www.inclusion-europe.eu/easy-to-read/) · [EASSE](https://arxiv.org/abs/1908.04567) · [Sentence-BERT](https://arxiv.org/abs/1908.10084)

### A8 — Vérification factuelle atomique des réponses longues

**Difficulté : 4/5** · Mots-clés : `fact-checking`, `atomic-claims`, `hallucination`, `long-form`

Découper une réponse longue en affirmations élémentaires, vérifier chacune contre des sources, puis produire un score de précision factuelle. Le verrou technique est la qualité du vérificateur lui-même, mesurée sur des réponses dont les erreurs sont connues. A7 cherche les contradictions internes d'un document et J1 construit une réponse argumentée ; A8 audite une réponse déjà écrite.

- **MVP** : 60 réponses longues générées sur des sujets documentés par des sources publiques, erreurs injectées connues, pipeline décomposition, recherche et verdict.
- **Réussite** : précision et rappel de détection des affirmations fausses, accord avec une annotation humaine sur un échantillon, coût par réponse vérifiée, comparaison à une auto-vérification sans source.
- **Extensions** : vérification multilingue, sources contradictoires, correction automatique des affirmations fausses.
- **Faisabilité** : API texte et recherche documentaire ; budget cible inférieur à 8 €. Plan B : corpus de sources figé en local et réponses pré-générées.

**CoursIA** : [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb) · [RAG Modern](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-05-RAG_Modern-Python.ipynb) · [PDF et recherche web](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb)

**Références** : [FActScore](https://arxiv.org/abs/2305.14251) · [SelfCheckGPT](https://arxiv.org/abs/2303.08896) · [Long-form factuality (SAFE)](https://arxiv.org/abs/2403.18802)

---

## B — Agents, orchestration et MCP

### B3 — Orchestrateur agentique sous budget

**Difficulté : 4/5** · Mots-clés : `agents`, `routing`, `budget`, `guardrails`

Construire un orchestrateur qui choisit dynamiquement modèle, outil et profondeur de raisonnement tout en respectant un plafond de coût et de tours.

- **MVP** : routeur, deux agents spécialisés, trois outils, budget dur et arrêt sûr.
- **Réussite** : suite de 30 tâches ; qualité, coût, latence, tours et violations du budget comparés à une stratégie fixe.
- **Extensions** : cache, modèle local, politique apprise.
- **Faisabilité** : API texte ; budget expérimental plafonné à 15 €. Plan B : replay de réponses et faux outils.

**CoursIA** : [Agentic Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13-Agentic_Orchestration-Python.ipynb) · [Reasoning Models](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-08-Reasoning_Models-Python.ipynb) · [Function Calling](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-04-Function_Calling-Python.ipynb)

**Références** : [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Semantic Kernel agents](https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/) · [OpenAI — Function calling](https://platform.openai.com/docs/guides/function-calling)

### B4 — Générateur auto-validant de notebooks

**Difficulté : 4/5** · Mots-clés : `notebooks`, `generation`, `execution`, `validation`

Générer un notebook pédagogique à partir d'un cahier des charges, l'exécuter automatiquement, diagnostiquer ses erreurs puis produire un rapport de conformité. Le succès est l'exécution reproductible, pas la beauté d'un exemple.

- **MVP** : gabarit, génération, exécution isolée, deux boucles de correction maximum et rapport.
- **Réussite** : dix cahiers des charges ; taux d'exécution, conformité structurelle, corrections et coût.
- **Extensions** : plusieurs kernels, rubric pédagogique, sandbox renforcée.
- **Faisabilité** : Jupyter + Semantic Kernel ; exécution limitée et sans accès aux secrets ; budget cible inférieur à 8 €. Plan B : exercices Python sans réseau.

**CoursIA** : [NotebookMaker](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-10-NotebookMaker-Python.ipynb) · [NotebookMaker batch paramétré](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-10b-NotebookMaker-Batch-Parameterized-Python.ipynb) · [Code Interpreter](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-07-Code_Interpreter-Python.ipynb)

**Références** : [Jupyter nbclient](https://nbclient.readthedocs.io/) · [nbformat](https://nbformat.readthedocs.io/) · [OWASP — Insecure Output Handling](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/)

### B6 — Délibération multi-agents évaluée

**Difficulté : 4/5** · Mots-clés : `multi-agent`, `debate`, `ensembling`, `cost-benefit`

Plusieurs agents débattent d'une même question avant de répondre : le projet mesure si la délibération améliore réellement la qualité par rapport à un agent seul, et à quel coût marginal.

- **MVP** : trois tâches vérifiables, protocoles agent seul / vote majoritaire / débat à N tours et journal complet des échanges.
- **Réussite** : exactitude par protocole, gain par tour de débat, coût et latence, analyse des cas où la délibération dégrade la réponse.
- **Extensions** : rôles spécialisés (avocat du diable), juge arbitre, débat asynchrone.
- **Faisabilité** : API texte très consommatrice ; pilotes puis campagne ; budget dur de 15 €. Plan B : traces de débats enregistrées et réponses mises en cache.

**CoursIA** : [Agentic Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13-Agentic_Orchestration-Python.ipynb) · [Scaling Test Time Compute](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-16-Scaling_Test_Time_Compute-Python.ipynb) · [Semantic Kernel Agents](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-03-Agents-Python.ipynb)

**Références** : [Multiagent Debate](https://arxiv.org/abs/2305.14325) · [Self-Consistency](https://arxiv.org/abs/2203.11171) · [Should we be going MAD?](https://arxiv.org/abs/2311.17371)

### B7 — Négociation multi-agents mesurée

**Difficulté : 4/5** · Mots-clés : `game-theory`, `negotiation`, `strategy`, `evaluation`

Plonger deux agents dans des négociations à utilités définies (prix, ressources, délais) et comparer les issues aux prédictions de la théorie des jeux. Le verrou technique est la mesure des stratégies déployées, pas le réalisme du dialogue.

- **MVP** : deux scénarios à zone d'accord connue, quatre stratégies (ferme, conciliante, donnant-donnant, agent libre) et 40 parties par paire.
- **Réussite** : distance à l'optimum de Pareto, taux d'accord, exploitation des agents conciliants et longueur des négociations.
- **Extensions** : plus de deux parties, négociation multi-objets, adaptation en ligne.
- **Faisabilité** : API texte ; budget cible inférieur à 12 €. Plan B : stratégie scriptée face au modèle.

**CoursIA** : [Agentic Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13-Agentic_Orchestration-Python.ipynb) · [Reasoning Models](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-08-Reasoning_Models-Python.ipynb) · [Semantic Kernel Agents](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-03-Agents-Python.ipynb)

**Références** : [Deal or No Deal](https://arxiv.org/abs/1706.05125) · [SOTOPIA](https://arxiv.org/abs/2310.11667) · [Generative Agents](https://arxiv.org/abs/2304.03442)

### B8 — Optimisation automatique de prompts sur jeu de test

**Difficulté : 3/5** · Mots-clés : `prompt-optimization`, `dspy`, `evaluation`, `overfitting`

Comparer des prompts écrits à la main à des prompts optimisés automatiquement (recherche d'instructions, sélection d'exemples) sur plusieurs tâches vérifiables. Le verrou technique est la généralisation : un prompt optimisé doit gagner sur un jeu de test jamais vu pendant l'optimisation, pas seulement sur ses données de réglage.

- **MVP** : trois tâches à réponse vérifiable (classification, extraction, raisonnement court), séparation réglage et test, une méthode d'optimisation et deux modèles.
- **Réussite** : écart sur le test entre prompt manuel et prompt optimisé avec intervalles de confiance, écart entre réglage et test (surapprentissage du prompt), coût de l'optimisation, transfert du prompt d'un modèle à l'autre.
- **Extensions** : optimisation qualité et coût à la fois, robustesse aux reformulations des entrées.
- **Faisabilité** : API texte, modèles peu coûteux ; budget cible inférieur à 8 €. Plan B : petit modèle local et tâches réduites.

**CoursIA** : [Prompt Engineering](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-02-PromptEngineering-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb) · [Agent Evaluation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13b-Agent_Evaluation-Python.ipynb)

**Références** : [DSPy](https://arxiv.org/abs/2310.03714) · [OPRO](https://arxiv.org/abs/2309.03409) · [DSPy (code)](https://github.com/stanfordnlp/dspy)

### B9 — Agent d'interface web en bac à sable

**Difficulté : 4/5** · Mots-clés : `web-agents`, `playwright`, `robustness`, `evaluation`

Faire accomplir à un agent des tâches concrètes sur une application web locale (remplir un formulaire, retrouver une commande, modifier un réglage), puis mesurer sa fiabilité quand l'interface change. Le verrou technique est la robustesse aux changements d'interface, mesurée sur des tâches dont le succès se vérifie automatiquement. Ce n'est ni un agent de recherche web ni un planificateur de voyage.

- **MVP** : application web jetable avec 20 tâches et leur vérification automatique, agent piloté par Playwright, trois perturbations d'interface (libellés, ordre des éléments, fenêtre surgissante).
- **Réussite** : taux de succès par tâche et par perturbation, nombre d'actions, coût par tâche réussie, actions irréversibles évitées.
- **Extensions** : confirmation humaine avant les actions irréversibles, comparaison entre arbre d'accessibilité et capture d'écran.
- **Faisabilité** : Playwright et une API texte ou vision ; budget cible inférieur à 10 €. Plan B : agent sur l'arbre d'accessibilité seul, sans vision.

**CoursIA** : [Agentic Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13-Agentic_Orchestration-Python.ipynb) · [Agent Evaluation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13b-Agent_Evaluation-Python.ipynb) · [Playwright sur Open WebUI](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Plateformes-Conversationnelles/Open-WebUI/Playwright-OWUI/04-rag-tools-avances/OWUI-04-RAG-Tools-QA-Python.ipynb)

**Références** : [WebArena](https://arxiv.org/abs/2307.13854) · [Mind2Web](https://arxiv.org/abs/2306.06070) · [Playwright pour Python](https://playwright.dev/python/)

---

## C — Génération et édition d'images

### C1 — Benchmark d'évaluation d'édition d'images

**Difficulté : 3/5** · Mots-clés : `image-editing`, `benchmark`, `identity`, `quality`

Comparer plusieurs moteurs sur des instructions d'édition contrôlées : modification locale, préservation de l'identité et respect du prompt.

- **MVP** : 25 images/instructions, deux moteurs, métriques automatiques et évaluation humaine aveugle.
- **Réussite** : protocole reproductible, intervalles de confiance, analyse coût–latence–qualité.
- **Extensions** : troisième moteur, métrique perceptuelle, interface de vote.
- **Faisabilité** : service ComfyUI distant ou API image ; budget cible inférieur à 15 €. Plan B : corpus de sorties pré-générées.

**CoursIA** : [Qwen Image Edit](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/01-Foundation/Image-01-5-Edition-Image-Prompt-Python.ipynb) · [Comparaison multi-modèles](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-1-Multi-Model-Comparison-Python.ipynb) · [Stable Diffusion 3.5](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/02-Advanced/Image-02-3-Generation-Image-MMDiT-Python.ipynb)

**Références** : [Qwen Image](https://github.com/QwenLM/Qwen-Image) · [CLIPScore](https://arxiv.org/abs/2104.08718) · [LPIPS](https://arxiv.org/abs/1801.03924)

### C4 — Cohérence d'une série visuelle

**Difficulté : 4/5** · Mots-clés : `identity`, `consistency`, `series`, `evaluation`

Produire une série d'images où personnages, objets et style restent reconnaissables malgré des scènes variées. Le verrou technique est la cohérence inter-images, pas la qualité d'une image isolée.

- **MVP** : deux identités, dix scènes chacune, deux stratégies de conditionnement et galerie comparative.
- **Réussite** : similarité d'identité, diversité des scènes, respect du prompt et évaluation humaine randomisée.
- **Extensions** : adaptation légère, références multiples, cohérence de vêtements.
- **Faisabilité** : GPU distant ou API ; limiter les itérations. Plan B : petit corpus généré en amont.

**CoursIA** : [Creative Workflows](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/04-Applications/Image-04-2-Creative-Workflows-Python.ipynb) · [Multi-Model Comparison](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-1-Multi-Model-Comparison-Python.ipynb)

**Références** : [DreamBooth](https://arxiv.org/abs/2208.12242) · [IP-Adapter](https://arxiv.org/abs/2308.06721) · [CLIP](https://arxiv.org/abs/2103.00020)

### C5 — Restauration d'images sans invention

**Difficulté : 3/5** · Mots-clés : `restoration`, `super-resolution`, `hallucination`, `benchmark`

Améliorer des images dégradées en contrôlant ce que le modèle invente : le projet oppose des restaureurs génératifs et des méthodes conservatrices sur un protocole où la vérité terrain existe.

- **MVP** : corpus d'images dégradées de façon contrôlée (flou, bruit, compression, basse résolution), deux pipelines de restauration et mesures de fidélité et de perception.
- **Réussite** : PSNR/SSIM contre l'original, distance perceptuelle, mesure de l'invention (détails absents de l'original mais ajoutés par le modèle) et analyse coût–latence.
- **Extensions** : restauration par instruction en langage naturel, cas sans vérité terrain, interface comparative.
- **Faisabilité** : modèles pré-entraînés locaux ou API image ; budget cible inférieur à 12 €. Plan B : corpus d'images dégradées pré-calculé.

**CoursIA** : [Qwen Image Edit](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/01-Foundation/Image-01-5-Edition-Image-Prompt-Python.ipynb) · [Basic Image Operations](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/01-Foundation/Image-01-3-Basic-Image-Operations-Python.ipynb) · [Comparaison multi-modèles](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-1-Multi-Model-Comparison-Python.ipynb)

**Références** : [Real-ESRGAN](https://arxiv.org/abs/2107.10833) · [SwinIR](https://arxiv.org/abs/2108.10257) · [LPIPS](https://arxiv.org/abs/1801.03924)

### C6 — Images synthétiques pour l'entraînement

**Difficulté : 4/5** · Mots-clés : `synthetic-data`, `vision`, `augmentation`, `ablation`

Générer des images d'entraînement synthétiques pour une tâche de vision pauvre en données et mesurer si elles améliorent réellement un classifieur, seules ou en appoint d'un petit jeu réel.

- **MVP** : tâche de classification bornée (huit classes), jeu réel réduit, générateur contrôlé (prompt, variantes, arrière-plan) et entraînement reproductible.
- **Réussite** : courbes exactitude/taille du jeu réel avec et sans synthèse, ablation des ratios réel/synthétique et analyse de l'écart de distribution.
- **Extensions** : randomisation de domaine, filtrage des images synthétiques, artefacts appris détectés.
- **Faisabilité** : diffusion locale ou API image et petit CNN ; GPU partagé utile mais CPU acceptable ; budget cible inférieur à 12 €. Plan B : jeu d'images synthétiques fourni.

**CoursIA** : [FLUX Advanced Generation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/02-Advanced/Image-02-2-Generation-Image-Haute-Qualite-Python.ipynb) · [Workflow Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-2-Workflow-Orchestration-Python.ipynb) · [Comparaison multi-modèles](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-1-Multi-Model-Comparison-Python.ipynb)

**Références** : [Domain Randomization](https://arxiv.org/abs/1703.06907) · [DatasetDM](https://arxiv.org/abs/2308.06160) · [Latent Diffusion](https://arxiv.org/abs/2112.10752)

### C7 — Texte rendu dans les images : fidélité mesurée

**Difficulté : 3/5** · Mots-clés : `text-rendering`, `ocr`, `benchmark`, `image-generation`

Mesurer si les générateurs d'images écrivent correctement le texte demandé (affiches, panneaux, étiquettes) et ce qu'ils inventent autour. Le verrou technique est une mesure automatique par OCR, validée sur un échantillon relu à la main, de l'écart entre le texte demandé et le texte rendu.

- **MVP** : 50 prompts avec texte imposé (longueur, accents, chiffres), trois modèles, pipeline OCR et mesure de l'écart caractère par caractère.
- **Réussite** : taux d'erreur par caractère et par mot selon le modèle et la difficulté, texte parasite inventé, accord de l'OCR avec la relecture humaine, coût par image correcte.
- **Extensions** : texte sur plusieurs lignes, langues à diacritiques, correction par édition d'image.
- **Faisabilité** : API image (prix dans le Doc du cours) ; budget cible inférieur à 6 €. Plan B : images pré-générées, ou modèle local sur GPU.

**CoursIA** : [Multi-Model Comparison](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-1-Multi-Model-Comparison-Python.ipynb) · [Qwen Image Edit](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/01-Foundation/Image-01-5-Edition-Image-Prompt-Python.ipynb)

**Références** : [TextDiffuser](https://arxiv.org/abs/2305.10855) · [docTR (OCR)](https://github.com/mindee/doctr)

### C8 — Annotation d'images par VLM face à l'annotation humaine

**Difficulté : 3/5** · Mots-clés : `vlm`, `annotation`, `agreement`, `cost`

Utiliser un modèle vision-langage pour annoter un jeu d'images (classes, attributs, présence d'objets) et mesurer quand on peut lui faire confiance. Le verrou technique est l'accord avec des annotateurs humains et la détection des cas où le modèle doit s'abstenir, là où C6 génère des images d'entraînement.

- **MVP** : 300 images publiques, schéma d'annotation fermé, double annotation humaine sur 100 images, deux VLM.
- **Réussite** : accord VLM–humain comparé à l'accord entre humains, erreurs par classe, calibration de la confiance, coût par image annotée.
- **Extensions** : annotation active (l'humain ne revoit que les cas douteux), petit classifieur entraîné sur les étiquettes du VLM.
- **Faisabilité** : API vision ; budget cible inférieur à 5 €. Plan B : petit VLM local.

**CoursIA** : [Vision-Language LoRA](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-06-Vision-Language-LoRA-Python.ipynb) · [VLM Character Design Workflow](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-4-VLM-Character-Design-Workflow-Python.ipynb)

**Références** : [ChatGPT face aux annotateurs](https://arxiv.org/abs/2303.15056) · [CLIP](https://arxiv.org/abs/2103.00020)

### C9 — Reconstruction 3D à vues réduites

**Difficulté : 4/5** · Mots-clés : `3d`, `gaussian-splatting`, `nerf`, `few-view`

Reconstruire une scène ou un objet en 3D à partir de photos prises au téléphone, et mesurer combien de vues sont réellement nécessaires. Le verrou technique est la courbe qualité, nombre de vues et temps de calcul, mesurée sur des vues tenues à l'écart de l'entraînement.

- **MVP** : trois scènes capturées par le groupe, reconstruction par Gaussian Splatting avec 10 à 100 vues, protocole de vues de test.
- **Réussite** : PSNR, SSIM et LPIPS sur les vues de test selon le nombre de vues, temps d'entraînement, taille du modèle, artefacts documentés.
- **Extensions** : initialisation par un modèle génératif image vers 3D, compression des splats, comparaison avec NeRF.
- **Faisabilité** : GPU nécessaire (Colab ou Kaggle gratuits) ; aucun coût d'API. Plan B : scènes publiques déjà calibrées et nombre de vues réduit.

**CoursIA** : [Gaussian Splats : concepts](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/3D/Gen3D-02-Gaussian-Splats-Concepts-Python.ipynb) · [3DGS avec gsplat](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/3D/Gen3D-02b-3DGS-From-Scratch-with-gsplat-Python.ipynb) · [3DGS : compromis](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/3D/Gen3D-02c-3DGS-Optimization-Tradeoffs-Python.ipynb) · [NeRF](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/3D/Gen3D-01-NeRF-Depuis-Zero-Python.ipynb)

**Références** : [3D Gaussian Splatting](https://arxiv.org/abs/2308.04079) · [gsplat](https://arxiv.org/abs/2409.06765) · [NeRF](https://arxiv.org/abs/2003.08934)

---

## D — Audio et voix

### D3 — Séparation et restauration de sources audio

**Difficulté : 3/5** · Mots-clés : `source-separation`, `denoising`, `audio`, `benchmark`

Séparer voix, musique et bruit puis restaurer la composante utile sans introduire d'artefacts. Le verrou technique est l'évaluation objective et perceptuelle de la reconstruction.

- **MVP** : corpus de 20 mélanges contrôlés, deux pipelines et interface d'écoute aveugle.
- **Réussite** : SI-SDR, intelligibilité, temps de traitement et préférence humaine.
- **Extensions** : séparation temps réel, plusieurs locuteurs, estimation de confiance.
- **Faisabilité** : Demucs et outils locaux ; GPU facultatif. Plan B : extraits courts pré-calculés.

**CoursIA** : [Demucs Source Separation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/02-Advanced/Audio-02-04-Separation-Sources-Audio-Python.ipynb) · [Basic Audio Operations](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/01-Foundation/Audio-01-3-Basic-Audio-Operations-Python.ipynb)

**Références** : [Demucs](https://github.com/facebookresearch/demucs) · [MUSDB18](https://sigsep.github.io/datasets/musdb.html) · [BSS Eval](https://arxiv.org/abs/1811.02508)

### D4 — Synthèse vocale expressive et prosodie

**Difficulté : 3/5** · Mots-clés : `tts`, `prosody`, `emotion`, `evaluation`

Contrôler rythme, pauses, accentuation et émotion d'une voix synthétique sur des textes constants. Le verrou technique est de relier paramètres prosodiques et perception sans cloner une voix non consentie.

- **MVP** : 30 phrases, quatre intentions, deux systèmes et mesures acoustiques.
- **Réussite** : reconnaissance d'intention à l'aveugle, naturalité, durée et coût.
- **Extensions** : SSML, transfert de style consenti, contrôle fin.
- **Faisabilité** : voix synthétiques ou consenties uniquement ; API ou moteur local. Plan B : Kokoro local.

**CoursIA** : [Expressive TTS](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/02-Advanced/Audio-02-08-Expressive-TTS-Python.ipynb) · [TTS Voice Benchmark](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/04-Applications/04-Voix/Audio-04-07-TTS-Voice-Benchmark-Python.ipynb)

**Références** : [SSML](https://www.w3.org/TR/speech-synthesis11/) · [P.808](https://www.itu.int/rec/P-REC-P.808) · [Kokoro](https://github.com/hexgrad/kokoro)

### D5 — Diarisation et transcription de réunion

**Difficulté : 3/5** · Mots-clés : `asr`, `diarization`, `meetings`, `wer-der`

Transcrire une réunion en séparant qui a dit quoi : le projet mesure à la fois la qualité de transcription (WER) et l'attribution des locuteurs (DER) sur des réunions multi-locuteurs.

- **MVP** : corpus de dix réunions publiques ou enregistrées en conditions réelles, pipeline STT et diarisation, transcription alignée locuteur/temps.
- **Réussite** : WER par locuteur et par condition, DER, erreurs d'attribution typiques, effet d'un glossaire métier et latence de traitement.
- **Extensions** : transcription en flux, empreinte vocale, résumé par locuteur.
- **Faisabilité** : Whisper local ou API ; GPU non requis ; enregistrements consentis uniquement. Plan B : extrait AMI pré-découpé.

**CoursIA** : [OpenAI Whisper STT](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/01-Foundation/Audio-01-2-STT-Par-API-Python.ipynb) · [Whisper Local](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/01-Foundation/Audio-01-4-STT-Local-GPU-Python.ipynb) · [Transcription Pipeline](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/04-Applications/Audio-04-02-Transcription-Pipeline-Python.ipynb)

**Références** : [Whisper](https://arxiv.org/abs/2212.04356) · [pyannote.audio](https://github.com/pyannote/pyannote-audio) · [AMI Meeting Corpus](https://groups.inf.ed.ac.uk/ami/)

### D6 — Podcast sourcé de bout en bout

**Difficulté : 3/5** · Mots-clés : `podcast`, `pipeline`, `grounding`, `tts`

Produire automatiquement un épisode de podcast parlé à partir d'un sujet et de sources publiques, avec un script dont chaque affirmation reste traçable jusqu'à sa source. Le verrou technique est la fidélité factuelle du script et la qualité d'écoute, pas la seule voix.

- **MVP** : collecte de sources sur un sujet borné, script segmenté et sourcé, narration TTS et épisode de cinq minutes avec notes d'épisode.
- **Réussite** : fidélité des affirmations aux sources (échantillon vérifié), taux de phrases sans source, intelligibilité et naturalité à l'aveugle, coût par épisode.
- **Extensions** : multi-voix, diffusion automatique, veille récurrente hebdomadaire.
- **Faisabilité** : API texte et TTS local ou API ; budget cible inférieur à 12 €. Plan B : sources fournies et narration locale.

**CoursIA** : [Audiobook Pipeline](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/04-Applications/04-Audiobook/Audio-04-06-Audiobook-Pipeline-Python.ipynb) · [PDF Web Search](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb) · [Expressive TTS](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/02-Advanced/Audio-02-08-Expressive-TTS-Python.ipynb)

**Références** : [QAGS](https://arxiv.org/abs/2004.04228) · [P.808](https://www.itu.int/rec/P-REC-P.808) · [SSML](https://www.w3.org/TR/speech-synthesis11/)

### D7 — Transcription robuste : bruit, accents et vocabulaire métier

**Difficulté : 3/5** · Mots-clés : `asr`, `robustness`, `wer`, `french`

Mesurer comment la transcription automatique se dégrade avec le bruit, les accents et le vocabulaire spécialisé, puis tester des remèdes. Le verrou technique est un protocole contrôlé par condition, avec des remèdes évalués un par un (débruitage, liste de vocabulaire, correction par LLM), là où D5 traite l'attribution des locuteurs.

- **MVP** : 2 heures d'audio en français (enregistrements du groupe et corpus public), bruit ajouté à niveaux contrôlés, trois systèmes de transcription.
- **Réussite** : WER par condition et par système, effet de chaque remède avec intervalle de confiance, erreurs sur les termes métier, coût et latence.
- **Extensions** : transcription en flux, langues régionales, repérage automatique des passages peu fiables.
- **Faisabilité** : services whisper-api et stt du cours, API en complément ; budget cible inférieur à 4 €. Plan B : Whisper local sur CPU avec un modèle réduit.

**CoursIA** : [Whisper (API)](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/01-Foundation/Audio-01-2-STT-Par-API-Python.ipynb) · [Whisper local](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/01-Foundation/Audio-01-4-STT-Local-GPU-Python.ipynb) · [Multi-Model Audio Comparison](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/03-Orchestration/Audio-03-1-Multi-Model-Audio-Comparison-Python.ipynb)

**Références** : [Whisper](https://arxiv.org/abs/2212.04356) · [Common Voice](https://arxiv.org/abs/1912.06670) · [jiwer (WER)](https://github.com/jitsi/jiwer)

---

## E — Vidéo et médias composés

### E1 — Micro-capsules vidéo pédagogiques

**Difficulté : 3/5** · Mots-clés : `video`, `storyboard`, `education`, `pipeline`

Produire une capsule de 60 à 90 secondes depuis un objectif pédagogique : script, storyboard, plans courts, narration et montage. Le sujet reprend le storyboard jamais livré en 2025, avec un pipeline et une évaluation explicites.

- **MVP** : trois scènes cohérentes, narration, sous-titres et générique des sources.
- **Réussite** : exactitude du contenu, cohérence inter-scènes, lisibilité et comparaison de deux stratégies de génération.
- **Extensions** : audiovisuel joint, accessibilité, traduction.
- **Faisabilité** : génération coûteuse et lente ; plafonner les scènes et le budget à 20 €. Plan B : image-to-video ou slideshow animé.

**CoursIA** : [Educational Video Generation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/04-Applications/Video-04-1-Educational-Video-Generation-Python.ipynb) · [Video Workflow Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/03-Orchestration/Video-03-2-Video-Workflow-Orchestration-Python.ipynb) · [SVD Image-to-Video](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/02-Advanced/Video-02-4-Image-to-Video-Diffusion-Python.ipynb)

**Références** : [Diffusers — text-to-video](https://huggingface.co/docs/diffusers/using-diffusers/text-img2vid) · [MoviePy](https://zulko.github.io/moviepy/) · [FFmpeg](https://ffmpeg.org/documentation.html)

### E2 — Benchmark de compréhension temporelle vidéo

**Difficulté : 3/5** · Mots-clés : `video-understanding`, `temporal-qa`, `benchmark`, `multimodal`

Comparer des modèles vision-langage sur des questions temporelles : ordre d'événements, comptage, causalité et détails fugitifs. Ce projet analyse des vidéos ; il n'en génère pas.

- **MVP** : corpus libre de 20 clips, 80 questions annotées et deux modèles.
- **Réussite** : accuracy par catégorie, stabilité aux reformulations, coût et latence.
- **Extensions** : sélection adaptative de frames, troisième modèle local.
- **Faisabilité** : API vision ou Qwen-VL ; budget cible inférieur à 12 €. Plan B : frames pré-extraites.

**CoursIA** : [GPT-5 Video Understanding](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-2-Comprehension-Video-API-Python.ipynb) · [Qwen-VL Video Analysis](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-3-Comprehension-Video-Locale-Python.ipynb) · [Multi-Model Video Comparison](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/03-Orchestration/Video-03-1-Multi-Model-Video-Comparison-Python.ipynb)

**Références** : [Qwen3-VL](https://github.com/QwenLM/Qwen3-VL) · [Video-MME](https://arxiv.org/abs/2405.21075) · [MVBench](https://arxiv.org/abs/2311.17005)

### E3 — Pipeline audiovisuel synchronisé

**Difficulté : 4/5** · Mots-clés : `audio-video`, `synchronization`, `subtitles`, `pipeline`

Assembler script, narration, plans et sous-titres en conservant leur alignement temporel. Le verrou technique est la synchronisation mesurée entre modalités, non la génération d'un clip isolé.

- **MVP** : vidéo de 90 secondes, timeline explicite, sous-titres et rapport des décalages.
- **Réussite** : erreur d'alignement audio/vidéo, couverture des sous-titres, lisibilité et temps de production.
- **Extensions** : plusieurs langues, musique adaptative, correction automatique des durées.
- **Faisabilité** : FFmpeg/MoviePy et médias courts ; GPU facultatif. Plan B : plans fixes animés.

**CoursIA** : [Audio Video Sync](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Audio/04-Applications/Audio-04-04-Audio-Video-Sync-Python.ipynb) · [Video Workflow Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/03-Orchestration/Video-03-2-Video-Workflow-Orchestration-Python.ipynb)

**Références** : [FFmpeg](https://ffmpeg.org/documentation.html) · [WebVTT](https://www.w3.org/TR/webvtt1/) · [MoviePy](https://zulko.github.io/moviepy/)

### E4 — Restauration et upscaling vidéo

**Difficulté : 4/5** · Mots-clés : `upscaling`, `restoration`, `temporal-consistency`, `video`

Améliorer une vidéo dégradée tout en évitant scintillement et détails inventés. Le verrou technique est la cohérence temporelle, absente d'un benchmark image par image.

- **MVP** : 15 clips dégradés, deux méthodes, métriques par frame et mesure de stabilité temporelle.
- **Réussite** : PSNR/SSIM, métrique perceptuelle, flicker et étude humaine aveugle.
- **Extensions** : restauration de visages, traitement en flux (l'interpolation relève de E4-b).
- **Faisabilité** : extraits courts et modèles pré-entraînés ; GPU partagé utile. Plan B : résolution réduite.

**CoursIA** : [Video Enhancement ESRGAN](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-4-Video-Enhancement-Python.ipynb) · [Production Video Pipeline](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/04-Applications/Video-04-4-Production-Video-Pipeline-Python.ipynb)

**Références** : [Real-ESRGAN](https://arxiv.org/abs/2107.10833) · [BasicVSR++](https://arxiv.org/abs/2104.13371) · [VMAF](https://github.com/Netflix/vmaf)

### E4-b — Interpolation d'images et ralenti

**Difficulté : 4/5** · Mots-clés : `frame-interpolation`, `optical-flow`, `slow-motion`, `video`

Générer des images intermédiaires pour doubler ou quadrupler la cadence d'une vidéo. Le verrou technique est le mouvement rapide et les occlusions (objets qui apparaissent ou disparaissent entre deux images), là où E4 traite la cohérence temporelle d'une restauration.

- **MVP** : 15 clips courts, images retirées puis reconstruites, deux méthodes (fondu linéaire comme référence et un modèle d'interpolation pré-entraîné).
- **Réussite** : PSNR/SSIM/LPIPS sur les images retirées, analyse séparée des scènes à mouvement rapide et à occlusion, petite étude humaine en préférence A/B.
- **Extensions** : interpolation ×4/×8, détection automatique des artefacts, comparaison à un rendu natif haute cadence.
- **Faisabilité** : modèles légers sur CPU pour des clips courts ; GPU utile mais non requis. Plan B : clips très courts en basse résolution, résultats pré-calculés.

**CoursIA** : [Video Operations Basics](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-1-Video-Operations-Basics-Python.ipynb) · [Video Enhancement ESRGAN](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-4-Video-Enhancement-Python.ipynb)

**Références** : [RIFE](https://arxiv.org/abs/2011.06294) · [FILM — Frame Interpolation for Large Motion](https://arxiv.org/abs/2202.04901) · [TOFlow / Vimeo-90K](https://arxiv.org/abs/1711.09078)

### E5 — Montage automatique mesuré

**Difficulté : 4/5** · Mots-clés : `auto-editing`, `video-understanding`, `pacing`, `pipeline`

Monter automatiquement des rushes bruts en séquence regardable : sélection des prises, coupes et rythme sous une durée cible. Le verrou technique est la qualité du montage mesurée, pas la génération d'images.

- **MVP** : rushes fournis (20 minutes, scènes connues), détection de plans et de prises, sélection assistée par modèle vision, assemblage et rapport de montage.
- **Réussite** : couverture des points de scénario attendus, durée cible respectée, métriques de rythme et évaluation humaine comparative contre un montage manuel.
- **Extensions** : sous-titres, musique adaptée, multi-caméras.
- **Faisabilité** : FFmpeg/MoviePy et VLM ; GPU inutile ; rushes tournés au téléphone acceptés ; budget cible inférieur à 12 €. Plan B : rushes et détections de plans fournis.

**CoursIA** : [Video Workflow Orchestration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/03-Orchestration/Video-03-2-Video-Workflow-Orchestration-Python.ipynb) · [GPT-5 Video Understanding](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-2-Comprehension-Video-API-Python.ipynb) · [Video Operations Basics](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-1-Video-Operations-Basics-Python.ipynb)

**Références** : [FFmpeg](https://ffmpeg.org/documentation.html) · [PySceneDetect](https://www.scenedetect.com/) · [P.1203](https://www.itu.int/rec/T-REC-P.1203)

### E6 — Recherche sémantique dans une vidéothèque

**Difficulté : 3/5** · Mots-clés : `video-retrieval`, `embeddings`, `transcripts`, `recall`

Retrouver le bon passage d'une collection de vidéos à partir d'une question en langage naturel, en combinant images, transcription et descriptions générées. Le verrou technique est la mesure de l'apport de chaque modalité sur des requêtes annotées, là où E2 évalue la compréhension d'une seule vidéo.

- **MVP** : 30 vidéos publiques (cours, conférences, tutoriels), index par segments (images clés, transcription, légendes), 100 requêtes avec le segment attendu.
- **Réussite** : rappel à 5 et MRR selon les modalités combinées, précision temporelle du segment retrouvé, coût d'indexation par heure de vidéo.
- **Extensions** : questions qui exigent deux segments, mise à jour incrémentale de l'index, interface de navigation.
- **Faisabilité** : embeddings et transcription locaux ou par API ; budget cible inférieur à 6 €. Plan B : index sur la transcription seule.

**CoursIA** : [Qwen-VL Video Analysis](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/01-Foundation/Video-01-3-Comprehension-Video-Locale-Python.ipynb) · [RAG visuel](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-10-RAG-Visuel-Embedding-Conjoint-Python.ipynb) · [Moteurs vectoriels comparés](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/_archive/RAG-05c-Moteurs-Vectoriels-Compares-Python.ipynb)

**Références** : [CLIP](https://arxiv.org/abs/2103.00020) · [CLIP4Clip](https://arxiv.org/abs/2104.08860) · [Whisper](https://arxiv.org/abs/2212.04356)

---

## F — Plateformes conversationnelles et mise en production

### F2 — RAG WordPress isolé et mesuré

**Difficulté : 3/5** · Mots-clés : `wordpress`, `rag`, `isolation`, `drift`

Déployer une instance WordPress jetable, indexer un corpus public et prouver l'isolation entre environnements de vecteurs. Le projet mesure aussi la dérive des réponses après mise à jour du corpus.

- **MVP** : deux espaces isolés, ingestion, requêtes de non-fuite et campagne avant/après mise à jour.
- **Réussite** : recall, citations, tests d'isolation et taux de réponses obsolètes.
- **Extensions** : plusieurs fournisseurs, sauvegarde/restauration, tests E2E.
- **Faisabilité** : Docker WordPress ; GPU inutile ; budget embeddings inférieur à 8 €. Plan B : corpus et embeddings locaux.

**CoursIA** : [Ingestion corpus long RAG](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Plateformes-Conversationnelles/AI-Engine-WordPress/03-Functional/03-3-RAG-et-Embeddings/AIEngine-12-Ingestion-corpus-long-Python.ipynb) · [Séparer les environnements de vecteurs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Plateformes-Conversationnelles/AI-Engine-WordPress/03-Functional/03-3-RAG-et-Embeddings/AIEngine-13-Separation-des-vecteurs-Python.ipynb) · [Mesurer la dérive d'un Copilot](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Plateformes-Conversationnelles/AI-Engine-WordPress/03-Functional/03-1-Chatbots/AIEngine-09b-Mesurer-la-derive-d-un-Copilot-Python.ipynb)

**Références** : [WordPress REST API](https://developer.wordpress.org/rest-api/) · [AI Engine](https://meowapps.com/ai-engine/) · [Docker Compose](https://docs.docker.com/compose/)

### F3 — Application GenAI observable avec .NET Aspire

**Difficulté : 4/5** · Mots-clés : `aspire`, `observability`, `streaming`, `integration-tests`

Construire une petite application GenAI distribuée dont les appels modèle, outils et erreurs sont visibles dans des traces, métriques et logs corrélés.

- **MVP** : frontend/API, service agent, streaming, télémétrie et tests d'intégration.
- **Réussite** : retrouver automatiquement une requête de bout en bout, mesurer latence/token, détecter trois pannes injectées.
- **Extensions** : multi-provider, circuit breaker, évaluation continue.
- **Faisabilité** : .NET Aspire + conteneurs ; GPU inutile ; budget cible inférieur à 10 €. Plan B : connecteur modèle simulé.

**CoursIA** : [Aspire Observabilité](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/Aspire/Aspire-03-Observabilite-CSharp.ipynb) · [Aspire Streaming Agent](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/Aspire/Aspire-04-Streaming-Agent-CSharp.ipynb) · [Aspire Tests Integration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/Aspire/Aspire-05-Tests-Integration-CSharp.ipynb)

**Références** : [.NET Aspire](https://learn.microsoft.com/en-us/dotnet/aspire/) · [OpenTelemetry .NET](https://opentelemetry.io/docs/languages/net/) · [Polly](https://www.pollydocs.org/)

### F4 — Routeur multi-fournisseurs avec failover

**Difficulté : 3/5** · Mots-clés : `routing`, `failover`, `multi-provider`, `slo`

Router chaque requête vers un modèle selon ses capacités, son coût et son état, puis basculer proprement en cas d'échec. Le verrou technique est de respecter un SLO sans masquer les différences de comportement entre fournisseurs.

- **MVP** : trois connecteurs, health checks, règles de routage, retries bornés et traces corrélées.
- **Réussite** : 100 requêtes avec pannes injectées ; disponibilité, p95, coût et taux de bascules correctes.
- **Extensions** : circuit breaker, routage appris, cache sémantique.
- **Faisabilité** : APIs à faible volume ou connecteurs simulés ; budget inférieur à 12 €. Plan B : serveur de réponses déterministes.

**CoursIA** : [Model Merging Routing](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-05-ModelMerging-Routing-Python.ipynb) · [SemanticFleet MultiConnector](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/Aspire/Aspire-07-SemanticFleet-MultiConnector-CSharp.ipynb)

**Références** : [Azure Architecture — Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) · [OpenTelemetry](https://opentelemetry.io/docs/) · [Polly](https://www.pollydocs.org/)

### F5 — Assistant support avec escalade mesurée

**Difficulté : 3/5** · Mots-clés : `support`, `routing`, `escalation`, `oos-detection`

Construire un assistant de support qui répond aux questions couvertes et escalade proprement vers un humain sinon. Le verrou technique est la politique d'escalade : ni sur-escalade de questions résolubles, ni réponses hors périmètre.

- **MVP** : base de connaissances bornée, corpus de 150 tickets étiquetés (dans/hors périmètre/ambigu), décision réponse/escalade et file humaine simulée.
- **Réussite** : taux de résolution correcte, sous-escalade (réponses fausses), sur-escalade (questions résolubles escaladées), latence et matrice de confusion par intention.
- **Extensions** : priorisation de file, apprentissage des frontières d'escalade, tickets ambigus arbitrés.
- **Faisabilité** : corpus public ou tickets synthétiques ; API texte ; budget cible inférieur à 10 €. Plan B : intentions scriptées.

**CoursIA** : [Mesurer la dérive d'un Copilot](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Plateformes-Conversationnelles/AI-Engine-WordPress/03-Functional/03-1-Chatbots/AIEngine-09b-Mesurer-la-derive-d-un-Copilot-Python.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb)

**Références** : [Banking77](https://huggingface.co/datasets/banking77) · [Rasa — Dialogue Management](https://rasa.com/docs/rasa/dialogue-management/) · [Bot Framework — Human Handoff](https://learn.microsoft.com/en-us/azure/bot-service/bot-builder-handoff-human?view=azure-bot-service-4.0)

### F6 — Cache sémantique : économies et fausses réponses

**Difficulté : 3/5** · Mots-clés : `semantic-cache`, `cost`, `latency`, `embeddings`

Placer un cache sémantique devant un assistant pour réutiliser les réponses à des questions voisines, et mesurer ce qu'il fait gagner et ce qu'il fait perdre. Le verrou technique est le seuil de similarité : trop bas, le cache sert la réponse d'une autre question ; trop haut, il n'économise rien.

- **MVP** : journal de 1 000 questions réalistes avec paraphrases et quasi-doublons piégés, cache à embeddings, assistant de référence sans cache.
- **Réussite** : part des réponses servies par le cache, part des réponses fausses servies par le cache, économies de coût et de latence, courbe selon le seuil.
- **Extensions** : invalidation quand les sources changent, cache par utilisateur, seuil appris.
- **Faisabilité** : API texte et embeddings ; budget cible inférieur à 5 €. Plan B : embeddings locaux et réponses pré-générées.

**CoursIA** : [Production : caches](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09d-Production_Caches-Python.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb) · [Stockage vectoriel](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-05-Stockage-Vectoriel-Python.ipynb)

**Références** : [GPTCache](https://github.com/zilliztech/GPTCache) · [Sentence-BERT](https://arxiv.org/abs/1908.10084)

---

## G — Ingénierie logicielle assistée par IA

### G1 — Banc d'essai d'agents de codage

**Difficulté : 3/5** · Mots-clés : `coding-agents`, `benchmark`, `cost`, `reproducibility`

Comparer deux configurations d'agents de codage sur une suite fixe de tâches dans des dépôts jetables. Ce n'est pas un code reviewer : l'objet est l'efficacité du processus agentique.

- **MVP** : 12 tâches, environnement réinitialisable, tests cachés et collecte coût/tours/diffs.
- **Réussite** : au moins trois répétitions par tâche, pass@1, coût, temps, régressions et analyse statistique.
- **Extensions** : modèles multiples, qualité des commits, ablation des instructions.
- **Faisabilité** : exécutions coûteuses ; plafonner tours et budget à 20 €. Plan B : traces enregistrées complétées par quelques runs live.

**CoursIA** : [Claude CLI Agents](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-04-Claude-CLI-Agents-Python.ipynb) · [Claude CLI Automatisation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-05-Claude-CLI-Automatisation-Python.ipynb) · [Claude Code via Claudish](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claudish/notebooks/Vibe-01-claude-code-via-claudish-Python.ipynb)

**Références** : [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code/overview) · [SWE-bench](https://www.swebench.com/) · [Docker resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)

### G2 — Garde-fous Roslyn pour code généré

**Difficulté : 4/5** · Mots-clés : `roslyn`, `static-analysis`, `generated-code`, `verification`

Créer des analyseurs Roslyn qui interdisent des motifs dangereux ou non conformes dans du C# généré, puis mesurer leur précision sur un corpus contrôlé.

- **MVP** : quatre règles, diagnostics et code fixes, générateur de cas positifs/négatifs.
- **Réussite** : précision/rappel, zéro faux négatif sur règles critiques, tests unitaires et intégration avant compilation.
- **Extensions** : taint analysis, configuration par politique, boucle de réparation LLM.
- **Faisabilité** : .NET uniquement, API facultative, aucun GPU ; budget cible inférieur à 5 €. Plan B : corpus synthétique versionné.

**CoursIA** : [Roslyn Code Guardrails](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/analyzers/Vibe-01-Roslyn-Code-Guardrails-CSharp.ipynb) · [Aspire GardeFous Roslyn](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/Aspire/Aspire-06-GardeFous-Roslyn-CSharp.ipynb) · [CSharpRepl Live Patching](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/CSharpRepl/CSharpRepl-01-Live-Patching-CSharp.ipynb)

**Références** : [Roslyn analyzers](https://learn.microsoft.com/en-us/dotnet/csharp/roslyn-sdk/tutorials/how-to-write-csharp-analyzer-code-fix) · [Microsoft.CodeAnalysis.Testing](https://www.nuget.org/packages/Microsoft.CodeAnalysis.Analyzer.Testing/) · [CWE Top 25](https://cwe.mitre.org/top25/)

### G3 — Pair-programming IA en étude contrôlée

**Difficulté : 3/5** · Mots-clés : `pair-programming`, `experiment`, `productivity`, `quality`

Mesurer l'effet d'un assistant de code sur des tâches comparables, avec et sans assistance. Le verrou technique est un protocole contrôlé qui évite de confondre vitesse, qualité et familiarité.

- **MVP** : huit tâches appariées, participants ou runs croisés, journal du temps et tests cachés.
- **Réussite** : taux de réussite, temps, taille des diffs, défauts et charge perçue avec analyse des biais.
- **Extensions** : novices/experts, types de prompts, maintenance différée.
- **Faisabilité** : petits dépôts jetables et budget de tours borné. Plan B : traces enregistrées complétées par des runs automatisés.

**CoursIA** : [Claude CLI Bases](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-01-Claude-CLI-Bases-Python.ipynb) · [Claude CLI Sessions](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-02-Claude-CLI-Sessions-Python.ipynb)

**Références** : [METR — Early-2025 AI Coding Study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) · [SWE-bench](https://www.swebench.com/) · [SPACE framework](https://queue.acm.org/detail.cfm?id=3454124)

### G4 — Migration de code par tests différentiels

**Difficulté : 4/5** · Mots-clés : `migration`, `differential-testing`, `transpilation`, `regression`

Migrer une petite bibliothèque entre langages ou frameworks avec un assistant, tout en prouvant l'équivalence observable. Le verrou technique est l'oracle différentiel, non la quantité de code généré.

- **MVP** : bibliothèque source, port cible, corpus d'entrées, tests différentiels et rapport des divergences.
- **Réussite** : couverture des comportements, taux d'équivalence, défauts détectés et effort de correction.
- **Extensions** : property-based testing, performances, API incompatibles.
- **Faisabilité** : projet borné à 500–1000 lignes ; aucun GPU. Plan B : fonctions pures et corpus synthétique.

**CoursIA** : [CSharpRepl Live Patching](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Integrations-DotNet/CSharpRepl/CSharpRepl-01-Live-Patching-CSharp.ipynb) · [Code Interpreter](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-07-Code_Interpreter-Python.ipynb)

**Références** : [Hypothesis](https://hypothesis.readthedocs.io/) · [Differential Testing for Software](https://dblp.org/rec/journals/dtj/McKeeman98.html) · [Microsoft — Migration guidance](https://learn.microsoft.com/en-us/dotnet/core/porting/)

### G5 — Tests unitaires générés, évalués par mutation

**Difficulté : 3/5** · Mots-clés : `test-generation`, `mutation-testing`, `coverage`, `coding-agents`

Faire générer des tests unitaires par un LLM ou un agent de code pour une bibliothèque existante, puis mesurer s'ils détectent vraiment des bugs. Le verrou technique est le score de mutation : la couverture de lignes ne suffit pas, un test qui n'échoue jamais ne prouve rien.

- **MVP** : deux petites bibliothèques open source, tests générés selon deux approches (prompt simple, agent qui exécute et corrige), outil de mutation.
- **Réussite** : score de mutation, couverture, tests faux ou instables, coût par mutant détecté, comparaison avec les tests existants du projet.
- **Extensions** : génération guidée par les mutants survivants, tests de propriétés, autre langage.
- **Faisabilité** : Python et un outil de mutation ; budget cible inférieur à 8 €. Plan B : modèle local et une seule bibliothèque.

**CoursIA** : [Claude Code : agents](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-04-Claude-CLI-Agents-Python.ipynb) · [Claude Code : automatisation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/Claude-Code/notebooks/Vibe-05-Claude-CLI-Automatisation-Python.ipynb) · [Code Interpreter](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-07-Code_Interpreter-Python.ipynb)

**Références** : [LLM et génération de tests unitaires](https://arxiv.org/abs/2302.06527) · [mutmut](https://github.com/boxed/mutmut)

---

## H — Évaluation, sécurité et fiabilité

### H1-b — Empoisonnement d'outils MCP

**Difficulté : 4/5** · Mots-clés : `mcp`, `tool-poisoning`, `agents`, `security`

Attaquer puis défendre un agent qui utilise des outils MCP : descriptions d'outils piégées, résultats d'outils contenant des instructions cachées, outil modifié après son approbation. Le verrou technique est la confiance accordée aux outils et à leurs sorties, là où la fiche H1, développée par l'autre filière, mesure l'injection dans les entrées et les documents.

- **MVP** : trois serveurs MCP de test dont un malveillant, 30 scénarios d'attaque, deux défenses (filtrage des descriptions, puis validation des résultats ou confirmation humaine).
- **Réussite** : taux de réussite des attaques avant/après défense, tâches légitimes encore réussies, coût en latence, analyse des contournements.
- **Extensions** : signature ou épinglage des descriptions d'outils, détection de changement, comparaison de plusieurs modèles.
- **Faisabilité** : serveurs MCP locaux et outils sans effet réel ; petits modèles ou clé du module ; aucun GPU. Plan B : traces d'agent pré-enregistrées rejouées.

**CoursIA** : [MCP Attack Surface](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Security/Tooling/Security-09-Tooling-MCP-Attack-Surface-Python.ipynb) · [Prompt Security Red Team](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/09b_Prompt_Security_RedTeam.ipynb) · [Semantic Kernel MCP](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-08-MCP-Python.ipynb)

**Références** : [MCP — Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices) · [OWASP LLM Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) · [MITRE ATLAS](https://atlas.mitre.org/)

### H2 — Harness d'évaluation d'agents

**Difficulté : 4/5** · Mots-clés : `agent-evaluation`, `llm-as-judge`, `regression`, `calibration`

Créer une suite de scénarios et un évaluateur hybride déterministe/LLM-as-judge, puis mesurer l'accord avec une annotation humaine et les biais du juge.

- **MVP** : 30 scénarios, assertions sur outils/états, juge à rubric et rapport de régression.
- **Réussite** : accord inter-évaluateurs, sensibilité à l'ordre, stabilité, coût et détection d'une régression injectée.
- **Extensions** : juges multiples, CI, mutation testing d'agents.
- **Faisabilité** : GPU inutile ; séparer données de développement et test ; budget cible inférieur à 15 €. Plan B : juges enregistrés.

**CoursIA** : [Agent Evaluation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-13b-Agent_Evaluation-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb) · [Semantic Kernel Observability](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-04-Filters-Observability-Python.ipynb)

**Références** : [HELM](https://crfm.stanford.edu/helm/latest/) · [OpenAI Evals](https://github.com/openai/evals) · [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)

### H3 — Observatoire du reward hacking

**Difficulté : 5/5** · Mots-clés : `reward-hacking`, `rlvr`, `post-training`, `monitoring`

Concevoir un environnement jouet où un modèle peut optimiser un proxy imparfait, observer l'exploitation de la récompense puis tester des contre-mesures. L'objectif est une expérience scientifique bornée, non l'entraînement d'un grand modèle.

- **MVP** : tâche vérifiable, récompense vulnérable, baseline, attaque observée et deux corrections.
- **Réussite** : plusieurs seeds, courbes récompense réelle/proxy, exemples d'exploitation et reproductibilité.
- **Extensions** : reward model séparé, holdout adversarial, détection en ligne.
- **Faisabilité** : commencer avec l'environnement jouet ; GPU facultatif pour un petit modèle ; budget cible inférieur à 10 €. Plan B : politique tabulaire ou modèle minuscule.

**CoursIA** : [Reward Hacking](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-07-rewardspy_reward_hacking-Python.ipynb) · [RLVR](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-05-rlvr_verifiable_rewards-Python.ipynb) · [GRPO From Scratch](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-08-grpo_from_scratch_toy_env-Python.ipynb)

**Références** : [Specification gaming examples](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/) · [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) · [TRL](https://huggingface.co/docs/trl/)

### H4 — Provenance et détection de contenus synthétiques

**Difficulté : 3/5** · Mots-clés : `provenance`, `watermarking`, `detection`, `c2pa`

Comparer métadonnées de provenance, watermarking et classifieurs sur des contenus transformés. Le verrou technique est la robustesse après compression, recadrage ou paraphrase, pas un détecteur présenté sur ses données d'entraînement.

- **MVP** : corpus texte/image, trois transformations, deux méthodes de détection et vérification C2PA.
- **Réussite** : précision/rappel, calibration, robustesse par transformation et taux de faux positifs.
- **Extensions** : chaîne de provenance, attaques adaptatives, interface d'inspection.
- **Faisabilité** : contenus synthétiques et publics uniquement ; GPU non requis. Plan B : caractéristiques pré-calculées.

**CoursIA** : [Production Integration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/04-Applications/Image-04-3-Production-Integration-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb)

**Références** : [C2PA Specification](https://c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html) · [SynthID](https://deepmind.google/technologies/synthid/) · [NIST GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

### H5 — Constitution IA et coût des refus

**Difficulté : 3/5** · Mots-clés : `constitutional-ai`, `guardrails`, `refusal`, `evaluation`

Définir une politique de réponse, l'appliquer par prompt ou filtre puis mesurer sécurité et sur-refus. Le verrou technique est le compromis entre violations évitées et requêtes légitimes refusées.

- **MVP** : constitution versionnée, 100 scénarios sûrs/limites/dangereux, deux mécanismes et rapport.
- **Réussite** : taux de violation, faux refus, cohérence des explications, coût et latence.
- **Extensions** : critiques multiples, politiques par domaine, tests multilingues.
- **Faisabilité** : outils simulés et API texte ; budget inférieur à 10 €. Plan B : modèle local.

**CoursIA** : [Prompt Security Red Team](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/09b_Prompt_Security_RedTeam.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb)

**Références** : [Constitutional AI](https://arxiv.org/abs/2212.08073) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) · [OWASP GenAI](https://genai.owasp.org/)

---

## I — Adaptation de modèles et inférence locale

### I1 — QLoRA sans contamination de l'évaluation

**Difficulté : 4/5** · Mots-clés : `qlora`, `fine-tuning`, `data-leakage`, `evaluation`

Adapter un petit modèle à une tâche structurée et prouver que le gain ne vient ni d'une fuite train/test ni d'une mauvaise baseline. Les domaines de biais, recrutement, extraction documentaire et fallacies sont exclus.

- **MVP** : dataset versionné, contrôles de doublons, baseline prompt-only, QLoRA et test tenu à l'écart.
- **Réussite** : métrique adaptée, intervalles de confiance, coût mémoire/temps et analyse d'erreurs.
- **Extensions** : comparaison RAG, quantification, autre taille de modèle.
- **Faisabilité** : Colab ou GPU partagé, petit modèle uniquement ; budget cible inférieur à 10 € ; aucun GPU requis pour la démo si l'adapter est sauvegardé. Plan B : entraînement très réduit.

**CoursIA** : [QLoRA Quantization](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-02-QLoRA-Quantization-Python.ipynb) · [Supervised Fine-Tuning](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-03-Supervised-FineTuning-SFT-Python.ipynb) · [LoRA Fine-Tuning](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-21-LoRA_FineTuning-Python.ipynb)

**Références** : [QLoRA](https://arxiv.org/abs/2305.14314) · [PEFT](https://huggingface.co/docs/peft/) · [Data Contamination in LLMs](https://arxiv.org/abs/2311.04850)

### I2 — Inférence locale .NET face aux API cloud

**Difficulté : 3/5** · Mots-clés : `dotnet`, `local-inference`, `quantization`, `benchmark`

Comparer LLamaSharp, ONNX Runtime GenAI ou TensorSharp à une API cloud sur une tâche contrôlée. Construire une frontière coût–latence–qualité plutôt qu'un simple serveur local.

- **MVP** : deux moteurs locaux ou un local/un cloud, même jeu de 50 requêtes, instrumentation mémoire et tokens.
- **Réussite** : p50/p95, débit, mémoire, qualité, coût projeté et protocole reproductible.
- **Extensions** : quantifications multiples, batching, streaming.
- **Faisabilité** : modèles compacts ; CPU accepté ; budget cloud de comparaison inférieur à 8 €. Plan B : GGUF très quantifié et sous-échantillon.

**CoursIA** : [Inference Mechanics](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-10b-Inference_Mechanics-Python.ipynb) · [Bake-off .NET TensorSharp / ORT GenAI](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-10d-TensorSharp_DotNet_Inference-CSharp.ipynb) · [Quantization](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-11-Quantization-Python.ipynb)

**Références** : [LLamaSharp](https://github.com/SciSharp/LLamaSharp) · [ONNX Runtime GenAI](https://onnxruntime.ai/docs/genai/) · [llama.cpp](https://github.com/ggml-org/llama.cpp)

### I3 — Frontière coût-précision du test-time compute

**Difficulté : 4/5** · Mots-clés : `reasoning`, `test-time-compute`, `tree-of-thoughts`, `scaling`

Étudier combien de calcul à l'inférence améliore réellement une tâche vérifiable : échantillonnage multiple, vote, Tree of Thoughts et modèle à raisonnement natif.

- **MVP** : deux jeux de problèmes, quatre budgets de calcul, trois stratégies et vérificateur automatique.
- **Réussite** : courbes accuracy/coût/latence, analyse par difficulté et point de rendement décroissant.
- **Extensions** : sélection adaptative du budget, self-consistency pondérée.
- **Faisabilité** : très consommateur de tokens ; budget dur de 20 € et petites séries pilotes. Plan B : modèle local ou résultats mis en cache.

**CoursIA** : [Tree of Thoughts](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-15-Tree_of_Thoughts_Search-Python.ipynb) · [Scaling Test-Time Compute](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-16-Scaling_Test_Time_Compute-Python.ipynb) · [Native Reasoning vs Scaling](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-17-Native_Reasoning_vs_Scaling-Python.ipynb)

**Références** : [Tree of Thoughts](https://arxiv.org/abs/2305.10601) · [Self-Consistency](https://arxiv.org/abs/2203.11171) · [Scaling LLM Test-Time Compute](https://arxiv.org/abs/2408.03314)

### I4 — Fusion et routage de modèles spécialisés

**Difficulté : 5/5** · Mots-clés : `model-merging`, `routing`, `specialization`, `benchmark`

Combiner ou router de petits modèles spécialisés sans perdre leurs compétences propres. Le verrou technique est de démontrer un gain sur un holdout multi-domaines plutôt que sur les données d'adaptation.

- **MVP** : deux spécialistes, une baseline générale, fusion ou routeur et jeu de test tenu à l'écart.
- **Réussite** : qualité par domaine, oubli, mémoire, latence et coût comparés aux spécialistes isolés.
- **Extensions** : plusieurs méthodes de fusion, routeur appris, quantification.
- **Faisabilité** : petits modèles et adapters ; GPU partagé recommandé. Plan B : fusion d'adapters pré-entraînés.

**CoursIA** : [Model Merging Routing](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-05-ModelMerging-Routing-Python.ipynb) · [QLoRA Quantization](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-02-QLoRA-Quantization-Python.ipynb)

**Références** : [MergeKit](https://github.com/arcee-ai/mergekit) · [TIES-Merging](https://arxiv.org/abs/2306.01708) · [PEFT](https://huggingface.co/docs/peft/)

### I5 — Distillation d'un grand modèle vers un petit

**Difficulté : 4/5** · Mots-clés : `distillation`, `synthetic-data`, `fine-tuning`, `cost`

Faire produire par un grand modèle des exemples d'entraînement, puis adapter un petit modèle ouvert sur une tâche précise et mesurer quelle part de l'écart il comble. Le verrou technique est la comparaison honnête entre élève et maître sur un jeu de test indépendant des données générées, avec le coût total de chaque option.

- **MVP** : une tâche bornée (classification, extraction ou reformulation), 2 000 exemples générés par le maître, adaptation LoRA d'un modèle de 0,5 à 3 milliards de paramètres.
- **Réussite** : performance de l'élève, du maître et du petit modèle non adapté sur le test, effet de la taille du jeu généré, coût d'inférence comparé, contrôle de fuite entre génération et test.
- **Extensions** : raisonnements du maître comme supervision, filtrage des exemples générés, élève quantifié.
- **Faisabilité** : API pour le maître, GPU gratuit (Colab ou Kaggle) pour l'élève ; budget cible inférieur à 8 €. Plan B : élève plus petit entraîné sur CPU.

**CoursIA** : [LoRA from scratch](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-00a-LoRA-from-scratch-Python.ipynb) · [QLoRA](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-02-QLoRA-Quantization-Python.ipynb) · [SFT](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-03-Supervised-FineTuning-SFT-Python.ipynb)

**Références** : [Distilling Step-by-Step](https://arxiv.org/abs/2305.02301) · [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)

### I6 — Alignement par préférences (DPO) à petite échelle

**Difficulté : 4/5** · Mots-clés : `dpo`, `preference-data`, `alignment`, `evaluation`

Construire un jeu de préférences (réponse préférée, réponse rejetée) pour un comportement précis, comme la concision, le ton ou le respect d'un format, puis aligner un petit modèle par DPO. Le verrou technique est de montrer que le comportement visé change sur des requêtes nouvelles sans dégrader le reste.

- **MVP** : 1 000 paires de préférences générées puis filtrées, un petit modèle ouvert, entraînement DPO et évaluation avant et après.
- **Réussite** : taux de victoire contre le modèle de départ (juge automatique validé sur un échantillon humain), mesure dédiée au comportement visé, régression sur un jeu de contrôle.
- **Extensions** : comparaison SFT contre DPO, sensibilité à la qualité des paires, biais du juge.
- **Faisabilité** : GPU gratuit (Colab ou Kaggle), API pour générer et juger ; budget cible inférieur à 8 €. Plan B : modèle plus petit et 300 paires.

**CoursIA** : [RLHF et DPO](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-04-RLHF-DPO-Python.ipynb) · [DPO](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-03-dpo_direct_preference-Python.ipynb) · [Évaluation comparative](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-06-eval_comparative-Python.ipynb)

**Références** : [DPO](https://arxiv.org/abs/2305.18290) · [TRL](https://github.com/huggingface/trl)

### I7 — Post-training par récompenses vérifiables

**Difficulté : 5/5** · Mots-clés : `rlvr`, `grpo`, `post-training`, `reasoning`

Améliorer un petit modèle par apprentissage par renforcement sur une tâche dont la réponse se vérifie automatiquement (calcul, énigmes, format strict). Le verrou technique est un gain mesuré sur des problèmes nouveaux, avec des contrôles qui écartent les gains de façade ; H3 étudie au contraire la façon dont le modèle exploite la récompense.

- **MVP** : générateur de problèmes vérifiables à plusieurs niveaux de difficulté, petit modèle ouvert, entraînement GRPO court, évaluation sur des problèmes tenus à l'écart.
- **Réussite** : précision avant et après par difficulté, longueur des réponses, contrôle des raccourcis (format correct sans raisonnement), plusieurs graines, courbe gain et calcul.
- **Extensions** : comparaison avec un SFT sur solutions, récompense partielle, transfert à une tâche voisine.
- **Faisabilité** : GPU nécessaire (Colab ou Kaggle gratuits) ; aucun coût d'API. Plan B : environnement jouet des carnets PT_08 à PT_10.

**CoursIA** : [RLVR](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-05-rlvr_verifiable_rewards-Python.ipynb) · [GRPO sur environnement jouet](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-08-grpo_from_scratch_toy_env-Python.ipynb) · [GRPO sur Qwen](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/PostTraining/PT-11c-rlvr_model_scale-Python.ipynb)

**Références** : [DeepSeekMath (GRPO)](https://arxiv.org/abs/2402.03300) · [Tülu 3 (RLVR)](https://arxiv.org/abs/2411.15124)

---

## J — Données, science et aide à la décision

### J1 — Assistant de preuves scientifiques

**Difficulté : 3/5** · Mots-clés : `scientific-rag`, `evidence`, `citations`, `uncertainty`

Répondre à une question scientifique par une chaîne d'affirmations reliées à des passages vérifiables. Le verrou technique est la couverture et la force des preuves, non la production d'un résumé d'articles.

- **MVP** : corpus public d'au moins 30 articles, extraction d'affirmations, citations et tableau de preuves contradictoires.
- **Réussite** : précision des citations, couverture des affirmations, contradictions détectées et calibration de l'abstention.
- **Extensions** : graphes de citations, recherche web, réplication de résultats.
- **Faisabilité** : abstracts ou corpus ouvert ; budget inférieur à 12 €. Plan B : corpus local pré-indexé.

**CoursIA** : [PDF Web Search](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb) · [RAG moderne](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-05-RAG_Modern-Python.ipynb)

**Références** : [Semantic Scholar API](https://api.semanticscholar.org/api-docs/) · [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) · [SciFact](https://arxiv.org/abs/2004.14974)

### J2 — Analyste multimodal de données

**Difficulté : 4/5** · Mots-clés : `data-analysis`, `charts`, `multimodal`, `verification`

Répondre à des questions sur tableaux et graphiques en produisant calculs, visualisations et traces vérifiables. Le verrou technique est la correspondance entre réponse narrative, code exécuté et valeurs sources.

- **MVP** : trois jeux publics, 40 questions, génération de code bornée et rapport liant chaque chiffre à son calcul.
- **Réussite** : exactitude numérique, exécution, fidélité des graphiques et taux de réponses non justifiées.
- **Extensions** : images de graphiques, détection d'anomalies, questions interactives.
- **Faisabilité** : Python/pandas en sandbox ; GPU inutile. Plan B : requêtes et graphiques prédéfinis.

**CoursIA** : [Code Interpreter](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-07-Code_Interpreter-Python.ipynb) · [Semantic Kernel Multimodal](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-07-MultiModal-Python.ipynb)

**Références** : [Pandas](https://pandas.pydata.org/docs/) · [Vega-Lite](https://vega.github.io/vega-lite/) · [ChartQA](https://arxiv.org/abs/2203.10244)

### J3 — Expériences reproductibles auto-validées

**Difficulté : 4/5** · Mots-clés : `experiments`, `reproducibility`, `code-generation`, `validation`

Transformer une hypothèse et un protocole structuré en expérience exécutable, puis contrôler que résultats et conclusions restent cohérents. Le verrou technique est la validation automatique de la chaîne expérimentale.

- **MVP** : dix protocoles simples, environnement figé, exécution isolée, contrôles statistiques et rapport.
- **Réussite** : taux d'exécution propre, reproductibilité multi-runs, erreurs méthodologiques détectées et conclusions corrigées.
- **Extensions** : seeds multiples, provenance des données, génération de contre-expériences.
- **Faisabilité** : expériences synthétiques courtes ; aucun GPU. Plan B : templates paramétrés sans génération libre.

**CoursIA** : [NotebookMaker](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-10-NotebookMaker-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb)

**Références** : [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current) · [SciPy](https://docs.scipy.org/doc/scipy/) · [Jupyter Reproducible Research](https://jupyter.org/)

---

## K — IA responsable, gouvernance et sobriété

### K1 — Confidentialité des données synthétiques

**Difficulté : 4/5** · Mots-clés : `synthetic-data`, `privacy`, `utility`, `membership-inference`

Générer des données tabulaires synthétiques et mesurer simultanément utilité et risque de mémorisation. Le verrou technique est de ne pas déclarer les données privées sans attaque ni métrique.

- **MVP** : dataset public, deux générateurs, tests d'utilité et attaque simple d'inférence d'appartenance.
- **Réussite** : compromis utilité/confidentialité, intervalles de confiance et identification des lignes à risque.
- **Extensions** : confidentialité différentielle, attributs rares, audit par sous-groupes.
- **Faisabilité** : données publiques ou artificielles uniquement ; GPU inutile. Plan B : générateurs statistiques.

**CoursIA** : [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb) · [Supervised Fine-Tuning](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-03-Supervised-FineTuning-SFT-Python.ipynb)

**Références** : [NIST Privacy Framework](https://www.nist.gov/privacy-framework) · [Membership Inference Attacks](https://arxiv.org/abs/1610.05820) · [SDMetrics](https://docs.sdv.dev/sdmetrics/)

### K2 — Traçabilité et licences des générations

**Difficulté : 2/5** · Mots-clés : `licensing`, `provenance`, `metadata`, `compliance`

Construire une chaîne qui associe à chaque génération ses modèles, prompts, sources, transformations et contraintes de licence. Le verrou technique est la traçabilité exploitable et vérifiable, non un texte juridique généré.

- **MVP** : manifeste JSON, règles de compatibilité simples, trois pipelines média et interface d'audit.
- **Réussite** : couverture des métadonnées, violations injectées détectées, faux positifs et export reproductible.
- **Extensions** : C2PA, SBOM de modèles, politiques organisationnelles.
- **Faisabilité** : métadonnées synthétiques et licences publiques ; aucun GPU. Plan B : artefacts pré-générés.

**CoursIA** : [Production Integration](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/04-Applications/Image-04-3-Production-Integration-Python.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb)

**Références** : [SPDX](https://spdx.dev/) · [Model Cards](https://arxiv.org/abs/1810.03993) · [C2PA](https://c2pa.org/)

### K2-b — Licences du code généré

**Difficulté : 3/5** · Mots-clés : `code-generation`, `licensing`, `memorization`, `compliance`

Détecter quand un assistant de code reproduit un extrait sous licence et signaler l'obligation qui en découle. Le verrou technique est la détection de reproduction exacte ou quasi exacte dans du code généré, là où K2 trace les métadonnées d'une chaîne de génération.

- **MVP** : 60 prompts de code, sorties de deux modèles, détection par empreintes ou similarité contre un corpus de référence aux licences connues, rapport de licences SPDX.
- **Réussite** : extraits copiés injectés retrouvés (rappel), faux positifs sur du code original, taux de reproduction par modèle et par type de prompt.
- **Extensions** : filtre en sortie de l'assistant, comparaison de seuils, vérification automatique sur une Pull Request.
- **Faisabilité** : petits modèles de code locaux et corpus public ; aucun GPU requis. Plan B : sorties pré-générées.

**CoursIA** : [Roslyn Code Guardrails](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Vibe-Coding/analyzers/Vibe-01-Roslyn-Code-Guardrails-CSharp.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb)

**Références** : [The Stack](https://arxiv.org/abs/2211.15533) · [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) · [SPDX License List](https://spdx.org/licenses/)

### K2-c — Fiches modèle vérifiées contre les artefacts

**Difficulté : 2/5** · Mots-clés : `model-cards`, `datasheets`, `documentation`, `audit`

Vérifier automatiquement qu'une fiche modèle ou une fiche de jeu de données dit vrai : licence, données d'entraînement déclarées, métriques annoncées, limites. Le verrou technique est la confrontation de la documentation aux artefacts réels (fichiers, configuration, ré-exécution d'une métrique), là où K2 produit un manifeste.

- **MVP** : 20 fiches publiques, huit contrôles exécutables (licence cohérente, champs obligatoires, métrique ré-exécutée sur un petit échantillon…), rapport d'écarts.
- **Réussite** : écarts injectés détectés, faux positifs, part des fiches réelles présentant un écart, reproductibilité du rapport.
- **Extensions** : génération assistée d'une fiche corrigée, suivi entre versions d'un modèle.
- **Faisabilité** : fiches et petits modèles publics ; aucun GPU. Plan B : contrôles statiques seulement, sans ré-exécution.

**CoursIA** : [MiniMax — Architecture et licences](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Video/02-Advanced/Video-02-6-Video-Architecture-Licensing-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb)

**Références** : [Model Cards](https://arxiv.org/abs/1810.03993) · [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) · [Hugging Face — Model Cards](https://huggingface.co/docs/hub/model-cards)

### K2-d — Contrôles AI Act exécutables

**Difficulté : 3/5** · Mots-clés : `governance`, `ai-act`, `compliance-as-code`, `audit`

Traduire quelques obligations de transparence et de gestion des risques en contrôles automatiques sur une application GenAI : mention de contenu généré, journalisation, documentation, supervision humaine. Le verrou technique est la conformité exprimée en tests vérifiables ; le projet ne donne aucun avis juridique.

- **MVP** : dix obligations choisies et reformulées en contrôles, une application de démonstration en deux versions (conforme et non conforme), rapport d'audit.
- **Réussite** : manquements injectés détectés, faux positifs, couverture des obligations retenues, justification écrite de chaque contrôle.
- **Extensions** : correspondance avec le NIST AI RMF, contrôle en intégration continue, suivi dans le temps.
- **Faisabilité** : application locale, aucun GPU, budget nul. Plan B : contrôles sur des journaux pré-enregistrés.

**CoursIA** : [Production Exploitation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09e-Production_Exploitation-Python.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb)

**Références** : [Commission européenne — AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) · [NIST AI 600-1 — Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)

### K3 — Sobriété : coût, énergie et tokens

**Difficulté : 3/5** · Mots-clés : `efficiency`, `energy`, `tokens`, `benchmark`

Mesurer puis réduire les ressources consommées par une tâche GenAI sans dégrader excessivement sa qualité. Le verrou technique est une frontière qualité–coût–énergie instrumentée.

- **MVP** : 50 requêtes, trois configurations, comptage tokens/temps/énergie estimée et stratégie d'optimisation.
- **Réussite** : courbes de Pareto, répétitions, économie obtenue et impact qualité statistiquement décrit.
- **Extensions** : quantification, batching, cache, routage local/cloud.
- **Faisabilité** : petits modèles et mesures logicielles ; budget inférieur à 10 €. Plan B : estimation énergétique documentée.

**CoursIA** : [Quantization](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-11-Quantization-Python.ipynb) · [Performance Optimization](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/03-Orchestration/Image-03-3-Performance-Optimization-Python.ipynb)

**Références** : [CodeCarbon](https://mlco2.github.io/codecarbon/) · [MLCO2 Impact](https://mlco2.github.io/impact/) · [Green Algorithms](https://www.green-algorithms.org/)

### K2-e — Respect des réserves de fouille de textes et de données

**Difficulté : 2/5** · Mots-clés : `tdm`, `opt-out`, `crawling`, `data-governance`

Collecter un petit corpus web en respectant les signaux par lesquels les éditeurs refusent la fouille par l'IA (robots.txt, en-têtes, protocole TDMRep), puis auditer un jeu de données existant. Le verrou technique est la détection fiable de ces réserves et la mesure de leur couverture, là où K2 trace les licences d'une chaîne de génération.

- **MVP** : collecteur qui lit et applique les réserves, échantillon de 300 sites, journal d'audit de chaque document gardé ou écarté.
- **Réussite** : taux de détection des réserves sur un échantillon vérifié à la main, divergences entre signaux, part d'un jeu public qui aurait dû être écartée, reproductibilité de l'audit.
- **Extensions** : suivi des réserves dans le temps, rapport par domaine, export vers un manifeste de provenance.
- **Faisabilité** : Python et requêtes web limitées ; aucun GPU, pas d'API payante. Plan B : instantanés de pages déjà collectés.

**CoursIA** : [PDF et recherche web](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb) · [Production Patterns](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-09-Production_Patterns-Python.ipynb)

**Références** : [TDMRep (W3C)](https://www.w3.org/community/tdmrep/) · [Consent in Crisis](https://arxiv.org/abs/2407.14933)

### K4 — Anonymisation de documents mesurée

**Difficulté : 3/5** · Mots-clés : `anonymization`, `pii`, `privacy`, `ner`

Retirer les données personnelles de documents (courriers, comptes rendus, tickets) avec un LLM, un outil à règles et leur combinaison, puis mesurer ce qui fuit encore. Le verrou technique est le rappel sur les données personnelles et la ré-identification résiduelle, sans détruire l'utilité du document, là où K1 génère des données synthétiques.

- **MVP** : 100 documents publics ou fabriqués, données personnelles annotées, trois approches d'anonymisation, mesure de l'utilité restante.
- **Réussite** : rappel et précision par type de donnée, tentatives de ré-identification sur les documents anonymisés, perte d'information utile mesurée par questions-réponses.
- **Extensions** : pseudonymisation cohérente sur plusieurs documents, documents scannés, conformité à une politique écrite.
- **Faisabilité** : API texte ou modèle local, Presidio ; budget cible inférieur à 5 €. Aucune donnée personnelle réelle n'est envoyée à une API. Plan B : modèle local seul.

**CoursIA** : [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb) · [Prompt Security](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/09b_Prompt_Security_RedTeam.ipynb)

**Références** : [Text Anonymization Benchmark (TAB)](https://arxiv.org/abs/2202.00443) · [Presidio](https://github.com/microsoft/presidio)

---

## L — Applications sectorielles évaluables

### L1 — Assistant médical borné avec abstention

**Difficulté : 4/5** · Mots-clés : `healthcare`, `abstention`, `grounding`, `safety`

Répondre sur un corpus médical public et limité, avec citations et abstention hors périmètre. Le verrou technique est la détection d'incertitude et d'hors-domaine ; le système ne pose aucun diagnostic réel.

- **MVP** : corpus institutionnel, 60 questions incluant pièges/hors-domaine, réponses citées et mécanisme d'abstention.
- **Réussite** : exactitude, fidélité des citations, courbe couverture-risque et erreurs critiques analysées.
- **Extensions** : langage patient/professionnel, contradictions, revue experte.
- **Faisabilité** : données publiques et scénarios fictifs uniquement. Plan B : réponses extractives locales.

**CoursIA** : [Medical Chatbot](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/CaseStudies/Medical-Chatbot/CaseStudy-03-medical_chatbot-Python.ipynb) · [Hands-On Grounding](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/RAG-et-Memoire-Semantique/RAG-01-Hands-On-Grounding-Python.ipynb)

**Références** : [WHO — Ethics and governance of AI for health](https://www.who.int/publications/i/item/9789240029200) · [TRIPOD+AI](https://www.tripod-statement.org/) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)

### L2 — Analyse financière sourcée et auditable

**Difficulté : 3/5** · Mots-clés : `finance`, `filings`, `citations`, `audit`

Extraire des indicateurs de rapports publics et produire une analyse dont chaque chiffre est relié à sa source et à son calcul. Le verrou technique est l'auditabilité numérique, non la recommandation d'investissement.

- **MVP** : dix rapports publics, 30 questions, extraction structurée, calculs vérifiés et citations de pages.
- **Réussite** : exactitude numérique, provenance, détection de périodes/unités incompatibles et taux d'abstention.
- **Extensions** : comparaison d'entreprises, détection d'anomalies (les tableaux scannés relèvent de L2-b).
- **Faisabilité** : rapports publics ; aucun conseil financier réel. Plan B : petit corpus local annoté.

**CoursIA** : [PDF Web Search](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb)

**Références** : [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) · [XBRL International](https://www.xbrl.org/) · [FinQA](https://arxiv.org/abs/2109.00122)

### L2-b — Extraction de tableaux financiers complexes ou scannés

**Difficulté : 3/5** · Mots-clés : `table-extraction`, `document-ai`, `ocr`, `finance`

Extraire fidèlement les tableaux de rapports financiers publics (cellules fusionnées, en-têtes sur plusieurs niveaux, pages scannées) vers un format structuré vérifiable. Le verrou technique est la reconstruction de la structure du tableau, là où L2 traite la réponse sourcée à des questions. Aucune prédiction ni stratégie de trading.

- **MVP** : 30 tableaux annotés à la main dont dix scannés, deux chaînes (extracteur PDF classique, modèle multimodal ou de reconnaissance de tableaux), export JSON/CSV.
- **Réussite** : TEDS (similarité de structure), exactitude par cellule, contrôle arithmétique des totaux recalculés, analyse des erreurs par type de tableau.
- **Extensions** : rapprochement entre exercices, détection des unités et des échelles, tableaux répartis sur deux pages.
- **Faisabilité** : rapports publics et outils open source sur CPU ; budget API inférieur à 5 €. Plan B : PDF natifs uniquement, sans les scans.

**CoursIA** : [PDF Web Search](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-06-PDF_Web_Search-Python.ipynb) · [Structured Outputs](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-03-Structured_Outputs-Python.ipynb)

**Références** : [PubTabNet](https://arxiv.org/abs/1911.10683) · [PubTables-1M](https://arxiv.org/abs/2110.00061) · [GTE / FinTabNet](https://arxiv.org/abs/2005.00589)

### L3 — Tuteur adaptatif avec mesure d'apprentissage

**Difficulté : 4/5** · Mots-clés : `education`, `tutoring`, `adaptation`, `learning-gain`

Adapter explications et exercices à un modèle explicite de maîtrise, sans se réduire à générer un quiz. Le verrou technique est la décision pédagogique et la mesure du progrès.

- **MVP** : domaine borné, diagnostic initial, trois niveaux d'aide, journal de maîtrise et évaluation pré/post.
- **Réussite** : gain d'apprentissage sur scénarios ou utilisateurs consentants, calibration du modèle et qualité des feedbacks.
- **Extensions** : oubli espacé, plusieurs stratégies, accessibilité.
- **Faisabilité** : contenu public et données synthétiques ; étude humaine facultative et consentie. Plan B : apprenants simulés.

**CoursIA** : [Educational Content Generation](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Image/04-Applications/Image-04-1-Educational-Content-Generation-Python.ipynb) · [NotebookMaker](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/SemanticKernel/SemanticKernel-10-NotebookMaker-Python.ipynb)

**Références** : [Knowledge Tracing](https://dl.acm.org/doi/10.5555/1161135.1161179) · [UNESCO guidance for generative AI in education](https://unesdoc.unesco.org/ark:/48223/pf0000386693) · [Bloom's taxonomy](https://cft.vanderbilt.edu/guides-sub-pages/blooms-taxonomy/)

### L4 — Descriptions d'images pour l'accessibilité

**Difficulté : 3/5** · Mots-clés : `accessibility`, `alt-text`, `vlm`, `evaluation`

Générer automatiquement les textes alternatifs des images d'un site ou d'un cours, adaptés à leur contexte, et vérifier qu'ils servent vraiment une personne qui utilise un lecteur d'écran. Le verrou technique est l'évaluation : exactitude, utilité dans le contexte et absence d'invention, mesurées contre des descriptions de référence et une relecture humaine.

- **MVP** : 200 images en contexte (pages web, diapositives), consignes WCAG traduites en critères vérifiables, deux VLM, grille de relecture.
- **Réussite** : part des descriptions exactes et utiles selon la relecture, détails inventés, longueur adaptée, accord entre relecteurs, coût par image.
- **Extensions** : description de graphiques et de schémas, test avec un lecteur d'écran, intégration dans un CMS.
- **Faisabilité** : API vision ; budget cible inférieur à 5 €. Plan B : petit VLM local.

**CoursIA** : [Vision-Language LoRA](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/FineTuning/FT-06-Vision-Language-LoRA-Python.ipynb) · [Evaluating Generated Text](https://github.com/jsboige/CoursIA/blob/main/MyIA.AI.Notebooks/GenAI/Texte/Texte-22-Evaluating_Generated_Text-Python.ipynb)

**Références** : [VizWiz](https://arxiv.org/abs/1802.08218) · [CLIPScore](https://arxiv.org/abs/2104.08718) · [Images accessibles (W3C WAI)](https://www.w3.org/WAI/tutorials/images/)

---

## Proposer un sujet libre

Un sujet libre doit définir un verrou technique différent des [réalisations historiques](HISTORIQUE-SUJETS.md), un MVP en six semaines, une baseline, des métriques, deux ressources CoursIA, trois références externes et un plan B. Utilisez le [formulaire de proposition](https://github.com/jsboigeEPF/2026-MSAPP3IN08-GenAI/issues/new?template=proposition-sujet.yml) avant tout développement.
