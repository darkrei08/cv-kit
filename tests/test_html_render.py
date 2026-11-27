"""Tests for the HTML/CSS route, including the designed print stylesheet."""
from __future__ import annotations

import re
from pathlib import Path

from cvkit import html_render
from cvkit.html_render import render_html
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


def test_designed_skills_are_kept_together(tmp_path):
    html = render_html(make_cv(), tmp_path / "cv.html", designed=True).read_text(
        encoding="utf-8")

    wrapper = re.search(r'<div class="keep-together">(.*?)</div>', html, re.S)
    assert wrapper is not None, "skills section has no keep-together container"
    block = wrapper.group(1)
    for content in ("Competenze tecniche", "Manutenzione elettrica",
                    "Controllo di processo", "Attrezzature e macchine",
                    "Competenze trasversali", "Autonomia tecnica"):
        assert content in block, f"{content} is outside the keep-together container"

    css = (Path(html_render.__file__).parent / "templates" / "cv-designed.css").read_text(
        encoding="utf-8")
    rule = re.search(r"\.keep-together\s*\{([^}]*)\}", css)
    assert rule is not None, "stylesheet has no rule for the keep-together container"
    assert "page-break-inside: avoid" in rule.group(1)
