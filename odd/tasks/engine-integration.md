# External conversion engines
Branch: `feature/person-cv-init-scaffold`. This feature installs and integrates verified conversion engines without changing existing default routes.
Source of truth: this document plus the repository code; generated engine binaries stay outside Git.

## Specs

- S1: User exact objective: "Migliora il repository `cv-kit` installando e integrando gli engine elencati."
- S2: User exact analysis requirement: "Leggi README, configurazioni, dipendenze, pipeline di conversione, test e documentazione."
- S3: User exact integration requirement: "Installa soltanto le dipendenze necessarie, seguendo le convenzioni del progetto."
- S4: User exact engine list: "Pandoc: Markdown, DOCX, HTML, RTF." "LibreOffice + Java: formati Office e OpenDocument meno comuni." "Tesseract: OCR per CV o documenti scansionati." "WeasyPrint: HTML verso PDF." "Ghostscript: normalizzazione e conversione PDF."
- S5: User exact compatibility requirement: "Mantieni il comportamento attuale per i formati già supportati."
- S6: User exact failure requirement: "Gestisci le dipendenze mancanti con errori chiari."
- S7: User exact verification requirement: "Esegui i test pertinenti e verifica ogni engine con un caso rappresentativo."
- S8: User exact reporting requirement: "Riporta file modificati, dipendenze installate, comandi eseguiti, test completati e limitazioni."

## Tasks

- T1 (S1-S3): Record system/Python dependencies and install only verified local packages. Route: apt/uv/CI/docs. Commits: `c97058d`, `f2bac05`, `2d1f103`.
- T2 (S4-S6): Extend engine discovery and doctor reporting through the existing executable/import abstraction. Commits: `c97058d`, `2d1f103`.
- T3 (S4-S6): Integrate external document extraction, OCR fallback, and optional PDF normalization without changing default routes. Commits: `c97058d`, `2d1f103`.
- T4 (S4-S8): Add representative tests, update docs/CI, run platform-appropriate checks, and record limitations. Commits: `c97058d`, `f2bac05`, `2d1f103`.

## Log

- L5: Follow-up independent verifier passed the fixes at `2d1f103`: 89 tests, Ruff, compileall, CI YAML/install-line parsing, real engine smoke checks, and clean engine-slice diff checks. Remaining evidence gaps are hosted GitHub Actions and native Windows/macOS execution; the branch-wide diff check still finds the pre-existing whitespace at `odd/tasks/qa-gates-generateable.md:32`.

- L4: Independent verifier found three issues: the CI editable install lacked the leading dot, HTML normalization wrote an output before checking Ghostscript, and OCR provenance hardcoded `ita+eng`. Fixed in the follow-up slice, with 89 tests, Ruff, compileall, CI YAML parsing, and changed-file diff checks passing.

- L3: Work-unit boundary: `c97058d` contains the source integration and tests (398 authored changed lines); the documentation/CI/task-record slice follows separately. The repository's cumulative feature branch is larger because it includes earlier authorized work units.

- L2: Verified on the local Linux host: `uv run python -m pytest -q` passes (87 tests); the representative engine script passes Pandoc, LibreOffice, Java, Tesseract image OCR, Tesseract scanned-PDF OCR, WeasyPrint, and Ghostscript; `cvkit build examples/demo -o <temp> --normalize-pdf` and `cvkit update <temp-project> <rtf> -o <temp-out> --normalize-pdf` both complete successfully. Mermaid is unavailable and remains an existing optional skip.

- L1: "## Obiettivo

Migliora il repository `cv-kit` installando e integrando gli engine elencati.

## Analisi preliminare

Lavora nella directory `cv-kit`.

Leggi README, configurazioni, dipendenze, pipeline di conversione, test e documentazione.

Individua l’astrazione esistente per gli engine e riutilizzala.

Verifica i riferimenti `fast anythinf`, `rust enything` e `caowndonroima se cinsonoa ggiornamentindinqeustindue da ishtalalre`.

Cerca questi riferimenti nel repository e nel sistema.

Non inventare pacchetti o aggiornamenti non verificabili.

## Integrazione

Installa soltanto le dipendenze necessarie, seguendo le convenzioni del progetto.

Integra questi engine più utili per `cv-kit`:

- Pandoc: Markdown, DOCX, HTML, RTF.
- LibreOffice + Java: formati Office e OpenDocument meno comuni.
- Tesseract: OCR per CV o documenti scansionati.
- WeasyPrint: HTML verso PDF.
- Ghostscript: normalizzazione e conversione PDF.

Collega ogni engine al flusso esistente.

Mantieni il comportamento attuale per i formati già supportati.

Gestisci le dipendenze mancanti con errori chiari.

Aggiorna configurazioni, test e documentazione necessaria.

Evita modifiche non correlate.

## Verifica e output

Esegui i test pertinenti e verifica ogni engine con un caso rappresentativo.

Riporta file modificati, dipendenze installate, comandi eseguiti, test completati e limitazioni."
