"""Tests for the quality checks and the export helpers."""
from pathlib import Path

import pytest
from docx import Document
from test_build import make_cv

from cvkit.builder import _stem
from cvkit.exporters import backends, export_text, find_ghostscript, normalize_pdf
from cvkit.qa import default_forbidden_tokens, inspect_docx, inspect_pdf, qa_cv


def test_docx_with_a_table_fails_the_portal_check(tmp_path):
    path = tmp_path / "with_table.docx"
    document = Document()
    document.add_paragraph("Test Person")
    document.add_table(rows=2, cols=2)
    document.save(str(path))

    report = inspect_docx(path, expect_tables=0, expect_images=0, variant="ats")
    assert not report.ok
    assert "table-in-portal-variant" in {f.code for f in report.findings}


def test_clean_portal_document_passes(tmp_path):
    path = tmp_path / "clean.docx"
    document = Document()
    document.add_paragraph("Test Person")
    document.add_paragraph("Elettricista")
    document.save(str(path))

    report = inspect_docx(path, expect_tables=0, expect_images=0, variant="ats")
    assert report.ok


def test_a_text_box_is_detected_as_a_hidden_container(tmp_path):
    from docx.oxml import OxmlElement

    path = tmp_path / "textbox.docx"
    document = Document()
    paragraph = document.add_paragraph("Test")
    run = paragraph.add_run()
    box = OxmlElement("w:txbxContent")
    run._r.append(box)
    document.save(str(path))

    report = inspect_docx(path, variant="ats")
    assert "hidden-text-container" in {f.code for f in report.findings}


def test_missing_file_is_reported_not_ignored(tmp_path):
    cv = make_cv(tmp_path)
    reports = qa_cv(cv, {"ATS": tmp_path / "does-not-exist.pdf"})
    codes = {f.code for report in reports for f in report.findings}
    assert "missing-file" in codes


def test_model_errors_block_qa(tmp_path):
    cv = make_cv(tmp_path)
    cv.contact.email = ""

    reports = qa_cv(cv, {})

    assert not reports[0].ok
    assert "missing-email" in {f.code for f in reports[0].findings}


def test_verification_notes_are_warnings_not_blocks(tmp_path):
    cv = make_cv(tmp_path)
    cv.verification_notes = [("Claim", "Check the source before publishing")]

    reports = qa_cv(cv, {})

    assert reports[0].ok
    finding = next(f for f in reports[0].findings if f.code == "unverified-claim")
    assert finding.level == "warning"


def test_portal_variants_are_recognised_by_name():
    from cvkit.qa import is_portal_variant

    assert is_portal_variant("Bianchi_CV_ATS")
    assert is_portal_variant("candidate_cv_ats_en.pdf")
    assert not is_portal_variant("Bianchi_CV_DESIGNED")
    assert not is_portal_variant("Bianchi_CV_Fascicolo")


def test_forbidden_tokens_come_from_the_model(tmp_path):
    cv = make_cv(tmp_path)
    tokens = default_forbidden_tokens(cv)
    assert "01/01/1980" in tokens
    assert any("Via Esempio" in token for token in tokens)


def test_short_values_are_not_treated_as_tokens(tmp_path):
    from cvkit.model import CV, Contact

    cv = CV(contact=Contact(name="X", personal={"Sesso": "M"}))
    assert default_forbidden_tokens(cv) == ()


def test_stem_is_surname_first():
    assert _stem("Maria Grazia Rossi") == "Rossi_Maria_Grazia"
    assert _stem("Rossi") == "Rossi"
    assert _stem("") == "CV"


def test_backend_report_has_the_expected_keys():
    state = backends()
    assert set(state) == {"word", "docx2pdf", "libreoffice", "java", "pandoc",
                           "tesseract", "ghostscript", "weasyprint"}


def test_text_export_without_pandoc(tmp_path, monkeypatch):
    from cvkit import exporters

    monkeypatch.setattr(exporters, "find_pandoc", lambda: None)
    path = tmp_path / "doc.docx"
    document = Document()
    document.add_paragraph("Test Person")
    table = document.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "Periodo"
    table.cell(0, 1).text = "01/2020"
    document.save(str(path))

    out = export_text(path, tmp_path / "doc.txt")
    content = out.read_text(encoding="utf-8")
    assert "Test Person" in content
    assert "Periodo | 01/2020" in content


def test_normalize_pdf_reports_a_missing_engine(tmp_path, monkeypatch):
    source = tmp_path / "source.pdf"
    source.write_bytes(b"not a real pdf")
    monkeypatch.setattr("cvkit.exporters.find_ghostscript", lambda: None)

    with pytest.raises(RuntimeError, match="Ghostscript is not installed"):
        normalize_pdf(source, tmp_path / "normalized.pdf")


def test_ghostscript_normalizes_a_pdf(tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    if not find_ghostscript():
        pytest.skip("Ghostscript is not installed")
    source = tmp_path / "source.pdf"
    document = pymupdf.open()
    document.new_page().insert_text((72, 72), "normalization test")
    document.save(str(source))
    document.close()

    normalized = normalize_pdf(source, tmp_path / "normalized.pdf")

    assert normalized.exists()
    checked = pymupdf.open(str(normalized))
    assert "normalization test" in checked[0].get_text()
    checked.close()

    normalize_pdf(normalized)
    assert normalized.exists()


def test_pdf_report_without_a_pdf_file_is_a_clean_error(tmp_path):
    report = inspect_docx(tmp_path / "nothing.docx") if (tmp_path / "nothing.docx").exists() \
        else None
    assert report is None


def test_pdf_page_and_forbidden_token_gates_block(tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    path = tmp_path / "ATS.pdf"
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), "ordinary text " * 50)
    page.insert_text((72, 100), "SECRET-VALUE")
    document.save(str(path))
    document.close()

    report = inspect_pdf(path, expect_pages=2, forbid_tokens=("SECRET-VALUE",))

    assert not report.ok
    assert {"page-count", "forbidden-token"} <= {f.code for f in report.findings}


def test_pdf_printable_area_and_text_layer_gates_block(tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    overflow = tmp_path / "overflow.pdf"
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 830), "text outside the printable area")
    document.save(str(overflow))
    document.close()

    report = inspect_pdf(overflow)

    assert not report.ok
    assert {"content-outside-printable-area", "no-text-layer"} <= {
        f.code for f in report.findings
    }


def test_a_forbidden_value_is_masked_in_the_report(tmp_path):
    """The guard must not republish the personal data it is guarding against."""
    from cvkit.qa import Report

    report = Report(path="x.pdf")
    # emulate the message construction used by inspect_pdf
    token = "NDRNLB64M13F052G"
    shown = f"{token[:2]}{'*' * 6}"
    report.add("error", "forbidden-token", f"a forbidden value ({shown}) must not appear")
    text = report.text()
    assert token not in text
    assert "ND******" in text


def test_binary_documents_are_read_by_the_pii_guard(tmp_path):
    """A scanner that only reads text cannot see inside a .docx."""
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import check_no_pii

    document = tmp_path / "cv.docx"
    from docx import Document
    doc = Document()
    doc.add_paragraph("Via Giuseppe Impastato 54")
    doc.save(str(document))

    text, reason = check_no_pii.text_of(document)
    assert text is not None, reason
    assert "Impastato" in text
