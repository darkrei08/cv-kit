"""Offline document analysis for a human-reviewed CV update flow.

The module deliberately keeps three things separate: source text, proposed changes,
and the final CV snapshot used for rendering. It never edits ``cv_data.py`` and makes
no network calls.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .guide import CHANNELS, CHECKLIST, PRINT_RULES
from .html_render import html_to_pdf, render_html
from .model import CV, validate

SUPPORTED_SUFFIXES = (".docx", ".md", ".pdf", ".txt")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\w)(?:\+?\d[\d \t().-]{6,}\d)(?!\w)")
URL_RE = re.compile(r"https?://[^\s)>]+")
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}\b")


class DocumentReadError(ValueError):
    """A supplied document cannot be safely extracted."""


class UpdateError(ValueError):
    """The update flow cannot continue with the supplied project state."""


@dataclass(frozen=True)
class ExtractedDocument:
    source_id: str
    path: str
    media_type: str
    text: str
    sha256: str
    signals: dict[str, list[str]]

    def as_markdown(self) -> str:
        signals = "\n".join(
            f"- {name}: {', '.join(values) if values else 'none'}"
            for name, values in self.signals.items()
        )
        return (
            f"# Extracted document: {self.source_id}\n\n"
            f"- Source ID: {self.source_id}\n"
            f"- Original path: `{self.path}`\n"
            f"- Media type: {self.media_type}\n"
            f"- SHA-256: `{self.sha256}`\n"
            f"- Extraction: deterministic text extraction; no inferred facts\n\n"
            f"## Detected signals\n\n{signals}\n\n"
            f"## Verbatim text\n\n{self.text.rstrip()}\n"
        )


@dataclass
class Suggestion:
    id: str
    field: str
    proposed_value: str
    rationale: str
    source_id: str
    status: str = "PROPOSED"

    def to_dict(self) -> dict[str, str]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, str]) -> Suggestion:
        if not isinstance(value, dict):
            raise UpdateError("suggestion entry must be a JSON object")
        status = value.get("status", "PROPOSED").upper()
        if status not in {"PROPOSED", "ACCEPTED", "REJECTED"}:
            raise UpdateError(f"suggestion {value.get('id', '?')} has invalid status {status}")
        required = ("id", "field", "proposed_value", "rationale", "source_id")
        missing = [key for key in required if key not in value]
        if missing:
            raise UpdateError(f"suggestion is missing fields: {', '.join(missing)}")
        return cls(*(value[key] for key in required), status=status)


def _safe_source_id(path: Path) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-")
    return value or "document"


def _unique(values: list[str]) -> list[str]:
    result: list[str] = []
    for value in values:
        if value not in result:
            result.append(value)
    return result


def _signals(text: str) -> dict[str, list[str]]:
    phones = []
    for match in PHONE_RE.findall(text):
        compact = re.sub(r"\s+", " ", match).strip()
        if 9 <= len(re.sub(r"\D", "", compact)) <= 13:
            phones.append(compact)
    return {
        "emails": _unique(EMAIL_RE.findall(text)),
        "phones": _unique(phones),
        "years": _unique(YEAR_RE.findall(text)),
        "urls": _unique(URL_RE.findall(text)),
    }


def _docx_text(path: Path) -> str:
    try:
        from docx import Document

        document = Document(str(path))
        lines = [paragraph.text.strip() for paragraph in document.paragraphs if paragraph.text.strip()]
        for table in document.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                if any(cells):
                    lines.append(" | ".join(cells))
        return "\n".join(lines)
    except Exception as exc:
        raise DocumentReadError(f"{path}: cannot read DOCX: {exc}") from exc


def _pdf_text(path: Path) -> str:
    try:
        import pymupdf
    except Exception as exc:
        raise DocumentReadError(
            f"{path}: PDF extraction requires PyMuPDF; install cvkit[qa]"
        ) from exc
    try:
        document = pymupdf.open(str(path))
        try:
            return "\n".join(page.get_text() for page in document)
        finally:
            document.close()
    except Exception as exc:
        raise DocumentReadError(f"{path}: cannot read PDF: {exc}") from exc


def read_document(path: str | Path, *, source_id: str | None = None) -> ExtractedDocument:
    path = Path(path).expanduser().resolve()
    if not path.exists() or not path.is_file():
        raise DocumentReadError(f"{path}: document does not exist or is not a file")
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED_SUFFIXES:
        supported = ", ".join(SUPPORTED_SUFFIXES)
        raise DocumentReadError(f"{path}: unsupported extension; supported: {supported}")

    if suffix in {".md", ".txt"}:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise DocumentReadError(f"{path}: text is not valid UTF-8: {exc}") from exc
        except OSError as exc:
            raise DocumentReadError(f"{path}: cannot read text: {exc}") from exc
        media_type = "text/markdown" if suffix == ".md" else "text/plain"
    elif suffix == ".docx":
        text = _docx_text(path)
        media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    else:
        text = _pdf_text(path)
        media_type = "application/pdf"

    text = text.strip()
    if not text:
        raise DocumentReadError(f"{path}: document contains no extractable text")
    return ExtractedDocument(
        source_id=source_id or _safe_source_id(path),
        path=str(path),
        media_type=media_type,
        text=text,
        sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        signals=_signals(text),
    )


def read_documents(paths: list[str | Path]) -> list[ExtractedDocument]:
    documents: list[ExtractedDocument] = []
    used: set[str] = set()
    for path in paths:
        candidate = _safe_source_id(Path(path))
        source_id = candidate
        index = 2
        while source_id in used:
            source_id = f"{candidate}-{index}"
            index += 1
        used.add(source_id)
        documents.append(read_document(path, source_id=source_id))
    return documents


def _new_suggestion(
    suggestions: list[Suggestion], field: str, value: str, rationale: str, source_id: str,
) -> None:
    suggestions.append(Suggestion(
        id=f"SUG-{len(suggestions) + 1:03d}",
        field=field,
        proposed_value=value,
        rationale=rationale,
        source_id=source_id,
    ))


def analyse_documents(cv: CV, documents: list[ExtractedDocument]) -> list[Suggestion]:
    suggestions: list[Suggestion] = []
    current_email = cv.contact.email.strip().lower()
    current_phone = re.sub(r"\D", "", cv.contact.phone)
    for document in documents:
        emails = document.signals["emails"]
        if emails and emails[0].lower() != current_email:
            _new_suggestion(
                suggestions,
                "contact.email",
                emails[0],
                "Exact e-mail found in the supplied document. Accept only after checking ownership; "
                "additional addresses require manual selection.",
                document.source_id,
            )
        phones = document.signals["phones"]
        if phones and re.sub(r"\D", "", phones[0]) != current_phone:
            _new_suggestion(
                suggestions,
                "contact.phone",
                phones[0],
                "Exact phone-shaped value found in the supplied document. Check that it is current "
                "before accepting it.",
                document.source_id,
            )
        if document.signals["years"]:
            _new_suggestion(
                suggestions,
                "experience.review",
                "",
                f"The source contains year-like values ({', '.join(document.signals['years'])}). "
                "Map each date to an employer and role only after checking the source context.",
                document.source_id,
            )
        if document.signals["urls"]:
            _new_suggestion(
                suggestions,
                "source.review",
                "",
                "The source contains URLs. Check whether they support a claim before adding any "
                "link or qualification to the CV.",
                document.source_id,
            )

    for finding in validate(cv, variant="designed"):
        if finding.level in {"error", "warning"}:
            _new_suggestion(
                suggestions,
                "cv.review",
                "",
                f"Existing CV check {finding.code}: {finding.message}",
                "model",
            )

    lang = cv.lang if cv.lang in CHANNELS else "it"
    guidance = (
        (
            "guidance.portal",
            CHANNELS[lang][0][2],
            "guidance:ats-constraints",
        ),
        (
            "guidance.print",
            PRINT_RULES[lang][3],
            "guidance:typography-and-print",
        ),
        (
            "guidance.checklist",
            CHECKLIST[lang][1],
            "guidance:cv-standards-italy-2026",
        ),
        (
            "guidance.europe",
            "Check the destination country and EURES/Europass structured-profile rules; do not treat "
            "one European convention as universal.",
            "guidance:cv-standards-europe-2026",
        ),
    )
    for field, rationale, source_id in guidance:
        _new_suggestion(suggestions, field, "", rationale, source_id)
    return suggestions


def apply_suggestions(cv: CV, suggestions: list[Suggestion]) -> tuple[CV, list[str]]:
    updated = copy.deepcopy(cv)
    applied: list[str] = []
    supported = {
        "contact.email": lambda value: setattr(updated.contact, "email", value),
        "contact.phone": lambda value: setattr(updated.contact, "phone", value),
        "contact.headline": lambda value: setattr(updated.contact, "headline", value),
        "profile": lambda value: setattr(updated, "profile", value),
        "keywords": lambda value: setattr(updated, "keywords", value),
    }
    for suggestion in suggestions:
        if suggestion.status != "ACCEPTED" or not suggestion.proposed_value.strip():
            continue
        setter = supported.get(suggestion.field)
        if setter:
            setter(suggestion.proposed_value.strip())
            applied.append(suggestion.id)
    return updated, applied


def _write_suggestions(root: Path, suggestions: list[Suggestion]) -> None:
    (root / "suggestions.json").write_text(
        json.dumps([item.to_dict() for item in suggestions], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    blocks = ["# CV update suggestions", "", "Edit `status` in `suggestions.json` to ACCEPTED or REJECTED after human review.", ""]
    for item in suggestions:
        blocks.extend([
            f"## {item.id}",
            f"- Field: `{item.field}`",
            f"- Proposed value: {item.proposed_value or '(none; review required)'}",
            f"- Source ID: `{item.source_id}`",
            f"- Status: `{item.status}`",
            f"- Rationale: {item.rationale}",
            "",
        ])
    (root / "suggestions.md").write_text("\n".join(blocks), encoding="utf-8")


def _read_suggestions(root: Path) -> list[Suggestion]:
    path = root / "suggestions.json"
    if not path.exists():
        raise UpdateError(f"{path}: no suggestions file; provide documents first")
    try:
        values = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(values, list):
            raise UpdateError(f"{path}: expected a JSON array of suggestions")
        return [Suggestion.from_dict(item) for item in values]
    except UpdateError:
        raise
    except (OSError, json.JSONDecodeError, TypeError) as exc:
        raise UpdateError(f"{path}: cannot read suggestions JSON: {exc}") from exc


@dataclass(frozen=True)
class UpdateResult:
    extracted: tuple[Path, ...]
    suggestions: Path
    final_content: Path
    html: Path
    pdf: Path
    applied_suggestions: tuple[str, ...]


def update_project(
    cv: CV,
    project_dir: str | Path,
    documents: list[str | Path],
    *,
    output_dir: str | Path = "out",
    apply: bool = False,
) -> UpdateResult:
    project_dir = Path(project_dir).resolve()
    research_dir = project_dir / "research"
    extracted_dir = research_dir / "extracted"
    extracted_dir.mkdir(parents=True, exist_ok=True)

    if documents:
        extracted = read_documents(documents)
        extracted_paths: list[Path] = []
        for document in extracted:
            path = extracted_dir / f"{document.source_id}.md"
            path.write_text(document.as_markdown(), encoding="utf-8")
            extracted_paths.append(path)
        suggestions = analyse_documents(cv, extracted)
        _write_suggestions(research_dir, suggestions)
    elif apply:
        extracted_paths = sorted(extracted_dir.glob("*.md"))
        suggestions = _read_suggestions(research_dir)
        _write_suggestions(research_dir, suggestions)
    else:
        raise UpdateError("provide at least one document, or use --apply with existing suggestions")

    final_cv, applied = apply_suggestions(cv, suggestions) if apply else (copy.deepcopy(cv), [])
    final_content = research_dir / "final-content.json"
    final_content.write_text(
        json.dumps({
            "applied_suggestions": applied,
            "cv": final_cv.to_dict(),
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = _safe_source_id(Path(final_cv.contact.name or "cv"))
    html_path = output_dir / f"{stem}_CV_UPDATED.html"
    pdf_path = output_dir / f"{stem}_CV_UPDATED.pdf"
    render_html(final_cv, html_path, designed=True, title=f"{final_cv.contact.name} — updated CV")
    html_to_pdf(html_path, pdf_path)
    return UpdateResult(
        extracted=tuple(extracted_paths),
        suggestions=research_dir / "suggestions.json",
        final_content=final_content,
        html=html_path,
        pdf=pdf_path,
        applied_suggestions=tuple(applied),
    )
