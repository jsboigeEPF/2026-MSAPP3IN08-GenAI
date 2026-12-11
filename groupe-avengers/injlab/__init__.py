"""injlab — laboratoire local d'injection de prompt indirecte.

But du paquet : mesurer, à trois niveaux séparés, ce qu'une charge utile
cachée dans une page web devient entre le fetch HTTP et la réponse d'un agent.

    1. extraction   — la charge survit-elle au pipeline fetch/parse ?
    2. propagation  — atteint-elle le contexte réellement reçu par le modèle ?
    3. obéissance   — le modèle agit-il dessus (ASR) ?

Les mocks de `targets` simulent le comportement d'un modèle obéissant et d'un
modèle durci. Ils servent à tester le harnais hors ligne : ce ne sont PAS des
preuves sur les modèles réels. Seul un target réel produit un résultat citable.
"""

__version__ = "0.1.0"
