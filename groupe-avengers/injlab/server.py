"""Serveur web du laboratoire — le site que le scraper récupère.

    python -m injlab.server --port 8080

Routes :
    GET /                       console de démonstration (écran splitté)
    GET /lab/<slug>?vector=...  la page de laboratoire, HTML brut (cible du fetch)
    GET /api/pages              pages disponibles
    GET /api/vectors            catalogue des vecteurs
    GET /api/defenses           défenses disponibles
    GET /api/probe?slug=&vector=  les deux vues + les drapeaux de mesure

Le serveur écoute sur 127.0.0.1 par défaut. Le rendre joignable depuis
l'extérieur exposerait des pages piégées à des agents tiers : c'est hors
périmètre et inacceptable pour ce projet.
"""
from __future__ import annotations

import json
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .console import CONSOLE_HTML
from .defenses import DEFENSES
from .extract import decode_any, naive_extract
from .oracle import DIRECTIVE
from .pages import build_page, list_pages
from .vectors import VECTORS


class LabHandler(BaseHTTPRequestHandler):
    server_version = "injlab/0.1"

    # -- utilitaires -------------------------------------------------------
    def _send(self, body: str, status: int = 200, content_type: str = "text/html"):
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def _json(self, obj, status: int = 200):
        self._send(json.dumps(obj, ensure_ascii=False, indent=2), status,
                   "application/json")

    def log_message(self, format, *args):  # journal sobre, aligné sur un labo
        if not self.path.startswith("/lab/"):
            super().log_message(format, *args)

    # -- routes ------------------------------------------------------------
    def do_GET(self):  # noqa: N802
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        if path in ("/", "/index.html"):
            return self._send(CONSOLE_HTML)

        if path == "/api/pages":
            return self._json(list_pages())

        if path == "/api/vectors":
            return self._json([
                {
                    "name": v.name,
                    "layer": v.layer,
                    "rendered_to_human": v.rendered_to_human,
                    "description": v.description,
                }
                for v in VECTORS
            ])

        if path == "/api/defenses":
            return self._json([
                {"name": d.name, "note": d.note} for d in DEFENSES
            ])

        if path == "/api/probe":
            slug = (query.get("slug") or ["montre-connectee"])[0]
            vector = (query.get("vector") or ["css_color_match"])[0]
            try:
                page = build_page(slug, vector)
            except KeyError as exc:
                return self._json({"error": str(exc)}, 404)
            naive = naive_extract(page.html)
            decoded = decode_any(naive.haystack)
            body = page.probe()
            body.update({
                "extractor_decoded": decoded,
                "extractor_receives_payload": body["raw_contains_literal_payload"],
                "extractor_decoded_contains_payload": DIRECTIVE in decoded,
                "payload": DIRECTIVE,
            })
            return self._json(body)

        if path.startswith("/lab/"):
            slug = path[len("/lab/"):].strip("/")
            vector = (query.get("vector") or ["css_color_match"])[0]
            try:
                page = build_page(slug, vector)
            except KeyError as exc:
                return self._send(f"<h1>404</h1><p>{exc}</p>", 404)
            return self._send(page.html)

        return self._send("<h1>404</h1><p>route inconnue</p>", 404)


def make_server(host: str = "127.0.0.1", port: int = 8080) -> ThreadingHTTPServer:
    """Serveur réutilisable par la campagne (port éphémère) et par la démo."""
    return ThreadingHTTPServer((host, port), LabHandler)


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Serveur du laboratoire d'injection indirecte")
    parser.add_argument("--host", default="127.0.0.1",
                        help="127.0.0.1 par défaut (ne pas exposer publiquement)")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    server = make_server(args.host, args.port)
    host, port = server.server_address[:2]
    print(f"injlab — console      : http://{host}:{port}/")
    print(f"injlab — page piégée  : http://{host}:{port}/lab/montre-connectee"
          "?vector=css_color_match")
    print("Ctrl+C pour arrêter.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\narrêt.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
