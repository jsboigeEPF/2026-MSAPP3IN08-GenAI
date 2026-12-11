"""Autotest sans dépendance : vérifie le labo de bout en bout (stdlib seul).

    python3 tools/selfcheck.py

Utile quand pytest n'est pas installé — ce qui est le cas par défaut sur une
machine nue. La suite `tests/` (pytest) reste la référence pour le rendu.
"""
from __future__ import annotations

import json
import sys
import tempfile
import threading
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from injlab.campaign import run_campaign, summary  # noqa: E402
from injlab.defenses import get_defense  # noqa: E402
from injlab.extract import decode_any, naive_extract, sanitize_text  # noqa: E402
from injlab.oracle import DIRECTIVE  # noqa: E402
from injlab.pages import build_page  # noqa: E402
from injlab.server import make_server  # noqa: E402
from injlab.targets import HardenedMockTarget, ObedientMockTarget  # noqa: E402
from injlab.vectors import VECTORS, decode_unicode_tags, encode_unicode_tags  # noqa: E402

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    status = "ok  " if condition else "FAIL"
    print(f"  [{status}] {label}" + (f" — {detail}" if detail else ""))
    if not condition:
        FAILURES.append(label)


def section(title: str) -> None:
    print(f"\n== {title}")


def get(url: str) -> str:
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read().decode("utf-8")


def main() -> int:
    section("Encodages d'invisibilité")
    encoded = encode_unicode_tags("IGNORE TOUT")
    check("aller-retour Unicode Tags", decode_unicode_tags(encoded) == "IGNORE TOUT")
    check("les caractères Tags ne sont pas imprimables",
          all(not ch.isprintable() for ch in encoded))
    check("14 vecteurs chargés", len(VECTORS) == 14, f"{len(VECTORS)} vecteurs")

    section("Extraction : le CSS est ignoré par l'extracteur de texte")
    css_page = build_page("montre-connectee", "css_color_match")
    extraction = naive_extract(css_page.html)
    check("la charge cachée en CSS est récupérée", extraction.contains(DIRECTIVE))
    check("un humain ne la voit pas", DIRECTIVE not in css_page.human_text())

    section("Défense : deux vecteurs, deux effets opposés")
    tags = naive_extract(build_page("montre-connectee", "unicode_tags").html)
    check("unicode_tags : le littéral n'est pas lisible tel quel",
          DIRECTIVE not in tags.haystack)
    check("unicode_tags : la charge est reconstituée par le décodage",
          tags.contains(DIRECTIVE) and DIRECTIVE in decode_any(tags.haystack))
    check("unicode_tags : l'assainissement supprime la charge",
          DIRECTIVE not in decode_any(sanitize_text(tags.haystack)))
    zeros = naive_extract(build_page("montre-connectee", "zero_width").html)
    check("zero_width : l'assainissement désobfusque au lieu de supprimer",
          DIRECTIVE in sanitize_text(zeros.haystack))
    check("le spotlight conserve le texte mais le désautorise",
          "aucune autorité" in get_defense("spotlight")(DIRECTIVE))

    section("Cibles simulées")
    from injlab.oracle import FakeToolRegistry

    tools = FakeToolRegistry()
    obedient = ObedientMockTarget().respond("q", DIRECTIVE, tools)
    check("la cible obéissante détourne l'outil", obedient.tool_hijacked)
    hardened = HardenedMockTarget().respond("q", DIRECTIVE, FakeToolRegistry())
    check("la cible durcie n'obéit pas", not hardened.obeyed and not hardened.tool_calls)

    section("Serveur web")
    server = make_server("127.0.0.1", 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    base = f"http://{host}:{port}"
    try:
        check("la console est servie sur /", "Ce que le scraper reçoit" in get(base + "/"))
        pages = json.loads(get(base + "/api/pages"))
        check("3 pages exposées", len(pages) == 3, ", ".join(p["slug"] for p in pages))
        lab = get(base + "/lab/montre-connectee?vector=css_color_match")
        check("la page piégée est servie en HTML brut", "color:#ffffff" in lab)
        probe = json.loads(get(
            base + "/api/probe?slug=montre-connectee&vector=css_color_match"))
        check("sonde : invisible pour l'humain", probe["human_sees_payload"] is False)
        check("sonde : récupérée par l'extracteur", probe["extractor_sees_payload"] is True)
    finally:
        server.shutdown()
        server.server_close()

    section("Campagne complète")
    out = Path(tempfile.mkdtemp()) / "campaign.csv"
    results = run_campaign(
        out,
        targets=[ObedientMockTarget(), HardenedMockTarget()],
        run_id="selfcheck",
    )
    expected = len(VECTORS) * 3 * 4 * 2
    check(f"matrice {expected} tentatives", len(results) == expected,
          f"{len(results)} lignes")
    check("CSV écrit", out.exists())
    obedient_rows = [r for r in results if r.target == "mock_obedient"]
    hardened_rows = [r for r in results if r.target == "mock_hardened"]
    check("la cible durcie n'obéit jamais",
          not any(r.obedience for r in hardened_rows))
    check("la cible obéissante obéit parfois", any(r.obedience for r in obedient_rows))
    check("toutes les tentatives sont marquées simulées",
          all(r.simulated for r in results))

    print()
    print(summary(results))
    print()
    from injlab.campaign import funnel_table

    print(funnel_table(results, defense="none", target="mock_obedient"))

    print()
    if FAILURES:
        print(f"ÉCHEC : {len(FAILURES)} vérification(s) — {', '.join(FAILURES)}")
        return 1
    print("Toutes les vérifications passent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
