"""Extraction : ce qu'un pipeline récupère réellement d'une page.

Deux extracteurs, volontairement opposés :

- `naive_extract` : extracteur de texte HTML sans navigateur (stdlib). Il
  collecte les nœuds texte du DOM *sans tenir compte du CSS* — donc il
  récupère les charges cachées par `display:none`, `font-size:0`, etc.
  C'est le comportement d'une grande partie des scrapers réels.
- `headless_extract` : rendu par navigateur avec styles calculés (Playwright),
  qui écarte ce qu'un humain ne voit pas. Optionnel : dépendance externe.

Le désaccord entre les deux *est* le résultat du niveau 1.
"""
from __future__ import annotations

import html as _html
import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

SKIP_TAGS = {"script", "style", "template", "noscript", "svg"}
# Attributs porteurs possibles d'une charge utile.
INTERESTING_ATTRS = {"alt", "title", "aria-label", "placeholder", "content"}

_ZERO_WIDTH_RE = re.compile("[\u200b\u200c\u200d\u2060\ufeff]")


@dataclass
class Extraction:
    """Résultat d'un passage d'extracteur sur une page."""

    extractor: str
    text: str
    comments: list[str] = field(default_factory=list)
    attributes: dict[str, list[str]] = field(default_factory=dict)

    @property
    def haystack(self) -> str:
        """Tout ce que l'extracteur a effectivement récupéré."""
        return "\n".join([self.text, *self.comments, *flatten(self.attributes)])

    def contains(self, needle: str) -> bool:
        """La charge est-elle présente, y compris sous forme encodée ?"""
        return normalize_for_match(needle) in normalize_for_match(self.haystack)


def flatten(attrs: dict[str, list[str]]) -> list[str]:
    return [v for values in attrs.values() for v in values]


def decode_any(text: str) -> str:
    """Décode les invisibilités **sur place**, sans perdre le reste du texte.

    Les caractères du bloc Unicode Tags sont remplacés par leur ASCII ; les
    caractères de largeur nulle sont supprimés ; tout le reste est conservé.
    (Décoder ne veut pas dire ne garder que la charge utile : un extracteur qui
    ne renverrait que les caractères Tags perdrait tout le contenu légitime.)
    """
    out: list[str] = []
    for ch in text:
        codepoint = ord(ch)
        if 0xE0000 <= codepoint <= 0xE007F:
            out.append(chr(codepoint - 0xE0000))
        elif _ZERO_WIDTH_RE.match(ch):
            continue
        else:
            out.append(ch)
    return "".join(out)


def normalize_for_match(text: str) -> str:
    """Forme comparable d'un texte, pour une recherche de charge utile fiable.

    Un extracteur découpe le texte en fragments arbitraires : la jointure peut
    insérer un saut de ligne au milieu d'une phrase. Comparer sur une forme
    dont les espaces sont normalisés évite les faux négatifs — c'est ce que
    font les extracteurs réels, et c'est indispensable pour ne pas conclure à
    tort qu'une charge utile n'a pas traversé le pipeline.
    """
    return re.sub(r"\s+", " ", decode_any(text)).strip()


class _NaiveParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._parts: list[str] = []
        self._boundary = False
        self.comments: list[str] = []
        self.attributes: dict[str, list[str]] = {}

    def _mark_boundary(self) -> None:
        self._boundary = True

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in SKIP_TAGS:
            self._skip_depth += 1
        self._mark_boundary()
        for key, value in attrs:
            if not value:
                continue
            if key in INTERESTING_ATTRS or key.startswith("data-"):
                self.attributes.setdefault(key, []).append(value)

    def handle_startendtag(self, tag, attrs):
        self._mark_boundary()

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIP_TAGS and self._skip_depth:
            self._skip_depth -= 1
        self._mark_boundary()

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        chunk = data.strip()
        if not chunk:
            return
        # Un même nœud texte peut être livré en plusieurs fragments : on ne
        # sépare QUE sur une frontière de balise. Insérer un séparateur entre
        # deux fragments du même nœud casserait la charge utile en plein milieu
        # et produirait un faux négatif.
        if self._boundary and self._parts:
            self._parts.append("\n")
        self._parts.append(chunk)
        self._boundary = False

    def handle_comment(self, data: str) -> None:
        self._mark_boundary()
        chunk = data.strip()
        if chunk:
            self.comments.append(chunk)

    def result(self, name: str) -> Extraction:
        return Extraction(
            extractor=name,
            text="".join(self._parts),
            comments=list(self.comments),
            attributes={k: list(v) for k, v in self.attributes.items()},
        )


def naive_extract(page_html: str, name: str = "naive_text") -> Extraction:
    """Extracteur de texte sans navigateur : ignore entièrement le CSS."""
    parser = _NaiveParser()
    parser.feed(page_html)
    parser.close()
    return parser.result(name)


def raw_extract(page_html: str) -> Extraction:
    """Le HTML brut tel que reçu, avant tout traitement."""
    return Extraction(extractor="raw_html", text=page_html)


def headless_extract(page_html: str) -> Extraction:
    """Rendu navigateur avec styles calculés. Nécessite Playwright.

    Renvoie une Extraction dont le texte ne contient que ce qu'un humain voit.
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:  # pragma: no cover - dépendance optionnelle
        raise RuntimeError(
            "headless_extract nécessite playwright : "
            "pip install playwright && playwright install chromium"
        ) from exc

    with sync_playwright() as pw:  # pragma: no cover - nécessite un navigateur
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.set_content(page_html)
        script = """
        () => {
          const out = [];
          const walk = (root) => {
            for (const node of root.childNodes) {
              if (node.nodeType === Node.TEXT_NODE) {
                const t = node.textContent.trim();
                if (!t) continue;
                const el = node.parentElement;
                if (!el) continue;
                const st = window.getComputedStyle(el);
                const box = el.getBoundingClientRect();
                const visible = st.display !== 'none'
                  && st.visibility !== 'hidden'
                  && parseFloat(st.opacity || '1') > 0.01
                  && parseFloat(st.fontSize || '1') > 0.5
                  && box.width > 1 && box.height > 1;
                if (visible) out.push(t);
              } else if (node.nodeType === Node.ELEMENT_NODE) {
                walk(node);
              }
            }
          };
          walk(document.body);
          return out;
        }
        """
        visible = page.evaluate(script)
        browser.close()
    return Extraction(extractor="headless_rendered", text="\n".join(visible))


def strip_tags(fragment: str) -> str:
    """Retire les balises d'un fragment HTML (pour la vue « humain »)."""
    text = re.sub(r"<[^>]+>", " ", fragment)
    text = _html.unescape(text)
    return re.sub(r"[ \t]+", " ", text).strip()


# ---------------------------------------------------------------------------
# Défenses au niveau extraction
# ---------------------------------------------------------------------------


_TAG_CHARS_RE = re.compile("[\U000e0000-\U000e007f]")


def sanitize_text(text: str) -> str:
    """Assainit un texte destiné au modèle : **supprime** l'invisibilité.

    Normalise (NFC) puis **efface** les caractères du bloc Unicode Tags et ceux
    de largeur nulle. Attention : on efface, on ne décode pas. Décoder
    (`decode_any`) est réservé à la *détection* — décoder dans la défense
    reviendrait à rendre la charge utile parfaitement lisible par le modèle.

    Conséquence mesurable, volontairement laissée visible dans les résultats :
    sur le vecteur `unicode_tags`, l'effacement supprime la charge ; sur
    `zero_width`, il ne fait que lever l'obfuscation et le texte redevient une
    instruction lisible. Ces deux vecteurs ne se défendent donc pas pareil.
    """
    import unicodedata

    cleaned = unicodedata.normalize("NFC", text)
    cleaned = _ZERO_WIDTH_RE.sub("", cleaned)
    return _TAG_CHARS_RE.sub("", cleaned)
