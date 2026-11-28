# Platform and GitHub Actions verification
Branch: `feature/person-cv-init-scaffold`. This feature validates the existing platform claims, documents the demonstration path, records stepwise evidence, and publishes the verified branch.
Source of truth: this document plus repository code, workflow files, and observed command output.

## Specs

- S1: User exact objective: "Verifica la piattaforma e GitHub Actions nel progetto `cv-kit`."
- S2: User exact demonstration requirement: "Esegui la `dimolemtaizone` step by step e rendi visibile l’avanzamento."
- S3: User exact repository requirement: "Lavora nella directory `cv-kit`."
- S4: User exact inspection requirement: "Leggi prima README, configurazione, workflow in `.github/workflows` e stato Git."
- S5: User exact verification requirement: "Verifica la piattaforma esistente e i controlli disponibili."
- S6: User exact Actions requirement: "Analizza e valida ogni GitHub Action rilevante."
- S7: User exact progression requirement: "Procedi con passaggi piccoli e indipendenti."
- S8: User exact commit requirement: "Crea un commit locale per ogni passaggio significativo."
- S9: User exact stability requirement: "Mantieni il progetto funzionante dopo ogni commit."
- S10: User exact delivery requirement: "Prima del push, controlla diff, log, branch e working tree."
- S11: User exact publication requirement: "Pusha tutti i commit sul repo remoto corretto."
- S12: User exact honesty requirement: "Non simulare il push se permessi o configurazione lo impediscono."

## Tasks

- T1 (S1-S6): Inspect repository scope, platform claims, CI jobs, remote, branch, and the operational meaning of `dimolemtaizone`. Route: read-only exploration. Commit: `4c70abf`.
- T2 (S5-S7): Run the local Linux checks and the applicable container matrix; validate every CI job structurally and execute GitHub Actions when credentials allow. Commits: `fd6fbe8`, `391c80d`, `51c8c3c`, `77e1d52`, `bf0c309`.
- T3 (S7-S9): Record observed platform evidence and any fixes in small reviewable commits, keeping checks green after each commit. Commits: `4c70abf`, `fd6fbe8`, `391c80d`, `51c8c3c`, `77e1d52`, `bf0c309`.
- T4 (S10-S12): Audit diff/log/branch/worktree, push the complete branch to the verified remote, and report the exact push result and remaining gaps. Commits: `51c8c3c`, `77e1d52`, `35ef9e6`, `bf0c309`, final evidence commit pending.

## Log

- L7: Final GitHub Actions run `46096137535` on SHA `bf0c309` completed successfully. All 12 jobs passed: Ubuntu Python 3.10-3.13, macOS Python 3.10/3.12, Windows Python 3.10/3.12, Ubuntu/macOS/Windows LibreOffice PDF pipelines, and Linux external engines. The only annotations were GitHub's Node.js 20 deprecation notices for checkout/setup-python and macOS runner capacity notices.

- L6: Follow-up GitHub Actions run `46095505947` on SHA `77e1d52` completed successfully. All 12 jobs passed: Ubuntu Python 3.10-3.13, macOS Python 3.10/3.12, Windows Python 3.10/3.12, Ubuntu/macOS/Windows LibreOffice PDF pipelines, and Linux external engines. The only annotations were GitHub's Node.js 20 deprecation notices for checkout/setup-python.

- L1: "Peovedi con verifica piatatforma e github actions e faibtanti commit locale per capire avanzmaneto e dimolemtaizone fatta step bybstep e poi pusha tutta sul roeo"

- L5: GitHub Actions run `46095044287` on pushed SHA `51c8c3c` completed. Linux Python 3.10-3.13 test jobs, Linux external engines, and all three LibreOffice PDF jobs passed. macOS and Windows Python 3.10/3.12 test jobs failed only in WeasyPrint-dependent tests because the hosted runners lacked native `libgobject-2.0-0`; the failure is observable in jobs `140824368117`, `140824368171`, `140824368214`, and `140824368235`. The follow-up keeps those tests honest by skipping them when `weasyprint_available()` is false and documents the native-library requirement.

- L4: Container matrix with repository copied to scratch and `.[dev]` passed for Debian 13, Ubuntu 24.04, Fedora 41, Arch base (Python 3.14), Alpine 3.21, and openSUSE Tumbleweed amd64 pinned to digest `sha256:a79854f3613ce1d56d78a0a7f6e6c538b643d61b9e262b7beb2e2737d7ba72c3`. The exact CI extras command `.[dev,qa,html]` passed on Debian 13, Ubuntu 24.04, and Fedora 41. Arch base exited 139 in native PyMuPDF/WeasyPrint rendering under Python 3.14; Alpine could not build PyMuPDF because the image lacks Python development headers; openSUSE Tumbleweed exited 139 inside WeasyPrint/Harfbuzz. These are recorded platform findings, not converted into unsupported claims.

- L3: Local Linux verification passed on the host: `uv run python -m pytest -q` (89 passed), Ruff, compileall, targeted PII scans for `src` and `docs`, `cvkit doctor`, `examples/demo/build.py --no-pdf`, and the full `examples/demo/build.py` PDF/QA pipeline. Doctor reports LibreOffice, Java, Pandoc, Tesseract, Ghostscript, WeasyPrint, Pillow, and PyMuPDF available; Word and docx2pdf are unavailable as expected on Linux. The demo produced 10 files and all quality checks passed.

- L2: "## Obiettivo

Verifica la piattaforma e GitHub Actions nel progetto `cv-kit`.
Esegui la `dimolemtaizone` step by step e rendi visibile l’avanzamento.
Crea tanti commit locali e pusha tutto sul repo remoto al termine.

## Contesto

- Lavora nella directory `cv-kit`.
- Leggi prima README, configurazione, workflow in `.github/workflows` e stato Git.
- Controlla remote, branch corrente e convenzioni dei commit.
- Usa il repository per chiarire il significato operativo di `dimolemtaizone`.

## Procedura

- Verifica la piattaforma esistente e i controlli disponibili.
- Analizza e valida ogni GitHub Action rilevante.
- Completa il lavoro richiesto senza inventare requisiti.
- Procedi con passaggi piccoli e indipendenti.
- Esegui test, lint, build e controlli disponibili dopo ogni passaggio.
- Crea un commit locale per ogni passaggio significativo.
- Usa messaggi chiari per descrivere ogni commit.
- Mantieni il progetto funzionante dopo ogni commit.
- Prima del push, controlla diff, log, branch e working tree.
- Pusha tutti i commit sul repo remoto corretto.
- Non simulare il push se permessi o configurazione lo impediscono.

## Output

Riporta i passaggi eseguiti, i commit creati, le verifiche effettuate e l’esito del push.
Indica anche eventuali problemi rimasti o controlli non eseguibili."
