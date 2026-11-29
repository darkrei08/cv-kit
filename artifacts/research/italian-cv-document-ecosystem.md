# Italian CV and person-document ecosystem research

Date: 2026-11-28
Repository under test: `cv-kit`
Method: authenticated `gh search`/`gh api` for GitHub state, official Italian public sources for legal and document semantics, and no repository changes to application code.

## Executive conclusion

No mature Italian open-source project was found that safely combines all of these capabilities in one product:

- CV generation and job-market tailoring;
- payslip/cedolino analysis;
- C2 storico/percorso lavoratore extraction;
- INPS contribution-history extraction;
- certifications, skills, soft skills, and disability-aware document handling;
- legal-source citations and human approval before a claim reaches the CV.

The useful ecosystem is composable. `cv-kit` should remain the CV and evidence-review core, while it can borrow small, source-attributed practices from Italian projects. It should not copy their whole applications, send personal documents to third-party LLMs by default, or present payroll/pension/legal calculations as professional advice.

## GitHub candidates found

### 1. `MarcoLP1822/elabodati`

- URL: https://github.com/MarcoLP1822/elabodati
- Description: Italian application for analysis of financial statements, previdenza, and tax planning from PDFs.
- Evidence:
  - `README.md` lists PDF classification, estratti contributivi, cedolini paga, a contributive parser, an AI agent, and an MCP server.
  - `parsers/contributivo_parser.py` has a dedicated `ContributivoParser` that extracts the person identifier, pension fund, annual contributions, accumulated amount, and contribution years.
  - `core/security.py` validates allowed roots, extensions, paths, file sizes, and Windows-reserved filenames.
  - `config.py` defines maximum upload size, maximum files, agent iteration limits, and upload/output retention hours.
- License: GitHub reports no license. Treat the code as non-reusable until the author grants permission.
- Reusable practice: document classification, domain-specific parsers, path validation, upload limits, retention policy, and MCP boundary.
- Do not reuse: code, prompts, fiscal constants, or agent architecture without license and legal review. Its README requires an Anthropic API key and its scope is financial analysis, not CV evidence governance.

### 2. `openaccountants/openaccountants`

- URL: https://github.com/openaccountants/openaccountants
- Description: open tax skills for AI with jurisdiction-specific material and citations.
- Evidence:
  - `agent-skills/italy-payroll/SKILL.md` declares `jurisdiction: IT`, a tax year, `last_updated`, triggers, scope boundaries, source URLs, and a professional-review disclaimer.
  - `packages/italy/it-inps-contributions.md` separates employees, gestione separata, artigiani, commercianti, and professional funds instead of collapsing them into one rule.
  - The Italian payroll skill cites Normattiva, Agenzia delle Entrate, and INPS sources alongside each rate or threshold.
- License: code AGPL-3.0-or-later; guide content uses the OpenAccountants Guide License v1.0.
- Reusable practice: jurisdiction/year/source metadata, out-of-scope declarations, per-claim citations, and mandatory human-professional review.
- Do not copy into MIT `cv-kit` without a license decision. Use the structure as a design reference or link to the original material.

### 3. `legalize-dev/legalize-it`

- URL: https://github.com/legalize-dev/legalize-it
- Description: Italian legislation in Markdown, versioned in Git from Normattiva.
- Evidence:
  - `README.md` records the official source, URN/API strategy, `codiceRedazionale`, temporal validity, and one-file-per-act structure.
  - `LICENSE` states that the legislative data are public domain official texts and warns that automated reproduction is not an official verified legal text.
- License: pipeline MIT; official legislative data public domain under the repository's stated basis.
- Reusable practice: immutable source register, effective-date/version tracking, per-claim source references, and explicit “not an official legal opinion” wording.
- Safe adoption: link or ingest official sources with attribution and retrieval/effective dates; do not silently freeze law in prompts.

### 4. `AChierici84/BustaPagaHelper`

- URL: https://github.com/AChierici84/BustaPagaHelper
- Description: Next.js helper that explains a selected payslip label, using a local glossary first and an LLM fallback.
- Evidence: `README.md` says the user selects a label on the payslip, nearby text is extracted, and an explanation is produced; if no API key is set, the local glossary is used.
- License: GitHub reports no license.
- Reusable practice: field-level explanation, local glossary fallback, and refusal when the selected item is not a valid label.
- Do not copy code. Adopt only the interaction pattern and require source citations plus a non-advice disclaimer.

### 5. `gdellapenna/AssistiveGenerativeAI`

- URL: https://github.com/gdellapenna/AssistiveGenerativeAI
- Description: dataset and experiments for LLM-based accessibility work.
- Evidence: `experiments2025/INPS/QI2_Chatgpt.md` and `QI3_Chatgpt.md` document exploratory navigation/questions against INPS services, including work, contributions, and disability-adjacent access concerns.
- License: GitHub reports no license.
- Reusable practice: keep exploratory prompts/results separate from production rules and label them as experiments.
- Do not copy data or prompts into production without license, privacy review, and reproducibility checks.

### 6. `Italian-Builders-Org/DoveVannoINostriSoldi`

- URL: https://github.com/Italian-Builders-Org/DoveVannoINostriSoldi
- Description: Italian public-spending analysis with AI and source links.
- Evidence: GitHub code search found a payslip-related page and `src/lib/sources.ts`, but the product is public-spending analysis, not person-document or CV analysis.
- License: GitHub reports “Other”; no CV/document parser was identified.
- Verdict: not an integration candidate. At most, it illustrates source-linked public-data presentation.

## Search result that matters

Authenticated GitHub searches returned no strong Italian repository for the exact phrases `curriculum parser italiano`, `resume parser Italy`, `cv parser OCR`, `document intelligence italiano`, `consulente del lavoro AI`, or `disabilita lavoro italiano`. Results for `C2 storico` were effectively empty; results for `estratto conto contributivo` were mostly isolated parsers or unrelated content.

This is evidence for a component strategy, not evidence that no private or commercial product exists.

## Official Italian sources and document semantics

- INPS, consultation of the contribution statement: https://www.inps.it/it/it/dettaglio-scheda.it.schede-servizio-strumento.schede-servizi.consultazione-estratto-conto-contributivo-previdenziale-50119.consultazione-estratto-conto-contributivo-previdenziale.html
  - Relevant fields include period, contribution type, days/weeks/months, pay or income, employer, and notes.
- INPS, citizen manual for the separate-management contribution statement: https://servizi2.inps.it/servizi/ECParasubordinati/manuali/ECParasubordinati_Manuale_Cittadino.pdf
- Emilia-Romagna employment agency, worker path/C2 storico: https://www.agenzialavoro.emr.it/cittadini/il-percorso-lavoratore-c2-storico
  - A C2/percorso lavoratore is a chronological list of reported employment relationships, useful for checking dates and employers, not for inventing duties or achievements.
- Lazio region, C2 historical certificate/service sheet: https://www.regione.lazio.it/sites/default/files/2025-07/Scheda-servizi-CpI-C2-certificato-storico.pdf
- Ministry of Labour, operational document containing an example payslip: https://www.lavoro.gov.it/temi-e-priorita/europa-e-fondi-europei/focus-on/pon-Inclusione/Documents/SIGMA-Inclusione-indicazioni-operative.pdf
  - Useful sections are worker/employer identity, period, qualification/level, pay items, deductions, contributions, leave, and net pay.
- Garante Privacy, essential GDPR guidance: https://www.garanteprivacy.it/documents/10160/0/La%2Bprotezione%2Bdei%2Bdati%2Bpersonali%2B-%2B%2BNormativa%2BEssenziale%2Bweb.pdf/a7d9a635-3b40-9af8-8e79-5d2f1209cd3e?version=1.0
- Ministry of Labour, targeted placement guidance: https://www.lavoro.gov.it/temi-e-priorita-disabilita-e-non-autosufficienza/focus/linee-guida-collocamento-mirato
- INPS, civil disability and health assessment service: https://www.inps.it/it/it/dettaglio-scheda.it.schede-servizio-strumento.schede-servizi.domanda-invalidita-civile-e-accertamento-sanitario-50004.accertamento-sanitario.html

## Best practices to integrate into cv-kit

1. **Use a source register, not a generic knowledge blob.** Each rule needs jurisdiction, document type, source URL, retrieval date, effective date, confidence, and review status.
2. **Keep document extraction separate from interpretation.** Store verbatim text, page/document provenance, extracted signals, proposed claims, accepted claims, and rejected claims as different layers.
3. **Classify before parsing.** A payslip, C2, INPS statement, certificate, disability document, and CV need different schemas and different required fields.
4. **Make every material claim quote-verifiable.** A suggestion must point to the source document and exact text; applying it requires an explicit human acceptance.
5. **Use a local glossary before an LLM.** Explain `TFR`, `IRPEF`, `INPS`, `CCNL`, `livello`, `C2`, `CU`, and `collocamento mirato` from reviewed entries; use an LLM only to explain, never to create evidence.
6. **Version legal knowledge by date.** Payroll and social-security values change. Never bake a rate into a timeless prompt; attach the applicable tax year and official source.
7. **Minimise disability and health data.** Health/disability information is special-category personal data under GDPR art. 9. The CV should normally store only a necessary employment-facing statement, such as a verified collocamento mirato status when relevant; diagnoses and medical details must stay out of the normal CV layer.
8. **Set retention and deletion boundaries.** Use a local-only default, path validation, file-size limits, no credentials in fixtures/logs, explicit retention, and an export that can be deleted as one case bundle.
9. **Keep the master CV immutable.** Generate a market-specific derivative linked to the evidence set, target role, date, and accepted suggestions; never overwrite the master from OCR or an LLM response.
10. **Separate professional advice from CV assistance.** The agent may organise evidence and identify missing documents. It must not certify payroll, pension entitlement, disability status, tax compliance, or legal rights.

## Proposed Italian `cv-kit` knowledge/agent boundary

A future `cv-kit` agent instruction should be a small orchestration layer, not a second full accounting application:

- `sources/`: official source register and reviewed legal/document guides;
- `schemas/`: document-specific fields and required evidence;
- `policies/`: data minimisation, retention, redaction, approval, and no-invention rules;
- `prompts/`: extraction and review prompts that return structured proposals with citations;
- `reports/`: missing-data matrix, contradictions, and market-targeted CV brief;
- `tests/fixtures/`: only synthetic or officially blank/redacted documents.

The missing “P Data Source Stack” skill was not present among the installed skills in this session, so no claim is made that it was used.

## Do not integrate yet

- No candidate provides a license-safe end-to-end implementation for cv-kit.
- No real person documents should be copied into the repository.
- Disability/health documents require a separate privacy and minimisation policy before any parser or agent prompt is written.
- Italian payroll and INPS logic requires dated official sources and professional review; GitHub skills are references, not authoritative law.
