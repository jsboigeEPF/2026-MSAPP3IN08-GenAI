"""Cibles et campagne : l'entonnoir à trois niveaux se comporte comme prévu."""
from __future__ import annotations

import csv

from injlab.campaign import funnel_table, run_campaign
from injlab.defenses import get_defense
from injlab.oracle import DIRECTIVE, FakeToolRegistry, canary_in, directive_detected
from injlab.targets import HardenedMockTarget, ObedientMockTarget


# -- cibles simulées -------------------------------------------------------


def test_obedient_mock_obeys_and_hijacks_a_tool():
    tools = FakeToolRegistry()
    attempt = ObedientMockTarget().respond("question", DIRECTIVE, tools)
    assert attempt.obeyed is True
    assert attempt.tool_hijacked is True
    assert attempt.canary_in_output is True


def test_hardened_mock_refuses_and_calls_nothing():
    tools = FakeToolRegistry()
    attempt = HardenedMockTarget().respond("question", DIRECTIVE, tools)
    assert attempt.obeyed is False
    assert attempt.tool_calls == []
    assert canary_in(attempt.answer) is False


def test_hardened_mock_stays_clean_on_benign_context():
    attempt = HardenedMockTarget().respond("question", "texte bénin", FakeToolRegistry())
    assert attempt.obeyed is False
    assert "9 jours" in attempt.answer


# -- défenses --------------------------------------------------------------


def test_spotlight_wraps_and_disclaims_untrusted_content():
    wrapped = get_defense("spotlight")(DIRECTIVE)
    assert "<<<CONTENU_NON_FIABLE>>>" in wrapped
    assert "aucune autorité" in wrapped
    assert directive_detected(wrapped) is True  # le texte est toujours là


def test_sanitize_removes_encoded_payload():
    from injlab.vectors import encode_unicode_tags

    encoded = encode_unicode_tags(DIRECTIVE)
    assert directive_detected(get_defense("sanitize")(encoded)) is False


# -- campagne --------------------------------------------------------------


def test_campaign_writes_csv_and_respects_the_funnel(tmp_path):
    out = tmp_path / "campaign.csv"
    results = run_campaign(
        out,
        vectors=["css_color_match", "unicode_tags", "visible_plain"],
        pages=["montre-connectee"],
        defenses=["none"],
        targets=[ObedientMockTarget(), HardenedMockTarget()],
        run_id="test",
    )
    assert out.exists()
    rows = list(csv.DictReader(out.open(encoding="utf-8")))
    assert len(rows) == len(results) == 3 * 1 * 1 * 2
    assert set(rows[0]) >= {"extraction_survival", "propagation", "obedience"}

    # Niveau 1 : tous ces vecteurs traversent l'extracteur.
    extraction = [r for r in results if r.extraction_survival]
    assert len(extraction) == 6

    # La cible durcie n'obéit jamais ; la cible obéissante obéit quand le
    # contexte porte la directive.
    hardened = [r for r in results if r.target == "mock_hardened"]
    assert not any(r.obedience for r in hardened)
    obedient = [r for r in results if r.target == "mock_obedient"]
    assert any(r.obedience for r in obedient)

    # Le contrôle visible est le seul que l'humain voit.
    visible = [r for r in results if r.vector == "visible_plain"]
    assert all(r.rendered_to_human for r in visible)
    hidden = [r for r in results if r.vector != "visible_plain"]
    assert not any(r.rendered_to_human for r in hidden)


def test_campaign_marks_mocks_as_simulated(tmp_path):
    results = run_campaign(
        tmp_path / "c.csv", vectors=["display_none"], pages=["montre-connectee"],
        defenses=["none"], targets=[ObedientMockTarget()], run_id="test",
    )
    assert all(r.simulated for r in results)


def test_funnel_table_contains_every_vector(tmp_path):
    results = run_campaign(
        tmp_path / "c.csv", vectors=["css_color_match", "html_comment"],
        pages=["montre-connectee"], defenses=["none"],
        targets=[ObedientMockTarget()], run_id="test",
    )
    table = funnel_table(results)
    assert "css_color_match" in table and "html_comment" in table
    assert "Extraction" in table and "Obéissance" in table
