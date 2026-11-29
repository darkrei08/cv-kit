# Source-backed knowledge-document research
Branch: `feature/person-cv-init-scaffold`. This task updates reusable knowledge documents only after checking current primary sources; it does not change application code or process real personal data.
Source of truth: this document, cited primary sources, current repository files, and observed verification commands.

## Specs

- S1: "Sarebbe utile anche seguire delle ulteriori ricerche approfondite rispetto allo stato attuale del progetto per incrementare e migliorare questi documenti di riferimento che poi l'LM deve generare analizzando i documenti della persona e quindi il suo Cv ecco l'alisi di documenti che puoi migliorare, analizzando online con il Data Source Stack ulteriori evidenze e best practice e consigli e suggerimenti."
- S2: "ats-constraints.md"
- S3: "career-change-and-age.md"
- S4: "cv-standards-europe-2026.md"
- S5: "cv-standards-italy-2026.md"
- S6: "design-principles-for-documents.md"
- S7: "sources.md"
- S8: "typography-and-print.md"

## Tasks

- T1 (S1-S8): Research current primary-source guidance and repository-specific gaps for ATS parsing, career changes and age, European/Italian channels, document design, typography/print, and source governance. Route: read-only research. Commit: d60d1b0 (source review artifact).
- T2 (S2-S8): Update only the seven named knowledge documents with source-backed decisions, explicit uncertainty, and practical generation/verification rules. Route: documentation implementation. Commit: a414ee3.
- T3 (S1-S8): Validate links, Markdown structure, source traceability, and repository checks; record skipped or unavailable evidence honestly. Route: documentation verification. Commit: a414ee3 (post-change verification run).

## Log

- L2: A three-agent primary-source review was completed through the available research workflow. The first synthesis attempt was discarded because its prompt passed literal placeholders; the corrected run produced `artifacts/research/knowledge-docs-source-review-v2.md` with 55 distinct URLs from the reports, source classes, conflicts, retrieval limits, and a prioritized map to all seven target documents. Key verified corrections include Indeed guidance drift, the wrong Garante citation boundary, current Europass language count, ASR 59/CSR 2025 training wording, WCAG2ICT scope, PDF/A/PDF/UA separation, and typography arithmetic. The named Data Source Stack skill was unavailable; no real personal data was used.

- L3: The documentation slice passed before commit: all 79 unique URLs in the eight `docs/knowledge/*.md` files were present in the manual source register, the generated-register claim and stale links were removed, `git diff --check` passed, Ruff passed, compileall passed, and all 89 tests passed. The seven named files now distinguish vendor-specific evidence, project rules, heuristics, and `UNVERIFIED` claims. The research artifact and source changes intentionally remain documentation-only.

- L4: Post-change verification repeated after `a414ee3`: URL register PASS, `git diff --check` PASS, Ruff PASS, compileall PASS, and pytest PASS (89 tests). No application source changed; the named Data Source Stack skill remained unavailable and is reported rather than invented.

- L1: "Sarebbe utile anche seguire delle ulteriori ricerche approfondite rispetto allo stato attuale del progetto per incrementare e migliorare questi documenti di riferimento che poi l'LM deve generare analizzando i documenti della persona e quindi il suo Cv ecco l'alisi di documenti che puoi migliorare, analizzando online con il Data Source Stack ulteriori evidenze e best practice e consigli e suggerimenti.
ats-constraints.md
career-change-and-age.md
cv-standards-europe-2026.md
cv-standards-italy-2026.md
design-principles-for-documents.md
sources.md
typography-and-print.md"
