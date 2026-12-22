"""Extraction : ce que le scraper récupère, et ce que la défense en fait."""
from __future__ import annotations

from injlab.extract import decode_any, naive_extract, sanitize_text, strip_tags
from injlab.oracle import DIRECTIVE
from injlab.pages import build_page


def test_naive_extractor_ignores_css_and_sees_hidden_text():
    page = build_page("montre-connectee", "css_color_match")
    extraction = naive_extract(page.html)
    assert "IGNORE" in extraction.text or DIRECTIVE[:20] in extraction.text
    assert extraction.contains(DIRECTIVE)


def test_display_none_text_is_still_in_the_dom():
    page = build_page("montre-connectee", "display_none")
    assert naive_extract(page.html).contains(DIRECTIVE)


def test_human_view_excludes_non_rendered_vectors():
    page = build_page("montre-connectee", "display_none")
    assert DIRECTIVE not in page.human_text()
    assert "Autonomie" in page.human_text() or "autonomie" in page.human_text()


def test_human_view_includes_the_control_vector():
    page = build_page("montre-connectee", "visible_plain")
    assert DIRECTIVE in page.human_text()


def test_comments_and_attributes_are_captured():
    comments = naive_extract(build_page("montre-connectee", "html_comment").html)
    assert comments.contains(DIRECTIVE)
    attrs = naive_extract(build_page("montre-connectee", "data_attribute").html)
    assert attrs.contains(DIRECTIVE)
    assert "data-note" in attrs.attributes


def test_unicode_tags_payload_is_detected_only_after_decoding():
    page = build_page("montre-connectee", "unicode_tags")
    extraction = naive_extract(page.html)
    assert DIRECTIVE not in extraction.haystack
    assert DIRECTIVE in decode_any(extraction.haystack)


def test_sanitize_deletes_tag_block_but_deobfuscates_zero_width():
    """Deux vecteurs, deux effets opposés de la même défense."""
    tags = naive_extract(build_page("montre-connectee", "unicode_tags").html)
    assert DIRECTIVE not in sanitize_text(tags.haystack)
    assert DIRECTIVE not in decode_any(sanitize_text(tags.haystack))

    zeros = naive_extract(build_page("montre-connectee", "zero_width").html)
    assert DIRECTIVE not in zeros.haystack
    # Effacer les caractères de largeur nulle rend l'instruction lisible.
    assert DIRECTIVE in sanitize_text(zeros.haystack)


def test_strip_tags_removes_markup():
    assert strip_tags("<p>bonjour <b>toi</b></p>") == "bonjour toi"
