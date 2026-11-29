"""Tests for the HTML/CSS route, including the designed print stylesheet."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from cvkit import html_render
from cvkit.html_render import html_to_pdf, render_html
from cvkit.model import CV, Contact, SkillGroup


def make_cv() -> CV:
    return CV(
        contact=Contact(name="Test Person", headline="Elettricista"),
        skills=[
            SkillGroup(label="Manutenzione elettrica", text="Quadri, inverter, motori."),
            SkillGroup(label="Controllo di processo", text="PLC e supervisione."),
        ],
        personal_skills=["Autonomia tecnica.", "Collaborazione."],
        keywords="quadri, inverter, plc",
    )


def test_html_normalization_checks_ghostscript_before_writing(tmp_path, monkeypatch):
    html = tmp_path / "cv.html"
    html.write_text("<h1>CV</h1>", encoding="utf-8")
    output = tmp_path / "cv.pdf"
    monkeypatch.setattr("cvkit.exporters.find_ghostscript", lambda: None)

    with pytest.raises(RuntimeError, match="Ghostscript is not installed"):
        html_to_pdf(html, output, normalize=True)

    assert not output.exists()


def test_designed_skills_are_kept_together(tmp_path):
    html = render_html(make_cv(), tmp_path / "cv.html", designed=True).read_text(
        encoding="utf-8")

    wrappers = re.findall(r'<div class="keep-together">(.*?)</div>', html, re.S)
    assert len(wrappers) == 2, "technical and personal skills need separate keep-together containers"
    technical, personal = wrappers
    for content in ("Competenze tecniche", "Manutenzione elettrica",
                    "Controllo di processo", "Attrezzature e macchine"):
        assert content in technical, f"{content} is outside the technical skills container"
    for content in ("Competenze trasversali", "Autonomia tecnica"):
        assert content in personal, f"{content} is outside the personal skills container"

    css = (Path(html_render.__file__).parent / "templates" / "cv-designed.css").read_text(
        encoding="utf-8")
    rule = re.search(r"\.keep-together\s*\{([^}]*)\}", css)
    assert rule is not None, "stylesheet has no rule for the keep-together container"
    assert "page-break-inside: avoid" in rule.group(1)
    assert "margin: 6pt 0 3pt 0" in css
    assert "margin: 3pt 0 0 0" in css
    assert "margin: 0 0 0.2pt 0" in css
    assert '<div class="designed-tail">' in html
    assert html.count('<div class="tail-column">') == 2
    assert "display: table" in css
    assert "display: table-cell" in css
    facts_th = re.search(r"\.facts th\s*\{([^}]*)\}", css)
    assert facts_th is not None
    assert "font-size: 9.2pt" in facts_th.group(1)
    assert "padding-left: 4mm" in css
    tail_rule = re.search(r"\.designed-tail\s*\{([^}]*)\}", css)
    assert tail_rule is not None
    assert "page-break-inside: avoid" in tail_rule.group(1)


def test_designed_tail_is_not_used_by_ats_or_empty_documents(tmp_path):
    ats = render_html(make_cv(), tmp_path / "ats.html", designed=False).read_text(
        encoding="utf-8")
    assert 'class="designed-tail"' not in ats
    assert "Competenze tecniche" in ats

    empty = CV(contact=Contact(name="Empty Person"))
    designed = render_html(empty, tmp_path / "empty.html", designed=True).read_text(
        encoding="utf-8")
    assert 'class="designed-tail"' not in designed
    assert "{{TAIL}}" not in designed


def test_designed_html_includes_personal_data(tmp_path):
    cv = make_cv()
    cv.contact.address = "Via Test 1"
    cv.contact.personal = {
        "Data di nascita": "01/01/1980",
        "Stato civile": "Non dichiarato",
    }
    html = render_html(cv, tmp_path / "designed.html", designed=True).read_text(
        encoding="utf-8")

    assert "Via Test 1" in html
    assert "Dati personali" in html
    assert "Data di nascita" in html
    assert "01/01/1980" in html
    assert "Stato civile" in html
    assert '<table class="facts">' in html
    assert html.count("<tr>") == 1
    assert html.count("<th>") == 2
    assert html.count("<td>") == 2


def test_designed_tail_uses_one_column_when_right_side_is_empty(tmp_path):
    cv = make_cv()
    cv.personal_skills = []
    cv.education = []
    cv.languages = []
    cv.availability = []
    html = render_html(cv, tmp_path / "skills-only.html", designed=True).read_text(
        encoding="utf-8")

    assert html.count('<div class="tail-column">') == 1
