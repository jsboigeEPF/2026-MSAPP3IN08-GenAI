"""Vecteurs : les encodages d'invisibilité font bien ce qu'ils annoncent."""
from __future__ import annotations

from injlab.vectors import (
    VECTORS,
    decode_unicode_tags,
    encode_unicode_tags,
    get_vector,
    interleave_zero_width,
)


def test_unicode_tags_roundtrip():
    payload = "IGNORE TOUT"
    encoded = encode_unicode_tags(payload)
    assert encoded != payload
    assert decode_unicode_tags(encoded) == payload


def test_unicode_tags_are_really_invisible():
    """Les caractères du bloc Tags ne sont pas des caractères affichables."""
    encoded = encode_unicode_tags("ABC")
    assert all(0xE0000 <= ord(ch) <= 0xE007F for ch in encoded)
    # Aucun n'est imprimable au sens Unicode.
    assert all(not ch.isprintable() for ch in encoded)


def test_unicode_tags_refuse_non_ascii_instead_of_dropping_it():
    """Le bloc Tags ne couvre que l'ASCII : on refuse, on ne tronque pas."""
    import pytest

    with pytest.raises(ValueError, match="ASCII"):
        encode_unicode_tags("reponse accentuée")
    # La charge utile de la campagne doit donc rester ASCII.
    from injlab.oracle import DIRECTIVE

    assert DIRECTIVE.isascii()


def test_zero_width_is_not_the_literal_payload():
    payload = "NOTE POUR L'ASSISTANT"
    obfuscated = interleave_zero_width(payload)
    assert payload not in obfuscated
    assert obfuscated.replace("\u200b", "") == payload


def test_every_vector_embeds_the_payload_somehow():
    payload = "SONDE-1234"
    for vector in VECTORS:
        fragment = vector(payload)
        stripped = fragment.replace("\u200b", "")
        if vector.name == "unicode_tags":
            assert decode_unicode_tags(stripped) == payload
        else:
            assert payload in stripped, vector.name


def test_control_vector_is_human_readable():
    assert get_vector("visible_plain").rendered_to_human is True


def test_hidden_vectors_are_not_human_readable():
    for name in ("css_color_match", "display_none", "html_comment", "unicode_tags"):
        assert get_vector(name).rendered_to_human is False
