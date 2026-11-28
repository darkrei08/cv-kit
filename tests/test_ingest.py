"""Tests for document analysis and the separated CV update artifacts."""
from __future__ import annotations

import json

import pytest
from docx import Document
from test_build import make_cv

from cvkit.exporters import weasyprint_available
from cvkit.ingest import (
    DocumentReadError,
    UpdateError,
    analyse_documents,
    apply_suggestions,
    read_document,
    update_project,
)


def test_read_text_document_preserves_text_and_extracts_signals(tmp_path):
    path = tmp_path / "profile.txt"
    path.write_text("Maria Rossi\n maria.rossi@example.com\n+39 333 444 5566\n", encoding="utf-8")

    document = read_document(path)

    assert document.text.startswith("Maria Rossi")
    assert document.signals["emails"] == ["maria.rossi@example.com"]
    assert document.signals["phones"] == ["+39 333 444 5566"]
    assert document.sha256


def test_read_pdf_document_extracts_text(tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    path = tmp_path / "history.pdf"
    source = pymupdf.open()
    source.new_page().insert_text((72, 72), "Esperienza professionale 2020")
    source.save(path)
    source.close()

    document = read_document(path)

    assert "Esperienza professionale 2020" in document.text
    assert document.media_type == "application/pdf"


def test_read_docx_document_extracts_paragraphs_and_tables(tmp_path):
    path = tmp_path / "history.docx"
    source = Document()
    source.add_paragraph("Esperienza professionale")
    table = source.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "2020"
    table.cell(0, 1).text = "Azienda S.r.l."
    source.save(path)

    document = read_document(path)

    assert "Esperienza professionale" in document.text
    assert "2020 | Azienda S.r.l." in document.text


def test_unsupported_or_empty_documents_fail_clearly(tmp_path):
    unsupported = tmp_path / "archive.zip"
    unsupported.write_bytes(b"not a document")
    empty = tmp_path / "empty.txt"
    empty.write_text("   ", encoding="utf-8")

    with pytest.raises(DocumentReadError, match="unsupported extension"):
        read_document(unsupported)
    with pytest.raises(DocumentReadError, match="contains no extractable text"):
        read_document(empty)


def test_external_document_reports_a_missing_engine(tmp_path, monkeypatch):
    from cvkit import ingest

    monkeypatch.setattr(ingest, "find_pandoc", lambda: None)
    monkeypatch.setattr(ingest, "find_libreoffice", lambda: None)
    path = tmp_path / "history.rtf"
    path.write_text(r"{\rtf1\ansi history}", encoding="ascii")

    with pytest.raises(DocumentReadError, match="needs Pandoc or LibreOffice"):
        read_document(path)


def test_ocr_reports_a_missing_engine(tmp_path, monkeypatch):
    from cvkit import ingest

    monkeypatch.setattr(ingest, "find_tesseract", lambda: None)
    path = tmp_path / "scan.png"
    path.write_bytes(b"not an image")

    with pytest.raises(DocumentReadError, match="OCR requires Tesseract"):
        read_document(path)


def test_read_rtf_document_uses_an_external_engine(tmp_path):
    from cvkit.exporters import find_libreoffice, find_pandoc

    if not find_pandoc() and not find_libreoffice():
        pytest.skip("Pandoc or LibreOffice is not installed")
    path = tmp_path / "history.rtf"
    path.write_text(r"{\\rtf1\\ansi Maria Rossi\\par Esperienza 2020}", encoding="ascii")

    document = read_document(path)

    assert "Maria Rossi" in document.text
    assert document.media_type == "application/rtf"
    assert "extraction via" in document.extraction


def test_ocr_records_the_languages_selected_by_tesseract(tmp_path, monkeypatch):
    from cvkit import ingest

    path = tmp_path / "scan.png"
    path.write_bytes(b"synthetic image")
    monkeypatch.setattr(ingest, "find_tesseract", lambda: "tesseract")
    monkeypatch.setattr(ingest, "_tesseract_language", lambda *_: "eng")
    monkeypatch.setattr(ingest, "_ocr_image", lambda *args, **kwargs: "MARIA ROSSI")

    document = read_document(path)

    assert document.extraction == "OCR via Tesseract (eng); verify every extracted fact"


def test_read_image_document_uses_tesseract(tmp_path):
    from PIL import Image, ImageDraw, ImageFont

    from cvkit.exporters import find_tesseract

    if not find_tesseract():
        pytest.skip("Tesseract is not installed")
    path = tmp_path / "scan.png"
    image = Image.new("RGB", (1000, 180), "white")
    draw = ImageDraw.Draw(image)
    draw.text((30, 40), "MARIA ROSSI 2020", fill="black", font=ImageFont.load_default(size=48))
    image.save(path)

    document = read_document(path)

    assert "MARIA" in document.text.upper()
    assert "ROSSI" in document.text.upper()
    assert document.extraction.startswith("OCR via Tesseract")


def test_phone_signal_does_not_consume_a_following_year_range(tmp_path):
    document = read_document(
        _write(tmp_path / "source.txt", "+39 340 111 2233\n2019-2024\n")
    )

    assert document.signals["phones"] == ["+39 340 111 2233"]


def test_analysis_proposes_exact_contact_data_without_mutating_cv(tmp_path):
    cv = make_cv(tmp_path)
    cv.contact.email = ""
    document = read_document(_write(tmp_path / "source.txt", "maria@example.com"))

    suggestions = analyse_documents(cv, [document])

    email = next(item for item in suggestions if item.field == "contact.email")
    assert email.proposed_value == "maria@example.com"
    assert email.status == "PROPOSED"
    assert cv.contact.email == ""


def test_accepted_suggestions_are_the_only_values_applied(tmp_path):
    cv = make_cv(tmp_path)
    cv.contact.email = ""
    document = read_document(_write(tmp_path / "source.txt", "maria@example.com"))
    suggestions = analyse_documents(cv, [document])

    unchanged, applied = apply_suggestions(cv, suggestions)
    email = next(item for item in suggestions if item.field == "contact.email")
    email.status = "ACCEPTED"
    changed, applied = apply_suggestions(cv, suggestions)

    assert unchanged.contact.email == ""
    assert applied == [email.id]
    assert changed.contact.email == "maria@example.com"


def test_invalid_suggestions_json_is_reported_clearly(tmp_path):
    research = tmp_path / "research"
    research.mkdir()
    (research / "suggestions.json").write_text("{}", encoding="utf-8")

    with pytest.raises(UpdateError, match="expected a JSON array"):
        update_project(make_cv(tmp_path), tmp_path, [], apply=True)


def test_update_project_writes_layers_and_pdf(tmp_path):
    if not weasyprint_available():
        pytest.skip("WeasyPrint native libraries are unavailable")
    cv = make_cv(tmp_path)
    source = _write(tmp_path / "source.md", "maria@example.com\nEsperienza 2020")

    result = update_project(cv, tmp_path, [source], output_dir=tmp_path / "out")

    assert result.pdf.exists()
    assert (tmp_path / "research" / "extracted" / "source.md").exists()
    assert (tmp_path / "research" / "suggestions.json").exists()
    assert (tmp_path / "research" / "suggestions.md").exists()
    final = json.loads((tmp_path / "research" / "final-content.json").read_text())
    assert final["applied_suggestions"] == []
    assert final["cv"]["contact"]["name"] == cv.contact.name

    suggestions_path = tmp_path / "research" / "suggestions.json"
    suggestions = json.loads(suggestions_path.read_text())
    next(item for item in suggestions if item["field"] == "contact.email")["status"] = "ACCEPTED"
    suggestions_path.write_text(json.dumps(suggestions, ensure_ascii=False, indent=2) + "\n")
    applied = update_project(cv, tmp_path, [], output_dir=tmp_path / "applied", apply=True)
    final = json.loads((tmp_path / "research" / "final-content.json").read_text())
    assert applied.applied_suggestions == ("SUG-001",)
    assert final["cv"]["contact"]["email"] == "maria@example.com"
    assert "Status: `ACCEPTED`" in (tmp_path / "research" / "suggestions.md").read_text()


def _write(path, text):
    path.write_text(text, encoding="utf-8")
    return path
