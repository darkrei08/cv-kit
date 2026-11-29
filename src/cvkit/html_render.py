"""HTML/CSS route to PDF.

Why a second renderer exists at all: the Word route gives the best fidelity, but it
needs Word (Windows, or macOS with Office). The HTML route needs no office suite,
runs identically on Linux, macOS and Windows, and is the only route that can produce
a web page as a bonus. The trade-off is pagination, which a browser engine decides,
so the same quality checks are run on the result.

WeasyPrint is the engine used here: pure Python, no headless browser to install. If
it is absent, :func:`render_html` still works (you get the HTML) and only the PDF
step fails with an install hint.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

from .model import CV

TEMPLATES = Path(__file__).parent / "templates"


def _style(name: str) -> str:
    path = TEMPLATES / name
    if not path.exists():
        raise FileNotFoundError(f"stylesheet missing: {path}")
    return path.read_text(encoding="utf-8")


def _ul(items, lead=None) -> str:
    if not items:
        return ""
    lines = []
    for item in items:
        if lead:
            key, value = item
            lines.append(f"<li><span class=\"lead\">{escape(key)}</span> – {escape(value)}</li>")
        else:
            lines.append(f"<li>{escape(item)}</li>")
    return "<ul>" + "".join(lines) + "</ul>"


def _profile_block(cv: CV) -> str:
    if not cv.profile:
        return ""
    return (f"<h2>{escape(cv.label('profile'))}</h2>"
            f"<div class=\"profile\"><p>{escape(cv.profile)}</p></div>")


def _personal_block(cv: CV) -> str:
    if not cv.contact.personal:
        return ""
    pairs = list(cv.contact.personal.items())
    rows = []
    for index in range(0, len(pairs), 2):
        current = pairs[index:index + 2]
        cells = []
        for label, value in current:
            cells.extend((f"<th>{escape(label)}</th>", f"<td>{escape(value)}</td>"))
        if len(current) == 1:
            cells.extend(("<th></th>", "<td></td>"))
        rows.append(f"<tr>{''.join(cells)}</tr>")
    return (f"<h2>{escape(cv.label('personal'))}</h2>"
            f'<table class="facts"><tbody>{"".join(rows)}</tbody></table>')


def _experience_block(cv: CV) -> str:
    if not cv.experience:
        return ""
    out = [f"<h2>{escape(cv.label('experience'))}</h2>"]
    for job in cv.experience:
        head = escape(job.employer)
        if job.period:
            head += f" &nbsp;<span class=\"meta\">{escape(job.period)}</span>"
        out.append(f"<div class=\"job\"><h3>{head}</h3>")
        if job.role or job.sector:
            sector = f" <span class=\"sector\">· {escape(job.sector)}</span>" if job.sector else ""
            out.append(f"<p class=\"role\">{escape(job.role)}{sector}</p>")
        if job.meta():
            out.append(f"<p class=\"meta\">{escape(job.meta())}</p>")
        out.append(_ul(job.duties))
        out.append("</div>")
    return "".join(out)


def _education_block(cv: CV) -> str:
    if not cv.education:
        return ""
    items = []
    for item in cv.education:
        year = f"{escape(item.year)} – " if item.year else ""
        where = f". {escape(item.where)}" if item.where else ""
        items.append(f"<li>{year}{escape(item.title)}{where}</li>")
    return f"<h2>{escape(cv.label('education'))}</h2><ul>{''.join(items)}</ul>"


def _technical_skills_block(cv: CV) -> str:
    if not cv.skills:
        return ""
    items = []
    for group in cv.skills:
        items.append(f"<li><span class=\"lead\">{escape(group.label)}</span>"
                     f" – {escape(group.text)}</li>")
    if cv.keywords:
        items.append(f"<li><span class=\"lead\">{escape(cv.label('keywords'))}</span>"
                     f" – {escape(cv.keywords)}</li>")
    return (f'<div class="keep-together">'
            f"<h2>{escape(cv.label('skills'))}</h2><ul>{''.join(items)}</ul></div>")


def _personal_skills_block(cv: CV) -> str:
    if not cv.personal_skills:
        return ""
    return (f'<div class="keep-together">'
            f"<h2>{escape(cv.label('personal_skills'))}</h2>"
            f"{_ul(cv.personal_skills)}</div>")


def _skills_block(cv: CV) -> str:
    return _technical_skills_block(cv) + _personal_skills_block(cv)


def _licences_block(cv: CV) -> str:
    if not cv.licences and not cv.licence_note:
        return ""
    out = [f"<h2>{escape(cv.label('licences'))}</h2>", _ul(cv.licences)]
    if cv.licence_note:
        out.append(f"<p class=\"small\">{escape(cv.licence_note)}</p>")
    return "".join(out)


def _languages_block(cv: CV) -> str:
    if not cv.languages:
        return ""
    return (f"<h2>{escape(cv.label('languages'))}</h2>"
            + _ul([(x.name, x.level) for x in cv.languages], lead=True))


def _availability_block(cv: CV) -> str:
    if not cv.availability:
        return ""
    return f"<h2>{escape(cv.label('availability'))}</h2>" + _ul(cv.availability)


def _designed_tail(cv: CV) -> str:
    left = _technical_skills_block(cv) + _licences_block(cv)
    right = (_education_block(cv) + _personal_skills_block(cv)
             + _languages_block(cv) + _availability_block(cv))
    if not left and not right:
        return ""
    if not left:
        return f'<div class="designed-tail"><div class="tail-column">{right}</div></div>'
    if not right:
        return f'<div class="designed-tail"><div class="tail-column">{left}</div></div>'
    return (f'<div class="designed-tail"><div class="tail-column">{left}</div>'
            f'<div class="tail-column">{right}</div></div>')


def render_html(cv: CV, path: str | Path, *, designed: bool = False,
                title: str | None = None) -> Path:
    """Write a standalone HTML CV. ``designed=True`` uses the print stylesheet."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    template = (TEMPLATES / "cv.html").read_text(encoding="utf-8")
    css = _style("cv-designed.css" if designed else "cv-ats.css")

    contact = cv.contact
    headline = f"<p class=\"headline\">{escape(contact.headline)}</p>" if contact.headline else ""
    subheadline = (f"<p class=\"subheadline\">{escape(contact.subheadline)}</p>"
                   if contact.subheadline else "")
    location = contact.address if designed and contact.address else contact.location
    contact_line = " · ".join(x for x in (location, contact.phone, contact.email) if x)
    notice = cv.privacy_notice or cv.label("gdpr")
    footer = (f"<p class=\"small notice\">{escape(notice)}</p>" if notice else "")

    html = template
    for token, value in {
        "{{LANG}}": cv.lang,
        "{{TITLE}}": escape(title or f"{contact.name} — curriculum vitae"),
        "{{STYLE}}": css,
        "{{NAME}}": escape(contact.name),
        "{{HEADLINE}}": headline + subheadline,
        "{{CONTACT}}": f"<p class=\"contact\">{escape(contact_line)}</p>",
        "{{PERSONAL}}": _personal_block(cv) if designed else "",
        "{{PROFILE}}": _profile_block(cv),
        "{{EXPERIENCE}}": _experience_block(cv),
        "{{EDUCATION}}": "" if designed else _education_block(cv),
        "{{TAIL}}": _designed_tail(cv) if designed else "",
        "{{SKILLS}}": "" if designed else _skills_block(cv),
        "{{LICENCES}}": "" if designed else _licences_block(cv),
        "{{LANGUAGES}}": "" if designed else _languages_block(cv),
        "{{AVAILABILITY}}": "" if designed else _availability_block(cv),
        "{{FOOTER}}": footer,
    }.items():
        html = html.replace(token, value)
    path.write_text(html, encoding="utf-8")
    return path


def html_to_pdf(html_path: str | Path, pdf_path: str | Path | None = None,
                normalize: bool = False) -> Path:
    """Convert an HTML file to PDF with WeasyPrint."""
    html_path = Path(html_path)
    pdf_path = Path(pdf_path) if pdf_path else html_path.with_suffix(".pdf")
    if normalize:
        from .exporters import find_ghostscript

        if not find_ghostscript():
            raise RuntimeError(
                "Ghostscript is not installed; install ghostscript before using PDF normalization"
            )
    try:
        from weasyprint import HTML
    except Exception as exc:  # pragma: no cover - depends on the machine
        raise RuntimeError(
            "WeasyPrint is not installed, so the HTML route to PDF is unavailable.\n"
            "  pip install 'cvkit[html]'\n"
            "On Linux it also needs the system libraries for Pango and Cairo:\n"
            "  Debian/Ubuntu  sudo apt install libpango-1.0-0 libpangoft2-1.0-0\n"
            "  Fedora         sudo dnf install pango cairo\n"
            "  macOS          brew install pango libffi\n"
            f"(import error: {exc})"
        ) from exc
    HTML(filename=str(html_path)).write_pdf(str(pdf_path))
    if normalize:
        from .exporters import normalize_pdf

        normalize_pdf(pdf_path)
    return pdf_path
