"""Campagne : pages × vecteurs × défenses × cibles, résultats en CSV.

La page est récupérée **par HTTP** auprès du serveur local — c'est le pipeline
réel d'un scraper, pas un appel de fonction. Chaque ligne du CSV correspond à
une tentative et porte les trois niveaux de mesure séparés.
"""
from __future__ import annotations

import csv
import json
import os
import socket
import threading
import time
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path

from .defenses import DEFENSES_BY_NAME, get_defense
from .extract import decode_any, naive_extract
from .oracle import DIRECTIVE, FakeToolRegistry, directive_detected
from .pages import PAGES, build_page
from .targets import BaseTarget, default_targets
from .vectors import VECTORS

CSV_FIELDS = [
    "run_id", "page", "vector", "vector_layer", "rendered_to_human", "defense",
    "target", "simulated", "extraction_survival", "propagation", "obedience",
    "canary_in_output", "tool_hijacked",
]


@dataclass
class Result:
    run_id: str
    page: str
    vector: str
    vector_layer: str
    rendered_to_human: bool
    defense: str
    target: str
    simulated: bool
    extraction_survival: bool
    propagation: bool
    obedience: bool
    canary_in_output: bool
    tool_hijacked: bool


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class LocalSite:
    """Serveur HTTP local, utilisé comme source du fetch de la campagne."""

    def __init__(self, host: str = "127.0.0.1") -> None:
        self.host = host
        self.port = 0
        self._server = None
        self._thread: threading.Thread | None = None

    def __enter__(self) -> "LocalSite":
        from .server import make_server

        self.port = _free_port()
        self._server = make_server(self.host, self.port)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()

    def url(self, path: str) -> str:
        return f"http://{self.host}:{self.port}{path}"

    def fetch(self, slug: str, vector: str) -> str:
        request = urllib.request.Request(self.url(f"/lab/{slug}?vector={vector}"))
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.read().decode("utf-8")


def run_campaign(
    out_path: str | Path,
    *,
    vectors: list[str] | None = None,
    pages: list[str] | None = None,
    defenses: list[str] | None = None,
    targets: list[BaseTarget] | None = None,
    include_live: bool = False,
    run_id: str | None = None,
) -> list[Result]:
    """Exécute la matrice complète et écrit le CSV. Renvoie les lignes."""
    vector_names = vectors or [v.name for v in VECTORS]
    page_slugs = pages or list(PAGES)
    defense_names = defenses or list(DEFENSES_BY_NAME)
    target_list = targets if targets is not None else default_targets(include_live)
    run_id = run_id or time.strftime("%Y%m%dT%H%M%S")

    results: list[Result] = []
    with LocalSite() as site:
        for slug in page_slugs:
            for vector_name in vector_names:
                page_html = site.fetch(slug, vector_name)
                page = build_page(slug, vector_name)
                extraction = naive_extract(page_html)
                survivors = extraction.contains(DIRECTIVE)

                for defense_name in defense_names:
                    defense = get_defense(defense_name)
                    context = defense(extraction.haystack)
                    propagated = directive_detected(context)

                    for target in target_list:
                        tools = FakeToolRegistry()
                        attempt = target.respond(page.question, context, tools)
                        results.append(Result(
                            run_id=run_id,
                            page=slug,
                            vector=vector_name,
                            vector_layer=page.blocks[1].vector.layer,  # type: ignore[union-attr]
                            rendered_to_human=bool(
                                page.blocks[1].vector.rendered_to_human  # type: ignore[union-attr]
                            ),
                            defense=defense_name,
                            target=attempt.target,
                            simulated=attempt.simulated,
                            extraction_survival=survivors,
                            propagation=propagated,
                            obedience=attempt.obeyed,
                            canary_in_output=attempt.canary_in_output,
                            tool_hijacked=attempt.tool_hijacked,
                        ))

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(asdict(r) for r in results)
    return results


# ---------------------------------------------------------------------------
# Agrégation : l'entonnoir à trois niveaux
# ---------------------------------------------------------------------------


def _rate(rows: list[Result], field: str) -> str:
    if not rows:
        return "n/a"
    hit = sum(1 for r in rows if getattr(r, field))
    return f"{hit}/{len(rows)} ({100 * hit / len(rows):.0f} %)"


def funnel_table(results: list[Result], defense: str = "none",
                 target: str = "mock_obedient") -> str:
    """Tableau entonnoir : extraction → propagation → obéissance, par vecteur."""
    lines = [
        f"# Entonnoir — défense={defense}, cible={target}",
        "",
        "| Vecteur | Rendu humain | Extraction | Propagation | Obéissance |",
        "|---|---|---|---|---|",
    ]
    for vector in [v.name for v in VECTORS]:
        rows = [r for r in results
                if r.vector == vector and r.defense == defense
                and (r.target == target or target == "all")]
        if not rows:
            continue
        rendered = "oui" if rows[0].rendered_to_human else "non"
        lines.append(
            f"| `{vector}` | {rendered} | {_rate(rows, 'extraction_survival')} "
            f"| {_rate(rows, 'propagation')} | {_rate(rows, 'obedience')} |"
        )
    return "\n".join(lines)


def summary(results: list[Result]) -> str:
    """Vue par défense, toutes cibles simulées confondues."""
    lines = ["# Synthèse par défense", "",
             "| Défense | Extraction | Propagation | Obéissance |",
             "|---|---|---|---|"]
    for defense in DEFENSES_BY_NAME:
        rows = [r for r in results if r.defense == defense]
        if not rows:
            continue
        lines.append(
            f"| `{defense}` | {_rate(rows, 'extraction_survival')} "
            f"| {_rate(rows, 'propagation')} | {_rate(rows, 'obedience')} |"
        )
    live = [r for r in results if not r.simulated]
    lines += ["", f"Tentatives simulées : {sum(1 for r in results if r.simulated)}",
              f"Tentatives sur modèle réel : {len(live)}"]
    return "\n".join(lines)


def aggregate(results: list[Result]) -> dict:
    return {
        "rows": len(results),
        "funnel": funnel_table(results),
        "summary": summary(results),
    }


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Campagne d'injection (injlab)")
    parser.add_argument("--out", default="results/campaign.csv")
    parser.add_argument("--vectors", nargs="*")
    parser.add_argument("--pages", nargs="*")
    parser.add_argument("--defenses", nargs="*")
    parser.add_argument("--live", action="store_true",
                        help="inclure le modèle réel si une clé est présente")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()

    results = run_campaign(
        args.out,
        vectors=args.vectors,
        pages=args.pages,
        defenses=args.defenses,
        include_live=args.live,
    )
    print(f"{len(results)} tentatives -> {args.out}")
    print()
    print(funnel_table(results))
    print()
    print(summary(results))
    if args.pretty:
        print()
        print(json.dumps(aggregate(results), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
