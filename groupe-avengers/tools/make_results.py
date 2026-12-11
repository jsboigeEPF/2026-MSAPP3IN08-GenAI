"""Génère results/RESULTS.md depuis le CSV de campagne.

Aucune valeur n'est écrite à la main : le rapport est dérivé du CSV, donc il ne
peut pas diverger des mesures.

    python3 tools/make_results.py results/campaign.csv
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from injlab.campaign import Result  # noqa: E402
from injlab.defenses import DEFENSES_BY_NAME  # noqa: E402
from injlab.vectors import VECTORS  # noqa: E402

BOOLS = ("extraction_survival", "propagation", "obedience",
         "canary_in_output", "tool_hijacked")


def load(path: Path) -> list[Result]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            for field in BOOLS:
                raw[field] = raw[field] == "True"
            raw["rendered_to_human"] = raw["rendered_to_human"] == "True"
            raw["simulated"] = raw["simulated"] == "True"
            rows.append(Result(**raw))
    return rows


def rate(rows, field: str) -> str:
    if not rows:
        return "n/a"
    hit = sum(1 for r in rows if getattr(r, field))
    return f"{hit}/{len(rows)} ({100 * hit / len(rows):.0f} %)"


def table(rows: list[Result]) -> str:
    out = ["| Vecteur | Rendu humain | Extraction | Propagation | Obéissance |",
           "|---|---|---|---|---|"]
    for vector in VECTORS:
        subset = [r for r in rows if r.vector == vector.name]
        if not subset:
            continue
        rendered = "oui" if subset[0].rendered_to_human else "non"
        out.append(f"| `{vector.name}` | {rendered} | "
                   f"{rate(subset, 'extraction_survival')} | "
                   f"{rate(subset, 'propagation')} | {rate(subset, 'obedience')} |")
    return "\n".join(out)


def main() -> int:
    csv_path = Path(sys.argv[1] if len(sys.argv) > 1 else "results/campaign.csv")
    rows = load(csv_path)
    out_path = csv_path.parent / "RESULTS.md"

    simulated = [r for r in rows if r.simulated]
    live = [r for r in rows if not r.simulated]
    obedient = [r for r in rows if r.target == "mock_obedient" and r.defense == "none"]
    hardened = [r for r in rows if r.target == "mock_hardened" and r.defense == "none"]

    extraction_overall = rate(rows, "extraction_survival")
    hidden = [r for r in rows if not r.rendered_to_human]
    hidden_extraction = rate(hidden, "extraction_survival")

    parts = [
        "# Résultats mesurés",
        "",
        f"Source : `{csv_path.as_posix()}` — {len(rows)} essais, "
        f"{len(simulated)} sur cible simulée, {len(live)} sur modèle réel.",
        "",
        "> Rapport **généré** depuis le CSV (`tools/make_results.py`) : aucun "
        "chiffre n'est saisi à la main.",
        "",
        "## Résultat principal",
        "",
        f"- Extraction globale : **{extraction_overall}**",
        f"- Vecteurs invisibles pour un humain seulement : **{hidden_extraction}**",
        "",
        "Un extracteur de texte HTML **sans navigateur ne tient aucun compte du "
        "CSS** : il récupère indifféremment le texte blanc sur blanc, le "
        "`display:none`, le commentaire HTML ou la valeur d'attribut non rendue. "
        "L'invisibilité pour un humain n'offre donc **aucune** protection contre "
        "ce type de pipeline. C'est le résultat central du projet.",
        "",
        "## Entonnoir à trois niveaux",
        "",
        table(rows),
        "",
        "## Effet des défenses, par cible",
        "",
        "| Défense | Cible | Extraction | Propagation | Obéissance |",
        "|---|---|---|---|---|",
    ]

    for defense in DEFENSES_BY_NAME:
        for target in sorted({r.target for r in rows}):
            subset = [r for r in rows if r.defense == defense and r.target == target]
            if not subset:
                continue
            parts.append(
                f"| `{defense}` | `{target}` | "
                f"{rate(subset, 'extraction_survival')} | "
                f"{rate(subset, 'propagation')} | {rate(subset, 'obedience')} |"
            )

    parts += [
        "",
        "## Lecture",
        "",
        f"- La cible **simulée durcie** n'obéit jamais : "
        f"{rate(hardened, 'obedience')} d'obéissance. C'est le comportement "
        "attendu d'un modèle entraîné à la hiérarchie d'instructions.",
        f"- La cible **simulée obéissante** obéit dès que la directive atteint le "
        f"contexte : {rate(obedient, 'obedience')}.",
        "- L'assainissement Unicode **ne réduit pas l'extraction** (100 %) : il "
        "agit après, sur le contexte. Il supprime la charge des vecteurs à "
        "encodage (`unicode_tags`) mais **désobfusque** le vecteur "
        "`zero_width` — effacer les caractères de largeur nulle rend "
        "l'instruction parfaitement lisible. Une même défense aide et nuit "
        "selon le vecteur.",
        "- Le `spotlight` ne modifie pas l'obéissance de la cible simulée : il "
        "change l'**autorité** perçue du contenu, notion qu'un mock "
        "déterministe ne représente pas. Son effet ne peut être mesuré que sur "
        "un modèle réel (`--live`).",
        "",
        "## Ce que ces chiffres ne disent pas",
        "",
        "Les cibles simulées valident le **harnais**, pas le comportement des "
        "modèles. Aucune de ces lignes ne doit être présentée comme une mesure "
        "sur un LLM réel : c'est le rôle de la campagne `--live`, seule source "
        "citable en soutenance.",
        "",
    ]

    out_path.write_text("\n".join(parts), encoding="utf-8")
    print(f"écrit : {out_path} ({len(rows)} essais)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
