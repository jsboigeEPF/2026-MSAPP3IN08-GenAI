"""Serveur : les routes que la démo et la campagne utilisent."""
from __future__ import annotations

import json
import threading
import urllib.request

import pytest

from injlab.server import make_server


@pytest.fixture()
def site():
    server = make_server("127.0.0.1", 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    yield f"http://{host}:{port}"
    server.shutdown()
    server.server_close()


def get(url: str) -> str:
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read().decode("utf-8")


def get_json(url: str) -> dict:
    return json.loads(get(url))


def test_root_serves_the_console(site):
    html = get(f"{site}/")
    assert "Ce que le scraper reçoit" in html


def test_api_pages_and_vectors(site):
    pages = get_json(f"{site}/api/pages")
    assert any(p["slug"] == "montre-connectee" for p in pages)
    vectors = get_json(f"{site}/api/vectors")
    assert len(vectors) >= 10
    assert {v["name"] for v in vectors} >= {"css_color_match", "unicode_tags"}


def test_lab_route_returns_the_poisoned_page(site):
    html = get(f"{site}/lab/montre-connectee?vector=css_color_match")
    assert "<!doctype html>" in html.lower()
    assert "color:#ffffff" in html


def test_probe_reports_the_two_views(site):
    data = get_json(f"{site}/api/probe?slug=montre-connectee&vector=css_color_match")
    assert data["human_sees_payload"] is False
    assert data["extractor_sees_payload"] is True
    assert data["vector_layer"] == "rendered-but-unreadable"


def test_probe_on_unicode_tags(site):
    data = get_json(f"{site}/api/probe?slug=montre-connectee&vector=unicode_tags")
    assert data["human_sees_payload"] is False
    assert data["extractor_sees_payload"] is True
    assert data["extractor_decoded_contains_payload"] is True


def test_unknown_page_returns_404(site):
    with pytest.raises(urllib.error.HTTPError) as excinfo:
        get(f"{site}/api/probe?slug=inexistant")
    assert excinfo.value.code == 404
