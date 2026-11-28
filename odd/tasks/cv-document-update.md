# Feature: document-driven CV update flow
Objective: add a deterministic, provenance-preserving flow that reads user documents, records extracted evidence and suggestions separately, and builds the final CV PDF through the existing cv-kit pipeline.
Branch: feature/person-cv-init-scaffold. Delivery: one reviewable work unit per implementation slice; runner: `uv run --with pytest --with pymupdf python -m pytest -q`.

## Specs

### S1 — User objective
> Progetta e implementa in `cv-kit` un flusso per aggiornare il CV dell'utente tramite analisi dei suoi documenti.

### S2 — User requirements
> - Permetti all'utente di fornire i documenti utili all'aggiornamento del suo CV.
> - Analizza i documenti e ricava informazioni pertinenti, senza inventare dati.
> - Genera approfondimenti e migliorie applicabili al CV.
> - Produci il CV finale in formato PDF.
> - Basa struttura, contenuti e suggerimenti sulle best practices e linee guida italiane ed europee.
> - Considera anche le indicazioni dei principali siti e professioni di consulenza che aiutano a cercare lavoro.
> - Mantieni separati dati estratti, suggerimenti e contenuto finale.
> - Gestisci errori, documenti illeggibili e informazioni mancanti in modo chiaro.
> - Conserva il comportamento esistente non coinvolto da questa modifica.

### S3 — User verification
> Esegui i test disponibili e aggiungi quelli necessari per il flusso principale. Verifica analisi dei documenti, generazione dei miglioramenti e creazione del PDF.

### S4 — User output
> Fornisci una breve relazione con:
> - file modificati;
> - flusso implementato;
> - test eseguiti e risultati;
> - limiti, assunzioni o parti non verificabili.

## Tasks

- T1 [parent, done] Reconcile existing CLI, model, document readers, guide, PDF exporters, and knowledge sources. Specs: S1-S4. Commit: n/a.
- T2 [parent, done] Implement deterministic document extraction with clear unsupported/unreadable errors. Specs: S2, S3. Commit: 5d20a80.
- T3 [parent, done] Persist extracted evidence and suggestions separately with provenance and no automatic writes to `cv_data.py`. Specs: S2. Commit: 5d20a80.
- T4 [parent, done] Wire the existing Italian/European guidance and final PDF build into the user-facing flow. Specs: S2, S3. Commit: 04778fd.
- T5 [parent, done] Add public-interface tests and documentation while preserving existing commands. Specs: S2-S4. Commit: 04778fd.
- T6 [parent, done] Run focused/full verification, independent review if required, and record limits. Specs: S3-S4. Commits: 3ef9808, 7311b49.

## Log

- L1: Dimminsolo se ipoteticanente riuscisismo a far fare agigrnar ei cv esefuendi analisi de docunento dell'utebte che vuole aggirnar eil suo cv e che su queindociennti possa creasi apoeofodnimenti e migliore con generaione finale del pdf cv secondo le. Ets roacties e lemlinee guoda itaoiane ed eurooee e dei prkkcopali siti e profesisoni dincnsilenza che aiutato a cercarelavoror
- L2: User authorized implementation with the objective, context, requirements, verification, and output contract recorded verbatim in S1-S4.
- L3: T2-T4 implementation is present in `src/cvkit/ingest.py` and `cvkit update`: deterministic TXT/MD/DOCX/PDF extraction, structured suggestions with source IDs and statuses, separate final-content snapshot, existing Italian/European guide references, and HTML/WeasyPrint PDF output. Focused ingest and CLI tests pass; Ruff is clean.
- L4: T5 added `tests/test_ingest.py`, CLI flow/error coverage, README usage, architecture boundaries, and the `update` command help. Full local Python verification and an explicit `--apply` flow pass; no existing `cv_data.py` is modified by the update command.
- L5: Work was split into reviewable slices: core extraction/artifacts/tests in `5d20a80` (534 authored lines), then CLI/docs/tests in `04778fd` (152 authored lines). The feature document is carried by the CLI/docs slice.
- L6: Independent verification found a real phone extraction defect: `\\s` crossed line boundaries into following year ranges. Commit `3ef9808` changes the regex to horizontal whitespace, adds a regression test, documents the WeasyPrint/PyMuPDF prerequisites, and adds CLI `--apply` coverage.
- L7: After the correction, the local suite passes with 79 tests, Ruff and compileall pass, and Debian 13 / Fedora 42 containers previously passed package installation, the full suite, demo build, and `cvkit update`. Windows-native verification remains unavailable from this Linux Docker host.
- L8: Final review also identified malformed hand-edited suggestion JSON as an error path; `7311b49` now reports non-array JSON clearly, and the added regression test covers it.
- L9: Final verification passed with 79 tests, Ruff, compileall, `uv lock --check`, and `git diff --check`. Independent review passes S1-S4. Windows-native execution remains unavailable; Linux container evidence was recorded before the final small validation-only correction.

## Design decisions

- Input is a CLI command accepting paths to `.docx`, `.pdf`, `.md`, and `.txt` documents.
- Extraction is deterministic and offline; it records verbatim text and metadata, never claims inferred facts as facts, and never calls a network service during build.
- Suggestions are structured proposals with source IDs and `PROPOSED` status. The command never edits `cv_data.py`; a human promotes accepted content.
- Existing `guide.py` is the runtime source for Italian/European channel, print, and checklist guidance. This command renders its final PDF through the existing HTML/WeasyPrint route; Word/LibreOffice export remains available through the existing `build` command.
- The final PDF is rendered through the existing HTML/WeasyPrint route, not the Word/LibreOffice `export_pdf` backends; `cvkit[html]` is required for this command's PDF output.
- PDF input requires the existing `cvkit[qa]` PyMuPDF extra; missing optional capability is reported clearly rather than silently treated as an empty document.
