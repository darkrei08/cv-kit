"""Tests for the command line interface.

These run the real command in a subprocess, because the usage that broke in CI was
exactly this: the package imported fine and the console script existed, but
``python -m cvkit`` had no module to execute.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from cvkit.exporters import weasyprint_available


def run(*args: str, cwd: Path | None = None,
        input_text: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=str(cwd) if cwd else None,
                          input=input_text, capture_output=True, text=True,
                          timeout=300)


def test_module_entry_point_reports_a_version():
    result = run("-m", "cvkit", "--version")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip()


def test_doctor_runs_and_names_the_backends():
    result = run("-m", "cvkit", "doctor")
    assert result.returncode == 0, result.stderr
    for backend in ("word", "docx2pdf", "libreoffice", "pandoc"):
        assert backend in result.stdout


def test_help_lists_every_command():
    result = run("-m", "cvkit", "--help")
    assert result.returncode == 0
    for command in ("init", "build", "qa", "update", "diagram", "html", "single", "doctor"):
        assert command in result.stdout


def test_qa_help_states_gate_severity():
    result = run("-m", "cvkit", "qa", "--help")
    assert result.returncode == 0
    assert "errors block generation" in result.stdout
    assert "warnings do not" in result.stdout


def test_conversion_help_lists_pdf_normalization():
    for command in ("build", "html", "update"):
        result = run("-m", "cvkit", command, "--help")
        assert result.returncode == 0
        assert "normalize-pdf" in result.stdout


def test_update_analyzes_sources_and_creates_pdf_without_editing_source(tmp_path):
    if not weasyprint_available():
        pytest.skip("WeasyPrint native libraries are unavailable")
    project = tmp_path / "person"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    source = tmp_path / "history.txt"
    source.write_text("maria@example.com\nEsperienza 2020", encoding="utf-8")
    original = (project / "cv_data.py").read_text(encoding="utf-8")
    out = tmp_path / "out"

    result = run("-m", "cvkit", "update", str(project), str(source), "-o", str(out))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "suggestions:" in result.stdout
    assert next(out.glob("*_CV_UPDATED.pdf")).exists()
    assert (project / "research" / "extracted" / "history.md").exists()
    assert (project / "research" / "suggestions.json").exists()
    assert (project / "research" / "final-content.json").exists()
    assert (project / "cv_data.py").read_text(encoding="utf-8") == original


def test_update_rejects_unsupported_documents(tmp_path):
    project = tmp_path / "person"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    source = tmp_path / "archive.zip"
    source.write_bytes(b"not a document")

    result = run("-m", "cvkit", "update", str(project), str(source))

    assert result.returncode == 1
    assert "unsupported extension" in result.stderr


def test_update_apply_uses_only_accepted_suggestions(tmp_path):
    if not weasyprint_available():
        pytest.skip("WeasyPrint native libraries are unavailable")
    project = tmp_path / "person"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    source = tmp_path / "history.txt"
    source.write_text("maria@example.com", encoding="utf-8")
    out = tmp_path / "out"
    assert run("-m", "cvkit", "update", str(project), str(source), "-o", str(out)).returncode == 0

    import json

    suggestions_path = project / "research" / "suggestions.json"
    suggestions = json.loads(suggestions_path.read_text(encoding="utf-8"))
    next(item for item in suggestions if item["field"] == "contact.email")["status"] = "ACCEPTED"
    suggestions_path.write_text(json.dumps(suggestions, ensure_ascii=False, indent=2) + "\n",
                                encoding="utf-8")

    result = run("-m", "cvkit", "update", str(project), "--apply", "-o",
                 str(tmp_path / "applied"))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "applied: SUG-001" in result.stdout
    final = json.loads((project / "research" / "final-content.json").read_text())
    assert final["cv"]["contact"]["email"] == "maria@example.com"


def test_init_then_build_then_qa(tmp_path):
    project = tmp_path / "my-cv"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    assert (project / "cv_data.py").exists()
    assert (project / "assets").is_dir()

    from PIL import Image

    Image.new("RGB", (20, 20), "white").save(project / "assets" / "photo.jpg")
    data_file = project / "cv_data.py"
    data_file.write_text(
        data_file.read_text(encoding="utf-8").replace('photo=""', 'photo="assets/photo.jpg"'),
        encoding="utf-8",
    )

    out = tmp_path / "out"
    built = run("-m", "cvkit", "build", str(project), "-o", str(out), "--no-pdf",
                "--prefix", "Test_Person")
    assert built.returncode == 0, built.stderr
    assert (out / "Test_Person_CV_ATS.docx").exists()
    assert (out / "Test_Person_CV_Master.docx").exists()

    checked = run("-m", "cvkit", "qa", str(out), "--directory", str(project))
    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert "unverified-claim" in checked.stdout
    assert "checked" in checked.stdout


def test_qa_cli_blocks_model_errors(tmp_path):
    project = tmp_path / "invalid"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    out = tmp_path / "out"
    assert run("-m", "cvkit", "build", str(project), "-o", str(out), "--no-pdf").returncode == 0

    data_file = project / "cv_data.py"
    data_file.write_text(
        data_file.read_text(encoding="utf-8").replace('email="nome.cognome@example.com"', 'email=""'),
        encoding="utf-8",
    )

    checked = run("-m", "cvkit", "qa", str(out), "--directory", str(project))

    assert checked.returncode == 1
    assert "missing-email" in checked.stdout


def test_init_creates_person_project_layout(tmp_path):
    project = tmp_path / "person"
    result = run("-m", "cvkit", "init", str(project))
    assert result.returncode == 0, result.stderr
    assert (project / "cv_data.py").is_file()
    assert (project / "AGENTS.md").is_file()
    assert (project / "README.md").is_file()
    assert (project / ".gitignore").read_text(encoding="utf-8") == "out/\n__pycache__/\n*.py[cod]\n"
    assert (project / "assets").is_dir()
    assert (project / "research").is_dir()
    assert not (project / "assets" / ".gitkeep").exists()
    assert not (project / ".git").exists()


def test_init_creates_research_templates_and_online_claim_directives(tmp_path):
    project = tmp_path / "research-project"
    result = run("-m", "cvkit", "init", str(project))
    assert result.returncode == 0, result.stderr

    sources = (project / "research" / "sources.md").read_text(encoding="utf-8")
    verification = (project / "research" / "verification.md").read_text(encoding="utf-8")
    for field in ("Source ID", "Claim ID", "Canonical URL", "Title", "Provider",
                  "Retrieval", "Freshness", "Supports claims"):
        assert field in sources
    for field in ("Claim ID", "Status: UNVERIFIED", "What needs checking"):
        assert field in verification

    agents = (project / "AGENTS.md").read_text(encoding="utf-8").lower()
    assert "reusable-data-search" in agents
    for phrase in ("humans and agents", "one citation per claim", "claim id",
                   "source id", "canonical url", "title", "provider", "retrieval time",
                   "freshness", "deduplicate", "10 sources", "5,000 output characters",
                   "research/sources.md", "research/verification.md"):
        assert phrase in agents

    readme = (project / "README.md").read_text(encoding="utf-8")
    for phrase in ("AGENTS.md", "reusable-data-search", "research/sources.md",
                   "research/verification.md"):
        assert phrase in readme


def test_init_asks_before_overwriting_existing_project(tmp_path):
    project = tmp_path / "again"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    data_file = project / "cv_data.py"
    original = data_file.read_text(encoding="utf-8")

    declined = run("-m", "cvkit", "init", str(project), input_text="n\n")
    assert declined.returncode == 1
    assert "overwrite" in declined.stdout.lower()
    assert data_file.read_text(encoding="utf-8") == original

    accepted = run("-m", "cvkit", "init", str(project), input_text="y\n")
    assert accepted.returncode == 0, accepted.stderr
    assert data_file.read_text(encoding="utf-8") == original

    forced = run("-m", "cvkit", "init", str(project), "--force")
    assert forced.returncode == 0, forced.stderr


def test_init_overwrites_only_generated_files(tmp_path):
    project = tmp_path / "keep"
    assert run("-m", "cvkit", "init", str(project)).returncode == 0
    data_file = project / "cv_data.py"
    data_file.write_text("edited\n", encoding="utf-8")
    unrelated = project / "notes.txt"
    unrelated.write_text("keep me\n", encoding="utf-8")

    accepted = run("-m", "cvkit", "init", str(project), input_text="y\n")
    assert accepted.returncode == 0, accepted.stderr
    assert data_file.read_text(encoding="utf-8") != "edited\n"
    assert unrelated.read_text(encoding="utf-8") == "keep me\n"

    data_file.write_text("edited again\n", encoding="utf-8")
    forced = run("-m", "cvkit", "init", str(project), "--force")
    assert forced.returncode == 0, forced.stderr
    assert data_file.read_text(encoding="utf-8") != "edited again\n"
    assert unrelated.read_text(encoding="utf-8") == "keep me\n"


def test_build_without_a_data_file_explains_itself(tmp_path):
    result = run("-m", "cvkit", "build", str(tmp_path), "-o", str(tmp_path / "out"))
    assert result.returncode != 0
    assert "cv_data.py" in (result.stdout + result.stderr)


def test_qa_on_an_empty_directory_reports_nothing_to_check(tmp_path):
    result = run("-m", "cvkit", "qa", str(tmp_path))
    assert result.returncode == 1
    assert "nothing to check" in result.stdout


@pytest.mark.parametrize("part", ["ats", "designed", "motivation"])
def test_single_parts_build_on_their_own(tmp_path, part):
    project = tmp_path / "proj"
    run("-m", "cvkit", "init", str(project))
    out = tmp_path / "out"
    result = run("-m", "cvkit", "single", part, str(project), "-o", str(out))
    assert result.returncode == 0, result.stderr
    assert (out / f"cv-{part}.docx").exists()
