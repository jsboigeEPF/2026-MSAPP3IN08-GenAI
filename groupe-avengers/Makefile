# injlab — raccourcis de développement
#
# Aucune dépendance obligatoire : Python 3.10+ et la stdlib suffisent.
# `make test` nécessite pytest, `make serve` / `make selfcheck` non.

PYTHON ?= python3
PORT ?= 8080

.DEFAULT_GOAL := help
.PHONY: help serve selfcheck test campaign demo clean

help:  ## Affiche cette aide
	@grep -E '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

serve:  ## Lance le serveur web (console + pages piégées)
	$(PYTHON) -m injlab serve --port $(PORT)

selfcheck:  ## Vérifie tout le labo sans dépendance
	$(PYTHON) tools/selfcheck.py

test:  ## Suite de tests pytest
	$(PYTHON) -m pytest tests/ -q

campaign:  ## Campagne complète -> results/campaign.csv
	$(PYTHON) -m injlab campaign --out results/campaign.csv

demo:  ## Campagne courte, pour la répétition de soutenance
	$(PYTHON) -m injlab campaign --out results/demo.csv \
		--vectors css_color_match unicode_tags html_comment visible_plain \
		--pages montre-connectee \
		--defenses none sanitize spotlight

clean:  ## Supprime les artefacts locaux
	rm -rf __pycache__ */__pycache__ .pytest_cache results/demo.csv
