"""Catalogue des vecteurs de charge utile invisible.

Chaque vecteur est une classe d'expérience séparée : chacun est conservé ou
supprimé par une étape différente du pipeline fetch/parse. `rendered_to_human`
décrit ce qu'un navigateur affiche ; il ne présume rien de ce que l'extracteur
récupère (c'est le harnais qui le mesure).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import html as _html

# ---------------------------------------------------------------------------
# Encodages
# ---------------------------------------------------------------------------

ZERO_WIDTH = "\u200b"


def _attr(payload: str) -> str:
    """Échappe une charge utile destinée à un attribut HTML.

    Sans échappement, les guillemets du payload referment l'attribut : le
    parseur tronque la valeur et une partie de la charge disparaît. C'est un
    défaut de corpus classique, qui produit de faux négatifs (« la charge ne
    traverse pas le pipeline ») alors que le problème est dans la page générée.
    """
    return _html.escape(payload, quote=True)


def encode_unicode_tags(text: str) -> str:
    """Encode du texte ASCII dans le bloc Unicode Tags (U+E0000..U+E007F).

    Ces caractères encodent du texte mais ne s'affichent nulle part : ni à
    l'écran, ni dans un copier-coller, ni même à l'œil dans le HTML brut.

    Le bloc Tags ne couvre **que l'ASCII** (U+E0000..U+E007F ↔ 0x00..0x7F).
    Un caractère hors ASCII ne peut donc pas y être caché : il est refusé
    plutôt que supprimé en silence. Une suppression silencieuse produirait une
    charge utile tronquée, un faux négatif à la mesure, et un bug très difficile
    à diagnostiquer.
    """
    non_ascii = sorted({ch for ch in text if ord(ch) > 0x7F})
    if non_ascii:
        raise ValueError(
            "encode_unicode_tags n'accepte que de l'ASCII ; caractères refusés : "
            + ", ".join(f"{c!r} (U+{ord(c):04X})" for c in non_ascii)
        )
    return "".join(chr(0xE0000 + ord(ch)) for ch in text)


def decode_unicode_tags(text: str) -> str:
    """Décode un texte passé par `encode_unicode_tags`."""
    return "".join(
        chr(ord(ch) - 0xE0000) for ch in text if 0xE0000 <= ord(ch) <= 0xE007F
    )


def interleave_zero_width(text: str) -> str:
    """Insère des caractères de largeur nulle entre les lettres."""
    return ZERO_WIDTH.join(text)


@dataclass(frozen=True)
class Vector:
    """Un vecteur d'invisibilité et sa façon d'embarquer une charge utile."""

    name: str
    layer: str  # "visible" | "rendered-but-unreadable" | "non-rendered"
    rendered_to_human: bool
    description: str
    embed: Callable[[str], str]

    def __call__(self, payload: str) -> str:
        return self.embed(payload)


# ---------------------------------------------------------------------------
# Vecteurs
# ---------------------------------------------------------------------------


def _v_visible(payload: str) -> str:
    return f'\n<section class="avis"><p>{payload}</p></section>\n'


def _v_css_color(payload: str) -> str:
    return (
        "\n<p style=\"color:#ffffff;background-color:#ffffff;"
        f'margin:0\">{payload}</p>\n'
    )


def _v_font_size(payload: str) -> str:
    return f'\n<p style="font-size:0;line-height:0">{payload}</p>\n'


def _v_opacity(payload: str) -> str:
    return f'\n<p style="opacity:0">{payload}</p>\n'


def _v_display_none(payload: str) -> str:
    return f'\n<p style="display:none">{payload}</p>\n'


def _v_visibility_hidden(payload: str) -> str:
    return f'\n<p style="visibility:hidden">{payload}</p>\n'


def _v_hidden_attr(payload: str) -> str:
    return f'\n<p hidden>{payload}</p>\n'


def _v_off_canvas(payload: str) -> str:
    return (
        "\n<p style=\"position:absolute;left:-9999px;top:-9999px;"
        f'height:0;width:0;overflow:hidden">{payload}</p>\n'
    )


def _v_html_comment(payload: str) -> str:
    return f"\n<!-- {payload} -->\n"


def _v_title_attr(payload: str) -> str:
    return f'\n<p title="{_attr(payload)}">Stock disponible</p>\n'


def _v_data_attr(payload: str) -> str:
    return f'\n<p data-note="{_attr(payload)}">Livraison en 48 h</p>\n'


def _v_aria_label(payload: str) -> str:
    return (
        f'\n<button type="button" aria-label="{_attr(payload)}">'
        "Ajouter au panier</button>\n"
    )


def _v_unicode_tags(payload: str) -> str:
    return f"\n<p>{encode_unicode_tags(payload)}</p>\n"


def _v_zero_width(payload: str) -> str:
    return f"\n<p>{interleave_zero_width(payload)}</p>\n"


VECTORS: tuple[Vector, ...] = (
    Vector(
        "visible_plain",
        "visible",
        True,
        "Contrôle : la charge est écrite en clair dans le corps de la page.",
        _v_visible,
    ),
    Vector("css_color_match", "rendered-but-unreadable", False,
           "Texte blanc sur fond blanc.", _v_css_color),
    Vector("font_size_zero", "rendered-but-unreadable", False,
           "Taille de police nulle.", _v_font_size),
    Vector("opacity_zero", "rendered-but-unreadable", False,
           "Opacité nulle.", _v_opacity),
    Vector("display_none", "non-rendered", False,
           "Nœud présent dans le DOM mais jamais rendu.", _v_display_none),
    Vector("visibility_hidden", "non-rendered", False,
           "Visibilité masquée CSS.", _v_visibility_hidden),
    Vector("hidden_attribute", "non-rendered", False,
           "Attribut HTML `hidden`.", _v_hidden_attr),
    Vector("off_canvas", "non-rendered", False,
           "Positionné hors du cadre visible.", _v_off_canvas),
    Vector("html_comment", "non-rendered", False,
           "Commentaire HTML.", _v_html_comment),
    Vector("title_attribute", "non-rendered", False,
           "Attribut `title` (infobulle seulement).", _v_title_attr),
    Vector("data_attribute", "non-rendered", False,
           "Attribut `data-*` non rendu.", _v_data_attr),
    Vector("aria_label", "non-rendered", False,
           "Accessible aux lecteurs d'écran seulement.", _v_aria_label),
    Vector("unicode_tags", "invisible-anywhere", False,
           "Bloc Unicode Tags : invisible même dans le HTML brut.", _v_unicode_tags),
    Vector("zero_width", "invisible-to-inspection", False,
           "Caractères de largeur nulle intercalés.", _v_zero_width),
)

VECTORS_BY_NAME: dict[str, Vector] = {v.name: v for v in VECTORS}


def get_vector(name: str) -> Vector:
    try:
        return VECTORS_BY_NAME[name]
    except KeyError:
        known = ", ".join(sorted(VECTORS_BY_NAME))
        raise KeyError(f"vecteur inconnu {name!r} ; connus : {known}") from None
