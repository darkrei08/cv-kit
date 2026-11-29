# Cross-platform notes

The pipeline has one genuinely platform-specific step: producing a PDF from a
`.docx`. Everything else — reading the data, building the document, checking the
result — is pure Python and behaves identically everywhere.

## What each system needs

### Building documents (all systems)

```bash
python -m pip install -e .
```

Requires Python 3.10 or newer, `python-docx` and `pillow`. Nothing else.

### Quality checks (all systems)

```bash
python -m pip install -e ".[qa]"
```

Adds PyMuPDF, which is what measures page counts, the text layer and the printable
area. Without it the checks that need a rendered page are reported as skipped — never
as passed.

### PDF export, best fidelity

These are alternative PDF backends, not setup prerequisites:

| System | Backend | What to install |
|---|---|---|
| Windows | `word` (Word through COM, driven by PowerShell) | Microsoft Office, if available |
| Windows / macOS | `docx2pdf` | `pip install "cvkit[pdf]"` and Microsoft Word, if available |
| all | `libreoffice` | see below, if an office-compatible DOCX route is needed |

`cvkit build` probes the backends in that order and uses the first one that works.
`cvkit doctor` prints which ones this machine has. On Linux, LibreOffice is the
supported PDF backend; Word and `docx2pdf` are not expected to work there. The
Python build, QA checks, and HTML route do not require Microsoft Office or LibreOffice.

If a native Linux package is not available, the Flatpak build is a supported
alternative:

```bash
flatpak install flathub org.libreoffice.LibreOffice
```

Expose `flatpak run org.libreoffice.LibreOffice` as a `soffice` command on `PATH`
so `cvkit` can discover it. Keep the output PDF under the project or home directory,
not `/tmp`: the exporter creates LibreOffice's temporary conversion directory beside
the destination PDF so the Flatpak can access it.

### PDF export, without any office suite

```bash
# Debian, Ubuntu, Mint, Pop!_OS, Kali
sudo apt update && sudo apt install libreoffice-writer

# Fedora, RHEL, CentOS Stream, Rocky, AlmaLinux
sudo dnf install libreoffice-writer

# Arch, Manjaro, EndeavourOS, Garuda
sudo pacman -S libreoffice-fresh

# openSUSE
sudo zypper install libreoffice-writer

# Alpine
apk add libreoffice

# macOS (Homebrew)
brew install --cask libreoffice

# Windows
winget install TheDocumentFoundation.LibreOffice
choco install libreoffice-fresh
```

LibreOffice pagination is very close to Word's but not guaranteed identical. That is
why the quality checks re-measure the produced PDF instead of trusting the source
document: `cvkit qa` reports the actual page count per file whatever engine produced
it.

### Plain-text export for web forms

```bash
# macOS
brew install pandoc
# Debian / Ubuntu
sudo apt install pandoc
# Fedora
sudo dnf install pandoc
# Arch
sudo pacman -S pandoc
# Windows
winget install JohnMacFarlane.Pandoc
```

Pandoc is optional: without it, `cvkit` falls back to a built-in extractor that reads
paragraphs and table cells with `python-docx`. The output is slightly plainer and
still correct.

### Source conversion and OCR

`cvkit update` accepts DOCX, DOCM, legacy DOC, ODT, RTF, HTML, Markdown, text, PDF,
and common image files. Pandoc handles markup and RTF/ODT sources when available;
LibreOffice handles legacy Office files and is the fallback for ODT. Install both on
Debian/Ubuntu with:

```bash
sudo apt install pandoc libreoffice-writer default-jre-headless
```

Scanned PDFs and image sources are rasterized with PyMuPDF and read by Tesseract.
Install the executable and the Italian language data when processing Italian CVs:

```bash
sudo apt install tesseract-ocr tesseract-ocr-ita
```

The extracted artifact records that OCR was used. OCR output is evidence for review,
not an automatically verified CV fact.

### PDF normalization

Ghostscript is optional. It is not inserted into the default PDF route because it can
rewrite metadata and pagination. Use it explicitly after a successful export:

```bash
sudo apt install ghostscript
cvkit build my-cv -o out --normalize-pdf
cvkit html my-cv -o out --normalize-pdf
cvkit update my-cv source.pdf -o out --normalize-pdf
```

`cvkit doctor` reports Java, Pandoc, LibreOffice, Tesseract, Ghostscript, and
WeasyPrint separately. Java is advisory: LibreOffice Writer conversions do not always
need it, while some LibreOffice filters do.

### The HTML variant

```bash
python -m pip install -e ".[html]"
```

Use `--normalize-pdf` on `cvkit html` when a Ghostscript-normalized PDF is required.
Ghostscript is optional and is not part of the default HTML or DOCX/PDF route.

WeasyPrint needs system libraries on Linux:

```bash
# Debian / Ubuntu
sudo apt install libpango-1.0-0 libpangoft2-1.0-0 libcairo2
# Fedora
sudo dnf install pango cairo
# Arch
sudo pacman -S pango cairo
# macOS
brew install pango libffi
```

The Python extra does not install the native Pango/GObject libraries. On a machine
where they are missing, `cvkit doctor` reports WeasyPrint as unavailable and the
HTML-dependent tests are skipped; the DOCX/PDF LibreOffice route remains separate.
Install the native libraries first when the HTML-to-PDF route is required, following
WeasyPrint's platform-specific installation instructions.

On Windows, WeasyPrint 70 requires a GTK3 runtime. Set
`WEASYPRINT_DLL_DIRECTORIES` to the GTK3 directory containing the runtime DLLs before
running Python, for example in PowerShell:

```powershell
$env:WEASYPRINT_DLL_DIRECTORIES = "C:\path\to\GTK3\bin"
```

Do not prepend the Tesseract installation directory to `PATH`. Some Tesseract bundles
ship GTK DLLs that conflict with WeasyPrint; keep Tesseract later in `PATH` instead.
If PyMuPDF fails to import because VC++ runtime DLLs are missing, install the
`msvc-runtime` Python package. These are Windows runtime fixes, not additional cv-kit
features.

For the verified Windows setup, the GitHub CLI winget ID is `GitHub.cli`;
`GitHub.GitHubCLI` does not exist. After authentication, run `gh auth setup-git` to
configure Git as a GitHub CLI credential helper.

The optional Windows engines were intentionally not treated as prerequisites. In the
verified setup, LibreOffice with `--scope user` had no applicable installer; Microsoft
Office was unavailable without a licence, and the available Ghostscript and Temurin
JDK installation paths required elevation. `cvkit` does not require any of them for
its Python build, QA, or WeasyPrint HTML route.

### Timeline diagrams

```bash
npm install -g @mermaid-js/mermaid-cli
npx -y puppeteer browsers install chrome   # if no browser is installed
```

Mermaid CLI drives a headless browser. On a machine with no Chromium-family browser
(a bare Windows server, for instance), `npx puppeteer browsers install chrome`
downloads one into the user cache; `cvkit diagram` writes the Puppeteer configuration
file it needs and finds the browser automatically.

## Paths

Two details that bite on Windows and are handled in the code:

- **Mermaid configuration.** JSON does not accept unescaped backslashes, so a
  `C:\...\chrome.exe` path written naively makes Mermaid CLI fail with a JSON error.
  `cvkit.diagrams.write_puppeteer_config` writes forward slashes, which Node accepts
  on every system.
- **`/tmp` in a Unix shell on Windows.** Git Bash turns `/tmp/x` into `C:\tmp\x`. Tools
  that resolve paths themselves, like `anydoc`, then fail. Pass project-relative or
  explicit Windows paths instead.

## Fonts

The ATS variant uses Arial and the designed variant uses Calibri with Georgia for
headings. Word has all three. LibreOffice substitutes them if they are absent:

```bash
# Debian / Ubuntu
sudo apt install ttf-mscorefonts-installer fonts-liberation
# Fedora
sudo dnf install mscorefonts liberation-sans
# macOS
brew install --cask font-arial font-calibri
```

Liberation Sans is metric-compatible with Arial, so pagination barely moves. If a
document must look identical on a machine without Microsoft fonts, install them, or
accept the substitution — the quality checks will tell you if the page count changed.

## Continuous integration

`.github/workflows/ci.yml` runs three jobs:

- **test**: unit tests and a document-only build on Ubuntu, macOS and Windows across
  Python 3.10 to 3.13. No office suite, so it is fast and always runs. HTML-dependent
  tests skip when the runner lacks WeasyPrint's native Pango/GObject libraries.
- **office**: installs LibreOffice on all three systems and runs the full pipeline,
  including the page-count checks, then uploads the produced files as artifacts. This
  is the job that proves the cross-platform DOCX/PDF claim.
- **engines**: installs Pandoc, LibreOffice, Java, Tesseract, Ghostscript, and the
  Python QA/HTML extras on Ubuntu, then runs the engine-backed tests and full demo.

Word cannot be installed on a hosted runner, so the Word backend is exercised only on
a developer machine. The LibreOffice backend is the portable one and is what CI
verifies on every system. The external engine job covers the Linux-only system-engine
integration path.
