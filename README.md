# cv-kit

`cv-kit` builds a complete CV set from one structured Python data file. It produces
ATS-safe documents for job portals, designed documents for printing, translated ATS
variants, cover letters, appendices, plain-text exports, and a PDF update flow based on
source documents.

The project keeps facts, layout, guidance, and quality checks separate:

- `cv_data.py` is the source of truth for the person's facts.
- Renderers turn that data into DOCX, HTML, PDF, and text variants.
- QA checks block generated files that contain structural or factual problems.
- `cvkit update` records extracted evidence and proposed changes separately before a
  human accepts anything.

## Architecture

![cv-kit architecture: cv_data.py facts through renderers and QA checks to the CV set, with cvkit update behind a human gate](docs/archify/cv-kit.svg)

Facts, layout, guidance, and QA stay separate: `cv_data.py` is the source of truth, renderers produce every variant, QA blocks defective files, and `cvkit update` records proposals before any human accepts them.

## Quick path

### 1. Install

Base installation, including DOCX support:

```bash
python -m pip install -e .
```

For development and all optional capabilities:

```bash
python -m pip install -e ".[all,dev]"
```

The extras are:

| Extra | Provides |
|---|---|
| `dev` | `pytest`, `pytest-cov`, and `ruff` |
| `qa` | PyMuPDF for PDF page, text-layer, and layout checks |
| `html` | WeasyPrint for HTML-to-PDF output |
| `pdf` | `docx2pdf` on Windows and macOS for Word-backed PDF export |
| `all` | `qa`, `html`, and platform-supported `pdf` capabilities |

System engines are optional and are detected by `cvkit doctor`:

```bash
# Debian/Ubuntu: install only the optional engines you need
sudo apt install pandoc libreoffice-writer default-jre-headless \
  tesseract-ocr tesseract-ocr-ita ghostscript
```

- Pandoc and LibreOffice expand source-document extraction.
- Tesseract reads scanned PDFs and image documents with Italian and English language data.
- WeasyPrint is installed by `cvkit[html]`.
- Ghostscript is used only when `--normalize-pdf` is requested.
- Microsoft Office, LibreOffice, Ghostscript, and a Temurin JDK are not required for the
  Python build, QA, or HTML route.

#### Verified Windows setup notes

The verified Windows development setup uses `python -m pip install -e "[all,dev]"`.
If PyMuPDF cannot load because VC++ runtime DLLs are missing, install the
`msvc-runtime` Python package. WeasyPrint 70 also needs a GTK3 runtime; set
`WEASYPRINT_DLL_DIRECTORIES` to the GTK3 directory containing its DLLs before running
`cvkit`. Do not prepend Tesseract's installation directory to `PATH`: some Tesseract
bundles include GTK DLLs that conflict with WeasyPrint. Keep it later in `PATH`.

For GitHub CLI, the winget package ID is `GitHub.cli`; `GitHub.GitHubCLI` does not
exist. After authenticating, run `gh auth setup-git` so Git uses the GitHub CLI
credential helper.

### 2. Create a project

```bash
cvkit init my-cv
```

This creates a project with:

```text
my-cv/
├── cv_data.py          # edit this: the CV data model
├── AGENTS.md           # project-specific editing rules
├── README.md           # project instructions
├── .gitignore          # generated output and Python cache exclusions
├── assets/             # photo, signature, and other assets
└── research/
    ├── sources.md      # source register for claims and guidance
    └── verification.md # facts that still need verification
```

Edit `my-cv/cv_data.py` with real, verifiable facts. The file defines `cv` and may
also define `cv_en` or another translated CV plus a `timeline` for the diagram.

### 3. Build and inspect

```bash
cvkit build my-cv -o out
cvkit qa out --directory my-cv --expect-pages 2
```

Use `--directory my-cv` so QA can compare the generated files with the project's
model and forbidden-field rules. The `--expect-pages` value applies to ATS files;
other checks still run for every recognised output.

### 4. Review the output

Generated files are written to `out/`. Before sending a CV, inspect the DOCX/PDF
variants and resolve every blocking QA error. Warnings identify checks that still need
human or visual review.

## Command reference

All commands can be run as the installed `cvkit` executable or as `python -m cvkit`.
Run `cvkit --help` or `cvkit <command> --help` for the current options.

| Command | Purpose | Example |
|---|---|---|
| `doctor` | Reports available Word, PDF, HTML, text, and diagram backends. | `cvkit doctor` |
| `init` | Creates a new person project. | `cvkit init my-cv --force` |
| `build` | Builds the complete DOCX/PDF set. | `cvkit build my-cv -o out` |
| `qa` | Checks generated files; errors block, warnings do not. | `cvkit qa out --directory my-cv --expect-pages 2` |
| `update` | Analyses source documents and creates a reviewed update. | `cvkit update my-cv old-cv.pdf -o out` |
| `diagram` | Renders the optional career timeline. | `cvkit diagram my-cv -o out --name timeline.png` |
| `html` | Renders the HTML variant and optional PDF. | `cvkit html my-cv -o out --designed` |
| `single` | Builds one part without the full set. | `cvkit single ats my-cv -o out` |

### `build` options

```text
-o, --output PATH                    output directory, default: out
--no-pdf                             write DOCX files without PDF conversion
--text                               also write plain-text files for DOCX parts
--backend {auto,word,docx2pdf,libreoffice}
--prefix STEM                        override the output filename stem
--normalize-pdf                       rewrite produced PDFs with Ghostscript
```

With the default `auto` backend, PDF export uses the first available capability in
this order: Microsoft Word, `docx2pdf`, then LibreOffice. Use `--no-pdf` when only
DOCX files are needed or when no PDF backend is installed.

### `qa` checks

`cvkit qa` checks the generated files for:

- expected page counts for ATS files;
- a real selectable PDF text layer;
- printable-area overflow;
- tables, floating frames, and images that would break ATS parsing;
- required fields and forbidden personal data in portal variants;
- model errors such as malformed email addresses or unsupported claims.

Some checks are warnings because they require visual or source review, such as contrast,
scale-of-gray output, and provenance completeness.

### `single` parts

The accepted part names are:

```text
ats designed motivation letters appendix notes
```

`notes` is a reserved internal part. The normal `build` command also creates master
and fascicolo documents in addition to the public variants.

### `html` and `diagram`

`cvkit html` writes the HTML templates and, unless `--no-pdf` is used, converts them
to PDF with WeasyPrint. Use `--designed` for the designed layout. Add
`--normalize-pdf` to pass the PDF through Ghostscript.

`cvkit diagram` needs Mermaid CLI (`mmdc`) and writes `timeline.png` by default. Use
`--title` to change the diagram heading and `--name` to change the filename.

## What `build` produces

The exact filenames use the surname-first stem derived from `cv_data.py`:

| Output | Use |
|---|---|
| `*_CV_ATS.docx` and `.pdf` | Single-column portal version without photo, tables, or other ATS-hostile layout |
| `*_CV_DESIGNED.docx` and `.pdf` | Print and direct-delivery version with deliberate visual hierarchy |
| `*_CV_ATS_<lang>.docx` and `.pdf` | Translated ATS version when a translated data object exists |
| `*_CV_MOTIVATION.pdf` | Interview or agency presentation document |
| `*_CV_LETTERS.pdf` | Application-letter output |
| `*_CV_APPENDIX.pdf` | Contract, qualification, and portal-form details |
| `*_CV_Master.docx` | Complete editable document, including reserved notes |
| `*_CV_Fascicolo.docx` and `.pdf` | Shareable bundle without reserved notes |
| `*.txt` | Plain-text export when `--text` is supplied |

The generated data is not a second source of truth. Change `cv_data.py`, rebuild, and
run QA again.

## Update a CV from source documents

Use `cvkit update` when someone provides an old CV, work-history document, training
certificate, or other supporting text. The flow is offline and deterministic: it extracts
text and signals, proposes only values present in the sources, and never edits
`cv_data.py` automatically.

Install the required extras first:

```bash
python -m pip install -e ".[qa,html]"
```

Run the proposal phase:

```bash
cvkit update my-cv old-cv.pdf work-history.docx -o out
```

Supported sources are `.docx`, `.docm`, `.doc`, `.odt`, `.rtf`, `.html`, `.htm`,
`.pdf`, `.md`, `.txt`, and image files (`.png`, `.jpg`, `.jpeg`, `.tif`, `.tiff`,
`.bmp`, `.webp`). Pandoc handles text and markup formats; LibreOffice handles legacy
Office formats; scanned PDFs and images use Tesseract OCR. Add `--normalize-pdf` to
rewrite the updated PDF with Ghostscript. The command writes:

```text
my-cv/research/
├── extracted/<source-id>.md # verbatim text, signals, media type, SHA-256
├── suggestions.json         # structured proposals with provenance
├── suggestions.md           # readable proposal report
└── final-content.json       # applied CV snapshot

out/<stem>_CV_UPDATED.html
out/<stem>_CV_UPDATED.pdf
```

Review `research/suggestions.json`. Each proposal has a `source_id` and one of these
statuses:

- `PROPOSED`: extracted but not approved;
- `ACCEPTED`: approved for application;
- `REJECTED`: explicitly excluded.

After reviewing and changing only the intended statuses to `ACCEPTED`, apply them:

```bash
cvkit update my-cv --apply -o out
```

Only accepted supported fields are applied. The command rejects missing, unsupported,
empty, corrupt, or unreadable documents with an explicit error. A PDF source requires
`cvkit[qa]`; the final PDF output always requires `cvkit[html]`.

## Project and package structure

```text
src/cvkit/
├── model.py        # CV data classes and content validation
├── variants.py     # ATS, designed, motivation, letters, appendix, notes parts
├── builder.py      # DOCX assembly and complete build plan
├── exporters.py    # PDF, text, normalization, and engine discovery
├── html_render.py  # HTML templates and WeasyPrint PDF conversion
├── ingest.py       # source extraction, external converters, OCR, and reviewed updates
├── qa.py           # generated-file QA gates and warnings
├── guide.py        # Italian/European channel and print guidance
├── theme.py        # typography, colors, and layout tokens
├── docx_kit.py     # DOCX layout helpers
├── diagrams.py     # Mermaid timeline rendering
├── cli.py          # command-line interface
└── templates/      # HTML and CSS templates packaged with the project

tests/              # build, CLI, rendering, ingestion, model, and QA tests
scripts/             # repository checks such as the PII guard
docs/knowledge/      # source-backed ATS, print, and CV guidance
docs/architecture.md# data flow and module boundaries
docs/cross-platform.md # operating-system and PDF backend notes
examples/demo/      # synthetic CV used for demonstrations and CI
odd/tasks/          # tracked implementation specifications and verification logs
```

## Development checks

Install development dependencies, then run the same checks used during implementation:

```bash
python -m pip install -e ".[all,dev]"
python -m pytest -q
ruff check src tests
python -m compileall -q src tests
python scripts/check_no_pii.py src
python scripts/check_no_pii.py docs
```

The repository-wide scan also sees intentional synthetic phone/tax-code fixtures in
`tests/` and checked-out research worktrees, so use the narrower `src` and `docs`
scans for the release check unless you are deliberately auditing fixtures too.

Build the synthetic demo without requiring a PDF backend:

```bash
python examples/demo/build.py --no-pdf
```

To exercise the complete demo, including PDF export:

```bash
python examples/demo/build.py
```

CI runs the test and demo checks on supported Python versions across Ubuntu, macOS,
and Windows, plus the LibreOffice PDF matrix and a Linux external-engines job. See
[`.github/workflows/ci.yml`](.github/workflows/ci.yml).

## Further reading

- [Architecture](docs/architecture.md): how structured data becomes each document.
- [Cross-platform notes](docs/cross-platform.md): Word, `docx2pdf`, LibreOffice, and
  WeasyPrint setup by operating system.
- [Knowledge base](docs/knowledge/): source-backed Italian, European, ATS, and print
  guidance.
- [Contribution guide](CONTRIBUTING.md): repository checks and development conventions.
- [Agent instructions](AGENTS.md): repeatable rules for creating and reviewing new CV projects.
- [Agent workflow docs](docs/agents/): issue, triage, and domain-document conventions.
- [Reusable skills](skills/): CV engineering and visual document-review guidance.

## Licence

Code: [MIT](LICENSE). Knowledge documents in `docs/knowledge/`: [CC BY 4.0](LICENSE-docs).
