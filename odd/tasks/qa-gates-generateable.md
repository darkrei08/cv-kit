# Feature: QA gates for generateable person projects
Objective: implement the resolved QA-gate policy for ticket #7 in cv-kit without changing unrelated variants.
Branch: feature/person-cv-init-scaffold. Delivery: ask-on-risk; runner: `uv run --with pytest python -m pytest -q`.

## Specs

### S1 — Ticket #7
> Decide the mandatory pre-generation checks for a person project, given the accepted decision that personal data appears in every variant. Cover page count, text layer, printable area, forbidden-token behaviour if retained, contrast, greyscale legibility and source verification. State which failures block generation and which only warn.

### S2 — Operator delegation
> trova la migliore soluzione

Assumption selected by the parent from the existing code and the ticket: correctness gates block generation; visual and provenance checks warn until a reliable automatic implementation exists. Existing personal-data policy is preserved; forbidden-token checks apply only to variants where the field is not authorized.

## Tasks

- T1 [parent, done] Reconcile ticket #7 with `qa.py`, `cli.py`, knowledge docs, and existing tests; record the gate policy. Commit: n/a.
- T2 [parent, done] Implement the smallest public QA behavior for blocking correctness failures and non-blocking warnings. Specs: S1-S2. Commit: 38717f3.
- T3 [parent, done] Add public-interface tests and update the QA documentation/help text for the selected policy. Specs: S1-S2. Commit: 38717f3.
- T4 [parent, done] Run focused tests, the full suite, review the work-unit, and resolve #7 with evidence. Specs: S1-S2. Commit: cd3034d (review correction; issue comment posted, issue remains open pending human closure).

## Log

- L1: procedimao coi ticket per implemnatrli step by step

## Obiettivo

Procedi con i ticket disponibili nel progetto `cv-kit` e implementali step by step.

## Contesto

Individua prima i ticket nei file del progetto, nella documentazione e nella configurazione esistente.  
Leggi il codice coinvolto prima di modificare qualsiasi file.

## Requisiti

- Ordina i ticket in base alle dipendenze tecniche.
- Gestisci un solo ticket alla volta.
- Per ogni ticket, riassumi il problema e definisci un piano breve.
- Implementa il piano usando le convenzioni esistenti.
- Esegui i test pertinenti dopo ogni implementazione.
- Correggi gli errori introdotti prima di procedere.
- Non modificare funzionalità non richieste dal ticket.
- Se un ticket è ambiguo o bloccato, segnala il problema e procedi con il successivo.

## Output

Dopo ogni ticket, riporta:

- Ticket completato.
- File modificati.
- Test eseguiti e relativo risultato.
- Eventuali decisioni o blocchi.

Al termine, fornisci un riepilogo di tutti i ticket implementati e dei problemi rimasti.

- L2: User delegated the four QA-gate choices to the parent with the exact response `trova la migliore soluzione`. The parent selected: page count, text layer, printable area, and unauthorized forbidden-token failures block; contrast, greyscale, and source verification warn until reliable automatic checks exist.
- L3: T2 implementation: `qa_cv` now runs `validate(cv, variant="designed")` into the model report, so model errors make `Report.ok` false; non-empty verification notes become warning-level `unverified-claim` findings. Focused `tests/test_qa.py` passed.
- L4: T3 added regression coverage for blocking model errors and warning-only verification notes, documented the block/warn policy in `docs/knowledge/ats-constraints.md`, and exposed the policy in `cvkit qa --help`.
- L5: Independent verification found a real CLI bug: `cmd_qa` did not resolve relative `assets/...` paths before model validation. Commit `cd3034d` fixes this and adds CLI exit-code coverage plus PyMuPDF-backed page-count, text-layer, printable-area, and forbidden-token tests.
- L6: Work-unit slice boundary recorded: commit `38717f3` was 567 authored lines since `origin/main`; correction commit `cd3034d` brought the cumulative branch total to 642 authored lines. The changes are split into focused commits; publishing shape remains a separate decision.
- L7: Final independent verification passed S1 after `cd3034d`. Full verification passed with PyMuPDF: 67 tests, Ruff, compileall, and the demo build. Evidence was posted to issue #7 at https://github.com/darkrei08/cv-kit/issues/7#issuecomment-7225702007. Issue #7 remains open because human approval is required before closure.
